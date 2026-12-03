# 按鈕、UI 動態與音樂音效規格

本規格供企劃決定何時出聲、音效師設計素材、動畫師標記接觸幀、程式接上事件。例子以 Meowdoku 1.27.0 為準。查單一機制時，可對照同編號的[分鏡](motion-fx-spec.md)；要找素材，用第三部分的 99 檔清冊。

[按鈕與 UI](#ui-controls) · [背景音樂](#music) · [99 檔清冊](#audio-assets) · [37 個機制](#mechanism-cues) · [X1–X6 擴充](#extra-audio) · [混音與觸覺](#mix-haptics) · [交付與驗收](#delivery) · [逐條修訂紀錄](#audio-review-log)

**證據讀法**　【實測】只記現有影片或截圖看得到的狀態。兩組模擬器均未輸出可供核聽的聲音或可驗證的震動，錄到的秒數是畫面取樣點。【APK】來自資產、設定或解出的識別字與常數，呼叫次序、實際增益及特定分組若無足夠證據，均列未確認。【APK 量測】取自主持人解碼的[量表](audio_measure.md)。【推估】是依檔名、頻譜或能量包絡推想的聽感。【建議】是移植可先實作、須在真機驗收的值。來源標記管該句或該列；相同事件出現在多節時只播放一次。研究條件見[合併報告](../evidence/Meowdoku測試/最終報告.md)。

<a id="ui-controls"></a>

## 第一部分　按鈕與 UI 元件互動

**共用手勢與狀態。**【APK】部分按鈕在 `button_down` 認領一次 `BTN_CLICK`，有按住／放開的守衛；道具鈕與輪播箭頭使用中心支點的按壓元件。按下縮至 0.90 倍約 67 ms，放開至 1.03 倍約 167 ms，再於 200 ms 回 1.00；使用 cubic out，新按壓取消既有補間。勝利頁 NextBtn 使用帶標籤的 GenericButton，按住／放開分別播至 PressAndHold／自該標記續播；[勝利頁](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/result/view/game_win_page.gdc.txt)原包第 377–378 行把共用按壓綁給 BankBtn 和 ReplayBtn。NextBtn 使用的[勝利頁場景](../evidence/Meowdoku測試/analysis/text/assets/.godot/exported/133200997/export-4891e342f41e082f8bd73ae65293d36f-game_win_page.scn.txt)含帶標籤的按鈕元件。其他按鈕實際比例、陰影位移及命中尺寸未確認。[視窗](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/ui/base/ui_base_window.gdc.txt)、[共用按壓](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/ui/ui_helper.gdc.txt)、[道具鈕](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/game/view/tool_button.gdc.txt)、[輪播](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/view/other/rank_tier_carousel.gdc.txt)、[標籤鈕](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/ui/widget/btn_with_tag.gdc.txt)

【建議】小型圖示鈕（道具、箭頭）用「共用按壓」，沿用 0.90→1.03→1.00。新作寬幅膠囊鈕（Next、Continue、▶AD、Hard）只縮到 0.96 倍／65 ms，放開用 140 ms cubic out 回原大；寬鈕同樣縮一成會讓兩端和長標籤移動太遠。每個可操作鈕都有待機、按住、放開提交、滑出取消、鍵盤焦點（2 dp 對比外框）、不可用（降飽和＋狀態文字）。按住讓視覺陰影向底邊縮短 2 dp，命中區固定。有效按下可播一次觸鍵音，只有同一指標留在命中區內放開才提交；拖出、取消、切背景都復原。觸控基準至少 48 × 48 dp，按鈕間留 8 dp，整列／整顆可點，裝飾穿透。讀屏或鍵盤啟用也只走一次提交。所有常規 UI 點音與觸感都依各自設定；原作各鈕的實際命中、安全間距及未列明的防連點毫秒數未確認。

| 元件 | 狀態與畫面證據 | 按下、放開、聲音與震動【建議，原作證據另標】 | 命中與防連點【建議】 |
|---|---|---|---|
| 1　橘色主鈕 Next／Continue／Got it | 【建議】隱藏→顯示中→可操作→按住→提交。第 31 關 1.2 s 貓入場、1.5 s 標題、1.9 s 鈕漸顯、2.2 s 全亮；實際開始接收輸入的幀未確認。【實測】[run_gpt/videos/Victory31.mp4](../evidence/Meowdoku測試/run_gpt/videos/Victory31.mp4) 1.2–2.2 s。原作此鈕的閒置呼吸與光掃未確認。 | 面板就緒才上色，按住 1→0.96／65 ms、陰影縮短 2 dp，放開 0.96→1／140 ms cubic out；按下 `btn_click_2`，下一關用一次輕觸。若主行動需引導，靜候 4 秒後只掃光一次／650 ms，減少動態時用實色。APK 有 WIN_NEXT_BTN。[觸覺](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/common/vibrate_manager.gdc.txt) | 整個膠囊與內文共用命中區。提交即鎖本頁，載入失敗才重開；確認期間顯示「開啟中」。 |
| 2　次鈕、文字連結、關閉叉 | 【建議】次鈕低一層陰影，文字連結加底線，叉有可辨底板；各有待機、按住、取消、焦點及關閉中。金魚邀請有 Skip to Level；失敗片 4.5 s 廣告鈕全亮、Restart 半透明，5.5 s Restart 全顯。【實測】[run_gpt/videos/GoldenSkip59.mp4](../evidence/Meowdoku測試/run_gpt/videos/GoldenSkip59.mp4) 0–0.52 s；[run_gemini/videos/07b_out_of_fishes_L16.mp4](../evidence/Meowdoku測試/run_gemini/videos/07b_out_of_fishes_L16.mp4) 4.5–5.5 s。 | 文字按住加深，1→0.98／60 ms，放開 100 ms ease out；陰影 0。Skip／叉／Restart 用相同輕點，不加挫敗音；關設定有 SETTING_CLOSE。【APK】[觸覺](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/common/vibrate_manager.gdc.txt)。🟡 複作原畫面時字可晚約 1 秒淡入；正式設計讓免費重試與看廣告同時清楚、可操作。 | 文字四周擴至基準尺寸，和廣告區不重疊；一次提交後吞掉該指標剩餘事件。APK 可見重試提交與略過忙碌旗標。[失敗頁](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/result/view/game_fail_page.gdc.txt)、[勝利頁](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/result/view/game_win_page.gdc.txt) |
| 3　▶AD | 就緒（播放圖示＋AD＋實得「3 魚」）→請求中（保留條件與返回）→展示中→已領／未完成／無廣告（文字解釋、可重試）。原作影片只錄到邀請；未實際觀看激勵廣告。【實測】[run_gemini/videos/07b_out_of_fishes_L16.mp4](../evidence/Meowdoku測試/run_gemini/videos/07b_out_of_fishes_L16.mp4) 4.5–5.5 s。 | 按住 0.96／65 ms，內影縮短，放開 1／140 ms cubic out。有效按下走普通 UI 點音，SDK 接管便停遊戲前景聲；尚未發獎時保持安靜。獎勵成功才播入帳音、一次輕觸。 | 播放標記、數量與按鈕共一區；發起後保存請求 ID，重複回呼只入帳一次；取消或失敗恢復所有原選項。 |
| 4　道具槽、數量徽章 | 未解鎖顯鎖與 Lv.21／Lv.31，持有顯白色圓鈕與右上紅底白字庫存，首次教學顯 Free，用盡可顯補充／AD，畫面是否仍顯數字 0 未確認；閒置約 10 秒燈泡或定位可有金光。首次教學 Free 為亮綠。第三槽免費試用前後都顯 2；第四槽依分組可為 Undo／Heal 或不顯。【實測】[run_gemini/videos/10_mouse_unlock_L21.mp4](../evidence/Meowdoku測試/run_gemini/videos/10_mouse_unlock_L21.mp4) 1.8、5.5 s、[run_gemini/videos/11_prop_mouse_L21.mp4](../evidence/Meowdoku測試/run_gemini/videos/11_prop_mouse_L21.mp4) 1.4–4.8 s、[run_gpt/videos/UndoAndError31.mp4](../evidence/Meowdoku測試/run_gpt/videos/UndoAndError31.mp4) 3.4–5.9 s、[run_gemini/shots/L04_00_start.png](../evidence/Meowdoku測試/run_gemini/shots/L04_00_start.png)。【APK】Free、AD、99+ 與分組見[道具鈕](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/game/view/tool_button.gdc.txt)、[第四道具](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/heal_undo_prop_config.gdc.txt)、[閒置提示](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/prop_highlight_config.gdc.txt)。 | 可用槽採共用按壓；鎖槽按住只描邊、放開顯解鎖條件。閒置光暈不動本體、不出聲。點燈泡開原因卡播 `dlg_open_1`；Apply 排除步用 `use_hint`＋一次輕觸，直接落貓或 Locate 依 A1 播 `mark_cat` 與中等單擊；免費與有庫存用同一聲；取消預覽無扣量音。 | 單槽含角標與 Free 同區，挖孔僅放行該槽；原作鼠教學遮罩淡入 200 ms、淡出 150 ms、500 ms 後才接受點擊。【APK】[鼠教學](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/game/view/mouse_tutorial_overlay.gdc.txt)。執行中鎖該槽，免費試用走獨立旗標，庫存提交成功才更新。 |
| 5　帶 Hard 的下一關鈕 | 一般→Hard 紅框／Super Hard 紫色預告→按住→換頁。Hard 保留文字與關號；框從屬主鈕。第 29 關勝利畫面已預告下一關，Hard50 片首紅框，2.10 s 新盤展開。【實測】[run_gemini/shots/L29_winpage.png](../evidence/Meowdoku測試/run_gemini/shots/L29_winpage.png)、[run_gpt/videos/Hard50.mp4](../evidence/Meowdoku測試/run_gpt/videos/Hard50.mp4) 0–2.10 s。【APK】外框有分組樣式。[難度鈕](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/hard_button_config.gdc.txt) | 1→0.96／65 ms 連標籤一起壓，放開 140 ms ease out；框與鈕陰影只移一次。點音與普通 Next 同級。真正展盤才選 C2 進場聲，紅框閒置不播火焰或警告音；確認可輕觸。 | 標籤穿透，只有 Next 可提交；進場聲由新關 ID 擁有，快速連按或重繪框不重播。 |
| 6　設定四開關、紅點 | OFF 為米灰色、滑塊在左；ON 為綠色、滑塊在右。【建議】焦點另框。紅點提示尚未檢視。研究設定為 BGM 關、SFX／Voice／震動開。此次檢視離開設定後齒輪紅點消失。【實測】[run_gemini/shots/SETTINGS_02.png](../evidence/Meowdoku測試/run_gemini/shots/SETTINGS_02.png)、[run_gemini/videos/16_popups_settings_profile.mp4](../evidence/Meowdoku測試/run_gemini/videos/16_popups_settings_profile.mp4) 3.0、11.0 s。 | 按住滑塊 0.96／55 ms，放開滑至另一端／140 ms ease out；軌道無位移。先套用新值，關音效即靜音，開音效可試播一次按鍵；Voice 開時僅在玩家選試聽時播範例，Vibration 開時輕觸一次、關時取消。APK 有 SETTING_TOGGLE／SETTING_VIBRATION_ON。[觸覺](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/common/vibrate_manager.gdc.txt) | 全列含標籤可按；每次指勢只翻轉一次，以最新值寫回。紅點無命中、不發音；已讀和 BGM 是否開啟各自保存。 |
| 7　彈窗、遮罩、全螢幕、頁籤、輪播箭頭 | 面板關閉→入場→有焦點→退場；頁籤有選取／未選，箭頭在起訖端不可用。設定退場可見底層已變亮；輪播切像仍保留下方榜單。【實測】[run_gpt/videos/HomeDialogs.mp4](../evidence/Meowdoku測試/run_gpt/videos/HomeDialogs.mp4) 1.9–3.8 s、[run_gpt/videos/HomeLeague.mp4](../evidence/Meowdoku測試/run_gpt/videos/HomeLeague.mp4) 1.5–4.6 s、[run_gemini/videos/16_popups_settings_profile.mp4](../evidence/Meowdoku測試/run_gemini/videos/16_popups_settings_profile.mp4) 12.5 s。 | 開窗遮罩 0→0.45／160 ms，面板 0.96→1／180 ms cubic out；關窗反向淡 120 ms。開窗用 `dlg_open_1`，關窗只留觸鍵。全頁交叉淡化 180 ms，頁籤底線滑 140 ms、輪播 220 ms 吸附；箭頭採共用按壓，頁籤按住只染色。切頁可輕觸一次；輪播滑動過程安靜，每次吸附到新的有效格僅一聲輕刻度，已在邊界再按保持安靜。【APK】[視窗](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/ui/base/ui_base_window.gdc.txt)、[輪播](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/view/other/rank_tier_carousel.gdc.txt)、[觸覺](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/common/vibrate_manager.gdc.txt)。 | 遮罩攔截後景，退場後還焦；頁籤整格可點，左右箭頭各自獨立。切換中的新目標覆蓋舊目標；同頁籤、同一次拖放、列表抵達邊界均不另計點擊。 |
| 8　首頁排行、日挑、活動伴貓 | 入口可用／鎖定或活動未開／按住／轉場；角色另有飛入、招手、待機、點擊反應。排行顯頒獎台、倒數與寶箱待機；首頁日挑入口下方有倒數，點入當日盤才見日期與正計時碼表；伴貓 1.2 s 飛入、2.4–3.6 s 招手、5.5–6.6 s 點後捧胸。【實測】[run_gemini/videos/14b_home_idle_harvest.mp4](../evidence/Meowdoku測試/run_gemini/videos/14b_home_idle_harvest.mp4)、[run_gemini/videos/15_league_carousel_dc.mp4](../evidence/Meowdoku測試/run_gemini/videos/15_league_carousel_dc.mp4) 13.5–16.5 s。【APK】[排行入口](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/view/rank_activity_entry_left_cell.gdc.txt)、[伴貓](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/home/view/home_companion_cat.gdc.txt)。 | 入口 1→0.95／70 ms，放開 150 ms ease out，陰影回位；排行／日挑只在接受時輕觸（RANK_ENTRY_CLICK／DAILY_ENTRY_CLICK）。角色按下描亮輪廓，放開後依動作播驚訝或笑聲，觸摸角色無震動。餵食由飼料鈕另行觸發；入口倒數保持安靜。 | 兩入口用各自整塊，伴貓取可見角色矩形並避開前景控制；泡泡不吃觸控。轉頁鎖請求，角色忙時不疊第二個動作音。【APK】[伴貓命中](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/home/view/other/home_companion_click_button.gdc.txt)、[伴貓](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/home/view/home_companion_cat.gdc.txt)、[觸覺](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/common/vibrate_manager.gdc.txt)。 |
| 9　局內分數、排行魚計數器 | 待機→收到已提交差額→滾動→末值定格。局內 0→276→576；排行 +12，18→30，名次稍後才改。【實測】[run_gemini/videos/04_prop_hint_L15.mp4](../evidence/Meowdoku測試/run_gemini/videos/04_prop_hint_L15.mp4) 5.5–7.7 s、[run_gemini/videos/02_rank_top1_L14.mp4](../evidence/Meowdoku測試/run_gemini/videos/02_rank_top1_L14.mp4) 8.6–11.8 s。 | 顯示元件無按下、放開或陰影變化。【APK】原作局內飛星從加分字出場等 800 ms 才起飛，再飛 570 ms。抵達 HUD 時 Score 同步彈至 1.20 倍／100 ms、回 1.00／200 ms，數字預設滾動 350 ms；以加分字為零約 +1,370 ms 抵達、+1,720 ms 滾定。錄影的 5.5／6.6／7.7 s 是抽格點。[飛分補間](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/game/view/combo_feedback_view.gdc.txt)、[數字滾動](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/ui/extensions/rolling_number.gdc.txt)。【建議】小螢幕或減少動態可改 1.06 倍或只改數字；排行魚用 `rank_score_count` 片段一次，局內抵達可用輕短高音。第一段首魚抵側槽時由 D2 觸發 RANK_COLLECTOR_FLY；第二段計數器提交末值時，只給一次合批輕觸並讀出總數。 | 整個數字區穿透，沒有點擊防抖；依交易 ID 去重，滾動途中由當前顯示值接向最新總值，不逐個整數播音。 |

<a id="music"></a>

## 第二部分　背景音樂（BGM）

### 六首曲目與循環

首頁及遊戲基底頁都有 `start_bgm`；`bgm_test` 的 0–16 共 17 組含停用、白噪音、下午茶、冥想、可愛、可愛預設關、下午茶加強等識別字，以 `MUSIC_BY_GROUP` 選路徑及開關狀態。原包 `bgm_test_config.gdc` 第 59–88 行列出選曲：G8 雨聲、G11 壁爐／鋼琴、G13 鋼琴／壁爐、G14 主旋律、G15 主旋律加雨、G16 主旋律加壁爐，對應下表的檔名。六列 state 均為 0（預設關），其餘舊組由同一查詢回落 G8。首頁或棋盤若用同一路徑，聲控重用既有的音樂串流；個別盤型另行指定專曲的條件未見證據。【APK】[音樂分組](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/bgm_test_config.gdc.txt)、[首頁](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/home/view/home_page.gdc.txt)、[基底頁](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/game/view/base_game_page.gdc.txt)、[聲控](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt)

| 曲目（省略 .ogg） | 總長／有聲（秒）【APK 量測】 | 循環點與版本差異 |
|---|---:|---|
| [bgm_meowdoku_melody](../evidence/Meowdoku測試/analysis/text/assets/assets/audio/bgm/bgm_meowdoku_melody.ogg.import.txt) | 74.59／73.84 | 主旋律基準，重心 1,040 Hz。設定循回預設起點，樣本接縫待聽。【APK 量測】【推估】較集中在中低頻。 |
| [bgm_meowdoku_melody_rain](../evidence/Meowdoku測試/analysis/text/assets/assets/audio/bgm/bgm_meowdoku_melody_rain.ogg.import.txt) | 74.57／74.57 | 主旋律＋雨聲命名，重心 2,708 Hz；設定循回預設起點，樣本接縫待聽。【APK 量測】【推估】環境層填住樂句的空隙。 |
| [bgm_meowdoku_melody_fireplace](../evidence/Meowdoku測試/analysis/text/assets/assets/audio/bgm/bgm_meowdoku_melody_fireplace.ogg.import.txt) | 74.58／74.57 | 主旋律＋壁爐命名，重心 2,770 Hz；設定循回預設起點，樣本接縫待聽。【APK 量測】【推估】高頻細節較主旋律版多。 |
| [bgm_fireplace_piano](../evidence/Meowdoku測試/analysis/text/assets/assets/audio/bgm/bgm_fireplace_piano.ogg.import.txt) | 80.01／80.00 | 壁爐／鋼琴版本，重心 3,746 Hz；設定循回預設起點，樣本接縫待聽。【APK 量測】【推估】持續環境紋理較明亮。 |
| [bgm_piano_fireplace](../evidence/Meowdoku測試/analysis/text/assets/assets/audio/bgm/bgm_piano_fireplace.ogg.import.txt) | 80.01／79.29 | 同長的另一鋼琴／壁爐版本，重心 702 Hz；設定循回預設起點，樣本接縫待聽。【APK 量測】【推估】較柔暗，兩者的樂器音量比例待聽。 |
| [bgm_rain](../evidence/Meowdoku測試/analysis/text/assets/assets/audio/bgm/bgm_rain.ogg.import.txt) | 79.02／79.01 | 雨聲命名，RMS −43.5 dBFS、重心 5,525 Hz；設定循回預設起點，樣本接縫待聽。【APK 量測】【推估】很輕且帶較高頻的環境底。 |

【APK】六份 `analysis/text/assets/assets/audio/bgm/*.ogg.import.txt` 列資源轉接。原包六個 AudioStreamOggVorbis 主資源未序列化非零 loop_offset；聲控 `_ensure_bgm_stream` 原行 812–825 會重用同路徑，載入新曲時若串流有 loop 屬性便設為 true。依資源設定從預設位置 0 秒循環，尚未以真機核聽三圈的銜接，也未取得拍號或人工修剪的樣點。[聲控](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt)、[量表](audio_measure.md)

【實測】該組初始音樂關、其餘三項開。齒輪入口的紅點在看過設定後消失，列內的音樂提示另有「玩家是否調整過音樂」判斷。【APK】選曲與開關隨組別；原作產品理由未確認。【建議】深度思考益智／棋類可首局預設關，設定只做一次紅點提醒；主曲開啟時以 −29～−23 LUFS-I 起調。街機捕魚、派對 H5、休閒動作可預設開，以 −22～−18 LUFS-I 起調，語音或關鍵警戒出現時壓低 4–6 dB。兩類皆保存玩家選擇，H5 音樂待有效使用者手勢解鎖才開始。[run_gemini/videos/16_popups_settings_profile.mp4](../evidence/Meowdoku測試/run_gemini/videos/16_popups_settings_profile.mp4) 3.0、11.0 s。[音樂紅點](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/ui/red_dot/red_dot_center.gdc.txt)、[音樂分組](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/bgm_test_config.gdc.txt)

### 暫停、讓聲與恢復

| 情境 | 原作證據 | 移植混音【建議】 |
|---|---|---|
| 廣告接管／關閉 | 【APK】聲控原行 738–747 遇常駐 `BANNER` 直接返回；非橫幅廣告展示／關閉才加入／移除 `BgmPauseReason.AD`。[聲控](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt)、[暫停](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/sound/bgm_pause_reason.gdc.txt)、[合併報告](../evidence/Meowdoku測試/最終報告.md) | 全螢幕接管前以 80 ms 淡至靜音後暫停；被接管時直接停。關閉且回前景、音樂仍開、所有暫停原因都解除時，從原游標以 180 ms 淡回。常駐橫幅不反覆改音量。 |
| 主線／每日挑戰失敗 | 【APK】暫停原因明列 `fail` 與 `daily_fail`，兩類失敗頁使用該機制；失敗曲 `level_fail` 長 5.28 s。【APK 量測】[暫停](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/sound/bgm_pause_reason.gdc.txt)、[失敗頁](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/result/view/game_fail_page.gdc.txt)、[日挑失敗](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/daily/view/daily_fail_page.gdc.txt)、[量表](audio_measure.md) | 各頁進場取得自己的暫停原因；失敗主音播一次，玩家停留讀字時保持安靜。重試或離頁只釋放自己的原因。 |
| 勝利曲、演出音 | 【APK】聲控原行 454–463 列 17 種事件：普通及四種特殊展盤、LEVEL_WIN、PASS_ANIM_CAT_WIN_1～3、CHEER／WHISTLE／CHEER_ALT、CHEER 與 CHEER_ALT 各自的 WHISTLE／FESTIVE 實體變體、LANDMARK_BADGE_APPEAR。原行 615–617 依解析後的 actual_kind 掛 `sfx:` 鍵再播音；758–773 於 finished 釋放，其他原因仍有效。事件 WHISTLE 實際對應 drum 檔（原行 350）。[聲控](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt)、[暫停](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/sound/bgm_pause_reason.gdc.txt)、[慶祝組](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/pass_anim_cat_config.gdc.txt)、[勝利頁](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/result/view/game_win_page.gdc.txt) | 有完整勝利樂句時 100 ms 淡停 BGM，樂句結束或跳過時回收原因；短徽章可只壓 6 dB，回復 250 ms。不同勝利變體選一首主音。 |
| Voice、短操作音 | 【APK】聲控分別檢查 `is_people_on`、`is_sound_on`。`play_people_voice` 原行 663–673 只檢查語音設定並播放，未見該路徑自動壓樂；原作淡入淡出值未確認。[聲控](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt) | 語音開始前或同幀用 50 ms 將 BGM 壓 4–6 dB，末音後留 100 ms、250 ms 回復。畫叉、按鈕可覆在背景上，連點不反覆抽低音樂。 |

【建議】例：失敗卡先取得 fail，續命廣告再取得 ad。廣告關閉只釋放 ad；若未獲獎而仍停在失敗卡，BGM 保持暫停。續命成立並真正離開卡面後才釋放 fail；此時再次檢查音樂開關、前景狀態及其他暫停原因。

### 移植時如何配樂

| 場景 | 內容與進出點【建議】 |
|---|---|
| 首頁／長時間解題 | 首頁用一段低密度旋律；進盤面保留節拍，減少主奏或只留環境聲。以 64–96 秒可閉合樂句起稿，在工程檔標前奏末拍、loop-in、loop-out 的樣點。手機連播三圈核聽接點。 |
| Hard／一般回合 | 困難關可於下一小節加低音、短節奏層或換專屬曲。橫幅結束後降回思考密度；關閉音樂仍看得到難度與規則。 |
| 節慶／日挑 | 同節拍、同長度、同起始樣點交付旋律、和聲、節奏、環境四條分軌（stems）。活動入口才加節慶配器，回主線一小節交疊收掉。活動限時提示從文字讀取，無須循環提醒音。 |
| 短局派對／街機 | 大廳接短循環；每局最後一拍留給結算主音。若上局只玩數秒，下局沿用播放游標，避免玩家反覆聽到同一段前奏。 |

<a id="audio-assets"></a>

## 第三部分　音效庫與設計原則

下列 12 個家族共 99 個不同檔名（含 6 首 BGM），以 APK 資源名省略 `.ogg`。**每列六個數值皆為【APK 量測】**。總長是播放器占用時間，有聲長是高於該檔峰值 −40 dB 的區間；半峰是從檔首到達半峰的時間，不能當作第一個可聽樣點。峰值、RMS 單位皆為 dBFS，RMS 含尾部安靜段。重心以 Hz 計，無法單獨辨認樂器或實際音高。用途取自各家族引用的 APK，僅取自檔名的部分特別標明。[量表](audio_measure.md)、[聲控](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt)

### 操作與盤面表情（9 檔）

【APK】短筆記、揭貓、錯誤、提示套用，以及半程表情或特殊標記。半程場景綁 halfway_emoji；genius_mark 由 play_people_voice 路徑觸發。格旁手勢有兩條實際路徑：原包 base_game_page.gdc 第 3817–3820 行依 LikeHandAnim 選 CLAP 或 BLOW_TRUMPET；sound_manager.gdc 第 294–295 行分別指向 tile_handlike_clip、tile_handlike_genius。天才標記由 genius_mark_feedback_view.gdc 第 29–30 行呼叫 VOICE_GENIUS_MARK。參見 A1、A2、B2。[棋盤手勢](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/game/view/base_game_page.gdc.txt)【推估】重心最高的筆記可以是細亮筆觸；取消筆記半峰僅 2 ms 且重心更低，較像短促的收筆。同樣是操作，7 ms 的錯放攻音會比 155 ms 的特殊稱讚更早突出。[聲控](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt)、[天才標記](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/game/view/genius_mark_feedback_view.gdc.txt)、[半程場景](../evidence/Meowdoku測試/analysis/text/assets/.godot/exported/133200997/export-2b586b97c6c1690884f6c98c887af36b-halfway_feedback.scn.txt)

| 檔名 | 總長 s | 有聲 s | 峰值 dBFS | RMS dBFS | 半峰 ms | 重心 Hz | 用途 |
|---|---:|---:|---:|---:|---:|---:|---|
| `genius_mark` | 1.01 | 0.77 | -7.7 | -24.2 | 155 | 3651 | B2 特殊標記稱讚／VOICE_GENIUS_MARK |
| `halfway_emoji` | 1.49 | 0.88 | -17.1 | -33.2 | 98 | 1625 | A2 半程表情出場 |
| `mark_cat` | 1.11 | 0.76 | -17.2 | -38.7 | 24 | 5667 | 揭示正確貓 |
| `mark_wrong_1` | 1.53 | 0.82 | -9.1 | -26.6 | 7 | 1157 | 錯放提示 |
| `mark_x_2` | 0.20 | 0.13 | -21.7 | -37.2 | 30 | 6826 | 作排除筆記 |
| `tile_handlike_clip` | 0.85 | 0.73 | -6.9 | -35.4 | 49 | 2871 | A1 格旁拍手手勢／CLAP |
| `tile_handlike_genius` | 1.61 | 1.38 | -8.6 | -30.1 | 75 | 3636 | 手勢變體吹號／BLOW_TRUMPET，依實際手勢選播 |
| `unmark_x_2` | 0.18 | 0.05 | -10.3 | -29.0 | 2 | 998 | 取消筆記 |
| `use_hint` | 0.72 | 0.65 | -11.3 | -29.3 | 31 | 4073 | 提示生效 |

### 盤面進場（5 檔）

【APK】普通、特殊、Hard、Super Hard、金魚各有音檔。game_start_se 含門檻 21 及普通／特殊統一／依型別處理分支。【推估】五檔半峰 6–28 ms，適合緊貼展盤第一拍。特殊與超難檔六項量測一致。【APK】逐位元核對原包，兩檔從第一個 Vorbis 封包至檔尾相同，容器內嵌資源 ID 有差異。[關音](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/game_start_se_config.gdc.txt)

| 檔名 | 總長 s | 有聲 s | 峰值 dBFS | RMS dBFS | 半峰 ms | 重心 Hz | 用途 |
|---|---:|---:|---:|---:|---:|---:|---|
| `board_enter_1` | 1.08 | 0.98 | -16.0 | -30.0 | 6 | 1177 | 普通展盤 |
| `board_enter_golden_fish` | 1.74 | 1.29 | -10.0 | -25.4 | 19 | 1898 | 金魚展盤 |
| `board_enter_hard` | 1.50 | 1.00 | -14.8 | -30.7 | 28 | 1456 | Hard 展盤 |
| `board_enter_special` | 1.60 | 1.04 | -11.1 | -27.8 | 14 | 1749 | 統一特殊進場 |
| `board_enter_super_hard` | 1.60 | 1.04 | -11.1 | -27.8 | 14 | 1749 | Super Hard 展盤 |

### 連擊語音（日文、英文 AI 貓聲）（20 檔）

【APK】編號 03–12 每個位置各備日文與英文 AI 貓聲；語言家族、實驗分組與 combo_count 都參與選擇。【推估】高頻重心多落在 2–4 kHz；第 5 階日版 368 ms 才到半峰，英文版 15 ms。兩版宜對字卡起點，重音可各自標 cue。[詞庫](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/combo_voice_config.gdc.txt)

| 檔名 | 總長 s | 有聲 s | 峰值 dBFS | RMS dBFS | 半峰 ms | 重心 Hz | 用途 |
|---|---:|---:|---:|---:|---:|---:|---|
| `combo_03_en_ai_cat` | 0.78 | 0.61 | -9.6 | -26.5 | 111 | 3274 | 英文 AI 貓聲連擊 03 |
| `combo_03_jp` | 0.73 | 0.49 | -8.9 | -25.2 | 85 | 3027 | 日文連擊 03 |
| `combo_04_en_ai_cat` | 0.58 | 0.50 | -9.0 | -23.9 | 106 | 3497 | 英文 AI 貓聲連擊 04 |
| `combo_04_jp` | 0.94 | 0.68 | -8.9 | -23.3 | 200 | 3504 | 日文連擊 04 |
| `combo_05_en_ai_cat` | 0.77 | 0.59 | -9.8 | -25.2 | 15 | 2922 | 英文 AI 貓聲連擊 05 |
| `combo_05_jp` | 0.80 | 0.54 | -4.9 | -22.4 | 368 | 2952 | 日文連擊 05 |
| `combo_06_en_ai_cat` | 0.86 | 0.67 | -8.8 | -24.5 | 6 | 3236 | 英文 AI 貓聲連擊 06 |
| `combo_06_jp` | 0.79 | 0.61 | -7.1 | -20.8 | 97 | 2454 | 日文連擊 06 |
| `combo_07_en_ai_cat` | 0.81 | 0.73 | -9.7 | -24.1 | 13 | 2968 | 英文 AI 貓聲連擊 07 |
| `combo_07_jp` | 0.82 | 0.65 | -6.5 | -20.5 | 161 | 2656 | 日文連擊 07 |
| `combo_08_en_ai_cat` | 1.18 | 1.01 | -6.4 | -21.6 | 56 | 2088 | 英文 AI 貓聲連擊 08 |
| `combo_08_jp` | 0.82 | 0.59 | -9.0 | -25.0 | 142 | 3506 | 日文連擊 08 |
| `combo_09_en_ai_cat` | 0.92 | 0.74 | -8.4 | -23.1 | 2 | 2229 | 英文 AI 貓聲連擊 09 |
| `combo_09_jp` | 0.71 | 0.51 | -6.4 | -22.7 | 80 | 3053 | 日文連擊 09 |
| `combo_10_en_ai_cat` | 0.80 | 0.70 | -8.9 | -23.9 | 1 | 2905 | 英文 AI 貓聲連擊 10 |
| `combo_10_jp` | 0.81 | 0.63 | -5.5 | -20.0 | 133 | 2696 | 日文連擊 10 |
| `combo_11_en_ai_cat` | 0.76 | 0.66 | -8.5 | -23.9 | 60 | 2937 | 英文 AI 貓聲連擊 11 |
| `combo_11_jp` | 0.77 | 0.62 | -8.9 | -24.5 | 56 | 3709 | 日文連擊 11 |
| `combo_12_en_ai_cat` | 1.13 | 0.98 | -6.9 | -22.7 | 13 | 2642 | 英文 AI 貓聲連擊 12 |
| `combo_12_jp` | 0.81 | 0.70 | -6.6 | -20.5 | 55 | 2911 | 日文連擊 12 |

### 連擊詞與舊版語音（26 檔）

【APK】一般十詞、跨關特殊四詞、困難／特殊十詞與兩個舊檔。檔名後綴對應詞庫分組，音檔內容與錄音者未聽證。【推估】excellent 的重心 6,578 Hz、unreal 為 1,907 Hz，語氣明暗差異可能大；great 半峰 255 ms，dominating 僅 18 ms，字卡亮相不一定要對最大能量。[詞庫](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/combo_voice_config.gdc.txt)、[聲控](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt)

| 檔名 | 總長 s | 有聲 s | 峰值 dBFS | RMS dBFS | 半峰 ms | 重心 Hz | 用途 |
|---|---:|---:|---:|---:|---:|---:|---|
| `combo_amazing_s6` | 1.72 | 1.04 | -7.8 | -22.5 | 112 | 4427 | 一般詞 amazing |
| `combo_breathtaking_s10` | 1.19 | 1.05 | -4.2 | -20.4 | 217 | 3528 | 一般高階詞 breathtaking |
| `combo_brilliant_s15` | 0.78 | 0.70 | -8.4 | -21.8 | 55 | 2308 | 困難／特殊詞 brilliant |
| `combo_dominating_s15` | 0.74 | 0.67 | -7.3 | -20.4 | 18 | 2354 | 困難／特殊詞 dominating |
| `combo_encourage` | 0.28 | 0.12 | -13.7 | -34.2 | 3 | 2064 | 舊版鼓勵，與 btn_click_2 的 Vorbis 封包相同；現行出場未確認 |
| `combo_epic_s10` | 0.79 | 0.72 | -5.5 | -20.8 | 59 | 2473 | 一般高階詞 epic |
| `combo_excellent_s6` | 1.46 | 0.71 | -8.1 | -25.9 | 106 | 6578 | 一般詞 excellent |
| `combo_flawless_s15` | 1.04 | 0.96 | -4.1 | -18.3 | 121 | 3120 | 困難／特殊詞 flawless |
| `combo_godlike_s14` | 0.97 | 0.89 | -8.1 | -21.4 | 65 | 1828 | 跨關特殊詞 godlike |
| `combo_great_s6` | 1.39 | 0.92 | -8.3 | -23.9 | 255 | 4557 | 一般詞 great |
| `combo_incredible_s15` | 0.96 | 0.80 | -5.6 | -22.7 | 72 | 2394 | 困難／特殊詞 incredible |
| `combo_insane_s10` | 1.02 | 0.91 | -6.0 | -21.7 | 51 | 6060 | 一般高階詞 insane |
| `combo_invincible_s15` | 1.44 | 1.22 | -5.6 | -18.6 | 78 | 3465 | 困難／特殊詞 invincible |
| `combo_legendary_s14` | 1.19 | 1.09 | -6.2 | -20.3 | 135 | 3758 | 跨關特殊詞 legendary |
| `combo_nice_s6` | 1.42 | 0.86 | -7.8 | -25.1 | 251 | 4631 | 一般詞 nice |
| `combo_outstanding_s15` | 1.38 | 1.09 | -4.3 | -18.8 | 91 | 3849 | 困難／特殊詞 outstanding |
| `combo_overpowered_s15` | 1.23 | 1.05 | -4.7 | -18.6 | 60 | 1880 | 困難／特殊詞 overpowered |
| `combo_perfect_s6` | 1.43 | 0.70 | -8.3 | -25.2 | 168 | 3628 | 一般詞 perfect |
| `combo_phenomenal_s14` | 1.14 | 0.99 | -5.1 | -20.0 | 189 | 1855 | 跨關特殊詞 phenomenal |
| `combo_sharp_s15` | 0.85 | 0.68 | -7.1 | -22.8 | 106 | 3258 | 困難／特殊詞 sharp |
| `combo_solid_s15` | 0.79 | 0.61 | -6.8 | -23.6 | 94 | 4644 | 困難／特殊詞 solid |
| `combo_spectacular_s14` | 1.64 | 1.50 | -4.8 | -21.6 | 112 | 4562 | 跨關特殊詞 spectacular |
| `combo_unbelievable_s6` | 1.93 | 1.36 | -7.8 | -21.1 | 69 | 2318 | 一般詞 unbelievable |
| `combo_unreal_s10` | 1.08 | 0.96 | -6.8 | -20.1 | 78 | 1907 | 一般高階詞 unreal |
| `combo_unstoppable_s15` | 1.19 | 1.09 | -6.2 | -20.4 | 38 | 3844 | 困難／特殊詞 unstoppable |
| `combo_voice` | 0.89 | 0.44 | -1.0 | -17.8 | 232 | 4231 | 舊版人聲，現行出場未確認 |

### 過關、失敗與結算（4 檔）

【APK】全盤完成、勝、敗與勝利頁結算。board_view.gdc 原行 998 於全盤貓重播時呼叫 ALL_CLEARED（A1），局部 Clear 見 A3。PASS_PAGE_SETTLE 在聲控有資產對應，未查到勝利頁的直接掛點；C4／F5 依結算卡收束幀選配【建議】。【推估】勝利半峰 666 ms、失敗 26 ms，前者較像先蓄再展開，後者可很快給出結果。全清 3.27 s 中有聲僅 1.07 s，應把尾段留給下一頁。[聲控](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt)、[筆記盤](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/gameplay/view/board_view.gdc.txt)、[勝利頁](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/result/view/game_win_page.gdc.txt)

| 檔名 | 總長 s | 有聲 s | 峰值 dBFS | RMS dBFS | 半峰 ms | 重心 Hz | 用途 |
|---|---:|---:|---:|---:|---:|---:|---|
| `all_cleared` | 3.27 | 1.07 | -13.7 | -35.1 | 111 | 2785 | A1 全盤貓展示／重播 |
| `level_fail` | 5.28 | 4.68 | -10.0 | -25.2 | 26 | 1036 | 失敗 |
| `level_win` | 5.75 | 3.68 | -5.1 | -26.2 | 666 | 2571 | 一般勝利 |
| `pass_page_settle` | 2.00 | 1.23 | -5.2 | -24.1 | 106 | 1502 | C4／F5 結算卡收束候選，實際掛點未確認 |

### 慶祝貓（8 檔）

【APK】G1 以剩命選勝音。pass_anim_cat_config.gdc 原行 88–92、107–111 將剩 1／2／3 命分別對到 win_1／2／3；其他分組可按動作、權重、輪次或 Hard 狀態選聲。【APK 量測】這三檔總長依序 2.89／3.87／5.21 秒，整段 RMS −24.8／−24.2／−23.0 dBFS、重心 1,903／1,937／2,536 Hz。[原包選聲對照](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/pass_anim_cat_config.gdc.txt)【推估】多數半峰約 0.1 s，但 alt_whistle 約 0.97 s；切同一套動畫時，兩個哨聲版本的第一重拍可能不同。[慶祝組](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/pass_anim_cat_config.gdc.txt)、[勝利頁](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/result/view/game_win_page.gdc.txt)

| 檔名 | 總長 s | 有聲 s | 峰值 dBFS | RMS dBFS | 半峰 ms | 重心 Hz | 用途 |
|---|---:|---:|---:|---:|---:|---:|---|
| `pass_anim_cat_cheer_alt_festive` | 5.60 | 4.52 | -4.7 | -22.2 | 109 | 2653 | 替代節慶歡呼 |
| `pass_anim_cat_cheer_alt_whistle` | 6.11 | 4.55 | -4.0 | -22.8 | 966 | 2518 | 替代歡呼／哨聲 |
| `pass_anim_cat_cheer_festive` | 5.61 | 4.52 | -4.6 | -22.2 | 109 | 2615 | 節慶歡呼 |
| `pass_anim_cat_cheer_whistle` | 6.11 | 4.55 | -4.7 | -22.8 | 110 | 2512 | 歡呼／哨聲 |
| `pass_anim_cat_drum` | 5.88 | 4.90 | -4.1 | -21.9 | 109 | 2839 | 擊鼓慶祝 |
| `pass_anim_cat_win_1` | 2.89 | 2.62 | -6.8 | -24.8 | 104 | 1903 | C4 G1 剩 1 命勝利主音 |
| `pass_anim_cat_win_2` | 3.87 | 2.70 | -4.8 | -24.2 | 107 | 1937 | C4 G1 剩 2 命勝利主音 |
| `pass_anim_cat_win_3` | 5.21 | 3.82 | -5.2 | -23.0 | 108 | 2536 | C4 G1 剩 3 命勝利主音 |

### 排行收魚、計數與名次（6 檔）

【APK】D2 有兩段收魚。原包 game_page.gdc 第 1236–1241 行按盤面剩魚的起飛順序選 1／2／3；rank_activity_change_page_v2.gdc 第 586–594 行在倍率區飛向己方排行列時，再依起飛順序選同三檔。指標超過第三尾取第 3 檔。倍率確實升階時播 RANK_RISE_UP（原行 534–536）；排行魚數滾動另播 RANK_SCORE_COUNT（原行 2267–2268）。另見 [名次列](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/view/rank_cell.gdc.txt) 原行 598–606、634–638 的抬升／落下兩音。【推估】三個收魚檔重心 5,046–6,318 Hz、半峰 344–370 ms，適合飛行途中變亮；計數音半峰 1,075 ms，可把中段留給數字爬升。[遊戲頁](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/game/view/game_page.gdc.txt)、[名次頁](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/view/rank_activity_change_page_v2.gdc.txt)

| 檔名 | 總長 s | 有聲 s | 峰值 dBFS | RMS dBFS | 半峰 ms | 重心 Hz | 用途 |
|---|---:|---:|---:|---:|---:|---:|---|
| `rank_fish_collect_1` | 0.87 | 0.80 | -15.5 | -34.5 | 370 | 6318 | D2 兩段群飛，第 1 尾 |
| `rank_fish_collect_2` | 0.91 | 0.82 | -14.3 | -32.8 | 344 | 5046 | D2 兩段群飛，第 2 尾 |
| `rank_fish_collect_3` | 1.64 | 0.96 | -14.9 | -36.6 | 357 | 5285 | D2 兩段群飛，第 3 尾起 |
| `rank_rise_down` | 1.17 | 0.83 | -11.5 | -29.2 | 64 | 4281 | 榜位下降 |
| `rank_rise_up` | 1.29 | 1.23 | -19.5 | -33.9 | 66 | 3223 | D2 倍率升階／D3 名次列抬升 |
| `rank_score_count` | 2.34 | 1.99 | -12.2 | -30.1 | 1075 | 3344 | 排行魚數滾動 |

### 段位與里程碑（4 檔）

【APK】段位進度長短版、跨段與里程碑徽章。D4 取得 1–10 星用短版，超過 10 星用長版（rank_tier_settlement_page.gdc 原行 14、358–360）。【推估】進度長短版的重心 667／504 Hz，可能偏厚；徽章重心 7,740 Hz，可能以亮色上緣突出亮相。[段位結算](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/view/rank_tier_settlement_page.gdc.txt)、[徽章](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/result/view/landmark_badge_page.gdc.txt)

| 檔名 | 總長 s | 有聲 s | 峰值 dBFS | RMS dBFS | 半峰 ms | 重心 Hz | 用途 |
|---|---:|---:|---:|---:|---:|---:|---|
| `landmark_badge_appear` | 3.38 | 2.18 | -10.1 | -28.1 | 149 | 7740 | 里程碑徽章顯示 |
| `rank_tier_next` | 2.76 | 1.98 | -10.1 | -24.2 | 648 | 2571 | 跨入下一段 |
| `rank_tier_progress_up` | 0.88 | 0.82 | -10.8 | -22.7 | 81 | 667 | 段位進度長版 |
| `rank_tier_progress_up_short` | 0.50 | 0.49 | -11.5 | -21.7 | 81 | 504 | 段位進度短版 |

### 排行寶箱（2 檔）

【APK】排行寶箱出現與打開，D4 賽季禮箱出場後 +2,500 ms 播音、+2,880 ms 震動；玩家另按開箱才觸發開蓋，+883.4 ms 是通知回呼而非音檔長度（rank_gift_cell.gdc 原行 19、23、28、133、141、201）。【推估】出現音半峰 512 ms，較像慢揭幕；開箱 28 ms，較適合扣住掀蓋。[排行禮](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/view/rank_gift_cell.gdc.txt)

| 檔名 | 總長 s | 有聲 s | 峰值 dBFS | RMS dBFS | 半峰 ms | 重心 Hz | 用途 |
|---|---:|---:|---:|---:|---:|---:|---|
| `rank_box_appear` | 1.06 | 0.81 | -9.9 | -28.5 | 512 | 4583 | 排行箱亮相 |
| `rank_box_open` | 2.15 | 1.68 | -5.9 | -23.9 | 28 | 2075 | 排行箱開蓋 |

### 首頁伴貓（7 檔）

【APK】E4 進場招手播 wave，主動點貓選 surprise 或笑聲 laugh。點飼料鈕才用 eat；normal idle／洗臉待機／剛進入 hungry idle 才分別用 idle／wash／hungry。wash 與 laugh 走場景綁的 AudioStream；其餘依動作走 Kind（home_companion_cat.gdc 原行 611–632）。【推估】待機重心 463 Hz、有聲 0.19 s；招手重心 3,605 Hz、半峰 816 ms，可能在手抵達高點時才最亮。[伴貓](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/home/view/home_companion_cat.gdc.txt)、[伴貓場景](../evidence/Meowdoku測試/analysis/text/assets/.godot/exported/133200997/export-630d245db268630421ded644a02eb4c2-home_companion_cat.scn.txt)

| 檔名 | 總長 s | 有聲 s | 峰值 dBFS | RMS dBFS | 半峰 ms | 重心 Hz | 用途 |
|---|---:|---:|---:|---:|---:|---:|---|
| `companion_eat` | 2.07 | 1.93 | -11.4 | -39.2 | 336 | 3254 | 點飼料鈕後進食 |
| `companion_hungry` | 2.50 | 1.75 | -12.0 | -31.5 | 614 | 1559 | 飢餓 |
| `companion_idle` | 2.01 | 0.19 | -18.5 | -38.3 | 1346 | 463 | 待機 |
| `companion_laugh` | 1.41 | 0.79 | -11.4 | -28.6 | 348 | 737 | 主動點貓／笑臉 |
| `companion_surprise` | 1.48 | 0.48 | -11.7 | -29.2 | 354 | 3276 | 主動點貓／驚訝 |
| `companion_wash` | 3.23 | 1.95 | -8.3 | -29.8 | 1694 | 1760 | 洗臉待機 |
| `companion_wave` | 1.68 | 1.16 | -11.3 | -27.4 | 816 | 3605 | 角色進場招手 |

### 按鈕與彈窗（2 檔）

【APK】通用觸鍵、面板開啟。未確認有獨立的全域關窗檔。逐位元核對原包，btn_click_2 與 combo_encourage 從第一個 Vorbis 封包至檔尾相同，容器內嵌資源 ID 有差異。【推估】觸鍵半峰 3 ms，像短促接觸；彈窗 23 ms 才到半峰，可在卡面已開始變大時發展。[視窗](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/ui/base/ui_base_window.gdc.txt)、[聲控](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt)

| 檔名 | 總長 s | 有聲 s | 峰值 dBFS | RMS dBFS | 半峰 ms | 重心 Hz | 用途 |
|---|---:|---:|---:|---:|---:|---:|---|
| `btn_click_2` | 0.28 | 0.12 | -13.7 | -34.2 | 3 | 2064 | 基礎按鍵 |
| `dlg_open_1` | 0.19 | 0.16 | -11.3 | -27.0 | 23 | 1475 | 彈窗打開 |

### 背景音樂（6 檔）

【APK】首頁與棋盤共用的曲庫，分組選擇與初始設定見第二部分。【推估】三個主旋律版本幾乎等長且半峰約 0.20 s；純雨聲 6.25 s 才到半峰，可能呈持續底噪而沒有清楚首拍。[音樂分組](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/bgm_test_config.gdc.txt)、[聲控](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt)

| 檔名 | 總長 s | 有聲 s | 峰值 dBFS | RMS dBFS | 半峰 ms | 重心 Hz | 用途 |
|---|---:|---:|---:|---:|---:|---:|---|
| `bgm_fireplace_piano` | 80.01 | 80.00 | -13.2 | -31.8 | 1507 | 3746 | 壁爐／鋼琴 |
| `bgm_meowdoku_melody` | 74.59 | 73.84 | -12.5 | -27.9 | 197 | 1040 | 主旋律 |
| `bgm_meowdoku_melody_fireplace` | 74.58 | 74.57 | -12.3 | -27.8 | 198 | 2770 | 主旋律＋壁爐 |
| `bgm_meowdoku_melody_rain` | 74.57 | 74.57 | -12.5 | -27.8 | 197 | 2708 | 主旋律＋雨 |
| `bgm_piano_fireplace` | 80.01 | 79.29 | -14.9 | -31.7 | 1503 | 702 | 鋼琴／壁爐 |
| `bgm_rain` | 79.02 | 79.01 | -16.3 | -43.5 | 6253 | 5525 | 雨聲 |

### 由數據決定觸發方法

- **點下去要立即有感。**【APK 量測】一般觸鍵總長 0.28 s、有聲 0.12 s、半峰 3 ms；畫叉 0.20 s、有聲 0.13 s、半峰 30 ms。揭貓雖長 1.11 s，半峰仍只有 24 ms。【建議】輸入確認當幀起音，較長的裝飾尾韻可以讓位給下一手。[量表](audio_measure.md)
- **事件的重要程度要比較同一指標。**【APK 量測】以觸鍵 RMS −34.2 為基準，錯放 −26.6（高 7.6 dB）、開箱 −23.9（高 10.3 dB）、勝利 −26.2（高 8.0 dB）；三者的峰值分別高出觸鍵 4.6、7.8、8.6 dB。排行上升的峰值 −19.5 反而低於觸鍵 −13.7。檔案電平差不等同真機感知音量。【APK】聲控列有 MARK_WRONG_LOW／LEVEL_FAIL_LOW，A/B 值 2、4、5 分別標示弱化錯誤、弱化失敗、綜合減量；原包聲音表只見標準錯誤與失敗音檔。低量事件實際接線及衰減值未確認。[錯放分組](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/wrong_cat_effect_config.gdc.txt)。【建議】柔和模式先以標準版本減 3–6 dB 試聽。混音時先用音區、時間與讓聲建立層次，再調推桿。[量表](audio_measure.md)
- **序列與隨機各有用途。**【APK】聲控有 `resolve_variant_kind`、`randi`；收魚呼叫端可見 `fish_kinds`、`clampi` 以及順序參數。原包確認兩段魚群回呼均依起飛索引選第 1→2→3 檔，索引超過 2 仍取第 3 檔。【建議】三尾魚按第 1、2、3 尾各取一檔；跨批若需變化，可在同一階另備兩種音色並避開上一檔。大量收集只取首、中、末三個重點。[遊戲頁](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/game/view/game_page.gdc.txt)、[名次頁](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/view/rank_activity_change_page_v2.gdc.txt)、[聲控](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt)
- **連擊優先更換已錄好的詞。**【APK】`s6` 六詞與 `s10` 四詞進一般池；`s14` 四詞依跨關連擊每 100 次循環的 25／50／75／100 對應 Spectacular／Phenomenal／Legendary／Godlike；`s15` 十詞進 Hard／特殊池。一般序列為 Nice、Great、Perfect、Excellent、Amazing、Unbelievable、Unreal、Insane、Epic、Breathtaking。另有 03–12 的日文及英文 AI 貓聲，依語言／實驗／連擊組態擇一套。後綴與實驗值有對應線索，原命名理由、每組觸發率未確認；不能用 6、10、14、15 當必達連擊數。可讀腳本沒有動態 `pitch_scale` 的證據。【建議】保持錄音原調；快速跨兩階只讀最新可見的一詞。[詞庫](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/combo_voice_config.gdc.txt)、[詞階](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/gameplay/model/combo_type.gdc.txt)、[聲控](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt)
- **保留長尾，但不中斷輸入。**【APK 量測】`pass_anim_cat_cheer_alt_whistle` 與一般 whistle 同為 6.11 s／有聲 4.55 s，半峰相差 856 ms。【建議】每個動作使用自己的重音標記；點「繼續」就淡退舊頁聲音，下一頁不必等整檔播完。[量表](audio_measure.md)

| 總檔長分級【APK 量測】 | 檔數（含 BGM） | 典型用法與移植方式【建議】 |
|---|---:|---|
| 瞬間，<0.30 s | 5 | 按鍵、畫叉、收筆、開窗。輸入端直接播，拖曳以限頻疏開。 |
| 短，0.30–1.20 s（含兩端） | 46 | 揭貓、單一詞語、短段位進度；對準動作，尾音留給後續。 |
| 中，>1.20–3.00 s | 30 | 特殊進場、收魚多段、開箱、伴貓動作；以單次事件啟動，自然尾端可淡退。 |
| 長，>3.00 s | 18 | 勝敗主音、完整慶祝、徽章、背景循環。前景主音只留一個並支援跳過，BGM 獨立管理。 |

<a id="mechanism-cues"></a>

## 第四部分　逐機制聲音時間軸

每個編號與[分鏡](motion-fx-spec.md)對應。**0 ms 是該段觸發瞬間**；同一機制包含兩次玩家選擇時，以「按下後 0」「發獎後 0」重新起算。已錄到的片頭時間另寫在「對時依據」，方便動畫師在原片上定位。沒有錄到觸發幀時，以第一個可辨畫面作零點。表中時間是聲音發出播放指令的時間；列有半峰偏移時，另外標出想對齊的重音。每列的相對音量是完成響度整備後、相對該音軌預設 0 dB 的**播放增益【建議】**；「靜音」不占播放聲部。輕／中／強觸感按第五部分打樣。證據欄的「畫面」對應該節所引原片，「事件」對應該節與[聲控](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt)、[觸覺](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/common/vibrate_manager.gdc.txt)的識別字；原作實際聲畫偏移、音量與震幅均未確認。

#### A　操作回饋

### A1 分層落子回饋鏈

**倫理等級**　🟢 一般。

**對時依據**　落子確認為 0。碎片與 +768 同見於 [run_gemini/videos/01_place_combo_L14.mp4](../evidence/Meowdoku測試/run_gemini/videos/01_place_combo_L14.mp4) 1.1 s，2.2 s 有飛星；另一局 5.5 s 放子、6.6 s 滾分、7.7 s 定格。【實測】[run_gemini/videos/04_prop_hint_L15.mp4](../evidence/Meowdoku測試/run_gemini/videos/04_prop_hint_L15.mp4)。5.5／6.6／7.7 s 相隔 1.1 秒，是抽格時距。原作排程以加分字出場為起點，等 800 ms 才起飛，飛行另計 570 ms。兩個起點分開標記。【APK】[飛星與分數彈跳](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/game/view/combo_feedback_view.gdc.txt)、[發射排程](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/game/view/base_game_page.gdc.txt)、[滾數](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/ui/extensions/rolling_number.gdc.txt)。放貓與筆觸事件見[聲控](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt)、[筆記盤](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/gameplay/view/board_view.gdc.txt)。

| 時間 (ms) | 聲音 | 檔案或類型 | 相對音量 | 震動 | 備註（音高、輪替、可略過） | 來源 |
|---|---|---|---|---|---|---|
| 落子確認 0 | 格心落定 | mark_cat | 0 dB | 中脆一次，15–30 ms；CELL_PLACE_CAT | 半峰 24 ms。放貓程式使用 LEVEL3，脈寬為新作起始值。 | 【實測】畫面；【APK】事件；【建議】配聲 |
| 拍手圖示首幀 0（選配） | 手勢拍點 | tile_handlike_clip（CLAP）／tile_handlike_genius（BLOW_TRUMPET） | −8 dB | 無新增 | 圖示進入 Clap／BlowTrumpet 才取對應檔；只播選中的手勢。與有效語音爭聲時保留落子與語音。 | 【實測】畫面；【APK】事件；【建議】配聲 |
| 加分字出場 +800；起飛後 0–570 | 單星離格 | 自製短滑音，可略 | −10 dB | 無 | 音從起飛幀開始。較快的新作可縮短等待，保留實際抵達回呼。 | 【APK】飛行；【建議】配聲 |
| 起飛後 +570；加分字出場後約 +1370 | 抵達 Score | 自製單點 | −8 dB | 無 | 依星抵達事件觸發一次。字從 1 倍上彈至 1.2 倍用 100 ms，回到原大再用 200 ms。 | 【APK】畫面參數；【建議】配聲 |
| 起飛後 +570 至 +920；加分字出場後約 +1370 至 +1720 | 總分滾至確定值 | 沿用抵達聲 | 無新增 | 無 | 滾數預設 350 ms，末值與逐位數字不再發聲。 | 【APK】滾數；【建議】配聲 |
| 全盤重播揭示 0（終局分支） | 全盤貓一起出現 | all_cleared | −4 dB | 無新增 | replay_all_cat_appear 呼叫 ALL_CLEARED；僅每次完整全盤演出一次。與勝利主音依 F5 交接。 | 【APK】全盤事件；【建議】增益 |

**連續觸發時**　【建議】120 ms 內同目標合一束飛分，落子聲最多 2 軌。新手首個落點保留，最近一筆入帳尾音收完。

**沒有聲音時的替代**　【建議】色碎片指出落點，橘色 +數值與金星連到總分。

**移植建議**　【建議】三消以消除中心取代格心，捕魚與動作遊戲以 120–150 ms 合批多次命中，每批僅一次主攻音和一束飛分，所有命中各自記帳。

### A2 連擊詞階梯與畫面讓位仲裁

**倫理等級**　🟢 一般。

**對時依據**　本次詞階成立為 0。Nice／Excellent／Amazing 見【實測】[run_gemini/videos/01_place_combo_L14.mp4](../evidence/Meowdoku測試/run_gemini/videos/01_place_combo_L14.mp4) 1.1、5.4、6.5 s。詞庫與畫面擁擠時的收字處理見【APK】[詞階](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/gameplay/model/combo_type.gdc.txt)、[詞庫](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/combo_voice_config.gdc.txt)、[詞面](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/game/view/combo_feedback_view.gdc.txt)。另見【APK】[過半顯示與音效開關](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/game/view/halfway_feedback.gdc.txt)、[過半音軌](../evidence/Meowdoku測試/analysis/text/assets/.godot/exported/133200997/export-2b586b97c6c1690884f6c98c887af36b-halfway_feedback.scn.txt)。

| 時間 (ms) | 聲音 | 檔案或類型 | 相對音量 | 震動 | 備註（音高、輪替、可略過） | 來源 |
|---|---|---|---|---|---|---|
| 詞階成立 0 | 詞卡取得顯示位置 | 和 A1 同手時先留 mark_cat | 沿用 A1 | 沿用落子 | 先決定上緣詞卡能否顯示，再排人聲；無落子音可於詞首播放。 | 【實測】畫面；【APK】事件；【建議】配聲 |
| 詞階成立後 +80 至 +150 | 詞卡彈出，開始讀詞 | 一般 s6／s10，或 combo_03–12_jp／en_ai_cat | −3 dB | 無新增 | 待落子音半峰（24 ms）過後再進語音。分組符合時，以 s14 跨關 25／50／75／100 節點四詞，或 s15 Hard／特殊十詞替換一般詞。只播符合當次模式的一個檔。 | 【APK】詞庫；【APK 量測】半峰；【建議】延時 |
| 過半橫幅接管 0（條件分支） | 過半表情出場 | halfway_emoji | −5 dB | 無新增 | 聲效隨 SFX 開關；取代尚未起播的普通連擊語音。過半與答對同幀可略去拍手伴奏。 | 【APK】內嵌音軌；【建議】增益與讓聲 |
| +180 至 +760；約 +600 至 +1000 退字 | 詞面結束 | 已起播的短詞尾段 | 原增益／淡退 | 無 | 詞被撤回時取消待播；已開始且無新訊息競爭時保留自然字尾。 | 【建議】 |

**連續觸發時**　【建議】人聲同時 1 條，550 ms 內快速跨階僅保留最新且仍可見的詞；錯放清除候播。詞庫替換提升張力，預設音高倍率 1.0。

**沒有聲音時的替代**　【建議】詞面、色帶及實得分仍更新；語音／音效可分別關閉。

**移植建議**　【建議】節奏遊戲以連準數換短詞，保留譜面與判定字的閱讀位置。

### A3 區塊完成 Clear 慶祝

**倫理等級**　🟢 一般。

**對時依據**　第一次完成列／欄／色區的有效操作為 0。【實測】[run_gemini/videos/04_prop_hint_L15.mp4](../evidence/Meowdoku測試/run_gemini/videos/04_prop_hint_L15.mp4) 5.5 s 出現 Clear；[run_gpt/videos/ClearCombo31.mp4](../evidence/Meowdoku測試/run_gpt/videos/ClearCombo31.mp4) 2.5 s 可見局部完成。【APK】局部完成與全盤演出有不同入口。[完整標記](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/gameplay/core/full_mark_detector.gdc.txt)、[基底頁](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/game/view/base_game_page.gdc.txt)、[筆記盤](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/gameplay/view/board_view.gdc.txt)

| 時間 (ms) | 聲音 | 檔案或類型 | 相對音量 | 震動 | 備註（音高、輪替、可略過） | 來源 |
|---|---|---|---|---|---|---|
| 0 | 完成的那格 | 沿用本次 mark_cat 或筆記音 | 0 dB | 僅作筆記可輕擊；同手揭貓沿用 A1 中擊 | 局部完成有 LEVEL2 線索；同手只派一個主接觸音與一次觸感。 | 【實測】畫面；【APK】事件；【建議】配聲 |
| 60–320；約 +600 退場 | 局部 Clear 閃字 | 選配自製短和音 | −8 dB | 無 | 已有連擊語音就略過。all_cleared 的可見呼叫在全盤揭示重播，不拿來配每一列。 | 【建議】 |

**連續觸發時**　【建議】一次完成多個單元只播一次；350 ms 內相鄰完成以同一尾音收束。

**沒有聲音時的替代**　【建議】已完成單元加框，格旁顯示 Clear，永久盤態可再查。

**移植建議**　【建議】賓果同時成兩線時保留「2 線」與圖形，和音只奏一次。

### A4 雙色標記語言（玩家筆記 vs 錯誤痕跡）

**倫理等級**　🟢 一般。

**對時依據**　每格狀態改變為 0；取消筆記、錯放各自起算。【實測】[run_gemini/shots/L02_01_xmark.png](../evidence/Meowdoku測試/run_gemini/shots/L02_01_xmark.png)、[run_gemini/videos/06_wrong_place_L15.mp4](../evidence/Meowdoku測試/run_gemini/videos/06_wrong_place_L15.mp4) 1.3／1.9／2.5 s。三種檔可核對[聲控](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt)、[量表](audio_measure.md)。

| 時間 (ms) | 聲音 | 檔案或類型 | 相對音量 | 震動 | 備註（音高、輪替、可略過） | 來源 |
|---|---|---|---|---|---|---|
| 0 | 畫白叉／擦白叉 | mark_x_2／unmark_x_2 擇一 | −3／−6 dB | 輕，可僅首格 | 30／2 ms 到半峰；兩方向保留不同音色。 | 【實測】畫面；【APK】事件；【建議】配聲 |
| 錯放 0；+600 至 +1200 | 橘紅格與碎心 | mark_wrong_1 | 0 dB | 中，CELL_ERROR | 錯誤成立發一次，碎心、永久橘叉各自落定時安靜。 | 【實測】畫面；【APK】事件；【建議】配聲 |

**連續觸發時**　【建議】同一指勢同一格只派發一次，掃過相異格每 70 ms 最多一筆筆觸；錯放優先。

**沒有聲音時的替代**　【建議】白細叉表示自己的筆記，粗橘叉與碎心表示錯放，顏色之外保留線寬差。

**移植建議**　【建議】卡牌標記候選與非法出牌使用兩種觸筆音與符號。

### A5 角色微表情回饋（待機眨眼、錯誤垂耳）

**倫理等級**　🟢 一般。

**對時依據**　每種表情以自身開始為 0。定位片 1.0 s 揭格、1.6 s 眨眼；錯放片 1.3 s 錯格、1.9 s 垂耳、4.5 s 回復。【實測】[run_gemini/videos/05_prop_locate_L15.mp4](../evidence/Meowdoku測試/run_gemini/videos/05_prop_locate_L15.mp4)、[run_gemini/videos/06_wrong_place_L15.mp4](../evidence/Meowdoku測試/run_gemini/videos/06_wrong_place_L15.mp4)。

| 時間 (ms) | 聲音 | 檔案或類型 | 相對音量 | 震動 | 備註（音高、輪替、可略過） | 來源 |
|---|---|---|---|---|---|---|
| 待機 0；定位後 +600 | 眨眼、轉視線 | 靜音 | 靜音 | 無 | 裝飾層不排音。 | 【實測】畫面；【建議】配聲 |
| 錯放後 +600 至 +3200 | 整盤垂耳、回正 | 沿用 B1 錯放尾音 | 不另增益 | 無新增 | 不逐隻叫，也不因回正再震。 | 【實測】畫面；【建議】配聲 |

**連續觸發時**　【建議】獨立眨眼不占聲部；反覆犯錯只讓最新有效錯格派發 B1。

**沒有聲音時的替代**　【建議】眼形、耳位與常駐錯格同時傳達反應。

**移植建議**　【建議】角色頭像待機只動眼瞼，受傷反應借用命中聲。

### A6 音效 × 觸覺分級配對

**倫理等級**　🟢 一般。

**對時依據**　各列以首個可見狀態改變為 0。設定四開關見【實測】[run_gemini/shots/SETTINGS_02.png](../evidence/Meowdoku測試/run_gemini/shots/SETTINGS_02.png)；各事件與裝置分流見【APK】[聲控](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt)、[觸覺](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/common/vibrate_manager.gdc.txt)、[觸感組](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/vibrate_add_config.gdc.txt)、[連震組](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/vibrate_combo_config.gdc.txt)、[弱化錯放／失敗分組](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/wrong_cat_effect_config.gdc.txt)。

| 時間 (ms) | 聲音 | 檔案或類型 | 相對音量 | 震動 | 備註（音高、輪替、可略過） | 來源 |
|---|---|---|---|---|---|---|
| 筆記成立 0 | 寫入或取消 | mark_x_2／unmark_x_2 | −3／−6 dB | 輕，8–15 ms；CELL_MARK | 依玩家音效與震動開關分開派發，拖曳只震起筆。 | 【APK】事件；【建議】脈寬與增益 |
| 落子成立 0–80 | 放對或放錯 | mark_cat／mark_wrong_1 擇一 | 0 dB；柔和錯音另降 3–6 dB | 正確中脆 15–30 ms（LEVEL3）；錯誤單擊 25–45 ms | 原包 CELL_PLACE_CAT 與 CELL_ERROR 均為 LEVEL3，時長及兩者觸感差異是移植建議。原包登錄 MARK_WRONG_LOW；柔和版的實際衰減未確認。 | 【APK】事件與分組；【建議】脈寬與衰減 |
| 與落子同手 +80 至 +150 | 有效連擊詞 | A2 所選語音 | −3 dB | 無新增 | 落子瞬態後才進詞；同手結算優先，取消過期語音。 | 【APK】事件；【建議】安排 |
| 終局頁開始 0；選定動作的重拍 | 勝／敗 | 所選勝音／level_fail（可選 LEVEL_FAIL_LOW） | −3／−2 dB；柔和失敗另降 3–6 dB | 勝利在 C4 角色伸展時中震；失敗首幀 GAME_FAIL 且與扣命擇一 | 出結果與已選動畫重音各用自己的零點，不疊兩次觸感。 | 【APK】事件與分組；【建議】安排 |

**連續觸發時**　【建議】120 ms 內合併觸感取較高意義事件，只占一個馬達。長按連射只震首發、暴擊、擊殺或蓄力滿檔，整段以每秒 2–3 拍為上限。

**沒有聲音時的替代**　【建議】結果文字、形狀與局面必須能獨立區分正確、錯誤、終局。

**移植建議**　【建議】動作遊戲把輕觸留給選取、中觸給受擊、結束脈衝給回合結果。

#### B　錯誤、失敗與挫折管理

### B1 有限生命與可愛化扣命

**倫理等級**　🟢 一般。

**對時依據**　錯格第一次亮色為 0。1.3 s 錯格及魚碎、1.9 s 心碎、2.5 s 常駐橘叉。【實測】[run_gemini/videos/06_wrong_place_L15.mp4](../evidence/Meowdoku測試/run_gemini/videos/06_wrong_place_L15.mp4)。生命與錯誤分組見【APK】[弱化錯放／失敗分組](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/wrong_cat_effect_config.gdc.txt)、[聲控](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt)、[觸覺](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/common/vibrate_manager.gdc.txt)。

| 時間 (ms) | 聲音 | 檔案或類型 | 相對音量 | 震動 | 備註（音高、輪替、可略過） | 來源 |
|---|---|---|---|---|---|---|
| 0 | 錯誤、魚碎 | mark_wrong_1；柔和組 MARK_WRONG_LOW | 標準 0 dB；柔和【建議】−3 至 −6 dB | 中，25–45 ms，CELL_ERROR | 標準音半峰 7 ms，魚槽與錯格共用一拍。APK 可選弱錯音，未確認原作衰減及專屬檔案。 | 【實測】畫面；【APK】事件；【建議】配聲 |
| +600 至 +1200 | 空魚槽、錯格落定 | 原音自然衰減 | 不另增益 | 無 | 不配第二次扣命聲，維持扣一條的感受。 | 【實測】畫面；【建議】配聲 |

**連續觸發時**　【建議】按錯一次對應一次命數變動；同一錯誤 ID 不重複播，終局進場時讓位給 B3。

**沒有聲音時的替代**　【建議】保留橘叉與空槽，讀屏更新「剩兩條魚」。

**移植建議**　【建議】體力制解謎先回報失去哪一格資源，再演角色反應。

### B2 殘血警告與反轉鼓勵（Safe! / Good Eye!）

**倫理等級**　🟢 一般。

**對時依據**　扣至一命和下一次正確／自行修正分別設 0。3.3 s 剩一魚、4.4 s 警告罩出現。【實測】[run_gemini/videos/07_out_of_fishes_L16.mp4](../evidence/Meowdoku測試/run_gemini/videos/07_out_of_fishes_L16.mp4)。Safe!／Good Eye! 只在【APK】找到，[反轉字](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/game/view/near_death_text.gdc.txt)、[好眼力](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/game/view/good_eye_text.gdc.txt)、[基底頁](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/game/view/base_game_page.gdc.txt)；兩詞專用錄音未確認。Genius! 與吹號手勢另有各自的條件。[Genius! 人聲](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/game/view/genius_mark_feedback_view.gdc.txt)、[手勢分組](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/thumb_up_config.gdc.txt)。

| 時間 (ms) | 聲音 | 檔案或類型 | 相對音量 | 震動 | 備註（音高、輪替、可略過） | 來源 |
|---|---|---|---|---|---|---|
| 扣命 0；約 +1100 見氣泡 | 回合制剩最後一命 | 沿用 B1 錯音，氣泡靜音 | 沿用 B1 | 沿用扣命 | 讓玩家讀完並自行解除；停留時無循環音。 | 【實測】畫面；【APK】事件；【建議】配聲 |
| 即時玩法跨入一命 0 至 +400–600 | 血量門檻警示 | 自製低頻短音 1–2 拍 | −6 dB | 沿用扣命 | 取代同手一般扣命音，配邊緣 600–800 ms 單輪紅光；保留瞄準、移動與持續輸入。 | 【建議】品類分流 |
| 反轉成立 0 至 +850 | Safe!／Good Eye! | 選配兩個輕上行音組成一聲 | −7 dB | 無新增 | 依殘血放對／自修死區觸發，可取代同手連擊詞；沒有獨立實檔證據。 | 【APK】文字條件；【建議】配聲 |
| 獨立的 Genius! 判定或特殊手勢就位 0 | 題眼／高難貓稱讚、吹號 | genius_mark（Voice）／tile_handlike_genius（BLOW_TRUMPET 手勢） | −4／−8 dB | 沿用當手 | Genius! 人聲只隨真正稱讚事件；吹號等手勢依分組取用。兩者與 Safe!／Good Eye! 分別判定，同手優先保留一個主聲。 | 【APK】人聲、手勢事件及資源；【建議】取捨與增益 |

**連續觸發時**　【建議】每次進入殘血狀態只提示一次；恢復事件和正常落子共拍，與連擊相撞便略去和音。

**沒有聲音時的替代**　【建議】文字說明「剩一次」；成功後用勾與 Safe／Good Eye 對應行為。

**移植建議**　【建議】街機捕魚、即時動作與限時派對只在跨入殘血時警示；維持殘血不重播，回復後再次跌破門檻才重新受理。

### B3 失敗頁的損失框架與續命選項

**倫理等級**　🟡 謹慎。

**對時依據**　最後一錯、暗幕起為 0，原片 3.6 s；4.5 s 標題與廣告鈕、5.5 s 免費重試全顯，7.3–8.2 s 倍率再示範。【實測】[run_gemini/videos/07b_out_of_fishes_L16.mp4](../evidence/Meowdoku測試/run_gemini/videos/07b_out_of_fishes_L16.mp4)。弱化失敗與暫停原因見【APK】[弱化錯放／失敗分組](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/wrong_cat_effect_config.gdc.txt)、[失敗頁](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/result/view/game_fail_page.gdc.txt)、[暫停](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/sound/bgm_pause_reason.gdc.txt)。

| 時間 (ms) | 聲音 | 檔案或類型 | 相對音量 | 震動 | 備註（音高、輪替、可略過） | 來源 |
|---|---|---|---|---|---|---|
| 0 | 最後扣命與失敗頁 | level_fail；柔和組 LEVEL_FAIL_LOW | 標準 −2 dB；柔和版【建議】再退 3–6 dB | 中，GAME_FAIL | 勝敗層取得聲音焦點，扣命同幀只留一個清楚攻音；暫停 BGM。 | 【實測】畫面；【APK】事件；【建議】配聲 |
| +900、+1900 或後續循環 | 選項亮起、倍率下降 | 靜音 | 靜音 | 無 | 頁面讀字期間無倒數、落淚或降倍率反覆警示音。 | 【實測】畫面；【建議】配聲 |
| 玩家確認 0 | 續命／重試選擇 | btn_click_2 | −4 dB | 輕或無 | 兩個選項使用相同確認音；激勵廣告轉 F2。 | 【建議】 |

**連續觸發時**　【建議】一局失敗一次；同一失敗卡重繪不另奏。🟡 免費與廣告途徑同時可用，不以提高廣告鈕音量引導。

**沒有聲音時的替代**　【建議】顯示剩餘數、重試的倍率變化和兩個選項。

**移植建議**　【建議】限制步數的三消顯示尚缺的目標與重開後果，一次說清。

### B4 重試安撫與社會證明文案

**倫理等級**　🟡 謹慎，限重試安撫框架。若用本機假數字聲稱其他玩家的通過率，該部分屬 D6 🔴。

**對時依據**　重試換幕（原片 5.2 s）為 0，6.0 s 盤重建、6.8 s 短句。【實測】[run_gpt/videos/LastFish31.mp4](../evidence/Meowdoku測試/run_gpt/videos/LastFish31.mp4)。【APK】原作短句的數值有本機取樣，見[開場短句](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/game/view/start_toast_text_pool.gdc.txt)。

| 時間 (ms) | 聲音 | 檔案或類型 | 相對音量 | 震動 | 備註（音高、輪替、可略過） | 來源 |
|---|---|---|---|---|---|---|
| 0 | 確認同題重試 | btn_click_2 | −4 dB | 輕或無 | 放開提交，重試多次只認一筆。 | 【建議】 |
| +800、+1600 | 盤恢復；安撫字 | 靜音 | 靜音 | 無 | 同題重試略過 board_enter_1。安撫句以文字示意，保留讀屏空間。 | 【實測】畫面；【建議】配聲 |

**連續觸發時**　【建議】重試提交只播一次確認音；同題盤面重建或安撫句重繪都維持安靜。

**沒有聲音時的替代**　【建議】顯示「三條魚已補滿，原題可以再試」，加亮回到哪一格。

**移植建議**　【建議】**透明替代做法**　用真實個人進度安撫；若寫群體通過率，同時提供可查的期間、樣本與口徑，否則用一般鼓勵。

### B5 閒置提示脈衝與教學式提示道具

**倫理等級**　🟢 一般。

**對時依據**　最後有效輸入、點燈泡、Apply 各自從 0 起算。閒置約 10 秒見[合併報告](../evidence/Meowdoku測試/最終報告.md)及【實測】[run_gemini/shots/L04_00_start.png](../evidence/Meowdoku測試/run_gemini/shots/L04_00_start.png)；[run_gemini/videos/04_prop_hint_L15.mp4](../evidence/Meowdoku測試/run_gemini/videos/04_prop_hint_L15.mp4) 2.2 s 出原因卡，5.5 s 套用。Locate 首次白光 1.0 s、貓頭過衝 1.2 s、1.6–1.8 s 眨眼就位。【實測】[run_gemini/videos/05_prop_locate_L15.mp4](../evidence/Meowdoku測試/run_gemini/videos/05_prop_locate_L15.mp4)。閒置選目標見[閒置提示](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/prop_highlight_config.gdc.txt)、[基底頁](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/game/view/base_game_page.gdc.txt)。

| 時間 (ms) | 聲音 | 檔案或類型 | 相對音量 | 震動 | 備註（音高、輪替、可略過） | 來源 |
|---|---|---|---|---|---|---|
| 閒置 +10000（依分組） | 引導光圈 | 靜音 | 靜音 | 無 | 被動提醒不搶聲道，操作即取消。 | 【實測】畫面；【APK】事件；【建議】配聲 |
| 點燈泡，原因卡開啟 0 | 提示預覽 | dlg_open_1，作輕提示 | −6 dB | 無 | 預覽尚未寫入，關閉預覽不播解題聲。 | 【實測】畫面；【建議】選檔 |
| 按 Apply，排除步 0 | 排除標記寫入 | use_hint | −2 dB | 只一次輕觸，HINT_CLEAR | 多格一起套用，僅提示此次寫入成立。 | 【實測】畫面；【APK】事件；【建議】配聲 |
| 按 Apply，直接落貓 0 | 落貓確認 | mark_cat | 0 dB | A1 中脆 15–30 ms | 同幀保留落子主音；省去 use_hint 和按鍵音。 | 【實測】畫面；【APK】事件；【建議】配聲 |
| 按 Locate 後首個白光幀 0；約 +200 貓頭彈出，約 +600–800 落定 | 定位直接揭示 | 自製短提亮音 → mark_cat | −8 → 0 dB | TOOL_USE 或 CELL_PLACE_CAT 中脆擇一 | 無原因卡、無 Apply。提亮與落貓撞幀時只留 mark_cat；眨眼與目標槽重排不另發聲。 | 【實測】定位畫面；【APK】道具／落子事件；【建議】音觸安排 |

**連續觸發時**　【建議】計時器隨有效操作重置；同一提示只接受一次套用。查看另一格只換預覽。

**沒有聲音時的替代**　【建議】光圈、原因卡與可預覽標記指明下一步，Apply 後把標記固化。

**移植建議**　【建議】教學關給可點的解釋與預覽，玩家接受才播解法成立音。

#### C　進度、節奏與儀式感

### C1 波浪式難度曲線與緩衝關

**倫理等級**　🟢 一般。

**對時依據**　新盤第一批格出現為 0。普通第 32 關 2.0–2.6 s 成形；百關後第 101 關 2.50–3.41 s 展開 8×8。【實測】[run_gpt/videos/Streak32.mp4](../evidence/Meowdoku測試/run_gpt/videos/Streak32.mp4)、[run_gpt/videos/Board101.mp4](../evidence/Meowdoku測試/run_gpt/videos/Board101.mp4)。關型分流見[關音](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/game_start_se_config.gdc.txt)。

| 時間 (ms) | 聲音 | 檔案或類型 | 相對音量 | 震動 | 備註（音高、輪替、可略過） | 來源 |
|---|---|---|---|---|---|---|
| 0 | 普通或緩衝關展盤 | board_enter_1 | −4 dB | 常規展盤無震 | 一次對展盤首波；APK 另有受分組控制的 BOARD_INTRO，移植預設保留震感給主動操作與特殊事件。 | 【實測】畫面；【APK】事件；【建議】配聲 |
| +600 至 +910 | 盤面成形 | 原音尾段 | 原增益 | 無 | 背景選題與短句本身靜音。 | 【實測】畫面；【建議】配聲 |

**連續觸發時**　【建議】每關至多一次入場主音；難度配置或盤寬更新不重播。

**沒有聲音時的替代**　【建議】盤面大小、已揭線索與關號能交代新局狀態。

**移植建議**　【建議】三消在高壓關後用普通進場，從較寬鬆的盤面交代節奏。

### C2 整十關特殊關、Hard 預告與儀式化開場

**倫理等級**　🟢 一般。

**對時依據**　Hard 預告在點擊前；展盤對應片頭 1.8 s，定為 0。2.7 s 描金、3.6–4.5 s 爪印、5.5–8.2 s 橫幅進退。【實測】[run_gemini/videos/12_hard_intro_L30.mp4](../evidence/Meowdoku測試/run_gemini/videos/12_hard_intro_L30.mp4)、[run_gemini/shots/L29_winpage.png](../evidence/Meowdoku測試/run_gemini/shots/L29_winpage.png)。【APK】Lv.21 起依組選統一特殊音或依關型分流，開局呼叫與圖案掃光採不同事件。[關音](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/game_start_se_config.gdc.txt)、[進場掛點](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/game/view/game_page.gdc.txt)、[圖形掃光](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/game/view/board_pattern_sweep_overlay.gdc.txt)。

| 時間 (ms) | 聲音 | 檔案或類型 | 相對音量 | 震動 | 備註（音高、輪替、可略過） | 來源 |
|---|---|---|---|---|---|---|
| 點擊前；確認 0 | 預告耳標／提交 | 靜音／btn_click_2 | 靜音／−4 dB | 確認可輕觸 | 標籤維持可讀，不自行鳴叫。 | 【實測】畫面；【建議】配聲 |
| 展盤事件 0 | 選一次開局主音 | board_enter_1／board_enter_special／board_enter_hard／board_enter_super_hard | −3 dB | 無 | 依門檻及分組擇一。第 20 關雖有「20」圖案，專屬關音從第 21 關才分流。 | 【實測】畫面；【APK】事件；【建議】配聲 |
| 圖案成形事件 0（第 30 關展盤後約 +900 已見金邊） | 輪廓掃光／最後一筆 | 選配自製短掃光尾音 | −9 dB | 末筆落定可輕一次 | 掃光一輪約 833 ms。以描邊完成回呼扣短音和觸感；保留前一進場音，取消重複強拍。與 C5 重合只取一次。 | 【實測】畫面取樣；【APK】掃光長度；【建議】聲觸落點 |
| 展盤後約 +1800 至 +2700；+3700 至 +6400 | 爪印、難度橫幅 | C5 條件式單拍；難度文字靜音 | 依 C5／靜音 | 無新增 | 同關重試可省去演出，統計文字不用提示音。 | 【實測】畫面；【建議】配聲 |

**連續觸發時**　【建議】用關卡 ID 與關型鎖一個開局檔；略過爪印後不追補其聲音。

**沒有聲音時的替代**　【建議】保留 Hard／Super Hard 字、火焰、關號與難度說明。

**移植建議**　【建議】卡牌首領關用獨立登場提示，普通精英僅加外框。

### C3 里程碑徽章（共用造型換底色＋距下一階）

**倫理等級**　🟢 一般。

**對時依據**　徽章頁啟動為排程 0。影片 0.71 s 仍在排行，1.48 s 首見底章、2.21 s 見數字與皇冠、2.94 s 半亮、3.72 s Continue 全亮；頁面啟動的精確錄影片格未確認。【實測】[run_gpt/videos/Milestone100.mp4](../evidence/Meowdoku測試/run_gpt/videos/Milestone100.mp4)。【APK】出場方法與 LANDMARK_BADGE_APPEAR 同見[徽章](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/result/view/landmark_badge_page.gdc.txt)。另一條[寶箱介紹](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/award/view/landmark_chest_intro_cell.gdc.txt)僅有介紹與退場，不證明在此頁發獎。

| 時間 (ms) | 聲音 | 檔案或類型 | 相對音量 | 震動 | 備註（音高、輪替、可略過） | 來源 |
|---|---|---|---|---|---|---|
| 徽章頁 on_show 0 | 空徽章與冠冕底座 | landmark_badge_appear | −3 dB | 無 | 原作於出場掛點播放，檔長 3.38 s、半峰 149 ms；新作可將和弦重音標在數字就位，避免再播一首。 | 【APK】出場；【APK 量測】時長；【建議】增益 |
| 數字就位 0（影片首見底章後約 +730） | 數字、皇冠和彩屑 | 授章主音內的單一和弦重音 | 沿用原增益 | 短中震一次 | 以數字就位的動畫事件觸發觸感；若移植用自製短和弦可直接對準這一幀，與出場主音擇一。 | 【實測】畫面取樣；【建議】聲觸安排 |
| 徽章頁啟動後 +1867 至約 +2200 | Continue 開始淡入至全亮 | 靜音 | 靜音 | 無 | 從頁啟動等待 1.8667 s，再淡入 0.3333 s；不從首次拍到徽章的影片格倒推。 | 【APK】延時；【建議】靜音 |
| 按 Continue 0 | 交給一般勝利頁 | btn_click_2 | −4 dB | 輕或無 | 收掉徽章餘音，交棒給 C4。 | 【建議】 |
| 選配寶箱介紹／獎勵確認，各自 0 | 看見箱子；真正開蓋或領取 | 介紹安靜；開蓋可借 rank_box_open 或自製短音 | 靜音／−5 dB | 真正開蓋可輕一次 | 介紹元件 1.65 s 等待＋0.25 s 淡出；只在有實際寶箱結果時發開蓋音，原作專用聲未確認。 | 【APK】介紹元件；【建議】選檔與配聲 |

**連續觸發時**　【建議】一個里程碑 ID 只頒一次；查看下一階預告不播頒章聲。

**沒有聲音時的替代**　【建議】章面數字、下一階與尚差關數固定可讀。

**移植建議**　【建議】通行證或累積場次頒章時以同一和音家族搭配不同章面。

### C4 勝利頁隨機組合（標題池 × 動作池 × 情境短句）

**倫理等級**　🟢 一般。

**對時依據**　以慶祝角色首見 1.2 s 為 0；1.5 s 標題／星光、1.9 s 短句、2.2 s 主鈕全亮。第 14 關另片 1.5 s 蹲身，2.2 s 已伸直比讚。【實測】[run_gpt/videos/Victory31.mp4](../evidence/Meowdoku測試/run_gpt/videos/Victory31.mp4)。動作及聲音按權重、循環、困難或剩命分組選擇，見[慶祝組](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/pass_anim_cat_config.gdc.txt)、[勝利頁](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/result/view/game_win_page.gdc.txt)。【實測】[第 14 關伸展](../evidence/Meowdoku測試/run_gemini/videos/03_win_celebration_L14.mp4)、[第 29 關速通卡](../evidence/Meowdoku測試/run_gemini/shots/L29_winpage.png)；【APK】[速通獎金卡計時](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/result/view/other/score_bonus_panel.gdc.txt)。

| 時間 (ms) | 聲音 | 檔案或類型 | 相對音量 | 震動 | 備註（音高、輪替、可略過） | 來源 |
|---|---|---|---|---|---|---|
| 角色入場 0 | 依結果選一段勝利樂句 | level_win／pass_anim_cat_win_1、2、3／選出的動作檔 | −3 dB | 先不震 | G1 依剩 1、2、3 命分別取 win_1、2、3。總長 2.89／3.87／5.21 s，RMS −24.8／−24.2／−23.0 dBFS，重心 1903／1937／2536 Hz。其他分組可按動作選鼓、哨或歡呼。 | 【APK】剩命與動作分流；【APK 量測】三檔指標；【建議】增益 |
| 伸展重拍 0（此片參考 +300 至 +700） | 角色姿勢、標題、彩屑 | 主樂句內指定重音 | 沿用原增益 | 中震一次；GAME_WIN 或分組指定 PASS_ANIM_CAT_HARD | 觸感扣在伸展幀。level_win 半峰 666 ms、win_1–3 為 104–108 ms、alt_whistle 為 966 ms；排程以製作標註的可聽重音為準，避免把半峰當峰值。 | 【實測】姿勢；【APK 量測】半峰；【建議】聲觸安排 |
| 速通卡自身演出 +630；+1900 至 +2600（選配） | 加分卡淡入，分數滾到確定值 | 自製極輕單點，只在滾定時奏 | −10 dB 或靜音 | 無 | 第 29 關截圖為「⚡BONUS／TOP 50%」及「SCORE／11,080」。程式卡片 +630 ms 起淡入，+1900 ms 起滾 700 ms；與勝利主音重疊就省略單點。 | 【實測】卡面；【APK】卡片計時；【建議】配聲 |
| 結算呈現收束 0（選配）；本片 +1000 主鈕全亮 | 結果就位／等待玩家 | pass_page_settle 或沿用主音尾段 | −7 dB 或不另發聲 | 無 | APK 有登錄此 2.00 s 檔，未確認此變體的自動呼叫位置。移植可在結果固定時採用，主音已收束則略過；待機及主鈕自動亮起不另奏。 | 【APK】資源；【APK 量測】總長；【建議】選檔與時點 |

**連續觸發時**　【建議】每次通關只建一份結果，抽定姿勢與音檔直到離頁。跳過以 80 ms 淡退本次長音。

**沒有聲音時的替代**　【建議】大標、實際步數或短句、角色姿勢與下一關鈕依序呈現。

**移植建議**　【建議】派對回合可隨機慶祝姿勢，文案只採本局真實紀錄。

### C5 連勝爪印開場

**倫理等級**　🟢 一般。

**對時依據**　以原片 2.1 s 新盤開始展開為對照 0；2.9 s 爪印已可見、3.5 s 仍在、4.2 s 暗幕退、4.8 s 短句。另以彈章呼叫為自己的 0，入場與可讀段分別計時。【實測】[run_gpt/videos/WinPaw33.mp4](../evidence/Meowdoku測試/run_gpt/videos/WinPaw33.mp4)。【APK】爪印頁見[爪印](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/game/view/streak_open_popup.gdc.txt)，專用爪印音未確認。

| 時間 (ms) | 聲音 | 檔案或類型 | 相對音量 | 震動 | 備註（音高、輪替、可略過） | 來源 |
|---|---|---|---|---|---|---|
| 新盤展開 0 至約 +800 | 展盤至橘爪出現 | 沿用 C1／C2 | 沿用入場增益 | 無新增 | 2.1–2.9 s 之間進入爪印。不可用 2.9 s 首張可見幀當整段入場起點。 | 【實測】畫面；【建議】配聲 |
| 爪印落定 0（原片 2.9 s 已可讀） | 中央爪印蓋下 | 自製軟拍／預製不同音高的章音擇一 | −7 dB | 輕一次 | 固定一個聲音。若與 C2 最後一筆同拍，兩者共用一次音觸。 | 【實測】畫面；【建議】配聲 |
| 彈章啟動後預設 1700；相對新盤 +2100 已亮、+2700 短句 | 收章、交還操作 | 靜音 | 靜音 | 無 | 1700 ms 是 DEFAULT_DURATION_SEC；使用預設且載入 Appear 時按動畫長度安排隱藏。實測取樣與彈章本身的計時分開。 | 【實測】畫面取樣；【APK】預設；【建議】靜音 |

**連續觸發時**　【建議】一次顯示只派一拍；同局重新聚焦或背景恢復不再蓋章。

**沒有聲音時的替代**　【建議】橘爪中央大數字＋連勝標題，關閉動態可直接呈現字卡。

**移植建議**　【建議】街機長連勝可選較高音階的預製章音，每次仍只蓋一拍；原作聲控未見動態 pitch_scale。短局把章、難度合到同一 HUD，重試略過。

### C6 新功能逐關解鎖＋免費試用一次

**倫理等級**　🟢 一般。

**對時依據**　新教學及免費按下分別起算。21 關 1.8 s 第三槽開放，5.5 s 見 Free。另一片 1.4 s 發動、2.1 s 第二格、4.8 s 留下三個白叉且庫存仍為 2。【實測】[run_gemini/videos/10_mouse_unlock_L21.mp4](../evidence/Meowdoku測試/run_gemini/videos/10_mouse_unlock_L21.mp4)、[run_gemini/videos/11_prop_mouse_L21.mp4](../evidence/Meowdoku測試/run_gemini/videos/11_prop_mouse_L21.mp4)。第 31 關有免費 Undo 示範，見 [run_gpt/videos/UndoAndError31.mp4](../evidence/Meowdoku測試/run_gpt/videos/UndoAndError31.mp4) 3.4–5.9 s。分組與遮罩見[第四道具](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/heal_undo_prop_config.gdc.txt)、[鼠教學](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/game/view/mouse_tutorial_overlay.gdc.txt)。

| 時間 (ms) | 聲音 | 檔案或類型 | 相對音量 | 震動 | 備註（音高、輪替、可略過） | 來源 |
|---|---|---|---|---|---|---|
| 遮罩 0–200；+500 可點 | 工具高亮／Free 說明 | 選配 dlg_open_1 | −6 dB | 無 | 淡入和准許輸入分開；尚未接受操作前維持安靜。 | 【實測】畫面；【APK】事件；【建議】配聲 |
| Free 操作成立 0；遮罩於 +150 退清 | 確認試用 | btn_click_2（可省） | −6 dB | 無 | 點音與首鼠現身相距很近時，保留首鼠短音。只有實際已發動才進下列事件。 | 【APK】遮罩；【建議】選檔 |
| 首隻鼠探頭 0（片 1.4 s 已見） | 探頭嗅探 | 自製短工具音，可借 use_hint | −4 dB | 無 | 以第一個鼠頭出場幀觸發一次。下一格接棒（片 2.1／3.5 s）安靜。 | 【實測】出場順序；【建議】配聲 |
| 末叉落定 0（片 4.2–4.8 s；相對首鼠約 +2800 至 +3400） | 三格均排除 | 沿用工具音尾段或靜音 | 無新增 | 一次輕觸 | 確認最後一個白叉落盤才震，顯示原有 2 份庫存。此為教學樣本的三格結果。 | 【實測】畫面；【建議】觸覺 |

**連續觸發時**　【建議】一次使用鎖一個道具交易；按著 Free 不再消耗，收尾才放行下一次。

**沒有聲音時的替代**　【建議】鎖變圖示、Free、高亮目的格與不變的存量一起交代試用。

**移植建議**　【建議】卡牌新技能用實際一次體驗，顯示免費額度與持有張數。

### C7 支線插入關（金魚一命挑戰＋可略過）

**倫理等級**　🟡 謹慎。

**對時依據**　邀請、金魚進場及金魚開裂分開起算。【實測】[run_gpt/videos/GoldenSkip59.mp4](../evidence/Meowdoku測試/run_gpt/videos/GoldenSkip59.mp4) 0–0.52 s 有兩途徑，2.77 s 主線；[run_gpt/videos/GoldenFish55.mp4](../evidence/Meowdoku測試/run_gpt/videos/GoldenFish55.mp4) 0–2.29 s 一命說明；[run_gpt/videos/GoldenExit55.mp4](../evidence/Meowdoku測試/run_gpt/videos/GoldenExit55.mp4) 3.40 s 金魚、4.16 s 分裂、5.16 s 計 5、7.66 s 入排行。【APK】見[關音](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/game_start_se_config.gdc.txt)、[遊戲頁](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/game/view/game_page.gdc.txt)。

| 時間 (ms) | 聲音 | 檔案或類型 | 相對音量 | 震動 | 備註（音高、輪替、可略過） | 來源 |
|---|---|---|---|---|---|---|
| 邀請 0／玩家點選 0 | 等待、選主線或挑戰 | 靜音／btn_click_2 | 靜音／−4 dB | 兩選項同級 | 略過直接去主線，不能先播金魚曲。 | 【實測】畫面；【建議】配聲 |
| 接受後展盤 0 | 一命支線開始 | board_enter_golden_fish 或該組普通進場 | −3 dB | 輕 | 「只有一條金魚」卡與橫幅共用一次進場聲。 | 【實測】畫面；【APK】事件；【建議】配聲 |
| 大魚顯示 0；+760 分裂；+1760 顯 5 | 一魚換五魚 | 自製清亮收集音或收魚變體擇一 | −6 dB | 五魚匯齊中震一次 | 分裂當幀保留視覺，入槽端只收一聲，入排行後才套用 D2 倍率。 | 【實測】畫面；【APK】事件；【建議】配聲 |

**連續觸發時**　【建議】支線提示只認一次選擇；五尾合群、後續賽果按交易去重。🟡「略過回主線」與「挑戰」有相同可聽性。

**沒有聲音時的替代**　【建議】文字說明一命及兌換，再顯示 1→5 和獨立的排行乘數。

**移植建議**　【建議】活動支線可提供不同入場音，退出仍直接回玩家選定的主線。

#### D　排行與社交

### D1 單機模擬排行榜（50 人、24 小時、緊跟演算法）

**倫理等級**　🔴 高風險。

**對時依據**　開榜與按 Got it 分別設 0。L11 首見 24 小時賽季，後續進 Profile。【實測】[run_gemini/shots/L11_00_after_tap.png](../evidence/Meowdoku測試/run_gemini/shots/L11_00_after_tap.png)、[run_gemini/shots/L11_01_after_gotit.png](../evidence/Meowdoku測試/run_gemini/shots/L11_01_after_gotit.png)。【APK】49 名對手＋玩家共 50 名，對手由本機調整配速。[賽季](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/model/rank_activity_config.gdc.txt)、[追趕](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/rival/core/rival_stalking.gdc.txt)

| 時間 (ms) | 聲音 | 檔案或類型 | 相對音量 | 震動 | 備註（音高、輪替、可略過） | 來源 |
|---|---|---|---|---|---|---|
| 開榜 0–200 | New Session 卡 | dlg_open_1 | −5 dB | 入口輕或無 | 只說明加入單機賽季，不加玩家連線通知音。 | 【建議】 |
| 確認 0–180 | 前往 Profile | btn_click_2 | −4 dB | 無 | 後續名次運算或對手更新不發聲。 | 【建議】 |

**連續觸發時**　【建議】一天內回看賽季只給一般按鍵，對手演算的每筆數字安靜更新。

**沒有聲音時的替代**　【建議】顯示倒數、規則、個人名次及對手類別。

**移植建議**　【建議】**透明替代做法**　單機榜在標題和對手列標示「模擬聯賽／電腦」，說明動態配速；只有有憑據的真人榜才使用真人連線語彙。

### D2 排行入帳＝剩餘生命 × 連勝倍率

**倫理等級**　🟢 一般。

**對時依據**　影片以末貓 3.2 s 為 0。相對 +1100 已見剩餘生命魚朝側槽飛，+2100 見短評、+4300 見 ×4，+5400 見 +12 魚群、+7500 見 18→30。這些是畫面取樣；程式排程另以收魚流程啟動、排行動畫時鐘及數字動畫起點計算。【實測】[run_gemini/videos/02_rank_top1_L14.mp4](../evidence/Meowdoku測試/run_gemini/videos/02_rank_top1_L14.mp4) 3.2–10.7 s。【APK】[盤面收魚](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/game/view/game_page.gdc.txt)、[收集槽](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/view/rank_collector_cell.gdc.txt)、[倍率魚群](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/view/other/rank_streak_fish_show.gdc.txt)、[名次頁](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/view/rank_activity_change_page_v2.gdc.txt)。

| 時間 (ms) | 聲音 | 檔案或類型 | 相對音量 | 震動 | 備註（音高、輪替、可略過） | 來源 |
|---|---|---|---|---|---|---|
| 0；收魚流程 +1100＋83×k | 末貓落定；盤面第 k 尾起飛（k 從 0 計） | mark_cat；rank_fish_collect_1／2／3 | 0／−5 dB | 第一尾抵側槽時 RANK_COLLECTOR_FLY 一次 | 單尾飛 400 ms；第一、二、三尾用 1、2、3，後續維持 3。半峰 370／344／357 ms，聲音隨起飛起播。 | 【實測】畫面；【APK】飛行與事件；【APK 量測】半峰；【建議】增益 |
| +2100 短評；+4300 可見倍率 | 短評安靜；倍率實際升檔時出聲 | 靜音／rank_rise_up | 靜音／−5 dB | 無新增 | 使用排行頁自己的時鐘，升檔 +634 ms 播 RANK_RISE_UP；同檔 +300 ms 閃亮，沒有這一聲。 | 【實測】倍率畫面；【APK】原行 276–277、527–538；【建議】增益 |
| +5400 見魚群；每尾起飛時 | 倍率區 → 自己榜列，第二段再次收魚 | rank_fish_collect_1／2／3 | −6 dB | 飛行期間無追加 | 至多 6 枚，升檔相隔 67 ms、同檔 66.7 ms，單尾飛 567 ms。起飛順序 1、2、3、3…；畫面 +12 表示完整入帳量。 | 【實測】畫面；【APK】魚群原行 57–83、145–165、名次頁 586–594；【建議】增益 |
| 計數動畫開始 0；原片 +7500 可見新值 | 自己的魚數從 18 到 30 | rank_score_count | −5 dB | RANK_SETTLE_COLLECT；移植只留一批一次 | 原包 Count2 分支在動畫開始叫音；滾數可另等首魚抵達，聲檔半峰 1075 ms。影片無法定出計數音相對首尾起飛的實際幀。 | 【APK】名次頁原行 2263–2287；【APK 量測】半峰；【實測】末值；【建議】混音 |

**連續觸發時**　【建議】同一賽果作兩個收魚批次，保留兩段的第一個起飛音；高密度用首、末代表音合批，總計只奏一次，簿記仍按 3×4＝12。倍率升階與 D3 名次移動各只由自己的動畫派發。

**沒有聲音時的替代**　【建議】逐階寫出 3×4＝12；末值保留 30，與局內分數分欄。

**移植建議**　【建議】捕魚局以剩餘彈藥或存活隊員結算，顯示乘數與最後入帳的位置。

### D3 名次變化頁與依名次文案

**倫理等級**　🟢 一般。

**對時依據**　舊榜與 ×4 就位（7.5 s）為 0，+3200 ms 魚數變更，+4300 ms 登頂。【實測】[run_gemini/videos/02_rank_top1_L14.mp4](../evidence/Meowdoku測試/run_gemini/videos/02_rank_top1_L14.mp4) 7.5–11.8 s。升／降音及 RANK_CHANGE_DROP 見[名次頁](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/view/rank_activity_change_page_v2.gdc.txt)、[觸覺](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/common/vibrate_manager.gdc.txt)。

| 時間 (ms) | 聲音 | 檔案或類型 | 相對音量 | 震動 | 備註（音高、輪替、可略過） | 來源 |
|---|---|---|---|---|---|---|
| 0 | 舊榜位可讀 | 等待 D2 的倍率或收魚事件 | 由 D2 當下事件決定 | 無新增 | 等真實排序差額；持平保持安靜。 | 【實測】畫面；【建議】配聲 |
| +3200 至 +4300 | 升位／滑落／持平 | rank_rise_up／rank_rise_down／靜音 | −2／−5 dB／靜音 | 自己的列落定輕一次 | 依新舊名次擇一，第一名才配登頂畫面，評語不再朗讀。 | 【實測】畫面；【APK】事件；【建議】配聲 |

**連續觸發時**　【建議】跨多列只播一段移動音，快速略過貼到最新位次；重回榜頁不重演已結算結果。

**沒有聲音時的替代**　【建議】自己列有外框、上／下箭頭與原／新名次；持平顯示保留名次。

**移植建議**　【建議】競速成績只對自己的名次變化出聲，列出變化量。

### D4 段位聯賽與 3D 雕像

**倫理等級**　🟡 謹慎。【APK】久未上線可能每日扣 1–20 星，原作有離線到期捨棄獎勵分支。參賽前揭露扣星規則，回歸用文字列出異動；移植時保存待領收據，同一獎只補一次，掉星與失聯均安靜處理。【建議】[段位規則](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/core/rank_tier_rules.gdc.txt)、[排行結算](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/rank_activity_manager.gdc.txt)。

**對時依據**　輪播吸附、獲星、箱子進場及按下領取各自設 0。前三名預覽紅／藍／綠箱及 +20／+15／+10 星。【實測】[run_gpt/shots/post30_prize.png](../evidence/Meowdoku測試/run_gpt/shots/post30_prize.png)、[run_gpt/videos/HomeLeague.mp4](../evidence/Meowdoku測試/run_gpt/videos/HomeLeague.mp4) 1.5–3.5 s；第 200 關結束仍在鐵牌，兩組未錄到賽末開箱或升段。[run_gpt/videos/FinalLeague200.mp4](../evidence/Meowdoku測試/run_gpt/videos/FinalLeague200.mp4) 2.41 s。【APK】[輪播](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/view/other/rank_tier_carousel.gdc.txt)、[段位結算](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/view/rank_tier_settlement_page.gdc.txt)、[排行禮盒](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/view/rank_gift_cell.gdc.txt)。

| 時間 (ms) | 聲音 | 檔案或類型 | 相對音量 | 震動 | 備註（音高、輪替、可略過） | 來源 |
|---|---|---|---|---|---|---|
| 拖曳中；最終吸附 0 | 雕像停在新段位的格點 | 自製單一輕刻度 | −6 dB | 無 | 每次有效吸附只播一聲；按箭頭換檔由吸附聲取代額外點音，原位放手安靜。 | 【實測】輪播畫面；【建議】配聲 |
| 獲星段開始 0；跨段後 0–720 | 真實獲星、授予新段 | rank_tier_progress_up_short／rank_tier_progress_up；rank_tier_next | −5／−5；−2 dB | 真正升段中震一次 | 每筆 gain_cue 的獲星量 ≤10 用短版，>10 用長版。跨門檻移動才用段位音，預覽保持刻度音。 | 【APK】段位原行 14、343–360；【建議】升段畫面時間及混音 |
| 有箱，進場 +2500；+2880 | 賽季領獎箱出現 | rank_box_appear | −5 dB | +2880 ms，RANK_GIFT_BOX_APPEAR | 箱子登場動畫開始後 2500 ms 啟動音檔，2880 ms 單獨呼叫震動。無箱、提前離頁不補播。 | 【APK】禮盒原行 23、28、133–144；【建議】增益／中止 |
| 按 Collect 0；+883.4；+950 | 開箱、通知領取流程、開蓋觸感 | rank_box_open；通知本身靜音 | −4 dB | +950 ms，RANK_GIFT_OPEN | 有箱且有 Open1 時按下即播音／動畫，+883.4 ms 送 collect_pressed，由上層驗證入帳；+950 ms 才是開蓋震動。無箱支線直接通知。自願廣告雙倍走 F2。 | 【APK】禮盒原行 19、187–213；【實測】只有獎品預覽；【建議】增益 |

**連續觸發時**　【建議】一次結算、領取及廣告加倍使用各自交易識別；按鈕忙碌時不重播開箱音，回到已領頁僅顯收據。連升多段把光點留給各段，最終授段只震一次。

**沒有聲音時的替代**　【建議】顯示自己段位、預覽段位、鎖／星數與最後獲得的稱號。

**移植建議**　【建議】卡牌段位和角色圖鑑預覽分開授音，避免把看見誤認為已取得。

### D5 擬真社交：在線狀態、按讚彈幕

**倫理等級**　🔴 高風險。

**對時依據**　榜單顯示／虛擬按讚到達為 0。7.5–15.0 s 可見雙軌爪框；勝利片 2.9–5.1 s 也有關卡按讚字。【實測】[run_gemini/videos/02_rank_top1_L14.mp4](../evidence/Meowdoku測試/run_gemini/videos/02_rank_top1_L14.mp4)、[run_gemini/videos/03_win_celebration_L14.mp4](../evidence/Meowdoku測試/run_gemini/videos/03_win_celebration_L14.mp4)。本機在線與按讚產生見[模擬在線](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/rival/core/rival_online.gdc.txt)、[按讚](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/core/rank_like_logic.gdc.txt)。

| 時間 (ms) | 聲音 | 檔案或類型 | 相對音量 | 震動 | 備註（音高、輪替、可略過） | 來源 |
|---|---|---|---|---|---|---|
| 0，整段 | 單機在線、榜單彈幕與愛心增加 | 靜音 | 靜音 | 無 | 模擬角色不發真人訊息到達聲。 | 【建議】 |

**連續觸發時**　【建議】畫面隊列合併重複應援；不排提示音、不打斷局內回合。

**沒有聲音時的替代**　【建議】以 NPC 頭像、角色名稱與「應援」標籤表達，玩家可關掉彈幕。

**移植建議**　【建議】**透明替代做法**　單機改為「貓咪教練幫你加油」；連線遊戲只在收到可驗證的真人事件時提供可關閉提示音。

### D6 本機產生的社會證明數字（百分比、參與人數）

**倫理等級**　🔴 高風險。

**對時依據**　本機生成百分比或參與數字為 0。第 30 關 5.5–8.2 s 出現難度與百分比橫幅。【實測】[run_gemini/videos/12_hard_intro_L30.mp4](../evidence/Meowdoku測試/run_gemini/videos/12_hard_intro_L30.mp4)。抽值短句與每日人數見[開場短句](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/game/view/start_toast_text_pool.gdc.txt)、[每日人數](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/daily/model/dc_players_count.gdc.txt)。

| 時間 (ms) | 聲音 | 檔案或類型 | 相對音量 | 震動 | 備註（音高、輪替、可略過） | 來源 |
|---|---|---|---|---|---|---|
| 0，數字產生／更新 | 本機百分比、參與人數 | 靜音 | 靜音 | 無 | 不為背景抽樣配連線提示、群眾喝采或即時跳表聲。 | 【建議】 |

**連續觸發時**　【建議】重入刷新僅重繪資料，不派音。

**沒有聲音時的替代**　【建議】顯示來源可理解的本人成績；群體資料須能解釋母體與日期。

**移植建議**　【建議】**透明替代做法**　顯示「本關 9 步找到 9 隻」或真實樣本數與統計期間；樣本不足時顯示個人紀錄。

#### E　留存

### E1 首勝每日連勝打卡＋分段禮盒＋補簽

**倫理等級**　🟡 謹慎。

**對時依據**　點毛線球、禮盒領取、補簽確認分別設 0。打卡與禮盒位置見【實測】[run_gpt/shots/L01_streak_end.png](../evidence/Meowdoku測試/run_gpt/shots/L01_streak_end.png)、[run_gemini/videos/16_popups_settings_profile.mp4](../evidence/Meowdoku測試/run_gemini/videos/16_popups_settings_profile.mp4) 7.0 s。未跨日實測補簽。【APK】有依動作節點觸發的 STREAK_SWING／CHECK_IN／DAY_LAND／GIFT。[打卡演出](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/daily_streak/view/daily_streak_success_page.gdc.txt)、[打卡禮](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/daily_streak/view/streak_gift_cell.gdc.txt)、[補簽](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/daily_streak/view/streak_revive_flow.gdc.txt)、[觸覺](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/common/vibrate_manager.gdc.txt) 【APK】[點球與離頁](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/daily_streak/view/streak_page.gdc.txt) 有 STREAK_FIRST_CLICK、STREAK_CONTINUE、STREAK_GO_PLAY；STREAK_LIGHT_UP 在觸覺管理器登錄，實際打卡分組是否呼叫未確認。

| 時間 (ms) | 聲音 | 檔案或類型 | 相對音量 | 震動 | 備註（音高、輪替、可略過） | 來源 |
|---|---|---|---|---|---|---|
| 點球 0–220 | 玩家首次點毛線球 | 自製短撥弦 | −6 dB | STREAK_FIRST_CLICK，輕一次 | 每次打卡只奏起手一聲；後續擺動可見 STREAK_SWING 分支，移植與首次觸感合併。 | 【APK】事件；【建議】時間、配聲 |
| +220 至 +620 | 線球落格、當日亮起 | 撥弦自然收尾 | 原增益 | STREAK_CHECK_IN／DAY_LAND；LIGHT_UP 為可選映射 | 視覺與日曆更新綁定；若起手已震，短段內合併，不逐格加鈴。 | 【APK】事件與登錄；【建議】時間、合併 |
| 禮盒開啟 0–500 | 顯示當日禮物 | 自製清脆二音 | −4 dB | STREAK_GIFT 可輕一次 | 只在盒蓋開啟奏一次；獎品數量待明細就緒顯示。 | 【APK】禮盒事件；【建議】配聲 |
| 補簽成功 0–240；放棄／離開 0 | 日期補回或重新開始 | 成功一次短章音；離開靜音 | −6 dB／靜音 | 無 | 廣告未完成時保留現況。Continue／Go Play 主動提交可用標準按鍵觸感 STREAK_CONTINUE／STREAK_GO_PLAY，避免在關卡再補震。 | 【APK】分支與觸點；【建議】配聲 |

**連續觸發時**　【建議】每天首勝只登記一次；禮盒日以配置為準，重看打卡頁安靜。🟡 補簽與從今天重新開始同樣清楚。

**沒有聲音時的替代**　【建議】線球當日格、天數、已領符號及補簽結果均固定可讀。

**移植建議**　【建議】運動或休閒遊戲的每日任務只為真實簽到加聲音。

### E2 每日挑戰（日期盤＋計時）

**倫理等級**　🟢 一般。

**對時依據**　入口提交與展盤各自設 0。原片 1.7 s 可見首頁入口，實際按下幀未確認；3.3 s 展盤與計時，4.1–5.8 s 橫幅。【實測】[run_gpt/videos/DailyEntry.mp4](../evidence/Meowdoku測試/run_gpt/videos/DailyEntry.mp4)。專用日挑開局錄音未確認；可查 DAILY_ENTRY_CLICK、DAILY_WIN／FAIL。[觸覺](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/common/vibrate_manager.gdc.txt)、[日挑失敗](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/daily/view/daily_fail_page.gdc.txt) 【APK】首頁有 DAILY_START_BTN，日挑勝利頁有 DAILY_NEXT_BTN，震動表另列 DAILY_WIN／DAILY_FAIL。[首頁](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/home/view/home_page.gdc.txt)、[日期盤勝利](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/daily/view/daily_win_page.gdc.txt)。

| 時間 (ms) | 聲音 | 檔案或類型 | 相對音量 | 震動 | 備註（音高、輪替、可略過） | 來源 |
|---|---|---|---|---|---|---|
| 入口提交 0 | 按日期入口／可選開始鈕 | btn_click_2 | −4 dB | 一次輕觸，依控制取 DAILY_ENTRY_CLICK 或 DAILY_START_BTN | 直接進當日盤時採用一個控制事件；純展盤／計時開始不另發音震。 | 【APK】觸點；【建議】配聲 |
| 展盤首幀 0；+800 至 +2500 橫幅 | 日期盤、正計時 | 靜音 | 靜音 | 無 | 時鐘跳秒、暫停再接續都保留安靜。 | 【實測】畫面；【建議】配聲 |
| 日挑勝／敗狀態提交 0；按下一步 0 | 本日結算、下一頁 | 一次勝音／失敗音；下一步用普通按鍵 | −3／−2；−5 dB | DAILY_WIN／DAILY_FAIL 擇一；主動點下一步可用 DAILY_NEXT_BTN | 只在有效勝敗播一次，失敗頁用 daily_fail 音樂暫停原因；結果頁回看不補發。日挑關末未實測。 | 【APK】狀態與觸點；【建議】選聲 |

**連續觸發時**　【建議】同一日期接續只回復計時值，初次進盤才給進場音；完成一次用日挑結算。

**沒有聲音時的替代**　【建議】頁首日期、進行中的碼表與明確的 Challenge 字樣共同識別。

**移植建議**　【建議】限時數獨或競速以日期及計時器識別賽事，長局保留安靜。

### E3 限時收集活動掛在主線上（派數）

**倫理等級**　🟡 謹慎。

**對時依據**　以下以勝利頁派條可見（2.52 s）為 0；3.86 s 禮盒覆蓋，5.68 s 開蓋、6.31 s 顯 Collect。收穫祭專用音未確認。【實測】[run_gpt/videos/Harvest69.mp4](../evidence/Meowdoku測試/run_gpt/videos/Harvest69.mp4)；另片 [run_gpt/videos/Collect99.mp4](../evidence/Meowdoku測試/run_gpt/videos/Collect99.mp4) 0.87–1.81 s 回同張勝利頁。排行箱可作移植聲源，[排行禮](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/view/rank_gift_cell.gdc.txt)。 首次活動說明在另一支影片 1.43 s 已顯示，這張卡有獨立進場零點。【實測】[run_gpt/videos/HarvestIntro51.mp4](../evidence/Meowdoku測試/run_gpt/videos/HarvestIntro51.mp4) 0.70–1.43 s。

| 時間 (ms) | 聲音 | 檔案或類型 | 相對音量 | 震動 | 備註（音高、輪替、可略過） | 來源 |
|---|---|---|---|---|---|---|
| 首見說明卡 0（原片 1.43 s 可見） | 活動玩法及獎品介紹 | dlg_open_1 | −6 dB | 無 | 只在正式取得焦點時開窗一次，Got it 回主線；切回活動頁不給重複首見提示。 | 【實測】畫面；【建議】配聲 |
| 0；+1340 | 派數入條、達門檻顯箱 | 一次柔和計數；出箱保持安靜 | −8 dB／靜音 | 無 | 普通派數不蓋過勝利人聲；箱大到可見才轉移聲音焦點。 | 【建議】 |
| +3160；+3790 可選 | 箱蓋打開、Collect 按鈕 | 可借 rank_box_open；按下才用 btn_click_2 | −4／−4 dB | 開蓋中一次 | 排行箱是來源，活動套用是建議；物品試用期限另行顯示。 | 【建議】 |
| 領取回呼 0 | 返回原勝利卡 | 靜音或輕短確認 | 靜音／−8 dB | 無 | 下一階進度歸位，不重播 C4。 | 【實測】畫面；【建議】配聲 |

**連續觸發時**　【建議】同一門檻只發一箱；已領識別碼阻擋重播。🟡 活動期限與試用期限分開顯示，無尾聲倒數催促。

**沒有聲音時的替代**　【建議】派數、門檻、內容物與已領／限時試用文字都可讀。

**移植建議**　【建議】活動代幣可掛在主線勝利頁，達門檻才讓箱蓋取得主音。

### E4 首頁角色櫥窗（伴貓）

**倫理等級**　🟢 一般。

**對時依據**　伴貓首見（1.2 s）為 0；2.4–3.6 s 招手、5.5–6.6 s 主動點後反應。【實測】[run_gemini/videos/14b_home_idle_harvest.mp4](../evidence/Meowdoku測試/run_gemini/videos/14b_home_idle_harvest.mp4)。【APK】有角色聲音擁有者、餵食冷卻，洗臉／互動笑聲由場景綁軌。[伴貓](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/home/view/home_companion_cat.gdc.txt)、[伴貓場景](../evidence/Meowdoku測試/analysis/text/assets/.godot/exported/133200997/export-630d245db268630421ded644a02eb4c2-home_companion_cat.scn.txt)

| 時間 (ms) | 聲音 | 檔案或類型 | 相對音量 | 震動 | 備註（音高、輪替、可略過） | 來源 |
|---|---|---|---|---|---|---|
| 飛入 0；+1200 至 +2400 | 伴貓落地、招手 | 可選短摩擦聲；companion_wave | −12／−8 dB | 無 | 手到高點可作音訊對位，wave 半峰 816 ms；摩擦聲與招手起音過近時只留招手。 | 【實測】畫面；【APK】揮手事件；【APK 量測】半峰；【建議】配聲 |
| 點貓身 0 | 普通受驚或笑著回應 | companion_surprise／companion_laugh 擇一 | −6 dB | 無 | touch_clip 對應驚訝；laugh_touch_clip 用場景笑聲。只跟實際選中的動作，點擊不會發餵食音。 | 【實測】點擊表情；【APK】伴貓原行 466–468、614–632；【建議】增益 |
| 餵食鈕提交並進入進食動作 0 | 吃罐頭 | companion_eat | −6 dB | 無 | 只在餵食成功且 feed_clip 開始時出聲。常駐餵食流程未實測。 | 【APK】原行 354、627–628；【建議】配聲 |
| 待機動作開始 0 | 普通／洗臉／剛轉飢餓 | companion_idle／companion_wash／companion_hungry | −12／−10／−10 dB | 無 | 使用當前待機片段配音，任一類出聲後至少 30 秒不再播自動音。劇情、設定或商店取得焦點即收聲。 | 【APK】原行 578–584、614–632；【建議】增益與限頻 |

**連續觸發時**　【建議】同一角色最多一聲，動作改派或頁面被遮住即淡退前音。點擊反應冷卻 1.2 秒；三種待機音共用 ≥30 秒冷卻。飢餓只在進入該狀態時提醒，玩家可關。

**沒有聲音時的替代**　【建議】招手、閉眼捧胸、動作氣泡已足以回應，圖示不遮入口。

**移植建議**　【建議】在大廳用吉祥物回應玩家主動點擊，商店或對局開始就停止待機聲。

### E5 回流保護（流失 3 天以上）

**倫理等級**　🟢 一般。

**對時依據**　回流資格成立與歡迎頁出現分別設 0。三天以上回流資格、選題與歡迎頁見【APK】[回流](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/comeback/core/comeback_gate.gdc.txt)、[回流選題](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/game_state/returnee_level_policy.gdc.txt)、[回歸卡](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/comeback/view/comeback_welcome_page.gdc.txt)、[遊戲頁](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/game/view/game_page.gdc.txt)。兩組未實測回流，歡迎／降難／贈魚各自受實際條件控制。

| 時間 (ms) | 聲音 | 檔案或類型 | 相對音量 | 震動 | 備註（音高、輪替、可略過） | 來源 |
|---|---|---|---|---|---|---|
| 資格判斷 0 | 背景選題或降難 | 靜音 | 靜音 | 無 | 只在後台計算不產生出場聲。 | 【建議】 |
| 影片首幀前；歡迎頁 0–350 | 出場影片→循環影片 | 影片自帶音軌，若有 | 遵循 SFX 與 Master；任一靜音即靜音 | 無 | 先套用兩層靜音／音量才啟動 appear_video_path；轉 loop_video_path 再確認，頁面遮住時暫停。實際影片是否含可聽音軌未確認。 | 【APK】影片／遮擋分支；【建議】靜音策略 |
| 純靜態卡 0；贈品入槽 0–1200 | 降級歡迎卡／實際贈魚 | 靜態卡才用 dlg_open_1；可借一次收魚音 | −6／−6 dB | 真實贈品落定輕觸一次 | 影片路徑與靜態起音擇一；僅換題時直接展盤，無贈品便不發收魚聲。 | 【APK】回歸分組；【建議】配聲 |

**連續觸發時**　【建議】每次回歸流程最多一張歡迎卡；資格重算不補播，背包入帳需有交易。

**沒有聲音時的替代**　【建議】歡迎字樣、實際收到的數量或新盤態，玩家可立即繼續。

**移植建議**　【建議】放置遊戲回流用一次性提示交代現在可領的物品。

### E6 本機推播召回

**倫理等級**　🟡 謹慎。

**對時依據**　通知授權、排程到點及由通知開啟分別設 0。只錄到拒絕權限 0.69 s、1.44 s 回載入頁，未等到實際送達。【實測】[run_gpt/videos/Notify41.mp4](../evidence/Meowdoku測試/run_gpt/videos/Notify41.mp4)。系統推播音分組及排程見【APK】[推播](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/push_streak/streak_push_scheduler.gdc.txt)、[推播聲](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/push_sounds_config.gdc.txt)。

| 時間 (ms) | 聲音 | 檔案或類型 | 相對音量 | 震動 | 備註（音高、輪替、可略過） | 來源 |
|---|---|---|---|---|---|---|
| 權限顯示 0 | 原生允許／拒絕 | 遊戲靜音 | 靜音 | 無 | 等原生結果，拒絕後不加挫敗音。 | 【實測】畫面；【建議】配聲 |
| 排程到點 0 | 本機通知 | 系統預設／依組 push_sound_g%d_%s.wav／無聲 | 系統通知音量 | 依系統 | 有 noon／eve 類型與 g2_eve 檔名線索；此 WAV 路徑獨立於 99 個 Ogg。 | 【APK】事件；【建議】配聲 |
| 玩家點通知 0 | 返回遊戲 | 恢復玩家原音訊設定 | 按其設定 | 無補震 | 不再重播系統通知音。 | 【建議】 |

**連續觸發時**　【建議】相同提醒鍵更新既有排程；拒絕、停用、勿擾或已完成當日目標時尊重相應設定。🟡 允許關閉與自訂時段。

**沒有聲音時的替代**　【建議】通知標題和內文完整表意，拒絕者在遊戲內仍可找到每日內容。

**移植建議**　【建議】每日任務只提醒玩家選擇追蹤的事項，避免在遊戲音量之外強制提示。

#### F　商業化

### F1 新手期廣告保護（Session、關卡門檻、冷卻、低階機）

**倫理等級**　🟢 一般。

**對時依據**　局間資格判定為 0；廣告交給 SDK 後另設 0。實測首 Session 無插頁，重開後第 42 關首見；片頭即廣告、1.91 s 關後淡白、2.62 s 展盤。【實測】[run_gpt/videos/Interstitial42.mp4](../evidence/Meowdoku測試/run_gpt/videos/Interstitial42.mp4) 0–2.62 s、`run_gpt/notes.md` 第 41–42 關。關卡、Session、冷卻、低階機分流見[基底頁](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/game/view/base_game_page.gdc.txt)、[廣告裝置組](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/inter_unlock_memory_config.gdc.txt)、[合併報告](../evidence/Meowdoku測試/最終報告.md)。

| 時間 (ms) | 聲音 | 檔案或類型 | 相對音量 | 震動 | 備註（音高、輪替、可略過） | 來源 |
|---|---|---|---|---|---|---|
| 資格判定 0 | 新手／冷卻／裝置保護 | 靜音 | 靜音 | 無 | 未達門檻就延續原局間音場，不提示「跳過廣告」。 | 【建議】 |
| SDK 接管 0；關閉回呼 0 | 插頁展示、回遊戲 | BGM 暫停／依剩餘原因續播 | 淡至靜音／回原值 | 無 | 遊戲前景音亦建議收掉；實際廣告音由 SDK 管。 | 【實測】畫面；【APK】事件；【建議】配聲 |
| 展盤首幀 0（原片 2.62 s） | 回新盤 | 當關入場音 | −4 dB | 依該關 | 只在展盤時觸發。距首次可見關後淡白約 710 ms，SDK 關閉回呼幀未確認。 | 【實測】畫面；【建議】配聲 |

**連續觸發時**　【建議】同一展示 ID 只建立一個暫停原因，重複關閉不重開曲；不要因短期無填充反覆停樂。

**沒有聲音時的替代**　【建議】保護期照常顯示遊戲；回來保留關號、畫面焦點和裝置靜音偏好。

**移植建議**　【建議】任何局制遊戲都可在安全換局點交出音訊焦點。

### F2 激勵廣告接點與漏獎補發

**倫理等級**　🟡 謹慎。

**對時依據**　點 ▶AD、廣告結果、權益入帳及補發查核各自為 0。失敗卡只觀察到續命邀請；兩組都未點激勵廣告。【實測】[run_gemini/videos/07b_out_of_fishes_L16.mp4](../evidence/Meowdoku測試/run_gemini/videos/07b_out_of_fishes_L16.mp4) 4.5–5.5 s。【APK】有續命／補簽／漏獎頁。[失敗頁](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/result/view/game_fail_page.gdc.txt)、[補簽](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/daily_streak/view/streak_revive_flow.gdc.txt)、[漏獎](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/result/view/ad_reward_restored_page.gdc.txt) 【APK】關閉／獎勵回呼與 30 秒補發查核見[廣告管理](../evidence/Meowdoku測試/analysis/text/assets/scripts/common/unikit_manager.gdc.txt)，補發卡領取送出後以 show_id 及 settled_entries 驗證。

| 時間 (ms) | 聲音 | 檔案或類型 | 相對音量 | 震動 | 備註（音高、輪替、可略過） | 來源 |
|---|---|---|---|---|---|---|
| 點擊 0–160 | 確認觀看、SDK 接管 | btn_click_2；暫停 BGM | −4 dB→靜音 | 輕或無 | 播放請求不是入帳，無獎勵預告聲。 | 【建議】 |
| 取消／失敗 0；發獎成功 0–360 | 回原頁／恢復魚或道具 | 取消靜音；實得時短入帳音 | 靜音／−4 dB | 成功輕一次 | 獎勵回呼與廣告關閉順序可交換，讀已提交狀態。 | 【建議】 |
| 後台看門狗啟動 0，最長 30000 | 等待獎勵核對 | 靜音 | 靜音 | 無 | 不設倒數音／震動，不要求玩家守著彈窗。查核通過且輪到補發卡才顯示明細。 | 【APK】看門狗；【建議】聲音 |
| 核准卡出場 0–240；按 Collect 後 0 | 補發卡、領回已核實權益 | dlg_open_1；成功短入帳音 | −5／−4 dB | 入帳成功輕一次 | 點 Collect 進入核發；實得才奏入帳音。若原回呼或另一端已發，只顯示收據。 | 【APK】原行 81–100、132–168；【建議】配聲 |

**連續觸發時**　【建議】按請求 ID 鎖一次觀看、用交易 ID 去重；重入遊戲可補發一次。🟡 退出、重試和看廣告的按鍵回饋一致。

**沒有聲音時的替代**　【建議】待確認、未取得、已補發分別有文字與數量；失敗仍可免費重試。

**移植建議**　【建議】任務翻倍前保留基礎獎，額外獎確定時才改總數。

### F3 VIP 去廣告訂閱與首次 Session 隱藏

**倫理等級**　🟡 謹慎。【APK】原包 ORIGINAL_PRICE_USD 的年項為 363.99、REAL_PRICE_USD_PRO 的年項為 69.99 美元；兩輪未目擊付費方案，也無從證實比較價曾實售。[訂閱定價](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/purchase/purchase_define.gdc.txt) 原行 30、35。【建議】刪除線價與折扣須能按同地區、同方案的實際販售紀錄核對，缺紀錄便只列當地商店現價。方案／插頁置換頁只用中性點音，禁止倒數滴答與成交前慶祝。

**對時依據**　首次 Session、玩家打開方案、交易回呼各自起算。首頁設定未顯示 VIP 按鈕；未購買。【實測】[run_gemini/videos/16_popups_settings_profile.mp4](../evidence/Meowdoku測試/run_gemini/videos/16_popups_settings_profile.mp4) 3.0 s。【APK】[訂閱組](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/is_vip_config.gdc.txt)、[訂閱](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/purchase/view/purchase_page.gdc.txt)。 【APK】[VIP 每日禮](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/purchase/view/vip_daily_gift_flow.gdc.txt)、[首頁優先佇列](../evidence/Meowdoku測試/analysis/text/assets/assets/cfg/dialog_priority_strategy.json.txt)。

| 時間 (ms) | 聲音 | 檔案或類型 | 相對音量 | 震動 | 備註（音高、輪替、可略過） | 來源 |
|---|---|---|---|---|---|---|
| 首次 Session 0 | 入口尚未顯示 | 靜音 | 靜音 | 無 | 不播放不可見入口提示。 | 【實測】畫面；【建議】配聲 |
| 開啟 0–220 | 方案頁→原生商店 | dlg_open_1；原生流程由系統處理 | −6 dB／系統 | 無 | 一般開窗，無限時警報；取消回原方案。 | 【建議】 |
| 本 Session 插頁置換 0 | 遊戲內 VIP 推介（is_vip＝2，第 3 則插頁條件成立） | dlg_open_1 | −6 dB | 無 | 這一支直接顯示遊戲內方案，不登記廣告 AD 暫停原因，原 BGM 依既有狀態繼續。關閉回原關。 | 【APK】分組原行 14、21、31–38；【建議】配聲 |
| 權益確認 0 | 開通或恢復購買 | 一次柔和確認音 | −5 dB | 可輕一次 | 成功收據處理後才發聲，每日禮由獨立領取流程處理。 | 【建議】 |
| 首頁每日禮取得優先權 0；入帳 0–240 | 提示與定位贈禮 | 卡面可用輕開窗；實收一聲短確認 | −6／−5 dB | 領取成功可輕一次 | VipDailyGiftFlow 首頁優先值 10013。查核可領、按下領取並成功提交才響；重看已領卡不補音。 | 【APK】贈禮原行 10–31、36–39／佇列；【建議】配聲 |

**連續觸發時**　【建議】同一交易與恢復購買結果去重；再次打開已訂閱頁僅顯狀態。🟡 顯示商店實價、週期、續訂及取消位置。

**沒有聲音時的替代**　【建議】文字區分訂閱中、待確認、取消與已擁有，方案權益可重看。

**移植建議**　【建議】通行證以權益狀態作觸發，避免把點看價格做成成功交易聲。

### F4 評分邀請時機

**倫理等級**　🟡 謹慎。

**對時依據**　評分卡取得顯示權為 0。第 8 關後的卡面已有五星、橘色按鈕與關閉叉。【實測】[run_gpt/shots/R08_after.png](../evidence/Meowdoku測試/run_gpt/shots/R08_after.png)、[run_gemini/shots/L08_01_winpage.png](../evidence/Meowdoku測試/run_gemini/shots/L08_01_winpage.png)。時機與版本見[評分組](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/rate_us_pop_config.gdc.txt)、[評分](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/rate_us/view/rate_us_page_v2.gdc.txt)。 【APK】[原生評分入口](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/common/in_app_review_manager.gdc.txt) 原包有 request_review／request_store_review；實機只核對到遊戲內卡。

| 時間 (ms) | 聲音 | 檔案或類型 | 相對音量 | 震動 | 備註（音高、輪替、可略過） | 來源 |
|---|---|---|---|---|---|---|
| 安全停點 0；平台回前景 0 | 直接請求 iOS StoreKit／Google Play In-App Review | 系統介面持有；遊戲前景提示靜音 | 系統決定 | 無遊戲震動 | 不做前置選星／滿意度篩選，平台可不顯示。返回就交回原按鈕焦點，不重送請求。 | 【APK】原生入口；【建議】優先路徑 |
| 原作邀請卡顯示 0；關閉 0–150 | 五星預亮、Rate Us 與關閉叉 | 原作卡面音效未實聽；移植時採中性確認 | 靜音 | 無 | 原作截圖只證實外觀；自有產品的單關意見走獨立 X3，喜好或分數不影響誰能評商店。 | 【實測】原卡；【建議】配聲與 X3 |

**連續觸發時**　【建議】每次請求記錄一個顯示機會；使用者關閉、拒絕、或平台未呈現，均繼續遊戲。若 X3 有多種評價，各按鍵同級、只在最終提交輕響一次。

**沒有聲音時的替代**　【建議】讓系統呈現原生評分的操作與輔助功能，返回復原當前關卡與焦點；X3 另顯已提交。

**移植建議**　【建議】關卡完成是可請求原生評分的自然停點。X3 可以收集獨立關卡意見，與商店請求資格、評分與獎勵分開。[Apple App Review Guidelines 5.6.1](https://developer.apple.com/app-store/review/guidelines/#app-store-reviews)、[Google Play 原生評分指南](https://developer.android.com/guide/playcore/in-app-review#when-to-request)。

### F5 彈窗優先佇列與過關後演出順序

**倫理等級**　🟢 一般。

**對時依據**　過關流以末貓（原片 3.2 s）為 0；回首頁等候佇列另以取得焦點為 0。末貓、排行的順序見【實測】[run_gemini/videos/02_rank_top1_L14.mp4](../evidence/Meowdoku測試/run_gemini/videos/02_rank_top1_L14.mp4) 3.2–10.7 s；另場 [run_gpt/videos/Milestone50.mp4](../evidence/Meowdoku測試/run_gpt/videos/Milestone50.mp4) 0.73–3.25 s、[run_gpt/videos/Harvest69.mp4](../evidence/Meowdoku測試/run_gpt/videos/Harvest69.mp4) 2.52–6.31 s。首頁優先值見[佇列](../evidence/Meowdoku測試/analysis/text/assets/assets/cfg/dialog_priority_strategy.json.txt)、[首頁](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/home/view/home_page.gdc.txt)。 首關首勝打卡頁見【實測】[run_gpt/shots/L01_streak_end.png](../evidence/Meowdoku測試/run_gpt/shots/L01_streak_end.png)、[合併報告 §6.1](../evidence/Meowdoku測試/最終報告.md)。按 Collect 回同張勝利卡見 [run_gpt/videos/Collect139.mp4](../evidence/Meowdoku測試/run_gpt/videos/Collect139.mp4) 0.89–2.70 s。

| 時間 (ms) | 聲音 | 檔案或類型 | 相對音量 | 震動 | 備註（音高、輪替、可略過） | 來源 |
|---|---|---|---|---|---|---|
| 0；+1100 已見剩魚飛行；+2100 短評 | 末貓→第一段收生命魚→步數短評 | mark_cat；收魚 1／2／3；短評靜音 | 0／−5 dB／靜音 | 首魚抵槽沿用 D2 | 啟動收魚後 1100＋83×k ms 各尾起飛，飛行 400 ms。組織頁面順序不產生另一聲。 | 【實測】畫面；【APK】D2 飛行與音效；【建議】增益 |
| +4300 看見 ×4；+5400 見第二段；+7500 見新數 | 倍率→向自己列飛魚→計數 | 升倍才 rank_rise_up；rank_fish_collect_1／2／3；Count2 分支 rank_score_count | −5／−6／−5 dB | 由 D2 結算事件接手 | +4300 只表示進榜見倍率，升檔音依該頁時鐘 +634 ms；+5400 表示影片魚群已飛，單尾 567 ms，約每 67 ms 一尾。計數音綁 Count2 自身啟動，不以兩個取樣幀排程。 | 【實測】畫面；【APK】D2 呼叫；【建議】增益 |
| 首關首勝打卡頁 0；玩家按 Continue 另設 0 | 今日打卡→一般勝利頁 | E1 撥弦／打卡音；離頁後才交給 C4 | 各依 E1、C4 | 只留當前事件 | 第 1 關首勝先顯示 Daily Streak；同日其他勝利不重播打卡。 | 【實測】打卡／順序；【建議】配聲 |
| 各頁取得焦點 0；可選收束事件 0 | 排行確認→適用時徽章→一般勝利 | C3／C4 主音；可選 pass_page_settle | 依 C3／C4；可選收束音沿用 C4 的 −7 dB | 無額外震 | 原包可證收束檔登錄；實際綁哪一關／哪一幀未確認。新作在結算面板落定且沒有主樂句時可用一次，跳過則取消。 | 【APK】資產；【實測】頁序；【建議】收束接點 |
| 勝利按鈕與派條已可見 0（原片 2.52 s）；+1340 禮盒、+3160 開蓋、+3790 Collect | 活動禮盒覆蓋已出現的勝利頁→收取回同一頁 | E3 開蓋／領取音 | 依 E3 | 一次一頁 | 按 Collect 後恢復同張勝利頁與派條，維持原按鈕焦點；不重播勝利貓或勝利音。 | 【實測】畫面；【建議】配聲 |
| 首頁佇列輪到 0–200 | 展示下一張卡 | dlg_open_1，已有主音可省 | −6 dB | 無 | 尚在排隊的頁面靜音。 | 【APK】首頁優先值；【建議】配聲 |

**連續觸發時**　【建議】每層只保有一個前景音，新頁取得焦點時淡退舊頁 80 ms；無效、重複與略過事件移出佇列。

**沒有聲音時的替代**　【建議】顯示當前獎、可操作鈕與回焦位置；所有有效獎勵即使快轉仍可查。

**移植建議**　【建議】活動、升級和解鎖共用展示佇列，資料入帳獨立於動畫播放完成。

#### G　營運與調校

### G1 細粒度 A/B 開關與換組補償

**倫理等級**　🟢 一般。

**對時依據**　首頁佇列輪到換組通知為 0。後台換組本身沒有專屬聲音證據。換組補償與優先序見【APK】[換組設定](../evidence/Meowdoku測試/analysis/text/assets/assets/cfg/ab_switch_popup_strategy.json.txt)、[換組](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/ab_switch_popup/view/ab_switch_popup.gdc.txt)、[佇列](../evidence/Meowdoku測試/analysis/text/assets/assets/cfg/dialog_priority_strategy.json.txt)；兩組未錄到實際補償頁。

| 時間 (ms) | 聲音 | 檔案或類型 | 相對音量 | 震動 | 備註（音高、輪替、可略過） | 來源 |
|---|---|---|---|---|---|---|
| 0–160；+160 至 +340 | 顯示卡；新舊物品換算 | dlg_open_1；換算靜音 | −6 dB／靜音 | 無 | 不因後台載入每個配置發聲；只為可見卡提供一般提示。 | 【建議】 |
| 玩家確認 0–150 | 回到庫存 | btn_click_2 | −5 dB | 輕或無 | 已核發的補償用圖示與數字核對，確認鈕不再發一次獎。 | 【建議】 |

**連續觸發時**　【建議】同一分組版本與補償 ID 只顯示一次；純視覺換組全程安靜。

**沒有聲音時的替代**　【建議】卡上列出舊數量、換算、新數量與去向，關閉後可在庫存查看。

**移植建議**　【建議】版本遷移直接說明權益，音效沿用一般資訊卡。

### G2 動態難度（連勝升降檔、時間中位數、ELO、每日首局降檔）

**倫理等級**　🟡 謹慎。

**對時依據**　選出下一題為 0。後台依連勝、通關時間中位數、重試／道具、ELO 或每日首局調整的路徑見【APK】[時間中位數](../evidence/Meowdoku測試/analysis/text/assets/assets/cfg/level_pass_time_median.json.txt)、[難度](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/gameplay/core/elo_v2_performance.gdc.txt)、[首局](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/gameplay/selector/context/daily_first_easy_modifier.gdc.txt)；各次選題原因未確認。101 關真的展開 8×8 盤見【實測】[run_gpt/videos/Board101.mp4](../evidence/Meowdoku測試/run_gpt/videos/Board101.mp4) 2.50–3.41 s。

| 時間 (ms) | 聲音 | 檔案或類型 | 相對音量 | 震動 | 備註（音高、輪替、可略過） | 來源 |
|---|---|---|---|---|---|---|
| 0 | 動態選題、調整難度 | 靜音 | 靜音 | 無 | 不因分數、分組或首局保護變化派音。 | 【建議】 |
| 實際展盤 0 | 玩家看到新題 | 依公開關型選一個 board_enter 音 | −4 dB | 一般展盤無震；公開特殊關才依 C2 的進階觸感設定 | BOARD_INTRO 屬可分組事件。只屬開場的一次音；進入可玩狀態後不再提示隱藏難度標籤。 | 【實測】畫面；【APK】事件；【建議】配聲 |

**連續觸發時**　【建議】一局只對已提交題目播一次；背景試算或替換候選題不建立播放器。🟡 不用警報暗示玩家正在退步。

**沒有聲音時的替代**　【建議】從題目、關號及明示關型讀取變化，必要時說明此模式會調整難度。

**移植建議**　【建議】卡組訓練或節奏練習可依表現選下一題，當次確認聲保持一致。

<a id="extra-audio"></a>

## 建議新增　六個擴充機制的聲音與觸覺

X1–X6 使用主持人統一編號，對應[最新版畫面分鏡](./motion-fx-spec.md#extra-patterns)。表內時間、增益及觸感均是【建議】配法。零點依每列所寫的玩家動作或遊戲事件起算。

| 機制、倫理 | 聲音與觸覺時間軸【建議】 | 連續觸發、靜音替代與證據 |
|---|---|---|
| **X1 防誤觸手勢保護** 🟢 | 手指初觸 0 ms 僅亮格框。雙擊經判定有效的那一幀才觸發 A1 正確音或 B1 錯放音及其觸感。轉成滑動時取消候播，已成立的筆記走 A4。 | 同一指勢只交給一種操作；即使靜音，待判定框、已確認頭像與拖曳標記仍可區辨。【APK】有雙擊視窗與滑動軸向保護分組。[雙擊保護](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/doubletap_protect_config.gdc.txt)、[滑動軸向](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/gameplay/core/swipe_axis_guard.gdc.txt) |
| **X2 花紋無障礙** 🟢 | Pattern Mode 值真正改變時只播共用點音一次（−6 dB），啟用震動者可用 BLIND_MOD_BTN 一個輕點；盤面重繪全段靜音。 | 共用開關與其整列只收一個手勢。OFF／ON 文字與區域紋路可獨立讀懂。原截圖只證開關存在且當時為 OFF。【實測】[局內設定](../evidence/Meowdoku測試/run_gemini/shots/SETTINGS_02.png)。【APK】[花紋分組](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/gameplay/core/colorblind_pattern_variants.gdc.txt)、[觸覺事件](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/common/vibrate_manager.gdc.txt) |
| **X3 單關微評價** 🟢 | 在讚或倒讚提交成功的 0 ms，用同一短點音（−6 dB），預設無震。略過時保持安靜。 | 同一關只為最後一次有效變更確認；原選擇保留高亮，下一關鈕可用。此回饋僅供關卡設計統計。商店評分走 F4 獨立流程。【實測】[第二關的讚／倒讚列](../evidence/Meowdoku測試/run_gemini/shots/L02_03_feedback_like.png) |
| **X4 錯後救場與復原道具（Undo／Heal）** 🟢 | Undo 確認後 0–120 ms 標出原格；120–340 ms 錯叉退、生命槽填回，**狀態提交成功時只播一次柔和回復音**（−5 dB，可輕觸）。Heal 以實際補回的生命槽亮起為 0 ms，沿用回復音；掛件閒置、逾時或放棄都靜音。 | 每次撤銷／補回以狀態異動去重，錯放音只屬原錯誤事件。靜音時用原格與生命末值交代結果。Undo 免費教學後庫存仍為 2、三魚恢復。Heal 的 60 秒掛件和免費／廣告分支可由腳本查得，實際畫面待驗。【實測】[第 31 關 Undo](../evidence/Meowdoku測試/run_gpt/videos/UndoAndError31.mp4) 3.4–5.9 s。【APK】[控制器](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/game/panel/heal_undo_controller.gdc.txt)、[掛件](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/game/view/heal_undo_panel.gdc.txt) |
| **X5 無金幣直給經濟** 🟢 | 領到道具／外觀的收據生效時給一個輕短入帳音（−5 dB）；若已由箱蓋承擔主拍，獎品飛行只留畫面。Collect 回到原勝利頁時靜音。 | 一箱多個相同道具只報一次數量。第 139 關直接給老鼠 ×2，按 Collect 回到同張 Exact 勝利卡；保留圖示、數量與真實庫存，不模擬金幣瀑布。【實測】[開箱](../evidence/Meowdoku測試/run_gpt/videos/Harvest139.mp4) 5.73–6.54 s、[領取後](../evidence/Meowdoku測試/run_gpt/videos/Collect139.mp4) 0.89–1.82 s |
| **X6 目標槽重排** 🟢 | 目標完成的 0–120 ms 由 A1／B5 的操作音負責；120–360 ms 頭像移位、其餘槽補位，全程無新增音或震動。分數抵達聲仍只歸 A1。 | 按穩定目標 ID 合併同批重排；減少動態時直接亮框，讀屏只報完成目標。原片可見貓跨過剪影往左移，時間窗是移植建議。【實測】[定位與重排](../evidence/Meowdoku測試/run_gemini/videos/05_prop_locate_L15.mp4) 1.2–1.8 s、[進度槽與剪影](../evidence/Meowdoku測試/run_gemini/shots/L05_01_combo6.png) |

<a id="mix-haptics"></a>

## 第五部分　混音、搶聲與觸覺

### 音軌、優先順序及同時發聲數

【APK】SoundManager 為各事件建立播放器，上限寫在原行 363–382、517、537。畫叉、擦叉與觸鍵各 4 聲；揭貓 3 聲；錯放、拍手、吹號各 2 聲。常規事件查表缺值時取 1 聲，舊版 COMBO／COMBO_VOICE 的獨立設定各為 2 聲。六種事件預先載入（按鍵、開窗、畫叉、擦叉、放貓、錯放），其中實際以 −80 dB 預熱的只有 MARK_X、MARK_CAT（原行 385–413、633–638）。原包尚不能給出一個可套用所有玩法的 Master 聲部上限。下表是新作路由預算。[聲控](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt)

| 建議路由 | 控制與初值【實測／建議】 | 聲部預算、最短間隔與讓位【建議】 |
|---|---|---|
| BGM | 研究組預設關。新作首次啟動按品類選擇，回訪讀取玩家上次的設定；H5 等手勢解鎖才開始播放。 | 通常 1 軌，換曲時短暫 2 軌、總增益保持平穩；同曲同游標不重啟。全螢幕廣告優先暫停。 |
| SFX（含局內與結果） | 研究組預設開。收魚、揭貓、工具與曲調較長的結果音仍屬效果；場景主曲另入 BGM。 | 低頻玩法起步 4 聲、高頻玩法起步 12 聲，按下表分配；箱或徽章依交易 ID 去重。 |
| Voice | 研究組人聲預設開。跨語系詞與 genius_mark 經語音邏輯；新作讓 Voice 能獨立開關。 | 1 聲；詞與詞最少 550 ms，當前詞較長時等完整字尾或放棄較低階待播。玩家略過頁面可淡退 60–100 ms。 |
| UI | 新作以 SFX 開關管 UI 子軌；四個設定仍為「音樂／音效／人聲／震動」。 | 最多 2 聲，普通點音最少 80 ms。點鈕又開卡時，若兩起音間距短於 60 ms，只保留與已提交狀態最相關的一聲。 |
| Master | 出廠真峰值上限建議 −1 dBTP；保留玩家／系統音量控制。原作設定開關畫面見【實測】[run_gemini/shots/SETTINGS_02.png](../evidence/Meowdoku測試/run_gemini/shots/SETTINGS_02.png)。 | 慢節奏起步 8 軌、高頻場景起步 16 軌，按下表測試。BGM 交疊時借用一個裝飾聲部。外部 SDK、系統通知由平台持有，不計入遊戲混音。 |

【建議】同時發生多件事，先讓出給系統音訊焦點，再依「有效的錯誤或勝敗 → 玩家正在聽的操作說明／有效連擊詞 → 主動操作 → 資源飛行與角色待機」安排。每次有效操作都先更新畫面；被省略的聲音不回補。語音與結果同時出現時，先完成已開始的重要說明或延至下一個安全節拍；結算後過時的連擊直接丟棄。切到背景凍結或釋放本頁聲音，回來時只保留仍有效的狀態。玩家關閉開關即取消相應的待播音與觸感。

### 無格盤或快節奏遊戲的聲音密度上限

【建議】先按**玩家每秒收到多少次同類事件**選預算。下表的 SFX 上限只算同時播放的效果音，Master 上限還包含 BGM、Voice 與 UI。各裝置先用區間低值；若高密度測試通過且警告音仍清楚，再放寬。BGM 交叉淡化占兩軌，須計入總數。

| 場景 | 同時發聲上限（SFX／Master） | 同類音最短間隔 | 高頻時怎麼合併、保留哪一聲 |
|---|---|---|---|
| 慢節奏益智／卡牌 | 4–6／8–12 軌 | 筆記 70 ms、落子 80 ms，一般收集 120 ms | 同一張牌或同一落點保留一次起音；同目的地的裝飾尾音先淡退。另留一個聲部給錯誤或結果。D2 有專門編排的收魚按該節的 83／67 ms 節拍，這些由動畫排程的聲部單獨分配。 |
| 街機捕魚／三消大連鎖 | 12–16／16–24 軌 | 自己的發射 60 ms、同一魚群／同波碰撞 80–90 ms | 每秒同類命中達 4 次，按玩家、魚群或連鎖波次開 120–150 ms 視窗。首擊即播，其餘合為一次群擊尾音；波次清完才播最後入帳。每次命中照常結算。 |
| 休閒動作／跑酷 | 12–16／16–24 軌 | 同動作揮擊 60 ms、同目標連傷 80 ms | 遠處雜兵按群合一聲，自己的命中保留。預留兩個 SFX 聲部給危險與主動操作；B2 的殘血警戒只在進入狀態時播一次。 |
| 多人派對 H5 | 12／16 軌起；效能允許時至 16／24 | 自己提交 80 ms、他人同類回應 90 ms；Voice 同時 1 條 | 自己答題立即確認；同隊或同回合其他人的得分以 150 ms 合為一聲，回合結束報一次總結果。低階裝置先減遠端玩家與裝飾尾音。 |

【建議】同一碰撞音若有機械式重複感，可備 2–3 個錄音變體，或只對無語義的短撞擊做 ±2–5% 音高微調。人聲、警告與預製連擊階梯保持原調。超過聲部上限時先合併同類事件，再以 20–40 ms 淡退最早的低優先尾音；重要操作、危險提示與已提交的數值均保留。

### 響度標定

【建議】下表數字用於新作第一版。持續素材整檔讀整合響度 LUFS-I；2–6 秒的演出也看最響 400 ms 的 LUFS-M；極短素材另在固定 400 ms 視窗報 LUFS-M（從第一個有效起音開始，不足的尾端補零），連續播放場景再量整段。數字需記測法，極短音以峰值、重複負荷和真機可辨度共同驗收。dBTP 是真峰值，和第三部分的解碼樣點峰值 dBFS 分欄記錄；不可把 RMS 換算成 LUFS。

| 用途 | 新作起始目標【建議】 | 原檔參考【APK 量測】（樣點峰值／全檔 RMS，dBFS） |
|---|---|---|
| 長時主旋律／環境底 | 思考益智可預設關，開啟後主曲 −29～−23 LUFS-I；街機捕魚／派對 H5／休閒動作可預設開，主曲 −22～−18 LUFS-I，語音或警示期間再壓 4–6 dB。純環境底 −38～−30 LUFS-I | 主旋律 −12.5／−27.9；純雨 −16.3／−43.5。 |
| UI／筆記筆觸 | −33～−25 LUFS-M（400 ms）；連畫 10 次仍能辨別一次錯誤 | 按鈕 −13.7／−34.2；畫叉 −21.7／−37.2；擦叉 −10.3／−29.0。 |
| 揭示／錯誤／道具 | −28～−20 LUFS-M；同時有語音時，裝飾尾端再退 3 dB | 揭貓 −17.2／−38.7；錯放 −9.1／−26.6；提示 −11.3／−29.3。 |
| 柔和錯誤／失敗 | 【建議】相對同一標準音降低 3–6 dB，語意與時序維持；真機核聽能否分辨扣命與失敗。 | 【APK】有 MARK_WRONG_LOW、LEVEL_FAIL_LOW 及兩個減音量分組；99 檔未多列兩個 low 素材檔。原作實際增益未由量表量得。[聲控](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt)、[錯誤回饋分組](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/wrong_cat_effect_config.gdc.txt) |
| 連擊人聲 | −23～−18 LUFS-M，兩語系相同測法與距離；少數特別強的舊檔先修增益 | 日文 05 −4.9／−22.4；英文 AI 貓 05 −9.8／−25.2；舊 combo_voice −1.0／−17.8。 |
| 結算樂句／慶祝 | −25～−19 LUFS-I，最響 400 ms 控在 −21～−16 LUFS-M | 勝利 −5.1／−26.2；失敗 −10.0／−25.2；慶祝鼓 −4.1／−21.9。 |
| 收集／排行／開箱 | −29～−21 LUFS-M；開箱可居範圍上側 | 收魚 1 −15.5／−34.5；計數 −12.2／−30.1；開箱 −5.9／−23.9。 |

### 觸覺與可關閉性

【APK】管理器列 LEVEL1–7、LEVEL10，計 8 種強度及 52 個 Pos 事件位置。Android 會查是否有震動器、振幅控制、總記憶體，3800 MB 為高低記憶體對照門檻；支援單段時長／振幅及多段波形。iOS 路徑含 selectionChanged、feedbackMedium、feedbackHeavy、longVibrate、notificationSuccess。52 個位置並非每個波形的採樣點。按鈕與排行等回饋另有 A/B 條件，連擊有對照、強、更強、弱至強（WEAK_TO_STRONG）、更弱至強（WEAKER_TO_STRONG）五組。_charge、vibratePattern 與兩張 Android 表可核對；索引混列 10 到 300 的多種常數，需查各欄位區分時長與振幅。真機體感仍待驗。[觸覺](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/common/vibrate_manager.gdc.txt)、[觸感組](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/vibrate_add_config.gdc.txt)、[連震組](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/vibrate_combo_config.gdc.txt)

【APK】原行 293–295 的 CELL_MARK 是 LEVEL2，CELL_PLACE_CAT、CELL_ERROR 均為 LEVEL3。三者設為 ALWAYS，仍受全域震動開關與裝置能力控制。Android 總 RAM ≥3800 MB 採高表：LEVEL2／3 都是 20 ms，振幅分別 80／150；低表兩者都是 40 ms，振幅 80／200。iOS 分別送 feedbackMedium／feedbackHeavy。這是派給平台的參數，不能當成玩家在特定手機上感到的強弱。【APK】原行 371–372、395–431、474–512。[觸覺管理器](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/common/vibrate_manager.gdc.txt)

【APK】原行 388–393 建立區域波形 `_charge`：20 段，每段 50 ms，振幅從 10 線性取整到 150，總長 **1,000 ms**。Android 播放器有 `vibratePattern` 分支，但原行 395–415 的高／低表都只掛單段時長與振幅，未將這組波形掛到任何一級。因此下表的開箱、蓄力和 150–300 ms 是移植設計；原作開箱的音震掛點另見 D4。[波形、級別與派發](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/common/vibrate_manager.gdc.txt)

| 新作觸感級別【建議】 | 配聲及動作點 | 裝置與設定處理 |
|---|---|---|
| 無 | 閒置眨眼、倒數、模擬彈幕、被動紅點。 | 停用震動時所有事件走這一列，不依聲音設定推斷。 |
| 輕，筆記 8–15 ms、一般 UI 10–20 ms | 畫叉、按鈕、套用排除類道具，以及 D3 自己的榜列換位落定；音符與觸感共用接觸幀。 | 可用平台 selection；無振幅調節則短單拍。拖曳筆記只取首格或末格。 |
| 中等脆震，15–30 ms | A1 正確放貓（CELL_PLACE_CAT／LEVEL3）在接觸幀觸發一次；留給位置確認。 | 筆記先用較弱觸感；錯放優先使用較重的中拍，單靠時長相近也可用平台強度區分。 |
| 中，一般 25–40 ms、錯放可至 45 ms | 真正扣命、排行箱開蓋、正式授段；與可見狀態同一畫格排程。 | 選平台 medium；同時落兩件獎只震一次。 |
| 多段漸強，整組 150–300 ms | 開箱、抽卡或捕魚蓄力可排弱→中→強三段，只在發動或蓄滿時擇一處使用。連擊分組可改用預製的逐階強度。 | 有振幅控制才使用漸強波形，取消操作立即停；只支援開關的馬達退成末端單拍。這是新作的整組建議時長。 |
| 強，45–60 ms | 重大里程碑或終局，可依玩家偏好降成中。 | 以成功／重觸語意映射，每段演出最多一次；一命警告及廣告邀請保持安靜。 |

【建議】同一馬達 120 ms 內只留優先級較高的脈衝。長按連射或高頻動作只取首發、暴擊、大目標擊倒或蓄滿；同一秒預設最多 2 拍，較強裝置也以 3 拍封頂。持續按住時普通命中靜震，滿額時以高優先事件取代尚未啟動的低優先拍；一串蓄力波形視為一組並占用馬達到結束。無震動器時直接略過。切換震動 ON 可即時示範一次，切 OFF 即刻取消尚未完成的震動；聲音或人聲關閉時仍可按獨立的觸覺設定回應。BGM、SFX、Voice、Vibration 的實測初值依序為關、開、開、開，BGM 會受分組影響。【實測】[run_gemini/shots/SETTINGS_02.png](../evidence/Meowdoku測試/run_gemini/shots/SETTINGS_02.png)【APK】[音樂分組](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/bgm_test_config.gdc.txt)。

<a id="delivery"></a>

## 第六部分　製作交付與驗收

### 檔案與時間標記

【APK】原作資源索引以 `.ogg.import` 映射至 Godot `AudioStreamOggVorbis` 的 `.oggvorbisstr`；主持人已解碼量測。原始母帶、每檔實際取樣率、位深、聲道、壓縮品質與 LUFS 未載於量表。通知用系統音另見 E6。[量表](audio_measure.md)、[推播聲](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/push_sounds_config.gdc.txt)

【建議】音效師交 48 kHz／24-bit PCM WAV 母帶與對應引擎成品；常規 SFX、旁白與 UI 優先單聲道，BGM 與確有空間移動的長演出可立體聲。手機喇叭以單聲道加總檢查相位與重音。短按鍵可交 PCM 預載、語音及長樂句可交 Ogg Vorbis、BGM 串流；以目標引擎實際解碼版本驗收。BGM 各分軌共用取樣率、起點、整數小節長與 loop-in/out（樣本索引採從 0 起算、尾點不含）；附完整混音及只開環境層的版本。

【建議】檔名採小寫英文與底線，例如 `ui_button_confirm_v01.wav`、`sfx_rank_fish_collect_02_v01.wav`、`voice_combo_03_ja_v01.wav`、`bgm_home_rain_loop_v01.ogg`。事件名稱固定，版本、語言、動作變體用獨立欄位綁檔。每檔交起音、想對齊的重音、可淡退點／最短可播段，長音另交循環範圍。保留自然尾韻，接點做短淡化；靜音前導若為刻意同步須註明。例：收魚檔半峰約在啟動後 0.35 s，若希望半峰對準抵達幀，從抵達時刻扣除該檔的半峰偏移來排音。若要對準最大峰值或聽感重音，另查波形並在真機核聽；快轉時改用短版。【APK 量測】[量表](audio_measure.md)。

### H5／小遊戲交付分流

| 交付或播放條件 | 製作與驗收方式【建議】 |
|---|---|
| 網頁格式 | 母帶保留 48 kHz／24-bit WAV。短音提供 22.05–44.1 kHz 單聲道執行版，依聽感選取樣率；長曲與語音備 AAC-LC（.m4a）或 MP3，Ogg Vorbis 可作另一來源。先測支援，再以實際解碼成功為準；失敗自動換備援格式。WebKit 已在 iOS／iPadOS 18.4 等平台加入 Ogg Vorbis，舊版與內嵌瀏覽器須逐一驗證。[WebKit 18.4 官方格式說明](https://webkit.org/blog/16574/webkit-features-in-safari-18-4/#media) |
| 首次手勢與恢復 | 把建立 AudioContext 或 resume() 放在玩家點「開始／開啟聲音」的有效手勢回呼內，優先使用可信 click；觸控也可用已在目標機驗過的 touchend／pointerup，兩條路徑只受理一次。狀態變為 running 後才依四個開關播放。被瀏覽器阻擋可靜音遊玩並保留開聲鈕，解鎖後從當前節拍起播。[Chrome Web Audio 自動播放說明](https://developer.chrome.com/blog/autoplay/#web-audio) |
| 首包與慢網路 | 首包以 15–25 個核心短音起稿，優先帶提交、命中、錯誤、結算與必要警戒。長曲、各語系人聲與活動包按場景從 CDN 或同源資產路徑載入並快取；下載遲到的短音直接棄用。清快取、弱網首次進場要能完成首局，快取命中與切背景恢復不得重播舊事件。 |

### 每類規格上限

下表是**新作成品的建議上限**；上限指單次成品總長與最大真峰值。長素材若有語法完整的自然尾段，另交可打斷點或短版。實際原檔長度、峰值與 RMS 逐檔見第三部分；交付物另量 LUFS，不能拿原作 dBFS 代填。持續類用 LUFS-I，短音使用第五部分定義的 LUFS-M 視窗。【建議】

| 家族 | 常用長度 → 單檔上限 | 響度上緣；真峰值上限 | 必交變體或接點 |
|---|---|---|---|
| 操作、提示、盤面表情 | 筆觸 0.10–0.30 s；辨識／稱讚 → 1.8 s | −20 LUFS-M；−4 dBTP | 畫、擦、揭示、錯誤、套用各有不同起音；人聲標路由。 |
| 盤面進場 | 0.8–1.8 → 2.0 s | −20 LUFS-M；−4 dBTP | 普通、特殊、困難、支線與首拍標記。 |
| 編號連擊語音 | 0.55–1.2 → 1.5 s | −18 LUFS-M；−3 dBTP | 各語系等階成對、讀詞與重音對時欄。 |
| 連擊詞與特殊稱讚 | 0.7–1.6 → 2.1 s | −18 LUFS-M；−3 dBTP | 一般、跨關、困難詞庫分開，可中止字尾點。 |
| 全清、過關、失敗、結算 | 1.5–5.8 → 6 s | −19 LUFS-I（短檔 −20 LUFS-M）；−2 dBTP | 首拍、結果重音、離頁淡退點。 |
| 慶祝貓演出 | 2.6–6.2 → 6.5 s | −19 LUFS-I；−2 dBTP | 每個動作交共同畫面標記與個別重音。 |
| 排行收集、計數、換位 | 0.7–2.4 → 2.6 s | −21 LUFS-M；−4 dBTP | 三階收集、升、降、持平靜音規則。 |
| 段位／徽章 | 進度 0.45–1.0 s；新段與徽章 → 3.6 s | −19 LUFS-M；−3 dBTP | 長／短進度、真正升段、章面亮相。 |
| 排行寶箱 | 出現約 1 s；開蓋 → 2.4 s | −21 LUFS-M；−3 dBTP | 分開「看見箱」與「打開箱」兩個檔。 |
| 首頁伴貓 | 1.3–3.3 → 3.5 s | −24 LUFS-M；−5 dBTP | 待機可省，主動互動與進食提供各自停止點。 |
| UI 點按／彈窗 | 0.08–0.28 → 0.30 s | −25 LUFS-M；−6 dBTP | 輕點、開卡；關閉可只用點音。 |
| BGM 與環境分軌 | 64–96 → 每圈 120 s | 思考型主曲 −23、街機／派對主曲 −18、環境 −30 LUFS-I；−3 dBTP | 完整曲、相位對齊分軌與精確循環點；三圈無爆音。 |

### 音效師交付清單範本

每一列是一個「事件 × 變體 × 語系」。無循環或無觸覺的欄位填「無」；尚未在真機核聽的欄位填「待驗」。下列是移植範例，其數值只在標明【APK 量測】處取用原素材。

| 機制／事件／檔名 | 版本、語系／路由 | WAV 母帶／引擎檔，取樣率、聲道 | 總長／有效段／重音／循環點 | 響度、峰值、增益 | 觸發、限頻、觸覺／驗收 |
|---|---|---|---|---|---|
| D2／收第一尾魚／sfx_rank_fish_collect_01_v01 | v01、無語言／SFX | WAV＋Ogg／48 kHz mono【建議】 | 原作參考 0.87 s／0.80 s／半峰 370 ms【APK 量測】；新檔標實際重音樣點／無循環 | 原作 −15.5 dBFS 峰、−34.5 dBFS RMS；新檔 LUFS-M、dBTP 待量；入場 −5 dB【建議】 | 棋盤首段每 83 ms 起飛，首魚抵側槽觸發一次 RANK_COLLECTOR_FLY；榜內約每 67 ms 起飛，計數事件的觸感每批合併一次【建議】／待驗 |
| ［機制］／［事件］／［檔名］ | ［版號、語系、變體］／［匯流排］ | ［兩個檔路徑、格式、Hz、位深、聲道］ | ［秒、有效段、重音樣點、loop-in/out 或無］ | ［LUFS-I/M、dBTP、dBFS RMS、播放增益］ | ［狀態條件、取消點、複音上限、觸覺、目標機種／結果］ |

### 驗收方式

| 真機情境【建議】 | 操作與通過條件 |
|---|---|
| 耳機、一般音量 | 慢點、連畫、錯一次、再連擊。能閉眼區分筆記／取消／錯放；同一有效手勢只出一個主接觸音；對照錄屏的輸入幀與波形起音。以 60 fps 為目標時，預載短音的程式排程在可見狀態變更的同幀或次幀；實測另記裝置輸出延遲。 |
| 手機單喇叭、低音量 | 在約 15–25% 媒體音量、固定聆聽距離核對 UI 和失敗音仍分得開；語音不被 BGM 蓋住。單聲道播放時，入帳／錯誤的重音保持清楚。 |
| 裝置靜音、系統勿擾與遊戲開關 | 實測 iOS 靜音／Android 媒體音量零與通知勿擾，各記平台設定。四開關逐一關閉、再全關；已關閉的遊戲音與待播音均保持靜音，其他獨立回饋依各自設定運作。全關時可以看懂扣命、收魚、排行與續命選項。系統通知依使用者的通知權限及系統聲音政策。 |
| 振幅可控／只支援開關／無馬達 | 各試一次拖曳筆記、連擊和扣命。短單拍與中拍可區分；關震動、切背景和略過演出均不補震。若有藍牙耳機另記音訊延遲，觸覺仍跟隨有效畫面事件。 |
| 結算快轉與廣告 | 在魚起飛、徽章半亮、禮盒開蓋時點繼續；重複廣告回呼、取消觀看、切背景再回。各驗一次 BGM 原開與原關；無舊頁尾音、無重複發獎，尚有其他暫停原因時不恢復音樂。 |
| 高頻與 H5 首玩 | 連續 10 秒每秒送入 10 次發射及同波多個命中；記錄 SFX／Master 與馬達峰值，自己的發射、入帳及危險提示可辨。iPhone Safari 與低階 Android 分別試冷啟動、拒絕自動播放、格式備援、慢網首局及背景恢復；回前景只播仍有效的事件。 |
| 循環與壓力 | 每首 BGM 連播三圈，再測困難／節慶互切。快速 10 次畫叉後清區、升位、切頁；紀錄最大複音數、最大 dBTP、是否有斷音、爆音或截去語音關鍵字。交付單填裝置、耳機／喇叭、音量、素材版本、重現步驟與通過／待調。 |

<a id="audio-review-log"></a>

## 修訂紀錄

依[Gemini 音效審查](./review_audio_by_gemini.md)的 32 個編號各計一次。**採納 30 條、不採納 2 條**。第 1、5 條指出的時間問題成立，但按原案將聲音綁在指定毫秒會排錯，因此列為「不採納原排程」，並在正文給出實際回呼。其餘條目採納主要修訂；個別引證或推測需要更正的地方寫在同一列。表後四項是另外列出的待確認事項，不計入 32 條。主持人的編號、倫理與 F5 層序依[修訂任務](./task_fix_audio.md)及[新版分鏡](./motion-fx-spec.md)統一。

【APK】核對使用 Meowdoku 1.27.0 的同版 XAPK／assetPackInstallTime.apk。正文的「原行」指原包 GDSC 符記的腳本行號；連結指向工作區可讀索引。影片秒數來自兩組既有錄影描述，截圖用於核對畫面。

| 審查編號 | 決定 | 修訂位置 | 核對結果與理由 |
|---:|---|---|---|
| 1 | 不採納原排程，已核正 | A1、UI 計數器 | 抽格不能拿來排音。原案少算加分字出場後 800 ms 的等待。以加分字為零，約 +1370 ms 抵達、+1720 ms 滾定；只有以起飛為零才是 +570／+920 ms。 [飛星](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/game/view/combo_feedback_view.gdc.txt)、[起飛排程](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/game/view/base_game_page.gdc.txt) |
| 2 | 採納 | D2、排行音檔 | 盤面與榜內都用收魚 1→2→3，超出三尾沿用第三檔；標出首段收集觸感、倍率實際升檔音及榜內群飛／滾數的各自掛點。 [收魚](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/game/view/game_page.gdc.txt)、[倍率與起飛](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/view/rank_activity_change_page_v2.gdc.txt) |
| 3 | 採納 | E4、伴貓家族 | 分為點貓、點餵食與自動待機三路；洗臉屬待機，吃食屬餵食。節慶錄影只用來定位可見動作。 [伴貓](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/home/view/home_companion_cat.gdc.txt) |
| 4 | 採納 | C4、慶祝貓家族 | G1 依剩 1／2／3 命選勝音；長度 2.89／3.87／5.21 s，RMS 與重心也逐檔上升。其他分組另按所選動作配聲。 [勝音分組](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/pass_anim_cat_config.gdc.txt) |
| 5 | 不採納原排程，已核正 | F5、D2 | 兩節共用末貓 3.2 s 的影片基準。+4300 ms 是原片首見倍率，+5400 ms 是首見榜內魚群；原案把後者當計數音啟動點。實作跟第二段起飛回呼與 Count2 分別派音。 [榜內動畫與計數](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/view/rank_activity_change_page_v2.gdc.txt) |
| 6 | 採納 | 第一部分 | 共用 UIHelper 與寬膠囊移植曲線分列。勝利頁原行 377–378 綁的是 BankBtn 與 replay_btn；NextBtn 的 GenericButton 動畫不據此宣稱使用該 helper。 [勝利頁](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/result/view/game_win_page.gdc.txt)、[標籤鈕](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/ui/widget/btn_with_tag.gdc.txt)、[按壓曲線](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/ui/ui_helper.gdc.txt) |
| 7 | 採納 | A1、A6、第五部分 | 把放貓的中等脆震和筆記、錯放拆開，15–30 ms 是新作可調值。原作事件級別與實際體感分列。 [盤面](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/gameplay/view/board_view.gdc.txt)、[震動表](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/common/vibrate_manager.gdc.txt) |
| 8 | 採納 | A2、A6 | 和落子重合時預留瞬態，建議詞卡語音延後 80–150 ms；原作 mark_cat 的量測半峰 24 ms。 [詞卡](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/game/view/combo_feedback_view.gdc.txt) |
| 9 | 採納 | B4 | 同題重試只給一次確認；安撫字出現時保持安靜。 [開場短句](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/game/view/start_toast_text_pool.gdc.txt) |
| 10 | 採納 | B5、UI 道具 | 原因卡有輕開窗音，Apply 的排除步用 use_hint，實際落貓步優先用 mark_cat，兩者互斥。 [提示畫面](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/game/view/hint_overlay.gdc.txt) |
| 11 | 採納 | C1、G2 | 一般展盤及背景選題的新作預設無震。原作 BOARD_INTRO 的配置與移植預設分開。 [裝置與事件條件](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/common/vibrate_manager.gdc.txt) |
| 12 | 採納 | C2 | 關型分組從 21 級起選開場主音；獨立描金有自己的完成回呼，短掃音及末筆輕震是移植選項。 [關音分組](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/game_start_se_config.gdc.txt) |
| 13 | 採納 | C3、C4、C6、C7 | 徽章出場音與數字就位觸感分拍；勝利取伸展／所選動作重音；首鼠探頭短音、末叉輕震；金魚匯齊中震一次。量測半峰不能代替演出接觸幀。 [徽章](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/result/view/landmark_badge_page.gdc.txt)、[勝利頁](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/result/view/game_win_page.gdc.txt) |
| 14 | 採納 | C5、D4、E1、E2、E4 | 補爪印全段預設 1700 ms、吸附刻度、點球撥弦、補簽成功與放棄的分流；日挑計時安靜，伴貓落地可用摩擦音、點貓無震。長連勝可替換預製章音。 [爪印](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/game/view/streak_open_popup.gdc.txt)、[輪播](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/view/other/rank_tier_carousel.gdc.txt) |
| 15 | 採納 | E5 | 歡迎影片從首幀前就遵守靜音；純靜態卡片才配開窗音。是否有可聽的影片原音保留待驗。 [影片頁](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/comeback/view/comeback_welcome_page.gdc.txt) |
| 16 | 採納 | F5、E3 | 第 1 關首勝先打卡再進勝利頁。活動達標時，禮盒覆蓋已顯示的勝利頁，Collect 回原頁；第 69／99／139 關可核對。 [第 69 關開箱](../evidence/Meowdoku測試/run_gpt/videos/Harvest69.mp4)、[第 99 關領取](../evidence/Meowdoku測試/run_gpt/videos/Collect99.mp4) |
| 17 | 採納 | B4、D4、F2 | 依主持人口徑，安撫框架 B4 🟡、本機假數字 D6 🔴、段位獎勵 D4 🟡、激勵廣告 F2 🟡。D4 補入扣星告知與回線核發。 [段位規則](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/core/rank_tier_rules.gdc.txt) |
| 18 | 採納 | D4 | 有箱進場 +2500 ms 發音、+2880 ms 震動；按 Collect 即播開箱音，+883.4 ms 通知，+950 ms 開箱觸感。單段加星 ≤10 用短版，超過用長版。 [排行寶箱](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/view/rank_gift_cell.gdc.txt)、[段位結算](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/view/rank_tier_settlement_page.gdc.txt) |
| 19 | 採納 | A1、A2、A3、B2、C4、F5 | 補六檔與 s14／s15 的適用分支。普通拍手／吹號由手勢決定；Genius! 另走人聲；全盤重播才播 all_cleared。pass_page_settle 只證明已登錄，將收束掛點標為建議。 [聲控](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt)、[手勢](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/game/view/base_game_page.gdc.txt)、[特殊稱讚](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/game/view/genius_mark_feedback_view.gdc.txt) |
| 20 | 採納 | A6、B1、B3、第五部分 | 列 MARK_WRONG_LOW／LEVEL_FAIL_LOW 及減壓分組。沒有據此增加兩個量測檔，降低 3–6 dB 是新作混音值。 [減壓組](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/wrong_cat_effect_config.gdc.txt)、[聲控](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt) |
| 21 | 採納 | 第五部分 | 補五種連擊震動分組、原包多段波形與新作 150–300 ms 蓄力範例；單段脈寬、振幅與總波形時間分開。 [蓄力波形](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/common/vibrate_manager.gdc.txt)、[連擊震動](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/vibrate_combo_config.gdc.txt) |
| 22 | 採納 | 第一部分、A1 | Score 抵達時放大至 1.2 倍用 100 ms、回復用 200 ms，預設滾數 350 ms；1.06 倍可作減少動態選項。 [飛分](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/game/view/combo_feedback_view.gdc.txt)、[滾數](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/ui/extensions/rolling_number.gdc.txt) |
| 23 | 採納 | E1、E2、E3、F2、F3 | 補打卡首擊／亮格／繼續、日挑勝敗及按鈕、活動首見介紹、補發查核與 Collect、VIP 每日禮及插頁置換。30 秒是後台查核基準；STREAK_LIGHT_UP 僅登錄的部分另標。 [補發卡](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/result/view/ad_reward_restored_page.gdc.txt)、[每日禮](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/purchase/view/vip_daily_gift_flow.gdc.txt)、[活動首見](../evidence/Meowdoku測試/run_gpt/videos/HarvestIntro51.mp4) |
| 24 | 採納 | B5、X1–X6 | Locate 直接白光揭貓；Undo／Heal 只為實際恢復的狀態給一次確認。花紋、微評價、手勢保護、道具直給及目標槽重排採主持人編號。 [定位](../evidence/Meowdoku測試/run_gemini/videos/05_prop_locate_L15.mp4)、[復原](../evidence/Meowdoku測試/run_gpt/videos/UndoAndError31.mp4) |
| 25 | 採納 | C3、C4 | 徽章頁 Continue 延遲 1867 ms 後淡入 333 ms；速通卡約 +630 ms 顯示，+1900 ms 起滾數 700 ms。第 29 關截圖證實卡面內容；里程碑寶箱借聲保留為建議。 [徽章](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/result/view/landmark_badge_page.gdc.txt)、[獎金卡](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/result/view/other/score_bonus_panel.gdc.txt)、[卡面](../evidence/Meowdoku測試/run_gemini/shots/L29_winpage.png) |
| 26 | 採納 | 第五部分 | 按玩法分低頻與高頻聲部預算及同類限頻；同波合批保留首擊、末筆入帳及危險聲。新作可對無語義短音輕微變調，人聲階梯沿用預製版本。 [共通任務](brief_common.md) |
| 27 | 採納 | 第六部分 | 補 AAC／MP3 備援、首個有效手勢開聲、核心短音首包與按需載入。WebKit 已支援部分新版平台的 Ogg Vorbis，依播放及解碼能力選檔。 [WebKit 格式](https://webkit.org/blog/16574/webkit-features-in-safari-18-4/#media) |
| 28 | 採納 | 第二、五、六部分 | 思考型可從關閉或較安靜主曲開始；高頻遊戲可從開啟及 −22～−18 LUFS-I 開始，重要警告或語音暫降 4–6 dB。回訪讀取玩家偏好。 [研究組設定](../evidence/Meowdoku測試/run_gemini/shots/SETTINGS_02.png) |
| 29 | 採納 | B2 | 即時玩法首次進入殘血時播 1–2 拍、400–600 ms 的警戒音，配一輪外框亮光；回合益智仍可靜音讀字。 [一命警告畫面](../evidence/Meowdoku測試/run_gemini/videos/07_out_of_fishes_L16.mp4) |
| 30 | 採納 | 第五、六部分 | 持續連射選首發、暴擊、重點擊殺或蓄滿；預設每秒最多 2 拍、上限 3 拍，並納入 10 秒真機壓力測試。 [觸覺實作](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/common/vibrate_manager.gdc.txt) |
| 31 | 採納 | F3 | 原包列年項比較價 363.99 美元與方案價 69.99 美元，只證配置，未證曾按原價販售。推介用中性開窗聲，只有確認權益才發成功音。 [價格配置](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/purchase/purchase_define.gdc.txt) |
| 32 | 採納 | F4、X3 | 商店評分直接交給原生 API。遊戲內單關意見獨立處理；審查所提的自製前置卡不接在商店評分前，空星也不作分流。 [原生評分管理器](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/common/in_app_review_manager.gdc.txt)、[Google Play 說明](https://developer.android.com/guide/playcore/in-app-review#when-to-request)、[Apple 5.6.1](https://developer.apple.com/app-store/review/guidelines/#app-store-reviews) |

### 審查另列的四項待確認

| 項目 | 本次能確認的部分 | 仍需如何驗證 |
|---|---|---|
| 1　六首 BGM 的循環與實聽 | 【APK】六個主資源均未寫入非零 loop_offset 或非零 beat_count；聲控原行 821–822 開啟 loop。依引擎預設，播至串流結尾後從 0 秒循環。量表列出的總長精度為 0.01 秒。[聲控](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt)、[Godot 循環屬性](https://docs.godotengine.org/en/stable/classes/class_audiostreamoggvorbis.html)、[音檔量測](./audio_measure.md) | 兩組模擬器無可核聽的遊戲輸出。三圈銜接、環境與鋼琴的實際聽感、成品 LUFS、耳機與單喇叭低音量辨識度，依第六部分在真機核聽、另量。 |
| 2　52 個觸覺位置與 Android／iOS 體感 | 【APK】52 是事件位置數，8 是強度級數；第五部分列了 RAM 門檻含等號、三個核心事件的實際映射及 _charge 的建立與使用狀態。[觸覺表](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/common/vibrate_manager.gdc.txt) | 需在支援與不支援振幅控制的 Android、具原生觸覺的 iPhone 上驗證手感與系統靜音行為。程式送出的振幅值無法取代此項。 |
| 3　複音、預熱與 BGM 暫停清單 | 【APK】已從同版原包還原：逐事件複音見第五部分，預熱只含 MARK_X、MARK_CAT；17 個事件的 BGM 白名單、非橫幅廣告與逐原因恢復見第二部分。聲控 GDSC 的 SHA-256 為 `d6800fb29242b6be6cb0b994e6005fcf86f12af3b2e663ee1fba85f7289580d2`。[聲控索引](../evidence/Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt) | 原包逐事件參數已確認；新作全局聲部上限與語音壓樂值仍依裝置實測決定。 |
| 4　兩對六項量測相同的素材 | 【APK】直接比對同版 assetPackInstallTime.apk 中四個 .oggvorbisstr 的解壓位元組。兩對均僅兩個 local:// 內嵌資源識別碼不同；從位移 474 的首個 Vorbis 識別封包至檔尾，組內逐位元相同。board_enter_special／board_enter_super_hard 該區段的 SHA-256 為 `933807d79a002c00b951fb8e5cd1ed5ae13139c399456ff1000fce4ea3062132`，btn_click_2／combo_encourage 為 `6b5360f23d20dfe871874ba10e8dee36f3e79ffabe9e6a0688e861338ccc9a18`。[APK 索引](../evidence/Meowdoku測試/analysis/index.txt)、[量測](./audio_measure.md) | 封裝完整檔雜湊各不相同，組內的音訊封包內容已核實相同。執行時實際增益、路由及觸發時機仍以事件為準。 |
