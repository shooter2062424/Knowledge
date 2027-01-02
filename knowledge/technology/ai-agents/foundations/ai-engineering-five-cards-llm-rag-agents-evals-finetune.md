# AI Engineering 五頁速查卡:LLM、RAG、Agent、Evals、微調與推論成本

**主題分類:** 科技 / AI Agent — 基礎觀念
**來源:** 使用者貼來的 5 張繁中圖卡截圖,每頁標題都是「AI Engineering 在 ___ 上」,頁尾「AI Engineering,共五頁」(1/5 LLMs、2/5 RAG、3/5 agents、4/5 Evals、5/5 微調與推論)。**圖上沒有作者署名、沒有網址、沒有日期**,我也沒找到原貼文。
**整理日期:** 2026-12-01
**性質:** 圖卡是條列式速查,**沒有推廣或導流字樣**(我只看到這 5 頁)。內容都是工程通識,我挑出可查證的數字與主張去讀一手來源,標已核實 / 需修正 / 未能核實。

> 📎 與本庫 [[ai-engineering-twenty-concepts-serving-rag-ops]](Anjana 的 20 個概念)主題重疊。那篇以**單點概念**切(Tokenization、MoE、Speculative Decoding 等),這份以**五個工作面**切,多出的是:**先提示、再 RAG、最後才微調的順序**、LoRA 與量化的成本、Evals 工作流、Agent 錯誤累積。重疊的概念(KV cache、Hybrid search、Prompt injection)這裡只講結論並連過去。

---

## TL;DR

- **修正模型行為的順序:Prompting → RAG → 微調。** 前一步不夠才走下一步。缺知識用 RAG,微調是改風格、格式、窄能力,不是灌事實。
- **成本主要在推論。** 量化、批次處理、prompt caching、小模型接簡單請求、縮短 prompt 與回答,是先控成本的手段。
- **RAG 的問題多半是檢索問題。** 先單獨測「正確的 chunk 有沒有排在前幾名」。
- **沒有 eval,每次修改都是猜。** 從幾十個真實失敗案例起步,能用程式評分的就用程式。
- **Agent 小錯誤會累積:** 單步 95%,連 10 步只剩約 60%(✅ 0.95¹⁰ = 59.9%)。
- ⚠️ 需補充:量化「更快」要看硬體 kernel;「prompt caching 更便宜」有寫入加價;「任一請求能先放小模型」要有路由與評測才安全(各處詳述)。

---

## 一、修正模型的三段順序(第 5 頁)

```mermaid
flowchart LR
    A["1. Prompting<br/>最快、最便宜,先嘗試"] -->|"前一步不足才往下"| B["2. RAG<br/>補充知識"]
    B -->|"前一步不足才往下"| C["3. 微調 Fine-tuning<br/>改變模型的行為"]
```

![原圖:先提示、再 RAG、最後才微調](assets/ai-engineering-five-cards-llm-rag-agents-evals-finetune/prompt-rag-finetune-order.jpg)

*原圖出處:圖卡第 5/5 頁(裁出流程圖)。重點:橘色是第一步,圖註「只有在前一步不足時,才往下一步」,上方 Mermaid 是我重畫的同義版。*

| 步驟 | 什麼時候用 | 圖卡的說法 | 我的補充 |
|---|---|---|---|
| Prompting | 先試,最快最便宜 | 更好的 prompt 是最快、最便宜的修正方式 | 有 eval 才知道「更好」,見第四節 |
| RAG | 模型缺乏知識 | 微調不是新增事實的好方法 | 知識會更新、要引用出處時 RAG 更合適 |
| 微調 | 需要新風格、格式,或特定且狹窄的能力 | 可用大模型答案訓練較小模型,以更低成本完成相同工作 | 這就是「蒸餾」的做法,但要留 eval 驗證品質沒掉 |

