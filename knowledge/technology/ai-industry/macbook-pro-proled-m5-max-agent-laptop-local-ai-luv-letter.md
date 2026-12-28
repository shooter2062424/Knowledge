# 觸摸屏不是重點:M5 Max 新款 MacBook Pro 是「最適合 Agent 的筆電」嗎?(Luv Letter 評測 × Apple 官方規格核實)

> 影片:[触摸屏不是重点?现在才是 M5 Max MBP 的完全体!](https://youtu.be/95m4T_oe42o)|頻道:Luv Letter|2026-12-06|32:38(章節:機身與散熱、OLED 與觸控、CPU、GPU 與本地 AI、AI 創作流程、剪輯與編碼、圖形、本地影片生成、供電、揚聲器、選購)
>
> ⚠️ 逐字稿來源:該片 YouTube 字幕下載遇 429,**改以 Whisper(`large-v3-turbo`)轉錄,非官方字幕**,術語聽寫誤差多(見文末「字幕還原」)。時間點全部取自帶時間逐字稿。
> ⚠️ 核實範圍:我讀了 **Apple 2026-10-28 新聞稿**與 **Apple 規格頁**。影片裡的跑分、功耗、編碼、供電等多數是**作者自己的實測與判斷,我沒有複現**。影片說明欄**未見業配聲明**;作者自述與 LG 無利害關係。

## 一句話

> 作者的結論:這代 MacBook Pro 的價值不在觸控,而在 **更輕、散熱更好的機身 + OLED 螢幕 + M5/M6 的 GPU 神經加速(NAX)**,加上 Agent 與本地模型軟體生態成熟,**16 吋 M5 Max 128GB 是最適合跑 Agent 與本地模型的筆電**;但他自己的選購建議反而是 **14 吋 M5 Pro**(「最值得選擇」),16 吋 Max 只適合買了大額 Agent 方案或長期在外工作的人。

## 重點整理

- Apple 2026-10-28 新聞稿確認(官方說法):tandem OLED、觸控感測器直接建在面板內、HDR 與 SDR 峰值亮度最高 2000 nits、支援 Adobe RGB,Dynamic Island 登上 Mac;六揚聲器、低音「50 percent deeper bass」,電池最高 24 小時。
- 重量:14 吋 3 磅、比前代輕半磅(約 1.36 公斤);16 吋 4 磅、比前代輕 0.7 磅(約 320 克)。Apple 只寫磅;影片說 16 吋輕約 200 克與官方不符(逐字稿該句模糊,影片說法未證實)。
- 美國售價:14 吋 M5 Pro 2,899 美元、16 吋 M5 Pro 3,399、14 吋 M5 Max 4,499、16 吋 M5 Max 4,799(影片未提)。
- Apple 規格頁與新聞稿的舊款數字互相矛盾(例如重量 3.5 磅、1600 nits),買前以 Apple 官網當前規格為準;規格頁有 14 吋 M6,新聞稿沒提 M6。
- 影片的「14 吋 Max 標配 140W 充電器」與「標配 2TB 起步」與美版資料不符(規格頁 14 吋 M5 Max 為 96W、新聞稿沒寫起步容量),可能指中國大陸版本(未證實)。
- CPU 多核約 +12.5%、Xcode +20%、BF16 矩陣 4–5 倍、編碼與功耗等是作者自己的實測,本篇未複現(未證實)。
- 作者的結論:這代的價值在更輕、散熱更好、OLED 與 GPU 神經加速(NAX),不在觸控;「16 吋 M5 Max 128GB 最適合 Agent」是主觀判斷,全片沒有與其他筆電同任務對比。
- 他自己最推薦的是 14 吋 M5 Pro;16 吋 Max 適合買了大額 Agent 方案或長期在外工作的人。選購原則是用途先於規格。
- 逐字稿為 Whisper 轉錄且我未看畫面,術語還原全為推定。

```mermaid
flowchart TD
    A["要不要買新款 MacBook Pro"] --> B{"主要用途"}
    B -->|"出門攜帶 加一般開發"| C["14 吋 M5 Pro<br/>作者最推薦"]
    B -->|"本地大模型 或影片生成"| D{"記憶體需求"}
    D -->|"需要 128GB"| E["16 吋 M5 Max 128GB<br/>作者:適合 Agent 重度用戶"]
    D -->|"小於 64GB"| F["Mac Studio 或 14 吋 Pro<br/>散熱與價格更划算"]
    B -->|"主要為了觸控"| G["不建議<br/>作者:觸控不是核心理由"]
```

## 1. 影片重點

### 1.1 機身、散熱、重量
- 作者先下結論:這是「如今最適合 Agent 的筆電」([0:27](https://youtu.be/95m4T_oe42o?t=17) 提到 Agent 的衝擊,[1:27](https://youtu.be/95m4T_oe42o?t=77) 下結論)。
- 沒有背光層使屏幕變薄,14 吋減到 1.4 公斤([2:36](https://youtu.be/95m4T_oe42o?t=146));16 吋減重([2:51](https://youtu.be/95m4T_oe42o?t=161))。
- 進風口更圓潤、風道改進,同功率噪音更低、峰值釋放更高([3:32](https://youtu.be/95m4T_oe42o?t=202));去掉屏幕側兩個出風口,避免熱風加速 OLED 老化([3:43](https://youtu.be/95m4T_oe42o?t=213))。
- 價格取捨:Mac Studio 比同級 MacBook Pro 便宜,多出的兩千多美元可買外接 SSD、顯示器、監聽音箱與鍵盤([4:09](https://youtu.be/95m4T_oe42o?t=239))。
- 跑本地 Qwen3.8 27B 時,標準性能檔仍有可感噪音,但能靜音撐一兩分鐘才升速([4:45](https://youtu.be/95m4T_oe42o?t=275))。

### 1.2 OLED 與觸控
- 觸控是 tandem OLED 與 In-cell 觸控一併帶來的結果,可能採 TDDI(顯示驅動與觸控 IC 合一),不是蘋果特別想做([5:22](https://youtu.be/95m4T_oe42o?t=312))。作者說「根本原因」是推測,**Apple 稿沒有說明**。
- 觸控的實際用處:測試 App 手勢、macOS 27 的 iPhone 鏡像、地圖與外賣([6:11](https://youtu.be/95m4T_oe42o?t=361));但作者更常用 **iPad Pro 當副屏(Sidecar)+ Pencil** 在剪輯軟體精確選取([6:57](https://youtu.be/95m4T_oe42o?t=407))。
- 限制:非原生跨平台 App(例如 ComfyUI Desktop)觸控完全壞([7:53](https://youtu.be/95m4T_oe42o?t=463));觸控時螢幕會晃,雙面夾式 iPad Pro 也會晃([8:00](https://youtu.be/95m4T_oe42o?t=470))。
- 螢幕素質:240Hz PWM 閃爍的說法被作者反駁,認為多數室內亮度仍是 DC 調光,亮度高時才降低占空比([8:50](https://youtu.be/95m4T_oe42o?t=520));消滅光暈、Adobe RGB([9:36](https://youtu.be/95m4T_oe42o?t=566))。**這是作者技術解讀,我沒有量測,Apple 稿沒寫調光方式**。
- 辦公仍推 Studio Display([9:53](https://youtu.be/95m4T_oe42o?t=583));LG OLED 電視適合做 HDR 參考,但他自己的電視有「氧化」問題([10:15](https://youtu.be/95m4T_oe42o?t=605))。

### 1.3 CPU 與 GPU
- CPU:網頁與 Web 打包 App 的提升約 12.5%;Xcode 基準提升 20%,但作者指出該測試以 Objective-C 為主、多檔反覆處理標頭檔,偏向「多核複本」型測試([11:26](https://youtu.be/95m4T_oe42o?t=676))。
- M5 Pro 取得與 Max 相同的滿血 6 大核簇(作者用語),滿血版提升約 34%([13:00](https://youtu.be/95m4T_oe42o?t=770))。
- GPU:BF16 矩陣約 4–5 倍,原生 Int8 再近倍增([13:41](https://youtu.be/95m4T_oe42o?t=811));M6 原生支援 E4M3 FP8 加速([13:51](https://youtu.be/95m4T_oe42o?t=821));但 M6 的單精度與半精度矩陣性能**倒退**([14:06](https://youtu.be/95m4T_oe42o?t=836))。作者解釋是 Apple 在 Pro/Max 與桌面、手機的 GPU 設計開始分化([15:52](https://youtu.be/95m4T_oe42o?t=942))——**這是作者的推論**。

### 1.4 本地 AI
- 作者的語音轉字幕與腳本對齊任務:Qwen3.8 的 UD 量化,預填(Preview)速度只快約 2 倍,與網上 llama.cpp 對比 MLX 的差距相近([16:26](https://youtu.be/95m4T_oe42o?t=976))。
- 結論:目前最佳選擇是 LM Studio 的 **oMLX 後端**,預填效率與原版相近、比 llama.cpp 快約四成、支援 MTP 加速解碼([17:58](https://youtu.be/95m4T_oe42o?t=1068))。作者提醒量化「Q4」不是做 Int4 計算,權重仍會在計算前還原([16:57](https://youtu.be/95m4T_oe42o?t=1007))。
- 模型選擇:Qwen3.8 27B Dense、Flash Next 等;Flash Next 在 Q3、Q4 下光權重就 80–100GB,對 128GB 的 M5 Max 壓力大([18:56](https://youtu.be/95m4T_oe42o?t=1126))。
- 安全提醒:所謂「破甲」(去審查)模型可能輸出惡意腳本地址([18:48](https://youtu.be/95m4T_oe42o?t=1118))——**作者敘述,沒有提供案例**。
- 有趣現象:128GB Mac 一度成為 CTF 比賽的核心裝備,主辦方開始禁用 Mac、要求選手安裝監控軟體、禁止跑本地模型([19:33](https://youtu.be/95m4T_oe42o?t=1163))。**作者陳述,我沒有查到比賽公告**。

### 1.5 AI 創作工作流
- 作者自製 App:Qwen3 ASR 生字幕,本地模型比對腳本、判斷哪些是讀錯的口誤,同時修正字幕術語;20 分鐘素材在 M4 Max 約 15 分鐘完成,約替代一小時人工(自述 ADHD 使重複粗剪特別耗神)([20:34](https://youtu.be/95m4T_oe42o?t=1224))。
- 兩台 Mac 可流水線:一台 ASR,一台跑本地模型對齊([21:08](https://youtu.be/95m4T_oe42o?t=1258))。
- 第二模組:輸入圖文稿,自動產生剪輯工程檔並引用素材;用 B 站 IndexTTS 做旁白,**作者自評效果還不夠好,未正式用於內容**([21:19](https://youtu.be/95m4T_oe42o?t=1269))。

### 1.6 剪輯與編碼
- 硬體編碼:M1–M3 單編碼器原地踏步,M4–M6 每代有提升([22:24](https://youtu.be/95m4T_oe42o?t=1334))。
- macOS 26/27 新增三種預設與新的固定品質(CQ)選項,**High Speed 檔比單遍快 70%、品質甚至超越傳統雙遍**([23:05](https://youtu.be/95m4T_oe42o?t=1375))。作者推測原因是 B 幀碼率被壓制,I/P 幀得到更多碼率——**他自己的控制變量推論,未獨立驗證**。
- Final Cut 與 DaVinci Fusion 渲染 M5 Max 約快三成,M6 相比 M5 再快二至三成([23:37](https://youtu.be/95m4T_oe42o?t=1407))。
- 實務觀點:編碼時間已普遍低於影片長度,省下的時間「多掰個橘子」,真正的省時來自 Agent 自動化剪輯([23:48](https://youtu.be/95m4T_oe42o?t=1418))。
- 中文用戶依賴字幕,YouTube 自動配音分發會不適合內嵌字幕,所以要兩邊導出([24:13](https://youtu.be/95m4T_oe42o?t=1443))。

### 1.7 圖形與影片生成
- 光柵提升二成多、光追近三成;GTA6 在 Mac 上的適配「如火如荼」,但著色器與記憶體錯誤仍有閃退([25:20](https://youtu.be/95m4T_oe42o?t=1510))。**GTA6 在 Mac 的狀況是作者自述,我沒有查證適配方案是什麼**。
- MiniMax H3 影片生成:480P 五秒片段,極客灣測試 2200 秒是因 ComfyUI 4 代的 PyTorch 不支援 MPS;更新版 PyTorch 後作者測得 **960 秒**;再配合 NAX 優化工作流與 Metal 重寫後端更快([26:11](https://youtu.be/95m4T_oe42o?t=1561))。同時跑多個模型記憶體必超 64GB,128GB Mac 或 Spark 才能做分鐘級影片自舉([26:32](https://youtu.be/95m4T_oe42o?t=1582))。可對照本庫 [[minimax-h3-local-video-mac-mini-vpipe-ai-strategy-room]]。

### 1.8 供電
- 大模型預填時封包峰值約 **200W**,解碼持續約 **140W**([26:44](https://youtu.be/95m4T_oe42o?t=1594));作者的 Lenovo 150W 充電器在負載結束後會「重新握手」使亮度下降,換回原廠適配器改善([27:02](https://youtu.be/95m4T_oe42o?t=1612))。**單一用戶單台機的現象**。
- 14 吋 Max 標配 140W(與美版規格頁 96W 不符,未證實)但不支援 EPR 檔位,承擔重量與換接口不便([28:10](https://youtu.be/95m4T_oe42o?t=1680));建議用 oMLX 的 GPU 功率限制讓風扇安靜些([28:23](https://youtu.be/95m4T_oe42o?t=1693))。
- 作者詳述 Apple 的 PMIC 與近核心降壓設計,對比 PC 筆電「20 伏直接降到核心」與近年 GPU 供電燒毀事件([29:00](https://youtu.be/95m4T_oe42o?t=1730)–[31:13](https://youtu.be/95m4T_oe42o?t=1863))。**屬於拆解與電源工程的專業判斷,我沒有複核**。

### 1.9 音質與選購
- 揚聲器低頻改善,但作者認為論娛樂性,**HomePod mini 2 代**(支援 M3 後 Mac 的低延遲連線)低頻更好([31:25](https://youtu.be/95m4T_oe42o?t=1875))。
- 選購:**最值得買的是 14 吋 M5 Pro**(便攜、散熱與性能平衡、動態島解決頂部空間);16 吋 M5 Max 適合買了大 Agent 方案的人與數字游民([31:48](https://youtu.be/95m4T_oe42o?t=1898))。是否升級取決於現有電腦、預算與新需求([32:20](https://youtu.be/95m4T_oe42o?t=1930))。

## 2. 我的判斷

| 觀點 | 說明 |
|---|---|
| 標題的重點站得住 | Apple 稿也把重點放在輕薄、OLED 與 Touch;「觸控不是核心理由」的立場與作者論證一致 |
| 「最適合 Agent」是作者主觀 | 全片沒有與其他筆電(如搭載 NVIDIA 晶片的機型)做同任務對比;本庫 [[rtx-spark-gb10-soc]] 把 GB10 與 M5 Max 並列為同級本地推理平台,可互相參照 |
| 數字要分「官方」「實測」「推論」 | 官方只有顯示、重量、聲音、續航、價格;跑分、功耗、編碼品質是作者實測 |
| 版本與地區要看清楚 | 影片的充電器與起步容量說法與美版資料不一致;若要買,**先查你所在地區的規格** |
| 兩份 Apple 資料互相矛盾 | 規格頁看似舊款數字;不能只憑一份就斷言 |

## 應用案例

### 案例 1|把「本地模型」選型寫成清單
- 先決定模型大小(27B Dense 或 80–100GB 的 MoE),再選記憶體(128GB)與後端(oMLX)。**用自己的任務重測預填與解碼速度**,別只看跑分,本庫 [[llmfit-local-model-hardware-fit]] 可先算機器跑不跑得動。

### 案例 2|內容創作者的字幕與剪輯流水線
- 把口播素材交給 ASR 生字幕、再請本地模型對腳本判斷口誤與修正術語;兩台 Mac 分工可縮短時間。作者自述一小時工作量縮到約 15 分鐘加收尾,**屬個人流程,先用一支短片測試**。

### 案例 3|買機器前先決定「為了什麼」
- 只為觸控 → 不必買;要便攜 → 14 吋 Pro;要 128GB 跑大模型或影片生成 → 16 吋 Max;預算受限 → 考慮 Mac Studio。重點是 **用途先於規格**。

### 案例 4|遇到充電掉亮度或重新握手
- 作者的現象:高負載結束後降壓,若立刻回到高負載,第三方充電器無法承受瞬間負載。處理方式:換原廠適配器,或用 oMLX 的功率限制;**這是單一案例,不是官方已知問題**。

## 附錄:查證紀錄

### A. 核實總表(原 §0)

| 影片說法 | 判定 | 依據 |
|---|---|---|
| 新機採**無背光層的 OLED(tandem OLED)**,觸控整合進面板 | ✅ | Apple 新聞稿(2026-10-28):tandem OLED、觸控感測器「built directly into the display panel」 |
| 屏幕亮度提升一大檔、色域升級到 Adobe RGB | ✅ | 新聞稿:最高 **2000 nits** 的 HDR 與 SDR 峰值、P3 與 **Adobe RGB**;對照舊款規格頁 1600 nits 峰值 |
| 14 吋「1.5–1.62 公斤減到 1.4 公斤」 | ⚠️ 大致相符 | Apple 只給磅:14 吋「**3 磅**」、比之前輕半磅(約 1.36 公斤);**公斤數 Apple 沒寫** |
| 16 吋比舊款輕約 200 克 | ❌ 需修正(逐字稿該句模糊) | Apple:16 吋 **4 磅、比之前輕 0.7 磅(約 320 克)**;逐字稿「200」處疑為聽寫或作者口誤,**我不確定,時間點見下方 [2:51](https://youtu.be/95m4T_oe42o?t=161)** |
| 16 吋重量回到 2016 年 15 吋 Touch Bar 機種水平 | ❓ 未能核實 | 我沒對該舊機重量 |
| 動態島(Dynamic Island)取代瀏海 | ✅ | 新聞稿:「The Dynamic Island now comes to Mac」 |
| 揚聲器低頻再上一檔 | ✅(方向) | 新聞稿:六揚聲器、全新低音單元、「50 percent deeper bass」 |
| 標配直接 **2TB 起步** | ❓ 未能核實 | 新聞稿只寫「最高 16TB」,**沒寫起步容量**;規格頁(舊款)M5 Pro 14 吋最低 1TB |
| 近期推出了 M6(14 吋有 M6) | ✅(部分) | 規格頁列有 **14 吋 M6**;新聞稿只列 M5 Pro 與 M5 Max,**沒提 M6** |
| 「14 吋 Max 機型標配 140W 充電器」 | ❓ 與美版資料不符 | 規格頁盒內:14 吋 M5 Max 為 **96W**、16 吋為 140W;**影片可能指中國大陸版本(國行)**,我沒有查國行資料 |
| 電池續航 | 補充 | 新聞稿「最高 24 小時」;規格頁分機型,14 吋 M5 Max 影片串流 20 小時 |
| 美國售價(影片未提) | 補充 | 14 吋 M5 Pro 2,899 美元;16 吋 M5 Pro 3,399;14 吋 M5 Max 4,499;16 吋 M5 Max 4,799 |
| 兩份 Apple 資料彼此衝突 | ⚠️ | 規格頁的 M5 Pro 重量、亮度、對比度仍是舊款數字(例:3.5 磅、1600 nits);**買前以 Apple 官網當前規格為準** |
| CPU 多核約 +12.5%、Xcode 跑分 +20%、M5 Pro 滿血版 +34%、BF16 矩陣 4–5 倍、M6 單精度矩陣倒退 | 作者實測,未複現 | 無一手來源可對 |

### B. 字幕還原(推定,未能逐一確認)

| Whisper 寫法 | 推定 |
|---|---|
| 千万3.8、R7B Dance、Flash Next | **Qwen3.8**、27B Dense、Flash Next |
| Anchant、Enchant(多處) | **Agentic** |
| 養瞎 | 疑為「養蝦」(跟風玩 Agent 的說法),**不確定** |
| Mini Max、Mable Pro、Max Studio | **MiniMax**、MacBook Pro、Mac Studio |
| 道克兰图标、灵动导 | Dock 圖示、**動態島(Dynamic Island)** |
| 卡片、卡盘 | 疑為 Apple 官方用詞,此處不影響結論 |
| OLED 的 Pro-Eye / Pro OLED / PROLED | **PROLED**(Apple 稿:PROLED XDR) |

## 相關筆記

- [[local-ai-every-hardware-size]]:每種硬體尺寸能跑什麼本地 AI
- [[rtx-spark-gb10-soc]]:NVIDIA RTX Spark(GB10)與 M5 Max 並列的本地推理平台
- [[architect-replaced-opus-5-6-japan-word-ai-mia-20261227]]:Epoch 的「前沿落後」指標:筆電能跑的開源模型落後前沿幾個月(2026-12-27 Mia 影片)
- [[minimax-h3-local-video-mac-mini-vpipe-ai-strategy-room]]:Mac 上跑 MiniMax H3 影片生成
- [[llmfit-local-model-hardware-fit]]:下載前先算機器跑不跑得動
- [[issue-128]]:oMLX(為 Mac 優化的 LLM 推理伺服器)
- [[oled-manufacturing-fmm-vip-photolithography-tandem]]:OLED 與 Tandem 雙層結構的製造原理

## 來源

- 影片:[https://youtu.be/95m4T_oe42o](https://youtu.be/95m4T_oe42o)(Luv Letter,2026-12-06;該片字幕無法下載,逐字稿以 CPU 版 Whisper `large-v3-turbo` 轉錄取得,非官方字幕,可能有少量聽寫誤差;說明欄附章節)
- [Apple Newsroom:Apple unveils groundbreaking MacBook Pro with PROLED XDR display(2026-10-28)](https://apple.com/newsroom/2026/10/apple-unveils-groundbreaking-macbook-pro-with-proled-xdr-display)
- [Apple:MacBook Pro 規格頁](https://www.apple.com/macbook-pro/specs/)(內容與新聞稿多處不一致,見核實總表)
- [Macworld:touchscreen MacBook Pro guide](https://www.macworld.com/article/2931833/touchscreen-macbook-pro-guide-design-processor-specs-release.html)(搜尋結果摘要:14.2 吋與 16.3 吋、M6 無觸控,未讀全文)
