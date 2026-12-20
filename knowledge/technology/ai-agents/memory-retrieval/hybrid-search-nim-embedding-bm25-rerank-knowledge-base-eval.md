# 本庫的混合檢索實測:BM25 + NVIDIA NIM 向量 + 重排,70/30 到底有沒有比較準?

**主題分類:** 科技 / AI Agent — 記憶與檢索(實作與評測)
**日期:** 2026-12-01
**性質:** 自己動手的研究,不是整理別人的影片。我派了三個 sub-agent(架構文獻研究、NVIDIA NIM 文件查證、評測題庫撰寫),我自己實測 NIM 端點、寫檢索腳本、跑評測。**程式在 `scripts/knowledge/hybrid_search.py`**,題庫與結果在 `research/knowledge-search/`。

> ⚠️ 資料外送:索引與查詢時,**筆記的段落文字會送到 NVIDIA 的雲端 API**(`integrate.api.nvidia.com`)。免費試用條款只供開發與研究(論壇說法,官方頁我沒讀到)。含隱私內容的筆記不要用這條路。
> 🔑 使用者在對話中貼出了 NIM API key,我存進**被 git 忽略的 `.env`**,沒有寫進任何會 commit 的檔案;但它已經留在對話紀錄裡,建議去 build.nvidia.com 重新產生一把。

---

## 結論先講

| 問題 | 答案 |
|---|---|
| 混合檢索(70% 向量 + 30% BM25)比單用準嗎? | **是。** 困難題庫(102 題)Recall@1:BM25 0.93、向量 0.86、**混合 0.96**。兩種方法各有死角,混合補上彼此的缺 |
| 再加重排(reranker)呢? | **再提升到 R@1 = 1.00**,但每題多約 1.7 秒、多一次 API 呼叫 |
| 70/30 是最佳權重嗎? | **不一定。** 掃描 0 到 1:dense 權重 0.6 的 MRR 最高(0.982),0.7 為 0.976,差距只有一兩題,在 102 題的誤差內,**沒有證據說 0.6 比 0.7 好**;0.5–0.7 都不錯,0.9 以上開始明顯變差 |
| 本庫值得建這套嗎? | 檢索品質有感提升,尤其是「口語模糊問法」(BM25 R@1 只有 0.65,混合 0.95)。成本是一次性索引約 7 分鐘、之後只增量重算新筆記 |
| 效率(速度)呢? | 本機純 BM25 約 5 ms;混合加查詢向量約 0.4 秒;再加重排約 2 秒。**批次比對用混合不重排,互動查詢才開重排** |

---

## 一、做了什麼

```mermaid
flowchart LR
    N["529 篇筆記<br/>9,329 個 chunk"] --> C["依標題切分<br/>每段加「筆記標題 > 章節」前綴"]
    C --> E["NIM 嵌入<br/>nemotron-3.5-embed-1b<br/>2048 維"]
    C --> B["BM25<br/>CJK 字元 bigram + 英文詞"]
    Q["查詢"] --> E2["查詢向量"]
    Q --> B2["BM25 分數"]
    E --> F["融合<br/>0.7 向量 + 0.3 BM25<br/>(各自 min-max 正規化)"]
    B --> F
    E2 --> F
    B2 --> F
    F --> R["前 50 名送 NIM 重排<br/>nemotron-3.5-rerank-8b"]
    R --> O["筆記排名"]
```

- **切分:** 以 `#`、`##`、`###` 標題切,超過 1,200 字再按段落切;刪掉 mermaid 區塊(語法是雜訊);每個 chunk 前面加「筆記標題 > 章節路徑」(對應 Anthropic 的 contextual retrieval 思路)。
- **BM25:** 中文用字元 bigram(不需斷詞套件),英文與數字用詞;另外也測了 jieba 斷詞。
- **向量:** `nvidia/nemotron-3.5-embed-1b`,文件用 `input_type=passage`、查詢用 `query`;結果存本機快取(`scripts/knowledge/data/`,不進版控),**按內容雜湊增量更新**。
- **融合:** 取兩路各前 100 名的聯集,各自 min-max 正規化後加權;也實作了 RRF(k = 60)比較。
- **重排:** 把融合後前 50 名送 `nemotron-3.5-rerank-8b`,依 logit 重新排序。
- **評測指標:** 每題只有一篇正解,以「筆記」為單位算 Recall@1/5/10、MRR@10、nDCG@10。

