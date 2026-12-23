# 國產算力瓶頸與 2026 年末六大開源旗艦的架構變局:省顯存、查表記憶、循環 Transformer

> 整理自 YouTube 頻道 **白白说大模型**〈[2026国产算力瓶颈与大模型架构变局：从华为昇腾到六大国模的突围路线](https://www.youtube.com/watch?v=I9h42ul4dTI)〉(2026-12-18,約 31 分鐘,中文)。影片無字幕,逐字稿以 CPU 版 Whisper 轉錄(非官方字幕,術語已依一手來源校正)。
>
> ⚠️ 說明欄以微信公眾號「回覆關鍵詞領教程」引流;片中未見產品業配。
> ⚠️ 版本與分數多為 2026 年下半年發布,排行榜分數會隨版本改版,查證狀態見附錄。

---

## 重點整理

- **差距有四層**:先進製程/封裝與產能、單卡算力與顯存頻寬、卡間互聯、軟體生態(CUDA)。
- **現況是「推理先上、訓練攻堅」**:推理國產卡已大量商用,超大模型預訓練仍是最難的一段。
- 架構改動圍繞三個痛點:**百萬字上下文省顯存**、**靜態記憶與動態推理分離**、**不加參數也能加深推理**。
- 影片最值得改口的兩處:循環 Transformer 的提升數字來自 **30B 對照模型**,不是 750B 旗艦;「950DT 最多 60 tok/s」是忽略了模型分散多卡與批次的簡化算法。

```mermaid
flowchart TD
    C["算力受限:顯存貴、頻寬窄"] --> P1["痛點一:長上下文快取"]
    C --> P2["痛點二:記憶與推理混在一起"]
    C --> P3["痛點三:不能無限加參數"]
    P1 --> A["線性/稀疏混合注意力<br/>KV 落盤到 SSD<br/>編碼器與解碼器分離<br/>滑動窗口加全域層"]
    P2 --> B["Ngram 條件記憶(查表)<br/>壓低 MoE 專家激活比"]
    P3 --> D["循環 Transformer<br/>共享權重跑兩遍"]
```

---

## 一、算力背景([1:26 起](https://www.youtube.com/watch?v=I9h42ul4dTI&t=76s))

| 項目 | 影片說法 | 狀態 |
|---|---|---|
| 中國智能算力 2026 年規模 | 2576.5 EFLOPS,年增 87.9%,2030 年逾 10,500 EFLOPS(IDC 與浪潮信息報告) | ✅ 媒體轉述一致(2030 為 10,524.3);未讀報告原文 |
| 供需滿足率 2027 年 71% 谷底 | 同上 | ✅ 媒體轉述一致 |
| 智能體滲透率 81%、Token 年複合增速 4800% 以上 | 同上 | **未能核實**(媒體轉述的中國口徑 Token 複合增速為 3499.3%,與影片的全球口徑不同) |
| 2022 年以來新增 AI 算力,美國約 70–72%、中國約 10–12%([4:03](https://www.youtube.com/watch?v=I9h42ul4dTI&t=233s)) | 引 Epoch AI | ✅ 大致相符(搜尋結果顯示美國 72%、中國約 10%;部分為二手轉述) |
| 按顆數中國約 18%、折算有效算力約 10% | | **未能核實** |
| 昇騰 910C 良率一度 20–50% | 業界估算 | **未能核實** |

四個差距([6:13](https://www.youtube.com/watch?v=I9h42ul4dTI&t=363s)):①製程與封裝(高階晶片面積大,台積電先進製程與封裝拿不到)②單卡算力與顯存頻寬 ③卡間高速互聯(NVLink 類)④ CUDA 生態,換卡要重寫底層與除錯。

### 昇騰 950DT 對 GB300([7:00](https://www.youtube.com/watch?v=I9h42ul4dTI&t=410s))

| | 昇騰 950DT | GB300 |
|---|---|---|
| 顯存 | 144 GB(自研 HBM) | 288 GB |
| 頻寬 | 4 TB/s | 8 TB/s |
| FP8 / FP4 峰值 | 1 / 2 PFLOPS | 5 / 15 PFLOPS |

✅ 950DT 數字與華為 2025 年 9 月路線圖報導一致;GB300 欄為影片引用,我沒有另查 NVIDIA 規格頁。算術上算力是 1/5 到 1/7.5。

影片用 **MiniMax M4(66B 激活參數)** 估算頻寬:FP8 下約 66 GB,4 TB/s 搬一次約 16.5 ms,因此「單卡輸出不到 60 tok/s」;1.6 TB/s 時約 24 tok/s。
⚠️ **需修正**:除法本身沒錯,但不能當上限。2.74T 模型不可能放在一張卡上,激活權重分散在多卡,頻寬會加總;同一批請求也共享權重讀取,推測解碼一步還可產出多個 token。影片稍後引用的 M4 實測(每使用者 100 tok/s)本身就超過這個「上限」。

### 軟硬協同:DeepSeek 把昇騰工具鏈開源([10:18](https://www.youtube.com/watch?v=I9h42ul4dTI&t=608s))

✅ DeepSeek 開源了昇騰版 TileLang、DeepGEMM-Ascend(與 DeepGEMM API 相容,支援 BF16/FP8/FP4)、DeepEP、FlashMLA 等六個元件。
⚠️ **需修正**:影片說「前幾天」,實際是 **2026-09-30** 發布,比影片早兩個多月。影片字幕的「Tileline、Digem Ascent」即 TileLang 與 DeepGEMM-Ascend。

**推理先上、訓練攻堅**([11:31](https://www.youtube.com/watch?v=I9h42ul4dTI&t=681s)):昇騰分 950PR(偏 prefill)與 950DT(偏解碼與訓練);海光、寒武紀、摩爾線程、沐曦、崑崙芯、壁仞、平頭哥等承接推理。影片說位元組 Seed、DeepSeek 今年下半年才驗證國產卡能跑通大規模預訓練(⚠️ 未能核實;DeepSeek 9 月公告並未宣稱 V4 完整預訓練在昇騰上完成)。

---

## 二、痛點一:百萬上下文省顯存的四條路([14:57 起](https://www.youtube.com/watch?v=I9h42ul4dTI&t=887s))

| 路線 | 代表 | 做法 | 查證重點 |
|---|---|---|---|
| 3:1 混合線性注意力 | Kimi K3、Qwen4 | 3 層線性(固定大小狀態)配 1 層全域稀疏 | ✅ K3:69 層 KDA + 24 層 Gated MLA;Qwen4-35B-A3B:30 層 Gated DeltaNet + 10 層稀疏(3:1) |
| 全層稀疏加 KV 落盤 | MiniMax M4 | 68 層稀疏注意力,冷的 KV 放 SSD,提前兩層預取 | ✅ 總參數 2.74T、激活 66B、950DT 上每晶片 1,589 tok/s(每使用者 100 tok/s),皆為**廠商自報、未獨立複現** |
| 讀寫分離 | DeepSeek V4.1 Flash | 40 層拆成 20 層因果編碼器加 20 層解碼器,跨層共享全域 KV | ✅ 見下 |
| 滑動窗口加全域層 | StepFun Step 5 | 不用線性注意力 | ✅ Preview 為 600B/27B、69 層滑窗加 23 層稀疏,合計 92 層 |

補充與修正:

- **Kimi**:HF 模型卡寫約 2.8T 總參數、104B 激活、93 層;896 個專家每 token 用 16 個(另有 2 個共享)。卡上的「約 2.5 倍規模效率」是歸給 Stable LatentMoE,**不是 3:1 注意力本身**。K3.1 Pro 的 Artificial Analysis 44 升 55 是 **發布時的 v4 指數**;該指數 10 月 27 日改版後為 46。影片的終端任務 67% 是 Terminal-Bench 4.0。
- **Qwen4**:35B 版實為 35B 總參數、3B 激活,另有 20B n-gram 嵌入(影片說 205 億)、Apache 2.0、原生 1,048,576 token。影片的消融分數(49.87 / 51.15 / 53.8)、旗艦 2.4T 與成本降 60% 以上**未能核實**;「一張 4090 流暢跑百萬上下文」模型卡沒有寫(BF16 權重 57B 參數,需量化加卸載),未能核實。
- **MiniMax M4**:落盤機制細節見 [[mflashkv-kv-cache-on-ssd-sparse-attention-xuanyuan]]。⚠️ **需修正**:「追平 GB300 上同類模型」——報導指出 MiniMax 拿 M4 對比的是 **GB300 上的另一個模型**,不是同模型換卡。「SSD 比顯存便宜約 99%」未能核實。
- **DeepSeek**:✅ 模型卡:552B 主幹、196B Engram、全域 KV **每 token 890 bytes**(約 V4 Flash 的 1/4),比 V1 少 437 倍;890 × 437 約 38.9 萬 bytes,與影片「V1 近 39 萬 bytes、百萬 token 389 GB、約 5 張 80 GB H100」一致(算術)。離峰 API 價格每百萬輸入 0.15、輸出 0.6 美元(見 [[deepseek-v4-1-flash-1214-parallel-tool-calls-benchmarks-third-party-why-qq]];尖峰加倍)。「三分之一參數超越 1.6T 的 V4 Pro」指主幹 552B,且跑分是廠商口徑。
- **Step 5**([22:23](https://www.youtube.com/watch?v=I9h42ul4dTI&t=1333s)):影片說首席科學家張祥宇解釋「規模大後線性注意力優勢被抹平」,**未能核實**。正式版 AA 分數 29 升 40、Terminal-Bench 4.1 33.8% 升 44.4% 為二手報導轉述廠商數字(29 與 40 是改版後指數;Preview 發布時是 44,兩版不可直接比)。輸出次數減 53%、成本減 36% 未能核實(另一報導的數字是輸出 token 減 63%)。

---

## 三、痛點二:把靜態記憶和動態推理分開([23:42 起](https://www.youtube.com/watch?v=I9h42ul4dTI&t=1412s))

背一個人名、年份、樣板程式,不該每次都啟動整套推理。做法:

- **Engram / Ngram 條件記憶**:固定詞組直接查表。DeepSeek V4.1 Flash 掛 196B,Qwen4-35B 掛 20B。這張表可放主機記憶體;影片引論文說額外速度損失不到 3%(⚠️ 未能核實,我沒讀到報告內文)。記憶表可寫可刪的延伸見 [[qwen4-ngram-table-editable-memory-write-delete-mubit]]。
- **Kimi 走另一條**:896 個路由專家每層只喚醒 16 個(影片說 1.78%,我算 1.79%),並先降維(latent MoE)再分發到多卡,省通訊頻寬。

**例子:** 把這個想成快取設計。客服模型回答「公司統編是什麼」不需要推理,查表即可;回答「這筆退款是否符合政策」才需要跑主幹。架構上的分離和應用層「先查結構化欄位,再問模型」是同一個想法。

---

## 四、痛點三:循環 Transformer 放大能力([26:08 起](https://www.youtube.com/watch?v=I9h42ul4dTI&t=1558s))

GLM-5.4(影片說 11 月 23 日發布):約 750B 總參數、約 40B 激活的 GLM-5 基座,前 26 層、**中間 28 層跑兩遍**、後 24 層;第二遍重用第一遍的稀疏索引快取。代價是首字延遲變長、容易想太多。

- ✅ 多家報導一致:28 層共享跑兩遍。
- ⚠️ **需修正**:AIME25 提升約 11.3 分、GPQA 約 8.7 分,是**另外的 30B 對照模型**上的消融(VentureBeat 明寫),不是 750B 旗艦的成績;該 30B 循環版還多用了約 10% 訓練算力。智譜沒有公布 GLM-5.4 本身的跑分。影片的「相當於兩三兆模型的推理深度」是廠商自己的定位。
- 影片預告的 GLM-5.5(2.5T–3.5T)為期待,**未能核實**。

循環層的原理見 [[looped-transformers-universal-transformer-latent-reasoning-caleb]]。

---

## 五、對照組:Meta Muse Spark Open([27:53](https://www.youtube.com/watch?v=I9h42ul4dTI&t=1663s))

✅ 816B 總參數、42B 激活、百萬上下文,2026-10-15 開放權重(Meta 自訂授權,非標準開源)。影片說 62 層標準 MoE、完整權重 1.65 TB、建議 8 張 B300 或 4 張 Blackwell:**未能核實**;Meta 部落格寫的建議是兩台 M5 Ultra Mac Studio。
影片的詮釋:美國算力充裕,可以走經典寬大路線;中國廠商被迫在架構上找效率。⚠️ 這是觀點,樣本小;美國這邊也有 Inkling 2 Mini 之類的循環架構([[open-model-attention-evolution-2026-swa-linear-sparse-compressed-gdymind]] 有反例)。

影片結語([29:28](https://www.youtube.com/watch?v=I9h42ul4dTI&t=1758s)):國產模型日常使用與寫原型已夠用,科研、密集知識推理、硬體與具身領域仍有明顯差距。

---

## 應用案例

1. **估長上下文顯存(選型)**:要服務 50 個同時在線、各累積 50 萬 token 的 agent 對話。用 890 bytes/token 估,全域 KV 約 50 × 500,000 × 890 = 22 GB;同樣條件若每 token 36 KB(52 層級全域注意力的常見量級),是約 900 GB。先算這個,再決定要買幾張卡、要不要 KV 落盤(估法只含全域 KV,沒含權重與滑窗部分)。
2. **頻寬初估別當上限**:用「激活權重 ÷ 頻寬」只能得到單卡單請求的粗略量級;規劃吞吐要用實測(批次大小、多卡切分、推測解碼都會改變)。
3. **讀架構發布稿的三問**:消融是在哪個規模的模型做的?比較對象是同一模型換硬體,還是不同模型?排行榜分數是哪一版指數?本片三處修正正好各踩一個。

---

## 附錄:查證紀錄

**已核實(讀到的來源)**:DeepSeek-V4.1-Flash、Qwen4-35B-A3B、Kimi-K3 的 HF 模型卡;Meta 開放權重部落格;Step-5-Preview README;VentureBeat 的 GLM-5.4 報導(30B 消融)。IDC 報告、Epoch 占比、950DT 規格、M4 吞吐、DeepSeek 昇騰開源日期、K3.1 Pro 指數為搜尋結果中的二手來源,強度較低。
**自動抓取被拒**:MiniMax-M4 與 Step-5 正式版的 HF 頁面(401),未重試。
**需修正**:DeepSeek 開源日期、60 tok/s 上限、GLM 消融歸屬、M4 對 GB300 的比較對象。
**未能核實**:81% 滲透率、4800%、18% 出卡占比、910C 良率、Qwen4 消融與成本、Engram 落盤損失、張祥宇說法、Muse 層數與硬體。

## 相關筆記

- [[open-model-attention-evolution-2026-swa-linear-sparse-compressed-gdymind]] — SWA / Linear / Sparse / Compressed 的跨模型對照
- [[mflashkv-kv-cache-on-ssd-sparse-attention-xuanyuan]] — M4 的 KV 落盤做法
- [[deepseek-v4-engineering]] — DeepSeek V4 的工程細節
- [[looped-transformers-universal-transformer-latent-reasoning-caleb]] — 循環層共享權重
- [[china-frontier-model-gap-compute-distillation-post-training-why-qq]] — 同一算力差距的另一種拆法
- [[kimi-k3-1-pro-open-weight-coding-acceptance]] — K3.1 Pro 的實測驗收

## 來源

- 白白说大模型〈2026国产算力瓶颈与大模型架构变局：从华为昇腾到六大国模的突围路线〉(2026-12-18):<https://www.youtube.com/watch?v=I9h42ul4dTI>
- DeepSeek-V4.1-Flash 模型卡:<https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash>
- Qwen4-35B-A3B 模型卡:<https://huggingface.co/Qwen/Qwen4-35B-A3B>
- Kimi-K3 模型卡:<https://huggingface.co/moonshotai/Kimi-K3>
- Step-5-Preview README:<https://github.com/stepfun-ai/Step-5-Preview>
- Meta,Muse Spark Open 開放權重:<https://research.meta.ai/blog/muse-spark-open-weights>
- VentureBeat,GLM-5.4 循環層:<https://venturebeat.com/technology/z-ais-glm-5-4-aims-to-match-models-up-to-four-times-its-size-by-running-28-layers-twice>
- Raschka,Step 5 架構圖庫:<https://sebastianraschka.com/llm-architecture-gallery/models/step-5-preview-600b/>
- Artificial Analysis,Kimi K3.1 Pro:<https://artificialanalysis.ai/articles/kimi-k3-1-pro-launch-benchmarks>
- DeepSeek 昇騰開源(Tom's Hardware):<https://tomshardware.com/tech-industry/artificial-intelligence/deepseek-and-huawei-release-open-source-ascend-ai-programming-tools-to-reduce-reliance-on-nvidia-ecosystem-tools-include-compute-and-communication-libraries-as-well-as-ascend-support-for-tilelang>
- 昇騰路線圖(Tom's Hardware):<https://tomshardware.com/tech-industry/semiconductors/huawei-unveils-ascend-roadmap-backed-by-in-house-hbm>
- MiniMax M4 吞吐報導(HWBusters):<https://hwbusters.com/news/minimax-says-m4-matches-gb300-decode-speeds-on-huawei-ascend-950dt-by-moving-its-kv-cache-to-ssds/>
