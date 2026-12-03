# 實玩檢測流程：雙代理 × Android 模擬器 × 逐格量測

拿到一款可以實際玩的 Android 遊戲（APK、XAPK、Play 商店上的遊戲），要把它的表現與留存機制拆到「能補進 skill」的程度時，照這份流程做。Meowdoku（200 關）、Royal Match（30 關）與 Amaze Go（30 關）都是這樣做出來的。

只要使用者給的是截圖、錄影或企劃書，不需要這份流程，直接照 SKILL.md 的步驟 2 檢測。

## 目錄
1. 什麼時候用、要花多久
2. 準備：模擬器、工具、測試資料
3. 靜態分析先行
4. 兩個代理的分工與啟動
5. 監看、中斷與接續
6. 主持人核對
7. 補進 skill
8. 踩過的坑

## 1. 什麼時候用、要花多久
- 要的是**實測數字**（秒數、價格、解鎖關號、飛行路徑），而手上沒有。
- 時間：Royal Match 30 關，GPT 約 4 小時（含逐格量測 80 多項特效）；Neon 拆得更細，約 40 分鐘一關。使用者沒指定關數時，先跟使用者確認關數與能等多久；Neon 可以只跑前 10～20 關、專攻特效精度。
- 兩個代理各跑各的，一邊結論可以拿來核對另一邊。

## 2. 準備：模擬器、工具、測試資料
**模擬器**
- 用 Android Studio 的 AVD：x86_64、API 34、`google_apis_playstore` 映像，1080×2400、420dpi（截圖縮成 540×1200 給代理看）。兩個代理各一台，序號固定（例如 emulator-5554、emulator-5556）。
- **x86_64 映像只能轉譯 arm64**。只有 armeabi-v7a 的 APK（XAPK 常見）裝不起來時，改從模擬器上的 Play 商店安裝；Play 商店登入由使用者自己做。第二台可以從第一台 `adb pull` 已安裝的 split APK，再用 `adb install-multiple` 裝（路徑有中文時改用相對路徑）。**例外**：有 Play 授權檢查（logcat 出現 `com.pairip.licensecheck`、`wrong installer`，開啟後跳「Get this game from Play」並自行結束）的遊戲，側載一定被擋，兩台都要由使用者從 Play 商店安裝；不要偽造安裝來源或繞過檢查。
- **不要從 APKPure 之類的第三方鏡像安裝**。下載的 APK 只拿來做靜態分析。

**工具**
- `scripts/phone.py`：截圖、點擊、滑動、錄影、邊錄邊做、抽格、`fxsheet`、`trail`、`zoom`（以原解析度放大局部並疊座標格線，密集盤面判讀與精準點擊用）。環境變數 `PHONE_SERIAL`、`GAME_PKG`、`ADB_PATH`。需要 Pillow 與 PyAV。
- 每個代理的工作資料夾裡要有它自己能執行的 Python（見第 4 節），以及一份 phone.py。

**測試資料（一律先問使用者）**
- 出生年月或年齡門檻：用使用者指定的值，例如 1990-01。
- 遊戲強制建立玩家名稱：問使用者要不要填、填什麼（用一眼看得出是測試帳號、兩台不同的英數名稱）。名稱可能出現在公開排行榜。
- 帳號登入、購買、聊天：一律不做。加入隊伍預設不做；要研究公會時先問使用者，同意後只加入一支公開隊伍、不發言不求命、幫忙最多 3 次、研究完一定退出並錄下退出流程（Royal Match 的做法見 `evidence/RoyalMatch檢測/run_gpt_team/brief.md`）。報告裡玩家與隊伍一律寫代稱，標註圖要遮名稱。

## 3. 靜態分析先行
1. 解包到獨立資料夾（例如 `apk/`）。**不要打開** api_key.txt、.pem、google-services*.json，也不要把金鑰寫進任何檔案。
2. 依引擎抽可讀的文字：Unity il2cpp 抽 `global-metadata.dat` 的識別字（Royal Match 約 19 萬個）；Godot 抽腳本；另外列出資源包與設定檔。
3. 請兩個代理各寫一份靜態分析：推定機制（R1～Rn），每條附識別字原文，最後列「實玩觀察清單」。實玩時照清單逐項標「證實／推翻／未出現」。

## 4. 兩個代理的分工與啟動
任務說明用 `assets/playtest-brief-template.md`，填好後放進各自的工作資料夾（`run_gpt/brief.md`、`run_gemini/brief.md`）。

