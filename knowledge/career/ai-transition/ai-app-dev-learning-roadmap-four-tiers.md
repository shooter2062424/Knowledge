# 轉做 AI 應用開發的學習路線:從零基礎到 40K 架構的四個階段(白白說大模型 4 支影片合併)

> 整理自 YouTube 頻道 **白白說大模型** 的四支影片(簡體中文口播)。四支講的是同一件事:**不要碰訓練大模型,走「應用層」,用工程能力把模型接進業務**。差別只在切法:一支講「零基礎怎麼起步」、一支講「後端怎麼轉」、一支講「薪資階梯四階段」、一支是 Agent 入門課開場。
>
> ⚠️ **薪資、「面試官自己都沒學過」、「今年是唯一窗口期」等說法全是講者個人經驗與判斷**,影片未附任何招聘資料或統計,本文不當成事實,見文末「核實」。

---

## 一句話總結

```mermaid
flowchart TD
    A["認知:做應用層<br/>不造輪子,只做落地"] --> B["第一階段 約 15K<br/>Python、API、串流、JSON 輸出、RAG 原型"]
    B --> C["第二階段 約 20K<br/>端到端工程、狀態節點編排、MCP 與安全"]
    C --> D["第三階段 約 30K<br/>KV 快取、混合檢索、評測、微調、容災"]
    D --> E["第四階段 40K 以上<br/>多 Agent 路由、全域記憶、統一閘道"]
    F["全程原則:邊做邊學<br/>2 至 3 週出 1.0 再迭代 2.0"] -.-> B
    F -.-> C
```

## 1. 認知:應用開發者的定位(Wf2PZN-Ep2M)

- 常見誤區:以為做 AI 要推導公式、預訓練百億參數、調度幾千張 GPU。講者說那是演算法專家的工作;應用開發者的職責是 **呼叫模型 API、接進企業業務系統、寫好提示詞**。
- 商業落地公式:**成熟模型 API + 企業既有業務系統 + 場景資料 = 可落地的商用 AI 應用**。價值在「省下真金白銀、降重複勞動」,不在炫技。
- 應用拆成四層:前端(可用可視化/無程式碼工具快速驗證)→ 後端 API 服務(含例外處理與參數驗證)→ 模型編排(chain / agent / memory)→ 儲存(關聯式 DB 加向量 DB)。

## 2. 起步與專案選擇(Wf2PZN-Ep2M)

| 步驟 | 內容 | 講者建議 |
|---|---|---|
| 工具 | Python 資料結構、切片、函式、物件導向,約半個月;外加向量 DB、中文分詞庫、log 排查、Git 與伺服器基本指令 | 不啃進階語法 |
| 模型互動 | 理解 token 切分、上下文窗口、計費;提示詞策略(角色、少樣本、分步思考) | 「心裡要有帳」 |
| 專案 | 挑**高頻通用**場景:法律合規知識庫、跨境電商多語客服 Agent、財務數據分析助手、短影音文案工作流 | 避開醫療、軍工等冷門高門檻題材 |
| 學習法 | 不要「學完 Python、深度學習、Transformer 再做專案」;先鎖定一個場景,2 至 3 週做 1.0,再 2 至 3 週迭代 2.0 | 技術三個月就換版,且有遺忘曲線 |

進階(同片):混合檢索加重排、對重複/相近問題做快取降本、私有化微調(資料工程、輕量微調、偏好對齊、評估指標)、非同步並行與串流輸出、模型降級切換、全鏈路追蹤。架構層:統一模型調度平台(複雜推理派大模型、日常撰寫派中模型、格式化派小模型)、跨系統長期記憶、權限控管、監控大屏。

求職週期(講者說法):零基礎 4 至 6 個月、交付 2 至 3 個通用專案;現職 IT(前後端、測試、PM)2 至 3 個月。履歷三要素:**業務痛點、架構設計、量化效率提升**。

## 3. 後端轉 AI 應用的技術棧分層(0gtzVKkg3L0)

講者把學習拆成五層,對後端很直觀:認知 → 模型引擎 → 工具框架 → 業務邏輯(RAG、Agent)→ 生產部署。

