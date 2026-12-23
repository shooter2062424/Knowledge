# KV Cache:每個 LLM 背後那個看不見的把戲

**主題分類:** AI / LLM 架構與推論
**來源:** YouTube 影片〈KV Cache: The Invisible Trick Behind Every LLM〉(Adam Rosler,2026-05-03,約 6.5 分;本筆記依完整逐字稿整理)
**整理日期:** 2026-05-25

---

## 重點整理

- KV Cache 把同一次請求內已算過的 K、V 存在 GPU 記憶體,新 token 只算自己的那一對再對整個堆疊跑注意力,省掉 decode 的重複矩陣乘法;代價是記憶體隨上下文長度與並行使用者數成長(§6、§7)。
- 每 token 的 KV 大小取決於層數、KV 頭數、head dim 與精度。Llama 2 70B(80 層、8 組 KV 頭、head dim 128、fp16)約 0.31 MiB/token,10 萬 tokens 約 31 GiB;沒有 GQA 的話同一模型約 2.5 MiB/token(依公開 config 推算)。
- GQA 把 KV 頭數壓到分組數(64 頭分 4 組,KV 記憶體約 1/16),但算力不減;Sparse Attention 才是減算力:MiniMax 的 MSA 以 128-token 區塊、每個 GQA 組保留 top-16 區塊,可見 token 上限 2,048(已對照 arXiv 全文)(§10)。
- Sparse Attention 的評分層仍要看全部 token,所以塞進去的無關內容不會免費;「評分層約為主注意力十分之一」只是影片轉述(未證實)。DeepSeek DSA 的 K = 2048 也未能核實。
- 1M 上下文是疊出來的:KV Cache 省重算 → GQA 砍記憶體 → Sparse Attention 砍算力 → 評分層再套 GQA;只是把常數壓低,根本問題沒有消失。
- Prompt caching 是 KV Cache 的跨請求版,只能命中「從第一個 token 起完全相同」的前綴。Anthropic 官方拼接順序為 tools、system、messages,改工具定義會使整個快取失效(已核實)。
- 價格:讀取價一般模型 0.1×、Opus 5.5 與 Sonnet 5.5 為 0.05×、Fable 5.1 與 Mythos 5.1 為 0.025×;寫入 5 分鐘 TTL 為 1.25×、1 小時 TTL 為 2×,所以第一次呼叫比不快取更貴,要靠後續命中才回本。影片的「$1 對 5 美分」是示意數字,不是官方定價。
- 低於模型最短可快取長度(512 至 4,096 tokens,依模型)時不報錯也不快取,上線前要用 API 回傳的快取讀寫 token 數確認真的命中。
- 實務心法:穩定內容放前面、使用者問題放最後;只追加不修改歷史;壓縮上下文要算代價(壓完第一輪得重寫快取)。

---

## 1. 開場謎題

同一個 prompt、同一個模型:**第一次呼叫花 $1,第二次只花 5 美分(便宜 20 倍;影片的示意數字,非官方定價)**。原因是現代 AI 推論最重要的把戲之一,而它的底層概念 **比 Transformer 還老**。

---

## 2. 背景:訓練平行、推論卻是循序的

- 2017 年前,語言模型 **一個字一個字** 處理句子,訓練很慢。
- 〈Attention is all you need〉(2017)讓 **每個字能平行地看所有其他字**,訓練大幅加速。
- **但代價:推論(生成回應時)仍是循序的**——每個新字都依賴前面的字。所以推論時 Transformer 失去了它被設計出來的平行性。

---

## 3. 三個必備詞彙

1. **Token:** 文字的片段(有時整個字、有時碎片)。送 prompt 時模型先切成 tokens。
2. **Embedding:** 每個 token 轉成約 **4,000 個數字**。這些數字來自模型檔裡的一張大表(每個詞一列),值是 **預訓練** 學來的。所以對模型而言,「cat」不是文字,是 4,000 個數字。
3. **點積(dot product):** 把 embedding 想成 4,000 維空間裡的箭頭;兩箭頭點積得一個數——**對齊→大正值、垂直→0、相反→負值**。預訓練會把相關概念推到相似方向(cat≈kitten,cat≠yacht),於是「兩字多相關」就化簡成「箭頭多對齊」。(向量相似度搜尋引擎從 1970 年代就在用。)

---

## 4. 注意力機制:Key 與 Value

每個 token 從自己的 embedding 算出兩個向量,因為它扮演兩種角色:

- **Key:** 「如果你看我,我宣傳什麼」。
- **Value:** 「如果你選我,我實際貢獻什麼」。

兩者各由一個 **預訓練學到的矩陣** 乘上 embedding 得到(注意力有兩個矩陣,一個產 K、一個產 V)。拆成兩角色,讓模型能「宣傳的」與「貢獻的」不同。

**預測下一個字:** 拿新的 **query** 去和先前每個 key 做點積 → 得分數 → 用分數加權對應的 values → 加總,這個總和就是預測下一字的輸入。

> 例「the cat sat」:cat·the=0.2、cat·cat=0.8、cat·sat=0.7。

---

## 5. 隱藏成本與浪費

