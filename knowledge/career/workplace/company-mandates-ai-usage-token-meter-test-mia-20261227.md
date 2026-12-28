# 公司強制員工用 AI,我替他們刷了一次用量:「看用沒用」的指標陷阱(Mia 碼上 AI)

**主題分類:** 職場 — 企業 AI 使用強制、用量考核、AI 內容揭露

**來源:** YouTube「Mia 码上 AI」〈P社强制员工用AI，我替他们刷了一次用量〉(2026-12-27,12 分 58 秒,影片 ID `LWIai5vWzv0`)。

**字幕類型:** 該片無官方字幕,逐字稿以 CPU 版 Whisper(faster-whisper `large-v3-turbo`)轉錄,非官方字幕。時間點全部來自逐字稿 `[m:ss]`。已看過影片畫面(4 張截圖),畫面可讀到的專有名詞與數字已依畫面校正,見附錄。

**公司名:未能確認。** 影片口播與畫面皆未明說工作室的公司名;說明欄只有一個外部連結,網址 slug 含 `paradox`,但說明文字本身未寫出公司名。因此本筆記一律寫「該遊戲公司」,不以名稱指稱。

---

## 重點整理

- **影片的核心論點**:影片用一個遊戲公司的真實爭議(文案被玩家笑、強制用 AI、用量考核)做案例,說明 **「用量」與「品質」不是同一件事**。後台能記錄 token 數,卻看不見誰真正把關、誰真正把事情做好。
- **事件鏈**:遊戲總監自己寫的一批事件文案 → 玩家在遊戲裡讀到「Coin is coin」等荒謬台詞 → 總監自批自放行 → 12/4 總監發文承認「個人文字品味接近 AI 寫的調調」→ Steam 商店頁面的 AI 揭露爭議 → 12/10 道歉信與全面重寫 → 12/17 全員大會宣布「使用 AI 是強制的」→ 公司回應「語氣錯了,意思沒錯」。
- **用量指標的陷阱**:影片的關鍵數字是「審三句文案 855 個 token」vs「寫一份沒人看的報告 8,704 個 token」,相差約 10 倍。後台只記字數、不記價值,於是員工有動機去刷量。影片引用 **古德哈特定律**(指標一旦成為考核目標,就會失真)。
- **指出的更根本問題**:「審稿」只要十幾秒就能救場,但公司把指標放在「用了沒」,不是「有沒有人把關」。
- **作者自己的實驗**:他用 Claude 替一份沒人看的假報告刷量(影片稱「Cloud」,推定為 Claude,未在畫面確認),同時示範「花十幾秒請 AI 逐句審稿」能抓出文案問題。這個示範是作者自製的小遊戲與說明,**不是公司或廠商的數據**。

---

## 影片架構

