# 到底需不需要 GraphRAG?9 種 RAG 方案實測對照 + 脈絡優化省 19–53% token

> 整理自論文〈Is GraphRAG Needed? From Basic RAG to Graph-/Agentic Solutions with Context Optimization〉(Long Chen 等,**AWS Generative AI Innovation Center** + Cisco,2026-06-24,arXiv:2606.25656)。當 GraphRAG、Agentic RAG 這些進階變體紛紛出現,實務最大的問題是:**到底什麼時候該用、怎麼用?值不值得?** 這篇在「半結構化知識庫(文字 + 關係圖)」上,實作 **9 種標準化 RAG 方案**做 head-to-head 比較,並提出一套**脈絡工程(context engineering)** 方法把 token 砍 **19–53%**,還揭露一個對「怎麼評估 RAG」很關鍵的現象:**檢索–生成落差(retrieval-generation gap)**。
>
> 一句話結論先講:**「需不需要 GraphRAG」沒有絕對答案——簡單的 RAG(把 1-hop 關係併進文件)常常就打贏精心設計的 GraphRAG;而「給最少工具、讓 agent 自己想」的自主 Agentic RAG 在多數指標最好(Hit@1 仍是 S2 較高)。**

---

## 一句話總結

```mermaid
flowchart TD
    Q["半結構化知識庫<br/>(文字 + 實體關係圖)"] --> R["Regular RAG<br/>S1 純文件 / S2 文件+1-hop 關係"]
    Q --> G["GraphRAG<br/>S3 純 KG / S4 算出來的 KG / S5 向量+預定義 KG"]
    Q --> A["Modular & Agentic<br/>S6 固定流程 / S7 元件當工具 / S8 極簡工具自主 / S9 +KG 工具"]
    R --> W1["S2(簡單)= 基本 RAG 最佳<br/>還勝過 S5 GraphRAG"]
    G --> W2["純 KG(S3)慘敗;<br/>算出來的 KG(S4)品質差會扯後腿"]
    A --> W3["S8 極簡工具自主 agent<br/>= Hit@5、R@20、MRR 最高"]
```

- **資料集**:STaRK-Prime(精準醫療,12.9 萬實體、810 萬關係,來自 PrimeKG)。**核心 LLM**:Claude 3.7 Sonnet。
- **關鍵差異**:評估的是**端到端生成品質**——看 LLM 最終「挑出來回答用的實體 ID」對不對(Hit@1/5、R@20、MRR),**而非原始檢索排名**。這個設計直接導出後面的「檢索–生成落差」。

---

## 1. 九種方案(三大類)

### Regular RAG
- **S1**:只索引實體描述文件,向量相似度檢索 → LLM 生成答案 + 實體 ID。最常見、但缺關係脈絡。
- **S2**:每份文件**附上 1-hop 鄰居、按關係類型分組**後再索引。**不做圖搜尋就把關係帶進來**,只是局限 1-hop。

### GraphRAG
- **S3**:**只用預定義知識圖譜**(LLM 抽實體 → k-hop 子圖 → 三元組序列化 → 生成)。完全不用文字描述。
- **S4**:**從文件自動算出 KG**(NER + 關係抽取 + 實體消解)+ 向量檢索混合。
- **S5**:**向量檢索 + 預定義 KG 遍歷**的混合(文件找候選實體 → 對每個實體做 h-hop 子圖 → 文件 + 子圖一起餵 LLM)。

### Modular & Agentic
- **S6**:**固定流程的 Modular RAG**(查詢改寫 → 向量檢索 → 重排 → 生成),確定性 baseline。
- **S7**:把 S6 的模組(查詢改寫器、檢索器、重排器)**變成 agent 的工具**,由 agent 自主決定怎麼用。
- **S8**:**只給一個檢索工具**的自主 agent——改寫/重排/挑實體全靠 agent 在 prompt 指引下**自己內化**。
- **S9**:S8 **再加一個 KG 檢索工具**(同 S3/S5 那個)。

---

## 2. 實測結果:幾個反直覺的發現

| 類別 | 最佳方案 | Hit@1 | MRR | 關鍵發現 |
|---|---|---|---|---|
| Regular | **S2**(文件+1-hop 關係) | **0.6972** | **0.7531** | 基本 RAG 最佳,**還勝過 S5 GraphRAG** |
| GraphRAG | S5(向量+預定義 KG) | 0.6514 | 0.7072 | GraphRAG 內最佳但**仍輸 S2** |
| Modular/Agentic | **S8**(極簡工具自主 agent) | **0.6881** | **0.7549** | Hit@5 / R@20 / MRR 最高;**Hit@1 略低於 S2** |

