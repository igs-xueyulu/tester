# 修訂紀錄

本檔收錄三份大型規格檔的歷次審查與修訂紀錄（2026-12-04 從各檔檔尾移出）。規格內容以各檔正文為準；這裡只記「改了什麼、為什麼、誰審的」。當時連結的審查清單工作檔沒有收進 skill，已改成純文字。

## 目錄
1. 機制目錄（mechanism-catalog.md）
2. 動態與特效規格（motion-fx-spec.md）
3. UI 與聲音規格（ui-audio-spec.md）
4. 2026-12-04 結構整理（Sort Streak 加入時）

## 機制目錄（mechanism-catalog.md）

**2026-12-03 Royal Match 擴充**　新增 X7～X12 六張卡、「既有卡可補的 Royal Match 實例」與組合包六。資料來自 GPT 6.2 Astra 實玩 Royal Match 40700 主線 1～30 關（165 段影片）；續步報價、第二層失書提示、生命回復、區域寶箱、錢包對帳、國王盃名次、每日獎節點、卡冊門檻等 14 項由主持人逐張截圖與逐格抽查核實。之後與 Gemini 4 Neon 的實玩（第 1～11 關、第一場夢魘、第一、二區裝修）對照：X7 補入第 1 關不能略過、第 2 關起可 Tap to Skip，略過後達標到可按 Continue 由約 15 秒縮成約 6 秒且金幣照額（+61），原「跳過照樣發同額（未驗證）」改為已驗證；Reward 的計數方式抽格確認為每枚幣 +1；首頁大星的純飛行約 0.27～0.30 秒。既有卡實例 B3 的失敗時序依第 10 關兩支影片的時間差（2.128 秒）統一為橫幅約 0.23～0.31 秒、面板約 2.7～2.8 秒。X8 補入寶箱後的全景、New Area 鈕與「施工鏡頭固定」的核對，X12 補入盤內紅 X 略過與剩步不轉特效；X8～X12 的數字與 Neon 結果沒有衝突（夢魘同為 +101，星飛向任務鈕 Neon 約 750 ms、GPT 約 800 ms），數字未改。修改前的檔案備份為 `RoyalMatch檢測/skill_draft/mechanism-catalog.before_neon.md`，抽格核對圖在 `RoyalMatch檢測/skill_draft/verify/`。

依 GPT 審查清單（審查工作檔，未收進 skill） 逐條回查原始截圖、錄影索引、雙邊報告與 APK 拆包腳本，並同步套用主持人統一決議。全數 **66 條**審查意見經查證皆有具體原檔依據，**採納 66 條、不採納 0 條**（其中第 16、39、62 條依主持人統一口徑落實分級、風險邊界與 X1～X6 編號對齊）。

**主持人統一口徑同步項目**
- **倫理等級**：`B4` 維持 🟡 謹慎（僅限純安撫框架，並明註「搭配本機假數字時屬於 D6 🔴」）；`D4` 維持 🟡 謹慎（明分純預覽展示 🟢 vs 附不活躍扣星／離線丟獎懲罰 🟡）；`F2` 由 🟢 調整為 🟡 謹慎（純看門狗補發 🟢，帶損失壓力之續命／補簽接點 🟡）。
- **擴充編號統一**：全套規格統一為 `X1` 防誤觸手勢保護、`X2` 花紋無障礙、`X3` 單關微評價、`X4` 錯後救場與復原道具（Undo／Heal）、`X5` 無金幣直給經濟、`X6` 目標槽重排（已補上精簡卡並於檔頭、A1、組合包一完成交叉對齊）。
- **F5 過關後層序**：修正為活動禮盒直接覆蓋在已出現的一般勝利頁上，按 `Collect` 後回到同一張勝利頁（對齊 `Harvest69.mp4`、`Harvest99.mp4`、`Collect99.mp4` 與 E3、`motion-fx-spec.md`）。
- **A/B 與單次觀察界線**：僅見於單一安裝或單輪測試的現象均改標「某組別」或「本次觀察」，不推論為全體玩家固定規則。

