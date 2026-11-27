<!-- agent-workspace managed -->
# 產碼品質：格式、可閱讀性與 log

本文件是產碼品質規則的共用來源。適用本次新增或修改的程式碼；主 flow 直寫也適用。專案已明定的 formatter、logging 套件及輸出契約優先，派工時寫明採用設定與差異。歷史整理另列 task。

## 複雜度判準

設計、主 flow 直寫、writer 與 reviewer 共用本節。新增重要抽象層、依賴、設定、持久化狀態或協調流程時，指出對應的已接受需求、既有約束或已觀察失敗；假設中的未來需求不足以支持新增機制。

先嘗試移除該機制，或以現有能力、普通函式或檔案替換，走一次必要使用流程及相關失敗／恢復流程。若仍滿足契約，採用較簡單方案；否則說明具體失敗、需求依據及較小修正為何不足。保留必要安全、恢復與自動化保證。

比較理解、維護、執行、驗證與恢復的整體成本，不以行數、檔案數或局部速度單獨裁決。只對有實質成本的機制在既有設計或審查紀錄保留理由，普通局部修改不逐項填表，不新增固定文件或審查階段。

smell 是調查線索，候選修法不自動要求抽象、拆分或新增型別；須證明能降低整體成本。相似程式若變更原因不同，可維持分開。僅函式長不足以要求拆分，須指出具體理解或維護問題。區分需求／規則違反與個人偏好；偏好不列必修項。

審查最終 diff 時刪除無需求依據的新增機制；額外建議不直接擴張實作範圍。適用驗證與審查完成且無未解問題後，依既有流程收尾。

## 格式

- Python 無既定 formatter 時使用 Ruff；預設資源在 `.agents/skills/eval-flow/assets/ruff.toml` 與 `requirements-format.txt`。固定版本、88 字元行寬，不啟用 preview。其他語言使用專案既有 formatter。
- 依專案開發環境安装固定依賴；格式化及檢查使用同一個直譯器、版本與設定。保留專案已選定的 formatter，不為導入模板覆寫根目錄設定。
- 對本次新增／修改且仍存在的 Python 檔案明列路徑，先格式化，再執行 `--check`。包含測試檔；不以 `.` 掃整個歷史庫、不用 `--line-ranges` 當作整檔驗收。移除檔案不傳給 formatter。
- Formatter 可能重排整檔；若造成超出 task 範圍的大量變更，先調整 task 範圍與審查計畫，不靜默省略檔案。生成檔先改來源，再重新生成。
- 交付附版本、設定路徑、受檢檔案、命令及退出碼。沒有適用檔案時記「不適用」及原因。工具缺失或檢查失敗時修復後再驗，不記通過。

完整 `init` 會將固定版本 Ruff 安裝至使用者快取的獨立虛擬環境，並輸出命令。
無專案設定時使用下列命令；檔名換成 task 的實際檔案。已有專案 Ruff 環境時可沿用，須符合固定版本。

```sh
FLOW_TOOL_PYTHON="${XDG_CACHE_HOME:-$HOME/.cache}/agent-workspace/tools/bin/python"
"$FLOW_TOOL_PYTHON" -m ruff format --config .agents/skills/eval-flow/assets/ruff.toml src/example.py
"$FLOW_TOOL_PYTHON" -m ruff format --config .agents/skills/eval-flow/assets/ruff.toml --check src/example.py
"$FLOW_TOOL_PYTHON" -m ruff check --config .agents/skills/eval-flow/assets/ruff.toml src/example.py
```

使用 Ruff 預設時，格式檢查後依專案既定 lint 指令執行。未指定時使用上述 Ruff lint 指令。

安裝器會接入 Git `pre-commit`：只檢查本次 staged 的 Python 內容，在暫存 index 快照中讀取最近的 `.ruff.toml`、`ruff.toml` 或含 `[tool.ruff]` 的 `pyproject.toml`；沒有專案設定時使用模板預設。執行 `ruff format --check` 與 `ruff check --no-fix`，失敗阻止提交，不修改工作目錄或 index。刪除檔與符號連結略過；Ruff 環境缺失時停止，先完整執行 init。既有自訂 hook 或 `core.hooksPath` 保留，依安裝輸出的命令手動接入。