- 4,000 維 embedding × (4,000×4,000) 矩陣 = **1,600 萬次乘法**;模型有 **40 層**疊起來,每層各做注意力 → 光算 keys 就 **每 token 6 億次乘法**,values 同樣多 → **設定一個 token 的注意力約 20 億次運算**。
- **天真做法:** 每生成一個新 token,就把 **整段前文的 K、V 全部重算**——同樣的輸入過同樣的矩陣產同樣的輸出。到第 1,000 個 token,「the」的 key 已被重算約 1,000 次 → **數千億次相同的乘法**。

---

## 6. 解法:Memoization → KV Cache

- 這種浪費在 **1968 年** 就被注意到,Donald Michie 稱解法為 **memoization**:存下答案,別算第二次。
- 套到注意力上就是 **KV Cache**:把先前 tokens 的 K、V **存在 GPU 記憶體** 的堆疊裡。每生成一個 token 就把它的 K、V 加進堆疊;下一個 token **只算新的那一對**,再對整個堆疊跑注意力。
- **為何快取 K、V 而不是 embedding?** embedding 很便宜,貴的是把 embedding 變成 K、V 的矩陣乘法——**快取昂貴的中間產物,而非輸入**。沒有這招,生成成本大約要 **多 1,000 倍**。

```mermaid
flowchart LR
    T["新 token 的 embedding"] --> N["只算這個 token<br/>的新 K、V"]
    N --> S["加入 GPU 記憶體中的<br/>K/V 堆疊"]
    S --> A["對整個堆疊跑注意力<br/>→ 預測下一字"]
```

---

## 7. 新瓶頸:記憶體牆(Memory Wall)

- 快取住在 GPU 記憶體,**每生成一個 token 就多一筆**。以 Llama 2 70B 的公開規格(80 層、8 組 KV 頭、head dim 128、fp16)推算,約 **0.31 MiB/token**、10 萬 tokens 約 **31 GiB**(影片說的約 0.5 MB/token、50 GB 對應的設定未說明,已修正,見附錄 12.3)。且 **每個並行使用者各有一份**。
- 1995 年 Wulf & McKee 提的 **memory wall**:原文論點是處理器效能成長遠快於 DRAM 存取延遲的改善(依二手摘要,未逐頁讀原文);影片「記憶體頻寬沒有成長」是常見簡化說法(見附錄 12.3)。
- **結論金句:** 你的推論供應商賣的不是算力,是 **GPU 記憶體頻寬**。

---

## 8. Prompt Caching 與「順序」的省錢心法

- **Anthropic 2024 年** 讓快取能 **跨 API 呼叫重用**,稱為 **prompt caching**:送出與近期請求 **相同的前綴**,供應商就把你的 KV cache 留在 GPU 記憶體,只對它跑注意力——**免矩陣乘法、免設定成本**。第一次呼叫付錢建快取(官方定價下寫入比一般輸入更貴,1.25× 或 2×),之後命中只是「租用」(讀取價 0.1× 以下)→ 這就是影片「5 美分 vs $1」示意的由來,要靠後續命中才回本(見附錄 12.2)。
- **實務鐵則:順序很重要。**
  - 把 **穩定的東西放最前(底部)**:system prompt、工具定義、檢索到的文件。
  - 把 **使用者真正的問題放最後**。
  - 原因:**後面位置的 K/V 依賴模型對前面每個位置、每一層的處理**;只要改動前綴的任何東西,從那點往上的所有快取都 **失效**。
  - 把使用者問題放最前 → 每次請求都炸掉快取;放最後(tail-load)→ 快取免費重用。**相同 tokens、不同順序,agent 迴圈推論可便宜 10 倍。**
- **長上下文為何慢?** 不是模型「想得更用力」,而是 **快取更大**。

> 與本 repo 關聯:這解釋了 [[claude-md-12-rules]] 為何強調 token 預算、[[markdown-agent-memory]] 的「漸進式上下文披露」與 [[12-factor-agents]] 的「掌握上下文窗口」——穩定前綴 + 尾載查詢能大幅省下推論成本。

---

## 9. 應用案例:設計一個會省錢的客服機器人

**情境:** 做一個吃「公司 FAQ + 工具說明 + 使用者問題」的客服 agent,每天上萬次呼叫。

- **照「順序」排 prompt:** 把 **不變的部分放最前**——system prompt、工具定義、整份 FAQ 文件;**使用者的問題放最後**。
- **開 prompt caching:** 因為前綴(system+FAQ)每次都一樣,供應商把這段的 KV cache 留在 GPU 記憶體,**第二次起免重算**,只對「新問題」那幾十個 token 跑注意力 → 每次呼叫便宜一個量級(對應第 8 節的 5 美分 vs $1)。
- **反例(常見錯誤):** 把使用者問題或時間戳放在 **最前面** → 每次前綴都變 → **整段 cache 失效**、每次都全額重算,帳單暴增。
- **長對話/agent 迴圈:** 每多一輪 cache 變大(第 7 節),所以要主動 **修剪過時訊息**(對應 [[markdown-agent-memory]] 的「縮減」與 [[12-factor-agents]] F3「掌握上下文窗口」),避免 context 越拖越慢越貴。

> 一句話落地:**穩定前綴 + 尾載查詢 + 修剪歷史** = 同樣的模型、同樣的答案,推論成本可差 10 倍。

