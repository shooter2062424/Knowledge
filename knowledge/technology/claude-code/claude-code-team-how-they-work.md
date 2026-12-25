# Claude Code 團隊自己怎麼用 Claude Code:從盯 tool call 到只給目標

**主題分類:** Claude Code —— 團隊實務、工作流演進與 harness 設計取捨
**來源影片:** YouTube〈How the Claude Code team uses Claude Code〉(Anthropic 官方頻道 @claude,2026-09-02,約 22.4 分鐘,**官方英文字幕**)
**受訪者:** [[context-engineering-claude-5-unhobbling|Thariq]] Shihipar、Sid Bidasaria、Robert Boyce(皆為 Claude Code 團隊成員)
**整理日期:** 2026-09-04

> 📎 相關筆記:[[claude-dynamic-workflows]](本文 §4 workflows 的專門拆解)、
> [[claude-code-loop-types-official]]、[[long-running-agents-goal-evaluation]]、
> [[defining-tasks-not-prompts]]、[[claude-code-2026-feature-timeline]]、
> [[claude-code-team-code-review-seven-layers]](官方部落格 2026-10-15:code review 七層流水線)

---

## 0. 一句話總結

> **一年前用 Claude Code 是「下 prompt、給回饋、按同意」;現在團隊成員 70–80% 的工作
> 是在 Slack 裡丟一個目標給 Claude Tag,然後不看 transcript。**

這支影片的價值不在「官方教你用工具」,而在**三個工程判斷**:

1. **harness 的功能是替模型的失敗模式打補丁 —— 模型變強就該刪掉它。**
2. **fan-out 之後真正的問題是 filter-back**,那是個 MapReduce 問題,靠 test-time compute 解。
3. **把 UI 與 transcript 解耦**,是逼自己承認「模型已經夠好、不需要逐句監工」的強制手段。

---

## 1. 工作型態:70–80% 在 Slack,不再看 transcript

| 過去(約一年前) | 現在 |
|---|---|
| 在終端下 prompt | 在 **Claude Tag**(Slack 裡的 Claude)丟任務 |
| 在意每一次 tool call、每一個決策 | 只給**目標**,不管中間怎麼走 |
| 任務粒度:「實作這個 class」「寫這個函式」 | 任務粒度:遠比這複雜的完整問題 |
| 盯 transcript | 只在要**微調**或**想微管理**時才開 TUI / 桌面版(約 20%) |

> ⭐ **為什麼放在 Slack 特別有效(不只是方便):**
> Agent 待在 Slack 裡,就能自己去撈**產品脈絡** ——
> 「這個產品該長什麼樣,團隊做過哪些決定」都在對話紀錄裡。
> **能取得這些資訊、並知道怎麼把它們納入判斷,決策品質差很多。**

⚠️ 這裡有個容易被跳過的前提:**這是 Anthropic 內部的 Slack**,
產品決策討論本來就沉澱在裡面。你的團隊若把決策留在會議口頭或私訊,
把 agent 接進 Slack **不會**自動得到同樣效果 —— **紅利來自資料在那裡,不是來自介面在那裡。**

---

## 2. ⭐⭐⭐ 最重要的一課:harness 功能是有保存期限的

> 「技術的保存期限以前以**年**計。現在模型底層**每兩個月**就整個變一次,而且還在壓縮。」

### 案例:to-do list 的興起與消失

```mermaid
flowchart LR
    A["Sonnet 3.5 時期<br/>長程任務做不到<br/>給五件事只做三件就放棄"] --> B["加上 to-do list<br/>「正好是那個時刻需要的東西」"]
    B --> C["一年後<br/>不再需要 to-do list<br/>有更複雜的記憶狀態可依賴"]
    C --> D["刪掉它"]
```

> ⭐⭐ **「你必須對自己做的東西非常不執著,因為它們很快就會消失。」**
>
> 團隊的自述很直接:**很多 harness 功能就是在替模型當下的失敗模式打補丁。**
> 模型變好之後,他們**有自由把這些功能拿掉**。

平衡這件事的是另一頭:**任務規模同時在變大**。
> 「現在我們在 Claude Code 裡做的是更大、更難的任務。
> 模型要**在那個規模下保持連貫**,需要的工具長得不一樣。」

### 案例:AskUserQuestion 的三個階段

| 階段 | 狀態 |
|---|---|
| **設計時** | 「花了我好久。**很難讓 Claude 好好地呼叫這個工具。**」原本只打算放在 plan 之後,後來改成模型可自主呼叫的一般工具 |
| **設計完成後** | 模型「突然就很會叫它了」 |
| **現在** | 「**我自己已經不太用這個工具了** —— 我直接產一個 artifact,讓 artifact 來問我問題。」HTML、有圖表、有 mockup |

> ⭐ 這正是同一個模式:**能力邊界移動得比功能設計還快。**
> 團隊的做法是**先把 primitive 做好**(權限怎麼運作、視覺化怎麼運作),
> **再讓它們互相疊起來**,而不是做死一條使用路徑。

