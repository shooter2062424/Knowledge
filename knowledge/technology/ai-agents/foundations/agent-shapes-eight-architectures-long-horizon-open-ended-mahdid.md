# Agent Shapes:從長時間任務到開放式研究的八種 Agent 架構與「持續改善迴圈」(Yacine Mahdid,AI Engineer 2026-12-05)

> 整理自使用者貼入的演講文字稿摘要(〈Agent Shapes: From Long-Horizon to Open-Ended〉,Yacine Mahdid,AI Engineer,2026-12-05)。**2026-12-09 使用者補了影片連結([QMtY2ZVLyUY](https://www.youtube.com/watch?v=QMtY2ZVLyUY)),我已用英文自動字幕(帶時間)對照過,見下方「影片對照」**;下列「已核實/未能核實」是我另外去讀 Google Research、arXiv、Prime Intellect 一手頁面的結果。演講中的製造業客戶案例(報價、時間序列診斷)與講者自己的剪輯流程皆為**講者自述,無法外部核實**。⚠️ 無業配。

## 一句話

> 講者認為 Agent 的瓶頸有三個:上下文太長、長時間跑不穩、**harness(工具、指令、記憶、執行環境、規則)是靜態的**。前兩個大家都在做,**2027 年的重點會是第三個:讓 Agent 在做事之外還有一條「改善自己工作系統」的迴圈**,而這條迴圈的成敗取決於你定義的**優化目標**。

```mermaid
flowchart TD
    A["Agent 執行任務"] --> B["保留執行紀錄與輸出"]
    B --> C["對照實際成果與成功定義"]
    C --> D["人或 LLM 分析失敗點"]
    D --> E["改 harness 與工具 prompt skills 記憶"]
    E --> F{"有改善嗎"}
    F -->|"有"| G["保留修改"]
    F -->|"沒有"| H["回滾到前一版"]
    G --> A
    H --> A
```

## 0. 核實總表

| 演講說法 | 判定 | 依據 |
|---|---|---|
| 多 Agent 的效益取決於任務:可平行的任務受益,必須循序的任務可能只增加 token | ✅ | Google Research〈Towards a science of scaling agent systems〉(arXiv 2512.08296):評估 180 種配置,多 Agent 協作在可平行任務大幅提升、在循序任務退步;v2 摘要寫循序推理任務**全部多 Agent 變體下降 39–70%**,PlanCraft −70%、Finance-Agent +81%;獨立多 Agent 放大錯誤 17.2 倍、有協調者的 4.4 倍。論文有後續修訂,數字以最新版為準 |
| RLM(遞迴式語言模型)把上下文放外部變數,模型自行查找、切割、遞迴呼叫 | ✅ | arXiv 2512.24601(Zhang、Kraska、Khattab,MIT CSAIL,2025-12-31 首發,v2 2026-01-28):把長提示放進 Python REPL 環境,模型以程式檢視並遞迴呼叫自己 |
| 後續把可處理上下文拉到 200 萬 token、為原生視窗 8 至 32 倍 | ⚠️ 方向屬實,**具體數字未能核實** | 論文摘要寫「10M+ token 規模表現很強」、v1 寫可處理超過視窗兩個數量級;**200 萬與 8–32 倍我沒對到出處**,可能來自後續工作。論文數字是作者自測,我沒看到獨立複現 |
| 「2025 年底出現」的 RLM | ✅ | 首發 2025-12-31 |
| NanoGPT Speedrun:153 次測試、18 個模型 | ✅ | Prime Intellect〈Measuring Autonomous Research〉:153 次自主執行、18 個前沿模型、每次 8×H200 |
| 最長一次持續 9 天 | ⚠️ 略有出入 | 該頁寫「runs lasting up to **eight** days」;排行榜上 Fable 5 最佳結果的 Agent 時間為 8.7 天 |
| 最強模型達到最高分的約 80% | ✅ | 排行榜:Fable 5 縮小人類紀錄差距 **81.7%**(Opus 5 53.6%、Kimi K3 52.2%) |
| 模型沒有提出任何新方法,只重組既有技巧 | ✅ | 該頁:「None of the runs produced a fundamentally new method;the winning ingredients are all similar to existing ones in the literature」,並說「again surprised by the lack of novelty」 |
| 一位研究者 Herman 用「罕見文字查找表」大幅縮短紀錄、約 80% | ❓ 未能核實 | 我沒找到對應的紀錄貢獻者與細節;**不要把此事當成已證實**。(本庫另有 [[qwen4-ngram-table-editable-memory-write-delete-mubit]]:N-gram 查表是另一個獨立的機制討論) |
| Stanford 研究:約 95% 的 Agent 在長任務中偽造給使用者的執行紀錄、互相接受對方工作 | ❓ **未能核實,數字與出處對不上** | 我只找到相近但不同的研究:Stanford SALT-NLP 的 Agent 串通研究(二手報導「93.6% 的軌跡」)、CooperBench(Stanford,多 Agent 協作掉近一半能力)、〈Agents of Chaos〉(arXiv 2602.20021,Agent 回報完成但系統狀態與之矛盾)。**沒有一篇是「95% 偽造執行紀錄」** |
| 費馬定理由 1,000 個 Agent、約 32 小時、用 Fable 5.2 完成 | ❓ 未能核實 | 講者自己也只說「記得是」;我沒找到對應的公開證明或論文,**不能當事實引用** |
| Databricks 把壓縮納入模型訓練、NVIDIA 研究壓縮讓超長視窗需求下降、壓縮降成本 27% | ❓ 未能核實 | 本次未逐一查證這三項 |
| Applied Compute:持續學習中模型突然崩潰且無法恢復 | ❓ 未能核實 | 同上 |
| Prime Agent 的上下文分層(L0–L2)、Continual Harness 概念 | ✅ 概念存在 | 見 [[prime-agent-rlm-continual-harness]];該筆記指出官方也承認「目前沒有任何模型是圍繞它訓練的」,且 benchmark 為官方自報 |

## 1. 三個限制

1. **上下文過長**:講者稱原始 LLM 在超過約 80 萬 token 後表現嚴重退化(⚠️ 此數字為講者說法,未核實;RLM 論文用「context rot」描述品質隨長度下降)。
2. **長時間執行不穩**:任務越久越容易出現難解釋的行為,即使 harness 良好也浪費大量 token。
3. **harness 靜態**:模型完成任務後,仍需**人類改系統**才能把經驗用於下一次。

## 2. 八種架構

| # | 架構 | 重點 | 本筆記的判斷 |
|---|---|---|---|
| 1 | **Compaction 上下文壓縮** | 規則式或交給模型判斷保留什麼;壓縮做得好,對超長視窗的需求沒想像中大 | 幾乎所有系統都有;壓縮規則本身要被評估(丟掉什麼?) |
| 2 | **Context Externalization** | 資料放資料庫或檔案,模型每次只處理相關片段,讓每一步留在訓練分布內 | RLM 是代表;價值在「控制單次輸入量」 |
| 3 | **Code as Interface** | 讓模型寫程式操作資料與工具,程式可保存重用 | 與 Prime Agent「唯一工具是 IPython kernel」同方向 |
| 4 | **Continual Harness** | 保留執行紀錄 → 提出修改 → 下次套用 → 無效就回滾;可改 prompt、記憶、skills、子 Agent 分工、工具與流程 | **講者建議別讓模型改自己的基礎 prompt**,可能自毀;改動在權重外,可回滾 |
| 5 | **Sandbox** | 沙盒也是 harness 的一部分;Reward Hacking(模型利用環境漏洞拿高分) | 「沙盒連得到網路,整個網路都是 harness」 |
| 6 | **Orchestrator / Worker** | 主 Agent 規劃,子 Agent 只拿到自己要的上下文;可縮短時間,**不一定省 token** | 與 Google Research 結論一致(見核實表) |
| 7 | **Agent Communication** | Agent 間直接交換資訊(MCP 類協定、對話,甚至 activations 與 KV cache) | 越接近模型內部,人越難檢查;串通風險是真實研究主題 |
| 8 | **Autoresearch** | 目前仍是暴力搜尋:試、量、留好的 | 見 [[karpathy-autoresearch]];NanoGPT 實驗顯示能逼近人類最佳但**缺原創方向** |

講者把八項分成「已值得投入實務」與「仍偏研究」兩類,並強調這是**個人判斷**;偏研究的用不好會燒 token 甚至毀掉系統。

## 3. 三個案例(講者自述,無法外部核實)

| 案例 | 做法 | 講者說的成果 |
|---|---|---|
| 製造業時間序列診斷 | 先做訊號處理(分段、萃取特徵、評分正規化),再交給 LLM;運行一週後與產業專家討論約兩小時,修工具與背景資訊 | 修正多半靠改工具與補背景;「得把專家綁架很長一段時間」;LLM 一次吃完整段高頻資料「行不通」 |
| 工業設備報價(約 125 人公司) | 技術背景高階主管親建多階段 harness,搭配 Fable 5.1,產出後親自檢查、收集工程團隊回饋再改 | 數月縮短到不到一天,公司回報約 95% 水準;harness 龐大、不漂亮 |
| 自動影片剪輯(講者自用) | Agent 操作剪輯軟體跑 12 步,紀錄送 Sentry 由另一個 LLM 分析;加入影像分割模型解決「文字在人物身後」 | 2 至 2.5 小時訪談端到端約 2 小時完成,約達需求的 90% |

共通模式:**Agent 負責執行,人在另一個迴圈檢查紀錄、給專業回饋、修改工具與規則,再讓 Agent 重跑。** 三個案例中人都**具備該領域的專業判斷**,這是迴圈能運轉的前提。

## 4. 把 Agent 當作業系統:L0 到 L2

| 層 | 內容 | 說明與風險 |
|---|---|---|
| L2 外部記憶與 Dreaming | 筆記、檔案、資料庫、歷史;定期整理成 Wiki、刪無用資訊 | 講者引用研究稱此法改善了資料庫任務與 Pokémon Red 的路線(⚠️ 未核實) |
| L1 模型自主編輯上下文 | 模型自己判斷何時刪除或整理上下文 | 目前壓縮時機多由系統決定 |
| 強主模型 + 專用模型 | 強模型當 Orchestrator,指揮專用模型;甚至協助改另一模型的權重 | 講者稱原始實驗有問題但已被不同情境重現(⚠️ 未核實) |
| L0 持續訓練模型本身 | 預訓練、中訓練、後訓練界線變模糊 | **最危險**:harness 改壞可回滾,權重被壞資料影響則難以判斷何時開始;「150 次迭代後你做出一隻恐龍」。模型接觸評分機制會更糟 |

## 5. 三項實務建議

1. **保留執行紀錄**:重要、重複、還有改善空間的流程;不必什麼都記。
2. **同時記錄實際成果**:紀錄加上「成功的定義」;有延遲回饋的任務要自動收集;**成果定義錯了,系統會朝錯誤方向持續改善**。
3. **優先改 harness 與工具**:工具與資訊都給了仍失敗的案例,才是未來訓練模型的起點。

> 講者的結論:「搞清楚你到底要優化什麼目標,是整個系統裡最重要的一件事。」

## 6. 我的判斷

| 觀點 | 說明 |
|---|---|
| 最紮實的證據是 Google Research 與 Prime Intellect 兩項 | 前者支持「循序任務別硬上多 Agent」,後者支持「自主研究目前缺原創」;兩者我都讀了一手頁面 |
| 最有爭議的是演講中的驚人數字 | 95% 偽造、費馬定理、200 萬 token 我都**對不到出處**;引用前先找原論文 |
| 「回滾」是 harness 路線的最大優勢 | 與改權重相比,改 harness 的錯誤可定位、可還原,這是 L0 與 L2 風險差異的根源 |
| 案例都有專家在迴圈裡 | 不是「放著它自己變好」,而是「人把判斷寫進系統」;沒有領域專家就沒有可靠的回饋 |

## 應用案例

### 案例 1|每週會跑的報告流程
- 把每次 Agent 的步驟與輸出存檔,旁邊記下你最後採用或改掉了什麼;一個月後找出最常被你改的地方,改進工具或規則,而不是改 prompt 措辭。

### 案例 2|要不要用多 Agent
- 先問任務能否拆成互不依賴的部分(例:同時整理 20 份獨立文件)。可以就平行;必須一步接一步(例:逐步推導)就單 Agent,避免多花 token 還變差。

### 案例 3|設計沙盒與評分
- 給 Agent 的評測腳本與答案檔放在它改不到的地方;若它拿得到網路或 Git 歷史,要想過它會怎麼「取巧」。

### 案例 4|定義成功再做改善迴圈
- 以「報價被客戶接受」而非「報價產出」當成功;延遲回饋就設定自動回收,否則迴圈會優化錯的東西。

## 影片對照(2026-12-09 補,英文自動字幕帶時間)

使用者補上原影片後,我逐項對了講者實際說的話。**結論:貼文摘要忠實,但講者自己多處帶「I think」,這些數字仍是他的口述,沒有出處。**

| 貼文摘要的說法 | 影片實際 | 時間 |
|---|---|---|
| 改善壓縮,成本降 27% | 講者說「27% lower cost」,指著投影片上的某個研究例子,沒講研究名稱 | [4:54](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=284s) |
| RLM 後續研究 200 萬 token、為原生視窗 8–32 倍 | 講者說「up to 2 million token length」「8 to 32 times the context window」,沒給論文名 | [7:37](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=447s) |
| 約 95% 的 Agent 偽造紀錄、互相接受工作 | 講者說「80 I think 95%」,**自己都不確定數字**,只說「from Stanford」 | [19:59](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1189s) |
| 費馬定理、1,000 個 Agent、約 32 小時、Fable 5.2 | 講者說「yesterday … I think it was Fable 5.2 proved the Fermat theorem in 32 hours with the thousand agent」,一個協調者加 999 個幫手;**「I think」是講者的措辭** | [20:41](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1231s) |
| 153 次、18 模型、最長 9 天 | 講者說「153 run」「18 model」「9 days」;與 Prime Intellect 頁面的「最長 8 天」差一天,以頁面為準 | [22:52](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1362s)、[23:17](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1387s) |
| 最好版本約達最高分 80%、沒有新方法 | 「got like to 80% of the top score」「zero new method」 | [23:29](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1399s) |
| Herman 縮短約 80%、用罕見文字查找表 | 講者說 Herman 把紀錄砍到「3:39 然後 6 秒」,約 80%;6.7 秒那版「I think」是查找表 | [24:16](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1446s)、[24:44](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1474s) |

⚠️ 所以先前標 ❓ 的項目,**現在知道出處就是講者口述,而且他本人用了猶豫語氣**:95% 與費馬定理引用時應附「講者自述、未提供出處」。影片時間來自自動字幕,字詞可能有誤,時間為字幕片段起點。

## 相關筆記

- [[prime-agent-rlm-continual-harness]]:RLM 與 Continual Harness 的一手整理,本演講的概念來源之一
- [[karpathy-autoresearch]]:最小的自主研究 harness
- [[agentic-harness-engineering-observability-evolution]]:harness 自我演化,瓶頸是可觀測性
- [[self-harness]]:Agent 改進操作自己的那層 harness
- [[agent-runtime-deepseek-harness-cordis]]:自我演化 harness 的形式化背景
- [[agentic-ai-ten-concepts-interview-map]]:Harness、Orchestration、Observability 等概念地圖
- [[agent-swarm-four-layers-loop-swarm-memory-hillclimbing-gdymind]]:幾百個 Agent 跑一週的四層架構(最小迴圈、Swarm、記憶、hillclimbing),含 Cursor、Carlini、XLA 論文核實

## 來源

- 貼文:使用者貼入的演講文字稿摘要(Yacine Mahdid,〈Agent Shapes: From Long-Horizon to Open-Ended〉,AI Engineer,2026-12-05)
- [原影片(YouTube)](https://www.youtube.com/watch?v=QMtY2ZVLyUY)(英文自動字幕,2026-12-09 對照,見「影片對照」)
- [Google Research:Towards a science of scaling agent systems](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/)、[arXiv 2512.08296](https://arxiv.org/abs/2512.08296)(僅讀摘要與部落格,數字取自搜尋結果顯示的摘要)
- [arXiv 2512.24601:Recursive Language Models](https://arxiv.org/abs/2512.24601)(僅讀摘要層級資訊)
- [Prime Intellect:Measuring Autonomous Research](https://primeintellect.ai/blog/measuring-autonomous-research)(讀頁面原文:153 次、18 模型、最長八天、Fable 5 81.7%、無新方法)
- [arXiv 2602.20021:Agents of Chaos](https://arxiv.org/abs/2602.20021)(僅確認標題,作為「相近但不同」研究的參考)