---

## 10. ⭐⭐⭐ 撞上記憶體牆之後:1M 上下文是怎麼做出來的(2026-09-06 增補,來源:程序員老王)

§7 停在「記憶體牆」這個壞消息。這一節補上**後續的兩級解法** ——
**GQA 砍記憶體、Sparse Attention 砍算力** —— 以及為什麼「一百萬上下文」在 2026 年變成旗艦機的門檻。

> 起點很直白:**GPT-3 時代上下文只有約 2,000;現在一個模型沒有一百萬,不敢自稱旗艦。**
> 但這不是免費的 —— **DeepSeek 的 DSA、MiniMax 的 MSA、Kimi 的架構,全都是專門為此設計的。**

### 10.1 先把兩個成本分開:算力 vs 記憶體

⚠️ 這兩件事常被混為一談,但它們的解法完全不同。

| 成本 | 從哪來 | 增長方式 |
|---|---|---|
| **① 算力** | 生成**每一個** token,都要拿最後那個 token 的 Q 去和**前面所有** K 算相關性 | ⚠️ **與輸入總長度成正比** —— 上下文 1 要 1 單位,**上下文 100 萬就要 100 萬單位** |
| **② 記憶體** | KV Cache 本身,而且**每一層、每一個注意力頭都有一份** | ⚠️ 上下文越長,要快取的 K/V 越多 |

⭐ 而 §6 的 KV Cache **只解掉了①的一部分**(不用重算舊 token 的 K/V),
**代價是直接把②變成新的瓶頸** —— 這正是 §7 記憶體牆的由來。

### 10.2 ⭐ 一個 §6 沒講清楚的細節:為什麼只快取 K 和 V,不快取 Q?

> **因為 Q 只在「生成下一個 token」時被用一次,用完就可以丟。**
>
> 以「我是老王」為例:「老王」的 Q 值只用來算出下一個字,之後永遠不會再被用到 ——
> **快取它沒有意義。**
>
> 而 K 和 V 不同:**每生成一個新 token,都要重新拿它們來比對一次。**

### 10.3 ⚠️ 多頭注意力把記憶體問題乘上幾十倍

單一注意力層只代表 token 之間的**一種**關係。但關係顯然不只一種 ——
「老王」和「我」之間可以是**指稱關係**,也可以是**主詞與受詞**的關係。

所以需要多條通路,這就是**[[multi-head-attention-explained|多頭注意力]]**。

> ⚠️ **如今大多數大型模型有數十個注意力頭,通常 32、64 甚至更多。**
> 不做最佳化的話,**VRAM 用量與算力需求會直接翻上十倍量級** ——
> **這就是長上下文模型通常非常昂貴的原因。**

### 10.4 ⭐⭐ 第一級解法:GQA —— 砍記憶體

**觀察:** 從整體看所有注意力頭,會發現 **Q、K、V 的重要程度並不相同**。

⭐ 影片給的直覺解釋很好用:

| | 它描述什麼 | 穩不穩定 |
|---|---|---|
| **K 和 V** | **token 本身的內在屬性** ——「老王」是名詞、是受詞、是指稱對象 | ⭐ **本質上是穩定的** |
| **Q** | **這一次我們用什麼視角看這個詞** —— 是要看指稱關係,還是語法結構 | ⚠️ 每個頭、每個情境都不同 |

**所以最關鍵的參數是 Q**:即使 K 和 V 變化很小或保持不變,只要 Q 不同,
**仍然可以做到不同的頭關注不同面向。**

```mermaid
flowchart TB
    subgraph MHA["傳統多頭注意力(MHA)"]
        Q1["Q x64"] --- KV1["K,V 各 64 組"]
    end
    subgraph GQA["分組查詢注意力(GQA)"]
        Q2["Q x64<br/>全部保留"] --- KV2["K,V 只留 4 組<br/>每 16 個頭共享一組"]
    end
    MHA -->|"記憶體降到 1/16<br/>輸出品質無顯著影響"| GQA
```

**具體算法:** 64 個頭原本要存 64 組 K 和 V;**分成 4 組、每組 16 個頭共享一組 KV**
⇒ **記憶體用量降到十六分之一**。

> ⚠️⚠️ **但要記住 GQA 的邊界:記憶體降了,算力一點都沒少。**
> 模型仍然要算每個頭的 Q,並用 KV 算出每個 Q 的最終結果。
> **GQA 解的是 §10.1 的成本②,成本①原封不動。**

### 10.5 ⭐⭐⭐ 第二級解法:Sparse Attention —— 砍算力

**觀察來自一個很具體的實驗:** 把 GPT-2 處理「我是老王」時**第一層的 softmax 結果**攤開來看 ——

> **絕大多數結果都非常非常接近 0%。**

⭐ 而注意力的最後一步是**加權求和**,所以:

> **把 V 乘上一個接近 0% 的數字再加進去,對最終結果的影響非常非常小。**
> **但 AI 仍然得逐一把它們算出來 —— 這是對算力的巨大浪費。**

**於是問題變成:能不能在注意力啟動之前,就把那些幾乎沒有貢獻的 token 過濾掉?**

