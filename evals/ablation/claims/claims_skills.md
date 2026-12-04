# Skills claim audit (skills/*/SKILL.md + references, excluding eval-flow and _deprecated)

Legend: R = already enforced by code/test (deletable); E = mechanically enforceable, not yet enforced (deletable after conversion); J = irreducible judgment.
Script shorthand (all under `.agent-flow/scripts/`): IA=item_accounting.py, TB=test_baseline.py, TL=test_lint.py, EG=eval_gates.py, ES=eval_state.py, FR=flow_rules.py, RC=run_commit.py, RV=run_verify.py, CMG=commit_message_gate.py, RP=review_packet.py, RE=report_envelope_check.py, ST=stats.py, DP=dispatch.py, WL=worktree_link.py, F=flow.py, RS=retro_select.py, CC=cite_check.py, IH=install_harness.py (repo root), PCG=pre_commit_gate.py.
Line column: a line range (`22-29`) means one claim spanning those lines; a letter suffix (`24a`) means several claims on one line.
Frontmatter, headings, pure pointers ("見 X") and worked examples are not counted as claims.

## skills/adversarial-verification/SKILL.md (1370 bytes)
claims 9 — R 0 / E 3 / J 6

| line | claim | class | evidence/proposed check |
|---|---|---|---|
| 10a | 缺少問題或契約時停止並回報 | E | DP `--prompt-file` 讀入後 regex 檢查含「具名問題」「契約」段，缺則 exit 1 |
| 10b | 主 flow 需要反例驗證時可派 adversarial-verifier；輸入含問題、契約、範圍、證據 | J | whether counter-examples are needed is a call |
| 14a | 從契約選反例與合法對照案例，寫輸入、條件、預期 | J | case design needs domain reasoning |
| 14b | 用派工允許的環境對真實程式執行驗證 | J | which environment is "allowed" is contextual |
| 15 | 反例重現時記錄環境、準備、命令、實際結果、違反契約、證據位置 | E | RE.check_envelope: add adversarial-verifier to ENVELOPE_AGENTS, require six section keywords |
| 16 | 無法重現→標未知、記已試條件；不得判為通過；區分事實與推論 | J | deciding "unknown vs pass" needs reading evidence |
| 20a | 只讀取／搜尋／執行不改狀態命令，不修改程式或外部狀態 | E | DP.out_of_scope_changes already diffs `git status` before/after when `--files` given; dispatch read-only roles with empty allow-list → exit 4 on any change |
| 20b | 需要其他權限或環境時停止並回報 | J | agent must recognise a missing permission |
| 20c | 證據足夠或無法取得時停止，交付精簡結果、證據位置、未知 | J | sufficiency is a judgment |

## skills/automate-me/SKILL.md (1800 bytes)
claims 10 — R 0 / E 0 / J 10

| line | claim | class | evidence/proposed check |
|---|---|---|---|
| 8a | 先讀指定規則檔與專案指示，確認目的地；未指定時提出既有位置，不建第二份 | J | choosing a destination is contextual |
| 8b | 不代表授權掃描其他專案對話、私人資料或改全域設定 | J | scope restraint; no run context to hook |
| 10a | 只用本對話與授權範圍歷史；先說明資料範圍，缺口標示 | J | what counts as authorized history is a call |
| 10b | 只讀偏好相關部分，不複製完整對話或敏感內容 | J | relevance filter |
| 14 | 使用者明示長期規則：依原文保留範圍，不要求重複出現 | J | classifying a statement as "explicit rule" |
| 15 | 多次互動可支持的偏好：附來源與重複實例，列為待核對 | J | same |
| 16 | 單次或矛盾訊號：留為情境要求，不升永久規則 | J | same |
| 18 | 每候選含規則、條件、來源；對照既有規則，衝突呈現差異；只留會改行為的內容 | J | conflict detection between prose rules |
| 20 | 先展示草案、目的地、衝突；推測偏好核對前不寫入；已授權部分可直接更新 | J | HITL ordering, authorization recognition |
| 22 | 整併重複、保留未取代規則；回報變更與未採納理由；不自動 commit/push | J | outside a run no gate applies; restraint is behavioural |

## skills/design-comparison/SKILL.md (2396 bytes)
claims 12 — R 0 / E 3 / J 9

| line | claim | class | evidence/proposed check |
|---|---|---|---|
| 10a | 缺少問題或必要資訊時停止並回報 | E | DP prompt-file schema check (named question + requirement section) |
| 10b | 可派 design-architect；重用仍適用的調查結果，只查缺口 | J | reuse decision |
| 14 | 列使用者、操作、I/O、副作用、失敗、限制成契約；查程式確認邊界並附證據 | J | contract derivation |
| 15 | 提出滿足契約的設計，依 CODE_QUALITY 複雜度判準檢查；單一方案足夠就不強加 | J | complexity judgment |
| 16 | 需裁決時先列共同標準再比較；不加無關比較 | J | criteria choice |
| 20a | 有具名設計疑點時交未參與者新 design-architect，不繼承主對話 | E | DP: refuse `--resume` for role design-architect when prompt carries「設計檢查」tag; Codex path set fork none |
| 20b | 不是每個需求都新增設計審查 | J | necessity call |
| 22a | 先從需求與現況建立預期再檢查候選；區分授權新行為與既有行為 | J | reasoning method |
| 22b | 提問附失敗情境、違反需求、證據；無法確認列未知；不憑空加需求 | J | evidence quality |
| 22c | 輸出精簡預期、發現、建議，由主 flow 寫回 Spec；需裁決用既有 HITL | J | routing decision |
| 26a | 只讀取／搜尋／不改狀態；每項結論附檔案行號 | E | DP.out_of_scope_changes for read-only; CC.verify can validate `file:line` citations in the report |
| 26b | 設計已回答且證據足夠即停；不足時列未知、已查範圍、停止條件，不猜 | J | sufficiency judgment |

## skills/impact-analysis/SKILL.md (1582 bytes)
claims 9 — R 1 / E 3 / J 5

| line | claim | class | evidence/proposed check |
|---|---|---|---|
| 10a | 缺少 Spec 時停止 | R | EG.check_task_gate `gate.intent_missing` blocks impact-analyzer when spec_path and spec_inline empty |
| 10b | 缺少具名問題時停止 | E | DP prompt-file check for「具名問題」原文 (hook already knows agent name) |
| 10c | 可派 impact-analyzer；重用仍有效調查，補缺口 | J | reuse decision |
| 14 | 從介面與資料產生處追引用／資料流，跨模組／程序／持久化；記錄查詢方式 | J | tracing depth is judgment |
| 15a | 列影響與消費端，附檔案行號 | E | CC.verify on report citations |
| 15b | 宣稱無呼叫端前記錄搜尋範圍、查詢、零命中；無法確認標未知 | J | search adequacy |
| 16 | 找關鍵安全前提並以實際程式驗證；無法實證標未知 | J | identifying premises |
| 20a | 答案寫入 Spec；其他只讀，不改其他檔案 | E | DP `--files <spec_path>` → out_of_scope exit 4 on any other change |
| 20b | 證據足夠即停；無法取得時回報未知、範圍、缺口 | J | sufficiency |

## skills/restate/SKILL.md (420 bytes)
claims 3 — R 0 / E 0 / J 3

| line | claim | class | evidence/proposed check |
|---|---|---|---|
| 7 | 用自己的話簡短重述目標與問題 | J | paraphrase |
| 9 | 保留明示範圍與限制；資訊不足指出缺少內容，不補成事實 | J | gap detection |
| 11 | 只重述，不提解法或實作 | J | restraint |

## skills/root-cause-table/SKILL.md (1692 bytes)
claims 12 — R 0 / E 8 / J 4

| line | claim | class | evidence/proposed check |
|---|---|---|---|
| 9 | 標 R-NNN 規則改前先讀 RETRO.md 對應條目 | J | id existence is tested (tests/test_docs_consistency.py::test_all_referenced_retro_ids_exist) but "read before change" is a reading act |
| 15 | 知識不足 row | E | BUGLOG lint: 分類 field must be one of the 8 enum names (the 說明／預防 columns are guidance that could move to RETRO) |
| 16 | 疏忽 row | E | same enum lint |
| 17 | 複製貼上 row | E | same |
| 18 | 架構限制 row | E | same |
| 19 | 需求模糊 row | E | same |
| 20 | 趕工 row | E | same |
| 21 | 時序耦合 row | E | same |
| 22 | 驗證盲點 row | E | same |
| 27 | 為什麼寫出有問題的程式碼 | J | causal reasoning |
| 28 | 個案還是系統性 | J | pattern judgment (BUGLOG grep helps but does not decide) |
| 29 | 現有流程能否提前攔截 | J | tooling judgment |

