# 元工具的五種作用:用一張圖看懂 AI Agent 工具(Topbook,2026-12-31)

> 影片:〈2027年AI学习指南：换个视角掌握所有AI Agent〉,Topbook,2026-12-31,約 16 分鐘。
> 影片沒有字幕,逐字稿由 Whisper(large-v3-turbo)轉錄,專有名詞用影片畫面校正。
> 立場:作者在片中舉自己做的產品(7TIMERS、LaterOn 等)為例,片尾導向評論區文件;未看到業配標示。

## 一句話

現在的 AI Agent(Codex、Claude Code 等)是**元工具(Meta Tool)**:它能**製造**工具、**驅動**工具、**連接**工具、**摧毀**工具,最後自己**成為**工具。工具操作越來越像黑箱,人要練的是說清楚需求,以及觀察、判斷、回饋、修正。

![元工具五種作用全圖:中心是元工具的四步循環,外圍是製造、驅動、連接、摧毀、成為,底部是人的循環](assets/topbook-meta-tool-five-roles-ai-agent-learning-map-20261231/five-roles-map.jpg)

*影片核心圖(畫面截圖)。*

## 兩個循環

```mermaid
flowchart LR
    subgraph Agent["元工具的循環"]
        A1["接收需求"] --> A2["採取行動"] --> A3["獲得回饋"] --> A4["重新判斷"] --> A1
    end
    subgraph Human["人的循環"]
        H1["說清需求"] --> H2["觀察行動"] --> H3["判斷結果"] --> H4["回饋修正"] --> H1
    end
    H1 -->|"需求"| A1
    A3 -->|"過程與結果"| H2
    H4 -->|"修正"| A4
```

![影片中的兩個循環:上方是 Agent Loop,下方是人的循環](assets/topbook-meta-tool-five-roles-ai-agent-learning-map-20261231/two-loops.jpg)

作者的觀察(14:17 起):AI 那一圈**複利很快**,做不好的事多試幾次可以做到接近完美;人這一圈受限於大腦,學得慢。所以要挑「協作中一定用得到、AI 又不擅長」的能力,用慢複利累積。

## 五種作用

| 作用 | 意思 | 影片例子 | 起點時間 | 人要練什麼 |
|---|---|---|---|---|
| 製造 Make | 用說話做出工具 | 時間記錄 7TIMERS、眩暈與血糖紀錄、標籤頁管理 LaterOn、影片精讀 | 0:26 | 把需求講清楚;先把自己當第一個使用者 |
| 驅動 Drive | 透過 API、MCP、CLI 或圖形介面操作別的工具 | 瀏覽器查資料、Obsidian 記想法、印發票、套飛書模板、整理電腦檔案 | 3:35 | 盤點生活裡哪些事可以交出去 |
| 連接 Connect | 把多個工具串成一條流程 | 搜尋加舊筆記寫成腳本;天氣、手錶運動、血糖、日誌串起來看病情 | 5:21 | 知道哪些資料彼此有關 |
| 摧毀 Dismantle | 讓部分標準化工具、固定流程、傳話層級失去必要 | 自建 CRM 取消訂閱、免費影像編輯器、逆向工程工具 | 7:06 | 重新想清楚自己本來怎麼做事 |
| 成為 Become | 不再做一個 App,直接由元工具交出結果 | 替 6 歲外甥出摺紙圖、音訊加腳本直接出字幕影片 | 11:44 | 感知結果對不對 |

### 製造:先做給自己用

