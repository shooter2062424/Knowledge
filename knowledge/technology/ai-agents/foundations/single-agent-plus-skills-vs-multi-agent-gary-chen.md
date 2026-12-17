# 多數人該用「一個 Agent + Skills」:多 Agent 的三個痛點、三種值得拆的情況,與 Skill 的四個維護問題(Gary Chen)

**主題分類:** 科技 / AI Agent — 架構選擇、Skills 設計
**來源:** YouTube 頻道 **Gary Chen**〈為什麼 Anthropic 工程師不再打造 AI Agent 了〉(上傳 2026-12-17,12:54)https://www.youtube.com/watch?v=n_dhqjyCb-U
**字幕類型:** 頻道字幕(繁中),帶時間逐字稿;說明欄有章節時間戳。
**整理日期:** 2026-12-18
**立場:** 作者推廣付費 Skool 社群(說明欄放「加入我的 Skool,查看完整文章還有提示詞模板」);影片末段提到的 **Clean Document Writing skill 放在會員文章**,本篇**不轉述付費內容**,只整理影片公開講的原則。影片另引用 Anthropic、Google、OpenAI 的資料,本篇已逐一回原文核對(見附錄)。

> ⚠️ **標題與內容不一致:** 影片標題「Anthropic 工程師不再打造 AI Agent」是標題黨;影片內容其實是「**多數人先用單一 Agent + Skills,多 Agent 只在特定情況才拆**」,講者自己在片中並未說 Anthropic 工程師停止做 Agent。一手來源只支持較窄的說法:Anthropic 說「不要為每個領域各做一個專用 Agent,改做通用 Agent + Skills」(見附錄第 8 列)。同一標題的另一支二手影片整理見 [[anthropic-skills-over-agents-six-levels-andy-lin]]。

---

## 重點整理

- **立場一句話:** 日常與專業任務多半規模不大、又高度依賴同一份 context,先用「一個 Agent + 合適的 Skills 與工具」;真遇到一個 Agent 處理不了,再轉多 Agent 不遲([4:19](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=249) 引 OpenAI 同一建議;結論見 [12:33](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=743))。
- **多 Agent 三個痛點(講者歸納):** ①難維護(每多一個 Agent 就多一套 context、Skills、工具權限要顧;背景與記憶要同步) ②資訊交接時掉細節、錯誤沿路傳遞 ③又貴又慢(多次重讀指令、重新推理)。
- **三種值得拆的情況:** ①需要同時往不同方向深入探索(平行研究) ②需要客觀的獨立審查,且可限制審查者的權限 ③跨機器分工(講者自己的用法,自稱不一定最好)。
- **單一 Agent 的兩層結構:** 第一層共同背景(如 `CLAUDE.md`,當總導覽,不塞細節);第二層各任務做法(Skill,需要實際操作時再配工具)。
- **Skill 一多要解的四個問題:** 找得到(靠描述)、只讀需要的(漸進式揭露)、知道做完沒(可逐條核對的完成標準)、長期好用(定期瘦身與實測)。
- **查證後必須修正的幾點(詳見附錄):**
  - 「Google 研究:每種多 Agent 架構在需循序推理的任務上都比單 Agent 差 39% 到 70%」**不精確**。論文(arXiv:2512.08296)的 −39% 到 −70% 只出現在**單一基準 PlanCraft(循序規劃)**,四種多 Agent 架構分別為 −39.1%(Hybrid)、−41.5%(Decentralized)、−50.3%(Centralized)、−70.0%(Independent);同一篇論文在可分解的財務推理上,Centralized 反而 **+80.8%**。
  - 「獨立 Agent 錯誤放大 17 倍」是**執行軌跡層級**的放大倍數(Independent 17.2×,Centralized 4.4×),論文同時報告**任務層級**約 1.1–1.3×,且該效應在控制其他指標後**統計上不顯著**(p = 0.658),不能直接當成「結果錯誤率 17 倍」。
  - 「合併回單一 Agent 後品質反而變好」影片沒給出處,Anthropic 文章的說法是「改善單一 Agent 的 prompt 後得到**相當**的結果」,不是更好。
  - Claude Code 唯讀審查員:官方文件確實可用 `tools` 限制工具,但文件同時警告「給了 Bash,子 Agent 仍可透過 Bash 改檔」;影片說的「官方特別強調是系統強制執行」,我在讀到的文件內找不到這句(未能核實)。
  - 「Anthropic 提醒別照組織圖一個部門一個 Agent」**未找到出處**(未能核實);最接近的是 Anthropic 建議「按 context 切,不要按工作類型切」。

