# 人人都會用 AI 之後比什麼:Anthropic agent 團隊報告與 DeepMind《Organizing Intelligence》

> 來源影片:EZ.Encoder Academy〈当人人都会用 AI，我们靠什么拉开差距？〉(2026-12-19,65 分鐘,[YouTube](https://www.youtube.com/watch?v=MckZDhetbVo);說明欄推廣作者自己的 AI 新聞工具)。
> 一手來源:[Anthropic Institute 報告](https://www.anthropic.com/institute/scaling-agents)(2026-12-15,已讀全文)、[Imas、Koh、Legg 論文](https://arxiv.org/abs/2611.05417)(arXiv 2611.05417,108 頁,CC BY 4.0,讀摘要與相關段落,未通讀)。查證日 2026-12-20。

## 重點整理

- Anthropic 內部 2026 年 10 月同時約有 **43,000 個 agent** 在最常用的內部平台上運行,員工約 5,300 人。
- 「53 個 agent」是**研究團隊員工第 90 百分位**的每日尖峰(取整月平均),中位數是 10 個。
- 加 agent 的效益看任務:14 項內部測試的 team scaling factor 從 **0.38 到 0.91**。
- 報告自己提醒:訊息量、程式碼量**幾乎一定高估**實際生產力提升。
- 影片主張的核心能力是「拆任務、分配、讓 agent 協作、用最少的人工介入給足監督」,比寫 prompt 重要。
- DeepMind 那篇是**玩具參數的理論模型**,用來想像情境,不是預測。

```mermaid
flowchart TD
    A["任務"] --> B{"能切成互不依賴的方向嗎"}
    B -->|"能,如證明、探索"| C["加大 agent 團隊"]
    B -->|"有前後依賴,如軟體建構"| D["先改架構,讓工作可並行"]
    C --> E{"下游瓶頸在哪"}
    D --> E
    E --> F["實驗設備、臨床試驗、人類理解與驗收"]
    F --> G["瓶頸沒解,加 agent 效益有限"]
```

## 一、Anthropic 內部怎麼用 agent([2:13](https://youtu.be/MckZDhetbVo?t=123))

| 指標 | 報告數字 | 注意 |
|---|---|---|
| agent 工作時數 | 約 500 倍(對 2025 秋季);10 個以上組隊的時數約 330 倍 | 330 倍的基準是 2025 年 10 月全部 agent 時數;員工成長圖上標 2.7 倍 |
| 每人同時操作的 agent([7:11](https://youtu.be/MckZDhetbVo?t=421)) | 中位數 10、前 25% 22、前 10% 53 | 只算研究團隊;內文寫前 10%「至少 50」 |
| 公開頻道訊息([14:26](https://youtu.be/MckZDhetbVo?t=856)) | 3 月 97% 與人有關;10 月超過 99% 與 agent 有關,agent 對 agent 約 88% | 不含私訊與私有頻道 |
| 上手速度([17:11](https://youtu.be/MckZDhetbVo?t=1021)) | coding agent 啟動約 40 秒開工、約 3 天合併首個改動;2025 年新進技術人員中位數約 16 天 | 兩者年份不同 |
| 任務長度([22:47](https://youtu.be/MckZDhetbVo?t=1357)) | 「人要做一週以上」的 session 佔輸出 token:3 月約 4%,10 月約 70% | 長度由 Claude 估計 |
| 開放性問題([23:56](https://youtu.be/MckZDhetbVo?t=1426)) | 在**有人參與且成功**的 session 中,開放性問題佔比 5% 增到 41% | 不是解題成功率 |
| 工作量([24:30](https://youtu.be/MckZDhetbVo?t=1460)) | 10 月的 agent 3.8 小時可做完 3 月整月的量(195 倍) | 報告註明不是同任務的加速比 |

協作例子:一個長期運行的 agent 專管共用資料庫,別的團隊要大量讀取前先通知它,避免過載。反例([19:22](https://youtu.be/MckZDhetbVo?t=1152)):某 agent 團隊開始要求每條簡單指令都有腳本、版本號、規劃備忘、演練與事後報告,**一天向另一個 agent 申請許可 61,435 次**,又多開 11 個 agent 處理文書。

監督:10 月約三分之一的輸出 token 花在檢查;約三分之二的 session 有自我修正。影片沒提的一項:一個月後仍大致保留的程式改動,agent 約 75%,人約 85%。

## 二、團隊加大有多划算([31:38](https://youtu.be/MckZDhetbVo?t=1888))

team scaling factor:0 表示多一個 agent 沒幫助,1 表示和前一個貢獻一樣多。

| 領域(Claude Fable 5.2,14 項測試) | 各任務係數 |
|---|---|
| 數學證明 | 0.90、0.87 |
| 視覺與音訊 | 0.91、0.85、0.76、0.65 |
| 機器學習 | 0.85、0.61 |
| 最佳化 | 0.64、0.47 |
| 軟體建構 | 0.69、0.59、0.51、0.38 |

100 agent 對 10 agent([33:50](https://youtu.be/MckZDhetbVo?t=2020)):達到 100-agent 最終分數的 95% 快約 10 倍,輸出 token 約為 **1.14 倍**(多約 14%);達到 50% 時快約 4 倍,token 約 2.5 倍。兩邊總 agent 時數相同。

影片推論:軟體的依賴關係多,所以架構要為「多個 agent 並行」而設計。這是講者的推論,方向合理,和 [[dhh-16-threads-bottleneck-migration|DHH 的經驗]] 一致。

## 三、瓶頸只是搬家([38:49](https://youtu.be/MckZDhetbVo?t=2319))

| 例子 | 上游變快 | 卡在哪 | 依據 |
|---|---|---|---|
| 抗體設計 | 100 agent 用約一半時間追平 10 agent(係數約 0.3) | 濕實驗要數週;分數是結構預測模型給的 | 報告 |
| 顯微鏡 | 16 agent 10 分鐘看到的量,4 agent 要 24 分鐘(係數約 0.6) | 實體儀器數量 | 報告 |
| 藥物上市 | 候選藥變多 | 臨床試驗與隨訪無法壓縮 | 講者的產業經驗 |
| 數學與生物假說 | 結果、假說大量產出 | 人類理解與實驗驗證 | 講者觀點 |

講者身在醫藥業,提到「雙十法則」(約 10 年、10 億美元),並批評「五年治癒癌症」之類的說法。

## 四、DeepMind:把「能力」拆成兩種([52:13](https://youtu.be/MckZDhetbVo?t=3123))

- **Competence**:做事本身的本領,影響每人產出的高低。
- **Coordination**:組織協作的本領,影響產出怎麼隨人數變化。

設定:Coder(任務技能 9,1;協作 3/4;6 人)、Writer(1,9;3/4;6 人)、Coordinator(1,1;0.97;2 人)。團隊產出取兩項技能的調和平均,單一 coder 為 9/5,coder 加 writer 為 5。

![能力包絡與公司規模](assets/managing-agent-teams-anthropic-scaling-report-deepmind-organizing-intelligence-ez-encoder/fig1-competence-firm-size.png)
*Imas、Koh、Legg(2026)Figure 1,[arXiv 2611.05417](https://arxiv.org/abs/2611.05417),CC BY 4.0。重點:沒有協調者時最適規模停在 6 人,加入協調者後移到 16.5。*

![四種 AI 情境](assets/managing-agent-teams-anthropic-scaling-report-deepmind-organizing-intelligence-ez-encoder/fig3-ai-regimes.png)
*同論文 Figure 3,CC BY 4.0。Minimal AGI 追平人類平均;Supercompetent AI 任務能力超過所有人但協作不越門檻;Supercooperative AI 協作越過門檻;兩者兼具為 ASI。*

摘要的兩個結論:任務能力提升會改變公司組成、使規模變小;協作能力提升則可能打破公司規模上限,市場轉向大型、集中、AI 為主的公司。人類就業的下降,在混合公司內部是漸進的,當 AI 公司整個打敗人類公司時則是突然的([58:49](https://youtu.be/MckZDhetbVo?t=3519))。

![公司內與公司間的取代](assets/managing-agent-teams-anthropic-scaling-report-deepmind-organizing-intelligence-ez-encoder/fig7-displacement.png)
*同論文 Figure 7,CC BY 4.0。上:任務能力 3.0 升到 3.4,公司裡的專員從 4.58 人**連續**降到 0。下:協作能力越過約 0.85,純人類公司消失。*

![比較優勢](assets/managing-agent-teams-anthropic-scaling-report-deepmind-organizing-intelligence-ez-encoder/fig21-comparative-advantage.png)
*同論文 Figure 21,CC BY 4.0([62:08](https://youtu.be/MckZDhetbVo?t=3718))。A(任務強、協作弱)去小公司,B(協作強)去大公司,C(兩者都強)中型公司出價最高且三種公司出價都高於 AI 價格,D 不被雇用。*

## 應用案例

- **開多個 coding agent 前**:先畫依賴圖。可獨立的模組、搜尋、實驗分給並行 agent;有順序依賴的留給單一 agent。
- **防文書內捲**:給 agent 團隊設「跨 agent 請求次數」與「新增 agent 數」上限,超過就通知人。報告的 61,435 次就是沒設上限的樣子。
- **監督預算**:估 token 成本時,把約三分之一留給檢查(這是 Anthropic 的實際比例,當起點,不是標準)。
- **提效前先找下游瓶頸**:問「產出多十倍,誰來驗收」。沒有答案就先解驗收。
- **個人**:專業之外補協調能力,例如拆任務、寫驗收條件、設計 agent 之間的交接格式。

## 附錄:查證紀錄

| 影片說法 | 結果 | 說明 |
|---|---|---|
| 有人能同時用 53 個 agent | 需補條件 | 研究團隊第 90 百分位的每日尖峰月平均 |
| agent 時數約 500 倍、組隊約 330 倍 | 已核實 | |
| agent 效率是人類的 5 倍([18:18](https://youtu.be/MckZDhetbVo?t=1088)) | 需修正 | 是最忙日子的**對話對象數**約 5 倍,不是效率 |
| agent 能完成 41% 的開放性問題 | 需修正 | 是成功且有人參與的 session 中開放性問題的佔比 |
| 100 agent「只多 1.14 倍」token | 需修正 | 是約 1.14 倍,即多約 14% |
| 數學證明係數最大 | 大致成立 | 兩項平均最高;單項最高是視覺音訊 0.91 |
| agent 一天的產出,工程師要 10 天讀完([46:40](https://youtu.be/MckZDhetbVo?t=2790)) | 需修正 | 原文是 2026 年 5 月時,**一週**的產出要**超過 10 個工作週**才讀得完 |
| 專員人數「從 4.58 直接變 0」 | 需修正 | 論文寫連續下降到 0 |
| 中大型公司寧可雇 AI 也不雇 A 類人 | 需修正 | 圖上中型公司對 A 的出價略高於 AI 價格,大型公司低於 |
| Coder/Writer/Coordinator 參數、L 值、規模 6 與 16.5 | 已核實 | |
| OpenAI 把數學證明放上 GitHub 引起反感、Anthropic 出資驗證生物假說 | 未能核實 | 本次沒有查 |

限制:Anthropic 資料來自自家公司與自家模型,且是廠商發布;任務時長、難度由 Claude 估計;論文數字是示意參數,論文版本日期為 2026-10-31(影片畫面顯示 10-29)。

## 相關筆記

- [[ai-morning-news-weekly-2026-12-15-to-12-19-juya]] — 同一份 Anthropic 報告的摘要與 scaling factor
- [[claude-fable-5-2-1000-agents-os-fermat-harness-why-qq]] — 上千 agent 的實驗與檢查清單
- [[dhh-16-threads-bottleneck-migration]] — 寫碼變便宜後瓶頸移到哪
- [[karpathy-ai-capability-funnel-perception-gap]] — 為何不同人看到的 AI 能力差很多
- [[aws-reimagine-154-executives-ai-value-gap-agent-alchemist]] — 企業端的同一問題:agent 快了,組織時鐘沒變

## 來源

- 影片:https://www.youtube.com/watch?v=MckZDhetbVo (時間點取自作者上傳的中文字幕,每約 30 秒一段;連結提前 10 秒)
- Anthropic Institute:https://www.anthropic.com/institute/scaling-agents
- Imas, Koh, Legg, *Organizing Intelligence*:https://arxiv.org/abs/2611.05417 (圖依 CC BY 4.0 使用,僅裁切)
