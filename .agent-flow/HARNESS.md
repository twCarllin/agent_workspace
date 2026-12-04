<!-- agent-workspace managed -->
# Harness 契約

共用流程不指定模型、工具名稱或權限機制；Claude Code 讀 CLAUDE_ADAPTER.md，Codex 讀 CODEX_ADAPTER.md。路徑、gate 與 CLI 行為以 `.agent-flow/scripts/*.py --help` 及 [FLOW_CLI.md](FLOW_CLI.md) 為準，不在此重述。

- 設定已生成不等於 hook 已啟用。CLI、帳號、模型或 trust 不可用時記 blocked，不宣稱 pass；錯誤輸出不得當成驗收通過。
- 並行執行須有獨立 Git worktree、index、run manifest 與已啟用 gate；無法滿足時改為循序。流程本身不授予額外權限。
- 呼叫端明確指定的選項，按其語義執行或在執行前明確拒絕並說明原因；不得靜默忽略或替換。
- 導航到其他專案：先讀目標與觸及模組的適用指示；路徑清單不授予操作權限；沿用當次使用者授權並記在目標 run。來源 A 的 hook 不證明 B 已接入，未接妥時依安裝輸出手動整合。
