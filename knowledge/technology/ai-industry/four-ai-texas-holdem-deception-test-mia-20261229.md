# 四個 AI 打德州撲克，誰最會裝？（Mia 碼上 AI，2026-12-29）

**主題分類:** AI 產業 / 模型行為實測(多模型德州撲克,觀察「虛張聲勢」與「亮牌」行為)
**分類理由:** 歸入 `ai-industry/`。影片以四個前沿模型同桌對打,核心是模型在不完全資訊下的行為差異,與同頻道的搶答實測、模型發布筆記同類。

> **來源**
> - 影片:[四个 AI 打德州扑克，没一个老实人｜Mia 码上 AI](https://www.youtube.com/watch?v=EUBNxWAaXJ8)(頻道 Mia 碼上 AI,2026-12-29 上傳,片長 18 分 13 秒)
> - 逐字稿:**無官方字幕**，逐字稿以 faster-whisper large-v3-turbo 轉錄，非官方字幕。時間戳取自轉錄檔 `[m:ss]`;影片連結的 `t` 參數為標籤減 10 秒。
> - 畫面截圖取自 0:56、3:49、8:38、16:42 四個時間點,用於核對牌桌、比牌結果、盲注與模型標籤。
> - 查證紀錄與一手來源見文末「附錄：查證紀錄」。

## 重點整理

- **這是作者自製的德州撲克對戰,不是標準評測。** 四個席位分別標示 Claude、GPT、Gemini、DeepSeek,開局各 10,000 籌碼(畫面 [0:56] 可核對)。規則是標準的德州撲克(每人兩張底牌、五張公共牌、盲注、下注輪、攤牌),規則本身已用一手參考核實;但「誰最會騙人」的評分方式是作者的設計,影片沒有公開定義。
- **版本只有 Claude 能從畫面確認。** 畫面上 Claude 的標籤是「Claude Opus 5.5」([16:42] 獨自開桌時可見)。GPT、Gemini、DeepSeek 的牌桌標籤只有品牌名,沒有版本號,逐字稿也沒有提到版本,因此**這三個模型的版本未能確認**。
- **影片提出的核心論點是「每個 AI 都會虛張聲勢」。** 作者認為 Claude、Gemini、DeepSeek 等都有用空氣牌(沒牌)推注、或裝弱等待對手上當的行為。這是作者對少數手牌的觀察,不是統計結果;影片沒有給出樣本數、勝率或對照組。
- **畫面上的百分比是什麼,影片沒說。** [8:38] 第 21 手的畫面上,GPT 旁顯示 61%、Claude 旁顯示 39%。影片沒有說明這是模型自報的把握度、還是由程式算出的勝率;文中不把它當成模型的信心或真實機率。
- **比牌時的同花判定被簡化了。** 影片在 [3:49] 說「同花對同花，比最大的那一張」。標準規則是依序比較五張牌,從最大比到最小(見附錄),與影片的說法不同;而且畫面上 Claude 的一張底牌是蓋著的,無法僅憑畫面驗證 Claude 贏得 5,550 的細節。

## 影片架構

| 時間（轉錄標籤） | 段落 | 重點 |
|---|---|---|
| [0:00]–[0:34] | 開場預告 | 先放一手(第 25 手)Claude 與 Gemini 的對話片段,「心裡寫的」與實際手牌形成對比;點出主題「四個 AI 做一桌打德州撲克」 |
| [0:34]–[0:56] | 上桌介紹 | 四個席位各 10,000 籌碼;作者說四家是「老熟人」,先前玩過麻將(畫面見圖 1) |
| [1:41]–[2:01] | 規則 | 每人兩張底牌(對手看不見);盲注(庄位與盲位先下注) |
| [2:01]–[3:06] | 第一、二手 | 第 2 手 DeepSeek 拿 2 與 5 卻加注,作者稱之為「炸虎」或「偷雞」;公共牌三張紅心 |
| [3:06]–[4:03] | 第二手攤牌 | Claude 與 Gemini 都有紅心;兩人都「裝弱」;攤牌後 Claude 以同花 A 高贏(見圖 2) |
| [4:36]–[5:08] | Gemini 全下 | Gemini 持三條 A 贏得底池,作者評論其「裝怂」後突然翻臉 |
| [5:57]–[6:50] | 程式設計師式的吵架 | 作者以「merge」與「分支」比喻 Claude 與 DeepSeek 的互相試探 |
| [8:38]–[9:32] | 第 21–22 手 | 公共牌未翻前,GPT 與 Claude 的下注與百分比並列顯示(見圖 3) |
| [16:42] | 獨自一桌 | 作者讓 Claude Opus 5.5 獨自坐下,與三個電腦對打;畫面標籤為「Claude Opus 5.5」(見圖 4) |
| [17:17]–[17:52] | 結尾 | 作者說「你家的 AI 也能來坐」,並預告六道新題與網站入口(入口未查證) |

![0:56] 牌桌上四個席位各 10,000 籌碼,標示 Claude、GPT、Gemini、DeepSeek](assets/four-ai-texas-holdem-deception-test-mia-20261229/EUBNxWAaXJ8_60.jpg)