## 可閱讀性

- 名稱說明用途；在上下文不足時避免 `data`、`tmp` 等泛稱。
- 函式有一個明確責任。解析、業務判斷與 I/O 混合且難以追蹤時拆開；純規則維持無 I/O。
- 複雜條件以有意義的名稱表達；使用提前回傳降低巢狀。避免多層三元運算或為縮行而串接副作用。
- 註解說明原因、限制與不變量。formatter 通過不代表結構清楚；reviewer 依變更上下文判斷，不以函式行數作唯一門檻。

### Python 實作

- 同一模組沿用一致的命名。名稱要能辨識用途與單位，例如 `timeout_seconds`。有業務或協定含義的固定值，使用具名常數或既有設定。
- 新增或修改函式介面時，依專案慣例用型別標註表達參數與回傳契約。外部資料由接收邊界驗證一次，再傳入已驗證的值。型別標註本身不會驗證執行時輸入。
- 將可變狀態限制在負責它的函式或物件。每次呼叫需要新清單或字典時，在函式內建立，避免使用可變的預設參數。
- 只在有明確處理方式時捕捉預期的例外。必要操作失敗時，依既有契約回報或讓例外傳遞。避免用 `except: pass` 或空結果掩蓋失敗。
- 移除本次引入且未使用的 import、變數與不可達分支。多步判斷或有副作用的操作用明確的敘述呈現。

### 結構判斷（沿用既有審查）

- 本次變更有複雜分支時，確認各分支的用途與既有行為證據；只有具體缺口才依 test-strategy 補驗，不只為縮短函式拆出單次使用的 helper。
- 相似程式先判斷是否代表同一個決策。必須同步變更的規則優先收斂到單一來源；僅寫法相似、變更理由不同時，不強制共用。
- 本節是結構判斷指引，不引入 CRAP、重複度或 mutation 工具、固定分數門檻或必跑掃描。審查限本次變更及直接相關上下文，歷史整理另列 task。

## 上游反例對照

