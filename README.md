# agent_workspace

一套讓 Claude Code 與 Codex 寫程式**可控、可審計**的工作流程模板。Router、skills、gate 與角色職責由這個 repo 維護；兩種 harness 由 `./init.sh --harness <claude|codex|both> --target <專案路徑>` 部署。

## 要解決什麼問題

讓 agent 直接寫 code，常見的失敗模式是：

- **拿到需求就開寫**——需求有歧義沒先釐清，寫完才發現方向錯了
- **沒測試就說完成**——「應該可以動」和「驗證過可以動」被混為一談
- **為了省事自我降級**——該走完整流程的高風險改動，被 agent 自己判定成「小改」跳過檢查
- **狀態活在對話裡**——對話一被壓縮或中斷，做到哪、為什麼這樣做，全部蒸發
- **同樣的錯一犯再犯**——這次 review 抓到的問題，下次換個地方又出現

這個 repo 的做法：把「先想再寫、寫完要驗、驗完留痕、錯了要學」變成**結構性的強制**，而不是靠提示詞裡的一句「請仔細」。

## 四個設計原則

### 1. 投入跟風險成比例（Router 分級）

不是每個需求都值得跑完整流程——改一行文案就開規格書是浪費，碰金流機制本身的改動則需要完整審查。所以每個需求進來的第一步是**判 tier**：

| Tier | 什麼樣的需求 | 走什麼路 |
|---|---|---|
| **0** | 純樣式／文案／小 bugfix，不碰高風險面 | 直接改；收尾 append 一行 tier0 留痕（`eval_state.py tier0`） |
| **1** | 明確的小功能：一句話講得清驗收標準、單一使用路徑 | 依授權開始；自選實作與驗證，有具體問題才審查或 HITL |
| **2** | 理由碼含**信任邊界／公開契約的本體變更**、重大不確定或未決決策無法收斂、或預估 active time >120 分 | 完整流程 |
| **B** | 空專案骨架（目錄、CI、工具鏈），無業務邏輯 | Bootstrap 路徑 |

兩條反濫用規則撐住這個分級：**本體變更觸碼是硬性判準**（改 auth／金流／schema／部署機制本身就強制 Tier 2，agent 無裁量空間；只是呼叫既有機制、或改本地開發工具鏈，不因檔案類別自動觸碼），以及**升級不可逆**（Tier 1 跑到一半發現變大、變模糊，只能升 Tier 2 補前置，不能降回來）。判級理由要寫進 manifest，事後可審計 agent 有沒有為了省 token 給自己降級。

### 2. 先收斂認知，再動手寫（Tier 2 的前置）

完整流程在寫 code 前先完成：

1. **初始化**：建立 run manifest（這次工作的溯源檔）
2. **具名問題盤點**：需要情境或影響面資料時，提出具體問題並派 advisor；答案寫回 Spec
3. **分拆 task**：拆成可驗收的小單位；小範圍由主 flow 直接建立，較大範圍派 task-decomposer
4. **確認計畫**：提報 Spec 的開放問題與 task 計畫，留存使用者裁示

新 Tier 1 的一般路徑是：**依授權開始 → 實作與驗證 → 主 flow 自查 → commit**。
HITL 與獨立審查依具體問題觸發，判準集中在
[版控中的 Tier 1 路徑](skills/eval-flow/references/tier1.md)。自查不冒稱獨立審查，
提交仍須目前來源的有效成功驗證、完成度及 item 對帳。Tier 2 與舊 run 保留獨立審查循環。
報告接受等價表達，資料齊全不代表實作通過；來源變更就重新核對適用證據。

Bugfix 是例外：**先診斷、後判級**。因為判級需要的資訊（改哪、多大、碰不碰高風險）在找到根因之前都不知道。

### 3. 文件是說明，hook 才是防線

關鍵 gate 由工具 hook 攔截亂序派工與不合規的提交；Git `commit-msg` hook 再核對實際提交訊息。提交前 manifest 是 `ready_to_commit`，成功後才記 SHA 與 `completed`。三者有出入時，以 gate 行為為準。

