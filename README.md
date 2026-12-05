# 遊戲機制檢測技能包（Claude Code 外掛）

給 Claude Code 用的兩個技能：

| 技能 | 做什麼 |
|---|---|
| `game-mechanic-advisor` | 檢測一款遊戲或企劃，先對照三款標竿共通的 10 條「必做回饋」，再從 59 個已驗證的表現與留存機制（37 個核心＋22 個擴充）裡挑出該補的項目，給出做法、參數起始值，以及能直接交給美術、動畫、音效、程式的 UI/UX 規格。也包含「雙代理 × Android 模擬器或瀏覽器 × 逐格量測」的實玩檢測流程與工具。 |
| `ask-agents` | 從 Claude Code 呼叫外部代理：Codex CLI（GPT）與 Antigravity CLI（Gemini），做第二意見審查或交辦實玩工作。 |

機制來源：Meowdoku 1.27.0 的 200 關實測與 APK 拆解、Royal Match 前 30 關與公會功能實測、Amaze Go 1.1.3 主線 30 關＋每日挑戰＋Rush 的雙代理實測、Sort Streak 1.0.11 主線雙代理實測與 APK 全量還原（含排行榜演出逐格分鏡）；另有內部 H5 產品《拆毛線》30 關健檢（正面例與反例並列，並示範怎麼把缺陷和機制建議分開整理）。

## 安裝

### 方法 A：當成外掛安裝（推薦，之後可以跟著更新）
在 Claude Code 裡執行：
```
/plugin marketplace add igs-xueyulu/tester
/plugin install game-mechanic-advisor@game-design-skills
```
更新：`/plugin marketplace update game-design-skills`。

### 方法 B：手動複製
把 `plugins/game-mechanic-advisor/skills/` 底下的兩個資料夾複製到自己的 `~/.claude/skills/`（Windows 是 `C:\Users\<你>\.claude\skills\`），重開 Claude Code。

裝好後直接說「幫我檢測這款遊戲……」「這個過關演出怎麼做比較有打擊感」之類的話，技能會自動啟用。

## 只做檢測、給建議
不需要額外環境。給 Claude 截圖、錄影、企劃書或試玩連結即可。

## 實機遊玩檢測需要的環境
流程完整說明在 `skills/game-mechanic-advisor/references/playtest-workflow.md`，這裡只列要先裝的東西：

1. **Android Studio 模擬器**：建兩台 AVD，x86_64、API 34、`google_apis_playstore` 映像、1080×2400。Play 商店由你自己登入；遊戲一律從模擬器上的 Play 商店安裝。
2. **Python 3.12**，裝 `pip install -r requirements.txt`（Pillow、PyAV），給 `scripts/phone.py` 用。adb 用 Android SDK 的 platform-tools。
3. **Codex CLI**（GPT）與 **Antigravity CLI**（`agy`，Gemini），各自登入自己的帳號。模型名稱以 `agy models` 與你的 Codex 設定為準，範本裡的 `gpt-6.2-astra`、`gemini-4-neon-xhigh` 視需要替換。
4. 啟動腳本範本在 `skills/game-mechanic-advisor/assets/launch-templates/`，任務說明範本是 `assets/playtest-brief-template.md`。
5. **H5 網頁遊戲**（不用模擬器）：Node.js、`npm i playwright-core`、系統安裝的 Chrome，加上第 2 點的 Python。工具是 `scripts/web_ctl.js`（瀏覽器控制行程）、`web.py`、`web_enc.py`、`web_login.py`，啟動範本是 `run_web_ctl.ps1`、`run_gpt_web.ps1`、`run_gemini_web.ps1`；流程在 `playtest-workflow.md` 第 9 節。

## 證據檔沒有收錄
技能文件裡的 `evidence/...` 連結指向原始截圖、影片與代理報告。這些檔案很大、包含遊戲畫面與其他玩家名稱，所以不放進 repo；連結點不開是正常的，文件內的數字與規格本身已經完整。團隊若另有證據包，解壓到 `skills/game-mechanic-advisor/evidence/` 底下連結就會生效。

## 使用規範
- **不要把 APK、解包內容、錄影、截圖提交進這個 repo**（`.gitignore` 已擋下常見格式）。
- 實玩代理預設：不登入、不購買、不聊天、不從 APKPure 之類的第三方鏡像安裝、不繞過授權檢查；看廣告領獎勵最多一次。
- 寫進技能的內容不放玩家、隊伍名稱；推估值和實測值分開標示。
- H5 實玩只用你有權使用的測試站與測試帳號。帳號代號、密碼、登入狀態檔（`storage_*.json`）、測試站網址都不寫進技能，也不提交進 repo（`.gitignore` 已擋下狀態檔與控制行程紀錄）。

## 維護
內容由維護者在自己的 Claude Code 裡更新技能後，重新匯出到這個 repo（匯出時會把個人路徑換成 `evidence/` 相對路徑並檢查沒有殘留）。請透過 merge request 提出修改。
