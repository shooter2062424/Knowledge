# 別讓 AI 寫到你看不懂:Thariq 的 /human 資料夾、遊戲平衡與「做了卻不用」的個人軟體(AI風向標)

> 整理自 YouTube〈前 Claude Code 工程師 Thariq:你還在讓 AI 寫到自己看不懂嗎?他多留一個「人類資料夾」【AI風向標】〉(2026-12-04 上架,12:13)[影片](https://youtu.be/cr1EiCPcDFs)。
>
> ⚠️ **這是二手剪輯**:AI風向標把 Latent Space 訪談〈[The Revolution vs The Renaissance — Thariq Shihipar, OpenAI](https://www.youtube.com/watch?v=Qe9d9dWyED0)〉(2026-11-25,約 54 分)裁成約 12 分鐘,中文字幕與旁白由該頻道製作、**旁白為 AI 配音**;說明欄含 ElevenLabs 推薦連結。片尾「台灣上班族可以怎麼照做」是頻道自己的建議,**不是 Thariq 的話**,本筆記分開標示。
>
> ⚠️ **取材限制**:原訪談 YouTube 無字幕(`NO_SUBS`),我**沒有轉錄 54 分鐘全文**;下文引述都來自本片的中文字幕(= 頻道譯文),原話與細節只對到節目頁摘要,對不上的標「未能核實」。

---

## 一句話總結

> 卡住 Thariq 的不是 token、也不是模型夠不夠聰明,而是**跟模型合作的方式**。他的解法是**自己設計做軟體的過程**:把「人要看得懂、改得動」的那一層獨立成 `/human` 資料夾(寫得像規格書的真程式碼),讓模型去做底層元件;平衡與品味留給人。他還承認自己做過的個人工具有好幾個沒在用,因為**事先根本不知道自己要什麼**。

```mermaid
flowchart TD
    A["模型做底層元件<br/>例:WebAssembly 引擎"] --> B["/human 資料夾<br/>寫得像規格書的腳本層"]
    B --> C["人直接玩、直接改<br/>例:同時發三顆火球會怎樣"]
    C --> D["自動測試或真人試玩<br/>產出失衡報告"]
    D --> E["Claude 提建議"]
    E --> F["人自己有看法<br/>再決定怎麼改"]
    F --> B
```

---

## 0. 核實總表

| 說法 | 判定 | 依據 |
|---|---|---|
| Thariq 近期宣布加入 OpenAI | ✅ | 節目頁標題含 OpenAI,並說他在上架當天(2026-11-25)宣布轉職 |
| 他「曾參與 Claude Code」 | ✅ | 節目頁寫他最近任職 Anthropic;庫內[[claude-code-team-how-they-work|Claude Code 團隊筆記]]已列他為團隊成員 |
| 原訪談長度 54:00 | ✅(進位) | 節目頁寫 53 分鐘,說明欄寫 54:00 |
| 軟體「既能量產也能精修」 | ✅ | 節目頁摘要:AI 讓軟體便宜到能量產,仍有時間把一件事做到對味;他以格鬥遊戲為例 |
| 遊戲有「同時發射三顆火球」類操作 | ⚠️ 相容 | 節目頁提到的是**格鬥遊戲**;本片沒說遊戲類型,火球例與之相容但不能當證據 |
| 「完美平衡的遊戲很無聊」 | ⚠️ 部分 | 節目頁逐字稿片段有 "perfectly balanced game" 一詞,上下文與本片不完全相同 |
| 取代 Mac Dock 的工具後來沒在用 | ⚠️ 部分 | 節目頁逐字稿片段提到一個沒在用的 macOS dock 類 app;細節(結合專注模式)未能核實 |
| `/human` 資料夾的 lint 規則(多註解、變數名不能單字母、行長上限) | ❓ 未能核實 | 只有本片字幕;我查到的摘要網站也**無法確認**這個描述 |
| swyx 做卡牌桌遊 *Frontier Lab*、模擬「好幾千局」、Claude 修不好平衡 | ❓ 未能核實 | 只有本片;swyx 自己說「第四種勝利條件我忘了」,細節不完整 |
| 同步 Whoop 與 Apple 健康、省電版 Rewind 都沒在用 | ❓ 未能核實 | 只有本片字幕 |
| 「AI 做軟體:人類資料夾」是 Thariq 的方法 | ⚠️ 單一來源 | 本片是剪輯,取捨由頻道決定;原片還有「決策模型」「遊戲公會會長」等被剪掉的部分 |

---

## 1. 模型越通用,人越看得懂它在做什麼

- Thariq 說自己以前以為模型只會一種怪方式,**以後什麼都要用 bash 寫**,主持人補「或是 XML」,結果他錯了([1:05](https://youtu.be/cr1EiCPcDFs?t=55) 到 [1:13](https://youtu.be/cr1EiCPcDFs?t=63))。
- 模型越來越通用後,**能照你想要的任何格式工作**,主持人補「包括在 Figma 裡畫圖」([1:16](https://youtu.be/cr1EiCPcDFs?t=66))。
- 他的推論:你可以看懂模型在做什麼、跟它合作,而不是讓它**自己一直跑迴圈、弄出一堆沒法維護的爛攤子**([1:27](https://youtu.be/cr1EiCPcDFs?t=77))。
- 想帶走的重點:**你可以更主動設計「做軟體的過程」**([1:53](https://youtu.be/cr1EiCPcDFs?t=103))。

> 這呼應庫內[[karpathy-software-3-0|Karpathy 的 Vibe Coding vs Agentic Engineering]]:下限靠模型,上限靠人是否看得懂、守得住。

---

## 2. /human 資料夾:不是文件,是會跑的規格書

### 2.1 起因:提示詞做遊戲,看不到每件事

- 難處:他**不知道遊戲裡會發生的每件事**——描述一件事,模型就做幾個合理假設,真的去玩才發現「這角色在這情況會這樣?」,這是他不喜歡 vibe coding 的地方([2:01](https://youtu.be/cr1EiCPcDFs?t=111) 到 [2:24](https://youtu.be/cr1EiCPcDFs?t=134))。

### 2.2 做法

- 自己寫一套**腳本語言**,放在名叫 `/human` 的資料夾([2:40](https://youtu.be/cr1EiCPcDFs?t=150))。
- 這個資料夾的程式碼檢查規則不同:**註解要多、變數名稱不能只有一個字母、每行長度有上限**([2:45](https://youtu.be/cr1EiCPcDFs?t=155))。
- 目標是**每個檔案讀起來像規格書,但它們是真的程式碼**:可以玩、調整、看懂發生了什麼([3:04](https://youtu.be/cr1EiCPcDFs?t=174))。
- 強調它**不是說明文件,而是實際在跑的程式碼**([3:20](https://youtu.be/cr1EiCPcDFs?t=190))——所以不會像文件一樣和程式漂移。
- 分工:**模型做底層基本元件,人自己玩**,例如「同時發射三顆火球會怎樣」([3:26](https://youtu.be/cr1EiCPcDFs?t=196))。

### 2.3 分層架構(他的計畫,不是已完成)

| 層 | 內容 | 誰主導 |
|---|---|---|
| 引擎 | 用 WebAssembly 寫,引擎跑在 WebAssembly 上 | 模型([3:53](https://youtu.be/cr1EiCPcDFs?t=223)) |
| 腳本層 | 較輕的一層,接進引擎,就是 `/human` | 人([3:59](https://youtu.be/cr1EiCPcDFs?t=229)) |

> 用詞是「之後大概會試著這樣做」——**是打算,不是已驗證的成果**。

---

## 3. 遊戲平衡:AI 找問題,人要有看法

- 平衡「大概會用自動的方式來調」:他會拿到**失衡報告**(來自自動化測試或真人試玩),Claude 也許提建議,**但自己也會有看法**([4:12](https://youtu.be/cr1EiCPcDFs?t=242))。
- 他的說法:「完美平衡的遊戲很無聊」([4:29](https://youtu.be/cr1EiCPcDFs?t=259))。

### 3.1 swyx 的對照經驗(本片稱 swyx 為主持人)

- 他做了卡牌桌遊 *Frontier Lab*:扮演前沿 AI 實驗室,像《文明帝國》,有經濟(賺最多錢)、科學(做出 AGI)、文化(讓一般人喜歡 AI,最難)等勝利條件,第四種他忘了([4:38](https://youtu.be/cr1EiCPcDFs?t=268))。
- 叫 Claude 跑**好幾千局**模擬,發現**大家永遠只拚經濟勝利**([5:17](https://youtu.be/cr1EiCPcDFs?t=307));請它修,**修得很差**([5:32](https://youtu.be/cr1EiCPcDFs?t=322))。
- 他把這當一種測驗:看你懂不懂跑上千回合的整體系統、能不能微調到讓平常會輸的策略也能贏([5:39](https://youtu.be/cr1EiCPcDFs?t=329))。

### 3.2 Thariq 的回應:加入變數,而不是追求完美

- 遊戲設計常見調法是**加入變數**,roguelike 是好例子,每局規則略不同,例如軍隊生成速度變兩倍([5:55](https://youtu.be/cr1EiCPcDFs?t=345))。
- 例:文明每次升級從一疊牌裡拿三個隨機選項,選擇會改變最有利路線;選對組合就超強,但不是每局都做得到,**這才讓遊戲有趣**([6:15](https://youtu.be/cr1EiCPcDFs?t=365))。

### 3.3 我的判斷

| 觀點 | 說明 |
|---|---|
| 一個例子不是定律 | 「Claude 修平衡修很差」只是 swyx **一款自製桌遊**的經驗,沒給修了幾輪、用什麼提示 |
| 兩人其實在講不同層 | swyx:模擬抓得到問題、修不好;Thariq:平衡本來就不該追求完美,**把不平衡變成特色** |
| 共同結論 | **偵測可以自動化,取捨是人的判斷** |

---

## 4. 個人軟體:最難的是「事先不知道自己會不會用」

- 他做過取代 Mac Dock 的工具(結合專注模式),**後來放掉最初的點子**,改做待辦清單加螢幕使用時間管理、再加提醒睡覺([6:50](https://youtu.be/cr1EiCPcDFs?t=400) 到 [7:19](https://youtu.be/cr1EiCPcDFs?t=429))。
- 理想:它**清楚你的狀況**(例:人在 AI Engineer 大會、這是你的行事曆與待辦),所以「在大會看 Twitter 合理,和朋友聚會時就不該看」,可能用到決策模型([7:31](https://youtu.be/cr1EiCPcDFs?t=441) 到 [8:01](https://youtu.be/cr1EiCPcDFs?t=471))。
- 好處:Mac 與手機的**小工具、主畫面預覽、iMessage 活動**這些原生功能以前很難做,現在可以真正客製,搭配「捷徑」深度串接,等於重做手機([8:13](https://youtu.be/cr1EiCPcDFs?t=483))。
- 主持人問為什麼做了卻不用,他答:「**我真的知道自己要什麼嗎?**」([8:54](https://youtu.be/cr1EiCPcDFs?t=524))——原本想把寫作、寫程式、滑手機分開,後來發現真正在意的是**有沒有在滑社群**;他也想保留彈性,例如「做了 30 分鐘,現在想看一下 YouTube,不想被封鎖」([9:10](https://youtu.be/cr1EiCPcDFs?t=540) 到 [9:30](https://youtu.be/cr1EiCPcDFs?t=560))。

### 4.1 零成本原型,用來認識自己

- 主持人:搞懂自己要什麼,有一部分就靠幾乎不花力氣做原型([9:52](https://youtu.be/cr1EiCPcDFs?t=582))。
- Thariq 做過五個東西,例如同步 Whoop 與 Apple 健康、像 Rewind 的省電記錄工具,**都沒在用**(後者是不喜歡輸出方式),但「總有一天會重做」([10:00](https://youtu.be/cr1EiCPcDFs?t=590))。
- 做法:**丟著跑一晚**,先講 10 分鐘、送一段長的開工提示,用掉本來就會重置的額度([10:17](https://youtu.be/cr1EiCPcDFs?t=607))。
- 收穫:試過之後**更清楚自己喜不喜歡什麼**([10:26](https://youtu.be/cr1EiCPcDFs?t=616))。

### 4.2 遊戲設計資料夾

- 一個一直往上加的發想資料夾,指示是:每當他講個點子,**先研究其他遊戲怎麼做、以遊戲設計原則為基礎、再做草圖或設計**;先丟點子看自己喜不喜歡,「那個操控元素的遊戲」就這樣留下來([10:39](https://youtu.be/cr1EiCPcDFs?t=629) 到 [11:13](https://youtu.be/cr1EiCPcDFs?t=663))。

```mermaid
flowchart LR
    I["有個點子"] --> P["丟給 AI 跑一晚<br/>做成原型"]
    P --> U{"我真的在用嗎?"}
    U -->|"沒在用"| R["看是哪裡不對<br/>例:輸出方式不喜歡"]
    R --> N["更清楚自己要什麼<br/>改做真正在意的事"]
    N --> I
    U -->|"有在用"| K["留下來繼續改"]
```

---

## 5. 頻道自己的建議(不是 Thariq 說的)

片尾「台灣上班族可以怎麼照做」三點([11:23](https://youtu.be/cr1EiCPcDFs?t=673) 到 [11:38](https://youtu.be/cr1EiCPcDFs?t=628)):

1. 請 AI 做工具時,**把常改的設定集中在一個檔案**。
2. 讓 AI **先檢查、列出問題,改不改由你決定**。
3. 工具先做**最小版**,用一週再決定加什麼。

> 這三點是合理的工程習慣,但屬頻道的詮釋;與 `/human` 的關係是「方向相近」,不是 Thariq 提過的做法。

---

## 6. 應用案例

### 案例 1|把 `/human` 的精神搬到日常:給 AI 的報表腳本留一層「人看得懂」
- 情境:每月請 AI 寫整理銷售資料的 Python。
- 做法:把**常改的門檻、欄位名、排除規則**放進一個有大量註解的設定檔,命名全寫完整字,讓你不讀主程式也能看懂、改得動;主程式讓 AI 維護。
- 對照:這就是「人類資料夾」縮小版——可執行,又讀起來像規格。

### 案例 2|讓 AI 找問題,你下決定:對照庫內的回測任務
- 情境:拿到一個交易公式想驗證,[[swing-pullback-support-formula-b-minus-a-over-3-plus-a-gu-chi-lao-yi|波段回踩支撐公式筆記]]第四節把回測規格寫成「先定義規則、再對照組、再報告」。
- 套用 Thariq 的分工:**自動跑模擬、產出失衡(或失效)報告,是機器的工作;「這個結果值不值得信、要不要改規則」是你的判斷**。swyx 的經驗也提醒:模擬抓得到問題,不代表它會替你修對。

### 案例 3|個人工具先丟著跑一晚,別先花一週規劃
- 情境:想做「不要一直滑社群」的小工具,但不確定要全封鎖還是限時。
- 做法:睡前請 AI 做兩個版本的最小原型(全封鎖、每次 30 分鐘後提醒),隔天試用,**用一週再決定留哪個**。Thariq 的教訓是——真正要解決的是「有沒有在滑」,不是「分類管理所有活動」。

---

## 7. 字幕還原

| 字幕原寫 | 推定 | 依據 |
|---|---|---|
| AIE | AI Engineer(大會) | 片中說「人在 AIE」「AIE 就像 Twitter 大會」,節目頁也寫 AI Engineer CODE |
| 決策模型 | decision model(讓 AI 判斷情境) | 前後文講它「知道你的行事曆、待辦」;推定 |
| 捷徑 | Apple 的 Shortcuts | 語境是手機自動化 |
| 文明帝國 | Civilization(遊戲) | swyx 的類比 |
| 軍隊生成速度 | 遊戲內單位出兵速度 | 語境 |

---

## 8. 相關筆記

- [[claude-code-team-how-they-work]] — Thariq 所在團隊如何開發產品,與本片的「設計過程」對照
- [[addy-osmani-critical-thinking-when-agents-do-the-work]] — 代理做事時人還要保有判斷,與「看得懂」同一條主線
- [[karpathy-software-3-0]] — Vibe Coding 與 Agentic Engineering 的差別
- [[vibe-coding-stack-model-agent-workflow]] — 模型、Agent、工作流三層與實戰流程
- [[claude-artifact-install-as-app-personal-software-gary-chen]] — 另一個「個人軟體」的實作與權限面
- [[more-ambitious-with-models-altitude-depth-range-rieseberg]] — 同樣在談「卡住的是跟模型合作的方式」

---

## 來源

- [AI風向標〈前 Claude Code 工程師 Thariq:你還在讓 AI 寫到自己看不懂嗎?他多留一個「人類資料夾」〉](https://youtu.be/cr1EiCPcDFs)(2026-12-04;有官方字幕,本頻道自製中文字幕與 AI 配音)
- [Latent Space〈The Revolution vs The Renaissance — Thariq Shihipar, OpenAI〉](https://www.youtube.com/watch?v=Qe9d9dWyED0)(原訪談,2026-11-25;本筆記**未讀全文**)
- [節目頁(Podscan)](https://podscan.fm/e/ep_6anlxevlapmdrbvw):標題、日期、講者歸屬、長度與摘要的核對來源
