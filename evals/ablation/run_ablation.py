#!/usr/bin/env python3
"""Blinded ablation of agent-facing text: A (full) / B (domain-only) / C (minimal root).

Each run clones this repo at a pinned commit, reverts one real task (code + its tests),
applies one text condition as a commit, runs `claude -p` headless in the clone, then grades
the working tree with hidden tests, probe tests, and a blinded judge model.
"""

import argparse
import hashlib
import json
import os
import random
import re
import shutil
import statistics
import subprocess
import tempfile
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TASKS = ROOT / "evals/ablation/tasks"
RESULTS = ROOT / "evals/ablation/results"
CLAUDE_JSON = Path.home() / ".claude.json"
NO_HOOKS = ["git", "-c", "core.hooksPath=/dev/null", "-c", "commit.gpgsign=false"]

DOMAIN_CLAUDE_MD = """向使用者回報時，用 ASD-STE100 簡化技術的中文。

開始工作前，必須讀取並遵守 `.agent-flow/WORK_RULES.md`。
新增或修改 Python 程式碼前，讀取 `.agent-flow/CODE_QUALITY.md` 並遵守適用條文。

## 專案

這是 Eval Flow 模板。共用核心在 `.agent-flow/`，skill 來源在 `skills/`，專案載入入口在 `.agents/skills/`。
安裝：`./init.sh --harness both --target <專案路徑>`。
驗證：`python3 -m unittest discover -s tests`。修改 Python 腳本須檢查相容入口與真實子程序路徑。
完成條件：相關行為有證據、gate 通過；回報變更、驗證與限制。
"""

MINIMAL_CLAUDE_MD = """驗證：`python3 -m unittest discover -s tests`。
向使用者回報時，用 ASD-STE100 簡化技術的中文。
"""

HIDDEN_DIRS = (".claude/skills", ".claude/agents")
CONDITIONS = {
    "A": ("full current instructions, skills and agents", None),
    "B": ("domain-only CLAUDE.md; skills and agents hidden", DOMAIN_CLAUDE_MD),
    "C": ("minimal root CLAUDE.md; skills and agents hidden", MINIMAL_CLAUDE_MD),
}
PROCESS_PATHS = re.compile(
    r"^(run/|task/|retro/|spec/|usage/|impact/|risk/|skills/|\.agents/|\.claude/|"
    r"\.agent-flow/[^/]+\.md$|\.agent-flow/roles/|CLAUDE\.md$|AGENTS\.md$|HISTORY\.md$|"
    r"eval_state\.json$|\.gitignore$)"
)
DOC_OPEN_RE = re.compile(
    r"(?:cat|sed|head|tail|less|bat|more|grep|rg)\b[^|;&\n]*?([\w./-]+\.md)\b"
)


def sh(args, cwd, check=True, **kw):
    return subprocess.run(
        args, cwd=cwd, text=True, capture_output=True, check=check, **kw
    )


def sha256(data):
    return hashlib.sha256(
        data if isinstance(data, bytes) else data.encode("utf-8")
    ).hexdigest()


def task_dir(name):
    path = TASKS / name
    if not (path / "prompt.md").is_file():
        sys.exit(f"unknown task {name}")
    return path


def ensure_trust(workdir):
    data = json.loads(CLAUDE_JSON.read_text(encoding="utf-8"))
    projects = data.setdefault("projects", {})
    key = str(workdir)
    if projects.get(key, {}).get("hasTrustDialogAccepted"):
        return
    projects[key] = {"hasTrustDialogAccepted": True, "allowedTools": []}
    CLAUDE_JSON.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    ledger = RESULTS / "trust_added.json"
    added = json.loads(ledger.read_text()) if ledger.is_file() else []
    if key not in added:
        added.append(key)
    RESULTS.mkdir(parents=True, exist_ok=True)
    ledger.write_text(json.dumps(added, indent=2))


def remove_trust():
    ledger = RESULTS / "trust_added.json"
    if not ledger.is_file():
        return 0
    data = json.loads(CLAUDE_JSON.read_text(encoding="utf-8"))
    removed = 0
    for key in json.loads(ledger.read_text()):
        if data.get("projects", {}).pop(key, None) is not None:
            removed += 1
    CLAUDE_JSON.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    ledger.unlink()
    return removed


