# eval-flow skill 逐條審計（R／E／J）

範圍：`skills/eval-flow/SKILL.md` ＋ `skills/eval-flow/references/*.md`（12 檔）。
分類：R＝code／test 已強制（可刪）；E＝可機械強制但尚未（轉換後可刪）；J＝不可機械判定。
證據均以 grep／讀碼核對（`.agent-flow/scripts/*.py`、`tests/*.py`）。line 欄可為範圍或同行拆句（a／b／c）。

縮寫：EG＝eval_gates.py、FR＝flow_rules.py、ES＝eval_state.py、RV＝run_verify.py、RC＝run_commit.py、RE＝run_evidence.py、DP＝dispatch.py、IA＝item_accounting.py、TB＝test_baseline.py、CMG＝commit_message_gate.py、REC＝report_envelope_check.py、T=tests/。

---

## skills/eval-flow/SKILL.md
bytes 9432 ｜ claims 46 ｜ R 15 ／ E 17 ／ J 14

| line | claim (≤80) | class | evidence / proposed check |
|---|---|---|---|
| 3 | description：Tier 1／2 時載入；Tier 0 不適用 | J | Router 分級是人／模型判斷 |
| 7a | 開始階段前完整讀取必讀文件；只載目前階段 | E | PreToolUse 記錄 Read 事件到 events.jsonl；dispatch／git add 前 gate 要求該階段 reference 已 Read |
| 7b | 已讀且 context 仍在沿用；遺失才重載 | J | context 遺失不可觀測 |
| 7c | 標 R-NNN 規則修改前讀 RETRO 條目 | J | 是否重開失敗需理解 |
| 7d | 寫流程文件查 glossary；執行 run 不需載入 | R | T/test_prose_lint.py `banned_variants()` 讀 glossary 禁用變體 lint |
| 10 | 使用者明示 full-send 時讀 decision-readiness | J | 偵測明示委託是語意判斷 |
| 14a | 新 manifest 記 harness 與 evidence_schema: 2 | R | ES `cmd_init_run` 寫 `harness`、`evidence_schema: 2`；`--harness` required choices |
| 14b | adaptive 讀 tier1.md；Tier 2 讀 HARNESS.md；產碼才讀 PRACTICES | E | 同 7a 的 Read 事件 gate |
| 14c | 派工輸入含目標、背景、限制與完成條件 | E | DP lint prompt 檔含「目標／範圍／驗收／約束」四標題 |
| 18 | Tier 1 初始化前讀 tier1.md | E | 同 7a |
| 19 | Tier 2 讀 tier2-prep；前置與 HITL gate 後進循環 | R | EG `AGENT_MIN_PHASE[code-writer]=decomposed`＋`_check_write_at_root`；ES hitl-confirm 推 phase |
| 20 | 特殊路徑前讀 rare-paths | E | 同 7a |
| 24 | 進場 git status；歸屬明確才繼續；衝突才問；記 dirty_tree_ruling | J | 既有變更歸屬需理解 |
| 26a | 先跑 preflight；manifest 存在才 --run-id；未知不當通過 | E | ES init-run／cmd_init 要求 events 有 preflight 記錄；flow_preflight 已回 readiness |
| 26b | 新 Tier 1 命令依 tier1.md；Tier 2 才讀格式節 | E | 同 7a |
| 30 | 接手／收尾預設查 flow.py next 一次；可省略 | J | 「已有有效判斷」不可觀測 |
| 34 | 寫 code 前讀 tier1.md | E | 同 7a |
| 38 | 前置前讀 tier2-prep；模型由 agent 定義承載 | R | T/test_model_policy.py frontmatter↔MODEL_POLICY；DP MODELS_PATH |
| 40 | 依序前置；HITL 未過不可進循環 | R | EG `check_task_gate` phase≥decomposed；`WRITE_TOOLS` gate |
| 44 | 循環適用 Tier 2 與舊 Tier 1；adaptive 按需讀 | J | 「採用對應操作」需判斷 |
| 46 | 第二根因先依 test-strategy 處置 | J | 根因辨識 |
| 48 | 升級逃生門：🔴／歧義／未知影響→停止、補規格、補派、重拆 | J | 風險與歧義辨識 |
| 50 | checklist 複製進回報逐步打勾 | E | flow finish 或 PostToolUse 檢查最終回報含 7 行 checklist |
| 53-59 | checklist step 1–7 與 gate 名 | R | T/test_evalflow_structure.py `test_checklist_matches_step_headings` |
| 64-66 | step→必讀文件對照表 | R | T/test_evalflow_structure.py `stage_references` 須涵蓋 1–7 |
| 68a | 不可因導覽跳過知識前置、審查、引文核實、升級、上限、step 5、commit gate | R | T/test_evalflow_structure.py `test_safety_rules_have_one_reachable_source` |
| 68b | 寫的人≠審的人；ready／快取≠通過 | E | DP 拒絕 reviewer `--resume` 等於 writer session（dispatch.jsonl 可查） |
| 72 | 派工前讀 dispatch-control 兩節；session 依該文件 | E | 同 7a |
| 74a | 修正 session 有效沿用；無效建新並記原因交接 | J | session 有效性需判斷 |
| 74b | 契約、教訓、約束原文放 prompt 硬性約束區 | E | retro 已由 DP `retro_prefix` 做（R）；契約原文：DP lint prompt 含 task 檔 `契約:` 行 |
| 76 | 五種工程方法依問題選用 | J | 問題型態辨識 |
| 80 | 模型唯一來源 models.json；不共用 ID | R | T/test_model_policy.py；DP `MODELS_PATH` |
| 84 | 不推定 auto-mode；背景執行不略過 HITL | R | ES `cmd_hitl_confirm` 依 `CLAUDE_CODE_SESSION_ATTENDED` 擋 headless |
| 88a | 每句進度宣稱附憑據；無憑據視為未發生 | J | 宣稱↔憑據對應需閱讀 |
| 88b | sabotage／mutation 先實跑再寫；未跑只能寫待跑 | E | 回報 lint：驗證句須引用 RV `output_file` 路徑 |
| 92a | Tier 2／舊 run 讀 formats；派工讀 dispatch-control | E | 同 7a |
| 92b | 一律用 eval_state.py helper，不手動 Edit | E | 新增 `init-manifest` 子命令後，把 `eval_state.json`／`run/*.json` 移出 EG `WRITE_GATE_EXEMPT` |
| 92c | 首輪 set-review／checked-by 按規則記錄；不由資料包自填 | R | ES `cmd_set_review` 驗值；review_packet 不寫 state |
| 96 | 遭攔截讀 gates.md；不用快取／資料包繞過證據 | R | EG `block()` 附 `SKILL_HINT`；RV reuse 須快照相符 |
| 100 | 修正重審／--reuse 讀 efficiency；首輪完整；過期不重用 | R | review_delta `diff` 失效→full；RV `reusable` 條件 |
| 104 | 中斷用 eval-flow-resume；對賬；ready_to_commit 核對 commit 後 finalize | R | flow.py `next_step` ready_to_commit→`matching_commit`→finalize；RC `finalize` |
| 108 | 以下情況才讀 rare-paths | E | 同 7a |
| 112 | 判 Tier B 時讀 rare-paths | J | Tier B 判定 |
| 116 | 使用者宣告緊急時讀 hotfix | J | 緊急宣告辨識 |
| 120 | 併發／插單前讀隔離規則 | R | EG `check_other_runs` 擋第二個 run |
| 124 | 符合門檻讀 fan-out；不用背景旗標代替 worktree | E | script 解析 task 檔 `[P]` 與 `~N行` 判門檻 |

## skills/eval-flow/references/tier1.md
bytes 6638 ｜ claims 35 ｜ R 18 ／ E 2 ／ J 15