---

## 一、多 Agent 的三個痛點

影片把「多 Agent」定義得很寬:多個大 Agent,或一個大 Agent 配多個 subagent,只要是多個 Agent 串在一起、靠分派、交接或溝通完成任務([1:45](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=95))。

### 痛點一:難維護([1:54](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=104))

每個 Agent 都有自己的 context 管理、Skills、可用工具。講者舉會員想做的個人助理:記帳、郵件、待辦、健身各開一個 Agent,個人背景與長期記憶就得同步給四個 Agent;換工作或改作息要改四次;出問題要沿整條流程逐一查([2:01](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=111) 到 [2:26](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=136))。單一 Agent 則是背景一份、Skills 一套、規則改一次全生效([2:36](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=146))。這點與 [[multi-agent-data-consistency-reliability]] 談的多 Agent 資料一致性問題同源。

### 痛點二:交接掉資訊、錯誤被放大([2:44](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=154))

主 Agent 派工時只給「它認為相關」的背景,子 Agent 回報時只回整理後結論,每交接一次壓縮一次;後面的 Agent 看不到原始資料,只能把前面的結論當事實([2:51](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=161) 到 [3:07](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=177))。影片接著引 Google 研究([3:11](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=181)):

| 影片說法 | 論文實際(arXiv:2512.08296〈Towards a Science of Scaling Agent Systems〉) |
|---|---|
| 每種多 Agent 架構在循序推理任務上比單 Agent 差 39%–70% | **PlanCraft(循序約束滿足的規劃任務)**:Hybrid −39.1%、Decentralized −41.5%、Centralized −50.3%、Independent −70.0%,皆相對單 Agent 基準 |
| 各做各的、不溝通,錯誤放大到 17 倍 | Independent 在**軌跡層級**放大 17.2×,Centralized 4.4×;任務層級約 1.1–1.3×;論文自述此主效應控制其他指標後不顯著(p = 0.658) |
| (影片沒提) | 同一研究的範圍:260 種配置、6 個基準、5 種架構(1 單 Agent + 4 多 Agent)、3 個 LLM 家族(GPT、Gemini、Claude);可分解的財務推理上 Centralized **+80.8%**(0.631 對 0.349);單 Agent 基準已超過約 45% 準確率的任務,加 Agent 平均有負報酬,但該門檻是資料擬合出的邊界,論文自稱非通用常數 |

所以正確的讀法是:**多 Agent 好不好,取決於任務結構**。需要一步接一步、每步依賴前一步約束的任務(規劃),多 Agent 傷害最大;可拆成獨立子任務的(財務分析),多 Agent 有明顯增益;影片只講了前半。另外論文自己的限制:只有 6 個基準、沒有針對各模型調 prompt、所有 Agent 共用相同基礎架構、統計檢定力有限(多個預測變數只算「方向性」結論)。

### 痛點三:又貴又慢([3:36](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=206))

每次交接都要重新讀指令、讀背景、重新推理再回報。影片兩個數字([3:44](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=214) 與 [3:53](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=223)),**比較基準不同,不能互相換算**:

| 數字 | 出處與條件 |
|---|---|
| 單 Agent 約為聊天的 4 倍 token、多 Agent 約 15 倍 | Anthropic 工程部落格〈How we built our multi-agent research system〉:原文為 agents 約 4× chat、multi-agent 約 15× chat;**基準是「聊天互動」**,脈絡是他們的研究型多 Agent 系統。該文同時說明多 Agent 要任務價值夠高才划算 |
| 多 Agent 比單 Agent 多用 3–10 倍 | Anthropic 部落格〈Building multi-agent systems: When and how to use them〉(2026-01-23):「equivalent tasks」下多 Agent 實作通常多用 3–10× token;**基準是「同任務的單 Agent」**,原因列為複製 context、協調訊息、交接摘要 |

