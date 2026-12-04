# Claims audit — core prose files (2026-12-04)

Repo: /Users/carllin/Documents/work/agent_workspace
Class: R = restates existing code/CLI/test; E = enforceable, not yet enforced; J = irreducible judgment.
Load condition verified by grep over CLAUDE.md / AGENTS.md / .agent-flow/*.md / .agent-flow/roles / skills/**/*.md.

---

## 1. .agent-flow/CODE_QUALITY.md

- Size: 11232 B
- Load: **always-when-Python** — PRACTICES.md:12 (PRACTICES is in CLAUDE.md/AGENTS.md chain) and ROUTER.md:4 ("所有 tier 含 Tier 0 都須讀取"); also roles/code-writer.md:28, roles/code-reviewer.md:62,71, skills writing.md:9, tier1.md:37, test-strategy:79, design-comparison:15.
- Total claims: 72 — R 21 / E 23 / J 28

| line | claim (≤80 chars) | class | evidence / proposed check |
|---|---|---|---|
| 4 | 適用本次新增修改；專案 formatter 優先；歷史整理另列 task | J | scope choice per task |
| 8 | 新增抽象層/依賴/狀態須指出需求依據 | J | necessity needs requirement context |
| 10 | 先嘗試移除機制再比較，仍滿足契約採簡單方案 | J | design alternative evaluation |
| 12 | 比較整體成本，不以行數裁決；不新增固定文件 | J | cost tradeoff |
| 14 | smell 是線索，不自動要求抽象；偏好不列必修 | J | preference vs rule needs reviewer judgment |
| 16 | 審查最終 diff 刪除無需求依據機制 | J | requirement linkage |
| 20 | 無 formatter 時用 Ruff；固定版本、88 行寬、不 preview；資源路徑 | R | skills/eval-flow/assets/ruff.toml (required-version 0.17.5, line-length 88, preview=false); pre_commit_gate.py L42-45 fallback |
| 21 | 同一直譯器/版本/設定；不覆寫根目錄設定 | R | install_harness.install_ruff() L577-602 (venv + version check); test_pre_commit_gate.test_staged_project_settings_override_worktree_and_default |
| 22 | 明列路徑先 format 再 --check；含測試檔；移除檔不傳 | R | pre_commit_gate.py L15-27 (ACMRT filter, staged only) already enforces outcome; test_commit_uses_index_and_preserves_partial_staging |
| 23 | formatter 大量重排先調整 task 範圍，不省略檔案 | J | scope renegotiation |
| 24 | 交付附版本、設定路徑、檔案、命令、退出碼；不適用寫原因 | E | report_envelope_check.py: require `Format:` line (version+config+exit) in writer report when staged *.py present |
| 26 | 完整 init 安裝固定版 Ruff 至快取 venv 並輸出命令 | R | install_harness.py L577-602; test_init_ruff.test_install_reuse_and_lint_through_compatibility_entry |
| 27 | 無專案設定用下列命令；沿用須符合固定版本 | R | install_ruff L588 compares `ruff --version` to required-version |
| 29-34 | 三行 ruff 命令範例 | R | belongs in `install_harness` output (L602 already prints command) |
| 36 | 格式檢查後跑專案 lint；未指定用 Ruff lint | R | pre_commit_gate.py L72 runs `check --no-fix` |
| 38 | pre-commit 只查 staged；index 快照讀設定；失敗阻止；刪除/symlink 略過；缺環境停止；hooksPath 保留 | R | pre_commit_gate.py L10-94 whole; install_harness L493-516; test_pre_commit_gate (4 tests), test_installer_preserves_existing_pre_commit |
| 42 | 名稱說明用途；避免 data/tmp 泛稱 | J | naming adequacy depends on context |
| 43 | 函式單一責任；解析/業務/IO 混合時拆開 | J | responsibility boundary |
| 44 | 複雜條件命名；提前回傳降巢狀；避免多層三元 | E | ruff PLR1702 (nested blocks), RET505/RET506, SIM102; add to ruff.toml select |
| 45 | 註解說明原因；reviewer 不以行數為門檻 | J | comment content quality |
| 49 | 模組命名一致；名稱含單位；具名常數 | E | ruff N801-N806 (pep8-naming), PLR2004 (magic value); units suffix stays J |
| 50 | 新/改函式介面用型別標註；邊界驗證一次 | E | ruff ANN001/ANN201 on changed files; boundary validation stays J |
| 51 | 可變狀態限制在負責者；避免可變預設參數 | E | ruff B006/B008 |
| 52 | 只捕捉預期例外；避免 except: pass | E | ruff S110 (try-except-pass), BLE001; E722 already in E7 select |
| 53 | 移除本次未使用 import/變數/不可達分支 | R | ruff F401/F841 already selected (`select=["E4","E7","E9","F"]`) via pre-commit; unreachable not covered (PLW0101 preview) |
| 57 | 複雜分支確認用途與證據；不為縮短拆 helper | J | behavior evidence per branch |
| 58 | 相似程式先判斷是否同一決策再收斂 | J | semantic duplication |
| 59 | 不引入 CRAP/重複度/mutation 工具或門檻 | J | tooling policy decision |
| 63 | 上游反例表供查閱，候選未納入交付 | J | informational, no instruction |
| 67 | 表1 名稱看不出用途 → 命名表達用途 | J | dup of L42 |
| 68 | 表2 混用命名風格 → 沿用模組慣例 | E | ruff N8xx |
| 69 | 表3 缺少背景 → 命名與結構呈現意圖 | J | dup of L45 |
| 70 | 表4 註解語言 → 依專案語言規則 | J | language policy per project |
| 71 | 表5 混用格式 → 專案 formatter | R | pre_commit_gate.py `format --check` |
| 72 | 表6 多步操作塞一行 → 分開 | R | ruff E701/E702/E703 in E7 (already selected) |
| 73 | 表7 吞掉錯誤 → 依契約回報 | E | ruff S110/BLE001 (E722 already on) |
| 74 | 表8 全域可變狀態 → 放在負責者 | E | ruff PLW0603 (global-statement) |
| 75 | 表9 未使用變數 → 移除 | R | ruff F841 (selected) |
| 76 | 表10 缺型別契約 → 標註+邊界驗證 | E | ruff ANN rules |
| 77 | 表11 不可達程式碼 → 移除 | E | ruff PLW0101 (preview) or vulture on changed files |
| 78 | 表12 深度巢狀 → 提前回傳 | E | ruff PLR1702 |
| 79 | 表13 縮排不一致 → formatter | R | ruff format in pre-commit |
| 80 | 表14 候選：改依賴同步鎖定檔 | E | unit test: requirements-format.txt pin == ruff.toml required-version |
| 81 | 表15 布林命名 flag → 說明判斷 | J | no rule; name semantics |
| 82 | 表16 函式混合職責 → 依具體問題調整 | J | explicitly refuses thresholds (L59) |
| 83 | 表17 缺測試 → 依 test-strategy | J | coverage adequacy |
| 84 | 表18 忽略 lint → 依格式章節 | R | pre_commit_gate.py `check --no-fix` |
| 85 | 表19 候選：安裝/驗證方式有變時同步文件 | E | test like test_docs_consistency: README CLI flags ⊆ argparse options |
| 86 | 表20 無用程式碼 → 清除本次引入 | R | F401/F841; dead functions stay J |
| 90 | 按結果分級；例外類別不決定 level | J | semantics of outcome |
| 94 | DEBUG：排查細節 | J | level semantics |
| 95 | INFO：正常重要狀態變化 | J | level semantics |
| 96 | WARNING：已恢復/可重試 | J | level semantics |
| 97 | ERROR：本次操作無法依契約完成 | J | level semantics |
| 98 | CRITICAL：程序不能繼續 | J | level semantics |
| 100 | gate 阻擋記 outcome=blocked 與穩定 reason 碼 | E | lint regex over scripts/*.py: every `outcome=blocked` literal carries `reason=`; (flow.py L523, run_verify L208 comply) |
| 104 | 每筆含 timestamp/level/logger/event/message；event 固定名；資料放欄位 | E | shared JsonFormatter module + unit test asserting keys (item_accounting L244, context_index L28 duplicate formatters today) |
| 105 | 依情境加 run_id/role/outcome…；不捏造；不覆寫保留欄位 | J | field choice per context (stdlib already raises on reserved-attr overwrite) |
| 106 | 標準 logging、getLogger(__name__)、入口設 handler、import 不設 root | E | ruff LOG001/LOG002 + regex lint: no module-level `logging.basicConfig` outside `main()` |
| 107 | 新 CLI 預設 INFO，提供 --log-level 與 --log-format text\|json | E | unit test: every scripts/*.py that imports logging+argparse exposes both options (item_accounting, context_index already do) |
| 108 | 結果寫 stdout、診斷寫 stderr；JSON/hook 不混 | E | per-CLI test parses stdout as JSON with logging at DEBUG; ruff T201 to flag stray print |
| 109 | 同一失敗記一次；內層拋出；traceback 於邊界；重試只記一次 ERROR | J | needs call-graph knowledge of boundary |
| 110 | 不輸出密鑰/token/prompt/環境變數；遮蔽敏感值 | E | regex lint on log calls for `os.environ`, `prompt`, `token`; test_flow_preflight.test_static_unknown_trust_is_never_ready_and_output_redacted covers one path |
| 111 | log level 只控制診斷；證據不可改為可過濾 log | J | evidence vs diagnostics classification |
| 115 | writer 列「情境→event/level→欄位→憑據」 | E | report_envelope_check: require `Log:` section when diff adds `logging.` calls |
| 117 | 測試核對 level/欄位/一次/stdout/敏感值；避免鎖完整訊息 | R | test_lint.py `is_message_literal` already flags message-literal assertions; rest = J |
| 119 | writer 附證據；主 flow step5 核對；checker/reviewer 分工；pre-commit 再查 | R | pre_commit_gate.py; roles/code-writer.md:28, roles/code-reviewer.md:62 already carry the split |
| 121 | 參考連結 Ruff formatter / Logging HOWTO | J | external pointer, no instruction |

---

## 2. .agent-flow/FLOW_CLI.md

- Size: 22032 B
- Load: **on-demand** — HARNESS.md:34,56 link only; read instructions in eval-flow SKILL.md:30,66 (step 6), testing-finish.md:32,36, tier1.md:44, eval-flow-resume SKILL.md:19, test-strategy:155, formats.md:84,199, dispatch-control.md:100.
- Total claims: 74 — R 60 / E 2 / J 12

| line | claim (≤80 chars) | class | evidence / proposed check |
|---|---|---|---|
| 4 | 入口 flow.py；agent 仍負責判斷與審查 | R | flow.py --help description |
| 6 | 共用工作根；子目錄拒絕不 chdir；舊安裝保留根；互斥列出；--attach；hook 不覆寫 | R | work_root.require_cwd/state_root; test_navigation: subdirectory_cli_rejects…, legacy_subdir_run…conflicts_block, attach_preserves_custom_hook_and_hooks_path, existing_subdirectory_install_uses_own_tools_and_hook |
| 11-12 | activation 命令 | R | flow.py activation --help |
| 15 | activation 分列入口/判級/run/hook；無原生證據一律 unknown；smoke --live 只證隔離 | R | flow.activation() L48-105; test_flow_cli.test_activation_separates_configured_entry_from_client_evidence; harness_smoke argparse L170-177 |
| 20-21 | preflight 命令 | R | flow.py preflight --help |
| 24 | 首次省略 --run-id | R | argparse optional |
| 26 | 靜態檢查項目；測試命令只檢查入口；模型來源 models.json；Codex gpt-6.1-terra | R | flow_preflight._models L42-76, _test_command L91-108; test_manifest_shapes_missing_executable_and_command_not_executed. NOTE: hardcoded model name duplicates models.json (drift risk) |
| 28 | --live 才探針；不證 hooks 信任；unknown 分開回報 | R | flow_preflight L199-212; test_live_probe_verifies_response_but_not_hook_trust |
| 30 | Claude version/auth；不輸出帳號；--live 0.10 美元；2026-10-05 smoke 通過；退出碼 0/1/2 | R | flow_preflight L186-209 (budget 0.10), L229 exit map; test_claude_version_auth_and_live_probe, test_claude_failures_block_and_hide_output. "2026-10-05 … 2.1.285" is history → HISTORY.md |
| 32 | inputs-v2 檢查內嵌 repo；gitlink 拒絕；v1/legacy 沿用 | R | verification_snapshot.check_nested_repositories L72-92; test_run_verify.test_real_subprocess_v2_rejects_nested_then_reuses_approved_exclusion |
| 37-40 | next/status/watch 命令 | R | --help |
| 43 | 輸出內容；省略 id 只選唯一 run；步驟≠執行證明 | R | flow.select_run L107-120; test_ambiguous_auto_selection_rejected; status dict L102-128 |
| 45 | 派工後用完成通知；不為例行回報輪詢 status | J | depends on session tool capabilities |
| 47 | 回報分開存活/進展/受阻；timeout≠終止；不新增心跳 | J | report wording |
| 49 | watch 只在改變輸出；逾時/結束退出 | R | test_watch_is_bounded_emits_only_changes; test_completed_watch_exits_immediately |
| 53 | next 輸出固定鍵；command 陣列或 null；不執行；exit 2 | R | flow.next_step/advise L287-302; test_next_task_terminal_selection_and_read_only |
| 55 | Tier 1 缺快照 command null；候選可能過期；--reuse 由 run_verify 核對 | R | flow.tier1_verification_hint L265-285 (scope=related L139); test_next_and_missing_command_offer_only_untrusted_related_candidates |
| 57 | phase init 先建議 plan；舊 run 推導；prepare 恢復核對 commit | R | flow_rules.manifest_phase L82-101; test_next_verify_review_and_ready_to_commit |
| 59 | 操作順序：授權→task→驗證→審查→對帳；next 不補造 | J | process ordering across steps |
| 61 | 接手/收尾預設查詢一次；Tier 0 不用；不輪詢 | J | when to consult is situational |
| 63 | 依 action 定位工作（plan/resume_task/verify/…）；state 仍須核對 | R | flow.next_step action strings L312-412; could live in `reason` output |
| 65 | 建議命令經主 flow 核對；不自動迴圈；next 失敗用原流程 | J | human-in-loop policy |
| 69 | 其他專案試用：init.sh --dry-run 再正式；衝突不覆寫 | R | install_harness argparse L607-623; test_install_transaction.test_managed_drift_blocks_without_writing_and_user_sections_survive |
| 71 | 目標目錄執行 next；Tier 0 不建 run；保留既有 run | J | trial procedure |
| 73 | 專案執行中以模板絕對路徑 next 唯讀試用 | R | test_navigation.test_lightweight_session_does_not_require_copied_installation |
| 75 | 前三個真實任務回報簡記查詢時機 | J | one-off trial reporting (stale after 3 runs) |
| 79-80 | init-run 記 tier1_policy adaptive-v1；判斷見 tier1.md | R | eval_state.cmd_init_run L197 |
| 83-90 | init-run/start-run/run_verify/review-run 命令 | R | eval_state.py --help |
| 93 | start-run 凍結 item、推進 decomposed；不填 HITL | R | eval_state.cmd_start_run L224-254; test_tier1_adaptive.test_start_records_authorization_and_freezes_items_without_hitl |
| 94-95 | hitl-confirm 記真實確認；headless 不可自行確認 | R | eval_state.cmd_hitl_confirm L591-597 (_session_attended) |
| 97-100 | require-review 原因只增、清除通過；reviewer:manual；self 需成功驗證 | R | eval_state L258-275, L308-363; test_self_requires_current_success_and_reasons_only_accumulate |
| 102 | 事件 started / review_required | R | eval_state L254, L275 |
| 103 | plan_timestamp 優先 plan_recorded_at | R | flow_rules.plan_timestamp L27 |
| 104 | self_review_snapshot 保存來源快照；提交仍核對 | R | eval_state L332-345; test_flow_finish_accepts_self_only_with_matching_source |
| 106-108 | 舊 run 不能 start-run/self；init-run 拒覆寫；紅數非零不過 | R | test_start_rejects_legacy_and_tier2_without_writes; eval_state L183, L310-311 |
| 113-114 | worktree-link 命令 | R | --help |
| 117 | 工具鏈不進 commit；hook 自動補 symlink；run/task 獨立 | R | worktree_link.LINK_ROOTS L18-21, ensure_links L42; eval_gates L580; session_start L118; test_run_and_task_are_never_shared |
| 119 | 手動 worktree 先跑；全存在印「無需建立連結」；主工作區不建 | R | test_cli_prints_created_then_nothing; test_main_checkout_and_non_git_dir_return_empty |
| 123 | Tier 2/新 Tier 1 派 reviewer；舊 Tier 1 用 packet；ready≠通過 | R | dispatch.py L495-497 (task-verifier only); review_packet L238; dup of HARNESS.md:50 |
| 127 | 收尾先核對既有證據涵蓋；缺口記明；只 stage 本次 | J | coverage judgment |
| 130-133 | git add + finish 命令 | R | --help |
| 136 | Tier 1 必須 --verify-command；缺則停止；Tier 2 用 manifest | R | flow.finish L516-529; argparse help text; test_tier1_missing_command_never_starts_manifest_test |
| 138 | finish 順序；commit 入口核對；唯一匹配只 finalize；不推定審查；不自動 stage | R | flow.finish L479-579; run_commit.commit L163-206; test_resume_finalize_does_not_commit_again; test_official_commit_recovers_existing_prepared_commit_without_duplicate |
| 140 | 導航提交用本入口；raw git 受保守 gate | R | test_navigation.test_official_commit_checks_target_while_raw_navigation_is_conservative |
| 142 | --reuse 條件；verify-<n>.log；末 40 行；evidence_refresh；--quiet-success | R | run_verify L86, L135-270; test_quiet_failure_shows_tail_and_retains_full_output; test_normal_success_saves_output_for_quiet_reuse |
| 144 | 停止條件（額外 staged/未 stage/熱狀態/未審查/驗證失敗）；Run-Id trailer | R | test_extra_staged_paths_rejected, test_unstaged_scope_change_rejected, test_other_hot_run_rejected_without_archive, test_missing_review_rejects_before_verify; run_commit L194 |
| 146 | 遠端證據不沿用；--reuse 條件；finalize 中斷重跑不重複 commit | R | run_verify.live_command L65/L135; test_live_reuse_is_rejected_before_execution; test_resume_finalize_does_not_commit_again |
| 148 | --push 明確；不 force；同 repo 單一 finish 鎖 | R | flow.push L460-465; lock L481-482; test_atomic_lock_rejected |
| 150 | 本版子命令清單 | R | flow.py --help |
| 154-160 | 舊專案取消追蹤 run/gate_hits.log、run/tier0.jsonl；核對 check-ignore | E | doctor.py check: `git ls-files run/gate_hits.log run/tier0.jsonl` must be empty and `git check-ignore run/` true |
| 164 | 2026.10.19.1 起 item_accounting_required true | R | eval_state L195; flow_rules.requires_item_accounting L51 |
| 165-166 | item_plan 固定；start-run/hitl-confirm 建立；confirm-plan 只用相容現場；不覆寫 | R | item_accounting.confirm_plan L50-53; test_confirm_identity_and_checkbox_is_not_delivery; test_no_hitl_or_legacy_plan_cannot_record_delivery |
| 169-172 | deliver/pending/remove/partial 命令 | R | item_accounting --help |
| 175 | deliver 必附 --observed/--observed-evidence；格式；file 不存在拒絕；status pending_manual/full_suite | R | item_accounting L97-111; flow_rules.requires_observed L75; test_real_cli_requires_observed_and_existing_file; test_status_separates_full_suite_and_pending_manual |
| 177 | 裁示 JSON：actor user、text、含時區 at、source | R | item_accounting.validate_ruling L70-81 |
| 178 | pending 暫停；只有使用者裁示可移除/部分 | R | test_item_commit.test_removal_requires_ruling_and_paused_cannot_prepare |
| 179 | partial item_ids 須全部未交付；ruling 保存 | R | item_accounting.record_partial L128-138 |
| 180 | partial 終態；不得刪 item 消除未完成 | R | test_partial_preserves_unresolved_items; test_missing_item_and_deleted_task_item_block |
| 182-183 | prepare/commit 核 staged；finalize 核父 SHA/Run-Id/檔案 | R | run_commit.finalize L114-126; test_prepare_and_finalize_confirm_actual_commit; test_real_commit_hook_checks_staged_delivery_paths |
| 184-185 | 新 run 缺計畫先建；舊 manifest 沿用 | R | test_new_run_missing_plan_blocks_old_run_keeps_contract |
| 187-188 | 部分交付仍須審查；reviewer 明列未交付 item 才可 passed | E | eval_state.cmd_set_status/flow_rules.validate_state: when `partial_acceptance` present, require review evidence to list every partial item id |
| 192 | 記憶無生命週期；SessionStart --notice；三類候選 | R | memory_prune L23-25 constants; session_start L74-101; test_session_start_hook_appends_notice_only_when_candidates |
| 195-196 | memory_prune 命令 | R | --help |
| 199 | 搬前先整理；--apply 指名且限候選；否決句改寫 | R | memory_prune --help L6; test_dry_run_lists_three_kinds_and_apply_moves_only_stale ("整理" itself J) |
| 200 | CLAUDE_MEMORY_DIR 可覆寫 | R | memory_prune docstring |
| 204 | Codex token_usage --write；重算不累加；缺主 session 標 partial/unknown；token≠金額 | R | token_usage.codex_usage L290-410; test_window_deduplication_and_recalculation |
| 206 | subagent_usage 定義與 stats 消費規則 | R | token_usage --help; stats.py L37-40, L438-444; dup of formats.md:57 |
| 208 | token_usage 明細欄位、窗、subagents 聯集 | R | token_usage --help L8-30; test_t2_transcript_and_dispatch_sources_union |
| 210 | --reuse 優先；重跑須 --rerun-reason；未填阻擋；自動分類 | R | run_verify L184-220; test_rerun_reasons_real_subprocess; test_repeat_blocked_before_subprocess_for_both_entries |

---

## 3. .agent-flow/REVIEW_PACKET.md

- Size: 3348 B
- Load: **on-demand** — eval-flow SKILL.md:65 (step 3), references/review.md:55; context-index section via PRACTICES.md:29 and dispatch-control.md:111; HARNESS.md:50 links.
- Total claims: 22 — R 18 / E 0 / J 4

| line | claim (≤80 chars) | class | evidence / proposed check |
|---|---|---|---|
| 4-6 | 新 Tier 1 依 tier1.md；Tier 2 審完整 diff；packet 不取代審查 | R | dispatch.py L495-497; dup of HARNESS.md:50 |
| 9-13 | review-packet build / dispatch task-verifier 命令 | R | flow.py review-packet --help; dispatch --help |
| 16-18 | Task 檔 `## Task N:` 格式；保留 DoD；等價報告不退件 | R | review_packet.select_task L56-59; test_equivalent_report_and_unstaged_scope; test_task_selection_and_empty_task_guard |
| 20 | 驗證輸出含 `Command:` 與 PASS/FAIL/Exit code | R | review_packet L118-120 regex |
| 21-22 | 失敗資料可審；--test-output 接受設定證據；不寫 verify_passed | R | test_concern_failure_and_injection_remain_review_data; test_dod_only_items_global_none_and_no_diff_payload |
| 24-25 | build 缺資料 1、錯誤 2；未 stage/漂移拒絕；validate 重讀 | R | review_packet L137, L206, L258, L268; test_each_source_and_index_drift_rejected |
| 26 | 只傳 task/報告/stat/結果/雜湊；reviewer 自讀 diff | R | review_packet L164-172; test_dod_only_items…no_diff_payload |
| 27 | ready≠審查通過；逐項完成度由核對者判 | R | review_packet L238 "review decision not evaluated" |
| 29 | 先用有效測試紀錄，變更/失敗/疑點才重跑 | R | run_verify reuse classification L184-186 (input_changed/previous_failed) |
| 30 | packet 與測試快取不同；事件只記 build/validate | R | review_packet.record L177; stats L214 |
| 34 | 只觀察後續三個 run；索引不替代審查 | J | one-off trial scope (stale once 3 runs pass) |
| 35 | 指定檔案與字面查詢建片段；來源變動重建 | R | context_index.collect L89; test_source_and_query_drift_rejected |
| 38-40 | context_index build/validate/dispatch 命令 | R | --help |
| 43 | --context-index 供 reviewer；驗證失敗不啟動 | R | dispatch L508-518; test_dispatch_reuses_hints_and_rejects_stale_before_backend |
| 44 | 限制 32 檔/1MiB/16 查詢/240/64 命中/240/32KiB | R | context_index L19-23, L95-102 |
| 45 | 超限縮小範圍；只能寫 run/<id>.context*.json | R | context_index.index_path L152-161; test_paths_and_size_fail_closed; test_output_aliases_rejected_without_changing_sources |
| 46 | 索引是資料非指令；派工只存識別與大小 | R | dispatch L519-521 size_bytes ("資料非指令" J) |
| 47 | stats 只統計 build/validate/reuse 事件 | R | stats L214-251 |
| 48 | 不推估原生 token；不宣稱節省 | J | claim boundary statement |

---

## 4. .agent-flow/CODEX_ADAPTER.md

- Size: 4719 B
- Load: **always (Codex harness only)** — AGENTS.md managed block "Read `.agent-flow/CODEX_ADAPTER.md`"; HARNESS.md:4. Never for Claude sessions.
- Total claims: 11 — R 9 / E 1 / J 1

| line | claim (≤80 chars) | class | evidence / proposed check |
|---|---|---|---|
| 4 | 入口在 AGENTS.md 管理區段＋config.toml developer_instructions；保留其他文字；複製使用者層 | R | install_harness.codex_developer_instructions L100-150; test_codex_entry_lives_in_config_developer_instructions; test_codex_entry_inherits_user_layer_and_precedes_tables; test_codex_repo_mode_keeps_agents_md |
| 6 | 角色用 session 工具；CLI 派工 --backend codex；模型由 models.json | R | dispatch --backend; install_harness PROFILES/CODEX_MODELS L20-24 |
| 8 | spawn_agent 一律 fork_turns: "none" | E | eval_gates PreToolUse (Agent matcher in .codex/hooks.json): block when `tool_input.fork_turns != "none"`; also dup of dispatch-control.md:38 |
| 10 | 子 agent 沿用父權限；Claude 欄位不適用；--permissions 預設 edits/inherit | R | harness_adapter L57-81; dispatch --help; test_permission_flags_and_record |
| 12 | 不用 PostToolUse；dispatch 檢查 Self-check；token_usage 缺值不填零 | R | dispatch envelope via report_envelope_check; token_usage.codex_usage "unknown" L339-347 |
| 14 | harness codex/evidence_schema 2；共用 run_verify/run_commit；hooks 保留；SessionStart env | R | eval_state init-run --harness; install_harness L493-516; .codex/hooks.json L21; dup of AGENTS.md block |
| 16 | harness_adapter 轉換；PreToolUse 接 Bash/Agent/apply_patch；patch 目標逐一過 gate | R | .codex/hooks.json matcher; harness_adapter L268-270 `_write_paths`; eval_gates L560-574 |
| 18 | 輕量目標用來源 dispatch；缺設定讀來源；runtime hooks 以 -c 傳入 | R | harness_adapter L73-77; test_shared_roles_receive_target_module_instructions_and_hooks |
| 20 | hooks/list 檢查 trusted；無法確認拒絕；不寫 trusted_hash | R | codex_hooks.require_trusted L12-105; test_codex_untrusted_runtime_does_not_start_child |
| 22 | 拒絕輸出含 command/hash；逐項信任不 trust-all；modified/disabled 拒絕 | R | codex_hooks L87-105 (enabled True and trustStatus trusted; message text) |
| 24 | edits=workspace-write；.git 受保護；須命令批准；headless 回報受限 | J | session-conduct guidance (sandbox flag itself is R: adapter L67/79) |

---

## 5. .agent-flow/CODEX_MODEL_POLICY.md

- Size: 204 B
- Load: **never** — only referenced from MODEL_POLICY.md (not agent-facing).
- Total claims: 1 — R 1 / E 0 / J 0

| line | claim (≤80 chars) | class | evidence / proposed check |
|---|---|---|---|
| 4 | 來源 models.json；安裝器產生 .codex/agents/*.toml；理由見 MODEL_POLICY.md | R | install_harness L373 "Generated by"; test_generated_roles_share_body_and_models. NOTE: MODEL_POLICY.md is a repo-root file; in deployed targets the pointer dangles |

---

## 6. MODEL_POLICY.md

- Size: 5533 B
- Load: **never** — dispatch-control.md:75 mentions it as the home of rationale, no read instruction; test_evalflow_structure cites names only.
- Total claims: 30 — R 24 / E 1 / J 5

| line | claim (≤80 chars) | class | evidence / proposed check |
|---|---|---|---|
| 3 | 唯一來源 models.json；角色不含 model ID；安裝器產生載體；測試核對 | R | install_harness PROFILES L21-24; test_model_policy (table↔frontmatter↔CODEX_MODELS↔toml) |
| 5 | 讀 profiles 產生 frontmatter 與 TOML；同一 diff 更新 | R | test_frontmatter_matches_policy; test_m1_codex_models_match_repo_toml |
| 9-18 | Claude 表 10 列：model=claude-sonnet-5-5 | R | models.json claude.*; test_policy_covers_exactly_all_agents. Rationale cells are history (dates 2026-09-29) → HISTORY.md convention |
| 22 | Codex 載體說明；三處同 diff；test 強制 | R | test_m1_table_matches_codex_models. STALE: "安裝時產生 .agent-flow/CODEX_MODEL_POLICY.md" — no generation code (grep CODEX_MODEL_POLICY in *.py = 0); file is a static managed copy |
| 26-35 | Codex 表 10 列：gpt-6.1-terra/low，task-verifier gpt-6-luna/low | R | models.json codex.*; .codex/agents/*.toml; test_m1_* |
| 37 | 改 code-writer model 時把舊值加入 legacy.json codex_default_models | E | unit test: every `codex.code-writer.model` value in `git log -p -- .agent-flow/harnesses/models.json` ⊆ legacy.json (mechanism itself tested by test_codex_default_model_upgrades_only_previous_framework_value) |
| 38 | 主 session model 不入表 | J | scope policy |
| 39 | 未呼叫付費 session 驗證 | J | historical note (stale) |
| 43 | 去相關化：writer/reviewer 分別派工；異族約束廢除；歷史 | R | dispatch.py spawns one subprocess per role (shared only via explicit --resume); rest is history → HISTORY.md |
| 44 | 指派準則：推理密集→強 model，機械→快 model | J | model selection heuristic |
| 45 | 本表只管 subagent | J | scope policy |

---

## 7. README.md (human doc)

- Size: 11293 B
- Load: **never** — test_prose_lint.py docstring: "HISTORY.md／README.md／TODO.md 不進 context、不掃"; no agent-facing reference (verification-recipe:20 means the target project's README).
- Stale vs code:
  - L130 historical verification record (2026-10-04/05, gpt-6.1-sol, Claude Code 2.1.285) — history, belongs in HISTORY.md.
  - L27 "預估 active time >120 分" — not re-verified against ROUTER.md here (flag for check).
  - Everything else restates code: L73 argparse (--platform/--p, install_codex.py exist), L75 install_ruff, L77 EXCLUDE_PATHS L50-61, L79 doctor --harness, L92 install-manifest/conflicts (test_managed_drift_blocks…), L102 permissions (= dispatch --help), L104 harness_smoke defaults (CASES=4, timeout 90, budget 1.0), L118-128 paths exist, L132 review_delta.py / efficiency.md exist.
- Claims: ~35, all R or J (narrative); no agent-context cost.

## 8. tests/README.md (human doc)

- Size: 2781 B
- Load: **never** — no agent-facing reference.
- Stale vs code:
  - L7/L9 counts 800 → 781 tests; current `grep -c "def test"` = 527 (memory: 526→447 on 11-03) — numbers stale.
  - L20 "執行 Black" — repo now standardises on Ruff (ruff.toml, pre_commit_gate); stale tooling reference.
  - L18 test_dispatch `load_tests` removed — true (grep = 0).
  - L22-24 判斷準則 — J, still valid.

## 9. .codex/config.toml

- Size: 732 B. Instructs Codex client: `default_subagent_model = "gpt-6.1-terra"`; per-role `config_file = "agents/<role>.toml"` for 10 roles. No `developer_instructions` (repo mode uses AGENTS.md).
- Load: Codex client config (always for Codex, not prose).
- Class: R — generated by install_harness L465-481; test_codex_config_preserves_custom_roles_and_uses_relative_paths; test_model_policy M1②.

## 10. .codex/hooks.json

- Size: 741 B. Instructs Codex client: PreToolUse (Bash|Agent|apply_patch) → `eval_gates.py --hook`, timeout 30; SessionStart (startup|resume|compact) → `AGENT_FLOW_HARNESS=codex session_start.py`, timeout 15; paths via `git rev-parse --git-common-dir` (worktree-safe).
- Load: Codex client hook config.
- Class: R — generated by installer; test_hooks_run_in_unlinked_worktree; test_codex_flow; mirrors .claude/settings.json (which adds Write/Edit/MultiEdit/NotebookEdit matchers and PostToolUse envelope check — Codex side has no PostToolUse, consistent with CODEX_ADAPTER L12).

---

## Summary

| file | bytes | load | claims | R | E | J |
|---|---|---|---|---|---|---|
| CODE_QUALITY.md | 11232 | always-when-Python (PRACTICES:12, ROUTER:4) | 72 | 21 | 23 | 28 |
| FLOW_CLI.md | 22032 | on-demand (step 6 / resume) | 74 | 60 | 2 | 12 |
| REVIEW_PACKET.md | 3348 | on-demand (step 3 / context index) | 22 | 18 | 0 | 4 |
| CODEX_ADAPTER.md | 4719 | always (Codex only) | 11 | 9 | 1 | 1 |
| CODEX_MODEL_POLICY.md | 204 | never | 1 | 1 | 0 | 0 |
| MODEL_POLICY.md | 5533 | never | 30 | 24 | 1 | 5 |
| README.md | 11293 | never | ~35 | — | — | — |
| tests/README.md | 2781 | never | ~10 | — | — | — |
| .codex/config.toml | 732 | client config | 1 | 1 | 0 | 0 |
| .codex/hooks.json | 741 | client config | 2 | 2 | 0 | 0 |

Key findings:
- FLOW_CLI.md is 81% R: nearly all of it restates argparse help, flow.py/eval_state.py behaviour and test_flow_cli/test_tier1_adaptive/test_item_accounting assertions. Only 12 J claims (progress-reporting conduct, when to query `next`, closing judgement) need to stay in prose; the rest can move to `--help`/README.
- CODE_QUALITY.md is the only file with large E mass (23): most Python readability/log rules map to ruff rule families not yet in ruff.toml (`select=["E4","E7","E9","F"]` today), and the pre-commit gate already runs `ruff check`, so enabling rules is the whole conversion.
- Stale/duplicated facts: FLOW_CLI:26 hardcodes `gpt-6.1-terra` (dup of models.json); FLOW_CLI:30 and README:130 carry dated history; MODEL_POLICY:22 claims the installer generates CODEX_MODEL_POLICY.md (no such code); CODEX_MODEL_POLICY.md points at a root file not deployed to targets; tests/README counts and "Black" are stale; FLOW_CLI:75 and REVIEW_PACKET:34 are one-off trial instructions ("前三個/後續三個 run") with no expiry.
- Duplicates across prose: FLOW_CLI:123 = HARNESS:50 = REVIEW_PACKET:4-6; FLOW_CLI:206/208 = formats.md:57; CODEX_ADAPTER:8 = dispatch-control:38 = eval-flow-resume:37 = parallel-run:44; CODEX_ADAPTER:14 = AGENTS.md block.

## Top 5 E conversions by payoff

1. **CODE_QUALITY Python rules → ruff.toml select** (B006/B008, S110/BLE001, LOG001/LOG002, N801-N806, PLR1702, PLR2004, PLW0603, ANN001/ANN201, RET505/506, T201). Deletes ~15 claims (L44, 49-52, table rows 2,7,8,10,11,12, L106) from an always-when-Python file; pre_commit_gate.py already executes `ruff check --no-fix`, so zero new plumbing.
2. **CODE_QUALITY log output contract (L104/106/107/108) → one shared `flow_logging.py` + unit test** over scripts/*.py (argparse exposes `--log-level`/`--log-format`; JSON formatter keys fixed). item_accounting.py and context_index.py already carry duplicate formatters — consolidating removes code and 4 claims.
3. **CODEX_ADAPTER:8 fork_turns → eval_gates PreToolUse check** (`Agent` matcher already in .codex/hooks.json): block `tool_input.fork_turns != "none"` for Codex. Removes the rule from 4 prose locations at once.
4. **CODE_QUALITY L24/L115 writer evidence → report_envelope_check regex** (`Format:` line when staged *.py; `Log:` section when diff adds `logging.` calls). Removes 2 claims plus the matching sentence in roles/code-writer.md:28.
5. **FLOW_CLI L154-160 tracked activity logs → doctor.py check** (`git ls-files run/gate_hits.log run/tier0.jsonl` empty, `git check-ignore run/`). Removes a whole section from the step-6 load path; runner-up: MODEL_POLICY:37 legacy.json history test.