- **兩條節奏**:求職窗口緊就走「快軌」(理論知道大概,直撲框架與專案);工作穩定則走「慢軌」(應用加底層原理)。
- **原理只要「技術直覺」**:神經網路演進(全連接 → CNN → RNN → Transformer 注意力);反向傳播/損失函數/優化器用「對照標準答案、回頭微調權重」理解;訓練生命週期以「管培生」比喻:預訓練(讀完圖書館)→ SFT(入職集訓)→ RLHF(日常考評);另提 MoE(綜合門診只叫相關科室)、量化與蒸餾以降成本。
- **框架選型**:Python 走 LangChain(提醒網路教學多半還在講舊版 0.x,已被重構或廢棄,重心是新版與底層 LangGraph 的狀態圖,可分支、可循環糾錯、可人工確認後繼續);Java 走 Spring AI;偏高並發輕量非同步的可看字節跳動開源的 Eino(影片字幕作「挨諾」,經核實為 cloudwego/eino,Go 語言框架)。
- **RAG 工業級細節**:離線端用語意加[[agent-memory-eight-strategies-window-to-memoryos|滑動窗口]]切片、選對領域向量模型;線上端先讓模型改寫模糊問題、向量加關鍵詞(倒排)混合檢索、再用重排模型精篩。需跨文件推理(多層合規文件、數百頁審計報告)時進階到 **GraphRAG**(抽實體與關係建知識圖譜)。評測不要靠肉眼,要看**忠實度(有無幻覺)、答案相關性、上下文召回**等自動化指標。
- **Agent 本質**:以 LLM 為決策引擎的動態狀態機,四模組:大腦(LLM)、規劃、記憶(短期上下文加長期技能庫)、工具(搜尋、檔案/沙箱、後端微服務 API)。兩種節奏:**ReAct**(想、做、看、再想,靈活但每步都回模型,慢且耗 token)與 **[[seven-agent-architectures-selection-guide|Plan-and-Execute]]**(先排清單、可並行,吞吐高但難臨機應變)。再往上是 Deep Research 與多 Agent 協作(角色分工、各自上下文與權限)。
- **生產防線**:入口做輸入清洗、敏感詞與提示注入防禦;呼叫端做逾時降級、備用模型秒切、限流熔斷防帳單暴衝;出口用資料驗證工具強制輸出符合業務實體格式。
- **履歷寫法**:別寫「基於某開源框架開發知識庫問答」;講者示範句型為「引入混合檢索加多階段重排,召回準確率提升 38%;設計二級快取,P99 延遲降低 400ms」。**這兩個數字是講者的示範範例,不是實測。**

## 4. 薪資階梯四階段(iy9-ab999VA)

講者自述「連跑 15 家 AI 公司,從 15K 面到 40K」。以下檔位皆為**講者個人說法**。

| 檔位 | 核心考核 | 具體內容 |
|---|---|---|
| 約 15K | 打底與單點功能 | Python;串流輸出;嚴格 JSON 輸出;結構化提示詞(角色、少樣本);RAG 像「開卷考試」(文件切段、轉向量、入向量 DB、提問時取回 2 至 3 段一起交給模型);掛一個簡單工具 |
| 約 20K | 端到端工程 | 不要把數十條規則塞進一段超長提示詞,改成「狀態節點」像流水線控制流轉;用 **MCP** 當統一接口插座連資料庫、第三方 API、本地檔案;一旦賦予呼叫能力就要做身份驗證、輸出合規過濾、防敏感資料外洩 |
| 約 30K | 底層機理與穩定性 | KV Cache 與前綴快取(重複的系統提示詞、歷史上下文預先快取,降延遲與帳單);混合檢索(純向量漏訂單號、英文縮寫,純關鍵詞不懂口語);自動化評測基準(數百上千題覆蓋邊緣場景,每次改提示詞或微調都跑量化指標);後訓練(資料採集清洗、SFT、強化學習);動態限流、熔斷、降級、分散式鏈路追蹤、結構化日誌 |
| 40K 以上 | 多 Agent 集群治理 | 工具上百個不能全塞給模型(上下文膨脹、選擇困難、成本失控),用**智能路由與動態調度**像醫院分診台只啟用 2 至 3 個服務;跨 Agent 全域記憶(避免像辦手續一樣重講一遍);統一零信任鑑權中心與審計;可觀測性與自癒 |