---

## 3. loops 與 routines:一段被「筆電要關機」逼出來的演進

這一段的敘述很誠實,因為每一步都是被上一步的痛點逼出來的:

```mermaid
flowchart TB
    A["全部跑在自己的筆電上"] -->|"下班要關機<br/>agent 就停了"| B["改用遠端 dev box"]
    B -->|"每次都要 ssh 回去<br/>不夠順"| C["Claude Code on the web<br/>託管容器,背景一直跑"]
    C -->|"門檻:容器要能<br/>存取你的開發環境,設定很煩"| D["設定好之後<br/>「生產力 10 倍」"]
    D --> E["跑在雲上之後<br/>才做得出 routines"]
```

> 註:發言者說「我可以把筆電開著啊」——「可以,但我得走去停車場,別人會用奇怪的眼神看我。」

**跑在雲上解鎖的是什麼:**

> 「每天去看所有收到的回饋、按重要性分桶,**把它有高信心能修的那些修掉**。」

這就是 Boris 常講的 **loop 敘事**:
> **從「在一個 session 裡對模型下 prompt」,變成「對比 session 高一層的東西下 prompt」。**
> 那個東西再自己去修 bug、去替你辦事。

⚠️ **實務提醒:** 影片誠實說了門檻 ——
**要讓容器跑你的開發環境,得先把存取權設好,那一步「有點痛苦」。**
講者的評價是「絕對值得,做完之後生產力 10 倍」,但**那個設定成本是真的存在的**。

📌 官方對應功能(核實補充):
- **Routines** —— 跑在雲端,關機也繼續;可由**排程(預設或 cron)、API 呼叫、GitHub 事件**觸發。
- **Desktop scheduled tasks** —— 跑在你自己機器上,能直接碰本機檔案與工具。
- **`/loop`** —— 在 CLI session 內重複一個 prompt,適合輕量輪詢。

---

## 4. code review 怎麼變,以及它怎麼長出 workflows

### 4.1 人類 review 的價值往上移了

> 傳統人工 code review 常見的樣子:review 的人挑三個雞毛蒜皮的小問題貼上去,
> **本質上是在對你發訊號「我真的有讀」。**

現在那三個小問題 Claude 會自己找出來、自己改掉。所以:

| 交給 Claude | 留給人類 |
|---|---|
| 命名、風格、明顯 bug 等細節 | **這個 API 為什麼長這樣** |
| 逐行掃過去 | **服務邊界為什麼畫在這裡** |
| | 那些**寫 PR 時 Claude 還沒完全內化**的脈絡 |

> ⭐ 講者的說法很精準:**Claude 幫人類 reviewer 選擇把時間精力放在哪** ——
> 把你從「逐行讀所以忍不住挑毛病」裡拉出來,**提高你思考的抽象層級**。

### 4.2 從 fan-out 到 workflows

code review 是團隊第一次做**大規模 fan-out**:怎麼找出**每一個** bug?

```mermaid
flowchart TB
    A["一個目標:找出所有 bug"] --> B["fan-out<br/>散開成大量平行搜尋"]
    B --> C["對每一個 bug<br/>做對抗式複審<br/>從三種不同觀點檢驗"]
    C --> D{"這個 bug<br/>是真的嗎?"}
    D -->|"否"| E["濾掉"]
    D -->|"是"| F["只把真正需要你注意的<br/>交到你面前"]
```

> ⭐⭐ **關鍵洞察:fan-out 不是難點,filter-back 才是。**
> 「一旦你散開,資訊量就大到你必須再收回來。**這是個 MapReduce 問題。**
> 你必須為了人類的閱讀量把它濾回去 —— **因為我要是直接讀 fan-out 的輸出,我會瘋掉。**」
>
> 而建立信心的方法,就是**朝這個問題砸 test-time compute**。

**這個模式可以套到別的問題類別:** 效能問題、通用的深度研究……
影片舉的生活例子是「下週帶父母去 Tahoe,住哪?」——
fan out 十個搜尋(住宿 / 湯屋 / 景點)→ 幾個 agent 排序與挑重點 → 幾個 agent 驗證 → 給你結論。

### 4.3 ⭐ workflows 為什麼讓人比較敢信任

> 「因為是 **agent 在寫程式碼來編排 subagent**,它是**決定性的程式碼行為**
> 與 **agentic LLM 行為**的混合。」

具體的信任感來自哪:

> 「Claude 寫了一個 workflow 要迭代,我看到『這是一個會跑過這些項目的 for 迴圈』,
> 我就想:**對,for 迴圈不會漏掉其中一個,它會對每一項一視同仁地套同一套做法。**」

> ⭐ 這是很實用的一條設計原則:
> **把「不可以漏、不可以偏心」的部分交給程式碼保證,把「需要判斷」的部分交給模型。**
> 純 prompt 的 fan-out 你永遠不確定它是不是偷懶跳過了三筆。