**聊天模型三階段(同頁):** 預訓練(預測下一個 token)→ 指令微調(從對話範例學遵循指令)→ 偏好調整(RLHF 或 DPO,學人們更偏好的回答)。每一階段資料量都遠少於前一階段。
- ✅ 已核實:InstructGPT 論文(arXiv 2203.02155)流程就是先用標註員示範做監督微調,再用模型輸出的排名資料做人類回饋強化學習;DPO(arXiv 2305.18290)是不必另訓獎勵模型與強化學習的替代做法,摘要稱 RLHF「複雜且常不穩定」。
- ❓ 「資料量一階段比一階段少」是通常情形,我沒有逐一查各模型的實際資料量。

**LoRA(同頁):** 完整微調更新所有權重(數十億參數);LoRA 凍結原權重,只訓練小型附加矩陣(adapter);所需記憶體少很多,一個基礎模型可以支援多個 LoRA。
- ✅ 已核實:LoRA 論文(arXiv 2106.09685)摘要寫「freezes the pre-trained model weights and injects trainable rank decomposition matrices into each layer」,並以 GPT-3 175B 為例指出各自部署完整微調版本成本過高。完整推導見本庫 [[lora-fine-tuning-explained]]。

---

## 二、LLM 基礎(第 1 頁)

| 主題 | 圖卡的說法 | 查證與補充 |
|---|---|---|
| Token | 約 1,000 個詞 ≈ 1,300 個 token;價格、速度、限制都以 token 計 | ⚠️ 約略:英文常見換算是 1 個 token 約 ¾ 個英文詞,1,000 詞 ≈ 1,333 token(算術一致)。**不同 tokenizer、不同語言差很多**,中文通常是另一個比例,別直接套 |
| Transformer | Google 2017 年提出;attention 讓每個 token 看所有其他 token;配對計算量隨輸入長度平方成長 | ✅ arXiv 1706.03762 摘要:Transformer 完全以 attention 為基礎,不用遞迴或卷積;2017-06 提出。平方成長是標準 self-attention 的特性,各種稀疏或線性 attention 變體不在此限 |
| Sampling | Temperature 控制隨機程度;低 temperature 適合事實、程式碼與資料,高則適合創意與寫作;相同 prompt 也可能得到不同回答 | ⚠️ 補充:temperature 設 0 也不保證每次完全相同(平行運算與浮點誤差等),要重現結果得另外固定 seed 或接受些微差異;這點我沒有逐家查文件,屬通行經驗 |
| Context window | 工作記憶;模型呼叫之間不會記住內容;較長 context 更貴、更慢,中間的細節容易被忽略 | ✅ 「中間容易被忽略」:Lost in the Middle(arXiv 2307.03172)發現相關資訊在開頭或結尾時表現最好,放中間時顯著下降 |
| KV cache | 保存之前 token 的 attention 資料,不必每個 token 重算;所以第一個 token 最慢,之後快;快取隨 context 增大而佔更多 GPU 記憶體 | 一致。細節見 [[kv-cache]] |
| 幻覺 | LLM 產生「可能的文字」而非驗證過的事實;prompt 中提供事實、要求結構化輸出、允許說「我不知道」 | 方向正確;配合第四節的評測才算有效 |

圖卡範例:在輸入「The sky is」之後,可能的下一個 token:blue 62%、clear 15%、dark 9%、cloudy 6%、falling 1%(圖註:較低 temperature 下幾乎總是選 blue)。✅ 這五個加起來是 93%,剩下 7% 是其他 token,和「這是示意」的說法一致;**數字是示意,不是任何模型的實測**。

![原圖:輸入 The sky is 後的下一個 token 機率](assets/ai-engineering-five-cards-llm-rag-agents-evals-finetune/sampling-next-token.jpg)

*原圖出處:圖卡第 1/5 頁(裁出長條圖)。重點:低 temperature 幾乎總選 blue,高 temperature 才會選到 clear、dark 等其他選項。*

---

## 三、RAG(第 2 頁)

```mermaid
flowchart LR
    subgraph IDX["1. 建立索引(一次性)"]
        D["文件"] --> C["切分 chunks"] --> E["產生向量 embeddings"] --> V["向量資料庫"]
    end
    subgraph ASK["2. 回答問題(每次提問)"]
        Q["問題"] --> S["在向量資料庫中搜尋"] --> R["取得相關片段 + 問題"] --> L["LLM 生成答案"]
    end
    V -.-> S
```

