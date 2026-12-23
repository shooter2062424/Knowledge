# GraphRAG 到 2026 年底:Microsoft 轉向 GraphRAG Zero,獨立基準怎麼說

> 查詢日 2026-12-20。承接 [[is-graphrag-needed-rag-variants-comparison]](九種方案實測),本篇只寫它沒寫到的:**Microsoft 這條線的變化、後繼方法、獨立基準、建索引成本**。
> grep / vector / hybrid 的比較見 [[agentic-retrieval-grep-vector-hybrid-2026-deep-report]]。

## 重點整理

- `microsoft/graphrag` 自 2026-08-14 起是 **maintenance mode**:只修 bug,不加新功能。
- Microsoft 2026-11-17 公布 **GraphRAG Zero**:建索引不呼叫 LLM。
- 圖的好處是**有條件的**:多跳、全庫歸納常有利;單跳事實、細節題常持平或較差。
- 把 vector RAG 的 context 量調到和 GraphRAG 一樣,一項研究中整體差距幾乎消失。
- 2026 新方法的共同方向:拿掉 LLM 抽取、降低查詢成本、支援更新與刪除。

## 一、原版 GraphRAG 在做什麼

```mermaid
flowchart LR
    subgraph I["建索引(貴)"]
      D["文件切塊"] --> E["LLM 抽實體與關係"] --> G["知識圖"] --> C["社群偵測<br/>Leiden"] --> S["LLM 寫社群摘要"]
    end
    subgraph Q["查詢"]
      L["local:從實體往外找"]
      GL["global:各社群摘要 map-reduce"]
    end
    S --> Q
```