另一句值得記:**「Claude 其實很會做自己的 harness」** ——
它能自己想出 fan-out 該長什麼形狀、拓撲怎麼接、
一層 agent 的輸出怎麼餵進下一層、最後怎麼收斂成給你的摘要。

---

## 5. ⭐⭐ 用 Claude Tag 開發 Claude Tag:UI 與 transcript 解耦

Robert 的主要工作是**確保 Claude Tag 能順利開發 Claude Tag 自己**:
讓開發環境與 dev loop **對 Claude 而言非常好用** ——
「我身為人類要做的每一件事、以及端到端驗證它有沒有動,它都能做。」

> ⚠️ 並且他點出這件事**會越來越難**:
> 「隨著我們做的軟體越來越複雜、整合越來越重,**這份工作也越來越難。**」

### 這一版最大的架構轉變

> **這是第一次,使用者介面與 transcript 徹底解耦。**

| | 傳統 Claude Code | Claude Tag |
|---|---|---|
| 你看到的 | 模型輸出的 token 本身 | **Claude 呼叫工具「送一則訊息給你」的結果** |
| 內心獨白 | 可見 | **在 Slack 裡看不到**(有連結可去看完整 transcript) |
| 抽象層級 | 貼著 token | **高一層** |

**心理上的轉折(這段最誠實):**

> 「一開始有點嚇人 —— **我沒辦法看到 Claude 想的每一件事。**
> 但它同時也很**解放**:Claude 自己選擇要跟我說什麼、什麼時候說。
> 我不再去想它在叫哪個工具、傳什麼參數。**這逼著你讓 Claude 自己煮。**」
>
> ⭐ 「而且**看到模型現在真的夠好** —— 我不用細看 transcript 也拿得到好結果 ——
> **這件事本身就是一種強制函數**,讓你意識到模型真的變強了。」

### 一個完整的產品開發循環(Thariq 的例子)

```mermaid
flowchart TB
    A["「我有這個想法,<br/>該找誰談?」"] --> B["找出利害關係人"]
    B --> C["做 mockup<br/>全在 Slack,手機也看得到"]
    C --> D["實作"]
    D --> E["埋大量事件追蹤"]
    E --> F["內部部署"]
    F --> G["Claude Tag 持續監看<br/>有人給回饋就 tag 我"]
    G --> H{"漏斗有問題"}
    H --> I["原本:我出主意叫它照做<br/>改成:請 Claude 想幾個改善方案<br/>我的想法只當其中一個例子"]
    I --> D
```

> ⭐ 最後那個轉折是重點:
> **從「我出主意、它執行」升級成「在更高層次和它一起工作」。**
> 講者說這一刻才是 Claude Tag 對他「真正 click 的時候」。

---

## 6. 三個 primitive:驗證、code review、回饋

主持人把上面的東西收束成一句:

> **驗證(verification)、code review、取得回饋(feedback) —— 這三件都是 Claude Code 的 primitive。**
> 回饋來源可以是事件庫、指標、Slack、GitHub issues,任何地方。

**驗證是團隊最看重的一塊:**

> 「Claude 幫我開 PR 的時候,**它會測、會把畫面截圖寄給我**。你就有信心了。」

⚠️ 但影片也誠實呈現了信任還沒到底的地方 ——
講者驗證新工具時的實際做法是:
1. 先叫 Claude **自己錄一段用 TUI 操作的影片**;
2. **然後自己 clone 下來試一遍**,「為了心安,至少要確認一下」;
3. 「我覺得**總有一天**我會連 clone 都不做了。」

> ⭐ 這個「總有一天」而不是「我現在就不做了」,是這支影片可信度的來源之一。

---

## 7. 應用案例:小團隊可以照抄的四件事

不需要 Anthropic 的規模也能做:

### ① 把 harness 當**會過期**的東西維護

每次模型大版本更新後,問自己:
> **我的 CLAUDE.md / skill / hook 裡,有哪幾條是在替上一代模型的失敗模式打補丁?**

跑一次 ablation:拿掉那幾條,看結果有沒有變差。
👉 做法見 [[claude-md-cut-82-percent-and-maintain-it]] 的提示詞負債與 Ablation 一節。

### ② fan-out 一定要配 filter-back

自己寫多 agent 流程時,**別只設計散開的那一半**。
至少加一層「對抗式複審」:對每個發現,換三個角度問「這是真的嗎?」
再把存活下來的排序給人看。
> **判準:如果你不敢直接讀原始輸出,那就是 filter-back 沒做夠。**

### ③ 讓「不能漏」的部分由程式碼保證

要對 40 個檔案做同一件事,**別寫 prompt 說「對每個檔案都做」**,
讓 agent 產一段 for 迴圈去跑。
> **決定性的骨架 + 模型的判斷力**,信任感差很多。

### ④ 先讓 agent 能端到端驗證,再談自動化

Robert 的工作重點值得抄:
> **凡是你身為人類要做的事(跑起來、測、看畫面),都要讓 agent 也能做。**

