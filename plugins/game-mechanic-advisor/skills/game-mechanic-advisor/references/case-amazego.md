# 案例：Amaze Go 1.1.3 實測摘要

Amaze Go: Arrows Puzzle Escape（版本 1.1.3，Flutter）是「點箭讓它沿自己的路線滑出盤面」的益智遊戲。每關有 3 顆局內生命；箭的去路被擋就會撞擊並扣 1 心，清空所有箭就過關。2026-12-03 用兩台 Android 模擬器（畫面 540 × 1200）實玩主線第 1～30 關：
- GPT 6.2 Astra（emulator-5556）錄了 86 段影片，另有 1 段復原片。
- Gemini 4 Neon（emulator-5554）錄了 93 段影片、223 張截圖。

兩邊另外都玩了每日挑戰與 Rush 限時模式。遊戲有 Play 授權檢查，兩台都由使用者從 Play 商店安裝。

完整資料：
- GPT 報告：`evidence/AmazeGo檢測/run_gpt/report.md`（第五、六節是失敗續命與局外系統，第八節逐條驗證 APK 推論）
- GPT 特效逐項規格（30 項）：`run_gpt\fx_spec.md`
- Neon 報告與特效規格（FX-01～FX-10）：`run_gemini\report.md`、`run_gemini\fx_spec.md`
- 影片：`run_gpt\videos\`、`run_gemini\videos\`（兩邊的索引都在各自的 `videos\videos.md`）
- 靜態分析：`static\modules.txt`（42 個模組名稱）、`static\libapp_strings.txt`（從 `libapp.so` 抽出的字串）、`static\audio.md`（音檔量測）
- 主持人核對圖：`host_verify\`

標記：
- 【實測】：畫面上可以直接核對。
- 【APK】：只證明程式裡有這個名稱或檔案，不代表當次有播放。
- 【主持人核對】：兩邊數字不一致時，主持人用 `fxsheet` 或像素量測重新定案的值。

## 一局的流程

1. **進關**：首頁 Play 原位交叉淡化，約 0.24 秒看不到舊首頁。盤面先縮小淡入，約 1.24 秒放大到正常大小，之後 HUD 由上滑入淡入，3 顆心由左到右依序點亮（每顆相隔約 0.12 秒），整段約 2.3 秒。【實測】`run_gemini/videos/35_L11_hard_enter.mp4`
2. **點箭**：
   - 點中的箭在同一格轉成亮橘，原點出現米色擴散圈。
   - 箭頭帶著身體沿自己的 90° 折線前進，像火車過彎，最後拉直出界。
   - 速度先慢後快。2 格的短箭約 0.37～0.40 秒離屏，29 格的長箭約 0.60 秒，飛行時間有上限。
   - 多支箭可以同時在飛。
   - 【實測】`run_gemini/videos/24_L09_long_arrows.mp4`；【主持人核對】長箭從轉橘到尾端離屏約 600 ms
3. **連擊**：連續成功時，HUD 下緣掛橘色閃電膠囊 ×2、×3……，換數字時先縮再回大。GPT 見過最高 ×25，撞擊後消失。【實測】`run_gpt/videos/L03Chain.mp4`、`run_gpt/videos/L23Run.mp4`
4. **撞擊**：
   - 主動箭沿方向前衝約 26～30 px，貼到擋路的箭後回彈，約 0.32 秒回原位。
   - 主動箭整條變紅，而且**一直保持紅色**；擋路的箭只短暫閃紅。
   - 四邊出現紅暈，約 0.48 秒。
   - 右側那顆心先閃粉白，在回彈中裂成兩半往下掉，約 0.52 秒後只剩灰槽。
   - **再點同一支已經變紅的箭**：仍有撞擊演出，但不扣心。
   - 【實測】`run_gpt/videos/L11Clash.mp4`
5. **提示**：
   - 底部 Hint 鈕有一條 10 秒的充能條。開局時，以及**每次成功點箭後**，充能條都會歸零；停手滿 10 秒才變成可按的亮橘鈕。
   - 按下 Hint 後，目標箭變橘並以約 0.68 秒為週期脈動。
   - 開局有 5 次免費提示，用完改成看廣告。
   - 不操作也不會自動指出可走的箭：GPT 關內停手約 18 秒（`L10Idle.mp4`）、Neon 關內停手約 16 秒（`09_L03_enter_idle.mp4` 1.5～17.5 秒）都沒有。
   - 【主持人核對】`run_gemini/videos/17_L06_9combo_clear.mp4` 0.90～1.0 秒：點箭前 Hint 是亮橘，點箭後同一格變灰、充能條歸零。
6. **出口射線（`#` Exit paths）**：第 2 關起底欄左側有一顆 `#` 開關，免費、不限次。打開後鈕轉橘底黑圖示，每支箭從箭頭往盤面邊緣投射淡米色射線，一眼就看得出哪裡會互相擋住。【實測】`run_gemini/shots/L08_grid.png`、`run_gemini/videos/22_L08_grid_clear.mp4`
7. **大盤取景**：盤面超出螢幕的關（第 18 關起明顯）會放大到箭線看得清楚，部分箭線在畫面外。按左下的取景鈕，整個盤面**一格就縮到完整可見**，沒有過渡動畫。【主持人核對】`run_gemini/videos/52_L18_fit_board.mp4`：箭線範圍從 x0～539 一格跳成 x86～453、y425～887，之後一直不變；與 GPT 的 `L18Fit.mp4` 量到的值相同。
8. **過關**：
   1. 最後一支箭飛出時，盤面中央亮起橘色格點波紋並向外擴散。
   2. 約 +0.2 秒 HUD 淡出。
   3. 約 +0.64 秒出現鼓勵詞，以及三個資料膠囊（耗時、剩心、箭數），數字往上累加。
   4. 約 +0.8 秒兩側往上噴出約 65～80 片彩帶，持續約 2 秒。
   5. 約 +3.9 秒回首頁，關號整組往下翻（舊號往下退、新號從上方進，約 0.24～0.32 秒）。
   6. 約 +4.8 秒 Play 可以按。
   - 鼓勵詞會輪替，共 17 種（GPT 第 2～18 關依序出現 17 個不重複詞，第 19 關起重新循環；APK 的 `winWords` 也是 17 組），例如 Fantastic!、Terrific!、Excellent!、Stellar!、Stunning!、Phenomenal!、Marvelous!。
   - **沒有「下一關」按鈕**：過關演出結束就自動回首頁，演完關號翻動再讓 Play 可按。玩家每關都會經過首頁一次，看得到 Rush、每日挑戰與進度卡。
   - 【實測】`run_gemini/videos/11_L03_combo_clear.mp4`、`run_gpt/videos/L02Win.mp4`