兩個數字不矛盾(15/4 約 3.75 倍,落在 3–10 倍區間內),但前者以聊天為分母、後者以單 Agent 為分母。

---

## 二、三種真的值得拆的情況

```mermaid
flowchart TD
    A["新任務"] --> B{"能拆成互相獨立、<br/>需要大量平行探索嗎"}
    B -->|"是"| C["平行 subagents<br/>各自深挖,最後彙整"]
    B -->|"否"| D{"需要不帶先入為主的<br/>客觀審查或限制權限嗎"}
    D -->|"是"| E["獨立審查 Agent<br/>可限制為唯讀工具"]
    D -->|"否"| F{"工作橫跨機器或環境,<br/>對方 Agent 已熟悉該環境嗎"}
    F -->|"是"| G["跨機器分工<br/>Agent 之間直接溝通"]
    F -->|"否"| H["一個 Agent + Skills + 工具"]
```

1. **平行深度探索([4:39](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=269))。** 例:比較各電商年終慶,每個平台派一個 subagent,各自順著線索追到適用銀行、回饋上限、能否疊加。責任範圍明確、互不干擾,比單 Agent 一家家查更能深挖。影片引 Anthropic 案例([5:12](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=302)):找出標普 500 資訊科技類公司所有董事會成員,多 Agent 找出完整名單,單 Agent 因只能一家家慢慢查而沒完成。Anthropic 原文確認此案例與結果。
2. **獨立審查,避免球員兼裁判([5:29](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=319))。** 審查 Agent 略過你與主 Agent 的前情,不帶先入為主;另一個好處是可限制它能做的事,例如在 Claude Code 只給讀檔、不給改檔工具([5:47](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=337))。講者稱 Code review 很適合多 Agent,並指向自己的 cross model review 影片,筆記見 [[cross-model-review-claude-codex-harness]]。
3. **跨機器分工([6:14](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=364))。** 講者自己的情境:一台本地主機跑 OpenClaw 與 Hermes Agent 與團隊服務,主力電腦上的 Claude 直接問那台機器上的 Agent 做驗收或取部署錯誤碼。理由是那個 Agent 本來就熟悉該機的服務、檔案位置與部署步驟,主力電腦上的 Agent 不必知道細節;目的是不用人肉在兩台電腦間複製貼上([6:55](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=405) 到 [7:08](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=418))。講者明說這是個人用法、不一定最好。相關多機做法可參考 [[hermes-agent-self-hosted-beginner-guide-gary-chen]]。

講者的小結([7:27](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=437)):多數人最常用到多 Agent 的場景其實是 research(Claude 的 Research 功能、請 Claude Code 派 subagent 分頭查)。其餘日常任務規模小、又依賴同一份 context,所以先用單 Agent。這與 Anthropic 研究系統文章對「所有 Agent 必須共用同一 context、相依性高的領域」不適合多 Agent 的說法一致。

### 官方怎麼說:OpenAI 與 Anthropic

- OpenAI〈A practical guide to building agents〉:「Our general recommendation is to maximize a single agent's capabilities first.」多 Agent 能帶來直覺上的分工,但增加複雜度與負擔,「單 Agent 加工具常常就夠」。**同一節也寫了何時該拆**:當 Agent 無法遵循複雜指令、或一再選錯工具時,才需要進一步拆成更多 Agent。影片只講了前半(影片 [4:19](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=249))。
- Anthropic〈Building multi-agent systems: When and how to use them〉:值得多 Agent 的三種情況是 context 保護、平行化、專門化;並主張「按 context 切,而不是按工作類型切」(按工作類型切會造成持續的協調負擔)。這與影片反對「一個領域一個 Agent」的方向一致,但**原文沒有「組織圖、一個部門一個 Agent」這種說法**(見附錄)。
- Anthropic〈Building effective agents〉:「找最簡單的解法,需要時才加複雜度」。

---

## 三、打造好用的單一 Agent:兩層結構

([7:53](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=463) 起)

```mermaid
flowchart TD
    A["一個 Agent"] --> B["第一層:共同背景<br/>CLAUDE.md 當總導覽"]
    A --> C["第二層:各任務做法<br/>Skills"]
    C --> D["需要實際操作時<br/>再配工具"]
    B --> E["寫關於你或專案必知資訊<br/>以及去哪找資料,不塞細節"]
```

