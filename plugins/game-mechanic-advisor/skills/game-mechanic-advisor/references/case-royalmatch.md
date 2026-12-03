# 案例：Royal Match 40700 實測摘要

Royal Match（`com.dreamgames.royalmatch`，版本 40700，Unity）。玩法是步數制三消，關外用過關得到的星星裝修城堡。2026-12-02～03 由 GPT 6.2 Astra 在 Android 模擬器（540 × 1200）實玩主線第 1～30 關（共 33 局主線、另 3 場國王夢魘支線），並由 GPT 與 Neon 兩份靜態清單比對 APK 識別字。

完整資料：
- 實測報告：`evidence/RoyalMatch檢測/run_gpt/report.md`（第六～十一節是局外系統、節奏、APK 驗證與未驗證事項）
- 逐關筆記：`evidence/RoyalMatch檢測/run_gpt/notes.md`
- 特效逐項規格：`evidence/RoyalMatch檢測/run_gpt/fx_spec.md`
- 影片（165 段）：`evidence/RoyalMatch檢測/run_gpt/videos/`，目錄 `videos.md`
- 截圖：`evidence/RoyalMatch檢測/run_gpt/shots/`
- Gemini 4 Neon 對照實玩（第 1～11 關、第一場夢魘、第一、二區裝修）：`evidence/RoyalMatch檢測/run_gemini/fx_spec.md`、`run_gemini\notes.md`、`run_gemini\videos\`；兩邊數字不一致處的抽格核對圖在 `skill_draft\verify\`，定案寫在 motion-fx-spec.md 第三部分
- 靜態分析：`evidence/RoyalMatch檢測/static/gpt_static.md`、`static\neon_static.md`；APK 字串 `static\metadata_strings.txt`；識別字查證 `run_gpt\logs\static_checklist.md`

標記：【實測】＝畫面或錢包前後值可直接核對；【APK】＝只證明程式內有這個名稱，數值與觸發條件不能由名稱讀出。

## 一局的流程

1. **關前**：Level N 面板列目標與三格關前道具（火箭、TNT、光球）。第 2～6 關三格上鎖，第 7 關起開放、各送 3 件。Play 鍵按下縮到約 0.94 倍再回彈。【實測】[L07PreBoost.mp4][]
2. **開局**：棋盤從右側移入；新障礙第一次出現時用壓暗遮罩與手指示範（第 1 關木箱、第 4 關草地、第 11 關櫥櫃、第 21 關郵筒、第 28 關雙光球）。【實測】[DenyNotifications.mp4][] · [L11Enter.mp4][]
3. **操作**：成功交換在換位首格就扣步，早於消除。無效交換約 0.25～0.28 秒彈回、不扣步。停手約 2.9～3.2 秒後候選棋亮邊（外框亮約 3 秒、暗約 3 秒循環）。頁首國王會比讚；剩 3 步時表情轉為憂慮（換數後約 0.2 秒換臉），步數字不放大、不變色。【實測】[InvalidSwap.mp4][] · [L01Boxes.mp4][] · [L10LowMoves.mp4][] · [Neon L01_match_and_idle.mp4][] · [Neon L11_low_moves_4_to_3.mp4][]
4. **收集**：主線木箱、草地、白盤多在原格碎裂、頁首原位扣數；郵筒的信、夢魘的木箱、獎勵關的金幣則實際飛到頁首。完成的目標在原槽打綠勾，不重排。【實測】[L21BoardPlay.mp4][] · [NightmareTwoPlay.mp4][] · [play07/0017.png][]
5. **達標**：目標綠勾 → 勝利標誌（壓暗、牌匾、旗、號角、煙火，約 3.1 秒；第 1 關不能略過，第 2 關起可 Tap to Skip，略過後獎勵照額）→ 剩步從右上步數欄射到盤面變火箭／TNT → 特殊棋連爆、金幣飛進左上 Reward → Well Done! 星星面板 → Continue。【實測】[L05EndRun.mp4][] · [L04EndRun.mp4][] · [Neon L02_win_skip_test.mp4][]
6. **失敗**：最後補落停穩後約 0.23～0.31 秒出現 Out of Moves! 橫幅，約 2.7～2.8 秒 Continue? 面板停穩（900 幣換 +5 步）→ 點叉 →（活動期間多一層「You will lose your Books!」）→ Level Failed!（斷心、目標紅叉、可重選關前道具、Try Again）→ 回城才看到生命 −1 與倒數。【實測】[L10OutOfMoves.mp4][] · [L10Decline.mp4][] · [L29EventDecline.mp4][] · [L10FailedHome.mp4][]

## 過關後固定順序

一般勝局：勝利標誌 → 剩步轉特效 → 盤面收幣到 Reward → 星星面板 → 載入 → 首頁大星先飛到右上星欄（約 1.05 秒）→ 地面 +N，金幣約十批飛入左上錢包 →（當勝有的話）裝修引導、工具解鎖 Claim、支線入口、活動開場。【實測】[L01Home.mp4][] · [L05EndRun.mp4][]

例外：第 14 勝的 Google Play 評分、第 27 勝的寶藏之書、第 30 勝的 Lightning Rush 都**先於**主線入帳出現，背景還是舊錢包；處理完才發星與金幣。第 1 勝的任務遮罩（6.115 秒）比錢包到帳（6.568 秒）早，兩段重疊。【實測】[L14HomeFlow.mp4][] · [L27HomeFlow.mp4][] · [L30HomeFlow.mp4][] · [L01Home.mp4][]

## 關鍵數字

| 項目 | 數值 | 來源 |
|---|---|---|
| 起始資源 | 2,000 幣、0 星、5 命 | 【實測】[L01Home.mp4][] |
| 主線起始步數 | 第 1～9 關 25～35；第 10～19 關 23～35；第 21～30 關 20～28 | 【實測】report 第 141～146 行 · [notes.md][] |
| 達標剩步中位數 | 第 1～9 關 14；第 10～19 關 9.5；第 21～30 關 2.5（第 25 關剩 0） | 【實測】[L05EndRun.mp4][] · [L30FinalMoves.mp4][] |
| 單關金幣 | 29 個普通關 12～72，中位數 37；第 1～9 關中位 52、第 10～19 關 37.5、第 21～30 關 23 | 【實測】report 第 102、148 行 |
| 同剩步不同獎額 | 第 2、7 關都剩 10 步，得 47、45；剩 1 步的第 24、30 關得 12、16；剩 0 步的第 25 關得 16 | 【實測】[L02balance.png][] · [L24HomeFlow.mp4][] · [L25BoardPlay.mp4][] |
| Reward 欄底值 | 換欄時先顯示 10，再加剩步與殘留特殊棋（第 5、25、30 關） | 【實測】[L05EndRun.mp4][] · [L30FinalMoves.mp4][]；拆帳公式未知，`RemainingMoveCoinValue`【APK】 |
| 剩步射出速度 | 第 5 關 23 步約 1.5 秒射完（約 70 ms／步），同時至少 4 條光線 | 【實測】[L05EndRun.mp4][] · [rMoves.png][] |
| 末步到錢包 | 第 5 關約 20.45 秒（含操作者停在 Continue） | 【實測】[L05EndRun.mp4][] |
| 獎勵關 | 第 20 關 Bonus Level：20 步內收幣，0 步結算 239 幣、1 星 | 【實測】[L20BonusEnd.mp4][] · [BonusTntCoins.mp4][] |
| 星星來源 | 每場主線勝利 1 星（含獎勵關）；三場夢魘 0 星 | 【實測】[L30WalletFinal.png][] |
| 裝修價格 | 城堡 6 項：1／1／2／2／2／2＝10 星；王座廳 7 項：1／2／1／2／1／1／2＝10 星；餐廳 9 項：前五項 1／2／2／2／2，待做擺桌 2、吊燈 3 | 【實測】[BuildCastle.mp4][] · [L13ThronePlaced.png][] · [L29TaskBefore.png][] · [L30NextTaskCost.png][] |
| 區域寶箱 | 第一區 250 幣＋槌、火箭、TNT、光球各 1；第二區 250 幣＋上述四件＋小丑帽 1 | 【實測】[AreaOneChest.mp4][] · [L10ChestRewards.png][] · [ThroneChest.mp4][]；`GetAreaChestRewards`【APK】 |
| 生命 | 上限 5；失敗扣 1（5→4）；過關不扣 | 【實測】[L10FailedHome.mp4][] · [L10Life.png][] |
| 自然回命 | 每 30 分鐘 1 命（3／00:00→4／29:59）；面板與首頁 HUD 相差 933 ms 更新 | 【實測】[LifeRecovery.mp4][]；`FullLivesTimeInMs`、`RemainingSecondsToNextLife`【APK】 |
| 補命 | Refill 900 幣（3 命、4 命同價，一次補幾顆未驗證）；Free lives 需先入隊 | 【實測】[LifeOffer.mp4][] · [FreeLivesInfo.mp4][]；`GetLifeRefillPrice`、`SendHelpLifeRequest`【APK】 |
| 無限生命 | 每日獎 Day 1 15 分鐘；國王盃開賽 30 分鐘；Lightning Rush 開賽 30 分鐘（與剩餘時間相加）；國王盃首獎預覽含 3 小時 | 【實測】[DailyClaim.mp4][] · [L24HomeFlow.mp4][] · [LightningRushPayout.mp4][] · [L24CupFirstPrizes.png][] |
| 續步報價 | 首報 900 幣換 +5 步（第 10、17、29 關三次相同）；同局第二輪價格未知 | 【實測】[L10OutOfMoves.mp4][] · [L17NaturalOffer.png][] · [L29EventOffer.png][]；`extraMovesTier1`、`extraMovesTier2`【APK】 |
| 活動期間的放棄 | 第一次拒絕後同框換成「You will lose your Books!」116 本，仍是 Play On 900；第二次拒絕才失敗 | 【實測】[L29EventDecline.mp4][] · [uiBookLoseWarn.png][] · [L29LostConfirmed.png][] |
| 道具解鎖 | 關前三件：第 7 關前各 ×3；關內：第 7 勝槌 ×3（第 8 關免費試用）、第 13 勝弓箭 ×3（第 14 關）、第 16 勝炮 ×3（第 17 關）、第 18 勝小丑帽 ×3（第 19 關）；免費試用不扣庫存 | 【實測】[HammerClaim.mp4][] · [ArrowClaim.mp4][] · [CannonClaim.mp4][] · [JesterUse.mp4][] |
| 國王夢魘 | 第 8、15、29 勝後；入口招牌皆 +50 幣；實收 101／50／88 幣、0 星 | 【實測】[NightmareReward.mp4][] · [NightmareTwoReward.mp4][] · [NightmareThreeResult.mp4][] |
| 國王盃 | 每主線勝 +1 盃，第三場夢魘 ×2；名次 48（1 盃）→ 36（2 盃，回城入口）→ 37（稍後被超過）→ 25（9 盃）；榜首 20→102 盃；首次查看剩 4:22:29 | 【實測】[CupFirstLook.mp4][] · [L25CupScore.png][] · [L30CupFinal.png][] |
| 寶藏之書 | 時限 1d 4h；階段 50（TNT ×1）／100（50 幣）／200（火箭 ×1）／1,200（光球 ×1）；全部完成預告 10,000 幣 | 【實測】[L27HomeFlow.mp4][] · [L28HomeFlow.mp4][] · [NightmareThreeResult.mp4][] |
| Lightning Rush | 邀請窗口約 3:59；按 Start 後個人賽 30 分鐘；啟動光球收閃電；榜 3→5 人；可晉 Gold | 【實測】[L30HomeFlow.mp4][] · [LightningRushRules.mp4][] · [L30RushRanking.png][] |
| 每日獎 | 7 天獎表；上方箱子節點 8／15／22／30；Day 1 是 15 分鐘無限生命 | 【實測】[L20HomeFlow.mp4][] · [DailyInfo.mp4][] |
| 卡冊門檻 | 「Reach level 41 to unlock Collection!」 | 【實測】[L30Cards.png][] |
| 30 勝後錢包 | 4,154 幣、1 星、Level 31、餐廳 5/9；＝2,000＋普通關 1,126＋獎勵關 239＋夢魘 239＋兩區寶箱 500＋寶藏之書 50 | 【實測】[L30Wallet.mp4][] · [L30WalletFinal.png][] |

## 各系統首次出現（以勝場數計）

| 時點 | 首次出現 | 證據 |
|---|---|---|
| 第 1 關前 | 出生年月與條款同意 → Android 通知權限（已拒絕） | 【實測】[Agree.mp4][] |
| 1 勝 | 第一次花星裝修（建城 1 星）、任務引導 | 【實測】[BuildCastle.mp4][] |
| 6 勝後（第 7 關前） | 關前道具三格開放，各 ×3 | 【實測】[L07PreBoost.mp4][] |
| 7 勝 | 皇家槌 ×3（第 8 關免費） | 【實測】[HammerClaim.mp4][] |
| 8 勝 | 國王夢魘一 | 【實測】[NightmareEntry.mp4][] |
| 9 勝 | 頭像與名稱引導 | 【實測】[ProfileHint.mp4][] |
| 10 勝（含第 10 關刻意失敗一次） | 第一次續步報價與扣命；城堡完工、區域寶箱、王座廳 | 【實測】[L10OutOfMoves.mp4][] · [AreaOneChest.mp4][] · [ThroneRoom.mp4][] |
| 13 勝 | 弓箭 ×3 | 【實測】[ArrowClaim.mp4][] |
| 14 勝 | Google Play 原生評分 | 【實測】[L14HomeFlow.mp4][] |
| 15 勝 | 國王夢魘二（60 秒限時） | 【實測】[NightmareTwoStart.mp4][] |
| 16 勝 | 炮 ×3 | 【實測】[CannonClaim.mp4][] |
| 18 勝 | 小丑帽 ×3 | 【實測】[L18balance.png][] |
| 19 勝 | 排行榜可進入（手動打開，World／Taiwan） | 【實測】[RankingsFirstVisit.mp4][] · [L19PlayerRanks.png][] |
| 第 20 關 | 獎勵關（收幣） | 【實測】[BonusLevelStart.mp4][] |
| 20 勝 | 每日獎、組隊引導；王座廳完工與寶箱；餐廳 | 【實測】[L20HomeFlow.mp4][] · [TeamGuide.mp4][] · [ThroneChest.mp4][] |
| 24 勝 | 國王盃＋30 分鐘無限生命 | 【實測】[L24HomeFlow.mp4][] |
| 27 勝 | 寶藏之書 | 【實測】[L27HomeFlow.mp4][] |
| 29 勝 | 國王夢魘三（活動 Rewards ×2） | 【實測】[NightmareThreeEntry.mp4][] · [NightmareThreeRule.png][] |
| 30 勝 | Lightning Rush；Collection 分頁顯示第 41 關解鎖 | 【實測】[L30HomeFlow.mp4][] · [CollectionAreas.mp4][] |

## 30 關時間軸

金幣欄是主線入帳（括號為入帳後錢包）；夢魘與寶箱另列在事件欄。

| 關 | 目標 | 起始／剩步 | 金幣 | 星的去向 | 新東西與事件 | 證據 |
|---:|---|---|---|---|---|---|
| 1 | 木箱 36 | 30／13 | +57（2,057） | 建城 1，城堡 1/6 | 首次教學、四色盤 | [L01Finish.mp4][] |
| 2 | 木箱 36 | 27／10 | +47（2,104） | 存 1 | 關前三格上鎖 | [L02balance.png][] |
| 3 | 木箱 25 | 27／20 | +64（2,168） | 噴泉 1，2/6 | 雙層木箱 | [L03LayeredBoxes.mp4][] |
| 4 | 草地 49 | 30／15 | +52（2,220） | 涼亭 2，3/6 | 草地教學、Tap to Skip | [L04EndRun.mp4][] |
| 5 | 草地 73 | 30／23 | +72（2,292） | 存 1 | 完整結算錄影 | [L05EndRun.mp4][] |
| 6 | 草地 72 | 35／14 | +48（2,340） | 灌木 2，4/6 | 左右分離盤 | [L06taskAfter.png][] |
| 7 | 木箱 17、草地 32 | 25／10 | +45（2,385） | 存 1 | 關前道具首開；勝後槌 ×3 | [L07PreBoost.mp4][] |
| 8 | 木箱 34、草地 25 | 27／8 | +32（2,417） | 花園 2，5/6 | 免費槌；勝後夢魘一 +101（2,518） | [HammerHit.mp4][] |
| 9 | 木箱 40 | 30／17 | +57（2,575） | 存 1 | 頭像引導 | [ProfileHint.mp4][] |
| 10 | 木箱 27、草地 27 | 32／16（第 2 局） | +55（2,630） | 種花 2，6/6；寶箱 +250（2,880） | 刻意失敗、續步 900／+5、5→4 命；王座廳 | [L10OutOfMoves.mp4][] |
| 11 | 白盤 40 | 27／11 | +44（2,924） | 存 1 | 櫥櫃 | [L11Enter.mp4][] |
| 12 | 白盤 40、木箱 32 | 30／11 | +37（2,961） | 存 2 | — | [L12BoardPlay.mp4][] |
| 13 | 白盤 30、木箱 40、草地 12 | 30／6 | +32（2,993） | 地毯 1＋王座 2，2/7 | 三目標；勝後弓箭 ×3 | [ThroneSeat.mp4][] |
| 14 | 白盤 60、木箱 8、草地 24 | 27／17 | +58（3,051） | 存 1 | 免費弓箭；勝後評分 | [ArrowStrike.mp4][] |
| 15 | 木箱 36、草地 36 | 23／8 | +38（3,089） | 狗床 1，3/7 | 勝後夢魘二 +50（3,139） | [NightmareTwoReward.mp4][] |
| 16 | 白盤 60、草地 24 | 35／14 | +51（3,190） | 彩窗 2，4/7 | 勝後炮 ×3 | [CannonClaim.mp4][] |
| 17 | 木箱 63、白盤 20 | 23／7（第 2 局） | +36（3,226） | 旗幟 1，5/7 | 自然失敗、免費炮、回城 3 命 | [L17RetryLoadout.mp4][] |
| 18 | 木箱 18、白盤 40、草地 16 | 24／4 | +27（3,253） | 盔甲 1，6/7 | 勝後小丑帽 ×3 | [L18balance.png][] |
| 19 | 白盤 40、木箱 20、草地 32 | 27／7 | +31（3,284） | 存 1 | 免費洗牌；排行榜；自然回命 | [JesterUse.mp4][] |
| 20 | 獎勵關：20 步收幣 | 20／0 | +239（3,523） | 雕像 2，7/7；寶箱 +250（3,773） | 每日獎、組隊引導、餐廳 | [L20BonusEnd.mp4][] |
| 21 | 信件 50 | 28／13 | +46（3,819） | 地毯 1，1/9 | 郵筒 | [L21BoardPlay.mp4][] |
| 22 | 信件 60 | 25／6 | +25（3,844） | 存 1 | — | [L22BoardPlay.mp4][] |
| 23 | 木箱 25、信件 45 | 20／2 | +21（3,865） | 壁爐 2，2/9 | 第一次用庫存弓箭 | [ArrowStockUse.mp4][] |
| 24 | 草地 32、信件 40 | 26／1 | +12（3,877） | 存 1 | 雙層草；勝後國王盃 | [L24HomeFlow.mp4][] |
| 25 | 木箱 36、白盤 30、信件 30 | 26／0 | +16（3,893） | 掛畫 2，3/9 | 零步後連鎖收尾 | [L25BoardPlay.mp4][] |
| 26 | 木箱 15、草地 36 | 23／7 | +29（3,922） | 存 1 | 上下分區 | [L26BoardPlay.mp4][] |
| 27 | 白盤 40、木箱 16、草地 16 | 21／3 | +31（3,953） | 窗簾 2，4/9 | 勝後寶藏之書 | [L27HomeFlow.mp4][] |
| 28 | 白盤 120、木箱 30 | 27／6 | +26，書 +50（4,029） | 存 1 | 雙光球教學；173 本跨兩階 | [L28HomeFlow.mp4][] |
| 29 | 木箱 27、草地 18、信件 50 | 25／2（第 2 局） | +21（4,050） | 鋼琴 2，5/9 | 活動期失敗、失書警告；勝後夢魘三 +88（4,138） | [L29EventDecline.mp4][] |
| 30 | 信件 200 | 22／1 | +16（4,154） | 存 1 | 勝後 Lightning Rush | [L30FinalMoves.mp4][] |

## 彈窗順序（實測樣本）

| 勝場 | 回城後依序出現 | 證據 |
|---|---|---|
| 1 | 大星入星欄 → 金幣入錢包（與任務遮罩重疊）→ 建城引導 | [L01Home.mp4][] |
| 10 | 星幣入帳 → 種花 → 寶箱 Tap to Open → 道具飛向關卡鍵、金幣飛向錢包 → Area Completed! → 新區 Unlock | [AreaOneRewards.mp4][] |
| 14 | 評分底表先蓋上（錢包仍舊值）→ Not now → 星 → 幣 | [L14HomeFlow.mp4][] · [ReviewDismiss.mp4][] |
| 20 | 星＋239 幣 → Daily Rewards 與資訊箭頭 → 規則 → 領 Day 1 → 組隊箭頭 → Teams | [L20HomeFlow.mp4][] · [TeamGuide.mp4][] |
| 24 | 星＋12 幣 → 國王盃 Started → ∞30 分紅心飛入生命欄 | [L24HomeFlow.mp4][] |
| 27 | 寶藏之書介紹卡（舊錢包）→ Continue → 星 → +31 幣 | [L27HomeFlow.mp4][] · [TreasureBookStart.mp4][] |
| 28 | 星＋26 幣 → 紅書 173 飛入，連發 TNT、50 幣兩階 | [L28HomeFlow.mp4][] |
| 30 | Lightning Rush 邀請（舊錢包）→ 規則／Start → ∞30 分 → 榜單 → 星 → +16 幣 → 紅書 118 → 小金盃 | [L30HomeFlow.mp4][] · [L30Wallet.mp4][] |

`FlowManager`、`DialogManager`、`offerPriorityHomescene`【APK】對應排程，優先權數值看不出。

## 沒看到的東西

本帳號前 30 關**未出現**：插頁廣告、看廣告補命／續步／加獎按鈕、去廣告購買；金幣商店、禮包（失敗、里程碑、首購、階梯）與外部直充；通行證（Royal Pass、Weekly Pass）；週任務與月度禮；隊伍內互動（30 關內本帳號沒有入隊；之後在第 31 關另做公會研究，見下方「公會（Teams）補充實測」）；連勝禮（銀／金／鑽）與強化光球；Hard／Super Hard 關前標示；無合法步時的自動洗牌；一鍵建全部裝修；活動結束的剩餘物兌換；回流禮、推播送達、鎖屏即時活動。APK 都有相應識別字（見 report 第八節），只能說明程式含有，不能說明對新玩家開放。

**未驗證**：同局第二輪續步價格與附贈物、Refill 一次補幾顆、國王盃與 Lightning Rush 的對手來源與期末發獎、夢魘 +101／+88 與招牌 +50 的差額來源、普通勝局底獎與每步幣值、斷簽與補簽、Day 2 以後的實領、夢魘失敗流程。

## 公會（Teams）補充實測（第 31 關帳號）

同一帳號通過第 30 關後，GPT 加入一支公開隊伍（Open、門檻 0）、幫兩位成員各一次、從隊伍活動入口通關第 31 關一次，再退出並確認。原始報告是 [team_ui.md](../evidence/RoyalMatch檢測/run_gpt_team/team_ui.md)；成員與隊伍一律代稱。對應卡：catalog X13～X15，分鏡 motion-fx-spec RM18、RM19。表中【APK 常數】是 GPT 用腳本讀 global-metadata 取得的欄位預設值（伺服器可能覆寫），和上方只有識別字的【APK】不同。

| 項目 | 數字 | 來源 |
|---|---|---|
| 入隊門檻 | 待玩第 21 關 | 【APK 常數】`SocialManager.MinLevelToJoinTeam = 21`；第 20 勝（待玩第 21 關）出現強制引導【實測】 |
| 第一次看到入隊理由 | 第 19 勝，缺命面板 Free lives →「入隊拿免費生命」說明卡 | 【實測】`run_gpt/videos/FreeLivesInfo.mp4` |
| 強制引導 | 第 20 勝領完每日獎 → 暗幕＋箭頭指底欄第四格 → 福利卡 → 第二支箭頭指 Join | 【實測】`run_gpt/videos/TeamGuide.mp4` |
| 隊伍人數上限 | 50 | 【實測】推薦、搜尋、排行樣本 |
| 建隊費用 | 100 幣 | 【實測】表單；【APK】`CreateTeamAmount = 100` |
| 加入 | 按 Join 約 0.5 秒等待圓環後直接進聊天室，沒有慶祝彈窗 | 【實測】`run_gpt_team/videos/08_join.mp4` |
| 幫忙一次 | 對方 4/5→5/5；幫忙者 +5 金幣（4,154→4,159→4,164） | 【實測】`09_help_one.mp4`、`22_help_two.mp4`；【APK】`HelpCoinAmount = 5` |
| 再次求命間隔 | 4 小時 | 【APK】`DefaultLifeRequestTime = 14400`（未實測） |
| 隊分 | 本人加入 +31、通關 +1、退出 −32，與待玩關號一致 | 【實測】 |
| Team Treasure | 一般關每勝 +1 船舵、末箱 2,500、貢獻榜前三名的介面顯示加成 ×2【實測】；解鎖第 23 關、`ContributionRankLimit = 3`、`ContributionBoosterCount = 2`【APK 常數】；實際派獎未驗證 | `35_treasure_home_credit.mp4`、`36_treasure_progress.mp4`、`shots/layout_treasure.png` |
| 退出 | 一層 Yes／No 確認，Yes 後回推薦清單、容量 43→42 | 【實測】`39_leave_cancel_reopen.mp4` |

**未驗證**：自己發起求命與冷卻顯示、新訊息即時進場、申請制隊伍、滿員或門檻不足按 Join 的回應、寶箱實際派獎、隊伍對戰與錦標賽（只有 APK 識別字）、底欄綠色數字標記的含義（兩次幫忙後仍顯示 1）。

## 限制

- 單一帳號、單一裝置：Android 模擬器 540 × 1200；第 9 關後由前次測試接續同一帳號。廣告、禮包、對手分組可能受 A/B 與地區影響，`AbTestUserGroup`、`IsEarlyKingNightmareAbEnabled`【APK】，本樣本無法判定分組。
- 錄影無聲，不能核對音效；模擬器沒有實體震動，觸覺強弱與延遲無法量測（只量得到畫面上的盤框位移，例如 TNT 整盤平移約 10～17 px）。
- 錄影沒有觸點，只能量「按鈕出現」與「按後畫面改變」，不能量最早可輸入的畫格。
- 逐關耗時含截圖、錄影、取證停手，不能當成玩家實際時長。
- 只跨兩天（12-02～12-03），每日獎只領 Day 1；失敗樣本 3 次（1 次刻意），不足以推論動態難度。

## 團隊可以引用的觀察

- 每種資源都有固定的落點：步數在右上、局內獎額在左上 Reward、星在右上星欄、金幣在左上錢包、工具飛向關卡鍵、活動物飛向資源欄下方的活動條。玩家看飛行方向就知道拿到什麼。
- 星只做一件事（裝修），金幣做另外幾件事（續步、補命）。一關一星、一項 1～3 星，大約每 10 勝完成一區。
- 道具都是「勝後送 3 件 → 下一關免費試一次 → 庫存仍是 3」，新功能平均每 2～4 勝出現一個；第 20 勝之後新增的多半是活動與競賽。
- 第 20 勝後，彈窗開始排在主線入帳之前（寶藏之書、Lightning Rush），F5 的「入帳先於活動」在這裡被打破。

[notes.md]: <../evidence/RoyalMatch檢測/run_gpt/notes.md>
[Agree.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/Agree.mp4>
[DenyNotifications.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/DenyNotifications.mp4>
[L01Boxes.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/L01Boxes.mp4>
[L01Finish.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/L01Finish.mp4>
[L01Home.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/L01Home.mp4>
[BuildCastle.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/BuildCastle.mp4>
[L03LayeredBoxes.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/L03LayeredBoxes.mp4>
[L04EndRun.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/L04EndRun.mp4>
[L05EndRun.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/L05EndRun.mp4>
[L07PreBoost.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/L07PreBoost.mp4>
[HammerClaim.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/HammerClaim.mp4>
[HammerHit.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/HammerHit.mp4>
[InvalidSwap.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/InvalidSwap.mp4>
[NightmareEntry.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/NightmareEntry.mp4>
[NightmareReward.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/NightmareReward.mp4>
[ProfileHint.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/ProfileHint.mp4>
[L10LowMoves.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/L10LowMoves.mp4>
[L10OutOfMoves.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/L10OutOfMoves.mp4>
[L10Decline.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/L10Decline.mp4>
[L10FailedHome.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/L10FailedHome.mp4>
[AreaOneChest.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/AreaOneChest.mp4>
[AreaOneRewards.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/AreaOneRewards.mp4>
[ThroneRoom.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/ThroneRoom.mp4>
[L11Enter.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/L11Enter.mp4>
[L12BoardPlay.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/L12BoardPlay.mp4>
[ThroneSeat.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/ThroneSeat.mp4>
[ArrowClaim.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/ArrowClaim.mp4>
[ArrowStrike.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/ArrowStrike.mp4>
[L14HomeFlow.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/L14HomeFlow.mp4>
[ReviewDismiss.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/ReviewDismiss.mp4>
[NightmareTwoStart.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/NightmareTwoStart.mp4>
[NightmareTwoPlay.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/NightmareTwoPlay.mp4>
[NightmareTwoReward.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/NightmareTwoReward.mp4>
[CannonClaim.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/CannonClaim.mp4>
[L17RetryLoadout.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/L17RetryLoadout.mp4>
[JesterUse.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/JesterUse.mp4>
[RankingsFirstVisit.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/RankingsFirstVisit.mp4>
[LifeRecovery.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/LifeRecovery.mp4>
[LifeOffer.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/LifeOffer.mp4>
[FreeLivesInfo.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/FreeLivesInfo.mp4>
[BonusLevelStart.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/BonusLevelStart.mp4>
[BonusTntCoins.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/BonusTntCoins.mp4>
[L20BonusEnd.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/L20BonusEnd.mp4>
[L20HomeFlow.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/L20HomeFlow.mp4>
[DailyInfo.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/DailyInfo.mp4>
[DailyClaim.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/DailyClaim.mp4>
[TeamGuide.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/TeamGuide.mp4>
[ThroneChest.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/ThroneChest.mp4>
[L21BoardPlay.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/L21BoardPlay.mp4>
[L22BoardPlay.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/L22BoardPlay.mp4>
[ArrowStockUse.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/ArrowStockUse.mp4>
[L24HomeFlow.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/L24HomeFlow.mp4>
[CupFirstLook.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/CupFirstLook.mp4>
[L25BoardPlay.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/L25BoardPlay.mp4>
[L26BoardPlay.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/L26BoardPlay.mp4>
[L27HomeFlow.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/L27HomeFlow.mp4>
[TreasureBookStart.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/TreasureBookStart.mp4>
[L28HomeFlow.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/L28HomeFlow.mp4>
[L29EventDecline.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/L29EventDecline.mp4>
[NightmareThreeEntry.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/NightmareThreeEntry.mp4>
[NightmareThreeResult.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/NightmareThreeResult.mp4>
[L30FinalMoves.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/L30FinalMoves.mp4>
[L30HomeFlow.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/L30HomeFlow.mp4>
[LightningRushRules.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/LightningRushRules.mp4>
[LightningRushPayout.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/LightningRushPayout.mp4>
[L30Wallet.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/L30Wallet.mp4>
[CollectionAreas.mp4]: <../evidence/RoyalMatch檢測/run_gpt/videos/CollectionAreas.mp4>
[play07/0017.png]: <../evidence/RoyalMatch檢測/run_gpt/shots/play07/0017.png>
[rMoves.png]: <../evidence/RoyalMatch檢測/run_gpt/shots/rMoves.png>
[L02balance.png]: <../evidence/RoyalMatch檢測/run_gpt/shots/L02balance.png>
[L06taskAfter.png]: <../evidence/RoyalMatch檢測/run_gpt/shots/L06taskAfter.png>
[L10Life.png]: <../evidence/RoyalMatch檢測/run_gpt/shots/L10Life.png>
[L10ChestRewards.png]: <../evidence/RoyalMatch檢測/run_gpt/shots/L10ChestRewards.png>
[L13ThronePlaced.png]: <../evidence/RoyalMatch檢測/run_gpt/shots/L13ThronePlaced.png>
[L17NaturalOffer.png]: <../evidence/RoyalMatch檢測/run_gpt/shots/L17NaturalOffer.png>
[L18balance.png]: <../evidence/RoyalMatch檢測/run_gpt/shots/L18balance.png>
[L19PlayerRanks.png]: <../evidence/RoyalMatch檢測/run_gpt/shots/L19PlayerRanks.png>
[L24CupFirstPrizes.png]: <../evidence/RoyalMatch檢測/run_gpt/shots/L24CupFirstPrizes.png>
[L25CupScore.png]: <../evidence/RoyalMatch檢測/run_gpt/shots/L25CupScore.png>
[L29EventOffer.png]: <../evidence/RoyalMatch檢測/run_gpt/shots/L29EventOffer.png>
[uiBookLoseWarn.png]: <../evidence/RoyalMatch檢測/run_gpt/shots/uiBookLoseWarn.png>
[L29LostConfirmed.png]: <../evidence/RoyalMatch檢測/run_gpt/shots/L29LostConfirmed.png>
[L29TaskBefore.png]: <../evidence/RoyalMatch檢測/run_gpt/shots/L29TaskBefore.png>
[L30NextTaskCost.png]: <../evidence/RoyalMatch檢測/run_gpt/shots/L30NextTaskCost.png>
[L30CupFinal.png]: <../evidence/RoyalMatch檢測/run_gpt/shots/L30CupFinal.png>
[L30RushRanking.png]: <../evidence/RoyalMatch檢測/run_gpt/shots/L30RushRanking.png>
[L30Cards.png]: <../evidence/RoyalMatch檢測/run_gpt/shots/L30Cards.png>
[L30WalletFinal.png]: <../evidence/RoyalMatch檢測/run_gpt/shots/L30WalletFinal.png>
[NightmareThreeRule.png]: <../evidence/RoyalMatch檢測/run_gpt/shots/NightmareThreeRule.png>
[Neon L01_match_and_idle.mp4]: <../evidence/RoyalMatch檢測/run_gemini/videos/L01_match_and_idle.mp4>
[Neon L11_low_moves_4_to_3.mp4]: <../evidence/RoyalMatch檢測/run_gemini/videos/L11_low_moves_4_to_3.mp4>
[Neon L02_win_skip_test.mp4]: <../evidence/RoyalMatch檢測/run_gemini/videos/L02_win_skip_test.mp4>