| 時間標籤 | 段落 | 重點 |
|---|---|---|
| [0:00] | 開場 | 假報告 80 秒寫完,後台卻記它是「最勤快的員工」的用量 |
| [0:23] | 事件背景 | 遊戲公司 2026 年 12 月全員大會:幻燈片寫「使用 AI 是強制的」,拒絕會有後果 |
| [0:37] | 員工爆料 | 同事讓 AI 做用不上的東西,只為後台有紀錄 |
| [1:04] | 五張牌 | 作者把事件拆成五個決策點,觀眾當老闆做選擇 |
| [1:44] | DLC 背景 | 11 月新 DLC(售價 30 美元)需要一大批新事件,總監自己寫、用 AI 潤飾 |
| [2:08] | 第一張牌 | 總監「自批自放行」,文案直接上線 |
| [2:33] | 文案笑點 | 「我最喜欢的那种算术」「金锭是实心的,怎么往里瞧」「Coin is coin」 |
| [3:08] | 總監承認 | 12/4 發文:「我個人的文字品味本來就很接近 AI 寫出來的調調」 |
| [3:41] | 負評 | 總監發文後一天負評 269 條 |
| [3:47] | 第二張牌 | Steam 規定:給玩家看的、用 AI 生成的內容要寫在商店頁面;該 DLC 頁面沒寫 |
| [4:11] | 統計主張 | 「有人統計近一萬款 Steam 遊戲…評測少了一半」(未能核實) |
| [4:28] | 同一句聲明 | 旗下多款遊戲貼同一句「開發使用了 AI 工具」,卻沒說用在哪 |
| [5:04] | 另一款遊戲 | 另一款遊戲的總監回應「玩家在流失,用 AI 是為了救工作室」 |
| [5:29] | 第四張牌 | 唯一打對的選項:出來說明白,全部文案重寫 |
| [5:44] | 12/10 道歉信 | 逐條說明哪裡用了 AI、哪裡沒用;五天後補丁說明事件已由人重寫 |
| [6:08] | 補丁細節 | 「暗箱算」改成「暗袋算」,學徒畫像改瘦;406 人到場,六天後剩 69 人 |
| [6:44] | 第五張牌 | 推行 AI:看交上來的品質,還是看用沒用(有數字、可拉排行榜) |
| [7:02] | 12/17 大會 | 「AI 是公司的方向,不是個人的選擇」;七天後公司回應「語氣過於咄咄逼人」 |
| [7:53] | 作者實測 | 用 AI 逐句審三句文案,11 秒抓出全部問題;問五遍結果一致 |
| [8:43] | 刷用量實測 | 寫一份假報告(小米專題),用量 8,704 vs 審稿 855 |
| [9:40] | 用量指標 | 後台用量「按 token 記」,可理解成 AI 寫的字數 |
| [9:57] | 古德哈特定律 | 數字用來考核人,人就會去刷數字,數字就不準了 |
| [10:24] | 風波走向 | 曝光後第二天 448 人到場,多數批評轉向替員工說話的一方 |
| [11:13] | 收束 | 來罵的多是老玩家;第一張牌(文案沒人審)才是傷害來源 |
| [12:03] | 結尾 | 作者提供可玩的小遊戲與假報告全文連結 |

---

## 延伸：影片提到但沒細講的概念

以下每個概念都追到一手來源。判定只有三種:**已核實 / 需修正 / 未能核實**。

### 1. Token(影片:「用量是按 token 記的,可以理解成 AI 寫的字數」)[9:40]