## skills/sharpen/SKILL.md (1472 bytes)
claims 8 — R 0 / E 0 / J 8

| line | claim | class | evidence/proposed check |
|---|---|---|---|
| 8 | 找資料／方法／完成結果缺口；可查事實先查，不交使用者 | J | gap identification |
| 10 | 先簡述目標／限制／品質再改寫；保留範圍、交付物、決策；不強填欄位 | J | rewriting |
| 12a | 技術選擇可實驗時要求執行者做最小原型；原型非交付物 | J | experimentability |
| 12b | 無法實驗的取捨列選項留使用者；不把未知寫成事實 | J | same |
| 14a | 只深化原目標；額外功能／重構不納入必要範圍 | J | scope |
| 14b | 建議改範圍時分開列為待裁示；不以專業標準覆寫使用者方向 | J | same |
| 16a | 輸出理由與改寫提示詞；只改寫，同時授權才繼續 | J | authorization recognition |
| 16b | 改寫不增加外部操作授權，不取代既有 gate | J | restraint |

## skills/structural-correction/SKILL.md (1412 bytes)
claims 8 — R 0 / E 2 / J 6

| line | claim | class | evidence/proposed check |
|---|---|---|---|
| 10 | 審查後可派 retro；輸入含問題、契約、證據、歷史理由；缺證據標未知 | J | dispatch decision |
| 14 | 描述重複錯誤、條件、根因，附來源；核對歷史理由是否仍適用 | J | causal analysis |
| 15 | 先求結構約束；不足再考慮測試或文件；不把無證據效果當已證實 | J | design judgment |
| 16a | 可執行且可檢驗的約束依 retro 格式記錄，保留連結 | E | write-time lint using RS.parse_entries on retro/RETRO.md (today only parsed at select time) |
| 16b | 結構改善建議交主 flow 裁決，不自行實作 | J | restraint |
| 20a | 只修改 retro/RETRO.md，不改其他檔案 | E | DP `--files retro/RETRO.md` → out_of_scope exit 4 |
| 20b | 完成有證據約束後停止回報 | J | completion judgment |
| 20c | 無法取得證據時停止，回報未知、範圍、缺口 | J | same |

## skills/system-investigation/SKILL.md (2358 bytes)
claims 12 — R 0 / E 4 / J 8

| line | claim | class | evidence/proposed check |
|---|---|---|---|
| 10a | 缺少問題或模式時停止 | E | DP prompt-file check for 問題原文 + 模式 (理解／原因) |
| 10b | 可派 system-investigator；已有調查仍適用時重用摘要 | J | reuse |
| 14 | 理解模式：從入口追呼叫、分支、邊界；追輸入轉換與副作用；每步附位置 | J | tracing |
| 15 | 原因模式：先確認現象，查程式／測試／提交；核對歷史前提；區分三類；無證據不寫推測 | J | historical reasoning |
| 17 | why 優先查引入 commit／PR／決策紀錄；現有程式不證明動機；無存取列缺口 | J | source selection |
| 19a | 回報分「紀錄明載」「目前事實」「依證據推論」「未知」 | E | RE.check_envelope: require the four labels for system-investigator (same pattern as task-verifier two-section check) |
| 19b | 歷史主張附 commit／連結；推論附依據；前提已變分開說明；回答≠授權改設計 | J | attribution quality |
| 25a | 只讀取／搜尋／不改狀態 | E | DP.out_of_scope_changes with empty allow-list |
| 25b | 每項結論附檔案行號或證據位置；記錄搜尋範圍 | E | CC.verify on citations |
| 25c | 問題已回答且證據足夠即停 | J | sufficiency |
| 25d | 資料不足時停止，標未知、範圍、停止條件，不猜 | J | same |
| 25e | 不複製完整對話 | J | content restraint |

## skills/verification-recipe/SKILL.md (2566 bytes)
claims 15 — R 5 / E 1 / J 9

| line | claim | class | evidence/proposed check |
|---|---|---|---|
| 10 | 配方不是測試、不進 suite、不被 baseline 計數 | R | TB.is_test_file L552 requires `.py` + test naming; `verify/*.md` never selected; IH EXCLUDE_PATHS `/verify` keeps it untracked |
| 14 | 專案有可本地啟動的使用者入口且 verify/ 無配方時建立 | J | "has a user entry" is a judgment |
| 15 | 配方只建一次；入口或啟動方式變了才改 | J | change detection on prose |
| 16 | 不能本地啟動→不建配方；item 用 `--observed-evidence pending-manual:<步驟>` | R | IA.OBSERVED_EVIDENCE_RE L97 accepts `pending-manual:`; F.status L208 lists pending_manual (trigger condition itself is J) |
| 20 | 盤點 README／啟動腳本／路由；答四題 | J | discovery |
| 21-26 | 寫 verify/<app>.md 五節固定（啟動／就緒／操作／證據／清理） | E | lint: `verify/*.md` must contain the five headings; 證據 paths under `run/<run_id>.verify/` |
| 27 | 實跑一次：啟動→就緒→一個入口→證據→清理；任一步失敗不交付 | J | pass/fail of a manual run |
| 28 | verify/ 與 run/ 不進版控，由 harness git exclude 管理 | R | IH.EXCLUDE_PATHS (`/verify`, run/, task/) written to info/exclude |
| 32 | 交付時 `--observed "<…>" --observed-evidence file:<路徑>` 或 `ran:<…>` | R | IA.validate_observed L100; FR.requires_observed L75 |
| 33 | 截圖類證據主 flow 要打開看一眼再記自查 | J | human-like visual check |
| 34a | 不新增測試檔取代配方 | J | intent of a test file |
| 34b | 既有自動化功能測試照常是 step 5 硬 gate | R | FR.validate_credentials local_test_passed; EG archive gate |
| 38 | 不自建平行 runtime；起不來就 pending-manual | J | restraint |
| 39 | 不為配方寫單元測試 | J | restraint |
| 40 | 不裝新瀏覽器工具到專案內 | J | restraint (could be E via dependency diff lint, low payoff) |

## skills/skill-slimming/SKILL.md (3587 bytes)
claims 16 — R 2 / E 2 / J 12

| line | claim | class | evidence/proposed check |
|---|---|---|---|
| 8 | 核心取捨：省 token vs 失去控制；不划算停手 | J | cost judgment |
| 12 | 瘦身對象＝會進 context 的 prose（skills、references、roles、ROUTER） | J | scope definition (tests/test_prose_lint budgets cover same file set but do not define "slimming scope") |
| 13 | script／tests／fixtures／run 不屬瘦身對象 | J | same |
| 14 | 動工前列出檔案清單與行數 | E | trivial script (`wc -l` over list) emitted into run report |
| 18 | 只改表述不改語義；語義變＝需求變更須裁決 | J | semantic equivalence |
| 20 | 硬性 gate 語句連措辭少動（hook stderr 可能引用原文） | J | which sentence a hook quotes is not indexed |
| 21 | 憑據要求句不可刪 | J | semantic category |
| 22 | HITL／防濫用句冗餘是刻意 | J | same |
| 23 | 標 R-NNN 規則改前讀 RETRO 對應條目；標記保留 | J | id existence tested (test_docs_consistency) but reading is an act |
| 27 | 單一枚舉點（R-007）：重列收斂到一處；指向時不 inline 推導 | E | duplicate-paragraph detector across skills/roles (tests/test_evalflow_structure.py::test_safety_rules_have_one_reachable_source already does it for 12 named anchors) |
| 28 | 投放路徑（R-002）：搬動後確認載入路徑仍讀得到 | R | tests/test_evalflow_structure.py::test_stage_rules_are_on_mandatory_load_path; tests/test_agent_refs.py::test_all_refs_exist |
| 32 | 剩餘可壓 token < 核對成本→停手 | J | cost estimate |
| 33 | 停手留痕三要素 | J | content of the note |
| 37 | 逐條語義保持核對（原句→新句） | J | semantic diff |
| 38 | 部署副本同步，貼 `diff -q` 憑據；漏同步 doctor 會報 | R | doctor.check_skills_sync L57 compares repo skills/ with deploy copy content |
| 39 | 回報行數對照與停損留痕 | J | report content |

## skills/bug-diagnosis/SKILL.md (7758 bytes)
claims 44 — R 0 / E 12 / J 32