```mermaid
flowchart LR
    A["全部 token"] --> B["額外加一層<br/>較小的評分注意力"]
    B --> C["每個 token 得到<br/>一個重要性分數"]
    C --> D["只挑分數最高的 N 個"]
    D --> E["送進主注意力機制"]
    A -.->|"⚠️ 但評分層<br/>仍然要看全部 token"| B
```

⭐ 例:如果這群頭關注的是「人際關係」,那麼「我」「老王」得分會很高,
而「你好嗎」與問號的得分就相對低 —— **可以直接踢出去。**

### 10.6 DSA 與 MSA 的差別:逐 token vs 逐區塊

| | **DSA**(DeepSeek Sparse Attention) | **MSA**(MiniMax Sparse Attention) |
|---|---|---|
| **選什麼** | **個別 token** | ⭐ **先切成區塊再選區塊** |
| **區塊大小** | — | **128 個 token** |
| **區塊怎麼給分** | — | ⭐ **取該區塊內的最高分當作整塊的分數**(max-pool) |
| **選多少** | Top-K,**K = 2048 個位置** | ⭐ **每個 GQA 組各留 top-16 個區塊**,合計**上限 2,048 token 的預算**(論文為上限,非每次恰好 2,048) |

📌 **核實補充(影片未提,但很值得知道的三點;2026-11-07 已對照 arXiv 全文核實,見 §12.3):**

1. ⭐ **MSA 會強制納入「查詢所在的那個本地區塊」** —— 不論它分數高低。
   這是很合理的工程保險:**離你最近的上下文不該因為評分失準而被丟掉。**
2. ⭐⭐ **MSA 的評分分支不是憑空猜的,它被訓練過:**
   用 **KL 對齊損失**,讓索引分支的區塊分數分布,去對齊主分支**實際的注意力分布** ——
   **也就是說,選擇器學的是「精確注意力原本會想要哪些區塊」。**
3. **MSA 的結構:** 索引分支與主分支**共用同一套 GQA 骨幹**;
   索引分支為**每個 GQA 組加一個 index-query head**,再配**一個共享的 index-key head**。

> ⭐ 兩者的共同骨架是一樣的:**輕量索引器打分 → top-k 選擇 → 只對選中的部分算注意力。**
> 差別只在**顆粒度**(token vs 區塊)與**是否按 GQA 組分別選**。

📎 DeepSeek 這條線的演進(MLA → DSA → V4 的記憶體實縮)見 [[deepseek-v4-engineering]]。

### 10.7 ⚠️⚠️ 但問題並沒有消失,只是搬家了

這是影片最誠實的一段,也是最容易被跳過的:

> **主注意力的算力被控制住了,但問題轉移到了評分注意力身上 ——
> 它難道不需要接收所有 token 才能打分嗎?**
>
> **完全正確,情況確實如此。**

那為什麼還可行?

| 為什麼可控 | 說明 |
|---|---|
| **① 功能簡單得多** | 評分層**不生成後續 token**,只對現有 token 打分 |
| **② 規模小一個量級** | ⭐ **影片說通常是主注意力的十分之一或更少**(未證實) |
| **③ 可以再套一次 GQA** | 每個主注意力層都有自己的評分層 ⇒ **把這些評分層分組合併,再省一次記憶體** |

```mermaid
flowchart TB
    A["成本① 算力<br/>與上下文長度成正比"] -->|"Sparse Attention"| B["主注意力的<br/>token 數維持穩定"]
    B --> C["⚠️ 但評分層仍需看全部 token"]
    C -->|"規模小一個量級<br/>+ 對評分層再套 GQA"| D["總消耗回到可控範圍"]
    E["成本② 記憶體<br/>KV Cache x 頭數"] -->|"GQA"| F["K,V 分組共享<br/>降到 1/16"]
```

> ⭐⭐ **所以「1M 上下文」不是某一個聰明的招式,是三層疊起來的結果:**
> **KV Cache(§6)省重算 → GQA 砍記憶體 → Sparse Attention 砍算力 → 再對評分層套 GQA。**
>
> ⚠️ 而且**仍然沒有解決根本問題** —— 只是把每一層的常數壓下來。
> **相關技術遠未到極限,架構還在持續被最佳化。**

### 10.8 應用案例:這一節怎麼改變你的實務判斷

#### ① 「長上下文變便宜了」要分開看是哪一種便宜

| 廠商說的 | 實際降的是 |
|---|---|
| 「支援 1M 上下文」 | ⚠️ **只說明它跑得動,沒說它便宜** |
| 「KV cache 記憶體減少」 | **GQA 這一路** —— 影響的是你能開多少並行、多長的對話 |
| 「長上下文推論加速」 | **Sparse Attention 這一路** —— 影響的是每個 token 的延遲與單價 |

📎 §8 的 **prompt caching** 又是另一條路(跨呼叫重用),三者互不取代。

#### ② ⭐ 為什麼「塞滿 1M 上下文」仍然不是好主意

即使有 Sparse Attention,**評分層還是得看過你塞進去的每一個 token**(§10.7)。
所以:

> **你塞進去的無關內容,不會因為「反正它會被過濾掉」而免費。**
> 它至少要付一次評分的成本,而且**還在跟真正相關的內容搶那 2,048 個名額。**

