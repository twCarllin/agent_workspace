# 循環 step 5–7：測試、收尾與回顧

5. **本地測試驗證（硬性 gate，對應 .agent-flow/ROUTER.md「部署規則」）**：依 **test-strategy** skill 執行。
   - Tier 1／2 的證據類型與必要驗證範圍依 test-strategy「依變更選擇驗證」；Tier 2 程式行為的測試綁定依 task-decomposition skill；Tier 1 保留自動化測試或實際運行功能驗證。
   - 真新失敗 → 依 skill 的處置：測試過時須記依據（無依據改弱測試視同 🔴）、肇因非本 item 走重開路徑；兩者皆非 → **立即回報使用者裁決（人是計數器，無自修額度）**，不自行空轉迴圈
   - **`[憑據:step5]` 條目在本步收口**：主 flow 逐條核對帶記號的 DoD 條目憑據已補——實跑輸出，或依 test-strategy「視覺類 DoD 的使用者驗收」路徑取得使用者裁決——未補不得通過本 gate（記號定義住 task-decomposition skill；step 3 的 checker 對這些條目只記 🔍 待驗，收口責任在此、不在審查輪）
6. **收尾順序（hook 強制）**：
   - ②**冷溯源檔的進版控範圍**：
     - **進版控**：`spec/<run_id>.md`。它是 intent gate 的依據（manifest `spec_path` 指向它），且具名問題觸發 usage-analyzer／impact-analyzer 後答案寫進 Spec（見 `SKILL.md「Tier 2 完整路徑」`「具名問題觸發」節）——Spec 是本 run 需求的唯一來源，換手者必須讀得到，故隨程式碼一併 `git add`、正常 commit
     - **歷史產物**（`usage/`、`risk/`、`impact/` 三目錄）：既有歷史報告（冷溯源）保留在版控中，**不刪**；這三個目錄無新檔產生，無需 `git add`
     - baseline 的處置要求同住 `test-strategy` skill——其 `stable_failures` 是本 run 進場的既有欠帳快照；**本節與該 skill 須一致，改任一端時對照另一端**
7. **有條件** 依「派工機制」節派工 `retro` subagent：
   - code-reviewer 有 🔴 重大問題 → 修正後 commit 前呼叫 retro
   - code-reviewer 無 🔴 → **不呼叫 retro**（reviewer 一次過即無回顧價值）
   - 本條件適用 reviewer 輪（含 Tier 2 直接派審、Tier 1 升級與邊界直派）——checker 通過輪與升級後零 🔴 輪都**不呼叫 retro**；升級本身是流程正常運作、不是教訓