## 失敗與續命

- 三顆心用完的那一格，直接出現 Continue? 白卡與暗幕（底盤約暗六成）。三顆心在約 0.39 秒內由左到右長大。【實測】`run_gpt/videos/L11Lose.mp4`
- 白卡上有三個選項，都沒有倒數：
  - Add More Lives（看廣告）
  - Skip this level（看廣告）
  - Restart（免費；白卡上只有按鈕文字。【APK】另有一段說明，指所有箭回到起點、補滿心重來；Neon 實測點下去是滿心重開同一盤）
- 看廣告補命後，三顆心從白卡位置向左上斜飛回 HUD，先快後慢，約 0.5 秒。飛行圖示消失後，三個心槽每隔約 0.1 秒依序亮起。盤面、已清掉的箭、紅色錯誤痕跡全部保留。【實測】`run_gpt/videos/L11Refill.mp4`
- Restart 不出插頁廣告（Neon）。

## 兩種連勝要分開看

- **每日連勝（火焰）**：當天第一次過關 +1，同一天再過關不變。
- **連續勝局（wins in a row）**：每過一關 +1；每日挑戰過關也算。
- 第 23 關掉一顆心過關，連續勝局仍是 13→14；心數歸零再續命，連續勝局就中斷。所以中斷條件是「心數歸零」，不是「扣心」。當天的每日連勝不受影響。【實測】`run_gpt/report.md` 第五、六節