⭐ 這給了 §9「修剪過時訊息」一個更硬的理由:
**不是為了省 context window 的位置,是因為雜訊會稀釋 top-k 的選擇品質。**

#### ③ 讀架構公告時該問的三個問題

1. **它砍的是記憶體還是算力?**(GQA 系 vs Sparse 系)
2. **稀疏的顆粒度是 token 還是區塊?** 區塊大 ⇒ 更省、但可能連帶拖進不相關的鄰居。
3. **選擇器是怎麼訓練的?** ⭐ MSA 用 KL 對齊主分支的真實注意力分布 ——
   **一個沒被訓練過的選擇器,就只是另一種猜。**

---

## 11. Prompt Cache 與 KV Cache 到底是什麼關係(2026-11-06 增補,來源:軒轅的編程宇宙)

> 來源:軒轅的編程宇宙〈Prompt Cache 與 KV Cache 的關係〉(`Hr-82fWJyWE`,2026-10-08,約 9.7 分鐘,自動字幕)。承接 §8:補上「為什麼只能快取前綴」的機制,以及 Agent 開發的四條穩定前綴守則。

### 11.1 一句話區分

- **KV Cache = 這一次請求內別重複算**;**Prompt Cache([[vllm-pagedattention-engine-parameters-xiaobai-debug|前綴快取]])= 這一次和上一次請求別重複算**。
- 兩者快取**同一種東西**:每一層、每個歷史 token 的 K 和 V(存的不是那段文字,而是文字算出來的 K/V)。Prompt Cache 就是 KV Cache 的跨請求版。

| 面向 | KV Cache | Prompt Cache |
|---|---|---|
| 範圍 | 單次請求內(生成第 8 個 token 重用前 7 個) | 不同請求之間(重用上次的開頭) |
| 省在哪 | 主要省 **decode**(輸出更快) | 主要省 **prefill(預填充)**:前綴越長省越多,使用者感受是首字更快 |
| 誰管、怎麼收費 | 推理引擎內部,使用者無感 | 服務端要決定保留多久、存哪、命中怎麼算錢,各家做成明碼標價功能(命中價常只有一般輸入價約十分之一) |

### 11.2 為什麼只能是「前綴」

因果注意力下,一個 token 的 K/V 只取決於**它自己與它前面所有 token**。兩次請求只要開頭一字不差,那一段 K/V 必然相同;反之第 100 個 token 改一個字,第 100 個之後的所有 K/V 全部作廢。**只能命中「從第一個 token 起完全相同」的那一段。**

### 11.3 ⭐⭐ Agent 開發的四條守則

每次工具呼叫都是一個**全新請求**,要重送系統提示詞、工具定義、全部歷史與工具結果;跑幾十輪後大部分輸入 token 是上一輪已送過的。命中快取,就只為最後新增的一小段付全價。

```mermaid
flowchart LR
    A["請求 N<br/>工具 + 系統 + 歷史 + 新訊息"] -->|"前綴一致"| B["請求 N+1<br/>前綴命中快取,只為尾巴付全價"]
    A -->|"中間改一個 token"| C["請求 N+1<br/>從改動處起全部重算"]
```

1. **靠前的部分保持不變**:系統提示詞不要塞每次都變的東西(使用者 ID、手機號、時間戳)。影片的觀點:API 裡工具定義、系統提示詞、歷史是不同欄位,欄位誰先誰後不重要,因為伺服器會依自家固定模板拼成一條 token 序列,**快取比對的是拼好之後的序列前綴**;重點是靠前部分每次一致。影片舉 Anthropic 文件:拼接順序為 工具、系統提示詞、訊息。
2. **工具定義不要動**:它是整個前綴的地基。有框架動態增減工具,或把工具從無序集合取出導致順序時變,對人是同一批工具,對快取是全新前綴。
3. **只追加、不修改歷史**:作者自述踩坑,為省 token 把「最近幾輪以外」的超長工具參數與結果截斷。但「最近幾輪」是[[agent-memory-eight-strategies-window-to-memoryos|滑動窗口]],每多一輪就有一輪掉進截斷範圍,**內容一改,從該位置起全部快取失效**。取消截斷後命中率上升,上下文更長、帳單反而更低。要補新指令就追加新訊息,不要回頭改。
4. **壓縮上下文要算代價**:壓縮把前面幾十輪換成摘要,從被替換處起前綴全變,壓縮後第一輪基本得重寫快取。別太頻繁,累積到一定長度再做一次大的,壓完後讓新前綴穩定。**中途換模型、改推理強度在很多廠商也會讓快取失效。**

> 結論(影片):上下文短一點不一定更省錢,**前綴穩住了,長一點反而更便宜**。與 [[token-saving-three-moves-context-control]]、[[context-engineering-processing-vs-thinking]] 互補:那兩篇偏砍 token,本節提醒**砍法本身可能破壞快取**。

### 11.4 小結:哪些說法站得住