- **一手來源**:[Anthropic 官方術語表 — Tokens](https://platform.claude.com/docs/en/about-claude/glossary)
- **關鍵內容**:Tokens 是語言模型的最小單位,可對應「詞、子詞、字元,甚至位元組」;對 Claude 而言,一個 token 代表多少字元**取決於模型與語言**。官方頁面寫 Claude 4.7 以後的新分詞器,同樣文字的 token 數約多 30%,英文約 3.5 字元/token;要取得精確數字,要用 token counting 功能。
- **判定:需修正**。影片把 token 簡化成「字數」,不精確:token 不是字、也不是字元,中文與英文的比例不同,而且會隨模型版本改變。同一段文字在不同模型上的 token 數不能直接比較。影片裡 855 與 8,704 是作者為示範做的計數,不是任何廠商的後台數據。

**延伸閱讀**:想知道自己的文字會消耗多少 token,官方的 token counting 功能比用「字數」估算可靠。若要實際看用量,應查各自帳號的用量頁面,而不是依影片的示意畫面推論。

### 2. 「用量排行榜」與後台記錄(影片:「後台能留個記錄」「月底還能拉個排行榜」)[0:37][6:44][10:01]

- **一手來源**:未能找到該遊戲公司內部後台的公開文件(公司不公開內部系統)。廠商的用量頁面屬於需登入的帳號頁面,本次未能讀取。
- **判定:未能核實**。影片的排行榜與後台畫面是作者的示意圖,不是公司實際介面。此概念無法用一手來源驗證,只能把它當作影片的情境設定。

### 3. Steam 的生成式 AI 內容規定(影片:「做進遊戲給玩家看的內容,用了 AI 生成就得寫在商店頁面上」)[3:53]

- **一手來源**:[Steamworks 內容問卷(Content Survey)](https://partner.steamgames.com/doc/gettingstarted/contentsurvey)
- **關鍵內容**:第 3 節標題為「Generative Artificial Intelligence Content」,原文:「it is concerned with the use of AI in creating content that ships with your game, and is consumed by players」,並要求開發者「describe that implementation in detail」。問卷區分 Pre-Generated(開發期間用 AI 產生、隨遊戲出貨的內容)與 Live-Generated(遊戲執行時產生的內容)兩類。
- **判定:已核實(問卷規定本身);需修正(影片說的「寫在商店頁面」)**。問卷的要求是「向 Steam 詳細說明」,頁面沒有寫要在商店頁面公開。我另外讀了 [Steamworks 商店頁面文件](https://partner.steamgames.com/doc/store/application),沒有找到商店頁面揭露 AI 的規定。影片畫面的字句("用了 AI 生成就得写在商店页面上")因此**未能核實**為商店頁面的硬性規定。

**延伸閱讀**:實際的 AI 揭露要求可能隨 Steam 政策更新;寫作時應以 Steamworks 當期文件為準。

### 4. 古德哈特定律(影片:「一個數字一旦被拿來考核人,大家就會去刷這個數字」)[9:57]

- **一手來源**:Goodhart, Charles (1975), "Problems of Monetary Management: The UK Experience", *Papers in Monetary Economics*, Vol. 1, Reserve Bank of Australia。原文未能讀取。
- **次級來源**:[維基百科 — Goodhart's law](https://en.wikipedia.org/wiki/Goodhart%27s_law)
- **關鍵內容**:Goodhart(1975)原句為 "Any observed statistical regularity will tend to collapse once pressure is placed upon it for control purposes"。Strathern(1997)的改寫是 "When a measure becomes a target, it ceases to be a good measure"。
- **判定:已核實(經次級來源)**。我未能讀到 1975 原文或 1997 原文,只能確認維基百科引用的文字。原文仍應以正式出版品為準。

**延伸閱讀**:查「Goodhart's law」與「Campbell's law」(社會科學的相近表述)會找到更多延伸討論。影片的例子(公司用排行榜考核 AI 用量)正是「把指標當目標」的典型。

### 5. Steam 評測統計(影片:「有人統計過將近一萬款 Steam 遊戲…評測少了一半」)[4:11]

- **一手來源**:影片沒有提供來源;影片說明欄連到的作者頁面 [miaainow.com](https://miaainow.com/zh/paradox-ai-steam-reviews/) 也**沒有引用任何研究**,只附了作者自己的 Steam 評測分析。
- **判定:未能核實**。影片的「一萬款」與「少了一半」找不到原始研究。作者頁面上的評測分析(例如 DLC 的負評中 86% 提到 AI)也是作者自己的計算方法,本次未能獨立重算。

### 6. 「Coin is coin」與金錠的誤聽(影片口播「金钉」)[2:33][9:45]

- **一手來源**:遊戲內文字與影片畫面。
- **判定:已核實(以畫面為準)**。[9:45] 畫面字幕寫的是「金錠是實心的,怎麼往裡瞧?」,逐字稿的「金钉」是 Whisper 同音字誤聽,正確是**金錠**(金屬塊、錠子)。影片的笑點正是「金錠是實心的,裡面不會藏硬幣」,因此這個字不能照逐字稿寫。

---

## 應用案例

**案例一:把「用量」改成「品質」的考核題目。** 一家 30 人的小團隊想推 AI 工具。若只看「每人 token 數」,員工會開始讓 AI 寫沒人讀的周報(像影片的假報告 8,704 個 token)。改用「抽樣審稿的通過率」作為指標,並要求交件人在結果上簽名,就能看出真正有人把關的文件。影片的五張牌裡,唯一正確的選項就是「看品質、不是看用沒用」。

**案例二:用 AI 審稿的 10 秒流程。** 影片的作者把三句遊戲文案貼給 Claude,請它當嚴格編輯逐句挑錯,11 秒內抓出三句的問題,重複五次結果一致。實際應用時,可以把「請 AI 先審一遍,再由人簽名」做成交件前的固定步驟,而不是把 AI 用量當成績效。

**案例三:對外揭露 AI 使用的寫法。** 影片批評的是「配料表只印一行字」式的聲明(「開發使用了 AI 工具」,卻不說用在哪)。若一款遊戲必須揭露 AI 使用,可參照 Steam 問卷的要求,具體寫出哪些內容(文案、美術、音效、在地化)由 AI 產生,以及有沒有人審過。

---

## 附錄：查證紀錄

| 主張 | 判定 | 依據 |
|---|---|---|
| 該遊戲公司名稱為「P 社」 | **未能確認** | 影片口播與畫面未寫出公司名;說明欄只有網址 slug 含 paradox,未在文字中明說 |
| 「用量按 token 記,可理解成 AI 寫的字數」 | **需修正** | [Anthropic 術語表 — Tokens](https://platform.claude.com/docs/en/about-claude/glossary):token 不等於字,字元數依模型與語言而異 |
| 畫面數字:審三句文案 855、寫假報告 8,704(約 10 倍) | **已核實(畫面)/ 未能核實(來源)** | 畫面 [9:54] 可見 855 與 8,704;數字為作者自製示意,非廠商數據 |
| 「本月 AI 之星」排行榜 | **未能核實** | 畫面 [10:01] 為示意圖;無公司或廠商來源 |
| Steam 問卷要求說明生成式 AI 內容(隨遊戲出貨、玩家會消費的內容) | **已核實** | [Steamworks 內容問卷](https://partner.steamgames.com/doc/gettingstarted/contentsurvey) 第 3 節原文 |
| 用了 AI 生成的內容必須寫在商店頁面 | **未能核實** | 問卷頁面只要求向 Steam 詳述;[商店頁面文件](https://partner.steamgames.com/doc/store/application) 未找到 AI 揭露規定 |
| 「有人統計近一萬款 Steam 遊戲,評測少了一半」 | **未能核實** | 影片無來源;作者頁面無引用研究 |
| 古德哈特定律的表述 | **已核實(次級)** | [Wikipedia — Goodhart's law](https://en.wikipedia.org/wiki/Goodhart%27s_law) 引用 Goodhart 1975 與 Strathern 1997;原文未讀 |
| 12/4 總監發文承認文字品味接近 AI | **未能核實** | [Paradox 論壇原帖](https://forum.paradoxplaza.com/forum/threads/regarding-events-in-silk-silver.1953146/) 讀取時回傳錯誤頁,未能讀到原文;依 CLAUDE.md 規定不重試 |
| 12/10 道歉信與全面重寫 | **未能核實(內容)** | [Steam 公告頁](https://store.steampowered.com/news/app/1158310/view/562549970963530217) 只取得標題「Crusader Kings III and AI Use」,內文未取得 |
| 12/15 補丁把「暗箱算」改為「暗袋算」、學徒畫像改瘦 | **未能核實** | 未能讀取補丁說明內文 |
| 負評 269 條、到場 406 人→6 天後 69 人、曝光後 448 人 | **未能核實** | 作者與影片自述,無獨立來源 |
| 12/17 全員大會宣布「使用 AI 是強制的」,七天後公司回應語氣錯誤 | **未能核實** | 僅見於影片;無一手來源 |
| 逐字稿「金钉」應為「金錠」 | **已核實** | [9:45] 畫面字幕「金錠是實心的,怎麼往裡瞧?」 |
| 逐字稿「Cloud」為 Claude | **未能核實(推定)** | 逐字稿寫 Cloud;畫面與說明欄未確認產品名 |

**查證過程說明**:
- 影片畫面截圖以 480p 影片檔取得(yt-dlp 格式 135);`transcript_tools.py frames` 直接下載失敗(HTTP 403),故改用 yt-dlp 單獨下載、再以 ffmpeg 截圖。
- Paradox 論壇頁面回傳錯誤頁,未重試。
- 作者頁面 miaainow.com 讀取成功,但內容是作者自製的假報告與自己的 Steam 評測計算,不視為獨立來源。

---

## 圖表

![4:00 Steam 規定的截圖:問卷第 3 節寫明「給玩家看的內容」](assets/company-mandates-ai-usage-token-meter-test-mia-20261227/steam-rule-4-00.jpg)

*▲ [3:53]–[4:02] 影片引用的 Steam 內容問卷第 3 節。影片連結:https://www.youtube.com/watch?v=LWIai5vWzv0&t=230s(提前 10 秒)。*

![9:54 855 vs 8,704 token 計數示意](assets/company-mandates-ai-usage-token-meter-test-mia-20261227/usage-counter-9-54.jpg)

*▲ [9:54] 作者自製的示意計數器:審三句文案 855、寫一份假報告 8,704(約 10 倍)。這不是廠商後台的數據。影片連結:https://www.youtube.com/watch?v=LWIai5vWzv0&t=584s。*

![10:01 AI 用量本月排行示意](assets/company-mandates-ai-usage-token-meter-test-mia-20261227/usage-leaderboard-10-01.jpg)

*▲ [10:01] 「AI 用量・本月排行」示意圖,第一名是「小米專家」。影片連結:https://www.youtube.com/watch?v=LWIai5vWzv0&t=591s。*

![6:57 第五張牌:看交上來的東西好不好,還是看用沒用](assets/company-mandates-ai-usage-token-meter-test-mia-20261227/board-card-6-57.jpg)

*▲ [6:57] 第五張牌的選項:左「看東西好不好」、右「看用沒用」。影片連結:https://www.youtube.com/watch?v=LWIai5vWzv0&t=412s。*

---

## 相關筆記

- [[everyone-uses-ai-polished-work-how-companies-tell-who-is-good-alchemist]] — 大家都用 AI 之後,公司如何分辨誰真正做得好
- [[ten-toxic-manager-traits]] — 有毒主管的十種特質,與「用數字考核人」的管理問題相關
- [[defining-tasks-not-prompts]] — 用定義任務取代寫提示詞,與「看品質而非用量」的主張一致
- [[ai-quota-management-five-stage-reading-map-agentcrew]] — AI 用量與配額管理的閱讀地圖

---

## 來源

- [Mia 码上 AI — 影片 LWIai5vWzv0](https://www.youtube.com/watch?v=LWIai5vWzv0)(逐字稿與畫面;說明欄)
- [作者頁面 — 假報告、Steam 評測分析](https://miaainow.com/zh/paradox-ai-steam-reviews/)(讀取成功;作者自製內容,非獨立來源)
- [Steamworks — Content Survey](https://partner.steamgames.com/doc/gettingstarted/contentsurvey)(已讀,第 3 節 AI 內容)
- [Steamworks — Store application](https://partner.steamgames.com/doc/store/application)(已讀,未找到 AI 揭露規定)
- [Anthropic 官方術語表 — Glossary](https://platform.claude.com/docs/en/about-claude/glossary)(已讀,Tokens 條目)
- [維基百科 — Goodhart's law](https://en.wikipedia.org/wiki/Goodhart%27s_law)(已讀,次級來源)
- [Steam 公告 — Crusader Kings III and AI Use](https://store.steampowered.com/news/app/1158310/view/562549970963530217)(僅取得標題,內文未取得)
- [Paradox 論壇 — Regarding events in Silk & Silver](https://forum.paradoxplaza.com/forum/threads/regarding-events-in-silk-silver.1953146/)(回傳錯誤頁,未能讀取)