具體來說:一鍵起服務的腳本、能跑的測試、能截圖的方式。
**這一步沒做,後面的 loop / routine 都只是在生成沒人驗過的程式碼。**

---

## 8. 他們懷念舊的軟體工程什麼?

這段沒有商業目的,反而最真:

| 人 | 懷念的 | 現在怎麼看 |
|---|---|---|
| Sid | **效能工程** —— 深入一個系統把它調快的樂趣 | 「Claude 現在比我強多了,但我還是享受得到成果」;注意力轉向**從想法到原型到上線的速度** |
| Robert | 鑽 UI 細節 —— 曾花一整天用 CSS 疊 radial gradient,重現 **Mac OS 10.4 Aqua 按鈕** | 「Claude 現在直接就能做,我不會再手工做了」 |

Robert 的收尾很好:

> 他想起自己七、八歲想做電玩但還不會寫程式,**只好用 PowerPoint 做可點擊的形狀**。
> 「現在 Claude 讓整個軟體工程對我變得可及 ——
> 我不必說『我沒有這個技術能力所以解不了』,
> 我可以說『**這是我想達成的,我們拆解一下,看怎麼跟 Claude 一起做到**』。」

最後一句共識:

> **「軟體工程是一門關於變化的職業。」**
> 從手寫 JavaScript 到框架、到編譯器,一直都在變,只是**現在變得更快**。
> 「你解的問題不一樣了,但你還是在解問題。」

---

## 9. 與官方文件的核實

### ✅ 影片提到的功能都對應得上官方文件

| 影片說法 | 官方對應 |
|---|---|
| Claude Tag(Slack 裡的 Claude) | ✅ Claude Code in Slack —— 在 Slack 提 `@Claude` 丟 bug 就拿回 PR;Code + Chat 路由模式會自動判斷是不是編程任務 |
| routines 跑在雲上、關機也繼續 | ✅ Routines 跑在 Anthropic 雲端,可由**排程 / API / GitHub 事件**觸發;可從 web、桌面版或 CLI 的 `/schedule` 建立 |
| `/loop` | ✅ 在 CLI session 內重複 prompt,官方定位為「快速輪詢」 |
| workflows(agent 寫程式碼編排 subagent) | ✅ dynamic workflows,官方另有部落格〈A harness for every task〉專門講 |
| Claude Code on the web、桌面版、TUI | ✅ 終端 / IDE 擴充 / 桌面版 / 網頁四種 surface,共用同一套 CLAUDE.md、設定與 MCP |
| auto mode | ✅ 影片列在「這一年加進來的 primitive」之一 |

### ⭐ 影片未展開、值得補上的三點

1. **auto mode 的機制**:它不是「全部放行」,而是**把權限判斷交給一個獨立的分類器**;
   安全動作(一般檔案編輯、跑測試)自動放行,高風險動作(大量刪檔、推到受保護分支)會擋下來。
   —— 這正好呼應 §5「讓 Claude 自己煮」為什麼在心理上過得去。
2. **routines 的觸發器不只排程**:API 呼叫與 GitHub 事件同樣可以觸發,
   影片只講了「每天跑一次」的用法。
3. **surface 之間可以搬**:`claude --cloud` / `claude --teleport` / `/desktop` / Remote Control ——
   影片講的「從筆電到 dev box 到 web」這條演進,在產品上已經收斂成可雙向搬移的 session。

### ⚠️ 名詞小提醒

「Claude Tag」在中文語境常被叫成「Slack 版 Claude」。
官方文件的頁面名稱是 **Claude Code in Slack**;**Claude Tag** 是這個常駐 Slack 的非同步 agent 的稱呼。
引用時建議兩個都寫,免得對不上。

---

## 10. 增補:做得比規劃快之後,Boris Cherny 的「軟體奇點」(2026-12-25,來源:Agent 煉金術士)

