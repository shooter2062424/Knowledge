# 53 分鐘 LLM 入門課:Prompt / RAG / Agent / 微調都是在處理上下文,以及治理幻覺的四道防線

> 來源:YouTube 頻道 **YAHA學堂**〈[RAG、Agent、微调听了一堆还是不会用？53分钟零基础学透AI：告别套话、瞎编与烧钱踩坑](https://www.youtube.com/watch?v=T9ZOgRiUJ5A)〉
> 上傳:2027-01-01 ・ 片長:52:52 ・ 整理日期:2027-01-02
> 逐字稿:**CPU 版 faster-whisper `large-v3-turbo` 轉錄,非官方字幕**(原為簡體,已轉繁體;可能有聽寫誤差)。專有名詞與數字另對照影片投影片截圖。時間點取自逐字稿,連結的 `t` 為該時間減 10 秒。
> 利益揭露:說明欄與逐字稿中**未看到贊助、業配或聯盟連結**;片尾預告下一期(AI Harness)並呼籲訂閱,屬頻道自我宣傳。

## 一句話總結

影片的主線是:**所有 AI 工程手段都在處理同一份 `messages[]` 上下文**([1:24](https://www.youtube.com/watch?v=T9ZOgRiUJ5A&t=74))。提示詞是往裡面放指令,RAG 是執行時臨時塞資料,Agent 工具呼叫是把執行結果追加回去,微調則是把理想的對話範例寫進權重。理解這一點,就能分辨「上下文沒給對」和「模型根本不知道」。

概念大多正確,適合當入門地圖;但**有幾個數字和絕對化的說法需要修正**,見「查證後要改的地方」。

```mermaid
flowchart TB
    M["messages 上下文視窗"]
    P["提示詞工程:放入指令、角色、範例"] --> M
    R["RAG:檢索文件後臨時拼入"] --> M
    A["Agent:工具結果追加回去"] --> M
    M --> L["模型:依前文預測下一個 token"]
    F["微調:把範例寫進權重"] --> L
```

## 查證後要改的地方(先看這裡)

| 影片說法 | 查到的結果 | 判定 |
| :-- | :-- | :-- |
| 2.7 億參數小模型訓練約吃掉 10 億 token(投影片寫 8 億) | Google 模型卡寫 Gemma 3 270M 用了 **6 兆** token | **需修正**(差約 6000 倍以上;影片沒說是哪個模型,此處以 270M 的代表模型比對) |
| 語境檢索第一層(只加前綴做向量檢索)就把失敗率降 49% | Anthropic:只用 Contextual Embeddings 是 **35%**;加上 Contextual BM25 才是 49%;再加重排序 67% | **需修正** |
| 原本每 100 次檢索有 30 次找偏,優化後剩約 10 次 | 原文是前 20 筆召回的失敗率 **5.7% → 1.9%** | **需修正**(相對降幅 67% 對,絕對數字錯) |
| 召回「2024 版《勞動合同法》第 19 條」 | 查到的全文標示最近一次是 **2012-12-28 修正**,第 19 條內容與影片一致 | **需修正**(版本年份) |
| 客服、法律場景直接設 Temperature 0.1、Top-P 0.8 | Claude Sonnet 5.6 帶 `temperature`/`top_p`/`top_k` 會回 400;DeepSeek 思考模式下 temperature 無效;OpenAI 建議兩者只調一個 | **需修正**(參數表不能直接照抄) |
| 模型內部沒有任何訊號知道自己在編 | 有研究顯示模型某種程度能估計自己知不知道 | **需修正**(太絕對;「不能靠語氣判斷」仍成立) |
| 幻覺是機率預測的必然副產品,不可能消除 | OpenAI 論文寫「只有 base 模型的幻覺是不可避免的」,模型可以選擇不回答 | **需修正**(實務上壓不到 0 是合理的工程假設,但不是定理) |

## 一、底層機制(4:09 到 16:24)

- **接話機器**([5:34](https://www.youtube.com/watch?v=T9ZOgRiUJ5A&t=324)):模型每次從詞表的機率分布挑下一個 token。同一問題答案不同,是採樣的結果;大數乘法算錯,是因為它在猜像答案的數字,除非呼叫計算器或跑程式([6:56](https://www.youtube.com/watch?v=T9ZOgRiUJ5A&t=406))。
- **參數大不等於知道**([8:33](https://www.youtube.com/watch?v=T9ZOgRiUJ5A&t=503)):影片舉 2.7 億參數模型把韓國歌手 IU(本名李知恩)說成中國教育學家;又稱 700 億的 Llama 答錯、300 億的 Qwen 答對。這些實測沒有附模型版本與提示詞,**未能核實**。「訓練資料有沒有覆蓋」比參數量重要,這個方向合理。
- **訓練與推理分開**([9:03](https://www.youtube.com/watch?v=T9ZOgRiUJ5A&t=533)):推理時權重凍結,對話不是學習。產品的「記憶」功能是把內容存起來、下次再放回上下文。
- **Base 模型到聊天助手**([12:38](https://www.youtube.com/watch?v=T9ZOgRiUJ5A&t=748)):`/v1/messages` 與 `/chat/completions` 的底層都是補全;靠 Chat Template、system/user/assistant 三角色和指令微調(SFT)讓模型扮演助手。(OpenAI 規格檔現在建議新專案改用 Responses API。)詳見 [[karpathy-intro-to-llm-pretrain-sft-rlhf-gary-chen|預訓練、SFT、RLHF 的完整流程]]。
- **多輪越聊越貴**([13:53](https://www.youtube.com/watch?v=T9ZOgRiUJ5A&t=823)):每一輪都重送完整訊息列表。影片未提 prompt caching 會讓重複前綴便宜很多。

![影片 3:00 投影片:歷史對話塞滿視窗後,最前面的 system prompt 被截掉](assets/yaha-rag-agent-finetuning-beginner-course-20270101/context-truncation-3m00s.jpg)

*坑一:提示詞怎麼改都沒用,可能是模型根本沒看到它([2:49](https://www.youtube.com/watch?v=T9ZOgRiUJ5A&t=159))。補充(我的判斷,未逐家查證):不少 API 超長時會直接回錯誤,靜默截斷常發生在應用層自己裁歷史,所以要檢查**實際送出的內容**。*

![影片 7:45 投影片:訓練語料比例與 2.7 億參數、8 億 token](assets/yaha-rag-agent-finetuning-beginner-course-20270101/training-data-270m-7m45s.jpg)

*影片的「網頁 70%、書籍 12%、程式碼 8%、論文 5%、對話 5%」沒有註明哪個模型,**未能核實**。各家差很大,例如 LLaMA 1 論文是 CommonCrawl 67%、C4 15%,GitHub、Wikipedia、書籍各 4.5%。*

## 二、行業地圖、成本與低價渠道(16:28 到 24:54)

- **三層**([16:45](https://www.youtube.com/watch?v=T9ZOgRiUJ5A&t=995)):模型是發動機,Agent 是整車,AI 應用是叫得到的網約車。判斷好不好用要分清楚是哪一層的問題。
- **Agent 的四項能力**([18:00](https://www.youtube.com/watch?v=T9ZOgRiUJ5A&t=1070)):拆任務、用工具、自我檢查、卡住換路。步數越多越可能走偏,關鍵結果要親自看。
- **多模態成本**([21:25](https://www.youtube.com/watch?v=T9ZOgRiUJ5A&t=1275)):影片估文字一次幾厘到半分、生圖兩三毛、影片每秒 1.5 到 5 元。是量級參考,**未逐家核實**。省錢順序「文字定腳本 → 圖片定構圖 → 最後才生影片」很實用。
- **API 中轉站**([23:34](https://www.youtube.com/watch?v=T9ZOgRiUJ5A&t=1404)):能看到全部輸入、可能偷換模型、隨時跑路。偷換模型有學術證據:〈Real Money, Fake Models〉(arXiv 2603.01919)稽核影子 API,指紋測試有 45.83% 身分驗證失敗。相關脈絡見 [[llm-api-relay-stations]]。
- **DeepSeek 價格**([20:03](https://www.youtube.com/watch?v=T9ZOgRiUJ5A&t=1193),影片稱百萬字輸入一兩元):查到的官方中文價目表,`deepseek-flash` 快取未命中輸入為每百萬 token 離峰 1 元、尖峰 2 元。**已核實**(單位是 token 不是字;輸出是 4 / 8 元,Pro 更貴)。

## 三、幻覺:現象與成因(24:55 到 31:18)

- **兩本書的世界**([29:49](https://www.youtube.com/watch?v=T9ZOgRiUJ5A&t=1779)):權重是讀完封存的百科全書(有截止日期、壓縮後細節模糊),上下文是攤在桌上的參考資料。提示詞是整理桌面,RAG 是遞資料,微調是拆書改頁。
- **細節異常豐富反而要警覺**([27:44](https://www.youtube.com/watch?v=T9ZOgRiUJ5A&t=1654)):影片虛構「MIT 張立民團隊的 QubitNet」為例。
- **例子**:卡尼曼《思考的藝術》(影片稱查無此書,本文未獨立查證);蘇軾「八面受敵」讀書法被說成出自《東坡志林》,實際出自《又答王庠書》([26:53](https://www.youtube.com/watch?v=T9ZOgRiUJ5A&t=1603),**已核實**,依楊志玖的考述;逐字稿的「王翔」是聽寫錯誤)。
- **工程上分四類**([28:39](https://www.youtube.com/watch?v=T9ZOgRiUJ5A&t=1709)):事實性(檢索核對)、來源、推理(最難抓)、程式碼(一定要實跑)。

**對「沒有不知道這個概念」的修正**([29:22](https://www.youtube.com/watch?v=T9ZOgRiUJ5A&t=1752)):

- Anthropic 2022〈Language Models (Mostly) Know What They Know〉:較大的模型在適當格式下校準良好,也能訓練它預測「我知不知道」,但在新任務上校準較差。
- Anthropic 2025 歸因圖研究(Claude 3.5 Haiku):模型有「預設拒答」的迴路,認得的實體會抑制它;這個抑制**誤觸發**時就出現幻覺。
- OpenAI〈Why Language Models Hallucinate〉:現行評分獎勵猜測。詳見 [[why-llms-hallucinate-benchmarks-reward-guessing|評分制度如何逼模型硬猜]]。

## 四、個人用法(31:19 到 39:42)

![影片 32:45 投影片:依「你懂不懂」與「AI 知不知道」分四象限](assets/yaha-rag-agent-finetuning-beginner-course-20270101/knowledge-quadrants-32m45s.jpg)

| 象限 | 情況 | 做法 |
| :-- | :-- | :-- |
| 共識區 | 你懂、AI 也懂 | 放心用:翻譯、摘要、轉格式、週報 |
| 盲區 | 你懂、AI 不知道 | 餵上下文:公司流程、私有資料、團隊風格 |
| 謹慎探索區 | 你不懂、AI 可能知道 | 必須核查:法規、健康、理財 |
| 未知區 | 雙方都不知道 | 別問:明天漲跌 |

- **提問三段**([34:02](https://www.youtube.com/watch?v=T9ZOgRiUJ5A&t=2032)):背景(我是誰、給誰看)+ 要求(具體細節)+ 限制(語氣、字數、格式、不要什麼)。
- **萬能開場白**([36:29](https://www.youtube.com/watch?v=T9ZOgRiUJ5A&t=2179)):「開始前先問我幾個問題,再給方案。」
- **迭代**([38:09](https://www.youtube.com/watch?v=T9ZOgRiUJ5A&t=2279)):指著具體位置改;影片的經驗是第四輪起容易畫蛇添足(個人經驗,非研究結果)。

## 五、生產環境的四道防線(39:46 起)

```mermaid
flowchart LR
    Q["使用者提問"] --> D1["一:System Prompt 邊界"]
    D1 --> D2["二:採樣參數"]
    D2 --> D3["三:RAG 遞資料"]
    D3 --> D4["四:輸出端評測與人工審核"]
    D4 --> O["回覆"]
```

### 防線一:System Prompt

![影片 42:10 投影片:客服 system prompt 四段:身分、四條約束、兜底話術、三條拒答紅線](assets/yaha-rag-agent-finetuning-beginner-course-20270101/system-prompt-template-42m10s.jpg)

*四段框架([41:32](https://www.youtube.com/watch?v=T9ZOgRiUJ5A&t=2482)):定身分、數字必查知識庫不得推斷、無法確認就轉人工、不比較競品/不給超範圍法律醫療建議/使用者情緒激動直接轉人工。*

- **廢話成本試算**([40:25](https://www.youtube.com/watch?v=T9ZOgRiUJ5A&t=2415)):多寫 500 字 × 每天 10 萬次 × 365 天 = 182.5 億字。假設 1 字約 1 token、每百萬 token 1 到 3 元,是 1.8 到 5.5 萬元,取 2 元約 36,500 元,**算術成立**。但固定的 system prompt 前綴通常會命中快取;若全部按 DeepSeek Flash 快取命中價(0.02 到 0.04 元)算,只剩約 365 到 730 元(我的試算,假設 100% 命中)。精簡提示詞仍值得,主要理由是清晰度,金額要用自家帳單算。
- **退款案例**([40:58](https://www.youtube.com/watch?v=T9ZOgRiUJ5A&t=2448)):定作、鮮活易腐等商品不適用七日無理由退貨,**已核實**(依《消費者權益保護法》第 25 條訂定的《網絡購買商品七日無理由退貨暫行辦法》第 6 條)。起算點:辦法第 10 條是**簽收次日**起算,影片「約束後」回答的「從簽收日期起算」仍不夠精確。
- 天花板([42:33](https://www.youtube.com/watch?v=T9ZOgRiUJ5A&t=2543)):模型對錯誤答案很有把握時,約束詞推不動。

### 防線二:採樣參數

影片的四檔([42:54](https://www.youtube.com/watch?v=T9ZOgRiUJ5A&t=2564)):法律/客服 0.1 + 0.8、摘要 0.3 + 0.9、一般對話 0.7 + 0.95、創意 1.2 + 1.0。**請當成舊式模型的起點,不是通用值**:

- Claude Sonnet 5.6:帶這三個參數(即使是預設值)回 400,要改用提示詞引導(指南註明:`2026-10-21` 之前的 API 版本只在非預設值或兩者並用時報錯)。
- DeepSeek:官方建議表是程式/數學 0.0、一般對話 1.3、創意 1.5,尺度與影片不同;思考模式下 temperature 不生效。
- OpenAI:建議調 temperature 或 top_p 其中一個,不要兩個一起。

影片的兩個提醒是對的:低溫鎖定「最可能」而非「最正確」,**穩定的錯比隨機的錯更危險**([43:43](https://www.youtube.com/watch?v=T9ZOgRiUJ5A&t=2613));調高溫度不會變聰明([43:59](https://www.youtube.com/watch?v=T9ZOgRiUJ5A&t=2629))。

### 防線三:RAG

RAG 不改模型參數,只是執行時開卷([44:19](https://www.youtube.com/watch?v=T9ZOgRiUJ5A&t=2649))。

![影片 44:40 投影片:閉卷與開卷回答《勞動合同法》試用期](assets/yaha-rag-agent-finetuning-beginner-course-20270101/closed-vs-open-book-44m40s.jpg)

*投影片的「2024 版」有誤,見前表;「相似度 0.94」是示意值。*

七步([44:46](https://www.youtube.com/watch?v=T9ZOgRiUJ5A&t=2676)):離線兩步(切塊 512 到 800 token、向量化入庫),線上五步(問題向量化、檢索、拼進 prompt、生成、附來源)。問題與文件要用相容的同一套 embedding 模型。Anthropic 原文建議的切塊是「通常不超過幾百 token」,最佳大小要用自家題庫量。

- **兩個坑**([45:43](https://www.youtube.com/watch?v=T9ZOgRiUJ5A&t=2733)):撈錯片段會讓幻覺披上引用外衣;資料沒涵蓋的部分模型仍用舊記憶補,變成前半有據、後半編造。
- **語境檢索**([46:29](https://www.youtube.com/watch?v=T9ZOgRiUJ5A&t=2779)):向量化前讓 LLM 讀全文,替每塊補一段前綴(哪家公司、哪年、哪章),BM25 索引也加;配合 prompt caching。Anthropic 原文估一次性成本每百萬文件 token 1.02 美元。

![影片 47:18 投影片:三層疊加後檢索失敗率降 67%](assets/yaha-rag-agent-finetuning-beginner-course-20270101/contextual-retrieval-67-47m18s.jpg)

*投影片把「單步直降 49%」標在第一層,正確是 35%;右側「10/100」也不是原文數字。本庫自己的混合檢索實測見 [[hybrid-search-nim-embedding-bm25-rerank-knowledge-base-eval|BM25 加向量加重排]]。*

- **省錢四招**([48:08](https://www.youtube.com/watch?v=T9ZOgRiUJ5A&t=2878)):先判斷要不要檢索、大小模型路由、語意快取(相似度大於 0.95)、精準切塊。影片的「約 70% 對話不需檢索」「跳過 30 到 70%」「費用降 60 到 80%」「準確率提 2 到 4 成」都沒有附來源,**未能核實**。提醒(我的判斷):語意快取要小心「可以退」與「不可以退」這類相近問句,0.95 不是安全保證。

### 防線四:輸出端評測與人工審核

![影片 49:50 投影片:勞動法四題,格式全對但兩題數字錯](assets/yaha-rag-agent-finetuning-beginner-course-20270101/labor-law-eval-49m50s.jpg)

四題標準答案的核對([49:06](https://www.youtube.com/watch?v=T9ZOgRiUJ5A&t=2936)):

- 試用期最長六個月:**已核實**(第 19 條;限三年以上固定期限與無固定期限)。
- 年休假:累計工作滿 20 年 15 天:**已核實**(《職工帶薪年休假條例》第 3 條)。
- 哺乳期約至子女滿 1 歲:《女職工勞動保護特別規定》第 9 條以「未滿 1 週歲」界定哺乳照顧。需補一點:勞動合同法第 42 條只禁止依第 40、41 條解除,**不是任何情況都不能解僱**。
- 工資至少每月支付一次:本次沒讀到條文原文,**未能核實**。

模型答「20 天、18 個月」是影片的示例,未附模型名稱。

閉環([49:35](https://www.youtube.com/watch?v=T9ZOgRiUJ5A&t=2965)):上線前建幻覺測試集當准入門檻 → 上線後依風險分級審核 → 線上壞案例回補提示詞、知識庫與測試集。

![影片 50:30 投影片:事實準確率 94.2%、幻覺率 5.8%、時延 2.3 秒、檢索命中率 78%](assets/yaha-rag-agent-finetuning-beginner-course-20270101/eval-dashboard-50m30s.jpg)

*188/200 = 94.0%,和面板的 94.2% 對不上(188.4 題),當示意數字看。「幻覺率低於 3% 寫進 PRD」的重點是把門檻寫成驗收條件,3% 本身要依風險自訂。*

## 六、決策順序(50:57 起)

```mermaid
flowchart TB
    S["模型答錯了"] --> K{"知識在訓練資料裡,<br/>只是格式或邊界不對?"}
    K -->|"是"| P["一:提示詞工程"]
    K -->|"否:私有或新資料"| R["二:RAG"]
    P -->|"仍不足,要固化風格"| F["三:微調"]
    H["四:人工審核,高風險場景一律疊加"]
```

影片稱微調比提示詞貴約 100 倍([51:01](https://www.youtube.com/watch?v=T9ZOgRiUJ5A&t=3051)),沒有算法,**未能核實**,視模型大小與資料量差很多。「上下文沒給對,微調也救不了」的判斷順序值得照做;微調成本面見 [[lora-fine-tuning-explained|LoRA]],三段順序的另一版整理見 [[ai-engineering-five-cards-llm-rag-agents-evals-finetune]]。

## 應用案例

**案例 1:客服機器人答錯退款政策,先查哪一環**

1. 把該次請求**實際送出的 messages** 印出來:system prompt 還在嗎?
2. 正確的政策段落有沒有被檢索到前幾名?沒有就修切塊與檢索,不要改提示詞。
3. 段落在上下文裡卻仍答錯,才改提示詞(要求引用條款、查不到就轉人工)。
4. 把這題加進測試集,之後每次改版重跑。

**案例 2:發一則二手跑步機貼文**([34:35](https://www.youtube.com/watch?v=T9ZOgRiUJ5A&t=2065))

```text
背景:發在小區業主群,買家自取。
要求:舒華跑步機,買一年多,用不到十次,原價 2800,現價 1500。
限制:口語一點,別像廣告,80 字以內。
```

**案例 3:不熟的法規問題**

先問 AI 取得關鍵字與條號,再打開官方全文核對版本日期。本文查證「2024 版勞動合同法」時就是這樣抓到錯誤:條文內容對,版本年份錯,只看答案看不出來。

## 附錄:查證紀錄

| 項目 | 一手或較可靠來源 | 結果 |
| :-- | :-- | :-- |
| 語境檢索 35% / 49% / 67%、5.7% → 1.9%、1.02 美元 | Anthropic 工程部落格全文 | 已核實;影片第一層與絕對次數需修正 |
| Gemma 3 270M 訓練 token | Google Gemma 3 模型卡 | 6 兆,影片需修正 |
| 語料比例 | LLaMA 論文(僅作反例) | 影片比例未能核實 |
| Claude 採樣參數 | Sonnet 5.6 遷移指南 | 已核實 |
| DeepSeek 參數與價格 | 官方 API 文件 | 已核實 |
| OpenAI 參數建議 | openai-openapi 規格檔 | 已核實 |
| 幻覺能否避免、模型是否自知 | arXiv 2509.04664(含 3 節「inevitable only for base models」段)、2207.05221 摘要、歸因圖研究相關段落 | 影片絕對化說法需修正 |
| 影子 API | arXiv 2603.01919 摘要 | 已核實 |
| 試用期、哺乳期解僱限制 | 稅務機關轉載的《勞動合同法》2012 修正全文 | 已核實 |
| 年休假、哺乳時間、七日退貨 | gov.cn 條例全文、網購七日無理由退貨辦法 | 已核實 |
| 「八面受敵」出處 | 楊志玖文章(二手考述,未讀原信全文) | 已核實(二手) |

**未能核實**:影片的小模型與 Llama/Qwen 對答實測、圖片與影片單價、RAG 成本優化各百分比、問題向量化每百萬 token 約 0.1 元、微調貴 100 倍、卡尼曼書名、工資按月支付條文。

## 相關筆記

- [[why-llms-hallucinate-benchmarks-reward-guessing]]:同頻道的幻覺專題,評分制度與高危場景。
- [[ai-engineering-five-cards-llm-rag-agents-evals-finetune]]:先提示、再 RAG、最後微調的速查版。
- [[rag-from-scratch-buffett-clone-gary]]:RAG 實作流程與答錯排查。
- [[ai-agent-beginner-course-five-elements-knowledge-base]]:另一堂入門課,偏 Agent 五要素與知識庫實操。
- [[karpathy-intro-to-llm-pretrain-sft-rlhf-gary-chen]]:base 模型到聊天助手的訓練流程。
- [[llm-api-relay-stations]]:中轉站怎麼賺錢、風險在哪。

## 來源

- 影片:<https://www.youtube.com/watch?v=T9ZOgRiUJ5A>(逐字稿以 faster-whisper `large-v3-turbo` 轉錄)
- Anthropic, Contextual Retrieval:<https://www.anthropic.com/engineering/contextual-retrieval>
- Gemma 3 模型卡:<https://ai.google.dev/gemma/docs/core/model_card_3>
- LLaMA 論文:<https://arxiv.org/pdf/2302.13971>
- Claude Sonnet 5.6 遷移指南:<https://platform.claude.com/docs/en/models/sonnet-5-6/migration-guide>
- DeepSeek 參數建議:<https://api-docs.deepseek.com/quick_start/parameter_settings>
- DeepSeek 思考模式:<https://api-docs.deepseek.com/guides/thinking_mode>
- DeepSeek 價格:<https://api-docs.deepseek.com/zh-cn/quick_start/pricing>
- OpenAI API 規格:<https://raw.githubusercontent.com/openai/openai-openapi/manual_spec/openapi.yaml>
- Why Language Models Hallucinate:<https://arxiv.org/abs/2509.04664>
- Language Models (Mostly) Know What They Know:<https://arxiv.org/abs/2207.05221>
- On the Biology of a Large Language Model:<https://transformer-circuits.pub/2025/attribution-graphs/biology.html>
- Real Money, Fake Models:<https://arxiv.org/abs/2603.01919>
- 勞動合同法(2012 修正):<https://jiangsu.chinatax.gov.cn/art/2012/12/28/art_23636_2998.html>
- 職工帶薪年休假條例:<https://www.gov.cn/flfg/2007-12/16/content_835527.htm>
- 女職工勞動保護特別規定:<http://www.gov.cn/zwgk/2012-05/07/content_2131567.htm>
- 網絡購買商品七日無理由退貨暫行辦法:<https://www.gov.cn/zhengce/2020-11/03/content_5723721.htm>、<https://www.cac.gov.cn/2017-01/12/c_1120294339.htm>
- 楊志玖:蘇軾論「八面受敵」法:<https://www.aisixiang.com/data/167982.html>