---

## 二、評測結果

**題庫:** 兩份,都由 sub-agent 讀筆記後出題。
- **簡單版(60 題)**:48 題依章節大意問、12 題精確詞。
- **困難版(102 題)**:60 題 detail(問內文中後段的具體細節)、20 題 vague(口語模糊)、12 題 mixed(中英夾雜短句)、10 題 confusable(庫中有多篇近似主題,靠獨特細節區分)。

### 困難版(102 題)

| 設定 | R@1 | R@5 | R@10 | MRR@10 | nDCG@10 |
|---|---|---|---|---|---|
| BM25(bigram) | 0.93 | 0.95 | 0.98 | 0.941 | 0.950 |
| BM25(jieba) | 0.92 | 0.97 | 0.97 | 0.935 | 0.944 |
| 向量 only | 0.86 | 0.96 | 0.98 | 0.907 | 0.925 |
| **混合 70/30** | **0.96** | **1.00** | **1.00** | 0.976 | 0.982 |
| 混合 70/30(jieba) | 0.96 | 0.99 | 1.00 | 0.974 | 0.980 |
| RRF k = 60 | 0.93 | 0.99 | 1.00 | 0.959 | 0.969 |
| 向量 + 重排 | 0.99 | 0.99 | 0.99 | 0.990 | 0.990 |
| **混合 70/30 + 重排** | **1.00** | 1.00 | 1.00 | 1.000 | 1.000 |
| RRF + 重排 | 1.00 | 1.00 | 1.00 | 1.000 | 1.000 |

### 依題型拆開看(困難版,R@1)

| 題型 | BM25 | 向量 | 混合 70/30 | 混合 + 重排 |
|---|---|---|---|---|
| detail(內文細節,60) | **1.00** | 0.87 | 0.95 | 1.00 |
| vague(口語模糊,20) | 0.65 | **0.80** | **0.95** | 1.00 |
| mixed(中英夾雜,12) | 1.00 | 0.83 | 1.00 | 1.00 |
| confusable(近似主題,10) | 1.00 | 1.00 | 1.00 | 1.00 |

**這張表是整件事的重點:** BM25 擅長「題目裡有筆記裡的原詞」,向量擅長「沒用原詞、意思相近」;**兩者的強項剛好錯開,所以混合比任何單一方法都好**,不是玄學。

### 權重掃描(dense 權重,困難版,MRR@10)

| 0.0 | 0.2 | 0.4 | 0.5 | **0.6** | **0.7** | 0.8 | 0.9 | 1.0 |
|---|---|---|---|---|---|---|---|---|
| 0.941 | 0.946 | 0.962 | 0.975 | **0.982** | 0.976 | 0.956 | 0.928 | 0.907 |

### 簡單版(60 題)

| 設定 | R@1 | R@5 | MRR@10 |
|---|---|---|---|
| BM25 bigram | 0.78 | 0.93 | 0.849 |
| 向量 only | 0.93 | 1.00 | 0.961 |
| 混合 70/30 | 0.93 | 1.00 | 0.964 |
| 混合 + 重排 | 1.00 | 1.00 | 1.000 |

簡單版向量就已經 R@5 = 1.00,**題目太簡單、拉不開差距**,這就是我後來補出困難版的原因。

### 延遲(冷呼叫)

- 查詢嵌入:平均 381 ms(102 次)。
- 重排 50 個段落:平均 1,690 ms(306 次)。
- 本機 BM25 + 融合:約 5–8 ms/題(索引已載入)。
- 一次性索引 9,329 個 chunk:約 7 分鐘(免費端點,批次 32)。

