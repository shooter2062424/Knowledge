# 「已徹底解決 JEPA」?INTACT、SADL 兩篇前置論文讀原文對帳,加非官方復現與 360°-JEPA(Why QQ)

> **主題分類:** AI / 世界模型 / JEPA 與表徵學習
> **來源:** YouTube 頻道 Why QQ〈[LLM 真的走错路了?浙大博士生宣称攻克 JEPA,LeCun 留下 👀](https://www.youtube.com/watch?v=Bqg1Udg0zwA)〉,上傳 2026-12-16,片長 8:26;官方 zh-Hans 字幕(含時間)
> **整理日期:** 2026-12-17(查證日同為 2026-12-17)
> **立場:** 說明欄與片尾無業配、無自家產品、無聯盟連結;說明欄列出四個參考連結(360°-JEPA、INTACT、SADL、V-JEPA 2),本筆記全部讀過原文。影片自述「不聽口號,直接翻論文、查代碼、對實驗數據」。

## 重點整理

- **頭條聲明本身:** 浙大博士生孫俊涵(Junhan Sun,X 帳號 @DavidSunok47)於 2026-12-13(UTC 14:39,北京時間晚間)發文,原文三行英文:「I've completely solved JEPA. A new era—the multimodal era—is coming. I will open-source it.」(經 fxtwitter 讀到原帖,約 3.45 萬讚、1,196 萬瀏覽)。影片 [0:00](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=0) 起的轉述與原帖一致。
- **截至 2026-12-17,「已徹底解決」沒有對應的新論文、新程式碼或新權重**:arXiv 以 Junhan Sun 查到的最新論文是 2026-11-29 的 HiGRTrack(物件追蹤,與此無關);浙大 zju3dv 組織 12-14 至 12-16 有推送的是 SADL(僅 BatchNorm 時序洩漏的小修補 PR,不是新方法)與無關專案;GitHub 追蹤倉庫 hhxpoint/solved-jepa(12-14)、非官方復現 open_solved_jepa(12-16)都明寫「官方論文與程式碼尚未發布」。**所以這句話目前只能當(未證實)的聲明。**
- **能讀到、能跑的是兩篇前置論文,而且作者就是孫俊涵本人**(INTACT、SADL 皆第一作者;影片說「參與發出來的」其實偏保守)。兩篇各打一堵牆:
  - **INTACT(arXiv 2607.26056)打「規劃太慢」:** 訓練時學「意圖到動作」的共用算子,部署不搜尋。Direct 模式在 PushT / Cube / Reacher / TwoRoom 四任務平均成功率 **95.61%**;PushT 上每次規劃 **3.9–4.8 ms**,對比有 actor 的 CEM(9,000 個候選)**1,480 ms**,約 300 倍。主幹 **18.03M**、共用動作算子 **2.91M** 參數。
  - **SADL(arXiv 2611.21596)打「特徵坍塌」:** 十個隨機種子的坍塌率 **50% → 0%**,訓練一個 epoch 後編碼器有效秩為基線的 **3.4–6.4 倍**、潛在預測誤差降到 **1/20–1/303**。
- **兩篇的邊界都寫在論文裡:** INTACT 假設已知任務域索引與任務專屬模組、只用專家成功軌跡、沒有失敗恢復示範;SADL 只在 ViT-Tiny / ViT-S 規模、零空間論證只針對 BatchNorm 投影器,在本來就健康的 CIFAR-10 上增益在種子噪聲內。**不能外推成「超大多模態 JEPA 已穩」。**
- **「18M 參數、約 4,400 條純模擬資料、22 種物體真機抓放成功率超過 80%」(未證實):** 只在群聊截圖與社群轉述中,我沒有在任何一手來源讀到「4,400」或「22 個物體」。18M 與 INTACT 的 18.03M 只是量級接近,不能當作新模型就是 INTACT 放大。
- **非官方復現 open_solved_jepa(vanwayplus,MIT,658 星)是第三方作品,不能算在孫俊涵頭上:** 影片引用的 15.29M 參數、1.83 ms、LIBERO 40 任務 10 樣本 57.5% / 20 樣本 51.7%、LIBERO-10 16.7% 與該倉庫 12-15 版 README 一致;但倉庫 12-16 的最新 README 已改成 15.16M、1.62 ms、20 樣本 46.7%、LIBERO-10 23.3%。**數字會隨復現者改版,引用時要註明版本日期。**
- **360°-JEPA(arXiv 2612.22573)是完全不同的團隊**(DeepCybo、中關村學院等,與孫俊涵無關),針對全景影像的極區畸變與視角旋轉:對 V-JEPA 2.1-L 的旋轉語意分割 mIoU 從 28.88 提升到 46.69(+17.81)。限制:只處理繞固定光心的旋轉,相機平移、深度視差與動態物體留待後續。
- **影片的結論值得留:** LLM 與 JEPA 不必二選一;可行的系統多半是混合架構,語言與符號層歸 LLM,連續畫面的時空表徵與動作後果推演歸 JEPA 類世界模型,最底層是規劃器與控制策略。V-JEPA 2 本身就把視覺表徵接上 LLM 做影片問答(8B 版在 PerceptionTest 84.0、TempCompass 76.9)。

## 1. 先把 JEPA 與 LLM 的差別說清楚

LLM 的訓練目標是「給上文,預測下一個 token 的條件機率」([0:36](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=26) 起);若對影片逐像素預測下一幀,算力會浪費在車漆反光、地面紋理這些隨機細節([0:49](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=39))。JEPA(Joint-Embedding Predictive Architecture,聯合嵌入預測架構)略過像素重建:先把畫面壓進潛在空間,用可見上下文預測目標區域或未來狀態的**潛在表徵**([0:59](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=49))。影片也提醒不要亂畫等號:能預測潛在表徵,不代表天生懂物理,要拉到控制任務、分布外測試與長時序真實環境驗貨([1:13](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=63))。

概念背景(LeCun 2022 年立場論文、表徵坍塌為什麼是 JEPA 的老問題、Barlow Twins / VICReg 怎麼避開)在 [[jepa-lecun-world-models]] 已有完整整理,此處不重複。影片給的脈絡([1:26](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=76) 起):2022 立場論文 → 2023 I-JEPA(靜態圖遮擋塊)→ 2024 V-JEPA(加入影片時空運動)→ 2025 V-JEPA 2(先看影片累積經驗,再配規劃器驅動機械臂)。

**V-JEPA 2 一手核對(arXiv 2506.09985,2025-06-11):** 在超過 100 萬小時影片與影像上預訓練、動作無關;Something-Something v2 top-1 77.3%、Epic-Kitchens-100 動作預期 recall@5 39.7;與 LLM 對齊後 8B 版在 PerceptionTest 84.0、TempCompass 76.9;再用不到 62 小時的 DROID 無標註機器人影片後訓練出動作條件世界模型 V-JEPA 2-AC,零樣本部署到兩個實驗室的 Franka 機械臂做抓放。影片說的「先看影片攢經驗,再配規劃器驅動機械臂」屬實。

影片點出落地的兩堵牆([1:56](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=106)):**特徵空間容易塌掉**,以及**每次動作都要在線搜尋大批候選,延遲高**。孫俊涵的兩篇前置論文剛好各打一堵([2:11](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=121))。

```mermaid
flowchart LR
    A["JEPA 落地的兩堵牆"] --> B["牆一:表徵坍塌<br/>編碼器對任何輸入輸出近乎相同向量"]
    A --> C["牆二:規劃太慢<br/>每步在線搜尋候選動作"]
    B --> D["SADL<br/>arXiv 2611.21596<br/>供需幾何損失"]
    C --> E["INTACT<br/>arXiv 2607.26056<br/>意圖到動作,免搜尋"]
    D --> F["十種子坍塌率 50% 到 0%"]
    E --> G["PushT 規劃 1480 ms 到 3.9 至 4.8 ms"]
    F --> H["邊界:ViT-Tiny / ViT-S、BatchNorm 投影器"]
    G --> I["邊界:任務域索引、專家成功軌跡"]
```

## 2. INTACT:把「搜尋」搬到訓練階段(arXiv 2607.26056)

**作者與版本:** Junhan Sun(第一作者,浙大 CAD&CG 國家重點實驗室)等 20 人,另有 RoboParty Lab、清華 AIR;v1 於 2026-07-28 投稿,v2 於 2026-12-03 修訂(以下數字來自目前版本全文)。官方程式碼在 zju3dv/INTACT-JEPA(MIT,1,112 星,倉庫內有 `checkpoints/` 目錄)。

**核心做法:** 世界模型能預測「動作如何改變世界」,但目標導向控制通常要在部署時取樣候選動作、逐一推演、挑出能到達目標的。INTACT 問:這個搜尋能否在訓練時就學掉?它從無獎勵、有動作標註的軌跡學一個「可執行的潛在意圖空間」:每個動作配兩種意圖,**局部轉移**(這一步造成的潛在位移)與**未來目標**(行動前就看得到的未來畫面)。同一個共用的「意圖到動作」算子同時被這兩種監督訓練,於是局部監督塑造出與動作相關的表徵,同一套動作語意再轉用到目標條件控制。**Direct 模式**下算子直接把視覺目標映射成動作計畫,不搜尋([2:38](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=148) 起影片的講法與論文一致)。

**論文 Table II 的對照(同一個一個 epoch 的任務專屬檢查點、PushT 計時):**

| 推論方式 | 候選數 | 規劃端延遲 | 四任務平均成功率 |
|---|---|---|---|
| Pure CEM(關掉動作算子) | 9,000(300×30) | 1,650 ms | 80.86% ±0.51 |
| Actor-on CEM(以算子輸出初始化) | 9,000 | **1,480 ms** | 94.61% ±0.82 |
| **Direct(免搜尋)** | 0 | **3.9–4.8 ms** | **95.61% ±0.59** |
| Guarded A(選用的局部驗證) | 384 | 203 ms | 96.58% ±0.44 |

- 逐任務成功率(Direct):PushT 87.44%、Cube 100.00%、Reacher 97.33%、TwoRoom 97.67%;訓練只有**一個 epoch**(論文說是 LeWM 訓練 epoch 數的十分之一),三個獨立檢查點、每個 300 集評估。
- **最容易誤讀的點(影片 [2:57](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=167) 已提醒):** 300 倍指的是「規劃器自己算動作的時間」,論文稱 planner-side latency,不是機械臂動得快 300 倍,馬達轉速不變。論文 PushT 4.8 ms 對 1.48 s 約 300 倍;若用 3.9 ms 則約 380 倍,所以「三百倍」是取較保守的端點。
- **參數量:** 主幹 18.03M、共用動作算子 2.91M 可訓練參數(三層、寬 1,024 的 LayerNorm/GELU MLP);前向模型六層因果 Transformer、16 頭、歷史長度 3。
- **真機:** 在 AgileX Piper 雙臂平台做 ClickBell(看見鈴鐺並按下),只用 16,000 集模擬軌跡訓練、**沒有真機微調**:銀鈴 11/20(55%)、藍鈴 13/20(65%),合計 **24/40 = 60%**;同協議下 LeWM 接近 0。真機規劃端延遲 15–16 ms(RTX 5060)。**這是兩個鈴鐺的按壓任務,不是通用抓取。**
- **限制(論文結論章原文要點):** 共用控制器假設已知任務域索引與任務專屬模組;訓練只用成功的專家軌跡、沒有明確的恢復示範,偏離超出控制器的泛化恢復能力時可能回不到成功軌跡([3:16](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=186) 影片的「半路抓偏怎麼自主恢復還得打問號」就是這條);高斯平均可能把不相容的動作模式平均掉;前向模型的誤差會影響後續區塊。

## 3. SADL:把「別塌」變成供需問題(arXiv 2611.21596)

**作者與版本:** Junhan Sun(第一作者)等,2026-11-16 投稿,49 頁;官方程式碼 zju3dv/SADL(MIT,331 星,12-15 有 BatchNorm 時序洩漏的修補合併)。

**問題:** 損失只比對潛在向量距離時,編碼器可以對所有輸入輸出幾乎相同的向量,預測誤差帳面歸零、特徵空間卻擠成一團([3:28](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=198) 起)。論文進一步指出:**單靠把投影器輸出約束好並不能防坍塌**。從初始化起,編碼器表徵就被一個「所有輸入共有的成分」主導;批次正規化(BatchNorm)的投影器會把這個共有成分抹掉,因此投影器之後再加的正則化碰不到它,表徵間的差異逐漸縮小直到坍塌。

**SADL(Supply And Demand Loss):** 保留原訓練目標;「需求」是正則化要求的特徵差異、「供給」是編碼器實際能提供的差異;**供給不足時才直接約束編碼器,達標就撤掉**,所以不加輔助網路、不加可訓練參數、不改架構,可搭配不同的需求正則器(論文測了 VISReg、SIGReg、QQWorld)。

**論文數字(與影片逐項吻合):**

- 十個隨機種子、LeWM 與 INTACT 實驗:坍塌率 **50% → 0%**([4:06](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=236))。
- 一個 epoch 後,四任務聯合訓練的編碼器有效秩為基線的 **3.4–6.4 倍**、潛在預測損失降到基線的 **1/20–1/303**([4:11](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=241)、[4:15](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=245))。單任務設定下六組配對則是成功率增加 20.6–36.7 個百分點、預測損失降 48–155 倍。
- 與 INTACT 搭配,多種需求正則器下平均免搜尋控制成功率 >95%;損失權重在數個數量級內變動表現仍穩定。
- **限制(論文原文):** 零空間論證專屬於 BatchNorm 投影器,其他正規化的投影器有不同的不變性,論文沒分析;`ktr` 只量二階關聯;模型是 ViT-Tiny 與 ViT-S;在基線本來就健康的 CIFAR-10 上增益落在種子噪聲內([4:21](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=251)、[4:27](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=257))。

## 4. 社群爆料與非官方復現:哪些有證據、哪些沒有

**傳聞([4:44](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=274) 起):** 新模型約 1,800 萬參數、從零預訓練、約 4,400 條純模擬資料、22 種物體的真機抓放成功率超過 80%。影片自己把它標為社群轉述、未驗證([5:27](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=317)),並指出 INTACT 的主幹正好是 18.03M + 2.91M,量級對得上,但「體量接近不代表是舊論文簡單放大」([5:12](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=302))。本次我在 INTACT / SADL 全文、open_solved_jepa 倉庫文件與 hhxpoint/solved-jepa 的 README 都沒找到「4,400」或「22 個物體」的出處,因此這組數字**(未證實)**。

**Hacker News([5:42](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=332)):** 以 HN 搜尋 API 找到四條連到原帖的提交(12-14 至 12-15),都只是把原帖連結貼上,討論稀少。「JEPA May Be Solved?」(12-14,6 分、1 則留言)的留言是「這到底可能是什麼意思?」;「I've completely solved JEPA…」(12-15,10 分、2 則留言)有人問「為什麼這會被報導」。**沒有找到影片所說「追問解決的到底是訓練坍塌、特定機械臂控制還是通用多模態世界模型」的具體討論串**,只能確認社群有開帖,內容是否如影片描述**(未能核實)**。

**open_solved_jepa([5:55](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=345)):** 作者 vanwayplus,MIT,2026-12-14 建立,查證時 658 星。README 開宗明義:非原作者官方、基於作者過往開源的 SADL / INTACT-JEPA 元件,以「零手寫模板的置中 CKA + Δz 對齊」重建,把語言指令對齊到潛在狀態位移而非靜態狀態。重要細節:

| 項目 | 影片引用(對應倉庫 12-15 版 README) | 倉庫 12-16 最新版 README |
|---|---|---|
| 參數量 | 15.29M(推論時 10.28M) | 15.16M(推論時 10.16M) |
| 延遲(H200,eager) | 1.83 ms | 1.62 ms |
| LIBERO 40 任務平均成功率 | 10 樣本 57.5%、20 樣本 51.7% | 20 樣本 46.7% |
| LIBERO-10(長時序) | 16.7%(20 樣本) | 23.3% |
| 已列出的結構限制 | 無任務歷史狀態、多子目標會混淆;相似干擾物使成功率歸零 | 同左,另列反義詞反轉需訓練資料含雙向動作軸 |

- 同一份 README 自己列的公開基線(OpenVLA-OFT 97.1%、π0 約 95.5%、OpenVLA 76.5% 等,數字是該倉庫自列、我未逐一核實)遠高於 46.7–57.5%,因此這個復現**不能當成「JEPA 已超越 VLA」的證據**,更像是壓力測試與缺點盤點。
- 該倉庫引用的「Leaked Original」規格表(約 18M、約 2 ms)來自未公開的轉述,倉庫自己也標註 unpublished ref。

## 5. 360°-JEPA:另一條路,別和孫俊涵混在一起(arXiv 2612.22573)

作者群來自武漢大學、中關村學院、DeepCybo 等(第一作者 Yao Zhang),與孫俊涵無關([6:45](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=395) 影片已先劃界)。論文 v2 日期 2026-12-15,標題〈Latent Prediction Is All You Need〉。

- **問題:** 平面影像預訓練的編碼器在全景(等距長方投影)上,傾斜或旋轉相機時極區嚴重畸變,表徵漂移。
- **做法:** 不改架構、不做像素重建;學生 ViT 看遮擋且旋轉的全景,預測動量教師在**對應物理射線**上的潛在表徵。球面旋轉 SO(3) 是已知的射線雙射,所以投影畸變本身就是稠密監督訊號。部署時推論成本不變(預測器與較高解析度教師只在適配階段使用)。
- **數字:** 一次通過 **85k** 張全景,DINOv3-L 約 **1.2–1.5 GPU 小時**(影片說「一個半小時適配」,論文是 GPU 小時,見附錄);旋轉語意分割在 **16 個骨幹中 15 個提升**;V-JEPA 2.1-L 的旋轉 mIoU **28.88 → 46.69(+17.81)**,方向性掉點從 33.24% 降到 3.09%;DINOv3 六個容量從 21M 到 **6.7B** 單調提升,到 54.98(正立)/54.49(旋轉)。
- **限制(論文第 7 節):** 只處理繞固定光心的 3D 旋轉造成的畸變;相機平移、深度相依的視差與動態場景運動是下一步([7:16](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=426)–[7:20](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=430))。

## 6. 影片的收尾論點:混合架構

LLM 管自然語言互動、知識調用與任務意圖;JEPA 類編碼器從連續畫面提煉時空表徵,配世界模型推演動作後果;最底層交給規劃器與控制策略驅動關節、處理現場誤差([7:32](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=442) 起)。評判標準是「論文、程式碼、權重、獨立復現」([8:01](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=471))。這與 [[sutton-enactive-ai]] 那條「行動認知」路線同屬大模型之外的具身思路,但各自的證據強度很不一樣。

## 應用案例

1. **讀到「已徹底解決 X」時的五步查證(本案實際做法):** ① 找原帖與時間(fxtwitter 讀到 12-13 原帖)→ ② 查有沒有新論文(arXiv 作者搜尋、作者 GitHub 組織近期提交)→ ③ 找該作者**既有**的可驗證成果(INTACT、SADL)→ ④ 逐項核對頭條數字的比較基準(1,480 ms 是 actor-on CEM、9,000 候選、PushT)→ ⑤ 區分官方、第三方復現、轉述。結論:能驗的是前置論文,頭條本身未證實。
2. **機器人團隊評估「免搜尋規劃」:** 若現有系統是 CEM / MPC 式世界模型規劃、延遲卡在秒級,可讀 INTACT 的 Table II,以自己的任務重現三行對照:關掉動作算子的 Pure CEM、Actor-on CEM、Direct。注意其前提是已知任務域索引與專家成功軌跡,而且測的是 PushT、Cube、Reacher、TwoRoom 這類模擬任務;換到自己的產線前先小規模驗證。
3. **自監督訓練疑似坍塌時的診斷:** 若 JEPA 訓練中預測損失很低但下游表現差,可借 SADL 的觀察,檢查編碼器輸出的有效秩與樣本間餘弦相似度,並確認投影器是否用 BatchNorm;SADL 的論文也提醒這個機制只針對 BatchNorm 投影器。
4. **引用復現專案的數字:** 引用 open_solved_jepa 時要寫版本日期(例如「12-15 版 LIBERO 10 樣本 57.5%,12-16 版 20 樣本 46.7%」),並同時列出它的公開基線落差,避免讀者誤以為已超越 OpenVLA 類方法。

## 附錄:查證紀錄

查證日 2026-12-17。arXiv 論文以 PDF 全文(pdftotext)讀取,不是只看摘要頁。

| 主張 | 影片時間 | 一手來源 | 結果 |
|---|---|---|---|
| 12-13 孫俊涵在 X 發「已徹底解決 JEPA、代碼馬上開源」 | [0:03](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=0) | fxtwitter API 讀原帖(2026-12-13 14:39 UTC,三行英文) | ✅已核實(影片「代码马上开源」為意譯) |
| LeCun 只回兩個眼睛表情 | [0:09](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=0) | 虎嗅(12-14 報導)、hhxpoint/solved-jepa 轉述;fxtwitter 讀不到回覆串 | ❓未能核實(只有二手;虎嗅另載 LeCun 12-14 說「等着看结果吧」,同為二手) |
| 孫俊涵「參與」INTACT 與 SADL | [2:11](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=121) | 兩篇 arXiv 作者欄 | ⚠️需修正:他是兩篇的第一作者 |
| INTACT 在 Actor-on CEM 規劃約 1,480 ms | [2:33](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=143) | 2607.26056 Table II(9,000 候選、PushT 計時) | ✅已核實 |
| INTACT 規劃延遲 3.9–4.8 ms | [2:47](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=157) | 同上 Table II;正文 PushT 4.8 ms | ✅已核實 |
| 四任務平均成功率 95.61% | [2:52](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=162) | 同上摘要與 Table II(95.61 ±0.59) | ✅已核實 |
| 節省的是規劃時間、不是動作變快三百倍 | [2:58](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=168) | 論文稱「planner-side latency」「about 300× faster」 | ✅已核實 |
| Piper 雙臂敲鈴只用模擬、無真機微調,24/40 = 60% | [3:06](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=176)–[3:12](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=182) | 同上 VI-F 節(11/20 + 13/20) | ✅已核實 |
| 限制:任務域索引、專家成功軌跡、不會自主恢復 | [3:16](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=186) | 同上結論章「Limitations and future work」 | ✅已核實 |
| SADL 十種子坍塌率 50% → 0 | [4:06](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=236) | 2611.21596 摘要與第 4 節 | ✅已核實 |
| 有效秩 3.4–6.4 倍、預測誤差 1/20 至 1/303 | [4:11](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=241)–[4:15](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=245) | 同上摘要;聯合四任務、編碼器 H 的有效秩 | ✅已核實 |
| 僅 Tiny / Small ViT、BatchNorm 投影器 | [4:21](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=251)–[4:27](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=257) | 同上 Limitations(ViT-Tiny 與 ViT-S) | ✅已核實 |
| INTACT 主幹 18.03M、共用動作算子 2.91M | [5:15](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=305)–[5:19](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=309) | 2607.26056 實作細節(18.03 與 2.91 百萬可訓練參數) | ✅已核實 |
| 傳聞:18M、約 4,400 條模擬資料、22 物體真機 >80% | [4:46](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=276)–[4:56](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=286) | 全文、倉庫、README 均無此數字 | ❓未能核實(影片已標未驗證) |
| 12-16 前新宣言沒有論文、程式碼、權重 | [5:27](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=317)–[5:32](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=322) | arXiv 作者搜尋、zju3dv 組織提交、非官方復現 README(查證日 12-17 同結論) | ✅已核實(截至 12-17) |
| HN 開帖追問「解決」指什麼 | [5:42](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=332) | HN Algolia API:四條提交,留言只有「這可能是什麼意思」與「為何有報導」 | ❓未能核實(找不到具體追問串) |
| open_solved_jepa:15.29M、1.83 ms | [6:10](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=360)–[6:12](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=362) | GitHub 倉庫 12-15 版 README | ⚠️需修正:12-16 最新版已改為 15.16M、1.62 ms |
| LIBERO 40 任務 10 樣本 57.5%、20 樣本 51.7% | [6:17](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=367)–[6:20](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=370) | 同上 12-15 版 README | ⚠️需修正:最新版為 20 樣本 46.7%,10 樣本欄位已移除 |
| LIBERO-10 長時序 16.7% | [6:22](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=372) | 同上 12-15 版(20 樣本) | ⚠️需修正:最新版 23.3% |
| 失敗模式:多子目標記憶瓶頸、反義詞失靈、相似干擾物下降 | [6:27](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=377)–[6:36](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=386) | 同上 README「Three Hard Structural Limitations」 | ✅已核實(最新版寫「雙向動作軸存在時反義詞反轉可達 75%」,反轉失靈取決於資料) |
| 360°-JEPA:8.5 萬張全景、一個半小時適配 | [6:58](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=408) | arXiv 2612.22573 摘要與引言 | ⚠️需修正:是約 1.2–1.5 GPU 小時,不是牆鐘一個半小時 |
| 16 個骨幹 15 個提升;DINOv3 測到 6.7B | [7:01](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=411)–[7:04](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=414) | 同上 | ✅已核實(旋轉語意分割) |
| V-JEPA 2.1-L 旋轉 mIoU 28.88 → 46.69(+17.81) | [7:08](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=418)–[7:14](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=424) | 同上正文與 Table | ✅已核實 |
| 360°-JEPA 限制:平移、視差、動態物體 | [7:16](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=426)–[7:20](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=430) | 同上第 7 節 | ✅已核實 |
| V-JEPA 2 把視覺表徵接 LLM 做影片問答、並可驅動機械臂 | [1:42](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=92)、[7:32](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=442) | arXiv 2506.09985 摘要 | ✅已核實 |
| 孫俊涵「已徹底解決 JEPA」成色 | [8:01](https://www.youtube.com/watch?v=Bqg1Udg0zwA&t=471) | 無論文、程式碼、權重可驗 | ❓未能核實(截至 2026-12-17) |

**字幕還原(簡中官方字幕,以說明欄與一手來源校正):** 「杨立昆」= Yann LeCun;「孙俊涵」= Junhan Sun;「松灵 Piper」= AgileX Piper(論文寫 AgileX);「Libero」= LIBERO;「V-JEPA 二点一 L」= V-JEPA 2.1-L;「三百六十度 JEPA」= 360°-JEPA;「Actor-on CEM」= 有動作算子初始化的交叉熵方法規劃。字幕無需推定的專有名詞。

## 相關筆記

- [[jepa-lecun-world-models]] — JEPA 的概念、表徵坍塌與 LeCun 的世界模型主張
- [[sutton-enactive-ai]] — 另一條不走 LLM 的行動認知與具身路線
- [[arc-agi-3-agentic-benchmark]] — 互動式世界、規劃能力的另一個評測視角
- [[sakana-autosim-programmatic-regression-agent-writes-physics-simulator-why-qq]] — 同頻道:讓 agent 寫物理模擬器,與世界模型互補
- [[deepseek-v4-1-flash-1214-parallel-tool-calls-benchmarks-third-party-why-qq]] — 同頻道同一套「自報 vs 第三方」對帳寫法

## 來源

- [Why QQ:LLM 真的走错路了?浙大博士生宣称攻克 JEPA,LeCun 留下 👀(YouTube,官方 zh-Hans 字幕)](https://www.youtube.com/watch?v=Bqg1Udg0zwA)
- [INTACT: Isomorphic Intent-to-Action Learning for Search-Free World Models(arXiv 2607.26056)](https://arxiv.org/abs/2607.26056);程式碼 [zju3dv/INTACT-JEPA](https://github.com/zju3dv/INTACT-JEPA)
- [SADL: On the Demand-Supply Geometry of Representation Collapse(arXiv 2611.21596)](https://arxiv.org/abs/2611.21596);程式碼 [zju3dv/SADL](https://github.com/zju3dv/SADL)
- [V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning(arXiv 2506.09985)](https://arxiv.org/abs/2506.09985)
- [360°-JEPA: Latent Prediction Is All You Need(arXiv 2612.22573)](https://arxiv.org/abs/2612.22573);[專案頁](https://deepcybo-physai.github.io/360-JEPA/)
- [孫俊涵 X 原帖(2026-12-13)](https://x.com/DavidSunok47/status/2132123317746499813)
- [vanwayplus/open_solved_jepa(非官方復現)](https://github.com/vanwayplus/open_solved_jepa)
- [hhxpoint/solved-jepa(事件追蹤)](https://github.com/hhxpoint/solved-jepa)
- [虎嗅:孫俊涵事件報導(2026-12-14)](https://www.huxiu.com/article/4913514.html)
- Hacker News 提交:[50889829](https://news.ycombinator.com/item?id=50889829)、[50899744](https://news.ycombinator.com/item?id=50899744)
