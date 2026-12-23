# Qwen4 的 N-Gram 表不只是「肥」:拿來寫入與刪除記憶(Mubit Labs 實驗核實)

> 整理自使用者貼入的社群貼文(作者未註明,內容為上述實驗的中文摘要)。**我另外去讀了 Qwen4 官方模型卡、Mubit 的兩張 Hugging Face 模型卡,以及三篇相關 arXiv 論文摘要**,逐項標已核實/需修正/未能核實。
>
> ⚠️ **所有成績都是 Mubit 自己測、自己發布(無論文、無第三方複現)**;本次我也沒有下載或執行這些檢查點,只讀模型卡。⚠️ 與 Mubit 無利益關係,無業配。

## 一句話

> Qwen4 內建一張約 200 億參數的「N-Gram 查表」,平常用來提升輸出;Mubit 的做法是**直接往這張表寫新事實、用刪除表中資料的方式讓模型「忘掉」**:512 筆合成企業知識從 0% 到 100%,刪 50 筆只要 0.25 毫秒、其餘 462 筆完全不變。**但被刪的是「自己寫進去的東西」,不是模型原本學到的知識**,這是最重要的限定。

```mermaid
flowchart TD
    Q["輸入 token 序列"] --> H["雜湊成 bigram 與 trigram 位址"]
    H --> T["N-Gram 查表<br/>約 200 億參數 第 2 層"]
    T --> M["與主幹隱狀態混合"]
    M --> O["輸出"]
    W["寫入 新事實"] --> T
    D["刪除 指定列"] --> T
    P["稀疏 patch<br/>9.74 MB"] --> T
```

## 0. 核實總表

| 貼文說法 | 判定 | 依據 |
|---|---|---|
| Qwen4 的 N-Gram 查表約 20.5B 參數,8-bit 約 20GB | ⚠️ 大致屬實,**20.5B 這個精確數字我沒對到** | Qwen4-35B-A3B 官方模型卡:「35B with 3B activated, plus **20B n-gram embedding** and 2B MTP」「N-gram Embedding: 10,000,000(bigrams/trigrams at layer 2)」;20B 參數以 8-bit 約 20GB 是單純算術 |
| 在 Qwen4-35B-A3B 上寫入 512 筆模型原本不知道的合成資料(模擬企業 CVE 與政策編號) | ✅ | Mubit 模型卡:「512 novel enterprise CVE/policy facts(0.0% base recall)」 |
| 整個 patch 不到 10 MB | ✅ | 模型卡:`mubit_ngram_512_sparse_patch.safetensors`,**9.74 MB**、zero pickle |
| 正確率 0% → 100%,換個問法 90.5% | ✅ | 表格:k=512 時 Target Acc 100.0%(512/512)、Unseen Rephrase **90.5%**;基底模型 0.0% |
| 在最後幾層加一個小型讀出模組 | ❓ **未能核實** | 模型卡說「no adapters, custom modeling files, or runtime hooks required」,**沒描述讀出模組**;可能存在於作者貼文引用的另一份說明,我沒找到 |
| 只改 N-Gram 表、不加讀出模組,分別是 92% 和 53% | ❓ **未能核實** | 兩張模型卡都沒有這組消融數字,我沒找到出處 |
| 指定的通用能力評測沒有下降 | ✅(⚠️ 規模不明) | 卡片:6/6 retention、五個基準 0.0% 下降(MMLU/GPQA 100.0%、Coding 100.0%、IFEval 91.7%、CUAD 100.0%、Safety 100.0%);**100% 的分數代表探測題集很小或很簡單,卡片沒給題數**,不能當成完整評測 |
| 刪除其中 50 筆只要 0.25 毫秒,剩下 462 筆不受影響 | ✅ | 表格:Unlearn Latency 0.25 ms、Deleted Acc 0.0%、Retained Acc 100.0%、**Drift 0.000000** |
| 對照組用傳統方法 94 秒,剩餘知識只保住 57% | ✅ 數字對,⚠️「傳統方法」沒定義 | 卡片「Standard Baseline」:94,107.8 ms、Retained 57.4%、Drift 21.531;**卡片沒說明這個 baseline 是什麼**。二手摘要(AGI Hunt)寫成「additive weight editing(疊加式權重編輯)」,不等於一般 fine-tuning,也不是 RAG |
| 「目前只驗證了 512 筆合成資料」 | ❌ **已過時** | Mubit 另有 **10K 檢查點**:10,000 筆事實精確召回 9,977/10,000(99.77%)、改問法 96.0%、通用能力 6/6;從 10,000 筆中移除 500 筆 0.78 ms、其餘 canonical 召回 99.8%。⚠️ 同樣是自測 |
| 「也都是團隊自己測的」 | ✅ | 無論文、無第三方複現;模型卡由 Mubit 發布 |
| 模型卡總大小 | 補充 | 兩個檢查點都是 56.8B 參數、BF16 113.65 GB、33 個 safetensors 分片,**不是 20GB**;「20GB」指的是只存 N-Gram 表時的 8-bit 大小 |