![原圖:RAG 建立索引與回答問題兩條流程](assets/ai-engineering-five-cards-llm-rag-agents-evals-finetune/rag-index-and-query-flow.jpg)

*原圖出處:圖卡第 2/5 頁(裁出兩條流程)。重點:索引一次性做,回答問題每次提問都跑;橘色是兩條線各自的終點(向量資料庫、LLM 生成答案)。*

- **Embedding:** 文字轉成向量(數百到上千個數字);語意相近則向量靠近。例:「Reset my password」與「I can't log in」沒有共同字詞,向量仍很接近。細節見 [[token-vs-embedding-llm-and-rag]]。
- **向量資料庫用近似最近鄰(ANN)加速:** 逐一比對數百萬向量太慢,ANN 索引(如 HNSW)用極少的準確度換巨大的速度。✅ HNSW 論文(arXiv 1603.09320)摘要:多層近似圖結構、以指數衰減機率決定元素最高層、用於近似 K 近鄰搜尋。
- **Chunking 是成敗關鍵:** 切太大語意模糊、切太小失去上下文;建議在自然邊界(標題、段落)切並保留少量重疊;每個 chunk 存來源資訊以便引用。
- **搜尋兩種方式再重新排序:** 向量搜尋找語意、但可能錯過產品代碼;關鍵字搜尋(BM25)找精確字詞、同義詞弱;**混合搜尋**兩者並用,再由 reranker 把最好的排前面。
- **多數 RAG 問題是檢索問題:** 找不到正確 chunk,模型就無法使用;**單獨測檢索**:對真實問題,正確 chunk 是否在前幾名?

這頁幾乎都是通行工程做法;混合搜尋的一手依據(RRF,k = 60)與 BM25、Reranking 等已在 [[ai-engineering-twenty-concepts-serving-rag-ops]] 讀過論文核實,這裡不重複。

---

## 四、Evals(第 4 頁)

```mermaid
flowchart LR
    A["變更<br/>prompt、模型或資料"] --> B["執行評測集<br/>使用真實案例"] --> C["計分<br/>程式檢查 + 人工判斷"] --> D{"比上一版更好?"}
    D -->|"是"| E["發佈"]
    D -->|"否"| F["修正"]
```

![原圖:Evals 迭代流程](assets/ai-engineering-five-cards-llm-rag-agents-evals-finetune/eval-loop.jpg)

*原圖出處:圖卡第 4/5 頁(裁出流程圖)。重點:每次變更都要跑評測集,比上一版更好才發佈,否則修正。*

- **Eval = 一組輸入 + 一套判斷好壞的方法。** 每次修改 prompt、模型或資料都跑,沒有 eval 就只是猜。
- **從真實失敗建評測集:** 幾十個真實案例起步,不是成千上萬個捏造的;正式環境看到的每個失敗都加進去;涵蓋邊界情況(空輸入、其他語言、特殊或刁鑽請求)。
- **能用程式評分的就用程式:** JSON 是否有效、數值是否正確、測試是否通過、回覆是否能解析、每個引用是否指向真實來源。
- **開放式項目用模型當評審(judge):** 依評分準則;模型通常更擅長在兩個答案中挑較好的,而不是為單一答案打分;要和人工評分對照,因為模型也有偏見,例如偏好較長答案。
  - ✅ 已核實:MT-Bench 論文(arXiv 2306.05685)摘要明列 LLM 評審的**位置偏見、冗長偏見、自我偏好偏見**與推理能力限制,並驗證強模型評審與人類偏好有一致性。「兩兩比較比單一打分穩」是常見做法,摘要沒有直接這樣寫,標 ❓。
- **RAG 的評估分兩部分:** 檢索(是否取回正確 chunks)與生成(答案是否依據這些 chunks 且確實回答了問題)。
- **上線後持續評估:** 記錄每次呼叫的輸入、輸出、成本與延遲;收集使用者回饋(按讚 / 倒讚、編輯、重試);設置守門機制(guardrails)即時檢查輸入輸出並在出錯時阻擋或重試。