- **第一層共同背景**:每次開工先讀的檔案,像 `CLAUDE.md` 當總導覽:放必知資訊、以及遇到什麼事去哪裡找資料,避免把細節全塞進來。筆記見 [[claude-md-cut-82-percent-and-maintain-it]]。
- **第二層任務做法**:寫成 Skill;要真的操作(查帳、讀 PDF)就配工具。記帳 Skill 寫記帳步驟,走到查帳那步呼叫查帳工具,取代原本想另開的「記帳 Agent」。

---

## 四、Skill 一多之後的四個問題

影片用手機 App 當比喻:桌面只看圖示與名字,點開才看功能,少用的設定藏在更深選單([8:50](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=520))。

### 1. 讓 Agent 找得到:描述寫清楚「是什麼、何時用」([9:03](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=533))

Agent 平常只拿到一份短清單(名稱加描述),Agent 會不會打開某個 Skill,看的是描述寫得夠不夠清楚,不是內文寫得多好([9:20](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=550))。影片的對照:

| | 名稱 | 描述 |
|---|---|---|
| 差 | 理財小幫手 | 幫忙處理跟錢有關的事(存錢規劃、投資、記午餐費全混在一起) |
| 好 | 日常消費記帳 | 整理每日消費明細、自動分類花費並更新本月餘額;收到帳單或消費紀錄時使用 |

官方文件對應:`description` 必須同時說明這個 Skill 做什麼、何時使用,最長 1,024 字元;`name` 最長 64 字元、只能小寫字母數字與連字號。啟動時只有名稱與描述進入 system prompt,每個 Skill 約 100 token。(已核實,見附錄第 7 列)

### 2. 只讀需要的:漸進式揭露(Progressive Disclosure)([9:54](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=584) 到 [10:31](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=621))

每次都會用到的放主文件,偶爾才用的拆成參考文件,並在主文件寫「什麼情況讀哪份」。例:擷取日期金額、歸類餐飲交通放主文件;外幣匯率換算、信用卡分期拆帳放參考文件,主文件只留一句「遇到外幣消費或分期帳單時,請讀特殊帳務換算規則」。

官方文件把它講成三層載入:

| 層級 | 何時載入 | token 成本 | 內容 |
|---|---|---|---|
| Level 1 中介資料 | 啟動時一律載入 | 每個 Skill 約 100 | 名稱、描述 |
| Level 2 指令 | Skill 被觸發時 | 5k 以內 | `SKILL.md` 主文 |
| Level 3 以上 資源 | 需要時 | 讀取前為 0 | 參考文件、範本;**腳本只有輸出進入 context,程式碼本身不進** |

```mermaid
flowchart LR
    A["啟動:只載入<br/>名稱與描述"] --> B{"任務符合描述?"}
    B -->|"是"| C["讀 SKILL.md 主文"]
    C --> D{"遇到特殊情況?"}
    D -->|"是"| E["再讀對應的參考文件<br/>或執行腳本"]
    D -->|"否"| F["直接完成"]
    B -->|"否"| G["不載入,不占 context"]
```

### 3. 讓 Agent 做對:可逐條核對的完成標準([10:35](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=625))

只寫「請認真完成」「把帳算清楚」沒用,Agent 無從判斷做到什麼程度。要寫成可一條條核對的條件。影片例子(記帳 Skill 結尾):每一筆紀錄附原始消費明細;所有分類加總要與帳單總額一致;看不懂的商家或對不上的金額單獨列出給我確認。

### 4. 讓 Skill 長期好用:定期瘦身與實測([11:09](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=659))

很多人遇到一次問題就補一條規則,最後又臭又長、前後矛盾。定期檢查重複內容、過時規定、以及根本不影響行為的廢話(例:「實作的時候請小心」),**測試刪掉後產出有沒有變差,沒有就大膽刪**。講者也建議把這支影片丟給你的 AI,請它為你的文件做健檢([11:50](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=640) 為 11:50 句,連結已提前 10 秒)。講者把「寫出乾淨的 agent 文件」稱為 agentic 時代最寶貴的能力之一([11:39](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=709) 起),自己的做法是把本片原則加上先前的 Matt Pocock 心法整理成 **Clean Document Writing skill**([12:03](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=713)),**放在會員文章**([12:19](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=729))。Matt Pocock 的內容見 [[matt-pocock-skills-teardown]]。

