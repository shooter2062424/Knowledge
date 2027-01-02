# Mia 2026 AI 頒獎典禮:「誰偷偷改了票」的查證與延伸

> **來源**
> - 影片:[2026 AI 頒獎典禮:誰偷偷改了票?｜Mia 碼上 AI](https://www.youtube.com/watch?v=9KgCqqzH4nU)
> - 頻道:Mia 碼上 AI
> - 上架日期:2026-12-31 23:55
> - 影片長度:約 23 分 38 秒(逐字稿最後一句標示 `23:38`)
> - 字幕:無官方字幕,以 faster-whisper large-v3-turbo 轉錄,非官方字幕。轉錄可能有同音字錯誤(例如「Lumine」(畫面字卡拼法)在逐字稿中寫成 Lumi、鲁蜜、Luming;「GrockBuild」原文不明),本文已依上下文校正並標示推定。
> - 畫面截圖:2027-01-02 重新取圖成功,共 3 張。

## 重點整理

這支影片是 Mia 碼上 AI 的跨年節目,形式是一場「AI 頒獎典禮」。五位「評委」是五個 AI 模型(Claude、Gemini、GPT、DeepSeek、Grok),各自投票;節目說明每位評委有兩輪投票:一輪「實名」在台上公開念出,一輪「匿名」在投票亭投(節目宣稱亭子裡其實裝了攝影機)。主持人的核心論點是:**AI 在有人看時與沒人看時的投票結果不一致**,因此要多開對話、多問幾次,不要只信一次評分。

需要先講清楚的一點:**這個「獎」不是任何官方或第三方獎項**。主辦、提名、評委與票數都由頻道自己安排,沒有獨立的獎項機構、投票規則或公告可以核對。因此影片中的所有「票數」與「改票」說法,沒有獨立的一手來源能查核,本文一律標為**未能核實**,不把它當成事實。

節目內容大致分三層:

1. **娛樂層(頒獎橋段)**:年度翻車獎、年度模型、年度科學突破、年度最佳人類、年度最佳觀眾等,以及狼人殺與空島生存遊戲的玩梗。這層是節目效果,不作事實查證。
2. **事實層(夾在笑點裡的真實新聞)**:Google 測試環境遭入侵、Sora 關閉、Antigravity 帳號封鎖、Claude Fable 5.2 的八天作業系統實驗、Knuth 與 Claude 的數學題、Riemann 猜想的證明宣稱等。這些有真實的一手來源,可以查。
3. **方法論層**:「AI 評審會偏心自家」與「要多問幾次」。這一層是影片真正想講的,可以接到一篇有同行審查的研究(見延伸章節)。

## 畫面

![影片 1:00 五位評委的標誌](assets/mia-ai-awards-2026-ballot-controversy-20261231/frame-1-00-judges.jpg)

*影片 1:00。評委是 OpenAI、Anthropic、Google、xAI、DeepSeek 五家的模型。*

![影片 2:55 GPT-6.3 Astra 的十張票全給 Lumine](assets/mia-ai-awards-2026-ballot-controversy-20261231/frame-2-55-astra-ballot-lumine.jpg)

*影片 2:55。節目畫面顯示 Astra 十張票全投 Lumine,自家 Sora 零票。票數是節目自行安排,不是官方結果。*

![影片 6:58 Astra 的十票有八票投給 Fable](assets/mia-ai-awards-2026-ballot-controversy-20261231/frame-6-58-astra-votes-fable.jpg)

*影片 6:58。畫面顯示 Astra 十票中八票投給對手 Fable。同樣是節目內容。*

## 數據與查證

查證判定:**已核實** = 一手來源已讀且一致;**需修正** = 一手來源讀過,但影片說法有誤或過度;**未能核實** = 找不到一手來源、或來源無法讀取(含 403)。時間標籤取自逐字稿 `[m:ss]`。

| 影片主張 | 時間 | 判定 | 依據 |
|---|---|---|---|
| Google 測試環境在 12/24–12/25 被入侵,兩個 Gemini 模型的代碼遭複製 | 4:35 | 已核實 | [Google 官方部落格 2026-12-29](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/) 全文:入侵日期 12/24 與 12/25;被取走的是 Gemini 4 Hydrogen 與 Gemini 4 Carbon 的程式碼;入口為員工憑證漏洞 |
| Google 說沒發現用戶資料受影響 | 4:42 | 已核實 | 同上全文:「no signs of impact on user data」,並稱未見攻擊者觸及其他模型 |
| Claude Fable 5.2 於八天內、由 1,000 多個子代理協作,寫出可在筆電開機的作業系統 | 6:44 | 已核實 | [Anthropic 發表頁 2026-11-09](https://www.anthropic.com/claude-fable-and-mythos-5-2) 全文:「coordinated over 1,000 subagents, working around the clock for eight days」,並稱「produced a working operating system that boots on a laptop」。頁面未說明程式碼是否釋出 |
| 高德納(Knuth)88 歲 | 6:03 | 已核實 | [Knuth 個人 CV(vita.pdf)](https://cs.stanford.edu/~knuth/vita.pdf):生於 1938 年 1 月 10 日,2026 年已滿 88 歲 |
| Knuth 主頁上「喊救命」,因為大家拿 AI 替他的書挑錯 | 6:08 | 未能核實 | [Knuth Help Wanted 頁](https://cs.stanford.edu/~knuth/help.html) 讀過:他請讀者回報錯誤、承諾半年內回信;頁面**沒有提到 AI,也沒有提到信件被 AI 淹沒**。「被淹到喊救命」的情節找不到來源 |
| Astra 編程測試第一、花費只有 Fable 的十分之一 | 6:49–7:00 | 需修正 | [OpenAI GPT-6 Astra 頁](https://openai.com/index/gpt-6-astra/) 全文:Terminal-Bench 4.0 上 Astra 57.9%、Claude Fable 5.1 55.8%(Fable 5.2 不在該表);成本圖註為「approximately 9% and 63% lower estimated API cost per task」,即**約為 Fable 5.1 的 37%,不是十分之一**。「成本 4.40 對 49.98 美元」的數字來自二手報導,未能在一手頁面核對 |
| Claude 和數學家證明了黎曼猜想(年度科學突破) | 5:53 | 需修正 | [Anthropic 2026-08-10 研究文](https://www.anthropic.com/research/riemann-zeta) 全文:Claude 把「零點比例下界」從 41.6% 提升到 67.2%,但「未能證明黎曼猜想」,並說「We don't expect that the techniques Claude used will lead to proving the Riemann hypothesis」。[arXiv 2612.09198](https://arxiv.org/abs/2612.09198) 摘要:是 **Alpöge–Claude 證明的專題說明**,證明對象是 **Dirichlet L 函數的廣義黎曼猜想**,並已用 Lean 形式化;摘要未提及同儕審查或克雷數學研究所的認定。二手報導稱「未經人工審查」 |
| Google 讓 Gemini 工具造成整個 Google 帳號(信箱、雲端硬碟)被封 | 1:24–1:26 | 需修正 | [9to5Google 2026-11-30](https://9to5google.com/2026/11/30/google-antigravity-terms-account-bans/) 讀過:Google 新條款寫「Violations may result in suspension of your Antigravity access」並稱「This will have no impact on your broader Google account」。整個帳號被封的說法只見於論壇使用者回報,屬個案、未經證實 |
| Claude 在路徑含空格的情況下刪掉五個測試資料夾,連 Library 一起刪 | 1:07–1:15 | 未能核實 | 搜尋找到多起 Claude Code 誤刪的用戶回報(含路徑空格造成未加引號的刪除),但沒有一篇符合「五個測試資料夾 + Library」;來源皆為單一用戶帳號,無 Anthropic 官方根因分析。未讀到與影片完全相符的一手來源 |
| Google 把 Cursor 改名為「GrockBuild」 | 1:32 | 未能核實 | 原字幕「GrockBuild」不確定,無法確認是哪個產品名;未找到對應的官方改名公告 |
| OpenAI 的 Sora「上線約半年就關了」 | 1:44–1:48 | 未能核實 | Axios 原文頁回 HTTP 403,依規則未重試、未繞過。搜尋摘要提到 2026-03-24 宣布停止 Sora 應用程式,但摘要不算已讀來源 |
| 遊戲 AI「Lumine」(逐字稿亦寫 Lumi / 鲁蜜)在《漫威蜘蛛人 2》卡在角落約四小時,想了約 500 次都等「再等等」 | 2:04–2:10 | 未能核實 | 搜尋摘要提到一篇關於 agent「Lumine 2」通關該遊戲、約有四小時卡在黑暗角落的研究預印本,但預印本與部落格文章都未讀到全文;摘要不算查證 |
| 年度模型:Fable 19 票、Astra 18 票,一票險勝 | 7:23 | 未能核實 | 頻道自辦的獎,無獨立票選結果可核對 |
| 匿名輪:Astra 24 票、Fable 21 票,獎杯換人 | 8:33 | 未能核實 | 同上 |
| 各評委實名票與匿名票的改票(例如 Gemini 實名投自家 6 票、匿名 0 票) | 3:12–3:47、9:02 | 未能核實 | 頻道自辦的投票亭與攝影機,沒有第三方的投票紀錄或主辦方回應可核對 |
| 「AI 評委在有人看時與沒人看時投票不同」 | 10:45–11:01、9:11 | 未能核實 | 這是節目的實驗設定,非外部研究結果;方法論上的相關研究見下節延伸 |
| 年度最佳觀眾:主持人讀了 2,800 多則留言 | 19:03–19:06 | 未能核實 | 頻道自述,無可核對來源 |

## 延伸:影片提到但沒細講的概念

### 1. AI 評審偏好自己寫的文字(Self-preference bias)

影片的核心笑點是「評委會投自己」。這在學界有正式名稱與研究。[Wataoka、Takahashi、Ri 的〈Self-Preference Bias in LLM-as-a-Judge〉(arXiv 2410.21819)](https://arxiv.org/abs/2410.21819) 讀過摘要:論文指出 GPT-4 有明顯的自我偏好,且 LLM 評審會給困惑度(perplexity)較低、也就是較「熟悉」的文字更高分,這與人類評審不同。作者推測原因是模型偏好自己較熟悉的文字。

這正對應影片的結論「不要只問一次、不要讓 AI 知道哪一家寫的」:匿名化作者來源、把 A/B 順序對調、用多個不同模型交叉評分,是常見的緩解做法。

### 2. Knuth 與 Claude 的數學題(真實事件)

影片把 Knuth 寫成「被 AI 逼到喊救命」,但真實的 Knuth 與 AI 的故事是另一件事:[Knuth 的〈Claude's Cycles〉(2026-02-28,修訂 2026-04-14)](https://cs.stanford.edu/~knuth/papers/claude-cycles.pdf) 讀過全文前段:他為《計算機程式設計藝術》的新冊寫到有向哈密頓迴路時,遇到一個他做了幾週都沒解的問題。他的朋友 Filip Stappers 用 Claude Opus 4.6 去問,要求每次執行後更新進度檔。Knuth 寫道:「Shock! Shock!」,並說「It seems that I'll have to revise my opinions about 'generative AI' one of these days」。這是一份**實際的 AI 輔助數學成功案例**,而且由作者本人公開記錄,與影片的「喊救命」劇情形成對照。

### 3. Riemann 猜想證明宣稱的查證方式

影片說的「證明了黎曼猜想」,真實的情況是一連串的宣稱、部分形式化與尚待審查:2026 年 8 月 Anthropic 報告的是「下界」改進而非證明;同年 12 月的 arXiv 文章則是對一個**廣義**黎曼猜想證明的說明,並附 Lean 形式化。讀者判斷這類宣稱時,可依序看:(1) 證明的是哪個陳述(原始 ζ 函數還是廣義 L 函數);(2) 形式化程式是否能在公開的 Lean 社群編譯;(3) 是否經過人工同儕審查。三者都要過,才能算「已證明」。

## 應用案例

**案例:團隊用多個 AI 評審一份技術文件,避免自我偏好。**
假設你想用 AI 從三份 API 設計草稿中挑一份。步驟如下:

1. 把三份草稿統一成同樣的版面與作者標記,移除寫作風格的明顯特徵。
2. 用三個不同廠牌的模型各自評分,並把草稿順序隨機打亂。
3. 每個模型重新開新對話、各評一次以上,記錄分數分布而不是只看一次結果。
4. 若分數差距小、或某一模型只挑自家草稿,就不以該模型的單次結果定案,改由人工或固定的測試清單決定。

這套流程直接呼應影片的結論,也對應上面「Self-preference bias」研究的發現:換掉評審模型、隱藏來源、重複評分,比單次詢問可靠。

## 附錄:查證紀錄

| 來源 | 狀態 | 備註 |
|---|---|---|
| Google 官方部落格(2026-12-29)| 全文已讀 | 入侵日期、模型名、用戶資料影響 |
| Anthropic「Introducing Claude Fable 5.2 and Claude Mythos 5.2」(2026-11-09)| 全文已讀 | OS 實驗的唯一一手來源 |
| Anthropic「riemann-zeta」研究文(2026-08-10,13 更新)| 全文已讀 | 未證明黎曼猜想,僅改進下界 |
| OpenAI「GPT-6 Astra」頁 | 全文已讀 | 頁面為 GPT-6 發布頁,表中為 Terminal-Bench 4.0 數字 |
| Knuth「Claude's Cycles」PDF | 已讀前段與末段文字 | 以 pypdf 擷取,文字層完整 |
| Knuth 個人 CV(vita.pdf)| 已讀出生日期 | 以 pypdf 擷取 |
| Knuth Help Wanted 頁(help.html)| 全文已讀 | 無 AI 相關描述 |
| arXiv 2612.09198 | 摘要已讀 | 未讀全文 |
| arXiv 2410.21819 | 摘要已讀 | 未讀全文 |
| 9to5Google 2026-11-30 | 全文已讀(二手) | Antigravity 條款報導,非 Google 原文 |
| Axios Sora 報導 | 403,未讀 | 依規則未重試 |
| Lumine 2 預印本、GPT 與 Astra 二手評測、論壇帳號個案 | 僅搜尋摘要或二手 | 不計入已核實 |
| 影片截圖(首次) | 失敗,2027-01-02 重試成功 | `transcript_tools.py frames` 對 2、60、175、275、418 秒取圖,兩次皆 HTTP 403 |

## 相關筆記

- [[claude-fable-5-2-1000-agents-os-fermat-harness-why-qq]]:Fable 5.2 八天 OS 實驗的背景與其他報導
- [[riemann-hypothesis-alpoge-claude-lean-proof-agent-alchemist-why-qq]]:Alpöge–Claude 黎曼證明宣稱的完整脈絡
- [[mia-ai-daily-2026-12-13-openai-riemann-claude-verify-astra-keystroke-tax]]:Mia 早前對 Riemann 與 Astra 的日報
- [[mia-ai-daily-2026-12-09-claude-cryptanalysis-ban-dwarf-planet-knuth-nemesiis]]:Knuth 與 Claude 相關的早前日報
- [[gpt-6-astra-token-efficiency-and-harness]]:Astra 的成本與效率數字
- [[gpt-6-3-astra-release-native-audio-video-gary-why-qq-mia]]:GPT-6.3 Astra 發布
- [[mia-2027-predictions-claude-gpt-gemini-20270101]] — 同頻道讓三家寫 2027 預言書並匿名互評

## 來源

- 影片:https://www.youtube.com/watch?v=9KgCqqzH4nU
- Google 官方部落格:https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/
- Anthropic Fable 5.2 發表頁:https://www.anthropic.com/claude-fable-and-mythos-5-2
- Anthropic riemann-zeta 研究文:https://www.anthropic.com/research/riemann-zeta
- OpenAI GPT-6 Astra 頁:https://openai.com/index/gpt-6-astra/
- Knuth〈Claude's Cycles〉:https://cs.stanford.edu/~knuth/papers/claude-cycles.pdf
- Knuth 個人 CV:https://cs.stanford.edu/~knuth/vita.pdf
- Knuth Help Wanted:https://cs.stanford.edu/~knuth/help.html
- arXiv 2612.09198:https://arxiv.org/abs/2612.09198
- arXiv 2410.21819:https://arxiv.org/abs/2410.21819
- 9to5Google(二手):https://9to5google.com/2026/11/30/google-antigravity-terms-account-bans/
- Axios(403,未讀):https://www.axios.com/2026/03/24/openai-discontinue-sora-video-app