| 審查編號 | 機制 | 處理結果 | 修訂內容與查證依據 |
|---:|---|---|---|
| 1 | A1 | 已改 | 首隻 `+576` 與次隻 `+672` 改引 `04_prop_hint_L15.mp4 5.5s`、`05_prop_locate_L15.mp4 1.2s`；Lv.14 片段標為自第 3 連擊 `+768` 起；`1.5s` 標為末格至總分穩定觀察；`0ms` 輸入鎖改列【建議】；飛星 `0.57s` 保留【APK】(`combo_feedback_view.gdc.txt`)。 |
| 2 | A1 | 已改 | 將「非整數」全面改為「非整百的整數」，並註明沿用整數計分（`score_encourage_config.gdc.txt` 常數 `576/96/1440`）；若另需小數分數須自訂顯示與取整規則。 |
| 3 | A2 | 已改 | 拆分維護 `localComboCount` 與 `persistentComboCount`（含 `LOCAL/CONTINUOUS/DAILY/WEEKLY/MILESTONE` 重置邊界，`persistent_combo_state.gdc.txt`）；分列 Lv.14 實拍詞階與 APK 的 Hard／日文／跨關詞庫（`combo_text_config.gdc.txt`）；益智版無逾時改列【建議】。 |
| 4 | A2 | 已改 | 邊光退光時點 `0.733–1.100s` 改引 `combo_feedback_view.gdc.txt`（`_COMBO_BORDER_FADE_TIMES` 第 55、693–700 行，淡入 `0.3s`），並與上一列實測連擊詞可見約 `1.0s` 分列。 |
| 5 | A3 | 已改 | 分列開始變淡（約 `0.6s`）與完全退出（約 `1.0s`，`run_gpt/report.md` 第 25 行）；註明 `FullMarkTracker.collect_new_units()` 可回報多個完成單元，單步表現層合併為 1 個 `Clear!` 列【建議】且資料層保留全部完成單元。 |
| 6 | A4／X4 | 已改 | 統一 A4 與 X4 口徑：僅 `Undo` 標【實測】還原錯格、補魚且首次試用不扣庫存（`UndoAndError31.mp4`）；`Heal` 道具與限時 `60s` 治癒掛件（`VALUE_HEAL`、`VALUE_HEAL_WIDGET`）各列【APK】並註明未錄到操作後畫面，且將三輪安裝實見與 APK 四組分開。 |
| 7 | A4 | 已改 | 筆記白叉標為維持至玩家清除或規則更新；另拆列【APK】近期標記強調特效 `RecentMarkEffectConfig`（含 `CONTROL` / `AUTO` `HOLD_DURATION_SEC = 1.4s` / `KEEP` 分組），不套用到所有筆刷。 |
| 8 | A5 | 已改 | 拆列「多隻貓非同步眨眼、轉動眼珠【實測】」（`01_place_combo_L14.mp4`）與「`CellView._IDLE_INTERVAL = 5.0s` 待機計時常數、`SpineIdleGuard` 負責可見性與休眠【APK】」，註明未量測單隻連續眨眼週期。 |
| 9 | A6／A3／B1 | 已改 | 對齊 `motion-fx-spec.md`：定為每次輸入選單一觸覺事件（同手落子與 Clear 共用一次觸感、錯放打樣預設單擊頓挫，雙段震改列 A/B 變體），並區分 APK 事件等級與真機實際感受（待實測）。 |
| 10 | B1 | 已改 | 改為「本次主線實測與預設配置為 3 命」，實作從當關規則讀取生命上限；`HealthPointsRuleConfig` 依區間、`board` 或 `inf` 解析能力僅列【APK】，不稱實機遇過。 |
| 11 | B2 | 已改 | 剩 1 命挖空警告遮罩列【實測】；`Safe!`（`NearDeathFdbConfig`）與 `Good Eye!`（`WrongZoneFdbConfig`）各列所需啟用實驗分支與盤面事件【APK】，顯示位置與時長留列【建議】。 |
| 12 | B3／C5／D2／F2 | 已改 | 修正未實機點擊激勵廣告卻標【實測】之處：【實測】限寫失敗頁選項與承諾及免費 `Restart` 結果；廣告播畢補魚、留盤與保倍率改列【APK】並註明待實機確認。 |
| 13 | B3 | 已改 | 消除 0.8s／1.0s 內部矛盾：原作僅記錄片內 `4.5s` 半透明、`5.5s` 全亮（Lv.31 `2.7s→3.5s`）且未量最早可點；移植版統一要求免費 `Restart` 與廣告選項同步可操作，另列視覺淡入供 QA 分測顯示與命中。 |
| 14 | B3／B4／D2 | 已改 | 於 B3／B4／D2 同一列補齊免費重開完整狀態：同題盤面、3 魚補滿、錯記清空、**局內 `Score` 歸 `0`**（經 `run_gpt/shots/R17_restart.png` 核對）、當期排行累積魚保留、倍率回 `×1`，並於 B1 區分單次錯放保留分數。 |
| 15 | B4 | 已改 | 查驗 `run_gemini/shots/v14b_03.png` 確為首頁畫面，已移除錯誤引用；`LastFish31.mp4 6.8s` 標為影片內出字時點，原作停留時長標待確認，`1.8s` 歸入【建議】。 |
| 16 | B4／D6 | 已改 | 依主持人統一口徑維持 B4 🟡（僅限純安撫框架，並明註原作本機隨機比例屬於 D6 🔴）；刪除無樣本的「多數挑戰者都在第 3 次抓到節奏」，純安撫改寫為「生命已補滿，再試一次」等可核對文案，引用群體行為須附同關樣本與期間。 |
| 17 | B4 | 已改 | 依 `start_toast_text_pool.gdc.txt` 與 `normal_start_toast_text_config.gdc.txt` 更正結構：`G1～G4` 為實驗文案族，`first/retry/special` 為進關時機（無道具屬個別條件），`is_hard` / `has_hard_pool` 另有獨立判斷，不與重試互斥。 |
| 18 | B5 | 已改 | 按 `Apply` 結果分流：補排除叉僅更新白叉標記（Lv.31 `ThreeTools31.mp4`），揭貓才走 A1 計分（Lv.15 `04_prop_hint_L15.mp4`），有單元完成事件才走 A3 `Clear!`；並分項說明 Hint、Locate、Mouse。 |
| 19 | B5 | 已改 | 實測限寫開局閒置約 `10s` 見工具脈衝；`PropHighlightConfig` 補列固定、隨機、死盤、開局靜默窗等【APK】變體；依線索充分度擇優推薦改列【建議】。 |
| 20 | B5 | 已改 | 修正三消移植例中「L／T 型炸彈」與「彩虹球」文案矛盾，改為先查該遊戲配方表，並由同一份資料同步產生圖示、說明文案與 `Apply` 執行動作。 |
| 21 | C1 | 已改 | 移除「首破更大尺寸必縮」與「固定兩大一中」為原作規則之敘述（Lv.1–3 為 `4→5→6`、Lv.98–100 連三盤 `10×10`、`7×7` 僅見 Lv.62）；以 Lv.5→6、Lv.9→10、Lv.62→63 為實測回落樣本，固定 2:1 與每 30–50 關插小盤改列【建議】，盤面尺寸與官方難度標籤分欄。 |
| 22 | C1 | 已改 | 修正「Lv.11 起預置輔助歸 0」過度推論，改寫為前 10 關有預置、第 11–30 關無、後期部分關卡再出現（核對 `HarvestRewards51.mp4`、`Board101.mp4` 均見 1 隻預置貓），不單以關號永久關閉輔助。 |
| 23 | C2 | 已改 | 修正離一錯誤：將「第 N−1 關查 N+1 關」改為按鈕預告與進關載入共用 `targetLevel = currentLevel + 1`（例如 Lv.29 結算查 Lv.30）。 |
| 24 | C2／C5 | 已改 | 消除 3–4s／3.5–5.5s／5s 矛盾：拆分展盤、選配描邊（Lv.35 無此段）、選配爪印與橫幅；分列 Lv.30（`1.8s–8.2s`，約 `6.4s`）與 Lv.35（`1.8s–7.0s`，約 `5.2s`）實測起終點，另定移植預算並註明首次可操作時刻未量測。 |
| 25 | C3 | 已改 | 修正 Lv.100 徽章出現至 `Continue` 全亮時間差為 `1.48s→3.72s = 2.24s`（僅量亮度，最早可點另測；補 APK 延遲 `1.867s`＋淡入 `0.333s`）；剩餘關數改公式 `nextThreshold - currentThreshold`（20→50 顯示 30 關、100→150 顯示 50 關）。 |
| 26 | C4 | 已改 | 依 `pass_text_strategy_v3.gdc.txt` 與 `pass_anim_cat_config.gdc.txt` 更正：先選關型與首通／重試等情境再由成對 `_pick_pair` 取標題／內文，動作按權重或輪替抽選（非 6 個獨立 APK 池）；6 種姿勢列為觀察清單，並註明 Lv.35／Lv.125 同用 `Phenomenal` 不能單憑詞彙判零錯或關型。 |
| 27 | C4 | 已改 | 分別記錄兩支影片之計時零點：Lv.31 自 `1.2s` 見貓至 `2.2s` 按鈕全亮約 `1.0s`（`0.7s` 仍在榜）；Lv.14 自 `0.7s` 點繼續至 `2.9s` 按鈕全亮約 `2.2s`。 |
| 28 | C4 | 已改 | 核對 `run_gpt/report.md` 第 186–188 行確有 Lv.23–24 連兩關螢光棒、Lv.24–25 連兩關 `Stellar`；修正為原作可能連續重複，將「最近 2–3 局禁止重複」移列【建議】。 |
| 29 | C5 | 已改 | 移除「穿透略過」，對齊 `motion-fx-spec.md` 改為允許點擊略過，但由爪印覆蓋層消耗該次觸控並待手指放開後再接收新的棋盤輸入。 |
| 30 | C6／E2／E3 | 已改 | 拆開「功能資格」「首頁入口」「實際教學觸發」：明確標出老鼠 Lv.21 入場試用、Undo 實驗組 Lv.31 錯後才亮 `Free`（無第 4 格組仍 3 格）、日挑多組解鎖、收穫祭 30／50 關與活躍日數條件，並與金魚邀請分列。 |
| 31 | C7 | 已改 | 修正「獎勵翻倍」錯誤：明寫一命、一錯即敗、首盤 7×7，零錯後 1 金魚換 `5` 魚再乘倍率（×5 為 `+25` 魚，相對普通滿命 `+15` 魚為 **`5/3`** 倍，另加 1 派）；後續盤型循環（7/8/9/10）與 `1.5` 倍配置另列【APK】。 |
| 32 | C7 | 已改 | 依 `golden_fish_skip_gate.gdc.txt` 與 `golden_fish_skip_config.gdc.txt` 更正：補入邀請頁立即略過與首次進場 1 金魚換多魚教學（`GoldenFish55.mp4`）；局中跳過改為區分入場無操作閒置 `30s`（`entry_idle`）與操作後思考閒置 `180s`（`thinking_idle`）且依分組生效，正常操作不誤觸。 |
| 33 | C7／組合包二 | 已改 | 保留 Meowdoku 關號作案例，移除「前 20 關絕對不可插入」之跨類型硬門檻；跨類型移植與組合包二改以可觀察熟練條件（如捕魚完成首次瞄準與結算、派對賽完成教學場）與安全停點可略過邀請表述。 |
| 34 | D1 | 已改 | 分列入帳前與入帳後名次：保留領先時身後 `2–15` 魚為部分情境樣本，並補記 Lv.30 結算第 1 後於 Lv.31 入帳前曾列第 4、入帳後回第 1（`RankSettlement31.mp4`、`Victory31.mp4`）；固定差距上限與保送冠軍移列移植【建議】。 |
| 35 | D1 | 已改 | 明定「非同步真人歷史榜」僅依實力選樣、嚴格保留原始分數並標明統計期間，徹底排除動態補分；僅在榜列與規則頁明示為電腦／NPC 之對手才可使用動態配速。 |
| 36 | D2 | 已改 | 移除未跨期驗證的「永久保留」承諾，限寫「免費重開只重置倍率、局內分數歸 0，不倒扣當期既有魚數」；跨賽期之當期魚、段位星與歷史紀錄改列各自規則。 |
| 37 | D3 | 已改 | 以相同起終點分列衛冕與升位：Lv.100 衛冕自 `6.52s` 進榜至 `8.39s` 可繼續為 **`1.87s`**（`Rank100.mp4`）；Lv.14 升位自 `7.5s` 進榜至 `11.8s` 登頂約 **`4.3s`**（明註 `11.8s` 為登頂瞬間非可繼續點）。 |
| 38 | D4 | 已改 | 區分「介面預告【實測】」與「跨期發放規則【APK】」：保留各名次預告星數與禮盒數值，明記截至 Lv.200 仍為 Iron 0 星、賽期尚餘近 20 小時（`FinalLeague200.mp4`），實際入帳、升段與 AD 雙倍領取待跨期驗證。 |
| 39 | D4 | 已改 | 依主持人統一口徑維持 D4 總體標記 🟡，同時依審查建議於總覽與正文註明「純預覽展示 🟢，附不活躍扣星或離線丟獎懲罰時 🟡」，預覽以已獲得／尚未解鎖區分，衰減與到期規則於實作前單獨決策。 |
| 40 | D5 | 已改 | 拆分互動事件 `targetType` 與 `targetId`：排行頁「讚玩家」（`Ares just liked you ❤️`）才更新個人愛心；勝利頁「讚關卡」（`VB74SM just liked this level`）僅更新該關評價不增個人愛心，兩者可共用彈幕動畫。 |
| 41 | D5／D6 | 已改 | 移除超出實測與拆包結論的「違反多國法規」「100% 合規」絕對宣稱；保留 🔴 並具體說明誤導原因，要求標示資料來源、期間與真人／NPC 身分，法律與商店合規另列依地區、條款與版本核對。 |
| 42 | D6 | 已改 | 依 `pass_text_strategy_v3.gdc.txt`、`pass_text_stats.gdc.txt`、`daily_stats.gdc.txt` 拆列四類畫面與來源：① 開局抽樣（`StartToastTextPool`）、② 主線結算（`PassTextStats` `_P90_BY_SIZE`，如 Lv.18 `Beat 97.6%`）、③ 日挑耗時分位（`DailyStats` `_norm_cdf`／錨點曲線）、④ 日挑參與人數（`DcPlayersCount`）；透明替代亦對應同一母體。 |
| 43 | E1／E6 | 已改 | 修正 E6 推播「再過 2 關就能拿第 3 天禮盒」與 E1 每日限打卡一次之衝突，改為依當前分組與已打卡日期判斷，今日未完成才提示完成首勝，距禮盒改算剩餘有效打卡天數；E1 參數表同步補齊 `GROUP_FULL_7` 與 `VALUE_NO_REWARD` 等分組。 |
| 44 | E2／G2 | 已改 | 核對 `dc_level_config.gdc.txt` 確含分級、隨機與評分下限等分支；原作限寫日期盤、碼表、共用道具與兩次實測 10×10 觀察，「同日期同題種子並排除個人 DDA、排行先核對題目與規則版本」改列公平競速版【建議】。 |
| 45 | E3 | 已改 | 修正捕魚移植例在即時瞄準中場上彈箱遮擋問題，改為達標即後台記帳並於漁場顯示不擋瞄準之輕提示，待換波、回合結束或玩家主動點擊禮物時再開箱。 |
| 46 | E3 | 已改 | 依 `thanksgiving_event_system.gdc.txt`（`is_open`、`livingdays`、`minimum_livingdays`）與 `home_companion_cat_config.gdc.txt` 補齊開放資格四條件（具活動分組、有效日期、勝場門檻、適用活躍日數），分列【實測】與【APK】。 |
| 47 | E4 | 已改 | 分列【實測】收穫祭伴貓外觀與入口，與【APK】`HomeCompanionCatConfig` 獨立分組（常駐罐頭、飽食度、萬聖節、收穫祭）；更正 `home_companion_cat_manifest.json` 僅列 2 皮（3 套皮常數在 `home_companion_cat.gdc.txt`），不以收穫祭 30／50 勝門檻反推所有伴貓，共用骨架與活動後自動切換列移植【建議】。 |
| 48 | E5 | 已改 | 門檻統一改為日曆日差 `gap_days >= 3`（消除「超過 3 天」落差）；拆開歡迎頁（`ComebackGate`）、選題保護（`ReturneeLevelPolicy`）與回流獎勵（`ReturnRewardConfig` 含贈魚與機率分組）三套條件；指定道具、免廣告與局數改列【建議】；刪除無樣本之「90% 永久卸載」。 |
| 49 | E5／G2 | 已改 | 修正回流捕魚與 PvP 移植例暗改個人捕獲率或匹配對手的衝突：回流禮與單機／自選暖身維持 🟢，競技房與有價值獎勵之公共漁場一律維持公開一致規則，改送固定體驗資源或不計排名練習場（與 G2 對齊）。 |
| 50 | E6 | 已改 | 分列【實測】Android 權限拒絕回載入頁（`Notify41.mp4`）、【APK】19:00 連勝排程與洗牌抽詞（不保證跨日永不重複，`streak_push_scheduler.gdc.txt`）、【建議】賽季提醒與落地頁；實際送達、聲音、橫幅外觀與點擊落地頁標待確認。 |
| 51 | F1 | 已改 | 依 `inter_unlock_memory_config.gdc.txt`（`OS.get_memory_info().get('physical')`、`300`）修正為「裝置實體總 RAM ≥300 MB」【APK】；即時可用記憶體防閃退另立【建議】並要求分別記錄兩值。 |
| 52 | F1 | 已改 | 依 `run_gpt/report.md` 第 251 行與 `MaxClose52.mp4`、`MaxReturn55.mp4` 補齊兩種恢復情境：正常關閉續播預定關卡，以及片尾停住強制重啟後須回原關且關號、連勝與已入帳獎勵皆可核對。 |
| 53 | F2 | 已改 | 依 `unikit_manager.gdc.txt` 與 `ad_reward_restored_page.gdc.txt` 重寫看門狗狀態機：以同一 `show_id` 區分待查／已取得資格／已入帳，30 秒逾時僅觸發查核而非盲發；明確定義 `Collect` 單一入帳語意，重進或晚到回呼均冪等防重發。 |
| 54 | F2／B3 | 已改 | 依主持人統一口徑將總覽表與 F2 卡片倫理等級改為 **🟡 謹慎**：明分純交易漏獎補發 🟢，涉及保連勝續命／補簽／延後免費出口等損失框架接點 🟡，須清楚揭示交換內容並讓免費出口與廣告同步可用。 |
| 55 | F3 | 已改 | 刪除對自動續訂商品「永久去除廣告」之錯誤承諾，全面改為「訂閱有效期間免除指定插頁與橫幅」並明列週／月／年續訂週期（`purchase_define.gdc.txt`）；首 Session 未見入口列【實測】，後續入口依 `IsVipConfig` 分三組列【APK】（不承諾人人第二次開啟必見）。 |
| 56 | F4 | 已改 | 依 `in_app_review_manager.gdc.txt` 補齊原生 API 單向請求邊界（無法回報是否顯示、取消或提交）；改為分開記錄「自製卡被關閉」與「已請求系統評分」時點作頻控，原生卡未顯示亦不阻塞流程且不把未知狀態誤記為已評／拒評。 |
| 57 | F5／E3 | 已改 | 依主持人統一口徑修正總覽表與 F5：數值優先權僅管首頁彈窗排隊；局後依條件走排行→里程碑（若有）→一般勝利頁，收穫祭禮盒**覆蓋在已出現的勝利頁上**，`Collect` 後回原勝利頁（補入 Lv.69 片內 `2.52s / 3.86s / 6.31s` 證據）。 |
| 58 | G1 | 已改 | 依 `ab_switch_popup_strategy.json.txt` 更正：10 條切組規則中僅 `draft→hint`、`mouse→hint` 2 條具 `exchange_reward`，其餘 8 條（含 `rank_1st_frame` 致謝文案）為純公告；改為逐筆區分公告與轉換，有轉換才顯示原數／去向／已入帳並附冪等異動識別碼防重發。 |
| 59 | G1／C6 | 已改 | 修正老鼠實驗曝光分母：Lv.21 前僅見鎖格預告、Lv.21 才解鎖並試用；評估免費教學改在 Lv.21 教學顯示記曝光、按 `Free` 記使用，研究鎖格預告才自首次見鎖格算起，對照組採相同資格條件。 |
| 60 | G2 | 已改 | 依 `daily_first_level_difficulty_config.gdc.txt`（`VALUE_CONTROL` / `VALUE_REDUCE_ONE`）更正：移除「每位玩家必依序套用四層、每日首局必降檔」之寫法，明列實驗分組、合格關型、固定關與重試處理；合用多策略另訂優先序、上下限與選題原因紀錄【建議】。 |
| 61 | G2 | 已改 | 依 `elo_v2_module.gdc.txt` 與 `elo_rating_math.gdc.txt` 更正：客戶端讀取靜態 `puzzle_rating` 選題、結算僅寫出 `new_player_rating`（非雙向同步更新題庫評分）；改稱「利用題目評分選題，依當局表現更新玩家評分」，後端定期校準題目評分另列【建議】。 |
| 62 | X1／X2／X4 | 已改 | 依主持人統一編號對齊全套三份規格（`X1` 防誤觸、`X2` 花紋無障礙、`X3` 單關微評價、`X4` Undo／Heal、`X5` 無金幣直給、`X6` 目標槽重排），新增 **X6 精簡卡**並全面更新檔頭、A1、X1～X6 與組合包一之交叉索引。 |
| 63 | X2 | 已改 | 適用門檻由「4 色以上」改為「凡任務必須靠色相辨識者皆適用（含 2 色陣營）」；開關存在（截圖 OFF）標【實測】，`ColorblindPatternVariants` HSV 底紋配置與 21 套調色盤標【APK】，切換時長、灰階區辨與前景可讀性改列 QA 驗收【建議】。 |
| 64 | X3 | 已改 | 修正勝利頁倖存者偏差：刪除「倒讚率 >25% 直接自動踢題」做法，改為分開記錄曝光、回覆、成功與失敗人數，設最少回覆數門檻並綜合首通率與中途退出率，高倒讚先觸發人工檢查再決策調整或下架。 |
| 65 | X4 | 已改 | 區分倫理等級：一般常駐主動 Undo／Heal 保留 🟢；若加裝「錯後 60 秒限時修復／廣告掛件」，因屬帶時間壓力之損失框架而分列為 **🟡 謹慎**，要求標清消耗與到期效果、可關閉忽略且不擋續玩（掛件呈現另待驗證）。 |
| 66 | 跨機制 | 已改 | 於「怎麼使用這份目錄」明訂 15–30 分鐘短測只對可到達事件下結論，其餘標「未覆蓋」並註明所需關號／Session／跨日條件；五組組合包的「預期效果」全面改寫為「待驗假設與實驗設計【建議】」，列明對照組、指標、分母與觀察期。 |