**狀態全在檔案。** 每個 run 的規格、task 清單與 manifest 都可從檔案還原；中斷後依 `eval-flow-resume` 接手。

### 4. 流程要能學習，也要能瘦身

- **學習**：每次 review 抓到的問題，由 retro agent 歸因寫進 `retro/RETRO.md`，下一輪直接貼進 code-writer 的硬性約束——同一個坑不踩第二次。
- **瘦身**：每個 run 留下結構化溯源，`stats.py` 彙總 tier 分佈、gate 命中、HITL 裁示與執行成本，用實際資料審查流程步驟。

## 日常操作

在專案根目錄執行 `python3 .agent-flow/scripts/flow.py status --run-id <id>` 查看紀錄進度。`preflight` 提早檢查環境；`watch` 顯示狀態變更；`finish` 串接驗證與提交。完整用法見 [.agent-flow/FLOW_CLI.md](.agent-flow/FLOW_CLI.md)。需要資料包時用 `flow.py review-packet build` 整理來源與證據；固定報告章節不再是硬性退件條件。用法見 [.agent-flow/REVIEW_PACKET.md](.agent-flow/REVIEW_PACKET.md)。

## 安裝與更新

```bash
./init.sh --harness both --target /path/to/project
# 只安裝其中一種
./init.sh --harness claude --target /path/to/project
./init.sh --harness codex --target /path/to/project
```

省略 harness 時預設 both；省略 target 時安裝到本 repo 的上一層。舊 `--platform`、`--p` 與 `install_codex.py` 入口保留。

完整安裝會先將固定版本 Ruff 安裝到 `${XDG_CACHE_HOME:-$HOME/.cache}/agent-workspace/tools` 的獨立 Python 虛擬環境，並輸出執行命令。不修改系統或專案 Python 套件，也不修改 PATH。版本正確時直接沿用；首次安裝或版本不符時需要 pip 套件來源。套件安裝失敗會停止，目標專案尚未更新。`--dry-run`、`--attach` 與 `--git-hook-only` 不安裝套件。若後續目標寫入失敗，已安裝的使用者快取工具會保留。

兩種 harness 都部署 `.agent-flow/` 共用核心與 `.agents/skills/` 專案 skills。Claude 的專案 skills 連結至同一份內容。安裝不寫入個人 skills。Claude 入口寫入 `CLAUDE.local.md`，不改動專案的 `CLAUDE.md`。Codex 入口同時寫入專案 `AGENTS.md` 的管理區段，以及 `.codex/config.toml` 的 `developer_instructions`；原有的專案指令保留。`CLAUDE.local.md`、`.codex/config.toml` 與其他工具鏈路徑會列入 `.git/info/exclude`，`AGENTS.md` 不在排除清單內。自訂角色、skill、hook 與既有 RETRO 保留並回報。

安裝後重新載入 session，依客戶端要求檢查與信任 hooks。執行 `python3 .agent-flow/scripts/doctor.py --harness both` 檢查檔案與設定。doctor 不證明客戶端已啟用 hooks。Git `pre-commit` 對實際 staged Python 執行 Ruff 格式與 lint 檢查，不自動改檔；優先使用 staged 專案設定，無設定時使用模板預設。`commit-msg` 保留 Eval Flow 提交 gate。既有 Git hook 或 core.hooksPath 由安裝器保留，依輸出的指令分別接入兩個 gate。`--attach` 與 `--git-hook-only` 也接入 pre-commit，但不安裝 Ruff 套件，須先有完整 init 建立的工具環境。

更新時重跑相同安裝指令。已管理的 skills 會更新；來源已移除的管理 skills 才會刪除。舊 `.claude/hooks/` 指令透過相對連結使用同一套核心。

共用來源：Router 在 `.agent-flow/ROUTER.md`，角色在 `.agent-flow/roles/`，腳本在 `.agent-flow/scripts/`，skills 在 `skills/`。各 harness 的模型設定在 `.agent-flow/harnesses/models.json`，安裝器產生各自角色設定。repo 的 `.agents/skills/` 連結至來源，避免副本落後。

### 安裝前預覽與更新