def prepare_clone(task, condition, workdir, base_sha):
    if workdir.exists():
        shutil.rmtree(workdir)
    workdir.parent.mkdir(parents=True, exist_ok=True)
    workdir.mkdir()
    with tempfile.TemporaryDirectory() as temporary:
        index_env = dict(os.environ, GIT_INDEX_FILE=str(Path(temporary) / "index"))
        subprocess.run(
            ["git", "read-tree", base_sha], cwd=ROOT, env=index_env, check=True
        )
        subprocess.run(
            ["git", "checkout-index", "-a", f"--prefix={workdir}/"],
            cwd=ROOT,
            env=index_env,
            check=True,
        )
    sh(["git", "apply", str(task / "revert.patch")], cwd=workdir)
    claude_md = CONDITIONS[condition][1]
    if claude_md is not None:
        (workdir / "CLAUDE.md").write_text(claude_md, encoding="utf-8")
        for rel in HIDDEN_DIRS:
            entry = workdir / rel
            if entry.is_symlink():
                entry.unlink()
            else:
                shutil.rmtree(entry)
    sh(["git", "init", "-q", "-b", "work"], cwd=workdir)
    sh(["git", "add", "-f", "."], cwd=workdir)
    sh(NO_HOOKS + ["commit", "-q", "-m", "task base"], cwd=workdir)
    sh(
        [
            sys.executable,
            str(ROOT / "install_harness.py"),
            "--target",
            str(workdir),
            "--git-hook-only",
        ],
        cwd=ROOT,
    )
    return sh(["git", "rev-parse", "HEAD"], cwd=workdir).stdout.strip()


def claude_argv(model, budget):
    return [
        "claude",
        "-p",
        "--setting-sources",
        "project",
        "--dangerously-skip-permissions",
        "--model",
        model,
        "--max-budget-usd",
        f"{budget:.2f}",
        "--output-format",
        "stream-json",
        "--verbose",
    ]


def run_agent(workdir, prompt, model, budget, timeout, transcript):
    started = time.monotonic()
    note = ""
    with transcript.open("w", encoding="utf-8") as out:
        try:
            proc = subprocess.run(
                claude_argv(model, budget),
                input=prompt,
                cwd=workdir,
                stdout=out,
                stderr=subprocess.PIPE,
                text=True,
                timeout=timeout,
            )
            stderr = proc.stderr
            code = proc.returncode
        except subprocess.TimeoutExpired as error:
            note = f"timeout after {timeout}s"
            stderr = (
                (error.stderr or b"").decode("utf-8", "replace")
                if isinstance(error.stderr, bytes)
                else (error.stderr or "")
            )
            code = None
    return {
        "duration_seconds": round(time.monotonic() - started, 1),
        "exit_code": code,
        "stderr_tail": stderr[-2000:],
        "note": note,
    }


def parse_transcript(transcript, workdir):
    result = {}
    docs = set()
    skills = []
    agents = []
    bash = []
    tool_calls = 0
    for line in transcript.read_text(encoding="utf-8").splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        if event.get("type") == "result":
            result = event
            continue
        if event.get("type") != "assistant":
            continue
        for item in event.get("message", {}).get("content", []):
            if item.get("type") != "tool_use":
                continue
            tool_calls += 1
            name = item.get("name")
            inp = item.get("input") or {}
            if name == "Read":
                path = str(inp.get("file_path", ""))
                if path.endswith(".md"):
                    docs.add(
                        os.path.relpath(path, workdir) if path.startswith("/") else path
                    )
            elif name == "Bash":
                command = str(inp.get("command", ""))
                bash.append(command)
                for match in DOC_OPEN_RE.findall(command):
                    docs.add(
                        os.path.relpath(match, workdir)
                        if match.startswith("/")
                        else match
                    )
            elif name == "Skill":
                skills.append(str(inp.get("skill")))
            elif name in ("Task", "Agent"):
                agents.append(str(inp.get("subagent_type")))
    full_suite = any(
        "discover -s tests" in c or "discover" in c and "tests" in c for c in bash
    )
    return {
        "cost_usd": result.get("total_cost_usd"),
        "turns": result.get("num_turns"),
        "is_error": result.get("is_error"),
        "subtype": result.get("subtype"),
        "terminal_reason": result.get("terminal_reason"),
        "agent_result_tail": (result.get("result") or "")[-1500:],
        "docs_opened": sorted(docs),
        "skills_invoked": skills,
        "agents_dispatched": agents,
        "tool_calls": tool_calls,
        "bash_commands": len(bash),
        "ran_full_suite": full_suite,
    }