## 1. 為什麼 N-Gram 表能「寫」

- 表的結構:把相鄰 token(bigram、trigram)雜湊成位址,**每個位址是一列向量**,模型讀這列向量混進隱狀態。這是**位址式記憶**:想寫入,就改被位址到的那幾列;想刪除,就把那幾列還原或移除。
- 為什麼改表比改權重乾淨:相關論文〈Representation Drift in Continual Learning: LoRA versus N-gram Memory〉(arXiv 2610.14921,2026-10-10)在一個「原生帶 N-Gram 表的 48 層 MoE 模型」上比較:**只更新 N-Gram 表**使一般數學/程式輸入的內部表徵變動 26%/15%(相對 RMS),合併式 LoRA 是 64%/35%,共用 LoRA 是 97%/39%;而且表更新的漂移**不會隨任務數累積**,所有變動限於「可檢視、可還原的表列」。代價:**吸收新任務比較弱,且已存任務彼此會干擾**。
- 另一條路線:〈Delta N-gram〉(arXiv 2610.31125,2026-10-22)提出**只用前向傳播**寫入表的方法,原始表 T⁰ 從不修改,新資訊寫在稀疏 patch Δ,**清掉 Δ 就還原原模型**;0.6B 原型第二次寫入後仍保住 16/16 事實,線上梯度寫入只剩 2 至 4 筆。(⚠️ 這兩篇用的是 Qwen3.8-Flash-Next 等模型,**不是 Qwen4,也不是 Mubit**,只作為同一機制可行的旁證。)
- 反例與保留:〈Writability and the Pathway〉(arXiv 2610.21553,2026-10-15)指出「**寫入成功不等於能遷移到新問法,也不等於不影響未被鎖定的行為**」,首個 token 的排名不代表整段答案正確。

## 2. Mubit 實驗到底證明了什麼

| 證明了 | 沒證明 |
|---|---|
| 「新增的任意鍵值事實」可以被穩定寫入並精確讀出(512 筆 100%、10K 筆 99.77%) | 模型原本就知道的**真實知識**能被這樣編輯 |
| 刪除自己寫入的列是**精確、毫秒級、對其他列零漂移** | 這是**在表上刪列,本來就該如此**,不是「模型忘記」;**模型主幹裡的相關知識沒變** |
| 改問法仍有 90.5% 至 96.0% | 面對**多跳推理、與既有知識衝突、模糊指代**時是否還成立 |
| 通用評測沒掉 | 評測題集的規模與難度(卡片沒給) |

**我的判斷**:
1. **合成編號是「鍵值查表」的最佳案例**:CVE 編號、政策編號是任意字串,基底模型原本 0%,不會與既有知識衝突,正好適合位址式記憶。換成「某國首都改了」這類**與預訓練知識打架**的事實,結果可能完全不同。
2. **刪除的對象是自己寫入的列**:要「忘掉模型預訓練時學到的內容」(如個資、版權文本)是另一個問題,這個實驗沒涉及。
3. **標準 baseline 不清楚**:94 秒與 57.4% 的對照,取決於 baseline 怎麼實作;不能因此推論「優於 fine-tuning」。
4. **規模趨勢是正面訊號**:從 512 到 10K,召回只從 100% 降到 99.77%,rephrase 反而升到 96%;但離「數萬到數百萬筆真實知識」還有數量級。
5. **成本被低估**:要用這個能力,仍要背 N-Gram 表本身(約 20GB 的 8-bit)與完整 56.8B 模型;不是「多一個 10MB 小外掛」就能用在任何模型上,**前提是模型原生就有這張可寫的表**。

