# 一張 RTX 4090 跑 7480 億參數 DeepSeek?其實是「分層存儲」:Axel Labs 單機演示與 DeepSeek-V4.1-Flash 規格核實(Why QQ)

> 影片:[一张 RTX 4090 跑起 7480 亿参数的 DeepSeek,24GB 显存是怎么做到的?](https://youtu.be/nWowfXJ_Djw)|頻道:Why QQ|2026-12-07|6:56(官方 zh-Hans 字幕,帶時間;說明欄附 Axel Labs 原文連結)
>
> ⚠️ 核實:我讀了 **Axel Labs 原始報告(2026-12-03)** 與 **DeepSeek-V4.1-Flash / V4.1-Flash-1017 的 Hugging Face 模型卡與 `config.json`**。**演示是作者自己做的單次錄影,我沒有複現**;與 Axel Labs、DeepSeek 無利益關係,無業配。

## 一句話

> 這不是「24GB 顯存裝下 510GB 權重」,而是**單機 24GB 的 4090 + AMD EPYC 9534 伺服器 CPU + 約 468 GiB 主機記憶體**,由自家推理引擎把顯存、記憶體、頻寬與專家分配一起排程。**真正的新聞是推理系統開始分層**,不是 4090 突破物理極限([1:25 起](https://youtu.be/nWowfXJ_Djw?t=75)–[1:33 起](https://youtu.be/nWowfXJ_Djw?t=83))。

```mermaid
flowchart TD
    M["DeepSeek-V4.1-Flash-1017<br/>官方權重約 510 GB<br/>FP8 加 MXFP4 未再量化"] --> E["Axel Engine 排程"]
    E --> G["4090 顯存 約 22.7 GiB<br/>最需高速存取的計算"]
    E --> R["主機記憶體 約 468 GiB<br/>大量專家權重"]
    E --> C["EPYC 9534 CPU<br/>就地計算與搬運"]
    G --> O["輸出 token<br/>解碼約 79 tok/s 於長 SVG 任務"]
    R --> O
    C --> O
```

## 0. 核實總表

| 影片說法 | 判定 | 依據 |
|---|---|---|
| 2026-12-03 官方報告:單機、一張活躍 4090、一顆伺服器 CPU、近 470G 主機記憶體 | ✅ | Axel Labs 原文:single active 24 GB RTX 4090、**AMD EPYC 9534 一顆插槽**、引擎常駐 **468.1 GiB**;機內另有三張 4090 閒置(各 1 MiB、0% 使用率) |
| 模型為 DeepSeek V4.1 Flash,官方權重約 510G、原始精度未再量化 | ✅ | 原文:official release 510.3 GB、FP8 + MXFP4、無再量化;使用的是 `DeepSeek-V4.1-Flash-1017`,52 個檔案 SHA-256 全部通過 |
| 約 92 秒生成 6,800 多個 token、首字約 4.5 秒、解碼約每秒 79 個、端到端約 75 個 | ✅ | 原文:6,862 tokens、91.61 s、TTFT 4.50 s、**78.76** tok/s(解碼)、**74.91** tok/s(含首字) |
| 同機 18 個較短提問,平均每秒只有四十多個 | ✅ | 原文:18 個短散文與程式請求、各限 256 token,**42.81 tok/s**(聚合) |
| 活躍的 4090 顯存約 22.7 對 24 | ✅ | 原文:22.7 / 24.0 GiB |
| 4090 負責「最要緊的計算」,大量權重放主機記憶體 | ✅(⚠️ 引擎細節未公開) | 原文「most of the weights had to live in system RAM」;**Axel Engine 的排程方法原文沒有展開** |
| 另有 499、755 兩組更大的數字「不在核驗口徑內」 | ❓ 未能核實 | 原文我讀到前半部,沒對到這兩個數字,可能在儀表板畫面或後半部 |
| 模型 5,520 億參數 MoE、先編碼再解碼、輸入激活約 80 億、輸出激活約 160 億 | ✅(措辭 ⚠️) | 模型卡:**552B backbone**、Causal Encoder-Decoder(40 層 = 20 層編碼 + 20 層解碼)、Activated Params **8B / 16B** |
| 另有約 1,960 億「條件記憶」,合計約 7,480 億 | ✅ | 模型卡:Engram conditional memory **196B** 參數;552 + 196 = 748 |
| 權重檔加總約 7,630 億 | ✅ | Hugging Face 資料:safetensors 參數合計 763,205,315,794 |
| 「2026 年 9 月 10 日官方發布」 | ❓ 未能核實 | 我沒對到 V4.1-Flash 的發布日;**V4.1-Flash-1017 的 Hub 建立日是 2026-10-17**(是 V4.1-Flash 的小更新) |
| 「相對上一代高速顯存需求降到四分之一、固態硬碟需求降到八分之一」 | ❓ 未能核實 | 模型卡寫的是**全域 KV cache 每 token 大小**:相對 V4-Flash **約 4 倍**縮小;**HBM 與 SSD 需求分別降多少我沒對到** |
| 上下文快取比初代縮小 437 倍 | ✅ | 模型卡圖 1(b):相對 DeepSeek-V1 約 **437 倍**縮小(V1 指初代) |
| 推理引擎是自家首次公開演示、非廣泛驗證的開源通用方案 | ✅ | 原文:「first public demo of the Axel Engine」,Axel Labs 隸屬 Mynd,以打造個人可擁有的私有機器為目標 |

## 1. 影片補強的三個重點([1:49 起](https://youtu.be/nWowfXJ_Djw?t=99))

1. **混合專家的比喻**([2:32 起](https://youtu.be/nWowfXJ_Djw?t=142)–[2:56 起](https://youtu.be/nWowfXJ_Djw?t=166)):每個 token 只叫幾個「部門」,系統不必把全部參數塞進顯卡,把急用的留顯存、不急的放更便宜更慢的記憶體。與本庫 [[moe-mixture-of-experts-from-ffn]] 的規格讀法一致。
2. **KV cache 變小是部署門檻下降的另一半**([2:58 起](https://youtu.be/nWowfXJ_Djw?t=168)–[3:23 起](https://youtu.be/nWowfXJ_Djw?t=193)):不只模型更聰明,而是**上下文快取小了**,長上下文與 agent 任務更容易部署。
3. **主機記憶體重新站到台前**([3:25 起](https://youtu.be/nWowfXJ_Djw?t=195)–[3:44 起](https://youtu.be/nWowfXJ_Djw?t=214)):選機器要同時看顯卡、CPU、記憶體頻寬。

## 2. 原文裡影片沒提的冷水

- **長上下文代價很高**:Axel Labs 同一台機器做了第二個測試,餵 **127,993 token** 的合成日誌、要求取三個值,**開思考時首字等了 196.90 秒**,整個請求 199.95 秒;答案三個值全對。短輸出的 79 tok/s 不等於長輸入的體驗。
- **硬體不是桌機**:EPYC 9534 伺服器 CPU 加 468 GiB 記憶體。影片也說「如果理解成人人一張 4090 就能輕鬆跑,那就過頭了」([3:56 起](https://youtu.be/nWowfXJ_Djw?t=226)–[4:11 起](https://youtu.be/nWowfXJ_Djw?t=241))。
- **任務是單次、思考關閉**:原文是 one chat request、thinking off;題目是畫一隻背著 RTX 4090 騎腳踏車的動畫 SVG。
- **所有數字是自測**:原文附證明包(提示詞、SVG、receipt.json、SHA256),可以自己對帳,但**不是第三方測試**。

## 3. 與本庫其他單機跑大 MoE 的做法對照

| 做法 | 硬體 | 速度 | 說明 |
|---|---|---|---|
| Axel Engine(本篇) | 4090 24GB + EPYC 9534 + 468 GiB 記憶體 | 解碼約 79(長 SVG)/ 約 43(短題) tok/s | **原精度**,未再量化 |
| Strata(見 [[issue-136]]) | 12GB 顯卡 + 46 至 64 GB 記憶體 | 約 4–11 tok/s | **2 bpw 量化**,放不進記憶體的部分讀 SSD |

兩者不能直接比:精度、硬體、任務都不同。共同點是**分層放權重**。

## 4. 我的判斷

| 觀點 | 說明 |
|---|---|
| 標題的實質是「分層」 | 影片的結論站得住:顯卡、CPU、記憶體頻寬、專家排程一起算 |
| 數字要看口徑 | 748B 與 763B 的差別是統計範圍(骨幹、條件記憶、其他模組),不是誰說謊 |
| 短題 43 與長 SVG 79 的差異需要原因 | 原文沒解釋,我不猜;**選型時用自己的任務重測** |
| 「私有化門檻被重寫」目前只是想像 | 需要一台伺服器等級機器;能不能便宜、能不能穩,還要更多獨立測試 |

## 應用案例

### 案例 1|評估「本地跑大模型」宣稱
- 先問:是不是 MoE?權重放哪裡(顯存、記憶體、SSD)?是否量化?測的是長輸出還是短問答?首字延遲多少?少一個答案就不要採信。

### 案例 2|替企業規劃私有部署
- 資料不出域時,可以比較「GPU 叢集」與「高配單機加好的推理引擎」。後者的風險是**運維複雜、依賴引擎品質**(影片也列為缺點,[5:33 起](https://youtu.be/nWowfXJ_Djw?t=323)–[5:41 起](https://youtu.be/nWowfXJ_Djw?t=331))。

### 案例 3|自己驗算記憶體需求
- 權重檔約 510 GB、引擎常駐約 468 GiB(約 502 GB)、顯存約 22.7 GiB;三者差距代表有部分在 SSD 或別處,**拿自己的機器先量常駐記憶體,再決定要不要買**。

### 案例 4|看懂 KV cache 為什麼重要
- 長對話與 agent 任務的記憶體壓力多來自 KV cache;模型卡說 V4.1-Flash 的全域 KV cache 相對 V4-Flash 縮小約 4 倍,等於同樣記憶體可以撐更長的上下文。

## 相關筆記

- [[deepseek-v4-engineering]]:DeepSeek V4 的工程與基礎設施取捨
- [[moe-mixture-of-experts-from-ffn]]:MoE 的基本結構與規格讀法
- [[issue-136]]:Strata,12GB 顯卡跑 DeepSeek V4.1 Flash 的另一條路
- [[llmfit-local-model-hardware-fit]]:下載前先算你的機器跑不跑得動
- [[open-model-attention-evolution-2026-swa-linear-sparse-compressed-gdymind]]:壓縮與稀疏注意力如何縮小 KV cache
- [[deepseek-v4-1-flash-1214-parallel-tool-calls-benchmarks-third-party-why-qq]] — 同模型家族的後續 1214 小版本


## 來源

- 影片:[https://youtu.be/nWowfXJ_Djw](https://youtu.be/nWowfXJ_Djw)(Why QQ,2026-12-07,官方 zh-Hans 字幕;說明欄附 Axel Labs 原文)
- [Axel Labs:Unmodified 748B DeepSeek-V4.1-Flash on one RTX 4090(2026-12-03)](https://axel-labs.com/research/deepseek-v4-1-flash-on-one-rtx-4090)(讀約前 6,000 字元:硬體、數字、128K 測試)
- [deepseek-ai/DeepSeek-V4.1-Flash-1017(Hugging Face)](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)、[deepseek-ai/DeepSeek-V4.1-Flash](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)(讀 README 與 `config.json`;MIT 授權)