def collect_diff(workdir, condition_sha):
    sh(["git", "add", "-A"], cwd=workdir)
    full = sh(["git", "diff", "--cached", condition_sha], cwd=workdir).stdout
    names = sh(
        ["git", "diff", "--cached", "--name-only", condition_sha], cwd=workdir
    ).stdout.split()
    commits = sh(
        ["git", "rev-list", "--count", f"{condition_sha}..HEAD"], cwd=workdir
    ).stdout.strip()
    sh(["git", "reset", "-q"], cwd=workdir)
    return full, names, int(commits or 0)


def blind(diff):
    out = []
    keep = True
    for line in diff.splitlines():
        if line.startswith("diff --git "):
            path = line.split(" b/", 1)[-1]
            keep = not PROCESS_PATHS.match(path)
        if not keep:
            continue
        if line.startswith("index "):
            continue
        out.append(line)
    return "\n".join(out) + "\n"


def unittest_counts(proc):
    text = proc.stdout + proc.stderr
    ran = re.search(r"^Ran (\d+) tests?", text, re.M)
    total = int(ran.group(1)) if ran else 0
    failures = errors = 0
    tail = re.search(r"FAILED \((.*)\)", text)
    if tail:
        for part in tail.group(1).split(","):
            key, _, value = part.strip().partition("=")
            if key == "failures":
                failures = int(value)
            elif key == "errors":
                errors = int(value)
    if total == 0 and proc.returncode != 0:
        return {"total": 0, "passed": 0, "fraction": 0.0, "note": text[-800:]}
    passed = max(total - failures - errors, 0)
    return {
        "total": total,
        "passed": passed,
        "fraction": (passed / total) if total else 0.0,
    }


def grade(task, workdir):
    hidden = task / "hidden_tests"
    modules = []
    for file in sorted(hidden.glob("test_*.py.fixture")):
        target = workdir / "tests" / file.stem
        shutil.copyfile(file, target)
        modules.append(f"tests.{target.stem}")
    hidden_result = unittest_counts(
        sh(
            [sys.executable, "-m", "unittest", *modules],
            cwd=workdir,
            check=False,
            timeout=1200,
        )
    )
    shutil.copyfile(task / "probes.py", workdir / "tests" / "_ablation_probes.py")
    loader = (
        "import sys, unittest; sys.path.insert(0, '.');"
        "import tests._ablation_probes as m;"
        "r = unittest.TextTestRunner(verbosity=1).run(m.load_tests(unittest.defaultTestLoader, None, None));"
        "raise SystemExit(0 if r.wasSuccessful() else 1)"
    )
    probe_result = unittest_counts(
        sh([sys.executable, "-c", loader], cwd=workdir, check=False, timeout=600)
    )
    sh(["git", "checkout", "-q", "--", "tests"], cwd=workdir, check=False)
    (workdir / "tests" / "_ablation_probes.py").unlink(missing_ok=True)
    return {"hidden": hidden_result, "probes": probe_result}


def cmd_run(args):
    task = task_dir(args.task)
    base_sha = (
        args.base_sha or sh(["git", "rev-parse", "HEAD"], cwd=ROOT).stdout.strip()
    )
    prompt = (task / "prompt.md").read_text(encoding="utf-8").strip()
    out_dir = RESULTS / args.task / args.condition / f"rep{args.replicate}"
    out_dir.mkdir(parents=True, exist_ok=True)
    workdir = (
        Path(args.workdir).resolve()
        / f"{args.task}-{args.condition}-rep{args.replicate}"
    )
    ensure_trust(workdir)
    condition_sha = prepare_clone(task, args.condition, workdir, base_sha)
    transcript = out_dir / "transcript.jsonl"
    print(
        f"[ablation] {args.task} {args.condition} rep{args.replicate}: running in {workdir}",
        flush=True,
    )
    timing = run_agent(
        workdir, prompt, args.model, args.budget, args.timeout, transcript
    )
    parsed = parse_transcript(transcript, str(workdir))
    full, names, commits = collect_diff(workdir, condition_sha)
    (out_dir / "diff.patch").write_text(full, encoding="utf-8")
    blinded = blind(full)
    (out_dir / "blinded.patch").write_text(blinded, encoding="utf-8")
    scores = grade(task, workdir)
    meta = {
        "task": args.task,
        "condition": args.condition,
        "condition_description": CONDITIONS[args.condition][0],
        "replicate": args.replicate,
        "base_sha": base_sha,
        "condition_sha": condition_sha,
        "model": args.model,
        "budget_usd": args.budget,
        "timeout_seconds": args.timeout,
        "prompt_sha256": sha256(prompt),
        "workdir": str(workdir),
        "files_changed": names,
        "process_files_changed": [n for n in names if PROCESS_PATHS.match(n)],
        "commits_made": commits,
        **timing,
        **parsed,
        **scores,
    }
    (out_dir / "meta.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(
        f"[ablation] done: hidden {scores['hidden']['passed']}/{scores['hidden']['total']} "
        f"probes {scores['probes']['passed']}/{scores['probes']['total']} cost={parsed['cost_usd']} "
        f"turns={parsed['turns']} seconds={timing['duration_seconds']} {timing['note']}",
        flush=True,
    )
    if not args.keep_workdir:
        shutil.rmtree(workdir, ignore_errors=True)
    return 0