相關的 harness / LLMOps 評測流程見 [[agent-harness-loop-llmops-eval-explained]]。

---

## 五、Agent(第 3 頁)

```mermaid
flowchart LR
    G["目標"] --> L["LLM 決定下一個動作"]
    L -->|"tool call"| T["執行工具<br/>搜尋、程式碼、API"]
    T --> R["結果"]
    R -->|"結果回饋"| L
    T -->|"達成目標"| Z["完成"]
```

![原圖:Agent 迴圈](assets/ai-engineering-five-cards-llm-rag-agents-evals-finetune/agent-loop.jpg)

*原圖出處:圖卡第 3/5 頁(裁出流程圖)。重點:LLM 決定動作 → tool call → 執行工具 → 結果回饋,直到達成目標。*

- **Agent 是在迴圈中運作的模型:** 聊天機器人回答一次,agent 為達成目標經過多個步驟;每步選動作、執行工具、取得結果,重複到達成目標或觸發限制。
- **Tools:** 模型可請求使用的函式,有名稱、描述、結構化輸入(通常 JSON);模型透過 tool call 呼叫,**你的程式執行工具並回傳結果**。**MCP** 是開放標準,把各種工具接入模型。(✅ 一手說明見 [[ai-engineering-twenty-concepts-serving-rag-ops]] 查證表與 [[function-calling-mcp-a2a]])
- **計畫與記憶:** 大任務先拆小步驟;短期記憶 = context window;長期記憶放外部(筆記或資料庫)。
- **小錯誤會累積:** 每步成功率 95%,連續 10 步總成功率約 60%。✅ 0.95¹⁰ = 0.5987。**前提是各步獨立**,實際上前面的錯會影響後面,可能更糟或因重試而更好。對策:任務步驟保持短、步驟間檢查結果、允許重試;幾個描述清楚的工具勝過許多容易混淆的工具。
- **不是所有情境都需要 agent:** 步驟始終相同,固定 workflow 更便宜更穩定;路徑無法事先規劃時再用 agent。
- **Prompt injection 是最大的風險:** 網頁、電子郵件、檔案可能藏「忽略你的規則」之類的指令;最小權限、高風險動作先確認。✅ OWASP LLM01 已在 [[ai-engineering-twenty-concepts-serving-rag-ops]] 讀過原文核實(圖卡說「LLM 應用的首要風險之一」,與 OWASP 把它列為 LLM01 一致)。

---

## 六、推論成本與微調之外的省錢手段(第 5 頁後半)

| 手段 | 圖卡的說法 | 查證與補充 |
|---|---|---|
| 量化 | 用更少位元(8 位元或 4 位元)存權重:更省記憶體、更快 | ⚠️ 省記憶體必然成立;「更快」取決於硬體與 kernel 是否支援低精度運算,且可能損失精度,要用 eval 驗證。❓ 我沒有另讀量化論文或各框架的實測 |
| 批次處理 | 多個請求一起執行,GPU 持續保持高利用率 | 與本庫 20 概念筆記的 Continuous Batching(Orca 論文已核實)一致 |
| 兩個關鍵指標 | 首個 token 的時間(TTFT)與之後輸出速度(TPS) | 定義正確;TTFT 與 prefill 有關、TPS 與逐 token 生成有關 |
| 吞吐量 vs 延遲 | 較高吞吐量通常會增加單一請求延遲,需依情境取捨 | 一致:批次越大 GPU 越滿、單一請求等得越久 |
| Prompt caching | 重複使用 prompt 中長且固定的開頭:更便宜、也更快 | ✅ 已核實 Anthropic 官方文件:prompt caching 讓 API 從特定前綴恢復,「顯著降低重複任務的處理時間與成本」;**快取讀取是基本輸入價的 0.1 倍,但 5 分鐘快取寫入是 1.25 倍、1 小時是 2 倍**,預設存活 5 分鐘;涵蓋 tools、system、messages 的完整前綴。OpenAI 文件則說支援的模型預設啟用。⚠️ 圖卡沒提「寫入加價」與「要整段前綴一致才命中」,把會變的內容放前面會讓快取全失效 |
| 簡單交小模型 | 簡單請求給小模型、複雜任務給大模型 | 概念正確;需要路由規則與 eval,否則誤判會讓品質悄悄下降 |
| 縮短 prompt 與回答 | 直接降成本,因為費用通常以 token 計 | ✅ 一致;見 [[ai-compute-token-economics]] |
| 串流輸出 | 使用者可立即看到回應 | 改善的是體感延遲,總生成時間不變 |