出自 [arXiv:2404.16130](https://arxiv.org/abs/2404.16130),主打「整個語料在講什麼」這類全局問題。

## 二、Microsoft 的演進

```mermaid
flowchart LR
    A["2024-04<br/>GraphRAG"] --> B["2024-10<br/>DRIFT<br/>全局加局部"]
    B --> C["2024-11<br/>LazyGraphRAG<br/>索引成本 0.1%"]
    C --> D["2025-06<br/>BenchmarkQED"]
    D --> E["2026-08<br/>repo 進維護模式"]
    E --> F["2026-11<br/>GraphRAG Zero<br/>Foundry IQ preview"]
```

| 項目 | 回報數字 | 要打的折扣 |
|---|---|---|
| [LazyGraphRAG](https://www.microsoft.com/en-us/research/blog/lazygraphrag-setting-a-new-standard-for-quality-and-cost/) | 索引成本為完整版的 0.1% | 自家評;開源 repo 沒有這個選項 |
| [BenchmarkQED](https://www.microsoft.com/en-us/research/blog/benchmarkqed-automated-benchmarking-of-rag-systems/) | LazyGraphRAG 96 組全勝 | 出題器、評審、勝者同一團隊 |
| [GraphRAG Zero](https://www.microsoft.com/en-us/research/story/the-evolution-of-graphrag-advancing-systems-and-evaluation-together/) | 全局題覆蓋率 53.4% 升到 57.4%,context 準備 0.93 秒 | 自家評;chunk precision 是 vector RAG 較高;**沒找到論文或開源實作** |

repo 最新版是 v3.3.0(2026-10-08),README 寫明不再收新功能([GitHub](https://github.com/microsoft/graphrag))。新專案不宜把它當成會持續演進的框架。

GraphRAG Zero 的概念:

```mermaid
flowchart LR
    D["文件"] --> E["text embedding"] --> G["由向量推出圖<br/>零 LLM 呼叫"]
    Q["問題"] --> R["走圖取 context<br/>即時設定下不呼叫生成模型"]
    G --> R --> A["只有最後作答用 LLM"]
```

## 三、建索引到底多貴

![MuSiQue 語料上四種方法建索引用掉的 token](assets/graphrag-2026/fig2-index-cost.png)

來源 [HippoRAG 2](https://arxiv.org/abs/2502.14802) Table 12(輸入加輸出)。不同研究的成本數字彼此不可直接比。

常被引用的「**$33,000**」有兩個來歷,別混用:[KET-RAG](https://arxiv.org/abs/2502.09304) 前言是對「一件 5GB 法律案件」的**估算**(同段另舉 3.2MB HotpotQA 樣本用 GPT-4o-mini 要 $21);下面 §四之一那篇 Medium 文章的 $33,000 則是作者**自己假設的預算**。兩者都不是實測帳單。

## 四、省成本的幾條路

```mermaid
flowchart TB
    X["成本主因:每個 chunk 都過 LLM 抽取"]
    X --> A["只抽重要的 chunk<br/>KET-RAG:PageRank 挑約 20%,其餘用關鍵字圖"]
    X --> B["只抽實體、不抽關係<br/>LinearRAG"]
    X --> C["完全用 embedding 建圖<br/>G3RAG、GraphRAG Zero"]
    X --> D["延後到查詢時才做<br/>LazyGraphRAG"]
```

| 方法 | 重點 | 證據強度 |
|---|---|---|
| [HippoRAG 2](https://github.com/OSU-NLP-Group/HippoRAG) | Personalized PageRank;七資料集平均 F1 59.8,純向量 57.0 | 作者自評;依賴不可商用的 embedding 模型 |
| [LightRAG](https://github.com/HKUDS/LightRAG) | 雙層檢索、增量更新,社群很活躍 | 獨立量測的 token 遠高於作者說法 |
| [LinearRAG](https://arxiv.org/abs/2510.10114) | 建圖 0 LLM token | 在大型規模實驗輸 BM25 很多 |
| [KET-RAG](https://arxiv.org/abs/2502.09304) | 索引成本比 GraphRAG 低一個數量級以上 | 作者自評 |
| [Lightfoot](https://arxiv.org/abs/2611.11010)、[G3RAG](https://arxiv.org/abs/2609.19622)、[LiteRAG](https://arxiv.org/abs/2609.10239) | 查詢零 LLM、處理刪除 | 只讀摘要 |

## 四之一、「確定性抽取優先」的工程做法(Medium 文章)

> 〈The $33,000 Problem: Building a Knowledge Graph Without LLM Costs〉,The AI Notebook,2026-10-10。網站拒絕自動抓取,內容是使用者貼上的全文;**中段有缺**(第 4 節 Layer 5 之後到成本表之前)。

原則:資料本身或固定規則給得出答案,就不要花推論費用。

```mermaid
flowchart TB
    L1["① 匯入:穩定的文件 ID、來源、時間戳"] --> L2["② 正規化:Unicode、日期、去重複"]
    L2 --> L3["③ 實體抽取:regex、字典、規則、傳統 NLP、專用 parser"]
    L3 --> L4["④ 關係抽取:先用既有欄位與 metadata"]
    L4 --> L5["⑤ 實體消解(正文缺漏)"]
    L4 -->|"只有模糊、需要語意判讀的例外"| LLM["LLM"]
    LLM --> L5
```

| 資料型態 | 關係從哪裡來 |
|---|---|
| 產品型錄 | 製造商欄位 |
| 研究資料庫 | 作者與引用 metadata |
| 組織通訊錄 | 主管與部門欄位 |
| 自由文字 | 文法樣式、領域字典;不夠才用 LLM |

**要打的折扣**

- 「4,000 萬份文件」是開場情境,文中沒有任何實跑、資料集或品質量測。
- $33,000、省 80%、省下 $26,400,作者都寫明是**假設數字**。
- 省掉推論後,資料清理、實體消解、驗證、規則維護的成本還在;作者自己的表也這樣列。
- 副標說「處理 4,000 萬份文件」,讀到的部分沒有示範做到。

適用判斷:來源有欄位、有固定格式、詞彙穩定 → 很值得做;大量自由敘述、指代多 → 規則會漏,要量召回率。

## 五、獨立基準:圖何時有用

![GraphRAG-Bench 兩個資料集上 vector RAG 與 HippoRAG 2 在四類任務的分數](assets/graphrag-2026/fig3-by-task.png)

[GraphRAG-Bench](https://arxiv.org/abs/2506.05690):事實查找幾乎沒差;複雜推理與創作題圖較好;同一類「摘要」在兩個資料集方向相反。

![把 vector RAG 的 token 量對齊後和 GraphRAG 幾乎同分](assets/graphrag-2026/fig1-token-matched.png)

[RAG vs. GraphRAG](https://arxiv.org/abs/2502.11371)(v4,2026-11):給 vector RAG 同樣多的 token 後,整體幾乎追平。**比較圖方法前,先確認對手拿到一樣多的 context。**

其他發現:

- global 模式在「查無答案」題只有 19.27,vector RAG 是 96.01。圖的全局摘要不太會說不知道。
- LLM 評審有位置偏差:同一答案對調順序,勝率可差 30% 以上([無偏評測框架](https://arxiv.org/abs/2506.06331))。
- [規模實驗](https://arxiv.org/abs/2607.26497):多數圖方法在語料大到一定程度就建不完,能完成的層級分數仍低於 BM25(單一合成語料)。

## 六、agent 出現後,還需要圖嗎

[Do We Still Need GraphRAG?](https://arxiv.org/abs/2604.09666):agent 多輪檢索能大幅拉高純向量,差距縮小,但複雜多跳上圖仍較穩。注意它的「Graph」欄是五種圖方法**逐欄取最好**,對圖有利。

```mermaid
flowchart TD
    Q{"問題主要是哪種"} -->|"單跳事實、查細節"| A["BM25 或 hybrid<br/>不要建圖"]
    Q -->|"多跳、關係明確"| B{"agent 多輪檢索夠嗎"}
    B -->|"夠"| A2["agentic 檢索"]
    B -->|"不夠"| C["建圖:先試便宜的做法"]
    Q -->|"全庫歸納"| D["社群摘要或樹狀摘要<br/>RAPTOR 常常又強又便宜"]
```

[統一框架分析](https://arxiv.org/abs/2503.04338) 也顯示:只給實體和關係、不給原文段落的做法多半最差。

## 七、回頭看 2024 年的入門寫法(iThome 鐵人賽 Day 24)

iThome 鐵人賽文章〈[【Day 24】GraphRAG:革新檢索增強生成的新範式](https://ithelp.ithome.com.tw/articles/10348910)〉(2024-09-22)是原版 GraphRAG 的中文導讀,內容由使用者存下網頁提供。它對索引(切塊、抽實體/關係/聲明、元素摘要、Leiden 分群、社群摘要)與查詢(global map-reduce、local)的說明仍可當入門。今天照著用要注意:

| 文章寫法 | 現況 | 判定 |
|---|---|---|
| 全面性勝率 72–83% / 72–80%、多樣性 75–82% / 62–71%(Podcast / 新聞) | [論文 v1](https://arxiv.org/pdf/2404.16130v1) 原句一致,[v2](https://arxiv.org/pdf/2404.16130)(2025-02-19)同樣數字並加上顯著性 | ✅ 但要記得:是 **LLM 當評審的兩兩比較**,對手是 naive vector RAG,不是正確率 |
| 「同時保持高度的忠實度」 | 論文沒有量忠實度;v1、v2 都把「比較捏造率」列為可改進處 | ⚠️ 需修正 |
| 切塊 600 tokens 比 2400 抓到更多實體 | 論文:HotPotQA 樣本、零次補抽時,實體引用約兩倍 | ✅ |
| `python -m graphrag.index --init`、`python -m graphrag.query` | [官方現行文件](https://github.com/microsoft/graphrag/blob/main/docs/get_started.md)是 `graphrag init`、`graphrag index`、`graphrag query "..."` | ⚠️ 指令已過時 |
| 安裝就能用 | 專案已進入 maintenance mode,見第二節 | ⚠️ |

文章用手搖飲店舉例,很好記:「熱河街分店上個月哪個品項賣最好」是查得到的事實,一般 RAG 就夠;「熱河街分店整體績效如何」要先歸納才答得出,才是社群摘要派得上用場的題型。這也符合第五節獨立基準的結論:**先分清你的問題是哪一種,再決定要不要建圖。**

原文配圖沒有隨存檔附上(只存到廣告圖),本節未嵌圖。

## 應用案例

1. **客服 FAQ**:單跳為主,不建圖。
2. **稽核「哪些供應商間接連到某風險公司」**:多跳且關係明確,值得建圖;先用只抽實體的便宜做法,和 token 對齊的 hybrid 比,贏了再擴大。
3. **每天大量更新的知識庫**:先看方法支不支援刪除和增量;不支援就會累積過期內容。

## 附錄:查證紀錄

- 已核實:maintenance mode 公告、版本日期、GraphRAG Zero 公告數字、主要基準表格。
- 只讀摘要:2026 下半年的多數新方法。
- 未能核實:GraphRAG Zero 的論文或開源實作(搜尋一次沒找到,不等於沒有)。
- Medium 文章〈The $33,000 Problem…〉網站回 403,§四之一依使用者貼上的內容整理,中段缺漏,無法核對全文。

## 相關筆記

- [[llm-free-graph-rag-graphrag-zero-linearrag-2026]] — 哪些方法真的不用 LLM 建索引與檢索
- [[is-graphrag-needed-rag-variants-comparison]] — 九種 RAG 方案實測與脈絡優化
- [[agentic-retrieval-grep-vector-hybrid-2026-deep-report]] — grep、vector、hybrid 的證據
- [[graphify-code-knowledge-graph-real-world-test]] — 程式碼知識圖實測
- [[codebase-memory-treesitter-knowledge-graph-mcp]] — 不靠 LLM、用語法樹建圖
- [[vectorless-rag-structure-navigation]] — 靠結構導航的檢索

## 來源

- 文中各連結
- [The $33,000 Problem(Medium,The AI Notebook,2026-10-10)](https://medium.com/@www.farabiahmedfahim5607/the-33-000-problem-building-a-knowledge-graph-without-llm-costs-ffcc528a4ab9)
- [microsoft/graphrag](https://github.com/microsoft/graphrag)、[Foundry IQ knowledge graphs 公告](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/foundry-iq-introducing-knowledge-graphs-engineered-for-agents/4572683)
- iThome 鐵人賽【Day 24】GraphRAG(2024-09-22,使用者提供存檔):https://ithelp.ithome.com.tw/articles/10348910
- GraphRAG 論文 v1 / v2:https://arxiv.org/pdf/2404.16130v1 、https://arxiv.org/pdf/2404.16130
