# 機械手臂 Sim-to-Real 的四棒循環:重建場景、擴增資料、搬到實機、實機修正

- **主題分類:** 科技 / 應用 AI / 機器人學習(Physical AI)
- **來源:** Semi AI Radar〈機械手臂研發團隊必看:Sim-to-Real 的四棒循環|Physical AI 概論〉(2026-12-17,11:20)。該片無字幕,逐字稿以 CPU 版 Whisper 轉錄。
- **整理日期:** 2026-12-19
- **立場:** 概論型影片,影片與說明欄未見業配或聯盟連結標示。片中引用的多數數字是各論文或公司**自報**,其中 GR00T、DreamZero、NuRec、Isaac 來自 NVIDIA,V-JEPA 2 來自 Meta,World Labs 已被 AMD 併購。

## 重點整理

- **問題:** 模擬器裡練得好的策略搬到實機會失敗,稱為 reality gap。影片歸納三個落差來源:畫面不同、受力不同(變形、摩擦)、把產線建進模擬太花時間。
- **四棒:** ① 真實場景搬進模擬(3DGS 類重建)② 擴增訓練資料(物理引擎加世界模型)③ 模擬策略搬到實機 ④ 在實機上做最後修正,失敗案例再回到模擬。
- **重建變便宜,但不是只要拍照。** GSWorld 仍要用 ArUco 標記定尺度、對齊機器人 URDF,再掛上碰撞網格與材質參數;PhysTwin 用的是三台 RGB-D 相機的影片。
- **物理引擎與世界模型分工(影片的判斷):** 接觸力靠物理引擎算,場景與物件變化靠世界模型生。DreamZero 論文自己也承認,需要公分以下精度的任務(插鑰匙、精密組裝)是它的弱項。
- **力控可以拆成「方向」與「大小」。** TDC 只在模擬裡學方向,大小留給現場人工設定;四項實機任務合計成功率 95%、受干擾時 90%(每任務 20 次加 5 次干擾,作者自報)。
- **實機強化學習可以很快,但有前提。** HIL-SERL 摘要寫 1 到 2.5 小時,論文表格裡的正時皮帶組裝實際花了 6 小時;作者也沒有做大量隨機化或非結構化環境的泛化測試。
- **RL-100 的 1000/1000 是兩種模型加總:** 多步 DDIM 版 450/450,蒸餾成一步的版本在七項任務 550/550,有一個子任務因安全理由沒測一步版。
- **模擬的另一個用途是評測。** World Labs 與 NVIDIA GR00T 2 都報告:好的模擬能保持策略之間的排名,可以先篩 checkpoint 再上實機。

## 四棒循環總圖

```mermaid
flowchart LR
    R["真實產線"] --> A["第一棒:場景重建<br/>3DGS / GSWorld / PhysTwin / NuRec"]
    A --> B["第二棒:擴增資料<br/>物理引擎 + 世界模型"]
    B --> C["第三棒:搬到實機<br/>方向在模擬學<br/>力的大小現場設定"]
    C --> D["第四棒:實機修正<br/>HIL-SERL / RL-100"]
    D -->|"失敗案例回模擬重現"| A
    D --> E["部署"]
```

## 第一棒:把真實搬進模擬