「[[sales-power-negotiation-eight-scenarios-boice-celso|認知差]]」論述:講者稱多數公司的面試官原本是傳統前後端、被老闆要求接大模型而臨時拼湊,自己也沒系統學過,所以現在準備一兩個月就「降維打擊」,明年面對的是科班;並以早年移動互聯網「紅利開拓期 → 競爭 → 啃底層 → 飽和」比喻四階段。另批評「一直收藏教程、問『學了能拿 2 萬嗎』」是用過度思考逃避執行,主張**以戰帶練**。

## 5. Agent 入門課開場摘要(wTO77RICB1U)

此片是講者 Agent 系列課(自稱 580 分鐘)的第一期,內容是概念鋪陳:

- 對話式 AI(2022 至 2024)被動一問一答、無法操作外部系統、知識有截止日;Agent(2024 起)是**目標驅動 + 自主循環**。
- 演進三階段(講者劃分):2023 的 [[function-calling-mcp-a2a|Function Calling]]/外掛、2024 至 2025 的單 Agent(ReAct、長期記憶、規劃反思)、2026 的系統級 Agent(Computer Use、多 Agent、企業 ERP/CRM 落地)。
- Agent 四要素:大模型、記憶(短期/長期向量)、工具、反思循環。
- 對照比喻:菜譜 vs 管家下單買菜;導航 vs 自動駕駛;顧問只出方案 vs 員工自動撈資料庫、產生 Excel/PPT、寄信。
- 補一個觀察(需修正):影片說 Computer Use「實務上多半還是走接口而非真的操作滑鼠」,此說不精確。Anthropic 官方文件([Computer use tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool))描述的機制是:Claude 透過**截圖加滑鼠鍵盤動作**控制桌面,但這些動作以 API `tool_use` 回傳,由應用程式在沙箱內實際執行,模型本身不直接接觸桌面。影片「看畫面 token 太多所以改走接口」的成本考量屬合理推論,但未附數據。

## 6. 對照:另一種「由下而上」的路線圖(Anjana AI Engineer 2027,2026-11-08 增補)

> 使用者提供的批次素材 `new/ai-guide/` 中,Anjana「AI & Tech」(Instagram `@aiwithanju`,社群引流型素材,未見付費導購)的〈Complete AI Engineer 2027 Roadmap〉90 頁 PDF。完整整理見 [[ai-ml-engineer-learning-roadmaps-anjana]]。

| 面向 | 白白說的四階段(本文) | Anjana 的 12 個月路線 |
|---|---|---|
| 起點 | 先鎖定一個場景,2-3 週出 1.0 | 先 3 個月 Python 與數學,再傳統 ML、深度學習 |
| 到 LLM 應用的時間 | 第 1 階段(約 15K 檔)就做 RAG 原型 | 第 9-10 個月才做 RAG |
| 評估與安全 | 30K 檔才系統化(評測基準、容災) | 放在最後一類(AI 工程),但有 30-100 題評估集、提示注入、可觀測性 |
| 共同點 | 作品要量化:召回、延遲、成本 | 「專案比證書重要」「先建基準線與留出測試集」 |

**我的取捨建議**:要在 3-6 個月內求職,走本文的專案先行;要長期打底(能看懂論文、能除錯模型),用 Anjana 的順序但把 NLP/生成式 AI 提前。**不論哪條,第 8 類「AI 工程」(評估、觀測、安全、成本控制)都是本文 30K 與 40K 檔所說能力的清單化版本。**

核實小結(詳見該筆記第 5 節):Anjana 列出的 Agent 工作流五種模式與 Anthropic〈Building effective agents〉一致(已核實);其框架清單的 AutoGen 已封存(需修正);兩份素材都沒有薪資數字,本文的 15K/20K/30K/40K 仍為講者個人說法。

## 7. 增補:先做減法,重點放在 Agent 除錯(2026-12-23)