---

## 七、應用案例

**公司客服問答機器人上線流程(把五頁串起來):**
1. 先在 prompt 寫清楚角色與格式,跑 30 個真實客訴當 eval(第四節、第一節順序)。
2. 答案常缺最新退貨政策 → 加 RAG:文件按標題切、保留重疊、存來源網址;用 20 個真實問題單獨測「正確 chunk 是否在前 5 名」(第三節)。
3. 產品代碼搜不到 → 加 BM25 做混合搜尋再 rerank。
4. 回答語氣不統一、輸出格式常破 → 這才考慮用 LoRA 微調語氣與格式(第一節),不拿它灌政策內容。
5. 帳單太高 → 長固定前綴開 prompt caching、簡單問題路由小模型、限制回答長度(第六節),每次調整都重跑 eval。
6. 要讓機器人能查訂單 → 做成 agent:兩三個描述清楚的工具、每步檢查、只給唯讀權限,退款這類高風險動作交人確認(第五節)。

**單步 95% 的算術:** 10 步 0.95¹⁰ ≈ 59.9%;若把步驟縮到 5 步,0.95⁵ ≈ 77.4%。這就是「步驟保持短」的量化理由。

---

## 相關筆記

- [[ai-engineering-twenty-concepts-serving-rag-ops]] — 同主題:20 個 AI 工程概念(Speculative Decoding、RRF、Circuit Breaker 等已查證),本篇與之互補
- [[lora-fine-tuning-explained]] — LoRA 為什麼省顯存、A·B 兩個小矩陣怎麼訓練
- [[kv-cache]] — KV cache 原理與記憶體成長
- [[agent-harness-loop-llmops-eval-explained]] — Agent 迴圈與 LLMOps 評測
- [[function-calling-mcp-a2a]] — Tool call 與 MCP 的運作
- [[ai-compute-token-economics]] — token 計價與算力成本
- [[hybrid-search-nim-embedding-bm25-rerank-knowledge-base-eval]] — 本庫實測:BM25 + NIM 向量(70/30)+ 重排,困難題庫 R@1 0.96 → 1.00
- [[yaha-rag-agent-finetuning-beginner-course-20270101]] — 入門課版本:提示詞、RAG、微調的順序與幻覺防線,附數字查證


## 來源

- 使用者在對話中提供的 5 張圖卡截圖(2026-12-01;本文 5 張配圖為其中流程圖與長條圖的裁切壓縮版),標題「AI Engineering 在 LLMs / RAG / agents / Evals / 微調與推論上」,共五頁;無署名、無網址、無日期。
- Vaswani 等,Attention Is All You Need:https://arxiv.org/abs/1706.03762
- Ouyang 等,Training language models to follow instructions with human feedback:https://arxiv.org/abs/2203.02155
- Rafailov 等,Direct Preference Optimization:https://arxiv.org/abs/2305.18290
- Hu 等,LoRA:https://arxiv.org/abs/2106.09685
- Liu 等,Lost in the Middle:https://arxiv.org/abs/2307.03172
- Malkov、Yashunin,HNSW:https://arxiv.org/abs/1603.09320
- Zheng 等,Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena:https://arxiv.org/abs/2306.05685
- Anthropic,Prompt caching 文件:https://platform.claude.com/docs/en/build-with-claude/prompt-caching
- OpenAI,Prompt caching 指南:https://platform.openai.com/docs/guides/prompt-caching
- 算術:0.95¹⁰ = 0.5987、1,000 ÷ 0.75 = 1,333,本機 Python 重算。