傳統做法是用 CAD 逐件建模、調顏色燈光([1:22](https://www.youtube.com/watch?v=XYnyLkFlX50&t=72s))。現在改用相機掃描重建。

| 技術 | 解決什麼 | 做法與條件 |
|---|---|---|
| **3D Gaussian Splatting**(Kerbl 等,SIGGRAPH 2023) | 外觀 | 從相機校正得到的稀疏點雲出發,用大量各向異性的 3D 高斯表示場景;論文宣稱 1080p 新視角合成可達即時(每秒 100 幀以上)。它只管外觀,不管物理 |
| **GSWorld**(UC San Diego、UCLA、Meta,arXiv 2510.20813) | 外觀加剛體物理 | 3DGS 負責畫面,物理引擎負責碰撞;提出 GSDF 資產格式(把高斯綁到 mesh,並含 URDF) |
| **PhysTwin**(哥倫比亞大學、UIUC,arXiv 2503.17973) | 可變形物 | 彈簧質點模型加高斯外觀;三台 RealSense D455、每段 1 到 10 秒的互動影片;示範繩子、絨毛玩具、布、包裹,可即時互動並做模型式規劃 |
| **NVIDIA Omniverse NuRec** | 產品化 | 一組 3DGS 函式庫,把相機或光達資料重建成 OpenUSD 場景,接 Isaac Sim(機器人)與 AlpaSim、CARLA(自駕);渲染用開源 gsplat |

GSWorld([1:46](https://www.youtube.com/watch?v=XYnyLkFlX50&t=96s))的實作細節對想複製的團隊很重要:

1. 用手機加機器人自身相機多角度拍攝,拍攝時同時記錄關節姿態。
2. 桌上放一張印出來的 ArUco 標記,解決 COLMAP 的尺度不確定。
3. 用 ICP 把機器人 URDF 對齊到重建點雲。
4. 再手動流程掛上碰撞網格與材質屬性。

論文示範的結果:零樣本 sim-to-real 模仿學習、在模擬裡做 DAgger(重置到失敗前一步、用運動規劃器補修正資料)、用模擬成功率預測實機排名。視覺強化學習部分,Grasp Banana 與 Tidy Table 的實機成功率是 30% 與 20%,對照直接用 ManiSkill 渲染訓練的 0% 與 5%。也就是說差距大幅縮小,但絕對值仍低。

## 第二棒:擴增訓練資料

遙控示範慢又貴([3:18](https://www.youtube.com/watch?v=XYnyLkFlX50&t=188s)),影片分成兩條路。

### 路線 A:物理引擎

- **Newton:** NVIDIA、Google DeepMind、Disney Research 開發,由 Linux Foundation 管理;建在 NVIDIA Warp 與 OpenUSD 上,MuJoCo Warp 是其中重要的求解器,支援可微分模擬。GitHub [newton-physics/newton](https://github.com/newton-physics/newton) 為 Apache-2.0,2026-12-19 查詢約 6.2k 星,最新版 v1.9.0(2026-12-10)。
- **Isaac Lab:** NVIDIA 的機器人學習框架,支援強化學習與示範學習。物理後端有 PhysX、Newton、OvPhysX,啟動時用 `physics=...` 這類 preset 選擇:

```bash
uv run isaaclab train --rl_library rsl_rl --task Isaac-Cartpole-Direct physics=newton_mjwarp
```

強項是力與滑動照物理公式算;代價是每個場景、每種材料都要先建模調參。

### 路線 B:世界模型

世界模型是看過大量影片後,能預測畫面接下來怎麼變的模型([3:57](https://www.youtube.com/watch?v=XYnyLkFlX50&t=227s))。

**GR00T-Dreams(合成資料流水線,研究名稱 DreamGen)**

1. 先收少量真人遙控軌跡(單一任務、單一環境),用它微調 Cosmos Predict-2。
2. 給一張起始圖加文字指令,生成大量「夢境」影片。
3. 用 Cosmos Reason 濾掉失敗或有瑕疵的影片。
4. 逆動力學模型(IDM)看前後兩幀,推回中間的動作,得到 neural trajectories。
5. 拿這些資料訓練或共同訓練視覺運動策略。

NVIDIA 自報:用這條流程做出 GR00T N1.5 的合成訓練資料花 36 小時,人工收集要近三個月([4:17](https://www.youtube.com/watch?v=XYnyLkFlX50&t=247s))。影片省略了第 1 步,實際上仍需要少量自家機器人的真實資料。

**World Action Model(WAM):影片與動作放同一個模型**

| | GR00T 2(NVIDIA,2026-11) | DreamZero(NVIDIA,arXiv 2602.15922) |
|---|---|---|
| 規模 | 預訓練:402,730 小時第一人稱工作影片、10,184 小時手持 UMI 示範、23,500 小時遙控資料 | 14B 自迴歸影片擴散模型,建在 Wan2.1 影像轉影片骨幹上 |
| 主要數字 | 50 個「目標機器人沒做過」的任務:零樣本 40%、1 次示範 71%、5 次示範 95% | 對新任務、新環境的平均任務進度比最好的預訓練 VLA 高 2 倍以上(AgiBot G1:62.2% 對 27.4%) |
| 硬體 | 適應階段用單張 RTX 5090 做 30 分鐘 LoRA 微調 | 7Hz 閉迴路控制需要 **2 片 GB200** |
| 限制 | 全部自報;官方頁寫程式碼 12 月釋出 | 次公分精度任務偏弱;視覺記憶只有約 6 秒 |

GR00T 2 的「沒練過」要看清楚:那 50 個任務在目標機器人的資料裡沒有,但在人類影片或其他機器人資料裡出現過([4:44](https://www.youtube.com/watch?v=XYnyLkFlX50&t=274s))。測試平台是雙手各 22 自由度的 Sharpa 靈巧手,不是一般夾爪手臂。

官方頁還有幾項影片沒講、但和插接任務直接相關的結果(皆自報,各項試驗次數不同):

- 三個接觸密集的插入任務,實機強化學習把成功率從監督式微調後的 40–76% 拉到 88–96%。
- 連插 5 條網路線:有 RL 的版本 19/20,沒有的 12/20;插 5 個充電器:20/20 對 2/20(由推理模型當上層代理、配合腳本技能)。
- 加入模擬資料後,G1 人形機器人的分布外成功率從 6.7% 升到 63.3%(Lightning 版)。
- 14 個策略在 25 個任務上的模擬與實機成功率相關:Pearson 0.92。

### 不畫畫面的世界模型:JEPA 路線

JEPA 不重建像素,只在嵌入空間預測下一步,背景原理見 [[jepa-lecun-world-models|JEPA 筆記]]。

- **V-JEPA 2-AC**(Meta,arXiv 2506.09985):先用超過 100 萬小時網路影片預訓練,再用 DROID 資料集不到 62 小時、無標註的機器人影片做動作條件訓練;零樣本部署到兩個實驗室的 Franka 手臂。
  - 每項 10 次試驗的平均:Reach 100%、抓杯 65%、抓盒 25%、取放杯 80%、取放盒 65%。
  - 在單張 RTX 4090 上每個動作要規劃 16 秒(對照的影片生成式 Cosmos 要 4 分鐘),離即時控制還很遠。
  - 限制:對相機位置敏感(作者手動試過多個位置)、長時程規劃誤差會累積。
- **LeWorldModel**(arXiv 2603.19312):只用兩個損失項端到端從像素訓練;約 1500 萬參數、單張 GPU 幾小時訓完,規劃比基礎模型型世界模型快最多 48 倍。**評測是 2D/3D 模擬控制任務,論文裡沒有實機結果**;規劃只限短時程。

### 兩條路怎麼分工

影片的結論是「物理引擎負責算對,世界模型負責看多」([6:22](https://www.youtube.com/watch?v=XYnyLkFlX50&t=372s)):插接卡住的零點幾毫米在影片上幾乎看不出來,接觸力仍要物理引擎算;換線材、背景、擺法則讓世界模型大量生成。

這是合理的工程取捨,但不是定論。GR00T 2 靠實機強化學習補精度,DreamZero 也引述近期研究認為 WAM 在公釐級任務上可能有優勢。

## 第三棒:從模擬搬到實機

### TDC:只搬方向,大小留給現場

浙江大學團隊的 TDC(CoRL 2026,arXiv 2602.14174)([6:35](https://www.youtube.com/watch?v=XYnyLkFlX50&t=385s))把力控拆成兩半:

| 成分 | 內容 | 由什麼決定 | 怎麼取得 |
|---|---|---|---|
| 方向 | 任務座標系,加上每個軸要用力控、高剛度位置控制或低剛度順應 | 任務幾何 | 在模擬自動產生示範,訓練由預訓練 VLA 改造的策略 |
| 大小 | 剛度值、目標力 | 真實的摩擦與彈性 | 部署時人工設定,交給導納控制器(admittance controller) |

實驗條件:Franka 手臂加兩台 RealSense D435;微波爐開門、插銷入孔(間隙 1 mm)、白板擦拭、開門四項任務;每項 2000 筆模擬示範(單張 RTX 4090 約 6 小時);平移/旋轉剛度固定 50/10,插銷目標力 2 N、擦白板 4 N。

結果:合計成功率 95%、受外力干擾 90%,比最好的對照組高 24 與 20 個百分點。插銷入孔本身是 90%(干擾下 100%,但干擾試驗只有 5 次且從接觸狀態開始,不能和前者直接比)。

作者列的限制:任務座標原點固定在末端執行器、剛度與力在整段任務中為常數、規劃器要人工寫、沒測過多點同時接觸(例如靈巧手)。

### 馬達電流估力矩

ByteDance Seed 的〈Closing the Reality Gap〉(arXiv 2601.02778)處理沒有力矩感測器的靈巧手([7:24](https://www.youtube.com/watch?v=XYnyLkFlX50&t=434s)):

1. 在準靜態條件下擬合「馬達電流 → 關節力矩」的對應,省掉力矩感測器。
2. 模擬中建模致動器的非理想特性(背隙、力矩速度飽和)並隨機化。
3. 用並行順向運動學快速模擬密集觸覺點。
4. 非對稱 actor-critic PPO 全在模擬訓練,零樣本部署到 12 自由度的五指手 xHand。

成果是可依指令追蹤抓握力(力與指令約呈線性)與手內轉物;完整觀測配置下,實機連續成功旋轉平均 25.1 次(10 次試驗)。限制:觸覺模擬是幾何近似、手是固定座、狀態估計仍靠外部視覺與 IMU。

## 第四棒:實機上的最後一哩

### HIL-SERL:人在迴圈裡

UC Berkeley Levine 團隊(arXiv 2410.21845,程式 [rail-berkeley/hil-serl](https://github.com/rail-berkeley/hil-serl))([8:05](https://www.youtube.com/watch?v=XYnyLkFlX50&t=475s))。做法是預訓練視覺骨幹、以 RLPD 為基礎的 off-policy RL、示範資料,加上人用遙控裝置即時介入修正,修正資料進回放緩衝區。

- 自報:比模仿學習與先前 RL 方法平均成功率高 2 倍、週期快 1.8 倍。
- USB 抓取插入任務:2.5 小時實機訓練,成功率 100%(對照 BC 26%),週期 6.7 秒對 13.4 秒;評估 100 次。
- 訓練時間多在 1 到 2.5 小時,但正時皮帶組裝是 6 小時。

### RL-100:離線改進為主,線上收尾

arXiv 2510.14830([8:47](https://www.youtube.com/watch?v=XYnyLkFlX50&t=517s))。三階段:遙控示範做模仿學習 → 在不斷累積的 rollout 上反覆做離線 RL → 少量線上 RL 補罕見失敗。建在擴散策略上,用 consistency distillation 把多步去噪壓成一步,才夠快。

- 8 個實機任務共 1000/1000(兩種模型加總,見上),最長連續 250/250(軟毛巾摺疊)。
- 環境與動力學改變時零樣本約 90%;任務大幅變化時少樣本適應 86.7%;人為干擾下約 96%。
- 榨果汁機器人在商場連續服務隨機客人約 7 小時無失敗。
- 子任務「取出榨汁」因示範本身有逆運動學不連續,一步版基於安全沒有測。

### 失敗送回模擬:World Labs 的 R2S2R

SceniX 在 2026-07-21 併入 World Labs,7 月 28 日發表 real-to-sim-to-real 引擎;AMD 在 2026-11-16 宣布完成收購 World Labs([9:41](https://www.youtube.com/watch?v=XYnyLkFlX50&t=571s))。

- 把一個真實任務重建成可互動模擬,用開迴路重播相同動作做模擬與實機對照驗證。
- 系統性改變外觀、物件擺放、雜物、物理參數、機器人狀態與視角。
- 展示的策略零實機資料訓練;線纜穿繞插拔、電源線整理、試管轉移等各自主運行一小時。
- 評測:每個 checkpoint 模擬 2000 次(分布內外各 1000)、實機 100 次(各 50),模擬保持了策略排名與失敗區域。

原文的提法值得記下:有用的模擬不需要和實機成功率完全一致,只要能支持同樣的決策(哪裡會失敗、哪個策略比較好、訓練中的改進會不會轉移)。這是公司部落格,沒有附論文、完整數據表或程式。

## 應用案例

### 案例:產線上「線材接頭插入插座」的手臂(影片的貫穿例子)

假設團隊有一台 6/7 軸手臂、平行夾爪、腕部力感測,目標是換線後兩週內重新上線。

| 步驟 | 要做什麼 | 驗收點 |
|---|---|---|
| 1. 重建 | 手機加腕部相機繞工站拍攝,放 ArUco 標記定尺度;插座與接頭另建碰撞網格 | 重播同一段開迴路軌跡,模擬與實機的接觸時刻、物件位移一致 |
| 2. 資料 | 在 Isaac Lab 隨機化孔位、摩擦、接頭姿態、光線;線材外觀與背景多樣性再考慮用 GR00T-Dreams(要先收少量自家遙控資料) | 合成資料只留成功軌跡,抽查影片有無穿模 |
| 3. 搬遷 | 照 TDC 的分法:插入軸的方向與順應模式在模擬學,壓力上限與剛度現場設定 | 先以低力上限測 20 次,記錄安全停機原因 |
| 4. 修正 | 用 HIL-SERL 類流程做 1 到數小時實機 RL,人介入卡孔的狀況 | 固定條件下連續 100 次;另外測偏移孔位與人為干擾 |
| 5. 回圈 | 失敗片段在模擬重現,新模型先過模擬篩選再上實機 | 記錄模擬排名與實機排名是否一致 |

### 選型速查

| 你卡在哪裡 | 先看 |
|---|---|
| 模擬畫面不像 | 3DGS 重建(GSWorld、NuRec) |
| 線材、布、包裹形變模擬不出來 | PhysTwin |
| 示範資料不夠 | 物理引擎隨機化,再看 GR00T-Dreams |
| 模擬成功、實機壓壞或卡住 | TDC 的方向與大小拆分;致動器建模 |
| 實機成功率卡在八九成 | HIL-SERL、RL-100 |
| 實機測試太貴、改版不敢上 | 模擬當評測篩選器(World Labs、GR00T 2 做法) |

### 看到機器人成功率時要追問的事

1. 分母多大?10 次、20 次和 250 次的 100% 差很多。
2. 「沒見過」是對誰沒見過?目標機器人,還是整個預訓練資料?
3. 推論硬體和延遲是多少?能放在產線工控機上嗎?
4. 干擾、換線材、換燈光有沒有測?
5. 是作者自報,還是第三方重現?本篇所有數字都屬前者。

## 附錄:查證紀錄

| 主張 | 影片時間 | 一手來源 | 結果 |
|---|---|---|---|
| reality gap:畫面、力、建模時間三個來源 | [0:37](https://www.youtube.com/watch?v=XYnyLkFlX50&t=27s) | GSWorld、TDC 論文引言 | ✅ 概念成立;三分法是影片的整理 |
| 3DGS 從任何角度看都像照片 | [1:43](https://www.youtube.com/watch?v=XYnyLkFlX50&t=93s) | 3DGS 專案頁 | ⚠️ 論文主張的是高品質新視角合成;拍攝不足的角度沒有保證 |
| GSWorld:模擬訓練直接上實機、收修正資料、模擬重現實機測試 | [1:56](https://www.youtube.com/watch?v=XYnyLkFlX50&t=106s) | arXiv 2510.20813 | ✅ 論文另有虛擬遙控與視覺 RL 兩項應用 |
| PhysTwin 只要幾段手拉捏物體的影片 | [2:18](https://www.youtube.com/watch?v=XYnyLkFlX50&t=128s) | arXiv 2503.17973 | ✅ 條件是三視角 RGB-D |
| NuRec 把相機或光達資料重建為 USD 進 Isaac Sim | [2:52](https://www.youtube.com/watch?v=XYnyLkFlX50&t=162s) | NVIDIA NuRec 頁 | ✅ |
| 拿相機繞一圈就變成模擬場景 | [3:06](https://www.youtube.com/watch?v=XYnyLkFlX50&t=176s) | GSWorld 方法節 | ⚠️ 還需尺度標記、URDF 對齊、碰撞網格與材質 |
| Newton 由三方開發、交 Linux Foundation | [3:28](https://www.youtube.com/watch?v=XYnyLkFlX50&t=198s) | NVIDIA Newton 頁、GitHub | ✅ |
| Isaac Lab 用 GPU 同時跑 PhysX 和 Newton | [3:37](https://www.youtube.com/watch?v=XYnyLkFlX50&t=207s) | Isaac Lab 文件 Backends and Presets | ⚠️ 兩者都支援,但是用 preset 選後端 |
| GR00T N1.5 合成資料 36 小時,人工近三個月 | [4:17](https://www.youtube.com/watch?v=XYnyLkFlX50&t=247s) | NVIDIA 技術部落格(2025-06) | ✅ 自報 |
| GR00T 2:逾 40 萬小時影片;40% / 71% / 95% | [4:39](https://www.youtube.com/watch?v=XYnyLkFlX50&t=269s) | GR00T 2 官方頁 | ✅ 自報;任務在其他資料中出現過 |
| DreamZero:14B、7Hz、泛化 2 倍以上 | [5:01](https://www.youtube.com/watch?v=XYnyLkFlX50&t=291s) | arXiv 2602.15922 | ✅ 指平均任務進度;7Hz 需 2 片 GB200 |
| GR00T 2 雙手自主組 GPU 工作站 | [5:14](https://www.youtube.com/watch?v=XYnyLkFlX50&t=304s) | GR00T 2 官方頁 | ❓ 抓到的頁面文字只列記憶體模組安裝(85%),未核對到該段展示 |
| V-JEPA 2:逾 100 萬小時、少於 62 小時、兩個實驗室 Franka | [5:31](https://www.youtube.com/watch?v=XYnyLkFlX50&t=321s) | arXiv 2506.09985 | ✅ |
| LeWorldModel:約 1500 萬參數、快最多 48 倍 | [5:50](https://www.youtube.com/watch?v=XYnyLkFlX50&t=340s) | arXiv 2603.19312 | ✅ 僅模擬任務 |
| TDC:只用模擬資料、四項實機任務、抗干擾 | [6:59](https://www.youtube.com/watch?v=XYnyLkFlX50&t=409s) | arXiv 2602.14174 | ✅ 「插白板」應為擦白板 |
| ByteDance:電流估力矩、模擬訓練直接上五指手 | [7:28](https://www.youtube.com/watch?v=XYnyLkFlX50&t=438s) | arXiv 2601.02778 | ✅ |
| HIL-SERL:1 到 2.5 小時接近 100%、高一倍、快 1.8 倍 | [8:25](https://www.youtube.com/watch?v=XYnyLkFlX50&t=495s) | arXiv 2410.21845 表 1 | ⚠️ 正時皮帶任務花 6 小時 |
| HIL-SERL 的 USB 任務測 100 次 | [8:45](https://www.youtube.com/watch?v=XYnyLkFlX50&t=515s) | 同上 | ✅ |
| RL-100:壓成一步;8 任務 1000 次全成功;連續 250 次;商場 7 小時 | [9:02](https://www.youtube.com/watch?v=XYnyLkFlX50&t=532s) | arXiv 2510.14830 | ⚠️ 1000 次是多步版與一步版加總 |
| World Labs 2026-07 展示 R2S2R、重現快失敗的行為 | [9:17](https://www.youtube.com/watch?v=XYnyLkFlX50&t=547s) | World Labs 部落格 | ✅ 公司自報 |
| World Labs 2026-11 由 AMD 完成收購 | [9:41](https://www.youtube.com/watch?v=XYnyLkFlX50&t=571s) | AMD 投資人新聞稿(11-16) | ✅ |
| 線纜自主跑一小時、燈光干擾下完成裝箱 | [9:56](https://www.youtube.com/watch?v=XYnyLkFlX50&t=586s) | World Labs 部落格 | ✅ 公司自報 |

開場動畫的「模擬成功 9,991 次」是示意畫面,不是任何論文的數據。

### 字幕還原

| Whisper 寫法 | 正確寫法 |
|---|---|
| 時機 | 實機 |
| 虫建、伸出 | 重建、生出 |
| Fist Twin、Fistwin | PhysTwin |
| Omniverse New Rack、ISAC SIM | Omniverse NuRec、Isaac Sim |
| Physics和Newton | PhysX 和 Newton |
| Group Dreams、Groot | GR00T-Dreams、GR00T |
| VJAPA2、The World Model | V-JEPA 2、LeWorldModel |
| Franca | Franka |
| Hill Surrell、Hills Earl | HIL-SERL |
| 利、出利 | 力、出力 |
| 最后一礼、模拟礼 | 最後一哩、模擬裡 |

## 相關筆記

- [[jepa-lecun-world-models]] — JEPA 與 V-JEPA 的原理
- [[jepa-intact-sadl-solved-claim-verification-why-qq]] — JEPA 世界模型的主張查證
- [[sakana-autosim-programmatic-regression-agent-writes-physics-simulator-why-qq]] — 另一條路:讓 agent 寫出物理模擬器程式
- [[why-reinforcement-learning-is-hard-caleb]] — 強化學習的樣本效率問題,對照實機 RL 的人工介入
- [[sutton-enactive-ai]] — 具身與 VLA 路線的爭論

## 來源

- [Semi AI Radar:機械手臂研發團隊必看:Sim-to-Real 的四棒循環(YouTube)](https://www.youtube.com/watch?v=XYnyLkFlX50)(該片無字幕,逐字稿以 CPU 版 Whisper 轉錄取得,非官方字幕,可能有少量聽寫誤差;投影片與燒錄字幕另以截圖核對)
- [3D Gaussian Splatting 專案頁](https://repo-sam.inria.fr/fungraph/3d-gaussian-splatting/)
- [GSWorld,arXiv 2510.20813](https://arxiv.org/abs/2510.20813)、[程式](https://github.com/3dgsworld/GSWorld)
- [PhysTwin,arXiv 2503.17973](https://arxiv.org/abs/2503.17973)、[程式](https://github.com/Jianghanxiao/PhysTwin)
- [NVIDIA Omniverse NuRec](https://developer.nvidia.com/omniverse/nurec)
- [Newton Physics Engine](https://developer.nvidia.com/newton-physics)、[GitHub](https://github.com/newton-physics/newton)
- [Isaac Lab 文件](https://isaac-sim.github.io/IsaacLab/main/index.html)、[Backends and Presets](https://isaac-sim.github.io/IsaacLab/main/source/concepts/backends_and_presets.html)
- [NVIDIA 技術部落格:GR00T-Dreams](https://developer.nvidia.com/blog/enhance-robot-learning-with-synthetic-trajectory-data-generated-by-world-foundation-models/)
- [NVIDIA GR00T 2](https://research.nvidia.com/labs/gear/gr00t-2/)
- [DreamZero,arXiv 2602.15922](https://arxiv.org/abs/2602.15922)
- [V-JEPA 2,arXiv 2506.09985](https://arxiv.org/abs/2506.09985)、[程式](https://github.com/facebookresearch/vjepa2)
- [LeWorldModel,arXiv 2603.19312](https://arxiv.org/abs/2603.19312)、[程式](https://github.com/lucas-maes/le-wm)
- [TDC,arXiv 2602.14174](https://arxiv.org/abs/2602.14174)
- [Closing the Reality Gap,arXiv 2601.02778](https://arxiv.org/abs/2601.02778)
- [HIL-SERL,arXiv 2410.21845](https://arxiv.org/abs/2410.21845)、[程式](https://github.com/rail-berkeley/hil-serl)
- [RL-100,arXiv 2510.14830](https://arxiv.org/abs/2510.14830)
- [World Labs:Building Worlds That Train Robots](https://worldlabs.ai/blog/real-to-sim-to-real)
- [AMD Completes Acquisition of World Labs](https://ir.amd.com/news-events/press-releases/detail/1306/amd-completes-acquisition-of-world-labs)