- **「簡單把 1-hop 關係併進文件」打贏精緻 GraphRAG(S2 > S5)**:論文推測的原因之一是 S5 的子圖用**三元組格式**容易很長,LLM 可能落入「lost in the middle」;S2 把 1-hop 按關係類型分組、更精簡。(論文同時列出超參數、子圖表示法等其他可能因素,並未單獨實驗驗證這個解釋。)**精緻 ≠ 更好。**
- **純圖搜尋(S3)慘敗**(Hit@1 0.1376):沒有語意資訊、只靠圖遍歷不行。
- **自動算出來的 KG(S4)會扯後腿**:品質難比預定義 KG,低品質 KG 甚至讓表現**比 S1 還差**。
- **agent 自主性的價值**:S7(元件當工具)> S6(固定流程);而 **S8(只給檢索工具、其餘自己想)多數指標最好**(Hit@1 0.6881,低於 S2 的 0.6972)——顯示強模型能**內化複雜檢索推理**,不需預先特化的工具。**但 S9 加了 KG 工具或開 thinking 反而沒幫助。**
- **但 agent 會撞上下文牆**:trace 顯示幾次檢索後,**累積的對話歷史反覆觸發 context window overflow**,逼 agent 越搜越窄、最後回不完整 → 這正是下面脈絡優化要解的。

---

## 3. 脈絡優化:省 19–53% token(本文最實用的貢獻)

問題根源有二:① 三元組格式在「兩實體間多個關係」時**重複實體名**;② Strands Agents 這類框架**把整段 session 歷史塞進每次 LLM 呼叫**,多步後重疊子圖、重複文件不斷累積。對策是「三重去重 + 批次檢索」:

```mermaid
flowchart LR
    O1["① 關係分組圖表示<br/>entity1 -(rel1|rel2|rel3)- entity2<br/>O(n) → O(1)"] --> SAVE["token 下降"]
    O2["② 圖檢索去重<br/>全程維護單一統一子圖<br/>實體/關係級去重 → 次線性成長"] --> SAVE
    O3["③ 文件去重<br/>content hash 砍重複文件/chunk"] --> SAVE
    O4["④ 批次檢索(ReAct+ReWOO)<br/>一次發多個互補子查詢<br/>減少 LLM round-trip"] --> SAVE
```

1. **關係分組圖表示**:三元組 → `entity1 -(rel1|rel2|rel3)- entity2`,n 個關係的 token 從 O(n) 降到 O(1)。
2. **圖檢索去重**:整個 agent session 維護**單一統一子圖**,新檢索做實體級+關係級去重 → 脈絡**次線性成長**。
3. **文件檢索去重**:用 content hash 在加進記憶前砍掉重複文件/chunk。
4. **批次 agentic 檢索(混合 ReAct + ReWOO)**:不再「一次工具呼叫一個查詢」(ReAct 預設),而是**一次擬多個互補子查詢、批次執行**(演算法 1)→ 減少 LLM 往返次數(每次往返都要重送整段歷史)。

**效果(2026-11-07 核實:論文 Table 2,單次實驗、無變異數)**:

| 方案 | 節省 token | 精度變化(Hit@1 vs 基線) |
|---|---|---|
| S5-Opt,100 paths / 5 subgraphs | **−53%**(49.1K → 23.0K) | 0.6422 → 0.6330,**相當** |
| S5-Opt,500 paths / 20 subgraphs | **+11%**(反而變多) | 0.6055,**下降** |
| S8-Opt(四種設定全部) | −7.2% ~ −19%,另有 +21% 的設定 | 全部**下降**(最差 nonredundant + batch 0.5413) |
| S9-Opt,KG 100 / 500 paths 非批次 | −24% / −42% | 0.6240 / 0.6420,**Hit@5、R@20、MRR 皆升** |
| S9-Opt,batch 兩種 | −43% / −48% | 0.5321 / 0.5229,**下降** |