| line | claim | class | evidence/proposed check |
|---|---|---|---|
| 8 | 各 Phase 不可跳過，除非明文寫出理由 | J | phase completion is not recorded anywhere |
| 10 | R-NNN 改前讀 RETRO | J | see root-cause-table L9 |
| 18 | 無回授迴圈命令前禁止進假設階段 | J | no diagnosis artifact exists to gate on |
| 22-29 | 八種迴圈構造方式依序嘗試 | J | menu of techniques |
| 33 | Phase 1 完成＝一條命令、已實跑一次、記下指令與輸出 | E | diagnosis record (BUGLOG optional fields) could require `loop:<cmd>` + exit code; lint |
| 35 | 會紅：驅動真實 bug 路徑 | J | semantic |
| 36 | 確定性；非確定性改為拉高重現率（100 次、加壓、縮時窗） | J | technique choice |
| 37 | 快：秒級 | J | (timing could be measured if loop recorded; low payoff) |
| 38 | agent 可自跑 | J | — |
| 42 | 建不出迴圈：明說、列已試方法、向使用者要 (a)(b)(c)；不進 Phase 2 | J | HITL |
| 50 | 失敗模式符合使用者症狀而非鄰近錯誤 | J | — |
| 51 | 重現穩定 | J | — |
| 52 | 記下精確症狀供 Phase 5 對比 | J | — |
| 56 | 最小化：逐項削減，每削一項重跑 | J | — |
| 58 | 完成判準：每個殘留元素都承重 | J | — |
| 60 | 最小化雙重回報（假設空間縮小、回歸素材） | J | explanatory |
| 66 | 一次列 3–5 個假設並排名 | E | countable only if a diagnosis record schema exists (hypotheses list); then lint 3≤n≤5 |
| 68-72 | 每假設可否證，固定「若 X 則 Y」格式；寫不出捨棄 | J | falsifiability |
| 74 | 兩次修正依賴同一前提且未過同一驗證→先寫共同前提與證據；不加修正額度 | J | — |
| 76 | 先向使用者回報排名再開驗；不在場按自排名續 | J | HITL |
| 82 | 每次只改一個變數；探針對應假設 | J | — |
| 84-87 | debugger > 針對性 log；禁止 log 全部再 grep | J | — |
| 89 | debug log 加唯一前綴 `[DEBUG-<4位>]` | E | pre-commit grep: block staged diff lines containing `[DEBUG-`; none exists (grep in scripts/ = 0 hits) |
| 91 | 效能問題：基線量測＋bisect，不靠 log | J | — |
| 99 | 先寫回歸測試轉紅，再修轉綠，再用原始情境重跑 | J | red-first ordering cannot be observed after the fact |
| 101 | 無正確 seam 本身是發現；不塞假信心測試 | J | — |
| 105 | 用原始情境重跑迴圈確認轉綠 | J | — |
| 106 | `grep [DEBUG-<碼>]` 確認已清 | E | same pre-commit grep as L89 |
| 107 | 拋棄式 harness 已刪 | J | what is a harness file |
| 108 | 正確假設寫進 commit message | E | CMG: for bugfix commits require a `根因:` line (needs bugfix marker) — low payoff |
| 112 | 交 writer 時依 dispatch-control 引用案例與驗收命令 | J | pointer + judgment |
| 114-118 | 診斷結論固定三行（根因／影響面／修法） | E | ES init-run / tier0: regex on `--spec-inline` for the three labels when bugfix |
| 120 | 三行即 spec_inline，帶入 Router 前判 | E | same regex; ES L177 only checks nonempty |
| 124-126 | 預防問：答案去 retro 兩層制 | J | — |
| 132a | 修完 append 一行到 retro/BUGLOG.md，固定格式與分類 | E | BUGLOG lint (regex `- YYYY-MM-DD［path］<enum>：…`); no script touches BUGLOG today (only WL links it) |
| 132b | 不 spawn agent、不寫約束句 | J | restraint |
| 133a | 選填追溯欄位：原 run ID、審查方式、漏查點、回歸測試位置 | E | same BUGLOG lint (optional fields) |
| 133b | 未知填「無記錄」，不由審查通過推定漏查點；不改既有條目 | J | — |
| 134 | worktree run 內不 append，條目隨回報帶回 | J | parallel-run coordination |
| 135a | append 前 grep 同模組或同分類舊條目 | E | `buglog_append.py` doing the grep |
| 135b | 命中→提煉約束句進 RETRO.md，BUGLOG 尾註 `↑RETRO` | E | same script flags hit and demands RETRO entry (the sentence itself is J) |
| 136 | 再次命中已註記條目→檢視既有 RETRO 條目是否加嚴 | J | — |
| 137 | 升級判定是機械 grep，不是模型裁量 | E | same script |
| 138 | 循環內 reviewer 🔴 的 retro 規則不變 | J | pointer |

## skills/eval-flow-resume/SKILL.md (4791 bytes)
claims 24 — R 14 / E 1 / J 9

