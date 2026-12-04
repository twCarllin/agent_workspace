<!-- agent-workspace managed -->
# Claude Code adapter

先讀 HARNESS.md。角色能力對應 Read、Grep、Glob、Write／Edit、Bash；審查者只讀。dispatch.py 的權限與選項見 `python3 .agent-flow/scripts/dispatch.py --help`。

- 原生 Agent 工具：只有使用者明示 auto-mode，writer／reviewer 才可 run_in_background: true；未明示時前景執行。無 Bash 需求的規劃與 retro 可背景產出，但必須等待交付與必要的 HITL gate 才續跑。
- PostToolUse 只檢查報告信封；主 flow 仍須讀報告內容。
- CLAUDE_PROJECT_DIR 固定於 session 起點；不要用它讀目標專案的 run。

## Claude worktree 相容限制

- 原生 worktree 由 Agent 工具的 isolation: worktree 建立，啟動時釘定 cwd。不得從 repo root 啟動後才叫 agent 進 worktree；不得以 cd 代替工具 cwd 隔離（R-005）。回報附 harness 給的實際 branch 名。
- 主 session 須在 main。起手同步與驗證步驟不可移除：worktree.baseRef 設定未套用時起點可能落後。