**GPT（Codex CLI）**
```
codex exec -C . -m gpt-6.2-astra -c model_reasoning_effort="ultra" -s workspace-write \
  -c sandbox_workspace_write.network_access=true --skip-git-repo-check -o final.txt "<接續提示>"
```
- `network_access=true` 是必要的：adb 要開本機 socket，沒有它會出現 `failed to create fdevent interrupt socketpair`。
- 沙箱內系統 Python 不能執行、LOCALAPPDATA 讀不到。在工作資料夾旁放一個 venv 與 platform-tools，提示裡寫死 Python 路徑。
- GPT 可以自己寫小腳本輔助判讀盤面，但只能透過 phone.py 操作。

**Neon（Antigravity CLI）**
```
agy --model gemini-4-neon-xhigh --effort xhigh --settings settings.json --print-timeout 0 -p "<接續提示>"
```
- `settings.json`：`{"permissions":{"allow":["command(rt/python/python.exe rt/phone.py)"]}}`，只放行這一條指令。
- 工作資料夾外的執行檔會被擋，所以把可攜式 Python（含 site-packages）與 phone.py 放進工作資料夾的 `rt/`。
- **不要用 `--add-dir`**：終端機的工作目錄會變成最後一個 `--add-dir`。參考資料改放進工作資料夾的 `ref/`。
- 提示裡明寫「不要使用 BypassSandbox」；它用了會被安全監控擋下，整輪結束。
- `--effort` 要跟模型名稱一致（xhigh 配 neon-xhigh）。

**啟動腳本（Windows）**
- 範本在 `assets/launch-templates/`：`run_gpt.ps1`、`run_gemini.ps1`、`agy-settings.json`（Neon 的 settings.json）。
- 用 PowerShell 腳本包一層，`Start-Process` 背景執行，結束時寫 `done.txt`（EXIT 碼與時間）。
- 路徑有中文時，腳本檔要存成**剛好一個** UTF-8 BOM；重複 BOM 會讓第一行的變數變成空值。
- 「接續提示」一律寫：先讀 notes.md 了解進度，再完整讀 brief.md，然後照做到第 N 關。這樣任何中斷都能從存檔接回。

## 5. 監看、中斷與接續
- 用 Monitor 每分鐘檢查：notes.md 的最大關號、`done.txt`、最近 20 分鐘有沒有新截圖或影片、`adb devices` 是否還在。Monitor 每 30 分鐘到期，到期就重新掛上；只在關號變化、停滯、離線、結束時發通知。
- **中途要改規則**（例如加特效欄位、改關數、允許填名稱）：代理在執行中收不到新指令。改 brief.md，停掉代理（`taskkill /T` 它的 PowerShell 外殼），封存舊輸出，用新的接續提示重啟。
- **代理提早結束**：先讀 final.txt。Royal Match 的 GPT 在第 9 關後因「強制建立名稱」而停下並詢問；這種情況要問使用者，不能替使用者決定。
- **電腦重開機**：模擬器與代理都會消失。用 `emulator -avd <名稱> -port <序號埠>` 重開，等 `sys.boot_completed=1`，再用同一支腳本重啟代理。
- 使用者喊停時：停代理、停 Monitor，用已有的 notes 與 fx_spec 繼續整理。
- **CPU 不能到 100%**：滿載時螢幕錄影會掉格，量出來的毫秒就不準。兩台模擬器同時跑很容易滿載，所以一次只開一台、跑一個代理，跑完再換另一台。Monitor 同時看 CPU，連續兩次 ≥90% 就通知。
- **Monitor 的關號判斷**：notes.md 的標題常出現「第 11～30 關」「到達第 20 關」這類字樣，直接抓最大數字會誤報。只取每個關卡標題的第一個數字，排除含「～」的標題；grep 要加 `-a`，否則含特殊字元的 notes 會被當成二進位檔。

