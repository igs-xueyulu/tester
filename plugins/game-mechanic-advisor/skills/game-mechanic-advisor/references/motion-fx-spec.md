# 遊戲機制的動態與特效呈現規格

本規格供企劃、美術、動畫、音效與程式共同使用。A1～G2 沿用機制目錄的 37 個編號。先找到事件與玩家必須讀懂的結果，再選演出的時間、圖層和強度。以放貓為例，玩家應能沿著「哪一格放對 → 得幾分 → 加到哪裡」讀完一次操作。套到三消可以把格心換成消除群中心，套到卡牌可以換成出牌槽；目的地都應是實際更新的計數器。【建議】

**分鏡讀法**　【實測】來自 Meowdoku 1.27.0 的截圖或既有錄影索引。影片秒數從片頭起算，只保證取樣時已見該畫面。分鏡表若用相對時間，起點是該節所寫的觸發或玩家下一次確認。截圖只能核對外觀。【APK】指出拆包設定、節點或識別字；腳本文字未還原語法順序，未能對應的常數不拿來指定某一幀。【建議】是可直接打樣的值，包括尺寸、緩動、混合模式、粒子量、觸感與降級行為。表格的來源標記適用於該列，段落的標記適用於該段。實測動作若搭配建議曲線，兩者分別標示。素材路徑一律從研究資料夾根目錄起算。時間記為 ms，原片定位記為 s。

**製作單位**　【建議】下文以「格寬」指一個可互動格的實際寬度，以「螢幕寬」指扣除安全區後的介面寬度。無格子的玩法改用被命中物件或卡牌短邊。透明度 0～1；普通透明混合用於實體碎片、字與遮罩，加色混合只用於小面積光點。所有飄字與飛行分身預設穿透點擊；可操作面與演出共用同一份已確認的結果。

**章節導覽**　[A 操作回饋](#group-a) · [B 錯誤、失敗與挫折管理](#group-b) · [C 進度、節奏與儀式感](#group-c) · [D 排行與社交](#group-d) · [E 留存](#group-e) · [F 商業化](#group-f) · [G 營運與調校](#group-g) · [建議新增](#extra-patterns) · [Royal Match（RM1～RM19）](#part-3-royal-match) · [Amaze Go（AG1～AG11）](#part-4-amazego) · [拆毛線（YN1～YN16）](#part-5-yarn) · [Sort Streak（SS1～SS21）](#part-6-sortstreak) · [修訂紀錄](#review-log)

研究依據可從[合併報告](Meowdoku測試/最終報告.md)、[GPT 逐段影片索引](Meowdoku測試/run_gpt/videos/videos.md)與[Gemini 逐段影片索引](Meowdoku測試/run_gemini/videos/videos.md)進入。影片、截圖及拆包文字索引均附連結。若結論取決於欄位賦值、比較運算子或執行順序，以下另列同版原始 APK 腳本的行號；查核方式見檔尾修訂紀錄。

## 第一部分　共通語彙

**製作單位對照表**　【建議】把「落點」換成玩家剛操作或命中的物件，把「目的地」換成這筆結果實際改變的 HUD。下表的百分比以扣除安全區後的螢幕寬計算。

| 遊戲類型 | 特效的尺寸、起點與終點 | 遇到多目標或限時局時怎麼演 |
|---|---|---|
| 格盤／三消 | 以一格寬為單位。單格由格心起飛，整串消除由群中心起飛，終點是分數或任務槽。 | 同一連鎖批次保留一個中心爆點，其他格先呈現消除結果。批次間隔及碎片上限見 A1。 |
| 卡牌 | 以卡牌短邊為單位。由實際出牌區、棄牌堆或受擊卡的中心，飛到該角色的生命或該方的資源欄。 | 一次結算多張牌時先標示作用順序，只讓當前一張的數值飛行。手牌和可回應按鈕保持可點。 |
| 捕魚與動作 | 以命中當幀的目標包圍盒短邊為單位。魚群密集或物件過大時，以螢幕寬的 5～8% 作基準。爆點留在命中處，分數飛向該玩家自己的欄位。 | 同波清空可亮一次波次標記，讓準星、敵人預警和閃避區保持可讀。殘血警告走 HUD，不中斷移動。 |
| 派對 H5 | 以玩家自己的頭像或答題按鈕短邊為單位；多人同屏時，以個人面板為座標範圍。落點和得分終點都帶同一個玩家識別。 | 同回合多人得分可在各自面板合計一次。單局少於 60 秒時，難度與連勝共用一次開場，總時長最多 1,500 ms；重試直接回到可操作畫面。 |

### 1. 時間尺度

| 尺度 | 建議播放時間 | 玩家該讀到什麼 | Meowdoku 對照 |
|---|---|---|---|
| 瞬間回饋 | 【建議】0～120 ms；收到有效輸入的下一個畫格先改狀態 | 手指落點、標記有無、扣到哪一格。後續粒子可以繼續，下一次有效輸入立即受理 | 【實測】錯放取樣已同見錯格與碎魚，兩者先後幀未確認。[Gemini · 06_wrong_place_L15.mp4](Meowdoku測試/run_gemini/videos/06_wrong_place_L15.mp4) 1.3s |
| 短演出 | 【建議】超過 120～450 ms | 看清圖示彈起、開關切換、面板淡入；到位後不再晃動 | 【APK】老鼠教學遮罩淡入 200 ms、淡出 150 ms；開放點擊的 500 ms 是另一個計時。[mouse_tutorial_overlay.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/mouse_tutorial_overlay.gdc.txt) |
| 中演出 | 【建議】超過 450～1,200 ms | 能追一段移動或讀一個詞，例如飛分、落地回彈或連擊。飛行時已可操作盤面 | 【實測】定位道具從白光到就位約 800 ms。[Gemini · 05_prop_locate_L15.mp4](Meowdoku測試/run_gemini/videos/05_prop_locate_L15.mp4) 1.0～1.8s |
| 長演出 | 【建議】超過 1,200～4,000 ms 為一個段落；超過便拆段，進場後可點到底或接續 | 看懂起因、換算、結果，例如排行入帳或里程碑；讀字、比較、領取的停留由玩家決定 | 【實測】里程碑從顯示空徽章到 Continue 全亮約 2,240 ms。[GPT · Milestone100.mp4](Meowdoku測試/run_gpt/videos/Milestone100.mp4) 1.48～3.72s |

【建議】用「最後一筆輸入」「獎品已入帳」「按下確認」分別啟動時間軸。面板停留多久、廣告服務回呼多久、存檔多久都按事件推進。不可把影片裡操作者閱讀兩秒，當成按鈕必須鎖兩秒。

### 2. 強度、覆蓋範圍與輸入

| 強度 | 一次覆蓋範圍 | 能否擋操作 | 同時上限與超額處理 |
|---|---|---|---|
| 弱 | 單格、單按鈕；光暈至多延伸半格 | 不攔截 | 最多 4 處；同一格新事件更新狀態並覆用上一組粒子。【建議】 |
| 中 | 一條列、單一浮字帶，或落點到一個 HUD 目標；飛線可跨屏，實際遮蓋面積控制在盤面 1/3 內 | 不攔截 | 最多 2 組；同類飛物同目的地可合批，保留正確末值。【建議】 |
| 強 | 約 1/3～2/3 盤面、中央橫幅或面板；後方仍有空間辨認情境 | 文字橫幅穿透。需要玩家選擇的面板只讓當前面板接收輸入 | 1 組；收起同區裝飾，弱回饋可留在面板以外。【建議】 |
| 全螢幕 | 遮罩覆蓋整個安全區，有一個主角與一組可讀結果 | 可封鎖後景；確認、關閉及合法的略過入口留在前景 | 1 個具有輸入焦點的畫面。新事件入列，離開時將焦點交回發起它的按鈕或下一個目的地。【建議】 |

### 3. 圖層順序與命中區

| 由下至上 | 放什麼 | 合成與輸入 |
|---|---|---|
| 0　盤面 | 底色、分區圖紋、棋子、永久筆記與錯誤痕跡 | 狀態更新完成便可重畫。點擊由盤面處理。【建議】 |
| 10　格子特效 | 碎塊、格框、光點、揭示動畫 | 以格心定位；可少量越過盤框，進入 HUD、道具或安全區前裁掉。【建議】 |
| 20　浮字 | 格旁加分、Clear、短距離飛分 | 投影到介面座標；多位數先量字寬，邊格向盤內移。飛分尾端停在目標字後方。【建議】 |
| 30　HUD | 總分、生命、角色進度槽、工具列 | 字與數量永遠在飛線前；落點星光只包住外緣。【建議】 |
| 40　橫幅 | 連擊詞、難度提示、排行彈幕 | 預留上方詞帶與盤中提示帶；裝飾穿透點擊。【建議】 |
| 50　遮罩 | 暗幕、教學挖孔、需要聚焦的背景 | 明確指定可操作區。教學只放行高亮目標；按下與放開的觸控皆由同一層消耗。【建議】 |
| 60　彈窗 | 說明、補償、道具確認、系統設定的遊戲內面板 | 焦點留在卡內；關閉會復原先前焦點。【建議】 |
| 70　全螢幕慶祝 | 勝利角色、徽章、放射光、彩屑、下一關 | 其內再分「背光 → 主角 → 文案與控制」。獎品若覆蓋此頁，在此畫面內另開前景遮罩與領取卡，暫停底下按鈕。【建議】 |
| 系統視窗 | 作業系統的權限、評分、商店或廣告 SDK 原生介面 | 由系統管理層級；遊戲交出焦點並暫停輸入，回呼後恢復。【建議】 |

【實測】勝利頁上再開禮盒可見於 [GPT · Harvest69.mp4](Meowdoku測試/run_gpt/videos/Harvest69.mp4) 2.52～6.31s；通知權限關閉後回原載入畫面見 [GPT · Notify41.mp4](Meowdoku測試/run_gpt/videos/Notify41.mp4) 0～1.44s。【APK】里程碑寶箱另有背光、箱身和標題節點，等待 1,650 ms、淡出 250 ms。這兩個常數只適用該寶箱元件。[landmark_chest_intro_cell.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/award/view/landmark_chest_intro_cell.gdc.txt)

### 4. 緩動曲線

| 動作 | 製作曲線與數值（均為【建議】） | 驗收畫面 |
|---|---|---|
| 彈出／放正確 | 縮放 0.80 → 1.06 → 1.00，160～240 ms；用 easeOutBack，峰值限制在最終尺寸的 104～108%。也可用三個關鍵幀鎖定峰值 | 輪廓清楚、只回彈一次；鄰格仍可選 |
| 落下／著地 | 前 65% 用 easeInQuad 向下 0.3～0.6 個角色高度；末段用 easeOutCubic，接觸時壓扁至縱向 0.94、橫向 1.04，再回 1.00 | 腳底錨點固定，落地之後文字才承接視線 |
| 飛行／入帳 | 二次貝茲路徑，中段控制點偏離直線約路程的 12～20%；時間用 easeInOutSine，末段 20% 收短拖尾。連發間隔 45～80 ms | 剛離開時看得見來源，抵達時看得見目標；轉向、換版型時重抓目標座標 |
| 數字滾動 | 從目前顯示值插到最新確定值，180～360 ms、easeOutQuad；加分單調遞增、扣分單調遞減，末幀寫入確切整數 | 連續入帳不倒跳，千分位或位數改變時總分欄不偏移 |
| 淡入／淡出 | 字與遮罩以透明度分開控制；入場 140～220 ms、easeOutQuad，退場 100～160 ms、easeInQuad。圖示交叉淡化用線性透明度 | 暗幕不先黑閃，退出後沒有透明面板吃掉下一次點擊 |

### 5. 色彩語意

以下色碼用於新作打樣，並未對原作像素取色。顏色只負責加強訊息；物件形狀、符號與文字須能獨立傳達結果。【建議】

| 語意 | 可核對的 Meowdoku 畫面 | 新作色彩與第二辨識線索【建議】 |
|---|---|---|
| 正確 | 【實測】同格色碎塊、橘色白邊加分、金色飛星；正確動作保留原分區底色。[GPT · L03_clear_00.png](Meowdoku測試/run_gpt/shots/L03_clear_00.png) | 格色維持，金黃光點 `#FFD45C` 配「＋」和指向分數的動線 |
| 錯誤 | 【實測】整格橘紅、白叉，之後白碎心與常駐橘叉。[GPT · L01_wrong_00.png](Meowdoku測試/run_gpt/shots/L01_wrong_00.png)、[Gemini · 06_wrong_place_L15.mp4](Meowdoku測試/run_gemini/videos/06_wrong_place_L15.mp4) 1.3～2.5s | 朱紅 `#BE412B`＋裂紋／粗叉；筆記另用白色細叉與深底線 |
| 獎勵 | 【實測】勝利貓背後金光、白金標題，徽章外緣與皇冠為金色。[GPT · R31_win.png](Meowdoku測試/run_gpt/shots/R31_win.png)、[Gemini · L20_winpage.png](Meowdoku測試/run_gemini/shots/L20_winpage.png) | 金黃 `#F6BF36`＋獎品剪影、實得數量；加色光不蓋文字 |
| 稀有／限定 | 【實測】限時造型亮相時有紫色緞帶、Trial、24:00；里程碑另用紅金或青綠金等底色。[GPT · Harvest99.mp4](Meowdoku測試/run_gpt/videos/Harvest99.mp4) 5.30～6.05s、[GPT · R100_win.png](Meowdoku測試/run_gpt/shots/R100_win.png) | 可用紫羅蘭 `#7950AA`＋緞帶；寫出「試用」與有效時間，常駐獎品另用實心章 |
| 困難 | 【實測】Hard 以紅色配火焰，Super Hard 的盤中標題為亮紫紅，統計數字為黃字。[GPT · Entry40.mp4](Meowdoku測試/run_gpt/videos/Entry40.mp4) 2.1～5.0s、[GPT · R75_board.png](Meowdoku測試/run_gpt/shots/R75_board.png) | 深紅 `#AE3542`／紫 `#803E99` 搭火焰及「困難／超難」全稱 |
| 社交 | 【實測】粉紅心、奶油色爪框、綠色在線膠囊都能在同頁看見。[GPT · R13_rank.png](Meowdoku測試/run_gpt/shots/R13_rank.png) | 珊瑚粉 `#D24C73`＋心形表達回應；經驗證的在線狀態配綠點與文字。模擬對手用中性色「電腦對手」，詳 D1、D5 |

### 6. 文字特效樣式

| 種類 | 字重、大小、描邊與陰影【建議】 | 位置與出退場【建議】 | 原作對照 |
|---|---|---|---|
| 加分字 | 圓黑體 800；字高 0.34～0.46 格，白邊約字高 7%，深褐軟影向下 4% | 格旁向上 0.35 格，停一拍後淡出；邊格翻到內側；長數字不壓住貓眼或手指 | 【實測】橘字白邊 `+1013` 位於最後一隻貓上方。[GPT · L03_clear_00.png](Meowdoku測試/run_gpt/shots/L03_clear_00.png) |
| 連擊詞 | 800～900；螢幕寬 5.5～7%，明亮字面、白描邊約字高 6%、短深色陰影 | 放在進度槽上方，縮放 0.88 → 1.04 → 1.00；下一詞取代前一詞；依字寬選一行或短譯 | 【實測】Perfect 與 Clear 分處兩帶；Nice、Excellent、Amazing 會換字色。[GPT · L03_clear_00.png](Meowdoku測試/run_gpt/shots/L03_clear_00.png)、[Gemini · 01_place_combo_L14.mp4](Meowdoku測試/run_gemini/videos/01_place_combo_L14.mp4) 1.1～6.5s |
| 勝利大標 | 圓黑體 900；螢幕寬 8～12%，白或奶油白字芯、金橘描邊約字高 7%、褐色硬影向下 5% | 上方中央單行，角色就位時放大收穩；短句另排在角色與下一關之間，最多兩行 | 【實測】Got It 位於拇指貓上方，短句與按鈕分置。[GPT · R31_win.png](Meowdoku測試/run_gpt/shots/R31_win.png)、[GPT · Victory31.mp4](Meowdoku測試/run_gpt/videos/Victory31.mp4) 1.2～2.2s |
| 橫幅文案 | 600～700；內文螢幕寬 4～5%，重點字 750～800；白字配深色半透明底，強調字用淡黃；底夠深便移除描邊與陰影 | 盤中帶狀區，淡入或位移不超過 0.3 格；兩行置中並保留左右內距，操作時可提前收起 | 【實測】難度名稱、說明、醒目數字可辨讀；原作比較百分比的來源問題見 D6。[GPT · R75_board.png](Meowdoku測試/run_gpt/shots/R75_board.png) |

### 7. 讓位、合併與排隊

| 同時觸發 | 顯示決策與證據 |
|---|---|
| 同一格同時得分、連擊、Clear | 【實測】三者可同幀，格上加分、格下 Clear、盤上連擊各有位置。[GPT · L03_clear_00.png](Meowdoku測試/run_gpt/shots/L03_clear_00.png)。【APK】ComboFeedbackView 有安全寬度、得分階段暫存與 `_retract_clear_when_crowded`。[combo_feedback_view.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/combo_feedback_view.gdc.txt)。【建議】以兩段字的實際包圍框測重疊；先挪格旁字，再縮短或收掉 Clear，保留分數與永久盤態；進度列有教學文字時，連擊詞可省略一次。 |
| 一串落子各自加分 | 【建議】每格立即顯示結果；約 120 ms 內飛往同一 HUD 的軌跡可共用一束。後續事件抵達便以目前顯示值追到最新總分；音效只讓最後一次收分尾音完整播完。 |
| 錯放、殘血警告、勝敗或教學相撞 | 【建議】先畫出落點與生命末值，再交給有待決策的遮罩。失敗／退出移除舊局浮字與手勢，結算後不再彈出上一局的教學；同一時刻只有一個焦點。 |
| 勝利、排行、徽章、活動禮盒相接 | 【實測】末貓與收魚 → 符合條件的步數短評 → 排行 → 點繼續 → 符合條件的徽章 → 一般勝利。活動達標的第 69 關是勝利鈕先可見，禮盒再覆其上。[GPT · Rank100.mp4](Meowdoku測試/run_gpt/videos/Rank100.mp4) 2.49～8.39s、[GPT · Milestone100.mp4](Meowdoku測試/run_gpt/videos/Milestone100.mp4) 0.71～3.72s、[GPT · Entry101.mp4](Meowdoku測試/run_gpt/videos/Entry101.mp4) 0.91～3.10s、[GPT · Harvest69.mp4](Meowdoku測試/run_gpt/videos/Harvest69.mp4) 2.52～6.31s。【建議】禮盒閉合後復原同張勝利卡；可跳過飛行，但已發的獎只顯示一次。 |
| 重返首頁有多張彈窗 | 【APK】帳號刪除 20001、登入結果 19999；VIP 每日禮 10013、排行領獎 10012、頭像框 10011、換組說明 10010、漏獎補發 10009、開榜 10008。優先序分屬首頁腳本與設定。[home_page.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/home/view/home_page.gdc.txt)、[dialog_priority_strategy.json.txt](Meowdoku測試/analysis/text/assets/assets/cfg/dialog_priority_strategy.json.txt)。【建議】同優先序依抵達時間；顯示前檢查是否仍有效，依事件識別碼去重。關閉上一張與收到確認回呼後再取下一張。 |

### 8. 音效與震動配對總表

【實測】設定頁有背景音樂、音效、人聲、震動四個獨立開關，截到的狀態為關／開／開／開。[Gemini · SETTINGS_02.png](Meowdoku測試/run_gemini/shots/SETTINGS_02.png)。【APK】下表大寫名稱均來自聲音或震動管理器；兩組模擬器無法驗證實際音色、音量或振幅。表中音色描述、觸發點與強度是【建議】的打樣配對。[sound_manager.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt)、[vibrate_manager.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/common/vibrate_manager.gdc.txt)

| 事件／同步點 | 音效類型 | 震動強度 | 是否可關 |
|---|---|---|---|
| 畫叉／擦叉，符號落定 | MARK_X／UNMARK_X，兩種短筆觸 | 輕點；拖曳一串只點首格或末格 | 音效、震動各自可關 |
| 放對／揭示，角色接觸格子 | MARK_CAT，短而清脆的落點音 | 輕至中一次；CELL_PLACE_CAT | 音效、震動各自可關 |
| 連擊／Clear，詞或圖形亮起 | COMBO 或可選 COMBO_VOICE；同時完成時只留一次主音，ALL_CLEARED 可用於整體完成 | 沿用該次落子；不追加一串震動 | 音效、人聲、震動各自可關 |
| 錯放／剩一命，魚破裂 | MARK_WRONG 或 MARK_WRONG_LOW，短低音 | 中一次；CELL_ERROR。警告氣泡安靜出現 | 音效、震動各自可關 |
| 提示／道具，Apply 生效 | USE_HINT，提示及確認各一個清楚起音 | 輕；HINT_CLEAR／TOOL_USE | 音效、震動各自可關 |
| 一般、困難、金魚開局，盤面定形 | BOARD_ENTER、BOARD_ENTER_HARD、BOARD_ENTER_SUPER_HARD 或 BOARD_ENTER_GOLDEN_FISH；依關型擇一 | 輕，BOARD_INTRO；重複入場可略過 | 音效、震動各自可關 |
| 勝利／失敗，進入終局 | LEVEL_WIN／LEVEL_FAIL，短樂句；失敗可採柔和低音 | 勝利用中或強單拍，失敗用中單拍；GAME_WIN／GAME_FAIL | 音效、震動各自可關 |
| 收魚／升名，最後一尾抵達自己那列 | RANK_FISH_COLLECT_1～3、RANK_SCORE_COUNT、RANK_RISE_UP；群飛合成一組節奏 | 輕→中，重點落在 RANK_SETTLE_COLLECT | 音效、震動各自可關 |
| 開箱／徽章，新物件亮相 | RANK_BOX_APPEAR、RANK_BOX_OPEN 或 LANDMARK_BADGE_APPEAR，先留開蓋聲再放入帳音 | 箱蓋開的中單拍；徽章可僅有聲 | 音效、震動各自可關 |
| 每日打卡，線球落在日期格 | 短落地與蓋章音；專用音檔未確認 | 輕，STREAK_CHECK_IN／STREAK_DAY_LAND | 音效、震動各自可關 |
| 伴貓／首頁彈窗，玩家主動點擊 | COMPANION_WAVE 或 BTN_CLICK／DLG_OPEN；待機保持安靜 | 弱或無 | 音效、震動各自可關 |
| 外部廣告、權限或購買頁接管 | 暫停遊戲音訊；關閉廣告後依先前音樂開關恢復。APK 有廣告顯示與關閉對應的 BGM 處理 | 無；外部介面結束後不補播舊觸感 | 遊戲聲音依設定；外部介面由系統／服務管理 |

【建議】觸感打樣以「輕 10～20 ms／中 25～40 ms／強 45～60 ms 單拍」起步，先選平台最接近的語意觸感，再用真機調整。無震動器時保留視覺；只有開關式馬達時改用短單拍。勿把模擬器無聲解讀為遊戲原本靜音。

### 9. 效能與降級

| 情況 | 保留 | 先拿掉什麼、何時恢復【建議】 |
|---|---|---|
| 一般裝置 | 格子立即改狀態、最多兩組飛行、清楚的起點與目的地 | 相同碎片共用圖集與物件池，文字數值變更才重排；進下一局清空上一局的特效與回呼 |
| 低階機／持續掉幀 | 相同命中點、末值、出錯位置、按鈕與下一個焦點 | 以 60 fps 約 16.7 ms 為一幀預算；連續數幀超額時先停背景動畫和模糊，再將粒子減半、拖尾改單星，最後只留原位亮框。回到場景切換點才恢復特效量 |
| 省電／發熱 | 互動期間短淡化、明確入帳與可讀末態 | 停待機循環、持續發射器、動態陰影與場景外渲染；盤面靜止便停止特效更新。音效與震動仍依玩家開關 |
| 減少動態 | 玩家當下輸入與局面、得獎物件、結果文字、繼續入口 | 取消飛行、視差、抖屏、縮放回彈、紙花雨，改起終點同時加框或 80～120 ms 淡換。模式切換時立即落到當前正確狀態 |

【APK】原作有粒子批次播放／停止與粒子池，也有震動器能力及振幅控制檢查。[combo_particle_batch.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/combo_particle_batch.gdc.txt)、[combo_particle_pool.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/combo_particle_pool.gdc.txt)、[vibrate_manager.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/common/vibrate_manager.gdc.txt)。【建議】驗收時在飛行中連續三次落子、切到背景再回來、切換減少動態；分數、生命、道具數、可點區及下一頁都須一致。

### 10. 無障礙與可讀性

- **色覺。**【實測】局內設定能切換 Pattern Mode；截圖是關閉狀態，實際紋樣未由此圖確認。[Gemini · SETTINGS_02.png](Meowdoku測試/run_gemini/shots/SETTINGS_02.png)。【建議】用斜線、點、格紋加分辨區域；叉、碎心、勾、獎品輪廓各自可辨。以灰階、低亮度、小盤格試讀；提示、鎖定和錯誤仍需不同輪廓。
- **閃爍。**【建議】全屏轉場用淡化；單次小面積光點單峰亮滅，同一區域任意一秒至多兩次明顯亮度脈衝。若多個效果合成會超過，合併成持續亮框；關閉劇烈閃光時改用靜態邊框。不得用高對比整屏紅白交替表示扣命。
- **文字。**【建議】正文先用 16～18 個邏輯像素、狀態字至少 14 個；系統字級放大到 200% 時，標題可換行、面板可捲、主要按鈕保持可達。文字與底色的對比以正文至少 4.5:1、大字至少 3:1 為打樣目標；明暗混雜的盤面加實底。
- **聲音與操作。**【建議】讀屏只播報一次末態，例如「剩 1 條魚」「獲得 15 條排行魚」；逐幀數字、粒子與裝飾角色不取得焦點。支援跳過動態、鍵盤或手把確認、關閉後回焦；音效、人聲、震動全部關閉時仍能從畫面讀懂成敗。

## 第二部分　逐機制呈現規格

<a id="group-a"></a>

**A　操作回饋**

### A1 分層落子回饋鏈（碎塊 → 加分字 → 光跡 → 總分滾動）

**觸發**　系統確認一次正確落子並產生加分事件。三消可取消除中心，卡牌可取結算牌面，終點都取當下可見的總分欄。【建議】  
**倫理等級**　🟢 一般。  
**分鏡時間軸**　以落子確認為 0；格心與頁首各有視覺落點，玩家可立即接下一手。【建議】

| 時間 (ms) | 圖層 | 元素 | 動作（位移／縮放／透明度／顏色／旋轉） | 緩動 | 來源 |
|---|---|---|---|---|---|
| 0～200 | 格子特效 | 色塊、星點、角色頭像 | 從落點及同色格噴出碎塊，頭像在落點放大後收回 | 【建議】碎塊 easeOutQuad；頭像峰值 1.12 倍 | 【實測】[Gemini · 05_prop_locate_L15.mp4](Meowdoku測試/run_gemini/videos/05_prop_locate_L15.mp4) 1.0～1.2s（定位變體） |
| 0～600 | 格子特效、浮字 | 碎塊、加分、拍手 | 加分在頭像上方顯示，拍手圖示可一起出現；約 600ms 後大片碎塊變少 | 【建議】加分由 0.85 倍彈至原大，上飄 0.3 格 | 【實測】[Gemini · 01_place_combo_L14.mp4](Meowdoku測試/run_gemini/videos/01_place_combo_L14.mp4) 1.1s；[GPT · L03_clear_00.png](Meowdoku測試/run_gpt/shots/L03_clear_00.png)、[GPT · L03_clear_01.png](Meowdoku測試/run_gpt/shots/L03_clear_01.png) 連拍 |
| 加分字出場後 800 起飛；起飛後 0～570 | 格子特效→HUD | 一顆金色四角星 | 從格旁加分字飛到 Score；到達才收尾、爆星。570 ms 從飛星離開落點起算 | 【APK】X 軸採三次貝茲時間曲線 (0.2, 0, 0.8, 1)，Y 軸為 (0.5, −0.343, 1, 1)；【建議】快節奏版可將起飛等待縮至 150～250 ms | 【APK】[combo_feedback_view.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/combo_feedback_view.gdc.txt)（原行 95、103、1697～1700、1741～1747）及[base_game_page.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/base_game_page.gdc.txt)（原行 8809～8828 排程）；【實測】[Gemini · 01_place_combo_L14.mp4](Meowdoku測試/run_gemini/videos/01_place_combo_L14.mp4) 2.2、7.5s，單星起飛延遲未逐幀確認 |
| 飛抵後 0～100～300；數字滾動 350 | HUD | Score 總分數字 | 總分字以自身中心為支點，100 ms 放大至 1.2 倍，再用 200 ms 回到原大。數字同步從當前顯示值滾到確定總分；影片取樣先見 276 後見 576 | 【APK】縮放用 easeInOutQuad；滾數用 easeOutQuad | 【APK】[combo_feedback_view.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/combo_feedback_view.gdc.txt)、[rolling_number.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/ui/extensions/rolling_number.gdc.txt)；【實測】[Gemini · 04_prop_hint_L15.mp4](Meowdoku測試/run_gemini/videos/04_prop_hint_L15.mp4) 5.5、6.6、7.7s，取樣間距不等於滾字時長 |

**特效素材規格**　分級組（VALUE_TIERED）依本局已找到數／目標總數選檔：完成比例大於 0 且不超過 30% 用低檔，超過 30% 至 60%（含）用中檔，超過 60% 用高檔。原行 53～62 以嚴格大於比較每個門檻，已找到數為 0 時回傳 0；另有全局一致的組別。【APK】[grid_blast_config.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/grid_blast_config.gdc.txt)。【建議】每次落子的色塊總量依三檔取 6～8／10～12／14～16 片，寬 0.08～0.22 格，另配 3～5 枚白金星點。色塊取目標區色，從格心向 360° 扇出 0.4～1.1 格，旋轉 ±65°，存活 280～550ms，以普通透明混合。飛星只發 1 枚，拖尾長 0.4～0.8 格，加亮混合；接近 HUD 後裁掉尾端。【建議】  
**文字樣式**　粗體橘色數字配白邊，加號和數值整組置於格心上方；GUI 截圖可見 `+1013`。【實測】[GPT · L03_clear_00.png](Meowdoku測試/run_gpt/shots/L03_clear_00.png)。字高取 0.38～0.48 格，描邊約字高 7%，淡棕短影；貼邊時整組移入盤內。【建議】  
**音效／震動**　0ms 播落子短音與中等單擊；到達 Score 只加一個明亮收尾音。同手觸發 A2 時，先留落子瞬態，再進語音。【建議】事件可核對 `MARK_CAT`、`CELL_PLACE_CAT`。【APK】[sound_manager.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt)、[vibrate_manager.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/common/vibrate_manager.gdc.txt)。  
**強度分級與降級**　中。精簡版只顯頭像、加分和總分；減少動態時原位淡入，資料照常入帳。揭貓的一種預置貓變體有 0.6 秒名義時長，適用範圍限該效果。【建議】【APK】[fx3_cat_appear.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/fx/fx3_cat_appear.gdc.txt)。  
**讓位規則**　快速多手可共用一個 HUD 計數器，每筆加分只入帳一次；前一條飛星還在移動時可省下第二條拖尾。下方留給 A3，盤上緣留給 A2，末手必須先顯示最終總額再轉頁。【建議】 捕魚命中以目標包圍盒中心起飛，卡牌結算以牌面中心起飛。每秒受理 ≥4 次命中時，以 120～150 ms 為一批，在該批主要命中點只播一次爆裂與一束飛分；同屏活動碎塊以 40 片為低階上限、60 片為完整上限。達上限先回收最舊碎塊；每一筆命中與得分仍即時記帳。【建議】  
**常見做壞的樣子**　① 用飛星結束回呼寫入分數，略過動畫就漏分。② 細長光尾蓋住下一步。③ 每個同色格各自滿額發射，大片區比小區多噴數倍。【建議】  
**Meowdoku 參考**　【實測】[GPT · Rank150.mp4](Meowdoku測試/run_gpt/videos/Rank150.mp4) 1.95～2.80s；[GPT · L03_clear_00.png](Meowdoku測試/run_gpt/shots/L03_clear_00.png)。

### A2 連擊詞階梯與畫面讓位仲裁

**觸發**　連續正確操作達到可顯示的詞階；同一時刻可能另有過半提示或單元完成。【APK】[combo_type.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/gameplay/model/combo_type.gdc.txt)、[base_game_page.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/base_game_page.gdc.txt)。  
**倫理等級**　🟢 一般。  
**分鏡時間軸**　以本次詞階事件為 0，各次放置的影片秒數各自獨立。

| 時間 (ms) | 圖層 | 元素 | 動作（位移／縮放／透明度／顏色／旋轉） | 緩動 | 來源 |
|---|---|---|---|---|---|
| 0 | 橫幅（盤上緣） | 當次連擊詞 | 盤面進度列上方單行顯詞；實錄依次見藍 Nice、淡紫 Excellent、金黃 Amazing | 【建議】0.86→1.06→1 倍，140～190ms | 【實測】[Gemini · 01_place_combo_L14.mp4](Meowdoku測試/run_gemini/videos/01_place_combo_L14.mp4) 1.1、5.4、6.5s |
| 【建議】180～760 | 橫幅、浮字 | 詞面與盤上局部字 | 詞面停穩；同幀可讀盤上緣 Perfect 與另一處 Clear! | 【建議】停留；只為新詞更新顏色 | 【實測】[GPT · L03_clear_00.png](Meowdoku測試/run_gpt/shots/L03_clear_00.png) |
| 約 600～1000 | 橫幅 | 詞面退場 | 自然淡出；下一手先到可在原欄換新詞；若過半訊息已取得版位則取消本詞 | 【建議】末 120～180ms 線性淡出 | 【實測】[GPT · L03_clear_00.png](Meowdoku測試/run_gpt/shots/L03_clear_00.png)、[GPT · L03_clear_02.png](Meowdoku測試/run_gpt/shots/L03_clear_02.png)；【APK】[base_game_page.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/base_game_page.gdc.txt) |

**特效素材規格**　每詞一張可本地化字圖，或用可換色字型，旁加 0～3 枚小星（寬 0.07～0.13 格，向兩側散 0.25 格，160～300ms 後淡出）；字面普通混合，星點可加亮，無拖尾。【建議】 啟用連擊邊光的變體另備兩層外框（GlowAlp 透明底光、GlowAdd 加色亮緣）；第 1～9 詞階依序使用 #7BA8BC、#59BE5B、#39ACCC、#5D81E7、#ECB903、#E78C2E、#AB59F2、#D546E0、#F24541，第 10 詞階切彩虹流光。光層先用 300 ms 從透明漸亮。每階另有兩個退光時間點，例如 Nice 在 733 ms 開始退、967 ms 全退，Breathtaking 在 867 ms 開始退、1,100 ms 全退（原行 64～75、544～562）。頂部星粒組才在第 3／6／8／10 次連擊觸發；側邊或下側彩帶另由分組開關決定，可在符合來源的落貓事件發射（base_game_page 原行 415、7690～7698）。三種粒子池共用資源 02、05、06。【APK】[combo_feedback_view.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/combo_feedback_view.gdc.txt)、[board_combo_glow.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/gameplay/view/board_combo_glow.gdc.txt)、[combo_particle_pool.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/combo_particle_pool.gdc.txt)、[base_game_page.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/base_game_page.gdc.txt)。  
**文字樣式**　字高取螢幕寬 5～6.5%，粗圓字、白邊及短暗影。預留最長詞 Unbelievable 的寬度；窄屏先縮至安全寬再換短譯。Nice → Great → Perfect → Excellent → Amazing → Unbelievable → Unreal 是可參考的一組，另有更高詞與變體。【建議】【APK】[combo_type.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/gameplay/model/combo_type.gdc.txt)。  
**音效／震動**　詞首可播放對應語音或單次上行短音；不因換詞疊播上一句，也不追加落子震動。語音、效果音分別讀取玩家設定。【建議】【APK】[sound_manager.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt)（`COMBO_VOICE`、`play_people_voice`）。  
**強度分級與降級**　中。完整版每次只保留一組環盤邊光及當前節點的粒子；新詞接手時換色。低階機先省側邊紙花、加色層與彩虹掃光，精簡版只換詞與色。關閉語音仍能藉詞義和階數辨別升級。【建議】  
**讓位規則**　`ComboFeedbackView` 有安全寬度、水平夾限及 `_retract_clear_when_crowded`，局部 Clear 擁擠時可收回；過半訊息可接管上緣。可並存的兩處保留各自位置。【APK】[combo_feedback_view.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/combo_feedback_view.gdc.txt)、[base_game_page.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/base_game_page.gdc.txt)。【建議】同一動作先決定唯一上緣文字，再決定是否播其語音。  
**常見做壞的樣子**　① 長詞遮住生命或計分。② 舊詞的延遲回呼把新詞一起清掉。③ 已讓位的字仍播語音。【建議】  
**Meowdoku 參考**　【實測】[GPT · ClearCombo31.mp4](Meowdoku測試/run_gpt/videos/ClearCombo31.mp4) 4.6～5.7s；[Gemini · 02_rank_top1_L14.mp4](Meowdoku測試/run_gemini/videos/02_rank_top1_L14.mp4) 2.1～3.2s；[GPT · L03_clear_00.png](Meowdoku測試/run_gpt/shots/L03_clear_00.png)。

### A3 區塊完成 Clear 慶祝

**觸發**　列、欄或色區完成；用本次解決的錨點指明哪個單元完成。APK 可區分三類單元及對角、環狀分組。【APK】[full_mark_detector.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/gameplay/core/full_mark_detector.gdc.txt)。  
**倫理等級**　🟢 一般。  
**分鏡時間軸**　以完成單元的那次操作為 0。

| 時間 (ms) | 圖層 | 元素 | 動作（位移／縮放／透明度／顏色／旋轉） | 緩動 | 來源 |
|---|---|---|---|---|---|
| 0 | 浮字、格子特效 | Clear!、彩屑 | 貓頭下方跳出 Clear!，同格上方仍顯加分；色區完成時可見彩屑 | 【建議】字由 0.82 倍放大至 1.06 倍再收定 | 【實測】[Gemini · 04_prop_hint_L15.mp4](Meowdoku測試/run_gemini/videos/04_prop_hint_L15.mp4) 5.5s；[GPT · ClearCombo31.mp4](Meowdoku測試/run_gpt/videos/ClearCombo31.mp4) 1.8～2.5s（完成一列） |
| 【建議】60～320 | 格子特效 | 已完成列、欄或色區 | 可從錨點向外逐格提亮邊框，間隔 20～35ms；異形色區用同心環 | 【建議】easeOutQuad，單格亮度只升一次 | 【APK】[full_mark_detector.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/gameplay/core/full_mark_detector.gdc.txt)（分組）；具體節奏【建議】 |
| 約 600～1000 | 浮字 | 完成字 | 連拍約 600ms 已變淡，約 1 秒後退出；若靠近盤邊，以可讀範圍為限 | 【建議】最後 120ms 淡出 | 【實測】[GPT · L03_clear_00.png](Meowdoku測試/run_gpt/shots/L03_clear_00.png)、[GPT · L03_clear_02.png](Meowdoku測試/run_gpt/shots/L03_clear_02.png)，此例未單獨辨識是哪一類單元觸發 |

**特效素材規格**　局部紙屑 5～9 片，各寬 0.05～0.12 格，自目標格上半部往兩側上拋（向上 ±65°）、隨重力落下，生命 280～500ms；普通混合、無拖尾。加分鏈已有碎塊時只保留一半紙屑。【建議】 無格盤時將「完成單元」綁到可驗證的集合，例如魚群全數收集、敵人一波清完或卡牌一組成套。以最後一個目標的螢幕位置為錨點，或沿該組卡的外框掃亮；即時玩法每波最多一個完成字、一次局部亮框，450 ms 內收束，讓準星、敵人輪廓和下一波入口持續可見。【建議】  
**文字樣式**　金黃色粗字、深紅棕描邊，貼在貓下緣。【實測】[GPT · L03_clear_00.png](Meowdoku測試/run_gpt/shots/L03_clear_00.png)。字高 0.32～0.42 格，短影向下偏 0.03 格；最底列可改放格子內下緣或側邊，避開工具按鈕。【建議】  
**音效／震動**　完成錨點落下時加一個高音收束；多單元同時完成只播一次。若本手已有 A1 震感，沿用該次，絕不逐格震。【建議】  
**強度分級與降級**　弱～中。完整版字＋單元邊線＋紙屑；精簡版只顯單元包邊與一次完成字。減少動態用靜態包邊 350～500ms。【建議】  
**讓位規則**　同手完成列與欄可分別點亮，但只出一個字。加分在上、Clear 在下；過度擁擠先回收 Clear，保留已完成的盤面狀態。【建議】【APK】[full_mark_text.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/full_mark_text.gdc.txt)、[combo_feedback_view.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/combo_feedback_view.gdc.txt)。  
**常見做壞的樣子**　① 列、欄、區各噴一份相同大字。② 把全盤勝利音用在每個小區。③ 清除底色讓玩家誤判區域消失。【建議】  
**Meowdoku 參考**　【實測】[Gemini · 04_prop_hint_L15.mp4](Meowdoku測試/run_gemini/videos/04_prop_hint_L15.mp4) 5.5s；[GPT · L03_clear_00.png](Meowdoku測試/run_gpt/shots/L03_clear_00.png)、[GPT · L03_clear_02.png](Meowdoku測試/run_gpt/shots/L03_clear_02.png)。

### A4 雙色標記語言（玩家筆記 vs 錯誤痕跡）

**觸發**　玩家點選／滑過格子做排除筆記、再次點選取消，或由系統記錄一次已判錯的位置。【實測】[GPT · ClearCombo31.mp4](Meowdoku測試/run_gpt/videos/ClearCombo31.mp4) 1.2～1.8s；[GPT · L01_after_error.png](Meowdoku測試/run_gpt/shots/L01_after_error.png)。  
**倫理等級**　🟢 一般。  
**分鏡時間軸**　以每格第一次進入此次指勢、或本次錯誤成立為 0。

| 時間 (ms) | 圖層 | 元素 | 動作（位移／縮放／透明度／顏色／旋轉） | 緩動 | 來源 |
|---|---|---|---|---|---|
| 【建議】0～90 | 盤面 | 筆記白叉 | 原格中心畫出兩筆，手離開仍保留；拖曳跨格依序留下筆記 | 【建議】兩筆各 easeOutQuad；快速拖曳直接落定 | 【實測】[Gemini · L02_01_xmark.png](Meowdoku測試/run_gemini/shots/L02_01_xmark.png)；[GPT · ClearCombo31.mp4](Meowdoku測試/run_gpt/videos/ClearCombo31.mp4) 1.2～1.8s |
| 【建議】再次點擊後 0～80 | 盤面 | 既有筆記 | 白叉原位由不透明到透明，該格底色與紋理可見 | 【建議】線性 | 【實測】[GPT 實測報告](Meowdoku測試/run_gpt/report.md) 第 2 關記錄；[GPT · R02_board.png](Meowdoku測試/run_gpt/shots/R02_board.png)為該關盤面，取消動作時長未確認 |
| 0、約 +600、約 +1200 | 格子特效→盤面 | 錯放符號 | 錯格白 X／橘紅底 → 白碎心 → 底色恢復，留下粗橘紅叉；此狀態獨立於玩家筆記 | 【建議】兩幀替換，不循環閃動 | 【實測】[Gemini · 06_wrong_place_L15.mp4](Meowdoku測試/run_gemini/videos/06_wrong_place_L15.mp4) 1.3、1.9、2.5s |

**特效素材規格**　白色寬筆觸與橘色粗叉各一張透明圖，正常混合，寬 0.58～0.68 格；無粒子、旋轉或拖尾。白叉可加細暗影，在淺色底仍看得見。另為錯誤叉加缺口或角標，使單色顯示也可區分。【建議】  
**文字樣式**　日常無浮字。首次教學以「點一下做筆記」「放錯的位置會留下記號」各配實際符號樣本，字高取螢幕寬 4%，深色字配實底卡；旁白或輔助標籤可讀出「已排除」「曾放錯」。【建議】  
**音效／震動**　標記與取消分用短音，事件名為 `MARK_X`、`UNMARK_X`；格子錯誤另有 `MARK_WRONG`。【APK】[sound_manager.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt)。點選可給極輕觸感，滑動只給起筆一次；扣命訊號交 B1。【建議】  
**強度分級與降級**　弱。完整可做筆刷陰影和落筆，精簡可用靜態雙圖；玩家切換花紋或高對比後保留筆記與錯誤兩種形狀。【建議】  
**讓位規則**　建議分存「筆記」「錯誤紀錄」「提示預覽」。橘叉優先於一般筆記；取消預覽只移除預覽層，玩家原有標記仍在。Undo 確認後才清除該次錯痕。【建議】【實測】[GPT · UndoAndError31.mp4](Meowdoku測試/run_gpt/videos/UndoAndError31.mp4) 3.4～5.9s。  
**常見做壞的樣子**　① 同一手勢來回擦過把筆記反覆切換。② 白叉與亮黃底融在一起。③ 道具預覽和已經套用的標記外觀一致。【建議】  
**Meowdoku 參考**　【實測】[GPT · OutOfFishes31.mp4](Meowdoku測試/run_gpt/videos/OutOfFishes31.mp4) 3.0～4.0s；[Gemini · L02_01_xmark.png](Meowdoku測試/run_gemini/shots/L02_01_xmark.png)、[GPT · L01_after_error.png](Meowdoku測試/run_gpt/shots/L01_after_error.png)。

### A5 角色微表情回饋（待機眨眼、錯誤垂耳）

**觸發**　盤面角色進入待機、新角色落定，或玩家剛出錯。僅為可見角色更新表情；可沿用在卡牌肖像、隊員頭像等固定位置。【建議】  
**倫理等級**　🟢 一般。  
**分鏡時間軸**　各列依其事件獨立計時。

| 時間 (ms) | 圖層 | 元素 | 動作（位移／縮放／透明度／顏色／旋轉） | 緩動 | 來源 |
|---|---|---|---|---|---|
| 待機循環；【建議】每 3500～6500 | 盤面 | 眼瞼、瞳孔 | 每隻各自眨眼／小幅轉眼，保持頭像在格內 | 【建議】60ms 閉、40ms 停、90ms 張；每隻使用不同起始相位 | 【實測】[Gemini · 01_place_combo_L14.mp4](Meowdoku測試/run_gemini/videos/01_place_combo_L14.mp4) 1.1～7.5s；[Gemini · L03_01_combo4.png](Meowdoku測試/run_gemini/shots/L03_01_combo4.png) |
| 定位後約 +600 | 盤面 | 新落定的貓 | 由過衝還原，單眼眨一下後回待機 | 【建議】眼瞼 easeInOutSine；頭像邊界保持就位 | 【實測】[Gemini · 05_prop_locate_L15.mp4](Meowdoku測試/run_gemini/videos/05_prop_locate_L15.mp4) 1.0、1.6、1.8s |
| 錯放後約 +600～+3200 | 盤面 | 已就位群像 | 一起垂耳、皺眉、輕搖；錯放約 3.2 秒後取樣已回正，垂耳段約 2.5 秒 | 【建議】耳尖內旋 10～18°，頭左右各 2～4°，柔和回彈 | 【實測】[Gemini · 06_wrong_place_L15.mp4](Meowdoku測試/run_gemini/videos/06_wrong_place_L15.mp4) 1.3、1.9、2.5、4.5s |

**特效素材規格**　各頭像備睜眼、閉眼、單眼、垂耳四個可混接姿勢。耳朵、眼瞼分層；眨眼只更換眼部，頭部旋轉以頸部為軸。普通透明混合，0 粒子、無拖尾。【建議】  
**文字樣式**　角色表情本身不加字；錯誤原因由格子與生命欄承擔。低辨識尺寸優先保留耳朵的外輪廓。【建議】  
**音效／震動**　待機與眨眼保持安靜。錯放反應跟隨 B1 的單次音震，所有角色共用同一個事件；定位單眼跟隨放置音即可。【建議】  
**強度分級與降級**　弱。正常模式維持各自眨眼；省電只換姿勢圖。減少動態時垂耳姿勢停 450～700ms 後還原，略過搖頭；畫面不可見即停止更新。【建議】`SpineIdleGuard` 可作休眠實作參考。【APK】[spine_idle_guard.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/common/spine_idle_guard.gdc.txt)。  
**讓位規則**　錯放姿勢暫停待機；失敗彈窗遮住盤面即結束群像反應。連續錯誤只重設一次表情持續時間，禁止累加搖頭角度。【建議】  
**常見做壞的樣子**　① 全盤角色的待機像同一顆鐘同步眨眼。② 待機也出聲，蓋住事件音。③ 頭部大幅擺動伸入下一格，遮住可解位置。【建議】  
**Meowdoku 參考**　【實測】[Gemini · 06_wrong_place_L15.mp4](Meowdoku測試/run_gemini/videos/06_wrong_place_L15.mp4) 1.9～4.5s；[GPT · OutOfFishes31.mp4](Meowdoku測試/run_gpt/videos/OutOfFishes31.mp4) 1.1～6.0s；[GPT · L01_after_error.png](Meowdoku測試/run_gpt/shots/L01_after_error.png)。

### A6 音效 × 觸覺分級配對

**觸發**　操作被確認、生命扣除或一局結束。音效與震動共用事件時間戳，二者分別讀取開關。實測錄影環境無法驗證聽感、振幅或裝置延遲。【APK】[sound_manager.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt)、[vibrate_manager.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/common/vibrate_manager.gdc.txt)；排程與手感如下均為【建議】。  
**倫理等級**　🟢 一般。  
**分鏡時間軸**　以表列事件的首個可見畫格為 0。

| 時間 (ms) | 圖層 | 元素 | 動作（位移／縮放／透明度／顏色／旋轉） | 緩動 | 來源 |
|---|---|---|---|---|---|
| 0 | 盤面 | 白叉與筆觸音 | 白叉落定的同幀發 `MARK_X` 或 `UNMARK_X`；可用選取級脈衝 | 【建議】短起音，約 40～80ms 內收尾 | 【APK】[sound_manager.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt)；[vibrate_manager.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/common/vibrate_manager.gdc.txt)（`CELL_MARK`） |
| 0～80 | 格子特效、HUD | 正確落子／錯格扣命 | 貓頭彈起配明亮單音、適中單擊；錯格初亮配較低音與辨識度較高的短擊 | 【建議】音量包絡快起快收，震動各一次 | 【APK】[sound_manager.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt)（`MARK_CAT`、`MARK_WRONG_LOW`）；[vibrate_manager.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/common/vibrate_manager.gdc.txt)（`CELL_PLACE_CAT`、`CELL_ERROR`） |
| 【建議】80～250 | 橫幅／彈窗 | 連擊詞、勝敗首幀 | 可在詞面定格時播語音；過關或失敗取相應收束音，避開落子起音 | 【建議】語音淡入 10～20ms；結算震感短於 100ms | 【APK】[sound_manager.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt)（`COMBO_VOICE`、`LEVEL_WIN`、`LEVEL_FAIL`）；[vibrate_manager.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/common/vibrate_manager.gdc.txt)（`GAME_WIN`、`GAME_FAIL`） |

**特效素材規格**　每類事件準備單聲道短音與一個觸覺樣式；聲音留足起音，不讓不同事件都以相同高頻鈴聲起頭。沿用對應畫面的叉、貓、魚或按鈕；此層 0 粒子、無拖尾。【建議】 APK 索引列出 99 個音訊資源，其中 46 個以 combo_ 命名，含分階語音與舊版檔。SoundManager 有預製語音變體、warmup_sfx 與 −80 dB 預熱，該管理器未見 pitch_scale 動態升調。【APK】[index.txt](Meowdoku測試/analysis/index.txt)、[sound_manager.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt)。【建議】進場時先靜音預熱本局會用的音，連擊升階切預製音檔，保留不同發音的起音與尾韻。  
**文字樣式**　設定頁把「音效」「語音」「音樂」「震動」分列；開／關各有文字或圖示，可操作範圍包含標籤。局內不逐次顯示音量或震感字樣。【建議】四項設定入口可見於【實測】[Gemini · 16_popups_settings_profile.mp4](Meowdoku測試/run_gemini/videos/16_popups_settings_profile.mp4) 3.0s。 原作設定將 BGM 預設為關閉，設定內音樂項有紅點。首次進出設定後，首頁齒輪的提醒紅點消失。【實測】[Gemini · SETTINGS_02.png](Meowdoku測試/run_gemini/shots/SETTINGS_02.png)、[Gemini · 16_popups_settings_profile.mp4](Meowdoku測試/run_gemini/videos/16_popups_settings_profile.mp4) 3.0、11.0s。  
**音效／震動**　建議點記 8～15ms 輕擊、正確落子 15～30ms 中擊、錯放 25～45ms 單擊；結算用一次系統成功／失敗觸感，支援時才用強弱差。音效、語音、音樂、震動個別可關；無振幅控制時縮短為一次脈衝，無馬達則只顯視覺。【建議】裝置能力檢查有 `has_vibrator`、`has_amplitude_control`。【APK】[vibrate_manager.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/common/vibrate_manager.gdc.txt)。 Android 以總 RAM 約 3,800 MB 分流高／低兩張參數表；能力檢查另決定能否控制振幅。管理器有 8 個強度列舉（LEVEL1～7、LEVEL10）與 _charge 漸強波形。裝置的 RAM 無法證明實裝馬達種類，線性／轉子機的手感要分機實測。【APK】[vibrate_manager.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/common/vibrate_manager.gdc.txt)；真機驗收為【建議】。  
**強度分級與降級**　弱至強，隨事件選擇。完整保留語音／事件音／系統觸感各自的音量或開關；精簡僅保留點按、正確、錯誤、結算四種短音。全靜音時仍能由形狀、字樣及狀態辨識。【建議】  
**讓位規則**　同一事件群只選最高優先的一次震感（生命歸零、扣命、正確、筆記依序）。已取消的動畫同步取消其待播聲音；已播放的短音自然收尾。背景音樂音量可在語音期間短暫降低。【建議】  
**常見做壞的樣子**　① 滑過十格連震十次。② 靜音後仍聽到鼓勵人聲。③ 設定關震或切入背景後仍收到延遲觸感。【建議】  
**Meowdoku 參考**　【實測】[Gemini · 16_popups_settings_profile.mp4](Meowdoku測試/run_gemini/videos/16_popups_settings_profile.mp4) 3.0s；[Gemini · SETTINGS_02.png](Meowdoku測試/run_gemini/shots/SETTINGS_02.png)（局內四開關）、[GPT · post30_settings.png](Meowdoku測試/run_gpt/shots/post30_settings.png)（首頁四開關）。兩組模擬器均無音訊與震動輸出；各階語音音量、首次播放延遲、不同手機的震感與蓄力強度仍待真機耳機及馬達驗證。

<a id="group-b"></a>

**B　錯誤、失敗與挫折管理**

### B1 有限生命與可愛化扣命

**觸發**　系統首次受理這一手錯放並扣除一命；同一操作的輸入、角色與 HUD 訂閱同一筆結果。【建議】  
**倫理等級**　🟢 一般。  
**分鏡時間軸**　以錯格首度閃色為 0；角色反應可與格子、魚槽同時進行。

| 時間 (ms) | 圖層 | 元素 | 動作（位移／縮放／透明度／顏色／旋轉） | 緩動 | 來源 |
|---|---|---|---|---|---|
| 0 | 格子特效、HUD | 錯格、最末一尾亮魚 | 格子亮橘紅並出白 X，生命魚在原槽碎成金黃碎片 | 【建議】錯格短淡入；魚片先快後慢向外分開 | 【實測】[Gemini · 06_wrong_place_L15.mp4](Meowdoku測試/run_gemini/videos/06_wrong_place_L15.mp4) 1.3s |
| 0～210（有搖晃的組別） | 盤面容器 | 棋盤 X 軸 | 以起始 X 為基準，50 ms 到 +8 px、100 ms 到 −8 px、140 ms 到 +5 px、180 ms 到 −5 px，210 ms 回原位。每個方向各占一段 | 依序插值；【建議】固定 HUD 與輸入命中區 | 【APK】[base_game_page.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/base_game_page.gdc.txt)（原始腳本 _play_screen_shake，第 3536～3541 行）、[wrong_cat_effect_config.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/wrong_cat_effect_config.gdc.txt)（VALUE_NO_SHAKE）；方向順序與實際振幅未從錄影逐幀量測 |
| 約 +600 | 格子特效、HUD | 白碎心、魚槽 | 錯格切成白碎心；碎掉的魚留下淡色剪影，其他亮魚不移位 | 【建議】碎心由 0.95 倍收定，透明度單向遞減 | 【實測】[Gemini · 06_wrong_place_L15.mp4](Meowdoku測試/run_gemini/videos/06_wrong_place_L15.mp4) 1.9s |
| 約 +760～+1200 | 盤面 | 錯誤痕跡、角色 | 兩次連拍分別已見還原底色與常駐橘叉；群像垂耳可延續，獨立於格子收尾 | 【建議】暗紅底單次淡回原色，保留叉形 | 【實測】[GPT · L01_wrong_00.png](Meowdoku測試/run_gpt/shots/L01_wrong_00.png)、[GPT · L01_wrong_02.png](Meowdoku測試/run_gpt/shots/L01_wrong_02.png)（相隔約 0.76s）；[Gemini · 06_wrong_place_L15.mp4](Meowdoku測試/run_gemini/videos/06_wrong_place_L15.mp4) 1.3～2.5s |

**特效素材規格**　魚完整圖、空槽剪影、斷魚或碎片 3～6 片，各約魚寬 15～35%，向兩側上拋 20～55°，移動 0.3～0.8 個魚寬，280～450ms 回收。普通混合、無拖尾；錯格只要白 X 與碎心兩幀。【建議】 搖晃只變更棋盤容器的視覺位移，另存起始 X。離開頁面或接到新錯誤時先復位，避免累積偏移。【建議】  
**文字樣式**　常態可用亮／空圖示讀命數，空槽另用輪廓或空心造型。需顯數字時，在 HUD 旁固定顯示「剩 2 次」之類的實際值，字高螢幕寬 3.8～4.5%，深色字配淺底；扣命後不在盤心再打一段長句。【建議】  
**音效／震動**　0ms 隨格子閃色播柔和錯音＋單次中擊；碎心、魚碎、群像垂耳不各自再震。APK 有弱化錯音、取消搖晃與紅底的組別。【建議】【APK】[wrong_cat_effect_config.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/wrong_cat_effect_config.gdc.txt)、[life_slot.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/life_slot.gdc.txt)。  
**強度分級與降級**　中。完整為錯格＋魚碎＋群像，啟用搖晃的組別另加短促容器位移；精簡為錯形＋魚槽切空，減少動態時停用飛碎、抖動、閃紅。即使純黑白也能數出剩餘生命。【建議】  
**讓位規則**　同手打斷 A2 舊詞。剩一命將焦點交 B2，歸零只排 B3，一次只能選一個後續畫面。遮罩進場後清掉 HUD 外的殘粒。【建議】  
**常見做壞的樣子**　① 以每次觸控回呼各扣一命。② 錯光染紅整個棋盤使人找不到出錯格。③ 空槽消失造成生命列重排，看不出剛少了哪一尾。【建議】  
**Meowdoku 參考**　【實測】[GPT · OutOfFishes31.mp4](Meowdoku測試/run_gpt/videos/OutOfFishes31.mp4) 1.1、4.0、6.0s；[Gemini · 06_wrong_place_L15.mp4](Meowdoku測試/run_gemini/videos/06_wrong_place_L15.mp4) 1.3～4.5s；[GPT · L01_after_error.png](Meowdoku測試/run_gpt/shots/L01_after_error.png)。

### B2 殘血警告與反轉鼓勵（Safe! / Good Eye!）

**觸發**　剩最後一命時提示一次。後續殘血放對可出 Safe!；玩家自己修正全叉死區可出 Good Eye!。後兩項為腳本路徑，實際位置、色彩與停留時間未確認。【實測】[Gemini · 07_out_of_fishes_L16.mp4](Meowdoku測試/run_gemini/videos/07_out_of_fishes_L16.mp4) 3.3～4.4s；【APK】[base_game_page.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/base_game_page.gdc.txt)、[near_death_text.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/near_death_text.gdc.txt)、[good_eye_text.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/good_eye_text.gdc.txt)。  
**倫理等級**　🟢 一般。  
**分鏡時間軸**　扣至一命與後續正確行為各自起算。以下前兩列是可安全暫停的回合制盤面；第三列是即時玩法的替代分鏡。

| 時間 (ms) | 圖層 | 元素 | 動作（位移／縮放／透明度／顏色／旋轉） | 緩動 | 來源 |
|---|---|---|---|---|---|
| 扣命 0～約 +1100 | HUD→遮罩 | 最後亮魚、挖空與氣泡 | 先看見碎心與一條亮魚；下一取樣深灰遮罩只照亮生命欄，白氣泡提醒剩一次 | 【建議】等 HUD 狀態可讀後，遮罩淡入 120～180ms | 【實測】[Gemini · 07_out_of_fishes_L16.mp4](Meowdoku測試/run_gemini/videos/07_out_of_fishes_L16.mp4) 3.3、4.4s |
| 確認前停留；點擊後【建議】0～120 | 遮罩 | 氣泡及高亮 | 玩家點擊收起，觸控由遮罩消耗；棋盤從下一次新的操作才接受落子 | 【建議】線性淡出 | 【實測】[Gemini · 07_out_of_fishes_L16.mp4](Meowdoku測試/run_gemini/videos/07_out_of_fishes_L16.mp4) 4.4s 已見攔截；解除時長、事件處理【建議】 |
| 即時玩法，扣至一命後 0～600／800 | HUD、螢幕邊緣 | 生命框、四邊警示 | 血條加缺口／文字「剩 1」，四邊紅光透明度 0 → 最高 0.28 → 0，一輪後停止；準星、物件與操控區保持可用 | 【建議】單輪 easeInOutSine，600～800 ms | 【建議】適用捕魚、跑酷、限時派對 H5，無全屏遮罩、不要求點擊解除 |
| 反轉事件後【建議】0～850 | 浮字 | Safe! 或 Good Eye! | 殘血放對在正確落點出 Safe!；自己修正時在修正格出 Good Eye!，停留後在原地收起 | 【建議】100ms 微彈、550ms 停留、150ms 淡出 | 【APK】[near_death_text.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/near_death_text.gdc.txt)、[good_eye_text.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/good_eye_text.gdc.txt)；分鏡【建議】 |

**特效素材規格**　回合制警告用一片深灰遮罩＋圓角挖孔＋白氣泡；挖孔外擴生命欄 8～12% 留白，依當下安全區重算位置。鼓勵可加兩顆小星，向上外散 0.2 格、180～240ms，無拖尾；遮罩普通透明混合。【建議】  
**文字樣式**　觀測文案為「Meow! Only one chance left!」。【實測】[Gemini · 07_out_of_fishes_L16.mp4](Meowdoku測試/run_gemini/videos/07_out_of_fishes_L16.mp4) 4.4s。繁中可寫「只剩一次機會」，深色字、字高螢幕寬 4%、白色氣泡；Safe!／Good Eye! 可譯「安全！」／「眼力好！」，字高 0.4 格、青綠粗字配白邊，不採用補命的加號。【建議】  
**音效／震動**　剩一命沿用 B1 的扣命音與觸感，回合制警告氣泡安靜出現。即時版可用一次短促心跳音替代 B1 同幀的扣命音，取單一主音。反轉時用兩個輕上行音，可取代當手連擊語音，不額外震動。【建議】  
**強度分級與降級**　可安全暫停的解謎警告為全螢幕、可確認解除；即時玩法僅用中強度 HUD 警示，減少動態改靜態生命外框。反轉字為弱。精簡保留固定生命外框與靜態句，反轉只顯文字，遮罩立即可關；再次進到同一狀態不重放首次說明。【建議】  
**讓位規則**　失敗 B3 優先於殘血警告；反轉詞佔當手唯一局部稱讚位置，視空間讓 A3 收回，A1 的數值照常可見。【建議】 計時仍在進行、角色仍移動或有敵人來襲時，警告與光框一律穿透輸入，持續按住或拖曳的動作照常完成。【建議】  
**常見做壞的樣子**　① 關警告的點擊同時穿透成錯放。② Safe! 配一條飛魚，看似補回生命。③ 每次正確操作都重新顯示全屏殘血警告。【建議】  
**Meowdoku 參考**　【實測】[Gemini · 07_out_of_fishes_L16.mp4](Meowdoku測試/run_gemini/videos/07_out_of_fishes_L16.mp4) 3.3～4.4s；[GPT · R17_fail.png](Meowdoku測試/run_gpt/shots/R17_fail.png)（只剩一魚的盤面）。兩個反轉詞無對應實測影片或截圖。

### B3 失敗頁的損失框架與續命選項

**觸發**　最後一條生命已用完，顯示本局狀態與「重試／續命」選項，停留直到玩家選擇。【實測】[GPT · LastFish31.mp4](Meowdoku測試/run_gpt/videos/LastFish31.mp4) 1.8～5.2s；[GPT · R17_empty.png](Meowdoku測試/run_gpt/shots/R17_empty.png)。  
**倫理等級**　🟡 謹慎。連勝損失版延後亮出免費重試，並重複預演倍率跌落；製作建議讓兩個選項同時可操作，以一次文字說清續命與重試的結果。【建議】  
**分鏡時間軸**　兩種失敗卡共用抱斷魚的角色。下表動態時間以第 16 關「連勝損失版」的影片 3.6s 為 0；基礎版僅按第 17 關靜態截圖記錄。

| 時間 (ms) | 圖層 | 元素 | 動作（位移／縮放／透明度／顏色／旋轉） | 緩動 | 來源 |
|---|---|---|---|---|---|
| 0 | 遮罩、彈窗 | 暗藍幕、抱斷魚的貓 | 暗幕覆盤，抱斷魚的角色先入場；另一錄影可見自上落下 | 【建議】幕 160ms 淡入、角色下降 0.6 個頭高，easeOutCubic | 【實測】[Gemini · 07b_out_of_fishes_L16.mp4](Meowdoku測試/run_gemini/videos/07b_out_of_fishes_L16.mp4) 3.6s；[GPT · LastFish31.mp4](Meowdoku測試/run_gpt/videos/LastFish31.mp4) 1.8s |
| 約 +900 | 彈窗 | 藍邊標題、剩餘數、選項 | 連勝損失版呈現 Out of Fishes、剩餘貓數、倍率說明與 Keep Streak（▶AD），Restart 此時半透明 | 【建議】兩鈕一起淡入 120ms，出現便可操作 | 【實測】[Gemini · 07b_out_of_fishes_L16.mp4](Meowdoku測試/run_gemini/videos/07b_out_of_fishes_L16.mp4) 4.5s |
| 約 +1900～+4600 | 彈窗 | 眼淚、倍率、Restart | 連勝損失版約 +1900ms 已見淚水、全亮重試；後續循環為 ×5 → ×2 → ×1 | 【建議】角色只落一滴淚，損失值一次定格並等待 | 【實測】[Gemini · 07b_out_of_fishes_L16.mp4](Meowdoku測試/run_gemini/videos/07b_out_of_fishes_L16.mp4) 5.5、7.3～8.2s |

**特效素材規格**　一張抱斷魚角色圖或姿勢骨架，魚分成兩半；透明淚滴 0～2 枚，從眼角下移臉高 0.2～0.4 倍，約 350ms 淡去，正常混合；背景一層低亮藍暈，無粒子拖尾。【建議】  
**文字樣式**　基礎版為藍邊標題、Remaining: 9、Get 3 Fishes（綠色 ▶AD）與 Restart，兩鈕上方沒有倍率列。【實測】[GPT · R17_empty.png](Meowdoku測試/run_gpt/shots/R17_empty.png)。標題字高螢幕寬 7～9%，說明 4～4.5%；標出「看廣告，補 3 命」與「免費重試」，兩鈕同尺寸、同時達標對比。倍率說明只在確有影響時列出。【建議】  
**音效／震動**　0ms 播一次短失敗收音與中度單擊；歸零幀沿用 B1 已播的觸覺，兩者擇一。淚滴及倍率示意保持安靜，確認選項才播按鈕音。【建議】【APK】[sound_manager.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt)（`LEVEL_FAIL`、`LEVEL_FAIL_LOW`）。  
**強度分級與降級**　全螢幕，可攔盤面操作。精簡為標題、局內真實剩餘數、靜態角色與兩個選項；無可用廣告時標明可用狀態，免費重試維持可按。【建議】  
**讓位規則**　進頁時停止連擊與殘血提示；關閉廣告回同一結果卡。復活結果以 F2 發獎事件為準，不因按下廣告鈕先播補滿生命動畫。【建議】  
**常見做壞的樣子**　① 免費重試延遲或偽裝成停用。② 把預告倍率跌落直接寫回存檔。③ 播完廣告仍留在不可操作的遮罩。【建議】  
**Meowdoku 參考**　【實測】[GPT · LastFish31.mp4](Meowdoku測試/run_gpt/videos/LastFish31.mp4) 1.8、2.7、3.5s；[Gemini · 07b_out_of_fishes_L16.mp4](Meowdoku測試/run_gemini/videos/07b_out_of_fishes_L16.mp4) 3.6～8.2s；[GPT · R17_empty.png](Meowdoku測試/run_gpt/shots/R17_empty.png)。 兩段素材分別證明基礎版與連勝損失版；APK 由目前連勝快照、倍率及 rank_streak_retention 組別評估資格，兩次錄影帳號的實際組別未確認。【APK】[game_fail_page.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/result/view/game_fail_page.gdc.txt)、[rank_streak_retention_policy.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/core/rank_streak_retention_policy.gdc.txt)。

### B4 重試安撫與社會證明文案

**觸發**　玩家選擇重試，盤面重建後出現一句鼓勵。第 17 關同題重開，生命回滿、錯誤記號清除、頁首分數歸零。【實測】[GPT · R17_restart.png](Meowdoku測試/run_gpt/shots/R17_restart.png)、[GPT · LastFish31.mp4](Meowdoku測試/run_gpt/videos/LastFish31.mp4) 5.2～6.8s。  
**倫理等級**　🟡 謹慎，只限重試時的安撫框架。搭配本機假數字並宣稱玩家統計時，屬於 D6 🔴 高風險。**透明替代做法**　顯示可驗證的狀態，如「生命已補滿，可以再試一次」。若採真實統計，列出統計期間與樣本範圍；缺資料時顯示一般鼓勵。【建議】原作文案池含本機範圍抽值及快取。【APK】[start_toast_text_pool.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/start_toast_text_pool.gdc.txt)。  
**分鏡時間軸**　以影片中失敗頁換幕的 5.2s 為 0。

| 時間 (ms) | 圖層 | 元素 | 動作（位移／縮放／透明度／顏色／旋轉） | 緩動 | 來源 |
|---|---|---|---|---|---|
| 0～約 +800 | 彈窗→盤面 | 舊卡、新盤 | 舊盤先退，短暫只見卡片與灰底；隨後重建盤面 | 【建議】舊卡 120ms 淡出，填入新狀態後揭盤 | 【實測】[GPT · LastFish31.mp4](Meowdoku測試/run_gpt/videos/LastFish31.mp4) 5.2、6.0s |
| 約 +1600 | 橫幅 | 重試短句 | 深灰半透明橫帶覆在盤面中央；第 17 關截圖以黃色強調 80.0%，其餘白字 | 【建議】120～160ms 淡入，或從下平移 0.15 格 | 【實測】[GPT · LastFish31.mp4](Meowdoku測試/run_gpt/videos/LastFish31.mp4) 6.8s（第 31 關）；[GPT · R17_restart.png](Meowdoku測試/run_gpt/shots/R17_restart.png)（第 17 關文案） |
| 出字後【建議】1200～2000 | 橫幅 | 提示退場 | 玩家開始操作時提早收掉，盤面互動繼續；閱讀輔助模式可延長 | 【建議】160ms 線性淡出 | 【建議】原作重試橫幅精確消失時間未確認 |

**特效素材規格**　單片左右柔化的深灰橫帶，普通混合、約 70～82% 不透明度，0 粒子、無拖尾。快速連續操作遊戲可改在盤上緣顯示單行字。【建議】  
**文字樣式**　白色中粗字置中、最多兩行；字高螢幕寬 4.2～5%，深底可不加描邊。黃色標出可驗證的重點，如「生命已補滿」。句子避開頁首命數。【建議】兩行排版見【實測】[GPT · R17_restart.png](Meowdoku測試/run_gpt/shots/R17_restart.png)。  
**音效／震動**　點重試播一次確認音；文字出現保持安靜，無震動。若有旁白，待棋盤重置宣告完成再朗讀鼓勵。【建議】  
**強度分級與降級**　中。完整版可淡入退場；精簡版以固定狀態列顯示一行，減少動態時純文字切換。連續重試可只留盤面就緒提示。【建議】  
**讓位規則**　同一時間最多一條開場訊息；必要的教學、難度或生命說明優先。玩家已開始下一步便取消過期文案。【建議】  
**常見做壞的樣子**　① 用小數點使隨機百分比看似精準統計。② 橫幅攔住第一手。③ 每次重試都重新抽一個比例施壓。【建議】  
**Meowdoku 參考**　【實測】[GPT · LastFish31.mp4](Meowdoku測試/run_gpt/videos/LastFish31.mp4) 5.2～6.8s；[GPT · R17_restart.png](Meowdoku測試/run_gpt/shots/R17_restart.png)。抽數分組另見【APK】[normal_start_toast_text_config.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/normal_start_toast_text_config.gdc.txt)、[start_toast_text_pool.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/start_toast_text_pool.gdc.txt)。

### B5 閒置提示脈衝與教學式提示道具

**觸發**　無操作一段時間後提示可用工具；玩家主動點燈泡才顯示推理及預覽，按 Apply 才把預覽寫入盤面。可轉用為卡牌的出牌線索或配對遊戲的可行方向。【建議】【實測】[GPT · ThreeTools31.mp4](Meowdoku測試/run_gpt/videos/ThreeTools31.mp4) 1.2～3.3s；[GPT · R08_hint.png](Meowdoku測試/run_gpt/shots/R08_hint.png)、[GPT · R08_applied.png](Meowdoku測試/run_gpt/shots/R08_applied.png)。  
**倫理等級**　🟢 一般。  
**分鏡時間軸**　等待段以最後一次操作為 0，開啟與套用各以該次點擊重新起算。

| 時間 (ms) | 圖層 | 元素 | 動作（位移／縮放／透明度／顏色／旋轉） | 緩動 | 來源 |
|---|---|---|---|---|---|
| 閒置約 10000 | HUD | 燈泡或定位圖示 | 單一工具外圍泛暖金光，按鈕呼吸；第 4 關為燈泡，第 10 關記錄為定位 | 【建議】1→1.05→1 倍，每輪 1100～1500ms | 【實測】[Gemini · L04_00_start.png](Meowdoku測試/run_gemini/shots/L04_00_start.png)、[Gemini · L10_00_start.png](Meowdoku測試/run_gemini/shots/L10_00_start.png) 與該次實玩記錄；【APK】[prop_highlight_config.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/prop_highlight_config.gdc.txt) 有 `VALUE_HINT_10S`，組別可異 |
| 點燈泡後【建議】0～250 | 遮罩、彈窗 | 原因卡、關聯格、預覽叉 | 壓暗無關區域，相關格保留本色；白卡說明理由，格心顯空心白叉；只有一個可能解時可預覽該落點 | 【建議】遮罩線性淡入，空心叉同步顯示 | 【實測】[GPT · ThreeTools31.mp4](Meowdoku測試/run_gpt/videos/ThreeTools31.mp4) 1.2、2.3s；[Gemini · 04_prop_hint_L15.mp4](Meowdoku測試/run_gemini/videos/04_prop_hint_L15.mp4) 2.2s |
| 等待玩家；Apply 後【建議】0～200 | 遮罩→盤面 | 套用鈕、正式標記 | 點擊後解除遮罩，空心叉填實；若這步是落貓，轉入 A1 | 【建議】80～140ms 交叉淡入，盤面只套用一次 | 【實測】[GPT · ThreeTools31.mp4](Meowdoku測試/run_gpt/videos/ThreeTools31.mp4) 2.3～3.3s；[Gemini · 04_prop_hint_L15.mp4](Meowdoku測試/run_gemini/videos/04_prop_hint_L15.mp4) 5.5～7.7s |

**特效素材規格**　工具用一張同心金環（直徑為鈕寬 1.08～1.20 倍），低強度加亮混合，透明度約 15～45%，0 粒子、無拖尾。遮罩挖出有關列、欄、鄰格或單一候選，空心叉與實心叉採相同外輪廓。【建議】 卡牌改框選可出的一張手牌與目標，手牌短邊即格寬。捕魚與動作改描候選目標外輪廓，派對 H5 可框下一個應點按鈕；即時玩法一次最多提示一個目標與一行原因，靜置於 HUD，首次描框 ≤600 ms，目標消失或玩家操作即收起。【建議】  
**文字樣式**　白色圓角卡、棕色內文、橘色寬版 Apply 鈕可見於第 8 關。【實測】[GPT · R08_hint.png](Meowdoku測試/run_gpt/shots/R08_hint.png)。字高取螢幕寬 3.8～4.5%；例如「這隻貓的同行、同列和相鄰格不能再放貓」，按鈕譯「套用」。小螢幕依棋盤上下留白重新定位卡片，保持關聯格可見。【建議】  
**音效／震動**　閒置光環無聲無震；點燈泡時播一個短提示音，套用排除只給一次輕擊，套用落貓沿用 A1 的觸感。【建議】`USE_HINT` 與 `HINT_CLEAR` 分見【APK】[sound_manager.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt)、[vibrate_manager.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/common/vibrate_manager.gdc.txt)。  
**強度分級與降級**　閒置提示弱；可暫停的解謎允許全螢幕教學遮罩；即時玩法只顯局部描框，持續接收瞄準、移動或按鍵。精簡版用固定金框取代呼吸，保留原因卡、空心預覽與套用結果。減少動態時按鈕及棋格無縮放。【建議】  
**讓位規則**　玩家觸控、進入開場教學或結算時停播光環，關閉預覽後重算閒置。回合制確認層只接受面板指令；取消時不把示範叉寫入盤面。定位直接揭示、小老鼠逐格排除，各自走原有道具流程。【建議】【實測】[GPT · ThreeTools31.mp4](Meowdoku測試/run_gpt/videos/ThreeTools31.mp4) 4.4、7.3～9.2s。  
**常見做壞的樣子**　① 玩家思考時按鈕一直發聲閃動。② 開預覽就套用，取消也留下叉。③ 原因卡蓋住正說明的那一格。【建議】  
**Meowdoku 參考**　【實測】[Gemini · 04_prop_hint_L15.mp4](Meowdoku測試/run_gemini/videos/04_prop_hint_L15.mp4) 2.2～7.7s；[GPT · R08_hint.png](Meowdoku測試/run_gpt/shots/R08_hint.png)、[GPT · R08_applied.png](Meowdoku測試/run_gpt/shots/R08_applied.png)；【APK】[bottom_tools.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/bottom_tools.gdc.txt)、[hint_overlay.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/hint_overlay.gdc.txt)。

<a id="group-c"></a>

**C　進度、節奏與儀式感**

### C1 波浪式難度曲線與緩衝關

**觸發**　進入下一關時，以本關實際格數與預置元素呈現題目。第 5 關的 8×8 接第 6 關的 6×6，兩關都保留熟悉的工具位置。【實測】[GPT · R05_board.png](Meowdoku測試/run_gpt/shots/R05_board.png)、[GPT · R06_board.png](Meowdoku測試/run_gpt/shots/R06_board.png)  
**倫理等級**　🟢 一般。關號和可操作範圍應清楚可見。【建議】

**分鏡時間軸**　一般開場範例，時間為影片時間。緩衝關沿用此進場，讓玩家從格數、空間與已揭線索讀出變化。【建議】

| 時間 (ms) | 圖層 | 元素 | 動作（位移／縮放／透明度／顏色／旋轉） | 緩動 | 來源 |
|---|---|---|---|---|---|
| 2,000→2,600 | 盤面 | 一般新盤 | 格子按斜向波次長出，到末格就定位；頂部規則框先亮。 | 每格由 85% 到原大，easeOutQuad【建議】 | 【實測】[GPT · Streak32.mp4](Meowdoku測試/run_gpt/videos/Streak32.mp4) 2.0–2.6s |
| 2,500→3,410 | 盤面、HUD | 百關後的 8×8 變體 | 由下往上展盤，完成時可辨既有提示貓和本關號；這是另一段錄影。 | 行間錯開 20–35 ms，整體限制在 0.9 秒內【建議】 | 【實測】[GPT · Board101.mp4](Meowdoku測試/run_gpt/videos/Board101.mp4) 2.50–3.41s |
| 3,200→4,900 | 橫幅 | 選配開局短句 | 一般盤成形後橫幅出現，再讓出棋盤；若是緩衝關，可僅呈現盤面。 | 淡入淡出【建議】 | 【實測】[GPT · Streak32.mp4](Meowdoku測試/run_gpt/videos/Streak32.mp4) 3.2–4.9s；【建議】省略條件 |

**特效素材規格**　【建議】重用一份圓角格貼圖，以格心為錨點，維持原區域配色。盤框固定，依格數重算格寬；粒子 0、一般透明混合、無拖尾。移植至三消時，讓可用棋格與阻擋物密度實際可見。捕魚／動作以魚群或敵人編隊為一波，在固定場景框內改變數量、間距及安全空間；首波入場最多 600 ms，準星與角色從首幀可控。限時派對 H5 可用起跑標記與可操作區直接開局。  
**文字樣式**　【建議】頁首「第 N 關」字高約螢幕寬 4%，深色半粗體、無描邊及位移，預留三位數寬度。緩衝關直接呈現可用的線索。  
**音效／震動**　【建議】第一波格子出現時播一聲短木扣，音量低於落子；整批共一聲，無震動。  
**強度分級與降級**　【建議】中。完整版逐行展開；精簡版整盤 120–180 ms 淡入，首幀即配置可操作格的最終位置。  
**讓位規則**　【建議】盤面成形後才交給 C2 或 C5；若玩家已開始操作，取消非必要短句。  
**常見做壞的樣子**　【建議】① 棋盤外框忽大忽小，工具列跟著跳位。② 小盤也反覆彈出「已降難度」，搶走讀題時間。  
**Meowdoku 參考**　【實測】[GPT · Board101.mp4](Meowdoku測試/run_gpt/videos/Board101.mp4) 2.50–3.41s、[GPT · R62_board.png](Meowdoku測試/run_gpt/shots/R62_board.png)（中段回到 7×7）。

### C2 整十關特殊關、Hard 預告與儀式化開場

**觸發**　前一關勝利按鈕可先掛難度標籤；特殊圖形、Hard 火焰與連勝章按本關標記個別選用。第 20 關示範圖形，第 30 關才首次同時有 Hard 火焰。【實測】[Gemini · L29_winpage.png](Meowdoku測試/run_gemini/shots/L29_winpage.png)、[Gemini · 08_hard_intro_L20.mp4](Meowdoku測試/run_gemini/videos/08_hard_intro_L20.mp4) 1.6–6.5s、[Gemini · 12_hard_intro_L30.mp4](Meowdoku測試/run_gemini/videos/12_hard_intro_L30.mp4) 1.8–8.2s  
**倫理等級**　🟢 一般。若引用玩家首試率，採 D6 的透明替代做法。【建議】

**分鏡時間軸**　首列為玩家點擊前。三個 Hard 鏡頭取自第 30 關，Super Hard 另以第 35 關同段抽格核對。

| 時間 (ms) | 圖層 | 元素 | 動作（位移／縮放／透明度／顏色／旋轉） | 緩動 | 來源 |
|---|---|---|---|---|---|
| 點擊前，持續 | 全螢幕慶祝 | 下一關按鈕 | 橘色關號鈕上緣接紅色 Hard 耳標；Super Hard 可見粉紫鈕。 | 靜止 | 【實測】[Gemini · L29_winpage.png](Meowdoku測試/run_gemini/shots/L29_winpage.png)、[GPT · Entry35.mp4](Meowdoku測試/run_gpt/videos/Entry35.mp4) 0.7s |
| 1,800→2,700 | 盤面、HUD、格子特效 | 雙色「30」與火焰 | 第 30 關 Hard 盤面波浪長出，頁首排成 Level／Score／🔥 Hard 三欄。粉色「3」、淺綠「0」各自亮金邊。 | 按外輪廓描線、末端慢出【建議】 | 【實測】[Gemini · 12_hard_intro_L30.mp4](Meowdoku測試/run_gemini/videos/12_hard_intro_L30.mp4) 1.8–2.7s |
| 3,600→4,500 | 遮罩、全螢幕慶祝 | 連勝爪印 | 盤面壓暗，中央爪印接手，金邊退至背景。 | 爪印單次回彈【建議】 | 【實測】[Gemini · 12_hard_intro_L30.mp4](Meowdoku測試/run_gemini/videos/12_hard_intro_L30.mp4) 3.6–4.5s |
| 5,500→8,200 | 橫幅、HUD | 難度說明 | 盤中滑入半透明深色條，紅色火焰標與黃字重點留下片刻後收掉。一般 Hard 樣本的頁首火焰欄仍保留。 | 滑入 easeOutCubic、退場淡出【建議】 | 【實測】[Gemini · 12_hard_intro_L30.mp4](Meowdoku測試/run_gemini/videos/12_hard_intro_L30.mp4) 5.5–8.2s、[GPT · Entry40.mp4](Meowdoku測試/run_gpt/videos/Entry40.mp4) 2.1–7.3s |
| 另片 4,700→7,000 | 橫幅、HUD | Super Hard 紫色火焰與兩欄頁首 | 第 35 關盤中橫幅掛紫色 Super Hard。橫幅顯示、退淡及完全消失後，頁首都只見 Level／Score。 | 橫幅淡退；曲線未確認 | 【實測】[GPT · Entry35.mp4](Meowdoku測試/run_gpt/videos/Entry35.mp4) 4.7–7.0s，既有抽格 [GPT · vfEntry35_09.png](Meowdoku測試/run_gpt/shots/vfEntry35_09.png)、[GPT · vfEntry35_12.png](Meowdoku測試/run_gpt/shots/vfEntry35_12.png)、[GPT · vfEntry35_14.png](Meowdoku測試/run_gpt/shots/vfEntry35_14.png)；另見 [GPT · R75_board.png](Meowdoku測試/run_gpt/shots/R75_board.png)、[GPT · R95_cue.png](Meowdoku測試/run_gpt/shots/R95_cue.png) |

**特效素材規格**　【建議】依連通色區生成輪廓遮片，金線寬為格寬 4–7%，外光暈再擴約半個線寬，採加亮混合；每段描完一次，無飛散粒子或長拖尾。用火焰圖形和文字共同標示難度，紫色配「超高難度」。【建議】無格盤以 Boss 投影外輪廓或整組魚陣外框做一次 250–400 ms 掃光，位置跟隨場景物件，準星、危險預警與主控鍵保持可見。  
**文字樣式**　【建議】若新作也讓 Super Hard 常駐頁首，獨立預留難度欄，火焰貼近難度名，關號及分數各有固定欄寬。橫幅標題粗體約螢幕寬 6%，說明約 4%，不超過兩行；可寫實際規則，例如「這一關有 11 個區域」。  
**音效／震動**　【APK】[sound_manager.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt) 有 BOARD_ENTER_HARD、BOARD_ENTER_SUPER_HARD。【建議】金邊成形時播對應短音，最後一筆落定可輕震一次；爪印若緊接則共用拍點。  
**強度分級與降級**　【建議】強。完整版依序展示；精簡版留按鈕預告、HUD 火焰與靜態圖案邊線，玩家首觸即可繼續。【建議】單局少於 60 秒時，進場總預算以 1,200 ms 為目標、1,500 ms 為上限，含展場、難度標與 C5 連勝章。兩枚標記同幀掛到 HUD，同關重試自動略過描邊與爪印，恢復操作。第 30 關原作四段從 1.8s 至 8.2s 約 6,400 ms。【實測】[Gemini · 12_hard_intro_L30.mp4](Meowdoku測試/run_gemini/videos/12_hard_intro_L30.mp4) 1.8–8.2s。  
**讓位規則**　【建議】最多一個中央主題。先輪廓，後 C5，再難度文字；若開場太長，把難度說明收進 HUD。  
**常見做壞的樣子**　【建議】① 每格各描四邊，整個數字變成發亮格網。② 爪印、難度條與社會比較同時遮住數字。③ 一律把整十關標成 Hard。  
**Meowdoku 參考**　【實測】[Gemini · 08_hard_intro_L20.mp4](Meowdoku測試/run_gemini/videos/08_hard_intro_L20.mp4) 1.6–6.5s、[GPT · Entry35.mp4](Meowdoku測試/run_gpt/videos/Entry35.mp4) 1.8–7.0s、[GPT · R75_board.png](Meowdoku測試/run_gpt/shots/R75_board.png)。

### C3 里程碑徽章（共用造型換底色＋距下一階）

**觸發**　達到里程碑並結束排行頁；徽章另佔一頁，按 Continue 才接該關的一般勝利頁。【實測】[GPT · Milestone50.mp4](Meowdoku測試/run_gpt/videos/Milestone50.mp4) 0.73–3.25s、[GPT · BadgeExit50.mp4](Meowdoku測試/run_gpt/videos/BadgeExit50.mp4) 0.62–2.20s  
**倫理等級**　🟢 一般。【建議】

**分鏡時間軸**　第 100 關，採影片時間。

| 時間 (ms) | 圖層 | 元素 | 動作（位移／縮放／透明度／顏色／旋轉） | 緩動 | 來源 |
|---|---|---|---|---|---|
| 710→1,480 | 遮罩、全螢幕慶祝 | 冠冕底座、大標 | 榜單退場，中央露出青綠底徽章與 Unstoppable!；獎章佔原本慶祝貓的位置。 | 徽章 88%→100%，easeOutCubic【建議】 | 【實測】[GPT · Milestone100.mp4](Meowdoku測試/run_gpt/videos/Milestone100.mp4) 0.71–1.48s |
| 2,210 | 全螢幕慶祝 | 皇冠、數字、紙花 | 補上金色數字 100，紙花自徽章旁散開；盤面仍留在暗幕下。 | 數字輕彈，紙花向下減速橫移【建議】 | 【實測】[GPT · Milestone100.mp4](Meowdoku測試/run_gpt/videos/Milestone100.mp4) 2.21s、[GPT · R50_badge.png](Meowdoku測試/run_gpt/shots/R50_badge.png) |
| 2,940→3,720；確認後 | 全螢幕慶祝 | 說明、下一階、Continue | 文字先可讀，按鈕由半亮到全亮。以徽章頁啟動為零點，APK 延遲 1,867 ms 才開始淡入，淡入歷時 333 ms，合計約 2,200 ms。等待確認；按下後換回一般勝利頁。 | 透明度漸變【建議】 | 【實測】[GPT · Milestone100.mp4](Meowdoku測試/run_gpt/videos/Milestone100.mp4) 2.94–3.72s、[GPT · Entry101.mp4](Meowdoku測試/run_gpt/videos/Entry101.mp4) 0.91–3.10s；【APK】[landmark_badge_page.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/result/view/landmark_badge_page.gdc.txt)（_CONTINUE_DELAY_SEC、_CONTINUE_FADE_SEC） |

**特效素材規格**　【APK】[landmark_badge_page.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/result/view/landmark_badge_page.gdc.txt) 分別取用底章、皇冠、爪印及數字圖集。【實測】20／50／100／150／200 對應紅金、紫金、青綠金、橘紅金、藍紫金。【實測】[GPT · R20_win.png](Meowdoku測試/run_gpt/shots/R20_win.png)、[GPT · R50_badge.png](Meowdoku測試/run_gpt/shots/R50_badge.png)、[GPT · Milestone100.mp4](Meowdoku測試/run_gpt/videos/Milestone100.mp4) 2.21s、[GPT · R150_badge.png](Meowdoku測試/run_gpt/shots/R150_badge.png)、[GPT · R200_badge.png](Meowdoku測試/run_gpt/shots/R200_badge.png)。【建議】紙花 10–18 片，寬為螢幕的 0.6–1.2%，從冠冕兩側向外上 30–65°，0.6–1.0 秒後淡掉，一般透明混合、無尾。  
**文字樣式**　【建議】里程數字置中，字高約章高 35%，金面深邊；下方分行寫「已完成 100 關」「再完成 50 關可獲下一枚徽章」。【實測】同是第 20 關，GPT 在 Continue 下方以文字膠囊寫出距下階還有 30 關；Gemini 在徽章下方顯示 20→50→100 爪印軌道。[GPT · R20_win.png](Meowdoku測試/run_gpt/shots/R20_win.png)、[Gemini · L20_winpage.png](Meowdoku測試/run_gemini/shots/L20_winpage.png)。【APK】版型由 show_goal／show_progress_bar 選用，進度軌分支有 VALUE_BADGE_STEP_100_BAR。[landmark_badge_page.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/result/view/landmark_badge_page.gdc.txt)。  
**音效／震動**　【APK】徽章腳本有 LANDMARK_BADGE_APPEAR。[landmark_badge_page.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/result/view/landmark_badge_page.gdc.txt)。【建議】數字就位播一聲授章和弦，短中震一次；按鈕亮起時靜音。  
**強度分級與降級**　【建議】全螢幕。精簡版以完成數字、徽章、距下階和 Continue 一次淡入，免等紙花。  
**讓位規則**　【建議】承接 D3、交給 C4。此頁只顯示已取得的章；若另有道具，另走實際入庫流程。  
**常見做壞的樣子**　【建議】① 關號與再過幾關共用同一大數字，讀者分不清。② 徽章沿用寶箱定時退場，玩家來不及看。③ Continue 誤把下一關直接推進。  
**Meowdoku 參考**　【實測】[GPT · Milestone200.mp4](Meowdoku測試/run_gpt/videos/Milestone200.mp4) 1.58–3.82s、[GPT · BadgeExit200.mp4](Meowdoku測試/run_gpt/videos/BadgeExit200.mp4) 0.78–2.67s。【APK】另一個里程碑寶箱元件有 1.65 秒等待、0.25 秒淡出，僅適用寶箱。[landmark_chest_intro_cell.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/award/view/landmark_chest_intro_cell.gdc.txt)。

### C4 勝利頁隨機組合（標題池 × 動作池 × 情境短句）

**觸發**　過關演出輪到勝利頁時，先依本局結果選短句，再將標題與動作定稿。第 35、125 關同為 Phenomenal，分別配豎拇指與紙喇叭。【實測】[GPT · Win35.mp4](Meowdoku測試/run_gpt/videos/Win35.mp4) 1.3–2.5s、[GPT · Victory125.mp4](Meowdoku測試/run_gpt/videos/Victory125.mp4) 1.26–4.60s  
**倫理等級**　🟢 一般。稱讚需符合本局紀錄。【建議】

**分鏡時間軸**　前三列採第 31 關影片時間，另列第 14 關的比讚變體與待機動作。

| 時間 (ms) | 圖層 | 元素 | 動作（位移／縮放／透明度／顏色／旋轉） | 緩動 | 來源 |
|---|---|---|---|---|---|
| 700→1,200 | 遮罩、全螢幕慶祝 | 暗幕、角色 | 排行退掉，慶祝貓自上進場，站在中央金光之前。 | 落下 easeInQuad，再短暫壓身【建議】 | 【實測】[GPT · Victory31.mp4](Meowdoku測試/run_gpt/videos/Victory31.mp4) 0.7–1.2s |
| 1,500→1,900 | 全螢幕慶祝 | 大標、彩屑、短句 | Got It 與星光、彩屑同拍，後接短句和按鈕淡入。 | 大標單次過衝、文字 easeOutQuad【建議】 | 【實測】[GPT · Victory31.mp4](Meowdoku測試/run_gpt/videos/Victory31.mp4) 1.5–1.9s |
| 2,200 起 | 全螢幕慶祝 | 下一關按鈕、待機角色 | 按鈕全亮後可選；貓繼續眨眼搖尾，互動區固定。 | 角色循環，按鈕靜止【建議】 | 【實測】[GPT · Victory31.mp4](Meowdoku測試/run_gpt/videos/Victory31.mp4) 2.2s |
| 另片 1,500→2,200 | 全螢幕慶祝 | 蓄力、伸展、金星 | 第 14 關貓先閉眼微蹲，再挺身叉腰比讚，指尖亮金星；評價列、短句和下一關鈕出現。 | 姿勢先收後放，金星短淡入【建議】 | 【實測】[Gemini · 03_win_celebration_L14.mp4](Meowdoku測試/run_gemini/videos/03_win_celebration_L14.mp4) 1.5–2.2s |
| 待機循環，另片 0→3,140 | 全螢幕慶祝 | 小號／紙喇叭等道具 | 小號從嘴邊放低再舉起；紙喇叭可用伸縮圖層連到嘴部。 | 道具跟隨角色關節【建議】 | 【實測】[GPT · PoseTrumpet51.mp4](Meowdoku測試/run_gpt/videos/PoseTrumpet51.mp4) 0–3.14s、[GPT · PosePaperHorn56.mp4](Meowdoku測試/run_gpt/videos/PosePaperHorn56.mp4) 0–4.33s |

**特效素材規格**　【建議】將角色、手持物、背光、前景紙花分層。指尖金星 1 枚隨手骨，紙花 12–24 枚從角色兩側向外上方散開，寬約螢幕 0.5–1.3%，0.7–1.2 秒落下；星光加亮、彩屑一般透明混合，皆無長拖尾。螢光棒保留藍紫底與粉青雙棒，抱金魚動作保留給該支線。【實測】[GPT · PoseGlow75.mp4](Meowdoku測試/run_gpt/videos/PoseGlow75.mp4) 0–4.47s、[GPT · GoldenReward55.mp4](Meowdoku測試/run_gpt/videos/GoldenReward55.mp4) 1.84–2.72s。  
**文字樣式**　【實測】橘白大標在角色上方，稱讚短句在按鈕上方。[GPT · R18_win.png](Meowdoku測試/run_gpt/shots/R18_win.png)。【建議】大標約螢幕寬 8–10%，粗體白面、橘邊與短深色投影；短句約 4%，最多兩行。重試後可寫「這次解開了」，僅在真正零錯時寫「零失誤」。【實測】角色與短句之間另有選配區。第 29 關速通卡同列「⚡BONUS／TOP 50%」與「SCORE／11,080」；第 2 關同位置可見「How about this level?」與讚／倒讚。[Gemini · L29_winpage.png](Meowdoku測試/run_gemini/shots/L29_winpage.png)、[Gemini · L02_03_feedback_like.png](Meowdoku測試/run_gemini/shots/L02_03_feedback_like.png)。【APK】微評價有兩套選取動作。[level_feedback_panel.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/result/view/level_feedback_panel.gdc.txt)。【建議】選配區只顯示當次需要的一項，固定保留主鈕空間。加分可在卡內滾至已確認總分，截圖未能證實滾動時序；可略過評價，詳 X3。  
**音效／震動**　【APK】動作有對應音效與震動選擇。[pass_anim_cat_config.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/pass_anim_cat_config.gdc.txt)。【建議】角色伸展時給一個勝利重拍、一次中震；待機小號動作只在首次帶聲，保留下一關按鍵音。  
**強度分級與降級**　【建議】全螢幕。精簡版用角色關鍵姿勢、標題、情境短句與可按按鈕；關閉循環、彩屑與背景流光。  
**讓位規則**　【建議】C3 若有徽章先呈現。活動獎勵覆蓋勝利頁時暫停動作；收起後恢復同一組標題與角色，保留原按鈕。  
**常見做壞的樣子**　【建議】① 抽到「毫無失誤」卻剛重試。② 每次關掉上層彈窗就重抽勝詞、重播音效。③ 長標題蓋住角色臉或主按鈕。  
**Meowdoku 參考**　【實測】[Gemini · 03_win_celebration_L14.mp4](Meowdoku測試/run_gemini/videos/03_win_celebration_L14.mp4) 0.7–2.9s、[GPT · R17_win.png](Meowdoku測試/run_gpt/shots/R17_win.png)。

### C5 連勝爪印開場

**觸發**　新盤成形後，展示跨關連勝的實際場數。此章的數字與頁首的分數、每日連續打卡天數各有不同單位。【實測】[GPT · WinPaw33.mp4](Meowdoku測試/run_gpt/videos/WinPaw33.mp4) 2.1–4.8s、[Gemini · 16_popups_settings_profile.mp4](Meowdoku測試/run_gemini/videos/16_popups_settings_profile.mp4) 7.0s  
**倫理等級**　🟢 一般。【建議】

**分鏡時間軸**　第 33 關，採影片時間。

| 時間 (ms) | 圖層 | 元素 | 動作（位移／縮放／透明度／顏色／旋轉） | 緩動 | 來源 |
|---|---|---|---|---|---|
| 2,100→2,900 | 盤面、遮罩 | 新盤、暗幕 | 格子展開後降低背景明度，中央浮出橘爪與數字 2。 | 遮罩線性淡入、爪印 easeOutBack【建議】 | 【實測】[GPT · WinPaw33.mp4](Meowdoku測試/run_gpt/videos/WinPaw33.mp4) 2.1–2.9s |
| 2,900→3,500 | 全螢幕慶祝 | 橘爪、連勝字幕 | 肉球發光，中央數字和下方次數同時可讀；維持中心位置。 | 保持，無循環縮放【建議】 | 【實測】[GPT · WinPaw33.mp4](Meowdoku測試/run_gpt/videos/WinPaw33.mp4) 2.9–3.5s |
| 4,200→4,800 | 遮罩、橫幅 | 暗幕退場、關前短句 | 4.2 秒時盤面已亮，4.8 秒才輪到下一條訊息。 | 爪印與暗幕一起淡出【建議】 | 【實測】[GPT · WinPaw33.mp4](Meowdoku測試/run_gpt/videos/WinPaw33.mp4) 4.2–4.8s |

**特效素材規格**　【建議】肉球底圖 1 張、柔光 1 張、獨立數字與字幕各一層；寬約螢幕 30–38%，同心原點。輝光加亮，底圖一般透明混合，粒子 0、無旋轉與拖尾。【APK】DEFAULT_DURATION_SEC 為 1,700 ms，是整段顯示的預設參數。使用預設值且載入 Appear 動畫時，以該動畫長度安排自動隱藏（原行 108、126～136、181～185）。[streak_open_popup.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/streak_open_popup.gdc.txt)。【實測】中央可讀段另計，第 20 關 3.3–4.1s 相隔 800 ms，第 30 關 3.6–4.5s 相隔 900 ms；實作可抓約 800–1,000 ms【建議】，實際首末幀未逐幀量測。[Gemini · 08_hard_intro_L20.mp4](Meowdoku測試/run_gemini/videos/08_hard_intro_L20.mp4)、[Gemini · 12_hard_intro_L30.mp4](Meowdoku測試/run_gemini/videos/12_hard_intro_L30.mp4)。  
**文字樣式**　【APK】圖中數字依位數調字級，字幕數字有綠色 #4DE048、字詞有淡黃 #FFE375。[streak_open_popup.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/streak_open_popup.gdc.txt)。【建議】肉球中央數字字高為掌心高度的 55–65%，加深色短陰影；字幕依語系排成「已連勝 19 場」。  
**音效／震動**　【建議】爪印落定時播柔軟拍掌或印章音，輕震一次。長連勝只換音高，勿逐位數連響。  
**強度分級與降級**　【建議】強。精簡版在 HUD 留一枚「N 連勝」靜態爪章；完整版可點略過，該次點擊由章消耗，避免誤下第一步。【建議】單局少於 60 秒的派對 H5、街機或即時動作，將連勝數與難度附在同一條 HUD，操作照常。C2＋C5 全部進場以 1,200 ms 為目標、1,500 ms 封頂；同關重試直接顯示可玩局面，略過爪印與描邊。  
**讓位規則**　【建議】先等盤面／特殊圖形可辨，再顯示爪印；收掉才播 C2 難度文字。重入舊盤時以該次進場狀態避免重播。  
**常見做壞的樣子**　【建議】① 三位數溢出爪掌。② 盤面仍暗，第一步已被誤觸。③ 每日天數與連勝共用一枚沒有單位的徽章。  
**Meowdoku 參考**　【實測】[Gemini · 08_hard_intro_L20.mp4](Meowdoku測試/run_gemini/videos/08_hard_intro_L20.mp4) 3.3–4.1s、[GPT · Entry100.mp4](Meowdoku測試/run_gpt/videos/Entry100.mp4) 4.15s、[GPT · R13_board.png](Meowdoku測試/run_gpt/shots/R13_board.png)。

### C6 新功能逐關解鎖＋免費試用一次

**觸發**　免費體驗以第 21 關老鼠為範本。已贈庫存為 2，首次用畢仍為 2。第 31 關另可能有回轉、治癒或繼續三槽；治癒發動動畫未確認。【實測】[Gemini · 10_mouse_unlock_L21.mp4](Meowdoku測試/run_gemini/videos/10_mouse_unlock_L21.mp4) 1.8–5.5s、[Gemini · 11_prop_mouse_L21.mp4](Meowdoku測試/run_gemini/videos/11_prop_mouse_L21.mp4) 1.4–4.8s、[GPT · UndoAndError31.mp4](Meowdoku測試/run_gpt/videos/UndoAndError31.mp4) 3.4–5.9s、[Gemini · 14_home_entry_idle.mp4](Meowdoku測試/run_gemini/videos/14_home_entry_idle.mp4) 0s；【APK】[heal_undo_prop_config.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/heal_undo_prop_config.gdc.txt)  
**倫理等級**　🟢 一般。免費狀態和可用存量分開顯示。【建議】

**分鏡時間軸**　解鎖與發動為兩段影片。APK 數值則由遮罩開始或按下時計。

| 時間 (ms) | 圖層 | 元素 | 動作（位移／縮放／透明度／顏色／旋轉） | 緩動 | 來源 |
|---|---|---|---|---|---|
| 解鎖片 1,800→5,500 | HUD、遮罩、彈窗 | 第三槽、Free、氣泡 | 槽位換成鼠頭與存量；前一條橫幅收完後暗幕挖孔，只照亮圖示與亮綠 Free。 | 遮罩淡入 200 ms；可點延遲 500 ms【APK】 | 【實測】[Gemini · 10_mouse_unlock_L21.mp4](Meowdoku測試/run_gemini/videos/10_mouse_unlock_L21.mp4) 1.8–5.5s；【APK】[mouse_tutorial_overlay.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/mouse_tutorial_overlay.gdc.txt) |
| 按下後 0→150；發動片 1,400→2,100 | 遮罩、格子特效 | 教學遮罩、第一隻鼠頭 | 遮罩 150 ms 淡出；鼠頭在目標格探出，瞇眼嗅探，留下白叉，下一格接棒。 | 遮罩淡出【APK】；角色關鍵幀 | 【APK】[mouse_tutorial_overlay.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/mouse_tutorial_overlay.gdc.txt)；【實測】[Gemini · 11_prop_mouse_L21.mp4](Meowdoku測試/run_gemini/videos/11_prop_mouse_L21.mp4) 1.4–2.1s |
| 發動片 2,100→4,800 | 格子特效、HUD | 第二、三個目標格與庫存 | 依序張望、歪頭；最後鼠頭與白叉交叉淡化，三枚叉留盤，庫存保留。 | 每個交棒點短交叉淡化【建議】 | 【實測】[Gemini · 11_prop_mouse_L21.mp4](Meowdoku測試/run_gemini/videos/11_prop_mouse_L21.mp4) 2.1–4.8s |

**特效素材規格**　【建議】圓孔遮罩、對話尾巴、Free 角標與一個可重定位鼠頭，鼠頭寬為格寬 75–85%；標記用 A4 的筆記叉。角色沿目標格切換，每一格交棒只留白叉，粒子 0、無拖尾。卡牌可把目標換成三張牌，保留逐項示範。  
**文字樣式**　【建議】氣泡寫「試用老鼠，可標出沒有貓的格子」，深色字、亮底、字高約螢幕寬 4%；尾尖朝圖示，Free 標籤與紅色庫存角標錯角放。  
**音效／震動**　【建議】按 Free 時輕點一下，鼠頭第一次探出配短音，最後一叉落定時輕震一次，中間格保持安靜。  
**強度分級與降級**　【建議】教學遮罩強，盤面回饋中。精簡版以常亮圓框指出免費槽；按下後依序標亮三格，再一次提交結果。  
**讓位規則**　【建議】展示期間暫停 B5 閒置提示、下一個功能教學與 D6；已展示 Free 時關閉道具購買入口。教學結束返回原盤，恢復正確餘量。  
**常見做壞的樣子**　【建議】① 點 Free 先扣一次庫存再補回，數字看起來像收費。② 孔位跟不上裝置安全區，按鈕被遮罩擋掉。③ 把空格畫成錯誤用橘叉。  
**Meowdoku 參考**　【實測】[GPT · R21_board.png](Meowdoku測試/run_gpt/shots/R21_board.png)、[GPT · R21_mouse_end.png](Meowdoku測試/run_gpt/shots/R21_mouse_end.png)、[GPT · UndoAndError31.mp4](Meowdoku測試/run_gpt/videos/UndoAndError31.mp4) 3.4–5.9s。

### C7 支線插入關（金魚一命挑戰＋可略過）

**觸發**　勝利頁提供金魚支線及直達下一主線的兩個入口；選擇後先說明一命與兌換，再開支線盤。【實測】[GPT · GoldenSkip59.mp4](Meowdoku測試/run_gpt/videos/GoldenSkip59.mp4) 0–2.77s、[GPT · GoldenFish55.mp4](Meowdoku測試/run_gpt/videos/GoldenFish55.mp4) 0–4.52s  
**倫理等級**　🟡 謹慎。原畫面的略過入口較小；製作時將「繼續主線」做成同樣可辨、可按的次按鈕。【實測】[GPT · R54_win.png](Meowdoku測試/run_gpt/shots/R54_win.png)；【建議】按鈕處理。

**分鏡時間軸**　邀請、進場、兌換與抱魚分別以各自影片起點計。

| 時間 (ms) | 圖層 | 元素 | 動作（位移／縮放／透明度／顏色／旋轉） | 緩動 | 來源 |
|---|---|---|---|---|---|
| 邀請 0→520；略過後 2,770 | 全螢幕慶祝、盤面 | Golden Fish、Skip to Level 59 | 主按鈕與主線目的地同時可見；選略過後轉入 59 關展盤。 | 溶解轉場【建議】 | 【實測】[GPT · GoldenSkip59.mp4](Meowdoku測試/run_gpt/videos/GoldenSkip59.mp4) 0–2.77s |
| 支線開場 0→4,520 | 彈窗、HUD、橫幅 | 教學卡、單金魚、Challenge Mode | 卡顯示一尾可兌多尾；關號區留白，頁首僅一命；模式橫幅短暫出現後收起。 | 橫幅慢出、退場淡去【建議】 | 【實測】[GPT · GoldenFish55.mp4](Meowdoku測試/run_gpt/videos/GoldenFish55.mp4) 0–4.52s |
| 支線結算 3,400→5,160 | 格子特效、HUD | 大金魚、普通魚、側欄 | 金魚到盤心，4.16 秒時已分成多魚，5.16 秒側欄記為 5。 | 分裂先外拋、再曲線收向側欄【建議】 | 【實測】[GPT · GoldenExit55.mp4](Meowdoku測試/run_gpt/videos/GoldenExit55.mp4) 3.40–5.16s |
| 結算 7,660；後續獎勵片 1,840→2,720 | 彈窗、全螢幕慶祝 | 排行、抱魚動作、下一主線鈕 | 兌換完成才進排行乘倍率；榜後貓躍起、抱金魚，亮出指定主線。 | 角色落定後按鈕淡入【建議】 | 【實測】[GPT · GoldenExit55.mp4](Meowdoku測試/run_gpt/videos/GoldenExit55.mp4) 7.66s、[GPT · GoldenReward55.mp4](Meowdoku測試/run_gpt/videos/GoldenReward55.mp4) 1.84–2.72s |
| 符合資格；開局閒置 30,000／局中閒置 180,000 | HUD、彈窗 | 可略過入口 | 第 54 關門檻、未操作／曾操作分開計時。閒置提示與確認頁已有資源；首次實際顯示外觀未確認。 | 入口原位淡入 120 ms，不封鎖盤面【建議】 | 【APK】[golden_fish_skip_gate.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/golden_fish/core/golden_fish_skip_gate.gdc.txt)、[golden_fish_skip_flow.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/golden_fish/view/golden_fish_skip_flow.gdc.txt) |

**特效素材規格**　【建議】大金魚一尾寬約盤寬 22%，普通魚五枚各約其 30%；由分裂點向上扇開約 80°，錯開 35–55 ms，再收向同一計數槽。魚用一般透明混合，金色頭光用加亮，單尾拖尾不超過自身長度；最後吸附時隱藏替身。  
**文字樣式**　【建議】在教學卡直接排「一命挑戰｜1 金魚可換 5 魚」，圖示與數字並排；「繼續主線第 N 關」與支線同時出現。獎勵頁保留已確定的下一關號，字高至少螢幕寬 4%。  
**音效／震動**　【APK】[sound_manager.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt) 有 BOARD_ENTER_GOLDEN_FISH。【建議】入場用專屬短音，兌換在五枚魚匯齊時給一次清亮收集音與中震，D2 再以倍率音承接。  
**強度分級與降級**　【建議】邀請中、兌換強。精簡版顯示「1 金魚 → 5 魚」與實際排行乘數，直接給抱魚定格；略過只走一次短轉場。  
**讓位規則**　【建議】支線邀請放在 C4 或活動領取返回後；略過即清掉尚未播放的支線介紹；兩個入口首次點擊後一起鎖定目的地。【實測】第 54 關邀請頁的「Skip to Level 55」只有淺黃色文字，下一關的 Super Hard 紫標在這個入口消失。[GPT · R54_win.png](Meowdoku測試/run_gpt/shots/R54_win.png)、[GPT · GoldenReward55.mp4](Meowdoku測試/run_gpt/videos/GoldenReward55.mp4) 2.72s。【建議】次按鈕保留下一主線關號、難度名與紅／紫色標。閒置時可浮出「略過挑戰」，單次輕提示，點擊再確認，繼續操作即收回。  
**常見做壞的樣子**　【建議】① 邀請文字擋住下一主線或暗示略過會斷連勝。② 把 1→5 兌換和 ×5 倍率疊成一次金光，看不出 +25 的來由。  
**Meowdoku 參考**　【實測】[GPT · R54_win.png](Meowdoku測試/run_gpt/shots/R54_win.png)、[GPT · R55_goldboard.png](Meowdoku測試/run_gpt/shots/R55_goldboard.png)、[GPT · GoldenReward55.mp4](Meowdoku測試/run_gpt/videos/GoldenReward55.mp4) 2.72–6.03s。

<a id="group-d"></a>

**D　排行與社交**

### D1 單機模擬排行榜（50 人、24 小時、緊跟演算法）

**觸發**　按「第 11 關」遇到首次開榜；日後由首頁入口查看當期榜。玩家看到的依序是開賽卡、個人資料、排行入口與可瀏覽的榜單。【實測】[GPT · R10_rank_open.png](Meowdoku測試/run_gpt/shots/R10_rank_open.png)、[GPT · R11_entry.png](Meowdoku測試/run_gpt/shots/R11_entry.png)、[GPT · HomeLeague.mp4](Meowdoku測試/run_gpt/videos/HomeLeague.mp4) 1.5–4.6s。對手追分在本機計算。【APK】[rival_stalking.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/rival/core/rival_stalking.gdc.txt)、[rank_activity_config.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/model/rank_activity_config.gdc.txt)  
**倫理等級**　🔴 高風險。用真人暱稱、國旗與緊追差距呈現本機對手，可能被解讀成即時真人比賽。**透明替代做法**　【建議】在開賽標題、榜首列和規則頁持續標「單機模擬聯賽」，對手姓名旁標「電腦」，並說明電腦配速會依進度調整。

**分鏡時間軸**　首次流程以各頁顯示或點擊為起點，截圖僅證明畫面；進退場值為製作起點。

| 時間 (ms) | 圖層 | 元素 | 動作（位移／縮放／透明度／顏色／旋轉） | 緩動 | 來源 |
|---|---|---|---|---|---|
| 開榜 0→200【建議】 | 遮罩、彈窗 | New Session 白卡、紅幕舞台 | 卡片上浮約螢幕高 2%，上半放五座雕像、時鐘與倒數，下半放魚換星說明與確認。 | easeOutCubic【建議】 | 【實測】[GPT · R10_rank_open.png](Meowdoku測試/run_gpt/shots/R10_rank_open.png)；【建議】移動量與時長 |
| 確認後 0→180【建議】 | 彈窗 | Profile、頭像、名稱 | 開賽卡退後切到個人資料，保留確認／關閉；輸入姓名時鍵盤不遮確認按鈕。 | 交叉淡化【建議】 | 【實測】[GPT · R11_entry.png](Meowdoku測試/run_gpt/shots/R11_entry.png)；【建議】轉場與鍵盤行為 |
| 日後開榜，影片 0→2,410 | HUD、彈窗 | 頒獎台入口、段位與列表 | 點首頁入口後顯示當期段位、自己的星數及魚數排行；點列時維持列表位置。 | 入口輕壓後鬆開【建議】 | 【實測】[GPT · FinalLeague200.mp4](Meowdoku測試/run_gpt/videos/FinalLeague200.mp4) 0–2.41s；【建議】列表位置 |
| 離線進榜／恢復連線 | 彈窗、榜列 | 離線文字、凍結的自己名次與倒數 | 保留離線前最後可見名次，分組可顯示倒數；列上加「離線中・上次記錄第 N 名」。恢復連線後重讀狀態，再更新本期或展示待領結果。 | 斷線立即切為靜態，恢復時淡換【建議】 | 【APK】[rank_activity_offline_page.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/view/rank_activity_offline_page.gdc.txt)（frozen_rank、has_offline_countdown）；【建議】標籤與復線處理，未實錄 |

**特效素材規格**　【建議】開賽插圖用單張舞台或三層插圖（帷幕、雕像、上升箭頭），一般透明混合，無粒子、無拖尾。列表使用可回收的固定列高；自己以底框、姓名與「我」共同標記。只有分數有變的欄位更新。  
**文字樣式**　【建議】榜名約螢幕寬 6%，下排用等寬數字寫「本期剩餘 HH:MM:SS」；魚與星各配單位。模擬標籤與對手名同列，深色字、實底，避免捲動後失去說明。【APK】倒數腳本有 TabularDigitLabel 與時分秒格式。[rank_activity_open_popup_page.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/view/rank_activity_open_popup_page.gdc.txt)。  
**音效／震動**　【建議】玩家主動點入口時播單一按鍵音；電腦分數更新、倒數換秒均靜音且無震動。  
**強度分級與降級**　【建議】首次開賽卡強，常態榜中。精簡版直接顯示靜態開賽卡與榜列，保留倒數、模擬標籤、個人列。  
**讓位規則**　【建議】開賽與 Profile 每次只開一層；處理完再顯示下一個解鎖。玩家正捲動清單時延後換位，到停止後再更新錨點。  
**常見做壞的樣子**　【建議】① 模擬說明藏在規則最底。② 分數一變整榜跳動，手指按到別列。③ 把賽末預告星數提前列入已擁有星數。④ 離線跨過賽期後靜默丟獎。【APK】原作離線到期分支明記捨棄當期獎勵。[rank_activity_manager.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/rank_activity_manager.gdc.txt)。【建議】保存待核對的賽期編號與應領狀態，恢復連線或下次啟動時通知並補領，已入帳者顯示收據。  
**Meowdoku 參考**　【實測】[Gemini · L11_00_after_tap.png](Meowdoku測試/run_gemini/shots/L11_00_after_tap.png)、[Gemini · 15_league_carousel_dc.mp4](Meowdoku測試/run_gemini/videos/15_league_carousel_dc.mp4) 1.8s、[GPT · FinalLeague200.mp4](Meowdoku測試/run_gpt/videos/FinalLeague200.mp4) 2.41–6.13s。【APK】[api_config.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/core/net/api_config.gdc.txt)、[rival_stalking.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/rival/core/rival_stalking.gdc.txt)。

### D2 排行入帳＝剩餘生命 × 連勝倍率

**觸發**　通關時先鎖定剩餘魚數、倍率、本局增加量與累積魚數，再播放入帳；關內 Score 留在原位。【實測】[GPT · Rank100.mp4](Meowdoku測試/run_gpt/videos/Rank100.mp4) 2.49–8.39s；【建議】使用同一份結算資料。  
**倫理等級**　🟢 一般。把每步乘數與結果完整交代。【建議】

**分鏡時間軸**　第 14 關。表內時間從片頭起算；第一段由關後流程啟動收魚，第二段在排行頁從倍率區起飛，兩段各自計時。

| 時間 (ms) | 圖層 | 元素 | 動作（位移／縮放／透明度／顏色／旋轉） | 緩動 | 來源 |
|---|---|---|---|---|---|
| 3,200→4,300 | HUD、格子特效 | 生命魚、收集槽 | 左側槽先滑出，頁首剩餘的 3 魚逐一變淡，飛成金光收進槽。【APK】由收魚流程啟動計時，第 k 尾（從 0 計）在 1,100＋83×k ms 起飛，單尾飛行 400 ms。 | 起點稍慢、到槽減速【建議】 | 【實測】[Gemini · 02_rank_top1_L14.mp4](Meowdoku測試/run_gemini/videos/02_rank_top1_L14.mp4) 3.2–4.3s；【APK】[game_page.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/game_page.gdc.txt) 文字索引第 165–167、521–548 行；原包呼叫與預設值見下 |
| 5,300→7,500 | 橫幅、彈窗 | 零錯短句、倍率節點 | 零錯卡短暫可讀後退場；排行頁 ×4 節點亮綠，其他節點留作刻度。 | 文字淡入淡出、節點輕彈【建議】 | 【實測】[Gemini · 02_rank_top1_L14.mp4](Meowdoku測試/run_gemini/videos/02_rank_top1_L14.mp4) 5.3–7.5s |
| 8,600→10,700 | 浮字、彈窗 | +12、魚群、自己的魚數 | 魚群沿拋物線飛向自己的位置，收齊時魚數由 18 到 30，目的地爆小金星。APK 群飛上限 6 尾，起飛相隔約 67 ms，單尾飛行 567 ms。 | 飛行時間曲線 (0.42, 0, 0.58, 1)【APK】，數字單向遞增【建議】 | 【實測】[Gemini · 02_rank_top1_L14.mp4](Meowdoku測試/run_gemini/videos/02_rank_top1_L14.mp4) 8.6–10.7s；【APK】[rank_streak_fish_show.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/view/other/rank_streak_fish_show.gdc.txt) |

**特效素材規格**　【APK】原包 assetPackInstallTime.apk 內 assets/scripts/module/game/view/game_page.gdc 原行 229／232／235 將 rank_fish_fly_start／interval／dur 設為 1.1／0.083／0.4 秒。_play_rank_flight_fish 原行 1027–1045 逐一排程剩魚，原行 1253 以該時長飛到收集槽。主線場景沿用預設值。另一組 rank_fly_* 在原行 216／219／222 為 1.25／0.05／0.5 秒，未用於這段剩魚動畫。工作區可對照[game_page.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/game_page.gdc.txt)和[主線 GamePage 場景索引](Meowdoku測試/analysis/text/assets/.godot/exported/133200997/export-9e4ca254d9d4bb7aed0de6180c999f55-game_page.scn.txt)；原行號來自原包 GDSC 符記。【APK】第二段倍率區 MAX_FISH 為 6，升檔分支起飛間隔 67 ms，同檔分支為 66.7 ms（原行 68、80、154～165），_FLY_DUR 為 0.567 秒，_FLY_TIMING 控制時間進度。[rank_streak_fish_show.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/view/other/rank_streak_fish_show.gdc.txt)。【建議】第一段替身數等於實際剩魚，第二段用至多六枚表達群飛，+N 顯示完整入帳量。魚寬約螢幕 4%，先向上扇開 40–70° 再沿空間曲線收束。尾光加亮、長度約一尾魚，目的地 4–6 顆短星、0.2 秒。  
**文字樣式**　【建議】乘數緊貼魚群起點，+N 用橘金粗字加白邊，字高約螢幕寬 6%；總額固定在自己列的魚圖示旁。精簡版直接寫「3 魚 × 4 ＝ +12｜累計 30」。  
**音效／震動**　【APK】有三階收魚音、排行計數音及 RANK_SETTLE_COLLECT 觸覺事件。[sound_manager.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt)、[vibrate_manager.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/common/vibrate_manager.gdc.txt)。【建議】首尾魚落槽各一音、總額定稿時一記輕震，避免十二尾各響一次。  
**強度分級與降級**　【建議】強。精簡版在側欄與自己列間做兩次局部亮框，直接顯示公式與最終值；點略過也要套用同一結算。  
**讓位規則**　【建議】先確認本局 +N，再由 D3 處理換位。金魚關先完成 C7 的 1→5 兌換；重試局取實際倍率。玩家保有榜首時仍可看數字入帳。  
**常見做壞的樣子**　【建議】① 光尾飛去關內 Score，造成兩套分數混淆。② 排行列在魚到達前換位，飛魚落在別人身上。③ 快轉再重進使魚重複計入。  
**Meowdoku 參考**　【實測】[GPT · R18_rank.png](Meowdoku測試/run_gpt/shots/R18_rank.png)（剩 2 魚 ×2）、[GPT · RankSettlement31.mp4](Meowdoku測試/run_gpt/videos/RankSettlement31.mp4) 11.2–13.48s（重試 ×1）、[GPT · Rank100.mp4](Meowdoku測試/run_gpt/videos/Rank100.mp4) 3.59–8.39s（滿倍率 +15）。

### D3 名次變化頁與依名次文案

**觸發**　排行入帳時取出更新前後的自己名次與魚數；依升位、持平、登頂選本次動作與一句短評。【實測】[Gemini · 02_rank_top1_L14.mp4](Meowdoku測試/run_gemini/videos/02_rank_top1_L14.mp4) 7.5–11.8s、[Gemini · 13_level30_clear_rank.mp4](Meowdoku測試/run_gemini/videos/13_level30_clear_rank.mp4) 8.4s；【APK】[rank_encourage_text.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/core/rank_encourage_text.gdc.txt)  
**倫理等級**　🟢 一般。沿用 D1 的模擬身分標示；稱讚以畫面上的真正位次為準。【建議】

**分鏡時間軸**　第 14 關，採影片時間。下方清單與上方頒獎台共用同一份排序。【建議】

| 時間 (ms) | 圖層 | 元素 | 動作（位移／縮放／透明度／顏色／旋轉） | 緩動 | 來源 |
|---|---|---|---|---|---|
| 7,500 | 彈窗 | 舊榜位、前三名、其餘列 | 顯示上方 2／1／3 頒獎台、其下排行列與玩家頭像；以舊值開始 D2。 | 列從小幅偏移回正【建議】 | 【實測】[Gemini · 02_rank_top1_L14.mp4](Meowdoku測試/run_gemini/videos/02_rank_top1_L14.mp4) 7.5s、[GPT · R18_rank.png](Meowdoku測試/run_gpt/shots/R18_rank.png) |
| 10,700→11,800 | 彈窗、浮字 | 自己列、升位箭頭、金柱 | 總額到位後，自己的名牌與頭像抬升至正確柱位；到頂才爆金星、撒彩帶。其他受影響的列讓出位置。 | 路徑先快後慢，落位輕壓再回彈【建議】 | 【實測】[Gemini · 02_rank_top1_L14.mp4](Meowdoku測試/run_gemini/videos/02_rank_top1_L14.mp4) 10.7–11.8s；【APK】[rank_activity_change_page_v2.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/view/rank_activity_change_page_v2.gdc.txt) |
| 11,800 起至確認 | 彈窗 | 貓耳氣泡、最終排行、繼續 | 登頂後顯示第一名文案，自己列定住，下方保留 Tap to Continue，等點擊才退出。 | 氣泡淡入【建議】 | 【實測】[Gemini · 02_rank_top1_L14.mp4](Meowdoku測試/run_gemini/videos/02_rank_top1_L14.mp4) 11.8–15.0s、[GPT · Victory31.mp4](Meowdoku測試/run_gpt/videos/Victory31.mp4) 0–0.7s |

**特效素材規格**　【建議】列表到頒獎台共用同一個頭像視覺替身，起點與終點取實際容器位置。首次登頂左右各發 8–12 條彩帶，寬約螢幕 0.6%、向內上 30–60°，0.7–1.1 秒淡去；一般透明混合，落點金星加亮，無長拖尾。持平只亮自己列。  
**文字樣式**　【APK】文案可按第一、前三、前十、前十五、前五十與名次差選取。[rank_encourage_text.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/core/rank_encourage_text.gdc.txt)。【建議】標題下留貓耳氣泡，字高約螢幕寬 3.8%，固定最多兩行；升位寫「升至第 3 名」，持平寫「守住第 1 名」。本人列用「我」和實底色，避免只靠箭頭。  
**音效／震動**　【APK】有 RANK_RISE_UP、RANK_RISE_DOWN、RANK_CHANGE_DROP。[sound_manager.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt)、[vibrate_manager.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/common/vibrate_manager.gdc.txt)。【建議】從舊位抬起時上行音，落位時一次輕震，登頂用單個終止和弦。  
**強度分級與降級**　【建議】一般升位強、首次登頂可全螢幕慶祝。精簡版立即更新最終排序，自己列放「第 4 → 第 1」，停到確認；同名次無上升動畫。  
**讓位規則**　【建議】D2 吸附後才交給 D3，彈幕讓開名牌與短評。若同時達到里程碑，先停在可讀的最終榜位，點繼續才進 C3。  
**常見做壞的樣子**　【建議】① 名次不變仍每關都播「登頂」。② 自己已移到柱上，清單仍多出第二個本人。③ 排名過門檻時氣泡逐列輪播而非說出結果。  
**Meowdoku 參考**　【實測】[Gemini · 02_rank_top1_L14.mp4](Meowdoku測試/run_gemini/videos/02_rank_top1_L14.mp4) 10.7–15.0s、[GPT · R12_rank.png](Meowdoku測試/run_gpt/shots/R12_rank.png)。第 31 關第 4 名與第 1 名兩端跨片，中間換位細節未確認。【實測】[GPT · RankSettlement31.mp4](Meowdoku測試/run_gpt/videos/RankSettlement31.mp4) 8.8–13.48s、[GPT · Victory31.mp4](Meowdoku測試/run_gpt/videos/Victory31.mp4) 0–0.7s。

### D4 段位聯賽與 3D 雕像

**觸發**　開啟聯賽頁，上半部展示可瀏覽的段位雕像，下半部保留當期榜單。已達段位顯示實色，未達段位加鎖與門檻星數。實玩只看到預覽，尚未跨賽期驗證升段、掉段演出。【實測】[GPT · HomeLeague.mp4](Meowdoku測試/run_gpt/videos/HomeLeague.mp4) 1.5–4.6s、[GPT · FinalLeague200.mp4](Meowdoku測試/run_gpt/videos/FinalLeague200.mp4) 2.41–6.13s、[GPT · post30_tier9.png](Meowdoku測試/run_gpt/shots/post30_tier9.png)  
**倫理等級**　🟡 謹慎。久未上線可按日扣星（1～20 星），離線跨賽期又有丟獎分支，玩家可能在不知情下失去段位或獎勵。【APK】[rank_tier_rules.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/core/rank_tier_rules.gdc.txt)、[rank_activity_manager.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/rank_activity_manager.gdc.txt)。【建議】在參賽與規則頁事先列出起算日、扣星量與大段保底，離線結算提供可復查的待領結果。回流以一張摘要交代舊星數、異動與目前段位。

**分鏡時間軸**　前兩列採輪播實錄時間。後續升段、發獎與回流處理以各自結果確認為零點，跨賽期演出未錄到。

| 時間 (ms) | 圖層 | 元素 | 動作（位移／縮放／透明度／顏色／旋轉） | 緩動 | 來源 |
|---|---|---|---|---|---|
| 1,800 | 彈窗 | Iron、Bronze、榜單 | 上方聚焦已達段位雕像，在旁露出下一座；底下榜位仍可讀。 | 初次定位後靜止【建議】 | 【實測】[Gemini · 15_league_carousel_dc.mp4](Meowdoku測試/run_gemini/videos/15_league_carousel_dc.mp4) 1.8s、[GPT · R200_league.png](Meowdoku測試/run_gpt/shots/R200_league.png) |
| 4,500→9,000 | 彈窗 | 中央雕像、側像、鎖 | 左右滑動，側像滑向中央並放大，段位光暈換色；鎖和門檻跟著各自雕像移動，最後停在 Legend。 | 跟手拖曳、放手吸附最近可停位置；有速度與彈簧參數【APK】 | 【實測】[Gemini · 15_league_carousel_dc.mp4](Meowdoku測試/run_gemini/videos/15_league_carousel_dc.mp4) 4.5–9.0s；【APK】[rank_tier_carousel.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/view/other/rank_tier_carousel.gdc.txt) |
| 升段確認後 0→720【建議】 | 彈窗 | 真正獲得的新段位 | 先顯示實得星數，再移走中央鎖頭，顯示「已晉升」與新段位名；只在獲得結果後播。 | 解鎖淡出、雕像 easeOutCubic【建議】 | 【建議】時長與示例；【APK】[rank_league_statue.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/view/other/rank_league_statue.gdc.txt) 有解鎖特效節點，實機升段未確認 |
| 獎勵確認 0→350【建議】 | 榜列→彈窗 | 前三名寶箱、星數、開箱按鈕 | 預覽依名次顯示紅／藍／綠箱與 +20／+15／+10 星；結算資格確認後才啟用領取。揭出定位／提示與數量，雙倍廣告另作明示選項。首名在獎品下可預覽進化頭像框。 | 開蓋一次，獎品淡入【建議】 | 【實測】獎品預覽 [GPT · post30_prize.png](Meowdoku測試/run_gpt/shots/post30_prize.png)；【APK】[rank_gift_cell.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/view/rank_gift_cell.gdc.txt)；【建議】開箱分鏡與按鈕排法 |
| 回流發生扣星時 0→200【建議】 | 彈窗 | 昨次段位／星數、本次扣除、目前段位 | 顯示經過天數、實際扣星量與套用保底後的段位。玩家確認再顯示目前雕像。 | 原位淡入，數字靜止【建議】 | 【APK】[rank_tier_rules.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/core/rank_tier_rules.gdc.txt)；【建議】摘要與大段保底，未實錄 |

**特效素材規格**　【建議】每階準備有前後景質感的角色雕像、獨立底座／銘牌、鎖、背景柔光；可用同角度預渲染圖實作。中央寬約螢幕 26–34%，側像縮至中央的 75–85%。金、冰藍與紅金以道具輪廓再區別。瀏覽時粒子 0、無拖尾，側像一般透明混合。【APK】白銀至傳奇八段各有獨立待機場景，雕像具有 IdleEffect_Up／Down 節點。Glory／Legend 用寶石遮片與加色掃光，著色器設掃光 2.65 秒、間隔 1.35 秒。[rank_league_statue.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/view/other/rank_league_statue.gdc.txt)、[gem_shine_baked_flow.gdshader.txt](Meowdoku測試/analysis/text/assets/assets/effect/shader/gem_shine_baked_flow.gdshader.txt)。【建議】完整版只開中央雕像的動態材質；低階機關閉寶石掃光與雙層待機，保留輪廓和底座。【實測】[Gemini · 15_league_carousel_dc.mp4](Meowdoku測試/run_gemini/videos/15_league_carousel_dc.mp4) 4.5–9.0s。  
**文字樣式**　【建議】段位名放底座，星數與鎖緊貼雕像；「目前 0 星」另置固定列，和「解鎖需 2,500 星」清楚分開。冠軍框另寫「目前外觀／下次進化」，預覽不觸發解鎖。【APK】frame_0100 有基本框及 _1～_10 共 11 種外觀，依奪冠次數進化。[APK 素材索引](Meowdoku測試/analysis/index.txt)、[合併報告 §5.3](Meowdoku測試/最終報告.md)。【建議】字高約螢幕寬 3.8–4.5%，深色實底或有襯底的白字。  
**音效／震動**　【建議】手指滑動時安靜，每次最終吸附僅一聲刻度音；真正升段才配短號與一次中震。【APK】音效管理器列有 RANK_TIER_PROGRESS_UP 及 RANK_TIER_NEXT。[sound_manager.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt)。  
**強度分級與降級**　【建議】瀏覽中、升段強。精簡版保留前後切換鍵與單張段位圖，立即換圖與標籤，停用動態材質和慣性。  
**讓位規則**　【建議】橫向拖曳只動雕像區，縱向捲動只動榜單；可在吸附途中再次拖動。點預覽鎖像不啟動獲獎演出。  
**常見做壞的樣子**　【建議】① 下方榜單跟上方輪播一起滑走。② 看鎖像卻出現授勳提示，使人以為已取得。③ 鎖或段位名晚一幀，短暫套在別座雕像。  
**Meowdoku 參考**　【實測】[GPT · HomeLeague.mp4](Meowdoku測試/run_gpt/videos/HomeLeague.mp4) 2.6–3.5s、[Gemini · 15_league_carousel_dc.mp4](Meowdoku測試/run_gemini/videos/15_league_carousel_dc.mp4) 1.8–9.0s、[GPT · post30_tier9.png](Meowdoku測試/run_gpt/shots/post30_tier9.png)。

### D5 擬真社交：在線狀態、按讚彈幕

**觸發**　原作榜列顯示在線狀態；結算時以雙軌彈幕提示按讚，勝利頁也會飄過關卡評價。對手狀態、按讚與排程由本機模組產生。【實測】[Gemini · 15_league_carousel_dc.mp4](Meowdoku測試/run_gemini/videos/15_league_carousel_dc.mp4) 1.8s、[Gemini · 02_rank_top1_L14.mp4](Meowdoku測試/run_gemini/videos/02_rank_top1_L14.mp4) 7.5–15.0s、[Gemini · 03_win_celebration_L14.mp4](Meowdoku測試/run_gemini/videos/03_win_celebration_L14.mp4) 2.9–5.1s；【APK】[rival_online.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/rival/core/rival_online.gdc.txt)、[rank_like_logic.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/core/rank_like_logic.gdc.txt)  
**倫理等級**　🔴 高風險。**透明替代做法**　【建議】真人服務只在收到真實事件時顯示「玩家讚了你」並更新讚數。單機版改成「貓咪教練為你喝采」和角色圖示，狀態改為「電腦挑戰中」，把角色鼓勵與真人讚數分欄。

**分鏡時間軸**　榜單、勝利頁與局內均有觀察。製作單機版時將文字換成上述角色語氣。【建議】

| 時間 (ms) | 圖層 | 元素 | 動作（位移／縮放／透明度／顏色／旋轉） | 緩動 | 來源 |
|---|---|---|---|---|---|
| 榜頁 1,800 起 | 彈窗 | 頭像下方狀態膠囊 | 前排出現綠色 Playing now 狀態，列內另有愛心統計；狀態不隨名牌漂移。 | 靜止【建議】 | 【實測】[Gemini · 15_league_carousel_dc.mp4](Meowdoku測試/run_gemini/videos/15_league_carousel_dc.mp4) 1.8s、[GPT · R18_rank.png](Meowdoku測試/run_gpt/shots/R18_rank.png) |
| 結算片 7,500→15,000 | 橫幅（排行彈窗內） | 貓爪框、署名、愛心 | 短條自右向左橫越兩個高度，展示單一或彙整的喝采；來源與內容同條。 | 勻速沿同一水平線【建議】 | 【實測】[Gemini · 02_rank_top1_L14.mp4](Meowdoku測試/run_gemini/videos/02_rank_top1_L14.mp4) 7.5–15.0s、[GPT · R13_rank.png](Meowdoku測試/run_gpt/shots/R13_rank.png) |
| 勝利片 2,900→5,100 | 全螢幕慶祝內的上緣橫幅 | 關卡評價 | 主按鈕全亮後，頂端另有對本關的評價掠過；與對人的喝采文字要區隔。 | 左移，出可視區即收【建議】 | 【實測】[Gemini · 03_win_celebration_L14.mp4](Meowdoku測試/run_gemini/videos/03_win_celebration_L14.mp4) 2.9–5.1s |
| 局內，時間未記錄 | HUD 上方橫幅 | 他人用時文字 | Gemini 第二輪筆記記到「75S7BO … 122 seconds! 🍀」橫穿局內規則卡上方。單機移植用可核對的個人紀錄，並提供關閉開關。 | 勻速橫移或靜態一句【建議】 | 【實測】[Gemini 重裝續測附註](Meowdoku測試/run_gemini/notes.md)、[Gemini 報告 §4.1](Meowdoku測試/run_gemini/report.md) 第 176 行；無獨立時間碼；移植為【建議】 |

**特效素材規格**　【建議】貓爪九宮格框、愛心、狀態膠囊各一；無粒子、無拖尾，一般透明混合。橫幅依字數伸展至螢幕寬 68% 上限，軌道間留半個字高；起訖點設在裁切區外，通過速度約每秒 25–35% 螢幕寬。  
**文字樣式**　【建議】米色底配深棕字、字高約螢幕寬 3.6%，無重描邊；長名省略並保留「為你喝采」或「喜歡這個關卡」。在線、電腦與未知狀態均有文字，避免只靠綠點。  
**音效／震動**　【建議】背景彈幕與狀態更新靜音、無震動。本人主動點讚時才播放一個輕點音，愛心由空心變實心。  
**強度分級與降級**　【建議】弱。完整版最多雙軌；精簡版以單行靜態摘要承接有效事件。減少動態可關閉橫移與裝飾愛心。  
**讓位規則**　【建議】先把 24 小時賽季倒數、D2 倍率、D3 自己列、短評與繼續鈕畫入禁入區。局內另設盤外安全帶，留開生命、規則卡與所有可操作處，可在設定關閉彈幕。沒有安全軌道就併成一則摘要；離頁清掉視覺佇列，已讀通知不重播。  
**常見做壞的樣子**　【建議】① 角色自動喝采卻計入真人愛心。② 爪框蓋住資訊；原作的「（某玩家）clapped for you」橫條確實遮到 Leaderboard 標題下方倒數數字的上半部。【實測】[GPT · R13_rank.png](Meowdoku測試/run_gpt/shots/R13_rank.png)。③ 收到多條時連震或反覆打斷螢幕閱讀器。  
**Meowdoku 參考**　【實測】[GPT · R13_rank.png](Meowdoku測試/run_gpt/shots/R13_rank.png)、[GPT · R18_rank.png](Meowdoku測試/run_gpt/shots/R18_rank.png)、[Gemini · 02_rank_top1_L14.mp4](Meowdoku測試/run_gemini/videos/02_rank_top1_L14.mp4) 7.5–15.0s。

### D6 本機產生的社會證明數字（百分比、參與人數）

**觸發**　原作可在開局橫幅、勝利短句或每日挑戰元件展示百分比或人數。開局詞庫含本機亂數取樣；每日參與數模組使用日期、時段曲線及裝置雜湊。每日人數的實際入場分鏡未確認。【實測】[Gemini · 12_hard_intro_L30.mp4](Meowdoku測試/run_gemini/videos/12_hard_intro_L30.mp4) 5.5–7.3s、[GPT · R18_win.png](Meowdoku測試/run_gpt/shots/R18_win.png)；【APK】[start_toast_text_pool.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/start_toast_text_pool.gdc.txt)、[dc_players_count.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/daily/model/dc_players_count.gdc.txt)  
**倫理等級**　🔴 高風險。**透明替代做法**　【建議】單機版顯示可重算的個人資料，如「本關 9 步找到 9 隻貓」或「比自己的最佳紀錄快 8 秒」。有真實群體資料才標示群體比較，附統計期間、樣本量與比較口徑；樣本不足改回個人成績。

**分鏡時間軸**　前兩列是不同情境的實測，第三列是每日挑戰的透明替代介面。

| 時間 (ms) | 圖層 | 元素 | 動作（位移／縮放／透明度／顏色／旋轉） | 緩動 | 來源 |
|---|---|---|---|---|---|
| 開局片 5,500→8,200 | 橫幅 | 深色難度條、52.6% | 爪印退後才橫跨盤面，難度名與比例分行；到 8.2 秒已退。單機版此處可放實際盤面特徵。 | easeOutCubic 滑入、淡出【建議】 | 【實測】[Gemini · 12_hard_intro_L30.mp4](Meowdoku測試/run_gemini/videos/12_hard_intro_L30.mp4) 5.5–8.2s；【建議】替代內容 |
| 勝利頁，按鈕前 | 全螢幕慶祝 | 百分比或個人短句 | 原作例為「Beat 97.6% of players!」，百分比綠字；短句固定在角色與下一關之間。 | 本局數字直接排版，不做快速跳號【建議】 | 【實測】[GPT · R18_win.png](Meowdoku測試/run_gpt/shots/R18_win.png)；【建議】數字行為 |
| 日挑資訊就緒後 0→180【建議】 | HUD | 參與統計或個人完賽列 | 有資料時用一行淡入「近 7 日已完成 X 人，統計至……」；離線顯示「本機已完成 N 次」。 | 線性透明度【建議】 | 【建議】替代文本與時長；【APK】[dc_players_count.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/daily/model/dc_players_count.gdc.txt) 僅證明本機數值生成 |

**特效素材規格**　【建議】單張深灰漸層襯板或底框與一個圖示，使用一般透明混合；粒子 0、無發射與拖尾。只強調一個可驗證數字，不做持續跳動的「即時」人頭計數。  
**文字樣式**　【建議】正文約螢幕寬 4%，結論數字略粗，數字與 %／人／秒成組換行；高亮仍需與背景有明暗差。若允許展開，明列日期、樣本和分母；虛構角色評語可直接寫「教練評語」。  
**音效／震動**　【建議】橫幅、數字刷新、人數展示均靜音無震動；若確有個人新紀錄，可在紀錄徽章落定時使用一次短音。  
**強度分級與降級**　【建議】弱至中。精簡版僅保留一行靜態個人成績。若缺資料，保留關號或完賽狀態即可。  
**讓位規則**　【建議】順位在 C2、C5、免費教學及 B2 之後；若玩家已操作則回收到關後摘要，每局最多一個比較說法。  
**常見做壞的樣子**　【建議】① 將本機抽出的 52.6% 標成全球首通率。② 離線時仍播放「剛加入」跑馬燈。③ 把上一關的零錯步數套到本關或不同模式。  
**Meowdoku 參考**　【實測】[Gemini · 08_hard_intro_L20.mp4](Meowdoku測試/run_gemini/videos/08_hard_intro_L20.mp4) 5.7–6.5s、[Gemini · 10_mouse_unlock_L21.mp4](Meowdoku測試/run_gemini/videos/10_mouse_unlock_L21.mp4) 2.7–3.6s、[GPT · R18_win.png](Meowdoku測試/run_gpt/shots/R18_win.png)。【APK】[start_toast_text_pool.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/start_toast_text_pool.gdc.txt)、[dc_players_count.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/daily/model/dc_players_count.gdc.txt)。

<a id="group-e"></a>

**E　留存**

### E1 首勝每日連勝打卡＋分段禮盒＋補簽

**倫理等級**　🟡 謹慎。補簽涉及看廣告，並列顯示「補簽」與「從今天開始」兩種結果。【建議】

**觸發**　當天首場合資格的勝利，在一般勝利頁之前打卡。同日再打開首頁毛線球可查看紀錄。【實測】[GPT · L01_streak_end.png](Meowdoku測試/run_gpt/shots/L01_streak_end.png)、[GPT · HomeLeague.mp4](Meowdoku測試/run_gpt/videos/HomeLeague.mp4) 8.2s。補簽分支只在程式中確認。【APK】[streak_revive_flow.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/daily_streak/view/streak_revive_flow.gdc.txt)

**分鏡時間軸**（以點下毛線球為 0；禮盒、補簽兩列各自從玩家選擇起算）

| 時間 (ms) | 圖層 | 元素 | 動作（位移／縮放／透明度／顏色／旋轉） | 緩動 | 來源 |
|---|---|---|---|---|---|
| 0–220 | 全螢幕慶祝 | 毛線球 | 置中，從淡色平面圖交疊換為鮮橘立體圖；羽毛從球心向上展開 | easeOutQuad | 【建議】轉場、展羽與時值；【實測】前後造型見 [GPT · L01_result.png](Meowdoku測試/run_gpt/shots/L01_result.png)、[GPT · L01_streak.png](Meowdoku測試/run_gpt/shots/L01_streak.png) |
| 220–620 | 全螢幕慶祝 | 線球、天數、週曆 | 線球與天數一起上移騰出下半頁；當日格換白勾；其餘日期和兩個禮盒保持定位 | easeInOutCubic | 【建議】時序；【實測】完成版 [GPT · L01_streak_end.png](Meowdoku測試/run_gpt/shots/L01_streak_end.png) |
| 禮盒日 0–500 | 彈窗 | 當日格、獎品 | 從當日格放大盒身、向上掀蓋，原地展開「品項 × 數量」；普通領取及自選廣告加倍同時可選 | easeOutCubic | 【建議】分鏡；【APK】禮盒有登場與循環 [streak_gift_cell.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/daily_streak/view/streak_gift_cell.gdc.txt) |
| 補簽結果 0–240 | 彈窗 → HUD | 缺日格 | 收到補簽成功才把虛線圈換實勾，另標「已補簽」；放棄時直接顯示新週期的今天 | 淡入，線性 | 【建議】時長與畫法；【APK】恢復／放棄分支 [streak_revive_flow.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/daily_streak/view/streak_revive_flow.gdc.txt) |

**特效素材規格**　線球各備待點與已點兩張同外框圖、透明羽毛與勾選圖。禮盒備盒身、蓋、獎品三層。以普通透明混合，粒子 0、無拖尾。【建議】

**文字樣式**　畫面由上而下排列橘色大數字、星期列、明日提示「Return tomorrow, Keep your streak!」，最下方是橘底白字 Continue。星期列以橘色標今天，其餘星期為棕色。【實測】[GPT · L01_streak_end.png](Meowdoku測試/run_gpt/shots/L01_streak_end.png)、[Gemini · L01_streak_00.png](Meowdoku測試/run_gemini/shots/L01_streak_00.png)。天數字高取螢幕寬 12–15%，日期取 3.4–4%，深字配淺底、無描邊陰影。天數與線球成組移動，星期固定。【建議】

**音效／震動**　點球及禮盒分別有 `STREAK_FIRST_CLICK`、`STREAK_GIFT` 觸點。【APK】[streak_page.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/daily_streak/view/streak_page.gdc.txt)、[streak_gift_cell.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/daily_streak/view/streak_gift_cell.gdc.txt)。點球用一次輕觸與短撥弦，禮盒開啟才播清脆二音；補簽離開靜音。【建議】

**強度分級與降級**　全螢幕；完整版分兩段揭示，精簡版直接顯示線球、今日勾、實際禮盒位置與繼續按鈕。【建議】

**讓位規則**　第一關打卡先於勝利；重看紀錄不重授獎。禮盒或補簽選項先結束，再恢復打卡頁焦點。【實測】[GPT · L01_streak_end.png](Meowdoku測試/run_gpt/shots/L01_streak_end.png)、[GPT · L01_win.png](Meowdoku測試/run_gpt/shots/L01_win.png)。【建議】焦點處理。

**常見做壞的樣子**　把禮盒圖烘在固定星期，切組後標錯日；補簽尚在查核就把天數加上；普通領取比廣告按鈕晚亮。【建議】

**Meowdoku 參考**　首週從首次打卡當日排起。兩方第一輪都從週二開始，GPT 的禮盒在第 4、7 格（週五、週一），Gemini 在第 3、7 格（週四、週一）。Gemini 隔日重裝後從週三開始，禮盒仍在第 3、7 格。兩方都未錄到跨日領禮或補簽。【實測】[GPT · L01_streak_end.png](Meowdoku測試/run_gpt/shots/L01_streak_end.png)、[Gemini · L01_streak_00.png](Meowdoku測試/run_gemini/shots/L01_streak_00.png)、[Gemini · 16_popups_settings_profile.mp4](Meowdoku測試/run_gemini/videos/16_popups_settings_profile.mp4) 7.0s。星期起點取自儲存的起始星期，禮盒依分組的週期格次配置。【APK】[streak_data.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/daily_streak/model/streak_data.gdc.txt)、[streak_page.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/daily_streak/view/streak_page.gdc.txt)。

### E2 每日挑戰（日期盤＋計時）

**倫理等級**　🟢 一般。**觸發**　玩家點首頁「每日挑戰」，直接進入當日日期盤，生命條旁顯示正計時。【實測】[Gemini · 15_league_carousel_dc.mp4](Meowdoku測試/run_gemini/videos/15_league_carousel_dc.mp4) 13.5–16.5s。

**分鏡時間軸**（以下為 DailyEntry 片首座標）

| 時間 (ms) | 圖層 | 元素 | 動作（位移／縮放／透明度／顏色／旋轉） | 緩動 | 來源 |
|---|---|---|---|---|---|
| 1700 | HUD | 首頁入口 | 主線鈕下保留獨立挑戰鈕；入口下方呈現今日剩餘時間 | 靜態讀值 | 【實測】[GPT · DailyEntry.mp4](Meowdoku測試/run_gpt/videos/DailyEntry.mp4) 1.7s、[GPT · R171_home.png](Meowdoku測試/run_gpt/shots/R171_home.png) |
| 3300 | 盤面、HUD | 彩格、日期、碼表 | 盤格由左向右以斜波長出；日期取代主線關號，碼表已走動 | 【建議】逐格 easeOutQuad | 【實測】[GPT · DailyEntry.mp4](Meowdoku測試/run_gpt/videos/DailyEntry.mp4) 3.3s、[GPT · post30_daily.png](Meowdoku測試/run_gpt/shots/post30_daily.png) |
| 4100–5800 | 橫幅 | Challenge | 盤心深色橫帶顯示橘標與白色短句；到後一取樣點橫幅已退，碼表仍在 | 【建議】兩端各 120–180 ms 淡入淡出 | 【實測】[GPT · DailyEntry.mp4](Meowdoku測試/run_gpt/videos/DailyEntry.mp4) 4.1、5.8s |

**特效素材規格**　碼表、靶心、日期標籤分圖；共用盤格尺寸。橫幅寬同盤，兩端柔化；粒子 0，普通透明，無拖尾。【建議】

**文字樣式**　碼表「00:02」棕字配白膠囊，置於魚右側；棋盤中段為橘色挑戰標與白字。【實測】[GPT · post30_daily.png](Meowdoku測試/run_gpt/shots/post30_daily.png)。碼表用等寬數字、字高取螢幕寬 4–5%，無描邊陰影。入口寫「今日剩餘」，盤內寫「已用時間」，兩處都留足數字位數。【建議】

**音效／震動**　點入口一聲輕按，可選輕觸；開始及逐秒更新靜音、無震。【建議】

**強度分級與降級**　中。完整版用盤格波次與短橫幅；精簡版直出日期和碼表，將挑戰標固定在頂部。競速模式以首次可操作幀為計時起點。【建議】

**讓位規則**　將挑戰橫幅排在展盤後；玩家第一筆輸入立即收掉橫幅。若出現系統暫停，計時依該模式既定規則恢復，讀值留在原槽。【建議】

**常見做壞的樣子**　入口倒數和局內正計時都寫「時間」；橫帶遮住第一手；秒數換位使生命條抖動。【建議】

**Meowdoku 參考**　12/01 畫面有日期、生命、已用時間與挑戰橫幅；12/02 的錄影片段可見碼表 00:01 → 00:03。【實測】[GPT · post30_daily.png](Meowdoku測試/run_gpt/shots/post30_daily.png)、[Gemini · 15_league_carousel_dc.mp4](Meowdoku測試/run_gemini/videos/15_league_carousel_dc.mp4) 13.5–16.5s。

### E3 限時收集活動掛在主線上（派數）

**倫理等級**　🟡 謹慎。活動剩餘時間、獎品試用期限各佔一列，從實際時鐘讀值。【建議】

**觸發**　活動開放後，在首頁介紹「通關收派」，主線勝利更新下一關按鈕下的進度；滿格才開禮盒。【實測】[GPT · HarvestIntro51.mp4](Meowdoku測試/run_gpt/videos/HarvestIntro51.mp4) 1.43s、[GPT · HarvestWin51.mp4](Meowdoku測試/run_gpt/videos/HarvestWin51.mp4) 2.77s、[GPT · Harvest69.mp4](Meowdoku測試/run_gpt/videos/Harvest69.mp4) 2.52–6.31s。

**分鏡時間軸**（各列使用所列影片片首）

| 時間 (ms) | 圖層 | 元素 | 動作（位移／縮放／透明度／顏色／旋轉） | 緩動 | 來源 |
|---|---|---|---|---|---|
| 1430；另片 1530 | 彈窗 → 盤面 | 首頁說明、Got it | 說明列出主線任務、獎品預覽、倒數；確認後卡退、新盤長出 | 【建議】交疊淡出 150–200 ms | 【實測】[GPT · HarvestIntro51.mp4](Meowdoku測試/run_gpt/videos/HarvestIntro51.mp4) 1.43s、[GPT · HarvestRewards51.mp4](Meowdoku測試/run_gpt/videos/HarvestRewards51.mp4) 1.53s |
| 2770 | HUD | 下一關鈕下方派條 | 勝利貓與大標先入；進度 1/20、禮物、倒數與下一關按鈕同區顯示 | 【建議】填條 easeOutQuad | 【實測】[GPT · HarvestWin51.mp4](Meowdoku測試/run_gpt/videos/HarvestWin51.mp4) 1.89、2.77s |
| 2520 → 3860 → 5680 → 6310 | 全螢幕慶祝上方的獎勵覆層 | 進度條、禮盒、頭像 | 勝利鈕已現 → 壓暗背景、盒身放大 → 掀蓋飛出火雞頭像停在金光中央 → 顯示 Collect | 【建議】盒身 easeOutBack、獎品上移 easeOutCubic | 【實測】[GPT · Harvest69.mp4](Meowdoku測試/run_gpt/videos/Harvest69.mp4) 2.52、3.86、5.68、6.31s |
| 870 → 1810 | 獎勵覆層 → HUD | 試用造型、下一階進度 | 確認後收回覆層，返回原勝利頁，派條換成 0/40 | 【建議】150–200 ms 淡出 | 【實測】[GPT · Collect99.mp4](Meowdoku測試/run_gpt/videos/Collect99.mp4) 0.87、1.81s |

**特效素材規格**　備派、軌道、填條、盒身、盒蓋、獎品及柔光。盒蓋上移 0.10–0.15 個螢幕寬；獎品約 0.30–0.38 個螢幕寬。獎品背後只疊一張加亮光芒，最多 6 個細星向上扇出 60°、存活 250–400 ms、無拖尾。【建議】

**文字樣式**　進度用「當前／目標」置中，期限附時鐘。試用版紫緞帶 Trial 與「24:00」留在獎品正下方，橘鈕寫 Collect。【實測】[GPT · R99_harvestgift.png](Meowdoku測試/run_gpt/shots/R99_harvestgift.png)。進度白粗字加細深邊，字高取螢幕寬 3.5–4.5%；期限用靜態標籤，保留放大文字空間。【建議】

**音效／震動**　進度寫入時一聲輕點，滿格只在盒蓋掀開時播開箱音及一次中觸；點領取用較短確認音。【建議】

**強度分級與降級**　日常進度弱，達標全螢幕。精簡版即顯滿格 → 獎品靜態卡 → 下一階分母，保留「限時試用」與「領取」。【建議】

**讓位規則**　滿格先鎖定該次獎勵的顯示權，只有頂層的 Collect 可接收確認，結束後將焦點還給原勝利頁的下一關。每日挑戰或支線只有真能推進時才帶入此條。【建議】

**常見做壞的樣子**　播放禮盒時點穿底下的下一關；重開卡片再加一份獎；限時造型與永久造型使用相同標示。【建議】

**Meowdoku 參考**　頭像、試用造型、道具與頭像框共用揭獎流程；可對照老鼠 ×2 與框的實際停留幀。【實測】[GPT · Harvest69.mp4](Meowdoku測試/run_gpt/videos/Harvest69.mp4) 5.68–6.31s、[GPT · Harvest99.mp4](Meowdoku測試/run_gpt/videos/Harvest99.mp4) 5.30–6.05s、[GPT · Harvest139.mp4](Meowdoku測試/run_gpt/videos/Harvest139.mp4) 5.73–6.54s、[GPT · Harvest189.mp4](Meowdoku測試/run_gpt/videos/Harvest189.mp4) 5.76–6.52s。

### E4 首頁角色櫥窗（伴貓）

**倫理等級**　🟢 一般。**觸發**　返回有伴貓的首頁，角色入場後可點擊互動。節慶皮膚、獎勵氣泡依當期活動替換。【實測】[Gemini · 14b_home_idle_harvest.mp4](Meowdoku測試/run_gemini/videos/14b_home_idle_harvest.mp4) 1.2–6.6s、[GPT · R171_home.png](Meowdoku測試/run_gpt/shots/R171_home.png)。 常駐餵食分組以罐頭接點取代活動派條，基準每 10 勝可得 1 罐；另啟用飽食度的組別具有 24 小時衰減基準。常駐組的餵食演出未實測。【APK】[home_companion_system.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/home/core/home_companion_system.gdc.txt)、[home_companion_cat_config.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/home_companion_cat_config.gdc.txt)。

**分鏡時間軸**（節慶三列以影片片首起算，常駐餵食另從點罐頭起算）

| 時間 (ms) | 圖層 | 元素 | 動作（位移／縮放／透明度／顏色／旋轉） | 緩動 | 來源 |
|---|---|---|---|---|---|
| 1200 | 首頁背景、角色、HUD | Logo、伴貓、入口鈕 | Logo 逐字旋轉彈開；賓士貓自右側躍入，主線與日挑入口交錯淡入 | 【建議】位移拋物線，著地壓至 94% 再回正 | 【實測】[Gemini · 14b_home_idle_harvest.mp4](Meowdoku測試/run_gemini/videos/14b_home_idle_harvest.mp4) 1.2s |
| 2400–3600 | 角色上方、HUD | 右爪、思考泡泡 | 落地招手；派泡泡依角色頭側定位，禮物預覽依進度條末端定位 | 【建議】氣泡 0.9 → 1，easeOutQuad | 【實測】[Gemini · 14b_home_idle_harvest.mp4](Meowdoku測試/run_gemini/videos/14b_home_idle_harvest.mp4) 2.4–3.6s、[GPT · R171_home.png](Meowdoku測試/run_gpt/shots/R171_home.png) |
| 5500–6600 | 首頁角色 | 貓臉、雙手 | 待機呼吸、眨眼；點角色改為閉眼、歪頭、捧胸微笑，再回待機 | 【建議】2 個姿勢交疊 80–120 ms | 【實測】[Gemini · 14b_home_idle_harvest.mp4](Meowdoku測試/run_gemini/videos/14b_home_idle_harvest.mp4) 5.5–6.6s |
| 常駐餵食，點擊後 0–450【建議】 | 首頁角色前景、HUD | 罐頭、嘴部骨骼、飽食度條 | 啟用餵食時將罐頭沿曲線送至嘴部，切咀嚼動作；若啟用飽食度，再更新狀態條，低飽食時用飢餓待機 | 【建議】弧線前半升高、後半 easeInQuad 落至嘴邊 | 【APK】[home_companion_cat.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/home/view/home_companion_cat.gdc.txt) 有 food_drop_curve、food_fly_mouth_bone、satiety_bar 與 hungry_idle_clip；先後與時長【建議】 |

**特效素材規格**　角色將帽子、臉、眼瞼、手分層，腳掌共用接地點；泡泡與獎品各自可替換。最多 3 片秋葉，寬為螢幕寬 2–4%，斜向下飄 1.8–2.8 秒，普通透明、無拖尾，避開按鈕。【建議】 常駐版另備罐頭、嘴部掛點、普通／飢餓待機與飽食條；食物飛行目標須隨角色頭部姿勢更新。【APK】[home_companion_cat.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/home/view/home_companion_cat.gdc.txt)。【實測】節慶首頁的低對比貓頭與叉號棋盤底紋沿對角緩移，位於角色和按鈕後方。[Gemini · 14b_home_idle_harvest.mp4](Meowdoku測試/run_gemini/videos/14b_home_idle_harvest.mp4) 5.5–6.6s。

**文字樣式**　常態用圖示思考泡泡；期間與進度寫在角色下方短條。入口字維持高對比粗體、字高取螢幕寬 5–6%，不隨角色彈跳。【實測】圖示與位置 [GPT · R171_home.png](Meowdoku測試/run_gpt/shots/R171_home.png)。【建議】字級與動態。

**音效／震動**　腳落地可配短摩擦聲；點角色播一聲柔和回應、無震，連點時同時最多一聲。【建議】角色腳本含待機與點擊音源、聲音開關。【APK】[home_companion_cat.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/home/view/home_companion_cat.gdc.txt)

**強度分級與降級**　中；完整版跳入和待機，精簡用靜態姿勢、輕點換笑臉，獎品泡泡持續可讀。【建議】 省電或減少動態時先將棋盤底紋定格；餵食可直接切至咀嚼姿勢，保留罐頭庫存與適用的飽食值。【建議】

**讓位規則**　按鈕獨立命中區，手爪掠過也能按；彈窗或首次活動引導打開時暫停互動、收起一般泡泡。【建議】引導只打亮活動貓與說明。【實測】[GPT · HarvestHome51.mp4](Meowdoku測試/run_gpt/videos/HarvestHome51.mp4) 0.0–2.77s。

**常見做壞的樣子**　角色透明畫布擋住遊戲入口；每次點擊都重播整段飛入；獎品泡泡貼到角色身上，看不出它屬於哪個進度條。【建議】

**Meowdoku 參考**　正常首頁看入場與點擊；活動教學另可看歪頭、回正眨眼的兩個姿勢。【實測】[Gemini · 14b_home_idle_harvest.mp4](Meowdoku測試/run_gemini/videos/14b_home_idle_harvest.mp4) 1.2–6.6s、[GPT · HarvestHome51.mp4](Meowdoku測試/run_gpt/videos/HarvestHome51.mp4) 1.39–2.77s。

### E5 回流保護（流失 3 天以上）

**倫理等級**　🟢 一般。**觸發**　符合回歸資格且分組啟用時，可見歡迎動畫或文字；降難由選題處理。歡迎頁、難度調整、贈魚是可分開啟用的呈現，不預告固定贈送數量。【APK】[comeback_gate.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/comeback/core/comeback_gate.gdc.txt)、[returnee_level_policy.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game_state/returnee_level_policy.gdc.txt)、[game_page.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/game_page.gdc.txt)。兩輪未實測。

**分鏡時間軸**（以下為建議製作時值，歡迎與局內贈魚各自起算）

| 時間 (ms) | 圖層 | 元素 | 動作（位移／縮放／透明度／顏色／旋轉） | 緩動 | 來源 |
|---|---|---|---|---|---|
| 0–350 | 全螢幕慶祝 | 歡迎角色、暱稱 | 角色在原位抬頭，交疊顯示暱稱與「歡迎回來」；首幀提供回首頁入口 | easeOutCubic | 【建議】分鏡；【APK】首段影片、循環影片、暱稱與返回鍵 [comeback_welcome_page.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/comeback/view/comeback_welcome_page.gdc.txt) |
| 350 起至點擊 | 全螢幕慶祝 → 首頁 | 角色待機、按鈕 | 停在笑臉；點下即淡退到可操作的首頁。影片載入失敗直接顯示文字與返回鍵 | 【建議】退場 120–180 ms 線性 | 【建議】時序；【APK】有影片逾時後顯示結尾區的分支 [comeback_welcome_page.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/comeback/view/comeback_welcome_page.gdc.txt) |
| 局內贈品 0–1200 | 橫幅 → HUD | 贈魚提示、目的魚槽 | 先顯示實際贈量，讀完再把一枚魚圖示送到對應槽；狀態成功更新才點亮。若此次只調整題目，直接展盤 | 【建議】入槽 220–320 ms、easeInOutQuad | 【建議】時長；【APK】提示、飛魚、提交 [game_page.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/game_page.gdc.txt) |

**特效素材規格**　角色備單次進場、無縫待機及首幀靜態圖；光暈可用一張柔邊透明圖。贈魚只用單一魚圖加數量，普通透明，粒子 0、無拖尾。【建議】

**文字樣式**　程式後備字串有「Welcome home, {0}! I missed you!」與「I'm back!」，色碼含橘色 `#F19320`。【APK】[comeback_welcome_page.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/comeback/view/comeback_welcome_page.gdc.txt)。可採「歡迎回來，暱稱」；深色正文、粗體暱稱、字高取螢幕寬 4.5–5.5%，不加描邊；長名自動換行。調整題目時免加降級橫幅。【建議】

**音效／震動**　歡迎文字出現時可有短和弦，靜音設定先於影片套用；獎品入槽輕觸一次，普通開局不震。【建議】

**強度分級與降級**　歡迎完整版全螢幕、局內贈品中；精簡版首頁一句歡迎語，實際入帳顯示靜態數量。無歡迎、無贈品的分支直接回原流程。【建議】

**讓位規則**　帳號或系統視窗在上層時暫停歡迎片；回首頁後讓玩家主動選局；進局若有教學，贈魚等目的槽就位再演。【建議】歡迎頁有視窗被蓋住時暫停／恢復處理。【APK】[comeback_welcome_page.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/comeback/view/comeback_welcome_page.gdc.txt)

**常見做壞的樣子**　影片缺檔卡住返回鍵；改了題目卻說「你退步了」；以重播魚特效重複發獎。【建議】

**Meowdoku 參考**　未取得符合回歸條件的影片或截圖；歡迎角色動作、實際時長、魚的落點外觀均未確認。可核對資源識別字 `appear_video_path`、`loop_video_path`、`fly_return_reward_fish`。【APK】[comeback_welcome_page.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/comeback/view/comeback_welcome_page.gdc.txt)、[game_page.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/game_page.gdc.txt)

### E6 本機推播召回

**倫理等級**　🟡 謹慎。取得通知授權再安排提醒；允許拒絕、停用及調整提醒時間。【建議】

**觸發**　通知權限提示與實際送達是兩個事件。實測只看見 Android 權限框；連勝提醒排程有本機時間 19:00 和在地化標題、內文、音效欄位。【實測】[GPT · Notify41.mp4](Meowdoku測試/run_gpt/videos/Notify41.mp4) 0–1.44s。【APK】[streak_push_scheduler.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/push_streak/streak_push_scheduler.gdc.txt)

**分鏡時間軸**（授權列為 Notify41 片首，通知列為獨立事件）

| 時間 (ms) | 圖層 | 元素 | 動作（位移／縮放／透明度／顏色／旋轉） | 緩動 | 來源 |
|---|---|---|---|---|---|
| 0–690 | 系統彈窗 | 鈴鐺、允許／拒絕 | 原生白卡蓋住載入頁；玩家點拒絕 | 系統控制 | 【實測】[GPT · Notify41.mp4](Meowdoku測試/run_gpt/videos/Notify41.mp4) 0、0.69s、[GPT · R_notify.png](Meowdoku測試/run_gpt/shots/R_notify.png) |
| 1440–6530 | 載入頁 | 名言、進度條 | 權限框消失，繼續原來的貓頭進度條 | 原載入動作 | 【實測】[GPT · Notify41.mp4](Meowdoku測試/run_gpt/videos/Notify41.mp4) 1.44、6.53s |
| 排程到點／玩家點通知時 | 系統通知 → 遊戲頁 | App 圖示、標題、摘要 | 交給系統決定橫幅或通知中心樣式；點擊後開對應打卡入口，活動過期則到當日首頁 | 系統預設 | 【建議】導向與版面；【APK】排程與文案欄位 [streak_push_scheduler.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/push_streak/streak_push_scheduler.gdc.txt) |

**特效素材規格**　系統通知小圖用清楚剪影；遊戲內保留自己的識別色。通知與權限提示均無自製粒子或拖尾，不疊透明遮罩仿冒系統框。【建議】

**文字樣式**　沿用平台字級、色彩與換行，無自訂描邊陰影。標題「今天的挑戰已開放」，摘要揭示實際可做的事，鎖定畫面省略暱稱或戰績。【建議】

**音效／震動**　排程可見 `push_sound_g2_eve.wav`，兩輪未聽到通知音。【APK】[streak_push_scheduler.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/push_streak/streak_push_scheduler.gdc.txt)。送達音與震動遵循通知頻道和系統靜音；點通知不再疊播一聲。【建議】

**強度分級與降級**　授權為系統彈窗，送達由系統管理。精簡時以通知中心的一則文字取代聲響；關閉通知後遊戲內仍可進當日內容。【建議】

**讓位規則**　主動啟用「提醒我」時解釋用途再呼叫系統；拒絕後返回原頁。當日已完成時撤回未送出的舊提醒，從通知進入時延後其他可略過的首頁彈窗。【建議】

**常見做壞的樣子**　拒絕後立刻重彈；已完成仍提示快斷簽；從通知進入卻先被行銷連彈攔住。【建議】

**Meowdoku 參考**　冷啟動名言上的權限框、拒絕後回載入頁都有取樣；通知實際送達與點擊落地均未確認。【實測】[GPT · Launch41.mp4](Meowdoku測試/run_gpt/videos/Launch41.mp4) 13.06s、[GPT · Notify41.mp4](Meowdoku測試/run_gpt/videos/Notify41.mp4) 0–6.53s、[GPT · R_notify.png](Meowdoku測試/run_gpt/shots/R_notify.png)。

<a id="group-f"></a>

**F　商業化**

### F1 新手期廣告保護（Session、關卡門檻、冷卻、低階機）

**倫理等級**　🟢 一般。**觸發**　未達插頁條件時沿用正常局間過場；通過條件後，測試素材可在切進新盤前接管畫面。第一個工作階段未見插頁，GPT 重開後第 42 關首見。【實測】[GPT · Interstitial42.mp4](Meowdoku測試/run_gpt/videos/Interstitial42.mp4) 0–4.91s，關次見 [GPT 逐關筆記](Meowdoku測試/run_gpt/notes.md) 第 41–42 關。【APK】[base_game_page.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/base_game_page.gdc.txt) 含工作階段、裝置、冷卻與抽樣檢查。

**分鏡時間軸**（資格判定以局間換頁為 0；廣告實例使用 Interstitial42 片首）

| 時間 (ms) | 圖層 | 元素 | 動作（位移／縮放／透明度／顏色／旋轉） | 緩動 | 來源 |
|---|---|---|---|---|---|
| 判定 0 | 盤面 | 下一關入口 | 保護中沿用一般換頁，無等待遮罩、廣告空框或保護到期倒數 | 無專屬動畫 | 【建議】呈現；【APK】各門檻見 [base_game_page.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/base_game_page.gdc.txt) |
| 0 | 廣告 SDK 全螢幕 | 廣告、右上關閉 | 此幀已見廣告片尾及叉號；SDK 取得輸入焦點 | SDK 控制 | 【實測】[GPT · Interstitial42.mp4](Meowdoku測試/run_gpt/videos/Interstitial42.mp4) 0s；素材為測試廣告 |
| 1910 → 2620 → 3260 → 4910 | 盤面 → 橫幅 | 淡白過場、新盤、爪印、關前字 | 關閉後淡白 → 展盤 → 十一連勝 → 統計短句；盤底另有橫幅 | 【建議】恢復時沿用本關過場 | 【實測】[GPT · Interstitial42.mp4](Meowdoku測試/run_gpt/videos/Interstitial42.mp4) 1.91、2.62、3.26、4.91s |

**特效素材規格**　保護本身粒子 0、無混合／拖尾效果。盤底橫幅有填充才配置清楚的廣告槽，固定棋盤與道具的可點區，適配螢幕安全邊界。【建議】

**文字樣式**　保護期無玩家文案；啟用後廣告標示保留 SDK 原樣，遊戲只顯示原關號和操作入口，原位原字級。【建議】可見盤底素材與 AD 標示。【實測】[GPT · R51_eventhome.png](Meowdoku測試/run_gpt/shots/R51_eventhome.png)

**音效／震動**　廣告顯示／關閉有暫停／恢復背景音樂的處理。【APK】[sound_manager.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt)。兩端無遊戲震動，恢復需尊重進入廣告前的靜音狀態。【建議】

**強度分級與降級**　保護中無可見回饋；成功顯示的插頁佔全螢幕。低階機或載入失敗時直接展盤，不演等待動畫。【建議】拆包記憶體門檻見 `DEFAULT_UNLOCK_MEMORY_MB` 與 300 常數。【APK】[inter_unlock_memory_config.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/inter_unlock_memory_config.gdc.txt)

**讓位規則**　只在局間交接，局內操作及發獎階段保持完整；SDK 收回焦點才開始展盤，遲到的廣告回呼不得中斷已開始的新局。【建議】

**常見做壞的樣子**　保護期盤底仍留空白；素材未就緒把玩家鎖在灰頁；關閉或重啟後重播同一張插頁。【建議】

**Meowdoku 參考**　可正常關閉的 Pangle 測試廣告與 MAX 靜態片尾的返回方式不同，後者的這段以重開恢復。【實測】[GPT · Interstitial42.mp4](Meowdoku測試/run_gpt/videos/Interstitial42.mp4) 0–4.91s、[GPT · MaxReturn55.mp4](Meowdoku測試/run_gpt/videos/MaxReturn55.mp4) 0–7.90s。

### F2 激勵廣告接點與漏獎補發

**倫理等級**　🟡 謹慎。所有自選廣告接點在按下前揭露觀看條件、品項與數量；「普通領取／直接重試／稍後」依情境與廣告選項同時可見、可按，退出後回原處。補發保護與免費出口各自保留。【建議】

**觸發**　缺魚、道具補充、寶箱加倍或補簽時顯示自選廣告；觀看後未核發的獎勵另走補發流程。兩邊都未點激勵廣告。【實測】補三魚入口 [GPT · R17_empty.png](Meowdoku測試/run_gpt/shots/R17_empty.png)。【APK】[base_game_page.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/base_game_page.gdc.txt)、[streak_revive_flow.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/daily_streak/view/streak_revive_flow.gdc.txt)、[ad_reward_restored_page.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/result/view/ad_reward_restored_page.gdc.txt)

**分鏡時間軸**（首列為失敗片取樣；其餘以各狀態回呼為 0）

| 時間 (ms) | 圖層 | 元素 | 動作（位移／縮放／透明度／顏色／旋轉） | 緩動 | 來源 |
|---|---|---|---|---|---|
| 4500 → 5500 | 彈窗 | 廣告標、補魚、Restart | 失敗卡上廣告鈕先全亮，重試約晚一秒全顯；移植時讓免費選項和廣告選項同步可按 | 【建議】兩者同步淡入 | 【實測】[Gemini · 07b_out_of_fishes_L16.mp4](Meowdoku測試/run_gemini/videos/07b_out_of_fishes_L16.mp4) 4.5、5.5s；同步為【建議】 |
| 玩家點擊 0–160 | 彈窗 → SDK 全螢幕 | 來源按鈕、狀態字 | 暫停重複點擊，回報可播才交給 SDK；無素材就回原卡顯示「廣告暫時無法播放」與原本選項 | 線性淡入 | 【建議】時長與訊息；【APK】有查詢／未就緒／錯誤分支 [streak_revive_flow.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/daily_streak/view/streak_revive_flow.gdc.txt) |
| 確認獎勵後 0–360 | HUD | 對應魚槽／庫存／日期格 | 確認交易後取一次數量差；圖示向實際目的槽移動，抵達時顯示新值。若仍待確認則保留狀態字 | easeOutQuad | 【建議】演出與時值；【APK】區分關閉及獎勵訊號 [unikit_manager.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/common/unikit_manager.gdc.txt) |
| 補發查核後 0–240 | 首頁彈窗 | 補發卡、品項、數量 | 顯示核實的補發明細，領取後更新庫存並收卡；30 秒看門狗供後台查核，勿讓玩家原地倒數等待 | easeOutCubic | 【建議】顯示節奏；【APK】[unikit_manager.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/common/unikit_manager.gdc.txt)、[ad_reward_restored_page.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/result/view/ad_reward_restored_page.gdc.txt) |

**特效素材規格**　廣告播放圖示、獎品圖、數量字分層，補發卡根據明細排版；普通透明。入帳時最多一枚圖示飛向每種品項，存活 220–360 ms；粒子 0、無拖尾。【建議】

**文字樣式**　原作藍底白字 Get 3 Fishes，綠色 ▶AD 角標在右上。【實測】[GPT · R17_empty.png](Meowdoku測試/run_gpt/shots/R17_empty.png)。建議寫全「看廣告補 3 條魚」「直接重試」；補發用「上次廣告獎勵」加品項 × 數量，字高取螢幕寬 4–5%，深字淺底、無陰影，數量與圖示並排。【建議】

**音效／震動**　交給 SDK 前暫停遊戲聲；入帳成功時一聲短確認音與一次可關輕觸，放棄、無素材、查核中均不播獎勵音。【建議】

**強度分級與降級**　接點弱、補發中；廣告全螢幕由 SDK 控制。精簡版保留條件、替代選項、交易結果與實際數量，靜態更新庫存。【建議】

**讓位規則**　同筆獎勵以 transaction／show ID 去重；正常入帳與補發只能出一張確認，切頁後的晚到回呼也需比對。補發卡在首頁依 F5 輪到時顯示。【建議】補發腳本有 `show_id`、`settled_entries`、`restored_count`。【APK】[ad_reward_restored_page.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/result/view/ad_reward_restored_page.gdc.txt)

**常見做壞的樣子**　只看見 AD 小字卻不知道可得數量；點關閉就誤判已看完；回呼與補發各播一次、庫存翻倍。【建議】

**Meowdoku 參考**　實測到選擇卡與按鈕先後。廣告實際播放、正常領獎與遺漏補發皆未錄到，補發卡外觀及時長未確認。【實測】[Gemini · 07b_out_of_fishes_L16.mp4](Meowdoku測試/run_gemini/videos/07b_out_of_fishes_L16.mp4) 4.5–5.5s、[GPT · R17_empty.png](Meowdoku測試/run_gpt/shots/R17_empty.png)。【APK】[ad_reward_restored_page.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/result/view/ad_reward_restored_page.gdc.txt)

### F3 VIP 去廣告訂閱與首次 Session 隱藏

**倫理等級**　🟡 謹慎。訂閱按鈕旁列計費週期、當期總價、續訂條件及權益，使用玩家當地商店實際報價。刪除線原價須能以同方案、同地區的實際販售紀錄核對。只有試算價時省略原價和折扣百分比。【建議】原包的 ORIGINAL_PRICE_USD 年項為 363.99，REAL_PRICE_USD_PRO 年項為 69.99（美元）。前者是程式比價設定；兩組均未看到方案頁，現有資料也不足以證明該原價曾經實售。【APK】[purchase_define.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/purchase/purchase_define.gdc.txt)（原行 30、35、53、68～76）。

**觸發**　首次工作階段的首頁／局內設定均未見 VIP 入口；其他分組可從設定或替代插頁的推介到達方案頁。付費頁、購買結果與每日禮都未實測。【實測】[Gemini · 16_popups_settings_profile.mp4](Meowdoku測試/run_gemini/videos/16_popups_settings_profile.mp4) 3.0s、[Gemini · SETTINGS_02.png](Meowdoku測試/run_gemini/shots/SETTINGS_02.png)。【APK】[is_vip_config.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/is_vip_config.gdc.txt)、[purchase_page.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/purchase/view/purchase_page.gdc.txt)

**分鏡時間軸**（以入口可見、開啟或交易回呼各自起算）

| 時間 (ms) | 圖層 | 元素 | 動作（位移／縮放／透明度／顏色／旋轉） | 緩動 | 來源 |
|---|---|---|---|---|---|
| 首次 Session 全程 | 首頁 HUD／設定彈窗 | 設定清單 | 正常排列現有項目；未顯示 VIP、購物車或灰色佔位 | 靜態 | 【實測】[Gemini · 16_popups_settings_profile.mp4](Meowdoku測試/run_gemini/videos/16_popups_settings_profile.mp4) 3.0s、[Gemini · SETTINGS_02.png](Meowdoku測試/run_gemini/shots/SETTINGS_02.png) |
| 開啟 0–220 | 彈窗 | 權益及方案列 | 已載入的價格隨方案卡一起淡入；待查價標「取得價格中」，總價確認後才啟用購買 | easeOutCubic | 【建議】時序、標示；【APK】有真實價格與回復購買取得流程 [purchase_page.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/purchase/view/purchase_page.gdc.txt) |
| 玩家確認／返回 | 系統彈窗 → 原方案頁 | 商店原生確認、交易狀態 | 將焦點交給商店；取消後維持選擇。有效收據抵達才顯示「已啟用」及更新後的權益 | 平台預設；返回建議淡入 120–180 ms | 【建議】客戶端呈現與時值 |
| 可領每日禮 0–240 | 首頁彈窗 | 提示與定位圖示 | 各圖下顯示實際數量並排；按領取後回到原首頁位置 | easeOutQuad | 【建議】動作；【APK】獨立每日贈禮流程 [vip_daily_gift_flow.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/purchase/view/vip_daily_gift_flow.gdc.txt) |

**特效素材規格**　各方案使用同尺寸卡，權益圖與選取框各一套。選中時只改勾選符與邊框，無放大、粒子、加亮混合或拖尾。【建議】

**文字樣式**　每個方案第一列為期間與本期總價，第二列放續訂與每日禮，底部保留回復購買和關閉。深底淺字或淺底深字；總價約螢幕寬 5–6%，條件至少 3.6–4%，無描邊陰影；價格變長自動換行。【建議】

**音效／震動**　切換方案只給普通按鍵音；未完成交易無慶祝。收據確認後可播一次簡短和弦，取消與回復查核無震。【建議】

**強度分級與降級**　中，商店確認佔系統層。精簡版保留靜態方案、真實幣別、恢復購買及關閉；查價失敗提供重試和返回。【建議】

**讓位規則**　訂閱推介與插頁擇一；關閉推介後回原預定關卡。商店確認期間停播其他彈窗，已購狀態同步完成才判定新插頁是否仍有資格。【建議】APK 有插頁替代分組。【APK】[is_vip_config.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/is_vip_config.gdc.txt)

**常見做壞的樣子**　以週價乘 52 拼成未曾販售的年費，再劃線誇大折扣；只放每日換算價而藏起年繳總額；取消購買後播放成功彩屑。【建議】

**Meowdoku 參考**　首 Session 的設定可直接比對；後續方案頁的售價、版型、時長均未由這兩輪畫面核驗。【實測】[Gemini · 16_popups_settings_profile.mp4](Meowdoku測試/run_gemini/videos/16_popups_settings_profile.mp4) 3.0s、[Gemini · SETTINGS_02.png](Meowdoku測試/run_gemini/shots/SETTINGS_02.png)。【APK】[purchase_define.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/purchase/purchase_define.gdc.txt)、[purchase_page.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/purchase/view/purchase_page.gdc.txt)

### F4 評分邀請時機

**倫理等級**　🟡 謹慎。原作的遊戲內卡預設亮滿五星。【實測】[GPT · R08_after.png](Meowdoku測試/run_gpt/shots/R08_after.png)。【建議】商店評分優先由 iOS StoreKit 或 Android Google Play In-App Review 直接出示原生視窗。玩家跳過或平台未顯示時都可繼續。單關意見使用獨立的 X3，與商店邀請資格分開。

**觸發**　第 8 關勝利後可見評分卡蓋在結算及下一關鈕上；拆包另有依關卡、五連勝與首頁時機的配置。【實測】[GPT · R08_after.png](Meowdoku測試/run_gpt/shots/R08_after.png)、[Gemini · L08_01_winpage.png](Meowdoku測試/run_gemini/shots/L08_01_winpage.png)。【APK】[rate_us_pop_config.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/rate_us_pop_config.gdc.txt)

**分鏡時間軸**　以勝利流程完成、可交出焦點為 0。首列是建議移植主流程，其餘列對照原作遊戲內卡或產品另設的詢問卡。原作完整轉場未錄到。

| 時間 (ms) | 圖層 | 元素 | 動作（位移／縮放／透明度／顏色／旋轉） | 緩動 | 來源 |
|---|---|---|---|---|---|
| 0／平台返回時 | 系統層 | 原生評分視窗 | 在合適停點直接請求原生評分；系統決定是否顯示，返回或未顯示時恢復下一關按鈕的焦點，不重送 | 系統預設 | 【建議】平台交接；【APK】有原生評分請求入口 [in_app_review_manager.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/common/in_app_review_manager.gdc.txt) |
| 原作卡 0–200 | 遮罩、彈窗 | 背景勝利頁、白卡、貓 | 壓暗結算、卡片透明度 0 → 1，貓爪倚在卡沿；關閉叉與提問同時出現 | easeOutQuad | 【建議】時長與進場；【實測】靜態構圖 [GPT · R08_after.png](Meowdoku測試/run_gpt/shots/R08_after.png) |
| 另設詢問卡，等待選擇 | 彈窗 | 星列、主鈕 | 原作五顆星全亮。產品若另設詢問卡，預設空星、可直接關閉；任何星等與未選均走相同後續，不篩選誰能前往商店 | 【建議】填色即時，無彈跳 | 【實測】[Gemini · L08_01_winpage.png](Meowdoku測試/run_gemini/shots/L08_01_winpage.png)；詢問卡的起始狀態與分流為【建議】 |
| 點關閉 0–150／玩家選擇前往評分 | 彈窗 → 勝利頁或系統層 | 關閉叉、原下一關鈕 | 關閉便淡退還原焦點；選商店評分時明確標示去向，交給平台原生介面 | 線性／平台預設 | 【建議】時值與平台交接；【APK】有關閉與提交兩種路徑 [rate_us_page_v2.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/rate_us/view/rate_us_page_v2.gdc.txt) |

**特效素材規格**　原生流程交由系統繪製。另設詢問卡時，角色、白卡、關閉叉與空心／實心星才需分層；只替換星圖，粒子 0、無拖尾。原卡上方可見愛心、小金星與眨眼貓。【建議】素材切法。【實測】[GPT · R08_after.png](Meowdoku測試/run_gpt/shots/R08_after.png)

**文字樣式**　白卡用棕色提問、橘底白字 Rate Us、右上關閉叉。【實測】[GPT · R08_after.png](Meowdoku測試/run_gpt/shots/R08_after.png)。建議用「為遊戲評分」「稍後」，字高取螢幕寬 4–5%，無描邊、按鈕可加一層低對比陰影；選擇狀態同時有文字。【建議】

**音效／震動**　彈出安靜，選星可有單一輕按音，手指拖過多顆星不連震；關閉及前往商店不播慶祝聲。【建議】

**強度分級與降級**　原生流程交出焦點，依平台呈現。另設詢問卡時用中強度；精簡版靜態顯示提問與「稍後」，保留返回與讀屏標籤。【建議】

**讓位規則**　等勝利及獎品確認結束再詢問；退出回原下一關鈕。玩家剛拒絕、已送評或原生評分卡未出現時，當次都結束。【建議】

**常見做壞的樣子**　預亮星看起來像替玩家投票；只讓選高分的人去商店；評分卡退場後點擊穿透、誤開新局。【建議】

**Meowdoku 參考**　兩輪第 8 關截圖均可見五顆黃星、右上叉、評分鈕與被蓋住的下一關。沒有此卡開合的影片時間碼，也未提交評分。【實測】[GPT · R08_after.png](Meowdoku測試/run_gpt/shots/R08_after.png)、[Gemini · L08_01_winpage.png](Meowdoku測試/run_gemini/shots/L08_01_winpage.png)。

### F5 彈窗優先佇列與過關後演出順序

**倫理等級**　🟢 一般。**觸發**　同一個安全停點有多個事件可顯示；區分「本次過關流程」與「回首頁待處理事項」。前者由遊戲結果決定，後者依首頁優先值選取。【實測】[GPT · Rank50.mp4](Meowdoku測試/run_gpt/videos/Rank50.mp4) 1.72–8.36s、[GPT · Milestone50.mp4](Meowdoku測試/run_gpt/videos/Milestone50.mp4) 0.73–3.25s。【APK】[dialog_priority_strategy.json.txt](Meowdoku測試/analysis/text/assets/assets/cfg/dialog_priority_strategy.json.txt)

**分鏡時間軸**（實測各列均為該片片首；點擊 Continue 的等待不計為動畫時間）

| 時間 (ms) | 圖層 | 元素 | 動作（位移／縮放／透明度／顏色／旋轉） | 緩動 | 來源 |
|---|---|---|---|---|---|
| 3200 → 4300 → 5300–6800 → 7500 | 格子特效 → HUD → 橫幅 → 結算頁 | 末貓、剩魚、零失誤評語、排行 | 末貓入盤，魚化光入左槽；貓爪短評退場後展開排行。無對應事件就略過該段 | 【建議】交接用淡出，避免雙重暗幕 | 【實測】[Gemini · 02_rank_top1_L14.mp4](Meowdoku測試/run_gemini/videos/02_rank_top1_L14.mp4) 3.2、4.3、5.3–6.8、7.5s |
| 另片 730 → 1710 → 3250；確認後另片 1500 | 結算頁 → 全螢幕慶祝 | 排行、里程碑、勝利 | 排行退，徽章頁顯示 Continue；玩家確認後才見一般勝利貓與標題 | 【建議】前頁退出後再播放後頁登場 | 【實測】[GPT · Milestone50.mp4](Meowdoku測試/run_gpt/videos/Milestone50.mp4) 0.73、1.71、3.25s、[GPT · BadgeExit50.mp4](Meowdoku測試/run_gpt/videos/BadgeExit50.mp4) 1.50s |
| 另片 2520 → 3860 → 6310 | 全螢幕慶祝 → 獎勵覆層 | 一般勝利、達標禮盒、Collect | 一般勝利鈕及派條已可見，暗幕與禮盒才覆上；收取後回到原卡，不重播整段勝利 | 【建議】凍結下層輸入，保留底頁狀態 | 【實測】[GPT · Harvest69.mp4](Meowdoku測試/run_gpt/videos/Harvest69.mp4) 2.52、3.86、6.31s；領後回同頁見 [GPT · Collect139.mp4](Meowdoku測試/run_gpt/videos/Collect139.mp4) 0.89–2.70s |
| 首頁穩定 0–200／每次關閉後 | 遮罩 → 彈窗 | 待顯示清單 | 先選最高有效項，顯示一個互動視窗。前一視窗收妥且玩家鬆手後，讀取最新狀態決定下一個 | easeOutQuad；退場線性 | 【建議】時值與輸入交接；【APK】[dialog_priority_strategy.json.txt](Meowdoku測試/analysis/text/assets/assets/cfg/dialog_priority_strategy.json.txt)、[home_page.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/home/view/home_page.gdc.txt) |

里程碑在一般勝利**之前**。收穫祭禮盒**覆在已出現的勝利頁上**，領完回到同張勝利頁；現行[合併報告 §6.8](Meowdoku測試/最終報告.md)已與錄影一致。若排程需要單一完成節點，取玩家領取完畢、可繼續的時刻。首日打卡另走打卡 → 勝利。【實測】[GPT · Harvest99.mp4](Meowdoku測試/run_gpt/videos/Harvest99.mp4) 2.30–6.05s、[GPT · Collect99.mp4](Meowdoku測試/run_gpt/videos/Collect99.mp4) 0.87–1.81s、[GPT · L01_streak_end.png](Meowdoku測試/run_gpt/shots/L01_streak_end.png)、[GPT · L01_win.png](Meowdoku測試/run_gpt/shots/L01_win.png)。【建議】完成節點。

**特效素材規格**　佇列本身沒有視覺素材。管理器提供一層純色遮罩，慶祝頁內的獎勵覆層借用目前的暗度；分別管理焦點與命中區。粒子、拖尾與音效都歸取得顯示權的頁面。【建議】

**文字樣式**　無佇列標題。每頁只顯示本事件的動作字，如徽章 Continue／禮盒 Collect；字級沿用頁內主鈕，底頁主鈕退出讀屏與鍵盤焦點。【建議】原字樣見 [GPT · Milestone50.mp4](Meowdoku測試/run_gpt/videos/Milestone50.mp4) 3.25s、[GPT · Harvest69.mp4](Meowdoku測試/run_gpt/videos/Harvest69.mp4) 6.31s【實測】。

**音效／震動**　每次頂層交接只允許新頁自己的提示音；舊頁的循環與延遲震動一併取消。管理器不再播額外音效。【建議】

**強度分級與降級**　佇列本身無強度；依頂層事件決定中、強或全螢幕。低動態以相同順序直接換卡；清楚保留已領、待領與下一步，無須重播底頁入場。【建議】

**讓位規則**　首頁由高至低為帳號已刪除 20001、登入結果 19999（首頁腳本），其次為 VIP 每日禮 10013、排行領獎 10012、頭像框解鎖 10011、A/B 換組 10010、廣告補發 10009、排行開放 10008（優先設定）；伴貓與活動教學等候可用檔期。這些值只適用首頁。頁面中途失焦時先保存事件，返回後重驗資格；同事件合併，重複領取不入列。【APK】[home_page.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/home/view/home_page.gdc.txt)、[dialog_priority_strategy.json.txt](Meowdoku測試/analysis/text/assets/assets/cfg/dialog_priority_strategy.json.txt)。【建議】去重與恢復策略。

**常見做壞的樣子**　首頁數值排序誤套到局後導致漏掉末貓；雙遮罩累積成黑幕；同一個點擊同時領獎和開下一關。【建議】

**Meowdoku 參考**　無里程碑時看排行 → 勝利；有里程碑或活動禮盒時對照各自覆蓋位置。首頁一般設定卡可另對照暗幕與卡片不同步退場的取樣。【實測】[GPT · Victory31.mp4](Meowdoku測試/run_gpt/videos/Victory31.mp4) 0.7–2.2s、[GPT · Milestone50.mp4](Meowdoku測試/run_gpt/videos/Milestone50.mp4) 0.73–3.25s、[GPT · Harvest69.mp4](Meowdoku測試/run_gpt/videos/Harvest69.mp4) 2.52–6.31s、[GPT · HomeDialogs.mp4](Meowdoku測試/run_gpt/videos/HomeDialogs.mp4) 3.2–3.8s。

<a id="group-g"></a>

**G　營運與調校**

### G1 細粒度 A/B 開關與換組補償

**倫理等級**　🟢 一般。

**觸發**　玩家回到首頁，舊功能或持有道具因換組而改變時，讓玩家看懂「改了什麼、原有幾個、現在在哪」。純字距或微動畫分組直接套用。原作有切組文案與特定道具的換補設定，未錄到同一帳號實際收到補償視窗。【APK】[ab_switch_popup_strategy.json.txt](Meowdoku測試/analysis/text/assets/assets/cfg/ab_switch_popup_strategy.json.txt)、[ab_switch_popup.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/ab_switch_popup/view/ab_switch_popup.gdc.txt)；純視覺改版的處理為【建議】。

**分鏡時間軸**　以首頁佇列輪到本通知為 0。以下毫秒數、位置和曲線均為製作建議。

| 時間 (ms) | 圖層 | 元素 | 動作（位移／縮放／透明度／顏色／旋轉） | 緩動 | 來源 |
|---|---|---|---|---|---|
| 0～160 | 遮罩＋彈窗 | 功能更新卡 | 暗幕透明度 0 → 0.50；卡片上移 0.03 螢幕高到定位，顯示具體標題「老鼠道具已轉為提示」 | easeOutCubic | 【建議】；【APK】卡面有 Title、PopUpText、Btn 與可選 FeedbackBtn。[ab_switch_popup.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/ab_switch_popup/view/ab_switch_popup.gdc.txt) |
| 160～340 | 彈窗內容 | 舊圖示、數量、箭頭、新圖示 | 舊品放左，新品放右，數字與其對齊；例「老鼠 ×2 → 提示 ×2」。只淡入一次，結果留在原位；無可換庫存者只出更新說明 | 線性淡入 | 【建議】示例數量與排版；【APK】有 mouse → hint、draft → hint 對照。[ab_switch_popup_strategy.json.txt](Meowdoku測試/analysis/text/assets/assets/cfg/ab_switch_popup_strategy.json.txt) |
| 340～玩家確認 | 彈窗控制 | 確認及回饋 | 兩按鈕位置固定，資訊可重讀。已入帳的寫「已轉入」並用「知道了」；確實須領取的才用「領取」 | 靜止 | 【建議】；【APK】設定可指定按鈕文案與回饋入口。[ab_switch_popup_strategy.json.txt](Meowdoku測試/analysis/text/assets/assets/cfg/ab_switch_popup_strategy.json.txt) |
| 確認後 0～150 | 首頁／彈窗 | 庫存與焦點 | 撤下暗幕，若目的庫存可見則亮框一次；庫存不在畫面時留文字收據，勿讓圖示飛往螢幕外 | easeInQuad | 【建議】 |

**特效素材規格**　【建議】舊、新道具各一張透明底圖，等高約卡寬 15%，中間用單向箭頭。普通透明混合，粒子 0、無拖尾與旋轉。只有規則公告時收起整列兌換圖；文字隨即上移，按鈕仍在閱讀順序末端。

**文字樣式**　【建議】卡頂深色標題 750 字重、螢幕寬約 6%，正文 500 字重、約 4.4%，平印無描邊；數量採等寬數字。營運文案寫實際功能名稱與去向，介面不露實驗代號。數量很大或譯文換行時，圖示列可改直排。

**音效／震動**　【建議】0 ms 普通通知輕音一次，關閉時使用一般按鈕回饋；不震動。若玩家選擇靜音，說明與數量照常到位。

**強度分級與降級**　【建議】有資產異動用強、單一決策卡；精簡版保留兩個數量與確認鈕，取消滑入與亮框。無道具或權益變更的微調維持原介面回饋強度。

**讓位規則**　【APK】首頁優先權 10010，位於頭像框解鎖與廣告漏獎補發之間；`CanExceedLimit` 為 0。[dialog_priority_strategy.json.txt](Meowdoku測試/analysis/text/assets/assets/cfg/dialog_priority_strategy.json.txt)。【建議】以同一筆異動識別碼綁定帳本與通知。玩家退出或重開後可再看未讀通知；確認只標記已讀，已入帳資產不得再發。多個道具一起轉換時逐項列出，合用一張卡。

**常見做壞的樣子**　【建議】① 只寫「更新完成」，找不到舊道具去向。② 用閃爍大禮盒包裝等量兌換，讓人以為另有加贈。③ 把「知道了」綁到發獎，重進頁面又增加一次庫存。

**Meowdoku 參考**　【實測】GPT 的第 31 關有藍色 Undo，Gemini 另一組同關只有三格道具。[GPT · R31_board.png](Meowdoku測試/run_gpt/shots/R31_board.png)、[Gemini · 14_home_entry_idle.mp4](Meowdoku測試/run_gemini/videos/14_home_entry_idle.mp4) 0.0s。這組差異可查分組呈現；補償彈窗的外觀、轉場與發放時點未實測。【APK】[ab_switch_popup_strategy.json.txt](Meowdoku測試/analysis/text/assets/assets/cfg/ab_switch_popup_strategy.json.txt)。

### G2 動態難度（連勝升降檔、時間中位數、ELO、每日首局降檔）

**倫理等級**　🟡 謹慎。

**觸發**　難度系統選下一題，玩家看到的是新題的大小、初始盤態與公開關型。原作有依時間中位數、重試／用道具、ELO 與每日首局調整的資料；個別題目被選中的原因未確認。【APK】[level_pass_time_median.json.txt](Meowdoku測試/analysis/text/assets/assets/cfg/level_pass_time_median.json.txt)、[elo_v2_performance.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/gameplay/core/elo_v2_performance.gdc.txt)、[daily_first_easy_modifier.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/gameplay/selector/context/daily_first_easy_modifier.gdc.txt)。

**分鏡時間軸**　選題運算沒有可辨識的專屬演出。下表分開列出玩家實際看見的新局與移植時的接點。

| 時間 (ms) | 圖層 | 元素 | 動作（位移／縮放／透明度／顏色／旋轉） | 緩動 | 來源 |
|---|---|---|---|---|---|
| 下一題確認時，0 | 無新增圖層 | 選題結果 | 背景取回已選題，畫面沿用原本的轉場；不為內部分數增減另開跳字 | 無 | 【建議】；【APK】選題有每日首局修正與尺寸策略。[daily_first_easy_modifier.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/gameplay/selector/context/daily_first_easy_modifier.gdc.txt)、[dynamic_board_size_policy.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/gameplay/core/dynamic_board_size_policy.gdc.txt) |
| 影片 2,500～3,410 | 盤面 | 第 101 關、8×8 盤與預置貓 | 新盤由下而上展開，格子定形；把預置貓保留在實際格內 | 原作曲線未確認；移植用 easeOutCubic | 【實測】[GPT · Board101.mp4](Meowdoku測試/run_gpt/videos/Board101.mp4) 2.50～3.41s；曲線【建議】 |
| 影片 4,150、5,810 | 橫幅 | 連勝爪印、關前短句 | 先顯示連勝，再顯示既有橫幅；這兩段各自有觸發條件 | 曲線未確認 | 【實測】[GPT · Board101.mp4](Meowdoku測試/run_gpt/videos/Board101.mp4) 4.15s、5.81s。兩段均不能用來判斷選題原因 |
| 盤面可操作後 | 盤面／HUD | 本局關型、必要提示 | 標籤與題目相符；若已有預置物，使用普通起始棋子外觀。設定提供「依表現調整題目」簡短說明供主動查閱 | 靜止 | 【建議】 |

**特效素材規格**　【建議】調檔專用粒子 0、發射器 0、無拖尾；沿用新局既有格材質、外框與角色圖。動作／卡牌類同樣只呈現當前可驗證的初始敵人或手牌。

**文字樣式**　【建議】平時僅顯示正常關名、難度徽標或盤面說明，位置、字級和描邊均沿用同類關卡。設計有公開自適應選項時，設定說明寫「系統會依近期完成情況選題」。避免把內部 ELO 轉成指責失誤、羞辱或虛構比較的橫幅。

**音效／震動**　【建議】內部升降檔無聲、無震動。公開關型已在 C2 有開場音時只播放該音一次。

**強度分級與降級**　【建議】內部狀態更新無畫面；外顯新局沿用 C1/C2。精簡或減少動態時直接顯示最終盤、預置物與公開標籤。進行中的題目不因背景調檔突然換色、移格或重排。

**讓位規則**　【建議】在勝利／失敗流程結束、下一題確定後交給開場；重試若載入同一題則回復應有的初始局面。遇到 D6 關前文案，只採有依據的資訊，不能把內部難度估算寫成真人通過率。

**常見做壞的樣子**　【建議】① 題目一變小就跳「已為你降低難度」，沒有證據區分固定緩衝關與動態選題。② 後台決定下一題時，把正在解的格子換掉。③ 縮盤後仍以舊格座標播放提示或算點擊位置。

**Meowdoku 參考**　【實測】第 62 關是 7×7，第 101 關是 8×8 並有一隻預置貓。[GPT · R62_board.png](Meowdoku測試/run_gpt/shots/R62_board.png)、[GPT · Board101.mp4](Meowdoku測試/run_gpt/videos/Board101.mp4) 2.50～5.81s。兩組都沒有跨日重測，未確認每日首局降檔當下的畫面。【APK】每日首局有控制組與降一檔設定。[daily_first_level_difficulty_config.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/daily_first_level_difficulty_config.gdc.txt)。

<a id="extra-patterns"></a>

## 建議新增

以下六項沿用全套規格的擴充編號；A1～G2 為 37 個正式機制。

### X1 防誤觸手勢保護

🟢 一般。【建議】第一下觸碰只亮局部細框；確認雙擊才揭示目標或扣命。手指轉入拖曳時，取消待判定的雙擊，沿拖曳路徑更新預覽，放開後只結算一次。【APK】雙擊與滑動分別有時間窗及軸向保護設定。[doubletap_protect_config.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/doubletap_protect_config.gdc.txt)、[swipe_axis_guard.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/gameplay/core/swipe_axis_guard.gdc.txt)

### X2 花紋無障礙

🟢 一般。【實測】局內設定可見 Pattern Mode 開關，截圖中為關閉。[Gemini · SETTINGS_02.png](Meowdoku測試/run_gemini/shots/SETTINGS_02.png)。【建議】開啟時在原區域底色疊固定方向的紋路；保留棋子、提示和錯誤記號的位置。驗收時轉成灰階，仍應能分清相鄰區域與手動筆記。配色變體見【APK】[colorblind_pattern_variants.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/gameplay/core/colorblind_pattern_variants.gdc.txt)。

### X3 單關微評價

🟢 一般。【實測】勝利角色下方有「How about this level?」及讚／倒讚，截圖中的讚按鈕呈綠色，下一關入口仍在下方。[Gemini · L02_03_feedback_like.png](Meowdoku測試/run_gemini/shots/L02_03_feedback_like.png)。【建議】兩個選項等大，點選後只在該列顯示已選狀態。略過可直接繼續；單關意見只用於關卡回饋，商店評分走 F4 的獨立入口。

### X4 錯後救場與復原道具（Undo／Heal）

🟢 一般。**適用情境**是玩家主動使用 Undo，或卡牌、三消遊戲允許撤銷上一步。玩家需要辨認哪一筆動作被撤回，以及哪一項資源已恢復。【建議】

| 時間 (ms) | 圖層 | 元素 | 動作 | 緩動 | 來源 |
|---|---|---|---|---|---|
| 0～120 | HUD／格子 | 回轉箭頭、錯格 | 按下後選定最後一筆可撤銷事件；箭頭短亮，對應格子外框出現 | easeOutQuad | 【建議】 |
| 120～340 | 格子／HUD | 橘叉、最後一條魚 | 原格橘叉淡退，原底色補回；對應魚從剪影淡為實色。免費試用則保留原庫存角標 | 交叉淡化 | 【建議】時長；【實測】錯格、生命與免費庫存的結果見 [GPT · UndoAndError31.mp4](Meowdoku測試/run_gpt/videos/UndoAndError31.mp4) 3.4～5.9s |

【建議】素材只需原格輪廓、叉與資源實體／空位兩態；粒子 0，以單一輕點音收尾、可關震動。精簡版同幀切換兩端，讀屏合併播報「已復原，生命 3」。讓位給當前教學確認，還原玩家的原始筆記；連點只受理已確認可撤銷的步驟。

【APK】Heal 的限時掛件有 60 秒時限、魚圖示、進度條及免費／廣告角標；腳本列出出現與消失狀態。兩組都未錄到 Heal 實際補魚或掛件發動。上表的兩端回復來自 Undo 錄影。[heal_undo_controller.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/panel/heal_undo_controller.gdc.txt)、[heal_undo_panel.gdc.txt](Meowdoku測試/analysis/text/assets/scripts/module/game/view/heal_undo_panel.gdc.txt)。【建議】Heal 只演出本次實際恢復的生命；掛件沿盤邊收起，逾時不吃輸入、不變更庫存。

### X5 無金幣直給經濟

🟢 一般。【實測】收穫祭開箱直接顯示老鼠道具 ×2，按 Collect 後回原勝利頁。[GPT · Harvest139.mp4](Meowdoku測試/run_gpt/videos/Harvest139.mp4) 5.73～6.54s、[GPT · Collect139.mp4](Meowdoku測試/run_gpt/videos/Collect139.mp4) 0.89～1.82s。【建議】送道具就顯示圖示、數量與最終庫存，送外觀就顯示物件與解鎖位置。入帳動畫飛向真正的道具槽或收藏頁入口。

### X6 目標槽重排

🟢 一般。可用於拼圖目標、三消收集條、卡牌任務列。完成一項時，讓該圖示從原槽移往已完成區，讓其餘未完成項目合攏；玩家能指出剛完成的是哪個目標。【建議】

| 時間 (ms) | 圖層 | 元素 | 動作 | 緩動 | 來源 |
|---|---|---|---|---|---|
| 0～120 | HUD 進度槽 | 剪影、完成圖示 | 原槽淡成實體，保留分區色點與圖案。新圖示提升至同一 HUD 的前景 | easeOutQuad | 【建議】；【實測】可辨認剪影與已完成頭像。[Gemini · L05_01_combo6.png](Meowdoku測試/run_gemini/shots/L05_01_combo6.png) |
| 120～360 | HUD 進度槽 | 完成圖示與相鄰槽 | 完成圖示沿淺弧移至已完成區，未完成項目橫移補位。末格落定後去掉外框 | easeInOutSine | 【建議】時間與弧高；【實測】頂槽貓越過剪影往左移。[Gemini · 05_prop_locate_L15.mp4](Meowdoku測試/run_gemini/videos/05_prop_locate_L15.mp4) 1.2～1.8s |

【建議】無粒子與拖尾，抬高量最多半個槽高；不再播分數入帳音。多個目標同時完成時以穩定的目標識別碼合排一次。減少動態時直接就定位，對新完成項留一圈靜態亮框。格旁浮字保留在 A1 的位置；槽位重排不移動旁邊生命、分數與點擊區。


<a id="part-3-royal-match"></a>

## 第三部分　Royal Match 三消與局外演出分鏡（RM1～RM19）

**來源**　【實測】Royal Match 40700（Android）。2026 年 12 月 3 日在 Android 模擬器錄下主線第 1～30 關、三場國王夢魘與三個區域的裝修，畫面 540 × 1200，左上為原點，一格約 58 px。分鏡由 GPT 逐格量測；一般取樣間距約 50～67 ms，部分轉場有 68～600 ms 的跳格。時間一律取影片 PTS，各卡以「第一個可辨的狀態變化」為 0 ms，相鄰兩個取樣之間仍可能發生動作。逐項原文見 [fx_spec.md](RoyalMatch檢測/run_gpt/fx_spec.md)，影片清單見 [videos.md](RoyalMatch檢測/run_gpt/videos/videos.md)，摘要見 [report.md](RoyalMatch檢測/run_gpt/report.md) 第二、三節。同日另由 Gemini 4 Neon 在同版本實玩第 1～11 關、第一場國王夢魘與第一、二區裝修，逐項原文見 [Neon · fx_spec.md](RoyalMatch檢測/run_gemini/fx_spec.md)，影片清單見 [Neon · videos.md](RoyalMatch檢測/run_gemini/videos/videos.md)。來源欄以「GPT ·」「Neon ·」標出影片出處；Neon 的列在時間欄加註（Neon）。兩邊數字不一致時，由主持人用 phone.py 與帶像素尺規的抽格重量後定案，核對圖放在 [verify 資料夾](RoyalMatch檢測/skill_draft/verify/)，以「核對 · 檔名」標示；沒有附核對圖的 Neon 數字是 Neon 原文，未另抽格。

**限制**　模擬器錄影沒有可核聽的遊戲音軌，也沒有實體震動。音效與觸覺只能引 APK 字串表 [metadata_strings.txt](RoyalMatch檢測/static/metadata_strings.txt) 裡的識別字；這只能證明程式含此名稱，不能證明當次有播放，也不能證明音色或時點。引擎緩動、粒子上限、透明度起點多半「看不出」，本部分照原文保留。座標是畫面投影值，未換算成世界速度。

**讀法**　分鏡表的來源欄只寫【實測】或【APK】。為了讓其他遊戲移植而補的值另起一列，時間欄寫【建議】，不和實測寫在同一列。「緩動」欄在實測列只記畫面上看得到的快慢；看不出就照寫看不出。文字欄位裡每一段各自標來源。

<a id="rm-board"></a>

### RM1 交換與無效交換彈回

**觸發**　玩家把相鄰兩棋互換。形成配對就接 RM2；不成立便原路彈回。【實測】  
**倫理等級**　🟢 一般。  
**分鏡時間軸**　成功交換以首見換位的 1.101 s 為 0（此格紅棋已在半途，真正起點略早）；無效交換以兩棋最後靜止的 1.047 s 為 0。

| 時間 (ms) | 圖層 | 元素 | 動作（位移／縮放／透明度／顏色／旋轉） | 緩動 | 來源 |
|---|---|---|---|---|---|
| 0～99 | 盤面、HUD | 紅棋、綠葉（成功） | 兩顆原尺寸棋子垂直對移，紅棋 (328,570)→(328,629)、綠葉反向，直線約 58 px；+99 ms（1.200 s）紅棋到位。紅棋畫在綠葉前。**步數 30→29 在換位首格就已扣**：1.101 s 紅棋在半途時頁首已是 29 | 【實測】最初半格已在相鄰兩影格間移過，緩動與手指離開時間看不出 | 【實測】[GPT · L01Boxes.mp4](RoyalMatch檢測/run_gpt/videos/L01Boxes.mp4) 1.066～1.339s；[GPT · BfxSwap.png](RoyalMatch檢測/run_gpt/shots/BfxSwap.png)；[核對 · n1_gpt_swap_moves_sheet.png](RoyalMatch檢測/skill_draft/verify/n1_gpt_swap_moves_sheet.png) |
| +132～238 | 格子特效、HUD | 木箱、配對紅棋 | +132 ms（1.233 s）頁首 36→33；+169 ms 木箱開始碎開，+238 ms 三顆紅棋分解。教學暗幕在換位時撤掉 | 【實測】— | 同上 |
| 0～166（Neon） | 盤面、HUD | 成功交換（第 1 關另一手） | 0＝1.031 s 首見離格，此格步數已 30→29；約 85～100 ms 換位到位（1.115 s）；+166 ms（1.197 s）頁首 36→33，早於 1.230 s 的木箱碎片。與 GPT 同樣是「換位首格扣步、碎片前扣目標」 | 【實測】近等速，看不出曲線 | 【實測】[Neon · L01_match_and_idle.mp4](RoyalMatch檢測/run_gemini/videos/L01_match_and_idle.mp4) 0.996～1.249s；[核對 · n1_swap_moves_sheet.png](RoyalMatch檢測/skill_draft/verify/n1_swap_moves_sheet.png) |
| 0～133 | 盤面 | 紅棋、藍盾（無效） | 0～50 ms 紅棋向右、藍盾向左，紅棋在前；+84～133 ms 抵達彼此格心。紅棋 (299,454)→(357,454)，各移約 58 px | 【實測】端點前後的加減速曲線看不出 | 【實測】[GPT · InvalidSwap.mp4](RoyalMatch檢測/run_gpt/videos/InvalidSwap.mp4) 1.047～1.331s；[GPT · ui_invalidPair.png](RoyalMatch檢測/run_gpt/shots/ui_invalidPair.png) |
| +168～284 | 盤面 | 同上 | +168 ms 已改成回移；+200 ms 再度交疊，此時藍盾在前；+284 ms 恢復原排列。不補落、無碎屑，步數維持 30、目標維持 40 | 【實測】看不出 | 同上 |
| 0～256（Neon） | 盤面 | 藍盾、黃皇冠（無效） | 0＝約 1.07 s 起換位；+50～110 ms 交疊、到位；+150 ms（約 1.22 s）回移；+256 ms（1.326 s）復位，全程約 0.25～0.28 s，與 GPT 的 284 ms 一致（Neon 原文寫 345 ms，抽格偏長）。被觸的藍盾先亮一圈白邊；畫面上原有的閒置提示框在無效交換期間不熄 | 【實測】去回近等速，端點停頓不到一格 | 【實測】[Neon · L03_invalid_and_2layer_box.mp4](RoyalMatch檢測/run_gemini/videos/L03_invalid_and_2layer_box.mp4) 1.002～1.503s；[核對 · n6_neon_invalid_full.png](RoyalMatch檢測/skill_draft/verify/n6_neon_invalid_full.png) |
| 【建議】 | 盤面 | 兩棋 | 去程 100～130 ms easeOutQuad；無效時在對方格心停 0～30 ms，再以 120～150 ms easeInOutQuad 回位，總長不超過 300 ms；回程對調前後層 | 【建議】 | 【建議】 |

**特效素材規格**　【實測】交換中未辨出獨立粒子；成功交換的格上有一小段亮色，無效交換在交疊時有局部亮色，背景不變暗。第 4 關另有紅棋／粉紅寶石往返，2.081 s 交疊、2.398 s 復位，可見其他棋色同樣彈回。[GPT · L04Grass.mp4](RoyalMatch檢測/run_gpt/videos/L04Grass.mp4)  
**文字樣式**　無。  
**音效／震動**　【實測】看不出交換專屬音，也未辨出失敗交換音。【APK】無效交換有 `WrongMove`、`PlayWrongMoveSfxByLayer`、`AnimateWrongMove`（Neon 查得）；成功交換未見獨立的交換音識別字。只證明程式有這些名稱，未核聽。【建議】成功交換不另配音，交給 RM2 的消除音；無效交換只在回程起點播一個短低音，配最輕觸感。  
**強度分級與降級**　弱。【建議】減少動態時仍保留去回位移，因為它本身就是規則回饋，可把總長縮到 200 ms。  
**讓位規則**　【實測】成功交換在換位首格就扣步，早於消除與目標扣數（GPT、Neon 兩支影片一致）。無效交換不扣步、不觸發補落，也不打斷畫面上的閒置提示框（Neon）。【建議】回程結束前不受理同一對棋，其他格照常可選。  
**常見做壞的樣子**　【建議】① 無效交換也扣步。② 回程沒換前後層，看起來像穿模。③ 換位還沒到位就播消除，玩家看不到自己換了什麼。  
**參考**　【實測】[report.md 第二節](RoyalMatch檢測/run_gpt/report.md)「無效交換」列。  
**可對照的既有卡**　A1 分層落子回饋鏈（補「操作起點」一段）；無效彈回目前沒有對應卡，可在 A1 下新增子項。

### RM2 一般三消、碎屑與補落節奏

**觸發**　交換後形成三連，或補落後自動成形的連鎖。【實測】  
**倫理等級**　🟢 一般。  
**分鏡時間軸**　以第一列紅棋縮到小於半格的 5.415 s 為 0；長距補落另以首枚綠葉進入兩盤空隙的 9.276 s 為 0。

| 時間 (ms) | 圖層 | 元素 | 動作 | 緩動 | 來源 |
|---|---|---|---|---|---|
| 0～70 | 格子特效 | 消除棋、白圈 | 整顆縮去；每個消除格在原地出現淡藍圓盤配白邊，圓內浮出四角小星，紅屑同時顯形 | 【實測】看不出 | 【實測】[GPT · L01Matches.mp4](RoyalMatch檢測/run_gpt/videos/L01Matches.mp4) 5.415～5.869s；[GPT · BfxCascade.png](RoyalMatch檢測/run_gpt/shots/BfxCascade.png) |
| 70～202 | 格子特效 | 白圈、彩屑 | 白圈擴成星點圈；每格約 3～5 個同色不規則碎片與 3～5 個白星點，先向上外散再下墜 | 【實測】碎屑先上後落 | 同上 |
| 202～333 | 盤面 | 補落棋 | 上列棋沿本欄直下約一格 58 px，5.617～5.748 s 通過並佔位；白圈此時仍可見，部分碎片畫在補落棋之前 | 【實測】看不出 | 同上 |
| 404～455 | 格子特效 | 第二批藍棋 | 連鎖的第二批縮小後碎裂；補棋與下一波消除部分重疊。兩波混合後約 0.6 秒仍見殘屑 | 【實測】— | 同上 |
| 0～268（長距） | 盤面 | 綠葉 | 沿 x≈327 穿過兩盤間的地板；+66／+134／+201 ms 中心約在 y=724／800／875，每 67 ms 走 74～76 px；約 +268 ms 在 y≈890 定位 | 【實測】這段接近等速 | 【實測】[GPT · L26BoardPlay.mp4](RoyalMatch檢測/run_gpt/videos/L26BoardPlay.mp4) 9.09～10.89s；[GPT · BxBridgeGravity.png](RoyalMatch檢測/run_gpt/shots/BxBridgeGravity.png) |
| +337～418（長距） | 盤面 | 黃皇冠 | 同欄晚約 110～130 ms 經過相同高度；末格被占時斜往左一格，+337 ms 約 (285,875)，+418 ms 約 (269,890) | 【實測】看不出 | 同上；[GPT · BxBridgeTrail.png](RoyalMatch檢測/run_gpt/shots/BxBridgeTrail.png) |
| 0～767（Neon） | 盤面 | 消除→補落 | 0＝1.249 s 三顆同色瞬消並爆出同色碎粒。0～114 ms 上方棋停住不落；+114 ms 起補落，2 格（約 118 px）距離在 +114／166／234／299 ms 依序落下約 10／35／70／115 px；+650～767 ms 逐排落地，每顆下壓 4～5 px、約 100 ms 回彈；交換到全部停穩約 950 ms | 【實測】補落明顯加速（Neon 原文判為 easeIn）；落地小回彈 | 【實測】[Neon · L01_match_and_idle.mp4](RoyalMatch檢測/run_gemini/videos/L01_match_and_idle.mp4) 1.163～2.148s |
| 【建議】 | 盤面、格子特效 | 消除與補落 | 縮去 60～80 ms；白圈 130～200 ms；補落起步 easeInQuad，到位後最多回彈 4% 一次；殘屑上限 600 ms | 【建議】 | 【建議】 |

**特效素材規格**　【實測】淡藍圓盤配白邊、白四角星；碎屑為原棋色的不規則片，無全盤變暗。長距補落的棋直立、大小不變，沒有光帶，跨盤時不被裁掉；落在草上不會直接破草（HUD 草仍 36）。Neon 量每顆消除棋爆出 4～6 片同色方形或菱形碎粒加白亮點，先拋物線外散再下墜，存活 400～600 ms，與 GPT 的每格 3～5 片相近；消除格內有一格不到 100 ms 的偏白星芒。  
**文字樣式**　無；普通配對不出連擊數字。【實測】  
**音效／震動**　【APK】消除音 `MatchExplode1`～`MatchExplode6`（另有識別字 `GetRandomSfxTypeForMatchExplode`、`SetPitch`、`MinPitch`、`MaxPitch`；由名稱推測可能隨機選音、連鎖時變調，未看程式邏輯，也未核聽）；補落著地 `FallHit1`／`FallHit2`（`CanPlayFallHitSound`）；觸覺 `PlayHapticItemBreak`、`PlayHapticItemDrop`（見 report.md 第四節）。以上由 Neon 查得、主持人在字串表核對存在；實際播放時點、升調幅度與觸覺強弱都量不到。  
**強度分級與降級**　中。【建議】低階機先砍白星點、留同色碎屑；碎屑數降到每格 2 片。  
**讓位規則**　【實測】一般配對只消耗觸發它的一步，本段沒有獨立連鎖計數器；落子完成即可再配對。  
**常見做壞的樣子**　【建議】① 補落等碎屑全落完才開始，連鎖節奏變慢。② 每次連鎖都加大字或震屏，把「普通」的層級吃掉。  
**參考**　【實測】[GPT · L01Matches.mp4](RoyalMatch檢測/run_gpt/videos/L01Matches.mp4) 3.848～4.500s；[GPT · L01Boxes.mp4](RoyalMatch檢測/run_gpt/videos/L01Boxes.mp4) 1.62～2.22s（補落與碎屑離場）。  
**可對照的既有卡**　A1 分層落子回饋鏈（三消版的「碎塊」層）。

### RM3 四種特殊塊生成

**觸發**　四連、L／T 形、2×2、五連。四種都先把參與合成的棋子收進一格，再在該格亮起、放大、縮回成品。【實測】  
**倫理等級**　🟢 一般。  
**分鏡時間軸**　各列以「棋子首見離開格心」為 0。

| 時間 (ms) | 圖層 | 元素 | 動作 | 緩動 | 來源 |
|---|---|---|---|---|---|
| 0～99 | 盤面 | 火箭（橫向四綠） | 0～49 ms 綠葉從左右橫移疊向上排第 3 欄約 (154,454)，最遠約兩格；+99 ms 已換成紅藍火箭 | 【實測】直線橫移；聚攏約 100 ms，取樣不足以定曲線 | 【實測】[GPT · L01Matches.mp4](RoyalMatch檢測/run_gpt/videos/L01Matches.mp4) 5.768～6.365s；[GPT · BfxRocketIn.png](RoyalMatch檢測/run_gpt/shots/BfxRocketIn.png) |
| +152～496 | 格子特效 | 火箭光芯 | +152～232 ms 白芯淡橙黃緣達峰，最亮約一格寬；+301～432 ms 縮回並隨補位沉到 (154,512)；+496 ms 成品清晰 | 【實測】看不出 | 同上 |
| 0～184 | 盤面 | TNT（綠葉交會） | 上、左、下方綠葉收向約 (212,628)，0～117 ms 疊起；+184 ms 出現小桶 | 【實測】聚攏約 0.18 秒 | 【實測】[GPT · L01Matches.mp4](RoyalMatch檢測/run_gpt/videos/L01Matches.mp4) 2.451～3.166s；[GPT · BfxTntMake.png](RoyalMatch檢測/run_gpt/shots/BfxTntMake.png) |
| +250～584 | 格子特效 | TNT 桶身 | +250～318 ms 桶身放大到 1.4～1.6 格、黃腰帶增亮；+384 ms 縮回約 1 格並垂降到 (212,744)；+584 ms 可辨引信與條帶 | 【實測】看不出 | 同上 |
| 0～101 | 盤面 | 螺旋槳（2×2 紅） | 0～52 ms 四顆紅棋水平與垂直擠向左上角約 (386,570)，最遠約對角一格；+101 ms 已成紅黃圓盤 | 【實測】收攏約 100 ms | 【實測】[GPT · L01Finish.mp4](RoyalMatch檢測/run_gpt/videos/L01Finish.mp4) 5.465～5.914s；[GPT · BfxPropIn.png](RoyalMatch檢測/run_gpt/shots/BfxPropIn.png) |
| +150～449 | 格子特效 | 槳光芯 | +150～266 ms 黃白芯爆亮、粉紅盤緣，峰值略大於一格；+383～449 ms 白圈消退，三葉輪廓可辨；圓盤沿同欄落到 (386,686) | 【實測】看不出 | 同上；[GPT · BfxPropMake.png](RoyalMatch檢測/run_gpt/shots/BfxPropMake.png) |
| 0～116 | 盤面 | 光球（直五紅） | 0＝16.349 s 五顆仍對齊在原格。+34～99 ms（16.383～16.448 s）由下往上直收到欄首最高那顆，最下方約四格；+116 ms（16.465 s）已成約半格的彩帶小球 | 【實測】收攏約 100 ms | 【實測】[GPT · L01Finish.mp4](RoyalMatch檢測/run_gpt/videos/L01Finish.mp4) 16.299～17.016s；[GPT · BfxOrbIn.png](RoyalMatch檢測/run_gpt/shots/BfxOrbIn.png)；[核對 · c6_gpt_orb_sheet.png](RoyalMatch檢測/skill_draft/verify/c6_gpt_orb_sheet.png) |
| +167～667 | 格子特效 | 光球色帶 | +167～302 ms（16.516～16.651 s）白芯光峰，膨大到約 1.3 格、邊緣數條彩色水平帶；+333～568 ms 光度回落，彩帶球由 (270,454) 落到 (270,744)；+600 ms（16.949 s）露出紅黃綠藍燈點；+667 ms（17.016 s）落定。report.md 寫的「16.51～17.02 s」是光峰起點到落定，不是生成起點 | 【實測】下落呈加速 | 同上；[GPT · BfxOrbMake.png](RoyalMatch檢測/run_gpt/shots/BfxOrbMake.png) |
| 0～665（Neon） | 盤面、格子特效 | 光球（橫五紅書） | 0＝1.302 s 五顆對齊。+99 ms（1.401 s）疊成一格；+150 ms（1.452 s）小彩球；+201～301 ms 白光峰（約 1.5 格 8 芒星）；+348～548 ms 紅黃青粉白彩帶繞球旋轉，外加一圈白色衝擊環；+600 ms（1.902 s）燈點可見，最後 1.15→1.0 倍回彈。兩代理的節點對得上：收攏約 100～150 ms、+150 ms 小彩球、+600 ms 燈點 | 【實測】收攏約 100～150 ms（Neon 原文 183 ms，抽格偏長） | 【實測】[Neon · L01_lightball_create.mp4](RoyalMatch檢測/run_gemini/videos/L01_lightball_create.mp4) 1.118～2.017s；[核對 · c6_neon_orb_full.png](RoyalMatch檢測/skill_draft/verify/c6_neon_orb_full.png) |
| 【建議】 | 盤面、格子特效 | 任一特殊塊 | 收攏 50～120 ms 直線 easeInQuad；成形光峰 1.3～1.6 格、持續 100～200 ms；縮回 easeOutBack，500～600 ms 內讓成品可辨 | 【建議】 | 【建議】 |

**特效素材規格**　【實測】合成點周圍白四角星：火箭約 5～8 個、槳 6～8 個、光球 4～8 個，TNT 只見少量金白星芒。光罩蓋在成品前；火箭旋轉時有短橫向亮帶，槳有圓形動態模糊，光球的彩帶繞自身轉。背景不壓暗、盤框不震。Neon 記下的成品彈出倍率：火箭 0.7→1.15→1.0、槳 0.8→1.15→1.0（附葉片小轉）、TNT 0.7→1.55→1.0（與 GPT 量的 1.4～1.6 格一致，是四種裡過衝最大的）、光球收尾 1.15→1.0；火箭與槳的落點白環擴到約 1.8 格（約 105 px），TNT 約 2 格。收攏時間 Neon 原文四種都寫約 180 ms，抽格核對光球為 100～150 ms，其餘三種採 GPT 的約 100 ms（TNT 約 0.12～0.18 s）。[Neon · L01_rocket_create.mp4](RoyalMatch檢測/run_gemini/videos/L01_rocket_create.mp4) 1.233～1.833s、[Neon · L01_propeller_create.mp4](RoyalMatch檢測/run_gemini/videos/L01_propeller_create.mp4) 1.231～1.781s、[Neon · L01_rocket_rocket_combo.mp4](RoyalMatch檢測/run_gemini/videos/L01_rocket_rocket_combo.mp4) 2.170～2.653s（TNT）  
**文字樣式**　生成本身不顯示數字。【實測】  
**音效／震動**　【APK】`GetRocketCreationSfx`、`GetTntCreationSfx`、`GetPropellerCreationSfx`；光球只找到相關的 `lightballStartSfxKey`，無法證明是生成音。  
**強度分級與降級**　中，集中一格。【建議】降級保留「收攏→成品」兩拍，取消光峰放大。  
**讓位規則**　【實測】本次樣本的合成焦點：火箭在橫排合體點（第 3 欄），TNT 在交會格，槳在 2×2 的左上格，光球在直五的最高格；之後隨補位下落。同幀其他配對的碎屑照常畫。  
**常見做壞的樣子**　【建議】① 成品直接出現在空格，玩家不知道是哪幾顆合成。② 光峰蓋住鄰格太久，下一步看不清。  
**參考**　【實測】[report.md 第二節](RoyalMatch檢測/run_gpt/report.md) 特殊棋總表。  
**可對照的既有卡**　新增（三消特殊塊合成）；成形光峰的節奏可補 A1 的「碎塊」段。

### RM4 四種特殊塊單獨引爆

**觸發**　玩家點擊或交換單一特殊塊，或被其他爆炸波及。【實測】  
**倫理等級**　🟢 一般。  
**分鏡時間軸**　各列以首見引爆的取樣為 0。

| 時間 (ms) | 圖層 | 元素 | 動作 | 緩動 | 來源 |
|---|---|---|---|---|---|
| 0～67 | 格子特效 | 火箭 | 單格雙頭火箭從中分開，兩紅藍彈頭朝外、露出金色噴口；起點約 (154,599) | 【實測】— | 【實測】[GPT · L04Moves.mp4](RoyalMatch檢測/run_gpt/videos/L04Moves.mp4) 13.867～14.399s；[GPT · BfxRocket.png](RoyalMatch檢測/run_gpt/shots/BfxRocket.png) |
| +48～484 | 格子特效 | 彈頭、尾焰 | 13.915 s 出膛，出膛前約 50 ms 較慢；之後左右彈頭**等速，約 900 px/s**（量得 840～970 px/s，約每 65 ms 一格）。發射點 x≈154 偏左：左頭只走約 154 px，出膛後 +102～117 ms 抵左緣；右頭走約 386 px，14.265 s（出膛後約 +350 ms）到 x≈535。左頭先到是距離造成，不是速度不同。+417～484 ms 出畫，尾焰由內而外退。尾長 3～5 格。原文「平均約 1,000 px/s」偏高 | 【實測】方向固定、等速 | 同上；[GPT · BfxRocketTrail.png](RoyalMatch檢測/run_gpt/shots/BfxRocketTrail.png)；[核對 · c1_gpt_rocket_ruler.png](RoyalMatch檢測/skill_draft/verify/c1_gpt_rocket_ruler.png)、[核對 · c1_gpt_rocket_sheet.png](RoyalMatch檢測/skill_draft/verify/c1_gpt_rocket_sheet.png) |
| 0～652（Neon） | 格子特效 | 火箭（第 1 關） | 0＝1.002 s 零前搖分裂，中央迸橘金火光。發射點 x≈385 偏右，左頭量得 840～910 px/s，與 GPT 同速；經過的木箱在彈頭觸及當下碎、頁首當下扣。+350～652 ms 橫貫整排的濃白煙帶（寬約 35 px，內層暖橘金）在彈頭離開後約 300 ms 淡出並略變細；空出的欄由先清端往後端依序補落，全程約 950 ms。Neon 原文「約 1,100 px/s、每格 50～55 ms」偏高 | 【實測】等速 | 【實測】[Neon · L01_rocket_explode.mp4](RoyalMatch檢測/run_gemini/videos/L01_rocket_explode.mp4) 0.936～2.019s；[核對 · c1_neon_rocket_ruler.png](RoyalMatch檢測/skill_draft/verify/c1_neon_rocket_ruler.png)、[核對 · c1_neon_rocket_sheet.png](RoyalMatch檢測/skill_draft/verify/c1_neon_rocket_sheet.png) |
| 0～350 | 格子特效 | TNT | 0～101 ms 白芯由約 1～2 格膨成數格並推開首批木屑；+169～350 ms 鄰近 TNT 依次起爆，爆心往右上移 | 【實測】— | 【實測】[GPT · L01TNT.mp4](RoyalMatch檢測/run_gpt/videos/L01TNT.mp4) 3.203～4.170s；[GPT · BfxTnt.png](RoyalMatch檢測/run_gpt/shots/BfxTnt.png) |
| +116～886 | 盤面 | 盤框（震屏，連爆） | **整盤平移**，盤頂與盤底金邊同量，HUD 不動。3.319～3.337 s 上移約 17 px，3.354 s 回位；3.454 s 下移約 11 px；3.585 s 再上移約 12 px 並帶橫移。每次約 50～80 ms，下一爆再震，方向不固定。+400～534 ms 退成黃白放射與半透明煙，+585～886 ms 只剩尾焰、碎片、補棋 | 【實測】看不出曲線 | 同上；[GPT · BfxTntEdge.png](RoyalMatch檢測/run_gpt/shots/BfxTntEdge.png)、[GPT · BfxHudEdge.png](RoyalMatch檢測/run_gpt/shots/BfxHudEdge.png)；[核對 · n2_gpt_tnt_top.png](RoyalMatch檢測/skill_draft/verify/n2_gpt_tnt_top.png)、[核對 · n2_gpt_tnt_bottom.png](RoyalMatch檢測/skill_draft/verify/n2_gpt_tnt_bottom.png) |
| 0～734（Neon） | 格子特效、盤面 | TNT（單顆） | 0＝1.052 s 零前搖起爆。0～184 ms 白黃火球由約 1.6 格擴到 5×5（約 300 px），外圈銳利白環；震盤：+53 ms（1.105 s）整盤下移約 10 px，+102 ms 上回約 4 px，約 +170 ms 只剩 ±2 px，150～200 ms 收住（Neon 原文寫 4～6 px，抽格偏小）；+184～300 ms 轉成灰白濃煙並開始補落；+300～667 ms 濃煙上浮淡出；碎粒 30～40 顆、木屑 20 塊以上，+734 ms 落出畫面 | 【實測】單顆只震一個來回 | 【實測】[Neon · L01_tnt_explode.mp4](RoyalMatch檢測/run_gemini/videos/L01_tnt_explode.mp4) 1.009～2.086s；[核對 · n2_neon_tnt_shake.png](RoyalMatch檢測/skill_draft/verify/n2_neon_tnt_shake.png)、[核對 · n2_neon_tnt_shake_zoom.png](RoyalMatch檢測/skill_draft/verify/n2_neon_tnt_shake_zoom.png) |
| 0～650 | 格子特效 | 螺旋槳 | 0～215 ms 槳轉成金黃圓盤起飛，原位十字四鄰受擊；+316～650 ms 先向左上抬升約 50 px，再朝左下轉 | 【實測】前慢 | 【實測】[GPT · L01Finish.mp4](RoyalMatch檢測/run_gpt/videos/L01Finish.mp4) 2.102～3.532s；[GPT · BfxSingleProp.png](RoyalMatch檢測/run_gpt/shots/BfxSingleProp.png) |
| +766～1,199 | 格子特效 | 螺旋槳 | +766～1,101 ms 快速下衝並向右下回勾（中段向左偏約 90 px）；+1,199 ms 原木箱爆開、槳消失。全程 (444,570)→(386,861)，輪廓放大到約 1.5 格，下有半透明圓影 | 【實測】後快，接近終點兩格加速明顯 | 同上；[GPT · BfxSinglePropTrail.png](RoyalMatch檢測/run_gpt/shots/BfxSinglePropTrail.png) |
| +81～564 | 格子特效 | 光球射線 | +81 ms 球面亮起；+144～435 ms 從約 (95,481) 依次射向同色綠葉，近端先亮、遠端後亮，約 0.29 秒內伸完；+498～564 ms 各葉亮綠白邊 | 【實測】間隔不齊，無固定間隔 | 【實測】[GPT · LightballActivation.mp4](RoyalMatch檢測/run_gpt/videos/LightballActivation.mp4) 1.112～2.245s；[GPT · BfxOrb.png](RoyalMatch檢測/run_gpt/shots/BfxOrb.png) |
| +645～1,061 | 格子特效 | 光球白環 | +645 ms 白閃、綠葉分解；+699～981 ms 白環由單格擴到約三格直徑，環緣由白轉金後淡出；+1,061 ms 圈退、補位。步數 25→24 | 【實測】看不出 | 同上 |
| 0～867（Neon） | 格子特效 | 螺旋槳（第 1 關） | 0＝1.062 s。0～300 ms 原地向四鄰噴乳白十字氣浪，本體轉成粉金圓盤並抬升；含旋轉殘影的圓盤在 +200～400 ms 最大約 2 格寬，地面陰影偏移 15～20 px；先向左上漂（預備弧），再沿弧線俯衝；命中在 +800～867 ms 之間（1.862～1.929 s），白金閃光約 1.8 格、約 250 ms 淡出。Neon 原文寫 +1,018 ms 命中、峰值 1.8 倍，抽格命中時間偏長；GPT 寫「輪廓約 1.5 格」量的是不含殘影的本體，兩者是不同量法，可並存 | 【實測】先慢後快 | 【實測】[Neon · L01_propeller_explode.mp4](RoyalMatch檢測/run_gemini/videos/L01_propeller_explode.mp4) 0.996～2.379s；[核對 · n7_neon_prop_sheet.png](RoyalMatch檢測/skill_draft/verify/n7_neon_prop_sheet.png) |
| 0～1,499（Neon） | 格子特效 | 光球＋綠葉（第 1 關） | 0＝1.099 s 交換。0～200 ms 光球高速自轉、亮青白外環與彩色水平電流環；+300～1,000 ms 雷射分批射向全盤同色棋，間隔 50～80 ms，光束白芯青邊、寬 8～12 px，全程保持連著；被鎖定的棋亮青白光圈並微抖；+1,098 ms 光束同時切斷，球縮成約 1.3 格白球；+1,198～1,499 ms 白青衝擊環 1.3→3.5 格（約 210 px），同色棋在同一格一起爆裂 | 【實測】分批點名、一次結算 | 【實測】[Neon · L01_lightball_and_win.mp4](RoyalMatch檢測/run_gemini/videos/L01_lightball_and_win.mp4) 1.099～2.698s |
| 【建議】 | 盤面 | 範圍爆炸震屏 | 只震棋盤層、不震 HUD；整盤平移 0.15～0.3 格（約 10～17 px）、每次往返 50～80 ms、方向可變、一次爆一次 | 【建議】 | 【建議】 |

**特效素材規格**　【實測】火箭尾焰白芯、金黃與淡橙邊，夾白四角亮點，沿途每格噴棋色屑；高亮只在一列。TNT 白芯外黃、橙、淡粉，數十塊木片跳高後下墜，煙屑可越過盤外，無全畫面暗幕。槳盤紅外緣、黃內環、粉紅輪心，主要追得到的是本體與陰影，無長光帶。光球射線為連續直線，白芯帶淺黃或青邊，沒有移動彈體。  
**文字樣式**　無。【實測】  
**音效／震動**　【APK】`GetRocketExplodeSfx`、`GetTntExplodeSfx`、`GetPropellerTakeOffSfx`、`GetPropellerFlySfx`、`GetPropellerHitSfx`、`PropellerLand`、`lightballStartSfxKey`、`LightballRay1`～`LightballRay3`、`LightballExplode`、`LightballPop`；觸覺 `PlayRocketMoveHaptic`、`PlayHapticItemBreak`、`CallExplodeHaptic`、`CallStrongHaptic`；震盤 `ShakeGrid`、`StrongShake`。後兩組由 Neon 查得、字串表核對存在。播放時點未核聽。  
**強度分級與降級**　火箭、TNT、光球強；槳中（依第一部分的強度分級，GPT report 的歸類，不是量測值）。【建議】降級時保留火箭直線與光球射線（它們交代「哪些格被打到」），先拿掉煙霧和木片數量。  
**讓位規則**　【實測】只有 TNT 類看得到盤框震動，火箭與光球未見；震動是整盤平移、方向不固定，HUD 固定。單顆 TNT 約 10 px 一個來回（Neon），連爆時每爆一次、單次 11～17 px（GPT）。槳起飛後畫在所有棋子與碎屑之上，飛越的非目標棋保持原狀，下方可照常補落。  
**常見做壞的樣子**　【建議】① 每種特殊塊都震屏，強度失去層次。② 光球射線一次全亮，玩家讀不到「同色被點名」。③ 槳直接瞬移到目標，看不出它挑了哪一格。  
**參考**　【實測】[report.md 第二節](RoyalMatch檢測/run_gpt/report.md) 特殊棋總表。  
**可對照的既有卡**　新增（三消特殊塊引爆）；震屏只震盤面可補第一部分「9. 效能與降級」的震屏原則。

### RM5 特殊塊兩兩組合（六種代表）

**觸發**　兩個相鄰特殊塊互換，整組只消耗一步。【實測】  
**倫理等級**　🟢 一般。  
**分鏡時間軸**　各組以兩件首見重疊或首見亮核為 0。

| 時間 (ms) | 圖層 | 元素 | 動作 | 緩動 | 來源 |
|---|---|---|---|---|---|
| 0～360 | 格子特效 | 螺旋槳＋TNT | 0～96 ms 靠攏後一起從 1 格放大到 1.4～1.6 格；+177～360 ms 槳帶 TNT 升空，起點留十字閃 | 【實測】— | 【實測】[GPT · L01Finish.mp4](RoyalMatch檢測/run_gpt/videos/L01Finish.mp4) 20.199～21.734s；[GPT · BfxTntProp.png](RoyalMatch檢測/run_gpt/shots/BfxTntProp.png) |
| +461～1,354 | 格子特效 | 同上 | +461～1,260 ms 兩模型繞共同中心互換前後，(125,745)→(502,860)，先往下彎再近水平向右，中線下凸約 30～50 px；+1,354 ms 末箱引爆、模型消失。14→13 步，末箱 1→綠勾 | 【實測】末段兩件水平間距增加，曲線看不出 | 同上；[GPT · BfxTntPropTrail.png](RoyalMatch檢測/run_gpt/shots/BfxTntPropTrail.png) |
| 0～760 | 格子特效 | 雙火箭十字 | 0～100 ms 合併到下方格 (182,716)，中央亮白；+150 ms 成短十字；+200～330 ms 四彈頭沿列、欄外拉；+430～530 ms 出盤；+760 ms 尾光大多散。18→17 步 | 【實測】四頭起飛近乎同時 | 【實測】[GPT · PairHVL12.mp4](RoyalMatch檢測/run_gpt/videos/PairHVL12.mp4) 0.81～1.66s；[GPT · BxTwinRockets.png](RoyalMatch檢測/run_gpt/shots/BxTwinRockets.png) |
| +60～910 | 格子特效 | 光球＋TNT | +60～150 ms 原點繞出彩圈，白束先指右上；+210～830 ms 白束依次轉向遠端，綠葉在原格直接換成 TNT；約 +910 ms 光束收掉 | 【實測】各線持續時間不同 | 【實測】[GPT · PairLTL12.mp4](RoyalMatch檢測/run_gpt/videos/PairLTL12.mp4) 0.88～3.41s；[GPT · BxColorTnt.png](RoyalMatch檢測/run_gpt/shots/BxColorTnt.png) |
| +1,000～1,700 | 格子特效 | 同上 | +1,000～1,300 ms 白金圓環外擴後退掉，短暫可讀全盤；+1,415 ms 可數到 18 只 TNT；+1,540～1,700 ms 多爆心幾乎同時覆盤，之後才補落。14→13 步 | 【實測】— | 同上；[GPT · BxColorTntTrail.png](RoyalMatch檢測/run_gpt/shots/BxColorTntTrail.png) |
| +51～1,199 | 格子特效、遮罩 | 雙光球蓄力 | +51～101 ms 兩球重疊；+153～268 ms 橫向換位拖出黃藍綠桃紅短帶，最大總寬約 165～185 px；+483～1,199 ms 中央粉白暈漸亮成白芯，彩色光絲向中心彎入。牆面 RGB 平均約 98→38，亮度約餘 39% | 【實測】看不出 | 【實測】[GPT · L28DoubleLightball.mp4](RoyalMatch檢測/run_gpt/videos/L28DoubleLightball.mp4) 1.01～4.43s；[GPT · BxDoubleLightSpin.png](RoyalMatch檢測/run_gpt/shots/BxDoubleLightSpin.png) |
| +1,251～1,717 | 格子特效 | 雙光球圓環 | +1,251 ms（2.332 s）直徑約 160 px 實白圓；外緣半徑 2.418 s 約 150～160、2.532 s 225～230、2.615 s 垂直約 300、2.698 s 約 380 px；木箱 2.380／2.418／2.466／2.497／2.532 s 為 27／14／6／4／1，2.798 s 大綠勾 | 【實測】尾段約每 100 ms 推進 75～95 px | 同上；[GPT · BxDoubleLightWave.png](RoyalMatch檢測/run_gpt/shots/BxDoubleLightWave.png)、[GPT · BxDoubleLightCounts.png](RoyalMatch檢測/run_gpt/shots/BxDoubleLightCounts.png) |
| 0～918（Neon） | 格子特效 | 雙火箭十字（第 1 關） | 0＝1.119 s。0～135 ms 左火箭滑入右火箭格合併、閃橘白火光；+135 ms 四頭同時發射，上頭衝出盤頂直到 HUD 下方天空；+568～918 ms 十字煙帶約 350 ms 淡出；一步清 7 箱（18→11）。彈頭速度 Neon 原文寫約 1,050 px/s，單火箭抽格為約 900 px/s（RM4），組合未另量 | 【實測】四頭同時、等速 | 【實測】[Neon · L01_rocket_rocket_combo.mp4](RoyalMatch檢測/run_gemini/videos/L01_rocket_rocket_combo.mp4) 1.055～2.104s |
| 0～2,402（Neon） | 格子特效 | 螺旋槳＋直火箭（第 1 關） | 0＝1.185 s。0～151 ms 直火箭滑入槳格合併；+151～402 ms 原地四向十字氣浪，槳與火箭並肩放大到約 1.6 倍升空、各帶地面陰影，微向左下蓄勢；+468～1,351 ms 兩件並肩沿下垂弧線（弧垂 40～50 px）從約 (210,740) 飛到 (505,800)，約 0.88 s，中段約 1.7 倍、末段縮回 1.0；+1,435 ms 命中白金閃光；停約 80 ms 後在落點沿原火箭方向（直向）發射，貫穿整欄；+2,069～2,402 ms 白煙淡出 | 【實測】先慢後快 | 【實測】[Neon · L01_propeller_rocket_combo.mp4](RoyalMatch檢測/run_gemini/videos/L01_propeller_rocket_combo.mp4) 1.104～3.587s |
| 0～2,300（Neon） | 格子特效、HUD | 光球＋火箭（第 2 關） | 0＝1.125 s。0～200 ms 火箭融入光球、亮彩虹水平光帶；+283～899 ms 每 50～70 ms 射出 2～3 道雷射，命中全盤最多的顏色（藍盾 12 顆），每顆被觸及當下閃白、變成橫或直火箭；+982～1,318 ms 白環 1.2→3.5 格約 270 ms 淡出；+1,049～2,300 ms 變身火箭以 60～100 ms 錯開、波浪式齊射，單步清 22 箱，頁首 23→3 逐次跳減；國王 +1,550 ms 起張嘴大笑 | 【實測】先點名換身、再分波齊射 | 【實測】[Neon · L02_lightball_rocket_combo.mp4](RoyalMatch檢測/run_gemini/videos/L02_lightball_rocket_combo.mp4) 1.125～3.425s |
| 【建議】 | 格子特效 | 任一組合 | 「合體 0～150 ms → 預告目標 → 一次結算」三拍；預告階段（換成 TNT、亮出靶格）至少留 150 ms 可讀的靜止盤面 | 【建議】 | 【建議】 |

**特效素材規格**　【實測】槳＋TNT 飛行時兩模型輪流遮彼此，本體無長尾，機身下有移動陰影。雙火箭為白芯金邊連續火焰，後段散成點粒。光球＋TNT 的白線帶窄淡藍外暈；換成的桶各有一點金色高光。雙光球的主環在棋盤前，門板與木屑繼續飛過空白處，頁首目標、步數與國王保持可讀。其他組合（雙 TNT 蓄力約 1.7 秒、槳＋直火箭搬運後分射、TNT＋橫火箭三列齊射、光球＋直火箭 14 葉換箭、雙槳三架分飛）見 fx_spec.md「棋盤連鎖」各節。  
**文字樣式**　無組合名稱字。【實測】  
**音效／震動**　【APK】`PlayComboSfx`、`PropellerRocketCombo`、`LightballRocketCombo`（Neon 查得）、`GetPropellerFlySfx`、`GetTntExplodeSfx`、`RocketRocketCombo`、`LightballTntCombo`、`LightballTntComboMake`、`LightballLightballCreate`、`LightballLightballExplode`、`LightballComboStart`、`LightballComboEnd`。槳＋TNT 的組合專屬聲音看不出。  
**強度分級與降級**　強（依第一部分的強度分級）。【實測】雙光球另壓暗盤外背景（約餘 39%）。【建議】降級時保留「換成 TNT」與「雙光球壓暗」兩個資訊點，其餘只留一次爆光。  
**讓位規則**　【實測】雙光球期間只壓暗盤外背景，HUD 仍可讀；目標數在環掃過時逐格扣。多爆心重疊時無法拆出單顆震幅。  
**常見做壞的樣子**　【建議】① 組合跳過預告直接爆，玩家不知道為何全盤清空。② 飛行組合沒有陰影，看不出在盤面上方。  
**參考**　【實測】[report.md 第二節](RoyalMatch檢測/run_gpt/report.md)「兩種相鄰特殊棋交換」「雙火箭、光球配 TNT」「雙光球指定交換」。  
**通用規則【建議】**　① 合成落點：玩家主動交換時，特殊塊生在玩家拖進去的那一格；連鎖自動成形時，取形狀的交點格（L、T 形）或直線的中間偏下格。② 組合範圍起點：火箭＋火箭＝十字一列一欄；TNT＋TNT＝5×5（單顆 3×3）；火箭＋TNT＝3 列＋3 欄；槳＋任一＝槳帶著該特殊塊飛到目標再觸發；光球＋普通＝消同色；光球＋特殊＝同色全部變成該特殊塊再逐一觸發；光球＋光球＝全盤。③ 多架螺旋槳同時起飛時，每架鎖不同目標格。④ 每種組合都先有 150～250 ms 的「合體預告」再爆，強度與震屏照 RM4 的上限，不疊加。
**可對照的既有卡**　新增（特殊塊組合）。

### RM6 障礙物分層破壞

**觸發**　相鄰配對或特殊塊命中障礙。外層先剝落、仍佔格，最後一層破了才讓出格子。【實測】  
**倫理等級**　🟢 一般。  
**分鏡時間軸**　各列以首見裂開或首見部件離位為 0。

| 時間 (ms) | 圖層 | 元素 | 動作 | 緩動 | 來源 |
|---|---|---|---|---|---|
| 0～979 | 格子特效 | 單層木箱 | 0～134 ms 裂成大塊與細屑；+197～264 ms 大片飛到原格上方約一格（躍高 40～85 px）；+329～579 ms 下落穿過新棋；+748～979 ms 越過盤底。單箱 4～7 塊大中木片。頁首 36→33 最早在 1.233 s，早於 1.270 s 的碎片可見格 | 【實測】先上拋、翻面後向下加速 | 【實測】[GPT · L01Boxes.mp4](RoyalMatch檢測/run_gpt/videos/L01Boxes.mp4) 1.136～2.249s；[GPT · BfxBoxEnd.png](RoyalMatch檢測/run_gpt/shots/BfxBoxEnd.png) |
| 0～1,069 | 格子特效 | 雙層木箱外板 | 0～82 ms 帶兩顆鉚釘的長板抬離、露出淺棕內箱；+181～348 ms 翻轉、高點換向（抬高約一格）；+451～1,069 ms 陸續掉出原格。頁首維持 25；內箱被炸後才 25→20 | 【實測】看不出 | 【實測】[GPT · L03LayeredBoxes.mp4](RoyalMatch檢測/run_gpt/videos/L03LayeredBoxes.mp4) 2.364～3.535s、4.85～6.01s；[GPT · BfxLayerBox.png](RoyalMatch檢測/run_gpt/shots/BfxLayerBox.png) |
| 0～700（Neon） | 格子特效 | 雙層木箱外板（第 3 關） | 0＝約 2.665 s 帶釘橫板離箱。每箱 1～2 條整片長板翻滾上拋，約 2.87～2.97 s 到頂，比起點高約 40～60 px（0.7～1 格；Neon 原文寫 25～35 px，抽格偏小；GPT 寫約一格，相符），之後旋轉下墜出盤，存活 650～700 ms；只伴 2～3 團灰白小塵，約 150 ms 淡出，明顯少於全毀時的 6～8 片木屑，用來區分「降層」與「摧毀」；頁首不扣 | 【實測】上拋減速、頂點滯空後加速下落 | 【實測】[Neon · L03_invalid_and_2layer_box.mp4](RoyalMatch檢測/run_gemini/videos/L03_invalid_and_2layer_box.mp4) 2.617～3.465s；[核對 · n10_neon_2layer_plank_ruler.png](RoyalMatch檢測/skill_draft/verify/n10_neon_2layer_plank_ruler.png) |
| 0～1,184 | 盤面、格子特效 | 草地 | 0～83 ms 由完整方格裂成小葉、露淡藍格；+171～252 ms 小葉蓋在藍棋白圈上；+335～500 ms 葉群過下一列；+584～1,184 ms 變稀疏。每格十餘枚葉。49→46→44（2.631 s 仍 49、2.701 s 已 46） | 【實測】葉片間距越拉越開 | 【實測】[GPT · L04Moves.mp4](RoyalMatch檢測/run_gpt/videos/L04Moves.mp4) 2.398～3.849s；[GPT · BfxGrass.png](RoyalMatch檢測/run_gpt/shots/BfxGrass.png) |
| +68～768 | 盤面 | 雙層草 | +117～266 ms 深綠草片浮起、露出較亮綠底，綠通道中值 RGB (81,138,39)→(109,181,44)；+700～768 ms 新棋站穩，HUD 維持 32。第二次命中（6.196 s）才露藍灰底，32→29 | 【實測】— | 【實測】[GPT · L24BoardPlay.mp4](RoyalMatch檢測/run_gpt/videos/L24BoardPlay.mp4) 2.83～7.49s；[GPT · BxLawnTwoHit.png](RoyalMatch檢測/run_gpt/shots/BxLawnTwoHit.png) |
| 0～720（Neon） | 盤面、格子特效 | 雙層草（第 6 關） | 第一層 0＝1.241 s：濃密深綠厚草剝去、露出淺綠平滑草墊，頁首不扣；6～8 片深綠小葉上彈約 25 px 後飄落，存活約 550 ms。第二層（同片影片約 3 s 處）：淺綠草墊消失露藍灰格、當下扣數，爆出 2～3 團亮白小絨煙（約 250 ms）加 5～6 片亮綠小葉，葉片下落比木屑慢，存活 550～600 ms。深綠→淺綠→灰底三段對比鮮明，兩層的粒子量也不同 | 【實測】葉片輕飄、重力小 | 【實測】[Neon · L06_double_grass.mp4](RoyalMatch檢測/run_gemini/videos/L06_double_grass.mp4) 1.241～1.773s、約 3 s；單層對照 [Neon · L04_grass_clear.mp4](RoyalMatch檢測/run_gemini/videos/L04_grass_clear.mp4) 1.245～1.963s |
| 0～860 | 格子特效 | 櫥櫃雙門 | 0～150 ms 兩扇米白長門從 (183,570) 分向左右上方、翻到近橫向；約 +220 ms 弧頂（上升一格多）；約 +420 ms 翻到近豎直加速下落；+710 ms 蓋過下一座櫃；+860 ms 掉出盤外。26→25 步，盤數維持 38 | 【實測】先上後加速下落 | 【實測】[GPT · L11BoardPlay.mp4](RoyalMatch檢測/run_gpt/videos/L11BoardPlay.mp4) 5.37～6.50s；[GPT · BxDoorThrow.png](RoyalMatch檢測/run_gpt/shots/BxDoorThrow.png) |
| 0～1,300 | 格子特效 | 櫃內餐盤 | 0～約 100 ms 白盤原位強閃、碎裂；+180～350 ms 金邊弧塊先上跳半格至一格再下落；+417 ms 頁首 34→32；+1,200～1,300 ms 仍有碎片經過下櫃。頁首 12.967 s 38、13.048 s 34 | 【實測】看不出 | 【實測】[GPT · L11BoardPlay.mp4](RoyalMatch檢測/run_gpt/videos/L11BoardPlay.mp4) 12.97～14.36s；[GPT · BxCupboardPlate.png](RoyalMatch檢測/run_gpt/shots/BxCupboardPlate.png) |
| 0～550 | 格子特效 | 櫃體瓦解 | 最後一盤破後，0～120 ms 櫃心爆白，紫框、白層板、金件整片外翻；+170～340 ms 大塊轉向下落；+440～550 ms 棋子已填回 2×2 櫃位 | 【實測】看不出 | 【實測】[GPT · PairHVL12.mp4](RoyalMatch檢測/run_gpt/videos/PairHVL12.mp4) 2.05～2.95s；[GPT · BxCupboardEnd.png](RoyalMatch檢測/run_gpt/shots/BxCupboardEnd.png) |
| 0～500 | 格子特效 | 郵筒 | +0 ms 金色橫片抬起露黑口；+40 ms 露出縮小的信；+105 ms 信出槽、紅蠟印清楚；+151～201 ms 信一躍到上方約 2.3 格（約 133 px，量法見 RM7）、近一格寬；+350～500 ms 箱體回待機，原格仍是郵筒。開槽期間目標維持 46 | 【實測】看不出 | 【實測】[GPT · L21BoardPlay.mp4](RoyalMatch檢測/run_gpt/videos/L21BoardPlay.mp4) 5.55～6.90s；[GPT · BxMailBoxSide.png](RoyalMatch檢測/run_gpt/shots/BxMailBoxSide.png) |
| +68～149 | 盤面 | 郵筒額滿 | 收滿後約 +68 ms 第一箱黑縫被整片金色橫板封住，+149 ms 第二箱也關閉，箱子留在原格到盤末 | 【實測】— | 【實測】[GPT · PairHLL22.mp4](RoyalMatch檢測/run_gpt/videos/PairHLL22.mp4) 2.64～4.05s；[GPT · BxMailQuota.png](RoyalMatch檢測/run_gpt/shots/BxMailQuota.png) |
| 【建議】 | 格子特效 | 外層剝落 | 外層件 1 片、拋高 0.7～1.2 格、存活 800～1,000 ms；剝落後換一張明顯不同的內層圖，不扣數 | 【建議】 | 【建議】 |

**特效素材規格**　【實測】碎片都是有體積的實體片（王冠面板、木框、鉚釘板、門板、瓷盤弧塊、草葉），向上外拋後往盤底落，可越過盤框，無光帶。四層箱面依序是直鉚板、雙橫板、單橫板、裸皇冠，同一排各格可同時處於不同層。[GPT · BxCrateFourStages.png](RoyalMatch檢測/run_gpt/shots/BxCrateFourStages.png)  Neon 第 1 關單層木箱：6～8 塊棕色木板加 2～3 團白塵，木板先上炸 30～50 px 並扇形翻滾，塵約 230 ms 淡出，木板約 800～900 ms 落出盤底；與 GPT 的 4～7 塊、躍高 40～85 px 屬同一區間（各自取的木片不同）。[Neon · L01_match_and_idle.mp4](RoyalMatch檢測/run_gemini/videos/L01_match_and_idle.mp4) 1.249～2.148s  
**文字樣式**　無。  
**音效／震動**　【APK】`GetBoxBreak1Sfx`、`GetBoxLayerBreak1Sfx`、`GetGrassClearSfx`、`GetGrassClear1Sfx`、`GetGrassClear2Sfx`、`Grass2`、`CupboardCoverTap`、`CupboardDoorBreak`、`GetPlate1Sfx`～`GetPlate3Sfx`、`CupboardContainerBreak`、`GetMailExitSfx`、`GetMailCloseSfx`、`PlayMailboxCloseSound`。層數與音檔的逐一對應看不出。  
**強度分級與降級**　中。【建議】降級時每次只拋一片代表件，保留「換內層圖」。  
**讓位規則**　【實測】碎屑一律往下、不往頁首；木箱、草地、餐盤的頁首數字在原位扣。郵筒例外，信要飛到頁首才扣（見 RM7）。  
**常見做壞的樣子**　【建議】① 外層剝落也扣數，玩家以為已清掉。② 內外層用相近顏色，看不出還剩一層。  
**參考**　【實測】[report.md 第二節](RoyalMatch檢測/run_gpt/report.md)「木箱、草地、目標格」「櫥櫃、餐盤」。  
**可對照的既有卡**　新增（障礙物分層）；「剝落不扣數」可補 X6 目標槽重排的計數規則。

<a id="rm-collect"></a>

### RM7 目標收集飛向頁首

**觸發**　消除命中目標物。Royal Match 有兩種計數：沒有飛行物的目標在頁首原位立即扣；有飛行物的目標（封蠟信、救王光束、獎勵金幣）抵達頁首才扣。【實測】  
**倫理等級**　🟢 一般。  
**分鏡時間軸**　各列的 0 ms 寫在動作欄開頭。

| 時間 (ms) | 圖層 | 元素 | 動作 | 緩動 | 來源 |
|---|---|---|---|---|---|
| 0～632 | HUD | 原位扣數（連爆） | 0＝3.252 s。22；+32 ms 14；+49 ms 13；+101 ms 12；+167 ms 11；+282 ms 10；+365 ms 9；+632 ms 8。整組字直接替換，間隔 17～267 ms，首個爆心可辨前已開始扣；未見箱圖飛往頁首，碎片在 8 之後仍在掉 | 【實測】無逐位翻牌、無目標槽脈衝 | 【實測】[GPT · L01TNT.mp4](RoyalMatch檢測/run_gpt/videos/L01TNT.mp4) 3.219～4.501s；[GPT · BfxChainTargetsEarly.png](RoyalMatch檢測/run_gpt/shots/BfxChainTargetsEarly.png) |
| 0～446 | HUD | 完成勾 | 0＝21.652 s 末箱數字消失。0～146 ms 暫留無數字箱圖；+196 ms 超大綠勾（寬逾 150 px，超出箱圖）；+247～297 ms 縮回；+346 ms 金白閃；+446 ms 小綠勾（20～30 px）留在箱圖右下 | 【實測】看不出 | 【實測】[GPT · L01Finish.mp4](RoyalMatch檢測/run_gpt/videos/L01Finish.mp4) 21.60～22.10s；[GPT · BfxComboHud.png](RoyalMatch檢測/run_gpt/shots/BfxComboHud.png) |
| 0～301（Neon） | HUD | 完成勾（第 1 關） | 0＝2.397 s 末箱扣完。約 3.0 倍的立體綠勾砸在目標卡上，約 200 ms（到 2.598 s）縮回 1.0 倍貼在箱圖右下；縮回後約 500 ms（距末箱扣完約 700 ms，3.100 s）才開始壓暗出牌匾（RM9） | 【實測】先大後縮 | 【實測】[Neon · L01_lightball_and_win.mp4](RoyalMatch檢測/run_gemini/videos/L01_lightball_and_win.mp4) 2.397～2.698s |
| 0～600 | 格子特效 | 封蠟信第一段 | 0＝5.592 s 三槽同幀出信。最上方一封幾乎垂直上拋：信封中心從郵槽口 y≈441（金拱頂 y≈416）升到 +161 ms（5.753 s）的 y≈308，**約 133 px（約 2.3 格）**；若從原文起點 (472,455) 量約 147 px，原文 145 px 屬此定義，「約兩格（116 px）」是粗估，不再使用。頂點附近停約 200 ms（5.75～5.95 s），期間先下沉約 13 px（5.868 s 約 y321）再回升到 5.953 s 的 y≈311；之後帶陰影回落並向左偏，6.069 s 約 y361，+530～600 ms 約 (425,400)。三信上拋時呈直列 | 【實測】上拋減速、頂點滯空並小幅浮沉、再回落；只有閃點，無連續尾 | 【實測】[GPT · L21BoardPlay.mp4](RoyalMatch檢測/run_gpt/videos/L21BoardPlay.mp4) 5.55～6.90s；[GPT · BxMailArc.png](RoyalMatch檢測/run_gpt/shots/BxMailArc.png)；[核對 · c2_mail_ruler.png](RoyalMatch檢測/skill_draft/verify/c2_mail_ruler.png)、[核對 · c2_mail_ruler_zoom.png](RoyalMatch檢測/skill_draft/verify/c2_mail_ruler_zoom.png)、[核對 · c2_mail_sheet.png](RoyalMatch檢測/skill_draft/verify/c2_mail_sheet.png) |
| +710～930 | 格子特效→HUD | 封蠟信第二段 | 轉向左上加速：+710 ms 約 (340,360)，+780 ms 約 (270,295)，+850 ms 約 (200,225)，+910～930 ms 進入 (92,104) 目標圖示。第一段高點距起終點直線約 105 px。回落時三信轉成斜列，最後前後追進 HUD | 【實測】轉向後加速；曲線上留下粉紅、青、白、金四角光點，末端稀疏、逐顆淡去 | 同上；[GPT · BxMailTrail.png](RoyalMatch檢測/run_gpt/shots/BxMailTrail.png) |
| +910～1,048 | HUD | 信件目標 | 兩個時點要分開寫：**信封蓋到目標圖示**在 6.50～6.52 s（+910～930 ms，飛行時長用這個）；**數字在信併入圖示、消失時才換**：6.552 s 45（+958）、6.569 s 44（+977）、6.640 s 43（+1,048），比蓋到圖示晚約 30～50 ms。原文「6.55／6.57／6.64 s」是換數時點，「+910～930 ms」是抵達時點，不是矛盾。每封壓過原圖與數字才消失，圖示中心泛白，邊緣繞一圈白金星向外消退，6.90 s 仍辨星環。HUD 框不動 | 【實測】— | 同上；[GPT · BxMailHud.png](RoyalMatch檢測/run_gpt/shots/BxMailHud.png)；[核對 · c5_mail_hud_sheet.png](RoyalMatch檢測/skill_draft/verify/c5_mail_hud_sheet.png) |
| 0～765 | 格子特效→HUD | 救王收集光束 | 0＝4.617 s。第一束從 (444,790) 起亮，+99 ms (400,728)、+217 ms (375,678)、+352 ms (332,590)、+499 ms (298,510)、+582 ms (281,467)，+650 ms 抵達進度條前緣，+686 ms 6→7；第二束 +18～32 ms 從 (502,790) 起亮，+765 ms 7→8，兩次換數相隔 79 ms | 【實測】大致斜線、中段稍偏左（偏差 10～15 px）；前中段快、近槽變慢 | 【實測】[GPT · NightmareTwoPlay.mp4](RoyalMatch檢測/run_gpt/videos/NightmareTwoPlay.mp4) 2.66～5.78s；[GPT · BxDreamFly.png](RoyalMatch檢測/run_gpt/shots/BxDreamFly.png)、[GPT · BxDreamFlyTrail.png](RoyalMatch檢測/run_gpt/shots/BxDreamFlyTrail.png) |
| 抵達後 50～400 | HUD | 光束星環 | 抵達後 50～150 ms 由約 30 px 亮斑展為直徑 50～65 px 星環，再 250～400 ms 散盡；金框、鑰匙、數字本身不脈衝。另一手五箱換數 3.016／3.134／3.232／3.367／3.399 s，間隔 118、98、135、32 ms；終點隨藍條前緣右移 | 【實測】— | 同上；[GPT · BxDreamHudHit.png](RoyalMatch檢測/run_gpt/shots/BxDreamHudHit.png)、[GPT · BxDreamChain.png](RoyalMatch檢測/run_gpt/shots/BxDreamChain.png) |
| 0～1,682 | 格子特效→HUD | 獎勵關整枚金幣 | 0＝3.60 s。+250 ms 金幣離格，底部幣先往下或斜外彈；+480 ms 成批轉側面；+730 ms 隊形由九欄向左上收攏；+970～1,250 ms 飛過窗景；+1,682 ms Reward 79。終點 (92,104) | 【實測】外圍先向外、再斜上收；同欄正下方有近直線案例 | 【實測】[GPT · BonusTntCoins.mp4](RoyalMatch檢測/run_gpt/videos/BonusTntCoins.mp4) 3.60～6.72s；[GPT · BxBonusCoinTrail.png](RoyalMatch檢測/run_gpt/shots/BxBonusCoinTrail.png) |
| 直線樣本 | 格子特效→HUD | 兩枚尾批金幣 | 第一枚 6.233 s y≈353、6.285 s 238、6.400 s 抵達；第二枚 6.350 s y≈347、6.400 s 242、6.550 s 抵達；在 y≈350 的通過時間相差約 117 ms，橫偏僅數 px。之後 79→80→85→86→87 | 【實測】— | 同上；[GPT · BxBonusStraight.png](RoyalMatch檢測/run_gpt/shots/BxBonusStraight.png) |
| 【建議】 | HUD | 有飛行物的目標 | 二段飛行：上拋 0.8～2.3 格、120～250 ms easeOutQuad，頂點可停 100～200 ms；轉向後 300～400 ms easeInQuad 收進目標；同批錯開 40～80 ms；抵達後 HUD 光環 50～150 ms 展開、250～400 ms 散去，數字不放大 | 【建議】 | 【建議】 |

**特效素材規格**　【實測】封蠟信由 10～16 px 小圖伸展成約 52～57 px 寬的正面信，白面黃邊紅蠟印，全程保持正面可讀。救王光束白芯前端約 14～20 px，含金緣的連續尾長約 100～145 px（約 6～9 個光頭寬），尾端散成粉白、金色點與四角星；飛行時未見自轉或兩倍尺寸變化。獎勵金幣圓面寬約 50 px，轉側時窄成金條，無白帶或長粒子尾，大量重疊時呈金色串珠。木箱、草地到頁首的路徑上找不到任何可追蹤的小圖或拖尾。  
**文字樣式**　【實測】頁首數字整組替換，無逐位翻牌；末項以綠勾接替，不顯示可持續閱讀的 0（郵件例）。  
**音效／震動**　【APK】目標達成 `GoalComplete`（Neon 查得）、`PlayCollectableFly`、`MailBoxCollectHelper`、`GetMailExitSfx`、`GetMailDestroySfx`、`BonusLevel`、`SetBonusCoinText`；逐件入帳的獨立音未辨出。  
**強度分級與降級**　原位扣數弱；飛行收集中。【建議】降級時保留飛行物但拿掉拖尾，抵達光環改成一次亮框。  
**讓位規則**　【實測】郵件額滿時：+250～350 ms 頁首收到首批、讀到剩 1；+635 ms 目標信封中心白閃；+851 ms 巨綠勾（約 135～145 px）蓋過大部分目標欄，+904 ms 縮到約半寬，+969 ms 約 20～25 px 回到數字原位。勾號出現後，後到的信仍可見。[GPT · BxMailQuotaHud.png](RoyalMatch檢測/run_gpt/shots/BxMailQuotaHud.png)  
**常見做壞的樣子**　【建議】① 同一款目標有時原位扣、有時飛到才扣，玩家會以為漏算。② 計數在飛行物還沒到時就跳完，飛行變成多餘。③ 多束同時抵達共用一個光環，看不出來了幾件。  
**參考**　【實測】[report.md 第二節](RoyalMatch檢測/run_gpt/report.md)「目標飛入救王進度」「獎勵關的金幣飛入 Reward」「郵筒吐信」。  
**可對照的既有卡**　A1 分層落子回饋鏈（飛分→計數）；完成勾可補 X6 目標槽重排；獎勵關可補 C2 整十關特殊關；救王光束可補 C7 支線插入關。

<a id="rm-fail"></a>

### RM8 低步數提醒與 Out of Moves → 續步面板

**觸發**　步數將盡；步數歸零且目標未達成。【實測】  
**倫理等級**　🟡 謹慎。續步面板以金幣購買步數，放棄後才看到失敗與扣命；活動期間會再插一張損失警告（見 RM14）。【實測】  
**分鏡時間軸**　第 10 關的兩支影片是同一局的兩段錄影，**L10OutOfMoves 的時間＝L10LowMoves − 2.128 s**（歸零、橫幅首格、面板首格三個對應點都差 2.128 s）。本卡一律用 L10LowMoves 的時間，必要時括號附 L10OutOfMoves（OOM）時間。橫幅以首見蓋到頁首的 9.609 s（OOM 7.481 s）為 0；續步面板以首見大框的 11.649 s（OOM 約 9.521 s）為 0；放棄以報價框開始位移的 1.22 s 為 0。[核對 · c3_L10LowMoves_sheet.png](RoyalMatch檢測/skill_draft/verify/c3_L10LowMoves_sheet.png)、[核對 · c3_L10OutOfMoves_sheet.png](RoyalMatch檢測/skill_draft/verify/c3_L10OutOfMoves_sheet.png)、[核對 · c3_oom_zero_banner.png](RoyalMatch檢測/skill_draft/verify/c3_oom_zero_banner.png)、[核對 · c3_low_zero.png](RoyalMatch檢測/skill_draft/verify/c3_low_zero.png)、[核對 · c3_oom_banner.png](RoyalMatch檢測/skill_draft/verify/c3_oom_banner.png)、[核對 · c3_low_banner.png](RoyalMatch檢測/skill_draft/verify/c3_low_banner.png)

| 時間 (ms) | 圖層 | 元素 | 動作 | 緩動 | 來源 |
|---|---|---|---|---|---|
| 靜格比較 | HUD | 國王肖像 | 剩 4 步：鬍鬚上翹、嘴角帶笑；剩 3 步：眉心抬起，嘴角與鬍鬚外側下垂，歸零後仍憂慮。步數字一直是米白字、深藍描邊、米黃底，無紅色常駐警示或閃紅 | 【實測】切換過程見下一列（Neon） | 【實測】[GPT · play10/0029.png](RoyalMatch檢測/run_gpt/shots/play10/0029.png)、[GPT · play10/0030.png](RoyalMatch檢測/run_gpt/shots/play10/0030.png)、[GPT · BxOutFailKing.png](RoyalMatch檢測/run_gpt/shots/BxOutFailKing.png) |
| 4→3 後約 150～230（Neon） | HUD | 國王 4→3 換表情（第 11 關） | 步數 4→3 發生在 1.524～1.560 s 之間。1.707 s 國王仍帶笑；1.723 s 嘴角轉平、頭略低；1.752 s 起眉心上抬、嘴角下垂，之後維持憂慮。**換表情比換數晚約 0.2 s，轉換本身約 50 ms**。步數字不放大、不震、不變色（Neon 影片索引寫「步數微震」，逐格看不到） | 【實測】轉換很快，沒有漸變 | 【實測】[Neon · L11_low_moves_4_to_3.mp4](RoyalMatch檢測/run_gemini/videos/L11_low_moves_4_to_3.mp4) 1.50～2.05s；[核對 · n5_king_4to3_coarse.png](RoyalMatch檢測/skill_draft/verify/n5_king_4to3_coarse.png)、[核對 · n5_king_4to3_fine.png](RoyalMatch檢測/skill_draft/verify/n5_king_4to3_fine.png) |
| 0～1,400 | HUD | 國王待機眨眼 | 0＝3.485 s。0～100 ms 上眼皮蓋到半瞇、頭與王冠向下；+199 ms 睜眼、視線轉左下；+1,200～1,299 ms 再半閉；+1,400 ms 睜開。與連鎖同時發生，無粒子 | 【實測】— | 【實測】[GPT · L01TNT.mp4](RoyalMatch檢測/run_gpt/videos/L01TNT.mp4) 2.985～5.185s；[GPT · BfxChainKing.png](RoyalMatch檢測/run_gpt/shots/BfxChainKing.png) |
| 0～384 | 橫幅 | Out of Moves! | 通欄藍牌自螢幕頂端落下：+17 ms 上緣 y≈62，+106 ms y≈376，+225 ms y≈564；往上回彈約 40 px，+384 ms y≈524。盤面不壓暗 | 【實測】中段最快，越過停位後回彈 | 【實測】[GPT · L10LowMoves.mp4](RoyalMatch檢測/run_gpt/videos/L10LowMoves.mp4) 9.54～11.53s；[GPT · BxOutFlag.png](RoyalMatch檢測/run_gpt/shots/BxOutFlag.png) |
| +1,620～1,859 | 橫幅 | 同上 | 約 +1,620 ms 再略抬起；+1,734 ms y≈702；+1,823 ms y≈1,048；+1,859 ms 離開畫面。字、藍牌、金邊固定尺寸，不旋轉不淡出 | 【實測】先稍往上，再往下加速 | 同上；[GPT · BxOutFlagExit.png](RoyalMatch檢測/run_gpt/shots/BxOutFlagExit.png) |
| 0～430 | 遮罩、彈窗 | Continue? 面板 | 整張從上方垂直落下：0 ms 左側上緣 y≈42，+48 ms y≈210，+129 ms y≈386（超過靜止位約 32 px），+331 ms 彈回 y≈348，+396 ms 停在約 y≈354。OOM 影片改量左側金邊（x 20～140）得到同樣的形狀：9.525 s 入場，+158 ms（9.683 s）過衝最低 y≈367，+265～355 ms（9.79～9.88 s）回升到 y≈327，約 +425 ms（9.95 s，即 L10LowMoves 約 12.05 s）停在 y≈337；兩組 y 值差約 17 px 是量的邊不同。棋盤與 HUD 一起壓暗；左上錢包 2,575 在面板入場 +230 ms（OOM 9.751 s）由左滑入 | 【實測】過衝後回升再小幅落定 | 【實測】[GPT · L10LowMoves.mp4](RoyalMatch檢測/run_gpt/videos/L10LowMoves.mp4) 11.649s 起；[GPT · L10OutOfMoves.mp4](RoyalMatch檢測/run_gpt/videos/L10OutOfMoves.mp4) 9.45～10.10s；[GPT · BxOfferEntrance.png](RoyalMatch檢測/run_gpt/shots/BxOfferEntrance.png)；[核對 · c3_oom_panel_ruler.png](RoyalMatch檢測/skill_draft/verify/c3_oom_panel_ruler.png)、[核對 · c3_oom_settle.png](RoyalMatch檢測/skill_draft/verify/c3_oom_settle.png) |
| 0～230 | 彈窗 | 放棄→失敗框 | 0～約 130 ms 報價框與按鈕一起下滑出畫；+130～160 ms 只剩壓暗棋盤；約 +230 ms 已見 Level Failed!（斷心、目標各疊紅叉、綠 Try Again）。兩張之間沒有再次詢問 | 【實測】向下加速滑走；失敗框首格已近完成尺寸，入場曲線看不出 | 【實測】[GPT · L10Decline.mp4](RoyalMatch檢測/run_gpt/videos/L10Decline.mp4)；[GPT · BxQuitFailed.png](RoyalMatch檢測/run_gpt/shots/BxQuitFailed.png) |
| 【建議】 | 橫幅、彈窗 | 用盡→報價 | 橫幅入場 220～260 ms easeOutBack（過衝 ≤ 0.7 格），停留 1,000～1,300 ms，退場 200～250 ms easeInQuad；面板在橫幅離開後 100～200 ms 內入場 | 【建議】 | 【建議】 |

**特效素材規格**　【實測】橫幅：深藍牌、金色上下邊、乳黃字，沿 x≈270 垂線移動，無光軌、散點或震屏。面板：藍底金邊、米色內卡、綠按鈕、+5 金邊小旗、右上紅叉，同步移動、保持原尺寸。失敗框：金邊藍面、斷裂紅心在標題左方，無煙火、散粒或震框。國王待機除了眨眼，Neon 另記有呼吸起伏與視線跟隨（[Neon · notes.md](RoyalMatch檢測/run_gemini/notes.md) 第 1 關「國王微表情」，未逐格量）。  
**文字樣式**　【實測】「Add 5 moves to keep playing!」，Play On 旁為金幣與 900；首次與第 29 關同價。Neon 第 11 關首次自然失敗也是 +5 步、900 幣，沒有看廣告續步的按鈕，面板出現時左上同步疊出錢包。[Neon · L11_out_of_moves.mp4](RoyalMatch檢測/run_gemini/videos/L11_out_of_moves.mp4) 約 1 s 起  
**音效／震動**　【APK】`LastMoveDuration`（僅搜尋線索）、`PlayKingIdleAnimation`、`kingIdleAnimations`、`OutOfMovesBanner`、`OutOfMovesEnter`、`OutOfMovesExit`、`OutOfMovesDialog`、`extraMovesPricePanel`、`FailDialogWhooshSfx`、`FailDialogHitSfx`。  
**強度分級與降級**　低步數弱（只用表情）；橫幅強；面板全螢幕。【建議】減少動態時橫幅改原地淡入淡出，停留時間不變。  
**讓位規則**　【實測】末步的消除與補落跑完才出橫幅：末步換位、步數歸零在 8.377～8.423 s（OOM 6.248～6.298 s）；末批補棋約 9.296 s 大致就位、約 9.38 s 全部停穩（OOM 7.168／約 7.25 s）；橫幅 9.609 s（OOM 7.481 s）進場，**相隔約 0.23～0.31 秒**；末批補棋到面板停穩（約 12.05 s，OOM 約 9.92～9.95 s）**約 2.7～2.8 秒**。原文「橫幅約 7.56 s、相隔 0.39 秒、2.81 秒」是取到較晚的一格，已依重量更正。橫幅進場短暫蓋過頁首，退場時蓋過工具欄；Moves 保持 0，目標顯示剩餘值。回城後頁首已是 4 命，3.383 s 可見 27:20 倒數。Neon 第 11 關在活動尚未開啟時按叉，直接換成 Level Failed!（碎紅心、目標紅叉、關前道具、Try Again），中間沒有損失警告，與 GPT 第 10 關相同。[Neon · L11_ego_giveup.mp4](RoyalMatch檢測/run_gemini/videos/L11_ego_giveup.mp4) 約 1 s 起  
**常見做壞的樣子**　【建議】① 末步連鎖還在跑就彈報價，玩家以為被打斷。② 低步數用整屏閃紅，壓過盤面資訊。③ 叉號一按就直接失敗，沒有交代失去什麼（Royal Match 在活動期才補這一步）。  
**參考**　【實測】[GPT · L10OutOfMoves.mp4](RoyalMatch檢測/run_gpt/videos/L10OutOfMoves.mp4)、[GPT · L10FailedHome.mp4](RoyalMatch檢測/run_gpt/videos/L10FailedHome.mp4)；report.md 第四、五節。  
**可對照的既有卡**　A5 角色微表情（國王表情代替數字警示）；B3 失敗頁與續命（橫幅→報價→失敗框時序）；B1 有限生命（回城扣命與倒數）。；Royal Match 機制卡 X9 跨關共享生命。

<a id="rm-win"></a>

### RM9 過關：勝利牌匾 → 剩步轉特殊塊 → 連爆飛幣 → Well Done!

**觸發**　最後一項目標打勾。整段依序為國王比讚、壓暗出牌匾、剩餘步數轉成盤上特殊塊、自動連爆並把金幣送進 Reward、最後是星星面板。【實測】  
**倫理等級**　🟢 一般。  
**分鏡時間軸**　第 5 關各段的 0 ms 寫在動作欄開頭；國王以第 1 關 22.366 s 為 0。

| 時間 (ms) | 圖層 | 元素 | 動作 | 緩動 | 來源 |
|---|---|---|---|---|---|
| 0～1,400 | HUD | 國王比讚 | 0～199 ms 兩手從胸前下方抬起、拇指豎起；199～1,000 ms 停在胸前、頭往上伸，王冠超出金框；約 1,098 ms 回落，1,400 ms 收回 | 【實測】看不出透明度或縮放倍率 | 【實測】[GPT · L01Finish.mp4](RoyalMatch檢測/run_gpt/videos/L01Finish.mp4) 22.165～23.766s；[GPT · fxKingWin.png](RoyalMatch檢測/run_gpt/shots/fxKingWin.png) |
| 0～784 | 遮罩、全螢幕慶祝 | 牌匾與字 | 0＝2.524 s。+0～134 ms 棋盤壓暗、中央小藍牌；+183～366 ms 牌匾由約 23 px 寬放大到約 365 px；+250～600 ms 金色 ROYAL 由左到右逐字長大；+551～784 ms 白色 MATCH! 放大再收回，峰值約為收妥時的 1.4～1.5 倍 | 【實測】看不出 | 【實測】[GPT · L05EndRun.mp4](RoyalMatch檢測/run_gpt/videos/L05EndRun.mp4) 2.52～5.64s；[GPT · rVictory.png](RoyalMatch檢測/run_gpt/shots/rVictory.png) |
| +817～3,118 | 全螢幕慶祝 | 布幔、號角、煙火 | +817～1,070 ms 兩幅藍布金邊旗從頂端依序展開；+1,070～1,420 ms 金號角從兩下角斜升；+1,670～2,620 ms 背後煙火分批炸開，單次最亮約 130～260 ms；+2,740～3,118 ms 牌字先鼓大再縮小，布幔與號角退出、棋盤復亮 | 【實測】看不出 | 同上；[GPT · rFlags.png](RoyalMatch檢測/run_gpt/shots/rFlags.png) |
| 0～3,132（Neon） | 遮罩、全螢幕慶祝 | 牌匾全段（第 1 關） | 0＝3.100 s 開始壓暗，距末箱打勾約 700 ms。0～197 ms HUD 以下壓暗到約 65～70%，HUD 本身不暗；+197～797 ms 藍盾徽 0.2→1.0 倍（約 150 ms），R-O-Y-A-L／MATCH! 逐字砸入，每字 1.0→1.12→1.0；+797～1,098 ms 四條布幔從 HUD 下緣 y≈185 垂到 y≈450（約 250 ms）；+999～1,198 ms 左右各兩支金號角 0.3→1.15→1.0 倍彈入並後仰吹奏，國王同時雙拳高舉大笑；+1,198～2,198 ms 四道細白煙火線從 y≈720 射到 y≈480 後綻成金、白、青放射光，每朵 600～800 ms；+2,682～3,132 ms 退場：盾徽消失，字標先放大到約 1.25 倍再約 150 ms 急縮到 0，布幔上捲、號角縮回、暗幕淡出，共約 450 ms。牌匾、布幔、號角都在 HUD 之下 | 【實測】看不出曲線 | 【實測】[Neon · L01_lightball_and_win.mp4](RoyalMatch檢測/run_gemini/videos/L01_lightball_and_win.mp4) 3.100～6.232s |
| 0～1,582 | 格子特效 | 剩步光線 | 0＝6.008 s，剩 23 步。+83～286 ms 首批白金光線從右上步數欄約 (450,100) 呈扇形射向棋格，如 (95,477)、(152,708)；+400～785 ms 多線重疊，落點先白閃再露火箭或 TNT；+884～1,582 ms 續發，約 +1,516 ms 步數 0 | 【實測】單支近直線、弧高小於一格；同時至少 4 條；精確速度看不出 | 【實測】[GPT · L05EndRun.mp4](RoyalMatch檢測/run_gpt/videos/L05EndRun.mp4) 5.99～8.20s；[GPT · rMoves.png](RoyalMatch檢測/run_gpt/shots/rMoves.png)、[GPT · rMovesTrail.png](RoyalMatch檢測/run_gpt/shots/rMovesTrail.png) |
| 同上 | HUD | 步數 | 白色整數 21→18→15→12→9→6→3→0（約每 220 ms 抽格少 3 步，平均約 70 ms／步） | 【實測】逐位翻頁看不出 | 同上；[GPT · rHUDcomplete.png](RoyalMatch檢測/run_gpt/shots/rHUDcomplete.png) |
| 0～2,117（Neon） | HUD、格子特效 | 剩步流星（第 1 關） | 6.149～6.300 s 左上 Target 先換成 Reward 10；0＝6.531 s，剩 13 步。每約 60 ms 從 Moves (450,110) 射出一道白流星（頭約 20 px，錐形彗尾 250～350 px），步數跟著每發扣 1；單道飛程 600～670 ms、直線；+600～1,500 ms 依序命中，白金圓閃（約 1.5 格）後換成火箭或 TNT，0.85→1.15→1.0 倍；+1,500～1,800 ms 停約 300 ms 展示滿盤特殊塊；+2,117 ms 起連爆。流星畫在 HUD 邊框之上 | 【實測】近直線、近等速 | 【實測】[Neon · L01_lightball_and_win.mp4](RoyalMatch檢測/run_gemini/videos/L01_lightball_and_win.mp4) 6.149～8.648s |
| 0～2,499 | 格子特效→HUD | 連爆金幣 | 0＝8.992 s。+0～398 ms 右上爆心、火箭掃線，幣在爆點附近以多個高度出現；+532～982 ms 多波轉向左上；+1,100～2,500 ms 新幣仍在飛。朝 (約 92,106) 匯集，單格可見十餘枚 | 【實測】弧高、速度曲線、發射間隔看不出 | 【實測】[GPT · L05EndRun.mp4](RoyalMatch檢測/run_gpt/videos/L05EndRun.mp4) 8.99～11.71s；[GPT · rBoardCoinTrail.png](RoyalMatch檢測/run_gpt/shots/rBoardCoinTrail.png) |
| 同上 | HUD | Reward | 爆前 10；9.725 s 15、9.940 s 24、10.627 s 40、11.491 s 72，整數直接置換；接觸時 HUD 金幣閃金白、冒短命星點 | 【實測】— | 同上 |
| 計數方式（Neon） | HUD | Reward（第 1 關） | **每枚幣抵達 +1**：9.697 s 10、9.731 s 11，之後隨幣連跳，約 10.70 s 到 45（約 1 秒跳 35）；停約 0.8 s，第二波 11.498 s 46、11.598 s 47、約 11.8 s 48、11.914 s 50；之後殘留光球補爆到 55。第二波以 100 ms 取樣，相鄰格只差 1。GPT 看到的「15→24→40」是取樣間隔內已跳了多枚，兩者一致。幣飛程 350～450 ms、同批錯開 40～60 ms、飛行中翻轉並微縮到約 0.85 倍；前導幣後方拖著白亮尾（Neon 原文約 300 px），這點和 RM7 獎勵關的整枚金幣（無白帶）不同；圖示每次命中脈衝約 1.25 倍、約 120 ms（Neon 原文，未另量） | 【實測】數字連續跳、不翻牌 | 【實測】[Neon · L01_lightball_and_win.mp4](RoyalMatch檢測/run_gemini/videos/L01_lightball_and_win.mp4) 8.648～11.914s；[核對 · n9_neon_reward_digits.png](RoyalMatch檢測/skill_draft/verify/n9_neon_reward_digits.png)、[核對 · n9_neon_reward_count.png](RoyalMatch檢測/skill_draft/verify/n9_neon_reward_count.png)、[核對 · n11_neon_win_coin_tail.png](RoyalMatch檢測/skill_draft/verify/n11_neon_win_coin_tail.png) |
| 0～570 | 全螢幕慶祝 | Well Done! 金星 | 0＝12.824 s。+0～171 ms 近景巨星旋轉、快速縮入紅墊上方；+268 ms 星最小且發光；+383～484 ms 回彈定型，約 170→200 px，白星芒成圈；+268～570 ms 標題逐段出現；亮核最強約 100～200 ms | 【實測】縮小→回彈 | 【實測】[GPT · L05EndRun.mp4](RoyalMatch檢測/run_gpt/videos/L05EndRun.mp4) 12.71～13.40s；[GPT · rPanel.png](RoyalMatch檢測/run_gpt/shots/rPanel.png) |
| 0～697（Neon） | 遮罩、全螢幕慶祝 | Well Done! 金星（第 1 關） | 0＝16.667 s 面板與約 70% 暗幕同格出現。巨星約 3.0 倍、右傾約 25°，0～214 ms 依 3.0→2.4→1.8→1.3→0.7 倍砸向紅枕並逐步回正；+214 ms 命中，紅枕下陷約 10 px，背後爆約 200 px 暖白光暈；+214～398 ms 星與紅枕一起回彈 0.7→0.95→1.12→1.0，周圍 15～20 顆白、金、淡藍星芒；+214～697 ms Well Done! 由左到右逐字跳出（每字 1.25→1.0）。巨星最初會蓋住 Continue 鈕 | 【實測】加速砸落→壓扁→回彈 | 【實測】[Neon · L01_lightball_and_win.mp4](RoyalMatch檢測/run_gemini/videos/L01_lightball_and_win.mp4) 16.583～17.364s |
| 【建議】 | 全螢幕慶祝 | 整段 | 牌匾段控制在 3.2 s 內並可點擊略過；換步光線每 60～80 ms 發一支，步數在發射當下扣；Reward 只在幣抵達時加 | 【建議】 | 【建議】 |

**特效素材規格**　【實測】煙火為細直線上升，抵達後換成金、橙、紫、紅細棒放射，單束十餘至數十條。剩步光線白芯、金黃暈、橙色細點，落點白圓光蓋住原棋再露特殊塊。金幣在盤面與爆光之前，轉側時成窄金條。巨星為多面立體金星，墊面有橙黃亮點，兩側流蘇輕擺。  
**文字樣式**　【實測】ROYAL 金字、MATCH! 白字，兩排；Level 5 為固定文字。  
**音效／震動**　【APK】`TriggerKingWinSfx`、`KingWinAnimation`、`PlayWinStingerSound`、`PlayCoinAppearSound`、`coinHitSound`、`coinCounterSoundKey`；Neon 另查得 `FireworkShoot`、`KingClap`、`RemainingMoveThrow1`、`RemainingItemLand1`、`CoinRemainingMovesCollect`、`WellDoneStarHit`，震盤 `ShakeBoardForBonus`。對時未證實。  
**強度分級與降級**　全螢幕。【實測】第 4 關底部顯示 Tap to Skip。[GPT · L04EndRun.mp4](RoyalMatch檢測/run_gpt/videos/L04EndRun.mp4) 3.01s。Neon 對照：**第 1 關沒有 Tap to Skip**，不略過時從達標到可按 Continue 約 15.0 s（[Neon · L01_lightball_and_win.mp4](RoyalMatch檢測/run_gemini/videos/L01_lightball_and_win.mp4) 2.4～17.4s）；**第 2 關起**在號角出現時於 (270,1020) 約 600 ms 淡入 Tap to Skip 並微微呼吸閃爍；在剩步途中點一下就直接跳到 Well Done!，達標到可按 Continue 縮成約 6.0 s，金幣照額結算（+61）（[Neon · L02_win_skip_test.mp4](RoyalMatch檢測/run_gemini/videos/L02_win_skip_test.mp4) 約 1～7 s）。  
**讓位規則**　【實測】第 30 關剩 1 步時，牌匾整段頁首仍是 1 步；9.56 s 左欄切成 Reward 10，9.84 s 剩步才換成 0，隨後光彈射往盤格。[GPT · L30FinalMoves.mp4](RoyalMatch檢測/run_gpt/videos/L30FinalMoves.mp4) 6.65～10.05s。獎勵關步數已 0 時，仍先引爆底排殘留 TNT，飛幣到 239 才進星面板（12.08 s 為 0，+2,180 ms 已見星與 Continue）。[GPT · L20BonusEnd.mp4](RoyalMatch檢測/run_gpt/videos/L20BonusEnd.mp4) 11.35～14.26s  
**常見做壞的樣子**　【建議】① 剩步直接換成金幣數字，玩家看不到「結餘」怎麼來。② 牌匾不能略過，第 30 次過關仍要看完 3 秒。③ Reward 與錢包同時跳，玩家分不清是本關所得還是總額。  
**參考**　【實測】[report.md 第三節](RoyalMatch檢測/run_gpt/report.md)：第 5 關末步 0.81 s → 星星面板 12.82 s → 首頁 17.84 s。  
**略過的狀態機【建議】**　Royal Match 第 2 關起在牌匾或剩步途中點一下，會直接跳到 Well Done!、金幣照樣全額（Neon 第 2 關 +61）【實測】。移植時把三段（牌匾、剩步射出、連爆收幣）的略過都導向同一個結果：立刻停止演出、把剩步與殘留特殊塊依公式一次結算寫入 Reward、直接顯示結算頁；這一下觸控要被吃掉，Continue 出現後鎖 250 ms 才可按，避免連點誤觸。結算數字一律在演出開始前就算好，演出只負責播放，不在動畫回呼裡加錢。
**可對照的既有卡**　F5 彈窗佇列與過關演出順序；A3 區塊完成慶祝（全盤版）；A5 角色微表情（國王比讚）。；Royal Match 機制卡 X7 剩步轉特效收幣。

<a id="rm-home"></a>

### RM10 回首頁：飛星、飛幣與數字遞增

**觸發**　Well Done! 按 Continue，經配方載入頁回到首頁。星先入右上星槽，金幣再分批入左上錢包。【實測】  
**倫理等級**　🟢 一般。  
**分鏡時間軸**　導覽列以花園首見的 3.050 s 為 0；飛星以大金星首格 3.766 s 為 0；飛幣以 +57 可辨的 4.368 s 為 0。

| 時間 (ms) | 圖層 | 元素 | 動作 | 緩動 | 來源 |
|---|---|---|---|---|---|
| 0～634 | HUD | 配方頁、導覽列 | 0～101 ms 配方、藍底與 Loading 原地交叉淡出；+383 ms 底部按鈕自底邊進場（y 1190），3.501 s 958、3.551 s 924（最高，越過停位約 40 px），3.684 s 964；+634 ms 回到停位 | 【實測】起步快、近頂點減速，回落約 130 ms | 【實測】[GPT · L01Home.mp4](RoyalMatch檢測/run_gpt/videos/L01Home.mp4) 2.716～3.750s；[GPT · uiHomeSlide.png](RoyalMatch檢測/run_gpt/shots/uiHomeSlide.png) |
| 0～602 | 全螢幕慶祝 | 大金星 | +0～300 ms 星在 (270,810) 附近前景彈出，約 108 px 寬發光放大到約 130 px；+300～602 ms 微向左下沉。地面金暈約大星 1.5 倍寬 | 【實測】先沉再起 | 【實測】[GPT · L01Home.mp4](RoyalMatch檢測/run_gpt/videos/L01Home.mp4) 3.62～5.10s；[GPT · rHomeStar.png](RoyalMatch檢測/run_gpt/shots/rHomeStar.png) |
| +602～1,336 | 全螢幕慶祝→HUD | 大金星 | +602～1,000 ms 突然向右上拉升、縮小；4.634 s 約 (435,540)、4.716 s 約 (415,240)；接近右側時向左微收，飛到 (392,66)。從起拉（約 4.50 s）到碰到星欄（4.77～4.80 s）**純飛行約 0.27～0.30 s**；4.801 s 星數變 1，頁首白閃；+1,336 ms 仍有淡金餘點。路徑向右外鼓再收向星欄，尾帶偏青白 | 【實測】後段急加速 | 同上；[GPT · rHomeStarTrail.png](RoyalMatch檢測/run_gpt/shots/rHomeStarTrail.png)、[GPT · rStarHUD.png](RoyalMatch檢測/run_gpt/shots/rStarHUD.png)；[核對 · n8_gpt_home_star.png](RoyalMatch檢測/skill_draft/verify/n8_gpt_home_star.png) |
| 0～1,369（Neon） | 全螢幕慶祝→HUD | 大金星（第 1 關） | 0＝3.598 s 在 (270,760) 冒出。0～83 ms 0.1→1.3 倍，約 160 ms 回 1.0；+169～485 ms 停約 350 ms 炫耀，背後約 160 px 金光暈、灑出 20～25 顆金白星塵；+634 ms 縮到約 0.9 倍並向左下壓（起飛前的預備動作）；約 4.35 s 起拉、4.60 s 碰到星欄，純飛行約 0.25～0.32 s，途中 1.1→0.55 倍、順切線微傾；4.617 s 星數 0→1；星欄脈衝約 1.3 倍、約 250 ms，爆出約 180 px 的青白放射光絲；尾帶約 400 ms 淡散。Neon 原文寫飛程 320 ms、弧偏約 190 px，飛程與抽格相符，弧偏未另量 | 【實測】先停、預備下壓、再急加速 | 【實測】[Neon · L01_to_home.mp4](RoyalMatch檢測/run_gemini/videos/L01_to_home.mp4) 3.598～5.035s；[核對 · n8_neon_home_star.png](RoyalMatch檢測/skill_draft/verify/n8_neon_home_star.png) |
| 0～1,250 | 全螢幕慶祝 | 金幣與 +57 | +0～752 ms 數枚金幣在 +57 周圍分散浮出、微上下浮動；+752～1,250 ms 第一批往左上 | 【實測】— | 【實測】[GPT · L01Home.mp4](RoyalMatch檢測/run_gpt/videos/L01Home.mp4) 4.36～6.94s；[GPT · rHomeCoin.png](RoyalMatch檢測/run_gpt/shots/rHomeCoin.png) |
| +1,284～2,485 | HUD | 錢包 | +1,284～2,200 ms 多批接連擊中金幣欄，6.568 s 已是 2,057；+2,485 ms 殘光大半退去。約十批、單格至少 4 枚，從 y 約 620 到 HUD 前導幣約 0.3 秒；每次命中錢包泛白黃、冒小白星，各批約 65～110 ms | 【實測】上方路線近同一條向左微彎的斜線，匯到 (約 130,66) | 同上；[GPT · rHomeCoinTrail.png](RoyalMatch檢測/run_gpt/shots/rHomeCoinTrail.png)、[GPT · rHomeHUD.png](RoyalMatch檢測/run_gpt/shots/rHomeHUD.png) |
| 數字 | HUD | 錢包遞增 | 第 1 關 2,000→2,005→2,010→2,015→2,020…→2,057；第 5 關 2,220→2,227→2,234…2,283→2,292，21.259 s 到最終值。多數增量為 5 與 7，尾段補足餘額 | 【實測】整數直接換，無逐位捲動 | 同上；[GPT · L05EndRun.mp4](RoyalMatch檢測/run_gpt/videos/L05EndRun.mp4) 20.35～21.54s |
| 0～2,164（Neon） | 全螢幕慶祝→HUD | 金幣與 +55（第 1 關） | 0＝4.318 s（飛星起拉的同時）在 (270,760) 彈出 10～12 枚幣與金色 +55，0→1.15→1.0；+316～717 ms 停約 400 ms；+800 ms 起 +55 上浮淡出，幣每枚錯開 80～100 ms 飛向 (130,62)，單枚 380～420 ms，路徑向左外凸 35～45 px，翻轉並縮到約 0.85 倍；+1,136～2,164 ms 錢包 2,000→2,055，每次 +5～6、約 1,030 ms 跑完；每次命中錢包脈衝約 1.25 倍、約 90 px 白金放射光。**首頁飛幣沒有拖尾**，和局內剩步飛幣的白亮尾不同 | 【實測】先慢後快 | 【實測】[Neon · L01_to_home.mp4](RoyalMatch檢測/run_gemini/videos/L01_to_home.mp4) 4.318～6.482s |
| 【建議】 | HUD | 入帳 | 每批 1～4 枚幣、批間 70～110 ms；總額除以 8～12 批取整當級距，最後一批補餘數；抵達時錢包放大不超過 1.08 倍 | 【建議】 | 【建議】 |

**特效素材規格**　【實測】立體金星有尖角旋轉，下方留黃白小點串，最長可跨過半螢幕，後段降亮變稀；抵達後白色圓暈與約十餘閃點向外擴，約 280 ms 退回金色。金幣約 50 px，正面王冠、沿豎軸翻轉、有右下灰影，飛抵時仍近圖示大小。  
**文字樣式**　【實測】地面 +57 為金額字，位於幣群上方。  
**音效／震動**　【APK】`PlayCoinAppearSound`、`coinHitSound`、`coinCounterSoundKey`、`GetLoadingTipForLevel`；Neon 另查得星入帳 `StarCollect`，播放時點未確認。  
**強度分級與降級**　中。【建議】降級時星與幣各只飛一個代表件，數字一次跳到終值。  
**讓位規則**　【實測】星的上行與幣的起始短暫重疊。第 1 關 6.115 s 任務導引暗幕已罩住首頁時飛幣仍在入帳：暗幕出現後，最後幾批飛幣與錢包一起被壓暗（畫在暗幕之下），但照常飛完，錢包在暗幕下繼續跳到終值（GPT 6.55 s 為 2,057；Neon 6.40 s 為 2,055）。Neon 原文寫「飛幣畫在黑幕之上、不受壓暗」，抽格不成立；GPT 的「暗幕蓋過後幾批」正確（RM11、RM14 接續）。[核對 · n8_gpt_home_dim.png](RoyalMatch檢測/skill_draft/verify/n8_gpt_home_dim.png)、[核對 · n8_neon_home_dim.png](RoyalMatch檢測/skill_draft/verify/n8_neon_home_dim.png)。夢魘報酬只發幣不發星，+101 以 +10 一級入帳；第二次夢魘 +50 以 5 一級分十批。[GPT · NightmareReward.mp4](RoyalMatch檢測/run_gpt/videos/NightmareReward.mp4)、[GPT · NightmareTwoReward.mp4](RoyalMatch檢測/run_gpt/videos/NightmareTwoReward.mp4) 3.20～7.60s  
**常見做壞的樣子**　【建議】① 一枚幣代表一元，57 枚飛到卡頓。② 星和幣飛向同一處。③ 下一張教學暗幕把入帳中的數字蓋掉，玩家沒看到結果。  
**參考**　【實測】[report.md 第三節](RoyalMatch檢測/run_gpt/report.md)。  
**可對照的既有卡**　A1 分層落子回饋鏈（局外版的飛行→計數）；F5 彈窗佇列（入帳與導引的先後）。；Royal Match 機制卡 X7 剩步轉特效收幣。

<a id="rm-decor"></a>

### RM11 花星裝修：星飛進任務鈕、建物分件出現

**觸發**　任務面板按 Do It（標價 1～3 星；本卡實錄的是 1～2 星）。星從右上星槽飛到該任務鈕，面板收起、HUD 讓出畫面，建物分件出現，最後一束光飛回區域按鈕。【實測】  
**倫理等級**　🟢 一般。  
**分鏡時間軸**　飛星以右上 1→0、飛星冒出的 1.168 s 為 0；城堡以地面首批土塵 3.301 s 為 0；完工光以塔樓亮點 6.418 s 為 0。

| 時間 (ms) | 圖層 | 元素 | 動作 | 緩動 | 來源 |
|---|---|---|---|---|---|
| 0～1,099 | 彈窗 | 任務飛星 | 0 ms 星數已扣；+0～149 ms 約 65 px 多面金星從星槽彈出放大；+200～499 ms 從 (392,66) 向左下甩過 Castle 標題到約 (266,330)；+499～699 ms 穿越進度條、轉向右下；+799 ms 擊中 (410,570) 按鈕；+899～1,003 ms 按鈕消失；+1,099 ms 面板收起。最大向左偏約 125～140 px，近按鈕縮到約 30 px | 【實測】前段擺開、後段墜向按鈕，無法擬合精確曲線 | 【實測】[GPT · BuildCastle.mp4](RoyalMatch檢測/run_gpt/videos/BuildCastle.mp4) 0.92～2.27s；[GPT · rTask.png](RoyalMatch檢測/run_gpt/shots/rTask.png)、[GPT · rTaskTrail.png](RoyalMatch檢測/run_gpt/shots/rTaskTrail.png) |
| 0～1,066 | 彈窗 | 兩顆任務星 | 0＝1.300 s。0～135 ms 讀數 2→1→0；兩星沿近似同一條左弧線，錯開約 0.15～0.25 秒；+599～848 ms 飛抵；+966 ms 按鈕縮到約半寬；+1,066 ms 只剩黃白閃點 | 【實測】— | 【實測】[GPT · AreaOneFlowers.mp4](RoyalMatch檢測/run_gpt/videos/AreaOneFlowers.mp4) 1.068～6.77s；[GPT · uiFlowersStars.png](RoyalMatch檢測/run_gpt/shots/uiFlowersStars.png) |
| 任務勾 | 彈窗 | 任務列 | 王座任務：0.997～1.117 s 綠鈕縮去，1.164 s 巨勾蓋過右半任務列，1.382 s 已縮小，1.45～1.72 s 閃白星 | 【實測】— | 【實測】[GPT · ThroneSeat.mp4](RoyalMatch檢測/run_gpt/videos/ThroneSeat.mp4)；[GPT · uiThroneTaskTick.png](RoyalMatch檢測/run_gpt/shots/uiThroneTaskTick.png) |
| 0～2,002 | 場景 | 城堡 | +0～201 ms 草坪揚灰、出牆基；+400 ms 正門與前牆完成；+601～799 ms 藍紫屋頂與外塔升起；+1,000～1,199 ms 後方主樓、高塔升起；+1,594～2,002 ms 旗幟展開、道路補上。以地面為共同底邊由下往上 | 【實測】垂直升起；無建材從 HUD 飛來 | 【實測】[GPT · BuildCastle.mp4](RoyalMatch檢測/run_gpt/videos/BuildCastle.mp4) 2.50～5.50s；[GPT · rBuild.png](RoyalMatch檢測/run_gpt/shots/rBuild.png) |
| 0～2,565 | 場景 | 壁爐 | 0＝3.152 s 牆根推出石板。+95 ms 兩根金框側柱；+171～274 ms 頂板放大往下就位；+534 ms 黑色爐口；+634～900 ms 蠟燭依次升起；+983～1,266 ms 兩隻紫瓶懸空、放大降到地面；+2,301～2,565 ms 爐火由小焰擴成一列 | 【實測】— | 【實測】[GPT · L23Decor.mp4](RoyalMatch檢測/run_gpt/videos/L23Decor.mp4)；[GPT · uiDiningFireplaceBuild.png](RoyalMatch檢測/run_gpt/shots/uiDiningFireplaceBuild.png) |
| 0～843 | 場景 | 王座 | 0＝3.007 s。0～142 ms 椅架從約 1/3 寬、略向左傾放大成完整金框紅椅，腳下仍懸空；+258～392 ms 落到紅毯平台；+392～593 ms 紅坐墊向上彈到椅背前；+660～843 ms 傾斜回落並擺正 | 【實測】坐墊二次回彈 | 【實測】[GPT · ThroneSeat.mp4](RoyalMatch檢測/run_gpt/videos/ThroneSeat.mp4) 0.947～6.82s；[GPT · uiThroneSeatFall.png](RoyalMatch檢測/run_gpt/shots/uiThroneSeatFall.png) |
| 0～1,348 | 場景→HUD | 完工光 | +0～300 ms 塔樓多處亮線往門前收束，底部按鈕自下方升回；+448～715 ms 金線約 (265,570)→(355,1030) 跨過草地，亮尾可超過 300 px；+766 ms Area 1 由 0/6 改 1/6、綠條開始填；+815～1,165 ms 亮點沿按鈕邊散；+1,348 ms 任務面板已開 | 【實測】匯合後近直線 | 【實測】[GPT · BuildCastle.mp4](RoyalMatch檢測/run_gpt/videos/BuildCastle.mp4) 5.82～7.92s；[GPT · rAreaTrail.png](RoyalMatch檢測/run_gpt/shots/rAreaTrail.png) |
| 0～6,582（Neon） | 彈窗、場景→HUD | 蓋城堡全段 | 0＝1.099 s 點 Do It。0～150 ms 教學箭頭消失、星數 1→0、脫出金星；+150～901 ms 星從 (395,62) 沿向左外彎的弧線飛到 Do It (410,540)，約 750 ms，0.9→1.35（弧頂）→0.75 倍，最大左偏約 135 px，帶約 180 px 金色星塵尾；+901～1,050 ms 按鈕縮到 0；+1,202～1,649 ms 面板與暗幕撤掉，上下 UI 約 300 ms 滑出畫面；+2,250～4,648 ms 空地冒淡金沙塵，建物分 3 段由地面升起（外牆塔樓約 600 ms→主堡高塔約 450 ms→旗幟由高到低插上、立面 6～8 顆白星約 750 ms），子件帶 0→1.05→1.0 彈性；+4,801～5,248 ms 建物背後升起數道白金光柱；+5,465～6,582 ms UI 滑回，光從大門 (270,460) 直線射到 Area 1 (360,1010)，約 330 ms、寬約 20 px 白芯金邊，按鈕亮金並脈衝約 1.12 倍，0/6→1/6 | 【實測】星 easeInOut 感；光束直線 | 【實測】[Neon · A01_task1_build_castle.mp4](RoyalMatch檢測/run_gemini/videos/A01_task1_build_castle.mp4) 1.099～7.681s（Neon 原文數字，鏡頭部分已核對，見讓位規則） |
| 0～1,449（Neon） | 彈窗 | 進度條與任務列 | 0＝7.915 s（面板在 7.760 s 重開後約 155 ms）。0～403 ms 綠條 0→1/6，減速停、無過衝；+166～250 ms「Build castle」右側約 2.2 倍綠勾砸入、約 84 ms 縮定；+315～482 ms 一道斜向白光掃過綠勾（約 170 ms）；+655～817 ms 舊列淡出並微沉縮小；+1,132～1,449 ms 下一列「Build the fountain」淡入並上浮就位（約 320 ms）。從點 Do It 到下一列就位約 8.5 s | 【實測】進度條 easeOut | 【實測】[Neon · A01_task1_build_castle.mp4](RoyalMatch檢測/run_gemini/videos/A01_task1_build_castle.mp4) 7.760～9.515s |
| 【建議】 | 場景 | 裝修物 | 每件分 3～4 個子件，間隔 100～250 ms；每件「放大 1.05～1.1 倍→落定」一次；最後的點亮（火、燈）延後 1 秒以上當收尾 | 【建議】 | 【建議】 |

**特效素材規格**　【實測】飛星沿弧留下稀疏金點串，長約數個星身，逐漸熄滅；命中時綠鈕亮白、十餘細小白金點。建物開工時十餘至數十個棕點混在塵雲中，先水平拉開、升約數十 px；完工後零星閃白。完工光白黃芯、金點外緣。  
**文字樣式**　無。【實測】施工畫面不顯示進度讀數。  
**音效／震動**　【APK】`PlayAreaTaskStarSound`、`PlayAreaTaskThrowSound`、`progressHitSound`、`progressScrollSound`；Neon 另查得 `AreaTaskStarThrow`、`ProgressBarFill`、`TaskCheck`。時點無法核聽。  
**強度分級與降級**　全螢幕（HUD 讓出）。【建議】降級時保留「扣星→建物出現→進度 +1」，子件改為兩段淡入。  
**讓位規則**　【實測】鏡頭：遠方海平線、城牆、前景步道都能當基準，抽格未見明顯運鏡或整屏震動；新房體置於舊城牆前。Neon 原文寫「施工時鏡頭拉近 3～5% 並微幅下移」；抽格比對 Neon 影片施工前後的海平線、山、城牆位置不變，**沒有拉近**。看起來像換構圖，是因為上下 UI 約 300 ms 滑出畫面，加上兩側新出現城堡護城河水環。兩代理對照後定案為「固定鏡頭」。[核對 · n4_neon_build_camera.png](RoyalMatch檢測/skill_draft/verify/n4_neon_build_camera.png)、[核對 · n4_neon_build_before_after.png](RoyalMatch檢測/skill_draft/verify/n4_neon_build_before_after.png)。地毯類以中央走道為軸朝玩家滾動，寬度增到最初約三倍（畫面投影）。飛星期間進度仍為 0/6，扣星在起飛當下。  
**常見做壞的樣子**　【建議】① 扣星和進度 +1 同時發生，看不到「花了什麼換了什麼」。② 整棟一次淡入，沒有分件。③ 裝修時 HUD 不讓位，蓋住新物件。  
**參考**　【實測】其他裝修（地毯、彩繪玻璃、紫幔、盔甲、狗床、掛畫、窗簾、鋼琴）見 fx_spec.md「鋪地毯與王座」「餐廳解鎖」等節；report.md 第三節壁爐。  
**可對照的既有卡**　X8 星星裝修與區域寶箱；完工光回區域鈕可補 A1 的「飛行→入帳」模式。

### RM12 區域完成：進度填滿、寶箱跳到前景、開箱與分路入帳

**觸發**　區域最後一項任務完成（城堡 6/6、王座廳 7/7）。【實測】  
**倫理等級**　🟢 一般。  
**分鏡時間軸**　進度以首次重見任務板的 7.932 s 為 0；開箱以箱體已壓低的 1.126 s 為 0；分路入帳以首頁恢復亮度的 1.23 s 為 0。

| 時間 (ms) | 圖層 | 元素 | 動作 | 緩動 | 來源 |
|---|---|---|---|---|---|
| 0～1,233 | 彈窗 | 進度條 | 0 ms Area Completed! 已顯示、條仍 5/6；+283 ms 比列高還大的綠勾；+385 ms 縮到穩定大小；+468～751 ms 勾上閃白星；+751 ms 綠條填到寶箱下方；+951 ms 6/6；+1,051 ms 任務列消失；+1,233 ms 面板撤掉、寶箱仍在原位 | 【實測】5/6→6/6 在綠條填滿後才換字 | 【實測】[GPT · AreaOneFlowers.mp4](RoyalMatch檢測/run_gpt/videos/AreaOneFlowers.mp4) 7.55～11.72s；[GPT · uiFlowersFinish.png](RoyalMatch檢測/run_gpt/shots/uiFlowersFinish.png) |
| 寶箱跳躍 | 全螢幕慶祝 | 紫金寶箱 | 從約 (410,445) 向左上拋，弧頂約 (355,365)（高差約 80 px），再加速落到中央 (270,約640)：9.366 s 近弧頂、9.633 s 穿越畫心、9.732 s 抵達。箱寬約 120→200 px；落點略歪再左右擺正；10.35 s 見 Tap to Open，之後週期起伏 | 【實測】上拋後加速下落 | 同上；[GPT · uiChestPrompt.png](RoyalMatch檢測/run_gpt/shots/uiChestPrompt.png) |
| 0～600 | 全螢幕慶祝 | 開箱與五獎 | 0～51 ms 箱體先矮約兩成、再回彈偏斜；+117 ms 箱蓋後掀、箱口白金；+168 ms 皇家槌；+233 ms 火箭、TNT；+266 ms 光球；+333 ms 金幣；+550～600 ms 五項從 (270,610) 停到 (60,440)、(150,370)、(270,335)、(390,365)、(465,465) 的弧形 | 【實測】由中央向外向上噴出，近終點減速 | 【實測】[GPT · AreaOneChest.mp4](RoyalMatch檢測/run_gpt/videos/AreaOneChest.mp4) 0.977～2.894s；[GPT · uiAreaChestOpen.png](RoyalMatch檢測/run_gpt/shots/uiAreaChestOpen.png) |
| 幣額遞增 | 全螢幕慶祝 | 250 金幣字 | 1.743 s 30、1.843 s 93、2.042 s 171、2.325 s 239、2.409 s 248、2.525 s 250，約 0.8 秒內增幅逐漸變小；2.709～2.894 s 局部爆出白金星 | 【實測】前快後慢 | 同上；[GPT · uiAreaChestCoins.png](RoyalMatch檢測/run_gpt/shots/uiAreaChestCoins.png) |
| 0～2,400 | 全螢幕慶祝→HUD | 分路入帳 | +0～380 ms 四件道具在原位略抬，再沿四條斜向下路徑收向左下 Level 11；+780 ms 按鈕覆亮黃白光與大量小星，+1,180 ms 散去。幣獎變成 +250 與一組翻轉王冠幣，分批朝左上錢包；+1,580～2,400 ms 錢包泛白，2,630→2,880（每級 25） | 【實測】道具飛程後段位移較大 | 【實測】[GPT · AreaOneRewards.mp4](RoyalMatch檢測/run_gpt/videos/AreaOneRewards.mp4) 1.23～6.91s；[GPT · uiAreaRewardsTrail.png](RoyalMatch檢測/run_gpt/shots/uiAreaRewardsTrail.png) |
| +2,780～5,680 | 全螢幕慶祝 | 布卷、號角、國王 | （本列的 s 是片內秒數）+2,780 ms 城堡壓暗；+3,232 ms 藍布金軸從左進入，卷端右移、Area Completed! 由左到右揭露（4.828 s 整句可讀、5.128 s 展平）；5.212～5.428 s 四支金號角從布後斜伸；5.963 s 煙火；6.194 s 國王從左滑入，6.428 s 到中央，6.594～6.910 s 比讚 | 【實測】— | 同上；[GPT · uiAreaBanner.png](RoyalMatch檢測/run_gpt/shots/uiAreaBanner.png)、[GPT · uiAreaKing.png](RoyalMatch檢測/run_gpt/shots/uiAreaKing.png) |
| 0～1,091 | 場景 | 新區解鎖光圈 | 0＝室內首格 1.498 s。階梯上擴出水平橢圓光環；+50 ms 環向前擴大，數十枚白金四角星散到窗旁與地板；+184 ms 光環消散；+400～951 ms 粒子變小變暗；+1,091 ms 只剩空廳，Area 2 顯示 0/7 | 【實測】由房間中心向外擴 | 【實測】[GPT · ThroneRoom.mp4](RoyalMatch檢測/run_gpt/videos/ThroneRoom.mp4)；[GPT · uiAreaUnlockRoom.png](RoyalMatch檢測/run_gpt/shots/uiAreaUnlockRoom.png) |
| 【建議】 | 全螢幕慶祝 | 寶箱 | 開箱先壓扁 15～20% 再掀蓋；獎品 60～80 ms 錯開噴出，停成弧形等玩家點；幣額遞增 700～900 ms easeOutQuad | 【建議】 | 【建議】 |

**特效素材規格**　【實測】箱蓋鎖緊時保留紫框、黃蓋、側環；開箱白光只蓋過箱口與首批獎品，後退成箱內數點白光，城堡與 HUD 維持深暗。箱口與路徑間散布數十個金色四角亮點。王座廳寶箱多一件小丑帽，幣章 +484／568／667／852／1,050／1,134／1,233 ms 為 59／93／139／207／243／249／250，錢包按每級 25 約 0.9 秒結清。[GPT · ThroneChest.mp4](RoyalMatch檢測/run_gpt/videos/ThroneChest.mp4)  
**文字樣式**　【實測】Area Completed! 寫在藍布卷上，由左到右揭露；Tap to Open、Tap to Continue 置於箱下。  
**音效／震動**　【APK】`PlayChestAppearAnimation`、`PlayChestOpenAnimation`、`PlayChestOpenParticle`、`PlayChestOpenSfx`、`PlayChestOpenSound`、`PlayChestCollectParticle`、`TriggerKingWinSfx`。  
**強度分級與降級**　全螢幕。【建議】降級時保留「箱跳到前景→點開→獎品停成一排→分路飛走」，取消煙火與紙片。  
**讓位規則**　【實測】入帳順序：道具先飛下一關鈕，幣後飛錢包；錢包在飛幣還在圖示前翻轉時就能更新。慶祝布卷在入帳之後才進場。新區預告窗（New Area!、銀鎖、Unlock）與房間解鎖之間缺約 451 ms 錄影。Neon 第一區寶箱同樣是槌、火箭、TNT、光球各 1 加 250 幣（錢包 2,635→2,885），沒有無限命；領完後先進入沒有 UI 的城堡全景，只在底部放一顆 Continue；回首頁後右下按鈕變成發光的 New Area (!)，要玩家自己點才進入第二區（Throne Room 0/7），系統不自動跳轉。[Neon · A01_chest_open.mp4](RoyalMatch檢測/run_gemini/videos/A01_chest_open.mp4)、[Neon · A01_chest_claim_and_area2.mp4](RoyalMatch檢測/run_gemini/videos/A01_chest_claim_and_area2.mp4)、[Neon · A02_enter_throne_room.mp4](RoyalMatch檢測/run_gemini/videos/A02_enter_throne_room.mp4)、[Neon · A02_new_area_unlock.mp4](RoyalMatch檢測/run_gemini/videos/A02_new_area_unlock.mp4)，各約 1 s 起  
**常見做壞的樣子**　【建議】① 開箱後直接把獎品加進背包，沒有停留讓玩家點數。② 道具與金幣飛向同一處。③ 慶祝布卷搶在入帳前，數字變化被遮住。  
**參考**　【實測】[report.md 第三節](RoyalMatch檢測/run_gpt/report.md) 第一區寶箱時序。  
**可對照的既有卡**　A3 區塊完成慶祝（區域級）；F5 彈窗佇列與過關演出順序（入帳→布卷→新區預告）。；Royal Match 機制卡 X8 星星裝修與區域寶箱。

<a id="rm-tools"></a>

### RM13 道具解鎖、領取與使用

**觸發**　第 7、13、16、18 關後依序解鎖皇家槌、弓箭、大砲、小丑帽；領取時各給 3 件，下一關有一次指定目標的免費教學。【實測】  
**倫理等級**　🟢 一般。  
**分鏡時間軸**　領取以面板首度清空或首件出現為 0；教學與命中以遮罩撤掉為 0。

| 時間 (ms) | 圖層 | 元素 | 動作 | 緩動 | 來源 |
|---|---|---|---|---|---|
| 0～1,766 | 全螢幕慶祝→HUD | 三把皇家槌 | 0＝1.098 s 先留中央一槌；+169～418 ms 左右各展開約 65 px；約 +767 ms 開始離開，各自往左下 Level 8 約 (135,1020)，錯開約 0.15～0.20 秒；+1,050、+1,216、+1,399 ms 附近按鈕上白金粒子、最後一把抵達；+1,766 ms 閃點幾乎消退 | 【實測】各自偏斜不同，無法套單一弧高 | 【實測】[GPT · HammerClaim.mp4](RoyalMatch檢測/run_gpt/videos/HammerClaim.mp4) 0.65～2.86s；[GPT · ui_hammerFly.png](RoyalMatch檢測/run_gpt/shots/ui_hammerFly.png)、[GPT · ui_claimTrail.png](RoyalMatch檢測/run_gpt/shots/ui_claimTrail.png) |
| 0～1,399 | 全螢幕慶祝→HUD | 三把弓 | 0＝1.069 s 極小弓圖；+100 ms 第一把約 95 px；+204 ms 左下第二把；+401 ms 右下第三把，排成上 1 下 2；+700 ms 第一把先略抬高蓄勢；+1,399 ms 三把離場，往 Level 14 約 (130,1010) | 【實測】單把在最後約 100 ms 通過超過兩個身長 | 【實測】[GPT · ArrowClaim.mp4](RoyalMatch檢測/run_gpt/videos/ArrowClaim.mp4)；[GPT · uiArrowsFly.png](RoyalMatch檢測/run_gpt/shots/uiArrowsFly.png) |
| 0～298 | 遮罩 | 槌瞄準教學 | 0＝1.049 s 第一層說明與暗幕收起（前一層以黃箭頭指 Free 鈕）；+82 ms 第二張提示移到盤面上方、手指指中央木箱；+148～298 ms 其餘棋盤逐漸轉暗，平均 RGB 約 174→50（約減 71%） | 【實測】— | 【實測】[GPT · HammerSelect.mp4](RoyalMatch檢測/run_gpt/videos/HammerSelect.mp4) 0.85～1.83s；[GPT · ui_hammerSelect.png](RoyalMatch檢測/run_gpt/shots/ui_hammerSelect.png) |
| 0～1,050 | 格子特效 | 槌揮擊 | 0＝1.064 s。+50 ms 槌從盤底冒出；+100～301 ms 由 (240,815) 弧移到 (415,520) 一帶、放大並停頓；+403～450 ms 急速翻轉敲向 (270,540)；+502～650 ms 白金爆光放大到約 3 格、木箱裂開；+700～900 ms 槌頭往右上彈開；+903～1,050 ms 朝下退出。木箱 34→33，步數維持 27 | 【實測】蓄力停頓→急速下擊 | 【實測】[GPT · HammerHit.mp4](RoyalMatch檢測/run_gpt/videos/HammerHit.mp4) 1.01～2.76s；[GPT · ui_hitImpact.png](RoyalMatch檢測/run_gpt/shots/ui_hitImpact.png) |
| 0～1,755 | 格子特效 | 弓箭貫穿 | 0＝1.015 s。+251 ms 右盤框亮出直立靶，左邊見金色箭尖；+317～469 ms 箭頭由左到右掃過木箱，(0,515)→(520,515) 約 267 ms 跨 8 格；+518 ms 抵右緣、紅尾羽露在靶外；+1,255 ms 大量木屑下落；+1,755 ms 補棋。木箱 8→0，1.716 s 超大綠勾 | 【實測】未見彎曲或轉向 | 【實測】[GPT · ArrowStrike.mp4](RoyalMatch檢測/run_gpt/videos/ArrowStrike.mp4)；[GPT · uiArrowShot.png](RoyalMatch檢測/run_gpt/shots/uiArrowShot.png) |
| 0～1,183 | 格子特效 | 大砲直射 | 0＝1.366 s。0～352 ms 砲身由底緣彈向棋盤下方；+416～551 ms 下蹲變扁蓄力；+617～700 ms 管身拉長、砲彈離膛；+768～1,119 ms 垂直通過九箱；+1,183 ms 離開上方。箱數 63→62→58→54 | 【實測】蓄力壓扁→拉長發射 | 【實測】[GPT · CannonStrike.mp4](RoyalMatch檢測/run_gpt/videos/CannonStrike.mp4)；[GPT · uiCannonShot.png](RoyalMatch檢測/run_gpt/shots/uiCannonShot.png) |
| 庫存使用 | 遮罩、HUD | 扣庫存與判定 | 選工具時金色圓圈與細星點標出當前工具，其餘工具壓暗；點目標或確認 Shuffle! 後撤遮罩並先扣庫存（槌 5→4）。+749 ms 草地綠勾放大、+815 ms 縮小時，槌到 +935～1,034 ms 仍在退場 | 【實測】— | 【實測】[GPT · HammerStockUse.mp4](RoyalMatch檢測/run_gpt/videos/HammerStockUse.mp4)；[GPT · uiHammerStockGoal.png](RoyalMatch檢測/run_gpt/shots/uiHammerStockGoal.png) |
| 0～633（Neon） | 格子特效 | 關前火箭空投（第 7 關） | 棋盤 4.501～4.584 s 從右滑入停穩，約 185 ms 後 0＝4.769 s：巨型火箭從鏡頭前沿 Z 軸俯衝，2.8→2.2→1.2→0.85 倍（帶動態模糊），0～266 ms 砸到隨機一格普通棋上；+266～449 ms 著地壓扁到 0.85 倍再回彈 1.2→1.0，青白鋸齒環擴到約 1.8 格（約 105 px）；+449～633 ms 環與 4～6 顆金、紅、青白星淡出，原棋無痕換成火箭。不扣步，庫存在進關時扣 1。與 Well Done! 巨星是同一套「前景砸落」語法 | 【實測】加速砸入→壓扁→回彈 | 【實測】[Neon · L07_prelevel_rocket_use.mp4](RoyalMatch檢測/run_gemini/videos/L07_prelevel_rocket_use.mp4) 4.501～5.402s |
| 【建議】 | 全螢幕慶祝→HUD | 領取 | 三件先在中央排開 300～400 ms 讓玩家數，再以 150～200 ms 錯開飛向下一關按鈕；揮擊類道具「拉起 200 ms→停 50～100 ms→下擊 50 ms」 | 【建議】 | 【建議】 |

**特效素材規格**　【實測】展開時槌外散出金白小星，空中只有稀疏短亮點；抵達時按鈕文字前爆出大量金黃短星。弓箭為金箭頭、銀箭桿、大片紅尾羽，箭後多條細白金直光；大砲為橘紅長火柱接藍黑砲彈。關前勾選的光球進盤：0＝4.938 s，+69 ms 彩帶收窄，+149～216 ms 收成比一格小，+283～349 ms 彈大，+417 ms 外緣閃白，+498～565 ms 回到單格。[GPT · L07PreBoost.mp4](RoyalMatch檢測/run_gpt/videos/L07PreBoost.mp4) 4.52～5.51s  
**文字樣式**　【實測】解鎖面板寫 Unlocked!、道具名 ×3 與一句用途（如 Clears all the objects in a row!）；瞄準時頁首換成「Tap any object to clear its column!」等指示句。  
**音效／震動**　【APK】`PlayBoosterRevealSounds`、`PlayBoosterRevealSound`、`DecideSoundForPrelevelBooster`、`normalHammerHitClips`、`strongHammerHitClips`、`weakHammerHitClips`、`jester_use`、`jester_use_enter`、`jester_use_exit`；觸覺 `PlayBoosterLandHaptic`。  
**強度分級與降級**　領取全螢幕；使用時強。【建議】降級保留蓄力停頓（交代「要打哪裡」），拿掉碎屑數量。  
**讓位規則**　【實測】解鎖卡寫 ×3，飛行用三件物件表示，按鈕上沒有逐個 1→2→3。道具不扣步（槌、弓、砲、帽都維持步數）。第 23 關起已有庫存時，只出指示句與亮區，不再有固定格的教學手指。Neon 對照：第 7 關關前視窗一次解鎖火箭、TNT、光球三種關前道具，各送 3 個，氣泡可直接點掉、不強制勾選（[Neon · L07_prelevel_booster_select.mp4](RoyalMatch檢測/run_gemini/videos/L07_prelevel_booster_select.mp4) 約 0～1 s）；第 8 關槌教學壓暗約 70%，與 GPT 量的約減 71% 一致，免費教學不扣庫存（[Neon · L08_hammer_tutorial_enter.mp4](RoyalMatch檢測/run_gemini/videos/L08_hammer_tutorial_enter.mp4)）。  
**常見做壞的樣子**　【建議】① 免費教學後庫存直接變成 2，玩家以為被扣。② 道具命中後才扣庫存，取消瞄準時數字跳回。③ 揮擊沒有蓄力，看不出打的是哪一格。  
**參考**　【實測】[report.md 第三節](RoyalMatch檢測/run_gpt/report.md)；大砲、小丑帽領取見 [GPT · CannonClaim.mp4](RoyalMatch檢測/run_gpt/videos/CannonClaim.mp4)、[GPT · JesterClaim.mp4](RoyalMatch檢測/run_gpt/videos/JesterClaim.mp4)。  
**可對照的既有卡**　C6 逐關解鎖＋免費試用一次；B5 閒置提示的「教學式提示道具」段（瞄準遮罩）。

<a id="rm-ui"></a>

### RM14 彈窗與頁面轉場

**觸發**　點底部導覽、首頁入口、彈窗按鈕；系統評分表；失敗面板的叉號。【實測】  
**倫理等級**　🟢 一般；活動損失警告屬 🟡 謹慎（第二次按叉才真的失敗，資產名寫在氣泡裡）。  
**分鏡時間軸**　各列的 0 ms 寫在動作欄開頭。

| 時間 (ms) | 圖層 | 元素 | 動作 | 緩動 | 來源 |
|---|---|---|---|---|---|
| 0～318 | 頁面 | 排行榜（左→右） | 0＝1.099 s 榜右緣出現在畫面左側。整頁往右滑、覆過逐漸縮窄的首頁；+50 ms 已蓋大半，+116 ms 右緣近 x=420，+199 ms 剩約一成舊場景，+318 ms 接近完全覆蓋（RM19 另一支影片量到約 +555 ms 才完全停穩，差在尾段慢慢貼齊） | 【實測】開始較快、收尾減速；無旋轉或尾跡 | 【實測】[GPT · RankingsFirstVisit.mp4](RoyalMatch檢測/run_gpt/videos/RankingsFirstVisit.mp4)；[GPT · uiRankingsSwipe.png](RoyalMatch檢測/run_gpt/shots/uiRankingsSwipe.png) |
| 0～600 | 頁面 | 隊伍頁（右→左） | 0＝1.115 s 右側露出 Teams。暗幕與箭頭同時撤掉；+52 ms 約半屏，+168～217 ms 左緣只剩細條王座廳，約 +335 ms 剩約 20 px，約 +600 ms 完全停穩（主持人抽格核對，與 RM19 同一支影片） | 【實測】看不出 | 【實測】[GPT · TeamGuide.mp4](RoyalMatch檢測/run_gpt/videos/TeamGuide.mp4)；[GPT · uiTeamTab.png](RoyalMatch檢測/run_gpt/shots/uiTeamTab.png) |
| 0～487 | 彈窗 | 跨頁（Collection→Areas） | 0＝1.074 s。整組內容向右移，依序掠過 Teams、首頁、Leaderboard；+164 ms 首頁與排行並列，+215 ms Areas 從左緣進入，+348～383 ms 覆蓋其餘，+487 ms 到位；底部導覽列不動 | 【實測】看不出 | 【實測】[GPT · CollectionAreas.mp4](RoyalMatch檢測/run_gpt/videos/CollectionAreas.mp4)；[GPT · uiCollectionAreas.png](RoyalMatch檢測/run_gpt/shots/uiCollectionAreas.png) |
| 0～702 | 彈窗 | 活動榜列入場 | 0＝1.163 s 紅底標題與轉圈；+285 ms 轉圈消失；+321 ms 第一、二列從右滑入；+451 ms 六排；+501 ms 第七列與自己的綠列剛進；+702 ms 綠列靠左。每列整塊水平右→左 | 【實測】上方列先減速到位 | 【實測】[GPT · CupFirstLook.mp4](RoyalMatch檢測/run_gpt/videos/CupFirstLook.mp4)；[GPT · uiCupFirstLoad.png](RoyalMatch檢測/run_gpt/shots/uiCupFirstLoad.png) |
| 0～347 | 彈窗 | Continue? 原地換內容 | 0＝1.080 s。第一次按叉：框內加步旗消失，外框、暗幕、綠色 900 鈕不變；+50～103 ms 管家從框左下放大；+184 ms 右側冒小氣泡；+234 ms 氣泡近全寬；+267 ms 輕微過衝；+347 ms 收回。氣泡為紅書 116 與「You will lose your Books!」 | 【實測】氣泡有一次過衝 | 【實測】[GPT · L29EventDecline.mp4](RoyalMatch檢測/run_gpt/videos/L29EventDecline.mp4)；[GPT · uiBookLoseWarn.png](RoyalMatch檢測/run_gpt/shots/uiBookLoseWarn.png) |
| 第二次叉 | 彈窗 | 警告→失敗框 | 1.089 s 仍為警告；1.118 s 略往上提；1.250～1.318 s 整張加速往下退；1.355 s 只剩暗棋盤；1.435 s Level Failed! | 【實測】先上提再加速下退 | 【實測】[GPT · L29LoseBooks.mp4](RoyalMatch檢測/run_gpt/videos/L29LoseBooks.mp4)；[GPT · uiBookLoseFinal.png](RoyalMatch檢測/run_gpt/shots/uiBookLoseFinal.png) |
| 0～200 | 彈窗 | 按鈕按壓 | **定案：約 0.94 倍，壓到底後停約 33～50 ms 再回彈**。Play：穩定面 286×104 px，2.037～2.070 s 壓成 270×98（寬高同比約 0.94 倍），外緣凹槽可見；2.172 s 回 1 倍，之後轉頁。Continue：穩定面 287×104 px，15.641～15.674 s 壓成 270×98（約 0.94 倍），15.840 s 回原尺寸，之後換載入頁；原文「約 290→270 px、0.93 倍」是估寬誤差。Save：0～49 ms 約 230→216 px（0.94 倍）；+116 ms 編輯框退出。Neon 第 1 關 Level 2 鈕：1.000～1.033 s 由 209～211 px 壓成 196～197 px（約 0.93～0.94 倍；Neon 原文 0.92 偏小），放開後約 60 ms 內開出關前視窗 | 【實測】字與高光一起向中心縮，外槽不動；回彈起點因缺格看不出 | 【實測】[GPT · L07PreBoost.mp4](RoyalMatch檢測/run_gpt/videos/L07PreBoost.mp4) 1.97～2.22s；[GPT · L05EndRun.mp4](RoyalMatch檢測/run_gpt/videos/L05EndRun.mp4) 15.60～15.91s；[GPT · ProfileAvatarSave.mp4](RoyalMatch檢測/run_gpt/videos/ProfileAvatarSave.mp4) 0.858～1.444s；[Neon · L02_enter.mp4](RoyalMatch檢測/run_gemini/videos/L02_enter.mp4) 1.000～1.099s；[核對 · c4_play_ruler.png](RoyalMatch檢測/skill_draft/verify/c4_play_ruler.png)、[核對 · c4_continue_ruler.png](RoyalMatch檢測/skill_draft/verify/c4_continue_ruler.png)、[核對 · c4_continue_sheet.png](RoyalMatch檢測/skill_draft/verify/c4_continue_sheet.png)、[核對 · c4_neon_level_sheet.png](RoyalMatch檢測/skill_draft/verify/c4_neon_level_sheet.png) |
| 0～150（Neon） | 遮罩、彈窗 | 關前視窗 | 點 Level N 後 66 ms 內現身，0.92→1.04→1.0 倍，共約 150 ms，同時瞬間壓暗約 70% | 【實測】近原尺寸起步、小過衝 | 【實測】[Neon · L02_enter.mp4](RoyalMatch檢測/run_gemini/videos/L02_enter.mp4) 1.033s 起 |
| 載入→盤面（Neon） | 彈窗、盤面 | Loading 與棋盤進場 | 藍底規則卡停約 2.0 s → 165 ms 交叉淡出 → 上下 HUD 從頂、底緣滑入約 165 ms → 整個棋盤從右側（x＋540→0）滑入，帶小幅左過衝回彈，約 170 ms。過關回首頁也用同一張 2.0 s 規則卡 | 【實測】棋盤小過衝 | 【實測】[Neon · L02_play_load.mp4](RoyalMatch檢測/run_gemini/videos/L02_play_load.mp4) 全段 |
| 0～515（Neon） | 遮罩、彈窗 | 區域任務面板 | 主框瞬現並 1.03→1.0 倍下彈定位，約 130 ms，暗幕約 65%；+250 ms 起任務卡淡入並上移，約 165 ms；再 +100 ms 教學箭頭淡入，上下 ±15 px、週期約 750 ms。花星後，星擊中按鈕即撤除，不到 100 ms | 【實測】框與內容分兩拍 | 【實測】[Neon · A01_open_tasks.mp4](RoyalMatch檢測/run_gemini/videos/A01_open_tasks.mp4) 1.019s 起 |
| 0～150（Neon） | 遮罩、彈窗 | 首頁教學氣泡 | 約 150 ms 內壓暗到約 65%，只挖空目標鈕（Area 1）；藍邊米白氣泡 0.8→1.05→1.0 倍、約 150 ms；黃箭頭在按鈕上方上下 ±15 px、週期約 700 ms；點目標鈕即撤除並開任務面板 | 【實測】— | 【實測】[Neon · L01_to_home.mp4](RoyalMatch檢測/run_gemini/videos/L01_to_home.mp4) 6.001～6.722s |
| 0～187 | 系統視窗 | Google Play 評分表 | 進場 0＝4.865 s：表單已貼底邊（上緣 y=774、高約 426 px），+50～283 ms 才逐漸壓暗背景，(3,600) RGB (112,80,70)→(42,31,25)。退場 0＝1.000 s 點 Not now：+21 ms y=838、+34 ms 920、+66 ms 1038、+99 ms 1114、+140 ms 1158、+187 ms 退出 | 【實測】退場中後段位移逐格縮小 | 【實測】[GPT · L14HomeFlow.mp4](RoyalMatch檢測/run_gpt/videos/L14HomeFlow.mp4)；[GPT · ReviewDismiss.mp4](RoyalMatch檢測/run_gpt/videos/ReviewDismiss.mp4)；[GPT · uiReviewExit.png](RoyalMatch檢測/run_gpt/shots/uiReviewExit.png) |
| 【建議】 | 彈窗 | 頁面與按鈕 | 底欄頁籤依位置決定滑入方向；主位移 300～350 ms 內走完約 95%，再用約 250 ms 貼齊，總長 550～600 ms（easeOutQuart 一類的強減速）；按壓約 0.94 倍（0.93～0.95）、50 ms 內縮到底、壓住時停 30～50 ms，放開 100～120 ms 回 1 倍；同一張面板換內容時保留外框與主按鈕 | 【建議】 | 【建議】 |

**特效素材規格**　【實測】轉場頁與彈窗都沒有粒子、拖尾或震屏。More Lives! 點 Free lives 時整張新卡原位替換（1.049 s 仍原頁、1.151 s 已換），綠色 Join 取代兩個原按鈕，右上紅叉保留。[GPT · FreeLivesInfo.mp4](RoyalMatch檢測/run_gpt/videos/FreeLivesInfo.mp4)；夢魘邀請窗的左上獎牌 +48～213 ms 繞掛鉤微擺。[GPT · NightmareEntry.mp4](RoyalMatch檢測/run_gpt/videos/NightmareEntry.mp4) 1.03～1.85s  
**文字樣式**　【實測】面板標題金邊藍底；損失警告用小氣泡加資產圖示與數量。  
**音效／震動**　【APK】`UiSoundButton`、`soundButtonShort`、`soundButtonTall`、`ButtonClick`（Neon 查得）、`KingNightmarePlayDialog`；各按鈕實際用哪個看不出。  
**強度分級與降級**　頁面轉場中；彈窗全螢幕。【建議】減少動態時頁面改 120 ms 交叉淡化，按壓縮放保留。  
**讓位規則**　【實測】評分表蓋在發獎中途：表上時飛星與 +58 停在地毯前，Not now 後飛星續往右上、金幣往左上（1.77 s 星 +1、3.52 s 錢包 2,993→3,051）。多張面板的進場因跳格看不出曲線：夢魘邀請 272 ms、More Lives 68 ms、新區預告 66 ms。  
**常見做壞的樣子**　【建議】① 所有頁面都從同一方向滑入，玩家失去「在第幾頁」的方位感。② 警告另開新窗疊在續步窗上，返回時迷路。③ 系統評分表蓋住入帳時沒有暫停入帳，玩家錯過數字。  
**參考**　【實測】[report.md 第三節](RoyalMatch檢測/run_gpt/report.md)「排行榜整頁由左向右」「入隊引導從右往左」。  
**可對照的既有卡**　F5 彈窗佇列與過關演出順序；F4 評分邀請（系統評分表插在發獎中途）；B3 失敗頁與續命（原地替換的損失警告）；B1 有限生命（More Lives 面板）。；Royal Match 機制卡 X9 跨關共享生命、X11 跨階結算與放棄提示。

<a id="rm-extra"></a>

### RM15 閒置提示

**觸發**　盤面落定後玩家沒有操作。【實測】  
**倫理等級**　🟢 一般。  
**分鏡時間軸**　補落於 1.834 s 大致就位，4.982 s 格縫首見亮點（約等 3.15 秒），以 4.982 s 為 0。Neon 影片盤面 2.016 s 停穩、4.866 s 起亮，約等 2.85～3.0 秒；兩代理合寫為**停手約 2.9～3.2 秒後出提示**。

| 時間 (ms) | 圖層 | 元素 | 動作 | 緩動 | 來源 |
|---|---|---|---|---|---|
| 0～601 | 格子特效 | 候選格外框 | 0～137 ms 稀疏小光點從格縫顯出、綠葉漸亮；+185～367 ms 亮點連成外框；+434～601 ms 黃白輪廓穩定，最亮約 1～3 px 寬；6.32 s 仍見 | 【實測】沿可走組合的外邊界逐漸起亮 | 【實測】[GPT · L01Boxes.mp4](RoyalMatch檢測/run_gpt/videos/L01Boxes.mp4) 1.83、4.75～6.32s；[GPT · BfxHint.png](RoyalMatch檢測/run_gpt/shots/BfxHint.png) |
| 脈衝週期（內層） | 盤面 | 候選綠葉亮度 | 固定追蹤 (70,598) 起 52×55 px 綠葉，綠通道平均約 192→219→206→219→192；首對峰值約 5.13、5.63 s（間隔約 500 ms），兩峰間不完全熄滅；接著約 250 ms 回到近正常，再起亮；下一對首峰約 6.38 s，兩對首峰相隔約 1.25 秒 | 【實測】雙峰 | 【實測】[GPT · BfxHintPulse.png](RoyalMatch檢測/run_gpt/shots/BfxHintPulse.png)、[GPT · BfxHintLong.png](RoyalMatch檢測/run_gpt/shots/BfxHintLong.png) |
| 開關週期（外層，Neon） | 格子特效、盤面 | 外框與關鍵棋 | **提示有兩層週期，兩代理各量到一層，可以並存**。外層：外框 4.95 s 亮、約 8.35～8.5 s 熄、11.40 s 再亮，亮約 3.4 s、暗約 2.9 s，起點到起點約 6.45 s；淡入約 350 ms、淡出約 500 ms。亮的期間內同樣是雙峰，6.30／6.80 s、7.50／8.00 s，峰距 500 ms、對距約 1.2 s，與 GPT 的 1.25 s 一致。另外待滑的關鍵棋約每 0.9 s 朝交換方向推 8～10 px 並放大約 1.08 倍再彈回（5.047／5.932／6.837／7.732 s）；外框上 3～5 顆白四角星沿邊游走 | 【實測】外層緩進緩出；內層雙峰 | 【實測】[Neon · L01_match_and_idle.mp4](RoyalMatch檢測/run_gemini/videos/L01_match_and_idle.mp4) 4.498～11.5s；[核對 · n3_neon_hint_coarse.png](RoyalMatch檢測/skill_draft/verify/n3_neon_hint_coarse.png)（另以區域亮度逐格量測） |
| 【建議】 | 格子特效 | 提示 | 停手約 3 秒出現；外框亮約 3 秒、暗約 3 秒循環；亮的期間每 1,200～1,300 ms 一對雙峰（兩次 250 ms 起亮），關鍵棋朝交換方向微推約 0.15 格；玩家一碰盤面立即熄滅 | 【建議】 | 【建議】 |

**特效素材規格**　【實測】黃色細實線夾白色閃點，沿候選區不規則外框；少量白色細光點沿格角、格邊閃，無重力。葉面由原綠提亮到鮮綠，外側棋盤不壓暗，箱子與 HUD 亮度不變；沒有手指飛往端點。  
**文字樣式**　無。  
**音效／震動**　【實測】看不出專屬提示音。【APK】`InitialHintDelay`、`MatchHintAnimation`（report.md 第四節）；Neon 另查得 `HintManager`、`HintParticlesLight`，沒有找到提示專屬的音效或觸覺識別字。  
**強度分級與降級**　弱。【建議】減少動態時改成常亮外框，不做脈衝。  
**讓位規則**　【實測】提示畫在棋子與格線前；步數與目標不變。無效交換期間提示框不熄（RM1）。玩家正常操作後的熄滅：GPT 未錄；Neon 原文寫「一動手提示即中斷消失」，未逐格量。Neon 另記提示會優先推薦能合成特殊塊的組合（4 消、2×2、T 形），或直接框住場上的特殊塊。  
**常見做壞的樣子**　【建議】① 提示一出就壓暗整盤，變成強制教學。② 只亮單顆棋，看不出要和誰換。  
**參考**　【實測】[report.md 第四節](RoyalMatch檢測/run_gpt/report.md)。  
**可對照的既有卡**　B5 閒置提示脈衝與教學式提示道具。

### RM16 國王夢魘救援插曲

**觸發**　主線過關後首頁入口換成 King's Nightmare（第 8、15、29 關後）。邀請卡可 Play 或 Skip；盤面目標是通水或限時破箱，上方舞台演國王受困。【實測】  
**倫理等級**　🟢 一般。【實測】龍吐火等壓力演出不連動扣分或扣命。  
**分鏡時間軸**　各列的 0 ms 寫在動作欄開頭。

| 時間 (ms) | 圖層 | 元素 | 動作 | 緩動 | 來源 |
|---|---|---|---|---|---|
| 0～682 | 盤面 | 水路逐格接通 | 0＝2.479 s 藍盾覆上土色碎片。+84 ms 三格露出乾的藍灰底；青藍水紋由右往左鋪，各格中央青色像素超過約一成的時間：右 2.796 s、中 2.945 s、左 3.161 s（相差約 149、216 ms） | 【實測】— | 【實測】[GPT · NightmareThreePlay.mp4](RoyalMatch檢測/run_gpt/videos/NightmareThreePlay.mp4)；[GPT · BxWaterFront.png](RoyalMatch檢測/run_gpt/shots/BxWaterFront.png) |
| 0～1,000 | 盤面、場景 | 換盤鏡頭 | 0＝23.11 s 底框離位。首盤底金線 y≈980 → 23.19 s 949、23.40 s 815、23.59 s 495、23.70 s 315；第二盤頂線 23.49 s 從 y≈1,077 入畫，23.79 s 562，24.11 s 311，停在 y≈289。整段約 1,090 px；Moves 24、叉、頁首不動；無淡黑 | 【實測】中段最快、前後慢 | 同上 21.71～24.19s；[GPT · BxPipeCamera.png](RoyalMatch檢測/run_gpt/shots/BxPipeCamera.png) |
| 0～400 | 場景 | 廚房灑水 | 0＝29.56 s 紅嘴左右首見薄青線。+30～60 ms 水線近水平張開再下彎；+100～150 ms 擴成兩大扇；+210～400 ms 中央與左右水束疊成青白半透明水幕，底端到畫面底部 | 【實測】左右幾乎同時、水流連續 | 【實測】[GPT · NightmareThreeKitchen.mp4](RoyalMatch檢測/run_gpt/videos/NightmareThreeKitchen.mp4) 28.81～29.98s；[GPT · BxKitchenSpray.png](RoyalMatch檢測/run_gpt/shots/BxKitchenSpray.png) |
| 0～1,765 | 場景 | 龍吐火 | 0＝21.602 s。+96～581 ms 火柱由左往右延伸，國王後傾、張手；+681 ms 火光到王冠；+782～1,364 ms 亮焰蓋住頭部，之後先在龍嘴端中斷；約 +1,765 ms 只剩煙。棋盤與進度條同時繼續運行 | 【實測】先細後寬 | 【實測】[GPT · NightmareTwoPlay.mp4](RoyalMatch檢測/run_gpt/videos/NightmareTwoPlay.mp4) 21.50～23.37s；[GPT · BxDreamFire.png](RoyalMatch檢測/run_gpt/shots/BxDreamFire.png) |
| 0～1,551 | 全螢幕慶祝 | 鑰匙飛向國王 | 0＝1.599 s。0～300 ms 由 (270,600) 貼近固定 x 向上跨過計時列；+301～701 ms 再升、變緩、明顯縮小；+701～1,218 ms 經彎頂約 (300,170) 向右到約 (405,200)，桿部由垂直轉水平；+1,384 ms 靠近國王臉左側；+1,551 ms 被人物遮住。約 140 px 縮到三十餘 px | 【實測】先快後緩 | 【實測】[GPT · NightmareTwoKey.mp4](RoyalMatch檢測/run_gpt/videos/NightmareTwoKey.mp4) 1.1～6.60s；[GPT · uiNightTwoKeyPath.png](RoyalMatch檢測/run_gpt/shots/uiNightTwoKeyPath.png) |
| 0～195 | 全螢幕慶祝 | Thank You! → 月夜轉場 | 0＝1.040 s。+145 ms 棋子區轉暗；+163 ms 月夜城堡與角色短暫交疊；+195 ms 已換成整頁夢魘圖；約 +3,905 ms 噴泉前 +101 | 【實測】約 50 ms 內疊化 | 【實測】[GPT · NightmareReward.mp4](RoyalMatch檢測/run_gpt/videos/NightmareReward.mp4) 0～6.76s；[GPT · ui_nightThx.png](RoyalMatch檢測/run_gpt/shots/ui_nightThx.png) |
| 【建議】 | 場景 | 插曲 | 舞台與棋盤分區，壓力動畫每 8～12 秒一次、單次 ≤ 2 秒；勝利後用一個物件（鑰匙、水）把盤面結果送進舞台 | 【建議】 | 【建議】 |

**特效素材規格**　【實測】砂屑為大小相間的棕、米色片，可落到盤框與廚房場景之前；水面在棋子之下，白線在高飽和青藍底上流動。噴水幕可見幾十條縱向水絲，火焰先透過水幕可見。限時夢魘入場時中央新增 01:00 與 0/65 的 HUD，分隔舞台與棋盤；頁首出現「Help me!」「Hurry up!」催促。  
**文字樣式**　【實測】Thank You! 藍緞帶；邀請卡吊牌 +50 幣，第三次另標 Rewards ×2。  
**音效／震動**　【APK】`WaterSoilItemExplodeParticles`、`WaterItemSpreadParticles`、`WaterFlowShortSfx`、`WaterFlowLongSfx`、`PlayDragonFireSfx`、`NightmareWinCoinCollectAmount`、`KingNightmarePlayDialog`。  
**強度分級與降級**　盤面中；舞台演出強。【建議】降級時保留水路連通與鑰匙飛行，龍與火改靜態圖。  
**讓位規則**　【實測】夢魘只發幣、不發主線星：+101 以 +10 一級、第二次 +50 以 5 一級入帳；水到出口就轉成功暗幕，盤上剩餘木箱不必清完（剩 8 步固定）。Neon 第一場夢魘（第 8 關後）同樣是沙地導水滅火、20 步、右上紅 X 可略過（【APK】`SkipStoryLevel`）、沒有道具列；進關先壓暗聚光並由國王手指教滑動；水接通後**剩餘步數不轉特殊塊**（剩 15 步照留），直接出 Thank You! 藍金橫幅、4 支金號角、藍黃彩紙、前景國王雙讚與 Tap to Continue；回首頁只入帳金幣（2,426→2,527，同為 +101）、不發星；下方廚房火勢隨步數推進變大、國王動作更急。[Neon · KN01_sand_tutorial.mp4](RoyalMatch檢測/run_gemini/videos/KN01_sand_tutorial.mp4)、[Neon · KN01_win.mp4](RoyalMatch檢測/run_gemini/videos/KN01_win.mp4)、[Neon · KN01_to_home.mp4](RoyalMatch檢測/run_gemini/videos/KN01_to_home.mp4)，各約 1 s 起  
**常見做壞的樣子**　【建議】① 壓力動畫遮住棋盤或打斷輸入。② 成功後直接跳獎勵，盤面結果和舞台劇情沒有連起來。  
**參考**　【實測】[report.md 第二節](RoyalMatch檢測/run_gpt/report.md)「目標飛入救王進度」；邀請 [GPT · NightmareTwoEntry.mp4](RoyalMatch檢測/run_gpt/videos/NightmareTwoEntry.mp4)。  
**可對照的既有卡**　C7 支線插入關（可略過的插曲）；E3 限時收集活動（第三次的活動倍率）。；Royal Match 機制卡 X12 支線救援關。

### RM17 活動資源入帳：無限命、小金盃、紅書

**觸發**　限時活動啟動或結算（國王盃、每日獎、Book of Treasure、Lightning Rush）。每種資源飛向自己的常駐入口。【實測】  
**倫理等級**　🟡 謹慎。活動倒數與失敗時的資產損失需明示（見 RM14）【建議】。Royal Match 實測只顯示將失去的數量，沒有顯示已保留的數量（見 catalog X11）【實測】。  
**分鏡時間軸**　各列的 0 ms 寫在動作欄開頭。

| 時間 (ms) | 圖層 | 元素 | 動作 | 緩動 | 來源 |
|---|---|---|---|---|---|
| 0～1,914 | HUD | Started 標與飛心 | 0＝6.820 s。0～65 ms 紅標自金盃右伸，盃外圈亮黃白星；+413 ms 標末端 ∞／30m；+563 ms 變較大紅心；+964～1,148 ms 一圈細星繞心；+1,313～1,413 ms 標籤縮回、紅心分離放大；+1,497～1,764 ms 朝 HUD 抬升，後段收向生命槽；+1,798 ms 接觸 HUD 愛心下緣；+1,830 ms 疊進槽內、快速縮小；+1,868 ms 白金粒子圈；+1,914 ms 5／Full→∞／29:42 | 【實測】— | 【實測】[GPT · L24HomeFlow.mp4](RoyalMatch檢測/run_gpt/videos/L24HomeFlow.mp4)；[GPT · uiL24EventStart.png](RoyalMatch檢測/run_gpt/shots/uiL24EventStart.png)、[GPT · uiL24HeartHit.png](RoyalMatch檢測/run_gpt/shots/uiL24HeartHit.png) |
| 0～450 | HUD | 單關小金盃 | 0＝6.926 s 離開懸停位（距入口約 100 px）。+51～104 ms 近弧頂，高於起點約 50 px；+153 ms 落回按鈕；+216 ms 消失；+318～450 ms 入口外圈亮、散小金星。圖示保持朝上不旋轉；入口名次 36 不變 | 【實測】小拋弧 | 【實測】[GPT · L25HomeFlow.mp4](RoyalMatch檢測/run_gpt/videos/L25HomeFlow.mp4)；[GPT · uiCupFlight25Trail.png](RoyalMatch檢測/run_gpt/shots/uiCupFlight25Trail.png) |
| 0～354 | HUD | 173 本紅書 | 0＝6.674 s 數字轉淡、大書起飛。首段緩慢偏左、上升少，之後上升幅度變大，+82／133／184／235 ms 依次繞過壁爐上方、左方畫框、接近活動條；約 100 px 寬縮到約 45 px；+315 ms 書欄圖示亮白黃；+354 ms 4/50 | 【實測】先緩後急的弧線 | 【實測】[GPT · L28HomeFlow.mp4](RoyalMatch檢測/run_gpt/videos/L28HomeFlow.mp4)；[GPT · uiBookFly28Trail.png](RoyalMatch檢測/run_gpt/shots/uiBookFly28Trail.png) |
| 分階計數 | HUD | 書欄 | 7.039 s 8/50、7.173 s 24/50、7.307 s 39/50、7.394 s 49/50、7.455 s 50/50；7.523 s 右端 TNT 跳大顯示 +1；7.889 s 重置成 4/100 … 8.289 s 100/100；8.372～8.446 s 右端 +50，錢包 3,979→4,029 直接換；8.724 s 6/200 … 8.97 s 23/200（173＝50＋100＋23） | 【實測】逐幀換整數 | 同上；[GPT · uiBookTier28.png](RoyalMatch檢測/run_gpt/shots/uiBookTier28.png) |
| 0～1,000 | 浮字 | 盤上紅書 +5 | 0＝4.148 s。+33 ms 縮小紅書右下 +5，約 10～15 px；+135～320 ms 放到 32～38 px；中心由約 (183,390) 上漂約 110 px；約 4.76 s 漸透、5.13 s 消失；不飛向頁首 | 【實測】前緩後快、無橫偏 | 【實測】[GPT · L28DoubleLightball.mp4](RoyalMatch檢測/run_gpt/videos/L28DoubleLightball.mp4) 3.83～5.13s；[GPT · BxBooksRise.png](RoyalMatch檢測/run_gpt/shots/BxBooksRise.png) |
| 0～1,166 | 彈窗 | 每日獎首日 | 0＝2.248 s 大綠勾。+50 ms 首日格疊出 ∞／15m 紅心；+183 ms 綠勾縮入右下；+450～700 ms 白金光團帶星屑從首日格朝上，末段近垂直；+838 ms 命中頂欄日曆；+900 ms 數字 1；約 +1,166 ms 星點消散。背景生命 2.248 s 仍 4／27:07，2.298 s 已 ∞ | 【實測】— | 【實測】[GPT · DailyClaim.mp4](RoyalMatch檢測/run_gpt/videos/DailyClaim.mp4)；[GPT · uiDailyLifeTrail.png](RoyalMatch檢測/run_gpt/shots/uiDailyLifeTrail.png) |
| 【建議】 | HUD | 活動資源 | 每種資源只飛向一個常駐入口；大量數字（上百）用一個代表物件飛、抵達後計數條 400～600 ms 跑完一階，跨階時停 300 ms 亮出獎品再重置 | 【建議】 | 【建議】 |

**特效素材規格**　【實測】小金盃與紅書本體都沒有長實線尾，出發處有數十枚金色細星。Lightning Rush 的紅心：0＝3.508 s 標題淡出，先微沉再向上，晚段最快、近垂直穿過書欄；+1,068 ms 心欄外白金星圈，+1,320 ms 已是 ∞／34:22。[GPT · LightningRushPayout.mp4](RoyalMatch檢測/run_gpt/videos/LightningRushPayout.mp4)  
**文字樣式**　【實測】Started! 逐字出現，每批新字母從大尺寸縮回舊字旁（+117～783 ms 第一行、+883～1,534 ms 第二行）。[GPT · LightningRushStart.mp4](RoyalMatch檢測/run_gpt/videos/LightningRushStart.mp4)  
**音效／震動**　【APK】`BookOfTreasureCollect`、`BookOfTreasureCollectTask`；入盃、入心的專屬音未辨出。  
**強度分級與降級**　中。【建議】降級時保留「代表物件飛入→計數條」兩拍，略去繞心星圈。  
**讓位規則**　【實測】每日獎的生命 HUD 在光團抵達日曆前就已更新。第 30 關的星、幣、書、盃要等 Lightning Rush 榜退場後才補發（1.995 s 為 0，+1,206 ms 星 0→1，最後小金盃約 7.22 s 閃光）。[GPT · L30Wallet.mp4](RoyalMatch檢測/run_gpt/videos/L30Wallet.mp4) 廚房夢魘一次三路：金幣每級 +8、紅書 276 本跨階、兩座小金盃前後飛入。[GPT · NightmareThreeResult.mp4](RoyalMatch檢測/run_gpt/videos/NightmareThreeResult.mp4)  
**常見做壞的樣子**　【建議】① 活動資源飛進錢包，玩家以為拿到金幣。② 跨階時數字從 50 直接變 4/100，看不到發了什麼獎。③ 活動入口不常駐，飛行物沒有終點。  
**參考**　【實測】[report.md 第六節](RoyalMatch檢測/run_gpt/report.md) 局外系統。  
**可對照的既有卡**　E3 限時收集活動掛在主線上；B1 有限生命（限時無限命入帳）；F5 彈窗佇列（活動榜先於關卡補發）。；Royal Match 機制卡 X9 跨關共享生命、X10 限時名次賽、X11 跨階結算與放棄提示。

<a id="rm-team"></a>

### RM18 公會（Teams）介面排版規格

**來源**　【實測】Royal Match 40700，2026-12-03 由 GPT 在第 31 關帳號上加入一支公開隊伍、幫忙兩次、通關一次、退出，量測 40 多個畫面。座標以 540 × 1200 截圖為準，左上為原點，寫成「(x,y) 寬×高」；1080 × 2400 實機值乘 2；佔寬 % 等於 540 基準值 ÷ 5.4。色票由 Pillow 讀截圖像素，漸層只記取樣點。字高是大寫字母或數字的實際著色高度，不是字型 em 值。逐頁原文與標註圖見 [team_ui.md](RoyalMatch檢測/run_gpt_team/team_ui.md) 第二、三節；標註圖已遮住玩家與隊伍名稱。
**倫理等級**　🟢 一般（版面本身）。隊伍活動的倫理見 catalog X15。

**全域骨架**（各頁共用）

| 區塊 | 540 基準 | 佔寬 % | 色票 | 字 | 來源 |
|---|---|---|---|---|---|
| 頁首（Teams／My Team／Team Info） | (0,0) 540×105，下緣金色分隔線 | 高 19.4% | 深藍 #004692～#004795、金線 #FFA700 | 標題大寫約 36 px，奶黃 #FAF5CA 粗體，多層深藍與金色外框 | 【實測】 |
| 分頁底座＋三等分分頁 | 底座 (0,105) 540×105；分頁 (17,118) 505×73，三格以垂直線分隔 | 分頁寬 93.5%，左右各留 3.1% | 底座灰藍 #607AA1；選中 #7BA0C7、未選 #475D76 | 大寫約 26 px，奶黃粗體、深色描邊約 2 px | 【實測】 |
| 列表視窗 | (0,210) 540×896，上緣裁在分頁下、下緣裁在底欄上 | — | 深藍灰 #35475B | — | 【實測】 |
| 底部導覽 | (0,1106) 540×94，含金色頂線 | 高 17.4% | 底條 #1B5AA5、選中格 #217BD9 | 選中格文字約 18 px | 【實測】 |
| 導覽選中格 | 未選每格約 90 寬；選中格約 180 寬並顯示文字；盾徽由 69×71 換成 78×82 並上凸出導覽列 | 未選 16.7%、選中 33.3% | 盾邊金 #FFBE20、盾面紫 #6C24BD | — | 【實測】 |
| 右上關閉鍵（全頁詳情） | (438,8) 76×77 | 14.1% | 紅 #DF1515、叉 #FCF3BC | — | 【實測】 |

**元件**

| 元件 | 尺寸與間距（540 基準） | 色票與字 | 狀態 | 來源 |
|---|---|---|---|---|
| 推薦隊伍列 | 518×89、圓角約 14、列距 99（淨距約 10）；首列距分頁 23；左右邊距 11 | 卡頂 #FCF2BE→卡底 #E4D2AD；隊名大寫約 21 px 深藍粗體 | 搜尋結果共用同一列結構 | 【實測】 |
| 列內元素 | 隊徽 (17,·) 69×73；隊名從 x≈93 起；容量欄 x≈313～385（72×60）；View 鍵 132×73、圓角約 15、靠右 | 容量槽 #D6C2A2、字 #264852；View 橙 #FFAC00、外緣 #AC3D00、大寫 V 約 22 px | 長隊名在容量欄左側截斷 | 【實測】 |
| 隊伍摘要卡 | 入隊前 526×395、已入隊 526×370；圓角約 19；隊徽 82×90；條件內框 484×145 分左右兩欄 | 卡面藍灰 #6B88B3、內框 #6281A4、深字 #182D26 | 入隊前中央綠 Join 191×82（#75AD01，J 約 30 px）；本隊改右下紅 Leave 124×56 | 【實測】 |
| 成員列 | 526×89、圓角約 15、節距 101～102（淨距 12～13）；名次 44×49、頭像約 80×79、右側 Level 69×53 | 米底 #F6EABA、下緣 #E3D0AD；名次金 #E8C733 | 本人列亮綠；本隊名冊多一欄 Helps（約 51 寬）；有頭銜時名字下多一行，Level 位置不變 | 【實測】 |
| 固定隊伍條（聊天室頂） | (6,129) 527×90；Team Info 鍵 176×71 靠右 | 藍灰 #6986B0；Team Info 橙 #FFAD00 | 捲動時固定 | 【實測】 |
| 一般聊天泡泡 | 含左尾 415×92；頭像框 85×86 在 x≈9；泡泡本體 x≈116～510、圓角約 13；頭像右緣到尾尖約 6 | 奶黃 #F7F2C3；名字約 17、正文約 15、相對時間約 10 px（右下） | 短句與長句同寬 | 【實測】 |
| 隊務紀錄列 | 524×38、圓角約 7、左右邊距 8～9；連續列節距 54～55（淨距 16～17） | 淺青 #8BDAE9、深字 #27393C 置中粗體約 15 px | 無頭像、無時間、單行 | 【實測】 |
| 求命卡 | 含尾 415×157；粉色標題高約 51；下半並排愛心進度計 222×65 與 Help 138×76 | 標題粉 #D7A393、卡身米 #EFE1B4；進度綠 #479200、空段 #C7AF8C；Help 綠 #77B001；4/5 約 24 px、深棕描邊 | 按下轉灰、5/5 後收走（RM19） | 【實測】 |
| 固定底鍵 Message／Request | 各 227×96，左右邊距 14～15，兩鍵間距約 58，底緣貼在導覽上方 | Message 橙 #FFC100＋對話框圖示；Request 綠 #498900＋紅心圖示；大寫約 23 px | 浮在清單上方，捲動不動 | 【實測】 |
| 來源指向浮卡（View Profile／View Team） | 含尖角約 225×168，尖角高約 30，對正被點的頭像或隊徽中心（不是整列中心）；綠鍵約 184×102 | 深色底卡、綠鍵 | 沒有全螢幕暗幕；第一下只開浮卡，第二下才進詳細頁 | 【實測】 |
| 確認框（Leave） | 外框 532×575，內文卡 419×215；Yes 綠／No 紅各 182×99，間距約 30；右上紅叉 | 底層壓暗約 81% | 只有一層 | 【實測】 |
| 活動里程碑區（Team Treasure） | 540×143 橙色區塊，三箱中心 x≈177／331／485；已達成箱下綠勾 42×38；未達成箱下寫門檻 | 橙底 #CE582F、綠條 #60A100、勾 #89D003 | 點未完成箱出 453×256 下尖角預覽卡（獎勵 4×2 排列） | 【實測】 |
| 無背板提示浮字 | 三行置中，每行約 40 px，字高約 26 px；中心約 (270,705) | 奶黃 #F8F4CC＋深色輪廓 #2D2E37 與下影 | 疊在名冊上，不加背板、不加按鈕 | 【實測】 |
| 【建議】移植版面 | 列高取「一行標題＋一行副資訊」約 16～17% 螢幕寬；主要操作鍵高不低於列高的 80%；同類列節距固定，跨類（聊天／紀錄／卡片）用不同底色與有無頭像區分，不靠字級 | 主操作綠、瀏覽橙、離開或關閉紅的三色分工 | 「能按的卡片」一律有右側實心按鈕 | 【建議】 |

**多比例與安全區【建議】**　上表是 20:9 直式手機的取樣。移植時頁首、分頁、底欄、固定底鍵用「固定邏輯高度＋安全區延伸」（頂端加狀態列高、底端加手勢條高），不要照佔寬 % 等比放大；列表視窗吃掉剩下的高度（flex: 1）。16:9 手機與平板沿用同一套邏輯高，平板把內容寬限制在約 600～720 邏輯 px 置中。聊天室清單底部要留「固定底鍵高＋12～16 px」的捲動內距，最後一張求命卡才不會被底鍵蓋住。聊天泡泡固定寬，高度隨字數長，正文上限 4～6 行，超過折疊成「展開」。

**色彩語意**　【實測】瀏覽類（View、Team Info、Message）用橙；加入與幫忙（Join、Help、Request）用綠；離開與關閉（Leave、叉）用紅；系統事件用淺青；可操作卡片用粉標題。【實測】綠色 Join 也出現在已滿或門檻極高的他隊上，不能用顏色判斷能否加入。【建議】移植時，不可加入的隊伍直接把 Join 灰掉並寫原因。

**常見做壞的樣子**　【建議】① 推薦列塞進門檻與說明，列高超過 20% 螢幕寬，一屏只剩三隊。② 系統訊息也用聊天泡泡，玩家在一堆泡泡裡找不到求命卡。③ 底部操作鍵跟著清單捲走。④ 浮卡尖角對齊整列中心，玩家不確定點到的是哪個頭像。

**可對照的既有卡**　X13 隊伍發現與加入；X14 隊內互助；X15 隊伍寶箱；D1 排行榜（伺服器隊伍榜版）。

### RM19 公會（Teams）轉場與互動動態

**觸發**　玩家在隊伍相關頁面的每個點擊、切頁與捲動。【實測】
**倫理等級**　🟢 一般。
**量測條件**　【實測】影片 PTS；每段以第一個可辨的畫面變化為 0 ms。部分換頁兩格相隔 100～300 ms，只能界定區間；錄影沒有觸點與音軌。逐段原文見 [team_ui.md 第四節](RoyalMatch檢測/run_gpt_team/team_ui.md)。「幫忙」一列由主持人另用 `fxsheet` 抽格核對（核對圖含玩家名稱，只留在本機 `skill_draft/verify_team/`，不連結）。
**分鏡時間軸**　各列的 0 ms 寫在動作欄開頭。

| 時間 (ms) | 圖層 | 元素 | 動作 | 緩動 | 來源 |
|---|---|---|---|---|---|
| 0～585 | 頁面 | 底欄切到 Teams | 0＝點盾徽後第一個變化。首頁往左退、Teams 頁由右進，兩頁同一水平軸銜接；終點右偏 357→195→98→31→11→1→0 px（+16／118／182／299／384／537／585 ms）。整頁一起滑，列與列沒有錯開。底欄不動，只換選中格 | 【實測】強烈減速 | 【實測】[01_home_teams.mp4](RoyalMatch檢測/run_gpt_team/videos/01_home_teams.mp4) 1.040～1.625s；[trail_nav.png](RoyalMatch檢測/run_gpt_team/shots/trail_nav.png) |
| 0～555 | 頁面 | 底欄切到排行榜（往左的格子） | 方向相反：排行榜從左進、舊頁往右退，約 +555 ms 停穩；回首頁約 +533 ms | 【實測】減速 | 【實測】[16_ranking_entry.mp4](RoyalMatch檢測/run_gpt_team/videos/16_ranking_entry.mp4)、[23_member_home.mp4](RoyalMatch檢測/run_gpt_team/videos/23_member_home.mp4) |
| 0～202 | 分頁 | Join→Search→Create | 頁首、分頁槽、底欄固定；選中色塊在 +185 ms 內換格、內容整塊替換。中間是否有指示條滑動看不出（缺格） | 看不出 | 【實測】[02_search.mp4](RoyalMatch檢測/run_gpt_team/videos/02_search.mp4)、[04_create.mp4](RoyalMatch檢測/run_gpt_team/videos/04_create.mp4) |
| 0～49 | 按鈕 | 一般實心鍵按壓（Show、View、Free lives） | 寬度縮到約 0.94 倍（156→147、125→117、292→274 px），中心不動；+49 ms 已回原寬 | 【實測】— | 【實測】[fx_show_press.png](RoyalMatch檢測/run_gpt_team/shots/fx_show_press.png)、[fx_view_press.png](RoyalMatch檢測/run_gpt_team/shots/fx_view_press.png)；與 RM14 定案的 0.94 倍一致 |
| 下拉 0～371；放手後 0～1,056 | 列表 | 頂端下拉回彈 | 下拉時首列低於原位 31→79→127→141 px（+22／121／288／371 ms）；放手後 +72→+26→+9→+3 px（約 169／335／501／1,056 ms），越近原位越慢；縫隙露底色，沒有刷新提示 | 【實測】先快後慢回彈 | 【實測】[05_join_scroll.mp4](RoyalMatch檢測/run_gpt_team/videos/05_join_scroll.mp4) 下拉 5.08 s 起、放手約 5.451 s 起；[trail_pull.png](RoyalMatch檢測/run_gpt_team/shots/trail_pull.png) |
| 0～1,331 | 全頁詳情 | View→Team Info | 0＝View 按壓。+98 ms 舊頁壓暗約 91～92%、換藍色頁首；+749 ms 仍只有底；+1,048 ms 摘要卡與首列從右進；第 1～6 列左緣 +1,216 ms 為 56／102／164／246／348／477 px、+1,331 ms 為 0／4／18／45／84／140 px，首列先往左略超過終點再回 x≈8。每列約錯開 30 ms（非固定常數）。299～467 ms 的等待是資料載入，不是動畫 | 【實測】減速＋小過衝；逐列錯開 | 【實測】[06_info_open.mp4](RoyalMatch檢測/run_gpt_team/videos/06_info_open.mp4) 0.971～2.568s；[trail_info_rows.png](RoyalMatch檢測/run_gpt_team/shots/trail_info_rows.png) |
| 0～116 | 全頁詳情 | 紅叉關閉 | 約 +116 ms 直接回原頁與原捲動位置，沒有退場動畫可見 | 看不出 | 【實測】[07_info_close_another.mp4](RoyalMatch檢測/run_gpt_team/videos/07_info_close_another.mp4) |
| 0～250 | 浮卡 | 點頭像／點榜單隊徽 | 帶尖角的小卡在被點物件旁冒出並就位（約 +221～250 ms），尖端指回來源；不壓暗、背景可見 | 看不出倍率 | 【實測】[13_member_profile.mp4](RoyalMatch檢測/run_gpt_team/videos/13_member_profile.mp4)、[19_rank_detail.mp4](RoyalMatch檢測/run_gpt_team/videos/19_rank_detail.mp4) |
| 0～666 | 頁面 | 按 Join 入隊 | +116～366 ms 摘要中央轉分段圓環（背景與按鈕仍可見）；+484 ms 整頁換景；+666 ms 已是 My Team 聊天室。沒有成功彈窗、沒有逐泡泡播放 | 看不出 | 【實測】[08_join.mp4](RoyalMatch檢測/run_gpt_team/videos/08_join.mp4) |
| 0～250 | 求命卡 | 按 Help：卡內 | 0＝Help 內縮。隨後按鈕轉灰；分數 4/5→5/5 先換，綠條隨後向右補滿（約 +250 ms 近右端）；卡片原位不動 | 【實測】數字先、條後 | 【實測】[09_help_one.mp4](RoyalMatch檢測/run_gpt_team/videos/09_help_one.mp4) 1.013s 起；[fx_help_card.png](RoyalMatch檢測/run_gpt_team/shots/fx_help_card.png) |
| +134～1,391 | 頁首／浮字 | 按 Help：資源列與金幣 | +134～301 ms 頁首 My Team 換成資源列（錢包 4,154）；卡片上方出現 +5 字與一枚翻面金幣。金幣在發出處懸停、微沉約 0.7～0.9 秒（片內約 1.15～2.03 s）；之後約 0.4～0.45 秒（2.03／2.06～2.46 s）加速飛向左上錢包（540 基準約 (378,727)→(356,699)→(315,619)→(245,484)→(197,376)→(133,240)，先偏左再轉陡）。+5 字不跟著飛，原地上浮。沒有連續拖尾 | 【實測】懸停後先慢後快 | 【實測】同上；[trail_help_coin.png](RoyalMatch檢測/run_gpt_team/shots/trail_help_coin.png)；主持人抽格：2.03 s 前仍在發出處附近、2.06～2.46 s 加速上衝、2.513 s 疊上錢包 |
| +1,391～2,217 | 頁首／列表 | 按 Help：入帳與收卡 | 約 +1,391 ms 滿額卡收走，上方訊息往下補位；金幣疊上錢包時圖示亮起、散小白金星點，+1,537～1,552 ms 換成 4,159（直接換整數，不滾）；+2,035～2,217 ms 資源列淡出、My Team 回位 | 【實測】— | 【實測】[fx_help_balance.png](RoyalMatch檢測/run_gpt_team/shots/fx_help_balance.png)；主持人抽格 2.513 s 仍 4,154、2.550 s 為 4,159 |
| 0～1,201 | 浮字 | 搜尋無結果 | +281 ms 起兩行置中提示在空白區出現、往上移並漸亮；+1,201 ms 停在定位；約 3.3 秒後淡出。沒有彈窗 | 【實測】上移＋淡入 | 【實測】[42_search_empty.mp4](RoyalMatch檢測/run_gpt_team/videos/42_search_empty.mp4) |
| 0～399 | 彈窗 | Team Treasure 首開說明卡 | +251 ms 整張卡與暗幕出現（底圖壓暗約 81%）；右上叉上緣 y≈136→145→141，外框先縮過頭再回穩，約 +399 ms 停 | 【實測】小過衝 | 【實測】[24_activity_identify.mp4](RoyalMatch檢測/run_gpt_team/videos/24_activity_identify.mp4) |
| 0～800 | 列表 | 貢獻榜進場 | 寶箱與進度先出；第 1～4 列左緣 171／255／361／493 px→21／48／90／148 px（117 ms 後）→全到 x≈8（約 +800 ms）；由右往左、先快後慢、過頭小回彈；首尾到位有時間差 | 【實測】減速＋過衝；逐列錯開 | 【實測】[25_treasure_continue.mp4](RoyalMatch檢測/run_gpt_team/videos/25_treasure_continue.mp4)；[fx_treasure_ranks.png](RoyalMatch檢測/run_gpt_team/shots/fx_treasure_ranks.png) |
| 0～116 | 浮卡 | 點未完成寶箱 | 預覽卡左緣 x≈78→70→78→80（0／34／83／116 ms），先往外撐開過頭再收回；整頁不壓暗 | 【實測】過衝 | 【實測】[28_treasure_chest.mp4](RoyalMatch檢測/run_gpt_team/videos/28_treasure_chest.mp4) |
| 0～2,600 | 浮字 | 點已完成寶箱（本人無貢獻） | 三行白字在名冊上方出現，上緣 y=691→665→649（+0／649／1,467 ms），上漂約 42 px 且越來越慢；停約 0.8 秒後淡出，沒有確認鍵 | 【實測】減速上漂 | 【實測】[30_treasure_checked.mp4](RoyalMatch檢測/run_gpt_team/videos/30_treasure_checked.mp4)；[fx_treasure_checked.png](RoyalMatch檢測/run_gpt_team/shots/fx_treasure_checked.png) |
| 0～1,017 | HUD | 船舵飛進活動入口 | 0＝其他活動關閉後船舵在入口左側 (372,262) 浮現，停約 400 ms；+467／550／619／684 ms 中心 (389,238)／(420,203)／(436,214)／(480,252)：往右上拋、再往右下落進入口，水平約 108 px、弧高約 59 px；+717～1,017 ms 入口閃金白光與小星點。無拖尾、無暗幕 | 【實測】小拋弧 | 【實測】[35_treasure_home_credit.mp4](RoyalMatch檢測/run_gpt_team/videos/35_treasure_home_credit.mp4) 5.051～6.267s；[trail_wheel_fly.png](RoyalMatch檢測/run_gpt_team/shots/trail_wheel_fly.png) |
| 數字 | 活動頁 | 團隊進度 | 再進活動頁時 2112/2500→2113/2500 在一個錄影格內直接換，沒有滾動；1/2500 在條上不到 1 px | 【實測】直接換 | 【實測】[36_treasure_progress.mp4](RoyalMatch檢測/run_gpt_team/videos/36_treasure_progress.mp4) |
| 0～367 | 彈窗 | Leave 確認框 | +151 ms 面板、Yes／No、紅叉已出；底層壓暗約 81%；叉上緣 y=333→330→337→335，微幅過衝；+367 ms 停。No：+133 ms 退回名冊。Yes：+133 ms 框消失、+467 ms 換回未入隊頁與等待圖示、+719 ms 推薦列載入 | 【實測】小過衝 | 【實測】[38_leave_warning.mp4](RoyalMatch檢測/run_gpt_team/videos/38_leave_warning.mp4)、[39_leave_cancel_reopen.mp4](RoyalMatch檢測/run_gpt_team/videos/39_leave_cancel_reopen.mp4) |
| 0～2,201 | 引導 | 首次隊伍引導（前輪第 20 勝） | 引導前：暗幕約 81%，黃箭頭朝下指第四格、上下往返約 25 px。0＝點盾徽：暗幕與箭頭立即撤，舊頁左退、福利卡頁右進，剩餘偏移 497→400→251→85→18→1→0 px（0／33／85／218／368／536／600 ms）。+2,018～2,201 ms 第二支箭頭在 Join 左邊淡入（約 180～200 ms），改成朝右、左右往返約 18 px，折返處慢 | 【實測】減速；箭頭往返折返處慢 | 【實測】[run_gpt · TeamGuide.mp4](RoyalMatch檢測/run_gpt/videos/TeamGuide.mp4)；[trail_prior_pointing.png](RoyalMatch檢測/run_gpt_team/shots/trail_prior_pointing.png) |
| 【建議】 | 頁面 | 移植版本的時間預算 | 底欄切頁總長 550～600 ms 強減速（300～350 ms 時已走完約 95%，與 RM14 同一套）；全頁詳情暗幕 ≤100 ms、名冊逐列錯開 25～40 ms、整批 ≤500 ms（不含載入）；按壓 0.94 倍 50 ms；幫忙回饋「本地反灰＋數字」≤120 ms，金幣飛行 400～500 ms、抵達後 ≤50 ms 換數；確認框 ≤400 ms | 【建議】 | 【建議】 |

**特效素材規格**　【實測】幫忙金幣是單枚會翻面的金幣，抵達時錢包圖示亮起並散小白金星點；船舵抵達入口是金白閃光加小星點。兩者都沒有長拖尾。圖層：金幣與 +5 字在卡片、聊天室與頁首之前。
**文字樣式**　【實測】+5 字為白黃粗體、留在原處上浮；無背板提示字為奶黃粗體＋深色輪廓與下影。
**音效／震動**　【APK】彈窗通用 `PlayOpenSfx`、`PlayCloseSfx`、`PlayCloseSfxDelayed`；金幣 `PlayCoinAppearSound`、`GetCoinCollectSfx`；按鈕 `AudioClipType.ButtonClick`。只能證明程式含此名稱，與隊伍操作的綁定未驗證。
**強度分級與降級**　弱～中。【建議】降級時保留「按鈕反灰＋數字換」與「錢包換數」，略去金幣懸停與星點；名冊改為整批淡入不錯開。
**讓位規則**　【實測】通關回城時先結算個人活動，關閉後船舵才飛進隊伍活動入口（RM17、F5）。幫忙時頁首暫借給資源列約 2 秒，結束才換回 My Team 標題。
**常見做壞的樣子**　【建議】① 幫忙後等伺服器回應才有任何變化。② 金幣飛進錢包時數字先跳、金幣才到。③ 加入成功後彈一張慶祝視窗擋住聊天室，玩家看不到第一張求命卡。④ 名冊逐列錯開太慢（每列 > 60 ms），50 人名冊要等很久。清單依序進場的完整規格與做壞清單見本節末的「RM19 補充」。
**未能驗證**　新聊天訊息、新求命卡即時抵達的進場；自己發起求命後的冷卻顯示與收件；申請制入隊、滿員或門檻不足時按 Join 的回應；寶箱實際開箱與派獎；隊伍對戰與錦標賽（只有 APK 識別字 `TeamBattle`、`TeamTournament`）。
**可對照的既有卡**　X13、X14、X15；RM10 飛幣入錢包；RM14 按鈕 0.94 倍與彈窗；RM17 活動資源各有終點。

<a id="rm19-list-cascade"></a>

#### RM19 補充：清單／名冊依序進場（30 fps 重測＋可移植規格）

**什麼時候用**　審查任何「打開就是一長串列」的畫面：成員名冊、公會或隊伍清單、排行榜、申請清單、任務清單、商品清單，以及它們的排序、篩選、搜尋結果。這是 UI/UX 審查的固定檢查項（見 audit-checklist A 組「清單打開或重新排序時，列是怎麼出現的」）。
**倫理等級**　🟢 一般。
**量測條件**　【實測】使用者提供的 Royal Match「團隊 → 查看 → 團隊資訊」錄影，588×1280、30 fps（每格 33 ms），主持人逐格抽圖量左緣位置。和上表「View→Team Info」是同一個畫面的第二次量測，格率較高，數字以這一段為準；上表量到的「首列小過衝」在這支影片小於螢幕寬 1%，看不出來。逐格圖留在本機 `公會系統檢測/fx/ref_sort/`（含玩家名稱，不連結）。

| 時間 (ms) | 圖層 | 元素 | 動作 | 緩動 | 來源 |
|---|---|---|---|---|---|
| 0～267 | 全頁詳情 | 換頁與等資料 | 0＝畫面換成壓暗底＋頁首。中央轉圈約 8 格。這段是載入，不是動畫；資料到了才開始進場 | — | 【實測】 |
| 267～534 | 全頁詳情 | 摘要卡 | 由右邊界外滑到定位，只位移、不淡入。左緣離定位的距離（佔螢幕寬）逐格為 77% → 53% → 34% → 21% → 11% → 5% → 1% → 0 | 【實測】先快後慢，接近 easeOutCubic | 【實測】 |
| 300～740 | 全頁詳情 | 成員列 1～6 | 每列比上一塊晚 1 格（33 ms）起跑，用同一條曲線、同樣約 267 ms；第 6 列比摘要卡晚約 167～200 ms 起跑，第一屏約在第一個位移後 470 ms 全部到位 | 【實測】同上；逐列錯開 33 ms | 【實測】 |
| — | 全頁詳情 | 第一屏以外的列 | 捲動後才出現的列直接在位置上，不再播 | — | 【實測】 |
| 0～33 | 全頁詳情 | 紅叉關閉 | 1 格內回到原清單，沒有退場動畫 | — | 【實測】 |

**可移植規格**　【建議】

| 項目 | 直式手機（單欄） | 橫式桌機（多欄或寬列） |
|---|---|---|
| 頁面框架 | 頁首、分頁、表頭照原本的換頁規則先到（不超過 200 ms），框架到位就能點、能捲 | 同左；側欄、右欄等不屬於清單的區塊只跟頁面淡入，不參加依序進場 |
| 每列怎麼進 | 整列由右邊界外滑到定位，240～280 ms、easeOutCubic，不淡入 | 位移 60～100 px＋淡入，220～260 ms、easeOutCubic。寬螢幕整列橫越太遠，改短位移 |
| 順序與錯開 | 由上而下，每列晚 25～35 ms；清單上方若有摘要卡或表頭，它最先進 | 由左至右、由上而下；每列晚 25 ms，同一列的後一格再晚約半個錯開量 |
| 錯開上限 | 只錯開第一屏看得到的列（約 8～10 列），其餘跟最後一列一起到 | 只錯開第一屏的列數 |
| 整批長度 | 第一個位移到最後一列到位 ≤ 550 ms（不含載入） | ≤ 550 ms |
| 排序、篩選、搜尋結果 | 舊清單 80 ms 淡出，新順序用同一套依序進場重排一次；不做逐列搬移 | 同左（多欄之間逐列搬移會滿畫面亂飛） |
| 資料沒回來 | 顯示轉圈或骨架，資料到才開始進場；不要先滑進空列再填字 | 同左 |
| 重播條件 | 第一次打開、重新排序、搜尋結果才播；捲動出現的列、下拉載入的下一頁、同一次停留內切回已看過的分頁不播（改短淡入） | 同左 |

**音效／震動**　【建議】不配。每次開頁都會出現的動作配音會吵；需要聲音時只給「打開這一頁」一聲，不給逐列音。
**強度分級與降級**　弱。【建議】低階機或系統開「減少動態效果」：整批 120 ms 淡入，不位移、不錯開。
**讓位規則**　【建議】依序進場不擋輸入：進場中點到哪一列就開哪一列。和同頁的獎勵、入帳演出同時發生時，清單先到位、演出後播（F5）。
**常見做壞的樣子**　【建議】① 每列錯開超過 60 ms 或整批超過 0.6 秒，變成「等清單」。② 全部列都錯開，50 人名冊最後一列要等 1.5 秒以上。③ 進場中列高或版面在跳。④ 滑入中的列蓋到側欄、右欄或頁首（外層沒有裁切）。⑤ 每次捲動、每次切回分頁都重播。⑥ 資料沒到就先播空列。⑦ 進場期間擋住點擊，或點擊落在還沒到位的列上而開錯對象。
**檢測徵兆（審查別的遊戲時）**　① 清單是整批瞬間出現，還是白一下才出現（有空白格）。② 排序或搜尋後，畫面是直接換字還是看得出「重新排好了」。③ 逐格量三個數：單列時長、逐列錯開、整批長度，對照上表。④ 進場中點第一列，確認開的是對的那一列。
**移植實例**　玩星派對公會成員頁（2026-12-03）：手機整列滑入 260 ms、錯開 25 ms、只錯開前 10 列，約 0.55 秒；桌機兩欄名冊位移 80 px＋淡入 240 ms、每列錯開 25 ms、同列右格晚 12 ms，約 0.5 秒；頁面框架維持 180 ms 交叉淡換，180 ms 起可操作。原始檔 [fx_m_list.html](公會系統檢測/示範/fx_m_list.html)、[fx_pc_list.html](公會系統檢測/示範/fx_pc_list.html)。這組數值是主持人的建議值，沒有經過外部代理審查，也還沒有實機驗證。

<a id="rm-port"></a>

### 移植要點

1. **加在抵達、減在起飛；沒有飛行物就原位立即扣。**【實測】木箱、草地、餐盤只在頁首原位換數，最早比碎片可見還早（RM6、RM7）；封蠟信、救王光束、金幣都在抵達時才改數（RM7、RM10）；花星在起飛當下扣、剩步在光線發射時扣（RM9、RM11）。【建議】同一種目標只選一種模式，不要混用。
2. **資源各有固定終點。**【實測】星→右上星槽，幣→左上錢包，道具→下一關按鈕，任務完工光→區域按鈕，小金盃→活動入口，紅書→書欄，無限命→生命槽（RM10、RM12、RM13、RM17）。【建議】終點就是玩家之後查這筆資源的地方。
3. **同一事件的多件物品要錯開，讓人數得出來。**【實測】兩顆任務星錯開約 0.15～0.25 秒、三把槌約 0.15～0.20 秒，按鈕上不顯示 1→2→3（RM11、RM13）。
4. **大額入帳分批、固定級距，最後一批補餘數。**【實測】錢包按 5、7、8、10、25 一級跳，寶箱幣額約 0.8 秒內增幅漸小（RM10、RM12）。
5. **外層剝落不扣數、仍佔格，換一張內層圖。**【實測】雙層木箱 25 維持到內箱破、雙層草 32 維持到第二次命中（RM6）。
6. **把結餘變成看得見的演出。**【實測】剩步從步數欄射向盤面、換成特殊塊、連爆後才變成 Reward 幣（RM9）。
7. **震屏只給範圍爆炸，只震棋盤、不震 HUD。**【實測】TNT 讓整盤平移約 10～17 px（單顆約 10 px 一個來回，連爆每次 11～17 px）、每次約 50～80 ms，方向不固定，HUD 固定；火箭、光球未見震屏（RM4）。
8. **用角色表情代替數字警示，用原地換內容代替疊新窗。**【實測】剩 3 步只換國王表情（換數後約 0.2 s、約 50 ms 換完），數字不放大、不變紅（RM8）；Continue? 面板保留外框與主鈕，只把內容換成損失警告（RM14）。

<a id="rm-gaps"></a>

### 檔尾：沒有資料或資料不足的項目

RM1～RM17 的 14 個指定項目在 GPT fx_spec.md 都有實測資料（RM18、RM19 的缺漏寫在各節「未能驗證」），以下子項沒有資料或量不到，草稿已略過或照寫「看不出」：

- **全部**：遊戲音效的實際播放與音色、實體震動的波形強弱；引擎緩動曲線（只能描述快慢）。
- **RM1**：手指離開與換位開始的先後（兩代理都只看得到換位首格已在半途）。
- **RM2**：Neon 的補落位移序列（10／35／70／115 px）與落地下壓 4～5 px 是 Neon 原文，未另抽格。
- **RM3**：光球生成專屬音（只找到 `lightballStartSfxKey`）；火箭、槳、TNT 的收攏時間 Neon 寫約 180 ms、GPT 約 100 ms，只核對了光球（100～150 ms）。
- **RM7**：木箱、草地、餐盤沒有朝頁首的飛行物，所以無弧高、錯開、飛行時長可寫；獎勵關單枚金幣的發射間隔與弧高看不出。
- **RM8**：買下續步後的流程與第二次報價（兩代理都沒買）。4→3 步表情切換已由 Neon 第 11 關補上。
- **RM9**：MATCH! 字的放大峰值，GPT 量 1.4～1.5 倍、Neon 寫每字 1.12 倍，兩者量的對象不同（整排字的峰值與單字砸入），未另抽格，暫並列。
- **RM10**：星、幣的精確速度曲線；Neon 寫的星路徑弧偏約 190 px 未另量。
- **RM11**：鏡頭已由兩代理對照確認固定、沒有運鏡；Neon 的建物三段秒數、星飛程弧偏、進度條各段時間是 Neon 原文，未另抽格。
- **RM12**：新區預告窗與房間解鎖之間缺約 451 ms 錄影，銀鎖的退場方式看不出。
- **RM13**：皇家槌解鎖面板的初次進場未錄。
- **RM14**：排行榜、隊伍頁的退場；夢魘邀請、More Lives、新區預告的入場曲線（跳格 66～272 ms）。
- **RM15**：玩家正常操作後提示熄滅的過程，只有 Neon 的文字描述（「一動手即中斷」），沒有逐格量。
- **RM17**：國王盃、Lightning Rush 的比賽結算與冠軍獎發放（錄影時都尚未結算）。

---

<a id="part-4-amazego"></a>

## 第四部分　Amaze Go 點箭益智的操作、失誤與局外演出分鏡（AG1～AG11）

**來源**　【實測】Amaze Go: Arrows Puzzle Escape 1.1.3（Android，Flutter）。2026 年 12 月 3 日由兩個代理在兩台模擬器各玩主線第 1～30 關，另玩每日挑戰與 Rush。畫面 540 × 1200，左上為原點。
- 逐項原文：[GPT · fx_spec.md](AmazeGo檢測/run_gpt/fx_spec.md)（30 項）、[Neon · fx_spec.md](AmazeGo檢測/run_gemini/fx_spec.md)（FX-01～FX-10）。
- 影片：Neon 第 5 段以後多為穩定 17 ms 一格；GPT 前段有幾段中位間隔超過 30 ms，毫秒數較粗。
- 兩邊不一致時，由主持人用 `fxsheet` 或像素量測重新定案，核對圖放在 [host_verify](AmazeGo檢測/host_verify/)，以「核對 · 檔名」標示。

**限制**　模擬器沒有遊戲音軌，也沒有震動。音效只能引 APK 音檔名與量到的長度（`tap` 87 ms、`swipe` 282 ms、`clash` 400 ms、`combo` 500 ms、`hint` 800 ms、`win` 1,455 ms、`lose` 862 ms、`ui_tap` 90 ms）；這些只證明檔案存在，不證明播放時點。

**讀法**　同第三部分：來源欄只寫【實測】【APK】【主持人核對】；為了移植補的值另起一列，時間欄寫【建議】。

### AG1 點箭滑出：轉橘、擴散圈、沿折線蛇行出界

**觸發**　點一支去路暢通的箭。【實測】
**倫理等級**　🟢 一般。
**分鏡時間軸**　0 ms＝箭轉橘的那一格。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| 0 | 盤面、HUD | 箭、擴散圈、剩餘箭數 | 整支箭（箭頭與箭身）同一格轉亮橘；點擊處出現淡米色圓，約 365 ms 由小擴大並淡掉；HUD 剩餘箭數開始往下捲（舊字往下退、新字從上方進，只有變動的位數捲），約 120 ms 換完 | 【實測】[Neon · 24_L09_long_arrows.mp4](AmazeGo檢測/run_gemini/videos/24_L09_long_arrows.mp4) |
| 0～約 120 | 盤面 | 箭頭 | 起步很慢，頭端位移不到 1 格 | 【主持人核對】[fx01_fly_long_sheet.png](AmazeGo檢測/run_gemini/shots/fx01_fly_long_sheet.png)（6.017→6.134 s） |
| 120～結束 | 盤面 | 箭頭帶箭身 | 頭端沿朝向加速出界；身體沿原折線依序經過每個轉角（像火車過彎），最後拉直離開。線寬與顏色不變 | 【實測】同上 |
| 結束 | 盤面 | — | 2 格短箭約 365～398 ms 離屏；10 格（4 折）約 517～550 ms；29 格（8 折）約 550～602 ms。長度增加 14 倍，時間只增加約 1.5 倍 | 【實測】Neon；長箭【主持人核對】約 600 ms |
| 多支 | 盤面 | 數支箭 | 連點時各自起飛、可同時在飛，不排隊 | 【實測】[Neon · 17_L06_9combo_clear.mp4](AmazeGo檢測/run_gemini/videos/17_L06_9combo_clear.mp4)、[GPT · L04Run.mp4](AmazeGo檢測/run_gpt/videos/L04Run.mp4) |
| 【建議】 | 盤面 | 移動物 | 飛行時間＝clamp(350 + 10 × 格數, 350, 600) ms，easeInCubic；身體沿原路徑跟隨，不要整條剛體平移 | 【建議】 |

**音效／震動**　【APK】`tap.wav` 87 ms＋`swipe.wav` 282 ms；`selectionClick`／`lightImpact` 為候選。
**讓位規則**　【實測】飛行中可以繼續點其他箭；HUD 計數在點擊瞬間就減，不等箭出界。
**常見做壞的樣子**　【建議】① 長箭用固定速度，30 格要飛兩三秒，玩家只能等。② 整條剛體平移，看不出是沿哪條路走。③ 等箭出界才扣計數，連點時數字跟不上。
**可對照的既有卡**　A1。

### AG2 撞擊：前衝回彈、紅痕、紅暈與裂心

**觸發**　點一支去路被擋的箭。【實測】
**倫理等級**　🟢 一般。
**分鏡時間軸**　0 ms＝主動箭首見變紅並前衝的那一格（GPT 第 11 關 2.368 s）。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| 0～98 | 盤面、HUD | 主動箭、右側心 | 主動箭轉紅、沿朝向前衝，+67～98 ms 貼住擋路箭尾端；同時右側那顆心由紅亮成粉白 | 【實測】[GPT · L11Clash.mp4](AmazeGo檢測/run_gpt/videos/L11Clash.mp4) |
| +116 | 盤面、HUD | 擋路箭、心 | 兩者分開；擋路箭閃紅；心回鮮紅 | 【實測】同上 |
| +116～317 | 盤面 | 主動箭 | 沿原線回彈，越接近原位越慢；+317 ms 回原位（相對原位約 26 px，Neon 量到約 30 px） | 【實測】同上；Neon [13_L05_clash_gameover.mp4](AmazeGo檢測/run_gemini/videos/13_L05_clash_gameover.mp4) |
| +148～518 | HUD | 心 | +148 ms 中縫出現，+183～216 ms 裂成左右兩片向外下方散開，+518 ms 只剩暗灰心槽 | 【實測】GPT fx_spec 第 17 項 |
| 約 +116～600 | 盤面 | 紅暈 | 四邊紅暈由邊緣往中央變淡，可辨約 484 ms；HUD 在紅暈之上 | 【實測】GPT fx_spec 第 16 項 |
| 之後 | 盤面 | 主動箭 | **一直保持紅色**，續命後仍在；擋路箭約 0.6 秒內回深色 | 【實測】[GPT · L11Refill.mp4](AmazeGo檢測/run_gpt/videos/L11Refill.mp4)；【主持人核對】[host_verify/clash_full.png](AmazeGo檢測/host_verify/clash_full.png)（2.933 s 已回深色） |
| 重撞 | 盤面 | 同一支紅箭 | 前衝、回彈、紅暈照播，**心數不變** | 【實測】L11Clash.mp4 |
| 【建議】 | 盤面、HUD | — | 前衝 80～100 ms easeOutQuad，回彈 200 ms easeOutBack（過衝 ≤5%）；扣心在回彈中段（約 +150 ms）開始，讓玩家先看到「撞到什麼」再看到「扣了什麼」 | 【建議】 |

**震屏**　【實測】HUD 外框與無關的箭都沒有位移，全畫面不震。
**音效／震動**　【APK】`clash.wav` 400 ms；`heavyImpact` 為候選。
**常見做壞的樣子**　【建議】① 撞擊時整個畫面震，把玩家的視線從撞擊點拉走。② 心數先扣、箭才動，玩家不知道是哪一手扣的。③ 錯誤只閃一下就消失（見 catalog X17）。
**可對照的既有卡**　B1、A4、X17。

### AG3 連擊膠囊與進度軌

**觸發**　連續成功點箭。【實測】
**倫理等級**　🟢 一般。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| 0～70 | HUD 下緣 | 橘色閃電膠囊 | 第 2 次成功時，膠囊從淡、小變清楚，顯示 ×2 | 【實測】[GPT · L03Chain.mp4](AmazeGo檢測/run_gpt/videos/L03Chain.mp4) |
| 每次升級 | HUD 下緣 | 膠囊 | 原位換數字：先縮到約 0.78 倍、彈到約 1.18 倍，再回 1.0（約 150 ms）。到 ×9 都是同一個顏色 | 【實測】Neon [17_L06_9combo_clear.mp4](AmazeGo檢測/run_gemini/videos/17_L06_9combo_clear.mp4) |
| 每次成功 | HUD | 進度軌 | 軌道上的橘箭往右推一個節點，帶橘色亮點與細射線，約 200 ms 內淡掉；最後到達旗幟時旗幟旁出現橘環 | 【實測】GPT fx_spec 第 05 項 |
| 撞擊 | HUD | 膠囊 | 舊倍數變淡消失（GPT 見過 ×25 被撞斷） | 【實測】[GPT · L23Run.mp4](AmazeGo檢測/run_gpt/videos/L23Run.mp4) |
| 停手 | HUD | 膠囊 | 最後一次成功後約 1.73 秒開始淡出，淡出約 216 ms | 【實測】同上 |
| 【建議】 | HUD | 膠囊 | 升級彈跳 120～160 ms；×5、×10 這類整數可加一次光暈，其他維持同色，避免連擊時畫面變花 | 【建議】 |

**圖層**　【實測】膠囊貼在 HUD 下緣，不蓋盤面操作區。
**音效**　【APK】`combo.wav` 500 ms。
**可對照的既有卡**　A2。

### AG4 鑰匙箭與閘門

**觸發**　點一支箭尾套著金環的箭（鑰匙箭）。【實測】
**倫理等級**　🟢 一般。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| 0 | 盤面 | 鑰匙箭、閘門 | 同一格：金環消失、箭轉橘，遠處的灰色閘門（白橫線）換成淡灰空框。沒有鑰匙飛過去、沒有粒子 | 【實測】[GPT · L12Gate.mp4](AmazeGo檢測/run_gpt/videos/L12Gate.mp4)；Neon [39_L12_gold_gate_open.mp4](AmazeGo檢測/run_gemini/videos/39_L12_gold_gate_open.mp4) |
| 0～136 | 盤面 | 鑰匙箭 | 仍在原位 | 【實測】GPT |
| +150～401 | 盤面 | 鑰匙箭 | 開始滑出，+401 ms 完全離開 | 【實測】GPT |
| +185～284 | HUD 下 | 單次教學條 | 「Clear the gold arrow to open the gates.」淡出（Neon 量約 233 ms） | 【實測】兩邊 |
| 多閘 | 盤面 | 2～3 道閘 | 第 25 關一把鑰匙開兩道閘，同一格同時變空框；每日挑戰一把開三道 | 【實測】GPT `report.md` 第 20、54 行 |
| 【建議】 | 盤面 | 閘門 | 保留「同一格就開」的即時性，另加 150～200 ms 的金色描邊閃一下，或從鑰匙到閘門畫一條 200 ms 的淡金線，讓遠處的閘門被看見 | 【建議】 |

**常見做壞的樣子**　【建議】① 閘門遠在畫面外，開了玩家也不知道。② 等鑰匙箭飛完才開閘，玩家以為沒效。
**可對照的既有卡**　A1（一個操作帶出遠端變化）、C6（新元素單次教學）。

### AG5 過關：格點波紋 → 結算 → 彩帶 → 回首頁

**觸發**　最後一支箭被點中。【實測】
**倫理等級**　🟢 一般。
**分鏡時間軸**　0 ms＝最後一支箭轉橘（Neon 第 3 關，17 ms 錄影）。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| +28～176 | 盤面 | 格點 | 中央格點亮橘，向外擴散；末箭同時在飛 | 【實測】[Neon · 11_L03_combo_clear.mp4](AmazeGo檢測/run_gemini/videos/11_L03_combo_clear.mp4)；GPT [L02Win.mp4](AmazeGo檢測/run_gpt/videos/L02Win.mp4) |
| +202～394 | HUD | 黑色 HUD、工具列 | 原位淡出（約 192 ms） | 【實測】Neon；[fx05_win_phase1_sheet.png](AmazeGo檢測/run_gemini/shots/fx05_win_phase1_sheet.png) |
| +443～481 | 盤面 | 最後一支箭 | 離開畫面 | 【實測】Neon |
| +643～1,360 | 結算 | 鼓勵詞、三個資料膠囊 | 鼓勵詞淡入；耗時、剩心、箭數三個膠囊的數字往上累加（最長約 717 ms） | 【實測】Neon；GPT 讀到 0:44→1:10→1:32→2:08 |
| +808～約 2,800 | 結算之上 | 彩帶 | 兩側下角往中央上方噴短條紙片（黑、橘、金、綠、紅），翻轉後落下，越過文字；GPT 單格數到約 65 片、Neon 約 80 片 | 【實測】兩邊 |
| +3,016 | 結算 | 文字與膠囊 | 淡出，接約 440 ms 空白 | 【實測】Neon |
| +3,860 | 首頁 | 首頁 | 淡入回首頁 | 【實測】Neon |
| +4,177～4,419 | 首頁 | 關號 | 整組數字在固定字窗往下翻成新關號（GPT 量 16→17 約 317 ms 穩定） | 【實測】Neon；GPT [L16Run.mp4](AmazeGo檢測/run_gpt/videos/L16Run.mp4) |
| +4,760 | 首頁 | Play | 可以按 | 【實測】Neon |
| 插頁 | 全螢幕 | 廣告 | 有插頁的關，約 +3,750 ms 改切插頁 | 【實測】Neon |
| 【建議】 | — | — | 從最後一手到可按下一關控制在 3～5 秒；彩帶 1.5～2 秒、60～80 片，雙側對噴；結算數字滾動 ≤700 ms | 【建議】 |

**音效**　【APK】`win.wav` 1,455 ms；`ConfettiOverlay`。
**常見做壞的樣子**　【建議】① 末箭還沒出界就切結算，玩家沒看到最後一手。② 彩帶蓋住結算數字整整 2 秒。③ 回首頁後關號直接換字，看不出「進到下一關」。
**可對照的既有卡**　A3、C4。

### AG6 提示鈕充能與目標脈動

**觸發**　① 開局或成功點箭後，充能條重新開始；② 充能滿時按 Hint。【實測】
**倫理等級**　🟢 一般。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| 0～10,000 | 工具列 | Hint 鈕 | 灰底；左側棕橘細條由左往右等速填滿 10.0 秒 | 【實測】[Neon · 09_L03_enter_idle.mp4](AmazeGo檢測/run_gemini/videos/09_L03_enter_idle.mp4) |
| 10,000 | 工具列 | Hint 鈕 | 一格切成亮橘外框、橘燈泡與次數底色，`Hint` 字仍是白色（不淡入）；接著一道淡白光橫掃按鈕 | 【實測】同上；[fx06_hint_ready_sheet.png](AmazeGo檢測/run_gemini/shots/fx06_hint_ready_sheet.png)；【主持人核對】[hint_reset.png](AmazeGo檢測/host_verify/hint_reset.png) |
| 點箭 | 工具列 | Hint 鈕 | 成功點箭的同一格，鈕回灰、細條歸零重算 | 【主持人核對】[hint_reset.png](AmazeGo檢測/host_verify/hint_reset.png)（0.897 s 亮橘 → 0.997 s 灰） |
| 按 Hint | 盤面、工具列 | 目標箭、次數 | 次數 −1；一支現在可走的箭轉亮橘、加粗、帶柔光暈，約 680 ms 一週期脈動，直到被點 | 【實測】[Neon · 10_L03_hint.mp4](AmazeGo檢測/run_gemini/videos/10_L03_hint.mp4)；GPT [L02HintIdle.mp4](AmazeGo檢測/run_gpt/videos/L02HintIdle.mp4) |
| 用完 | 工具列 | Hint 鈕 | 5 次免費用完後改成影片圖示；之後充能滿變成實心橘底、黑色攝影機與黑字，並有淺橘光橫掃 | 【實測】GPT [L18Fit.mp4](AmazeGo檢測/run_gpt/videos/L18Fit.mp4)、[L23Run.mp4](AmazeGo檢測/run_gpt/videos/L23Run.mp4)（13.983 s 灰 → 14.016 s 亮橘） |
| 停手 | 盤面 | — | GPT 關內停手約 18 秒、Neon 約 16 秒都沒有自動指路 | 【實測】GPT [L10Idle.mp4](AmazeGo檢測/run_gpt/videos/L10Idle.mp4)；Neon [09_L03_enter_idle.mp4](AmazeGo檢測/run_gemini/videos/09_L03_enter_idle.mp4)（1.5～17.5 s） |
| 【建議】 | 工具列 | Hint 鈕 | 充能滿時加一次 150 ms 的 1.0→1.06→1.0 彈跳，讓卡住的玩家注意到；脈動 600～800 ms 一週期 | 【建議】 |

**音效**　【APK】`hint.wav` 800 ms。
**可對照的既有卡**　B5、X18。

### AG7 失敗面板與補命飛心

**觸發**　心數歸零。【實測】
**倫理等級**　🟢 一般（三個選項同時可按，沒有倒數）。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| 剩 1 心時 | HUD | 第 1 顆心 | 只有這顆心外圈有柔和紅色圓形脈動光暈（直徑約 32 px）；沒有常駐全螢幕紅邊、沒有警告字，不干擾密集盤面 | 【實測】[Neon · 13_L05_clash_gameover.mp4](AmazeGo檢測/run_gemini/videos/13_L05_clash_gameover.mp4)；GPT 也記錄剩 1 心沒有文字覆蓋盤面 |
| 0 | 彈窗 | Continue? 白卡、暗幕 | 同一格出現；底盤約暗六成。白卡上已有已清箭數（例如 1/17）、Add More Lives、Skip this level、Restart | 【實測】[GPT · L11Lose.mp4](AmazeGo檢測/run_gpt/videos/L11Lose.mp4) |
| +50～385 | 彈窗 | 三顆心 | 由左到右在各自位置由小長大（Neon 量每顆相隔約 118 ms） | 【實測】兩邊 |
| 背景 | 盤面 | 最後一顆心 | 仍在暗幕後碎裂；紅暈短暫透出 | 【實測】GPT |
| 補命 0 | 彈窗→HUD | 三顆飛行心 | 看完廣告回來，三顆心離開白卡 | 【實測】[GPT · L11Refill.mp4](AmazeGo檢測/run_gpt/videos/L11Refill.mp4) |
| +30～514 | 彈窗之上 | 飛行心 | 沿左上斜線飛向 HUD，先快後慢；三顆間距由約 63 px 縮到 32 px；+431 ms 接近 HUD 開始淡，+514 ms 消失 | 【實測】同上 |
| +596、694、795 | HUD | 三個心槽 | 由左到右每隔約 100 ms 依序亮起 | 【實測】同上 |
| 【建議】 | — | — | 飛行 400～500 ms easeOutCubic；三顆錯開 0～40 ms 起飛；抵達後心槽依序亮起，每顆間隔 80～120 ms | 【建議】 |

**讓位規則**　【實測】補命後回到同一盤，已清的箭與紅痕都保留。
**音效**　【APK】`lose.wav` 862 ms。
**可對照的既有卡**　B1、B3、F2。

### AG8 進關鏡頭、HUD 揭露與取景鈕

**觸發**　① 首頁按 Play；② 大盤按取景鈕；③ 每日挑戰按 Play。【實測】
**倫理等級**　🟢 一般。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| 0～282 | 全畫面 | 首頁、盤面 | 首頁交叉淡出；縮小（約 0.65 倍）的盤面與底部工具列淡入 | 【實測】[Neon · 35_L11_hard_enter.mp4](AmazeGo檢測/run_gemini/videos/35_L11_hard_enter.mp4) |
| +282～1,520 | 盤面 | 盤面 | 平滑放大到正常大小（約 1.24 秒） | 【實測】同上 |
| +1,541～1,858 | HUD | 黑色 HUD | 由上方下滑約 10～14 px 並淡入；心槽先是空的 | 【實測】同上 |
| +1,942～2,342 | HUD | 三顆心 | 由左到右依序亮起，每顆相隔約 116 ms | 【實測】同上 |
| 取景 0 | 盤面 | 盤面 | 大盤（左右箭線伸出畫面）一格就縮到完整可見；之後尺寸不變。第 18 關盤高 695→463 px。HUD 與工具列不動 | 【主持人核對】[fit_neon.png](AmazeGo檢測/host_verify/fit_neon.png)；GPT [L18Fit.mp4](AmazeGo檢測/run_gpt/videos/L18Fit.mp4) |
| 每日挑戰 | 盤面、HUD | 盤面 | 月曆淡走 → +118 ms 全盤出現 → +712～1,664 ms 以中心放大約 2 倍（先慢、中快、後慢）→ +1,747 ms 起 HUD 淡入 → +2,255 ms 三心可辨 | 【實測】[GPT · ChallengePlay.mp4](AmazeGo檢測/run_gpt/videos/ChallengePlay.mp4) |
| 【建議】 | 盤面 | 取景 | 取景加 150～250 ms easeOutCubic 的縮放，否則玩家會以為換了一盤；進關放大 1.0～1.3 秒，期間計時已開始的話要等 HUD 出現才計時 | 【建議】 |

**Neon 原文更正**　Neon 寫取景是「先縮到 0.75 倍，再用 830 ms 放大」；主持人逐格量測箭線範圍，切換後每格都是 x86～453、y425～887，沒有後續放大，採 GPT 的「一格瞬切」。
**可對照的既有卡**　X19、C2。

### AG9 每日挑戰完成：日期留勾、綠圓飛進月進度

**觸發**　每日挑戰過關，關掉插頁回到月曆。【實測】
**倫理等級**　🟢 一般。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| 0 | 月曆 | 日期綠圓 | 複製一個綠圓，開始和原日期錯開 | 【實測】[GPT · DailyReturn.mp4](AmazeGo檢測/run_gpt/videos/DailyReturn.mp4) |
| +168 | 月曆 | 日期 | 原日期露出白勾，之後一直保留 | 【實測】同上 |
| +317～784 | 月曆之上 | 飛行綠圓（約 45 px） | 從日期 (270,414) 飛向月進度條 (93,310)，先陡後平，接近終點減速；越過星期列 | 【實測】同上 |
| +784 | 月進度條 | 飛行綠圓 | 併入月條開頭並淡去，數字仍是 0 | 【實測】同上 |
| +935 | 月進度條 | 數字 | 0→1（先到才加） | 【實測】同上 |
| 【建議】 | — | — | 飛行 450～550 ms，弧線 easeInOutCubic；抵達後再加數字，間隔 100～150 ms | 【建議】 |

**可對照的既有卡**　E2、A1（先到再加）。

### AG10 Rush：扣秒、換盤、低時間警示

**觸發**　Rush 模式中撞錯、清盤或時間快到。【實測】
**倫理等級**　🟢 一般。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| 撞錯 0 | HUD | 倒數 | 同一格少 4 秒（0:18→0:14、0:13→0:09、0:09→0:05）；被撞的箭照樣變紅 | 【主持人核對】[rush_neon58_hud.png](AmazeGo檢測/host_verify/rush_neon58_hud.png)，[Neon · 58_rush_board1_clear.mp4](AmazeGo檢測/run_gemini/videos/58_rush_board1_clear.mp4) 1.35～2.50 s |
| 低時間 | HUD | 時間字、進度條 | 0:13 仍是白字橘條；扣到 0:09 的那一格同時變成紅字紅條。門檻推測約 10 秒，0:10 那一格沒有錄到 | 【主持人核對】同上（2.05 s → 2.10 s） |
| 每支箭 | HUD | 分數 | 數字整組上翻；單支約 +1，連擊中約 +2 | 【主持人核對】[rush_gpt_clear1.png](AmazeGo檢測/host_verify/rush_gpt_clear1.png) |
| 清盤 0～約 500 | 盤面 | — | 最後一支箭出界後空盤約半秒，沒有彩帶或結算 | 【實測】[GPT · RushClear1.mp4](AmazeGo檢測/run_gpt/videos/RushClear1.mp4) |
| 清盤約 +534 | 盤面、HUD | 新盤、Boards、倒數 | 新盤出現，Boards +1，倒數 +3 秒（1:21→1:24） | 【實測】同上 |
| 清盤約 +584～683 | HUD | 分數 | 整組上翻 +15（24→39） | 【實測】同上；【主持人核對】 |
| 時間到 | 彈窗 | Time's up! 白卡 | Score／Boards／Best；+30 seconds 看廣告鈕；Close | 【實測】[GPT · RushResult.mp4](AmazeGo檢測/run_gpt/videos/RushResult.mp4) |
| 【建議】 | HUD | 扣秒 | 扣秒時在倒數旁浮一個「−4」紅字（300～400 ms 上浮淡出），比只跳數字更容易看懂 | 【建議】 |

**Neon 原文更正**　Neon 寫每次扣 5 秒；主持人以 50 ms 間距抽格，三次都是 −4 秒。
**可對照的既有卡**　X16。

### AG11 局外：獎章頁、評分白卡、首頁背景

**觸發**　Perfect Play 門檻、評分邀請、首頁閒置。【實測】
**倫理等級**　🟢 一般；評分邀請見 F4。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| 獎章 0～283 | 全螢幕 | Perfect Play 獎章頁 | 普通結算與彩帶結束（或插頁關掉）後，暖白全螢幕頁原位淡入：六角徽章、粗描邊數字（10、25）、New Unlock!、說明、Continue；沒有第二次彩帶 | 【實測】[GPT · L10Run.mp4](AmazeGo檢測/run_gpt/videos/L10Run.mp4)、[L26AdClose.mp4](AmazeGo檢測/run_gpt/videos/L26AdClose.mp4)（約 251 ms） |
| 獎章退場 | 全螢幕 | 獎章頁→首頁 | 按 Continue 後約 283～285 ms 原位淡成首頁 | 【實測】[GPT · L26Perfect.mp4](AmazeGo檢測/run_gpt/videos/L26Perfect.mp4) |
| 評分進場 | 彈窗 | 白卡、遮罩 | 約 130 ms 淡入；五顆星同時在位 | 【實測】GPT fx_spec 第 12 項（第 25 關） |
| 評分退場 | 彈窗 | 白卡、遮罩 | 按 Close 約 100～150 ms 原位淡出 | 【實測】[GPT · L07Rate.mp4](AmazeGo檢測/run_gpt/videos/L07Rate.mp4)；Neon 約 150 ms |
| 常駐 | 首頁背景 | 淡色裝飾箭 | 緩慢往上漂（GPT 量約 29 px/s，Neon 約 8～10 px/s），被白卡遮住 | 【實測】兩邊 |
| 常駐 | 設定頁 | 去廣告卡 | 約 1.8 秒一週期的 30° 白色掃光（掃 600 ms、停 1.2 秒） | 【實測】Neon [34_settings_view.mp4](AmazeGo檢測/run_gemini/videos/34_settings_view.mp4) |
| 【建議】 | — | — | 局外頁面用 150～300 ms 原位淡入淡出，不加位移；獎章類全螢幕頁的主按鈕在淡入完成時就可按 | 【建議】 |

**可對照的既有卡**　C3、F4、F5。

---

<a id="part-5-yarn"></a>

## 第五部分　《拆毛線》H5 排序益智的操作、機關與介面演出分鏡（YN1～YN16）

**來源**　【實測】《拆毛線》（玩星派對 H5，Cocos 3.8.5，設定頁版本 `ver.t4.0.40192.res.40192`）。2026 年 12 月 4 日由兩個代理在瀏覽器實玩：Neon 第 1～21 關、GPT 第 1～30 關。畫面 402 × 874 CSS 像素，左上為原點；錄下的影片也是這個尺寸。
- 逐項原文：[Neon · fx_spec.md](拆毛線檢測/run_gemini/fx_spec.md)（18 項）、[GPT · fx_spec.md](拆毛線檢測/run_gpt/fx_spec.md)（21 項）。
- 影片是瀏覽器畫面串流，多數段落約 17 ms 一格。GPT 第 29～30 關有兩段影格空檔 84～116 ms（`boardL30.mp4`、`iceguide30.mp4`），本部分沒有引用它們的毫秒數。每段影片的最後一格會多停約 0.4 秒，那是停止錄影補的結束點。
- 主持人抽格核對的圖放在 [host/shots](拆毛線檢測/host/shots/)，以「核對 · 檔名」標示。

**限制**　沒有錄音，也沒有震動。聲音只有【主控台】印出的事件名稱與時間戳，證明事件有送出，不證明聽起來如何。平台共用畫面（`VICTORY!`／`FAILED!` 結算、連勝挑戰）不在內，只當轉場的時間端點。

**這一部分和前兩部分的差別**　這是內部產品的現況，不是標竿。標題寫「反例」的卡，分鏡表記的是實測到的樣子，「常見做壞的樣子」的第一條就是它；要移植的是【建議】列。

**讀法**　同第三、四部分：來源欄寫【實測】【主控台】【主持人核對】；為了移植補的值另起一列，時間欄寫【建議】。兩個代理的 0 ms 取法不同時，分開寫、不相減。

### YN1 點小人進暫存格：光環、弧跳、後排解放、接線

**觸發**　點一名已解放（有臉和四肢）的小人。【實測】
**倫理等級**　🟢 一般。
**分鏡時間軸**　0 ms＝點擊（Neon 第 1 關教學第二步，片內 0.310 s）。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| +45 | 教學層 | 說明框、白手套 | 收起 | 【實測】[Neon · v09_lv1_tut_step2.mp4](拆毛線檢測/run_gemini/videos/v09_lv1_tut_step2.mp4) |
| +95 | 盤面 | 原格 | 青白光環出現（全遊戲共用的觸點光圈，約 0.5 秒淡掉） | 【實測】同上；[fx_v09_jump.png](拆毛線檢測/run_gemini/shots/fx_v09_jump.png) |
| +245 | 盤面 | 被點的小人、正後方的毛線團 | 小人起跳；同一格，後排毛線團開始長出五官與四肢，約 +295 ms 長完 | 【實測】同上 |
| +362 | 盤面 | 小人 | 弧頂。路徑 (145, 490) → (88, 395)，高拱的拋物線，頂點比暫存格中心高約 55 px | 【實測】[fx_v09_jump_trail.png](拆毛線檢測/run_gemini/shots/fx_v09_jump_trail.png) |
| +495 | 暫存格 | 小人 | 落在最左邊的空格 | 【實測】同上；【主持人核對】[sk_jump.png](拆毛線檢測/host/shots/sk_jump.png)（起跳、弧頂、落定與 Neon 相差都在一格 33 ms 內） |
| +529 | 暫存格 | 格下百分比 | 顯示 0% 與空的進度條 | 【實測】同上 |
| +562～612 | 織布 → 暫存格 | 同色毛線 | 從某一欄最下面那塊同色織布射出，+612 ms 接上小人 | 【實測】同上 |
| +695 | 暫存格 | 百分比 | 讀到 1% | 【實測】同上 |
| 【建議】 | 盤面 | 移動物 | 光環在 100 ms 內出現；跳躍 250 ms，上升 easeOutQuad、下落 easeInQuad，弧高約 0.4 個格距；後排解放和起跳同一格開始，讓玩家把「拿走前面」和「後面可以動了」連在一起 | 【建議】 |

**音效／震動**　【主控台】`enter`（點擊）→ `fall`（+466 ms）→ `merge`（+598 ms，接線）。
**讓位規則**　【實測】跳躍與拉線都不鎖輸入，可以馬上點下一個小人。[Neon · v10_lv1_chain.mp4](拆毛線檢測/run_gemini/videos/v10_lv1_chain.mp4)
**常見做壞的樣子**　【建議】① 小人直線平移進格，看不出是「跳」。② 等落定後後排才解放，連點時要多等一拍。③ 落定和接線之間空太久，玩家以為沒配到。
**可對照的既有卡**　A1。

### YN2 誤點還不能動的毛線團（反例：和有效點擊長得一樣）

**觸發**　點還沒解放的毛線團。【實測】
**倫理等級**　🟢 一般。
**分鏡時間軸**　0 ms＝操作標記（GPT 第 2 關，片內 0.151 s）。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| +79 | 盤面 | 被點的格 | 出現青白亮點，和有效點擊是同一個觸點光圈 | 【實測】[GPT · mistake2.mp4](拆毛線檢測/run_gpt/videos/mistake2.mp4) |
| +196 | 盤面 | 光圈 | 外圈變寬 | 【實測】同上 |
| 約 +630～700 | 盤面 | 光圈 | 淡掉，GPT 約 +696 ms 基本回復。Neon 第 2 關是另一段影片（以它自己的操作標記為 0）：+84 ms 出現、+117～467 ms 外擴、+634 ms 完全消失，也就是光圈**存續約 550 ms**；教學情境那次 +93 ms 出現、+593 ms 消退，存續約 500 ms | 【實測】[Neon · v15_error_freeplay.mp4](拆毛線檢測/run_gemini/videos/v15_error_freeplay.mp4)、[fx_v15_error.png](拆毛線檢測/run_gemini/shots/fx_v15_error.png) |
| 全程 | 盤面 | 毛線團、鄰近小人 | 毛線團不位移、不變色、不搖晃；沒有紅叉、沒有扣減數字；旁邊的小人沒有反應 | 【實測】兩邊一致 |
| 【建議】 | 盤面 | 毛線團 | 不出觸點光圈，改成毛線團左右搖 2 次（±4 px，共 240 ms，easeInOutSine），上方浮一個小鎖或「還不能動」圖示 300 ms 後淡掉；擋在它前面的那個小人同時閃一下外框，告訴玩家要先拿誰 | 【建議】 |

**音效／震動**　【主控台】`click_mistake`。
**讓位規則**　【實測】不扣任何資源，也不擋下一次點擊。
**常見做壞的樣子**　【實測】① 誤點和有效點擊用同一個光圈：關掉聲音後，玩家分不出是「點錯」還是「遊戲沒反應」。【建議】② 反過來用紅色大叉加震屏，對一個不扣資源的錯誤太重。
**可對照的既有卡**　A4、A6。

### YN3 拉線變身、100% 收集與金色星粒

**觸發**　小人在暫存格接上同色織布的線。【實測】
**倫理等級**　🟢 一般。
**分鏡時間軸**　0 ms＝首次看到 100% 的那一格（Neon 第 1 關，片內 3.648 s）。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| 拉線期間 | 織布 → 暫存格 | 毛線、小人、百分比 | 線的一端貼著小人，另一端跟著正在拆的位置移動，線身在斜直與弧形之間擺動；格下整數百分比逐次增加、綠條由左往右；小人依進度換造型：0% 方形 → 約 33% 連帽 → 約 49～67% 熊耳 → 100% 坐姿熊 | 【實測】[Neon · v11_lv1_clear.mp4](拆毛線檢測/run_gemini/videos/v11_lv1_clear.mp4)；[GPT · tutorial2.mp4](拆毛線檢測/run_gpt/videos/tutorial2.mp4) |
| 0～+400 | 暫存格 | 坐姿熊 | 停在原地 400 ms | 【實測】[fx_v11_clear.png](拆毛線檢測/run_gemini/shots/fx_v11_clear.png) |
| +400～517 | 暫存格 | 坐姿熊 | 往上升約 30 px；熊在高點時，下方的格子中心出現黃色光核 | 【實測】同上 |
| +650 | 暫存格 | 熊 | 縮小消失，格心只剩金色亮團；`100%` 還在 | 【實測】同上 |
| +783 | 暫存格 | 星粒、百分比條 | 爆出 6～10 枚金色四芒星，同一格清掉百分比條，格子空出來。星粒一律金色，不跟毛線顏色 | 【實測】同上 |
| 多人 | 暫存格 | 數名小人 | 連點時幾名小人同時拉線、各自收集，不排隊；畫面上沒有連擊字樣或計數（音高沒聽，待確認） | 【實測】[GPT · normal1.mp4](拆毛線檢測/run_gpt/videos/normal1.mp4)、[Neon · v19_lv2_combo.mp4](拆毛線檢測/run_gemini/videos/v19_lv2_combo.mp4) |
| 【建議】 | 暫存格 | 收集演出 | 保留「停一拍 → 上升 → 縮成光團 → 星粒」四段，總長控制在 0.8 秒內；星粒可以混 30% 毛線本色，讓玩家知道收掉的是哪個顏色 | 【建議】 |

**音效／震動**　【主控台】接線 `merge`、收集 `yarn_collect`。連收時重複送同一個事件名，沒有分階。
**讓位規則**　【實測】收集演出期間仍可以點下一名小人；+783 ms 星粒出現的那一格百分比條清掉，畫面上看起來空了。格位實際從哪一格起可以再放人沒有測，待驗證。
**常見做壞的樣子**　【建議】① 100% 的同一格就消失，玩家來不及看到完成的樣子。② 收集演出排隊播，連收三隻要等三倍時間。
**可對照的既有卡**　A1、A2、A3。

### YN4 局內「恭喜通關」的進場與退場

**觸發**　最後一名小人收集完成。【實測】
**倫理等級**　🟢 一般。
**分鏡時間軸**　進場的 0 ms＝盤面開始壓暗的那一格（Neon 第 1 關，片內 4.565 s；距最後一隻首見 100% 是 +917 ms）。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| 0 | 全螢幕 | 暗幕、緞帶 | 盤面壓暗，中央出現一條很窄的紫色緞帶 | 【實測】[Neon · v11_lv1_clear.mp4](拆毛線檢測/run_gemini/videos/v11_lv1_clear.mp4)、[fx_v11_clear.png](拆毛線檢測/run_gemini/shots/fx_v11_clear.png) |
| +133 | 全螢幕 | 緞帶、吉祥物、氣球 | 緞帶展到全寬、出現黃色「恭喜通關」；吉祥物、氣球與上方聚光淡入 | 【實測】同上。GPT 第 2 關：壓暗後 +33 ms 吉祥物浮現、+167 ms 緞帶全寬（[GPT · clear2.mp4](拆毛線檢測/run_gpt/videos/clear2.mp4)，見 GPT fx_spec 第 5 項） |
| +250～1,433 | 全螢幕 | 紙花 | 約 25～40 片五色紙花從上方中央往兩側散開、落下 | 【實測】同上 |
| 之後 | 全螢幕 | — | 畫面停住等玩家點；沒有「點擊繼續」之類的字。第 1～30 關都是同一版 | 【實測】[Neon · s116_lv15_congrats.png](拆毛線檢測/run_gemini/shots/s116_lv15_congrats.png)、[GPT · clearL30.png](拆毛線檢測/run_gpt/shots/clearL30.png) |
| 退場 0 | — | — | 以下以點擊為 0 ms | 【實測】[Neon · v12_lv1_victory.mp4](拆毛線檢測/run_gemini/videos/v12_lv1_victory.mp4) |
| +86 | 全螢幕 | 背景 | 轉成全黑，吉祥物與緞帶還在 | 【實測】同上；GPT 第 1 關 +131 ms（[GPT · victory1.mp4](拆毛線檢測/run_gpt/videos/victory1.mp4)） |
| +252～369 | 全螢幕 | 吉祥物、緞帶 | 急速縮小，+369 ms 消失（GPT +331 ms 已消失） | 【實測】同上 |
| +786 | — | 平台結算頁 | 平台 `VICTORY!` 浮現（公版，只當端點；GPT +781 ms） | 【實測】同上 |
| 【建議】 | 全螢幕 | 繼續提示 | 進場收定後 600 ms，底部淡入「點任意處繼續」，之後每 1.6 秒呼吸一次；3 套以上的吉祥物動作與祝賀詞輪替，圖畫關改秀完成的圖 | 【建議】 |

**音效／震動**　【主控台】`success`，和進場那一格相差 43 ms（Neon）。
**讓位規則**　【實測】進場期間沒有測到能不能提早點掉；退場到平台頁約 0.8 秒。
**常見做壞的樣子**　【實測】① 要玩家點才會走，卻沒有任何提示。② 每一關、連特殊關都同一版。
**可對照的既有卡**　C4、F5。

### YN5 花束飛向計數：先到再加

**觸發**　戴花環的小人收集完成。【實測】
**倫理等級**　🟢 一般。
**分鏡時間軸**　0 ms＝花束第一次可以單獨辨認的那一格（Neon 第 3 關，片內 3.916 s）。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| 0～+117 | 暫存格 | 三色花束 | 在原格浮現，疊在金色星粒前面，幾乎不動 | 【實測】[Neon · v25_lv3_flower_collect.mp4](拆毛線檢測/run_gemini/videos/v25_lv3_flower_collect.mp4)、[fx_v25_flower_fine.png](拆毛線檢測/run_gemini/shots/fx_v25_flower_fine.png) |
| +150～167 | 暫存格 → HUD | 花束 | 起飛（Neon +150 ms；主持人重抽 +167 ms） | 【實測】同上；【主持人核對】[sk_flower.png](拆毛線檢測/host/shots/sk_flower.png) |
| +433～467 | HUD 左上 | 花束 | 抵達花朵圖示。路徑 (145, 395) → (28, 128)，柔和的弧線，先慢後快、末段收；接近終點時縮小。**這時數字還是 0** | 【實測】[fx_v25_flower_trail.png](拆毛線檢測/run_gemini/shots/fx_v25_flower_trail.png)；【主持人核對】[sk_flower2.png](拆毛線檢測/host/shots/sk_flower2.png) |
| +517～550 | HUD 左上 | 花朵計數 | 0 → 1，直接換字、不捲動（Neon 記 +517 ms；主持人重抽約 +550 ms） | 【主持人核對】同上 |
| 另一組樣本 | — | — | GPT 第 14 關（40 ms 取樣）：(256, 377) → (27, 129)，+200 ms 離格、+550 ms 與圖示重合且數字仍是 0、+600 ms 讀到 1 | 【實測】[GPT · flowerL14.mp4](拆毛線檢測/run_gpt/videos/flowerL14.mp4)、[flower14counter.png](拆毛線檢測/run_gpt/shots/flower14counter.png) |
| 【建議】 | HUD | 計數圖示 | 花束抵達的那一格，圖示放大到 1.2 倍再回 1.0（150 ms），數字同時換；補一聲短而清脆的入帳音 | 【建議】 |

**音效／震動**　【主控台】只有收集的 `yarn_collect`，花束抵達沒有專屬事件。
**讓位規則**　【實測】飛行不鎖輸入；沒有拖尾。
**常見做壞的樣子**　【建議】① 數字在小人消失時就先跳，花束後到。② 抵達時圖示和數字都沒有反應，玩家沒注意到左上角變了。
**可對照的既有卡**　A1、X6、E3；Royal Match 的收集飛行見 RM 各卡，Amaze Go 的日曆入帳見 AG9。

### YN6 剩 1 格、滿格失敗面板與放棄（反例：沒有警示、判定太快）

**觸發**　暫存格全滿而且沒有任何一名能拉到線。【實測】
**倫理等級**　🟡 謹慎（面板只有付費主按鈕與右上小叉）。
**分鏡時間軸**　0 ms＝點下最後一名小人（Neon 第 8 關，片內 0.305 s）。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| 點擊前 | 暫存格 | 最後一個空格 | 5 格滿了 4 格時，空格維持平常的米色，沒有脈動、沒有文字、沒有提示哪個顏色還配得到 | 【實測】[fx_v36_lastslot.png](拆毛線檢測/run_gemini/shots/fx_v36_lastslot.png)；【主持人核對】[sk_fail.png](拆毛線檢測/host/shots/sk_fail.png)、[vn_red5.png](拆毛線檢測/host/shots/vn_red5.png)（GPT 第 5 關 6 格滿 5 格，也是米色） |
| +479 | 暫存格 | 小人 | 落在最後一格 | 【實測】[Neon · v39_lv8_fail_trigger.mp4](拆毛線檢測/run_gemini/videos/v39_lv8_fail_trigger.mp4)、[fx_v39_fail.png](拆毛線檢測/run_gemini/shots/fx_v39_fail.png) |
| +529 | 全螢幕 | 暗幕、面板 | 暗幕出現，面板以約 30% 大小冒出。距落定只有約 50 ms | 【實測】同上；【主持人核對】sk_fail.png |
| +662 | 面板 | 整張面板 | 放大到約 108% | 【實測】同上 |
| +779 | 面板 | 整張面板 | 回到 100% 停住 | 【實測】同上。GPT 第 5 關：+566 ms 壓暗、+599 ms 面板、約 +849～882 ms 穩定（[GPT · fail5.mp4](拆毛線檢測/run_gpt/videos/fail5.mp4)） |
| +829～1,079 | 面板 | 綠色主按鈕 | 一道斜向掃光 | 【實測】同上 |
| 放棄 | 全螢幕 | 右上紅叉 | 點下後 +296 ms 一格切成黑場，接平台 `FAILED!`；沒有第二層確認（GPT：+127 ms 黑場、+227 ms 出現 FAILED） | 【實測】[Neon · v35_lv6_fail_giveup.mp4](拆毛線檢測/run_gemini/videos/v35_lv6_fail_giveup.mp4)、[GPT · decline5.mp4](拆毛線檢測/run_gpt/videos/decline5.mp4) |
| 【建議】 | 暫存格 | 最後一個空格 | 剩 1 格時空格外框改紅並以 1.2 秒為週期呼吸，上方出「剩 1 格」小字 1.5 秒；還配得到的織布顏色輕輕發亮。化解回到 2 格以上時給一句短鼓勵 | 【建議】 |
| 【建議】 | 全螢幕 | 失敗面板 | 最後一格落定後等 400 ms 再出面板，讓玩家看清楚為什麼輸；標題與按鈕用同一個動詞，寫明付費後是續命還是重開、本局收集物會怎樣；放棄做成和付費鈕同時可按的文字鈕 | 【建議】 |

**音效／震動**　【主控台】`fall` 之後 +3 ms 就送 `failure`（Neon 第 6 關的單次主控台樣本，和上表第 8 關的影像不是同一局）。GPT 的失敗樣本沒有可歸因的音效時間。
**讓位規則**　【實測】面板一出現就蓋住盤面，沒有測到能不能在彈出過程中點掉。
**常見做壞的樣子**　【實測】① 快輸之前沒有任何訊號。② 落定後 50 ms 就判輸，玩家還沒看清楚最後一格。③ 標題寫「繼續？」、按鈕寫「重玩」。④ 放棄只是一個右上角小叉。
**可對照的既有卡**　B2、B3、X11。

### YN7 暫停面板的彈出與子視窗疊層

**觸發**　點右上的暫停鈕。【實測】
**倫理等級**　🟢 一般。
**分鏡時間軸**　0 ms＝點擊。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| +39 | 全螢幕 | 暗幕 | 出現 | 【實測】[Neon · v16_pause_open.mp4](拆毛線檢測/run_gemini/videos/v16_pause_open.mp4)、[fx_v16_pause.png](拆毛線檢測/run_gemini/shots/fx_v16_pause.png) |
| +73 | 面板 | 整張面板（含頂端吉祥物、緞帶、四個選項） | 以約 40% 大小冒出，整張一起放大，元件之間沒有錯開 | 【實測】同上 |
| +139～189 | 面板 | 同上 | 超過到約 110% | 【實測】同上 |
| +256～323 | 面板 | 同上 | 回縮到約 98% | 【實測】同上 |
| +356 | 面板 | 同上 | 停在 100% | 【實測】同上。GPT 第 4 關抽格較疏：+147 ms 首見暗幕與完整面板、+214 ms 放到最大、+297 ms 縮回、+381 ms 穩定（[GPT · pause4.mp4](拆毛線檢測/run_gpt/videos/pause4.mp4)） |
| 關閉 | 面板 | 「繼續」鈕 | 點下後 +30 ms 面板還在，+113 ms 暗幕與面板都已消失（兩格之間 83 ms，看不出有沒有縮小過程） | 【實測】[GPT · resumeplay4.mp4](拆毛線檢測/run_gpt/videos/resumeplay4.mp4) |
| 子視窗 | 面板 | 「道具說明」 | 直接疊在暫停面板上，新吉祥物兩側露出下層的抱枕與 Z z | 【實測】[Neon · v17_prop_guide.mp4](拆毛線檢測/run_gemini/videos/v17_prop_guide.mp4)、[s016_prop_guide.png](拆毛線檢測/run_gemini/shots/s016_prop_guide.png) |
| 【建議】 | 面板 | 彈出 | 40% → 108% → 100%，總長 300～350 ms；關閉用 120～150 ms 縮到 90% 並淡出。開子視窗時先把上一層收掉或整層隱藏，關閉後再還原 | 【建議】 |

**音效／震動**　沒有可對齊的專屬事件。
**讓位規則**　【實測】暫停時盤面在暗幕下仍看得到輪廓。
**常見做壞的樣子**　【實測】① 子視窗疊在母視窗上，下層的裝飾露出來。【建議】② 彈出超過 400 ms，急著暫停的人要等。
**可對照的既有卡**　F5；按鈕與彈窗的共通規格見 `ui-audio-spec.md`。

### YN8 新道具解鎖卡與兩步示範

**觸發**　進到道具解鎖的那一關（第 3、6、9 關）。【實測】
**倫理等級**　🟢 一般。
**分鏡時間軸**　0 ms＝卡片第一次出現的那一格。換算回操作：Neon 第 3 關這段影片以點前一關平台「下一關」的標記（片內 0.308 s）為起點，+914 ms 首見卡片（約 45%）、+1,064 ms 約 108%、+1,198 ms 收定。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| 0～約 284 | 全螢幕 | 解鎖卡 | 暗底上，卡片由約 45% 放大到 108% 再回 100% | 【實測】[Neon · v20_lv3_unlock_scissors.mp4](拆毛線檢測/run_gemini/videos/v20_lv3_unlock_scissors.mp4)、[fx_v20_unlock.png](拆毛線檢測/run_gemini/shots/fx_v20_unlock.png) |
| 常駐 | 解鎖卡 | 放射光、光點 | 金色放射光順時針慢轉；10～15 顆白色光點；底部寫「點擊任意區域關閉」 | 【實測】同上 |
| 關掉卡片後 | 全螢幕 | 暗幕、道具鈕 | 暗幕只打亮底欄那顆道具鈕（紅標免費 1 次），白手套指著它，上方藍框說明。**剪刀多一步**：卡片關掉後先沒有暗幕，手指引導玩家把一名配不到線的小人點進暫存格（停在 0%），之後才出這個暗幕（[Neon · v22_lv3_scissors_tut1.mp4](拆毛線檢測/run_gemini/videos/v22_lv3_scissors_tut1.mp4)）；連線器與毛線球是卡片關掉就直接出暗幕 | 【實測】[Neon · s021_lv3_scissors_tut2.png](拆毛線檢測/run_gemini/shots/s021_lv3_scissors_tut2.png) |
| 點道具鈕後 | 底欄 | 說明橫幅 | 剪刀與連線器：底欄換成藍框說明橫幅（右上有 × 可取消），白手套改指目標小人（剪刀指暫存格裡的那一名，連線器指盤面上指定的那一名）。毛線球沒有這一步，點鈕就生效（見 YN11）。以下是剪刀的樣本，GPT 片內：0.487 s 仍全暗、0.720 s 盤面恢復亮度、0.954 s 說明卡開始浮現、1.204 s 標題可讀（沒有點擊標記，不能換算延遲） | 【實測】[Neon · v23_lv3_scissors_select.mp4](拆毛線檢測/run_gemini/videos/v23_lv3_scissors_select.mp4)、[GPT · scissorsaction.mp4](拆毛線檢測/run_gpt/videos/scissorsaction.mp4) |
| 【建議】 | 教學層 | 說明文字 | 一步一句：亮道具鈕時只寫「先點這顆」，點了之後才換成「再點要用在誰身上」。紅標 1 改成寫「免費」的標章 | 【建議】 |

**音效／震動**　【主控台】解鎖卡出現沒有專屬事件，關閉時只有 `click`。
**讓位規則**　【實測】解鎖卡擋住盤面，點任意處才繼續；示範那一次不扣金幣。
**常見做壞的樣子**　【實測】① 說明文字寫的是第二步，玩家當下該做的是第一步；照文字去點盤面沒有反應（GPT 實際試了：點擊後暗幕與手套原地停到 3.5 秒，[GPT · scissorsuse.mp4](拆毛線檢測/run_gpt/videos/scissorsuse.mp4)）。② 解鎖是重要時刻，主控台卻沒記到專屬事件（關卡片時只有 `click`；沒有錄音，聽感待確認）。
**可對照的既有卡**　C6。

### YN9 剪刀：中央放大、開刃接線

**觸發**　剪刀啟用後，點暫存格裡的一名小人。【實測】
**倫理等級**　🟢 一般。
**分鏡時間軸**　0 ms＝點目標小人（Neon 第 3 關）。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| +119 | 畫面中央 | 剪刀 | 在織布與暫存格之間、約 (201, 285) 浮現一把小剪刀。它不是從道具鈕飛過來的 | 【實測】[Neon · v24_lv3_scissors_use.mp4](拆毛線檢測/run_gemini/videos/v24_lv3_scissors_use.mp4)、[fx_v24_scissors.png](拆毛線檢測/run_gemini/shots/fx_v24_scissors.png) |
| +252～536 | 畫面中央 | 剪刀 | 原地放大 | 【實測】同上 |
| +669 | 畫面中央、暫存格 | 剪刀、毛線 | 雙刃張開；同一格，三股同色線從不同織布同時接上小人 | 【實測】同上 |
| +819 | 畫面中央 | 剪刀、百分比 | 刀刃閉合，百分比讀到 2%；之後反覆開合 | 【實測】同上 |
| +1,519～1,652 | 畫面中央 | 剪刀 | 縮小，+1,652 ms 消失；線繼續收到滿 | 【實測】同上 |
| 另一組樣本 | — | — | GPT 也以點目標小人的操作標記為 0 ms：+309 ms 浮現、+876 ms 張開接線、+1,859 ms 消失。兩邊的零點定義相同，差別在標記後首見剪刀的延遲（Neon +119 ms、GPT +309 ms），原因未知；之後的段落間隔一致：浮現到開刃約 550～570 ms，開刃到消失約 980 ms | 【實測】[GPT · scissorscut.mp4](拆毛線檢測/run_gpt/videos/scissorscut.mp4) |
| 用完 | 底欄 | 剪刀鈕 | 免費次數用掉，鈕下改標 5000（金幣） | 【實測】兩邊一致 |
| 【建議】 | 畫面中央 | 剪刀 | 從道具鈕沿短弧線飛到中央再放大（200 ms），玩家才知道是哪顆鈕起的作用；刀刃閉合對準音效 | 【建議】 |

**音效／震動**　【主控台】`reward`（0）→ `merge` ×2（+118、+119 ms）→ `item_scissors`（+315 ms）→ `merge`（+318 ms）→ `item_scissors`（+631 ms）→ `yarn_collect`（約 +2,670 ms）。兩聲剪刀相隔 316 ms；沒有共用的時間基準，不能判定各對應哪一次閉合。
**讓位規則**　【實測】剪刀演出期間線照常拉；暫存格沒有小人時剪刀鈕反灰。
**常見做壞的樣子**　【建議】① 道具效果憑空出現，和按的那顆鈕沒有視覺連結。② 演出播完才開始生效。
**可對照的既有卡**　X4（救場道具）、C6。

### YN10 連線器：全盤露臉、盤面上移（含手套錯位的反例）

**觸發**　點底欄的連線器鈕，再點盤面上的一名小人。【實測】免費教學那次只接受指定的那一名（第 2 列第 1 欄的紅色小人）；一般使用時能選哪些、道具說明寫的「有特殊機關的不能選」實際排除哪些，都沒有驗證。
**倫理等級**　🟢 一般。
**分鏡時間軸**　啟用的 0 ms＝點連線器鈕（Neon 第 6 關）。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| +192 | 盤面 | 暗幕、所有毛線團 | 教學暗幕退掉；全盤還沒解放的毛線團一起長出五官四肢，白字「連線器道具使用中」短暫出現 | 【實測】[Neon · v33_lv6_connector_select.mp4](拆毛線檢測/run_gemini/videos/v33_lv6_connector_select.mp4)。GPT：+83 ms 暗幕退、+200 ms 後排露臉（[GPT · linker6.mp4](拆毛線檢測/run_gpt/videos/linker6.mp4)） |
| +392～592 | 盤面、底欄 | 棋盤、暫存列、織布、說明卡 | 底部說明卡浮上來，棋盤、暫存列與織布一起上移約 70 px 讓位；左上關號與右上暫停鈕不動 | 【實測】同上；GPT：+333 ms 開始上移、+567 ms 接近停定 |
| 同時 | 教學層 | 白手套 | **留在原本的螢幕座標**（y 約 539），盤面上移後變成指著下一列的小人；照著點沒有反應 | 【實測】[Neon · s050_hand.png](拆毛線檢測/run_gemini/shots/s050_hand.png)；[GPT · linktarget6.mp4](拆毛線檢測/run_gpt/videos/linktarget6.mp4)、[linktarget6fx.png](拆毛線檢測/run_gpt/shots/linktarget6fx.png) |
| 抽出 0 | — | — | 以下以點中目標小人為 0 ms | 【實測】[Neon · v34_lv6_connector_use.mp4](拆毛線檢測/run_gemini/videos/v34_lv6_connector_use.mp4)、[fx_v34_connector.png](拆毛線檢測/run_gemini/shots/fx_v34_connector.png) |
| +62 | 盤面、底欄 | 教學手指、原先受阻的小人、說明卡 | 手指消失；原先受阻、因連線器才露臉的小人一格內變回毛線團；說明卡開始下滑，盤面同步往下復位 | 【實測】同上 |
| +112～195 | 盤面、底欄 | 目標小人、說明卡 | +112 ms 目標身上出現觸點圈；+195 ms 說明卡淡出，連線器鈕改標 10000 | 【實測】同上 |
| +245～512 | 盤面 → 暫存格 | 目標小人 | +245 ms 盤面已經復位，目標這時才起跳；+379 ms 過弧頂，+512 ms 落進暫存格並顯示 0% | 【實測】同上。GPT 以「其他小人開始還原」為 0：+267 ms 離開原處、+533 ms 落定（[GPT · linkapply6.mp4](拆毛線檢測/run_gpt/videos/linkapply6.mp4)） |
| 用完 | 底欄 | 連線器鈕 | 改標 10000（金幣） | 【實測】兩邊一致 |
| 【建議】 | 教學層 | 白手套 | 手套掛在目標小人的節點底下，或每一格重算它的世界座標；任何會移動版面的教學都這樣做 | 【建議】 |

**音效／震動**　【主控台】`reward` → `enter`（+2 ms）→ `fall`（+466 ms）。連線器本身沒有專屬事件。
**讓位規則**　【實測】選擇模式下點到不能選的小人只出觸點光圈，模式不退出。
**常見做壞的樣子**　【實測】① 版面移動了，指示物沒跟著動（卡關等級的缺陷）。【建議】② 進選擇模式時盤面沒有任何變化，玩家不知道現在能點哪些。
**可對照的既有卡**　C6、X4。「全盤露臉」是進入選擇模式的好做法，可以直接借用。

### YN11 毛線球：金框與逐針滾動改色

**觸發**　點底欄的毛線球鈕。【實測】
**倫理等級**　🟢 一般。
**分鏡時間軸**　0 ms＝點擊（Neon 第 9 關）。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| +98 | 織布 | 外框 | 全部織布外圍出現細的金黃框，四邊有柔和的黃暈 | 【實測】[Neon · v42_lv9_yarnball_use.mp4](拆毛線檢測/run_gemini/videos/v42_lv9_yarnball_use.mp4)、[fx_v42_yarnball.png](拆毛線檢測/run_gemini/shots/fx_v42_yarnball.png)。GPT：+47 ms 已見黃框與第一針（[GPT · yarnball9.mp4](拆毛線檢測/run_gpt/videos/yarnball9.mp4)） |
| +148～881 | 織布 | 針目 | 在原本的針目位置逐針換色，像一道波由下往上、跨欄滾過去；織布的位置與長度不變。教學文字寫的是「前排織布」：兩邊都看到各欄最下排換色（Neon：紫／紫／藍綠 → 藍綠／粉／黃），Neon 另記中上層色塊也同步重排，GPT 只記到各欄下段 | 【實測】同上；GPT +164 ms 起從左往右鋪開，+864～947 ms 換完 |
| +931 | 織布 | 針目 | 停止 | 【實測】同上 |
| +1,114 | 織布 | 外框 | 金框消失（框存在約 1 秒；GPT +1,081 ms 消失） | 【實測】同上 |
| 用完 | 底欄 | 毛線球鈕 | 改標 10000（金幣）。沒有看到毛線球從道具鈕飛向織布 | 【實測】兩邊一致 |
| 【建議】 | 織布 | 改色 | 逐針滾波保留，總長 0.7～0.9 秒；換完時新顏色整塊閃一下白（80 ms），並讓暫存格裡同色的小人跳一下，告訴玩家「現在配得到了」 | 【建議】 |

**音效／震動**　【主控台】`click` → `reward` → `item_yarnbomb`。
**讓位規則**　【實測】有一欄織布清光之後，毛線球鈕反灰。
**常見做壞的樣子**　【建議】① 整塊一格換色，看不出是「重織」。② 改完之後不提示哪些小人因此配得到。
**可對照的既有卡**　X4、C6。

### YN12 水管：計數先減、空位後補

**觸發**　拿走管口前的小人。【實測】
**倫理等級**　🟢 一般。
**分鏡時間軸**　0 ms＝點管口前的小人（Neon 第 7 關）。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| +47 | 盤面 | 管身數字 | 3 → 2。這時前面的小人還沒起跳 | 【實測】[Neon · v38_lv7_pipe_spawn.mp4](拆毛線檢測/run_gemini/videos/v38_lv7_pipe_spawn.mp4)、[fx_v38_pipe.png](拆毛線檢測/run_gemini/shots/fx_v38_pipe.png)；【主持人核對】[v_pipe7.png](拆毛線檢測/host/shots/v_pipe7.png)（GPT `pipeout7.mp4`：點擊後 +47 ms 已變 2） |
| +313 | 盤面 | 前面的小人 | 離地（主持人重抽 GPT 影片約 +250 ms；GPT 自記 +263 ms） | 【實測】同上；【主持人核對】同上 |
| +530 | 盤面 | 新小人 | 從管口冒出來（GPT 影片約 +530 ms 到管口，GPT 自記 +580 ms 到位） | 【實測】同上；【主持人核對】同上 |
| +597 | 盤面 | 新小人 | 站穩（畫面狀態；這一格能不能點沒有測） | 【實測】同上 |
| 【建議】 | 盤面 | 管身數字 | 數字改在新小人冒出的那一格才減，並縮放一下（1 → 1.25 → 1，150 ms）；管口在送出前鼓一下當預告 | 【建議】 |

**音效／震動**　【主控台】`pipe_flow`，在 `fall` 之後 +11 ms。
**讓位規則**　【實測】管內小人的顏色事先看不到；送出來的小人可能戴花環。
**常見做壞的樣子**　【建議】① 數字和實際送出差半秒，玩家讀數字時會以為少了一隻。② 新小人直接出現在格子上，看不出是從管子來的。
**可對照的既有卡**　C6（新機關逐關開放）。

### YN13 問號顯色與暫存格開放（反例：一格瞬切、沒有專屬事件）

**觸發**　① 線軸問號（顏色隱藏的小人）前面的小人離開。② 織布問號輪到最下排。③ 進到暫存格增加的那一關。【實測】兩種問號首次出現的關（第 10、16 關）進關時都有說明窗與示範動畫；下面量的是實戰中的顯色。
**倫理等級**　🟢 一般。
**分鏡時間軸**　各自標示。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| 線軸問號 | 盤面 | 前排小人、後方問號 | 以點前排小人為 0：+249 ms 前排起跳，+282 ms 後方的問號在原格直接換成有顏色的小人，兩者只隔 33 ms；沒有翻面、沒有漸變、沒有粒子 | 【實測】[Neon · v44_lv10_mystery_reveal.mp4](拆毛線檢測/run_gemini/videos/v44_lv10_mystery_reveal.mp4)、[fx_v44_mystery.png](拆毛線檢測/run_gemini/shots/fx_v44_mystery.png)；GPT：+154 ms 還是問號、+254 ms 已是黃色小人（[GPT · reveal10.mp4](拆毛線檢測/run_gpt/videos/reveal10.mp4)） |
| 織布問號 | 織布 | 三塊深灰問號織布 | 片內 3.280 s 三塊都還是深灰，3.297 s（下一格，17 ms 後）三欄同時變成亮黃 | 【實測】[Neon · v47_lv16_mysterycloth_reveal.mp4](拆毛線檢測/run_gemini/videos/v47_lv16_mysterycloth_reveal.mp4)；【主持人核對】[sk_cloth.png](拆毛線檢測/host/shots/sk_cloth.png)。三欄同時是 Neon 第 16 關的觀察；另一個樣本只佐證單欄：GPT 第 28 關現存影片拍到最右一欄在 2.323 s → 2.339 s（16 ms）內由灰黑變淺藍（[GPT · clothactual28.mp4](拆毛線檢測/run_gpt/videos/clothactual28.mp4)） |
| 暫存格開放 | 暫存格 | 新開的格子 | 第 16 關一進關第 6 格就是開的，沒有彈窗、沒有動畫（Neon）。第 7 格：第 24 關還鎖著、第 25 關是 6 格的圖畫盤、第 26 關一進關已經能用，首次使用時沒看到通知；鎖格切換的那一瞬間沒有拍到，有沒有演出待確認 | 【實測】[Neon · s118_lv16_board.png](拆毛線檢測/run_gemini/shots/s118_lv16_board.png)；第 26 關只有 [GPT · slot26.mp4](拆毛線檢測/run_gpt/videos/slot26.mp4)（小人 +574 ms 落進最左格 (33, 395)） |
| 【建議】 | 盤面、織布 | 問號 | 顯色用 180～220 ms：問號先縮到 0.8 倍、翻面或由中心擴散出顏色、回彈到 1.0；多塊同時顯色時每塊錯開 60 ms；配一聲短音 | 【建議】 |
| 【建議】 | 暫存格 | 新格子 | 進關後等盤面站定，鎖頭晃兩下、碎開、格子亮一圈（共 600～800 ms），配一行「多了一格」的小字 | 【建議】 |

**音效／震動**　【主控台】兩種問號顯色與第 6 格開放都沒記到可單獨歸因的事件（顯色期間仍有一般的 `enter`、`fall`、`merge`）。第 7 格的解鎖瞬間沒有紀錄。沒有錄音。
**讓位規則**　【實測】顯色不擋操作。
**常見做壞的樣子**　【實測】① 資訊揭露在一格之內完成，關掉聲音的玩家很容易漏看「它變成什麼顏色」。② 容量變大這種對玩家有利的事完全沒講。
**可對照的既有卡**　A6（靜音時的替代）、C6。

### YN14 圖畫關：多股拆線與針數倒數

**觸發**　圖畫關（第 5、15、25 關）點佇列最前面的小人。【實測】
**倫理等級**　🟢 一般。
**分鏡時間軸**　0 ms＝點擊（Neon 第 5 關）。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| +278 | 佇列 | 被點的小人、同欄其他小人 | 小人跳離；同一欄的佇列整排往前補位 | 【實測】[Neon · v30_lv5_tapestry_pull.mp4](拆毛線檢測/run_gemini/videos/v30_lv5_tapestry_pull.mp4)、[fx_v30_tapestry.png](拆毛線檢測/run_gemini/shots/fx_v30_tapestry.png) |
| +578 | 暫存格 | 小人、格下數字 | 落定，格下顯示它的容量 30；沒有百分比，也沒有綠條 | 【實測】同上 |
| +678 | 織畫 → 暫存格 | 毛線 | 五股以上的同色線從織畫下緣不同位置同時射向小人 | 【實測】同上 |
| +678～1,678 | 暫存格 | 格下數字 | 每 100 ms 約減 3 針，約 1 秒倒數到 0；數字直接換、不捲動 | 【實測】同上。GPT 以操作標記為 0：+482 ms 入格，數字 30 → 29、26、23、20，+1,049 ms 是 17，+1,616 ms 是 0（[GPT · picture5.mp4](拆毛線檢測/run_gpt/videos/picture5.mp4)） |
| +1,678～2,278 | 暫存格 | 小熊 | +1,678 ms 數字歸 0、線消失；停 400 ms，+2,078 ms 開始上浮；+2,178 ms 出現黃色光核；+2,278 ms 小熊消失成金色亮球、數字 0 清掉（節奏同 YN3） | 【實測】同上 |
| 【建議】 | 織畫 | 整幅圖 | 進關先用 1.5 秒橫幅說明這關的規則不同；過關時把完成（拆完）的圖當主角秀一次，不要和普通關同一版 | 【建議】 |

**音效／震動**　【主控台】背景音樂切成 `level_difficulty`；一次接多股線時 `merge` 連送 5 筆。
**讓位規則**　【實測】圖畫關暫存 6 格全開、沒有道具列、沒有花朵計數。
**常見做壞的樣子**　【實測】① 規則換了（容量數字取代百分比、佇列取代棋盤）卻沒有任何預告或說明。② 特殊關的過關演出和普通關一樣。
**可對照的既有卡**　C2、C7。

### YN15 冰塊：一手撞兩塊、四手解凍（只有 GPT 一方的樣本）

**觸發**　有冰塊的關卡（第 30 關），點任何一名可動的小人。【實測】
**倫理等級**　🟢 一般。
**分鏡時間軸**　0 ms＝點擊（GPT 第 30 關第一手，片內 0.211 s）。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| 0～約 +600 | 盤面 | 被點的小人、左冰 | 小人先跳向左邊那塊冰；約 +590～640 ms 左冰出現缺角 | 【實測】[GPT · icehit30.mp4](拆毛線檢測/run_gpt/videos/icehit30.mp4)；【主持人核對】[sk_ice.png](拆毛線檢測/host/shots/sk_ice.png)（缺角出現在片內 0.799～0.849 s 之間） |
| 約 +940～1,000 | 盤面 | 小人、右冰 | 再跳向右邊那塊冰，右冰也缺角 | 【實測】同上；【主持人核對】同上（1.149～1.216 s 之間） |
| +1,238 | 暫存格 | 小人 | 第三段弧，落進暫存格並顯示 0% | 【實測】同上 |
| 第 2、3 手 | 盤面 | 冰殼 | 每手都讓兩塊冰多裂一些；從右側點的小人會先撞右冰、再撞左冰。冰殼上沒有剩餘次數的數字 | 【實測】[GPT · icehitsecond30.mp4](拆毛線檢測/run_gpt/videos/icehitsecond30.mp4)、[icebreak30.mp4](拆毛線檢測/run_gpt/videos/icebreak30.mp4) |
| 第 4 手 | 盤面 | 冰殼、碎片 | 以點擊為 0：+592 ms 左冰殼已退、+742 ms 藍白碎片飛散、+1,025 ms 右格出現獨立碎片、+1,475 ms 還有殘片、+1,508 ms 清空；兩格的毛線團露出眼睛與四肢。右冰殼消失的時點兩份記載不同：GPT 的逐格規格寫 +892 ms 冰底仍可見、+925 ms 被跳過去的角色遮住看不到；GPT 報告寫 +975 ms 消失。中間有遮擋，精確時點待複核 | 【實測】[GPT · iceopen30.mp4](拆毛線檢測/run_gpt/videos/iceopen30.mp4)、[ice30openfx.png](拆毛線檢測/run_gpt/shots/ice30openfx.png) |
| 【建議】 | 盤面 | 冰殼 | 冰上標剩餘次數，或用 4 段明顯不同的裂紋；小人繞去撞冰會讓每一手多約 0.7 秒，連點時改成只丟一顆冰屑過去、小人直接進格 | 【建議】 |

**音效／震動**　【主控台】每手兩筆 `ice_melt`，四手的間隔依序是 331、334、334、334 ms。
**讓位規則**　沒有測到撞冰期間能不能點下一個。
**常見做壞的樣子**　【建議】① 障礙沒有顯示還要幾下，玩家無法規劃。② 每一手都被強制多看一段繞路動畫。
**可對照的既有卡**　C6。這張卡只有一個代理的樣本，引用時註明。

### YN16 首頁：靜止的待機、說明彈窗、領獎前的空白

**觸發**　停在遊戲首頁；點「玩法說明」；點收集進度條的禮物。【實測】
**倫理等級**　🟢 一般。
**分鏡時間軸**　各自以點擊為 0 ms。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| 待機 | 首頁 | 彩虹織布、垂落的毛線、標題 | 連續 1.8 秒逐格看，完全靜止；首頁背景在第 1、18、31 關都一樣 | 【實測】[fx_v50_claim.png](拆毛線檢測/run_gemini/shots/fx_v50_claim.png)（0.255～2.055 s）；第 1 關 [s002_game_home.png](拆毛線檢測/run_gemini/shots/s002_game_home.png)、第 18 關 [s133_home_lv18_live.png](拆毛線檢測/run_gemini/shots/s133_home_lv18_live.png)、第 31 關 [GPT · posthome30.png](拆毛線檢測/run_gpt/shots/posthome30.png) |
| 玩法說明 | 全螢幕 | 暗幕、說明卡 | 點擊後 +395 ms 才出暗幕；+445～495 ms 標題以約 140% 大小、半透明縮入；+645～695 ms 收定 | 【實測】[Neon · v03_info_popup.mp4](拆毛線檢測/run_gemini/videos/v03_info_popup.mp4)、[fx_v03_info.png](拆毛線檢測/run_gemini/shots/fx_v03_info.png) |
| 領獎 | 首頁 | 禮物鈕、進度條 | 進度 8/3 時點禮物：+96～396 ms 有觸點光圈；+396～1,746 ms 畫面完全不動、沒有載入提示（約 1.35 秒），+1,896 ms 彈出「恭喜獲得」（禮盒 4 個）；關閉後進度條變成 2/3。跨了兩階但沒有逐階演出。單次樣本、測試站，等待可能含伺服器往返 | 【實測】[Neon · v50_collect_claim.mp4](拆毛線檢測/run_gemini/videos/v50_collect_claim.mp4)；【主持人核對】[vn_claim.png](拆毛線檢測/host/shots/vn_claim.png) |
| 未滿時 | 首頁 | 進度條 | 0/3 時點進度條沒有任何反應 | 【實測】[Neon · v05_collect_popup.mp4](拆毛線檢測/run_gemini/videos/v05_collect_popup.mp4) |
| 局內閒置 | 盤面 | 小人 | 第 2 關停手 33.4 秒沒有任何提示；取樣畫面中多隻已解放的小人同步閉眼（週期沒量） | 【實測】[Neon · v14_idle_15s.mp4](拆毛線檢測/run_gemini/videos/v14_idle_15s.mp4)；GPT 停手 16.2 秒同樣沒有（[GPT · idle2.mp4](拆毛線檢測/run_gpt/videos/idle2.mp4)） |
| 【建議】 | 首頁 | 禮物鈕 | 點下去 100 ms 內按鈕先縮放並轉圈等待，結果回來再彈窗；跨階時進度條一階一階走（每階 300 ms），最後停在餘數 | 【建議】 |
| 【建議】 | 首頁、盤面 | 待機 | 垂落的毛線以 3～4 秒為週期輕擺；小人眨眼各自隨機錯開 0～2 秒；停手 10 秒後讓可以配對的小人輕輕發亮 | 【建議】 |

**音效／震動**　沒有可對齊的專屬事件。
**讓位規則**　【實測】回首頁時沒有遇到兩個彈窗疊在一起。
**常見做壞的樣子**　① 【實測】觸點光圈之後一秒多沒有載入提示；【推定】玩家可能以為沒按到而再按一次（這次樣本只點了一次）。② 【實測】一次領多階卻只給一個彈窗，看不出自己跨了幾階。③ 【建議】角色同一格眨眼，看起來像貼圖（這次只在取樣畫面看到多隻同步，週期沒量）。
**可對照的既有卡**　E3、E4、B5、X11。

---

<a id="review-log"></a>

<a id="part-6-sortstreak"></a>
## 第六部分　Sort Streak 拖曳排序的操作、收集與局外演出分鏡（SS1～SS21）

**來源**　【實測】Sort Streak: Color Puzzle 1.0.11（`com.oakever.sortparade`，Android，Godot 4；和 Meowdoku 同一家、共用框架）。2026 年 12 月 4 日由兩個代理依序在同一台模擬器實玩：GPT 主線第 1～30 關（另補第 31 關看排行）、Neon 第 1～10 關（另加第 11 關看排行）。畫面 540 × 1200，左上為原點。
- 逐項原文：`SortStreak檢測/run_gpt/fx_spec.md`（FX01～）、`SortStreak檢測/run_gemini/fx_spec.md`。
- 影片中位間隔 17 ms，毫秒數可以直接引用。
- APK 參數：794 支 GDScript 全部還原（`SortStreak檢測/static/src/scripts/`），逐項整理在 `SortStreak檢測/host/apk_fx_params.md`（18 節，引用格式 `檔名:原始行號`）。
- 主持人核對：`SortStreak檢測/host/host_notes.md`（H1～），以「核對 · H 編號」標示。

**限制**　模擬器沒有遊戲音軌，也沒有震動。音效與震動只能引 APK 的事件名與參數，不能證明當次播放。很多效果掛在 A/B 實驗上；本部分以「AB 預設值」（伺服器沒下發時客戶端走的版本）為主，實驗組另寫一列。

**讀法**　同第三部分：來源欄只寫【實測】【APK】【主持人核對】；為了移植補的值另起一列，時間欄寫【建議】。「花徑」指一朵花的直徑，「間距」指同一條繩上相鄰兩朵花的中心距。

### SS1 拾起：帶頭放大、鏈條跟手、可放列標記

**觸發**　手指命中繩上的一朵花；拿起的是「這朵＋下面所有花」。【APK】`juice_board_view:4251`
**倫理等級**　🟢 一般。
**分鏡時間軸**　0 ms＝手指命中的那一格（GPT 第 1 關 0.985 秒）。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| 0 | 盤面 | 被拿的花串 | 脫離原列、提到最上層（帶頭那朵再高一層）；音效 `juice_pick`（音量 1.2）；震動 `PICK_UP`（25 ms／振幅 100） | 【APK】`juice_board_view:4257–4302`、`juice_game_page:6231–6234` |
| 0～約 333 | 盤面 | 花串 | 帶頭花放大到 1.3 倍、其餘到 1.08 倍，指數逼近（k＝1−e^(−9·dt)，時間常數約 111 ms），花間距收到 0.96 倍 | 【APK】`juice_board_view:599, 711–714, 10489–10534` |
| +84 | 盤面 | 帶頭花 | 已明顯放大並提起 | 【實測】`run_gpt/videos/L01Drag.mp4` |
| 0（第 1～3 關） | 盤面底 | 可放列 | 所有可放的列同時出綠底＋✓；來源列淡灰底 | 【實測】同上；【主持人核對】H1、H2 |
| 拖曳中 | 盤面 | 鏈條 | 帶頭花 x＝手指 x；後面每朵用臨界阻尼彈簧追前一朵（ω＝28、ζ＝1），橫向落差最多 0.55 個間距；每朵傾斜 −atan2(dx, 間距)×0.8，夾在 ±20°，約 83 ms 追上 | 【APK】`juice_board_view:738–763, 10641–10684` |
| 懸停可放列 | 盤面底 | 目標列 | 綠底轉黃底，✓ 保留（「放這裡會成立」） | 【實測】`run_gpt/videos/L01Drag.mp4` +283 ms |
| 懸停不可放列 | 盤面底 | 該列 | 第 2 關：出一條半透明深綠灰底（「你正指著這列」）；第 4 關起不可放的列完全不顯示底色 | 【主持人核對】H2；【APK】`juice_board_view:12622–12627` |
| 放手 | 盤面底 | 所有標記 | 同一格清掉，不淡出（+66 ms 已全清） | 【主持人核對】H2；【APK】`juice_board_view:5722–5726` |
| 【建議】 | 盤面 | 花串 | 拾起放大 1.2～1.3 倍、約 300 ms 到位；鏈條用臨界阻尼彈簧，不要剛體平移；可放標記只在教學期（前 3 關）出現 | 【建議】 |

**音效／震動**　【APK】`juice_pick` 0 ms；`PICK_UP` 25 ms／100。【建議】ASMR 風格：指尖輕擦花瓣的沙聲，≤120 ms。
**讓位規則**　【APK】拿起瞬間清掉上一次的容量錯誤提示與紅框。
**常見做壞的樣子**　【建議】① 手指蓋住帶頭的那朵，看不到拿了什麼（帶頭要放大並稍微上提）。② 第 4 關以後仍然整盤亮綠紅，畫面很吵。③ 放手後標記慢慢淡出，以為還在拖。
**可對照的既有卡**　A1、X20。

### SS2 合法放下：吸附、接點脈衝、花瓣與星點

**觸發**　放在可放的列上（同色或空繩）。【APK】
**倫理等級**　🟢 一般。
**分鏡時間軸**　0 ms＝放手後花串第一格掛回繩上（GPT 第 1 關 1.785 秒）。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| 0 | 盤面 | 花串 | 以 k＝1−e^(−9·dt) 吸附到目標格，縮放回 1、角度回 0，無過衝（約 333 ms 到位） | 【APK】`juice_board_view:10574–10584` |
| 0 | — | 聲音、震動 | `juice_move`（同色連接時可換 `juice_merge_set1/2`，AB）；音高 (500＋(帶頭序號 mod 8)×44)/500，8 階 1.000～1.616 循環；`MOVE_OK` 25 ms／100 | 【APK】`juice_board_view:4997`、`juice_game_page:12561–12570, 13477–13482` |
| 到位後（≤500 ms 內對齊） | 盤面 | 接點兩朵花 | 帶頭花與目標底花一起 1.0→1.3（180 ms，SINE IN_OUT）→1.0（180 ms）；超過 500 ms 沒對齊就不播 | 【APK】`juice_board_view:427–429, 4833–4850` |
| 同上 | 盤面 | 繩上花瓣 | 數量 max(2, round(連接段長/10×0.48))，一半順轉一半逆轉 180～350°/s，初速 140～350 px/s、重力 90、壽命 0.7 秒（±0.3），70% 後淡出 | 【APK】`juice_board_view:437–462` |
| 同上 | 盤面 | 星點 | 600 ms 內每秒 15 顆、壽命 255 ms、暖金 (1, 0.93, 0.55) | 【APK】`juice_board_view:469–479` |
| +67～133 | 盤面 | 接點 | 藍花與黃花貼近繩中心；+133 ms 上下兩朵放大、交界可見同色碎片與白星 | 【實測】`run_gpt/videos/L01Drag.mp4` |
| 【建議】 | 盤面 | 接點 | 接點脈衝 1.0→1.25→1.0、各 150～180 ms；碎片 2～8 片、壽命 ≤0.7 秒；音高 8 階輪替 | 【建議】 |

**音效／震動**　【建議】ASMR 風格：軟木輕敲＋花瓣輕擦，同色相連時多一個清脆的小鈴尾音。
**常見做壞的樣子**　【建議】① 花串瞬移到位，看不出掛在哪裡。② 每一步都同一個音高。③ 接點脈衝在花還沒到位時就播，看起來是別的花在動。
**可對照的既有卡**　A1、A6。

### SS3 不合法放下：飛回原列、目標列微搖、原因條

**觸發**　放在不能放的列。原因有五種：容量不足（FULL）、顏色不符（COLOR）、被鎖（LOCKED）、問號花只能放空繩（MYSTERY）、冰凍（FROZEN）。【APK】`juice_board_view:4473–4486`
**倫理等級**　🟢 一般（不扣任何資源）。
**分鏡時間軸**　0 ms＝放手（GPT 第 2 關 `L02RejectIdle.mp4` 1.604 秒）。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| 0 | — | 聲音、震動 | `merge_reject`（同時 1 個、冷卻 80 ms）；`MOVE_REJECTED` 120 ms／振幅 120；連擊步數 +1 | 【APK】`juice_board_view:4511`、`juice_game_page:8204–8207` |
| +66 | 盤面底 | 所有標記 | 同一格清掉 | 【主持人核對】H2 |
| +66～266 | 盤面 | 被拖的花串 | 沿直線飛回原列，先快後慢（約 200 ms） | 【主持人核對】H2；【APK】指數逼近 k＝1−e^(−9·dt) |
| +66～約 350 | 盤面 | 目標列 | 整列左右衰減搖晃 `sin(44t)×(1−t/0.32)×花徑×0.09`，共 320 ms；實測振幅約 ±4 px、週期約 140 ms（肉眼幾乎看不出） | 【APK】`juice_board_view:603–605, 10370–10430`；【主持人核對】H4 |
| +83～266 | 盤面頂端 | 原因條 | 白色圓角條在花盆列上方淡入，同時往上漂；「This rope can't hold that many flowers.」深色粗字兩行置中，寬約螢幕 86% | 【主持人核對】H2；【實測】`run_gpt/shots/RejectText.png` |
| 約 +1800～2450 | 盤面頂端 | 原因條 | 停留後逐漸變淡，+2050 ms（GPT 量）～4.3 秒（主持人量）消失 | 【實測】兩邊；【APK】淡入 200 ms、停 1.6 秒、淡出 200 ms、上漂 80 px（`toast_scene:23–24, 165–173`） |
| 實驗組 | 盤面 | 兩朵相接的花 | AB `error_animation`＝new 且原因是顏色／問號／冰凍：花串 100 ms 移到目標尾花下方 → 兩朵紅描邊 #ff4242、縮放 1＋0.2·sin²(πu)（400 ms，峰值 1.2）→ 500 ms 起飛回；目標列不搖 | 【APK】`juice_board_view:13573–13618`、`juice_fruit:1378–1399` |
| 實驗組 | 盤面 | 目標列空位 | 容量不足：紅色虛線圈 900 ms（前 100 ms 淡入、後 250 ms 淡出） | 【APK】`juice_board_view:13645–13693` |
| 第 1～5 關 | 盤面 | 自動提示 | 累計錯 2 次就在盤上自動示範一步 | 【APK】`juice_game_page:926–927, 8290–8297` |
| 【建議】 | 盤面 | 目標列 | 想讓玩家看見「被拒」，搖晃振幅至少花徑 15～20% 或加 300 ms 紅描邊；原因條保留，停 1.5～2 秒 | 【建議】 |

**取消（放回原列或空白處）**　只飛回原列，沒有聲音、震動、搖晃。【APK】`cancel_drop_step:7–13`
**原因條文字**　每個原因一句；容量不足時新版文字帶剩餘格數。【APK】`juice_game_page:8209–8227`。第 1 關教學另有紅底✗列。【實測】
**常見做壞的樣子**　【建議】① 只有一個通用的「不行」音效，不說原因。② 原因條蓋住目標列，玩家看不到為什麼滿。③ 搖晃太小（本作 4 px），等於沒有。
**可對照的既有卡**　B1、A4、X20。

### SS4 一盆完成：由上而下脈衝、繩子淡出、花瓣噴出

**觸發**　一條繩上全是同一色而且和花盆同色（`deposits` 不為空）。【APK】`juice_board_view:5024–5028`
**倫理等級**　🟢 一般。
**分鏡時間軸**　0 ms＝湊滿那一格（主持人 `host/videos/h_L1_move2.mp4` 1.851 秒）。APK 的 t0 是花收回格位後再算，比畫面晚約 0～220 ms。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| −220～0 | 盤面 | 剛放下的花 | 用 220 ms 收到各自格位（`1−(1−t)³`） | 【APK】`juice_board_view:568, 7974–8015` |
| 0～100 | 盤面 | 花盆外框 | 亮金光（湊滿的那一刻盆先亮） | 【主持人核對】H1 |
| 0 | — | 聲音 | `juice_burst`（音量 1.2，同時 3 個） | 【APK】`juice_board_view:8110` |
| 0～400 | 盤面 | 各朵花 | 由上往下錯開脈衝 1.0→1.5（120 ms，EASE_OUT）→1.0（120 ms，EASE_IN）；畫面上最上一朵約 +134 ms、中間 +267、最下 +334 ms 到最大 | 【APK】`juice_board_view:420–424, 8150–8189`；【主持人核對】H1 |
| +200～330 | 盤面 | 繩子 | 由上往下淡出 | 【主持人核對】H1 |
| 0～700 | 盤面 | 花瓣 | 同色曲瓣向外噴、受重力落下並淡出（重力 90、壽命 0.7 秒） | 【實測】`run_gpt/videos/L01Bloom.mp4`；【APK】同 SS2 |
| 0～600 | 盤面 | 星點 | 暖金星點每秒 15 顆 | 【APK】`juice_board_view:469–479` |
| 400～660 | 盤面 | 花 | 往上浮 12 px、縮放 1.0→1.08（smoothstep），停在原位等起飛 | 【APK】`juice_board_view:352–355, 13466–13471`；【主持人核對】H1 334～750 ms |
| 【建議】 | 盤面 | 一組完成物 | 由上往下錯開 40～80 ms 的脈衝 1.0→1.4→1.0；完成容器先亮外框；碎片同色、帶重力 | 【建議】 |

**常見做壞的樣子**　【建議】① 一完成就直接消失，看不出是哪一組。② 全部同時脈衝，少了「一路點亮」的節奏。
**可對照的既有卡**　A3。

### SS5 花朵 S 形飛進花盆（SLAM）

**觸發**　接在 SS4 懸浮之後。【APK】
**倫理等級**　🟢 一般。
**分鏡時間軸**　APK：660 ms 起飛、1010 ms 落進盆口。畫面：主持人 0＝湊滿那一格，+784 ms 起飛、+1050 ms 全部落進盆口。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| 660～1010 | 盤面 | 每朵花 | 飛 350 ms；位置沿「原位上方 12 px → 盆口（盆頂＋高×0.22）」用 `1−cos(u·π/2)`（越飛越快） | 【APK】`juice_board_view:365, 563, 13472–13480` |
| 同上 | 盤面 | 每朵花 | 橫向擺動 `dx＝方向×50×1.2^⌊j/2⌋×0.7^⌊進度×2⌋×sin(進度×2π)`：偶數朵往左、奇數朵往右，越後面擺越大，兩個週期後收斂 → 畫面上是交叉的 S 形 | 【APK】`juice_board_view:389–403` |
| 同上 | 盤面 | 每朵花 | 前 70% 航程從 1.0 縮到 0.55，之後維持；旋轉 90～180° | 【APK】`juice_board_view:378–382, 9428` |
| 同上 | 盤面 | 拖尾 | 每朵一條同色彩帶，寬＝花徑×0.1575、頭部透明度 0.75、壽命 200 ms，漸尖 | 【APK】`juice_board_view:407–415`；【實測】`run_gpt/shots/BloomTrail.png`（紅帶屏上長約 160～200 px） |
| +67～317（GPT 0＝2.567 秒） | 盤面 | 三朵花 | +67 ms 縮小分離 → +134 ms 中間偏右、上下偏左 → +201 ms 紅帶交叉 → +252 ms 聚到盆口 → +317 ms 只剩尾帶 → +383 ms 尾帶消退 | 【實測】`run_gpt/videos/L01Bloom.mp4` |
| 1010 | 盤面 | 花盆 | 盆亮光；震動 `CUP_DONE`（120 ms／120） | 【APK】`juice_board_view:7875–7911` |
| +1084～1218（主持人） | 盤面 | 花盆頂 | 長出一束花（盆滿），拖尾殘影淡出 | 【主持人核對】H1 |
| 連擊實驗組 tier3 | 盤面 | 花 | 不懸浮直接飛，加 1.7 倍回聲殘影與星星拖尾（12 顆、壽命 220 ms） | 【APK】`juice_board_view:4609–4613, 9403–9405` |
| 【建議】 | 盤面 | 收集物 | 飛 300～400 ms、正弦緩入；左右交錯擺動 1～2 個週期；前 70% 縮到 0.55～0.6；同色漸尖拖尾 ≤200 ms | 【建議】 |

**音效**　【APK】飛行本身沒有獨立音；`juice_slam_1~5` 有註冊但還原碼沒有引用。【建議】ASMR 風格：花瓣掠過的輕氣音，落盆時一聲輕柔的「啵」。
**常見做壞的樣子**　【建議】① 一條直線吸進去，看起來像被刪除。② 拖尾太長，蓋住旁邊的列。
**可對照的既有卡**　A1、A3。

### SS6 花盆綻放、升起、飛進頁首托盤（先到再加）

**觸發**　SS5 結束（`cup_collected`）。【APK】`juice_game_page:6745`
**倫理等級**　🟢 一般。
**分鏡時間軸**　0 ms＝盆上出現花冠（GPT 第 1 關 3.035 秒）。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| 0～160 | 盤面上層 | 花盆 | 綻放：透明 0→1、尺寸 0.88→1.0（CUBIC OUT），綻放尺寸＝盆×1.36；1～2 隻蝴蝶 0.15 秒飛到 | 【APK】`juice_game_page:211–220, 414–437, 7165–7199` |
| 160～340 | 盤面上層 | 花盆 | 上升 184 px（CUBIC OUT） | 【APK】`juice_game_page:188–192` |
| 340～590 | 盤面上層 | 花盆、金色懸浮粒子 | 懸停再升 16 px；金色粒子每秒 18 顆、壽命 0.35 秒、發射半徑 175 | 【APK】`juice_game_page:195, 331–393` |
| +132～516 | 盤面上層 | 花盆 | 停在頁首前展示約 0.4 秒，暫時蓋住頁首數字 | 【實測】`run_gpt/videos/L01Bloom.mp4` |
| 590～1040 | 盤面上層→頁首 | 花盆 | 飛到托盤格位，縮到格位×0.72，CUBIC IN_OUT 450 ms；粒子半徑 175→75 | 【APK】`juice_game_page:199, 284, 7217–7218` |
| 590 | — | 聲音 | `juice_quota`（AB set1 改為 8 級連擊音，在落點前 90 ms 響） | 【APK】`juice_game_page:12582–12626` |
| 1040 | 頁首 | 托盤格位 | 落點：格位 1.0→1.5（120 ms）→0.9（190 ms）→1.0（190 ms）；光環 0.15 秒長出、54°/s 旋轉、停 0.5 秒、1.0 秒淡出；落點花瓣 28 片、壽命 0.9 秒 | 【APK】`juice_quota_bar:101–144, 686–788`、`juice_game_page:7322–7325` |
| 1040～1345 | 頁首 | 整條托盤 | 擠壓回彈：0.94 倍壓下（45 ms）→停 25 ms→拉伸 1.025→回 0，共 305 ms | 【APK】`juice_quota_bar:95–99, 643–681` |
| 1040 | 頁首 | 數字 | 抵達那一格才 +1（第 1 關第三盆：到位後 +66 ms 由 2/3 變 3/3） | 【實測】`run_gpt/videos/L01ChainWin.mp4` 9.618 秒 |
| 剩 3 盆時 | 頁首 | 托盤 | 預先捲出還沒完成的格位（延遲 0.12 秒、捲 0.2 秒） | 【APK】`juice_quota_bar:109–113` |
| 【建議】 | 頁首 | 目標槽 | 收集物「綻放 0.15 秒 → 升起 0.2 秒 → 停 0.25 秒 → 飛 0.45 秒」，抵達才加數；格位彈跳 1.5→0.9→1.0、0.5 秒 | 【建議】 |

**常見做壞的樣子**　【建議】① 飛行途中數字就先加。② 展示中的大盆蓋住頁首數字太久（本作實測約 0.4 秒，可接受；超過 0.8 秒就會擋住讀數）。
**可對照的既有卡**　A1、X6。

### SS7 其他列補位滑動與新列補入

**觸發**　一盆收完、該欄空出。【APK】
**倫理等級**　🟢 一般。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| APK 1170 | 盤面 | 其他列 | 每列滑到新位置 320 ms（`1−(1−u)³`），骨牌延遲 min(90 ms, 距離/列寬×26 ms)；音效 `juice_whoosh` | 【APK】`juice_board_view:588–591, 9615–9674` |
| 同時 | 盤面 | 新列 | 新盆與繩從畫面右外滑入；新花延遲 140 ms 後逐朵 620 ms 種下，錯開 120 ms | 【APK】`juice_board_view:593–595, 9548–9559`；【實測】`run_gpt/videos/L04Phase01.mp4` |
| +1250～1350（主持人） | 盤面 | 滿盆、其他列 | 滿盆往上移出，其他列同時往左滑，+1317 ms 已在新位置 | 【主持人核對】H1 |
| 【建議】 | 盤面 | 補位 | 300～350 ms 三次方緩出，骨牌延遲 ≤90 ms；補位期間不鎖輸入 | 【建議】 |

**常見做壞的樣子**　【建議】補位時鎖住輸入，玩家每收一盆都要等 1 秒多。

### SS8 連擊詞階梯（排隊與讓位）

**觸發**　連擊第 2 盆起；距上一盆 ≤（列數＋5＋難度）步或 ≤15 秒算連擊。拖錯、放到空白處也算一步。【APK】`juice_combo_tracker:6–52`、`juice_game_page:8204, 8320`
**倫理等級**　🟢 一般。
**分鏡時間軸**　0 ms＝字首見的那一格。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| 0 | 頁首托盤與花盆列之間 | 詞 | 極小字出現（Nice! 藍綠、Great! 亮藍、Excellent! 藍紫、Amazing! 紫紅、Incredible! 洋紅、Unstoppable! 黃橙、Legendary! 紅） | 【實測】`run_gpt/videos/L01ChainWin.mp4`、`run_gpt/videos/L03Final.mp4` |
| +101（Legendary +168） | 同上 | 詞 | 彈到峰值 | 【實測】同上 |
| +200～300 | 同上 | 詞、兩側裝飾 | 回穩；Great! 起兩側長出同色花，Unstoppable! 以上字底加長線 | 【實測】同上 |
| +400 | 同上 | 白星 | 右上閃一顆四角白星 | 【實測】同上 |
| +500～1000 | 同上 | 詞 | 保持 | 【實測】同上 |
| +1100～1300 | 同上 | 詞 | 縮向中心、消失 | 【實測】同上 |
| 排隊 | 同上 | 下一個詞 | 同一步收多盆時依序排入；收到 2 連時先清空舊佇列；每個詞播完整段 Spine 才換下一個 | 【APK】`combo_feedback:114–195` |
| 讓位 | 同上 | 詞 | 首次正確連接讚語（SS9）播放時，這一步的連擊詞不出，正在顯示的立刻收 | 【APK】`juice_game_page:6461–6462, 6495–6497` |
| 【建議】 | 盤上緣 | 詞 | 0→峰值 100～170 ms，停 0.6～0.8 秒，縮出 200 ms；每級換色＋加裝飾；排隊不疊播 | 【建議】 |

**音效／震動**　【APK】`combo_nice`～`combo_legendary`；Android 預設只分三級震動（2～4 連、5～7 連、≥8 連），iOS 七級：Nice 100/80/100 ms、振幅 20/0/10 … Legendary 225/100/225 ms、225/0/175。【建議】ASMR 風格：每級一個玻璃風鈴音，一級高一度。
**實驗組**　【APK】AB `combo_fullscreen_fx`：連擊 2～4／5～7／≥8 三段全螢幕花瓣（淡入 100 ms、停 260 ms、淡出 500 ms，約 1 秒）。預設關閉。
**常見做壞的樣子**　【建議】① 同一步收三盆，三個詞疊在一起。② 詞蓋住正在飛的花盆。
**可對照的既有卡**　A2。

### SS9 首次正確連接讚語（四種，每局各一次）

**觸發**　第 2～10 關、玩家親手放下，依這一步的性質給一句（優先順序）：FULL BLOOM（這步收了盆）＞ SMART MOVE（這步清出空繩）＞ PERFECT MATCH（花放到同色花盆的空繩）＞ NICE LINK（同色相連）。每種每局一次。【APK】`first_link_feedback_state:5–61`
**倫理等級**　🟢 一般。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| 0 | 頁首托盤與花盆列之間（同連擊詞位置） | 讚語 | 文字與兩側星形由小到大再收回，原地不飛；Perfect Match 綠松石、Nice Link 藍、Full Bloom 橙、Smart Move 紫；Perfect Match 寬約螢幕 55% | 【實測】`run_gpt/videos/L02FreeUndo.mp4`、`run_gpt/videos/L02Sort.mp4`、`run_gpt/videos/L04Phase02.mp4` |
| 0 | — | 連擊詞 | 被收掉；這一步不出連擊詞 | 【APK】`juice_game_page:6461–6497` |
| 按復原後 | 同上 | 讚語 | 仍停留一段才退（讚語屬於上一步） | 【實測】`run_gpt/videos/L02FreeUndo.mp4` |
| 【建議】 | 盤上緣 | 讚語 | 只在新手期（前 10 關）、每種一次；用「命名好步」教策略詞彙 | 【建議】 |

**音效**　【APK】`first_link_perfect_match`／`nice_link`／`smart_move`／`full_bloom`（.wav）。AB `first_link_fx` 預設不播，但實測四種都出現，【推定】這台命中了實驗組。
**可對照的既有卡**　X21、A2。

### SS10 清空繩子讚美：螺旋金線＋拍手

**觸發**　玩家把整條（從最上一朵起）搬走，讓來源繩變空；放下前場上沒有空繩，而且最近 10 步都沒有空繩；搬過去的花沒有立刻收盆。每局最多 3 次。【APK】`juice_board_view:5333–5351`、`empty_col_feedback:5–41`
**倫理等級**　🟢 一般。
**分鏡時間軸**　0 ms＝金線在空繩底端首見（GPT 第 4 關 1.702 秒）。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| 0～850 | 盤面 | 金色細線 | 兩股交繞沿空繩往上爬 2.5 圈；音效 `empty_rope_light` | 【APK】`empty_rope_spiral_fx:7–8`；【實測】`run_gpt/videos/L04Phase02.mp4` |
| +351（APK 約 425） | 盤面 | 拍手 | 黃色拍手圖在空繩中下方（繩高 70%）出現，寬＝繩寬；音效 `empty_rope_applaud` | 【實測】同上；【APK】`empty_col_feedback:37–78` |
| +1017～1183 | 盤面 | 拍手 | +1100 ms 半透明、+1183 ms 消失 | 【實測】同上 |
| 【建議】 | 盤面 | 空出的容器 | 空出來的那一格沿邊緣跑一圈光（≤900 ms）＋一個小圖示，讓玩家知道「清出空位」是好事 | 【建議】 |

**可對照的既有卡**　X21。

### SS11 卡關鼓勵：40 秒沒收盆的打氣短句

**觸發**　累計 40 秒沒有新收盆（拖曳中、彈窗、教學、演出時暫停計時）；每局一次；已收過半時用帶數字的句子。【APK】`stuck_praise_tracker:5–37`、`stuck_praise_feedback:12–20`
**倫理等級**　🟢 一般。
**分鏡時間軸**　0 ms＝卡片首見（GPT 第 6 關 4.534 秒）。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| 0～180 | 頁首（IQ 條下、繩架上） | 短句卡 | 縮放 (0.86, 0.80)→1.035（CUBIC OUT）、從下方 24 px 升到 −3 px、透明 0→1 用 100 ms；文字晚 80 ms 淡入 | 【APK】`stuck_praise_feedback:29–31, 98–116` |
| +83 | 同上 | 卡片 | 兩行字已清楚：「One move at a time—you can untangle this!」白底橙框、頂緣一朵淡橙花、深褐粗字；卡寬約螢幕 67% | 【實測】`run_gpt/videos/L06Phase01.mp4` |
| 180～300 | 同上 | 卡片 | 回到 1.0、歸位（SINE IN_OUT） | 【APK】 |
| 300～2650 | 同上 | 卡片 | 停 2.35 秒；盤面仍可操作 | 【APK】；【實測】+183～2699 ms 停留 |
| 2650～2850 | 同上 | 卡片 | 預備 60 ms → 淡出、縮到 (0.96, 0.92)、上移 8 px（140 ms，CUBIC IN） | 【APK】；【實測】+2884 ms 消失 |
| 【建議】 | 頁首 | 打氣卡 | 30～45 秒沒進展時一次；字高 ≥螢幕寬 4%；不擋盤面、不出聲 | 【建議】 |

**倫理備註**　這張卡只打氣、不推銷道具；若改成「卡住了？買提示」就變成 F2 的 🟡。
**可對照的既有卡**　X22、B4。

### SS12 最後一盆與通關金幣（先到再加）

**觸發**　最後一盆完成且盤面判定勝利。【APK】
**倫理等級**　🟢 一般。
**分鏡時間軸**　0 ms＝最後一盆抵達托盤（GPT 第 1 關 9.618 秒）。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| +66 | 頁首 | 托盤 | 2/3→3/3；同格花冠放大 | 【實測】`run_gpt/videos/L01ChainWin.mp4` |
| +150～767 | 頁首前 | 金幣 | 1～5 枚（每盆 10 幣算一枚）先往隨機方向彈出 80～200 px（450 ms，三次方緩出），正反面翻轉 | 【APK】`juice_game_page:549–584, 5641–5697`；【實測】同上 |
| +850 起 | 頁首前→右上 | 金幣 | 沿二次貝茲飛到金幣圖示：0.55 秒 ±30%（QUAD IN_OUT）、弧高 180 px ±39%、縮放 1.25→0.85、每枚間隔 0.1 秒；沿路白色四角星點（壽命 0.4 秒） | 【APK】同上；【實測】同上 |
| 約 +920～1370 | 右上 | 金幣數字 | 第一枚抵達就開始滾，約 450 ms 先快後慢：3、7、10、13…27、28、29、30；每枚抵達時圖示 1.2 倍打擊 0.18 秒 | 【主持人核對】H5（10.551→10.984 秒）；【實測】GPT 差 1～2 格；【APK】`juice_game_page:5585–5588, 5702–5704` |
| 之後 | 全螢幕 | 暗幕 | 金幣到 30 之後才轉暗進結算（SS13） | 【實測】同上 |
| 實驗組 | 頁首 | 最後一盆 | AB `last_pot_complete_fx`＝enhanced：盆停 1000 ms → 380 ms 逼近 → 停 100 ms → 120 ms 重砸 → 140 ms 回彈；原繩位光柱 0.56 秒；預設不開 | 【APK】`juice_game_page:204–209, 7481–7501` |
| 【建議】 | 頁首 | 獎勵幣 | 先散開 0.45 秒讓人看見「有幾枚」，再依序飛 0.55 秒，間隔 0.1 秒；第一枚到才滾數字 | 【建議】 |

**音效／震動**　【APK】每枚落地 `coin_fly`；`COIN_FLY` 震動只在新震動實驗組才有。【建議】ASMR 風格：清脆的小金屬碰擊，每枚音高略升，最後一枚加一點長尾。
**可對照的既有卡**　A1、C4。

### SS13 結算：轉暗、標題、花車、資料卡、Next

**觸發**　SS12 結束。順序：每日首勝印章 → 特殊挑戰獎勵 → IQ 天才 → 金幣 → 排行收集 → 花朵淡出 0.45 秒（鎖輸入）→ 排行結算 → 簽到 → 結算對話框 → 資料卡 → 中期目標 → Next → 評分 → 等玩家按 Next → 插頁。【APK】`game_end_flow:5–66`
**倫理等級**　🟢 一般；資料卡的百分位文案見下方倫理備註。
**分鏡時間軸**　0 ms＝盤面最後一格全亮（GPT 第 1 關 11.201 秒）。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| +100～420 | 全螢幕 | 暗幕 | 背景亮度 100%→約 19%（量 (100,850) 像素：226→186→108→50→43） | 【實測】`run_gpt/videos/L01ChainWin.mp4` |
| +420 | 全螢幕 | 煙火 | 每次 5～6 發、每發 16～20 顆、壽命 1.46 秒；兩側彩帶與閃光噴 0.15 秒 | 【實測】同上；【APK】`firework_show:45–129` |
| +501～714 | 中央 | 草地台 | 從中央小橢圓水平展開 | 【實測】同上 |
| +801 | 上方 | 標題 | 弧形全大寫（OUTSTANDING!／AWESOME! 等）白字藍粗邊，寬約螢幕 87%；APK 0.62→1.0 縮放＋淡入 440 ms（BACK OUT） | 【實測】同上；【APK】`reward_layer:78–79, 398–401` |
| +1201～1701 | 中央 | 花車 | 從右入場、急停時車身傾斜回彈；音效 `finish_cart_appear` | 【實測】同上；【APK】`reward_layer:94, 373–390` |
| +1900～2300 | 中央 | 花盆 | 盛花盆一個個從上方落進車架 | 【實測】同上 |
| APK 2667 | 下方 | 資料卡 | Time／Steps／Win Streak 三張：每張 0.5 倍透明 → 1.05 倍不透明 140 ms（SINE）、數字 0→目標 300 ms、間隔 450 ms；跑完落評等章（10 倍縮到 0.9 再回 1，0.25 秒），壓下時卡片 1.1 倍打擊＋粒子；章音 `finish_data_time/steps/streak` | 【APK】`game_data_layer:8–22, 140–200`；【實測】`run_gpt/videos/L03Final.mp4` |
| 資料卡後 | 下方 | 鼓勵句 | 白色粗體，例「Exemplary Strategy! Your steps outperforming 99% of players!」，百分比橙黃 | 【實測】`run_gpt/shots/L03End.png` |
| 轉暗後約 2.5 秒（H3：15.0→17.5 秒） | 下方 | 中期目標 | 「Complete 8 more levels」＋禮物盒進度條 | 【主持人核對】H3 |
| 膠囊完成＋100 ms | 最下 | Next | 0.25 秒淡入，淡完才可按；鼓勵文字淡入 0.6 秒 | 【APK】`finish_dialog:24–25, 701–740` |
| 按 Next | 全螢幕 | 全部 | 按鈕／卡／文字 0.18 秒淡出、裝飾 0.45 秒淡出、花車退場 `finish_cart_exit`；0.9 秒後離開 | 【APK】`finish_dialog:802–836` |
| 第 5 關 | 系統層 | 評分底板 | Google Play 原生評分從下方升起，覆在結算上；按 Not now 下滑退出，回到同一個結算畫面 | 【實測】`run_gpt/videos/L05Rating.mp4`；【APK】`rating_manager:7, 34–58` |
| 【建議】 | 全螢幕 | 結算 | 轉暗 0.3～0.4 秒到 20% 亮度 → 標題 0.8 秒 → 主視覺 1.2～2.3 秒 → 資料卡間隔 0.45 秒 → 按鈕最後 0.25 秒淡入 | 【建議】 |

**倫理備註**　「outperforming 99% of players」的百分位來自 APK 內建的本機表（`result_percentile_bank`），不是即時玩家資料；屬 catalog D6 的 🔴。透明替代：寫「比你上次快 12 秒」或「你的最佳紀錄」。
**震動**　【APK】花車落地 `FINISH_POT_DROP` 只在新震動實驗組有；預設組結算只有 `LEVEL_WIN`（150 ms／200）。
**可對照的既有卡**　C4、F4、F5、D6。

### SS14 下一關開局的連勝橫幅

**觸發**　下一關盤面進場後，連勝 ≥2 且這一關還沒播過；順序在特殊挑戰橫幅、困難橫幅之後。【APK】`juice_game_page:9410–9453`
**倫理等級**　🟢 一般。
**分鏡時間軸**　0 ms＝盤面仍亮的最後一格（GPT 第 2→3 關 `L02Win.mp4` 23.650 秒）。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| +17～84 | 全螢幕 | 暗幕 | 轉暗，(100,850) 由 222 降到 43，亮度約剩 19～20%；APK 0→0.8 用 240 ms | 【實測】同上；【APK】`streak_tier_banner:8–14, 243–287` |
| +51～252 | 中央 | 徽章 | 銅橙盾牌由小彈大、略超過再回穩（APK 0.82→1.06→1.0，300 ms）；兩側長出葉與粉花 | 【實測】同上 |
| +252 | 中央 | 標題、副標 | 「2 Streak!」黃底橘邊大字（寬約螢幕 55%）、「One win leads to another!」白字暖色輪廓（約 64%）已到位 | 【實測】同上 |
| APK 360 | — | 聲音 | `streak_celebration` | 【APK】 |
| +450～652 | 中央 | 數字 | 舊字 1 往上滑出、新字 2 從下捲上，+652 ms 完整（APK 550～1100 ms，CUBIC OUT） | 【實測】同上；【APK】`streak_roll_number:88–101` |
| +2152～2334 | 全螢幕 | 徽章、暗幕 | 盾牌尾段再放大一次後淡出，背景漸亮（APK 2250～2600 ms） | 【實測】同上 |
| 分級 | 中央 | 配色 | 2～5 連橘 `FFB67E`、6～10 連藍 `35C2FF`、≥11 連紫 `A135FF`（加 15＋8 顆粒子） | 【APK】`streak_tier_banner:17–26, 161–191` |
| 【建議】 | 中央 | 連勝章 | 總長 ≤2.6 秒；數字滾動 0.5 秒；可點略過且那一下不算操作 | 【建議】 |

**中斷與保住**　【APK】重開這一關（死局後或手動）連勝歸零。AB `dead_streak`＝keep_streak 時跳「保住連勝」視窗，唯一代價是看一支激勵廣告；預設不開。屬 🟡：要先說清楚失去什麼。
**可對照的既有卡**　C5、E1。

### SS15 道具解鎖與第一次免費（復原、提示、加繩）

**觸發**　到達解鎖關（預設：復原第 2 關、提示第 3 關、加繩第 5 關、補盆第 7 關）；開局流程最後才播；同時有多個待解鎖時只播最新的一個。【APK】`prop_btn:47–54`、`juice_game_page:9568–9578`
**倫理等級**　🟢 一般。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| 0～250 | 遮罩、彈窗 | 真按鈕、標題、說明 | 遮罩＋把真的道具鈕借到彈窗上；橘黃大字標題（HINT／ROPE）＋一行白字說明；內容 0.25 秒淡入後才可點 | 【APK】`prop_unlock_dialog:69–75, 136–217`；【實測】`run_gpt/videos/L03Hint.mp4`、`run_gpt/videos/L05FreeRope.mp4` |
| 持續 | 彈窗 | 光芒、星點 | 背景光芒 16 秒一圈；核心呼吸 1.06 倍、1.1 秒；星點持續噴 | 【APK】同上 |
| 點任意處 | 彈窗 | 全部 | 0.18 秒淡出；+250 ms 盤面回亮 | 【APK】；【實測】`run_gpt/shots/RopeUnlock.png` |
| 提示示範 | 盤面 | 白手、花分身 | 白手壓住指定花（+400～601 ms）→ 拖著分身移到目標列（+700～1600 ms）→ 停一下 → 重播；不替玩家完成，收集數不變 | 【實測】`run_gpt/videos/L03Hint.mp4`（0＝1.199 秒） |
| 復原 | 盤面 | 花 | 花回到上一步位置（取樣看不到中間路徑）；角標 FREE→3 | 【實測】`run_gpt/videos/L02FreeUndo.mp4` |
| 加繩 | 盤面 | 盆位 | 右側新增白盆與白繩，原有列向左略移、間距縮小；角標 FREE→1 | 【實測】`run_gpt/videos/L05FreeRope.mp4` |
| 閒置 15 秒 | 道具列 | 提示鈕 | 提示可用時亮橘光＋循環搖晃；拿起花或按提示歸零 | 【APK】`hint_guide_tracker:5–25` |
| 【建議】 | 遮罩、道具列 | 解鎖卡 | 借真按鈕挖孔；可點延遲 0.25～0.5 秒；第一次免費；鎖格先寫「Lv.N」 | 【建議】 |

**常見做壞的樣子**　【建議】① 一關同時解兩個道具。② 提示直接幫玩家走完。③ FREE 用掉後角標不更新。
**可對照的既有卡**　C6、B5、X4、X18。

### SS16 機關開放：木門鎖與問號花

**觸發**　第 6 關木門鎖（收滿任意 3 盆才開）、第 7 關問號花（上面的花移走才揭露顏色）。首次出現時鎖輸入、暫停計時，講完規則才放行。【APK】`juice_game_page:4496–4539`
**倫理等級**　🟢 一般。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| 首次 | 遮罩 | 木門、規則 | 除木門外全部壓暗；上方「Locked Flowers」白字藍邊、兩行規則、底部「Tap to Continue」；遮罩進 250 ms、退 180 ms | 【實測】`run_gpt/videos/L06Entry.mp4`；【APK】`juice_lock_guide_overlay:42–116` |
| 每收一盆 | 盤面 | 鎖眼數字 | 原地 3→2→1 | 【實測】`run_gpt/videos/L06Phase01.mp4`、`L06Phase02.mp4` |
| 開鎖 0（GPT 7.000 秒） | 盤面 | 數字 | 變淡，+51 ms 消失 | 【實測】`run_gpt/videos/L06Phase03.mp4` |
| +101～301 | 盤面 | 圓鎖 | 偏右、往下掉；音效 `wood_unlock` | 【實測】同上；【APK】`wood_door_lock:12–28` |
| +351～952 | 盤面 | 木門 | 碎成深淺褐色長方木片，先左右分開再受重力往下掉出畫面；音效 `wood_break` | 【實測】同上 |
| 問號花揭露 0（GPT 1.636 秒） | 盤面 | 問號花 | 灰瓣後透出紅光 → +100～149 ms 紅瓣爆開 → +350 ms 新花成形 → +749～899 ms 放射光與花瓣淡去 | 【實測】`run_gpt/videos/L07Mystery.mp4`；【APK】`juice_mystery_reveal_effects:243–304`（5～8 片瓣、光暈 1.5 倍花徑、淡入 200 ms、退 800 ms） |
| 【建議】 | 盤面 | 機關 | 計數器放在機關本體上、原地遞減；解除時先撤數字、再掉鎖、最後碎開（約 1 秒） | 【建議】 |

**可對照的既有卡**　C6、C1。

### SS17 困難關入口與開局橫幅（含隨機通過率）

**觸發**　困難或超困難關、這關還沒播過。【APK】`juice_game_page:9407–9409`
**倫理等級**　🔴 高風險（通過率是亂數）。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| 首頁 | 首頁 | 關卡鈕 | 下一關入口轉紅色、底部火焰與 Hard 字 | 【實測】`run_gpt/videos/L05Unlock.mp4` |
| 開局 | 中央 | 橫幅 | 紅色標頭＋菱形花章＋白色內文帶，橫跨整個螢幕寬；Spine 進場 → 標題與副標淡入 0.25 秒 → 停 1.8 秒 → 淡出 0.28 秒 | 【實測】同上；【APK】`game_start_banner:10–19, 395–411` |
| 開局 | 中央 | 副標 | 「Only 55.96% reached the finish. Be one of them!」百分比橙色 | 【實測】同上 |
| — | — | 百分比來源 | `randf_range` 直接抽亂數：第 1～2 章 40～60%，之後依句型 15～40% 或 60～85%，顯示到小數兩位 | 【APK】`game_start_banner:40–43, 113–142` |
| 【建議】 | 中央 | 難度橫幅 | 只寫難度與這關特色（「步數較少」「新機關」），或寫玩家自己的資料（「你在 Hard 關的過關率 4/5」）；不要編造全體玩家的數字 | 【建議】 |

**可對照的既有卡**　C2、D6。

### SS18 IQ 天才頒獎

**觸發**　第 4 關起；過關時算出 IQ ≥140（起始 40＋收盆比例×60＋連擊加分）。另有保底：全收、未用道具、時間百分位 ≥60 等條件下直接擲 140～160。【APK】`iq_round_model:5–146`
**倫理等級**　🟡 謹慎（「IQ」是遊戲內分數，保底機制讓它不代表真實能力）。
**分鏡時間軸**　0 ms＝最後一格亮盤面（GPT 第 4 關 4.601 秒）。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| +84 | 全螢幕 | 暗幕、花盆 | 暗幕與戴學士帽的笑臉花盆底部出現 | 【實測】`run_gpt/videos/L04Phase08.mp4` |
| +167～384 | 中央 | 草台、花盆 | 草台出現擴大；花盆沿中軸降下 | 【實測】同上 |
| +484～567 | 中央 | 標題 | 燈泡亮、「IQ GENIUS!」亮黃字橙粗邊放大 | 【實測】同上 |
| +634～1200 | 中央 | 彩紙 | 方形彩紙與捲紙條往兩側噴 | 【實測】同上 |
| +1433～2000 | 中央 | 全部 | 停留 | 【實測】同上 |
| +2085～2234 | 全螢幕 | 全部 | 一起淡出（APK 總長 2.2 秒、2.0 秒起淡出 200 ms） | 【實測】同上；【APK】`iq_genius_feedback:5–8` |
| 之後 | 頁首 | 金幣 | 回原盤才發通關金幣（SS12） | 【實測】同上 |
| 【建議】 | 中央 | 成績頒獎 | 用可解釋的成績（零失誤、最少步數、比上次快）取代「IQ」；總長 ≤2.2 秒 | 【建議】 |

**可對照的既有卡**　C3、C4、D6。

### SS19 首頁拼圖揭片與章節計數

**觸發**　每過一關回首頁，場景拼圖揭開一片。【APK】`hex_board:115`
**倫理等級**　🟢 一般。
**分鏡時間軸**　0 ms＝格片仍乳白的最後一格（GPT `L02Enter.mp4` 2.752 秒）。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| +100～497 | 首頁 | 格片 | 邊緣先帶黃光，金色漸亮、光線由格緣外擴 | 【實測】`run_gpt/videos/L02Enter.mp4` |
| +597～698 | 首頁 | 格片 | 近白，白光中透出彩圖 | 【實測】同上 |
| +798～999 | 首頁 | 碎片 | 三角與不規則空心碎片放射飛出、淡掉 | 【實測】同上 |
| +1098 | 首頁 | 全部 | 穩定；場景計數 0/25→1/25 | 【實測】同上；【APK】`hex_reveal_effect:5–6`（隱片 300 ms、揭片 1000 ms），音效 `outerloop_pieces_unlock` |
| 【建議】 | 首頁 | 長期目標 | 每關揭一片、約 1 秒；計數「N/總數」常駐在場景下方 | 【建議】 |

**可對照的既有卡**　X8、C3。

### SS20 排行點數飛到右上角計數（先金幣、後排行）

**觸發**　排行開放後，局內把收集物（本次是麋鹿，收進頁首收集架的蝴蝶結框）收齊；過關流程依序跑完金幣入帳、金豬之後才演這段。【APK】`game_end_flow:28–31, 39–45`（WinCoinReward → BonusPigSmash → RankCollectFly，逐步等待）
**倫理等級**　🟢 一般（演出本身）。排行對手是本機機器人，見 D1 的 🔴 與透明替代。
**分鏡時間軸**　0 ms＝金幣還在滾的一格（GPT `L12Phase09.mp4` 24.302 秒，1583）。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| 0～250 | 右上 | 金幣 | 通關金幣入帳 1583→1600；這時排行計數**還沒出現** | 【主持人核對】H6 |
| +552～652 | 右上 | 排行膠囊 | 白底膠囊（收集物頭像＋數字）從螢幕右緣滑入金幣膠囊正下方，顯示上一局累計 10；APK 為 300 ms、三次方緩出，實機約 100～150 ms 就看得到停好 | 【主持人核對】H6；【APK】`rank_collect_bar:12, 57–66` |
| +1100 | 頁首 | 收集物 | 從收集架上那一格（不是盤面）一顆顆出發，每顆間隔 80 ms（實機約 83～100 ms）；一局幾分就飛幾顆，空中最多 8 顆 | 【主持人核對】H6；【APK】`rank_collect_fly_layer:7, 60, 108–110, 123–125` |
| 每顆 0→600 | 頁首前 | 收集物 | 二次貝茲短弧飛到膠囊圖示：600 ms（QUAD IN_OUT），控制點＝中點＋(±80, +20～+120)；大小隨機 0.8～1.2 倍、不旋轉；最後 200 ms 淡出；身後金黃色拖尾約 200 ms | 【APK】`rank_collect_fly_layer:30–37, 271–291`、`rank_collect_trail:73–90`；【實測】FX40（彎曲金黃光尾）；【主持人核對】H15（Neon 第 11 關：第一顆 6.11 秒離框、6.60 秒膠囊跳 1，看得到的飛行約 0.5 秒；拖尾金黃，APK 的粉色只用在出發與抵達閃光） |
| 長距離時 | 頁首前 | 收集物、光帶 | 框在收集架左側、離膠囊約 250 px 時，各顆沿同一條近乎直線的右上斜線排隊飛，整段路徑鋪一條寬的金黃色光帶，從框連到膠囊；±80 px 的隨機偏移在長距離下看不出 | 【主持人核對】H8（`L17Phase13.mp4`，該段掉格，只看路徑不量間隔） |
| 每顆抵達 | 右上 | 膠囊 | 數字 **+1**（直接換字不滾）＋數字 1.16 倍 80＋80 ms；圖示下壓 25 ms→回彈 45 ms→歸位 90 ms；落點閃光 400 ms＋3～6 顆星點（壽命 500 ms） | 【APK】`rank_round_tracker:171–182`、`rank_collect_bar:15–16, 140–149`、`rank_collect_impact:6–28`、`rank_collect_fly_layer:42–52, 355–457`；【主持人核對】H6（11→21 約 95 ms 一跳） |
| 最後一顆到 | 右上 | +N 浮字 | 「+10」由膠囊旁往上 56 px，650 ms 先快後慢、後半淡出 | 【APK】`rank_collect_bar:14, 97–115`；【實測】FX40（+1735 ms 顯示 10 與 +10） |
| 再 +650 | 右上 | 排行膠囊 | 向右滑出，300 ms 三次方緩入 | 【APK】`rank_collect_bar:13, 68–76` |
| 實驗組 | — | 加速版 | AB `rank_settlement_animation_mode`＝1／2：一次全發、錯開 ≤60 ms、飛 500 ms，只有首末兩顆打圖示、末顆才響；預設不走 | 【APK】`rank_collect_fly_layer:8–10, 147–153`；`rank_round_tracker:179–182` |
| 【建議】 | 右上 | 新貨幣 | 新貨幣用**自己的膠囊**、等前一種貨幣入帳完才滑入；從「玩家剛看到它被收集的位置」出發，近距離短飛＋一顆一跳；跳數超過 10 時把間隔壓到 60 ms，總長不超過 1.5 秒 | 【建議】 |

**幀率注意**　出發間隔是逐影格累加的（`rank_collect_fly_layer:60, 123–125`）：遊戲掉到 2～3 fps 時（第 31 關起盤面底部多了橫幅廣告），實機變成每 300～430 ms 才跳一次，整段拖到 6 秒。【主持人核對】H13。【建議】移植時用真實時間計時，並設總長上限（例：最多 1.5 秒，超過就加快間隔）。
**音效／震動**　【APK】每顆抵達 `rank_collect`（0.157 秒、峰值 −13.1 dBFS，刻意壓小聲）；這段沒有震動。【建議】ASMR 風格：輕柔清脆的「嗒」，每顆音高往上半音、最後一顆加極短的亮尾；不要和金幣聲同音色。
**常見做壞的樣子**　① 排行點數和金幣搶同一個角落、同時入帳，數字看不清。② 一次跳完 +10，看不出「這局貢獻了幾分」。③ 飛行距離長、每顆 1 秒，十顆就拖 3 秒以上。
**可對照的既有卡**　D2、A1、F1；必做 M4（先到再加）。

### SS21 排行結算頁：前三名、名次列滑入、自己那列往上爬

**觸發**　SS20 結束 → 收起橫幅 → 花朵淡出 → 開排行結算頁；每局都出（排行開放後）。【APK】`game_end_flow:39–45`、`rank_game_finish_page`
**倫理等級**　🟢 一般（演出本身）。榜上 49 人是本機機器人、玩家一領先就有人補分追上，見 D1、D5 的 🔴。
**分鏡時間軸**　進場用 GPT 第 11 關（`L11Phase07.mp4`，0 ms＝26.599 秒）；一般列的升名段用 Neon 第 11 關（`run_gemini/videos/R11Final.mp4`，50→47 名，H14），下表時間欄寫 APK 預設值（50→47 名、+10 分），實測寫在來源欄；衝進前三用特殊挑戰影片（H11），已在第 1 名用第 30 關（H10）。

| 時間 (ms) | 圖層 | 元素 | 動作 | 來源 |
|---|---|---|---|---|
| +617 | 頁首 | 標題、倒數 | 「Level 11」原位換成白字綠邊「Leaderboard」，IQ 條換成賽季倒數膠囊（HH:MM:SS） | 【主持人核對】H7；【APK】`rank_game_finish_page:197–200` |
| +617～754 | 全螢幕 | 暗幕 | 盤面壓暗，APK 220 ms（Sine Out），實機約 140 ms 看得出暗完；盤面仍隱約可見，沒有換頁 | 【主持人核對】H7；【APK】`rank_game_finish_page:14, 937–941` |
| +754～1517 | 全螢幕 | — | 只有暗幕與標題的留白約 0.76 秒（載入頭像與列，時長不固定） | 【主持人核對】H7；【APK】同上 240–276 |
| +1666～1799 | 上半 | 前三名卡 | 由下往上浮 60 px（兩側）／80 px（第一名，晚 60 ms），0.95→1.02→1.0 倍、淡入，共 480 ms；中金較高、左銀、右銅，都有皇冠與禮物 | 【主持人核對】H7；【APK】`rank_finish_podium:13–21, 353–385` |
| +1799～2099 | 下半 | 名次列 | 自己上下 8 列內的可見列從右側滑入：每列 300 ms 三次方緩出、由上往下錯開 50 ms（實機約 75 ms）；自己那列整列綠底 | 【主持人核對】H7；【APK】`rank_list_view:969–1028` |
| +2850～ | 自己那列 | 分數 | 6 顆收集物飛進自己列的分數格，每到一顆加 ceil(剩餘÷(剩餘顆數＋1))、圖示衝擊 160 ms、`rank_collect`；**分數加完才開始升名** | 【主持人核對】H7；【APK】`rank_source_collection_fx:56–119`、`rank_game_finish_page:325–337` |
| 升名 0～300 | 自己那列 | 替身列 | 複製自己那列浮在上層、亮外框＋上升箭頭粒子；上移 22 px（300 ms 三次方緩出）；上下其他列同時往空位收攏 100 px；`rank_rise_begin`＋`rank_item_shrink`、輕震 | 【APK】`rank_list_rise_anim:7–10, 42–63`；`rank_item_view:658–690`；【主持人核對】H14：+500 ms 外框亮黃光、略浮起，榜單開始往下捲 |
| 300～1236 | 自己那列 | 越過 | 逐列越過：一般每列 156 ms，最後兩列 312、468 ms（末段自然減速）；每越過一列在段中點播 `rank_over_item_N`（第 10 列起固定）、名次數字減 1、以右下角為軸傾斜 5°／2.5° 交替；榜單同步線性捲向新名次置中 | 【APK】`rank_list_rise_anim:12–23, 134–214`；【主持人核對】H14：每越過一列往右上傾斜約 5° 再回正，名次 50→49（+1098 ms）→48（+1498 ms）→47（+1800 ms），第一次傾斜時仍顯示 50 |
| 1236～2016 | 自己那列＋被越過的列 | 落下與讓位 | 替身落到新名次位置 780 ms（QUAD OUT）；被越過的列這時才一起往下讓一格（約 200 px），由上往下每列晚 80 ms、回彈 1.15（BACK OUT） | 【APK】`rank_list_rise_anim:5, 9, 87–99`、`rank_list_view:1256–1279`；【主持人核對】H14：+1800～2369 ms 停在第 47 列、下方三列重新排好；抬起到落定約 1.8～1.9 秒；+2997 ms 懸吊卡「Well done! You climbed 3 places!」與 Continue 一起出現 |
| 2016 | 自己那列 | 著地 | 外框與箭頭收掉、列上星點粒子、`rank_rise_landed`、輕震 | 【APK】`rank_list_rise_anim:102–111`、`rank_row_land_burst_fx:5–7` |
| 之後 | 上方 | 懸吊卡 | 白卡從畫面上方滑下 350 ms（三次方緩出）：「Every step counts! You climbed 3 places!」，數字綠 #0aa733；文案依結果分 7 種（掉名、登頂、第 2／3、進升級區、上升、不變） | 【實測】FX41；【APK】`rank_game_finish_page:673–742`、`rank_encourage_rule:93–154` |
| 條件式 | 中央 | 鼓勵大字 | 升超過 5 名、進前三、離開降級區或進升級區才出：Amazing!／Awesome!／Bravo!／Moving Up!／On Fire! 隨機，播到 0.5 秒停格 0.8 秒再播完 | 【APK】`rank_game_finish_page:597–623`、`rank_encourage_rule:157–171` |
| 最後 | 下方 | Continue | 全部演完才淡入 300 ms（線性），同時開放拖動榜單；按下立即關頁、回盤面接花車結算（SS13） | 【APK】`rank_game_finish_page:345–365, 788–847`；【實測】FX41（續片 1.017 秒已回原盤） |
| 名次沒變 | 自己那列 | 放大回彈 | 1.12 倍 150 ms＋150 ms 回、`rank_finish_rise`、震兩下、停 500 ms | 【APK】`rank_list_rise_anim:117–131` |
| 衝進前三 | 自己那列→頒獎台 | 飛上台 | 實測第 5→3 名：分數先 76→80（+165 ms）→ 整列提亮、+881 ms 抬起發光 → 上移到第 4 名（約 200 ms）停一下 → +1332 ms 往上飛出列表 → 原第 3 名從上方滑進第 4 名 → 自己的頭像 +1467 ms 從銅卡上方落下、+2032 ms 落進卡並閃白掃光 → +2248 ms 懸吊卡滑下、+2348 ms 金字「Moving Up!」＋彩帶。APK：頭像從台上方 300 px 落下（400 ms 加速、100 ms 壓扁、167 ms 回彈）、台面掃光 750 ms、台面下沉 12 px 回彈；8→3 名全長約 2.0 秒 | 【主持人核對】H11（`Challenge17Claim.mp4` 8.3～11.4 秒）；【APK】`rank_finish_motion:38–105`、`rank_finish_podium:548–751`、`rank_podium_sweep_fx:56–118` |
| 已在第 1 名 | 頒獎台 | 金卡、皇冠 | 實測第 30 關：壓暗約 0.1～0.2 秒，前三名卡 +466～632 ms 浮起定位；收集物堆在金卡分數膠囊上彈跳約 1.1 秒，分數 225→231→233→234→235（每跳越來越小）；金卡整張提亮掃光 +3167 ms，大皇冠 +3417 ms 從卡上方重新飛入、金色星點。名次沒變就不播上升 | 【主持人核對】H10（`L30Phase21.mp4` 22.5～26.0 秒）；【APK】`rank_crown_animator:5–132`、`rank_source_collection_fx:56–119` |
| 實驗組 | — | 加速／可跳過 | `rank_settlement_animation_mode`＝1：升名 1.2 倍速；＝2：開頁就能按 Continue，按下凍結並 120 ms 淡出；預設都不走 | 【APK】`rank_settlement_animation:5–11`、`rank_game_finish_page:205–208, 825–847` |
| 【建議】 | 自己那列 | 升 N 名總長 | 抬起 300 ms → 越過 156×(N−2)＋780 ms → 落下 780 ms；N≥10 時把每列壓到 80 ms，總長控制在 2.5 秒內；被越過的列「落下時才讓位＋回彈」，比逐列推開更乾淨 | 【建議】 |

**版面**　【APK】前三名區佔上半（top 190～970），名次列 6 列可見、列距 200、上下邊緣淡出 64 px；升級區橫幅放在第 15 名之下「1-15」、降級區橫幅放在第 41 名之上「41-50」（50 人：升 15、降 10）。`rank_game_finish_page:26–36, 95–122`、`rank_zone_banner:21–47`、`rank_settle_logic:8–42`。【建議】自己那列用整列實色底＋白字深框，不能只靠箭頭；名次數字至少螢幕寬 4%。
**音效／震動**　【APK】越過音 `rank_over_item_level_1～10`（各 1.32 秒、峰值 −6.4～−11.2 dBFS，越後面越高），著地 `rank_rise_touch_target_rank`（−4.4 dBFS）；震動只在開始上升與著地各一下。【建議】ASMR 風格：越過音用一串往上走的木琴或玻璃輕敲，每越過一人升一階；著地一聲柔和的低頻「咚」＋一點閃亮尾音；整段不要放鼓聲。
**常見做壞的樣子**　① 名次直接換數字，沒有「越過別人」的過程。② 被越過的列一列列被推開，畫面亂跳。③ 升名演出還沒完就能按 Continue，玩家沒看到自己升了幾名。④ 每局名次沒變也播完整升名。
**可對照的既有卡**　D3（補上 Meowdoku 沒錄到的換位細節）、D4、D1；SS20。

## 修訂紀錄

歷次審查與修訂的逐條紀錄、當時另列的待確認項目，見 [changelog.md](changelog.md)。
