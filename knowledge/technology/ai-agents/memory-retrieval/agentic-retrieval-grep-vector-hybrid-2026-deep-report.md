# Grep、Vector、Hybrid:Agent 檢索半年後的證據總整理(2026-05 至 2026-12)

> 起點是 [[grep-vs-vector-agentic-search]](〈Is Grep All You Need?〉,arXiv:2605.15184,2026-05-14)。本篇回答三件事:**誰引用了它、後續研究支持還是反對、現在該怎麼選**。
> 查詢日 2026-12-20。圖表由本庫依各論文數字重畫;2026 年的論文多為未審查的 preprint。
> 圖結構檢索另見 [[graphrag-evolution-2026-graphrag-zero-independent-benchmarks]]。

## 重點整理

- 原論文**只有 v1**。查到約 30 篇 arXiv 引用,**沒看到明確反駁,也沒看到獨立複現**。
- 「grep 比較好」成立的條件很窄:116 題對話記憶、結果直接放進對話、小語料。
- 語料放大後,逐檔掃描的 grep agent 掉最快;**有排名的 BM25 加上 agent** 較穩。
- 「BM25 對 dense」沒有固定勝負;換索引單位就能翻盤。
- 多數做了融合(hybrid)的研究,結果不輸單一方法。
- 換模型、換 harness 的影響,常比換檢索器大。

## 一、先分清三種東西

很多爭論來自把它們混為一談。

```mermaid
flowchart LR
    Q["agent 發出查詢"] --> A["raw grep<br/>逐檔掃描,沒有排名"]
    Q --> B["ranked lexical<br/>BM25 反向索引,有排名"]
    Q --> C["dense vector<br/>embedding 加近似最近鄰"]
    A --> A1["免索引、永遠最新<br/>語料大了就貴"]
    B --> B1["要建索引,不花模型 token<br/>同義詞會漏"]
    C --> C1["要 embedding 成本<br/>能接住換句話說"]
```

## 二、原論文到底量到什麼

![原論文 10 組 harness 與模型的 grep、vector 正確率,inline 與 file-based 兩種交付方式](assets/agentic-retrieval-2026/fig1-base-paper.png)

引用前要知道的限制(回原文確認):

| 問題 | 內容 |
|---|---|
| Chronos 的 grep 組不是純 grep | 進工具迴圈前先給 top-15 向量結果 |
| **兩張主表對不上** | Claude Code + Opus 4.6 的 grep:Table 1 是 **76.7**,Table 2 同為 full 的設定是 **94.0**,原文沒解釋 |
| 樣本小 | 116 題,每題約 0.86 個百分點,沒有信賴區間 |
| 沒量成本 | 沒有 token、延遲數字 |
| 作者自己的界線 | 不主張 grep 普遍勝過 vector |

## 三、誰引用了它

```mermaid
flowchart TB
    P["Is Grep All You Need<br/>2026-05"] --> S["同方向"]
    P --> M["指出界線或方向不同"]
    P --> O["只順帶提到<br/>佔多數,含 3 篇 PwC 自引"]
    S --> S1["GrepSeek<br/>訓練小模型用 shell 搜尋"]
    S --> S2["Beyond Top-K<br/>單一政府財報 51 題"]
    S --> S3["RISE<br/>BM25 先圈範圍再 grep"]
    M --> M1["Deep Agentic Search<br/>程式問答:語意 65.2 對 grep 型 46.2"]
    M --> M2["CERN Archi<br/>五種介面召回率無一致差異"]
    M --> M3["Code Isn't Memory<br/>加結構索引後解題率上升"]
```

- 數字來自 Semantic Scholar(32 筆,去重後 30 篇 arXiv + 1 篇預印本),是**下限**;OpenAlex 當天額度用完,Google Scholar 沒查到。
- M1、M3 同時改了代理架構或索引內容,不能單獨歸因於 lexical 對 semantic。
- 有兩篇引用寫錯:2610.26836 說「改成檔案交付後十組有九組下降」只對 grep 成立;2610.41172 把作者與年份寫錯。

## 四、時間線

```mermaid
flowchart LR
    A["05 月<br/>原論文、DCI、GrepSeek"] --> B["06 月<br/>RISE、DR-DCI"]
    B --> C["07-08 月<br/>RARG、BM25 Wins at Scale"]
    C --> D["10 月<br/>小模型研究偏向語意搜尋"]
    D --> E["11-12 月<br/>Embeddings vs Grep、Agentic-Grep"]
```

## 五、支持 grep 的證據