**2026-12-03 Royal Match 公會擴充**　新增 X13 隊伍發現與三層揭露的加入流程、X14 隊內非同步互助（求命卡與幫忙回饋）、X15 隊伍共同寶箱與中途入隊資格，並在「既有卡可補的實例」補 X9、D3、E1、E3／X10 四條。資料來自 GPT 6.2 Astra 在第 31 關帳號加入一支公開隊伍、幫忙兩次、以活動入口通關一次、退出並驗證的實測（48 段影片、40 多張像素標註圖），APK 常數由 GPT 以腳本讀 global-metadata 取得（`run_gpt_team/logs/read_team_apk_constants.py`）。主持人核對：標註圖的名稱遮蔽、幫忙金幣的懸停與加速、錢包 4,154→4,159 的換數時點（以 fxsheet 重新抽格，2.513 s 仍 4,154、2.550 s 為 4,159）、入隊與退出後容量 42→43→42 及隊分 ±32。修改前的整份 skill 備份在 `RoyalMatch檢測/skill_backup_before_team/`。

**2026-12-03 Gemini 4 Neon 審查**　主持人核對後修正：國王盃第 25 勝名次（回城入口已是 36，稍後被超過成 37，依 `run_gpt/notes.md` 與 `L25CupScore.png`）；第 10 關回城倒數（影片 27:20、稍後截圖 27:11 並列）；X9 免費補充補入第 31 關實測並指向 X14；X12 紅 X 改為「可見、未點擊驗證」；X13～X15 說明 APK 常數是 global-metadata 預設值；「既有卡可補的實例」裡的 X9 條併回 X9 卡、E1／E3 兩組重複條目合併；X7～X12 的 UI/UX 摘要補上對應 RM 編號；新增【建議】：X7 結算公式起點、X14 與 X15 的邊界規則。

**2026-12-03 Amaze Go 擴充**　新增 X16 不動主線的限時連清盤（Rush）、X17 錯誤痕跡留盤與重撞免罰、X18 停手才充能的提示鈕、X19 大盤取景（預設放大＋一鍵全覽），以及「既有卡可補的 Amaze Go 實例」（A1～A4、B1、B3、B5、C1～C4、C6、E1、E2、F1、F2、F4、F5）。資料來自 Amaze Go 1.1.3 主線 30 關的雙代理實測：GPT 6.2 Astra 錄了 86 段影片、Gemini 4 Neon 錄了 93 段，另含每日挑戰與 Rush。兩邊不一致的地方由主持人逐格核對後定案：
- Rush 撞錯扣時：Neon 寫 5 秒，以 50 ms 間距抽格三次都是 −4 秒，採 4 秒。
- Rush 計分：單支約 +1，連擊中約 +2，清盤 +15 分、+3 秒（兩邊各對一部分）。
- 取景鈕：Neon 寫「0.75 倍再 830 ms 放大」，像素量測是一格瞬切、之後尺寸不變，採 GPT。
- 提示鈕：抽格確認每次成功點箭的同一格，充能條就歸零。
- 長箭飛行時間：抽格確認約 600 ms，採 Neon 的短、中、長三組數字。

修改前的整份 skill 備份在 `AmazeGo檢測/skill_backup_before_ag/`，核對圖在 `AmazeGo檢測/host_verify/`。

**2026-12-03 Gemini 4 Neon 審查**　Neon 以唯讀模式逐條比對 Amaze Go 新增內容與兩邊原始資料，提出 22 條；主持人開檔核對後全部採納（含 2 條待確認：Neon 截圖確為 223 張；Rush 轉紅門檻改寫為「0:13 未變、0:09 已變，0:10 未錄到」）。主要更正：剩餘箭數與首頁關號都是**往下翻**（Rush 分數才是往上）；鼓勵詞 17 種；激勵廣告接點 4 個（補上 Skip this level）；Hint 充能滿時字仍是白色且有掃光，免費用完後改實心橘底黑字；Rush HUD 拿掉心槽與工具列，時間字由白變紅；C6 第 10 關是底欄頁籤解鎖；Neon 關內停手約 16 秒。補上遺漏：`#` 出口射線（X19）、無下一關按鈕與首頁進度卡接力（C3／C4）、剩 1 心的局部心跳光暈（AG7）、每日挑戰中途存檔與補玩（E2）、首次啟動免開屏與可摺疊橫幅（F1）。APK 推論（Restart 說明、去廣告範圍、評分星等導向）改標【APK】。

**2026-12-04 《拆毛線》擴充**　新增「既有卡可補的《拆毛線》實例」，沒有新增 X 卡。來源是內部 H5 產品 30 關的雙代理瀏覽器實玩與主持人審查過的優化建議；每條標明正面例或反例。另記三條寫建議時的做法：缺陷與機制建議分開、平台共用畫面先劃出檢測範圍、代理的過關紀錄不當通過率。同步新增 `case-yarn.md`、`motion-fx-spec.md` 第五部分、`audit-checklist.md` 的檢測邊界、11 道新題、缺陷速查與判定範例，以及 `playtest-workflow.md` 第 9 節（H5 網頁實玩）。

