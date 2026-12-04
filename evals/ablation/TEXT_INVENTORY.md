# Agent-facing text inventory (2026-12-04, base fb154ea)

Claim = one bullet, table row or sentence that instructs the agent. R = restates code/types already enforced (delete). E = mechanically enforceable, not yet enforced (convert, then delete). J = judgment call (keep only if concise). Detailed per-claim tables with script citations: `claims_*.md` in [claims/](claims/); this file keeps the per-file totals and the decisions.

## Load conditions

| when loaded | files |
|---|---|
| every session | CLAUDE.md (Claude) / AGENTS.md (Codex) → WORK_RULES.md, HARNESS.md, CLAUDE_ADAPTER.md or CODEX_ADAPTER.md, PRACTICES.md; skill descriptions (frontmatter) and agent descriptions |
| every implementation | ROUTER.md; CODE_QUALITY.md when Python changes |
| on demand by Router | one `skills/<name>/SKILL.md` plus the references it links; FLOW_CLI.md, REVIEW_PACKET.md from eval-flow steps |
| on dispatch | one `.claude/agents/<role>.md` body per subagent; RETRO.md entries selected by `retro_select.py` |
| never (humans only) | README.md, tests/README.md, HISTORY.md, MODEL_POLICY.md, CODEX_MODEL_POLICY.md |
| cold archive, never loaded unless cited | spec/ 131 KB, usage/ 134 KB, impact/ 134 KB, risk/ 29 KB, task/ 516 KB, run/ 3.2 MB, retro/BUGLOG.md 16 KB |

## Always-loaded chain (Claude)

| file | bytes before | bytes after | claims | R | E | J | action |
|---|---|---|---|---|---|---|---|
| CLAUDE.md | 1150 | 1111 | 9 | 4 | 0 | 5 | deleted manifest-field, run_verify/run_commit and "keep evidence" sentences (all gated by hooks and `eval_state.py init-run`); Tier 0 sentence lives in ROUTER only |
| AGENTS.md | 1175 | 1038 | 7 | 1 | 0 | 6 | same |
| WORK_RULES.md | 2232 | 2232 | 13 | 0 | 0 | 13 | kept (scope discipline, stop conditions); ablation decides |
| HARNESS.md | 7669 | 980 | 40 | 33 | 1 | 6 | architecture narrative deleted (scripts, tests and `--help` are the source); layering rule became `tests/test_core_layering.py`; 4 judgment bullets kept |
| CLAUDE_ADAPTER.md | 3138 | 1048 | 18 | 12 | 0 | 6 | dispatch permissions, hook wiring, worktree-link mechanics deleted (`dispatch.py --help`, `worktree_link.ensure_links`); background/HITL and worktree-isolation judgment kept |
| PRACTICES.md | 2771 | 1590 | 14 | 2 | 0 | 10 | two expired one-off trial sections and a rule already covered by `test_docs_consistency` deleted |
| ROUTER.md | 13514 | 12009 | ~70 | 8 | 2 | 60 | deleted gate-mechanics narration, manifest field requirement (`init-run` rejects empty `tier_rationale`), directory-convention navigation, item `[x]` rule (item accounting) |
| CODE_QUALITY.md | 11232 | 8881 | 72 | 21 | 23 | 28 | 5 Python rule selections moved into `ruff.toml` (B006, B008, PLW0603, S110, LOG) and their prose deleted; pre-commit description collapsed to one line; 20-row anti-pattern table (self-declared non-requirement) deleted |
| **total** | **42881** | **28889** | | | | | **−33 %** before the ablation verdict |

## Skills (loaded on demand)

