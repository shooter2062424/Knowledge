# 現在開始學 AI 要先懂什麼:模型、四個要素、產業三層與三條學習路線(Gary Chen)

> **來源影片:** Gary Chen〈[如果現在開始學 AI,我會先搞懂這幾件事](https://www.youtube.com/watch?v=wuWShb3cBG0)〉,40:09,2026-12-26。
> **取得方式:** YouTube 官方繁中(zh-TW)字幕,帶時間;沒有看畫面。
> ⚠️ **立場:** 說明欄與片尾([39:07](https://www.youtube.com/watch?v=wuWShb3cBG0&t=2337s))推廣作者自己的付費社群(Skool)與 30 天課程。本篇只整理公開影片,不轉述付費素材。

## 重點整理

- 不必追每個新名詞;先有一張地圖,新東西出現時知道它補哪一格。
- 模型做的事是預測下一個 token;好不好用取決於模型能力**加上**它當下拿到什麼。
- 讓 AI 做實際工作靠四個要素:Prompt、Context、Tools 與 Harness、Workflow 與 Agent。
- 產業分三層:應用產品、基礎模型與 API、硬體與基礎設施。
- 先看「這份成果要幫誰做什麼決定」,再決定用什麼技術。
- 學習路線依目標分:日常使用者、創作者與知識工作者、開發者、企業導入者、模型研究者。

```mermaid
flowchart TD
    A["目的與指令<br/>Prompt"] --> B["資料與上下文<br/>Context / RAG"]
    B --> C["工具與外圍框架<br/>Tools / Harness"]
    C --> D{"步驟事先知道嗎"}
    D -->|"知道"| E["Workflow 固定流程"]
    D -->|"要看情況"| F["Agent 自行決定下一步"]
    E --> G["人驗收"]
    F --> G
    G -->|"可重複的規則"| H["寫成 Skill"]
```

## 1. 簡史([1:23](https://www.youtube.com/watch?v=wuWShb3cBG0&t=73s))

Arthur Samuel 的西洋跳棋程式能從棋局修正自己,1956 年上電視;「機器學習」這個詞由他帶起(1959 年的論文)。之後機器學習默默進入推薦系統與垃圾信過濾;2016 年 AlphaGo;2022 年 11 月 ChatGPT 用聊天框把門檻降到最低,約兩個月到 1 億用戶([3:09](https://www.youtube.com/watch?v=wuWShb3cBG0&t=179s))。生成式 AI 只是整張 AI 地圖上的一塊。

## 2. 模型怎麼運作([3:48](https://www.youtube.com/watch?v=wuWShb3cBG0&t=218s))

| 名詞 | 一句話 |
|---|---|
| 參數 | 模型裡被訓練調整的數字 |
| 機器學習 | 從資料反覆修正的方法;模型是練出來的結果 |
| 深度學習 | 多層神經網路做機器學習 |
| Pre-training([5:51](https://www.youtube.com/watch?v=wuWShb3cBG0&t=341s)) | 大量文字接龍,學到語言與知識的規律 |
| Post-training([6:31](https://www.youtube.com/watch?v=wuWShb3cBG0&t=381s)) | 示範、人類偏好、可驗答案,把接龍調成聽指令的助理 |
| 推理模型 | 回答前花更多算力打草稿;想得久不保證正確 |
| Context([8:13](https://www.youtube.com/watch?v=wuWShb3cBG0&t=483s)) | 模型當下看得到的全部資訊 |

兩個常見誤解:

- **「我糾正過它,它就學會了」**([9:19](https://www.youtube.com/watch?v=wuWShb3cBG0&t=549s))。糾正只留在這次對話。所謂記憶是系統另外存筆記、下次放回 context,模型權重沒變。
- **幻覺**([9:55](https://www.youtube.com/watch?v=wuWShb3cBG0&t=585s))。模型擅長寫得通順,查證是另一件事;開了聯網仍可能抓錯。輸出當初稿,經手者負責。

多放資料不等於更好:三份金額不同又沒標日期的報價單一起丟進去,模型只能猜。

![畫面:AI、機器學習、深度學習的包含關係](assets/ai-learning-map-models-context-harness-agent-gary-chen/ai-layers.jpg)

*畫面:AI、機器學習、深度學習的包含關係(5:01)。*

## 3. 四個要素([11:09](https://www.youtube.com/watch?v=wuWShb3cBG0&t=659s))

全片用「每週五交客戶進度報告」當例子。

**Prompt:像交接工作。** 講目的(讓主管看出哪些案子卡住、下週誰支援)、背景、限制與合格標準;想不清楚就先請 AI 列出它缺哪些資訊。

**Context([13:03](https://www.youtube.com/watch?v=wuWShb3cBG0&t=773s))。** 附上本週紀錄、上週報告、團隊對「進度」的定義。資料很多時先檢索再餵給模型(RAG)。檢索到過期紀錄,推理再強也沒用。

**Tools 與 Harness([14:40](https://www.youtube.com/watch?v=wuWShb3cBG0&t=870s))。** 模型提出動作,外圍軟體執行並回傳結果;檔案讀寫、工具、權限、日誌都屬於 harness。金額加總應讓它寫程式算。

**Workflow 與 Agent([16:12](https://www.youtube.com/watch?v=wuWShb3cBG0&t=962s))。** 步驟固定就用 workflow,遇到紀錄互相矛盾、下一步要看情況才交給 agent;兩者常混用。新手先把單一任務跑順,不要一開始就開五個 agent。

**Skill 與人類檢查點([19:00](https://www.youtube.com/watch?v=wuWShb3cBG0&t=1130s))。** 把長期有效的做法寫成 skill,每週變動的事實當輸入,兩者分開。長流程在大綱、草稿、寄出前設檢查點。寄信、刪檔要在系統層加確認,不能只靠 prompt 叮嚀([19:58](https://www.youtube.com/watch?v=wuWShb3cBG0&t=1188s))。除錯時看 log,一次改一個變因。

![畫面:金額加總這類確定性工作交給程式](assets/ai-learning-map-models-context-harness-agent-gary-chen/program-sums.jpg)

*畫面:金額加總這類確定性工作交給程式(17:03)。*

## 4. 產業三層([21:04](https://www.youtube.com/watch?v=wuWShb3cBG0&t=1254s))

| 層 | 內容 | 挑選或觀察重點 |
|---|---|---|
| 應用產品 | 聊天、設計、寫程式、企業知識庫 | 拿自己的真實任務測,看輸入輸出接不接得上 |
| 基礎模型與 API | OpenAI、Anthropic、Google 等;另有可下載的開放權重模型 | API 讓能力嵌進既有系統 |
| 硬體與基礎設施 | GPU 與 CUDA、晶圓代工、EUV、記憶體、電力散熱 | 決定算力供給與呼叫成本 |

⚠️ 「模型跑在本機」和「雲端服務讀你本機的檔案」是兩回事:後者的資料仍會上傳運算,機密資料要先看隱私條款。

## 5. 用在真實工作([26:00](https://www.youtube.com/watch?v=wuWShb3cBG0&t=1550s))

- 先問成果要支持什麼決定。若主管看完仍要逐案追問,只是用 AI 更快寫出沒用的報告,問題沒解決。
- 第一版只做最小內容(卡點、負責人、缺什麼),拿給主管試讀。
- 需求常在看到成品後才浮現:「兩週沒更新標紅」對採購期三個月的大客戶是誤報。
- 分工:結構化數字用公式或程式;長篇非結構化紀錄用模型;欄位沒人填或部門定義不一,先整頓流程。
- 保留幾份答案已確認的舊週報當回歸測試([29:57](https://www.youtube.com/watch?v=wuWShb3cBG0&t=1787s))。

## 6. 學習路線([31:46](https://www.youtube.com/watch?v=wuWShb3cBG0&t=1896s))

共同基本功:知道模型的邊界與幻覺、分清訓練知識和本次 context、能寫清楚交接、能獨立驗收。

| 你是誰 | 下一步 |
|---|---|
| 只想讓日常更輕鬆 | 從一個很具體的痛點開始:整理逐字稿、比對合約版本 |
| 創作者、知識工作者 | 把品味資產化:留下修改前後對照與淘汰理由 |
| 開發者 | 把需求拆成可驗證的功能;讓 AI 寫,但看懂架構、走完端到端測試、對照官方文件 |
| 做企業導入 | 資料流、工具串接、自動驗證,加上跨部門溝通 |
| 想研究模型 | Python、線性代數、微積分,跟著 Karpathy 手刻到 GPT |

### 片中推薦資源

| 資源 | 用途 | 本篇查核 |
|---|---|---|
| [The 35 Year History of ChatGPT](https://www.youtube.com/watch?v=OFS90-FX6pg) | 歷史 | 未觀看 |
| [Deep Dive into LLMs like ChatGPT](https://www.youtube.com/watch?v=7xTGNNLPyMI) | Karpathy 講原理 | 未觀看 |
| [作者的 LLM 懶人包](https://www.youtube.com/watch?v=qtHozNsemsI) | 中文短版 | 本庫已整理 [[karpathy-intro-to-llm-pretrain-sft-rlhf-gary-chen]] |
| [提示詞新手教學](https://www.youtube.com/watch?v=TiQOnrbVje0) | 作者前作 | 未觀看 |
| [How I use LLMs](https://www.youtube.com/watch?v=EWvNQjAaOHw) | 實戰用法 | 本庫已整理 [[karpathy-how-i-use-llms]] |
| [Building effective agents](https://www.anthropic.com/research/building-effective-agents) | Workflow 與 agent 模式 | 已讀 |
| [AI Fluency: Framework and foundations](https://academy.claude.com/courses/ai-fluency-framework-foundations) | 免費課程 | 已讀課程大綱 |
| [Neural Networks: Zero to Hero](https://karpathy.ai/zero-to-hero.html) | 手刻神經網路到 GPT | 已讀課程頁 |

### 延伸閱讀與深度補充

- **Building effective agents(2024-12-19)** 列出五種 workflow 模式:prompt chaining、routing、parallelization、orchestrator-workers、evaluator-optimizer,另有自主 agent。它的建議是先用最簡單的做法,agent 系統常以延遲和成本換表現。文章自己也註明,文中談的工具生態之後已改變很多。可對照 [[five-agent-patterns]]。
- **AI Fluency** 用 4D 框架:Delegation(哪些交給 AI)、Description(講清楚)、Discernment(評估結果)、Diligence(負責任地使用),對應影片講的分工、交接、驗收與風險。
- **Zero to Hero** 的先備條件是扎實的 Python 與入門數學(導數、高斯分布),前八講從 micrograd 到 GPT 與 tokenizer。

![畫面:整張學習地圖](assets/ai-learning-map-models-context-harness-agent-gary-chen/map.jpg)

*畫面:整張學習地圖(39:08)。*

## 應用案例

**案例一:週報自動化的第一週。** 只輸出「案子、卡點、負責人、下一步、缺的資訊」五欄;沒有文字紀錄支持的進度一律標「待確認」。給主管看兩次,再決定要不要接 CRM。

**案例二:判斷新產品是否值得學。** 先問它屬於哪一層、補哪一格:新模型是能力,新外掛是應用層的工具,新資料中心是供給。和手上的瓶頸無關就先不管。

**案例三:找自己的盲點。** 常用「和文件對話」功能的人,抽 10 個問題核對它引用的段落;有自動化流程的人,記一週日誌,找失敗率最高的步驟。

## 附錄:查證紀錄

| 主張 | 影片時間 | 來源 | 結果 |
|---|---|---|---|
| 跳棋程式 1956 年上電視,老闆預言股價漲 15 點 | [1:49](https://www.youtube.com/watch?v=wuWShb3cBG0&t=99s) | 只看到搜尋摘要 | ❓ 未能核實:沒有讀原文 |
| ChatGPT 兩個月約 1 億用戶,TikTok 九個月,Instagram 兩年半 | [3:09](https://www.youtube.com/watch?v=wuWShb3cBG0&t=179s) | 只看到搜尋摘要(指向 UBS 的月活估計) | ❓ 未能核實:引用時應寫「估計的月活躍用戶」 |
| Building effective agents 的 workflow 與 agent 區分 | [20:30](https://www.youtube.com/watch?v=wuWShb3cBG0&t=1220s) | Anthropic 原文 | ✅ 已核實 |
| AI Fluency 是免費課程,涵蓋分工、描述、驗收、風險 | [31:11](https://www.youtube.com/watch?v=wuWShb3cBG0&t=1861s) | Claude Academy 大綱 | ✅ 內容已核實;價格未能核實(skilljar 頁回 403) |
| Zero to Hero 需要 Python 與數學基礎 | [35:58](https://www.youtube.com/watch?v=wuWShb3cBG0&t=2148s) | 課程頁 | ✅ 已核實 |

影片的其餘內容是作者的觀念整理與建議,沒有逐項查證。

## 相關筆記

- [[karpathy-intro-to-llm-pretrain-sft-rlhf-gary-chen]] — 第 2 節模型原理的長版
- [[karpathy-how-i-use-llms]] — 片中推薦的實戰用法
- [[ai-concepts-layered-map-baibai]] — 另一張 AI 名詞分層地圖
- [[five-agent-patterns]] — Workflow 與 agent 模式
- [[loop-engineering-when-and-how-gary-chen]] — 同一作者談什麼時候該讓 agent 自己跑迴圈
- [[ai-ml-engineer-learning-roadmaps-anjana]] — 想走工程路線的詳細路線圖

## 來源

- https://www.youtube.com/watch?v=wuWShb3cBG0
- https://www.anthropic.com/research/building-effective-agents
- https://academy.claude.com/courses/ai-fluency-framework-foundations
- https://karpathy.ai/zero-to-hero.html