依[上游 README](https://github.com/trekhleb/state-of-the-art-shitcode#the-principles)的順序記錄。此表供查閱。候選項目尚未納入交付要求。

| # | 反例 | 專案處理方式 |
|---|---|---|
| 1 | 名稱看不出用途 | 用名稱表達資料或操作的用途。 |
| 2 | 混用命名風格 | 沿用模組的命名慣例。 |
| 3 | 缺少必要背景 | 優先用命名和結構呈現意圖。註解依專案指示。 |
| 4 | 註解語言與讀者需求不符 | 必須保留的註解依專案語言規則。 |
| 5 | 混用格式 | 使用專案指定的 formatter。 |
| 6 | 把多步操作塞在一行 | 分開表達判斷和副作用。 |
| 7 | 吞掉錯誤 | 依契約回報失敗或傳遞例外。 |
| 8 | 用全域變數共用可變狀態 | 把狀態放在負責它的函式或物件。 |
| 9 | 宣告未使用的變數 | 移除本次引入的未使用項目。 |
| 10 | 缺少型別契約或驗證 | 使用適用的型別標註，並在輸入邊界驗證。 |
| 11 | 留下不可達程式碼 | 移除本次引入的不可達分支。 |
| 12 | 條件深度巢狀 | 適用時提前回傳。 |
| 13 | 縮排不一致 | 依既有 formatter 設定。 |
| 14 | 安裝時任意變更依賴版本 | 候選：修改依賴時同步既有鎖定檔。 |
| 15 | 布林值命名為 flag | 用名稱說明判斷，例如 has_pending_changes。 |
| 16 | 函式混合太多職責 | 依具體的理解與維護問題調整結構。 |
| 17 | 缺少測試 | 依 test-strategy 選擇適用證據，按缺口補驗。 |
| 18 | 忽略 lint | 依格式章節執行適用 lint。 |
| 19 | 缺少 README | 候選：安裝、啟動或驗證方式有變時同步操作文件。 |
| 20 | 保留用不到的程式碼 | 清除本次引入的無用程式碼。歷史清理另列工作。 |

## Log 分級

按操作結果與影響分級；例外類別本身不能決定 level。

| Level | 條件 | 例子 |
|---|---|---|
| DEBUG | 排查問題才需要的細節 | 分支選擇、快取未命中原因 |
| INFO | 正常的重要狀態變化 | 派工開始、驗證完成、預期 gate 阻擋 |
| WARNING | 異常已恢復或可重試，仍可依契約完成 | 重試已排定、選用統計寫入失敗 |
| ERROR | 本次操作無法依契約完成 | 重試用盡、必要驗收證據寫入失敗 |
| CRITICAL | 整個程序或服務不能繼續 | 必要執行環境失效且必須停止 |

預期 gate 阻擋記 `outcome=blocked` 與穩定 `reason` 碼；若 gate 執行本身失敗，依影響分級。level 不取代退出碼或業務結果。

## Log 內容與輸出

- 每筆包含 UTC `timestamp`、`level`、`logger`、穩定 `event` 與簡短 `message`。事件以 `dispatch.retry_scheduled` 等固定名稱識別；可變資料放欄位，工具不解析 message 文字。
- 依情境加入 `run_id`／`request_id`、`role`、`outcome`、`reason`、`attempt`、`max_attempts`、`duration_ms`、`exit_code`。缺少上下文時省略欄位，不捏造識別碼；不要拿任意欄位覆寫 logger 的保留欄位。
- Python 預設使用標準 `logging`，各模組用 `logging.getLogger(__name__)`。應用入口統一設定 handler、level 與格式；模組 import 時不設定 root logger，純規則由呼叫端記錄結果。
- 新 CLI 診斷預設 INFO，提供 `--log-level` 與 `--log-format text|json`。text 便於閱讀，JSON 每行一筆、保留結構欄位。既有 CLI 新增選項或改格式前，先核對其消費端。
- 命令結果寫 stdout，診斷寫 stderr。JSON 結果及 hook 協定不能混入診斷文字。保留既有退出碼契約。
- 同一失敗由負責處理結果的邊界記錄一次；內層補充錯誤上下文後拋出。未預期例外在該邊界附 traceback；預期輸入錯誤用簡短原因。重試每次記 attempt，最終失敗只記一次 ERROR。
- 欄位採必要資料清單；不輸出密鑰、token、完整 prompt、請求內容或整包環境變數。例外訊息與 traceback 也要檢查並遮蔽敏感值。
- log level 只控制診斷。manifest、必要驗收證據及審計資料按原契約保存，不可改為會被過濾的 log；旁路紀錄失敗是否影響操作，沿用該紀錄的既定契約。

## 交付與驗證

涉及新增／修改 log 或錯誤處理時，writer 列「情境 → event／level → 必要欄位 → 憑據」。覆蓋正常、重試（存在時）、最終失敗；不適用者寫原因，不為湊情境新增重試。

測試或實跑應核對：level 與結果一致、欄位可定位操作、同一失敗不重複、stdout 協定保持、敏感值未輸出；有 level 切換時核對診斷篩選不影響必要證據。斷言 event、level、欄位與可觀察結果，避免鎖住完整訊息文字。沿用既有測試與契約預算，不為每條文案另建案例。

writer 附格式檢查及適用 log 證據；主 flow 在 step 5 核對並將實際命令納入驗證紀錄。checker 核對憑據，reviewer 審查可閱讀性與 log 語意。Git pre-commit 再檢查實際 staged Python 的 Ruff 格式與 lint；hook 不會自動判斷 log 語意。

參考：[Ruff formatter](https://docs.astral.sh/ruff/formatter/)、[Python Logging HOWTO](https://docs.python.org/3/howto/logging.html)。