- Anthropic 官方一般模型的讀取價為基礎輸入價 0.1×,但 Opus 5.5、Sonnet 5.5 為 0.05×,Fable 5.1 / Mythos 5.1 為 0.025×;影片說的「約十分之一」只適用一般模型(詳附錄)。
- Anthropic 的拼接順序為 tools、system、messages(官方文件原文,已核實)。
- 改 thinking 設定或 `output_config.effort` 會使 message 區塊失效(官方已寫明);「中途換模型也會失效」未能於官方頁面核實(未證實)。
- 「存的是 K/V 不是文字」「只能命中前綴」機制正確,與 §6、§8 一致。

### 11.5 應用案例

- **客服 Agent 帳單診斷**:命中率只有 20% 時依序檢查:系統提示詞是否含時間戳?工具清單是否每次排序不同?歷史是否有滑動窗口式截斷?逐一修掉後輸入成本可顯著下降。
- **把「現在時間」移出前綴**:需要時間就放在最新一則使用者訊息尾端,不要放系統提示詞開頭。
- **壓縮策略**:設「超過 N token 才一次壓成摘要並固定住」,而不是每 5 輪壓一次。

> 該片僅有自動字幕,同音字誤差多,已校正:「Pronocache / Proncash」=Prompt Cache、「钱罪/钱追」=前綴、「profile」=prefill(預填充)、「研码注意力」=因果(掩碼)注意力、「摄像手册」=飼養手冊、「Ansarapic」=Anthropic。

### 11.6 實務補充:三個容易忽略的實務點

1. **先看門檻再談快取**:同一份 FAQ,在最短可快取長度以下的模型上,開快取也沒有效果(附錄 12.2)。做成本試算前,先用一次呼叫看快取寫入/讀取 token 數。
2. **1 小時 TTL 是寫入加倍的賭注**:寫入 2× 只在同一前綴會被讀取多次時才划算。低頻客服、一次性批次任務用預設 5 分鐘即可。第三方部落格的回本估算(約 2.1× 對 2.0×)未經官方核實,僅供參考。
3. **讀取價隨模型不同**:同樣 90% 的折扣寫法不能直接套用到新模型,換模型前要重看定價表(附錄 12.2 的 0.05× 與 0.025×)。

## 附錄:查證紀錄(2026-11-07 核實增補)

以下小節編號沿用原 §12,正文中的「附錄 12.x」指此處。

本節以一手來源與影片畫面逐項核對 §1–§11 的主要主張,並補上影片沒講、但實務上會踩到的細節。原有內容未刪,只在需要處加註。

### 12.1 影片畫面核對(`transcript_tools.py` 定位 + 截圖讀圖)