> 白白說大模型〈[普通程序员转行做 AI，到底该学什么？…](https://www.youtube.com/watch?v=iHmRszlT_WY)〉(2026-11-06,約 13.5 分;Whisper 轉錄)。說明欄導流公眾號領教程資料。提示詞、工作流、RAG 的內容與前文重疊,不重述。

- **三條路只選一條([2:21](https://www.youtube.com/watch?v=iHmRszlT_WY&t=131s)):** 放棄預訓練;微調先放著(多數中小企業不需要);主攻模型應用。
- **工作流裡不要讓模型做算術([5:18](https://www.youtube.com/watch?v=iHmRszlT_WY&t=308s)):** 財報比對應是解析 PDF → 模型抽數字 → Python 算成長率 → 模型寫風險摘要。
- **「智能體是除錯出來的」([8:54](https://www.youtube.com/watch?v=iHmRszlT_WY&t=524s)):** 例:訂機票 Agent 把日期寫成斜線分隔,介面只收八位數字;又例:查到航班就沉默,要補上主動推薦的行為要求。
- **看 trace 的四步([10:53](https://www.youtube.com/watch?v=iHmRszlT_WY&t=643s)):**

```mermaid
flowchart TD
    A["1 找出偏航的節點<br/>呼叫前想錯,或拿到結果後理解錯"] --> B["2 查當時的上下文<br/>資訊被沖淡?提示太含糊?"]
    B --> C["3 上下文沒問題<br/>任務超出模型能力?工具描述有歧義?"]
    C --> D["4 改提示詞與輸入約束,再驗"]
```

- **面試([12:30](https://www.youtube.com/watch?v=iHmRszlT_WY&t=740s)):** 用 STAR 講一個真實除錯故事(死循環或參數漂移 → 打開 trace → 定位污染節點 → 改了哪句或補了哪個欄位限制 → 成功率變化)。影片的「60% 到 95%」是範例句型,**不要照抄**。

**整理者補充:** 日期格式這類問題,只在工具說明裡寫規範仍是「請模型配合」;應同時在工具端做 schema 驗證與正規化,錯誤訊息回傳給模型重試。
**未能核實:** 「傳統研發需求縮水超過一半、AI 原生應用職缺增近九倍」「月之暗面招聘反覆強調 trace 分析」影片未附來源。
**應用案例:** 把自己專案的每個失敗案例記成一列「輸入/偏航節點/原因分類/修改/回歸題」,累積十列就是面試素材,也是評測集;trace 工具做法見 [[agent-trace-analysis-with-ai]]。

## 應用案例

- **後端工程師,現職穩定**:選「慢軌」。先半個月把 Python 補到能寫 FastAPI 級的服務,再用公司內部制度文件做一個 RAG 問答:語意切片、混合檢索、重排,加一組自動評測(忠實度、相關性、召回)。履歷寫「垂直領域問答系統,召回準確率與 P99 延遲」的量化結果(用自己的實測數字,別照抄 38% / 400ms)。
- **求職窗口只剩兩個月**:走「快軌」。只做 2 個通用專案(例如跨境客服 Agent、財務分析助手),面試能講清痛點、方案、踩坑即可;用 15K 與 20K 檔的清單自測,串流、JSON 輸出、MCP 與安全能不能講完整。
- **想從 20K 衝 30K**:先找自己專案裡最痛的一個指標(帳單或延遲),用[[vllm-pagedattention-engine-parameters-xiaobai-debug|前綴快取]]加快取層量測前後差異,再補一個評測集,面試被問「怎麼證明改版變好」就有答案。

## 核實

- 已核實:**Eino** 為 cloudwego 組織的 Go 語言 LLM/Agent 應用框架,Apache-2.0 授權,README 自述「Eino 是 Golang 的 LLM 應用開發框架」,安全回報指向 ByteDance Security,確認為字節跳動開源(<https://github.com/cloudwego/eino>,2026-11-07 讀 README 核對)。**Spring AI** 為 Spring 官方專案,提供聊天/嵌入抽象、多種向量庫與 RAG(<https://docs.spring.io/spring-ai/reference/index.html>)。LangChain / LangGraph / MCP / GraphRAG 為業界通用名詞。
- 已核實(2026-11-07 投影片畫面 [7:19] 附近):畫面寫「Python 生態 LangChain (1.0+)、LangGraph;Java 生態 Spring AI;Go 生態 Eino(字節跳動開源,構建高併發輕量級服務)」,並標「規避陳舊教學資料/廢棄 API」,與影片口述一致。
- 已核實(LangChain v1 官方文件,<https://docs.langchain.com/oss/python/releases/langchain-v1>):v1 以 `create_agent` 作為建立 agent 的標準入口,取代 `langgraph.prebuilt.create_react_agent`;舊有 legacy chains、retrievers、indexing API、hub 等移到 `langchain-classic`,需改 import。影片「舊教學已被重構或廢棄」大方向正確,但文件並未說明確切發布日期與補丁版號。
- 字幕還原補充:影片 [6:46] 的「Long Graph」= LangGraph(投影片同畫面可見)。
- 字幕還原:「Lantian」= LangChain、「挨諾」= Eino(2026-11-07 以影片畫面截圖確認:投影片寫 LangChain 1.0+ 與 Eino);「DeFi」= Dify(編排平台)、「GVM」= JVM(使用者 2026-11-07 聽原片確認)。
- 未能核實(皆為講者個人說法):各檔位薪資(15K / 20K / 30K / 40K、年薪 50 萬)、「同級別薪資拉開 30% 到 50%」、「15 家公司面試」、面試官普遍沒系統學過、今年是唯一窗口、履歷範例的 38% 與 400ms、Agent 市場規模(「2025 年 113 億美元、年增 122%、2026 年 187 億、國內 310 億、超 40% 中大型企業上線」)。影片 [6:32] 附近的投影片確實印有這些數字,但**投影片與口播均未附來源**,仍未能核實。
- 講者口誤:wTO77 片中原話「CyberTrack/Cybertruck 沒有方向盤、已在美國落地」,無方向盤的是 Cybercab(使用者 2026-11-07 確認改寫為 Cybercab;是否已量產落地未核);「Codex 與 ChatGPT 合併」「豆包手機」未核實。

## 延伸閱讀與深度補充(2026-11-07 核實增補)

以下只列實際讀過內容的一手來源,並標明與影片說法的差異。

1. **Eino(影片 [7:19],框架選型)**:README 指出它是 Go 語言框架,核心模組包括 Components(ChatModel、Tool、Retriever 等可替換元件)、`adk`(Agent Development Kit:工具型 agent、多 agent、interrupt/resume 人工介入)、`compose`(圖與工作流編排)。影片只說「高併發、輕量級一步調用趁手」,未提到 Go 生態與 Python 的取捨;若面試的是 Go 團隊,這是影片沒講的關鍵。來源:<https://github.com/cloudwego/eino>
2. **LangChain v1 與 LangGraph(影片 [6:46])**:v1 的 agent 入口是 `create_agent`,底層建立在 LangGraph 上,提供持久化、串流、人工核准與 time travel;LangGraph 不必直接學也能用到這些功能。影片說「要學底層 LangGraph 狀態圖」,與官方定位大致相符,但實務上可先用 `create_agent`。來源:<https://docs.langchain.com/oss/python/releases/langchain-v1>
3. **Computer Use(影片 [5:35]、[6:10])**:見第 5 節的修正。官方機制是截圖 + 滑鼠鍵盤動作由 API 回傳、應用程式執行,並建議在最小權限的專用 VM 或容器中執行,重大動作需人工確認。來源:<https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool>
4. **混合檢索與重排(影片 [11:38]、投影片 [11:38] 附近為「關鍵詞 + 向量 → Rerank → 高精度相關性召回」流程圖)**:學術證據支持「BM25 + 向量 + 融合」有助召回,例如 *The Chronicles of RAG*(arXiv 2401.07883)表中自訂混合方案 recall@5 為 0.943,標準混合為 0.879;但增益依資料集而異,RRF 在某電商資料集僅約 +1.7% NDCG。重排的效益在我們讀到的資料中**最不確定**:一篇 2024 年實測指出加入 cross-encoder 重排平均約 -0.05% 準確率,與影片「重排再精篩」的說法不一定一致。結論:混合檢索值得做,重排要用自家語料實測再決定。來源:<https://arxiv.org/pdf/2401.07883>、<https://jaekang.quarto.pub/jaekangai-quarto/posts/2411_rerank_rag/2024-11-23-rerank-rag.html>(二手實測,未能核實原始數字)
5. **KV Cache 與前綴快取(影片 [9:35]、投影片 [9:35] 附近為 KV Cache / Prefix Cache 三層架構圖)**:以 vLLM 為例,自動前綴快取是以 **完整 KV block** 為單位做雜湊(預設 sha256),只有「前綴相同」的請求能重用;官方文件也說增益會隨「生成時間佔比高」或「請求無共同前綴」而縮小。因此影片「響應速度翻倍、帳單大幅下降」屬情境性說法,要靠自家流量量測。來源:<https://docs.vllm.ai/en/latest/features/automatic_prefix_caching/>、<https://docs.vllm.ai/en/latest/design/prefix_caching.html>
6. **Spring AI RAG(影片 [7:03])**:Spring AI 1.x 文件以 Advisor API 實作 RAG,`QuestionAnswerAdvisor` 為最簡路徑(每次問題做相似度搜尋後注入),進階流程用 `RetrievalAugmentationAdvisor`;官方頁面提示最新穩定版為 2.0。來源:<https://docs.spring.io/spring-ai/reference/1.0/api/retrieval-augmented-generation.html>(版本路徑以官方為準)

## 補充:同主題的動手專案路線(2026-11-08 增補,Anjana「AI & Tech」素材批次 `new/ai-guide/`)

- 作者 Anjana(@aiwithanju,社群引流型素材)另有一份 24 週的 AI 工程路線(Python/API → MCP → LangGraph 代理 → 評測 → 安全 RAG → 稽核 → LoRA 微調 → 知識圖譜),與本文第二、三階段(MCP、評測、微調)高度重疊,並附 7 個可跑的小專案原始碼。
- 我已讀完原始碼並實跑,逐項列出缺陷(評測閘門壓線、正規式護欄可繞過、稽核日誌防不了截斷、LoRA 參數量標示差一倍等),見 [[ai-engineering-seven-projects-source-review]]。
- 這份路線的 24 週時程是作者個人建議、無實證數據。

## 業配與推廣揭露(未納入)

- iy9-ab999VA 片中:提供學習資料,需三連加留言「AI」領取,**未納入**。
- wTO77RICB1U:標題與口播有「附全套資料,敲 222 領取」「評論區留言『學習』打包」,講者稱免費;資料內容未納入。
- 0gtzVKkg3L0、Wf2PZN-Ep2M 無明顯業配。

## 相關筆記

- [[agent-project-resume-enterprise-grade]]:同頻道講履歷專案分水嶺
- [[production-agent-engineer-skills-2026]]
- [[over-30-developer-ai-career-switch-directions]]
- [[fde-and-ordinary-people-ai-entry-guide]]
- [[ai-ml-engineer-learning-roadmaps-anjana]]:Anjana 的 AI / ML 工程師路線圖整理(2026-11-08)

## 來源

- 白白說大模型〈從0到1打通 AI 應用開發:零基礎小白的系統化學習路線與企業級落地指南〉(2026-09-04):https://www.youtube.com/watch?v=Wf2PZN-Ep2M
- 白白說大模型〈後端轉AI應用開發學習路線:從基礎理論、框架選型到RAG與Agent生產級〉(2026-09-29):https://www.youtube.com/watch?v=0gtzVKkg3L0
- 白白說大模型〈AI應用開發:從入行到高薪的4個階段〉(2026-10-24):https://www.youtube.com/watch?v=iy9-ab999VA
- 白白說大模型〈2026十一月最新Agent零基礎教程(第一期:AI Agent入門介紹)〉(2026-10-27):https://www.youtube.com/watch?v=wTO77RICB1U
- 白白說大模型〈普通程序员转行做 AI，到底该学什么？〉(2026-11-06):https://www.youtube.com/watch?v=iHmRszlT_WY(第 7 節)
- 使用者提供的本機素材批次 `new/ai-guide/`(2026-11-07 收件),檔案:`Complete_AI_Engineer_2027_Roadmap.pdf`(作者 Anjana「AI & Tech」,Instagram:https://www.instagram.com/aiwithanju/ ,社群引流型素材)
- Eino:https://github.com/cloudwego/eino
- Spring AI:https://docs.spring.io/spring-ai/reference/index.html
- 以上四片皆無官方字幕,逐字稿以 CPU 版 Whisper 轉錄,可能有同音字誤差(簡繁混雜)。