**2026-12-04 GPT 6.2 Astra 審查（《拆毛線》新增內容）**　GPT 唯讀審查 58 條，主持人逐條核對原始檔：採納 57 條、不採納 1 條（絕對路徑，匯出時改寫）。內容類 40 條的修正重點：失敗條件補上「沒有任何小人還能收線」；三塊規則限定一般關；連擊窗改用相鄰收集事件的間隔（約 1.4 秒）推估；花束兩個樣本的時間分開列；「沒有聲音」一律改成「主控台沒記到可單獨歸因的專屬事件」，音高改列待確認；剩 1 格、紅格、連點、收滿、首頁比較、未滿時點進度條，各自換成對得上的證據檔；第 7 個暫存格的解鎖瞬間、連線器的一般選取範圍、冰殼消失的精確時點改列待確認；難度題拆成「盤面結構可判定」與「通過率待確認」，並在 `audit-checklist.md` 寫明單次樣本怎麼判、觀察項照樣進評分表；廣告改寫為本次未見。流程與工具類 17 條：`playtest-workflow.md` 第 9 節補上每個 profile 各自登入再轉成代理模式、代理行程的收尾方式、H5 的存活與並行條件、標記是「送出點擊前」、影片尺寸要先讀原片；`web_ctl.js` 允許清單不分大小寫、主頁面離站會記錄並導回、錄影中重開先收尾、錄影名稱不能只有點；`web.py` 遇到控制行程回報錯誤以非 0 結束、`WEB_DSF` 支援小數；`web_login.py` 改成按欄解析、只有剛好一顆送出鈕才算成功；`vid_gaps.py` 新增 `--skip-tail`、`--over`；啟動範本補引號、先建 `logs`、記下行程編號。腳本修改後做過語法檢查與本機冒煙測試（離站導回、錯誤退出碼、錄影中重開、登入欄位解析、影格空檔列表）；還沒有用修改後的工具跑過一次完整的實玩。

## 動態與特效規格（motion-fx-spec.md）

**2026-12-03 Royal Match 擴充**　新增第三部分 RM1～RM17，數字取自 GPT 逐格量測的 fx_spec.md（影片 PTS，約每 50～67 ms 一格）；封蠟信二段飛行由主持人以 fxsheet 重新抽格核對一致。起草時發現 fx_spec 內 6 處數字前後不一（火箭左右彈頭速度、封蠟信上拋高度、第 10 關兩支影片時點混用、按鈕縮放 0.93／0.94、信件入帳起點定義、光球生成時點）。之後對照 Gemini 4 Neon 的實玩結果，由主持人以帶像素尺規的抽格逐項重量，核對圖存於 [verify 資料夾](RoyalMatch檢測/skill_draft/verify/)，修改前的三份檔案備份為 `*.before_neon.md`（同層 skill_draft 資料夾）。6 處定案如下：① 火箭左右彈頭等速、約 900 px/s（840～970），左頭先到是發射點偏左、距離較短，原「平均約 1,000 px/s」與 Neon「約 1,100 px/s」都偏高（RM4）。② 封蠟信從郵槽口上拋約 133 px（約 2.3 格），從原文起點算約 147 px，刪去「約兩格（116 px）」（RM6、RM7）。③ 第 10 關兩支影片是同一局，L10OutOfMoves＝L10LowMoves − 2.128 s；末批補棋到橫幅約 0.23～0.31 s、到面板停穩約 2.7～2.8 s，原 0.39 s、2.81 s 是取到較晚一格（RM8）。④ 按鈕按壓定案約 0.94 倍：Play 與 Continue 都是 286～287×104→270×98，Neon 的 Level 鈕也是 0.93～0.94（RM14）。⑤ 信件「蓋到圖示」是 +910～930 ms，「換數」是 +958 ms 起，兩值屬不同定義並列（RM7）。⑥ 光球以五顆對齊的 16.349 s 為 0，+116 ms 小彩球、+167～302 ms 光峰、+600 ms 燈點、+667 ms 落定；report 的「16.51～17.02 s」是光峰到落定，Neon 影片的節點相同（RM3）。另補入 Neon 有、GPT 沒有的細節：成功交換首格扣步、無效交換的 Neon 時程與音效識別字（RM1），補落停頓與音效（RM2），四種特殊塊彈出倍率（RM3），單顆 TNT 震盤、槳與光球引爆（RM4），三種組合（RM5），雙層箱與雙層草（RM6），國王 4→3 換表情（RM8），牌匾、剩步流星、Reward 每枚 +1、Well Done 巨星、Tap to Skip 從第 2 關起（RM9），首頁飛星飛幣與暗幕下照常入帳（RM10），蓋城堡全段與確認無運鏡（RM11），寶箱後的全景與 New Area 鈕（RM12），關前道具空投（RM13），四種彈窗進場（RM14），閒置提示雙層週期（RM15），第一場夢魘（RM16）。Neon 原文中經抽格不成立的三處已改正：施工鏡頭拉近、首頁飛幣不受暗幕壓暗、步數微震。

依 Gemini 審查清單（審查工作檔，未收進 skill）逐條核對。31 條主意見中，**採納 27 條，不採納原案 4 條**。第 13、15、16、17 條指出的演出已補入正文；原案指定的總時長、欄位歸屬、分檔邊界或觸發條件，依原始腳本改正。每條只計一次。另有 4 項待確認，列於下表之後。

**APK 核對方法**　文內的「原行」指 Meowdoku 1.27.0 原始腳本的符記行號，「文字索引」指工作區拆包文字的行號。為區分同一檔裡兩套相似的欄位，本次從 `Meowdoku_+Brain+Puzzle+Games_1.27.0_APKPure.xapk` 內的 `assetPackInstallTime.apk` 唯讀比對宣告、賦值與呼叫端。D2 的 `assets/scripts/module/game/view/game_page.gdc` SHA-256 為 `19f9da1c3715c12686485719d2f44e316ceb83353994a84d473b1f792f6d8087`。工作區可點開[同檔的識別字與常數索引](Meowdoku測試/analysis/text/assets/scripts/module/game/view/game_page.gdc.txt)。

