兩個修正。

1. `.agent-flow/scripts/dispatch.py`：指定 `--files` 但派工前或派工後的 git 狀態快照取不到時（例如非 git 目錄、`.git/index` 損毀），目前依空清單放行（exit 0）。改為：stdout 的交付報告維持原樣輸出；留痕紀錄的 `out_of_scope` 記 null；stderr 印 `[dispatch] 範圍待確認：保留交付，由主 flow 核對實際變更`；退出碼 2。派工前快照取不到時的 stderr 訊息改為 `[dispatch] 無法取得派工前快照`。未指定 `--files` 時行為不變（exit 0、`out_of_scope` 為 null）。
2. `.agent-flow/scripts/test_baseline.py check` 新增 `--merged-head` 旗標，供 parallel-run 合併後驗證：
   - 須與 `--run-id` 指定批次的 baseline 使用同一 `--cmd` 且 `run_id` 相符，否則失敗（非零退出）。
   - 本批次已對目前 HEAD 成功 check 過（baseline 記 `verified_merge_head` 等於目前 HEAD SHA）時，印沿用訊息、不重跑、退出碼 0。
   - 重跑且通過後，把目前 HEAD SHA 寫入該 baseline 的 `verified_merge_head`。
   - 重跑期間來源快照或環境指紋改變則失敗。
   - `baseline` 子命令沿用舊 baseline 時，不得把舊的 `verified_merge_head` 帶入新 baseline。

驗證：`python3 -m unittest tests.test_dispatch tests.test_test_baseline`