| line | claim (≤80) | class | evidence / proposed check |
|---|---|---|---|
| 5-6 | adaptive-v1 走本節；舊 run 走末節；Tier 2 完整路徑 | R | FR `adaptive_tier1`；ES start-run 拒非 adaptive（T/test_tier1_adaptive `test_start_rejects_legacy_and_tier2`） |
| 8-10 | 命令從專案根目錄執行；特殊情況才讀專門文件 | R | work_root `require_cwd` 非工作根即拒 |
| 14 | 建 task 前讀 decision-readiness；只補缺口 | J | 缺口辨識 |
| 15-17 | HITL 僅限業務事實／偏好／授權／不可還原／多解讀；邊界走 Tier 2 | J | 提問必要性判斷 |
| 18-19a | 獨立審查條件：驗證不涵蓋／影響不明／具名疑點／使用者要求 | J | 涵蓋度判斷 |
| 19-20b | require-review --reason 記錄；直接派 reviewer；原因只增不減 | R | ES `cmd_require_review` 累加並清 verify_passed；`review-run` 有 reasons 拒非 reviewer: |
| 21-22 | 自查條件；自查≠獨立審查；欄位齊全≠滿足 | J | 需求是否滿足 |
| 23 | 具體疑點選方法；具名設計疑點交未參與者 | J | 疑點辨識 |
| 25a | git status 確認範圍；歸屬不明才問 | J | 同 SKILL 24 |
| 25b | preflight；hook_trust unknown 語義 | R | flow_preflight 固定 add `hook_trust unknown`；readiness |
| 25c | init-run 命令與必填參數 | R | ES argparse required：--run-id/--harness/--spec-inline/--tier-rationale/--test-command |
| 26a | 每 run 獨立 task 檔；路徑未被其他 run 使用 | E | ES init-run 掃 run/*.json `task_file` 重複即拒 |
| 26b | 不建 eval_state.json | R | ES init-run 不建；EG Tier 1 分支以無 eval_state 為前提 |
| 27 | intent gate：spec_path／spec_inline 至少一 | R | ES init-run `--spec-inline` 非空；FR `validate_manifest_basic` |
| 28 | 直建 task 檔記範圍與 DoD；引用不重述 | J | DoD 品質 |
| 29 | ≤2 tasks、≤8 items、每 task ≤5 items | E | IA `parse_items` 於 confirm_plan 檢查計數 |
| 30 | 既有測試足夠沿用；移除測試分流 | J | 測試足夠性 |
| 31-32 | start-run 記 plan_recorded_at／authorization、凍結 items、推 decomposed | R | ES `cmd_start_run` |
| 33-34 | 不填 hitl_confirmed_at；需 HITL 用 hitl-confirm；headless 不得確認 | R | ES start-run 不寫 hitl_confirmed_at；`cmd_hitl_confirm` ATTENDED 擋 |
| 35-36 | 直寫或委派判斷；委派投放契約與知識前置；範圍明列 | J | 乾淨 context 需求判斷 |
| 37a | 直寫守 CODE_QUALITY；資料接入先核對 | J | 品質判讀（ruff 僅格式） |
| 37b-38 | executor_notes 可記理由，不產空白說明 | J | 選填、無消費端 |
| 39a | 先依 test-strategy 核對版本、範圍、gate；沿用有效證據 | R | RE `validate_evidence_snapshot`；RV reuse 快照 |
| 39b-40a | 只 stage 本次檔案；run_verify 記實際結果 | R | RC `scope_check` staged==scope；RV 寫欄 |
| 40b | deliver 命令；憑據三選一；observed 兩級 | R | IA `EVIDENCE_RE`、`OBSERVED_EVIDENCE_RE`、file: 存在 |
| 40c | 完成勾選後記結論；記錄後不得改 task 檔；有變更重檢 | R | RE `review_contract_snapshot` 綁 task_file digest；IA `validate_plan` items 凍結 |
| 40d | flow.py finish 命令；--verify-command 不可省略 | R | flow.py finish Tier 1 `verify_command_required` |
| 40e | 命令選擇依 FLOW_CLI | J | 驗證命令適用性 |
| 41-42 | review-run self 命令；須有效成功驗證且無原因；變更後不可沿用 | R | FR `validate_self_review`；RE `validate_review` 綁定比對 |
| 43 | 自查不跳過測試／偽造／覆蓋／擴張授權 | J | 意圖性條款 |
| 44 | finish 前查 next 一次；可省略 | J | 同 SKILL 30 |
| 48-49 | 舊 run 輕量 HITL；hitl-confirm 推進；四欄記 manifest | R | ES hitl-confirm；RE `check_manifest` Tier 1 分支 `validate_credentials` |
| 50-51 | 舊 run 依循環 1–7；邊界直派；review-run 不得 self | R | FR `validate_credentials` 非 adaptive 拒 self |
| 52 | 同一連貫變更合併審查；session 依 dispatch-control | J | 連貫性判斷 |
| 53 | 不以新政策補造舊紀錄 | R | IA `confirm_plan`「舊 run 不補造」；hitl-confirm 拒覆寫 |

## skills/eval-flow/references/tier2-prep.md
bytes 6713 ｜ claims 26 ｜ R 10 ／ E 6 ／ J 10

| line | claim (≤80) | class | evidence / proposed check |
|---|---|---|---|
| 1 | 由 SKILL 載入；四前置住本檔 | R | T/test_evalflow_structure `REFERENCED_ANCHORS` 前置 0／1／HITL gate |
| 7 | 先完成進場檢查 | J | 同 SKILL 24 |
| 8 | 接收 Spec | J | 來源辨識 |
| 9 | 讀 decision-readiness 核對；可查事實先調查 | J | 事實可查性 |
| 10 | 事實句附來源；寫不出標［假設］ | J | 何句為事實陳述需理解 |
| 11 | run_id 格式 YYYY-MM-DD-slug | E | ES `checked_manifest_path` regex 加日期前綴（retro_select 已有 `RUNID_SEGMENT_RE`） |
| 12-17 | 建 manifest 欄位 run_id／created_at／spec_path／null／init／in_progress | E | 新增 ES `init-manifest` 子命令（比照 init-run） |
| 18 | 建 eval_state.json run_id＋空 sub_tasks | R | ES `cmd_init` |
| 19 | spec_path 未寫不進前置 1 | R | EG `check_task_gate` intent gate 擋 task-decomposer |
| 20 | 用 eval_state.run_id 定位 manifest；不重組 | R | EG／RV／DP `resolve_run_id` 皆讀 eval_state.run_id |
| 24 | 分拆前完成理解、設計、影響分析寫入 Spec；不固定派角色 | J | 調查充分性 |
| 28 | analyzers 由具名問題觸發，非預設 | J | 問題存在性 |
| 30 | 觸發條件＝具名問題；只點名不合格 | E | DP 對 analyzer 角色 lint prompt 含「問題：」行 |
| 31 | 答案寫 Spec；不產報告；不回寫欄；不改 phase | R | EG 無 usage_report_path 依賴；無 script 寫該欄 |
| 32 | hook 對兩者放行於 init | R | EG `AGENT_MIN_PHASE` |
| 33 | 循環中可再觸發；附問題原文 | E | 同 30 |
| 35 | 無前置風險分析；邊界安全由 step 3 承擔 | J | 風險接受聲明 |
| 39a | ≤2 tasks ≤8 items 直建；超過派 decomposer | E | script 解析 task 檔計數 |
| 39b | Spec 含作廢清單時先跑 test_baseline related 附 prompt | E | DP 對 task-decomposer lint prompt 含 related 輸出 |
| 39c | decomposer 寫 task 檔、回寫 task_file、自檢 | R | EG code-writer gate 要 task_file 非空 |
| 40 | 計畫單一來源；task 不重述 Spec | J | 重述辨識 |
| 41 | 一 task 一筆 sub_tasks；item 不入；phase 保持 init | R | ES add-subtask；hitl-confirm 要 phase init＋task_file |
| 45 | HITL 掛分拆後；集中提報；［假設］先查證 | J | 提問內容 |
| 46 | 缺口先問；更新計畫仍須確認；不補造 | J | 計畫變動判斷（hitl-confirm 拒覆寫已 R） |
| 47 | hitl-confirm 命令；helper 核對；不直接改 phase；headless 交接 | R | ES `cmd_hitl_confirm` 全部核對 |
| 48 | 確認後才進循環 1–7 | R | EG code-writer phase gate＋write gate |

## skills/eval-flow/references/gates.md
bytes 8905 ｜ claims 39 ｜ R 38 ／ E 0 ／ J 1

| line | claim (≤80) | class | evidence / proposed check |
|---|---|---|---|
| 3 | R-NNN 改前讀 RETRO | J | 同 SKILL 7c |
| 7 | hook 位置；commit-msg hook 讀實際訊息；攔截點 1–7 | R | .claude/settings.json；.codex/hooks.json；CMG |
| 9 | 不以 staged manifest 為啟動條件 | R | EG `run_hook` manifests∪trailer；`check_inprogress_runs` |
| 11 | ① trailer 定位；字元集；MANIFEST_RE 單一判定 | R | EG `RUN_ID_TRAILER_RE`、`_manifest_path_from_command`；T/test_eval_gates `test_trailer_parse_table` |
| 12 | ② staged 匹配聯集 | R | EG `run_hook` |
| 13 | ③ 安全網 in_progress／ready_to_commit 擋 | R | EG `check_inprogress_runs`、`PENDING_STATUSES` |
| 14 | 安全網排窄例外之後；C10 | R | EG `run_hook` 順序；T `test_narrow_exception_table` |
| 15 | 工作目錄 vs 索引基準 | R | EG docstring；T `test_commit_gate_location_contract` |
| 17 | 歸檔 gate；窄例外豁免 | R | EG `run_hook` eval_state.json block；`check_abort_failed_narrow_exception` |
| 18 | 防刪除 gate --diff-filter=D | R | EG `check_manifest_deletion`；T `test_manifest_deletion_blocks` |
| 19 | 防刪除早於窄例外 | R | EG `run_hook`；T `test_git_rm_cached_aborted_manifest_still_blocked_end_to_end` |
| 20 | 窄例外不豁免防刪除 | R | 同上 |
| 21 | intent gate | R | FR `validate_manifest_basic` |
| 22 | 窄例外條件 | R | EG `check_abort_failed_narrow_exception` |
| 23 | 測試 gate 四欄 | R | FR `validate_credentials`／`validate_archive`／`require_archive` |
| 24 | Tier 1 分支四欄 | R | RE `check_manifest`；T `test_tier1_four_fields_gate` |
| 25 | 假測試 lint gate | R | EG `check_staged_test_lint`；test_lint `ALLOW_PRAGMA` |
| 26 | 不變量 run_id | R | FR `validate_archive` |
| 27 | schema 2 快照 | R | RE `validate_evidence_snapshot` |
| 28 | phase 狀態機值域 | R | EG `check_task_gate`；FR `PHASES` |
| 29 | analyzers／decomposer ≥init | R | EG `AGENT_MIN_PHASE` |
| 30 | code-writer ≥decomposed＋task_file | R | EG `check_task_gate` |
| 31 | 舊值映射 init | R | FR `manifest_phase`；T `test_phase_mapping_table` |
| 32 | Bash 派工入口交 dispatch；不解析 cd | R | EG `run_hook` `DISPATCH_RE`；DP `check_task_gate`；T `test_dispatch_gate_table` |
| 33 | 共通前提 intent＋manifest | R | EG `check_task_gate` |
| 34 | Tier 1 唯一 in_progress | R | RE `find_unique_tier1_inprogress` |
| 35 | check_other_runs 兩路 | R | EG `check_task_gate` |
| 37 | stderr 原因；--validate 自檢；CI 可重跑 | R | EG `block()`、`main --validate` |
| 41 | 信封 lint 設定與二分 | R | .claude/settings.json PostToolUse；REC |
| 45 | blocking 列 | R | REC `check_envelope`；T/test_report_envelope_check |
| 46 | advisory 列 | R | 同上 |
| 48 | 合規 exit 0 | R | REC main |
| 50 | dispatch 同 check_envelope | R | DP 呼叫 `report_envelope_check.check_envelope` |
| 51 | fail-open 非安全 gate | R | REC main 多處 exit 0 |
| 52 | 名單住 script | R | REC `ENVELOPE_AGENTS` |
| 56-57a | adaptive：start-run 後通過門檻；不偽造 HITL | R | ES start-run；EG `_check_write_at_root` |
| 57-58b | 自查來源快照由共用 evidence 路徑核對；prepare／finish／gate 一致 | R | RE `validate_review` 被 RC prepare、flow finish、EG 共用 |
| 59a | 自查後改來源、失敗、缺憑據、未結清仍擋 | R | RE `validate_review`；IA `validate_results` |
| 59b | 舊 run 與 Tier 2 不接受 self | R | FR `validate_credentials` |

## skills/eval-flow/references/testing-finish.md
bytes 8179 ｜ claims 26 ｜ R 17 ／ E 7 ／ J 2

| line | claim (≤80) | class | evidence / proposed check |
|---|---|---|---|
| 3 | step 5 依 test-strategy；無新增穩定失敗；不補造 baseline | R | TB `cmd_check`：缺 baseline 即 fail「不可補造」；新失敗 BLOCK |
| 4 | 證據類型依 test-strategy；Tier 2 綁定依 task-decomposition | J | 驗證範圍選擇 |
| 5 | run_verify 更新兩欄；主 flow 補說明；hook 核對 | R | RV 寫 local_test_*；FR `validate_credentials` |
| 6 | wrapper 命令；--sub-task Tier 2；Tier 1 免給；add-verification 合法 | R | RV main；ES `cmd_add_verification` |
| 7 | verification_commands 並存；快照判定依格式節 | R | RV record；RE snapshot |
| 8 | 真新失敗：過時記依據／非本 item 重開／否則回報使用者 | J | 失敗肇因歸屬 |
| 9 | [憑據:step5] 條目在本步收口 | E | IA deliver 解析 task 檔帶記號的 DoD 行，要求 `ran:` 憑據 |
| 10 | 未通過不進收尾 | R | FR `validate_credentials` local_test_passed |
| 12 | ⓪ 收尾驗證由 run_verify 執行；記快照；新失敗重開 | R | RE `validate_evidence_snapshot`；flow finish 呼叫 RV |
| 13 | ① 歸檔、清除、prepare→ready_to_commit、記 HEAD | R | ES `cmd_archive`；RC `prepare` |
| 15 | 不進版控清單；staged＝程式碼與測試 | R | RC `scope_check` staged==files；install_harness info/exclude |
| 16 | spec/<run_id>.md 進版控 | E | RC `scope_check` Tier 2 要求 spec_path ∈ files |
| 17 | usage／risk／impact 歷史不刪不加 | E | EG 防刪除 gate 擴到這三目錄 |
| 18 | 消費端皆 glob 工作目錄 | R | EG／stats／TB／session_start `glob("run/*.json")` |
| 19 | Run-Id trailer 硬要求；漏寫退安全網 | R | CMG；EG `check_inprogress_runs` |
| 20 | baseline 處置住 test-strategy；兩端一致 | E | T/test_docs_consistency 式字面同步測試 |
| 21 | 工具鏈路徑由安裝器寫 info/exclude | R | install_harness.py:208 |
| 22 | token_usage.py --write；Codex 狀態三值；未知不填零 | R | token_usage.py `token_usage_status` |
| 23 | commit 附 trailer；finalize 回填 SHA；中斷保持 ready_to_commit；提醒 /clear | R | RC `finalize`（含 /clear 提示）；`matching_commit` |
| 25 | 有 🔴 修正後 commit 前派 retro | E | DP 對 retro 角色檢查 eval_state／manifest `review_rounds` 有 reds>0 |
| 26 | 無 🔴 不派 retro | E | 同上 |
| 27 | 僅 reviewer 輪；checker 輪與升級零 🔴 不派 | E | 同上，依 `checked_by` |
| 32 | 收尾查 next；resume_task 核對憑據；finish≠gate | R | flow.py `next_step` 文字即此語義 |
| 34 | task 檔以 manifest task_file 為準 | R | RE `check_item_plan` 讀 manifest task_file |
| 36 | 讀 FLOW_CLI 收尾；finish 命令；--reuse／--push 明確；不自動 stage；先審查再 stage | R | flow.py `finish`：旗標 explicit、`scope_check`、`validate_review` 先於 verify |
| 38 | 舊 run 手動 prepare→commit→finalize；不重複提交 | R | RC `commit` 回收既有 commit；T/test_flow_cli `test_resume_finalize_does_not_commit_again` |

## skills/eval-flow/references/review.md
bytes 12799 ｜ claims 37 ｜ R 16 ／ E 10 ／ J 11

| line | claim (≤80) | class | evidence / proposed check |
|---|---|---|---|
| 5 | adaptive 依 tier1；有原因才派 reviewer | J | 原因辨識 |
| 7a | 同 task 全部 item 交付後才派審一次 | E | DP 對 reviewer／verifier 檢查 `item_results` 該 task 全部 delivered |
| 7b | 舊 Tier 1 派 checker；Tier 2 直派 reviewer；boundary／manual 碼 | E | ES set-review 依 `tier_rationale` 理由碼推導 checked_by |
| 8a | 全部就緒無 hook，主 flow 判斷 | E | 同 7a |
| 8b | checker 不讀 diff；輸入集＝DoD＋報告＋--stat＋測試尾段 | R | review_packet `collect` 含 report／test_output／`staged_stat`；DP `--review-packet` 限 task-verifier |
| 9 | checker 職責核對宣稱↔憑據 | J | 憑據對應 |
| 10 | 報告兩節缺一退件 | R | REC task-verifier 兩節關鍵詞 blocking |
| 11 | 信封註記句附 prompt 末尾 | E | DP 比照 retro 自動附加 |
| 12 | checker 不做品質審；step 記 reviewing；verifying 舊值不寫入 | E | ES set-step 對新 run 拒 `verifying`／`scoring` |
| 13 | 邊界直派：理由碼機械推導；reviewer:boundary；不計升級率 | E | 同 7b（stats boundary 已 R） |
| 14-18 | 四類升級觸發 ①–④ | J | checker 對憑據缺席／不確定的判斷 |
| 19 | 升級同輪以 checked_by 區分；不計上限 | R | ES `record_review` rounds；`VALID_CHECKED_BY` |
| 20 | 回退依 BUGLOG 說明；補救 HITL | J | 事後 bug 歸因 |
| 21 | 結論記 review-run／eval_state；不落獨立檔 | R | ES review-run／set-review |
| 22 | set-review 首輪；checker 填 0 | E | ES set-review：checked_by==checker 時要求 reds==0 |
| 23 | --checked-by 必帶；合法值住 VALID_CHECKED_BY | E | ES set-review 把 `--checked-by` 改 required（值集已 R） |
| 24 | 輪次判定讀 review_reds | R | ES set-review 保留首輪；`record_review` |
| 25 | 疑點重裁條款 | J | 錯誤前提辨識 |
| 26 | 引文核實 git show grep | R | cite_check `staged_lines` 字面比對 |
| 27 | 生產端 reviewer 守則並存 | J | 說明性 |
| 28 | cite_check 命令；exit 2 整份退回 | R | cite_check main |
| 29-31 | grep 二分：無輸出駁回；行號漂移改寫 | R | cite_check `VERDICT_MISSING`／`行號修正` |
| 32 | ≥3 條行號修正退回 | R | cite_check `REWRITE_REJECT_THRESHOLD=3`；T `test_k4` |
| 33 | 錯誤前提發現駁回留痕 | J | 前提判斷 |
| 35 | checker 通過→review-run --passed→step 5 | R | ES `cmd_review_run` |
| 36 | 升級→checked_by reviewer:<碼> | R | ES `VALID_CHECKED_BY` |
| 37 | reviewer 零 🔴 無缺席→通過記錄 | R | ES review-run `--passed` 需 reds 0；set-verify |
| 38 | 有 🔴→fixing；增量 diff；重跑 step 3 升級輪 | R | review_delta diff |
| 39-43 | 🟡-only 快速路徑（措辭級判準） | J | 措辭 vs 邏輯需理解 |
| 44-46 | scope 防線：發現須指名對映依據 | J | 對映判斷 |
| 47 | 修正 2 輪仍 🔴→failed＋warning；full-send 有限恢復 | E | ES set-review 數 `review_rounds` reviewer 輪 ≥3 且 reds>0 時強制 set-status failed |
| 49 | 外部答案解析依 test-strategy | J | 情境辨識 |
| 53 | 派工前組裝資料；先建立預期；核對預期 | J | 預期合理性 |
| 55a | 讀 REVIEW_PACKET；checker 用 review-packet build＋dispatch | R | flow.py review-packet；DP `--review-packet` |
| 55b | Tier 2 直派提供資料；ready≠通過；缺資料先補 | R | review_packet `validate` missing→error |
| 55c | 邊界直派維持全 diff | E | 同 13 |
| 57 | 審查先用有效紀錄；只變更才重跑；不同命令不互當證據 | R | RV `rerun_reason_required`；reuse 同指令 |

## skills/eval-flow/references/decision-readiness.md
bytes 7331 ｜ claims 24 ｜ R 3 ／ E 2 ／ J 19

| line | claim (≤80) | class | evidence / proposed check |
|---|---|---|---|
| 3 | Tier 1 補缺口；Tier 2 寫 Spec；不新增報告輪次 | J | 缺口辨識 |
| 7 | 接手者須能判定下列；缺少且影響才補 | J | 影響判斷 |
| 9 | 結果：情境、行為、DoD | J | 內容充分性 |
| 10 | 邊界：範圍、不做、相容、失敗行為 | J | 同上 |
| 11 | 已定決策與裁決來源分清 | J | 同上 |
| 12 | 決策權限；缺限制≠授權 | J | 授權解讀 |
| 14 | 缺口寫成三要素交主 flow；不要求全面重寫 | J | 缺口表述 |
| 18 | 查既有決策；換 agent 不是重問理由 | J | 決策沿用 |
| 19 | 可自行決定範圍；Git 可還原≠授權 | J | 授權邊界 |
| 20 | 可查事實先調查；未知不成 HITL | J | 可查性 |
| 21 | 集中需裁示問題；附選項建議 | J | 提問內容 |
| 23 | 答案先寫回規格再實作；計畫變動更新 | J | 依賴關係 |
| 27 | full-send 啟動條件；不增 push／PR／部署授權 | J | 啟動語意（--push 明確旗標已 R） |
| 29 | 自行決定清單；選低成本可還原 | J | 方案比較 |
| 30 | 爭議先取證；不交使用者選邊 | J | 證據充分性 |
| 31 | 有限恢復：每 task 至多一次診斷；再修正一次 | E | manifest 計數欄＋ES 子命令，超額拒絕 |
| 32 | 需要使用者的情況；不要求代選修法 | J | 資訊歸屬 |
| 33 | 持續與停止；gate 照常；沉默≠通過 | R | ES hitl-confirm ATTENDED；gate 不讀旗標 |
| 34 | 恢復與交付；遠端終點保存 | J | 終點判斷 |
| 38 | 新事實推翻決策處置；局部停止；不另開 run | R | EG `check_other_runs` 擋同工作區第二 run（其餘 J） |
| 40 | Tier 2 計畫確認等仍依原規則；等待／headless 不算授權 | R | ES hitl-confirm ATTENDED 擋 |
| 44 | HITL 留痕格式「問題｜原因｜阻擋範圍｜已查來源｜裁決」 | E | lint task 檔備註行格式 |
| 45a | 缺口原因四分類 | J | 歸因 |
| 45b | 收尾回看重複提問；不為指標加 HITL | J | 改善候選判斷 |

## skills/eval-flow/references/dispatch-control.md
bytes 16865 ｜ claims 58 ｜ R 17 ／ E 14 ／ J 27

| line | claim (≤80) | class | evidence / proposed check |
|---|---|---|---|
| 5 | writer 派工前決定 items；item≠派工次數 | J | 批次判斷 |
| 7 | 每次交辦一個可驗收行為；引用診斷證據 | J | 行為切分 |
| 9 | 固定資料版本、案例、預期、計數單位 | J | 驗收定義 |
| 10 | 主 flow 修正前親跑驗收命令保存失敗輸出 | E | DP code-writer 前要求 RV 同 target 有 exit≠0 紀錄 |
| 11 | writer 停止條件；兩輪無新證據停止 | J | 證據新舊 |
| 12 | 收件後親跑；失敗→通過為證據 | E | RV 同命令 exit 0 紀錄於 deliver 前 |
| 14a | 同工作區一個 agent 寫入；worktree | E | DP 持 lock 檔，並行派有寫入權限角色即拒 |
| 14b | --files 快照缺失 exit 2 | R | DP `scope_unknown` exit 2 |
| 16 | 導航：目標工作根執行；cwd 檢查不切換；輕量目標載入 | R | work_root `require_cwd`；T/test_dispatch `test_target_gate_runs_before_child_process` |
| 18 | 不另派轉交 agent | J | 角色必要性 |
| 20 | 七角色可工具或 CLI 派工；守契約 | R | DP 角色檔存在檢查；REC `ENVELOPE_AGENTS` |
| 22 | 指令格式；後端依 harness；舊 manifest Claude | R | DP argparse；`default_backend` |
| 23a | prompt 檔寫 run/<id>.prompt-<role>-<n>.md | E | DP 校驗 `--prompt-file` 路徑樣式 |
| 23b | retro 由 dispatch 依 --files 前置；主 flow 不貼 | R | DP `retro_prefix`；T `test_r1` |
| 24 | stdout 報告；stderr 摘要；exit 2／3／4 | R | DP main |
| 25a | 派 code-writer 必帶 --files | E | DP role==code-writer 且無 --files 即拒 |
| 25b | 越界判定與退件裁決 | R | DP `out_of_scope_changes` exit 4；T `test_b1_to_b4` |
| 26 | session 邊界：責任邊界開新；連續性沿用 | J | 連續性判斷 |
| 27 | 跨 task 續用；先交付前 task | J | 同上 |
| 28 | 沿用只傳差異；錯誤判讀時精簡交接 | J | 返工辨識 |
| 29 | 換 session 前停舊 writer；不重置上限；writer≠reviewer | E | DP 記錄 session，reviewer resume==writer session 即拒 |
| 30 | 信封驗收內建 | R | DP `check_envelope` |
| 31 | 權限依適配層；session 已授權；前景子程序 | R | DP `default_permissions`；harness_adapter |
| 32 | 留痕 dispatch.jsonl；gate 7 生效 | R | DP `append_record`；EG `DISPATCH_RE` |
| 33 | fan-out 用 worktree，不用背景旗標 | E | 同 SKILL 124 |
| 37 | 交接核對可接手條件 | J | 條件判斷 |
| 38 | fork_turns: "none"；不夾帶對話 | E | harness_adapter `build_argv` codex 固定 fork_turns（目前 grep 無） |
| 39 | 派工只提供下列資料；裁決先寫入 | J | 資料充分性 |
| 40 | 主 flow 保留摘要；writer 只收本批 | J | 相關性 |
| 42-50 | 派工範本七欄 | E | DP lint prompt 含七欄標題 |
| 52 | reviewer 首審資料順序；不貼作者結論 | J | 順序安排 |
| 53 | 引用檔案在子 agent 工作區可讀 | E | DP 解析 prompt 路徑並 `os.path.exists` |
| 54 | 沿用／重交接；fork_turns 核對 | J | 上下文存續 |
| 56 | 完整交付保存；失敗明列 | J | 明列判斷 |
| 60 | 定位資訊範本可附 | J | 選填 |
| 62-69 | 定位範本五欄 | J | 選填格式 |
| 71 | 定位不替代約束；範圍限本 item | J | 範圍判斷 |
| 75 | models.json／MODEL_POLICY／frontmatter／toml；test 強制 | R | T/test_model_policy.py 四個 test |
| 76 | 強／快 model 準則 | J | 政策理由 |
| 77 | 直建例外沿用主 session model | J | 無可設定點 |
| 81-82 | reviewer prompt 指示 git diff --cached -- files | E | DP 對 code-reviewer lint prompt 含該指令 |
| 83 | checker 不讀 diff 不適用 | R | DP `--review-packet` 限 task-verifier；packet 無 diff |
| 84 | auto-mode 定義 | J | 明示辨識 |
| 85 | 背景執行依適配層；等 HITL；不授予權限 | R | DP `default_permissions`；ES hitl ATTENDED |
| 86 | analyzers／decomposer 可背景；自檢後進 gate | J | 時機判斷 |
| 90 | 主 flow 無防線（R-013 理由） | J | 說明性 |
| 92 | 每句進度附憑據 | J | 同 SKILL 88a |
| 93 | 證據要求推廣到所有回報 | J | 同上 |
| 94-95 | blocking 退件重取最多 1 次；第 2 次人工留痕 | E | DP 數同 session 連續 blocking resume ≥2 即拒 |
| 96 | advisory 不退件、留痕一句 | R | REC／DP advisory 路徑 |
| 97 | hook 機械偵測；fail-open；人工兜底 | R | REC main |
| 98 | step 記意圖、憑據證動作；resume 對賬 | J | 對賬解讀 |
| 99 | 控制階段三段語義 | J | 回報語義 |
| 100 | 等待狀態回報依 FLOW_CLI | J | 回報內容 |
| 104 | 一律 helper 不手動 Edit | E | 同 SKILL 92b |
| 105 | set-review；checker 0；dims 必填；commit 必填 reds | E | ES set-review：checker→reds==0；reds>0→`--dimensions` required（reds gate 已 R） |
| 106 | 格式見 SKILL 格式節 | R | T/test_evalflow_structure anchors |
| 111 | 上下文索引先讀 REVIEW_PACKET 節 | R | context_index `validate`；DP `--context-index` |

## skills/eval-flow/references/efficiency.md
bytes 3966 ｜ claims 11 ｜ R 9 ／ E 0 ／ J 2

| line | claim (≤80) | class | evidence / proposed check |
|---|---|---|---|
| 3 | 首輪獨立審完整；不改上限 | R | review_delta `diff` 無 reviewed→full |
| 7 | capture／reviewed 命令；標記≠通過 | R | review_delta `capture`／`mark_reviewed` |
| 9 | diff mode delta／full；沿用與 fallback 條件 | R | review_delta `diff`；T `test_reviewed_delta_and_fail_closed_fallback` |
| 11 | delta 空≠通過；證據只適用該 index | J | 未解問題存在性 |
| 15 | 只有變更／失敗／失效重跑；live 只跑受影響 | R | RV `rerun_reason_required`（live 範圍 J） |
| 17 | --reuse 命令；同 run 同指令同輸入；失敗不重用；live 不快取 | R | RV `reusable`；`live_command` 拒 |
| 19 | inputs-v2 快照規則；舊快照沿用 | R | verification_snapshot；RE kind 分支 |
| 21 | 執行中輸入變化不記；記 elapsed／reused；gate 核對 | R | RV `after != before` error |
| 25 | 恢復先列剩餘；重驗記理由；切換不構成理由 | R | RV `--rerun-reason` choices |
| 27 | 不固定 mutation；writer 同 target 重用；跨 task 不轉用；回歸須相符 | R | RV cache 同 run 同 sub_task（T `test_tier2_cache_is_scoped_to_same_run_and_subtask`） |
| 29 | UI 困難依 test-strategy；資料錯誤仍修；豁免非授權 | J | 錯誤性質判斷 |

## skills/eval-flow/references/glossary.md
bytes 2949 ｜ claims 23 ｜ R 3 ／ E 14 ／ J 6

| line | claim (≤80) | class | evidence / proposed check |
|---|---|---|---|
| 1 | 禁用變體欄為 lint 單一枚舉點；英數機械、中文人審 | R | T/test_prose_lint `banned_variants` |
| 7 | run：禁 工作、作業 | J | 「工作」泛用，誤報率高 |
| 8 | manifest：禁 run 檔、清單檔 | E | lint regex 加中文變體 |
| 9 | task：禁 子任務（指 task 時） | J | 需語境 |
| 10 | sub_task：禁 sub-task、subtask | R | lint 英數變體 |
| 11 | item：禁 子項、小項 | E | lint 加中文 |
| 12 | DoD：禁 驗收條件（指 DoD 時）、完成定義 | J | 需語境 |
| 13 | 契約表：禁 契約清單、行為表 | E | lint 加中文 |
| 14 | 退場行：禁 退役行、淘汰行 | E | lint 加中文 |
| 15 | 主 flow：禁 coordinator、主程序、主代理 | R | lint 英數（coordinator） |
| 16 | 主 session：禁 母 session、父 session | E | lint 加中文 |
| 17 | checker：禁 驗證員、核對員 | E | lint 加中文 |
| 18 | reviewer：禁 審查員（單獨）、審核者 | J | 需語境 |
| 19 | writer：禁 開發者、實作者 | E | lint 加中文 |
| 20 | HITL：禁 人工確認、人閘（單獨） | J | 需語境 |
| 21 | 理由碼：禁 複雜度碼、分級碼 | E | lint 加中文 |
| 22 | 直寫捷徑：禁 直做、自寫 | E | lint 加中文 |
| 23 | 知識前置：禁 知識注入、前置知識 | E | lint 加中文 |
| 24 | 冷溯源檔：禁 歷史檔、溯源日誌 | E | lint 加中文 |
| 25 | 熱 scratchpad：禁 暫存檔、工作檔 | E | lint 加中文 |
| 26 | 報告信封：禁 報告格式（指信封時） | J | 需語境 |
| 27 | 升級：禁 提升、提級 | E | lint 加中文 |
| 28 | 收尾：禁 結案、收工 | E | lint 加中文 |

## skills/eval-flow/references/rare-paths.md
bytes 14368 ｜ claims 54 ｜ R 15 ／ E 19 ／ J 20

| line | claim (≤80) | class | evidence / proposed check |
|---|---|---|---|
| 3 | R-NNN 改前讀 RETRO | J | 同 SKILL 7c |
| 14 | Tier B 定義；usage 跳過；行數不限 | J | 骨架判定 |
| 16 | Bootstrap 清單三段取代 Spec | E | lint spec/<id>-bootstrap.md 三節標題 |
| 17 | 精簡風險分析併入清單 | J | 風險內容 |
| 18 | 一次 HITL 選型後才動工 | R | EG `_runs_before_hitl` 不分 tier，write gate 擋 |
| 19 | 建 manifest tier B 欄位；不建 eval_state | E | ES `init-manifest --tier B`；FR 僅驗 tier==B＋bootstrap_verified |
| 20 | DoD 兩條（hook 強制） | R | FR `validate_manifest_tier` bootstrap_verified（旗標；內容 J） |
| 21 | 兩條過才標 bootstrap_verified；寫 test_command | E | FR tier B 時要求 test_command 非空 |
| 22 | 收尾 prepare／commit／finalize；豁免歸檔；旗標非 true 擋 | R | FR `validate_manifest_tier`；RC |
| 26 | Hotfix 僅使用者宣告 | J | 緊急辨識 |
| 28 | 止血；本地測試驗證不豁免 | E | RE `check_manifest` 對 hotfix 在 `validate_manifest_tier` 返回前不驗 local_test_*；改為 hotfix 亦跑 `validate_credentials` 測試兩欄 |
| 29 | 精簡溯源 manifest 欄位；debt 必填；不建 eval_state | R | FR hotfix 須 `debt` list（`phase: "hotfix"` 不在 PHASES，E） |
| 30a | Run-Id trailer；豁免歸檔；intent 照常 | R | CMG；FR hotfix 返回 True；`validate_manifest_basic` |
| 30b | `Hotfix: true` trailer | E | CMG 對 tier hotfix 檢查該 trailer（grep 無任何消費） |
| 31 | 補債依序還，還一項移除一項 | E | ES `debt-clear <item> --evidence` 子命令 |
| 32 | test 債：回歸測試 commit 附 Run-Id | E | 同上，要求 RV 紀錄含測試檔 |
| 33 | retro 債：強制派 retro | E | 同上，要求 dispatch.jsonl 有 retro 紀錄 |
| 34 | 欠帳 gate：debt 非空不可啟動新 run | R | EG `check_other_runs` `gate.run_debt` |
| 38 | 一個 worktree 同時一個未完成 run | R | EG `check_other_runs`；ES `cmd_init` 拒覆寫 |
| 39 | 並行開 worktree；≥2 Tier 1 依 parallel-run | R | EG 擋同樹第二 run（skill 選擇 J） |
| 40 | 插單原地凍結，新 worktree 處理 | J | 急件判斷 |
| 41 | hook 強制：其他 in_progress 擋 | R | EG `gate.concurrent_run` |
| 42 | [P] 由 fan-out；門檻；不足退循序 | E | task 檔解析 `[P]`／行數 |
| 43 | 跨 item 全套由 rolling merge gate | J | 指向 parallel-run |
| 47 | fan-out 取得 worktree 隔離 | J | 說明性 |
| 49 | 三段式；收尾引用 parallel-run | R | T/test_evalflow_structure `test_fanout_precondition_reference_resolves` |
| 51 | 改此 skill 的 run 不 fan-out | J | 自指判定 |
| 55 | 門檻 [P]≥2 且 ≥150 行 | E | 同 42 |
| 57 | 不滿足退循序；file-scoped diff | E | 同 42 |
| 58 | 開 worktree 前逐項檢查前提；父 Spec 已 commit | E | script `git log -- spec/<id>.md` 非空 |
| 59 | 有意行為變更 item 不進 fan-out | J | 行為變更辨識 |
| 63-66 | 父 completed 為前提；機械依據 check_other_runs／歸檔 gate | R | EG `check_other_runs`；run_hook 歸檔 gate |
| 70 | 依賴型 item 循序；歸檔 commit 後父 completed | R | 同上 |
| 72 | 共同基礎先落地 | J | 說明性 |
| 76 | 開 worktree 依 parallel-run；不用旗標／cd | E | 同 SKILL 124 |
| 78 | 起點見 parallel-run | J | 指向 |
| 80 | 起手 git merge main 同步 | E | 子 run init 檢查 `git merge-base` main 已含 |
| 82 | 同一訊息 spawn 全部 | J | 編排 |
| 84 | 子 manifest 欄位 parent_run_id 等 | E | ES `init-manifest --parent` 寫欄並驗 |
| 85 | 自己的 eval_state | R | ES `cmd_init` 每 worktree |
| 86 | mine 模式各樹生效 | R | TB `cmd_mine` |
| 87-88 | hook 以 payload cwd 解析 worktree 根 | R | EG `_resolve_root`；T `test_f_subagent_gate_reads_worktree_state` |
| 89 | commit 附 Run-Id＋Parent-Run-Id；禁 push／切 branch／merge | E | CMG：manifest 有 parent_run_id 時要求 Parent-Run-Id trailer |
| 90 | BUGLOG 寫回報不 append | E | worktree 內 write gate 擋 retro/BUGLOG.md |
| 91 | blocker 在 main 不在 worktree 修 | J | 肇因位置 |
| 92 | 卡住→status blocked＋卡點報告 | E | ES `set-status blocked --report` 子命令 |
| 94-97 | 角色確認三項（R-002） | J | 說明性 |
| 101 | rolling merge 引用 parallel-run 7–10 | E | docs 測試驗 parallel-run 步驟錨點 |
| 103 | git log grep 反查 | J | 提示 |
| 107 | F-err1 主 session 診斷 | J | 根因跨支 |
| 109 | F-err2 退出並行改循序 | J | 交集處置 |
| 111-115 | G 批次恢復四痕跡 | J | 恢復推理 |
| 117 | 遺失窗口：BUGLOG 未 append | J | 比對 |
| 119 | 補 append 問使用者 | J | HITL |

## skills/eval-flow/references/writing.md
bytes 10782 ｜ claims 34 ｜ R 13 ／ E 9 ／ J 12

| line | claim (≤80) | class | evidence / proposed check |
|---|---|---|---|
| 3 | 讀目標專案指示；跨專案在目標 cwd 用目標 dispatch | R | DP `target_instructions`；work_root |
| 5 | 實作方法由路徑決定；直寫守品質 | J | 路徑選擇 |
| 7 | baseline 第一次修改前建立；缺可信基準處置 | R | TB `cmd_check` 缺 baseline 拒；`_trusted_baseline` 拒 dirty |
| 8 | 解析與範圍契約前置 | J | 適用判斷 |
| 9 | CODE_QUALITY 原文貼 prompt；log 入 DoD | E | DP lint prompt 含 CODE_QUALITY 節 |
| 10 | 定位內容依 dispatch-control | J | 指向 |
| 11 | 保留摘要；附契約原文不複製對話 | J | 相關性 |
| 12 | item≠派工；合批規則；拆批理由 | J | 共用設計判斷 |
| 13 | 批次條件 ≤400 行、[P] 不混、失敗隔離、逐 item 分節 | E | DP 解析 task 檔 `--files` 對應 items 行數與 [P] |
| 14 | 知識前置三源原文貼（R-011） | E | 契約：DP lint；retro 已 R |
| 15 | retro 由 dispatch 自動；主 flow 不讀 | R | DP `retro_prefix`；T `test_r1`／`test_r3` |
| 16 | 直寫才跑 retro_select | E | review-run self 要求 events 有 retro_select 記錄 |
| 17 | 排除 retired | R | retro_select `select`；T `test_c2` |
| 18 | 錨點鮮度；不存在→retire 候選 | R | retro_select `anchor_alive`；T `test_c3` |
| 19 | 模組 conventions AGENTS.md | R | DP `target_instructions`；T `test_shared_roles_receive_target_module_instructions` |
| 20 | impact 慣例段摘錄 | J | 相關性 |
| 21 | grep 片段為模組名 | R | retro_select `module_fragments` |
| 22 | 三源皆無註明 | R | DP `retro_prefix` 寫「無相關條目」 |
| 23 | retro vs Spec 衝突仲裁判準與記錄 | J | 衝突成立判斷 |
| 24 | 測試管轄註記；mine 非唯一 | J | 範圍判斷 |
| 25 | [P] 在 fan-out／循序下 mine 適用 | R | TB `cmd_mine` |
| 26 | 契約表原文貼硬約束區（R-011） | E | DP lint prompt 含 task 檔 `契約:`／`退場:` 行 |
| 27 | 附仲裁句原文 | E | 同上 lint 固定句 |
| 28 | 無契約表改指 DoD | E | 同上 |
| 29 | 表沒答案主 flow 裁決補表 | J | 預期判斷 |
| 30 | 交付稽核：仲裁行核對 | J | 真偽判斷 |
| 31 | 修正重審依效率節 | R | review_delta |
| 33 | git add 進 staging 供 diff --cached | R | RC `scope_check`；cite_check 讀 staged |
| 34 | checker prompt 附 --stat 輸出 | R | review_packet `staged_stat` |
| 35 | reviewer 指示 git diff --cached -- files | E | 同 dispatch-control 81 |
| 36 | files＝當前 sub_task files | E | DP 自 eval_state 自動取 `--files` |
| 37 | list-files 是全聯集不可用 | R | ES `cmd_list_files`；T `test_list_files_unions` |
| 38 | 審查以 task 為界；不另做快照 | J | 分批 |
| 42 | 資料接入前核對樣本 | J | 樣本代表性 |

## skills/eval-flow/references/formats.md
bytes 24895 ｜ claims 103 ｜ R 83 ／ E 13 ／ J 7

| line | claim (≤80) | class | evidence / proposed check |
|---|---|---|---|
| 3 | R-NNN 改前讀 RETRO | J | 同 SKILL 7c |
| 16 | manifest 冷溯源；不進版控 | R | install_harness info/exclude |
| 18-42 | manifest JSON 形狀 | R | ES `cmd_init_run` 寫同組鍵 |
| 44 | framework_version 讀 VERSION | R | ES `cmd_init_run` |
| 45 | hitl_rejections 打回 +1 | E | ES `hitl-reject` 子命令（目前無任何寫入點） |
| 46 | hitl_rulings 裁示條數 | R | ES hitl-confirm `--rulings` |
| 47 | tier／tier_rationale 寫入 | R | ES init-run（Tier 2 手寫，見 tier2-prep 12） |
| 48 | phase 值域 | R | FR `PHASES` |
| 49 | 轉移時機 | R | ES hitl-confirm／start-run；RC finalize |
| 50 | 舊值映射先於 index | R | FR `manifest_phase` |
| 51 | 無 phase 以 task_file 推導 | R | FR `manifest_phase` |
| 52 | spec_path／inline 至少一；spec 進版控 | R | FR `validate_manifest_basic` |
| 53 | test_command 全套指令；寫入時機 | R | TB `resolve_cmd` 缺即 fail；RV scope |
| 54 | hitl_confirmed_at 格式 | R | ES hitl-confirm 寫時間＋note |
| 55 | resume 憑此驗證；Tier B 記選型 | J | 接手者判讀 |
| 56 | estimated／actual_active_minutes 選填 | E | ES 子命令寫入（目前無寫入點） |
| 57 | subagent_usage／token_usage 由 token_usage.py | R | token_usage `--write` |
| 59 | harness 欄；token_usage_status 三值 | R | ES init-run；token_usage |
| 60 | session_id／config_dir 自動寫不覆寫 | R | ES `record_session` |
| 61 | executor_notes 選填 | J | 無消費 |
| 62 | auto_decisions 格式 | E | ES 子命令＋格式 regex |
| 63 | dirty_tree_ruling 選填 | E | ES 子命令 |
| 64 | scout_report_path 廢止 | R | scripts 無任何引用 |
| 65 | risk_report_path 停用 | R | ES init-run 寫 None；無讀者 |
| 66 | usage_report_path null 正常 | R | EG 無依賴 |
| 67 | impact_report_path 同 | R | 同上 |
| 68 | task_file 分拆後寫入 | R | EG code-writer gate |
| 69 | status 由 prepare／finalize 設；commit_sha | R | RC |
| 70 | aborted vs failed；failed_reason 必填 | R | EG 窄例外 |
| 71 | trailer↔commit_sha 雙向 | R | RC `matching_commit` |
| 72 | failed_reason 一句死因 | R | 非空已驗（內容 J） |
| 73 | aborted／failed 永不清除 | R | EG `check_manifest_deletion` |
| 74 | 已知限制 Write／Edit 不攔 | R | EG `WRITE_GATE_EXEMPT_PREFIXES` |
| 75 | 四欄 Tier 1 專用；self 條件；Tier 2 走歸檔 | R | FR `validate_credentials`；RE `check_manifest` |
| 76 | verification_commands 記錄位置 | R | RV `use_state` |
| 77 | debt 僅 hotfix | R | FR／EG |
| 81-84 | adaptive 欄位與命令 | R | ES init-run／start-run／require-review／review-run |
| 88 | eval_state 熱 scratchpad | R | ES archive 刪除 |
| 90 | 範例非自洽骨架 | J | 說明 |
| 92 | 一筆＝一 task | R | ES `find_subtask` |
| 94 | 欄位清單 | R | ES add-subtask |
| 95 | 不存 item；find_subtask 頂層 | R | ES |
| 96 | 全數就緒無 hook | E | 同 review 7a |
| 97 | 舊歸檔向後相容 | R | FR `validate_state` |
| 99-122 | eval_state JSON | R | ES |
| 124 | review_dimensions 五維 | R | ES `VALID_DIMENSIONS` |
| 125 | verification_commands 欄位 scope／ratio | R | RV |
| 126 | 提交快照判定 | R | RE `validate_evidence_snapshot` |
| 127 | 舊 schema 相容；add-verification 不產快照；Tier 2 收尾不帶 --sub-task | R | RE skip 非 2；RV `use_state` |
| 131 | events 冷溯源 | R | install info/exclude |
| 133 | 子命令 append；list-files 不記 | R | ES `append_event`；T `test_write_subcommands_append_events_in_order` |
| 134 | args 全記；200 截斷 | R | ES `EVENTS_ARG_TRUNCATE_LEN` |
| 135 | verify_command 鍵；stats 全套 N；wrapup 不計 | R | RV Namespace；stats `full_suite` |
| 136 | 旁路 warning | R | ES `append_event` |
| 137 | 生命週期事件 init／hitl_confirmed／reviewed | R | ES |
| 138 | verified 僅 exit 0 | R | RV |
| 139 | completed 事件 finalize | R | RC `finalize` |
| 140 | event 子命令保留 | R | ES `cmd_event` |
| 141 | stats 消費 | R | stats.py |
| 145 | tier0 冷溯源 | R | ES `TIER0_LOG` |
| 147 | tier0 命令 | R | ES `cmd_tier0` |
| 148 | 行形狀 | R | ES（另加 lines_verified） |
| 149 | 純記錄不被 gate 消費 | R | 無 gate 讀 |
| 150 | stats 消費 | R | stats.py:598 |
| 154 | dispatch.jsonl 冷溯源 | R | DP `append_record` |
| 156 | 行形狀 | R | DP record |
| 157 | failure／out_of_scope 語義 | R | DP |
| 158 | retro 欄 | R | DP |
| 159 | permissions／denials | R | DP |
| 160 | codex 映射 | R | DP `CODEX_USAGE_MAP` |
| 161 | run_id 解析 | R | DP `resolve_run_id` |
| 162 | 純記錄；token_usage 消費 | R | token_usage `collect_dispatch` |
| 166 | helper 子命令清單 | R | T/test_docs_consistency `test_eval_state_subcommands_in_docs_exist` |
| 167 | 理由：helper 驗不變量 | J | 說明 |
| 168 | 前置 0 兩 tier 初始化；spec_path 未填不往下 | R | ES init-run；EG intent |
| 169 | task_file 回寫；不更新 phase | R | ES hitl-confirm 前 phase 仍 init |
| 170 | analyzers 不回寫 | R | 無寫入點 |
| 171 | write-ahead 每步先寫 step | E | DP 派工前要求 sub_task step 一致 |
| 172 | step 值序；舊值不寫入 | E | ES set-step 拒 verifying／scoring |
| 173 | writer 交付後寫 files | E | DP 以 `--files` 自動 set-files |
| 174 | review-run 語義 | R | ES `cmd_review_run` |
| 175 | set-review 命令 | R | ES |
| 176 | 首輪原始數；checker 填 0 | E | ES checker→reds==0 |
| 177 | --dimensions 有 🔴／🟡 必填 | E | ES reds>0 時 required |
| 178 | commit gate 必填 reds | R | FR `validate_credentials` |
| 179 | set-verify 時機 | R | ES；FR verify_passed |
| 180 | verify_passed 語義 | J | 語義說明 |
| 181 | 有 🔴 不得 set-verify | E | ES set-verify 檢查最後 round reds==0 |
| 182 | step 5 run_verify 設欄；hook 檢查 | R | RV；FR |
| 183 | 通過設 passed | R | ES archive 要求 |
| 184 | 2 輪仍 🔴→failed warning | E | 同 review 47 |
| 185 | 歸檔→prepare→commit→finalize | R | ES archive；RC |
| 186 | failed→manifest failed＋failed_reason | E | ES set-status failed 時同步 manifest |
| 187 | 失敗收尾不 unstage 不部分 commit | J | 使用者裁決 |
| 188 | hook 擋 commit；使用者裁決 | R | EG 歸檔 gate |
| 192-193 | framework_version／item_accounting_required | R | ES init-run；FR `requires_item_accounting` |
| 193-195 | item_plan／item_results／observed／pending／removed | R | IA |
| 196 | 裁示 actor user、tz | R | IA `validate_ruling` |
| 197 | partial_acceptance | R | IA `record_partial` |
| 198 | completed／partial 語義 | R | RC finalize |
| 199 | 命令見 FLOW_CLI | R | 指向 |
| 201-202 | 部分交付仍須審查；reviewer 明列未交付 | R | RE `check_items`＋`validate_credentials` |
| 204 | 計量狀態三值 | R | token_usage |

---

## 總結

### 每檔 J 佔位元組比例

（由下方腳本依表中 line 欄把 J 類行的 UTF-8 位元組數除以檔案位元組數計得；非 claim 行（標題、空行、fence）不計入 J。）

| file | bytes | claims | R | E | J | J bytes | J % |
|---|---|---|---|---|---|---|---|
| SKILL.md | 9432 | 46 | 15 | 17 | 14 | 3470 | 36.8% |
| references/tier1.md | 6638 | 35 | 18 | 2 | 15 | 4313 | 65.0% |
| references/tier2-prep.md | 6713 | 26 | 10 | 6 | 10 | 2424 | 36.1% |
| references/gates.md | 8905 | 39 | 38 | 0 | 1 | 159 | 1.8% |
| references/testing-finish.md | 8179 | 26 | 17 | 7 | 2 | 478 | 5.8% |
| references/review.md | 12799 | 37 | 16 | 10 | 11 | 4354 | 34.0% |
| references/decision-readiness.md | 7331 | 24 | 3 | 2 | 19 | 4658 | 63.5% |
| references/dispatch-control.md | 16865 | 58 | 17 | 14 | 27 | 8039 | 47.7% |
| references/efficiency.md | 3966 | 11 | 9 | 0 | 2 | 506 | 12.8% |
| references/glossary.md | 2949 | 23 | 3 | 14 | 6 | 702 | 23.8% |
| references/rare-paths.md | 14368 | 54 | 15 | 19 | 20 | 4732 | 32.9% |
| references/writing.md | 10782 | 34 | 13 | 9 | 12 | 4557 | 42.3% |
| references/formats.md | 24895 | 103 | 83 | 13 | 7 | 1262 | 5.1% |
| **total** | 133822 | 516 | 257 | 113 | 146 | 39654 | 29.6% |

### Top 5 E 轉換（每個 check 可刪最多文字）

1. **dispatch.py prompt lint（契約原文／仲裁句／CODE_QUALITY 節／reviewer diff 指令／範本七欄／信封註記句）**：一個 `lint_prompt(role, prompt, files)` 函式，依 `--files` 從 task 檔抓 `契約:`／`退場:` 行、檢查固定句與標題。可刪：SKILL 14c、74b；writing 9、13、14、26、27、28、35；review 11；dispatch-control 42-50、81-82。約 3.0 KB。
2. **Read 事件 gate（階段必讀文件）**：PreToolUse 把 Read 路徑 append 到 events.jsonl；dispatch／git add 前檢查該階段 reference 已 Read。可刪：SKILL 7a、14b、18、20、26b、34、72、92a、108 共 9 條導覽句。約 1.2 KB，且是 SKILL.md 最大的重複來源。
3. **ES `init-manifest` 子命令＋移除 write-gate 豁免**：Tier 2／Tier B／hotfix／fan-out 子 run 的 manifest 全由子命令建（含 run_id 日期格式、tier 欄、parent_run_id、debt），再把 `eval_state.json`／`run/*.json` 移出 `WRITE_GATE_EXEMPT`。可刪：tier2-prep 11、12-17；rare-paths 19、29（phase）、84、92；formats 45、56、62、63、186；SKILL 92b；dispatch-control 104。約 2.5 KB。
4. **ES set-review／set-verify 一致性檢查**：checker→reds==0；reds>0→`--dimensions` required；`--checked-by` required；set-verify 檢查最後 round reds==0；reviewer 輪 ≥3 仍 🔴 強制 failed。可刪：review 22、23、47；formats 176、177、181、184；dispatch-control 105。約 1.3 KB。
5. **task 檔計數／fan-out 門檻解析器**：一個 `task_limits.py` 解析 task 檔的 tasks／items／`[P]`／`~N行`，供 start-run／hitl-confirm／dispatch 門檻判定。可刪：tier1 29；tier2-prep 39a；writing 13（行數部分）；rare-paths 42、55、57；SKILL 124；dispatch-control 33。約 1.4 KB。

次要但零成本的 R 刪除大宗：gates.md（40/41 條 R，8.9 KB 幾乎整檔是 eval_gates.py 的散文鏡像）與 formats.md（80/101 R，約 20 KB 是 eval_state.py／dispatch.py／run_verify.py 的欄位說明）——兩檔合計約 29 KB 可用「見 script docstring」取代。