| 審查編號 | 機制 | 處理結果 | 修改及判定依據 |
|---:|---|---|---|
| 1 | A6 | 已改 | 設定四開關改引[局內設定](Meowdoku測試/run_gemini/shots/SETTINGS_02.png)與[首頁設定](Meowdoku測試/run_gpt/shots/post30_settings.png)。SETTINGS_01 是盤面，不能佐證設定卡。 |
| 2 | E1 | 已改 | 由上而下是橘色天數、星期列、明日提示、Continue；提示在按鈕正上方。[GPT 首勝打卡](Meowdoku測試/run_gpt/shots/L01_streak_end.png) |
| 3 | E1 | 已改 | 起始星期由首勝日期決定。兩方第一輪均由週二起，禮盒分別在第 4／7 格與第 3／7 格。Gemini 隔日重裝才顯示週三起。[Gemini 首輪](Meowdoku測試/run_gemini/shots/L01_streak_00.png)、[第二輪設定與打卡](Meowdoku測試/run_gemini/videos/16_popups_settings_profile.mp4) 7.0s |
| 4 | C3 | 已改 | 同為第 20 關，GPT 顯示「再過 30 關」膠囊，Gemini 顯示 20→50→100 軌道。腳本分別控制 show_goal 與 show_progress_bar。[GPT 畫面](Meowdoku測試/run_gpt/shots/R20_win.png)、[Gemini 畫面](Meowdoku測試/run_gemini/shots/L20_winpage.png)、[徽章腳本](Meowdoku測試/analysis/text/assets/scripts/module/result/view/landmark_badge_page.gdc.txt) |
| 5 | C2 | 已改 | 分寫 Hard 常駐第三欄與 Super Hard 盤中紫色橫幅。第 35 關的橫幅退場後也維持兩欄，見下方待確認 1。[Hard 頁首](Meowdoku測試/run_gpt/shots/R30_board.png)、[Super Hard 橫幅](Meowdoku測試/run_gpt/shots/R95_cue.png) |
| 6 | B3 | 已改 | 基礎版列剩餘目標、補魚與重試；連勝損失版另有 Keep Streak 及 ×5→×2→×1。兩份實測不足以斷定單一帳號取得各版的全部原因。[GPT 基礎版](Meowdoku測試/run_gpt/shots/R17_empty.png)、[Gemini 連勝版](Meowdoku測試/run_gemini/videos/07b_out_of_fishes_L16.mp4) 4.5～8.2s |
| 7 | F5 | 已改 | 保留錄影層序，更新對主持報告的說明。勝利先出、禮盒覆上、Collect 回同頁；里程碑則先於一般勝利。現行[合併報告 §6.8](Meowdoku測試/最終報告.md)已採此順序。[開箱](Meowdoku測試/run_gpt/videos/Harvest69.mp4) 2.52～6.31s、[收取後](Meowdoku測試/run_gpt/videos/Collect99.mp4) 0.87～1.81s |
| 8 | B4 | 已改 | 純重試安撫採 🟡；搭配本機假數字並宣稱玩家統計歸 D6 🔴。提供「生命已補滿」等可核對的替代文案。[重試文案池](Meowdoku測試/analysis/text/assets/scripts/module/game/view/start_toast_text_pool.gdc.txt) |
| 9 | D4 | 已改 | 改為 🟡；補入事前告知扣星規則、回流時顯示異動明細，以及大段保底與離線待領的建議。[段位規則](Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/core/rank_tier_rules.gdc.txt) |
| 10 | F2 | 已改 | 保留 🟡，在各自選廣告接點明列條件與數量，並要求普通領取、重試或稍後與廣告選項同時可操作。[原作補魚與重試](Meowdoku測試/run_gemini/videos/07b_out_of_fishes_L16.mp4) 4.5～5.5s |
| 11 | X1～X6 | 已改 | 統一為防誤觸、花紋無障礙、單關微評價、Undo／Heal、無金幣直給、目標槽重排。舊版兩套分鏡分別保留在 X4、X6。[擴充段落](#extra-patterns) |
| 12 | A1 | 已改 | 飛星 570 ms；Score 數字放大至 1.2 倍，上彈 100 ms、回落 200 ms；滾字 350 ms。原包也能確認該飛分分支等待 800 ms 及兩軸曲線，移植可另選短等待。[飛分腳本](Meowdoku測試/analysis/text/assets/scripts/module/game/view/combo_feedback_view.gdc.txt)、[數字滾動](Meowdoku測試/analysis/text/assets/scripts/module/ui/extensions/rolling_number.gdc.txt) |
| 13 | B1 | 不採納原案；已核正 | 採用棋盤水平微抖，修正原案的 120 ms。原行 3536～3541 的五段依序為 +8、−8、+5、−5、歸零，各用 50、50、40、40、30 ms，合計 **210 ms**。降低動態可關閉。[錯放回饋腳本](Meowdoku測試/analysis/text/assets/scripts/module/game/view/base_game_page.gdc.txt) |
| 14 | C5 | 已改 | 分開標示 1,700 ms 的預設顯示參數與中央可讀的取樣。兩段錄影分別至少可見 800、900 ms；預設呼叫有 Appear 動畫時，依動畫長度結束。[爪印腳本](Meowdoku測試/analysis/text/assets/scripts/module/game/view/streak_open_popup.gdc.txt)、[第 20 關](Meowdoku測試/run_gemini/videos/08_hard_intro_L20.mp4) 3.3～4.1s |
| 15 | D2 | 不採納原案；已核正 | 榜內倍率魚採納上限 6 尾、間隔約 67 ms、單尾 567 ms 及曲線 (0.42, 0, 0.58, 1)。盤上剩餘生命魚實際採 **1,100／83／400 ms**；原案的 1,250／50／500 ms 屬另一組欄位。見下方待確認 2。[盤內收魚](Meowdoku測試/analysis/text/assets/scripts/module/game/view/game_page.gdc.txt)、[榜內群飛](Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/view/other/rank_streak_fish_show.gdc.txt) |
| 16 | A1 | 不採納原案；已核正 | 採用低、中、高三檔。原行 53～62 的升檔條件是已找到數 × 100 **大於**門檻 × 總數。正好 30% 仍為低檔、正好 60% 仍為中檔。三套粒子數是製作建議。[格子爆裂分檔](Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/grid_blast_config.gdc.txt) |
| 17 | A2 | 不採納原案；已核正 | 補齊雙層邊光、九色與第十詞階彩虹。光層淡入為 300 ms；733～1,100 ms 是各詞階退光開始／結束的時間點。3／6／8／10 限定頂部粒子；側邊與下側彩帶另依分組。見外框原行 544～562、落貓事件原行 7690～7698。[邊光](Meowdoku測試/analysis/text/assets/scripts/module/game/view/combo_feedback_view.gdc.txt)、[粒子觸發](Meowdoku測試/analysis/text/assets/scripts/module/game/view/base_game_page.gdc.txt) |
| 18 | A6 | 已改 | 補入 99 個音訊資源、46 個 combo_ 資源、預製語音、−80 dB 預熱與齒輪紅點。Android 以約 3,800 MB 分流兩張參數表；八級觸感、蓄力波形及裝置能力分開記載。真機馬達型別與感知強弱待驗。[聲音](Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt)、[震動](Meowdoku測試/analysis/text/assets/scripts/module/common/vibrate_manager.gdc.txt) |
| 19 | C3 | 已改 | 以徽章頁啟動為零點，Continue 延遲約 1,867 ms，再淡入 333 ms。原片 2.94～3.72s 是取樣位置。[徽章腳本](Meowdoku測試/analysis/text/assets/scripts/module/result/view/landmark_badge_page.gdc.txt)、[百關徽章](Meowdoku測試/run_gpt/videos/Milestone100.mp4) |
| 20 | C4 | 已改 | 增列閉眼微蹲→伸展豎拇指與指尖星。角色下方可選放速通獎金卡或單關讚／倒讚；保留下方短句與主按鈕。[動作](Meowdoku測試/run_gemini/videos/03_win_celebration_L14.mp4) 1.5～2.2s、[獎金卡](Meowdoku測試/run_gemini/shots/L29_winpage.png)、[微評價列](Meowdoku測試/run_gemini/shots/L02_03_feedback_like.png) |
| 21 | C7 | 已改 | 原圖的略過主線入口是淺黃字，欠缺下一關紫標。移植版在次按鈕保留難度；開局無操作 30 秒、已有操作後閒置 180 秒的跳關入口另列 APK 分支。[第 54 關邀請](Meowdoku測試/run_gpt/shots/R54_win.png)、[跳關條件](Meowdoku測試/analysis/text/assets/scripts/module/golden_fish/core/golden_fish_skip_gate.gdc.txt) |
| 22 | D1 | 已改 | 補離線時顯示凍結名次、依分組顯示倒數。原包有離線結算丟獎分支，建議另做待領收據，回線後補發一次。此分支未跨日實測。[離線頁](Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/view/rank_activity_offline_page.gdc.txt)、[結算管理器](Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/rank_activity_manager.gdc.txt) |
| 23 | D4 | 已改 | 增列白銀至傳奇八階待機特效、寶石掃光、前三名紅／藍／綠寶箱、雙倍入口、首名 11 階進化框與回流扣星告知。領獎預覽、APK 資源與建議開箱分鏡分開標示。[雕像分層](Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/view/other/rank_league_statue.gdc.txt)、[獎勵預覽](Meowdoku測試/run_gpt/shots/post30_prize.png) |
| 24 | D5 | 已改 | 補記排行彈幕遮住賽季倒數，以及第二輪局內規則卡上方的耗時彈幕。移植時預留盤外軌道、避開倒數及控制區，並提供關閉入口。[排行畫面](Meowdoku測試/run_gpt/shots/R13_rank.png)、[Gemini 第二輪觀察](Meowdoku測試/run_gemini/report.md) |
| 25 | E4 | 已改 | 分開描述節慶首頁與常駐餵食分組。補罐頭、口部骨骼、飢餓待機及飽食條；低對比背景棋盤緩慢斜移，省電時停用。[角色腳本](Meowdoku測試/analysis/text/assets/scripts/module/home/view/home_companion_cat.gdc.txt)、[首頁實錄](Meowdoku測試/run_gemini/videos/14b_home_idle_harvest.mp4) 5.5～6.6s |
| 26 | 共通、A1、A3、B5、C1、C2 | 已改 | 新增四種玩法的製作單位表。各節具體對應命中群中心、整波清完、可出的手牌、魚陣編隊或 Boss 外框，並寫明可同時出現幾個提示、何時收束。【建議】 |
| 27 | B2 | 已改 | 可暫停的益智盤採挖孔警告；即時玩法用一輪 600～800 ms、透明度上限 0.28 的邊緣光與生命框。玩家可繼續瞄準、移動、作答。【建議】 |
| 28 | A1 | 已改 | 每秒至少 4 次觸發時，以 120～150 ms 合批；低階同屏碎片上限 40、完整版 60。視覺可以合併，每筆命中仍獨立入帳。【建議】 |
| 29 | C2、C5 | 已改 | 單局少於 60 秒時，難度與連勝共用 HUD 開場，1,200 ms 為目標、1,500 ms 封頂；同關重試直接略過描邊與爪印。【建議】對照[原作第 30 關四段式進場](Meowdoku測試/run_gemini/videos/12_hard_intro_L30.mp4) 1.8～8.2s。 |
| 30 | F3 | 已改 | 補入年項 363.99 美元比價與 Pro 69.99 美元設定。原包可證明定價結構，無實際販售紀錄的劃線原價不得顯示。[價格定義](Meowdoku測試/analysis/text/assets/scripts/module/purchase/purchase_define.gdc.txt) |
| 31 | F4 | 已改 | 商店評分優先直接請求平台原生視窗。另做遊戲內詢問時預設空星、可關閉、所有分數同樣處理。單關微評價獨立於商店邀請。[第 8 關原畫面](Meowdoku測試/run_gpt/shots/R08_after.png)、[原生評分管理器](Meowdoku測試/analysis/text/assets/scripts/module/common/in_app_review_manager.gdc.txt) |

### 四項待確認的核對結果

| 項目 | 結果 | 證據及可判定範圍 |
|---|---|---|
| 1　C2 橫幅退後的頁首 | 已確認第 35 關仍為兩欄 | 同一錄影的[紫色橫幅出現](Meowdoku測試/run_gpt/shots/vfEntry35_09.png)、[正在淡退](Meowdoku測試/run_gpt/shots/vfEntry35_12.png)、[完全退場](Meowdoku測試/run_gpt/shots/vfEntry35_14.png)都只有 Level 35 與 Score。第 95 關的[橫幅](Meowdoku測試/run_gpt/shots/R95_cue.png)與[乾淨盤面](Meowdoku測試/run_gpt/shots/R95_board.png)也可對照。 |
| 2　D2 首段三個參數 | 已確認所屬欄位與呼叫端 | 原包 GamePage 第 229／232／235 行定義 rank_fish_fly_start、interval、dur。第 1041～1045 行以起始延遲加逐尾間隔排程，1253 行以該飛行時長送往收集槽。三尾依序在 1,100／1,183／1,266 ms 起飛，最後一尾在 1,666 ms 到達。另一組 rank_fly_* 的 1,250／50／500 ms 在原行 216／219／222。[工作區索引](Meowdoku測試/analysis/text/assets/scripts/module/game/view/game_page.gdc.txt) |
| 3　A6 音色與馬達體感 | 仍待真機 | 99 檔音訊已有[離線素材量測](./audio-measure.md)，可比較長度、峰值與 RMS。模擬器未提供遊戲實際混音、耳機聽感或馬達輸出；仍須在有、無振幅控制的裝置上比較語音與音效平衡、八檔觸感及蓄力波形。 |
| 4　未錄到的進階動畫 | 仍待相應分組與事件的實機畫面 | X4 已有 Undo 錄影；Heal 與 60 秒掛件、B2 的 Safe!/Good Eye! 定位、E1 跨日開箱／補簽、D4 跨賽期領獎／升段、E5 流失回流歡迎片、F3 VIP 方案頁、F2 激勵廣告漏獎補發卡，均保留【APK】證據與【建議】分鏡。設定中的 30 秒為 F2 後台查核基準，卡面出現時間仍未實測。[Undo 實錄](Meowdoku測試/run_gpt/videos/UndoAndError31.mp4) 3.4～5.9s、[Heal 掛件](Meowdoku測試/analysis/text/assets/scripts/module/game/view/heal_undo_panel.gdc.txt)、[回流歡迎頁](Meowdoku測試/analysis/text/assets/scripts/module/comeback/view/comeback_welcome_page.gdc.txt)、[漏獎補發卡](Meowdoku測試/analysis/text/assets/scripts/module/result/view/ad_reward_restored_page.gdc.txt) |

**2026-12-03 Royal Match 公會擴充**　新增 RM18 公會介面排版規格（全域骨架、13 種元件的尺寸、間距、色票、字高與色彩語意）與 RM19 公會轉場與互動動態（底欄切頁、分頁、按壓、下拉回彈、詳情頁與名冊逐列錯開、浮卡、入隊、幫忙三拍、搜尋浮字、Team Treasure 說明卡與貢獻榜、寶箱預覽、無貢獻提示、船舵入帳、離隊確認、首次引導）。來源是 GPT 的 [team_ui.md](RoyalMatch檢測/run_gpt_team/team_ui.md)；幫忙一列由主持人另以 fxsheet 抽格核對。按鈕按壓 0.94 倍與 RM14 定案一致。

**2026-12-03 Gemini 4 Neon 審查**　Neon 唯讀審查第三部分後，主持人逐條核對並修正：① RM14 與 RM19 的底欄切頁時長，以 fxsheet 重抽 `TeamGuide.mp4`：約 +335 ms 剩約 20 px、約 +600 ms 完全停穩，兩處改為同一組數字與同一套移植建議，圖層統一為「頁面」；② RM19 幫忙金幣改為懸停約 0.7～0.9 秒、加速飛行約 0.4～0.45 秒（主持人抽格）；③ 時間欄與內容不符三處（RM19 卡內 0～250、RM19 下拉回彈、RM12 +2,780～5,680）；④ RM7 綠勾縮回後約 500 ms（距末箱扣完約 700 ms）才壓暗；RM11 標價改 1～3 星；⑤ 證據標記：RM19「未能驗證」、RM17 倫理、RM4／RM5 強度分級、RM2 音效識別字的推測語氣；⑥ RM5 標題改六種、RM18 元件數改 13 種、錨點 `review-log` 移回本節並新增第三部分導覽；⑦ RM8～RM17 的「可對照的既有卡」補上 X7～X12；⑧ 新增【建議】：RM5 合成落點與組合範圍通用規則、RM9 略過的狀態機、RM18 多比例與安全區。

**2026-12-03 清單依序進場**　RM19 末尾新增「清單／名冊依序進場」補充：以使用者提供的 30 fps 錄影重測團隊資訊頁（等資料約 267 ms、每塊滑入約 267 ms 不淡入、逐列錯開 33 ms、第一屏約 470 ms 到位、關閉無退場），並整理成直式與橫式都能用的可移植規格、降級、做壞清單與檢測徵兆；audit-checklist A 組加一題。移植實例是玩星派對公會成員頁。

**2026-12-03 Amaze Go 擴充**　新增第四部分 AG1～AG11（點箭滑出、撞擊紅痕與裂心、連擊膠囊、鑰匙與閘門、過關全程、提示充能、失敗與補命飛心、進關鏡頭與取景、每日挑戰入帳飛行、Rush 扣秒與換盤、局外獎章與評分卡）。數字取自 GPT 與 Neon 的 fx_spec；主持人以 `fxsheet` 與像素量測核對了 AG1 長箭飛行、AG2 撞擊與紅痕、AG6 提示歸零、AG8 取景瞬切、AG10 Rush 扣秒與換盤，並更正 Neon 原文兩處（取景過渡、Rush 扣 5 秒）。

**2026-12-03 Gemini 4 Neon 審查**　依 Neon 審查並經主持人核對：AG1 剩餘箭數改為往下捲；AG2 紅暈出處改為 GPT fx_spec 第 16 項、擋路箭回色改引 `clash_full.png`；AG4 多閘出處改為 GPT report；AG5 HUD 淡出改為 +202～394 ms，另列末箭離屏 +443～481 ms；AG6 充能滿時字仍白色並有掃光、免費用完後的樣式、Neon 停手約 16 秒；AG7 補剩 1 心的局部心跳光暈；AG10 低時間警示改為白字→紅字、門檻未直接錄到。

**2026-12-04 《拆毛線》擴充**　新增第五部分 YN1～YN16（點小人進暫存格、誤點、拉線與收集、局內通關頁、花束入帳、滿格失敗與放棄、暫停面板、道具解鎖卡、剪刀、連線器、毛線球、水管、問號顯色與暫存格開放、圖畫關、冰塊、首頁與領獎）。來源是內部 H5 產品的雙代理瀏覽器實玩（Neon 第 1～21 關、GPT 第 1～30 關），不是標竿，標「反例」的卡以【建議】列為移植依據。數字取自兩份 fx_spec.md；主持人另外重抽五段核對（跳入暫存格、花束入帳、織布問號顯色、滿格失敗面板、撞冰），其中花朵計數換字的時點由 Neon 的 +517 ms 補記為 +517～550 ms，其餘在一格之內相符。沒有錄音，聲音只有【主控台】事件名；冰塊與第 7 個暫存格只有 GPT 一方的樣本。

**2026-12-04 GPT 6.2 Astra 審查（第五部分）**　GPT 唯讀審查《拆毛線》新增內容共 58 條，主持人逐條開原始檔核對：採納 57 條、不採納 1 條。本檔修正：① YN2 把光圈的「存續時間」誤放在消失時點，改成各樣本分列（GPT 約 +696 ms 回復；Neon +84 ms 出現、+634 ms 消失，存續約 550 ms）；② YN3 光核在格心、+650 ms 時 `100%` 仍在，「格子何時可以再放人」改列待驗證；③ YN6 的 `fall` → `failure` +3 ms 標明是 Neon 第 6 關的單次主控台樣本；④ YN8 補上卡片與操作標記的關係（+914 ms 首見），並把三種道具在卡片關閉後不同的步驟分開寫；⑤ YN9 兩邊零點定義相同，差的是首見剪刀的延遲（+119／+309 ms），原因未知；⑥ YN10 盤面復位移到 +62～245 ms、只有原先受阻的小人還原，觸發條件註明教學只接受指定目標；⑦ YN11 補 Neon 另記的中上層重排；⑧ YN12 的「可以點」改成畫面狀態；⑨ YN13 標題與音效欄由「沒有聲音」改為「沒記到專屬事件」，三欄同時顯色限定為 Neon 第 16 關、GPT 第 28 關只佐證單欄，第 7 格的解鎖瞬間改列待確認（只確認第 26 關首見可用），並註明兩種問號首見時有教學窗；⑩ YN14 歸零、停留、上浮、光核、縮球分列到 +1,678／2,078／2,178／2,278 ms；⑪ YN15 第四手右冰殼消失的時點，逐格規格（+892 ms 仍可見、+925 ms 被遮住）與報告（+975 ms）並列、待複核。上一段說「數字取自兩份 fx_spec.md」，這一格原本取自 GPT 的 report.md，在此更正；⑫ YN16 領獎補上 +96～396 ms 的觸點光圈，「玩家會再按一次」改標【推定】，同步眨眼改成取樣觀察，首頁比較補第 1、18 關的截圖。全篇「音高沒有變化」改為「沒聽，待確認」。不採納的一條是「絕對路徑含使用者名稱」：本檔沿用前幾部分的寫法，分享用的匯出腳本會把它改寫成 `evidence/` 相對路徑並檢查殘留。

## UI 與聲音規格（ui-audio-spec.md）

依Gemini 音效審查（審查工作檔，未收進 skill）的 32 個編號各計一次。**採納 30 條、不採納 2 條**。第 1、5 條指出的時間問題成立，但按原案將聲音綁在指定毫秒會排錯，因此列為「不採納原排程」，並在正文給出實際回呼。其餘條目採納主要修訂；個別引證或推測需要更正的地方寫在同一列。表後四項是另外列出的待確認事項，不計入 32 條。主持人的編號、倫理與 F5 層序依修訂任務（審查工作檔，未收進 skill）及[新版分鏡](./motion-fx-spec.md)統一。

【APK】核對使用 Meowdoku 1.27.0 的同版 XAPK／assetPackInstallTime.apk。正文的「原行」指原包 GDSC 符記的腳本行號；連結指向工作區可讀索引。影片秒數來自兩組既有錄影描述，截圖用於核對畫面。

| 審查編號 | 決定 | 修訂位置 | 核對結果與理由 |
|---:|---|---|---|
| 1 | 不採納原排程，已核正 | A1、UI 計數器 | 抽格不能拿來排音。原案少算加分字出場後 800 ms 的等待。以加分字為零，約 +1370 ms 抵達、+1720 ms 滾定；只有以起飛為零才是 +570／+920 ms。 [飛星](Meowdoku測試/analysis/text/assets/scripts/module/game/view/combo_feedback_view.gdc.txt)、[起飛排程](Meowdoku測試/analysis/text/assets/scripts/module/game/view/base_game_page.gdc.txt) |
| 2 | 採納 | D2、排行音檔 | 盤面與榜內都用收魚 1→2→3，超出三尾沿用第三檔；標出首段收集觸感、倍率實際升檔音及榜內群飛／滾數的各自掛點。 [收魚](Meowdoku測試/analysis/text/assets/scripts/module/game/view/game_page.gdc.txt)、[倍率與起飛](Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/view/rank_activity_change_page_v2.gdc.txt) |
| 3 | 採納 | E4、伴貓家族 | 分為點貓、點餵食與自動待機三路；洗臉屬待機，吃食屬餵食。節慶錄影只用來定位可見動作。 [伴貓](Meowdoku測試/analysis/text/assets/scripts/module/home/view/home_companion_cat.gdc.txt) |
| 4 | 採納 | C4、慶祝貓家族 | G1 依剩 1／2／3 命選勝音；長度 2.89／3.87／5.21 s，RMS 與重心也逐檔上升。其他分組另按所選動作配聲。 [勝音分組](Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/pass_anim_cat_config.gdc.txt) |
| 5 | 不採納原排程，已核正 | F5、D2 | 兩節共用末貓 3.2 s 的影片基準。+4300 ms 是原片首見倍率，+5400 ms 是首見榜內魚群；原案把後者當計數音啟動點。實作跟第二段起飛回呼與 Count2 分別派音。 [榜內動畫與計數](Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/view/rank_activity_change_page_v2.gdc.txt) |
| 6 | 採納 | 第一部分 | 共用 UIHelper 與寬膠囊移植曲線分列。勝利頁原行 377–378 綁的是 BankBtn 與 replay_btn；NextBtn 的 GenericButton 動畫不據此宣稱使用該 helper。 [勝利頁](Meowdoku測試/analysis/text/assets/scripts/module/result/view/game_win_page.gdc.txt)、[標籤鈕](Meowdoku測試/analysis/text/assets/scripts/module/ui/widget/btn_with_tag.gdc.txt)、[按壓曲線](Meowdoku測試/analysis/text/assets/scripts/module/ui/ui_helper.gdc.txt) |
| 7 | 採納 | A1、A6、第五部分 | 把放貓的中等脆震和筆記、錯放拆開，15–30 ms 是新作可調值。原作事件級別與實際體感分列。 [盤面](Meowdoku測試/analysis/text/assets/scripts/module/gameplay/view/board_view.gdc.txt)、[震動表](Meowdoku測試/analysis/text/assets/scripts/module/common/vibrate_manager.gdc.txt) |
| 8 | 採納 | A2、A6 | 和落子重合時預留瞬態，建議詞卡語音延後 80–150 ms；原作 mark_cat 的量測半峰 24 ms。 [詞卡](Meowdoku測試/analysis/text/assets/scripts/module/game/view/combo_feedback_view.gdc.txt) |
| 9 | 採納 | B4 | 同題重試只給一次確認；安撫字出現時保持安靜。 [開場短句](Meowdoku測試/analysis/text/assets/scripts/module/game/view/start_toast_text_pool.gdc.txt) |
| 10 | 採納 | B5、UI 道具 | 原因卡有輕開窗音，Apply 的排除步用 use_hint，實際落貓步優先用 mark_cat，兩者互斥。 [提示畫面](Meowdoku測試/analysis/text/assets/scripts/module/game/view/hint_overlay.gdc.txt) |
| 11 | 採納 | C1、G2 | 一般展盤及背景選題的新作預設無震。原作 BOARD_INTRO 的配置與移植預設分開。 [裝置與事件條件](Meowdoku測試/analysis/text/assets/scripts/module/common/vibrate_manager.gdc.txt) |
| 12 | 採納 | C2 | 關型分組從 21 級起選開場主音；獨立描金有自己的完成回呼，短掃音及末筆輕震是移植選項。 [關音分組](Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/game_start_se_config.gdc.txt) |
| 13 | 採納 | C3、C4、C6、C7 | 徽章出場音與數字就位觸感分拍；勝利取伸展／所選動作重音；首鼠探頭短音、末叉輕震；金魚匯齊中震一次。量測半峰不能代替演出接觸幀。 [徽章](Meowdoku測試/analysis/text/assets/scripts/module/result/view/landmark_badge_page.gdc.txt)、[勝利頁](Meowdoku測試/analysis/text/assets/scripts/module/result/view/game_win_page.gdc.txt) |
| 14 | 採納 | C5、D4、E1、E2、E4 | 補爪印全段預設 1700 ms、吸附刻度、點球撥弦、補簽成功與放棄的分流；日挑計時安靜，伴貓落地可用摩擦音、點貓無震。長連勝可替換預製章音。 [爪印](Meowdoku測試/analysis/text/assets/scripts/module/game/view/streak_open_popup.gdc.txt)、[輪播](Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/view/other/rank_tier_carousel.gdc.txt) |
| 15 | 採納 | E5 | 歡迎影片從首幀前就遵守靜音；純靜態卡片才配開窗音。是否有可聽的影片原音保留待驗。 [影片頁](Meowdoku測試/analysis/text/assets/scripts/module/comeback/view/comeback_welcome_page.gdc.txt) |
| 16 | 採納 | F5、E3 | 第 1 關首勝先打卡再進勝利頁。活動達標時，禮盒覆蓋已顯示的勝利頁，Collect 回原頁；第 69／99／139 關可核對。 [第 69 關開箱](Meowdoku測試/run_gpt/videos/Harvest69.mp4)、[第 99 關領取](Meowdoku測試/run_gpt/videos/Collect99.mp4) |
| 17 | 採納 | B4、D4、F2 | 依主持人口徑，安撫框架 B4 🟡、本機假數字 D6 🔴、段位獎勵 D4 🟡、激勵廣告 F2 🟡。D4 補入扣星告知與回線核發。 [段位規則](Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/core/rank_tier_rules.gdc.txt) |
| 18 | 採納 | D4 | 有箱進場 +2500 ms 發音、+2880 ms 震動；按 Collect 即播開箱音，+883.4 ms 通知，+950 ms 開箱觸感。單段加星 ≤10 用短版，超過用長版。 [排行寶箱](Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/view/rank_gift_cell.gdc.txt)、[段位結算](Meowdoku測試/analysis/text/assets/scripts/module/rank_activity/view/rank_tier_settlement_page.gdc.txt) |
| 19 | 採納 | A1、A2、A3、B2、C4、F5 | 補六檔與 s14／s15 的適用分支。普通拍手／吹號由手勢決定；Genius! 另走人聲；全盤重播才播 all_cleared。pass_page_settle 只證明已登錄，將收束掛點標為建議。 [聲控](Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt)、[手勢](Meowdoku測試/analysis/text/assets/scripts/module/game/view/base_game_page.gdc.txt)、[特殊稱讚](Meowdoku測試/analysis/text/assets/scripts/module/game/view/genius_mark_feedback_view.gdc.txt) |
| 20 | 採納 | A6、B1、B3、第五部分 | 列 MARK_WRONG_LOW／LEVEL_FAIL_LOW 及減壓分組。沒有據此增加兩個量測檔，降低 3–6 dB 是新作混音值。 [減壓組](Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/wrong_cat_effect_config.gdc.txt)、[聲控](Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt) |
| 21 | 採納 | 第五部分 | 補五種連擊震動分組、原包多段波形與新作 150–300 ms 蓄力範例；單段脈寬、振幅與總波形時間分開。 [蓄力波形](Meowdoku測試/analysis/text/assets/scripts/module/common/vibrate_manager.gdc.txt)、[連擊震動](Meowdoku測試/analysis/text/assets/scripts/module/abtest/config/vibrate_combo_config.gdc.txt) |
| 22 | 採納 | 第一部分、A1 | Score 抵達時放大至 1.2 倍用 100 ms、回復用 200 ms，預設滾數 350 ms；1.06 倍可作減少動態選項。 [飛分](Meowdoku測試/analysis/text/assets/scripts/module/game/view/combo_feedback_view.gdc.txt)、[滾數](Meowdoku測試/analysis/text/assets/scripts/module/ui/extensions/rolling_number.gdc.txt) |
| 23 | 採納 | E1、E2、E3、F2、F3 | 補打卡首擊／亮格／繼續、日挑勝敗及按鈕、活動首見介紹、補發查核與 Collect、VIP 每日禮及插頁置換。30 秒是後台查核基準；STREAK_LIGHT_UP 僅登錄的部分另標。 [補發卡](Meowdoku測試/analysis/text/assets/scripts/module/result/view/ad_reward_restored_page.gdc.txt)、[每日禮](Meowdoku測試/analysis/text/assets/scripts/module/purchase/view/vip_daily_gift_flow.gdc.txt)、[活動首見](Meowdoku測試/run_gpt/videos/HarvestIntro51.mp4) |
| 24 | 採納 | B5、X1–X6 | Locate 直接白光揭貓；Undo／Heal 只為實際恢復的狀態給一次確認。花紋、微評價、手勢保護、道具直給及目標槽重排採主持人編號。 [定位](Meowdoku測試/run_gemini/videos/05_prop_locate_L15.mp4)、[復原](Meowdoku測試/run_gpt/videos/UndoAndError31.mp4) |
| 25 | 採納 | C3、C4 | 徽章頁 Continue 延遲 1867 ms 後淡入 333 ms；速通卡約 +630 ms 顯示，+1900 ms 起滾數 700 ms。第 29 關截圖證實卡面內容；里程碑寶箱借聲保留為建議。 [徽章](Meowdoku測試/analysis/text/assets/scripts/module/result/view/landmark_badge_page.gdc.txt)、[獎金卡](Meowdoku測試/analysis/text/assets/scripts/module/result/view/other/score_bonus_panel.gdc.txt)、[卡面](Meowdoku測試/run_gemini/shots/L29_winpage.png) |
| 26 | 採納 | 第五部分 | 按玩法分低頻與高頻聲部預算及同類限頻；同波合批保留首擊、末筆入帳及危險聲。新作可對無語義短音輕微變調，人聲階梯沿用預製版本。 共通任務（審查工作檔，未收進 skill） |
| 27 | 採納 | 第六部分 | 補 AAC／MP3 備援、首個有效手勢開聲、核心短音首包與按需載入。WebKit 已支援部分新版平台的 Ogg Vorbis，依播放及解碼能力選檔。 [WebKit 格式](https://webkit.org/blog/16574/webkit-features-in-safari-18-4/#media) |
| 28 | 採納 | 第二、五、六部分 | 思考型可從關閉或較安靜主曲開始；高頻遊戲可從開啟及 −22～−18 LUFS-I 開始，重要警告或語音暫降 4–6 dB。回訪讀取玩家偏好。 [研究組設定](Meowdoku測試/run_gemini/shots/SETTINGS_02.png) |
| 29 | 採納 | B2 | 即時玩法首次進入殘血時播 1–2 拍、400–600 ms 的警戒音，配一輪外框亮光；回合益智仍可靜音讀字。 [一命警告畫面](Meowdoku測試/run_gemini/videos/07_out_of_fishes_L16.mp4) |
| 30 | 採納 | 第五、六部分 | 持續連射選首發、暴擊、重點擊殺或蓄滿；預設每秒最多 2 拍、上限 3 拍，並納入 10 秒真機壓力測試。 [觸覺實作](Meowdoku測試/analysis/text/assets/scripts/module/common/vibrate_manager.gdc.txt) |
| 31 | 採納 | F3 | 原包列年項比較價 363.99 美元與方案價 69.99 美元，只證配置，未證曾按原價販售。推介用中性開窗聲，只有確認權益才發成功音。 [價格配置](Meowdoku測試/analysis/text/assets/scripts/module/purchase/purchase_define.gdc.txt) |
| 32 | 採納 | F4、X3 | 商店評分直接交給原生 API。遊戲內單關意見獨立處理；審查所提的自製前置卡不接在商店評分前，空星也不作分流。 [原生評分管理器](Meowdoku測試/analysis/text/assets/scripts/module/common/in_app_review_manager.gdc.txt)、[Google Play 說明](https://developer.android.com/guide/playcore/in-app-review#when-to-request)、[Apple 5.6.1](https://developer.apple.com/app-store/review/guidelines/#app-store-reviews) |

### 審查另列的四項待確認

| 項目 | 本次能確認的部分 | 仍需如何驗證 |
|---|---|---|
| 1　六首 BGM 的循環與實聽 | 【APK】六個主資源均未寫入非零 loop_offset 或非零 beat_count；聲控原行 821–822 開啟 loop。依引擎預設，播至串流結尾後從 0 秒循環。量表列出的總長精度為 0.01 秒。[聲控](Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt)、[Godot 循環屬性](https://docs.godotengine.org/en/stable/classes/class_audiostreamoggvorbis.html)、[音檔量測](./audio-measure.md) | 兩組模擬器無可核聽的遊戲輸出。三圈銜接、環境與鋼琴的實際聽感、成品 LUFS、耳機與單喇叭低音量辨識度，依第六部分在真機核聽、另量。 |
| 2　52 個觸覺位置與 Android／iOS 體感 | 【APK】52 是事件位置數，8 是強度級數；第五部分列了 RAM 門檻含等號、三個核心事件的實際映射及 _charge 的建立與使用狀態。[觸覺表](Meowdoku測試/analysis/text/assets/scripts/module/common/vibrate_manager.gdc.txt) | 需在支援與不支援振幅控制的 Android、具原生觸覺的 iPhone 上驗證手感與系統靜音行為。程式送出的振幅值無法取代此項。 |
| 3　複音、預熱與 BGM 暫停清單 | 【APK】已從同版原包還原：逐事件複音見第五部分，預熱只含 MARK_X、MARK_CAT；17 個事件的 BGM 白名單、非橫幅廣告與逐原因恢復見第二部分。聲控 GDSC 的 SHA-256 為 `d6800fb29242b6be6cb0b994e6005fcf86f12af3b2e663ee1fba85f7289580d2`。[聲控索引](Meowdoku測試/analysis/text/assets/scripts/module/sound/sound_manager.gdc.txt) | 原包逐事件參數已確認；新作全局聲部上限與語音壓樂值仍依裝置實測決定。 |
| 4　兩對六項量測相同的素材 | 【APK】直接比對同版 assetPackInstallTime.apk 中四個 .oggvorbisstr 的解壓位元組。兩對均僅兩個 local:// 內嵌資源識別碼不同；從位移 474 的首個 Vorbis 識別封包至檔尾，組內逐位元相同。board_enter_special／board_enter_super_hard 該區段的 SHA-256 為 `933807d79a002c00b951fb8e5cd1ed5ae13139c399456ff1000fce4ea3062132`，btn_click_2／combo_encourage 為 `6b5360f23d20dfe871874ba10e8dee36f3e79ffabe9e6a0688e861338ccc9a18`。[APK 索引](Meowdoku測試/analysis/index.txt)、[量測](./audio-measure.md) | 封裝完整檔雜湊各不相同，組內的音訊封包內容已核實相同。執行時實際增益、路由及觸發時機仍以事件為準。 |

## 2026-12-07 Sort Streak 第二輪（全新安裝、Gemini 第 1～28 關）

- `case-sortstreak.md`：新增「第二輪：全新安裝落在另一組」一節（道具解鎖、第 6 關機關、特別挑戰首見、花塔、常駐橫幅、死局重開、局內加強特效，七項都對到 APK 分組或伺服器值）；分歧表補第一支插頁逐格、GPT「沒按 Next 也播插頁」不成立、Pangle 輪播約 5～7 秒才出 »；未驗證清單改寫看廣告保連勝的原因。
- `playtest-workflow.md`：主持人核對加「兩邊矛盾先查分組」；踩坑表加快照蓋掉進度、WMI CPU 誤報、事後抓的 log 沒有遊戲紀錄、兩代理分到不同組四列。
- 核對依據：研究資料夾 `host/host_notes.md` H16、`host/compare_g30_gpt.md`。

## 2026-12-09 《拆毛線》移出評鑑標準

《拆毛線》是受測的內部產品，不應該和標竿遊戲並列。這次把它的內容全部移出標準文件：
- `SKILL.md`：來源表改成四款標竿遊戲；新增「受測產品不當標準」。
- `motion-fx-spec.md` 第五部分（YN1～YN16）移到新檔 `case-yarn-fx.md`，原處留說明。
- `mechanism-catalog.md`「既有卡可補的《拆毛線》實例」與 `audit-checklist.md`「《拆毛線》判定範例」移到 `case-yarn.md`。
- `audit-checklist.md` 9 題的對應機制欄拿掉 YN 編號；`must-do-feedback.md` 4 處「常見做壞的樣子」不再點名；`report-template.md` 的參考案例只留標竿遊戲。
- 機制卡（59 張）與必做回饋（M1～M10）本來就只以標竿遊戲為依據，內容沒有變。

## 2026-12-10 《找藍帝》報告漏項：彙整對帳與角色表演盤點

《找藍帝》美術與機制審查報告交出後，三方（Claude 多代理、Gemini、GPT）核對找到 50 條漏項，另外還漏了 Meowdoku 的十幾個角色表演，例如拍手與比讚手勢、放錯時全盤縮頭偷瞄、勝利蹲下蓄力、姿勢池。

逐條追原因：
- 36 條：代理有寫，但彙整時沒帶進報告。
- 8 條：檢測題沒涵蓋。
- 6 條：代理和主持人都沒查到。
- 角色表演：比對時以機制卡為單位，沒有逐格盤點表演。

這次的修正：
- 新增 `references/report-reconciliation.md`：
  - 代理發現對帳表：一列一件事，每列都要有去向。
  - 標竿角色表演逐格盤點。
  - 現況判定規則：全稱否定要先找反例、分模式判、判「有」也要看量。
  - 規格與示範一致、平台保留區要讓位、飛行物逐 100 ms 檢查。
  - 報告必有段落與交付前腳本自查。
- `audit-checklist.md`：
  - 缺陷速查加 8 類：字貼邊或太小、對比、間距、疊層壓字、教學挖孔、狀態外觀相同、觸控區、標點與名稱。
  - 加「改版不能代替缺陷」。
  - A 面向的角色反應拆成失誤、表現好、待機三題，另加「標竿角色表演盤點」一題。
- `must-do-feedback.md`：
  - M2 補同處重犯、分模式、記號對比。
  - M5 補強度、略過、輪替、連續闖關的中期目標。
  - M7 補開局自動指路。
  - M10 補逐元件進場時間表。
- `motion-fx-spec.md`：
  - Meowdoku 放對加上拍手、比讚、單眼眨、鄰貓轉頭的實測細節。
  - 勝利貓進場改成實測值：幾乎垂直落下、越落越慢（easeOut）、約 50 ms 觸地後再壓身；大標 1.5 → 0.9 → 1.0。
- `playtest-workflow.md` 第 6 節加第 7 點，第 9 節審稿清單改為八項。
- `SKILL.md` 檔案地圖與「6. 輸出」指向新檔。
- `report-template.md`「五、待確認」補待美術確認、聲音總表、展開區附錄。
- 核對依據：研究資料夾 `找藍帝檢測/核對/claude_wf.json`（50 條漏項與成因）、`核對/cat_claude.json`、`核對/cat_gpt.md`、`核對/cat_gemini.md`（表演清單）、`核對/cat/extra/mine/`（主持人放大圖）。
- 同日補：`report-reconciliation.md` 自查加第 7～10 條（示範附開工規格並彙整需新畫總表、錨點不重複、去本機路徑、實量最小字級），新增第 7 節「示範交辦與驗收」。來源：找藍帝 v2 共 17 條示範的實作與逐支驗收。

## 2026-12-10 版面建議要照標竿排（1.3.1）

《找藍帝》局內版面建議第一版自創了 Meowdoku 沒有的頁首角色區；照 Meowdoku 重做後，Gemini 4 Carbon 獨立複查又找出 20 多條，主持人逐條核對後採納大部分。共通原因是「沒先量標竿的分區表」「從飛行物推狀態改變時機」「改版後沒回頭掃其他條目」。

這次的修正：
- `report-reconciliation.md` 新增第 8 節「版面建議照標竿排」（10 條：分區表、三種時刻、放大看小細節、狀態改變逐格看、路徑不自加、相鄰淨空 8 px、改版回掃其他條目、示意圖與示範同數字、同時動畫疊加、八組獨立複查題）；目錄補上第 7、8 節。
- `SKILL.md`：工作流程第 5 步加「版面建議」一條，檔案地圖補上新節。
- 核對依據：研究資料夾 `找藍帝檢測/核對/A3/`（Meowdoku 頂部逐格拼圖、新舊示範截圖）、`示範/v2/A3/規格.md` 裁決紀錄。

## 2026-12-10 兩款標竿補局內分區表、Sort Streak 補漏回饋（1.3.2）

起因：版面建議照標竿排的十條寫進 skill 後，回頭用同一套標準檢查 Sort Streak 的分析。時機與路徑都有逐格或程式佐證，沒有自創元件；缺的是分區表，另外用程式檔名比對找出漏寫的回饋。

- `case-sortstreak.md`：新增「局內版面（由上而下）」，第 4 關逐格量出八區的位置與開局／放對／放錯變化；新增「補查：先前漏寫的回饋」。更正死局卡位置（原寫頂端，實際在道具列正上方，`run_gpt/shots/L08Dead.png`）。
- `case-meowdoku.md`：新增「局內版面（由上而下）」，內容來自找藍帝 A3 的量測，另逐格補了開局順序（返回、設定、道具比 Level、Score 晚約 0.4 秒出現，`Home41.mp4`）。
- `motion-fx-spec.md`：新增 SS22（局內 IQ 條延長與徽章解鎖、死局卡、待機微擺、手勢示範循環、問號花教學、Good Luck、教學擋下的放下、結算背景、金豬獎勵關）；SS11 打氣卡位置改成實測的「托盤正上方」。
- `report-reconciliation.md` 第 8 節：加第 11～13 條（分區表回寫 skill、用程式檔名找漏、沒看到變化不等於不動）。
- 新量到的事實：Sort Streak 局內 IQ 條在放下後約 0.3 秒就延長，比托盤 +1 早約 1.7 秒（`L04Phase01.mp4` 逐格量填色右緣）。
- 核對方式：分區表與 IQ 條由主持人逐格量；漏項清單由子代理盤點 22 項，主持人抽查了寫進 SS22 的 10 項的程式行號，其餘實驗組項目未逐條核對（已在 case 檔註明）。

## 2026-12-10 三款共通的擺放與用色邏輯（1.3.3）

使用者要求：從 Sort Streak、Amaze Go、Meowdoku 找出 UI/UX 擺放位置與用色的共通點，寫進 skill。

- 新增 `references/layout-color-logic.md`：擺放邏輯 P1～P9、用色邏輯 C1～C8。只收三款都成立的規則；兩款成立的寫在各條例外，三款各做各的另列「不共通」。
- 新增 `scripts/ui_measure.py`：量化色與佔比、大色塊位置佔比、單點取樣、並排刻度圖。文件裡的數字都是用它（或同一套算法）在 540 × 1200 的實機截圖上量的。
- `SKILL.md`：檔案地圖加兩列；「建立現況」加上版面與配色逐條核對；「寫做法與呈現」加上版位與顏色要有條號或標竿截圖當依據。
- `audit-checklist.md`：取證方式加一行版面與配色的量法。
- 限制：每種畫面每款只量一到兩張；檢查題還沒有在第四款遊戲上驗證；Royal Match 沒有納入這次比對。
- 同日重驗 Meowdoku 局內分區表，改正三處：追蹤頭是滑到已找到群的右端（不是一律最左）；規則列金光是兩次且整列略放大；扣命是碎成多片四散（不是左右兩半）。另補金星飛向 Score 的時間。來源是一次規格全面核對時的逐格驗證。