| 影片時間 | 影片說法 | 畫面所見 | 狀態 |
|---|---|---|---|
| [0:09] [連結](https://www.youtube.com/watch?v=Hr-82fWJyWE&t=0s) | 命中快取價「只有正常輸入價的 10 分之 1」 | [0:12] 的 API 價格卡,「命中緩存」進度條只填到 1/10,為示意圖,未標模型 | 畫面為示意,數值未由畫面證實 |
| [5:30] [連結](https://www.youtube.com/watch?v=Hr-82fWJyWE&t=320s) | 服務端按自家固定模板把請求拼成一條 token 序列 | [5:31] 畫面:請求 JSON → 「固定模板」→ 模型 | 與官方文件相符(§12.2) |
| [5:41] [連結](https://www.youtube.com/watch?v=Hr-82fWJyWE&t=331s) | Anthropic 拼接順序為工具、系統提示詞、消息 | 畫面未直接顯示順序文字;[5:58] 的示意是「工具 / 系統提示詞 / 歷史 / 新消息」四欄 | 順序以官方文件為準(已核實) |
| [5:57] [連結](https://www.youtube.com/watch?v=Hr-82fWJyWE&t=347s) | 系統提示詞不要放用戶 ID、手機號、時間戳 | 畫面列出「用户ID」與「随机数」兩個動態值,標為會讓快取失效的內容 | 畫面佐證 |
| [6:36] [連結](https://www.youtube.com/watch?v=Hr-82fWJyWE&t=386s) | 第三條:只追加不修改歷史 | 影片講者自述「截斷超長工具結果 → 命中率掉、取消截斷後帳單反降」,未附數據 | 個人經驗,未能核實 |

> 畫面檔為 `review/frames_j44` 暫存,未進版控。

### 12.2 官方文件核實(Anthropic Prompt caching)

依 `platform.claude.com/docs/en/build-with-claude/prompt-caching`(原 `docs.anthropic.com` 網址會 301 轉址)。

| 主張 | 狀態 | 官方原文/依據 |
|---|---|---|
| 前綴順序 tools → system → messages | ✅ 已核實 | 「Cache prefixes are created in the following order: `tools`, `system`, then `messages`.」 |
| 改工具定義(名稱、描述、參數)使整個快取失效 | ✅ 已核實 | 「Modifying tool definitions (names, descriptions, parameters) invalidates the entire cache.」 |
| 改系統提示詞使 system 與 messages 快取失效 | ✅ 已核實 | 官方以 web search / citations 開關為例,說明會修改 system prompt |
| 改 `tool_choice`、加減圖片 | 補充 | `tool_choice` 只影響 messages 區塊;圖片增減影響 messages 區塊(影片未提) |
| 改 thinking 設定或 `output_config.effort` 使 messages 區塊失效 | ✅ 已核實 | 「changing it always invalidates message blocks」 |
| 讀取價 | ⚠️ 需修正 | 一般模型 0.1×;Opus 5.5、Sonnet 5.5 為 0.05×;Fable 5.1 / Mythos 5.1 為 0.025× |
| 寫入價 | 補充(影片未提) | 5 分鐘 TTL 寫入 1.25× 基礎輸入價;1 小時 TTL 寫入 2× |
| 預設 TTL | 補充(影片未提) | 預設 5 分鐘,每次命中免費刷新;計時從請求開始而非回應結束 |
| 最短可快取長度 | 補充(影片未提) | 依模型為 512、1,024、2,048 或 4,096 tokens;**低於門檻不報錯、也不快取** |
| 需要 `cache_control` 才會寫入快取 | 補充(影片未提) | 可用頂層自動快取,或在區塊上明確標記;「Cache writes occur only at your breakpoint」 |
| 2024 年推出 | ✅ 已核實 | 2024-08-14 公開 beta,首批支援 Claude 3.5 Sonnet 與 Claude 3 Haiku(媒體報導,官方公告頁轉址未讀到原文) |

**對 §8、§1 的修正:**
- §8 「第一次呼叫付錢建快取」在官方定價下**成立**,而且寫入比不快取更貴(1.25×/2×)。所以「第一次就省錢」並不成立,要靠後續命中才回本。
- §1 的「$1 vs 5 美分」是影片的示意數字,不是官方定價。
- §9 客服案例要加一條:**系統提示 + FAQ 若低於該模型的最短可快取長度,等於完全沒有快取,而且不會報錯**。上線前應從 API 回傳的快取寫入/讀取 token 數確認有命中。

### 12.3 論文與歷史來源核實

- **Michie 1968 memoization** — ✅ 已核實書目:Donald Michie, "'Memo' functions and machine learning," *Nature* 218, 19–22 (1968)。來源:[FOLDOC: memoization](https://foldoc.org/memoization)、[Michie 大學介紹頁](https://www.aiai.ed.ac.uk/~dm/dmcv.html)。影片與 §6 說法正確。
- **Wulf & McKee 1995 memory wall** — ✅ 書目已核實:"Hitting the Memory Wall: Implications of the Obvious," *Computer Architecture News* 23(1), 20–24(DOI [10.1145/216585.216588](https://doi.org/10.1145/216585.216588))。⚠️ **需修正**:依二手摘要,論文主張是處理器峰值吞吐量指數成長、DRAM 存取延遲改善只有線性;§7 寫的「記憶體頻寬」是常見簡化,應改為「延遲」。未逐頁讀原文。
- **Llama 2 70B 的 KV cache 大小** — ⚠️ **需修正 §7 的 0.5 MB/token**。以 [Llama 2 70B config(NousResearch 鏡像)](https://huggingface.co/NousResearch/Llama-2-70b-hf/raw/main/config.json) 的規格:80 層、64 個注意力頭、**8 組 KV 頭**、hidden size 8192(head dim = 8192 / 64 = 128)、dtype fp16。
  - 每 token KV = 2(K 與 V)× 80 層 × 8 組 × 128 × 2 bytes = **327,680 bytes ≈ 0.31 MiB**。
  - 10 萬 tokens ≈ 32.8 GB ≈ **31 GiB**(不是 50 GB)。
  - 若沒有 GQA(64 組 KV),同一模型會放大 8 倍,約 2.5 MiB/token。這正好呼應 §10.4:GQA 是把這個數字砍掉的關鍵。
- **MiniMax Sparse Attention(MSA)** — ✅ 已核實全文([arXiv 2606.13392 HTML 版](https://arxiv.org/html/2606.13392)):
  - 區塊大小 B_k = 128;每個 GQA 組保留 top-k = 16 個區塊。
  - 區塊分數用 **max-pooling**(區塊內 token 分數取最大值)。
  - 「固定 2,048 token 預算」在論文中是 **上限**(至多 2,048 個可見 token),不是每次恰好 2,048。
  - 強制納入查詢所在的本地區塊(不論分數);索引分支以 **KL 散度**對齊主分支(以 stop-gradient 的主分支為 teacher)。
  - §10.6 的表格與三點核實補充均屬實,僅「固定」需改為「上限」。
- **DeepSeek DSA 的 K = 2048** — 🔎 本次未能核實(未讀 DeepSeek-V3.2 報告全文),維持原狀,見 [arXiv 2512.02556](https://arxiv.org/pdf/2512.02556)。
- 影片說「評分層約為主注意力的十分之一或更少」 — 🔎 未能核實。

### 12.0 §11.4 核實表(原表)

| 說法 | 狀態 |
|---|---|
| 命中價約為一般輸入價十分之一 | ⚠️ **需修正(2026-11-07)**:Anthropic 官方一般模型讀取價為 0.1×,但 Opus 5.5、Sonnet 5.5 為 0.05×,Fable 5.1 / Mythos 5.1 為 0.025×。「十分之一」只適用一般模型;詳 §12.2 |
| Anthropic 拼接順序為工具、系統、訊息 | ✅ **已核實**:官方文件寫明「tools, system, then messages」(§12.2) |
| 「改推理強度會使快取失效」 | ✅ **大致已核實**:官方寫明改 thinking 設定或 `output_config.effort` 會使 message 區塊失效;「換模型」未能於官方頁面核實 |
| 「存的是 K/V 不是文字」「只能命中前綴」 | 機制正確,與 §6、§8 一致 |

## 相關筆記

- [[mflashkv-kv-cache-on-ssd-sparse-attention-xuanyuan]] — KV cache 放到 SSD:MiniMax 改模型讓索引器提前兩層決定要讀什麼
- [[vllm-explained-pagedattention-chunked-prefill-parallelism-caleb]] — vLLM 如何用 PagedAttention 與前綴快取管理 KV cache
- [[inference-12x-training-yc-paper-club-decode-batching-kv-cache-provider-gap-mia]] — 推理為何比訓練重要:解碼頻寬上限、批次、前綴快取實測與供應商差異(YC Paper Club 核實)
- [[multi-head-attention-explained]] — 多頭注意力,理解 GQA 為何能共享 K、V
- [[deepseek-v4-engineering]] — DeepSeek 的 MLA → DSA → V4 記憶體實縮
- [[open-model-attention-evolution-2026-swa-linear-sparse-compressed-gdymind]] — 2026 開源模型注意力演化:SWA / Linear / Sparse / Compressed 四條省法與 MiniMax 退回 Full 的教訓
- [[token-saving-three-moves-context-control]] — 砍 token 的三招,砍法本身可能破壞快取
- [[parallel-reconsideration-looped-drafter-speculative-decoding-gdymind]] — Parallel Reconsideration:把 Looping 用在 speculative decoding 的 drafter
- [[diffusion-gemma]] — DiffusionGemma:把「擴散」搬進語言模型,並行生成、可自我修正
- [[issue-116]] — GitHub Weekly 第 116 期:Agent 記憶 OS、超省錢 De

## 來源

- [YouTube:KV Cache — The Invisible Trick Behind Every LLM(Adam Rosler)](https://youtu.be/tGp6Ns9GtSU)(§1–§9)
- ⭐ [1M上下文的秘密 Sparse Attention, GQA, KV Cache — 程序員老王](https://www.youtube.com/watch?v=eorQWlYarJY)(2026-09-03,約 11.3 分鐘,**自動字幕**;§10 來源)
- ⭐ [Prompt Cache 與 KV Cache 的關係 — 軒轅的編程宇宙](https://www.youtube.com/watch?v=Hr-82fWJyWE)(2026-10-08,約 9.7 分鐘,自動字幕;§11 來源)
- §10 的核實來源:
  - [MiniMax Sparse Attention — arXiv 2606.13392](https://arxiv.org/abs/2606.13392)(MSA:128-token 區塊、每 GQA 組 top-16、上限 2,048 token 預算、強制納入本地區塊、KL 對齊損失)
  - [DeepSeek-V3.2 技術報告 — arXiv 2512.02556](https://arxiv.org/pdf/2512.02556)(DSA 與 Lightning Indexer)
  - [DeepSeek Sparse Attention — Sebastian Raschka](https://sebastianraschka.com/llm-architecture-gallery/deepseek-sparse-attention/)
  - 本倉庫相關筆記:[[deepseek-v4-engineering]]、[[attention-residuals]]、[[cs336-training-cost-napkin-math]](§6.2 也談 GQA)

> ⚠️ **§10 那支影片無官方字幕,逐字稿取自自動字幕**(轉錄中的「MX」為 **MiniMax**、「代幣」為 **token**、「水頭」為**注意力頭**)。
> §10.6 的精確規格(區塊大小 128、top-16、2,048 預算、KL 對齊損失、強制納入本地區塊)**已於 2026-11-07 對照 arXiv 全文核實**(2,048 為上限,見 §12.3),影片未提;
> 影片提到的「評分層約為主注意力的十分之一或更少」**仍未能核實**,以影片轉述看待。

## 來源補充(2026-11-07 核實增補)

- [Prompt caching — Anthropic 官方文件(platform.claude.com)](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)(§11.4、§12.2)
- [Anthropic 推出 prompt caching 的媒體報導 — SiliconANGLE, 2024-08-14](https://siliconangle.com/2024/08/14/anthropic-speeds-ai-model-access-times-prompt-caching)(§8、§12.2)
- [FOLDOC:memoization](https://foldoc.org/memoization)、[Donald Michie 大學介紹頁](https://www.aiai.ed.ac.uk/~dm/dmcv.html)(§6、§12.3)
- [Wulf & McKee 1995, "Hitting the Memory Wall" — DOI 10.1145/216585.216588](https://doi.org/10.1145/216585.216588)(§7、§12.3)
- [Llama 2 70B config(NousResearch 鏡像)](https://huggingface.co/NousResearch/Llama-2-70b-hf/raw/main/config.json)(§7、§12.3)
- [MiniMax Sparse Attention — arXiv 2606.13392 HTML](https://arxiv.org/html/2606.13392)(§10.6、§12.3)
- 影片畫面與時間:[YouTube Hr-82fWJyWE](https://www.youtube.com/watch?v=Hr-82fWJyWE)(§11,軒轅的編程宇宙,自動字幕;畫面截圖於 §12.1 核對)