---

## 五、回到會員的問題:四個領域要開四個 Agent 嗎

影片結論([12:25](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=735) 起):記帳、郵件、待辦、健身 **一個 Agent 配四個 Skill 就夠**;哪天真的遇到一個 Agent 處理不了,你會自然想到「要是我有多個 Agent 就好了」,那時再轉換架構不遲。

---

## 應用案例

**案例一:個人生活助理(影片原案例)。** 做法:一個 Agent;共同背景檔寫「我的職業、作息、預算規則、各類資料放哪」;四個 Skill(記帳、郵件整理、待辦、健身紀錄);記帳 Skill 的描述寫成「整理每日消費明細……收到帳單時使用」,外幣與分期規則拆到參考文件;結尾放三條可核對標準。換工作時只改共同背景那一份。

**案例二:程式碼審查加唯讀審查員。** 主 Agent 實作完後,派一個獨立 subagent 當審查員。在 Claude Code 的 subagent 檔案頭可寫(依官方文件格式):

```yaml
---
name: code-reviewer
description: 審查剛寫完的程式碼的可讀性與效能問題。寫完或修改程式後使用。
tools: Read, Grep, Glob
---
```

只給 `Read, Grep, Glob`,不給 `Edit/Write/Bash`,審查員就只能挑問題。**注意不要為了跑測試加 `Bash`**:官方文件明說有 Bash 時 subagent 仍可透過 Bash 改檔。需要跑指令時,另用 `permissions.deny` 擋掉寫入類指令。

**案例三:研究型任務才用平行。** 要比較五個電商平台年終慶,派五個 subagent 各查一個平台,主 Agent 只做彙整表。要先估成本:依 Anthropic 數字,多 Agent 可能是單 Agent 的 3–10 倍 token,所以只在「比較結果值得這筆花費」時用;若只是改寫一篇信件,用單 Agent 即可。

**案例四:Skill 健檢。** 拿一份用了半年的 `SKILL.md`,逐條問:這句刪掉,產出會不會變差?把答案「不會」的刪掉再跑同一組任務比較,與影片第四個問題一致;維護做法也可參考 [[claude-md-cut-82-percent-and-maintain-it]]。

---

## 附錄:查證紀錄