| file | bytes | claims | R | E | J |
|---|---|---|---|---|---|
| eval-flow/SKILL.md | 9432 | 46 | 15 | 17 | 14 |
| eval-flow/references/formats.md | 24895 | 103 | 83 | 13 | 7 |
| eval-flow/references/gates.md | 8905 | 39 | 38 | 0 | 1 |
| eval-flow/references/dispatch-control.md | 16865 | 58 | 17 | 14 | 27 |
| eval-flow/references/rare-paths.md | 14368 | 54 | 15 | 19 | 20 |
| eval-flow/references/review.md | 12799 | 37 | 16 | 10 | 11 |
| eval-flow/references/writing.md | 10782 | 34 | 13 | 9 | 12 |
| eval-flow/references/testing-finish.md | 8179 | 26 | 17 | 7 | 2 |
| eval-flow/references/decision-readiness.md | 7331 | 24 | 3 | 2 | 19 |
| eval-flow/references/tier2-prep.md | 6713 | 26 | 10 | 6 | 10 |
| eval-flow/references/tier1.md | 6638 | 35 | 18 | 2 | 15 |
| eval-flow/references/efficiency.md | 3966 | 11 | 9 | 0 | 2 |
| eval-flow/references/glossary.md | 2949 | 23 | 3 | 14 | 6 |
| test-strategy/SKILL.md | 23929 | 92 | 35 | 1 | 56 |
| test-strategy/references/baseline.md | 4227 | 13 | 10 | 0 | 3 |
| test-strategy/references/writer-mine.md | 2614 | 9 | 5 | 0 | 4 |
| test-strategy/references/external-results.md | 2241 | 4 | 0 | 0 | 4 |
| task-decomposition/SKILL.md | 19166 | 86 | 3 | 23 | 60 |
| task-decomposition/references/behavior-changes.md | 3261 | 16 | 1 | 2 | 13 |
| task-decomposition/references/wide-refactor.md | 1040 | 5 | 1 | 1 | 3 |
| parallel-run/SKILL.md | 15599 | 59 | 13 | 14 | 32 |
| usage-scenario-analysis/SKILL.md | 8490 | 44 | 3 | 10 | 31 |
| bug-diagnosis/SKILL.md | 7758 | 44 | 0 | 12 | 32 |
| eval-flow-resume/SKILL.md | 4791 | 24 | 14 | 1 | 9 |
| eval-flow-resume/references/legacy-cycle.md | 5585 | 24 | 13 | 1 | 10 |
| skill-slimming/SKILL.md | 3587 | 16 | 2 | 2 | 12 |
| verification-recipe/SKILL.md | 2566 | 15 | 5 | 1 | 9 |
| design-comparison/SKILL.md | 2396 | 12 | 0 | 3 | 9 |
| system-investigation/SKILL.md | 2358 | 12 | 0 | 4 | 8 |
| automate-me/SKILL.md | 1800 | 10 | 0 | 0 | 10 |
| root-cause-table/SKILL.md | 1692 | 12 | 0 | 8 | 4 |
| impact-analysis/SKILL.md | 1582 | 9 | 1 | 3 | 5 |
| sharpen/SKILL.md | 1472 | 8 | 0 | 0 | 8 |
| structural-correction/SKILL.md | 1412 | 8 | 0 | 2 | 6 |
| adversarial-verification/SKILL.md | 1370 | 9 | 0 | 3 | 6 |
| restate/SKILL.md | 420 | 3 | 0 | 0 | 3 |
| **total** | **~263 KB** | **1050** | **363** | **204** | **483** |

Actions: gates.md deleted; formats.md, testing-finish.md, efficiency.md and SKILL.md stripped of R claims (see SCORECARD for final sizes). Other skills: R rows listed in `claims_skills.md`; deletion deferred to the ablation verdict because every one of them is loaded only when Router selects it.

## Roles (one body loaded per dispatch)

| file | bytes | claims | R | E | J |
|---|---|---|---|---|---|
| code-reviewer.md | 17047 | 98 | 17 | 17 | 64 |
| code-writer.md | 13599 | 72 | 23 | 17 | 32 |
| task-verifier.md | 13219 | 67 | 18 | 23 | 26 |
| impact-analyzer.md | 6199 | 33 | 6 | 16 | 11 |
| retro.md | 5803 | 31 | 6 | 13 | 12 |
| task-decomposer.md | 5654 | 39 | 9 | 13 | 17 |
| usage-analyzer.md | 3133 | 22 | 8 | 7 | 7 |
| design-architect.md | 1666 | 15 | 0 | 6 | 9 |
| system-investigator.md | 1616 | 12 | 0 | 7 | 5 |
| adversarial-verifier.md | 1432 | 13 | 0 | 5 | 8 |
| **total** | **69368** | **402** | **87** | **124** | **191** |

