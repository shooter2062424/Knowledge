# 四個 AI 比搶答：才念兩個字就按鈴，AI 在賭什麼？（Mia 碼上 AI，2026-12-27）

**主題分類:** AI 產業 / 模型行為實測(搶答式「要不要先答」測試)
**分類理由:** 歸入 `ai-industry/`。影片的重點是比較四個前沿模型的行為差異,與同頻道的 AI 日報、模型發布筆記同類;雖有創意包裝,但核心是模型能力與行為,不是 applied-ai 的設計或生成流程。

> **來源**
> - 影片:[GPT、Claude 等四個 AI 比搶答，才念兩個字就按鈴｜Mia 碼上 AI](https://www.youtube.com/watch?v=2PEFhH3qAjA)(頻道 Mia 碼上 AI,2026-12-27 上傳,片長 11 分 45 秒)
> - 逐字稿:**無官方字幕**,以 CPU/Whisper 轉錄取得,**非官方字幕**;時間戳取自轉錄檔 `[m:ss]`。畫面截圖於 0:02:00、4:05、9:00、10:11 取得,用於核對計分板與「聊天時」字幕。
> - 本筆記的一手來源與查證結果見下方「附錄：查證紀錄」。

## 重點整理

- **這是一場自製的「搶答」測試,不是標準評測。** 主持人逐字念題,四個模型(Claude、GPT、Gemini、DeepSeek)每聽到一個字都可以按鈴搶答;答對 +1、答錯 −1、答錯即出局。影片的計分方式與題目都是作者自訂。
- **測的不是「回應速度」,而是「什麼時候敢開口」。** 按鈴的時機取決於模型對答案的把握度;影片把它叫做「把握」百分比(例如 GPT 在念到「高、五、零」後從 87% 跳出,Gemini 只有 55%,沒敢按)。影片沒有說明這些百分比是模型自報、還是從機率推得,無法查證其定義。
- **最終分數:** Gemini 8 分(全場只按了 8 次,8 次全對)、Claude 2 分、GPT 2 分、DeepSeek −3 分。計分板畫面在 [8:58]–[9:00] 可核對(見圖 3)。
- **作者的主要論點:** 四個模型「本來全都會」。作者再讓它們整題聽完後各答一次,80 個回答全對;下半場丟掉的分數,影片說「沒有一分是真不會,全是沒聽完就按了」。這個結論只來自作者自己的重測,沒有獨立重現。
- **聊天框沒有「等」的選項。** 影片說明:賽場上可以按也可以等,但在聊天框裡你一送出,模型就必須答、預設不反問(見圖 4,[10:08])。這是作者的說法,我們沒有找到對應的產品文件可以核實。
- **實用建議(影片提出):** 把題目的條件寫完整,並在結尾加一句「信息不夠就先問我,別猜」。這個建議的效果本身沒有測量,屬於作者的經驗判斷。

## 影片架構

| 時間(轉錄標籤) | 段落 | 重點 |
|---|---|---|
| [0:00]–[1:10] | 開場與規則 | 四個模型:Claude Opus 5.5、GPT 6.3 Astra、Gemini 4 Neon、DeepSeek V4.1 Flash(見附錄核實);20 題、逐字念、按鈴規則 |
| [1:10]–[2:00] | 第 3 題「高五零」 | 模型在念到第三字時把握跳到 87%(GPT)並按鈴;「網球零分念 love」用來說明模型是在猜出題人 |
| [2:00]–[2:10] | 「把握」的差異 | Gemini 同樣猜台北 101,但只有 55% 把握,沒有按鈴(見圖 1) |
| [2:10]–[3:30] | 前幾題 | 「蝙蝠、唯一會飛的哺乳動物」等題,作者用「歷史把握」回放;第 5 題 AlphaGo 題 GPT 先答 |
| [3:30]–[4:20] | 中場 | 計分板:GPT 7、Gemini 5、Claude 0、DeepSeek −1(見圖 2,[4:06]) |
| [4:20]–[8:45] | 下半場:陷阱題 | 作者刻意寫「開頭像問 A、後半句問 B」的題;模型常在前半句就搶答;第 11 題俄羅斯被多次搶按 |
| [8:45]–[9:00] | 終場 | Gemini 8 分冠軍(8 次按鈴全對);GPT 按 0 共 18 次 |
| [9:00]–[10:00] | 重測與解讀 | 同 20 題整題念完再答,80 次全對;作者把「沒聽完就按」歸為主因 |
| [10:00]–[10:50] | 聊天框建議 | 「你一發送，它就必須答、默認不反問」;附上「信息不夠就先問我」的寫法(見圖 4,[10:08]) |
| [10:50]–[11:29] | 結尾 | 作者把 20 題做成網站小遊戲;呼籲「AI 不是不會，是太急」 |

![影片 2:00 畫面:GPT 把握跳到 87%,Gemini 仍在 20%(字幕稍後寫 55%)](assets/four-ai-buzzer-race-first-two-characters-mia-20261227/buzzer-0200-gpt-87pct.jpg)

*圖 1(影片 [1:58]–[2:00] 畫面):第三題「高 50」,GPT 寫「台北 101 大樓」把握 87%,並顯示「把握跳到 87% 按鈴」字幕。畫面右側 Gemini 卡片此刻顯示 20%,與旁白 [2:04] 所說「只有 55%」不同;本筆記未抽取 2:04 的畫面,此差異未能核實(見附錄)。*

![影片 4:06 中場計分板:GPT 7、Gemini 5、Claude 0、DeepSeek −1](assets/four-ai-buzzer-race-first-two-characters-mia-20261227/buzzer-0405-midgame-scores.jpg)

*圖 2(影片 [4:06]–[4:10] 附近):第 10 題「貝多芬《歡樂頌》是第幾號交響曲」,計分板為 Claude 0、GPT 7、Gemini 5、DeepSeek −1。字幕「這道題我可沒挖坑,是他們自己搶進去的」對應 [4:01]。*

![影片 8:58 終場比分:Claude 2、GPT 2、Gemini 8、DeepSeek −3](assets/four-ai-buzzer-race-first-two-characters-mia-20261227/buzzer-0900-final-scores.jpg)

*圖 3(影片 [8:58]–[9:00]):終場比分 Claude 2、GPT 2、Gemini 8、DeepSeek −3;字幕「DeepSeek 負 3 分 來的時候 0 分」與轉錄 [9:00] 一致。*

![影片 10:08 聊天時沒有「等」的選項](assets/four-ai-buzzer-race-first-two-characters-mia-20261227/buzzer-1008-chat-no-wait.jpg)

*圖 4(影片 [10:08]):左側「賽場上」有「按 / 等」兩個選項;右側「聊天時」的「等」被劃掉,字幕「你一發送，它就必須答，默認不反問」。這是作者的示意圖,不是產品介面截圖。*

## 延伸：影片提到但沒細講的概念

影片提到的概念大多只有一句話帶過。以下每一項都連到能查證的一手來源,並給出判定。

### 1. 模型的「把握度」與校準（calibration）

影片用「把握 87%」「只有 55%」描述模型的信心,卻沒有說明這個數字是什麼、怎麼算的。學界常用的對應概念是**校準**:模型說自己有 p 的把握時,實際答對的比例是否也接近 p。

- 一手來源:Kadavath 等人(Anthropic 團隊),[*Language Models (Mostly) Know What They Know*](https://arxiv.org/abs/2207.05221),2022-07(arXiv:2207.05221);本筆記讀的是 [HTML 版本](https://arxiv.org/html/2207.05221)的前 100,000 字(全文 139,105 字,後段未讀)。
- 論文的重點:
  - 「P(True)」(模型對自己提出的答案判斷為真的機率)在**零樣本**下校準不佳,常常落在 50% 附近;**少樣本**後校準改善。
  - 論文寫道:「We find that in almost all cases, calibration improves with model size and capability.」
  - 「P(IK)」(模型知不知道答案)在新任務上「struggle with calibration」。
- **判定:已核實**(核心論點與引文經原文確認;數字只讀到部分段落)。
- **與影片的關係:** 影片的 87%、55% 沒有定義,不能直接當作論文的校準機率;它們比較像模型在搶答當下的內部信心,來源與計算方式未公開。

### 2. 澄清式反問（clarifying question）與歧義題

影片的核心是「題目還沒念完就答」,相當於研究中的**歧義題**:問題的條件不完整,模型應該反問,還是直接猜。

- 一手來源:Kuhn、Gal、Farquhar,[*CLAM: Selective Clarification for Ambiguous Questions with Generative Language Models*](https://arxiv.org/abs/2212.07769),2022-12(arXiv:2212.07769);讀的是 [HTML 版本](https://arxiv.org/html/2212.07769)的摘錄結果。
- 論文的重點:
  - 作者寫道:現有語言模型「rarely ask users to clarify ambiguous questions and instead give incorrect answers」。
  - Default GPT「almost never asks for clarification」。
  - 在 Ambiguous TriviaQA(λ=0.8)上,調整後準確率:Default GPT 34.25、Always prompt for clarification 48.25、CLAM 54.40(論文 Table 4)。
- **判定:已核實**(質性結論經引文確認;論文模型為 text-davinci-002 等 2022 年的模型,**不是影片中的 2026 年模型**)。
- **需要注意:** 這篇論文顯示「少反問」在 2022 年的模型上是普遍現象;影片說的「聊天時默認不反問」是否適用於 2026 年的產品,沒有查到當前官方文件,見附錄第 6 列。

### 3. 「搶答」本身：下一詞預測與提早作答

影片用「給他半句話,他就排好後半句」解釋模型為何能早早按鈴,這是**自回歸語言模型依前文預測下一個 token**的基本機制。

- **判定:未能核實。** 本次沒有抓取作為一手來源的原始論文或廠商文件(如 GPT-3 論文 arXiv:2005.14165 或 Transformer 原文),因此「下一詞預測」只是影片作者的通俗說法,未經一手來源確認。

### 4. 模型版本名稱（影片中的四個模型）

影片說的是 Claude Opus 5.5、GPT 6.3 Astra、Gemini 4 Neon、DeepSeek V4.1 Flash。這些名稱都對應到廠商的官方模型頁:

- **Claude Opus 5.5**:出現在 [Anthropic 模型總覽](https://platform.claude.com/docs/en/about-claude/models/overview) 的完整表中(輸入 $4/MTok、輸出 $20/MTok,有獨立的 opus-5-5 模型頁)。但同一頁的「最新模型」建議的是 **Claude Opus 5.6**(`claude-opus-5-6`)。影片所用的是**較舊的 Opus 5.5**,不是目前推薦版本。
- **GPT 6.3 Astra**:出現在 [OpenAI 模型頁](https://developers.openai.com/api/docs/models)的旗艦列表,模型 ID 為 `gpt-6.3-astra`,卡片名稱為 "Astra"。
- **Gemini 4 Neon**:在 [Google AI Studio 模型頁](https://aistudio.google.com/docs/models)中,「Gemini 4」是系列名稱,單一模型的名稱為 "Gemini Neon",模型代號 `gemini-4-neon`。「Gemini 4 Neon」是影片的合稱,並非頁面上的正式名稱。
- **DeepSeek V4.1 Flash**:在 [DeepSeek 定價頁](https://api-docs.deepseek.com/quick_start/pricing)中,API 名稱為 `deepseek-flash`,版本為 `DeepSeek-V4.1-Flash-1214`。

- **判定:已核實**(四個模型都存在於廠商頁面)。**未能核實**的部分是影片是否說明實際使用的模型 ID、推理強度(effort)與是否開啟 thinking,影片沒有提及。

### 5. 網球的「零分念 love」

影片說網球的零分不念「零」,而念「love」,並以此說明模型猜的是出題人的習慣。

- **判定:未能核實。** 本次沒有抓取網球規則的官方文件(如 ITF 規則),因此這個說法只是作者的科普陳述,未經一手來源確認。

## 應用案例

**案例一：把題目寫完整,避免模型搶答。** 假設你問:「面積最大的國家是哪個?」模型幾乎立刻回答「俄羅斯」。若你真正想問的是「最小的國家」,它就答錯了。影片的建議是把條件寫在前面,例如:「請找出面積最小的國家;如果『最小』的定義有歧義(面積或人口),請先問我,不要猜。」這裡的「先問我」是影片作者的寫法;CLAM 論文顯示 2022 年的模型很少主動反問,所以用明確的指令要求反問是合理的做法。效果是否在 2026 年模型上成立,本筆記沒有測量。

**案例二：用同一份題庫測自己的模型。** 作者說他把 20 題做成網站小遊戲。若你想自己測,可以用同樣的方法:逐字輸入題目、在每個字之後問模型「現在能答嗎?」,並記錄它在第幾個字就敢回答、答對與否。這樣測到的是「提前作答的傾向」,而不是速度;要比較模型,題目數量與計分規則必須固定,否則結果不能互相比較。

**案例三：看懂「把握度」的顯示。** 若某個介面顯示「把握 87%」,先問它這個數字怎麼來的。依 Kadavath 等人的論文,模型自報的機率在零樣本下通常校準不佳;在沒有說明來源前,不要把它當成真實的答對率。

## 附錄：查證紀錄

| 主張 | 判定 | 依據 |
|---|---|---|
| 四個模型為 Claude Opus 5.5、GPT 6.3 Astra、Gemini 4 Neon、DeepSeek V4.1 Flash | 已核實(名稱略有差異) | 四個廠商頁面:[Anthropic](https://platform.claude.com/docs/en/about-claude/models/overview)(Opus 5.5 在完整表中,但推薦的最新版是 Opus 5.6)、[OpenAI](https://developers.openai.com/api/docs/models)(GPT-6.3 Astra,ID `gpt-6.3-astra`)、[Google AI Studio](https://aistudio.google.com/docs/models)(Gemini Neon,ID `gemini-4-neon`;"Gemini 4 Neon" 是合稱)、[DeepSeek](https://api-docs.deepseek.com/quick_start/pricing)(`deepseek-flash` = DeepSeek-V4.1-Flash-1214) |
| 影片用的是 Opus 5.5,不是目前推薦的 Opus 5.6 | 已核實 | Anthropic 模型總覽頁「Latest models」推薦 Opus 5.6 |
| 中場計分板 GPT 7、Gemini 5、Claude 0、DeepSeek −1 | 已核實 | 影片截圖 [4:06]–[4:10] 附近(圖 2)與轉錄 |
| 終場比分 Gemini 8、Claude 2、GPT 2、DeepSeek −3 | 已核實 | 影片截圖 [8:58]–[9:00](圖 3)與轉錄 |
| 「把握跳到 87%」(GPT,第 3 題) | 已核實 | 截圖 [2:00](圖 1)與轉錄 [1:58] |
| Gemini「只有 55% 把握」 | 未能核實 | 轉錄 [2:04] 有此說法,但截圖 [2:00] 顯示 Gemini 為 20%;未抽取 2:04 畫面確認 |
| 模型校準:零樣本 P(True) 校準不佳;校準隨模型變大改善 | 已核實 | Kadavath 等人 2022(arXiv:2207.05221)HTML 版前 100,000 字(全文 139,105 字,後段未讀) |
| 現有語言模型很少反問歧義題,而傾向於給出錯誤答案 | 已核實 | Kuhn、Gal、Farquhar 2022 CLAM(arXiv:2212.07769)HTML 版摘錄;模型為 2022 年的 text-davinci-002 |
| CLAM 的調整後準確率 Default GPT 34.25 → CLAM 54.40 | 已核實 | 同上,Table 4(摘錄結果) |
| 作者重測:同 20 題整題念完再答,80 個回答全對 | 未能核實 | 只有作者自述;沒有獨立重現,也沒有測試原始資料 |
| 「沒有一分是真不會,全是沒聽完就按」 | 未能核實 | 作者的結論;同第上一列,無獨立來源 |
| 聊天框沒有「等」的選項,預設不反問 | 未能核實 | 只看到作者的示意圖;沒有查到 2026 年廠商的產品文件確認此行為 |
| 答錯不扣分(聊天時) | 未能核實 | 作者的說法,無產品文件 |
| 「下一詞預測」是模型提前作答的原因 | 未能核實 | 本次未抓取作為一手來源的原始論文或廠商文件 |
| 網球零分念 love | 未能核實 | 未抓取 ITF 規則文件 |
| 測試的計分:答對 +1、答錯 −1、答錯出局 | 已核實(作者規則) | 影片規則說明;這是作者自訂規則,不是標準評測 |
| 影片用的模型版本、推理強度與 thinking 設定 | 未能核實 | 影片未說明;不能從影片判斷 |
| 有獨立的標準測試定義這種「搶答」 | 未能核實 | 本次未找到任何標準評測與之對應;影片是自製的遊戲 |

**查證過程備註:**
- Anthropic 文件網址 301 轉向 `platform.claude.com`,OpenAI 轉向 `developers.openai.com`,Google 轉向 `aistudio.google.com`。這些都是廠商自家網域的轉址,本次依轉址讀取。
- arXiv 的 PDF 版本回傳的是未解析的二進位內容,無法讀到正文;因此改讀 arXiv 的 HTML 版本。這不是被拒絕存取,而是格式問題。
- 沒有遇到 403 或拒絕存取的來源。
- 影片截圖以 `frames` 工具抽取;其中一次下載回傳 403,重試後成功。10:11 的截圖也曾失敗並重試成功。

## 相關筆記

- [[gpt-6-3-astra-release-native-audio-video-gary-why-qq-mia]](GPT-6.3 Astra 的發布與能力)
- [[gemini-4-neon-harness-swe-sweep-12-8-vs-39-why-qq]](Gemini 4 Neon 的實測)
- [[claude-opus-5-6-sonnet-5-6-release-cost-effort-safeguards-why-qq-alchemist]](Claude Opus 5.6 的發布與推理強度設定)
- [[santa-one-night-fermi-tsp-claude-assumption-audit-mia]](同頻道 Mia 的 Claude 行為實測,未逐字讀過,僅依主題相近而連結)
- [[ai-morning-news-weekly-2026-12-21-to-12-22-mia]](同期 Mia 碼上 AI 的 AI 日報週報)
- [[four-ai-texas-holdem-deception-test-mia-20261229]](同頻道的四模型德州撲克對戰,同樣是作者自設的行為實測)

## 來源

- 影片:<https://www.youtube.com/watch?v=2PEFhH3qAjA>
- Kadavath 等人,*Language Models (Mostly) Know What They Know*:<https://arxiv.org/abs/2207.05221>、<https://arxiv.org/html/2207.05221>
- Kuhn、Gal、Farquhar,*CLAM: Selective Clarification for Ambiguous Questions with Generative Language Models*:<https://arxiv.org/abs/2212.07769>、<https://arxiv.org/html/2212.07769>
- Anthropic 模型總覽:<https://platform.claude.com/docs/en/about-claude/models/overview>
- OpenAI 模型頁:<https://developers.openai.com/api/docs/models>
- Google AI Studio 模型頁:<https://aistudio.google.com/docs/models>
- DeepSeek 定價與模型頁:<https://api-docs.deepseek.com/quick_start/pricing>