```sh
./init.sh --harness both --target /path/to/project --dry-run
./init.sh --harness both --target /path/to/project
```

預覽不建立目標、不改 Git 設定。安裝以 `.agent-flow/install-manifest.json` 記錄受管理內容；若使用者修改與更新衝突，列出檔案並停止。請先比較、備份並合併修改，再重跑；安裝器不提供忽略衝突的旗標。入口區段外的指令、使用者 hook 與自訂角色保留。可捕捉的寫入失敗會還原本次修改與 Git hook；不保證斷電或強制終止也能還原。

### 派工與驗證

```sh
python3 .agent-flow/scripts/dispatch.py code-writer --backend codex --prompt-file request.md --files src/app.py
python3 .agent-flow/scripts/skill_eval.py --dry-run --harness codex
python3 .agent-flow/scripts/harness_smoke.py
```

省略 `--permissions` 時，有寫入工具的角色使用 `edits`，其他角色使用 `inherit`。`inherit` 保留子 CLI 自身的權限設定；只有明確指定 `--permissions unrestricted` 才附完整權限旗標。父程序未保存的權限不一定傳給子 CLI。

Smoke 預設只列計畫。以下指令會呼叫模型，最多每種工具四個案例，逐次 timeout 90 秒；Claude 每次預算上限 1 美元，Codex 成本未知。`--trust-local-hooks` 只批准此次暫存環境中由本 runner 產生的 Codex hook，不修改全域 trust，也不略過流程 gate。

```sh
python3 .agent-flow/scripts/harness_smoke.py --live --trust-local-hooks --output run/harness-smoke.json
```

本地整合測試與真實 CLI 結果分開記錄。CLI smoke 驗證客戶端 hook、檔案修改、測試失敗與恢復定位；完整 skill 行為另用 skill_eval.py 評測。帳號、模型或 hook trust 受阻時記 blocked，不算 pass。Codex 的 [hook 事件與 trust 要求](https://learn.chatgpt.com/docs/hooks) 依客戶端版本而定。

## 最佳做法

入口保持短小；流程按需載入。派工包含目標、背景、限制與完成條件。複雜工作先規劃，交付附驗證與適用的自查或獨立審查證據。這些做法已寫入兩種入口共用的 `.agent-flow/PRACTICES.md`，依 [OpenAI 指南](https://learn.chatgpt.com/guides/best-practices) 調整。外部整合與排程依實際需求建立。

## 想看細節

| 主題 | 位置 |
|---|---|
| 分級表全文、防濫用規則 | `.agent-flow/ROUTER.md` |
| 完整流程與 manifest 格式 | `skills/eval-flow/` |
| 測試 gate（baseline、flaky 過濾、豁免窗口） | `skills/test-strategy/` |
| 中斷恢復程序 | `skills/eval-flow-resume/` |
| 多需求並行（worktree 隔離） | `skills/parallel-run/` |
| gate 攔截邏輯本體 | `.agent-flow/scripts/eval_gates.py` |
| subagent headless 派工（`claude -p`／`codex exec`） | `.agent-flow/scripts/dispatch.py` |
| 遙測與健檢 | `.agent-flow/scripts/stats.py`、`doctor.py` |
| gate script 的測試 | `tests/`（`python3 -m unittest discover -s tests`） |

歷史驗證紀錄：2026-10-04，Codex 使用 `gpt-6.1-sol`，在暫存專案明確選擇 `--permissions unrestricted --trust-local-hooks`；正常案例修正完整性檢查後重跑通過，其餘三個原生 CLI smoke 案例沿用先前通過證據。2026-10-05，Claude Code CLI 以 Claude Code 2.1.285 跑 `harness_smoke.py --harness claude --live --permissions unrestricted`，四個案例全部通過；`flow.py preflight --harness claude` 已執行版本與登入檢查。這些結果只代表當時的測試環境。

流程效率：首輪獨立審完整 task，修正用 `review_delta.py` 產生有效增量；本地指令可用 `run_verify.py --reuse` 重用相同輸入的成功證據。Tier 2 實作期間跑相關測試，提交前一次完整回歸。詳細條件見 `skills/eval-flow/references/efficiency.md`。