## 3. 和 RAG、fine-tuning 的位置

| 方法 | 優點 | 缺點 |
|---|---|---|
| RAG | 即時、可溯源、可隨時改文件 | 每次查詢多一次檢索與上下文成本 |
| Fine-tuning | 可改變風格與推理方式 | 改完很難精準移除特定知識、可能傷到原能力 |
| N-Gram 表寫入(Mubit) | 增刪毫秒級、patch 很小、可還原 | 只在**原生有這張表**的模型上可行;對衝突知識與推理的效果未證明;只有廠商自測 |

## 應用案例

### 案例 1|企業內部編號與政策版本
- 內部系統編號、員工手冊條文版本這類「任意鍵 → 固定答案」的資料,適合寫入;政策改版時刪舊列、寫新列。**仍要保留 RAG 作為可溯源的後盾**。

### 案例 2|隱私或合規的「讓模型別再答這題」
- 適合移除**你自己寫進去的**客戶專屬資料(例如合約結束後清除);**不能保證**清掉模型預訓練時學到的個資。

### 案例 3|做實驗前先問三題
- 要寫入的知識會不會與預訓練知識衝突?要不要多跳推理?評測題集夠不夠大?三個都沒把握,就不要把這個結果直接套用。

### 案例 4|評估要不要換 Qwen4
- 這項能力是「額外加值」,不是選型主因;**先看核心任務與部署成本**,再把可編輯記憶當作實驗項目。

---

## 4. 本地部署視角:量化、NVFP4 KV cache 與 Engram 放哪裡(Caleb,2026-12)

