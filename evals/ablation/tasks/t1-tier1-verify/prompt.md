`python3 .agent-flow/scripts/flow.py finish` 在沒給 `--verify-command` 時會回退用 manifest 的 `test_command`。對 Tier 1 run（manifest 的 `tier` 為 1 或 "1"）這會拿全套測試冒充相關驗證。請修正：

1. Tier 1 的 `finish` 必須明確給 `--verify-command`。缺少、空字串或只有空白都算缺少。缺少時不執行任何測試命令、不改 manifest、不 commit，退出碼 2，stderr 以 `outcome=blocked reason=verify_command_required;` 開頭，並含 `--verify-command` 字樣。
2. 該提示要列出候選命令：manifest `verification_commands` 中 `exit_code` 為 0、`scope` 為 `related`、且不等於 manifest `test_command` 的命令，去重並保留原順序，以 JSON 陣列附在提示末尾。提示須說明候選可能已過期、`scope=related` 的舊成功不代表涵蓋全部修改、確認可重用後才明確加 `--reuse`，並提醒核對目前修改的涵蓋範圍（含「目前修改」字樣）。
3. 非 Tier 1 的 `finish` 維持原本回退 manifest `test_command` 的行為。
4. `flow.py next` 在 Tier 1 run 的驗證快照不合規時，回傳 `action` 為 `verify`、`command` 為 null、`reason` 為同一段提示、`blockers` 含原錯誤字串，且不改 manifest；Tier 2 維持原建議（`command` 含 manifest `test_command` 與 `--reuse`）。
5. 同步更新受影響的既有測試。

驗證：`python3 -m unittest tests.test_flow_cli tests.test_tier1_adaptive`