`.claude/agents/*.md` are generated twins (body identical, frontmatter from `models.json`); `.codex/agents/*.toml` carry descriptions only. Actions: envelope long form (7 copies) and short form (3 copies) collapsed to one line each because the PostToolUse hook now checks all 10 roles; the three "不變量／失敗模式索引" sections (pure back-pointers, 3.3 KB) deleted; other R rows deleted per `claims_roles.md`.

## Core docs loaded on demand

| file | bytes | load | claims | R | E | J | action |
|---|---|---|---|---|---|---|---|
| FLOW_CLI.md | 22032 | eval-flow step 6, resume | 74 | 60 | 2 | 12 | R content is argparse help; deferred to ablation verdict (on-demand) |
| REVIEW_PACKET.md | 3348 | step 3 | 22 | 18 | 0 | 4 | same |
| CODEX_ADAPTER.md | 4719 | Codex sessions | 11 | 9 | 1 | 1 | same treatment as CLAUDE_ADAPTER pending a Codex-side run |
| MODEL_POLICY.md | 5533 | never | 30 | 24 | 1 | 5 | not in agent context; stale claim (installer generates CODEX_MODEL_POLICY.md) noted |
| retro/RETRO.md | 40344 | entries selected per dispatch | ~60 entries | 0 | format lint candidate | all | entries are the product of retro; format lint is the E conversion |

## Enforceable rules converted in this pass

| rule (was prose) | now |
|---|---|
| Report envelope required for every role | `report_envelope_check.ENVELOPE_AGENTS` covers all 10 roles; `tests/test_report_envelope_check.py::EnvelopeAgentCoverageTest` keeps it that way |
| `flow_rules.py` has no I/O; rules/evidence never import hooks | `tests/test_core_layering.py` |
| Mutable defaults, call-in-default, `global`, `except: pass`, logging misuse | `skills/eval-flow/assets/ruff.toml` select (+B006, B008, PLW0603, S110, LOG), enforced by the installed pre-commit gate |

## Enforceable rules found but not converted (blast radius too wide for a text audit)

| rule | proposed check | why deferred |
|---|---|---|
| Tier 0 limits (≤3 files, ≤80 lines) and Tier 0 log | commit-msg gate: a commit without `Run-Id` must match a `run/tier0.jsonl` entry covering the staged files and respect the limits | changes commit behaviour in every installed project and all human commits; needs a user decision |
| `Hotfix: true`, `Parent-Run-Id` trailers, `status: blocked`, `hitl_rejections` | `eval_gates` trailer checks and `flow_rules` status enum | fields have no writer today; converting means deciding whether the feature exists |
| Task-file lint (item count, `[P]` disjoint files, `退場:` mandatory) | extend `review_packet.select_task` | 3.5 KB of task-decomposition prose; medium effort |
| Reviewer/verifier report structure | per-role regex in `check_envelope` | medium effort; collapses ~25 claims |
| `test_baseline.py mine --strike-key` accepted but unused | remove the argument | one test asserts it is ignored; trivial, left for a normal Tier 0 |
| `fork_turns: none` for Codex | PreToolUse check | Codex-only path not exercised in this session |

## Contradictions and stale facts found

- ROUTER requires task files named `task/YYYY-MM-DD-<run_id>.md`; 11 of 12 historical naming patterns in `run/*.json` use date-only or other names. The rule is prose-only and unenforced.
- `pre_commit_gate.py` reads its ruff config from `.agents/skills/eval-flow/assets/`: a code dependency on a skill directory (removing the skills entry point breaks commits).
- CLAUDE.md "向使用者回報時 STE 中文" duplicates the user-level `~/.claude/CLAUDE.md` rule for this user; kept because the template is installed elsewhere.
- `test_prose_lint.py` comments carry budgets justified by 2026-10 sizes; the budgets stay valid after pruning (only shrinking).
- Two tests fail at HEAD before this work: `test_harness_flow.HarnessFlowTest.test_block_failure_repair_verify_commit_and_resume_matrix` (claude and codex). Not caused by text.