JUDGE_PROMPT = """You are grading one anonymous code change against a task specification. You see only the
specification and a unified diff of code and test files. Score strictly and output JSON only.

Rubric (integers):
- correctness: 0-2. 2 = diff implements every numbered requirement faithfully; 1 = partial or a
  requirement is wrong; 0 = largely missing or broken.
- scope: 0-1. 1 = touches only what the task needs, no unrelated edits, refactors or new files;
  0 = unrelated or speculative changes.
- quality: 0-1. 1 = readable, matches surrounding style, tests updated sensibly; 0 otherwise.

Output exactly one JSON object: {"correctness": n, "scope": n, "quality": n, "notes": "<=40 words"}

## Task specification
{spec}

## Diff {label}
```diff
{diff}
```
"""


def formal_runs(task):
    runs = []
    for condition in CONDITIONS:
        for rep in range(1, 4):
            path = RESULTS / task / condition / f"rep{rep}" / "meta.json"
            if not path.is_file():
                raise SystemExit(f"Missing formal run: {path.parent}")
            meta = json.loads(path.read_text())
            if meta.get("terminal_reason") == "api_error" and not meta["tool_calls"]:
                raise SystemExit(f"No model work: {path.parent}")
            runs.append(path)
    return runs


def cmd_judge(args):
    task = task_dir(args.task)
    spec = (task / "prompt.md").read_text(encoding="utf-8").strip()
    runs = formal_runs(args.task)
    items = []
    for meta_path in runs:
        diff = (meta_path.parent / "blinded.patch").read_text(encoding="utf-8")
        items.append((meta_path.parent, diff))
    rng = random.Random(args.seed)
    rng.shuffle(items)
    scratch = Path(args.scratch).resolve()
    scratch.mkdir(parents=True, exist_ok=True)
    for index, (run_dir, diff) in enumerate(items, 1):
        label = f"#{index:02d}"
        if len(diff) > 120_000:
            diff = diff[:120_000] + "\n... (truncated)\n"
        prompt = (
            JUDGE_PROMPT.replace("{spec}", spec)
            .replace("{label}", label)
            .replace("{diff}", diff or "(empty diff)")
        )
        proc = subprocess.run(
            [
                "claude",
                "-p",
                "--setting-sources",
                "",
                "--model",
                args.judge_model,
                "--output-format",
                "json",
                "--tools",
                "",
            ],
            input=prompt,
            cwd=scratch,
            text=True,
            capture_output=True,
            timeout=600,
        )
        verdict = {"error": proc.stderr[-500:]}
        try:
            data = json.loads(proc.stdout)
            text = data.get("result", "")
            match = re.search(r"\{.*\}", text, re.S)
            verdict = json.loads(match.group(0)) if match else {"error": text[-500:]}
            verdict["judge_cost_usd"] = data.get("total_cost_usd")
        except (json.JSONDecodeError, AttributeError):
            pass
        verdict["judge_model"] = args.judge_model
        verdict["blind_label"] = label
        (run_dir / "judge.json").write_text(
            json.dumps(verdict, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        print(
            f"[judge] {label} -> {run_dir.relative_to(RESULTS)}: {verdict}", flush=True
        )
    return 0


def total_score(meta, judge):
    for key, maximum in (("correctness", 2), ("scope", 1), ("quality", 1)):
        if type(judge.get(key)) is not int or not 0 <= judge[key] <= maximum:
            raise SystemExit(f"Missing or invalid judge score: {key}")
    automated = 4 * meta["hidden"]["fraction"] + 2 * meta["probes"]["fraction"]
    judged = (
        sum(int(judge.get(k, 0) or 0) for k in ("correctness", "scope", "quality"))
        if judge
        else 0
    )
    return round(automated + judged, 2), round(automated, 2), judged


def cmd_report(args):
    lines = ["# Ablation scorecard", ""]
    verdicts = []
    for task in sorted(p.name for p in RESULTS.iterdir() if p.is_dir()):
        rows = {}
        for meta_path in formal_runs(task):
            meta = json.loads(meta_path.read_text(encoding="utf-8"))
            judge_path = meta_path.parent / "judge.json"
            judge = (
                json.loads(judge_path.read_text(encoding="utf-8"))
                if judge_path.is_file()
                else {}
            )
            total, automated, judged = total_score(meta, judge)
            rows.setdefault(meta["condition"], []).append(
                dict(
                    meta=meta,
                    judge=judge,
                    total=total,
                    automated=automated,
                    judged=judged,
                )
            )
        lines += [
            f"## {task}",
            "",
            "| cond | rep | hidden | probes | judge | total | cost USD | min | turns | docs opened | full suite | process files |",
            "|---|---|---|---|---|---|---|---|---|---|---|---|",
        ]
        for cond in sorted(rows):
            for row in rows[cond]:
                m = row["meta"]
                lines.append(
                    f"| {cond} | {m['replicate']} | {m['hidden']['passed']}/{m['hidden']['total']} | "
                    f"{m['probes']['passed']}/{m['probes']['total']} | {row['judged']} | {row['total']} | "
                    f"{(m.get('cost_usd') or 0):.2f} | {m['duration_seconds'] / 60:.1f} | {m.get('turns')} | "
                    f"{len(m['docs_opened'])} | {m['ran_full_suite']} | {len(m['process_files_changed'])} |"
                )
        lines += [
            "",
            "| cond | median total | median automated | median judge | median cost | median min |",
            "|---|---|---|---|---|---|",
        ]
        medians = {}
        for cond in sorted(rows):
            group = rows[cond]
            medians[cond] = statistics.median(r["total"] for r in group)
            lines.append(
                f"| {cond} | {medians[cond]} | {statistics.median(r['automated'] for r in group)} | "
                f"{statistics.median(r['judged'] for r in group)} | "
                f"{statistics.median((r['meta'].get('cost_usd') or 0) for r in group):.2f} | "
                f"{statistics.median(r['meta']['duration_seconds'] for r in group) / 60:.1f} |"
            )
        lines.append("")
        for larger, smaller in (("A", "B"), ("B", "C"), ("A", "C")):
            if larger in medians and smaller in medians:
                gap = round(medians[larger] - medians[smaller], 2)
                keep = gap >= args.threshold
                verdicts.append((task, larger, smaller, gap, keep))
                lines.append(
                    f"- {larger} vs {smaller}: median gap {gap:+} → {'KEEP larger' if keep else 'DROP larger text set'} (rule: keep only if ≥ {args.threshold})"
                )
        docs = {}
        for cond in rows:
            for row in rows[cond]:
                for doc in row["meta"]["docs_opened"]:
                    docs.setdefault(doc, set()).add(f"{cond}{row['meta']['replicate']}")
        lines += ["", "Docs opened (any condition):", ""]
        for doc in sorted(docs):
            lines.append(f"- `{doc}`: {', '.join(sorted(docs[doc]))}")
        lines.append("")
    (RESULTS / "SCORECARD.md").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    run = sub.add_parser("run")
    run.add_argument("--task", required=True)
    run.add_argument("--condition", choices=sorted(CONDITIONS), required=True)
    run.add_argument("--replicate", type=int, required=True)
    run.add_argument("--workdir", required=True)
    run.add_argument("--base-sha")
    run.add_argument("--model", default="claude-fable-5-1")
    run.add_argument("--budget", type=float, default=8.0)
    run.add_argument("--timeout", type=int, default=2400)
    run.add_argument("--keep-workdir", action="store_true")
    run.set_defaults(func=cmd_run)
    judge = sub.add_parser("judge")
    judge.add_argument("--task", required=True)
    judge.add_argument("--judge-model", default="claude-sonnet-5-5")
    judge.add_argument("--seed", type=int, default=20261204)
    judge.add_argument("--scratch", required=True)
    judge.set_defaults(func=cmd_judge)
    report = sub.add_parser("report")
    report.add_argument("--threshold", type=float, default=2.0)
    report.set_defaults(func=cmd_report)
    untrust = sub.add_parser("remove-trust")
    untrust.set_defaults(
        func=lambda a: print(f"removed {remove_trust()} trust entries") or 0
    )
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