**Direct Corpus Interaction(DCI,[arXiv:2605.05242](https://arxiv.org/abs/2605.05242))**:只給 agent 終端機工具,不建索引。BrowseComp-Plus 830 題、同為 Sonnet 4.6:**80.0% 對 69.0%**(向量檢索 agent),成本 $1,016 對 $1,440。

但同一篇也寫了反面:語料 10 萬到 20 萬篇,正確率掉 13.6 點、工具呼叫從 38.5 增到 86.9 次;40 萬篇只剩 37.5%。

其他:亞馬遜的 [Keyword search is all you need](https://arxiv.org/abs/2602.23368)(5 個小文件集,多數指標仍是 RAG 較高)、[GrepSeek](https://arxiv.org/abs/2605.29307)。Anthropic 的 Boris Cherny 在[訪談](https://www.latent.space/p/claude-code)說 Claude Code 從 RAG 改為 agentic search 後好很多,**沒有公開數據**。

## 六、支持 semantic 或 hybrid 的證據

![BrowseComp-Plus 上把索引單位從整份文件換成段落後,BM25 與 dense 的排名翻轉](assets/agentic-retrieval-2026/fig2-unit-flip.png)

- [Revisiting Text Ranking in Deep Research](https://arxiv.org/abs/2602.21456)(SIGIR 2026):上圖。BrowseComp-Plus 原本最常被引用的「dense 大勝」,和切段方式、BM25 參數高度相關。
- [LongMemEval 原論文](https://arxiv.org/abs/2410.10813):單次檢索下 dense 明顯優於 BM25。
- [Small Agents with Semantic Search](https://arxiv.org/abs/2610.05099)(LightOn,**自家工具**):小於 2B 的模型,檔案層級 F1 語意較高;函式層級反而 grep 較高。
- [How Much Do Structural Tools Help](https://arxiv.org/abs/2610.33958):9 個開源模型,7 個因 embedding 搜尋提升約 6 至 10 點;code graph 幾乎沒加成。
- [Cursor](https://cursor.com/blog/semsearch)(廠商,樣本數未公開):加語意搜尋後問答準確率平均 +12.5%。2026-07 其員工在[官方論壇](https://forum.cursor.com/t/what-do-you-think-about-cursor-removing-the-codebase-indexing-settings/165899)表示正改以 grep 式檢索為主(新方案仍是本機索引)。

## 七、語料一大會怎樣

![語料從 1,144 篇放大到 511,959 篇時三種方法的分數](assets/agentic-retrieval-2026/fig3-scaling.png)

![每題 token 與 51 萬篇時的分數比較](assets/agentic-retrieval-2026/fig4-tokens.png)

來源 [BM25 Wins at Scale](https://arxiv.org/abs/2607.26497):約 1,000 萬 token 以上 BM25 超過 grep agent;全量時 agent 掛上 BM25(69.4)勝過單次 BM25(54.8)與純檔案 agent(36.9)。限制:單一合成語料、單一閱讀模型、embedding 用小模型。

## 八、程式碼任務:端到端差不多

![SWE-bench Verified 上四種檢索的解題率與 token 用量](assets/agentic-retrieval-2026/fig5-code.png)

- [Agentic-Grep](https://arxiv.org/abs/2612.13150):grep、BM25、dense 解題率 59.0 / 59.0 / 58.2,差在成本。
- [Embeddings vs. Grep](https://arxiv.org/abs/2611.20455):dense 在程式搜尋的優勢很大部分來自評測設定與查詢缺少稀有識別字。預先登記的測試集(539 題)nDCG@10:BM25 0.432、dense 0.533、兩者融合 0.551、融合「LLM 補識別字後的 BM25」0.578。標題的 grep 在文中主要指 BM25 類方法。

## 九、為什麼結論會打架

```mermaid
mindmap
  root((同一題<br/>不同答案))
    語料
      大小
      有沒有稀有詞
      索引切成段落或整篇
    查詢
      人寫或 agent 改寫
      同義改寫多不多
    模型
      大模型會反覆換詞
      小模型較依賴語意搜尋
    Harness
      結果直接給或寫檔
      工具介面與截斷長度
    評測
      單次檢索指標
      最終任務成功
      題數太少
```

兩個常被忽略的點:

- [BRIGHT](https://arxiv.org/abs/2407.12883):用原始問題時 BM25(14.5)輸給大型 dense;改用模型寫的推理步驟當查詢,BM25 升到 27.0、成為第一。**agent 會改寫查詢,正好補上 lexical 的弱點。**
- [LIMIT](https://arxiv.org/abs/2508.21038)(DeepMind):單向量 embedding 有表達上限,BM25 在該資料集很強;但**同義詞版本 BM25 掉超過 89%**。它不是「grep 比較好」的證據。

## 十、hybrid 的幾種接法

```mermaid
flowchart TB
    subgraph F["① 分數融合"]
      F1["BM25"] --> R["RRF 合併排名"]
      F2["dense"] --> R
    end
    subgraph G["② 先圈範圍再細查"]
      G1["檢索器挑出子語料"] --> G2["agent 在裡面 grep、讀檔"]
    end
    subgraph H["③ 相關性引導 grep"]
      H1["embedding 決定掃描順序"] --> H2["ripgrep 結果重排"]
    end
```

| 接法 | 代表 | 回報的效果 |
|---|---|---|
| ① 融合 | Embeddings vs. Grep | nDCG@10 比單一方法高 |
| ② 圈範圍 | [RISE](https://arxiv.org/abs/2606.06880)、[DR-DCI](https://arxiv.org/abs/2606.14885) | RISE 與純 shell 同為 78%,成本約四分之一 |
| ③ 引導 | [RARG](https://arxiv.org/abs/2607.24223) | 100 題:84% 對 78% |

融合的增益常只有幾個百分點,別期待翻倍。

## 十一、怎麼選

```mermaid
flowchart TD
    Q1{"語料大約多大"} -->|"幾百個檔、遠小於 1,000 萬 token"| G["agent + ripgrep<br/>免索引,先上"]
    Q1 -->|"更大"| Q2{"使用者措辭和文件差很多嗎"}
    Q2 -->|"不多,有代號、函式名、錯誤碼"| B["agent + BM25<br/>需要時再 grep 細查"]
    Q2 -->|"很多,客服、跨語言"| H["BM25 + dense 融合<br/>再視需要重排"]
    G --> M["收集搜不到的案例"]
    B --> M
    H --> M
    M --> E["用自己的模型、harness、資料<br/>固定其他條件只換檢索器"]
```

「1,000 萬 token」取自單一研究的交叉點,只能當起始值。

## 應用案例

1. **本知識庫(約 560 篇筆記)**:屬小語料,agent + ripgrep 合理;[[hybrid-search-nim-embedding-bm25-rerank-knowledge-base-eval]] 的實測顯示困難題庫加向量與重排後 R@1 由 0.96 到 1.00,增益小但真實。
2. **公司 80 萬份工單**:不要讓 agent 逐檔掃。先建 BM25,agent 拿排名結果後只讀前幾份;使用者說法雜時加向量融合。
3. **自己做 A/B**:取 100 題真實失敗案例,固定模型與提示,只換檢索工具,同時記正確率、token、耗時。題數少時,差 3 題以內當作沒差。

## 附錄:查證紀錄

- 已核實:本篇引用的主要數字逐項對回下載的論文文字;原論文兩張主表的落差已回原文確認。
- 部分核實:多數論文只讀摘要與相關表格;廠商部落格與論壇由網頁抓取工具轉述。
- 未能核實:Letta 的檔案系統 benchmark(網站拒絕抓取)、Augment 官方評測(沒找到)。
- 仍缺的研究:同一個前沿模型與 harness、大型多 repo、多次重跑、只換 grep / BM25 / hybrid 的端到端比較;索引過期對 agent 正確率的影響。

## 相關筆記

- [[large-scale-retrieval-database-architecture-index-quantization-diskann]] — 這些檢索器底層怎麼建
- [[grep-vs-vector-agentic-search]] — 本篇起點的原論文筆記
- [[graphrag-evolution-2026-graphrag-zero-independent-benchmarks]] — 圖結構檢索這半年的變化
- [[hybrid-search-nim-embedding-bm25-rerank-knowledge-base-eval]] — 本庫自己的 hybrid 實測
- [[vectorless-rag-structure-navigation]] — 靠文件結構導航的另一條路
- [[deepseek-search-fetch-api-agent-evidence]] — agent 搜尋 API 的證據呈現
- [[milvus-architecture-vector-database]] — 向量資料庫內部架構

## 來源

- [Is Grep All You Need?(arXiv:2605.15184)](https://arxiv.org/abs/2605.15184)、[Semantic Scholar 引用清單](https://api.semanticscholar.org/graph/v1/paper/arXiv:2605.15184/citations)
- 引用者:[2605.29307](https://arxiv.org/abs/2605.29307)、[2606.06880](https://arxiv.org/abs/2606.06880)、[2606.14885](https://arxiv.org/abs/2606.14885)、[2606.22417](https://arxiv.org/abs/2606.22417)、[2608.01507](https://arxiv.org/abs/2608.01507)、[2608.06305](https://arxiv.org/abs/2608.06305)、[2610.26836](https://arxiv.org/abs/2610.26836)、[2610.41172](https://arxiv.org/abs/2610.41172)、[2612.21129](https://arxiv.org/abs/2612.21129)
- 相關研究:文中各連結
- [Hacker News 討論串](https://news.ycombinator.com/item?id=48460863)(個人經驗,無可重現數據)
