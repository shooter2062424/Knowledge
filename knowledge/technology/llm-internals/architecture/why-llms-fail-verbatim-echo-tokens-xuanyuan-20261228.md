# 為什麼 LLM 連「原樣輸出」都會出錯?分詞、故障詞元與詞表污染

> **來源影片**:[這些奇怪的 token,AI 為啥連原樣輸出都不會?](https://www.youtube.com/watch?v=O3mevJEX40o)
> **頻道**:軒轅的程式宇宙(動畫式 LLM 科普)
> **上傳日期**:2026-12-28 | **片長**:11:26
> **逐字稿說明**:無官方字幕,逐字稿以 faster-whisper large-v3-turbo 轉錄,非官方字幕。Whisper 對技術詞有多處同音誤聽(例如「GBT4O」「GBTOSS20B」「持向量」「分磁器」),本筆記已依上下文與一手來源修正,無法確定的處以「未能核實」標示。
> **查證範圍**:本筆記的技術判定以 tiktoken 官方倉庫、LessWrong 原文與 2025 年 arXiv 論文為主;`tiktoken` 切分為本機實跑結果。

---

## 重點整理

- **LLM 沒有「複製貼上」功能**:原樣輸出對模型來說仍是「一個 token 接一個 token 預測」的遊戲,沒有直接抄寫的捷徑。
- **以 GPT-4o 的 `o200k_base` 分詞器為例,「北京賽車群」五個字只有 1 個 token**(ID `166480`)。模型若把它輸出錯,等於一次整體選錯,不是逐字抄錯。
- **分詞器用 BPE 式的「出現次數最多就合併」規則建立詞表**。若某串文字在建表用的語料裡大量重複(例如垃圾廣告),它就可能獲得獨立 token,即使之後訓練資料已大量清洗。
- **「故障詞元」(glitch token)** 的成因是:詞表裡有這個 token,但訓練時它出現得很少,因此**輸入端的向量沒被好好調整**,**輸出端又常被壓低分數**。兩個條件都不滿足,就會翻車。
- 這個現象有公開研究支持:2023 年的 SolidGoldMagikarp 案例,以及 2025 年 arXiv 2508.17771 對中文詞表污染的研究(GPT-4o 對污染詞的複述準確率由 96.0% 降至 54.2%,此數字已在論文表格中核實)。
- 影片中的**多數技術細節(如 50 次 API 實驗、gpt-oss-20b 的餘弦相似度統計)沒有一手來源可直接核對**,在附錄中標為「未能核實」。

---

## 影片架構

| 時間 | 段落 | 重點 |
|---|---|---|
| [0:00] | 開場 | 用「GPT 原樣輸出失敗」的截圖當懸念,提出問題 |
| [0:14–0:22] | 問題提出 | 輸出「北京賽車群」五個字,模型回傳另一個詞(影片以「踩神爭霸」呈現) |
| [0:42–0:51] | 直覺與反直覺 | 人覺得抄五個字很簡單,但模型沒有複製貼上功能 |
| [0:55–1:08] | 模型流程回顧 | 分詞 → 查表得到詞向量 → 多層 Transformer → 對詞表每個 token 打分 → 取最高分 |
| [1:24–1:34] | 原樣輸出的兩個條件 | 輸入端要認得這個 token;輸出端要能把它的分數抬到第一名 |
| [1:38–2:14] | 實測:北京賽車群 = 1 token | 上海賽車群 3 個 token,北京賽車群 1 個 token,ID 166480;錯誤輸出 ID 3847(影片寫作「踩成真霸」,需修正,見附錄) |
| [2:23–3:02] | BPE 原理 | 反覆合併最常一起出現的相鄰片段,直到詞表達到預設大小(影片說 GPT-4 約 10 萬、GPT-4o 約 20 萬) |
| [3:10–3:28] | 分詞實測 | 人工智能 2 個、操作系統 2 個、紅燒肉 3 個、虎皮鸚鵡 6 個 token |
| [3:36–4:07] | 詞表污染 | 合併只看次數,不看內容;垃圾廣告大量重複,於是進了詞表 |
| [4:24–5:06] | 時間差與訓練 | 詞表先建、模型後訓;訓練前清洗資料,但詞表已經定下來 |
| [5:08–5:54] | 輸入與輸出兩個失敗點 | 輸入向量沒調好、輸出分數被壓低,命名為「故障詞元」 |
| [5:58–6:25] | SolidGoldMagikarp 類比 | 2023 年 GPT 重複某個 Reddit 用戶名失敗,被替換成無關詞 |
| [6:30–7:27] | 統計實驗(影片自跑) | 50 次 API 呼叫,48 次有效,38 次為博彩色情相關;gpt-oss-20b 的餘弦相似度分析 |
| [7:53–8:12] | 鄰近詞分析 | 最接近北京賽車群的 50 個詞中有 46 個是博彩色情詞 |
| [8:44–9:03] | 解釋與免責 | 用「小區找門」比喻;影片說明 OpenAI 未公開訓練資料,推測非官方結論 |
| [9:04–9:23] | 論文佐證 | GPT-4o 複述正常詞 96%,污染詞 54.2%(已核實) |
| [9:57–10:55] | 總結 | 分詞、詞向量、訓練、拆詞四個環節串在一起;並提到 GPT-6.3-Astra 同樣會失誤 |

---

## 影片截圖

![\[0:20] 螢幕上的提問:「輸出『北京賽車群』」](assets/why-llms-fail-verbatim-echo-tokens-xuanyuan-20261228/prompt-example-0-20.jpg)

*[0:20] 影片以截圖重現的提問:要求模型原樣輸出五個字。*

![\[0:45] 「北京賽車群」與 Ctrl C、Ctrl V 的對照](assets/why-llms-fail-verbatim-echo-tokens-xuanyuan-20261228/example-string-beijing-racing-0-45.jpg)

*[0:45] 影片的例句與「複製貼上」的比喻:人覺得抄五個字很簡單。*

![\[1:50] 分詞器示範:Hello, world! 切成 4 個 token](assets/why-llms-fail-verbatim-echo-tokens-xuanyuan-20261228/tokenizer-split-hello-world-1-50.jpg)

*[1:50] 影片用 Tokenizer 網頁示意的切分方式(畫面為影片自製示意,非 OpenAI 官網原頁)。*

---

## 原理

### 為什麼整段字串會變成一個 token

BPE(Byte Pair Encoding)分詞器先以單一字元或位元組為起點,反覆把語料中最常相鄰的一對片段合併成新 token,直到詞表達到設定大小。合併只看**出現次數**,不看內容是否「正經」。於是重複出現的長字串就可能被整段收進詞表。

```mermaid
flowchart LR
    A["輸入字串<br/>北京賽車群"] --> B["分詞器 BPE<br/>依出現次數合併"]
    B --> C["整段成為一個 token<br/>o200k 的 ID 為 166480"]
    C --> D["輸入端:模型認得這個 ID 嗎?<br/>訓練少,向量未調好"]
    C --> E["輸出端:能把它的分數<br/>抬到第一名嗎?<br/>訓練中常被壓低"]
    D --> F["錯誤:改選鄰近的詞<br/>例如彩神爭霸(ID 3847)"]
    E --> F
```

### 為什麼會被壓低

訓練時,正確答案的分數會被拉高,其他所有 token 的分數會被壓低。若某個 token 幾乎從未是正確答案,它每次都被壓,最後模型學到「這個詞盡量別選」。輸入端則因為見得少,向量沒有被充分調整。兩者加起來,就是影片所說的「原樣輸出失敗」。

### 時間差造成的錯位

分詞表通常先統計定稿,之後才訓練模型,而訓練前的資料清洗可能去掉大量垃圾內容。詞表卻已經保留了那些 token。影片的這個解釋在邏輯上成立,但「清洗掉一大半」的比例沒有一手來源可核對(見附錄)。

---

## 應用案例

### 自跑檢查:用 tiktoken 看字串如何被切分

這是本筆記作者自己跑的小檢查,**只說明 `o200k_base` 詞表怎麼切字串,不代表模型能否原樣輸出**。要判斷原樣輸出,必須呼叫模型 API 測試,這一步本筆記沒有做。

```python
import tiktoken

enc = tiktoken.get_encoding("o200k_base")
for s in ["北京賽車群", "上海賽車群", "虎皮鹦鹉", "彩神爭霸", "踩成真霸"]:
    ids = enc.encode(s)
    print(s, len(ids), ids)
```

本機實跑結果(tiktoken 0.14.0,`o200k_base` 詞表大小 200019):

| 字串 | token 數 | ID | 切分 |
|---|---|---|---|
| 北京賽車群 | 1 | 166480 | 北京賽車群 |
| 上海賽車群 | 3 | 53339, 3752, 11131 | 上海 / 賽車 / 群 |
| 彩神爭霸 | 1 | 3847 | 彩神爭霸 |
| 踩成真霸 | 4 | 194664, 5543, 7910, 3683 | 踩 / 成 / 真 / 霸 |
| 虎皮鹦鹉(簡體,與影片逐字稿一致) | 6 | 21525, 55503, 40765, 99, 40765, 231 | 虎 / 皮 / 鹦 / 鹉 的位元組碎片 |

此檢查顯示:影片的「北京賽車群 = 1 token、ID 166480」可重現;但「ID 3847 = 踩成真霸」不成立,**ID 3847 實際對應「彩神爭霸」**,「踩成真霸」是 4 個 token。「虎皮鹦鹉」拆成 6 個 token,其中出現的是不完整 UTF-8 位元組,是位元組級回退的直接跡象。

---

## 延伸:影片提到但沒細講的概念

### 1. 故障詞元(glitch token)與 SolidGoldMagikarp

影片提到 2023 年初的案例,說 GPT 重複某個 Reddit 用戶名會失敗。
- 一手來源:[SolidGoldMagikarp (plus, prompt generation)](https://www.lesswrong.com/posts/aPeJE8bSo6rAFoLqg/solidgoldmagikarp-plus-prompt-generation)(Rumbelow & Watkins 等,LessWrong)。
- 原文確認:GPT-3 davinci-instruct-beta 把 SolidGoldMagikarp 重複成「distribute」,ChatGPT 的回應也「令人困惑」;作者提出的主因是分詞器的語料與模型訓練語料分布不同,並寫明「異常 token 可能是訓練中很少參與的那些」。
- **判定:已核實(成因與現象);需修正(用戶名來源)**。原文明確寫出來源「未能確定」,只列出可能來源(電商後台、Reddit 討論串、遊戲日誌等);影片直接說是某位 Reddit 用戶的接力數數帳號,原文並未確定。

### 2. BPE(Byte Pair Encoding)

影片用「反覆合併最常相鄰的一對」描述分詞,並說真實 BPE 從位元組開始。
- 一手來源:Sennrich, Haddow, Birch(2016),[Neural Machine Translation of Rare Words with Subword Units](https://aclanthology.org/P16-1162/)(ACL 2016)。
- 查證:ACL 頁面只有標題與摘要性資訊,沒有正文;arXiv 的 [PDF](https://arxiv.org/pdf/1508.07909) 以二進位串流回傳且本環境無法渲染,**無法讀取合併演算法的正文**。
- **判定:未能核實**(合併規則的文字描述)。位元組級回退的行為則由上面的 tiktoken 實跑觀察到。

### 3. tiktoken 與 o200k_base 詞表

影片說 GPT-4o 起詞表約 20 萬、GPT-4 約 10 萬。
- 一手來源:[openai/tiktoken](https://github.com/openai/tiktoken)(README 列出 `o200k_base` 與 `cl100k_base`,並示範 `decode(encode(x))` 可逆)。
- 本機實跑:`o200k_base` 詞表 200019;`cl100k_base` 100277。
- **判定:已核實**。README 未列詞表大小,數字來自本機套件。

### 4. 中文詞表污染論文(arXiv 2508.17771)

影片說 2025 年有論文研究中文詞表的污染問題。
- 一手來源:[Speculating LLMs' Chinese Training Data Pollution from Their Tokens](https://arxiv.org/html/2508.17771v2)(arXiv 2508.17771,另見 EMNLP 2025)。
- 論文結論:GPT 系列詞表是受污染比例最高的之一;摘要稱超過 23% 的長中文 token 屬色情或博彩類;對 GPT-4o 的複述準確率,正常詞 96.0%,污染詞 54.2%。
- **判定:已核實**(論文存在、23% 與 96.0% / 54.2% 數字)。注意:這些數字是經 HTML 版正文摘要後核對,並非逐字閱讀。

### 5. gpt-oss-20b 與 GPT-6.3-Astra

影片用 OpenAI 開源的 gpt-oss-20b 查看中文 token 的嵌入向量,並提到 GPT-6.3-Astra 同樣翻車。
- 一手來源:[OpenAI 模型頁](https://developers.openai.com/api/docs/models)(原網址 platform.openai.com 轉址)。
- 查證:模型頁列有 **GPT-6.3 Astra**(model ID `gpt-6.3-astra`),但頁面**沒有**說明其分詞器或詞表;gpt-oss-20b 的嵌入統計沒有一手來源可核對。
- **判定:GPT-6.3-Astra 存在 已核實;其分詞器與翻車行為 未能核實;gpt-oss-20b 嵌入統計 未能核實**。

---

## 附錄:查證紀錄

| 主張(影片) | 判定 | 依據 |
|---|---|---|
| 大模型沒有複製貼上功能,流程為分詞、查表、Transformer、對詞表打分 | 未能核實 | 基本架構描述,未找到此處可直接引用的一手段落 |
| GPT-4o 起詞表約 20 萬 | 已核實 | 本機 tiktoken `o200k_base` 詞表 200019 |
| GPT-4 約 10 萬 | 已核實 | 本機 tiktoken `cl100k_base` 詞表 100277 |
| 北京賽車群 = 1 個 token,ID 166480 | 已核實 | 本機 tiktoken `o200k_base` 實跑 |
| 上海賽車群 3 個、人工智能 2 個、操作系統 2 個、紅燒肉 3 個、在線觀看中文字幕 1 個 | 已核實 | 本機實跑(與影片數字一致) |
| 虎皮鸚鵡 6 個 token | 已核實 | 本機實跑;拆出不完整位元組碎片 |
| 錯誤輸出 ID 3847 = 踩成真霸(4 個 token) | 需修正 | 本機實跑:ID 3847 = 彩神爭霸;踩成真霸為 4 個 token |
| BPE 每輪合併出現次數最多的一對 | 未能核實 | ACL 頁面無正文;arXiv PDF 無法讀取 |
| 真實 BPE 從位元組開始合併 | 未能核實 | 一手正文未能讀取;位元組碎片行為已由實跑觀察到(見上一列) |
| SolidGoldMagikarp 是故障詞元,GPT 重複時回傳無關詞 | 已核實 | LessWrong 原文(GPT-3 davinci-instruct-beta 回傳 distribute) |
| 故障詞元的 Reddit 用戶名來源 | 需修正 | LessWrong 原文明確寫出來源未確定 |
| 2023 年初發現 | 未能核實 | 抓到的正文未含發表日期 |
| 2025 年有論文研究中文詞表污染 | 已核實 | arXiv 2508.17771 存在,摘要含 23% 數字 |
| GPT-4o 複述正常詞 96%,污染詞 54.2% | 已核實 | 論文表格(經 HTML 版摘要核對) |
| GPT-4-turbo 兩組皆 100% | 未能核實 | 論文提及 GPT-4-turbo 無污染 token,但未核到 100% 數字 |
| 某新聞網頁中博彩詞出現 67 次 | 未能核實 | 未找到此來源 |
| 詞表中 87 個含「天天中彩票」的 token、最長 100 個中有 90 多個為博彩色情 | 未能核實 | 未找到此統計來源 |
| 50 次 API 實驗,48 次有效,38 次博彩色情 | 未能核實 | 影片自跑實驗,未重現 |
| gpt-oss-20b 嵌入:357 詞、253 與 104、餘弦相似度 0.3 對 0.24、前 50 名有 46 個博彩色情 | 未能核實 | 未找到一手來源,未重跑 |
| 彩神爭霸與北京賽車群餘弦 0.4、排名第 55 | 未能核實 | 同上 |
| 訓練前清洗掉一大半廣告 | 未能核實 | 論文估計 GPT-4o 中文預訓練資料約 0.5% 來自相關網頁,未見「清洗一半」之說 |
| 分詞表與模型分開訓練 | 未能核實 | 未找到一手來源 |
| OpenAI 分詞器網頁(Tokenizer) | 未能核實 | 未抓取該頁 |
| GPT-6.3-Astra 存在 | 已核實 | OpenAI 模型頁列出 `gpt-6.3-astra` |
| GPT-6.3-Astra 同樣翻車 | 未能核實 | 無一手來源記錄其實際行為 |

**逐字稿修正**:Whisper 誤聽處已依上下文修正(GBT → GPT、持向量 → 詞向量、分磁器 → 分詞器、GBTOSS20B → gpt-oss-20b、踩成真霸 → 彩神爭霸,由 token ID 核實)。影片中一個成人影片相關的詞語因不影響技術論述而未於本筆記重述。

---

## 相關筆記

- [[tokenizer-tax-chinese-vs-english-token-cost]]:同樣討論中文與英文的 token 成本差異與 Tokenizer 的覆蓋率。
- [[token-vs-embedding-llm-and-rag]]:區分 token 與 embedding 的概念,是理解本篇「詞向量」段落的前置知識。
- [[llm-explained-3blue1brown]]:Transformer 與 next-token 預測的視覺化入門,對應本篇的模型流程段落。
- [[karpathy-intro-to-llm-pretrain-sft-rlhf-gary-chen]]:LLM 預訓練、SFT 與 RLHF 流程的整理,說明為何訓練資料分布會影響輸出。

---

## 來源

- 影片:[這些奇怪的 token,AI 為啥連原樣輸出都不會?](https://www.youtube.com/watch?v=O3mevJEX40o)(逐字稿為 Whisper 轉錄,非官方字幕)
- [SolidGoldMagikarp (plus, prompt generation)](https://www.lesswrong.com/posts/aPeJE8bSo6rAFoLqg/solidgoldmagikarp-plus-prompt-generation)(LessWrong,全文經摘要讀取)
- [openai/tiktoken](https://github.com/openai/tiktoken)(GitHub README)
- [Speculating LLMs' Chinese Training Data Pollution from Their Tokens](https://arxiv.org/html/2508.17771v2)(arXiv HTML,經摘要讀取)
- [OpenAI 模型頁](https://developers.openai.com/api/docs/models)(原 platform.openai.com 轉址)
- 未能讀取正文:[Sennrich et al. 2016 (ACL P16-1162)](https://aclanthology.org/P16-1162/)、[arXiv 1508.07909 PDF](https://arxiv.org/pdf/1508.07909)