> **來源影片:** Agent 煉金術士〈[Claude Code 之父:軟體奇點來了,你的工作會變怎樣?](https://www.youtube.com/watch?v=G9Tf4iZX4MQ)〉,10:22,2026-12-24。依官方 zh-TW 字幕整理。片中只有本頻道的訂閱與按讚宣傳,未見業配。
>
> ⚠️ 主要論點來自 Anthropic 員工談自家產品,產出倍數是他的估計,不是量測。

### 10.1 重點

- Boris 在 [2026-12-21 長文](https://borischerny.com/ai/2026/12/21/software-singularity.html)定義「軟體奇點」:**做軟體比規劃軟體還快**。它比傳統奇點窄,不需要機器比人聰明([0:56](https://www.youtube.com/watch?v=G9Tf4iZX4MQ&t=46s))。
- 長文估計 Anthropic 一位產品工程師的產出等於幾年前的 10 到 100 位([1:05](https://www.youtube.com/watch?v=G9Tf4iZX4MQ&t=55s))。
- Claude Code 團隊的第一份半年路線圖花 4 到 6 個月做完,下一份 2 到 3 個月,再來 1 個月,之後放棄長期路線圖([1:17](https://www.youtube.com/watch?v=G9Tf4iZX4MQ&t=67s))。
- 瓶頸移到做之前(講清楚要什麼)與做之後(確認對不對)([6:29](https://www.youtube.com/watch?v=G9Tf4iZX4MQ&t=379s))。

```mermaid
flowchart LR
    A["前一步<br/>決定要做什麼"] --> B["做<br/>AI 大幅加速"]
    B --> C["後一步<br/>驗證、審查、簽核"]
    C -->|"發現漏掉的規則"| A
```

### 10.2 半年計畫換成什麼

- Anthropic 的 [Fiona Fung 分享整理](https://claude.com/resources/articles/running-an-ai-native-engineering-org)(2026-06-03):剛加入時寫了半年路線圖,到第三個月就過期,改為即時規劃(做原型、給內部使用者、依回饋行動)。
- 影片另說現在是一張每月小試算表、每週快速對一次、每半年見面([2:00](https://www.youtube.com/watch?v=G9Tf4iZX4MQ&t=110s));我讀的那一頁沒有寫到。

### 10.3 用字元數看「摩擦」

![Boris 長文中的圖:同樣的程式用不同年代語言表達所需的字元數(對數座標),提示詞遠低於各程式語言](assets/claude-code-team-how-they-work/boris-characters-per-program.jpg)

*圖:Boris Cherny 長文。大點是各語言的代表值,小點是個別程式。*

- 讀法:縱軸是對數。機器碼的代表值在數千字元,多數高階語言在數百到一千多,提示詞約一百多。
- 影片挑薪資表舉例:機器碼 9,108 字元、提示詞 463 字元([3:14](https://www.youtube.com/watch?v=G9Tf4iZX4MQ&t=184s)、[3:28](https://www.youtube.com/watch?v=G9Tf4iZX4MQ&t=198s))。長文內文沒有這組數字,我也沒找到原始資料。
- 影片說用了 28 種語言;圖上我數到具名語言 26 種,另加 Prompting。
- 提醒:字元少不代表規格少。影片自己指出加班 1.5 倍這類規則仍要寫([3:36](https://www.youtube.com/watch?v=G9Tf4iZX4MQ&t=206s))。

### 10.4 兩個對「檢查」的提醒

**一個人加 AI 做瀏覽器。** Senko Rašić 的 [swb](https://github.com/senko/swb):AI 設計、寫、維護全部程式碼,人只定目標和驗收。他在 [2026-11-20 文章](https://blog.senko.net/ai-is-building-me-a-web-browser)寫自己從不看程式碼、每天用它讀網站,但複雜的 JavaScript 應用還不行。repo 提交紀錄顯示,第一個提交到「senko.net done」剛好 2 小時(2026-10-02 20:23 到 22:23,我只讀 git log,未執行程式)。

**三月的健忘 bug。** [Anthropic 事後檢討](https://www.anthropic.com/engineering/april-23-postmortem):3 月 26 日上線「閒置超過 1 小時清一次舊思考」,程式卻在之後每一輪都清;4 月 10 日修好。這個改動通過了人工與自動程式碼審查、單元與端到端測試和內部試用;兩個不相關的實驗讓它難以重現,花超過一週找到原因([4:48](https://www.youtube.com/watch?v=G9Tf4iZX4MQ&t=278s))。回頭測試時,Opus 4.7 抓得到,4.6 抓不到。

**企業資料也看到同樣的塞車。** [Chen 與 Stratton 的工作論文](https://fion.ac/jellyfish.pdf)(2026-12-16 版,655 家公司、720,542 人):導入 coding agent 後

| 指標 | 變化 |
|---|---|
| 開出的 PR | 增加 35.7% |
| 合併的 PR | 增加 26.0% |
| PR 從送審到合併 | 多 1.99 天(增加 56.1%) |
| 解決的 Jira issue | 增加 13.7%,僅邊緣顯著 |
| 就業人數 | 沒有可偵測的變化 |

論文結論是審查變成瓶頸([5:42](https://www.youtube.com/watch?v=G9Tf4iZX4MQ&t=332s))。這是尚未經同儕審查的工作論文。審查端怎麼處理,見 [[claude-code-team-code-review-seven-layers|七層 code review]]。

### 10.5 應用案例:4 格卡與一題故意出難的考卷

影片的卡片([8:08](https://www.youtube.com/watch?v=G9Tf4iZX4MQ&t=478s)),可直接抄:

```text
1 要解決什麼問題:
2 給誰用:
3 做出來長什麼樣子(格式、規則、數字):
4 怎麼確認它是對的(先出一題難的,自己算好答案):
```

飲料店排班的填法:7 位店員;早班 2 人、平日晚班 2 人、週末晚班 3 人;每人每週最多 5 班、每天最多 1 班;晚班隔天不排早班;小婷只上早班、阿凱只上晚班;小安週三請假、佳佳週末請假。

**考卷:** 週六再多 3 人請假。剩 3 人,週六需要 2 + 3 = 5 人次,每人一天最多 1 班,**少 2 人**([9:13](https://www.youtube.com/watch?v=G9Tf4iZX4MQ&t=543s))。AI 應該直接說缺人;排滿就代表它違反了規則。提示詞要加一句「規則不清楚先問我,人不夠不要硬排」。

補一條影片沒做的:人工抽查時連「跨日規則」(晚班接早班)一起看,因為單看某一天的格子看不出來。

### 10.6 查證紀錄

| 說法 | 判定 | 說明 |
|---|---|---|
| 軟體奇點定義、10 到 100 倍、路線圖 4–6 / 2–3 / 1 個月、協調是慢的主因 | ✅ 已核實(作者自述) | 讀長文全文 |
| Boris 用兩根手指打字 | ✅ 已核實 | [Lex Fridman #507 逐字稿](https://lexfridman.com/boris-cherny-katelyn-lesse-transcript) |
| 「好玩的是想清楚要做什麼、跟使用者聊」([7:25](https://www.youtube.com/watch?v=G9Tf4iZX4MQ&t=435s)) | 🔶 部分核實 | #507 有「開發新功能與想點子最好玩」的相近說法;影片這段原話出自哪場訪談未能確認 |
| 半年路線圖第三個月過期 | ✅ 已核實 | Anthropic 頁面 |
| 每月小試算表、每週對、半年見面 | ❓ 未能核實 | 只在搜尋摘要看到類似描述 |
| 9,108 與 463 字元、COBOL 約一半、Python 約八分之一、1950 年普查打卡 | ❓ 未能核實 | 沒有找到原始資料 |
| swb 2 小時能顯示作者網頁 | ✅ 已核實 | git log |
| 3 月錯誤的時間線與原因 | ✅ 已核實 | 事後檢討 |
| 655 家公司、35.7%、約 2 天、審查瓶頸、任務量增加不確定 | ✅ 已核實 | 讀工作論文摘要與相關段落 |

### 10.7 本節來源

- YouTube:[Claude Code 之父:軟體奇點來了,你的工作會變怎樣?](https://www.youtube.com/watch?v=G9Tf4iZX4MQ)(Agent 煉金術士,2026-12-24,官方 zh-TW 字幕)
- [Boris Cherny:We are entering the software singularity](https://borischerny.com/ai/2026/12/21/software-singularity.html)、[開場原片 Lex Fridman #507](https://www.youtube.com/watch?v=Ghu6Od2nCuA)
- [Running an AI-native engineering org](https://claude.com/resources/articles/running-an-ai-native-engineering-org)、[April 23 postmortem](https://www.anthropic.com/engineering/april-23-postmortem)
- [Chen & Stratton:Artificial Intelligence in the Firm](https://fion.ac/jellyfish.pdf)
- [senko/swb](https://github.com/senko/swb)、[AI is building me a web browser](https://blog.senko.net/ai-is-building-me-a-web-browser)

---

## 11. 增補:Boris Cherny 現在的 12 個用法(2026-12-26,來源:AI懶人報)

> **來源影片:** AI懶人報〈[重磅!!Boris Cherny 公開 12 個最新 Claude Code 用法](https://www.youtube.com/watch?v=VT-JghnxMCI)〉,8:51,2026-12-24。依 YouTube 中文字幕整理;兩段原聲訪談與畫面範例另以截圖讀取。說明欄有頻道自己的贊助連結,未見業配。
>
> ⚠️ 原始出處是 Boris 2026-12-23 的 12 則貼文,[X 連結](https://x.com/bcherny/status/2135821781680509089)抓取回 402,**我沒讀到原文**。下面凡是「Boris 說他怎麼做」都是影片轉述;功能行為另以官方文件核對(§11.5)。

### 11.1 四組 12 個用法

```mermaid
flowchart LR
    A["放手讓它跑<br/>Projects / 雲端<br/>auto mode / 定期任務"] --> B["讓它自己驗收<br/>verify skill<br/>code review / 給目標"]
    B --> C["看到一樣的東西<br/>接工具 / 寫原則<br/>請它解說"]
    C --> D["交更大的任務<br/>講目標 / 丟難題"]
```

| # | 用法 | 今天怎麼開始 | 影片時間 |
|---|---|---|---|
| 1 | 用 Projects 派工:跟一個 Claude 講,它拆給多個 thread;影片稱 Boris 95% 工作在這裡 | 桌面版 Code 分頁或 claude.ai/code 側欄的 Projects | [0:36](https://www.youtube.com/watch?v=VT-JghnxMCI&t=26s) |
| 2 | 搬到雲端跑,筆電可以闔上 | 輸入框旁 Local 改 Cloud,或 `claude --cloud "任務"` | [1:12](https://www.youtube.com/watch?v=VT-JghnxMCI&t=62s) |
| 3 | 開 auto mode,由分類器模型判斷能不能執行 | 終端機按 `Shift+Tab` 切換 | [1:47](https://www.youtube.com/watch?v=VT-JghnxMCI&t=97s) |
| 4 | 雜事排成定期任務(清死碼、更新文件、修 flaky test) | `/schedule 每週一早上檢查文件與程式是否一致,有落差就開 PR` | [2:27](https://www.youtube.com/watch?v=VT-JghnxMCI&t=137s) |
| 5 | 寫 `verify` skill | 打 `/verify` | [3:28](https://www.youtube.com/watch?v=VT-JghnxMCI&t=198s) |
| 6 | 讓 Claude 做 code review | `/code-review medium`(要便宜就 `low`) | [4:18](https://www.youtube.com/watch?v=VT-JghnxMCI&t=248s) |
| 7 | 給可量的目標,一直優化 | 「按下藍色按鈕,頁面 500 毫秒內打開,一直改一直測到做到」 | [4:43](https://www.youtube.com/watch?v=VT-JghnxMCI&t=273s) |
| 8 | 接上工作用的工具(MCP) | 先接你最常複製貼上的那一個 | [5:22](https://www.youtube.com/watch?v=VT-JghnxMCI&t=312s) |
| 9 | 團隊原則寫進 repo 的 `docs/` | `PRODUCT.md`、`DESIGN.md`、`SECURITY.md`(threat model) | [5:39](https://www.youtube.com/watch?v=VT-JghnxMCI&t=329s) |
| 10 | 請它做解說(影片、可點網頁) | 「做一個 artifact,帶我看懂這個 PR 改了什麼」 | [6:04](https://www.youtube.com/watch?v=VT-JghnxMCI&t=354s) |
| 11 | 講目標不講步驟 | 見 §11.3 | [6:39](https://www.youtube.com/watch?v=VT-JghnxMCI&t=389s) |
| 12 | 丟你覺得太難的 | 做不到就過一兩個月再試 | [7:17](https://www.youtube.com/watch?v=VT-JghnxMCI&t=427s) |

影片建議只試一個的話,打 `/verify`([8:22](https://www.youtube.com/watch?v=VT-JghnxMCI&t=492s))。

### 11.2 verify skill 長什麼樣

畫面秀出的 `.claude/skills/verify/SKILL.md`(標為 Boris 貼文附圖,[3:28](https://www.youtube.com/watch?v=VT-JghnxMCI&t=198s)),原文照抄:

```text
Run everything from apps/cli.

1. Build: bun run build

2. Use a workflow to find edge cases.
   Run the CLI and try to break your
   changes: odd or huge input, Escape
   halfway, the same thing twice,
   `--resume`, `-p`, the flag off

3. Say what you ran and what it showed. If
   it didn't build or start, give the error.
```

三步是:先 build、**想辦法弄壞它**、講清楚跑了什麼看到什麼。改寫成自己的版本時,第 2 步換成你平常會手動試的邊界:網站就開瀏覽器點,後端就真的打 API。

### 11.3 兩段原聲(Y Combinator 訪談)

畫面燒錄的英文字幕,中譯為我整理:

- 驗收([3:02](https://www.youtube.com/watch?v=VT-JghnxMCI&t=172s) 之後的片段):「現在的技能比較不是 prompt engineering,而是怎麼把一件看起來有點太難的事交給 Claude,以及怎麼讓它邊做邊驗收。」原句最後:"Verification is probably the single most important thing that people do not get right."
- 別管太細(接在 [6:39](https://www.youtube.com/watch?v=VT-JghnxMCI&t=389s) 之後的片段):常見錯誤是指令給得過細;該做的是 "describe the task. You want to describe the guardrails. And then just let the model cook and come back in a little bit."

### 11.4 應用案例

- **步驟式改目標式**(畫面對照範例)。舊寫法:把 `tests/unit/` 每個測試跑 5 次,結果寫 `results.txt`,再開新 agent 檢查,列清單給我確認。新寫法:「把所有 flaky test 的根本原因修好,用 CI 資料去找,找徹底一點,每週做一次。」後者給了結果、資料位置、程度、頻率。
- **網購站的 `docs/`**(畫面示意):`PRODUCT.md` 寫結帳不超過三步、不強迫註冊;`DESIGN.md` 寫一頁一個主按鈕、字不小於 16px;`SECURITY.md` 寫要防盜刷、不用防自己同事、最怕卡號外洩。不寫威脅模型,Claude 容易什麼都防。
- **和 §4、§6 的差別**:九月那支影片講「驗證、code review、回饋」三個 primitive;這次 Boris 版本多了兩件可直接抄的東西,一份 verify skill 全文,一組原則文件分法。

### 11.5 查證紀錄(2026-12-26 讀官方文件)

| 說法 | 判定 | 說明 |
|---|---|---|
| Projects 公開測試、個人方案逐步開放 | ✅ 已核實 | [Projects 文件](https://code.claude.com/docs/en/claude-projects):Pro、Max、Ultra、Team、Enterprise 公開 beta,個人方案分批 |
| 雲端跑、闔上筆電照跑、出發前先 push | ✅ 已核實,補一點 | [雲端文件](https://code.claude.com/docs/en/claude-code-on-the-web):指令是 `claude --cloud`。從 GitHub clone 時要先 push;某些情況(無 remote 等)CLI 會改為打包上傳本機 repo |
| auto mode 由分類器判斷、不保證安全 | ✅ 已核實 | [權限模式文件](https://code.claude.com/docs/en/permission-modes) |
| `/schedule` 建定期任務 | ✅ 已核實,補限制 | [文件](https://code.claude.com/docs/en/routines):雲端排程仍是 research preview,頻率最密每小時一次 |
| `/verify` 跑起專案並把步驟存成 skill | ✅ 已核實 | [skills 文件](https://code.claude.com/docs/en/skills):無現成配方時寫到 `.claude/skills/verify/SKILL.md` |
| `/code-review medium`、`low` | ✅ 已核實,補限制 | [文件](https://code.claude.com/docs/en/code-review-local):`low` 只報最有把握的;Fable 與 Opus 5.5 以後、低於 `max` 時預設不顯示 nit 與改動前就有的 bug |
| Anthropic 多數 code review 由 Claude 做、高風險仍有人看 | ✅ 已核實 | [官方部落格](https://claude.dev/blog/solving-code-review-at-anthropic/),細節見 [[claude-code-team-code-review-seven-layers]] |
| Claude Tag 只有 Team、Enterprise | ✅ 已核實 | [Claude Tag 文件](https://claude.com/docs/claude-tag) |
| Boris 95% 工作在 Projects、半年前全搬雲端、全開 auto mode | ❓ 未能核實 | 只有 X 貼文,未讀到 |
| verify skill 全文、500 毫秒範例、`docs/` 三檔做法 | ❓ 未能核實 | 同上;畫面部分標「示意」者是頻道自製範例 |

### 11.6 本節來源

- YouTube:[重磅!!Boris Cherny 公開 12 個最新 Claude Code 用法](https://www.youtube.com/watch?v=VT-JghnxMCI)(AI懶人報,2026-12-24,中文字幕 + 畫面截圖)
- 官方文件:[Projects](https://code.claude.com/docs/en/claude-projects)、[Claude Code in the cloud](https://code.claude.com/docs/en/claude-code-on-the-web)、[Permission modes](https://code.claude.com/docs/en/permission-modes)、[Scheduled tasks](https://code.claude.com/docs/en/routines)、[Skills](https://code.claude.com/docs/en/skills)、[/code-review](https://code.claude.com/docs/en/code-review-local)、[Claude Tag](https://claude.com/docs/claude-tag)、[Solving code review at Anthropic](https://claude.dev/blog/solving-code-review-at-anthropic/)

---

## 相關筆記

- [[claude-code-team-code-review-seven-layers]] — 「做」變快之後,審查端怎麼分層
- [[addy-osmani-critical-thinking-when-agents-do-the-work]] — agent 做事時,人的判斷力放在哪
- [[defining-tasks-not-prompts]] — 把任務講清楚,對應 §10 的 4 格卡
- [[xqc-rage-prompting-voice-fewer-rules-swarm-mia]] — 同樣主張少教怎麼做,對照 §11 的「講目標不講步驟」
- [[thariq-human-folder-readable-code-game-balance-personal-software-ai-wind-vane]] — 同主題:Thariq 的 /human 資料夾:讓 AI 寫的程式人看得懂、改得動,與遊戲平衡、個人軟體

---

## 來源

- [How the Claude Code team uses Claude Code — Anthropic 官方 YouTube](https://www.youtube.com/watch?v=S-sYlFiGFv8)(2026-09-02,約 22.4 分鐘,官方英文字幕)
- 核實用官方文件:
  - [Claude Code Overview — Claude Docs](https://code.claude.com/docs/en/overview)
  - [Claude Code in Slack — Claude Docs](https://code.claude.com/docs/en/slack)
  - [Routines — Claude Docs](https://code.claude.com/docs/en/routines)
  - [Dynamic workflows — Claude Docs](https://code.claude.com/docs/en/workflows)
  - [A harness for every task: dynamic workflows in Claude Code — Anthropic Blog](https://claude.com/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code)
  - [Scheduled tasks(`/loop`)— Claude Docs](https://code.claude.com/docs/en/scheduled-tasks)

> ⚠️ 本文為對一支官方影片的整理與查證。§9 已標示核實狀態。
> 這是 Anthropic 自家團隊談自家產品,**立場並非中立** ——
> 文中已盡量保留影片自述的門檻與限制(容器存取權設定的痛苦、驗證仍要自己 clone 一次、
> harness 難度隨軟體複雜度上升)。Claude Code 迭代快速,功能細節以官方文件為準。