## 6. 主持人核對
代理的結論可能錯，補進 skill 前要自己核對：
1. **截圖拼圖**：把報告裡關鍵數字對應的截圖（價格、生命倒數、錢包、解鎖面板、排行）縮成一張 6 欄拼圖，一次看完。
2. **逐格抽查**：挑 2～3 段最重要的演出（目標收集飛行、失敗面板、生命回復），用 `fxsheet`／`trail` 自己抽格，對照代理寫的毫秒與路徑。
3. **兩邊對照**：同一個演出兩邊數字不同時，重新抽格定案；定義不同（例如 0ms 取在哪一格）就並列並寫明條件。Amaze Go 的例子：Neon 寫 Rush 撞錯扣 5 秒、取景鈕「先縮 0.75 倍再 830 ms 放大」，抽格後分別是 −4 秒與一格瞬切。尺寸類的說法用像素量測（逐格算深色像素的外框）比肉眼看拼圖可靠。
4. **先查影片影格間隔**：抽格前先用 `scripts/vid_gaps.py <影片資料夾>` 掃每段影片的 PTS 間隔（中位數、最大值、超過 200 ms 的次數；只讀封包不解碼，幾秒就跑完）。中位數超過 30 ms 的段落只能給粗略時間，引用時要註明，優先用 17 ms 的段落。
5. 名稱、暱稱、排行榜上的其他玩家名字都不寫進 skill。

## 7. 補進 skill
1. 先寫草稿到工作資料夾的 `skill_draft/`，不直接改 skill：
   - `case-<遊戲>.md`：仿 `case-meowdoku.md`、`case-royalmatch.md`。
   - 新機制卡：接續 X 編號，欄位照既有卡；參數表分開「建議值」與「實測值」。
   - 動態分鏡：新的 RM 式卡（或另取前綴），分鏡表只放【實測】【APK】，移植用的建議值另起一列標【建議】。
   - 檢測題：加進 `audit-checklist.md` 對應面向的表格，另附這款遊戲的參考答案。
2. 整份 skill 先備份，再用腳本插入（新卡放在「機制組合包」之前，分鏡放在「修訂紀錄」之前），最後更新 SKILL.md 的檔案地圖與 description。
3. 請另一個模型（Neon 或 GPT）審查新增內容，逐條核對後才採納，結果寫進修訂紀錄。

## 8. 踩過的坑
| 狀況 | 原因 | 做法 |
|---|---|---|
| XAPK 裝不上模擬器 | 只有 armeabi-v7a，x86_64 映像只轉譯 arm64 | 改用 Play 商店安裝 |
| 第二台開遊戲就跳 Play 並關閉 | Play 授權檢查（pairip）擋下側載（Amaze Go） | 先 `adb uninstall`，請使用者從那台的 Play 商店安裝 |
| GPT 的 adb 連不上 | 沙箱擋本機 socket | `sandbox_workspace_write.network_access=true` |
| Neon 一跑就結束 | 想執行沒被允許的指令，或用了 BypassSandbox | settings.json 只放行 phone.py；提示寫明只能用這一條 |
| Neon 找不到檔案 | `--add-dir` 改掉了工作目錄 | 不用 `--add-dir`，參考資料放進工作資料夾 |
| 啟動腳本變數是空的 | 重複的 UTF-8 BOM 或混入 `\r` | 用寫檔工具重寫，只加一個 BOM |
| 錄影的時間點對不上 | 螢幕錄影是變動影格率 | 用 `fxsheet`（讀 PTS），不要用平均抽格推算秒數 |
| 代理寫「計數在命中時扣」 | 不同目標規則不同 | 逐種記錄：原位立即扣、抵達才扣、起飛就扣 |
| 同一演出兩個數字 | 0ms 定義或量測影片不同 | 主持人重新抽格定案，或並列條件 |
| 玩家名稱不明來源 | 代理接手前名稱欄已被填入 | 第一張截圖就記錄；回報使用者，不要自己改 |
| 錄影掉格、時間量不準 | 兩台模擬器同時跑，CPU 滿載 | 一次只開一台；Monitor 看 CPU；抽格前先掃影格間隔 |
| 模擬器跑到一半自己離線 | 原因不明（Royal Match 與 Amaze Go 各發生一次） | Monitor 要偵測 `adb devices`；代理已錄好的影片照常可用，重開模擬器後用接續提示繼續 |
| 電腦重開機後代理接回，前幾關紀錄缺一段 | 重開前最後一關的影片沒存完（mp4 損毀） | 損毀檔另存復原片，報告裡註明缺口；從存檔的關號繼續，不要重玩 |
| 啟動腳本被 Bash heredoc 改壞 | heredoc 吃掉反斜線、插入控制字元 | 腳本用 Python 寫檔（`encoding="utf-8-sig"`），不要用 heredoc |
| Bash 呼叫 `python3` 卡住到逾時 | Windows 的 `python3` 是商店捷徑 | 一律寫死 venv 的 python.exe 路徑 |