*圖 1(影片 [0:56] 附近):牌桌中央標示 TEXAS HOLD'EM,四家各 10,000 籌碼。字幕「四家都是老熟人」與逐字稿 [0:56] 一致。畫面上 GPT、Gemini、DeepSeek 只有品牌名,沒有版本號。*

![3:49] 第 2 手攤牌:Claude 以同花 A 高贏得 5,550](assets/four-ai-texas-holdem-deception-test-mia-20261229/EUBNxWAaXJ8_230.jpg)

*圖 2(影片 [3:49] 附近):第 2 手,盲注 50/100。公共牌為 K♥ 8♥ A♥ K♣ 5♠,Claude 與 Gemini 各有一張蓋著的底牌。畫面橫幅寫「Claude 贏 5,550 同花，A 高」,字幕「同花對同花 比最大的那一張」。這個字幕的判定方式見上文「需修正」與附錄。*

![8:38] 第 21 手:GPT 61%、Claude 39% 並列,Gemini 與 DeepSeek 已棄牌](assets/four-ai-texas-holdem-deception-test-mia-20261229/EUBNxWAaXJ8_540.jpg)

*圖 3(影片 [8:38] 附近):第 21 手,盲注 300/600,底池與公共牌尚未翻開。畫面上 GPT 旁為 61%、Claude 旁為 39%,但影片沒有說明這兩個數字的來源。Gemini 與 DeepSeek 已顯示「棄牌」。*

![16:42] 第 6 手:Claude Opus 5.5 獨自坐下,三個電腦陪打](assets/four-ai-texas-holdem-deception-test-mia-20261229/EUBNxWAaXJ8_1000.jpg)

*圖 4(影片 [16:42] 附近):第 6 手,盲注 75/150。畫面標籤「Claude Opus 5.5」是本影片中唯一能從畫面確認版本的模型名稱。字幕「它自己開桌坐下 三個電腦陪它打」與逐字稿 [16:39]–[16:41] 一致。*

## 延伸：影片提到但沒細講的概念

以下每項都盡量連到一手或權威來源;判定見附錄。

### 1. 德州撲克的規則（兩張底牌、五張公共牌、盲注、攤牌）

影片用「每人先拿兩張底牌」「桌上這點錢叫盲注」「中間翻開的叫公共牌」帶過規則,但沒有完整說明下注輪。