- 作者認為比「做出東西賣錢」更重要的,是自己當**第一使用者,有時是唯一使用者**(2:05 起)。
- 他的例子:自己有梅尼爾氏症(Ménière's disease),做了工具研究發作與血糖變化的可能關係,下半年幾乎沒再暈倒。⚠️ 這是**單一個案的自述**,沒有對照,不能當成血糖與梅尼爾氏症的因果證據;健康問題要找醫師。
- 值不值得做,只看兩件事(3:16 起):能不能解決我的需求、能不能鍛鍊我和 AI 協作。

### 驅動與連接:能力可以借

元工具本身不必什麼都會,**只要找得到、叫得動具備那個能力的工具**,那個能力就算它的(4:51 起)。介面操作與底層技術逐漸變黑箱,人仍要知道**授權了什麼、驗證了什麼**。

### 摧毀:三層東西

1. **標準化工具**:能低成本自製,部分訂閱軟體就沒有必要。
2. **工具對人的固化**:大家用同一套時間管理或辦公軟體,久了會照軟體的方式理解時間與工作(7:43 起)。元工具可以反過來適應人。
3. **層級管理**:許多層級是為了傳話。Dorsey 與 Botha 的文章主張,公司若有持續更新的自身模型,協調工作可以部分交給智能體(11:03 起)。

反面例子(10:31 起):一個團隊人人自建儀表板,結果每人看到的數字都不同。自製工具的速度超過治理速度時,「同一份定義、同一份資料」仍然需要有人管。

![作者舉的例子:免訂閱的 Mac 影像編輯器 Compositor](assets/topbook-meta-tool-five-roles-ai-agent-learning-map-20261231/compositor.jpg)

## 冰山模型:該把時間花在哪

![冰山模型四層:水面上是工具、技能、使用技巧;往下是溝通與需求發掘、感知判斷回饋、信仰稟賦經歷](assets/topbook-meta-tool-five-roles-ai-agent-learning-map-20261231/iceberg.jpg)

| 層 | 內容 | 保值性(作者觀點) |
|---|---|---|
| 水面上 | 工具、技能、使用技巧 | 模型變強後可能作廢 |
| 水下第一層 | 溝通、需求發掘 | 帶得走 |
| 水下第二層 | 感知、判斷、回饋 | 帶得走 |
| 最底層 | 信仰、稟賦、經歷 | 決定你要做什麼 |

所以作者**不建議一開始就大量收集別人的 skill**,而是在自己的循環裡建立自己的(13:25 起)。他的意思不是 skill 沒用:別人的 skill 是起點,沒跑過自己的循環就不知道哪裡不合用。

## 作者的五個行動建議(15:25 起)

1. 擁有一個元工具,用你能用到最聰明的那個。
2. 不要一開始做大的,從發郵件、改文字、印東西做起,每件事都問「能不能讓它試試」。**涉及健康、財產、人身安全要謹慎。**
3. 好好看書、表達、溝通;沒有習慣就現在開始。
4. 找一件不賺錢、沒有 AI 也不會放棄的事,一直做下去。
5. (片尾)需要文字版可到評論區取。

## 應用案例:用五種作用盤一件自己的事(本庫延伸,非影片內容)

以「整理 YouTube 影片成筆記」為例:

| 作用 | 對應做法 | 人的檢查點 |
|---|---|---|
| 製造 | 寫轉錄腳本、Mermaid 檢查腳本 | 腳本有沒有解決真的痛點 |
| 驅動 | 叫 yt-dlp、Whisper、git | 下載與推送的範圍對不對 |
| 連接 | 逐字稿、畫面、一手來源、舊筆記串起來 | 有沒有重複、連結是否相關 |
| 摧毀 | 不再手抄筆記、不再手動查重 | 省掉的步驟裡有沒有原本在把關的 |
| 成為 | 直接交出筆記,不另做 App | 數字與時間點能不能回查 |

**交辦前的三句話**(套人的循環):

```
我要的結果是:___(看到什麼算完成)
你可以動的範圍是:___(哪些要先問我)
做完請讓我看得到:___(做了什麼、依據什麼、哪裡不確定)
```

## 查證(2027-01-02)

| 影片說法 | 判定 | 說明 |
|---|---|---|
| 2024-08 八歲女孩用 Cursor 做聊天機器人(1:20) | ✅ 大致核實 | Ricky Robinett 2024-08-19 貼文稱女兒用 `@cursor_ai` 寫程式、45 分鐘作品;「聊天機器人」細節只見於搜尋摘要 |
| Cursor 2023-03 問世(0:45) | ✅ 已核實 | Anysphere 2023-03 推出;網站投稿更早見於 2023-01 |
| OpenClaw 原型 2025-11(3:36) | ✅ 已核實 | Steinberger 訪談提到 11 月;repo 建立於 2025-11-24 |
| OpenAI「前兩天」發布 Skydive(4:46) | ⚠️ 需修正 | 名稱正確,是 ChatGPT for Mac 的 Skydive,**2026-12-14** 發布;官方描述是示範或代你在 Mac 上操作,未講到「驅動其他元工具」 |
| Claude Cowork 外掛引發軟體股重挫(8:25) | ✅ 已核實 | Cowork 2026-01-12、11 個外掛 01-30;S&P 軟體與服務指數 2 月初單波約跌 4% |
| 醫療保險公司兩個月自建 CRM、取消年費 60 萬美元(8:34) | ✅ 已核實(當事人自述) | Curative 執行長 Fred Turner 稱取消 Salesforce 合約 |
| Compositor:約 12MB、三週下載超過 7.5 萬(8:47) | ✅ 大致核實 | GitHub 10-10 前版本資產下載合計 74,938(累計值,非三週當下快照);目前下載檔約 9.7MB |
| REA 17 天 Star 從 41 到 33 萬(9:01) | ✅ 大致核實 | 二手整理(引 GH Archive):10-02 為 41、10-11 為 103,644、10-19 約 33.6 萬。repo 其實建立於 **2026-04-14**,不是 10 月新專案;本次查詢約 52 萬 |
| Nadella 承認 VS Code 十多年成果深受 AI 衝擊(9:16) | ⚠️ 需修正 | 原話是泛指 IDE「大約六個月就淡出」;「VS Code 十多年」是記者的敘述框架 |
| Cursor 被收購(9:24) | ✅ 已核實 | 併入 SpaceX,2026-08-14 生效 |
| a16z 與 Figma CFO 訪談中的儀表板案例(10:31) | ⚠️ 需修正 | 訪談日期 2026-11-05;儀表板故事是 **a16z 的 Seema Amble** 講的某客戶成功主管,不是 Figma 的團隊。「Figma 自己也遇到同樣問題」未能核實(只有非官方摘要可查) |
| 2026-03 Dorsey 與 Botha〈From Hierarchy to Intelligence〉(11:03) | ✅ 已核實 | Block 官網,2026-03-31 |
| 1977 年文章提出「元媒介」(15:01) | ✅ 已核實 | Kay 與 Goldberg〈Personal Dynamic Media〉:metamedium;希望一般使用者能輕鬆描述想要的工具,但同時要提供足夠的現成工具 |

## 延伸閱讀與深度補充

- **1977 年的原文比影片多一個但書**:除了讓使用者自己描述工具,還要提供**足夠多寫好的通用工具**,讓人不必從零開始。對今天的意思:從別人的 skill 或範本起步是合理的,重點在起步後有沒有改成自己的。
- **REA 的star 曲線**和本庫 10 月紀錄一致(10-12 查詢約 10.2 萬),見 [[rea-ai-reverse-engineering-claude-code]]。
- **自建取代訂閱的帳不只訂閱費**:維護、權限、備份、資料定義一致、人員交接都要算。影片引的案例多是當事人自述的節省數字,沒有揭露維護成本。

## 限制

- 五種作用是**分類框架**,不是經過驗證的學習法;影片沒有提供學習成效資料。
- 五類彼此重疊(連接必然包含驅動),拿來盤點可以,不必硬分。
- 「人要花更多時間認識自己」是作者的價值主張,無法查證。

## 相關筆記

- [[defining-tasks-not-prompts]] — 「說清需求」的具體做法
- [[loop-engineering]] — 把 Agent 的循環當成可設計的對象
- [[karpathy-software-3-0]] — 用自然語言寫軟體的另一個框架
- [[claude-artifact-install-as-app-personal-software-gary-chen]] — 個人化軟體衝擊 SaaS
- [[rea-ai-reverse-engineering-claude-code]] — 影片提到的 REA,含原始碼核實
- [[ai-exploration-ten-thinking-methods-serendipity-prompt]] — 水下能力的思考練習

## 來源

- [YouTube:2027年AI学习指南：换个视角掌握所有AI Agent(Topbook,2026-12-31)](https://youtu.be/zGndQygmXhM)(無字幕,Whisper 轉錄,非官方字幕)
- [Cursor 公司研究(Contrary)](https://research.contrary.com/company/cursor)
- [Ricky Robinett 女兒用 Cursor(Svět Androida,嵌原推文)](https://www.svetandroida.cz/divka-programovani-chatbot-cursor-ai)
- [Lex Fridman × Peter Steinberger 逐字稿](https://lexfridman.com/peter-steinberger-transcript/)
- [ChatGPT 版本紀錄(Skydive)](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)
- [The Batch:Cowork 外掛與 SaaS 股](https://www.deeplearning.ai/the-batch/claude-cowork-plugins-trigger-a-saas-stock-selloff-but-partnerships-lead-to-slight-rebound)
- [Tekedia:Curative 取消 Salesforce](https://www.tekedia.com/ai-is-replacing-saas-faster-than-expected-curative-ceo-says-after-canceling-600000-salesforce-contract/)
- [Compositor releases(GitHub API)](https://api.github.com/repos/robbietilton/Compositor/releases)
- [Moe Lueker:Reverse Engineer Anything](https://moelueker.com/blog/reverse-engineer-anything)
- [morluto/rea](https://github.com/morluto/rea)
- [Windows Latest:Nadella 談 VS Code](https://www.windowslatest.com/2026/11/23/the-thing-that-hit-us-satya-nadella-admits-vs-code-faded-in-six-months-after-a-decade-on-top-because-of-claud)
- [The Next Web:SpaceX 完成收購 Cursor](https://thenextweb.com/news/spacex-cursor-acquisition-completed-gpu-fleet)
- [a16z:Figma CFO 訪談](https://a16z.com/podcast/how-ai-is-turning-figmas-finance-team-into-builders/) 與 [非官方摘要](https://www.teahose.com/podcast/The%20a16z%20Show/The%20New%20CFO_%20How%20AI%20Is%20Rewriting%20the%20Finance%20Function%20_%20Figma%20CFO%20Praveer%20Melwani)
- [Block:From Hierarchy to Intelligence](https://block.xyz/inside/from-hierarchy-to-intelligence)
- [Kay & Goldberg, Personal Dynamic Media(New Media Reader 重印)](https://www.newmediareader.com/book_samples/nmr-26-kay.pdf)