---

## 三、這些數字可以信多少(誤差與偏差)

1. **題庫由 LLM 讀了筆記後出題**,detail 題很可能不自覺沿用了筆記裡的原詞,**對 BM25 有利**(BM25 detail R@1 = 1.00 可能偏樂觀)。vague 題刻意避開原詞,所以更能反映向量的價值。
2. **102 題太少,不足以分出 0.6 與 0.7 誰好**:R@1 差 1 題就是 1 個百分點。重排後的 1.00 表示「在這組題上沒漏」,不代表真實世界永遠 100%。
3. **評測以「筆記」為單位**,不看是否找到正確的段落;要做精準引用得另外評段落級。
4. **近似題標註不完美:** 題庫 agent 自己回報有幾題(如 T3 Code、Decisions API)在其他筆記也出現過,可能把「找到另一篇也能回答的筆記」算成失敗;confusable 題的互斥查核也不完整。
5. 重排後「100%」同時也受題庫上限影響(困難版已經快到天花板),**之後想比較更細的差距,得寫更難的題或擴大題庫**。
6. **只測了 1b 嵌入模型**(2048 維);8b(4096 維)沒測。
7. **內容審查會擋:** 嵌入時有 3 個 chunk 被 NIM 的 content safety 審查拒絕(分別在 12-Factor Agents、Mem0 記憶架構、Claude Code 原始碼拆解三篇),腳本會隔離它們並用零向量代替——這 3 段只靠 BM25 找得到。重排也有同樣機制(二分隔離,被擋的段落排最後)。

---

## 四、文獻與官方文件查證(sub-agent 讀原文後回報)

**混合檢索與融合**
- ✅ Anthropic Contextual Retrieval(讀官方文章):以 top-20 檢索失敗率為指標,基線 5.7%;加 contextual embedding 3.7%(−35%);再加 contextual BM25 2.9%(−49%);再加重排 1.9%(−67%)。方向與本庫實測一致:每多一層,錯誤變少。
- ✅ Bruch 等(arXiv 2210.11934,讀全文):凸組合(加權和)在 in-domain 與 out-of-domain 都優於 RRF,RRF 對參數敏感;凸組合只有一個參數 α,**報告 α 落在 [0.6, 0.8] 時結果較好**,所以 0.7/0.3 是有依據的。⚠️ 本庫實測 RRF 在無重排時略輸加權(MRR 0.959 對 0.976),與論文方向一致,但差距小。
- ⚠️ min-max 正規化對離群值敏感(這是 sub-agent 從論文提出 TM2C2 的動機推論的,論文沒逐字這樣寫)。
- ✅ BEIR(arXiv 2104.08663 摘要):BM25 是穩健的基線。❓ 有搜尋摘要稱 50 萬段落語料上 hybrid 曾輸給純 dense,**未讀原文**。
- ❓ Cormack RRF 原論文只讀到搜尋摘錄(k = 60 是 pilot 實驗定的),未讀全文。

**重排**
- ⚠️ Anthropic 的做法是先取 top 150 重排後給 20 個;monoT5 與 Elastic 的分析顯示重排深度 100 以內增益快速上升後趨平。這些是摘錄級資料。我們取 50,在本庫規模下已足夠(R@10 = 1.00)。
- ❓ bge-reranker 的具體增益數字只在部落格出現,不可靠,未採信。

**切分與中文**
- ✅ 脈絡前綴(標題 > 章節)只有 Anthropic 這一份一手證據。
- ❓ 依標題切、重疊比例、chunk 大小的最佳值:**找不到一手對照實驗**。
- ❓ jieba vs bigram:**沒找到現代評測**。本庫實測兩者幾乎一樣(混合 R@1 都 0.96;MRR 0.976 對 0.974),所以用不需額外套件的 bigram 即可。

