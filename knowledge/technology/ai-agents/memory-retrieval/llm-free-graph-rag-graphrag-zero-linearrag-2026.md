# 不用 LLM 建索引與檢索的 Graph RAG:GraphRAG Zero、LinearRAG 與容易誤認的幾個

> 查詢日 2026-12-20。起因:找「不需要 LLM server 的 RAG」。LinearRAG 等原始碼只讀,**沒有安裝或執行**。
> 背景見 [[graphrag-evolution-2026-graphrag-zero-independent-benchmarks]]。

## 重點整理

- 多半指 **GraphRAG Zero**(Microsoft,2026-11-17;這是推測):建索引不呼叫 LLM,即時設定下檢索也不呼叫。開源的 `microsoft/graphrag` 裡沒看到實作。
- 想**今天自己跑**:**LinearRAG**(GPL-3.0),讀碼確認索引與檢索不呼叫 LLM。
- 「不用 LLM」只限**建索引和檢索**。要生成答案仍要 LLM(本機行程內推論也可以,不一定要 server)。
- 仍需要 embedding 模型。

## 一、「不用 LLM」要分三段看

```mermaid
flowchart LR
    I["① 建索引"] --> R["② 檢索"] --> A["③ 作答"]
    I -.-> I1["可以零 LLM"]
    R -.-> R1["可以零 LLM"]
    A -.-> A1["幾乎一定要 LLM"]
```

| 方法 | ① 索引 | ② 檢索 | 開源 |
|---|---|---|---|
| GraphRAG Zero | 零 | 零(即時設定) | 未見原始碼 |
| [LinearRAG](https://github.com/DEEP-PolyU/LinearRAG) | 零 | 零 | GPL-3.0 |
| [SPRIG](https://arxiv.org/abs/2602.23372) | 零 | 零 | 程式未釋出 |
| [G3RAG](https://arxiv.org/abs/2609.19622) | 零 | **要**(挑 seed) | 有 code,未見授權檔 |
| LazyGraphRAG | 零 | **大量要** | 未見原始碼 |
| [Lightfoot](https://arxiv.org/abs/2611.11010) | **每段 1 次** | 預設可能呼叫 | MIT |
| Microsoft FastGraphRAG | **要**(社群報告) | 視模式 | MIT |
| [E2GraphRAG](https://arxiv.org/abs/2505.24226) | **要**(摘要樹) | 零 | MIT |
| [KET-RAG](https://arxiv.org/abs/2502.09304) | **少量** | 零 | Apache-2.0 |
| [MiniRAG](https://arxiv.org/abs/2501.06713) | **要**(小模型) | **要** | MIT |

## 二、GraphRAG Zero

```mermaid
flowchart TB
    subgraph IDX["建索引"]
      D["文件切塊"] --> E["embedding 模型"] --> G["由向量幾何推出的圖<br/>內部構法未公開"]
    end
    subgraph Q["查詢"]
      Q1["問題"] --> Q2["embedding"] --> Q3["圖引導組 context<br/>演算法未公開"] --> L["LLM 作答"]
    end
    G --> Q3
```

微軟自評:200 題合成問題,全局題覆蓋率 53.4% 到 57.4%,context 準備平均 0.93 秒;chunk precision 是一般 vector RAG 較高。產品形式是 Foundry IQ(preview)與 GitHub Next 的 Repo Mind Light。

## 三、LinearRAG:今天能讀到程式的版本

```mermaid
flowchart TB
    subgraph IDX["建索引:Tri-Graph"]
      P["段落"] --> S["切句"] --> N["spaCy NER"]
      N --> G[("三種節點:段落、句子、實體<br/>不抽關係")]
    end
    subgraph Q["查詢"]
      A["問題做 NER"] --> B["對齊 seed 實體"] --> C["沿句子傳播,啟動更多實體"] --> D["Personalized PageRank"] --> K["top 5 段落"]
      A -->|"抽不到實體"| F["退回純 dense"] --> K
    end
    G --> C
```

讀碼看到的:

- `src/LinearRAG.py` 的 `index()`、`retrieve()` 只用 `spacy_ner` 與 `embedding_model`;`llm_model.infer` 只在 `qa()`(另有評測器)。
- `run.py` 寫死 `device="cuda"`,筆電要改成 `cpu`。
- README 用 `en_core_web_trf`,CPU 上偏慢;相依套件版本很舊。
- 論文寫 damping 0.85,`config.py` 預設 0.5。
- 預設英文。中文要換 NER 與多語 embedding,**效果未知**。

作者自報(生成模型 GPT-4o-mini):HotpotQA GPT-Acc 66.5、2Wiki 63.7、MuSiQue 37.0。在 [大型規模實驗](https://arxiv.org/abs/2607.26497) 裡它輸 BM25 很多(46.2 對 74.7),別只看小型 benchmark。

## 應用案例

1. **筆電上對一批英文技術文件做多跳查詢**:LinearRAG + 本機 embedding;只要段落、不要生成答案時,整條流程可完全沒有 LLM。
2. **資料不能外流**:索引與檢索本機跑,作答用 llama.cpp 之類行程內推論。
3. **先別建圖**:同一批題目先跑 BM25 當基線,贏了才留著圖。

## 附錄:查證紀錄

- 已核實:LinearRAG、`microsoft/graphrag`、Lightfoot 的關鍵原始碼(只讀)。
- 未能核實:GraphRAG Zero 內部演算法與 embedding 模型;各論文自報數字;筆電實際速度與記憶體。

## 相關筆記

- [[graphrag-evolution-2026-graphrag-zero-independent-benchmarks]] — GraphRAG 的演進與獨立基準
- [[large-scale-retrieval-database-architecture-index-quantization-diskann]] — 底層索引怎麼建
- [[agentic-retrieval-grep-vector-hybrid-2026-deep-report]] — 不建圖時的選項
- [[codebase-memory-treesitter-knowledge-graph-mcp]] — 程式碼上不靠 LLM 建圖
- [[is-graphrag-needed-rag-variants-comparison]] — 要不要用圖

## 來源

- [Microsoft Research:The evolution of GraphRAG](https://www.microsoft.com/en-us/research/story/the-evolution-of-graphrag-advancing-systems-and-evaluation-together/)
- [LinearRAG](https://github.com/DEEP-PolyU/LinearRAG)、[arXiv:2510.10114](https://arxiv.org/abs/2510.10114)
- [microsoft/graphrag](https://github.com/microsoft/graphrag)、[Lightfoot](https://github.com/udayallu-ml/Lightfoot-GraphRAG)、文中各論文連結