所以「節省 19–53%」是摘要的大方向,**不是保證**:節省幅度與精度要分開看,**批次檢索在 S8、S9 都會傷精度**,不能預設「省 token 又更準」。另一面:S8-Opt 的 nonredundant + batch 設定達**最高檢索覆蓋率 RoR 94.4%**,生成端 Hit@1 卻掉到 0.5413——正是 §4 的「檢索–生成落差」實例。**省下的 token 還能再投資去擴大檢索**,但論文自己的數據顯示,擴大不必然換來更好答案。

---

## 4. 檢索–生成落差:擴大檢索≠答案更好(對評估 RAG 的重要警示)

把省下的 token 拿去擴大檢索後,作者發現**生成品質的提升遠低於預期**。深挖 S5-Opt(500 paths、20 子圖):**檢索覆蓋率 83.5%,但 LLM 實際抽出的只有 47.9%**。為什麼 LLM「看到了卻沒用」?

| 因素 | 證據 |
|---|---|
| **位置注意力衰減** | 被抽出的實體在脈絡中平均出現位置 **10.5%**,被漏掉的在 **36.8%**——靠後就被忽略(「lost in the middle」) |
| **偏好標準實體** | LLM 傾向挑「典型/標準」實體,不做窮舉列舉 |
| **查詢誘導的數量預期** | 查詢字面暗示的數量會**抑制多實體抽取** |

> **關鍵結論**:**以檢索為導向的指標(Hit@k、MRR)會高估「擴大檢索」的好處。** 評估 RAG 應該**分開衡量「檢索覆蓋率」與「生成利用率」**——檢索到不等於用得上。

---

## 5. 補充:工程實作視角的「Graph RAG」——跨文件多跳推理的完整管線(白白说大模型,2026-09-07)

> 來源:〈突破单跳限制:真正的高阶 RAG 架构与落地实践〉(約 16.3 分鐘,無官方字幕,CPU Whisper 轉錄)。⚠️ 與本篇論文的結論**立場不同**:本論文實測「簡單 RAG 常打贏 GraphRAG」,這支影片則是**假設場景確實需要多跳推理**後的工程配方。兩者應對照讀,別只信其一。

### 5.1 問題:線索散在不同文件,純向量檢索接不起來

影片範例(虛構):文件 A「新型晶片 X100 由初創團隊『極智芯』研發」;文件 B「極智芯是華盛科技的全資子公司」(2026-11-07 以畫面截圖核對 [2:36] 投影片,寫的是「極智芯」,字幕誤聽為「極智星」);文件 C「華盛科技的實際控制人與第一大股東是遠景資本」。問「X100 的最終實際控制機構是誰?」——**沒有任何一篇文件直接寫出晶片與遠景資本的關係**。就算三段全被召回,彼此沒有拓撲線索,模型要嘛亂編投資機構,要嘛說找不到。

兩個常見錯誤補救:
- **把 Top-K 從 5 放大到 50 甚至 100,再接 reranker**:無關噪音湧入,出現「中間資訊迷失」,推理準確率不升反降,延遲與 token 成本翻數倍。(與本篇 §4「擴大檢索≠答案更好」互相印證。)
- **實體別名沒對齊**:同一藥物在文件 A 叫化學名「乙醯水楊酸」、文件 B 叫商品名(轉錄為「RSP0 / RCP0」,**2026-11-07 以影片畫面截圖確認:投影片寫「阿司匹林」(Aspirin)**)、文件 C 縮寫「ASA」——純靠詞向量語意相似度很難保證全部連到同一節點,第一跳就脫軌。

### 5.2 影片點出的四座大山

多跳推理能力缺失;實體關係抽取脆弱(通用 LLM 直接抽三元組在金融 / 醫療 / 組織架構會錯抽漏抽);**評分體系難融合**(向量算餘弦相似度、圖算節點跳數 / 路徑權重 / 子圖連通度,兩種度量如何加權統一排序);維護成本(全量建圖動輒數天,沒有增量更新,圖譜變「沒人敢碰的死圖譜」)。

### 5.3 建圖三步走