**嵌入模型**
- ✅ NVIDIA 官方文件:`nemotron-3.5-embed-1b/8b` 文字檢索評測涵蓋 34 種語言,清單含 Chinese(沒細分繁簡,也沒有中英夾雜評測);來源模型上下文 32,768 token;預設 1b 為 2048 維、8b 為 4096 維、已 L2 正規化。❓ 沒讀到 MTEB 或多語言純文字檢索的分數。
- ✅ 官方 NeMo Retriever 基準(5 個資料集平均 recall@5,top_k = 100):Dense 0.5699、Dense + Rerank 0.7070、Dense + BM25 0.5856、Dense + BM25 + Rerank 0.7137。官方也指出混合檢索時 dense 與 BM25 分數不可直接比較,最適合用重排統一。

**NIM 端點(我自己實測,與 sub-agent 讀到的文件有出入)**
- ✅ 嵌入:`POST https://integrate.api.nvidia.com/v1/embeddings`,model `nvidia/nemotron-3.5-embed-1b` 與 `-8b` 可用(此帳號的舊模型 `llama-3.2-nv-embedqa-1b-v1`、`nv-embedqa-mistral-7b-v2` 都回 404)。
- ✅ **重排:`POST https://ai.api.nvidia.com/v1/retrieval/nvidia/nemotron-3.5-rerank-8b/reranking`,body `{"model":"nvidia/nemotron-3.5-rerank-8b","query":{"text":...},"passages":[{"text":...}],"truncate":"END"}`,回 `rankings[].logit`。** sub-agent 沒找到託管重排端點(只讀到文件說「planned for release 10/20/2026」),我用端點命名規則試出可用,以實測為準。舊的 `llama-3_2-nv-rerankqa-1b-v2` 端點已回 410(2026-05-18 下線)。
- ❓ 免費額度:論壇說約 40 RPM、約 1,000 點數,**官方數字未能核實**;本次索引約 9.3 千段、評測約數百次重排與嵌入,都沒撞到限速。
- 授權:嵌入模型為 OpenMDW License 1.1(文件說可商用或非商用);託管服務受 NVIDIA API Trial Terms 規範。

---

## 五、怎麼用(`scripts/knowledge/hybrid_search.py`)

```bash
# 1. 金鑰:環境變數 NVIDIA_API_KEY,或 repo 根目錄 .env 一行 NVIDIA_API_KEY=nvapi-...
# 2. 建立 / 增量更新索引(新增或改過的筆記才會重算)
python scripts/knowledge/hybrid_search.py index

# 3. 查詢(預設 70/30 混合;加 --rerank 用 NIM 重排)
python scripts/knowledge/hybrid_search.py search "KV cache 為什麼佔記憶體" --rerank
python scripts/knowledge/hybrid_search.py search "RRF k=60" --mode bm25 -k 5

# 4. 評測(可換題庫、掃描權重)
python scripts/knowledge/hybrid_search.py eval --gold research/knowledge-search/gold-hard-queries.json --sweep
```

模式:`--mode bm25 | dense | hybrid | rrf`;`--w-dense 0.6` 調向量權重;`eval --no-rerank` 省 API 呼叫。腳本與 Whisper 腳本一樣放在 `scripts/` 下,依功能歸 `scripts/knowledge/`(本庫維護)。

---

## 六、建議(依本次證據)

1. **日常查詢用「混合 + 重排」**(R@1 = 1.00,約 2 秒);**批次工作(例如新筆記去重)用「混合不重排」**(R@1 = 0.96,約 0.4 秒,多半只多一個嵌入呼叫)。
2. **權重先維持 0.7,或改 0.6**:證據只支持「0.5 到 0.7 之間都好」,別花時間微調。
3. **BM25 用 bigram 即可**,jieba 沒有帶來額外好處。
4. **新增筆記後跑一次 `index`**(增量,只嵌入新 chunk)。
5. 想繼續提升可信度:擴大題庫(找真實查詢紀錄比 LLM 出題更好)、評段落級命中、試 8b 嵌入、拿掉 NIM 改用本機模型(如 bge-m3)做不外送的版本。
6. 去重用途(例如整理新影片前先查庫內有沒有同主題):`search "<影片標題>" -k 5` 看前幾名筆記,比 `grep` 找 YouTube ID 更能找到「主題相近」的舊筆記,可補強本庫「相近主題併入既有筆記」的流程。