| line | claim | class | evidence/proposed check |
|---|---|---|---|
| 8 | 恢復只讀檔案狀態，不讀對話記憶；衝突以檔案為準 | J | — |
| 14 | 掃 run/*.json 列 in_progress／ready_to_commit；aborted／failed 不列 | R | F.active_run_candidates L34 via FR.PENDING_STATUSES; EG.check_other_runs |
| 15 | eval_state.json 的 run_id 須對上 manifest，否則回報 | R | F.status L354 "熱狀態屬於其他 run" → blocked |
| 16 | 多個 in_progress→列給使用者選 | R | F.select_run L115 "expected one active run, found N; use --run-id" |
| 17 | 一個都沒有→回報結束 | R | F.select_run / `flow.py active` |
| 19a | 定位後依 FLOW_CLI 唯讀下一步建議查詢一次 | R | F.next_step L287 (`flow.py next`) |
| 19b | 工具缺失時回報並繼續三源核對，不建新 run | J | — |
| 19c | handoff 前確認原 agent 與子程序已停止寫入 | J | — |
| 21 | ready_to_commit：HEAD 變且唯一 Run-Id→finalize；未變→提交再 finalize；不匹配停 | R | RC.commit L163-205 + RC.finalize L114 + RC.matching_commit L52 |
| 25a | adaptive-v1 不建 eval_state | R | ES.cmd_init_run L197; FR.adaptive_tier1 |
| 25b | 依 manifest 授權計畫、review_reasons、完成度核對剩餘項目 | J | — |
| 26 | init 未開始時依 Tier 1 路徑判待裁示；無問題可 start-run | R | ES.cmd_start_run L224; EG._runs_before_hitl hint L81 |
| 28a | decomposed ≠ HITL 曾確認，不補造確認時間 | R | FR.plan_timestamp L27 keeps plan_recorded_at separate from hitl_confirmed_at |
| 28b | 已有獨立審查原因不可降回自查 | R | FR.validate_self_review L34 raises when review_reasons present |
| 29a | 無有效自查快照、驗證失敗或來源變動→先重做驗證 | R | FR.validate_self_review requires snapshot; RV --reuse L192-225 refuses stale |
| 29b | 不因中斷替 adaptive 加派 checker | J | — |
| 37 | 派工同任務同角色優先續用原 agent；Codex fork none；交接不傳完整對話 | J | DP `--resume` exists but choosing continuation is a call |
| 38 | 已 passed 的 sub_task 不重跑、staged 不動 | J | (ES set-status has no transition guard) |
| 39 | 完成度須三源交叉（狀態檔、工作樹、git log） | J | — |
| 40 | 三源不一致不可 checkout／restore／reset／stash／刪檔 | E | EG Bash gate (L551) only intercepts `git commit`; extend to block those git verbs while a run is pending |
| 41 | hook gates 照常生效 | R | EG.run_hook unconditional |
| 42 | step 只保證走到，不保證完成；先核對證據 | J | — |
| 43 | 恢復後先回報 run 現況摘要 | R | F.status prints run_id/phase/sub_task summary (the act of reporting is trivial) |
| 44 | failed／aborted 不自動恢復；使用者明示才接手 | R | EG.check_other_runs L181 docstring + F.active_run_candidates exclude them |

## skills/eval-flow-resume/references/legacy-cycle.md (5585 bytes)
claims 24 — R 13 / E 1 / J 10

| line | claim | class | evidence/proposed check |
|---|---|---|---|
| 3 | phase 值域 init→decomposed→completed；依 task_file／hitl_confirmed_at 定位 | R | FR.PHASES L13; FR.manifest_phase L82; FR.plan_timestamp |
| 7a | init：保持 init；分拆完用 hitl-confirm 推進；不因 task_file 非空直接改 phase | R | ES.cmd_hitl_confirm L591 (requires task_file L621, sets phase); EG.check_task_gate "不直接改 manifest.phase" |
| 7b | 已有確認卻仍 init→回報不一致，不覆寫 | R | ES L623 refuses when hitl_confirmed_at already set |
| 8 | decomposed：核對開始憑據與現場再進 Step 3；舊 run 明列未知 | J | — |
| 9 | completed：eval_state 仍在→收尾被中斷，補歸檔 | R | CMG blocks commit "eval_state.json 尚未歸檔"; RC.prepare L95 |
| 11 | 舊 phase risk_done／usage_confirmed 映射為 init | R | FR.manifest_phase L94 |
| 12 | 無 phase 欄→依 task_file 推導 | R | FR.manifest_phase L98 |
| 13 | 舊 Tier 1 init＝卡在輕量 HITL；≤2 tasks ≤8 items 直建門檻 | E | threshold is not checked anywhere; IA.parse_items could count tasks/items and warn |
| 17 | 續跑前核對剩餘 DoD、未解失敗、有效證據；中斷非重跑理由 | J | — |
| 19 | 讀 eval_state 找 in_progress 的頂層 task | R | ES.find_subtask; F.status |
| 20 | 無 in_progress 且有未開始→從下一 task 步驟 1 | R | F.next_step |
| 21 | 全部 passed→執行 step 6 收尾 | R | F.next_step (wrap-up action) |
| 22 | git diff --cached 還原現場；reviewing 但 staging 空→回報 | J | consistency judgment |
| 27 | writing→重跑步驟 1 | J | — |
| 28 | reviewing→審查不落檔，重跑該輪 | J | — |
| 29 | fixing→同 reviewing | J | — |
| 30 | verifying→同 reviewing | J | — |
| 31 | testing→回步驟 5；失效項目重驗；重用依條件 | R | RV --reuse validates command/snapshot/env before reuse (L192-225) |
| 32 | scoring→依 testing 核對四項憑據 | R | FR.validate_credentials L104 |
| 33 | done→核對憑據齊全才記 passed | R | FR.validate_credentials enforced at archive/commit (ES set-status itself has no guard) |
| 35 | 有 review checkpoint 可增量重審；無結論仍重審 | R | review_delta.py capture/reviewed/diff |
| 37 | review_reds 無值＝首輪；有值＝至少一輪 | J | inference rule about recorded data |
| 39-41 | 三項已知缺陷（誤降 checker、輪數歸零、reviewing 多付一輪） | J | informational |
| 43 | 接手者須知情，不自行發明補償 | J | — |

## skills/usage-scenario-analysis/SKILL.md (8490 bytes)
claims 44 — R 3 / E 10 / J 31

| line | claim | class | evidence/proposed check |
|---|---|---|---|
| 9a | 具名問題觸發：主 flow 附問題原文才呼叫 | E | DP prompt-file check for 問題原文 (hook knows subagent_type) |
| 9b | 主 flow 不直接跑此 skill | J | — |
| 11 | R-NNN 改前讀 RETRO | J | — |
| 13 | 從角色、操作、結果盤點情境；未定列開放問題 | J | — |
| 15 | 情境 id 供對映；開放問題供裁示 | J | — |
| 21a | 輸入＝問題原文＋manifest spec_path 的 Spec | J | — |
| 21b | spec_path 與 spec_inline 皆空→中止 | R | EG.check_task_gate `gate.intent_missing` blocks usage-analyzer |
| 22a | 答案寫進 Spec，不產 usage/<run_id>.md | E | EG write gate: deny Write to `usage/` for usage-analyzer (today usage/ is exempt prefix L71) |
| 22b | usage_report_path 維持 null 屬正常 | R | ES.cmd_init_run L205 sets None; EG L154 gate removed |
| 23 | 答案隨分拆後合併 HITL 一次確認 | R | ES.cmd_hitl_confirm single gate; no other confirm command exists |
| 29 | 窮舉 actor，別只想人類 | J | — |
| 31 | 人類角色按權限層級各算一個 | J | — |
| 32 | 系統／排程 | J | — |
| 33 | 外部系統 | J | — |
| 34 | 維運／管理 | J | — |
| 36 | 檢驗：被副作用影響的 actor 也是來源 | J | — |
| 42 | 每角色 happy path 序列＋穩定 id | J | — |
| 44 | 寫「前置→操作→預期」 | J | (format could be linted with the output lint at L121-150) |
| 45 | 一角色可多條 happy path | J | — |
| 47 | 不能獨立 demo→拆 | J | — |
| 53 | 對每 happy path 套清單，命中開新情境 | J | — |
| 57-65 | 九面向觸發問法表 | J | checklist of questions |
| 67 | 每 happy path 至少問中途失敗與重複提交 | J | — |
| 73-77 | 每情境寫 Input／Output／副作用 | J | — |
| 79 | 副作用不可省略 | E | output lint: each `### <id>` block must have `I/O:` line containing `副作用` |
| 81 | 非功能性質列為正確性需求時須追到消費點並附 file:line | E | CC.verify on `file:line` citations in the Spec section |
| 83 | 下游依 key 重定位→性質非需求，記「已排除假需求＋理由」(R-016) | J | — |
| 89 | 讀／寫哪些既有模組 | J | — |
| 90 | 會不會改既有行為 | J | — |
| 91 | 共用 service／資料表 | J | — |
| 93 | 答不出哪個現有功能會壞→未盤清 | J | — |
| 99 | 開放問題集中成清單 | J | — |
| 101 | 每筆含問題、預設傾向、A vs B 影響；不默默假設 | J | (format lintable; content judgment) |
| 103 | 正確性假設清單另列一節，逐條附證據 | E | output lint: section `## 正確性假設清單` present and non-empty or「無」 |
| 105 | 差異寫不出的假設標「疑似非需求」 | J | — |
| 106 | 裁示前保留假設與證據缺口 (R-016) | J | — |
| 112 | 核心情境大寫字母 | E | regex lint on `### <id>` headings |
| 113 | 異常變體後綴 `C-err1`、`A-edge1` | E | same regex |
| 114 | id 全程穩定；task item 用 `情境: <id>` 回指 | E | cross-check script: ids in Spec section vs `情境:` fields in task file |
| 115 | 情境無 item 對映→回頭對帳 | E | same cross-check script |
| 121-150 | 輸出格式五節（角色／情境／互動點／正確性假設／開放問題） | E | section lint on the Spec section |
| 156 | 反模式：歧義默默假設、開放問題空 | J | — |
| 157 | 反模式：報告複述 Spec | J | — |
| 158 | 反模式：顆粒過粗或過細 | J | — |

## skills/task-decomposition/SKILL.md (19166 bytes)
claims 86 — R 3 / E 23 / J 60

| line | claim | class | evidence/proposed check |
|---|---|---|---|
| 9a | 超門檻才派 task-decomposer；≤2 tasks ≤8 items 主 flow 直建 | E | IA.parse_items count → warn when agent dispatched under threshold |
| 9b | 主 flow 不直接跑此 skill | J | — |
| 11 | R-NNN 改前讀 RETRO | J | — |
| 13 | 拆成小到一次寫對、獨立驗收的單位 | J | — |
| 15a | 一律從 manifest 讀 spec_path，不自行重組 | J | — |
| 15b | usage_report_path null 屬正常，不以此中止 | R | ES L205; EG L154 |
| 15c | 若具名問題曾觸發 analyzer，答案已在 Spec | J | — |
| 16a | 輸出 task/YYYY-MM-DD-<run_id>.md | E | ES init-run `--task-file` regex against run_id |
| 16b | 每 task ≤5 item | E | IA.parse_items already groups by task_id → add count check |
| 16c | 每 item 對映一個情境、可獨立 diff 審查 | J | — |
| 18 | 拆分前依 decision-readiness 檢查；缺口交主 flow；不自創行為；不重問 | J | — |
| 26 | 每 task 最多 5 item，超過拆 task | E | same as 16b |
| 27 | 每 item ≤300 行估計，超過拆 item | E | regex `~(\d+)行` per item → fail >300 |
| 29 | 300＝新增＋修改，不含 lockfile／migration 樣板 | J | — |
| 31 | 驗證依 test-strategy 規劃；純設定不強拆測試 item | J | — |
| 33 | 安裝／遷移 item 契約須說明重跑預期；不一律要求冪等 | J | — |
| 35 | 每條需求綁適用證據；優先沿用既有測試 | J | — |
| 36 | 跨 item 行為須整合層證據；具名盲點才補 | J | — |
| 37 | 無證據的新行為 item 自檢不通過即補方案 | J | — |
| 38 | step 5 核對證據；Tier 1 可實跑 | J | — |
| 40 | fixture 逐區塊附 producer 行號依據 | E | lint: fixture files under tests/fixtures must carry `依據 <file:line>` comments; CC.verify validates them |
| 41 | fixture 為測試實際載入的 single source | E | lint: no duplicate fixture file content (hash) |
| 43 | 契約表 2~4 條核心＋至少 1 條邊界 | E | RP.select_task already rejects empty 契約; extend: count `；`-rows 3..5 and require `[邊界]` |
| 45 | 邊界＝不同回傳／副作用分支的輸入 | J | — |
| 46 | 可觀察效果＝回傳＋副作用，不含內部細節 | J | — |
| 47 | 每 row 須有適用證據；不逐 row 新增測試；writer 建議補表 | J | — |
| 48 | 契約表是測試失敗仲裁基準；表可增補 | J | — |
| 49 | 契約表由拆分者推導，不是 writer 詮釋 | J | — |
| 50 | ≥2 輸入面時須含組合 row | J | detecting independent input axes |
| 54 | 刪功能／改行為時必讀 behavior-changes.md | J | pointer+judgment |
| 56 | 同句投放 ≥2 語境時核對語義碰撞 (R-006) | J | — |
| 62 | 一核心情境→一 task | J | — |
| 64 | happy path→主 task | J | — |
| 65 | 邊界 <100 行併入；成體系獨立 task | J | — |
| 66 | 共用基礎抽前置 task | J | — |
| 68 | 不能獨立 demo→切割線錯 | J | — |
| 74 | 寫 code 前估行數（檔案×職責） | J | — |
| 78-83 | 粗估行數表（6 列） | J | heuristics |
| 85 | 測試預算綁契約 row 數 | J | — |
| 87 | ×2 校準；寧高估 | J | — |
| 89 | ≥150 觸發 fan-out、>300 再拆 | E | regex on `~N行`: flag [P] items ≥150 and any >300 |
| 91 | 觸及 >3 檔→拆 | E | count `files:` entries >3 → warn |
| 93 | diff 超一螢幕→拆 | J | — |
| 101 | 分層切 | J | — |
| 102 | 職責／函式群切 | J | — |
| 103 | happy-path vs 邊界切 | J | — |
| 104 | CRUD 拆讀寫 | J | — |
| 106 | task >5 item：功能切片→分層→前置抽離 | J | — |
| 112 | 演算法密集判準：≥3 步且資料流依賴 | J | — |
| 114 | 此類 item Spec／spec_inline 須附偽代碼骨架；DoD 只指向 | J | — |
| 116 | writer 是執行者不是推導者 (R-017) | J | — |
| 122 | 寬幅重構必讀 wide-refactor.md | J | — |
| 126-128 | [P] 條件：不共用檔案、無資料依賴 | E | file overlap among `[P]` items computable from `files:`; data dependency stays J |
| 129 | depends 標註；前置 task 不可標 [P] | E | lint: item with `depends:` must not carry `[P]` |
| 130 | frontier 排程：可開工＝depends 全完成，非編號序 | J | (F.next_step does not schedule by depends) |
| 131 | depends 描述邊、[P] 描述可同派 | J | — |
| 132 | 標 depends 的 item 不標 [P] | E | same lint as 129 |
| 134 | fan-out 門檻：≥2 個 [P] 且各 ≥150 行 | E | same regex as 89 |
| 136 | 不足門檻退回循序；估不準不 fan-out | J | — |
| 138 | 兩個 [P] 會撞同檔→不是 [P] | E | same as 126 |
| 145-166 | task 檔格式：## Task N、- [ ] N.M、DoD、契約、退場、情境、~行、files | R | RP.select_task L56-93 enforces headings, unique items, non-empty DoD, non-empty 契約/退場 when present; IA.parse_items L30 enforces item id↔task |
| 168 | 範本測試 item 僅證據不足時建立 | J | — |
| 169 | 實驗步驟與交付分開；遵守 WORK_RULES「Task 中的實驗」 | J | — |
| 170 | item 完成後標 [x] | R | IA.parse_items accepts `[ xX]`, checkbox excluded from identity |
| 171 | 每 item 四要素（行數、檔案、DoD、情境） | E | lint: require `~N行`, `files:`, `DoD:`, `情境:` per item (DoD already R) |
| 172a | 退場行每實作 item 必含；無則 none | E | RP checks non-empty only when present → make mandatory |
| 172b | 有作廢清單時退場不得為 none | J | needs Spec reading |
| 172c | writer 同 run 刪除列出測試；審查核對已消失 | E | script: tests named in 退場 must not exist at commit |
| 173 | 每 item ≤12 邏輯行；DoD ≤5 條 | E | lint counting DoD entries and logical units |
| 174 | 超標＝實作細節誤入，瘦身或再拆 | J | — |
| 175 | row >5 以再拆消化，不砍邊界 | J | — |
| 176 | DoD／契約禁評價詞（正常／完善／正確…）除非緊跟判準 | E | regex lint on DoD/契約 lines: banned words not followed by `＝` |
| 177 | 評價詞是逃逸口 | J | explanatory |
| 178 | 只能由 step 5 實跑產生憑據的 DoD 尾標 `[憑據:step5]` | J | which DoD needs runtime evidence |
| 179 | 記號定義住本 skill；消費住 task-verifier／step 5 | J | pointer |
| 180 | 可自動驗的條目不得標 | J | — |
| 181 | DoD 不內嵌替換全文／程式碼 | E | lint: no code fence or `=`-assignment lines inside DoD |
| 182 | 自足性＝指向式引用，不重述報告 | J | — |
| 188 | 反模式：無估行數／灌水／>3 檔宣稱 <300 | E | same lints as 91/171 |
| 189 | 反模式：task 塞滿 5 item 湊數 | J | — |
| 190 | 反模式：整包描述無邊界 | J | — |
| 191 | 反模式：邊界整包吞進 happy-path | J | — |
| 192 | 反模式：[P] 共用檔案 | E | same as 126 |
| 193 | 反模式：前置基礎沒抽出 | J | — |
| 194 | 反模式：寬幅重構硬拆縱切 | J | — |
| 195 | 反模式：task 檔重述報告 | J | — |

## skills/task-decomposition/references/behavior-changes.md (3261 bytes)
claims 16 — R 1 / E 2 / J 13

| line | claim | class | evidence/proposed check |
|---|---|---|---|
| 1 | 刪功能時 grep 盤出相關測試，按主題三分類 | J | topic classification |
| 2 | A 主題＝被刪行為→隨功能刪 | J | — |
| 3 | B 順帶斷言→只拔斷言行 | J | — |
| 4 | C 無關→不動 | J | — |
| 5 | 分類清單寫進 DoD | J | — |
| 6 | A 類刪完導致模組零覆蓋→回報 | E | script: after deletion `TB related --files <module>` empty → warn |
| 7 | 此類需求不進並行／fan-out | J | — |
| 8 | 附註：A 類大量＝歷史債 | J | explanatory |
| 10 | 有意行為變更時 Spec 須列作廢舊行為清單 | J | — |
| 12 | 拆分者核對隱含變更未列→回頭補清單 | J | — |
| 13 | 用 `test_baseline.py related --files` 預算受影響測試，標在實作 item | R | TB.cmd_related L612 (annotation placement is J) |
| 14 | 時序：writer 交付後、git add 前，快 model 同步舊測試，一併 staged | J | ordering of steps |
| 15 | staged 理由：reviewer 審得到 | J | — |
| 16 | writer 不碰舊測試；step 5 照跑 | J | — |
| 17 | 時序不變量：唯一無死結位置 | J | explanatory |
| 18 | local_test_evidence 逐條列測試檔＋對照 row | E | regex on local_test_evidence (`<path>::<row>` pairs) |

## skills/task-decomposition/references/wide-refactor.md (1040 bytes)
claims 5 — R 1 / E 1 / J 3

| line | claim | class | evidence/proposed check |
|---|---|---|---|
| 3 | 三判準全中才適用 expand–contract | J | — |
| 5 | expand：新形式並存，一個 item | J | — |
| 6 | migrate：按爆炸半徑分批，批間 check 綠 | J | — |
| 7 | contract：grep 零殘留後刪舊形式 | E | script: grep old symbol → must be 0 hits before contract item delivers |
| 9 | Tier 0 門檻以 ROUTER 為準 | R | ES.cmd_tier0 L747 enforces ≤3 files／≤80 lines from git diff |

## skills/test-strategy/SKILL.md (23929 bytes)
claims 92 — R 35 / E 1 / J 56

| line | claim | class | evidence/proposed check |
|---|---|---|---|
| 8 | gate 條件＝無新增穩定失敗，非全綠 | R | TB.cmd_check L420 |
| 9 | 判定由 test_baseline.py 執行 | R | TB |
| 11 | R-NNN 改前讀 RETRO | J | — |
| 15 | Tier 決定分析深度；規劃時列每條 DoD 驗證方法並貼進 writer 約束區 | J | — |
| 17a | 交付必附 --observed／--observed-evidence；ran:／file:／pending-manual:；status 列待人工 | R | IA.validate_observed L100, OBSERVED_EVIDENCE_RE L97; FR.requires_observed; F.status L208 |
| 17b | 合成案例、直接呼叫內部函式、「元素存在」不算證據；配方依 verification-recipe | J | — |
| 18 | 純基礎設施設定用設定檢查；不強加 Docker／測試框架 | J | — |
| 19 | 程式行為變更保留相關測試；混合任務逐部分取證 | J | — |
| 20 | 純重構：先確認契約，完成後相同契約核對 | J | — |
| 21 | SSL 範例：語法檢查≠部署成功；授權不明不遠端變更 | J | — |
| 22 | 擴大驗證前記缺口、手段、停止條件；不建新環境除非必要 | J | — |
| 23a | 全部證據齊全才收尾；缺必要證據不得標通過或完成 | R | FR.validate_credentials; IA.validate_results (pending needs reason); run_evidence.check_items "partial 不可標為 completed" |
| 23b | 環境／權限缺失記受阻原因；設定準備與部署 DoD 分開 | J | — |
| 24a | 證據記命令、時間、環境、結果；exit 0 不足；複合命令任一失敗須非零 | J | — |
| 24b | 用 run_verify.py 執行並存快照；schema 2；prepare→Run-Id commit→finalize | R | RV; RC.prepare/commit/finalize; CMG trailer check |
| 24c | 遠端狀態不在快照，不得自動 --reuse | R | RV L135 refuses --reuse for live commands |
| 28 | 只優先四項 Desiderata | J | — |
| 30 | 失敗時看不到錯誤行為就不寫 | J | — |
| 34 | Behavioral：斷言回傳／exit／副作用，不鎖訊息全文 | J | TL message-literal only warns on ≥12 Chinese chars; rest is judgment |
| 35 | Structure-insensitive：公開介面，mock 只在邊界 | J | TL internal-coupling covers assert_called/_private only |
| 36 | Writable：沿用既有；新增寫 `new:<fn>\|<why>`；test_growth_ratio | R | IA.EVIDENCE_RE L86; RV.test_growth_ratio L45/L262 |
| 37 | Specific：一測試一主題；參數化 | J | — |
| 39 | lint 兩條只警示；`# testlint: allow` 豁免並留痕 | R | TL.WARN_RULES L27, ALLOW_PRAGMA L26 (reviewer 🟡 is J) |
| 43-47 | adaptive Tier 1：驗證範圍仍適用；可自修可定位錯誤；不加派 checker | J | — |
| 51 | 外部答案解析必讀 external-results.md | J | pointer |
| 55 | 扣除既有失敗前必讀 baseline.md；不得補造既有失敗 | R | TB._trusted_baseline L221 rejects edited/foreign baselines |
| 59 | writer 依變更跑相關測試；mine 不替代完整相關測試 | J | — |
| 63 | 阻塞 gate 是功能自動化測試，非 UI 實機 | R | FR.validate_credentials local_test_passed |
| 65 | UI 實機 best-effort 不阻塞 | J | — |
| 66 | 不手刻平行 runtime | J | — |
| 67 | 定位依據 R-014 | J | — |
| 68 | [憑據:step5] 條目備不妥→列待使用者驗收，裁決記入 evidence | J | — |
| 69 | 此路徑非豁免，不觸發 test_policy | J | — |
| 73 | Tier 2 實作期跑相關、提交前全套；輸入未變可重用 | J | — |
| 77a | --reuse 須同 target；mine 不落快照不可重用 | R | RV reuse checks L192-225; TB.cmd_mine writes no file |
| 77b | 跨 task／manifest 不自動轉用；純設定由 run_verify 跑設定檢查 | J | — |
| 79a | 對本次 Python 檔執行 formatter 檢查，run_verify 留痕 | R | PCG runs Ruff on staged .py at pre-commit (commit 05f1f8e) |
| 79b | 格式化改動受審內容→重新 stage 並增量審查 | J | — |
| 81 | 寫驗證程式前 inspect.signature (R-015) | J | — |
| 82 | 驗證碼只在需持續回歸時入測試 | J | — |
| 83-87 | related --files $(list-files)：本 run 聯集 | R | TB.cmd_related L612; ES.cmd_list_files L554 |
| 88 | 累積回歸集讓破壞當場爆 | J | rationale |
| 89 | 輸出只是候選；agent 補新測試與 shared module 範圍 | J | — |
| 90-94 | test_lint 抓 if-guard／無斷言／恆真 | R | TL.lint_test_func L101 |
| 95 | exit 2→修；誤報加 allow 並留痕 | R | TL exit codes L21, ALLOW_PRAGMA |
| 96 | commit 時 hook 對 staged 測試檔再跑 | R | EG.check_staged_test_lint L331; CMG calls it |
| 97-101 | check --cmd --strike-key；exit 0→local_test_passed true＋evidence 摘要 | R | TB.cmd_check; ES.cmd_set_test L421 |
| 102 | run_verify 一次完成執行與留痕，不補 add-verification | R | RV records verification_commands |
| 103 | exit 2→真新失敗進決策樹 | R | TB L473-480 |
| 104 | 非確定性自動重跑放行；可重現 append failure_log | R | TB L471-473 |
| 108 | 不固定 sabotage／mutation；具名盲點才補 | J | — |
| 110 | 判測試品質看斷言能否辨識錯誤；三種無鑑別原因 | J | — |
| 112 | mutation 流程：暫改→FAIL→恢復→PASS；清 pycache；git diff 無殘留 | J | (verification_snapshot would catch residue if gated) |
| 116 | 旁支問題記錄後繼續；必要驗證失敗不得改列旁支 | J | — |
| 118 | 先判三類；第三類裁決 | J | — |
| 122 | 測試過時：更新並註依據；無依據視同 🔴 | J | — |
| 123 | 肇因非本 item：git diff --cached 定位，重開 | J | — |
| 124 | 疑似既有：失敗檔與 list-files 無交集→直接回報 | E | script: intersect failing test paths with `eval_state.py list-files` → auto-tag |
| 126 | 測試過時留痕三項；放寬／刪 case／skip 視同 🔴 | J | — |
| 127 | 批次同步走測試同步段 | J | pointer |
| 128 | 並行 worktree 例外 | J | pointer |
| 129 | 盲區成因（範圍外測試、環境漂移、參數化 ID） | J | explanatory |
| 130 | 裁定既有→記錄；只有重跑確認證據可成基準，不能編輯名單 | R | TB._trusted_baseline L221-269 rejects edited observations |
| 132 | 三分類上限一次機械比對；要讀實作就 HITL | J | — |
| 134 | 三者皆非→回報使用者；script 不記 strike、不設上限 | R | TB has no retry counter (failure_log append only) — the "report to user" act is J |
| 136 | failure_log 留痕供稽核 | R | TB L473 |
| 139 | 裁決後補契約 row | J | — |
| 140 | step 設 fixing、回派 | R | ES.cmd_set_step with STEPS incl. `fixing` |
| 141 | 從 step 3 重走 | J | — |
| 143 | 不新設迴圈 | J | explanatory |
| 147 | 收尾前檢查既有證據是否對應版本、涵蓋變更；三項符合才沿用 | R | RV --reuse enforces same command/snapshot/env; F.finish hint L265 |
| 151 | Tier 1 收尾：累積聯集；單引號 --cmd；`__suite__` | R | F.finish requires --verify-command for Tier 1 (L615); TB `__suite__` L78/L134 — the quoting gotcha is a usability bug fixable in TB (accept `--cmd-file`) |
| 152 | Tier 2 收尾：check --strike-key full_suite；省略 --cmd 讀 manifest | R | TB.resolve_cmd L289 |
| 153 | parallel-run merge gate 全套 | J | pointer |
| 155 | flow.py finish Tier 1 須傳驗證命令 | R | F L523, L615 |
| 156 | related 為空→記「無相關測試」；不得改跑全套 | J | — |
| 157 | exit 0 照常收尾 | R | TB |
| 159 | exit 2：git diff --cached 定位肇事 sub_task | J | — |
| 160 | 重開：status in_progress、local_test_passed false、step fixing | R | ES set-status/set-test/set-step commands |
| 161 | 修正後從步驟 3 重走，不可只補測試 | J | — |
| 162 | 歸檔 gate 擋未重過的 commit | R | FR.validate_state require_passed; EG archive gate |
| 170 | 新專案：Tier B DoD 含測試框架 | J | — |
| 171 | legacy Tier 1：實際運行驗證，不強制建測試 | J | — |
| 172 | legacy Tier 2：缺框架建最小框架 item | J | — |
| 173 | 建不起來→記 debt test-framework；還清前 hook 擋新 run | R | EG.check_other_runs `gate.run_debt` L192 |
| 177 | 豁免僅限使用者明示；agent 不可建議 | J | — |
| 178 | 豁免單次有效 | J | — |
| 180 | Tier 1／2 記 test_policy waived_by_user＋原話；waive 率可統計 | R | ST L425 counts `test_policy == waived_by_user` (the quote field is E: schema require non-empty `test_policy_note`) |
| 181 | Tier 0 不建檔，豁免寫在變更回報 | J | — |
| 182 | 豁免不改 Tier 準入 | J | — |
| 186 | script 判定可稽核：baseline 檔、failure_log | R | TB baseline_path; failure_log |
| 187 | hook 不重跑測試，只驗欄位與順序 | R | EG/FR.validate_credentials |

## skills/test-strategy/references/baseline.md (4227 bytes)
claims 13 — R 10 / E 0 / J 3

| line | claim | class | evidence/proposed check |
|---|---|---|---|
| 4 | `test_baseline.py baseline` | R | TB.cmd_baseline L342 |
| 7 | 指令從 manifest test_command 讀；--cmd 覆寫；manifest 無此欄先寫入 | R | TB.resolve_cmd L289; ES init-run requires --test-command L822 |
| 8 | test_command 須用專案直譯器；偵測 .venv 錯配印警示 | R | TB.venv_mismatch L332, L412-416 |
| 9 | test_command 須為完整組，不是日常組 | J | cannot know what a project's "full suite" is |
| 10 | 來源前置：須 HEAD、產品輸入乾淨；流程產物不擋；漂移不發布；不自動 stash | R | TB.source_snapshot L185-218, L188, L370 |
| 11 | 穩定失敗二次確認取交集；unittest 以案例 ID | R | TB L266-268; _parse_fails L68 |
| 12 | 逾時／__suite__／啟動錯誤不列 stable；300s 預設；--timeout 範圍；0.25s；baseline_execution.json | R | TB L64, L131-134, L115-123, L375, L647 |
| 13 | 可信沿用條件（schema 2、同源、HEAD 相同／祖先、拒舊 schema） | R | TB._trusted_baseline L221-269; L442-446 |
| 14 | 環境指紋範圍；已知改變用 --fresh | R | TB.environment_fingerprint L162; `--fresh` L659 |
| 15 | 修改後缺基準：保留現場，不搬其他目錄基準；可用 run_verify 零失敗 | J | — |
| 16 | 寫入 run/<id>.test_baseline.json；不進版控；永不清除 | R | TB.baseline_path L285; IH EXCLUDE_PATHS run/ |
| 17 | 既有壞測試＝記錄級欠帳；retro 彙報數量 | R | ST L568 reports stable_failures per run; EG.run_debt only on `debt` |
| 18 | 無測試框架不建 baseline | J | — |

## skills/test-strategy/references/external-results.md (2241 bytes)
claims 4 — R 0 / E 0 / J 4

| line | claim | class | evidence/proposed check |
|---|---|---|---|
| 3 | 條文貼進 writer／reviewer prompt 與 DoD | J | — |
| 5 | 外部答案解析：≥2 獨立樣本含一反例；單樣本標未證實 | J | sample independence is a judgment |
| 6 | 全數丟失須記 quality 數量標記；監看回報；WARNING 不算 | J | product-domain contract |
| 7 | 第二根因：量化、對照範圍、旁支記錄、裁示紀錄 | J | — |

## skills/test-strategy/references/writer-mine.md (2614 bytes)
claims 9 — R 5 / E 0 / J 4

| line | claim | class | evidence/proposed check |
|---|---|---|---|
| 4-8 | mine 命令；Tier 0 兩旗標必給 | R | TB.cmd_mine L581; resolve_run_id L272 fails without eval_state |
| 11 | 參數解析順序 | R | TB.resolve_run_id L272, resolve_cmd L289 |
| 12 | mine 不消費 --strike-key | R | TB parser accepts L675 but cmd_mine never reads it (grep 0 hits) |
| 14 | writer 依變更選測試；mine 只是快速模式；範圍外失敗回報 | J | — |
| 15 | 範圍推導：未提交變更中的測試檔 | R | TB.git_changed_files L503, is_test_file L552 |
| 16 | mine 抓不到未碰測試檔的破壞 | J | known limitation; agent must compensate |
| 17 | [P] item 的 mine 均適用 | J | — |
| 18 | mine 不落檔；以仲裁記錄稽核 | R | TB.cmd_mine writes nothing (the audit act is J) |
| 19 | writer 約束住 code-writer.md | J | pointer |

## skills/parallel-run/SKILL.md (15599 bytes)
claims 59 — R 13 / E 14 / J 32

| line | claim | class | evidence/proposed check |
|---|---|---|---|
| 8 | 觸發：≥2 互不相依 Tier 1 | J | — |
| 10 | 一批上限 2 run | E | batch script could count worktrees; none exists |
| 12 | R-NNN 改前讀 RETRO | J | — |
| 16-19 | 逐一判級；Tier 2 剔除；Tier 0 直接改 | J | tier classification |
| 20-21 | 相依檢查：檔案相交或功能相依→不並行 | E | predicted file lists intersect → script (merge step ② does the actual version) |
| 22 | 行為面／模組相依也算 | J | — |
| 23 | 有意行為變更需求不進並行 | J | — |
| 24 | 共享可變資源算相依 | J | — |
| 26 | 忽略／未追蹤檔不進 worktree；用 `git status --porcelain --ignored` 核對 | E | script listing ignored paths referenced by test_command |
| 27 | 缺項三處置 | J | — |
| 28 | run/、task/ 不進 worktree；指示內嵌計畫全文 | R | WL docstring L7 "run/ and task/ are per-run state and never shared" (the "embed plan" part is J) |
| 29 | 主工作區 clean；未提交檔由使用者裁決 | E | `git status --porcelain` empty check before spawn |
| 30 | 準備動作列入批次 HITL | J | — |
| 31 | 判不準保守序列 | J | — |
| 32 | 批次輕量 HITL 一次確認全部 | J | HITL |
| 33 | 升級逃生門：>2 tasks／>8 items／歧義／>300 行→升 Tier 2 | E | counts via IA.parse_items; 歧義 stays J |
| 34 | 呼叫本 skill＝明示 auto-mode；記入 tier_rationale | J | — |
| 38 | 每需求一隔離 agent；cwd 在 worktree；已部署角色／skills／gate | R | EG.run_hook resolves root from payload cwd L521; WL.ensure_links L42 |
| 39 | 釘定是 gate 前提；不能只 shell cd (R-005)；無隔離改循序 | R | EG._resolve_root L521 |
| 40 | branch 名由執行者實查；溯源靠 Run-Id | R | CMG trailer; RC.matching_commit |
| 41 | worktree 起點＝本地 HEAD；主 session 在 main | J | — |
| 42 | run_id 依慣例不依 branch | J | — |
| 44 | 同一訊息 spawn 全部；Codex fork none；不繼承整批對話 | J | — |
| 46 | 起手①pwd／branch／worktree list 核對 | E | hook/session_start could print and assert worktree != main checkout |
| 47 | 起手②git merge main | J | — |
| 48 | 起手③驗證前提；.agent-flow 缺則 worktree-link | R | WL.ensure_links via EG.run_hook L580 and session_start L118; `flow.py worktree-link` L608 |
| 49 | 禁止切換工作區、碰主工作區 | E | EG write gate: reject paths outside resolved root |
| 50-51 | 載入 eval-flow Tier 1；manifest 由主 session 建、hitl-confirm 記裁示；agent 不改 phase | R | EG.check_task_gate "不直接改 manifest.phase"; ES.cmd_hitl_confirm |
| 52 | task 檔命名 `task/YYYY-MM-DD-<slug>.md` 例外 | E | ES init-run --task-file regex |
| 53 | adaptive-v1 依 Tier 1 路徑；hook 以 cwd 解析 | R | EG._resolve_root |
| 54 | 既有測試只增不改；需改＝退出並行 | E | `git diff main...<branch> --name-status` on test paths (same as step 8①) — run in worktree pre-commit |
| 55 | BUGLOG 不落盤，條目隨回報帶回 | J | — |
| 56 | blocker 在 main 既有 code→禁止在 worktree 修 | J | — |
| 57 | commit 限自己 branch；禁 push／切 branch／合進 main | E | hook: block `git push`, `git checkout`, `git merge <own>` in worktree Bash (EG Bash gate only intercepts commit) |
| 58 | 卡住→依協定停止回報，不猜 | J | — |
| 62 | 誰先完成先收；回報狀態、輪數、🔴 數、diff 摘要 | J | — |
| 63 | 主工作區必須 clean 才 merge | E | `git status --porcelain` empty check |
| 64 | 機械檢查①：測試路徑出現 M／D→不 merge | E | script: `git diff main...<branch> --name-status` filtered by EG.is_test_file |
| 65 | 機械檢查②：實際 changed-file 交集非空→停 | E | script over `git diff --name-only` of both branches |
| 66 | 後合者先 git merge main，重跑相關測試 | J | — |
| 67 | 副作用：反向 merge commit 說明 | J | explanatory |
| 68 | merge 後跑全套；判準相對 baseline 無新增失敗 | R | TB.cmd_check |
| 69 | 全套 baseline 合第一支前快照，存 parallel-merge-<id> | R | TB `--run-id` L658 |
| 70 | 兩階段同 run_id；check --merged-head 記錄 HEAD | R | TB `--merged-head` L664, L447 |
| 71 | 必須手動帶 --cmd（無 manifest） | R | TB.resolve_cmd fails without manifest |
| 72 | 綠→append BUGLOG（先 grep）→清理 | J | — |
| 73 | 清理失敗不可強拆（lock） | J | — |
| 74 | 未上鎖照常 remove；上鎖列入回報 | J | — |
| 75 | merge gate 紅燈：bugfix 在主 session 診斷 | J | — |
| 76 | 任一 run failed→原地凍結；其餘照常 | J | — |
| 80 | 停前落盤：status blocked＋reason；run/<id>-blocked.md 五節 | E | no `blocked` status exists in FR/ES (STATUSES = passed/failed/in_progress; manifest status not validated) → add status + report-section lint |
| 81 | 凍結不擋人 | J | — |
| 82 | 恢復雙路徑；裁決記入 manifest | J | — |
| 86-90 | 批次中斷：用 worktree list、manifest、git log Run-Id、check --merged-head 重建 | R | TB --merged-head; CMG trailer; (reconstruction act is J) |
| 94 | fan-out 重用本 skill 步驟 5–14 | J | pointer |
| 96 | 本 skill 是單一來源；分岔點住 rare-paths (R-007) | J | tests/test_evalflow_structure.py::test_fanout_precondition_reference_resolves checks the pointer resolves |
| 100 | 單一 run 原則在每個 worktree 成立 | R | EG.check_other_runs `gate.concurrent_run` per work root |
| 101 | 主 session 期間不得在主工作區起新 run；Tier 2 前景須自己 worktree | J | — |
| 102 | merge gate 效力以測試只增不改為前提 | J | explanatory |

---

# Summary

## J share of bytes per file (bytes on J-classified lines ÷ file bytes)

| file | bytes | claims | R | E | J | J-bytes % |
|---|---|---|---|---|---|---|
| skills/adversarial-verification/SKILL.md | 1370 | 9 | 0 | 3 | 6 | 51% |
| skills/automate-me/SKILL.md | 1800 | 10 | 0 | 0 | 10 | 86% |
| skills/design-comparison/SKILL.md | 2396 | 12 | 0 | 3 | 9 | 69% |
| skills/impact-analysis/SKILL.md | 1582 | 9 | 1 | 3 | 5 | 58% |
| skills/restate/SKILL.md | 420 | 3 | 0 | 0 | 3 | 64% |
| skills/root-cause-table/SKILL.md | 1692 | 12 | 0 | 8 | 4 | 29% |
| skills/sharpen/SKILL.md | 1472 | 8 | 0 | 0 | 8 | 86% |
| skills/structural-correction/SKILL.md | 1412 | 8 | 0 | 2 | 6 | 72% |
| skills/system-investigation/SKILL.md | 2358 | 12 | 0 | 4 | 8 | 67% |
| skills/verification-recipe/SKILL.md | 2566 | 15 | 5 | 1 | 9 | 43% |
| skills/skill-slimming/SKILL.md | 3587 | 16 | 2 | 2 | 12 | 55% |
| skills/bug-diagnosis/SKILL.md | 7758 | 44 | 0 | 12 | 32 | 66% |
| skills/eval-flow-resume/SKILL.md | 4791 | 24 | 14 | 1 | 9 | 33% |
| skills/eval-flow-resume/references/legacy-cycle.md | 5585 | 24 | 13 | 1 | 10 | 44% |
| skills/usage-scenario-analysis/SKILL.md | 8490 | 44 | 3 | 10 | 31 | 51% |
| skills/task-decomposition/SKILL.md | 19166 | 86 | 3 | 23 | 60 | 59% |
| skills/task-decomposition/references/behavior-changes.md | 3261 | 16 | 1 | 2 | 13 | 78% |
| skills/task-decomposition/references/wide-refactor.md | 1040 | 5 | 1 | 1 | 3 | 65% |
| skills/test-strategy/SKILL.md | 23929 | 92 | 35 | 1 | 56 | 55% |
| skills/test-strategy/references/baseline.md | 4227 | 13 | 10 | 0 | 3 | 18% |
| skills/test-strategy/references/external-results.md | 2241 | 4 | 0 | 0 | 4 | 97% |
| skills/test-strategy/references/writer-mine.md | 2614 | 9 | 5 | 0 | 4 | 43% |
| skills/parallel-run/SKILL.md | 15599 | 59 | 13 | 14 | 32 | 48% |

## Top 5 E conversions by payoff (prose bytes deletable per check)

1. **task file lint (`task_lint.py`, extend `review_packet.select_task`)** — enforce per item: `~N行` present and ≤300, `[P]`≥150 flag, `files:` ≤3, `[P]`×`depends:` exclusive, `[P]` items' `files:` disjoint, `退場:` mandatory, DoD ≤5 entries, logical units ≤12, banned evaluative words, contract rows 3–5 with `[邊界]`, ≤5 items/task, ≤2 tasks/≤8 items threshold. Deletes ~19 claims in task-decomposition (L16, 26, 27, 43, 89, 91, 126-129, 132, 134, 138, 171-173, 176, 181, 188, 192) + legacy-cycle L13 + parallel-run L33 ≈ 3.5 KB of prose. All inputs are already parsed by RP.select_task / IA.parse_items.
2. **Spec usage-section lint (`usage_section_check.py`)** — required five sections, scenario id regex (`[A-Z]`, `-err\d`, `-edge\d`), `I/O:` with 副作用 per scenario, 正確性假設 section non-empty or「無」, ids ↔ task `情境:` cross-check. Deletes usage-scenario L22a, 79, 103, 112-115, 121-150 (≈1.8 KB incl. the format block).
3. **BUGLOG append script (`buglog_append.py`)** — regex-validated line, category enum from root-cause-table, automatic grep for same module/category, `↑RETRO` flag on hit, optional traceability fields. Deletes bug-diagnosis L132-137 (≈1.1 KB) and lets root-cause-table rows 15-22 shrink to a bare enum (≈0.5 KB).
4. **Worktree git-verb gate + merge-check script (`parallel_merge_check.py`)** — extend EG Bash gate to block `git push`/`checkout`/`reset`/`restore`/`stash`/merging own branch while a run is pending; script for `git diff main...<branch> --name-status` test M/D check, changed-file intersection, clean-tree precondition. Deletes parallel-run L29, 49, 54, 57, 63-65 and eval-flow-resume L40 (≈1.6 KB).
5. **Dispatch prompt/report schema for analysis roles** — DP: require 「具名問題」原文 section in prompt-file for usage-analyzer/impact-analyzer/system-investigator/design-architect/adversarial-verifier; read-only roles dispatched with empty allow-list so `out_of_scope_changes` exits 4; RE.check_envelope section keywords (four labels for system-investigator, six for adversarial-verifier); CC.verify on `file:line` citations. Deletes the「缺少問題停止」「只讀取不修改」「附檔案行號」sentences across six small skills (≈1.0 KB) plus task-decomposition L40 fixture citations.

Also notable (lower payoff): `[DEBUG-` pre-commit grep (bug-diagnosis L89/106); `verify/*.md` five-heading lint (verification-recipe L21-26); `test_policy` waiver quote field (test-strategy L180); failing-test ∩ list-files auto-tag (test-strategy L124).