## 進度與獎章

| 項目 | 規則 | 來源 |
|---|---|---|
| Perfect Play | 累計「第一次嘗試就過關」的次數，到 10、25 次時，在普通結算之後另開全螢幕獎章頁（約 0.25～0.28 秒淡入，按 Continue 約 0.28 秒淡出）；下一個門檻 50。GPT 在第 10 關過關後拿到第一個；Neon 第 5 關失敗過一次，延到第 11 關過關後 | 【實測】`run_gpt/videos/L10Run.mp4`、`run_gpt/videos/L26AdClose.mp4`（淡入 251 ms）、`run_gpt/videos/L26Perfect.mp4`（淡出）、`run_gemini/videos/37_L11_clear_perfect_award.mp4` |
| Level Legend | 依關號給獎（25、50…），首頁卡片顯示 24/25 → 25/50 | 【實測】`run_gpt/shots/L23_home.png`（24/25）、`run_gpt/shots/resume_verified_home.png`（25/50） |
| 首頁進度卡接力 | 首頁第二張卡永遠是下一個中期目標，達成就換下一張：Collection（第 10 關）→ Challenge（第 20 關）→ Level Legend 25 → Level Legend 50，不會空白 | 【實測】`run_gemini/notes.md`（第 10、11 關）、`run_gpt/notes.md` |
| Unstoppable | 通過 3 個 Nightmare 關；本次每日挑戰的 Nightmare 過關後仍是 0/3 | 【實測】`run_gpt/videos/FinalUnstoppable.mp4` |
| 紀錄頁 | Longest Streak／Highest Win Streak／Most Wins，第 30 關後是 1／21／31 | 【實測】`run_gpt/videos/FinalCollection.mp4` |

## 功能開放時點

| 時點 | 新東西 | 來源 |
|---|---|---|
| 第 1 關 | 手勢教學（指手＋Tap to move），第一次成功後約 0.46 秒退場 | 【實測】`run_gpt/videos/L01Clear.mp4` |
| 第 3 關 | 第一支 L 形折角箭 | 【實測】兩邊一致 |
| 第 4 關後 | 首頁出現 Rush | 【實測】`run_gpt/videos/L04Run.mp4` |
| 第 9 關 | 多折長線迷宮 | 【實測】兩邊一致 |
| 到第 10 關 | 底欄第 3 個頁籤解鎖 Collection（附紅點），首頁進度卡由 Collection 換成 Challenge；第 10 關首見取景鈕 | 【實測】`run_gpt/videos/Collection.mp4`（此時 Perfect Play 仍是 9/10） |
| 第 10～11 關過關後 | 第一次 Perfect Play 10（累計首次嘗試過 10 關才給） | 【實測】`run_gpt/videos/L10Run.mp4`、`run_gemini/videos/37_L11_clear_perfect_award.mp4` |
| 第 11 關 | 第一個 Hard | 【實測】兩邊一致 |
| 第 12 關 | 鑰匙箭（箭尾套金環）與閘門，附單次提示條 | 【實測】`run_gpt/videos/L12Gate.mp4` |
| 第 13、20、26 關 | 造型盤：拱門、環形、倒三角 | 【實測】Neon 表 |
| 到第 20 關 | 每日挑戰（月曆） | 【實測】`run_gpt/videos/ChallengeEntry.mp4` |
| 第 21、29 關 | Super Hard（相隔 8 關） | 【實測】兩邊一致 |
| 第 25 關 | 一把鑰匙開兩道閘 | 【實測】兩邊一致 |

## 關鍵數字