| 主張 | 影片時間 | 一手來源 | 結果 |
|---|---|---|---|
| Google 研究:循序推理任務上每種多 Agent 架構比單 Agent 差 39%–70% | [3:11](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=181) | arXiv:2512.08296 全文(Section 4.2、Intro) | ⚠️ 需修正:數字存在,但只限 **PlanCraft 一個基準**;−39.1/−41.5/−50.3/−70.0%;同論文財務推理 Centralized +80.8%。作者列表含 Google 相關研究者,機構歸屬未逐一核實 |
| 各做各的、不溝通,錯誤放大 17 倍 | [3:19](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=189) | 同上 | ⚠️ 需修正:17.2× 是 Independent 的**軌跡層級**,Centralized 4.4×;任務層級約 1.1–1.3×;該主效應不顯著(p = 0.658) |
| 單 Agent 約聊天 4 倍 token、多 Agent 約 15 倍 | [3:44](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=214) | https://www.anthropic.com/engineering/multi-agent-research-system | ✅ 已核實(基準為聊天互動) |
| 多 Agent 比單 Agent 多用 3–10 倍 token | [3:53](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=223) | https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them(2026-01-23) | ✅ 已核實(基準為同任務單 Agent,「equivalent tasks」)。影片說「另一篇文章」,指此文;engineering 文章本身不含 3–10×(我讀 Building effective agents 全文亦無) |
| 合併回單 Agent 加 Skills 後更快、省 token、品質反而變好 | [3:59](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=229) | 影片未說出處;最近似為 Anthropic 部落格「改善單 Agent prompt 後得到相當結果」 | ⚠️ 需修正:「相當」不等於「更好」;影片說法無法對應到具體研究,視為講者意見 |
| 標普 500 資訊科技公司董事會成員案例:多 Agent 完成、單 Agent 失敗 | [5:12](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=302) | https://www.anthropic.com/engineering/multi-agent-research-system | ✅ 已核實 |
| Anthropic 提醒:別照組織圖一個部門一個 Agent | [2:29](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=139) | 讀過 Building effective agents、multi-agent research system、Building multi-agent systems、Building effective human-agent teams(最後一篇只談按功能賦予角色,未談維護負擔);均無此句 | ❓ 未能核實。最接近:Building multi-agent systems 主張 context-centric 而非 problem-centric(按工作類型)切分,屬同方向但非同一句話 |
| OpenAI 指南:先把單 Agent 能力用到最大 | [4:19](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=249) | https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf(p.15,讀 PDF 文字) | ✅ 已核實(原文另寫何時該拆:指令太複雜、工具選錯) |
| Claude Code subagent 可限唯讀,且官方強調「系統強制、非 prompt 拜託」 | [5:56](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=346) | https://code.claude.com/docs/en/sub-agents(讀約 100k 字元,共約 113k;末尾約 13k 未讀) | ⚠️ 需修正:`tools`/`disallowedTools` 可限制工具,文件導言有「Enforce constraints by limiting which tools a subagent can use」;但文件明示給 Bash 仍可改檔,且主對話為 bypassPermissions 等模式時會覆蓋子 Agent 設定。「系統強制」這句話在已讀範圍內未見(未能核實) |
| Skill 三層載入、描述決定觸發、主文件與參考文件分離 | [9:03](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=533)、[10:00](https://www.youtube.com/watch?v=n_dhqjyCb-U&t=590) | https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview | ✅ 已核實(Level 1 約 100 token/Skill、Level 2 5k 以內、Level 3 按需;description 1,024 字元上限) |
| 標題:Anthropic 工程師「不再打造 AI Agent」 | 標題(影片內未講) | Anthropic 部落格〈Building agents with Skills〉:「stopped building specialized agents and started building skills instead」;AI Engineer Code 2025 講者 Barry Zhang、Mahesh Murag〈Don't Build Agents, Build Skills Instead〉(僅見節目頁摘要,未讀逐字稿) | ⚠️ 需修正:一手主張是「別為每個領域各做專用 Agent,改做通用 Agent + Skills」,不是不再做 Agent。該部落格頁面日期標示與內文引用日期不一致,發布日期以頁面為準時存疑 |

---

## 相關筆記

- [[anthropic-skills-over-agents-six-levels-andy-lin]]:同一「Anthropic 說別再做 Agent」標題的另一支影片,含一手出處與六層級
- [[matt-pocock-skills-teardown]]:講者提到的 Matt Pocock Skills 心法
- [[cross-model-review-claude-codex-harness]]:講者舉的獨立審查例子
- [[multi-agent-data-consistency-reliability]]:多 Agent 同步與一致性問題
- [[claude-md-cut-82-percent-and-maintain-it]]:共同背景檔與 Skill 的瘦身維護
- [[five-agent-patterns]]:Agent 模式的整體地圖

## 來源

- 影片:https://www.youtube.com/watch?v=n_dhqjyCb-U(頻道字幕與說明欄)
- Kim et al.,〈Towards a Science of Scaling Agent Systems〉:https://arxiv.org/abs/2512.08296(全文 https://arxiv.org/html/2512.08296)
- Anthropic,〈How we built our multi-agent research system〉:https://www.anthropic.com/engineering/multi-agent-research-system
- Anthropic,〈Building multi-agent systems: When and how to use them〉:https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them
- Anthropic,〈Building effective agents〉:https://www.anthropic.com/engineering/building-effective-agents
- Anthropic,〈Building agents with Skills〉:https://claude.com/blog/building-agents-with-skills-equipping-agents-for-specialized-work
- OpenAI,〈A practical guide to building agents〉:https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf
- Claude Code 文件,Subagents:https://code.claude.com/docs/en/sub-agents
- Agent Skills 概覽:https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- 影片提及:Cross Model Review https://youtu.be/xzrvAERmvRk、Matt Pocock skills https://youtu.be/aR97E7aKEgg