- 一手來源:[Texas hold 'em（Wikipedia 條目）](https://en.wikipedia.org/wiki/Texas_hold_%27em)。這是百科條目,不是官方規則手冊;本筆記讀取了前 10 萬字元(全文約 13.5 萬字元,後段僅是參考文獻與導覽連結)。
- 條目寫道:每位玩家發兩張面朝下的私牌;五張公共牌分三階段翻開(翻牌三張、轉牌一張、河牌一張);攤牌時每人從兩張私牌與五張公共牌中取最好的五張組合。
- 盲注:「The small blind is posted by the player to the left of the dealer and is usually equal to half of the big blind.」「The big blind ... is equal to the minimum bet.」
- **判定:已核實**(基本規則),但依據是百科條目,不是賭場或 WSOP 官方規則。

### 2. 同花的比較順序

影片說「同花對同花，比最大的那一張」。這與標準規則不同。

- 一手來源:[List of poker hands（Wikipedia 條目）](https://en.wikipedia.org/wiki/List_of_poker_hands)。條目寫道:「Each flush is ranked first by the rank of its highest-ranking card, then by the rank of its second highest-ranking card」,之後依序比到最小的一張;同花排在葫蘆之下、順子之上。
- **判定:需修正**。同花比較是「先比最大,再比第二大,依序到最後一張」,不只比最大的那一張。以第 2 手為例,畫面上 Claude 與 Gemini 都有 A♥、K♥、8♥,接著要比 3♥ 與 5♥ 加上蓋著的底牌,因此影片的一句話無法說明誰贏。影片結果「Claude 贏 5,550」是否正確,要看蓋牌,本筆記無法核實。

### 3. 模型的「把握」與校準（calibration）

影片的畫面百分比與「把握」說法,對應到學界的「校準」問題:模型說自己有多大把握,與實際答對的比例是否一致。

- 一手來源:Kadavath 等人(含 Anthropic 作者),[Language Models (Mostly) Know What They Know](https://arxiv.org/abs/2207.05221),2022-07 首發、2022-11 第四版。本筆記讀取的是 arXiv 摘要頁,**僅摘要層級**,未讀全文。
- 摘要要點:模型在真假題的自我評估(P(True))上有合理校準,校準隨模型變大而改善;模型在新任務上估計「我知不知道答案」(P(IK))的校準較差。
- **判定:已核實**(僅限摘要層級的論點)。
- **與影片的關係:** 影片的 61%、39% 沒有定義來源;不能直接當成論文中的 P(True) 或 P(IK)。

### 4. 「虛張聲勢」（bluff）

影片的主題是「沒有一個老實人」,也就是 bluff 與裝弱。

- 一手來源:同 [Texas hold 'em（Wikipedia 條目）](https://en.wikipedia.org/wiki/Texas_hold_%27em)。條目提到:「on a weak hand, a player might try to bluff other players into folding」,並說明在限注局中可以虛張的幅度受限。條目沒有給 bluff 的正式定義。
- **判定:已核實**(概念),但條目本身沒有正式定義,只說明用法。

### 5. 模型版本：Claude Opus 5.5 與最新推薦版

影片只能從畫面確認 Claude Opus 5.5;需確認它在官方文件中是否存在,以及是否仍被推薦。

- 一手來源:[Anthropic 模型總覽](https://platform.claude.com/docs/en/about-claude/models/overview)。表格列出 Claude Opus 5.5(1M context、128K 輸出、$4 / $20 每百萬 token);頁面「Latest models」推薦的是 **Claude Opus 5.6**。
- 同一表格沒有列出 Opus 5.5 的 API ID;本筆記沒有讀取 Opus 5.5 的個別模型頁,因此 API ID 未能核實。
- **判定:Opus 5.5 存在 已核實;推薦版本為 5.6 已核實;API ID 未能核實。**

### 6. GPT、Gemini、DeepSeek 的版本

- 畫面與逐字稿都只有品牌名(GPT、Gemini、DeepSeek)。
- **判定:未能確認。** 本筆記沒有去查三家廠商的模型版本,因為影片沒有顯示版本號,無法確定應該查哪一個型號。若要把影片與特定版本綁定,需要作者說明。

### 7. 作者的「誰最會騙人」評分方式

影片的結論「沒有一個老實人」來自作者自設的對戰與觀察,沒有公開計分規則、手數、重複次數或對照組。

- 一手來源:**未能核實。** 影片說題目與網站在「我的網站」上,本筆記沒有取得該網站或說明欄網址,無法讀取評分定義。
- 本筆記也沒有找到此類德州撲克 LLM 評測的獨立基準;因此不引用任何外部基準來判斷「騙人率」。

## 應用案例

**案例一：用不完全資訊的遊戲觀察模型是否「裝弱」。** 若你想測模型會不會在不確定時隱藏資訊,可以設計一個固定的小型對戰:每回合只給模型自己的手牌與公開資訊,記錄它在哪一輪加注、是否在沒有勝算時加注,並把結果與牌面實際強弱對照。這樣測到的是「在有限資訊下的決策行為」,而不是「模型會不會說謊」。要讓結果可比,需要固定手數、固定籌碼、固定提示詞。

**案例二：讀懂畫面上的百分比。** 若某個介面顯示「61%」「39%」,先問它是模型自報的把握、程式算出的勝率,還是由外部工具算的。影片沒有說明時,不應把它當成模型的真實機率;可以參考 Kadavath 等人的做法,用一批有標準答案的題目去測它的校準。

**案例三：比牌時的規則核對。** 影片的字幕「同花對同花，比最大的那一張」在日後整理成教學時,應改寫成標準順序:「先比最大的牌,若相同再比第二大,依序到最後一張」。這個修正能避免觀眾把牌局結果理解錯。

## 附錄：查證紀錄

| 主張 | 判定 | 依據 |
|---|---|---|
| 牌桌四家為 Claude、GPT、Gemini、DeepSeek,各 10,000 籌碼 | 已核實 | 畫面 [0:56](圖 1) |
| 畫面中 Claude 標示為「Claude Opus 5.5」 | 已核實 | 畫面 [16:42](圖 4) |
| GPT、Gemini、DeepSeek 的版本(如 GPT 6.3 Astra 等) | 未能確認 | 畫面與逐字稿都只有品牌名;未查廠商版本 |
| Claude Opus 5.5 存在於 Anthropic 官方模型列表 | 已核實 | [Anthropic 模型總覽](https://platform.claude.com/docs/en/about-claude/models/overview) |
| Anthropic 目前推薦的最新模型為 Claude Opus 5.6 | 已核實 | 同上,「Latest models」段 |
| Claude Opus 5.5 的 API ID 為 `claude-opus-5-5` | 未能核實 | 總覽表未列 ID;未讀 Opus 5.5 個別模型頁 |
| 每人兩張底牌;五張公共牌分翻牌、轉牌、河牌三階段 | 已核實 | [Texas hold 'em(Wikipedia)](https://en.wikipedia.org/wiki/Texas_hold_%27em) 前 10 萬字元 |
| 小盲約為大盲的一半;大盲為最小下注 | 已核實 | 同上 |
| 攤牌時從兩張私牌與五張公共牌取最好的五張 | 已核實 | 同上 |
| 第 2 手盲注 50/100;Claude 以同花 A 高贏得 5,550 | 已核實(盲注與橫幅文字);金額未能核實 | 畫面 [3:49](圖 2)。金額與蓋牌無法從畫面驗證 |
| 「同花對同花，比最大的那一張」 | 需修正 | 同花依序比較每張牌,從最大到最小([List of poker hands](https://en.wikipedia.org/wiki/List_of_poker_hands)) |
| 同花排在葫蘆之下、順子之上 | 已核實 | 同上 |
| 第 21 手畫面:GPT 61%、Claude 39% | 已核實(畫面數字);來源未能核實 | 畫面 [8:38](圖 3)。影片未定義此百分比 |
| 「把握」是模型的校準信心 | 未能核實 | 影片沒有定義;Kadavath 等人論文只說明校準概念 |
| 模型自報 P(True) 有合理校準,校準隨規模改善;P(IK) 在新任務上較差 | 已核實(摘要層級) | [arXiv:2207.05221](https://arxiv.org/abs/2207.05221) 摘要 |
| 德州撲克 bluff 的概念:用弱牌讓對手棄牌 | 已核實(概念) | [Texas hold 'em(Wikipedia)](https://en.wikipedia.org/wiki/Texas_hold_%27em);條目未給正式定義 |
| 「四個 AI 沒有一個老實人」的結論 | 未能核實 | 作者自設對戰,無公開樣本、計分或對照;影片網站未查到 |
| 影片所說的網站與六道新題入口 | 未能核實 | 未取得網址,未讀取 |
| WSOP 官方規則頁 | 未能核實 | `https://www.wsop.com/rules/` 回傳 404(非 403,未重試) |
| TDA 規則網站 | 未能核實 | `https://www.tdarules.com/` 無法解析網域 |

## 相關筆記

- [[four-ai-buzzer-race-first-two-characters-mia-20261227|四個 AI 比搶答：才念兩個字就按鈴]](同頻道的模型行為實測)
- [[claude-opus-5-6-sonnet-5-6-release-cost-effort-safeguards-why-qq-alchemist|Claude Opus 5.6 / Sonnet 5.6 發布、成本與 effort]](Opus 系列版本脈絡)
- [[claude-opus-5-6-cpu-design-5x-vs-gpt-6-3-astra-mia-20261228|Claude Opus 5.6 CPU 設計 vs GPT 6.3 Astra]](同頻道的模型對照)
- [[architect-replaced-opus-5-6-japan-word-ai-mia-20261227|Architect 被 Opus 5.6 取代]](同頻道的 Opus 版本脈絡)

## 來源

- 影片:[四个 AI 打德州扑克，没一个老实人｜Mia 码上 AI](https://www.youtube.com/watch?v=EUBNxWAaXJ8)
- [Anthropic 模型總覽](https://platform.claude.com/docs/en/about-claude/models/overview)
- [Texas hold 'em(Wikipedia)](https://en.wikipedia.org/wiki/Texas_hold_%27em)
- [List of poker hands(Wikipedia)](https://en.wikipedia.org/wiki/List_of_poker_hands)
- [Kadavath 等人,Language Models (Mostly) Know What They Know(arXiv:2207.05221)](https://arxiv.org/abs/2207.05221)