| 項目 | 數值 | 來源 |
|---|---|---|
| 主線箭數 | 第 1～10 關 3～15 支；第 20 關 61 支；最多第 26 關 68 支；30 關合計 798 支。兩台各自安裝、箭數逐關相同，可判定是固定關卡 | 【實測】兩邊每關紀錄表 |
| 局內生命 | 每關 3 顆，不跨關 | 【實測】 |
| 免費提示 | 5 次，用完改看廣告；充能 10 秒 | 【實測】 |
| 插頁廣告 | 兩關一次。GPT 先在奇數關（3～23），重開遊戲後改在偶數關（26、28、30）；Neon 在偶數關（2～28），第 30 關沒出。哪一關出現取決於當次累計，不能當成固定奇偶規則。測試廣告從黑底到右上 X 穩定約 5.6～6.1 秒 | 【實測】`run_gpt/report.md` 第七節、Neon 每關表 |
| 評分邀請 | 第 7 關後第一次；第二次 Neon 在第 17 關、GPT 在第 25 關。遊戲自製白卡，選項有 1–4 Stars／5 Stars／Close，淡出約 0.10～0.15 秒。兩邊都只按 Close；兩顆星等鈕分別導向意見表單與商店評論是【APK】推論 | 【實測】`run_gpt/videos/L07Rate.mp4`、`run_gpt/videos/L25Rate.mp4`、`run_gemini/videos/51_L17_clear.mp4` |
| 開屏廣告與橫幅 | 第一次啟動不出開屏廣告；第二次啟動或重開遊戲就出全螢幕開屏廣告（`app_open_launch`）。首頁底部是可摺疊橫幅，回首頁時不定期往上展開，收合後留在底欄 | 【實測】`run_gemini/videos/32_app_open_close.mp4`、`run_gemini/videos/01_home_banner.mp4`、`run_gpt/videos/ResumeAdReturn.mp4` |
| 去廣告 | 設定頁標價 NT$350【實測】；只去掉關間插頁、補命與提示廣告保留是【APK】說明，沒有實際購買 | 【實測】`run_gpt/videos/SettingsExit.mp4`；【APK】`static/libapp_strings.txt` |
| 音效 | `tap` 87 ms、`swipe` 282 ms、`clash` 400 ms、`combo` 500 ms、`hint` 800 ms、`win` 1,455 ms、`lose` 862 ms、`ui_tap` 90 ms、`bgm` 45.7 秒；觸覺有 selectionClick／light／medium／heavyImpact 與 `HapticFeedback.vibrate` | 【APK】音檔長度 `static/audio.md`；觸覺字串 `static/libapp_strings.txt` |

## Rush 限時模式

扣秒、計分與換盤的數字經主持人逐格核對【主持人核對】；開局時長、結算白卡與插頁是代理的【實測】。
- 開局倒數約 1:30。沒有心，HUD 改成中央大字分數、倒數條、Boards（已清盤數）、Best，底部工具列整個拿掉。
- 撞錯一次：倒數**立刻少 4 秒**。Neon 的原文寫 5 秒，以 50 ms 間距抽格後，三次都是 18→14、13→9、9→5。
- 得分：單支箭約 +1，連擊中每支約 +2。第一盤 13 支箭連到 ×13，共 24 分。精確公式沒有拆出來。
- 清完一盤：約 0.5 秒空盤後直接換下一盤；Boards +1、倒數 +3 秒、分數 +15（分數整組往上翻，新數字從下方進；方向和主線剩餘箭數相反）。【主持人核對】`host_verify/rush_gpt_clear1.png` 第 33 格
- 低時間警示：0:13 時時間字仍是白色、進度條是橘色；扣到 0:09 時已變成紅字紅條，一格切換。推測門檻是 10 秒以下，但 0:10 那一格沒有直接錄到。
- 時間到：出現 Time's up! 白卡（Score／Boards／Best），另有 +30 seconds 的看廣告續時鈕。
- 主線關號與連勝都不受影響。第一次離開 Rush 沒有插頁，GPT 重玩一輪時有。
- 證據：`run_gemini/videos/58_rush_board1_clear.mp4`、`run_gpt/videos/RushClear1.mp4`，核對圖 `host_verify/rush_neon58_hud.png`、`host_verify/rush_gpt_clear1.png`

