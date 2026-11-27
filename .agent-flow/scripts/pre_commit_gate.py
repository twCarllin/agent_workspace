import os
from pathlib import Path
import subprocess
import sys
import tempfile
import tomllib


def main() -> int:
    root = Path(
        os.fsdecode(
            subprocess.check_output(["git", "rev-parse", "--show-toplevel"])
        ).strip()
    )
    changed = subprocess.check_output(
        [
            "git",
            "diff",
            "--cached",
            "--name-only",
            "--diff-filter=ACMRT",
            "-z",
            "--",
            "*.py",
        ],
        cwd=root,
    )
    paths = [os.fsdecode(path) for path in changed.split(b"\0") if path]
    if not paths:
        return 0
    cache = Path(os.environ.get("XDG_CACHE_HOME", Path.home() / ".cache"))
    python = (
        cache.expanduser().resolve()
        / "agent-workspace/tools"
        / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    )
    if not python.is_file():
        print(
            "[ruff-gate] Ruff 工具環境不存在；請先執行完整 init 安裝。", file=sys.stderr
        )
        return 2
    fallback = (
        Path(__file__).resolve().parents[2]
        / ".agents/skills/eval-flow/assets/ruff.toml"
    )
    failed = False
    with tempfile.TemporaryDirectory(prefix="ruff-index-") as directory:
        snapshot = Path(directory)
        subprocess.run(
            ["git", "checkout-index", "--all", f"--prefix={snapshot}{os.sep}"],
            cwd=root,
            check=True,
        )
        for name in paths:
            path = snapshot / name
            if path.is_symlink() or not path.is_file():
                continue
            config = fallback
            for parent in (path.parent, *path.parent.parents):
                for filename in (".ruff.toml", "ruff.toml", "pyproject.toml"):
                    candidate = parent / filename
                    if candidate.is_file() and (
                        filename != "pyproject.toml"
                        or "ruff"
                        in tomllib.loads(candidate.read_text()).get("tool", {})
                    ):
                        config = candidate
                        break
                if config != fallback or parent == snapshot:
                    break
            content = subprocess.check_output(["git", "show", f":{name}"], cwd=root)
            for command in (["format", "--check"], ["check", "--no-fix"]):
                result = subprocess.run(
                    [
                        str(python),
                        "-m",
                        "ruff",
                        *command,
                        "--no-cache",
                        "--config",
                        str(config),
                        "--stdin-filename",
                        name,
                        "-",
                    ],
                    input=content,
                    cwd=snapshot,
                )
                failed = failed or result.returncode != 0
    if failed:
        print(
            "[ruff-gate] staged Python 未通過；請修正並重新 git add。", file=sys.stderr
        )
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
