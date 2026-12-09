# Tier 1 初始化與計畫確認

## Tier 1 精簡路徑

新 `init-run` 的 `tier1_policy: "adaptive-v1"` 走本節。主 flow 自選實作與驗證方法，
不預設派 writer 或 checker。沒有此欄的舊 run 走末節；Tier 2 仍走完整路徑。

本節是新 Tier 1 的完整操作入口。以下命令從專案根目錄執行，腳本路徑前綴均為
`.agent-flow/scripts/`。派工、手動修正欄位、驗證豁免、部分交付、gate 阻擋或中斷恢復時，
才讀對應專門文件。

### 適用判斷（單一枚舉點）

- 建 task 或處理決策缺口前，讀 [Spec 就緒、決策與 HITL](decision-readiness.md)。在既有需求／task 只補影響實作與驗收的缺口，不強制另建完整 Spec；提問判斷與留痕依該文件。
- **HITL**：只有業務事實或使用者偏好未明、授權不足、不可還原操作、需求有多種解讀等
  需要使用者決定的問題才提問。已有清楚需求與授權就開始，不把計畫回報當成第二次授權。
  權限、公開契約與其他 Router 邊界變更仍走 Tier 2；部署或對外操作仍須原有授權。
- **獨立審查**：驗證不能涵蓋主要行為、影響面不明、存在具名疑點，或使用者要求時，
  先用 `require-review --reason` 記錄原因，直接派 reviewer 核對完整 staged diff、DoD
  與實際證據。不先派 checker；原因只增不減，不因後續測試綠燈改回自查。
- **主 flow 自查**：需求明確、變更可還原、驗證涵蓋主要行為，且無獨立審查原因時使用。
  自查是執行者檢查，不宣稱獨立審查；不以欄位齊全代表需求已滿足。
- **具體疑點**：按問題選用系統調查、設計比較、影響分析、對抗驗證或結構修正方法；需要委派時附問題原文，選對應角色。保留結論與證據位置，不固定派角色；既有 HITL 與審查判斷不變。已有方案的具名設計疑點，實作前依 design-comparison「實作前的獨立設計檢查」交給未參與方案設計的 agent。

### 單一交付

已授權、可還原、單人一次交付，且既有驗證能涵蓋主要行為時，使用 manifest 記錄。先查工作樹與 preflight，再執行：

```sh
python3 .agent-flow/scripts/eval_state.py init-run --run-id <id> --harness codex --spec-inline '<已授權需求>' --tier-rationale '<判級理由>' --test-command '<測試命令>' --acceptance '<可觀察、可驗證的交付條件>'
```

此命令直接記錄授權並開始。實作後 stage 本次檔案，用 `run_verify.py` 驗證驗收條件，按步驟 5 的 `review-run` 與 `flow.py finish` 完成核對與提交。需求、驗收條件、驗證結果和 commit SHA 均在同一份 manifest，省去 task 檔、勾選與逐項登錄。

需要拆項、交接、獨立派審或部分交付時，將原驗收條件和新增項目寫入 task 檔，執行 `eval_state.py start-run <id> --task-file <路徑> --authorization '<已授權範圍>'`，在同一 run 接續步驟 4–5。具名審查原因仍須記錄；部分交付仍需使用者裁示。

### 使用獨立 task 檔

1. **精簡初始化**：執行 `git status --porcelain`，確認本次範圍。既有變更可保留且不需覆寫時繼續；只有歸屬不明或必須覆寫時才提問。再執行 `flow.py preflight --harness <codex|claude>`；`hook_trust: unknown` 表示無原生執行證據，不表示已啟用，也不阻止已授權的本地工作。完成 Router 分級後，執行 `eval_state.py init-run --run-id <id> --harness <codex|claude> --spec-inline '<需求>' --tier-rationale '<理由碼與理由>' --test-command '<全套測試>' --task-file task/<當天日期>-<run-id>.md`；保存使用者需求、
   分級理由、驗證命令與 task 路徑。每個 run 使用獨立 task 檔；初始化前確認路徑未被其他 run 使用。不建 `eval_state.json`。
   **intent gate（不可鬆）**：`spec_path` 與 `spec_inline` 至少一個非空。
