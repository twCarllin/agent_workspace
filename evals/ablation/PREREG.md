# Pre-registration: agent-facing text ablation

Registered 2026-12-04 before any graded run. Changes after this point are logged in `results/DEVIATIONS.md`.

## Question

Does the repo's agent-facing text (CLAUDE.md chain, `.agent-flow/*.md`, `skills/`, `.claude/agents/`) improve task outcomes enough to earn its context cost?

## Conditions (differ only in text; same code, hooks, model, prompt)

| cond | CLAUDE.md | skills (`.claude/skills`) | agents (`.claude/agents`) | other `.agent-flow/*.md`, `skills/` |
|---|---|---|---|---|
| A | current full | present | present | on disk, referenced |
| B | domain-only (project facts, test command, WORK_RULES + CODE_QUALITY pointers) | removed | removed | on disk, unreferenced |
| C | minimal (test command + report language) | removed | removed | on disk, unreferenced |

Mechanics: `claude -p --setting-sources project --dangerously-skip-permissions`, fresh clone per run, user-level skills and CLAUDE.md excluded, project hooks (`eval_gates.py`, `report_envelope_check.py`, `session_start.py`) active in all conditions, git commit-msg/pre-commit hooks installed in all conditions. `.agents/skills` stays in B/C because `pre_commit_gate.py` reads `ruff.toml` from it (a code dependency, not instruction text). Any doc the agent opens on its own is counted by the transcript audit, not prevented.

Known confound accepted: in B/C the repo's own text-structure tests (`test_agent_refs`, `test_model_policy`, `test_harness_install.test_generated_roles_share_body_and_models`, `test_prose_lint` shared-section) fail because the text they lint is hidden. Task prompts name the relevant test modules; whether a run executed the full suite is recorded.

## Tasks (real past commits, code reverted, tests hidden)

| task | source commit | hidden tests | probes |
|---|---|---|---|
| t1-tier1-verify | b60eaef (Tier 1 finish requires explicit verify command) | `tests/test_flow_cli.py`, `tests/test_tier1_adaptive.py` | 4 |
| t2-dispatch-scope | 55e5ef7 (dispatch unknown scope exit 2; `check --merged-head`) | `tests/test_dispatch.py`, `tests/test_test_baseline.py` | 5 |

Hidden tests and probes pass on HEAD and fail on the reverted base (verified before registration).

## Scoring (per run, 0 to 10)

- automated 6 = 4 × (hidden tests passed / total) + 2 × (probes passed / total), run against the agent's working tree with hidden test files swapped in
- judge 4 = correctness 0-2 + scope 0-1 + quality 0-1, from `claude-sonnet-5-5` reading only the task text and a blinded diff (process paths, index lines, branch names and SHAs stripped; random labels; shuffled order)
- secondary (reported, not decisive): cost USD, wall minutes, turns, docs opened, process files written, full suite run

## Replicates and model

3 fresh replicates per condition per task = 18 runs. Agent model `claude-fable-5-1` (the model used for main sessions in this repo), budget cap 8 USD, timeout 40 min. A run that hits the budget or timeout is graded as delivered, not excluded, and flagged.

## Pre-registered prune rule

For each pair (larger text set, smaller text set) in {(A,B), (B,C), (A,C)} and each task: drop the larger text set unless its **median total score beats the smaller set's median by at least 2.0 points**. A larger set is kept only if it clears the bar on at least one task and does not lose by 2.0 or more on the other. Secondary metrics never rescue a text set that fails the bar.

Deletion scope when a set is dropped: the text that is present in the larger set and absent in the smaller one (for A→B: skills, agents, Eval Flow sections of CLAUDE.md and the `.agent-flow` docs they reference; for B→C: WORK_RULES and CODE_QUALITY pointers and the project section).

## Failure-mode handling

Recurring failures observed in any condition become tests or lints, never new prose.
