# 大型檢索資料庫怎麼建:反向索引、HNSW、IVF、量化、DiskANN、LSM

> 查詢日 2026-12-20。對象是給 LLM 應用用的檢索資料庫。圖解版網頁:[retrieval-architecture/index.html](./retrieval-architecture/index.html)。
> Milvus 的元件細節見 [[milvus-architecture-vector-database]]。

## 重點整理

- 一條主線:**先用便宜的粗篩找候選,再用昂貴的精確資料驗證**。
- 詞彙靠反向索引加 BM25;regex 靠 trigram;語意靠 ANN(圖或分群)。
- 記憶體大戶是原始向量;量化和放 SSD 是兩個主要解法。
- 更新靠 immutable segment、刪除標記和背景合併。

## 一、全景

```mermaid
flowchart LR
    subgraph W["寫入"]
      A["文件"] --> B["切塊"] --> C["embedding 與斷詞"] --> D["WAL"] --> E["immutable segments 加索引"]
    end
    subgraph R["查詢"]
      Q["query"] --> I1["BM25"]
      Q --> I2["向量 ANN"]
      I1 --> F["RRF 融合"]
      I2 --> F
      F --> RR["rerank"] --> L["LLM"]
    end
    E --> I1
    E --> I2
```

## 二、核心技術一覽

| 技術 | 解決什麼 | 怎麼做 | 主要代價與失效 |
|---|---|---|---|
| 反向索引 + BM25 | 精確詞、ID | term 對應 posting list,block-max WAND 跳過不可能進榜的區段 | 同義詞漏;中文斷詞 |
| Trigram / sparse n-gram | 大量程式碼的 regex | 查 n-gram 交集,再跑真正的 regex | 短於 3 字元退化成全掃 |
| HNSW | 低延遲 ANN | 多層近鄰圖,上層長跳、底層細找 | 吃 RAM;刪除多半只打標記 |
| IVF | 省記憶體的 ANN | k-means 分群,只掃最近的幾群 | 群邊界漏召回;分布漂移 |
| 量化(SQ8 / PQ / RaBitQ) | 壓小向量 | 用短碼估距離,再讀原向量重排 | 低維 binary 掉得多 |
| DiskANN | RAM 放不下 | RAM 放短碼,SSD 放原向量與鄰居 | 受 SSD 延遲限制 |
| LSM segments | 更新刪除 | 只追加,背景合併 | segment 太多拖慢;寫入放大 |
| 物件儲存分離 | 成本 | S3 當本體,查詢節點無狀態加快取 | 冷啟動慢 |

```mermaid
flowchart TB
    E["entry point"] --> L2["上層:節點稀疏,長跳"] --> L1["中層"] --> L0["底層:全部節點,維持 efSearch 個候選"] --> K["top-k"]
```

## 三、1 億筆 × 768 維要多少記憶體

依公式推算,單一副本,不含原文與 metadata。

| 方案 | RAM | SSD |
|---|---|---|
| float32 全放 | 307.2 GB | 0 |
| HNSW M=16 | 320 GB | 另計 |
| HNSW M=16 + SQ8 | 89.6 GB | 307.2 GB(重排用) |
| IVF-PQ m=96 | 約 10.4 GB | 307.2 GB(選用) |
| 1-bit(RaBitQ) | 9.6 GB 起 | 307.2 GB |
| DiskANN | 約 9.6 GB 加快取 | 約 409.6 GB |

三副本就全部乘 3。

## 四、選型

```mermaid
flowchart TD
    A{"查什麼"} -->|"精確詞、ID"| B["BM25"]
    A -->|"regex、程式碼"| C["trigram"]
    A -->|"語意"| D{"RAM 放得下"}
    D -->|"是"| E["HNSW"]
    D -->|"否,要低延遲"| F["DiskANN 或 IVF + 量化"]
    D -->|"否,租戶多且多半閒置"| G["物件儲存 + 分群索引"]
```

## 應用案例

1. **百萬級以下**:PostgreSQL + pgvector(HNSW)加全文索引,不必另架系統。
2. **1 億筆、預算有限**:1-bit 量化在 RAM、原向量在 SSD 重排。
3. **每個客戶一份小索引**:物件儲存為主的架構,閒置租戶幾乎不佔記憶體。

## 附錄:查證紀錄

- 讀過:HNSW、DiskANN、RaBitQ、SPFresh、ACORN 論文,各產品官方文件(多數經網頁抓取摘要)。
- 未讀到:PQ 與 WAND 的原始論文;Lucene 的 block 大小未核實。
- 記憶體表是推算,不是實測。

## 相關筆記

- [[milvus-architecture-vector-database]] — Milvus 元件與 2.6 改動
- [[agentic-retrieval-grep-vector-hybrid-2026-deep-report]] — 該用哪種檢索
- [[llm-free-graph-rag-graphrag-zero-linearrag-2026]] — 在索引之上的圖檢索
- [[hybrid-search-nim-embedding-bm25-rerank-knowledge-base-eval]] — 本庫 hybrid 實測

## 來源

- [HNSW](https://arxiv.org/abs/1603.09320)、[DiskANN](https://suhasjs.github.io/files/diskann_neurips19.pdf)、[RaBitQ](https://arxiv.org/abs/2405.12497)、[SPFresh](https://arxiv.org/abs/2410.14452)、[ACORN](https://arxiv.org/abs/2403.04871)
- [FAISS 索引指引](https://github.com/facebookresearch/faiss/wiki/Guidelines-to-choose-an-index)、[pgvector](https://github.com/pgvector/pgvector)、[Zoekt design](https://github.com/sourcegraph/zoekt/blob/main/doc/design.md)、[Code Search](https://swtch.com/~rsc/regexp/regexp4.html)、[Cursor fast regex search](https://cursor.com/blog/fast-regex-search)
- [Block-max WAND](https://www.elastic.co/blog/faster-retrieval-of-top-hits-in-elasticsearch-with-block-max-wand)、[turbopuffer 架構](https://turbopuffer.com/docs/architecture)、[Lance 格式](https://lance.org/format/table/)