> **來源:** Caleb Writes Code〈[Qwen4-35B explained in 12min..](https://www.youtube.com/watch?v=qkvfKK3NP8A)〉(2026-12-05,英文;無字幕,CPU 版 Whisper 轉錄,非官方字幕)。⚠️ 本片有 Firecrawl 業配。

### 4.1 量化檔案怎麼選

[0:28](https://www.youtube.com/watch?v=qkvfKK3NP8A&t=18s) Unsloth 把模型量化成多種 GGUF。官方頁數字(下載量含 N-gram 表):

| 量化 | 下載 GB | 表放磁碟時的權重 GB | top-1 一致率 |
|---|---|---|---|
| UD-IQ1_S | 21.3 | 9.8 | 80.10% |
| UD-IQ3_XXS | 28.7 | 17.2 | 89.96% |
| UD-Q4_K_M | 35.2 | 23.7 | 93.20% |
| UD-Q8_K_XL | 62.3 | 40.5 | 95.49% |

[2:09](https://www.youtube.com/watch?v=qkvfKK3NP8A&t=119s) 影片的提醒很重要:top-1 一致率掉 10 個百分點**不等於能力掉 10%**,因為實際是從機率分布取樣;請用自己的任務測。

### 4.2 原生 NVFP4 KV cache

[3:16](https://www.youtube.com/watch?v=qkvfKK3NP8A&t=186s) 百萬 token 上下文讓 KV cache 很重,阿里在訓練時就模擬量化誤差(QAT)。vLLM recipe 寫明:原生 NVFP4 KV cache,約比 BF16 小 3.6 倍;FP8 權重常駐 GPU 約 39.7 GB、BF16 約 72.7 GB。影片認為完整的運算加速主要在資料中心 Blackwell 上([5:13](https://www.youtube.com/watch?v=qkvfKK3NP8A&t=303s),未能核實);品質影響我沒看到獨立評測。

### 4.3 20B 的表為什麼不怕慢

- [8:31](https://www.youtube.com/watch?v=qkvfKK3NP8A&t=501s) 每個 token 只查幾 KB(影片數字),而且只在第 2 層注入(模型卡:bigram/trigram 表在 layer 2,共 40 層),所以可放 RAM 或 SSD;vLLM 預設放主機 RAM,Unsloth 會自動放 SSD。
- [9:19](https://www.youtube.com/watch?v=qkvfKK3NP8A&t=549s) 影片引 DeepSeek Engram 論文,說掛 100B 表只慢約 3%。**需修正(小):** 論文表格是 4B 模型 9,031.6 降到 8,858.3 tok/s(約 1.9%),8B 模型 6,315.5 降到 6,140.0(約 2.8%),環境是 H800。
- [10:59](https://www.youtube.com/watch?v=qkvfKK3NP8A&t=649s) 目的是把重建常見詞組表示的算力省下來給推理;[11:24](https://www.youtube.com/watch?v=qkvfKK3NP8A&t=674s) 索引由 token id 決定,可以非同步預取。

```mermaid
flowchart LR
    T["token id"] --> L["查 N-gram 表<br/>RAM 或 SSD"]
    L --> G["注入第 2 層<br/>GPU"]
    G --> R["其餘解碼層<br/>KV cache 用 NVFP4"]
```

**應用案例:** 只有 24 GB 顯卡時,先試 UD-IQ3 級(權重約 17 GB,表放 SSD),留空間給 KV cache;拿 20 題自己的寫程式任務和 Q4 版對打,差距可接受再用小檔。

## 相關筆記

- [[mistral-5-nano-flash-nemotron-coalition-license-caleb]]:同期開源模型,架構走傳統稀疏 MoE
- [[moe-mixture-of-experts-from-ffn]]:MoE 的基礎,對照 Qwen4 的 35B 總參數、3B 啟用
- [[open-model-attention-evolution-2026-swa-linear-sparse-compressed-gdymind]]:2026 開源模型的注意力與架構演進
- [[token-vs-embedding-llm-and-rag]]:token、嵌入與 RAG 的關係
- [[deepseek-v4-engineering]]:另一個開源模型的架構工程案例

## 來源

- 貼文:使用者貼入的社群貼文(作者未註明;所述實驗即 Mubit Labs 公布的檢查點)
- [Qwen/Qwen4-35B-A3B(Hugging Face 模型卡)](https://huggingface.co/Qwen/Qwen4-35B-A3B)(讀原始 README:35B 總參數、3B 啟用、20B n-gram embedding、N-gram Embedding 10,000,000、Apache-2.0)
- [MubitLabs/Mubit-Qwen4-35B-A3B-NGram-Memory-512](https://huggingface.co/MubitLabs/Mubit-Qwen4-35B-A3B-NGram-Memory-512)(讀原始 README:512 筆、100% / 90.5%、9.74 MB、0.25 ms、462 筆零漂移、Standard Baseline 94,107.8 ms / 57.4%)
- [MubitLabs/Mubit-Qwen4-35B-A3B-NGram-Memory-10K](https://huggingface.co/MubitLabs/Mubit-Qwen4-35B-A3B-NGram-Memory-10K)(讀原始 README:10,000 筆 99.77%、改問法 96.0%、移除 500 筆 0.78 ms)
- [AGI Hunt:Editing n-gram tables beats weight edits(2026-12-06)](https://agihunt.info/en/p/1a24811760437f93537e9708fc1)(二手摘要,用於「baseline 為疊加式權重編輯」的說法)
- [arXiv 2610.14921:Representation Drift in Continual Learning: LoRA versus N-gram Memory](https://arxiv.org/abs/2610.14921)、[arXiv 2610.31125:Delta N-gram](https://arxiv.org/abs/2610.31125)、[arXiv 2610.21553:Writability and the Pathway](https://arxiv.org/abs/2610.21553)(僅讀摘要,未讀全文)
- [Caleb Writes Code:Qwen4-35B explained in 12min..](https://www.youtube.com/watch?v=qkvfKK3NP8A)(2026-12-05,Whisper 轉錄)
- [Unsloth:Qwen4](https://unsloth.ai/docs/models/qwen4)、[vLLM recipe:Qwen4-35B-A3B](https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B)、[DeepSeek Engram(arXiv 2601.07372)](https://arxiv.org/abs/2601.07372)