1. **輕量小模型粗篩**:專門訓練的 NER + 關係抽取小模型做高吞吐掃描,先粗抽候選實體與關係。
2. **垂直領域少樣本精修**:用帶領域真實樣例的提示詞,調高階 LLM 做二次邏輯校驗、關係去重、屬性補全;影片稱金融 / 工業場景三元組準確率較通用抽取**提升三成以上**。(2026-11-07 核實:字幕原文「提升三層以上」是 Whisper 同音誤聽,[6:39](https://www.youtube.com/watch?v=Uz7K757psEU&t=389s) 投影片畫面標示「+30% 准确率」,確認為三成。但這是影片自述,未給實驗設定、資料集與基線,**未能核實**。)
3. **實體對齊 / 歸一化**:結合上下文共現規律與屬性特徵(例如都在討論抗血小板聚集、解熱鎮痛,且分子式與組織功效多維屬性重合),把 ASA / 商品名 / 學名收斂到同一個**全局唯一實體 ID**。(2026-11-07 核實:[7:01](https://www.youtube.com/watch?v=Uz7K757psEU&t=411s) 投影片以 `Doc 1: "ASA"` / `Doc 2: "阿司匹林"` / `Doc 3: "乙酰水杨酸"` → `Entity UUID` 呈現,與影片講的「全局唯一實體身份證號」一致。)
- 儲存:Neo4j 或 Nebula Graph 這類圖資料庫,支撐多跳拓撲查詢。
- ⭐ **關鍵細節:每個節點 / 每條邊都要存「源頭元數據」**——出自哪篇文件的唯一編號與哪個切片編號。這是後面「白盒溯源」的基礎(「給每個知識點辦一張無法偽造的出身證明」)。

### 5.4 檢索:意圖路由 + 雙路混合 + 統一重排

```mermaid
flowchart TB
    Q["用戶問題"] --> I["輕量意圖分類器"]
    I -->|"單跳事實<br/>例:保固幾年"| V["純向量檢索<br/>毫秒級、省成本"]
    I -->|"明確層級關係<br/>例:直屬主管是誰"| G["純圖譜遍歷"]
    I -->|"跨層級推導<br/>例:專家負責的專案有哪些供應商合規風險"| H["向量 + 圖 雙路混合"]
    H --> GS["圖路:定位核心實體<br/>向外擴 1 到 3 層<br/>序列化成三元組鏈,標記圖譜來源"]
    H --> VS["向量路:語意召回原文切片<br/>標記向量來源"]
    GS --> R["交叉編碼器統一重排<br/>語意匹配度 + 圖路徑邏輯連續性"]
    VS --> R
    R --> LLM["結構化推理鏈注入提示詞<br/>+ 思維鏈約束"]
```

要點:**圖遍歷極耗算力,簡單問題也跑圖會讓延遲從幾十毫秒飆到數秒**,所以入口必須有分流器。

### 5.5 生成:路徑結構化注入 + 強制列出推導步驟

不要把切片亂塞;把圖檢索梳理出的拓撲路徑以工整鏈條注入,例如「核心系統 A 依賴中間件 B → B 由廠商 C 承擔研發 → C 目前處於合規風險預警」,並在系統提示詞要求**得出結論前必須先逐步列出推導邏輯**(像幾何證明題)。結果是「白盒」:每個論斷可追到哪個實體節點 → 哪條關係邊 → 哪篇原文哪個切片;介面上點擊結論可聯動渲染推導子圖並跳轉原文。適合金融風控、醫療診斷、法律合規這類低容錯場景。

### 5.6 營運面:四指標、增量熱更新、熔斷回滾、階梯式測試集

- **四個量化指標**:實體抽取準確率、關係抽取準確率、**實體對齊成功率**、知識覆蓋率(抽樣比對原文核心事實是否漏入圖譜)。
- **增量熱更新**:新文件只觸發局部增量抽取,自動與既有圖譜對齊 / 局部合併。
- **熔斷器**:新抽取的實體或關係**置信度低於閾值**即打「待審」標記,隔離在正式檢索流之外,轉人工確認。
- **版本化 + 回歸 + 秒級回滾**:圖譜每次更新帶版本號,變更後自動跑回歸測試集,發現破壞可幾秒內回滾到上個穩定版本。
- **四級難度測試集**:單跳事實題(檢驗向量基線)→ 兩跳顯式關係題(圖連通性)→ 三跳跨文件推理題(雙路混合 + 子圖遍歷)→ 跨多條業務線綜合題(長鏈推理與抗幻覺)。任何策略迭代都要與「純向量基線」做 A/B,**召回率與推理準確率有確定性顯著收益才准上線**。

### 5.7 與本篇論文的對照與評語

| 面向 | 本篇論文(AWS + Cisco) | 白白說影片 |
|---|---|---|
| 證據型態 | 9 種方案在 STaRK-Prime 實測 | 工程方法論,無實驗數據 |
| 對 GraphRAG 的態度 | 簡單 RAG(把 1-hop 關係併進文件)常打贏精心設計的 GraphRAG | 認為跨文件多跳場景必須用圖 |
| 檢索擴大 | 檢索–生成落差,擴大不一定更好 | 同意:Top-K 放大反而稀釋 |
| 路由 | Agentic RAG(給最少工具讓 agent 自己想)最佳 | 用輕量**意圖分類器**做靜態分流 |

**我的判斷**:影片的「意圖分流 + 溯源 + 增量更新」是可借用的工程紀律;但「GraphRAG 一定比向量強」缺證據。實務上建議先用論文的結論當預設(簡單 RAG + 脈絡優化),只有在**多跳問題佔比高、且有實體對齊能力**時才投入建圖成本。

### 5.8 核實

- **已核實(通用事實)**:Neo4j、Nebula Graph 為真實存在的圖資料庫;交叉編碼器 reranker、NER/RE 為標準技術。
- **未能核實**:「三元組準確率提升三成以上」(畫面有 +30%,但無實驗來源)、「X-100 / 極智芯 / 華盛科技 / 遠景資本」(虛構範例,非真實公司;畫面確認名稱為「極智芯」,見 [2:36](https://www.youtube.com/watch?v=Uz7K757psEU&t=146s))。
- **畫面確認(2026-11-07)**:[4:28](https://www.youtube.com/watch?v=Uz7K757psEU&t=258s) 投影片「常見的兩大 RAG 調優陷阱」列出 `乙酰水杨酸` / `阿司匹林` / `ASA` 三個別名,並標「語義匹配無法對齊」——「RCP0 / RSP0」即推定為「阿司匹林」(字幕誤聽),**不再只是推定**。
- **轉錄還原(推定)**:「相量 / 項量」=向量、「土普 / 托補」=圖譜 / 拓撲、「RIG」=RAG、「紫圖」=子圖、「余險相思度」=餘弦相似度、「依鲜水阳酸」=乙醯水楊酸(轉錄寫成「以鮮水陽酸」)。
- 轉錄中「RSP0 / RCP0」原已記入 TRANSCRIPT-PENDING.md;畫面已確認為「阿司匹林」,待使用者 review 時可一併移除該項。

---

## 6. 背景:RAG 的三代範式(白白说大模型,2026-11-24)

〈[RAG技术的三大范式与技术演进](https://www.youtube.com/watch?v=V-coqrw5gcY)〉(約 7 分鐘)用 Gao 等人綜述(arXiv:2312.10997)的分法:

| 範式 | 做法 | 適用(影片建議) |
|---|---|---|
| Naive([0:23](https://www.youtube.com/watch?v=V-coqrw5gcY&t=13s) 起) | 固定長度切塊、嵌入、取約 10 段直接塞提示詞,只查一輪 | 原型與概念驗證 |
| Advanced([2:42](https://www.youtube.com/watch?v=V-coqrw5gcY&t=152s) 起) | 查詢改寫、關鍵字加向量混合檢索、重排 | 多數企業文件問答 |
| Modular([4:44](https://www.youtube.com/watch?v=V-coqrw5gcY&t=274s) 起) | 模組化,由模型決定查什麼、查幾次 | 跨文件、需外部資料的任務 |

⚠️ **需修正**:影片把 Modular RAG 說成「就是智能體 RAG」。綜述中 Modular RAG 指**可替換、可重排的模組**(Search、Memory、Routing 等,支援順序、迭代、自適應流程),並未等同 agentic;agent 主導的迴圈只是其中一種編排。
**案例:** 使用者只打「你好」時固定流程照樣改寫、檢索、重排,白花成本;加一個意圖路由讓閒聊跳過檢索,就是最小的一步模組化。影片建議框架用 LangChain 或 LlamaIndex,向量庫驗證用 Chroma、正式用 Milvus(經驗建議,未做比較)。

## 延伸閱讀與深度補充(2026-11-07 核實增補)

**已讀一手來源**:論文 arXiv HTML 版的 Table 1(RAG 方案結果)、Table 2(脈絡優化結果)、Table 3(位置分析)、Table 4(S5-Opt 深挖),以及 Algorithm 1(批次代理式檢索)。Table 5(S8/S9 深挖)僅讀到標題,未逐列核對。第 2、3、4 節的數字已逐一對照 Table 1/2/3/4;下列是比影片與前文多出、或修正前文的部分。

- **已核實 · 精度與節省要分開看(修正前文)**:Table 2 顯示,脈絡優化「省 token」在多數設定下**不等於**「更準」。S5-Opt 100/5 精度持平(Hit@1 0.6330 vs 0.6422);S8-Opt 四種設定 Hit@1 全部下降(0.5413–0.6330 vs 0.6881);S9-Opt 非批次版本反而全面提升,批次版本下降。論文自己標註為單次實驗、無變異數,小差距要謹慎看。來源:<https://arxiv.org/html/2606.25656>
- **已核實 · 「19–53%」的來源**:摘要的 19%–53% 是挑出的最佳與次佳結果的區間;表中也有 +11%(S5-Opt 500 paths / 20 subgraphs)與 +21%(S8-Opt nonredundant docs)的**增加**設定。把它當「平均或保證節省」會誤讀。
- **已核實 · 批次代理式檢索(ReAct + ReWOO)**:Algorithm 1 的外層是 ReAct 的 think–act–observe 迴圈,act 步驟把多個子查詢一次送進檢索工具(ReWOO 的「先規劃、後批次執行」想法)。論文報告 LLM 往返次數由 4.2 降到 2.8,但檢索也變得更寬、更推測性,反而會撐大最終生成脈絡。ReWOO 原論文:Xu et al.,arXiv:2305.18323(2023-05-23),主張把推理與工具觀察解耦、降低提示詞重複;其 HotpotQA 數字未在本次核對範圍內。<https://arxiv.org/abs/2305.18323>
- **已核實 · 「lost in the middle」是底層現象,不是論文的實驗結論**:論文用它解釋 S2 勝過 S5,但只列為可能原因之一。這個現象的原始研究是 Liu et al.,〈Lost in the Middle: How Language Models Use Long Contexts〉,arXiv:2307.03172(TACL 2023),結論是關鍵資訊放在脈絡中段時準確率呈 U 型下降。<https://arxiv.org/abs/2307.03172>
- **已核實 · 資料集來源**:STaRK 基準由 Wu et al. 提出,arXiv:2404.13207(NeurIPS 2024 Datasets & Benchmarks),涵蓋產品搜尋、學術論文搜尋與精準醫療三個領域;精準醫療那一塊即 STaRK-Prime(基於 PrimeKG)。<https://arxiv.org/abs/2404.13207> 論文本身於 2026-06-24 上傳;搜尋結果顯示 ACL Anthology 將其列於 GEM 2026 workshop(<https://aclanthology.org/2026.gem-main.40/>,僅依搜尋摘要,未開頁確認)。
- **已核實 · 代理框架**:論文使用的 agent 框架為 Strands Agents SDK。<https://github.com/strands-agents/sdk-python/>。論文頁面**未附**自家實作的程式碼連結,因此無法直接讀原始碼重現。
- **未能核實**:「核心 LLM 為 Claude 3.7 Sonnet」與「Amazon Bedrock、Neptune Analytics」等實作細節,本次僅核對了表格與方法段落,未重新逐項確認其設定頁。
- **畫面核對(影片)**:已截圖 4 個時間點:[2:36](https://www.youtube.com/watch?v=Uz7K757psEU&t=146s)(X100 案例,投影片寫「極智芯」)、[4:28](https://www.youtube.com/watch?v=Uz7K757psEU&t=258s)(三個藥名別名)、[6:39](https://www.youtube.com/watch?v=Uz7K757psEU&t=389s)(「+30% 准确率」)、[7:01](https://www.youtube.com/watch?v=Uz7K757psEU&t=411s)(Entity UUID 對齊圖)。投影片的 3 處更正已寫入 §5。

---

## 應用案例 / 怎麼用這套發現

- **別預設 GraphRAG 一定比較強**:先試「**把 1-hop 關係按類型分組併進文件(S2)**」這種最簡單的關係增強——本文裡它就打贏精緻 GraphRAG,且成本低、無需圖基礎設施。**精緻方案要能贏過你「調好的簡單 baseline」才值得上。**
- **要上 GraphRAG 就用「向量+預定義 KG 混合(S5)」,別用純圖或自動算的 KG**:純圖搜尋(S3)沒語意會慘敗;自動抽出的 KG(S4)品質不穩**反而扯後腿**。預定義、高品質的 KG 才有價值。
- **Agentic RAG 給「最少工具 + 好的系統提示」常勝過堆一堆特化工具**:S8 多數指標最好(Hit@1 仍是 S2 較高)。讓強模型自己內化改寫/重排/挑實體,比硬塞 KG 工具(S9)更好。
- **agent 多步檢索一定要做脈絡優化**:否則 session 歷史累積會撞 context window。照搬本文四招——**關係分組表示、圖去重(單一統一子圖)、文件 content-hash 去重、批次檢索(ReAct+ReWOO 一次發多個子查詢)**——可省下大量 token,但要逐項量精度:S5 類(100 paths / 5 subgraphs)精度大致持平,S8 全部降、S9 的批次版本降,**不要照單全收**。
- **改你評估 RAG 的方式**:不要只看 Hit@k/MRR 這種**檢索排名**指標(會高估進階檢索);要**端到端看 LLM 最終用了哪些實體**,並**分開報「檢索覆蓋率 vs 生成利用率」**。
- **對抗「lost in the middle」**:把最關鍵的證據放在脈絡**前面**;用 prompt 鼓勵窮舉抽取、別讓查詢字面暗示壓低數量。控制脈絡長度比一味擴大檢索更重要。

> 延伸對照:本庫 [[codebase-memory-treesitter-knowledge-graph-mcp]](結構檢索 = 圖,與語意檢索互補)、[[vectorless-rag-structure-navigation]](靠結構導航而非相似度)、[[grep-vs-vector-agentic-search]](檢索方式沒有單一最優)、[[simplerag-pdf-rag]](本地 RAG 實作)、[[llm-wiki-karpathy]](先導航再鑽入)。本文補上一個冷靜的實證視角:**進階檢索架構未必划算,且要小心檢索指標的虛胖。**

---

## 相關筆記

- [[graphrag-evolution-2026-graphrag-zero-independent-benchmarks]] — 2026 年 GraphRAG 的演進與獨立基準
- [[deepseek-search-fetch-api-agent-evidence]] — 同主題:DeepSeek 開賣搜尋:Search / Fetch API 每千次 0.7
- [[issue-127]] — 同主題:第 127 期:DeepSeek Harness、出版級圖表 Skill、自我進

## 來源

- 〈RAG技术的三大范式与技术演进〉— 白白说大模型,2026-11-24(§6,CPU Whisper 轉錄):<https://www.youtube.com/watch?v=V-coqrw5gcY>
- Gao et al.,〈Retrieval-Augmented Generation for Large Language Models: A Survey〉,arXiv:2312.10997:<https://arxiv.org/abs/2312.10997>
- 〈突破单跳限制:真正的高阶 RAG 架构与落地实践〉— 白白说大模型,2026-09-07(§5):<https://www.youtube.com/watch?v=Uz7K757psEU>(無官方字幕,逐字稿以 CPU 版 Whisper 轉錄,可能有同音字誤差)
- Liu et al.,〈Lost in the Middle: How Language Models Use Long Contexts〉,arXiv:2307.03172(TACL 2023):<https://arxiv.org/abs/2307.03172>
- Xu et al.,〈ReWOO: Decoupling Reasoning from Observations for Efficient Augmented Language Models〉,arXiv:2305.18323(2023):<https://arxiv.org/abs/2305.18323>
- Wu et al.,〈STaRK: Benchmarking LLM Retrieval on Textual and Relational Knowledge Bases〉,arXiv:2404.13207(NeurIPS 2024 D&B):<https://arxiv.org/abs/2404.13207>
- Long Chen, Ryan Razkenari, Yuxuan Zhou, Yuan Tian, Rahul Ghosh, Venkatesh Pappakrishnan, Disha Ahuja, Vidya Sagar Ravipati,〈Is GraphRAG Needed? From Basic RAG to Graph-/Agentic Solutions with Context Optimization〉,arXiv:2606.25656(2026-06-24,AWS GenAI Innovation Center + Cisco):<https://arxiv.org/abs/2606.25656>
- 資料集 STaRK-Prime(Wu et al. 2024,基於 PrimeKG);實作技術:Amazon Bedrock Knowledge Bases、Neptune Analytics、Titan Text Embedding v2、OpenSearch Serverless、LlamaIndex、Strands Agents(ReAct);評估用 Claude 3.7 Sonnet;方法參考 ReAct(Yao 2023)與 ReWOO(Xu et al. 2023,arXiv:2305.18323)。本文依論文全文(§3 方法、§5 結果、附錄 case study)整理。