---

## 七、應用案例

- **整理新影片前:** 看到一支講「vLLM 的 PagedAttention」的影片,先 `search "PagedAttention 為什麼省顯存" --rerank`,第一名就是本庫既有的 vLLM 筆記,直接增補不再新建。
- **模糊回憶:** 「那個說越小越好的省錢招」這種想不起名字的問法,BM25 只命中 65%,混合命中 95%,重排後 100%。
- **找精確字:** `search "RRF k=60"` 用 BM25 模式在毫秒內找到出處。
- **AI Agent 當外掛記憶:** 讓 agent 在回答前先 `search` 本庫,取前 3 篇筆記的相關段落當上下文,就是一個最小可用的個人 RAG。

---

## 相關筆記

- [[agentic-retrieval-grep-vector-hybrid-2026-deep-report]] — 外部研究對 hybrid 的證據整理
- [[ai-engineering-twenty-concepts-serving-rag-ops]] — 20 個 AI 工程概念,含 BM25、Hybrid Search、Reranking、RRF 的查證
- [[ai-engineering-five-cards-llm-rag-agents-evals-finetune]] — 「多數 RAG 問題是檢索問題」「單獨測檢索」的原則,本篇就是照做
- [[token-vs-embedding-llm-and-rag]] — Embedding 與 RAG 的基本觀念
- [[grep-vs-vector-agentic-search]] — grep 與向量檢索的取捨
- [[is-graphrag-needed-rag-variants-comparison]] — RAG 變體比較
- [[agent-memory-survey-forms-functions-dynamics]] — Agent 記憶的形式與動態

## 來源

- 本機實測與程式:`scripts/knowledge/hybrid_search.py`;題庫 `research/knowledge-search/gold-queries.json`(60 題)、`gold-hard-queries.json`(102 題);結果 `research/knowledge-search/eval-1b.md`、`eval-hard-1b.md`。
- Anthropic, Contextual Retrieval:https://www.anthropic.com/news/contextual-retrieval
- Bruch 等,An Analysis of Fusion Functions for Hybrid Retrieval:https://arxiv.org/abs/2210.11934
- Thakur 等,BEIR:https://arxiv.org/abs/2104.08663
- Cormack 等,Reciprocal Rank Fusion:https://research.google/pubs/pub36196/
- Xiao 等,C-Pack / C-MTEB:https://arxiv.org/abs/2309.07597
- BGE-M3 模型卡:https://huggingface.co/BAAI/bge-m3
- multilingual-e5-large 模型卡:https://huggingface.co/intfloat/multilingual-e5-large
- Elastic,Semantic reranker 分析:https://www.elastic.co/search-labs/blog/elastic-semantic-reranker-part-3
- NVIDIA NIM 嵌入 1B 文件:https://docs.api.nvidia.com/nim/reference/nvidia-nemotron-3_5-embed-1b
- NVIDIA NIM 嵌入 8B 文件:https://docs.api.nvidia.com/nim/reference/nvidia-nemotron-3_5-embed-8b
- NVIDIA NIM 重排文件:https://docs.api.nvidia.com/nim/reference/nvidia-nemotron-3_5-rerank-8b
- NVIDIA NeMo Retriever 重排 NIM API:https://docs.nvidia.com/nim/nemo-retriever/reranking/latest/use-the-api-openai.html
- NVIDIA 開發者論壇(免費額度說法,非官方):https://forums.developer.nvidia.com/t/is-nim-free/369368