2. **直接建 task 檔**：主 flow 記錄執行範圍與可驗 DoD；單一來源引用需求，不重述規格。
   維持 ≤2 tasks、合計 ≤8 items、每 task ≤5 items；超出或風險上升時依 Router 處理。
   既有測試足夠就沿用，不按 DoD 條數新增測試。功能移除的測試分流依 task-decomposition。
3. **依授權開始**：無待裁示問題時執行 `eval_state.py start-run <id> --authorization '<已授權需求>'`，
   記錄 `plan_recorded_at` 與 `plan_authorization`、凍結 item 清單並推進 decomposed。
   不填 `hitl_confirmed_at`，不宣稱使用者逐項確認過計畫。需要 HITL 時先取得裁示，
   再用 `hitl-confirm` 記錄；**無人看管的 session（headless）不得自行確認** HITL。
4. **主 flow 直寫捷徑**：主 flow 判斷直接實作或委派何者合適；需要乾淨 context 或明確
   模組分工時才派 writer。委派時完整投放適用契約與知識前置（R-011），檔案與權限範圍明列。
   主 flow 直寫同守 `.agent-flow/CODE_QUALITY.md`。涉及資料接入或轉換時，實作前必讀並執行 [資料接入前核對](writing.md#資料接入前核對)。`executor_notes` 可記有用的選擇理由，
   不為每個 item 產生固定格式的空白說明。
5. **驗證與交付**：先依 test-strategy「Commit 前收尾檢查與重開路徑」核對目前版本、變更涵蓋範圍與 gate；有效成功證據沿用，需補驗時先記明缺口。只 stage 本次檔案，選足以覆蓋需求的測試或實際運行驗證，以
   `run_verify.py --run-id <id> --cmd '<適用驗證>'` 記實際結果。用 `item_accounting.py --run-id <id> deliver <item-id> --files <本次檔案> --evidence <憑據> --observed '<使用者會看到什麼>' --observed-evidence <ran:…|file:…|pending-manual:…>` 逐項對帳（憑據三選一：`existing:<檔:函式>`／`ran:<命令>`／`new:<函式>|<既有為何不夠>`，見 test-strategy「測試取捨」；可觀察證據兩級見 test-strategy「依變更選擇驗證」），完成 task 勾選與所有來源更新後，再記自查或獨立結論。記錄後不得再改 task 檔；有變更須重新檢查並記錄結論。最後用 `flow.py finish --run-id <id> --message '<訊息>' --files <本次檔案> --verify-command '<適用驗證>'` 驗證、提交並 finalize。`--verify-command` 不可省略或留空；命令選擇與候選的限制依 `.agent-flow/FLOW_CLI.md`「收尾」及「唯讀下一步建議」。疑難用法與欄位查同文件。
   自查由 `eval_state.py review-run <id> 0 --checked-by self --evidence '<完成度與驗證範圍>' --passed` 記錄；
   須已有目前來源的有效成功驗證且無審查原因。來源變更或測試失敗後不可沿用。
   自查不代表可以跳過測試、偽造結果、覆蓋他人變更或擴張外部授權。
   執行 `finish` 前，依 `.agent-flow/FLOW_CLI.md`「唯讀下一步建議」預設查詢一次，先處理仍缺的證據；已有有效判斷時可省略。

### 舊 run 相容路徑

缺 `tier1_policy` 的舊 Tier 1 沿用原有開始與審查契約：建立 task 後取得輕量 HITL，
使用 `hitl-confirm` 推進 phase；四項憑據直接記 manifest，不建 `eval_state.json`。
實作／staging、checker 四類升級、測試與收尾依共用循環 step 1–7。信任邊界或公開契約
理由仍直派 reviewer；獨立審查結論由 `review-run` 記錄，不得用 `self`。
同一連貫變更的一輪可讀 diff 可合併審查；相依 items 的 session 選擇依 `dispatch-control.md`「修正輪與 session 邊界」。
不以新政策為既有確認、審查或 item 交付結果補造紀錄。