## 每日挑戰

- 月曆選日期。12/3 是 NIGHTMARE：125 支箭、3 心、一把鑰匙開三道閘。
- 進場分兩段：先看到完整盤面，再以中心放大約 2 倍（先慢、中段快、末段慢，約 1 秒），最後 HUD 淡入。
- 過關後回月曆：日期留下綠底白勾，另外複製一個綠圓沿弧線飛到月進度條。約 0.78 秒飛到，約 0.93 秒數字才 0→1（先到再加）。
- 主線關號不變，連續勝局 +1。
- 中途離開會保存已清的進度：月曆日格上方出現黑點，按鈕改成 Continue。【實測】`run_gemini/videos/62_challenge_dec3_play_exit.mp4`
- 當月過去的日期可以補玩（淡色圓），未來日期灰字鎖住；不同日期難度不同（Dec 1 是 78 箭 Super Hard）。【實測】`run_gemini/videos/60_challenge_tab_enter.mp4`、`run_gemini/notes.md`
- 證據：【實測】`run_gpt/videos/ChallengePlay.mp4`、`run_gpt/videos/DailyReturn.mp4`

## 過關後的彈窗順序（實際樣本）

- 第 7 關：結算 → 插頁 → 評分白卡 → 第 8 關首頁
- 第 9 關：結算 → 插頁 → 每日連勝慶祝 → 第 10 關首頁
- 第 10 關：結算 → Perfect Play 10 → 第 11 關首頁
- 第 26 關：結算 → 插頁 → Perfect Play 25 → 第 27 關首頁

規律是：插頁一定排在遊戲自己的頁面之前，而且一次只出一張遊戲頁。【實測】`run_gpt/report.md` 第六節

## 兩個代理的分歧與定案

| 項目 | GPT | Neon | 定案 |
|---|---|---|---|
| Rush 撞錯扣時 | 約 4 秒 | 5 秒 | **4 秒**（主持人以 50 ms 間距抽格，三次都是 −4） |
| Rush 計分 | 每盤 +15、+3 秒 | 每支 +1 | 兩者都對一部分：單支 +1、連擊中約 +2、清盤 +15 分 +3 秒 |
| 取景鈕 | 一格瞬切到約 66.6% | 先縮到 0.75 倍，再用 830 ms 放大 | **一格瞬切**（像素量測，切換後尺寸完全不變） |
| 長箭飛行時間 | 錄影跳格，只量到短箭 | 短 365～400 ms／中 517～550 ms／長 550～602 ms | 採 Neon；長箭經主持人抽格確認約 600 ms |
| 提示 | 用過後約 10.4 秒恢復 | 開局與每次點箭後 10 秒充能 | 兩者一致：充能條在每次成功點箭後歸零 |
| 第二次評分邀請 | 第 25 關 | 第 17 關 | 兩次都是事實，間隔不固定 |
| 插頁 | 奇數關→重開後偶數關 | 偶數關、第 30 關沒出 | 兩關一次，起點依當次累計 |

## 使用時要注意

- 錄影是變動影格率。GPT 前段有幾段影片中位間隔超過 30 ms，那些段落的毫秒數比較粗；Neon 第 5 段以後大多是穩定的 17 ms。引用時以 17 ms 那幾段為準。
- 模擬器沒有遊戲音軌，也沒有震動。音效對應只能看 APK 檔名，播放時點看不到。
- 沒有驗證的項目：自然補心、看廣告換提示、跳關廣告、Rush 續時廣告、跨日連勝與冷凍道具（畫面寫 Coming Soon）、Unstoppable 頒獎、購買後實際去掉哪些廣告、深色模式。
