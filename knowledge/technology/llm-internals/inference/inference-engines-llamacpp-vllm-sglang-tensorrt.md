# 推論引擎為什麼有這麼多?llama.cpp、vLLM、SGLang、TensorRT-LLM 各自在解哪個問題

**主題分類:** 科技 / LLM 內部機制 — 推論(inference)
**來源:** YouTube〈Inference Engines explained in 10min..〉(Caleb Writes Code,2026-09-30,約 10.3 分;**依英文原音自動字幕整理**)
**一手素材核實:** [vLLM 論文(Kwon et al., SOSP 2023, arXiv 2309.06180)](https://arxiv.org/abs/2309.06180)、[SGLang 論文(Zheng et al., arXiv 2312.07104)](https://arxiv.org/abs/2312.07104)
**整理日期:** 2026-10-01

> ⚠️ **立場揭露:** 片中 04:12–05:05 為 **Zapier 業配**(說明欄標 `#ad #ZapierPartner`,含追蹤連結),示範用 Zapier CLI 搭配 Claude Code 做新聞掃描器;本文略過該段。
> 📎 本庫相關:[[kv-cache]](KV cache 是本文的主角之一)、[[jalapeno-inference-benchmark-boundaries]](推論跑分怎麼讀)、[[defeating-nondeterminism-batch-invariance]](批次與確定性)

---

## TL;DR

1. ⭐ **2023 年是分水嶺:** ChatGPT 推出、Meta 的 LLaMA 權重外流,**需求從「各式各樣的模型架構」轉向「自迴歸 LLM」**——推論引擎要處理的變成注意力、批次、KV cache 管理與量化。
2. ⭐⭐ **四個引擎、四個問題:**
   - **llama.cpp**:不假設模型塞得進 GPU,**善用整個記憶體階層**(GPU → CPU/RAM → SSD),在消費級硬體上跑。
   - **vLLM**:擁抱底層硬體,**管好 KV cache**([[vllm-pagedattention-engine-parameters-xiaobai-debug|PagedAttention]] + 連續批次),追求多用戶吞吐量。
   - **SGLang**:**共用前綴的 KV cache**(RadixAttention),避免重複計算。
   - **TensorRT-LLM**:NVIDIA 用自家晶片與軟體堆疊**榨乾自家硬體**。
3. ⭐⭐ **它們後來功能趨同**——今天看會覺得「功能都差不多,為什麼有這麼多」;要回到**各自最初在解哪個問題**才看得懂。
4. ⭐ **新壓力:** agent 帶來**更長時間的使用**,加上 DeepSeek、Kimi、MiniMax 等各有獨特架構與 kernel 最佳化,推論引擎的瓶頸還在移動。

---

## 1. 為什麼 PyTorch 不夠

| 時期 | 推論引擎要支援的東西 |
|---|---|
| **2023 年以前** | 模型架構多元:2D 卷積、池化、反卷積、INT8 校準量化…… |
| ⭐ **2023 年以後** | **自迴歸 LLM**:注意力、**批次**、**KV cache 管理**、量化 |

- PyTorch 是通用框架,也能做推論,但**不是為自迴歸 LLM 推論最佳化的**。
- 縮放定律之後,**模型越來越大**,通用框架的推論越來越吃力。

---

## 2. llama.cpp:不假設模型塞得進 GPU

| 重點 | 說明 |
|---|---|
| **出發點** | 2023 年最早的草根行動之一:**專門處理推論**、降低 Transformer(如 LLaMA)的記憶體占用 |
| **依賴最少** | 不依賴 PyTorch;早期成果讓 **LLaMA 7B 能在手機上跑** |
| **量化** | GPTQ、AWQ 等量化方法也能在 PyTorch 裡用,但 llama.cpp 還**把推論部分從 PyTorch 剝離出來專門最佳化**,並為自己設計量化格式 |
| ⭐ **記憶體階層** | 不假設模型塞得進 GPU,**混用 GPU、CPU、RAM、SSD** |
| ⭐ **memory mapping(mmap)** | 發布後幾天就加入:**把模型映射到虛擬記憶體,讓作業系統按需把需要的頁面載入實體記憶體**,不必在 RAM 裡再放一份完整副本 |

```mermaid
flowchart LR
    SSD["SSD 上的模型權重"] -->|"傳統:整份載入"| RAM1["RAM 一份完整副本"]
    RAM1 --> GPU1["GPU 一份完整副本"]
    SSD -->|"llama.cpp:mmap"| VM["映射到虛擬記憶體"]
    VM -->|"作業系統按需載入頁面"| RAM2["只載入需要的部分"]
```

> ⭐ 這就是今天很多人仍選 llama.cpp 的原因:**你的硬體不夠一張大 GPU 也能跑。**

---

## 3. vLLM:管好 KV cache

> llama.cpp 試圖**不依賴底層**;vLLM 則**擁抱底層**,把吞吐量榨到最大。

| 重點 | 說明 |
|---|---|
| **時間** | llama.cpp 發布約 **3 個月後**,隨論文一起推出 |
| **瞄準的部位** | llama.cpp 主要量化**權重矩陣**;vLLM 瞄準**上下文視窗**,也就是 **KV cache 在硬體上的管理** |
| **問題** | KV cache 可能跟模型權重**一樣大**;多用戶、各自輸出長度不同時,它會不規則地成長 |
| ✅ **既有系統的浪費** | 論文指出,當時的系統因**碎片化與過度預留**浪費了 **60%–80%** 的 KV cache 記憶體 |
| ⭐ **PagedAttention** | 借用**作業系統虛擬記憶體分頁**的概念,把 KV cache 存成**固定大小的小區塊**,不必排成連續空間 ⇒ 浪費降到 **4% 以下**(論文) |
| ⭐ **連續批次** | continuous / in-flight batching:**一個請求做完,馬上接下一批新請求**,不必等整批結束 |

> 📌 本文補充:兩個引擎**都從作業系統借了「虛擬記憶體」的點子**——llama.cpp 用在**權重**(mmap),vLLM 用在 **KV cache**(分頁)。

---

## 4. SGLang:共用前綴,不重算

| 重點 | 說明 |
|---|---|
| **觀察** | 用戶夠多時,**很多 prompt 有相同前綴**(例如都以「You are a helpful assistant」開頭,後面才接各自的內容) |
| ⭐ **RadixAttention** | 把常用前綴整理成**基數樹(radix tree)**:常用的前綴保留、不常用的葉節點逐漸淘汰 ⇒ **共用前綴的 KV cache 直接重用,不必每次重算** |
| ✅ **效果** | 論文回報吞吐量**最多提升 6.4 倍**——⚠️ Caleb 也強調「**這非常取決於工作負載**」(前綴重複多的 RAG、多輪對話、agent 才吃得到) |

> 📎 這跟 API 層的**提示快取**([[token-saving-three-moves-context-control|prompt caching]])是同一個概念在不同層次的實作——本庫 [[claude-sonnet-5-5-release-effort-migration]] 提到的「快取讀取只要輸入價十分之一」,背後就是這類機制。
> 📌 本文補充:vLLM 後來也加入**自動前綴快取**(Automatic Prefix Caching),這正是 §6「功能趨同」的例子。

---

## 5. TensorRT-LLM:NVIDIA 擁有整個堆疊

| 時間 | 產品 |
|---|---|
| 2017 | TensorRT |
| 數年後 | FasterTransformer |
| 2023 | **TensorRT-LLM** |

- NVIDIA **擁有基礎設施與晶片層**;別的引擎針對自己認為重要的用例最佳化,NVIDIA 則**利用下層堆疊的優勢,在自家技術上把效能推到最高**。
- 早期成果在效能與**總持有成本(TCO)**上表現強勁,讓 NVIDIA 不只是硬體供應商,也成為**推論軟體堆疊**的供應商。

---

## 6. ⭐⭐ 總結:它們後來長得越來越像

```mermaid
flowchart TB
    P["2023 年:自迴歸 LLM 成為主流"] --> L["llama.cpp<br/>不依賴底層<br/>消費級硬體、記憶體階層"]
    P --> V["vLLM<br/>擁抱底層<br/>KV cache 分頁、連續批次"]
    P --> S["SGLang<br/>共用前綴<br/>RadixAttention"]
    P --> T["TensorRT-LLM<br/>擁有晶片層<br/>榨乾自家硬體"]
    L --> C["⭐ 功能逐漸趨同<br/>但各自最佳化的用例不同"]
    V --> C
    S --> C
    T --> C
    C --> N["新壓力:agent 長時間使用<br/>各家模型獨特架構與 kernel"]
```

> ⭐⭐ Caleb:「**沒有脈絡地看今天的推論引擎會很困惑,因為它們提供的功能已經很像了**——但它們確實是為不同用例最佳化的。」
> 「**要理解 AI 產業,得知道瓶頸在哪裡、它們在架構上怎麼被最佳化。**」

---

## 7. 應用案例

### 案例一:我該用哪個推論引擎?

| 你的情況 | 先考慮 | 理由 |
|---|---|---|
| 筆電或單張消費級 GPU 跑開源模型、模型比 VRAM 大 | **llama.cpp**(或基於它的 Ollama、LM Studio) | 記憶體階層 + mmap + 量化格式 |
| 自架 API 服務**很多並發用戶** | **vLLM** | PagedAttention + 連續批次,吞吐量高 |
| **agent、RAG、多輪對話**,大量共用系統提示 | **SGLang**(或開啟前綴快取的 vLLM) | 前綴重用省下重算 |
| 已有 NVIDIA 資料中心 GPU、要極致延遲與 TCO | **TensorRT-LLM** | 深度綁定 NVIDIA 硬體 |

⚠️ 以上是**起點**,不是定論——各引擎功能已趨同,**用自己的工作負載實測**(見 [[jalapeno-inference-benchmark-boundaries]] 關於跑分的提醒)。

### 案例二:讓前綴快取真的命中

不管用 SGLang、vLLM 的前綴快取,還是雲端 API 的提示快取,都要**把固定內容放在最前面、變動內容放在最後面**:
```text
[系統提示(固定)] → [工具定義(固定)] → [程式庫說明(很少變)] → [對話歷史] → [本輪問題(每次不同)]
```
❌ 如果把「今天日期」或「使用者名稱」放在系統提示開頭,**每次前綴都不同,快取永遠不會命中**。

### 案例三:估算 KV cache 會不會吃爆記憶體

KV cache 大小約 ≈ `2(K 與 V)× 層數 × KV 頭數 × 每頭維度 × 序列長度 × 每個數值的位元組數 × 並發數`。
例:一個 32 層、8 個 KV 頭、每頭 128 維、FP16(2 bytes)的模型,**單一 32K token 的對話**:
`2 × 32 × 8 × 128 × 32,768 × 2 ≈ 4.3 GB`——**10 個用戶同時開長對話就是 43 GB**,這就是 vLLM 要解的問題。(詳細推導見 [[kv-cache]])

---

## 8. 增補:DeepInfer,模型廠自家的推理引擎(2026-12-23,轩辕的编程宇宙 + 原始碼)

> 影片:[DeepSeek最新开源的DeepInfer是什么？能撬动CUDA生态吗？](https://www.youtube.com/watch?v=Md1jYMKzGRw)(轩辕的编程宇宙,2026-12-03,10:04;無字幕,**Whisper 轉錄、非官方字幕**)。⚠️ 說明欄推作者自家動畫製作網站(svganimate.ai),屬自我推廣。
> 我 clone 讀了 `deepseek-ai/DeepInfer` 的 README、`doc/inference_deployment_qa.md` 與目錄結構(未執行、未跑基準)。

### 8.1 先把時間線講正確

⚠️ **需修正**:影片開頭說「昨天 DeepSeek 開源上新,推出基於昇騰的 DeepInfer」。依 GitHub 紀錄,**DeepInfer 在 2026-10-20 首次提交,第一版 README 就已列出昇騰 950**;12 月初附近的新東西是昇騰 950DT 的效能更新(README News 標 11-28,12-01 有一次大更新提交),加上昇騰的基準圖。vLLM 官方部落格 10-23 就已拿它對照。

### 8.2 影片的入門講解([0:21 起](https://www.youtube.com/watch?v=Md1jYMKzGRw&t=11s))

模型檔只是一堆數字;推理引擎是把它變成線上服務的那套系統。影片舉三個難題,正好對到本篇前面幾節:

| 難題 | 解法 | 影片時間 |
|---|---|---|
| GPU 常在等資料 | 批次、**連續批次**(誰生成完誰下車) | [2:15](https://www.youtube.com/watch?v=Md1jYMKzGRw&t=125s) |
| 顯存不夠、回答長度無法預知 | **PagedAttention**(見 §3) | [2:40](https://www.youtube.com/watch?v=Md1jYMKzGRw&t=150s) |
| 模型一張卡裝不下 | MoE 的**專家並行**(EP) | [3:00](https://www.youtube.com/watch?v=Md1jYMKzGRw&t=170s) |

比喻:開源模型是菜譜,推理引擎是後廚的火候與流水線([4:13](https://www.youtube.com/watch?v=Md1jYMKzGRw&t=243s))。

### 8.3 repo 實際是什麼

| 項目 | 內容(README / Q&A) |
|---|---|
| 定位 | DeepSeek 線上服務用的推理框架;本次開源的是**離線推理**與核心功能 |
| 支援模型 | 只有 **DeepSeek-V4.1-Flash** |
| 硬體 | NVIDIA **SM100**(B200 / GB200 一代)、**昇騰 950**(aarch64 主機) |
| 功能 | FlashMLA / DeepGEMM / DeepEP 等核心、EP 與 EPLB、DSpark 推測解碼、SWA 有界重放、非同步排程、確定性取樣、結構化輸出 |
| **沒有開源** | KV cache 系統、EPD(視覺、prefill、decode)分離、多副本負載均衡 |
| 血統 | 主要建立在 vLLM 上,參考 SGLang 與 TensorRT-LLM(影片 [4:43](https://www.youtube.com/watch?v=Md1jYMKzGRw&t=273s) 說法正確) |

原始碼的實際樣子:`deepinfer/model_executor/layers/tilelang_ops/` 底下分 `cuda/` 與 `asc/` 兩套同名的 [[deepseek-v4-engineering|TileLang]] 核心,這就是影片說的「兩條硬體路線各寫一套底層算子」([7:49](https://www.youtube.com/watch?v=Md1jYMKzGRw&t=459s))。

Q&A 給的生產架構很值得讀:prefill 用小 EP(2–8),decode 用 EP64–128 的 Wide-EP;KV cache 存在專用的 3FS 叢集(約 100 PiB,agent 流量 TTL 3 天),不放本機記憶體,讓任何 prefill 機器都能命中任意前綴。

### 8.4 數字與影片說法核對

| 影片說法 | 判定 | 依據 |
|---|---|---|
| 某競品欄位 = SM100 = B200 / GB200 系列 | ⚠️ 部分核實 | README 支援清單有 SM100;**影片展示的那張圖我沒看到原圖** |
| SemiAnalysis 比較各引擎的每卡每小時收益,DeepInfer 較高;DeepSeek 按 80% 負載、對方按 60% | ❓ 未能核實 | 找不到該推文原文 |
| 950DT:144 GB 自研 HBM、4 TB/s、FP8 約 1 PFLOPS | ✅ | 華為 2025-09 全聯接大會徐直軍演講:144 GB、4 TB/s、FP8 1 PFLOPS、FP4 2 PFLOPS(規格值) |
| 華為用超節點以數量補單卡差距 | ✅ 方向正確 | 本篇未另查超節點規格 |
| 只支援自家模型、關鍵部署元件沒開源、訓練仍難離開 NVIDIA | ✅ / ✅ / 作者判斷 | 前兩項見 README |

**影片沒講的數字**:Q&A 寫單叢集每天服務 155 兆 token,**離峰價下每加速卡每小時營收** 950DT 超節點(PC16 UBL128)17.6 美元、SM100 47.5 美元。這是**按牌價算的營收,不是利潤**,且兩邊部署型態不同,不能直接當單卡效能比;但它顯示昇騰目前的每卡產出大約是 SM100 的三分之一多一點。

對照:vLLM 官方部落格(10-23)稱在 GB200 上,vLLM 的 decode 吞吐落在 DeepInfer 公布值的 6% 以內(vLLM 自測)。所以「DeepInfer 比通用引擎賺得多」這類結論,要看比的是哪個版本、哪一天。

### 8.5 應用案例

- **要部署 V4.1 Flash**:沒有自研 KV cache 與 PD 分離能力的團隊,先用 vLLM 或 SGLang;DeepInfer 適合拿來讀 kernel 組合與排程設計,或做離線批次推理。
- **想把模型移到昇騰**:對照 `cuda/` 與 `asc/` 兩套同名檔案,看哪些核心需要重寫,比從文件摸索快。注意它只是 V4.1 這種架構的範例。
- **估自架成本**:用自己的負載率重算營收,不要直接引 17.6 / 47.5 美元;那是 DeepSeek 的流量型態與快取命中率下的數字。

**Whisper 校正**:「生腾」→ 昇騰;「Deepsec」→ DeepSeek;「Deep-Infra」→ DeepInfer;「SG-LUN / SGLAM」→ SGLang;「Paget Attention」→ PagedAttention;「Profile」→ prefill;「领取互联」→ 靈衢互聯(**推定**,華為互聯協定名);「推力引擎」→ 推理引擎。

---

## 相關筆記

- [[vllm-explained-pagedattention-chunked-prefill-parallelism-caleb]] — 同頻道續集:vLLM 內部(PagedAttention、chunked prefill、多卡切分),對回論文與原始碼
- [[inference-12x-training-yc-paper-club-decode-batching-kv-cache-provider-gap-mia]] — 推理為何比訓練重要:解碼頻寬上限、批次、前綴快取實測與供應商差異(YC Paper Club 核實)
- [[deepseek-v4-engineering]] — DeepInfer 用的 FlashMLA、DeepGEMM、TileLang 與昇騰雙後端
- [[mflashkv-kv-cache-on-ssd-sparse-attention-xuanyuan]] — KV cache 放 SSD 的另一條路(MiniMax)
- [[tinyml-efficient-ai-mit-6-5940-course-map]] — TinyML 與 MIT 6.5940:把量化、剪枝推到只有幾百 KB 記憶體的 MCU
- [[issue-121]] — 同主題:第 121 期:DeepSeek 推理加速、Google 設計記憶規範、AI 投
- [[issue-128]] — 同主題:第 128 期:圖片生成 Three.js 3D 模型、Omarchy、Mac 
- [[issue-136]] — 同主題:第 136 期:消費級顯卡跑 DeepSeek(Strata)、DeepSeek
- [[diffusion-gemma]] — 同主題:DiffusionGemma:把「擴散」搬進語言模型,並行生成、可自我修正

## 來源

- YouTube:[Inference Engines explained in 10min..](https://www.youtube.com/watch?v=_xM8scs4_x4)(Caleb Writes Code,2026-09-30;英文自動字幕;含 Zapier 業配)
- 論文:[Efficient Memory Management for Large Language Model Serving with PagedAttention(vLLM, SOSP 2023)](https://arxiv.org/abs/2309.06180)
- 論文:[SGLang: Efficient Execution of Structured Language Model Programs](https://arxiv.org/abs/2312.07104)
- 專案:[llama.cpp](https://github.com/ggml-org/llama.cpp)、[vLLM](https://github.com/vllm-project/vllm)、[SGLang](https://github.com/sgl-project/sglang)、[TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM)
- 影片:[DeepSeek最新开源的DeepInfer是什么？能撬动CUDA生态吗？](https://www.youtube.com/watch?v=Md1jYMKzGRw)(轩辕的编程宇宙,2026-12-03,Whisper 轉錄)
- [deepseek-ai/DeepInfer](https://github.com/deepseek-ai/DeepInfer) 與 [部署 Q&A](https://github.com/deepseek-ai/DeepInfer/blob/main/doc/inference_deployment_qa.md)
- [華為:徐直軍 2025 全聯接大會演講](https://www.huawei.com/en/news/2025/9/hc-xu-keynote-speech)、[vLLM:Serving DeepSeek-V4.1-Flash at Scale](https://vllm.ai/blog/2026-10-23-deepseek-v41-flash-pd-wide-ep)
- 比較文章:[Spheron — vLLM vs SGLang 2026](https://www.spheron.network/blog/vllm-vs-sglang-2026/)
