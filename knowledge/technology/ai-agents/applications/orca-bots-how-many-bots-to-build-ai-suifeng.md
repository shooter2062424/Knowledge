# Orca Bots 怎麼建、該建幾個:先分類 12 件事,再切成三個 Bot(AI随风)

> 整理自 YouTube 頻道 **AI随风**〈Grok Bot、Claude Duet 用不了?Orca 免费上手 AI 员工Bot〉(2026-11-25,約 14 分 16 秒,觀看約 9,400 次)。
> 該片無字幕,逐字稿以 CPU 版 faster-whisper(large-v3-turbo / int8)轉錄取得,**非官方字幕**,可能有少量聽寫誤差。
> 依 CLAUDE.md 慣例,本文另**實地 clone 了 `stablyai/orca` 讀原始碼與 README 核實**,並對關鍵畫面截圖校正。
> 影片說明欄沒有贊助或推廣連結;作者是「推薦」Orca,Orca 本身是 MIT 開源。

## 一、一句話結論

**建 Bot 前,先把你每週的事列出來、分成「AI 全包 / AI 做你審 / 你自己做」,再依「職責」切成幾個 Bot,而不是一個 Bot 包辦,也不是一個專案一個 Bot。**
理由是上下文有長度上限,一個 Bot 同時修 bug、看群訊息、寫週報,壓縮時會把「要盯住的事」壓掉;Bot 的記憶也會因為工作性質不同而變亂。

## 二、背景:為什麼是 Bot

- 開場([0:00](https://youtu.be/CsyDVkVUp9E?t=0)):最近 AI 圈的熱詞是 Bot,把 AI 從「問一句答一句」變成 24 小時運行的機器人。影片列了三個:馬斯克的 Grok Bot、Anthropic 的 Claude Duet、OpenAI 的 Dots(Whisper 寫成「GlockBot / CloudDuelet / DOS」)。
- 作者說這類工具有限制:不能換其他模型,有些在國內註冊與付款麻煩。
- 查證(WebSearch,多為二手報導,**未讀官方頁**):
  - Claude Duet:Anthropic 2026-10-21 宣布,研究預覽,先給美國 Pro / Max 用戶,走候補名單。
  - Grok Bot:xAI 2026-08-11 推出 beta。
  - OpenAI Dots:2026-09-29 DevDay 發表。
  - 價格與細節各報導不一致,**未能核實**。

## 三、Orca 是什麼

| 項目 | 內容 | 核實 |
|---|---|---|
| 定位 | 在 IDE 裡跑「一群 bot」,用你自己的訂閱(Claude Code、Codex、Grok 等) | ✅ repo 描述 |
| 授權 | MIT | ✅ GitHub API |
| 星數 | 144,951(2026-11-30 查);影片畫面約 136.6k | ✅ |
| 最新版本 | v1.4.282,2026-11-29 | ✅ |
| 平台 | macOS(含 Intel)、Windows、Linux、手機 | ✅ 影片官網畫面 [0:59](https://youtu.be/CsyDVkVUp9E?t=49) |

影片講的 Orca 原有兩個特色([1:25](https://youtu.be/CsyDVkVUp9E?t=75)):

1. **終端 + 文件 + 寫碼在同一個工具**,不必在多個工具之間切。
2. **編排**:用 OMP 寫程式時,可以呼叫 Claude Code 或 Codex 協作(「one p / OMP」疑為 OMP,見末段字幕還原)。

最新加的是 **Bot**([1:42](https://youtu.be/CsyDVkVUp9E?t=92)):以前是「專案」模式,他自己有十幾個專案,注意力被分散到各專案目錄;Bot 模式改成**對話入口**,不再有「專案、檔案」這個概念,注意力集中到一兩個入口。

Orca 在這個領域的位置,見 [[ai-orchestrators-32-tools-seven-dimensions]](32 款編排器比較,當時 Orca 約 8.9 萬星,一個半月後已到 14.5 萬)。

## 四、從零建一個 Bot(影片 2:27–7:30)

```mermaid
flowchart LR
    A["升級 Orca 到最新版"] --> B["Bots → 新建 Bot<br/>空白或模板"]
    B --> C["填名稱、職責、<br/>需要審批的事、定時匯報"]
    C --> D["選電腦:本機"]
    D --> E["選智能體:Claude Code / Pi / OpenCode…"]
    E --> F["加連接器:GitHub"]
    F --> G["在 PR 或 issue 裡 @ 它"]
    G --> H["任務進入 Bot 的對話"]
```

| 步驟 | 影片做法 | 時間 |
|---|---|---|
| 模板 | 有預設模板(例:PR 評審),也可空白開始 | [2:36](https://youtu.be/CsyDVkVUp9E?t=146) |
| 名稱與職責 | 取名「代碼編寫」,職責:修 bug、寫單元測試、管分支 | [2:56](https://youtu.be/CsyDVkVUp9E?t=166) |
| 審批規則 | 寫進提示詞:PR 合併要我審批;改資料庫配置等也要問我 | [3:23](https://youtu.be/CsyDVkVUp9E?t=193) |
| 定時匯報 | 每天 18:00 匯報:今天學了什麼、修了哪些 bug、提了哪些 PR | [3:31](https://youtu.be/CsyDVkVUp9E?t=201) |
| 電腦 | 選「本地」(自己的電腦) | [3:40](https://youtu.be/CsyDVkVUp9E?t=210) |
| 智能體 | 支援 Claude Code、Pi、OpenCode 等,在「設定 → 代理」打開 | [3:49](https://youtu.be/CsyDVkVUp9E?t=219) |
| 連接器 | 添加 GitHub,把專案接進來 | [5:40](https://youtu.be/CsyDVkVUp9E?t=330) |
| 觸發 | 複製提示的命令,在 PR 留言 @ 它,訊息就進 Bot 的對話 | [6:33](https://youtu.be/CsyDVkVUp9E?t=383) |

作者強調的差異([3:45](https://youtu.be/CsyDVkVUp9E?t=215)):**Bot 本身只是「人設 + 入口」,真正做事的是你選的智能體**,所以可以換模型。他示範選 Pi,模型選「智譜 5.4」(推定為智譜 GLM 系列某版本,影片畫面未清楚顯示,**未能核實**)。

**兩種來源**([5:30](https://youtu.be/CsyDVkVUp9E?t=320)):

- **主動找它**:直接在 Bot 對話裡叫它看某專案最近的 diff;專案在 Orca 裡就直接搜,沒有就反問在哪。
- **被動通知**:別處(GitHub、Slack、Linear)交辦給它的,也算它的職責。

影片畫面截圖([4:14](https://youtu.be/CsyDVkVUp9E?t=244))顯示安裝清單有「已安裝 25 個」「可安裝 20 個」智能體,含 Claude、Codex、GitHub Copilot、Hermes、Trae、Aider、Goose 等。

## 五、讀 repo 核實(stablyai/orca,main 分支 2026-11-30)

| 影片說法 | repo 實際 | 結果 |
|---|---|---|
| 在 GitHub 提及 Bot,任務進入 Bot 對話 | 契約寫死提及格式:`@orca-bots <bot 名> …`(`src/shared/connector-bot-github-contract.ts`) | ✅ |
| 連接器支援 GitHub,對飛書、微信支援弱 | `src/shared/` 只有 `connector-bot-github`、`-slack`、`-linear` 三份契約,**沒有飛書或微信** | ✅(而且比「弱」更直接:沒有) |
| 用自己電腦與自己的智能體 | README:「runs on your own Claude Code or Codex」 | ✅ |
| 有「灵魂」與「記憶」兩頁 | README:Bot 的靈魂與記憶是純 Markdown 檔 **`SOUL.md`、`MEMORY.md`**,可讀可改 | ✅ |
| 記憶是 Bot 自己概括做過的事 | 記憶索引有 **200 行上限**(`BOT_MEMORY_INDEX_LINE_CAP = 200`),超過又無法縮短時整理會失敗 | ✅ 機制存在;「由它自己概括」的細節**未逐行核對** |
| 靈魂「是它自己總結的」 | `SOUL.md` 建立時是一行起始句,**由主人替換**;「第一段描述這個 Bot」 | ⚠️ 影片這句語意不清,與 repo 的設計不完全一致 |
| 有 PR 評審模板 | 內建模板庫,例:Pull request review、Bug investigation、Dependency updates、Security check、On-call handoff、Daily standup notes、Email digest、Meeting prep 等(`src/shared/bots/bot-template-catalog/`) | ✅ |
| 需要你處理的事會標出來 | UI 有「Needs you」計數(repo 對應 `bots.list` 的 Needs you 數) | ✅ |
| 每天定時匯報 | README:Bot 可排程(例:每個工作日 9 點),也可由 PR 開啟、檢查失敗、webhook 觸發 | ✅ 排程確實支援;影片的「18:00 匯報」是提示詞寫的行為 |

repo 另有影片沒提到的:Slack 與 Linear 連接器、Bot 可在手機上用、可分享 Bot(帶 SOUL.md 的連結)、授權(access grant)機制。

## 六、核心:到底建幾個 Bot(影片 7:32–12:05)

作者的方法是**三步**([7:45](https://youtu.be/CsyDVkVUp9E?t=455)):

1. **列出你每週的事**(他以程式設計師為例,列出 12 件;影片只明確念出:修 bug、寫單元測試、review PR、跟產品對需求、調研技術方案、調研最新框架,另有看群訊息、寫週報、架構決策、面談之類,字幕不清)。
2. **分成「可交給 AI」與「必須自己做」**:跟產品經理對需求(要跟人溝通)、架構決策、面談,必須自己做;跟程式碼、專案、外界資訊有關的可以交給 AI。
3. **在可交給 AI 的事裡,再分成兩類**([8:43](https://youtu.be/CsyDVkVUp9E?t=513)):
   - **全自動**:寫單元測試、看群訊息、調研技術方案。你只看結果,不參與過程。
   - **AI 做,但要你審**:修 bug 工單、提 PR、寫週報。作者提醒:週報若寫得越來越符合要求,可以升級成全自動。

```mermaid
flowchart TD
    A["列出每週 12 件事"] --> B{"能交給 AI 嗎"}
    B -->|"不能:對需求、架構決策、面談"| C["你自己做,不建 Bot"]
    B -->|"能"| D{"需要你審嗎"}
    D -->|"不用:寫單元測試、看群訊息、調研"| E["全自動,只收結果"]
    D -->|"要:修 bug 工單、提 PR、寫週報"| F["AI 做完,彈出請你審批"]
    E --> G["依職責分 Bot"]
    F --> G
    G --> H["研發助理:所有跟研發有關的事"]
    G --> I["秘書:收訊息、整理紀要、寫週報"]
    G --> J["參謀:調研網上資料"]
```

**分出三個 Bot**([10:32](https://youtu.be/CsyDVkVUp9E?t=622)):

| Bot | 職責 | 需要你審的 |
|---|---|---|
| 研發助理 | 跟研發有關的所有事 | 修 bug 工單、review PR |
| 秘書 | 接收訊息、整理紀要、寫週報 | 視週報品質而定 |
| 參謀 | 專門調研網上資料 | — |

剩下的事是你自己的,你**只要看三份匯報**。審批點要寫進 Bot 的提示詞,Orca 才會在那些環節彈出「需要你審核」。

**為什麼不一個 Bot 包辦**([11:01](https://youtu.be/CsyDVkVUp9E?t=651)):作者描述一個演變過程。一開始把什麼都交給一個 AI,後來發現一下修 bug、一下看群訊息、一下寫週報,上下文會混亂;上下文有長度限制,壓縮時可能把「要盯住的 bug」壓掉,顧此失彼。所以第二階段先歸類、再建多個 Bot。

**不是死規則**:不需要調研就拿掉參謀,不需要秘書就拿掉秘書,只留研發助理,「根據你的場景去切分」。

## 七、靈魂、記憶與群組(影片 12:45–13:55)

- **靈魂(Soul)**:Bot 是誰、負責什麼,就是建立時寫的那段提示詞。
- **記憶(Memory)**:Bot 做過什麼的概括。**工作越相近,記憶越有用;每件事都不同,記憶就亂**,這是作者支持「按職責分 Bot」的第二個理由。
- **群組**:可以把研發助理、產品經理等拉進一個群,用 `@` 溝通。作者的判準:**這些角色之間對某件事有聯繫**才建群。

## 八、我的判斷與提醒

1. **分類流程值得抄,數量沒有標準答案。** 「先列事、再分 AI 全包 / AI 做你審 / 你做」跟 Bot 工具無關,放到任何多 Agent 配置都成立,可對照 [[deepseek-super-agent-router-walker-xuanyuan]] 的「瓶頸是人的注意力」。
2. **「切分」的兩個理由有實證基礎。** 記憶有 200 行上限,超過就要整理,所以記憶性質越雜越容易被擠掉。但「壓縮時把要盯的事壓掉」是作者的經驗之談,**影片沒給對照實驗**,屬經驗說法。
3. **權限預設很寬,這點影片沒提。** 影片畫面顯示新智能體預設權限是「完全訪問」,Claude 條目的命令帶 `--dangerously-skip-permissions`,Codex 帶 `--dangerously-bypass-approvals-and-sandbox`([4:30](https://youtu.be/CsyDVkVUp9E?t=260) 截圖)。Bot 24 小時在你的本機跑,又能被 GitHub 留言觸發,建議:
   - 先在測試 repo 試;
   - 把「要審批」寫進靈魂,並實測它真的會停下來;
   - 搭配專用 GitHub 帳號與預設觀察模式的做法,見 [[deepseek-super-agent-router-walker-xuanyuan]] §6。
4. **作者自承很初級**([13:56](https://youtu.be/CsyDVkVUp9E?t=826)):「最卡的就是要建什麼樣的 Bot」,要依每個人的場景自己切。

## 九、應用案例

- **獨立開發者(一個人)**:只建一個「研發助理」,接 GitHub,規則是「PR 合併要我審批、其他自己做」,每天 18:00 收一份日報。等到需要定期整理資訊再加秘書。
- **前後端兩人小組**:各建一個研發助理(各自接自己的 repo 與審批規則),需要協作時拉進同一個群,而不是共用一個 Bot,避免兩個人的偏好混進同一份 `MEMORY.md`。
- **想盯競品與新框架的人**:建「參謀」,每週一排程跑調研,只回報結論連結;因為不改程式碼,可設成全自動。
- **寫週報**:先讓秘書寫、你審 4 週;若幾乎不改,再改成全自動,這正是影片提的升級路徑。

## 十、字幕還原(推定,未確認)

| 字幕寫法 | 推定 | 依據 |
|---|---|---|
| 奥卡、AUCO、OCO | Orca | 影片標題與畫面 |
| GlockBot、CloudDuelet、DOS | Grok Bot、Claude Duet、Dots | 說明欄標題與 WebSearch |
| one p、OMP | OMP | [[herdr-terminal-runtime-agent-to-agent]] 註記同一頻道另一支影片中「1P / YMP / Omp」皆為 OMP;本片未截圖確認 |
| 派 | Pi(智能體) | 畫面「代理」清單與語意,推定 |
| 質譜 / 智谱的 5.4 | 智譜某模型版本 | 畫面未顯示,**未能核實** |
| 面堂 | 面談或面試 | 字幕不清,推定 |

## 十一、補充(2026-12-06):三少科技的「無人值守夜班」實測

> 影片:三少科技〈[Orca bot 完整上手教程,全程实操!保姆级新手教程](https://www.youtube.com/watch?v=wqBD2nnevPM)〉(2026-11-30,約 21 分 4 秒)。
> ⚠️ 該片 YouTube 字幕被 429 擋掉,**逐字稿以 CPU 版 Whisper(`large-v3-turbo`)轉錄,非官方字幕**;模型名、設定畫面已用截圖校正。說明欄含多個 AI 訂閱與 API 中轉站連結(屬頻道自家推廣),**本筆記不採用、不推薦**。

**和上面 AI随风那支的差別**:AI随风講「該建幾個 Bot、怎麼分類」;這支把三個 Bot(開發、審查、總管)拉進群組,**實際排了一次凌晨的夜班**,第二天驗收,並誠實記下踩坑。單一專案、5 個明確的 GitHub issue(3 個 bug、2 個新功能)、小型網頁記帳本,**樣本只有一次**。

### 一、架構與設定([1:05](https://www.youtube.com/watch?v=wqBD2nnevPM&t=55s))

| Bot | 模板 / 模型(畫面確認) | 職責 |
|---|---|---|
| 開發 | Bug 調查模板;Codex `GPT-6.2-Sol`、XHigh | 查原因 → 你同意才動手 → 開獨立工作者改 → 提 PR |
| 審查 | PR 評審模板;Codex `GPT-6.2-Astra` | 審 PR,打回或放行;刻意換模型避免「自己審自己」盲區 |
| 總管 | 空白建立 | **只派活與回報**,不寫碼、不合併 PR |

- 權限三個全開「完全訪問」([3:28](https://www.youtube.com/watch?v=wqBD2nnevPM&t=198s)),理由是夜班沒人點批准。這與本篇 §八第 3 點相同:**預設就很寬,作者自己也建議只在獨立專案這樣開**,有讀信件或別人能找 Bot 說話的,改回「請求批准」([18:52](https://www.youtube.com/watch?v=wqBD2nnevPM&t=1122s))。
- 審查原想用 Google 的 Antigravity CLI,沒裝好、也沒登入,**建群組時會報 `Orca can't run this agent in a chat here`**,換成 Codex 才成功([8:27](https://www.youtube.com/watch?v=wqBD2nnevPM&t=497s))。

### 二、三個最容易踩的坑(影片親身遇到)

1. **總管沒被要求「用 @名字點名」,就自己開工作者把碼寫了**,另外兩個 Bot 乾等([7:30](https://www.youtube.com/watch?v=wqBD2nnevPM&t=440s))。職責描述一定要寫「派活時在回覆裡 @ 對象」。
2. **群組輸入框的「回覆對象」要手動選總管,而且你自己別打 @**:你一打 `@開發`,開發就被直接喚醒、越級,總管被架空([8:27](https://www.youtube.com/watch?v=wqBD2nnevPM&t=497s))。
3. **電腦休眠設定要選「開啟」而不是「代理」**:「代理」只在 Bot 正在工作時才擋休眠,但夜班開工前沒人在工作,電腦可能前半夜就睡了([10:03](https://www.youtube.com/watch?v=wqBD2nnevPM&t=593s))。

### 三、夜班結果(凌晨 1:30–2:19,共 49 分鐘,[11:26](https://www.youtube.com/watch?v=wqBD2nnevPM&t=676s))

總管的夜班指令([10:31](https://www.youtube.com/watch?v=wqBD2nnevPM&t=621s)):1:30 開工,依序做 issue 3–5,一次一個,審查過了就派下一個、不等人合併;每天 7:45 發晨報。畫面中總管自己把規則寫得更嚴:**每次只點名一位、返工最多兩次、不開工作者、不擅自合併**([11:20](https://www.youtube.com/watch?v=wqBD2nnevPM&t=670s))。

| PR | 內容 | 審查 |
|---|---|---|
| 8 | 網頁刷新後記錄就消失 | 打回 1 次後通過 |
| 9 | 按類別統計花費 | 一次放行 |
| 10 | 每筆帳單加刪除鈕 | 打回 **2 次**:①與 PR 8 並用可能誤刪、localStorage 讀取失敗時刪除鈕悄悄失效;②雙分頁交叉刪除會刪錯 |

審查打回的理由,作者說「換我自己手動審大概想不到多分頁這個極端情況」([12:55](https://www.youtube.com/watch?v=wqBD2nnevPM&t=765s));這是作者的主觀感受,**不是對照實驗**。

### 四、隔天驗收:測試全過,仍然有問題

- 手動合併 PR 8 後,PR 9 因三個 PR 改同一批檔案而**衝突**;同步到最新 main 後,審查又抓出**精度問題**(兩類各記 0.5 分,四捨五入後小計各 1 分、總計只有 1 分),連續返工到「兩次」上限,總管**照規則停下來找人**([14:24](https://www.youtube.com/watch?v=wqBD2nnevPM&t=854s))。作者出手定方向:**金額底層改成以「分」為單位的整數**,審查隨後通過 24 項測試與 2,550 個精度用例([14:36](https://www.youtube.com/watch?v=wqBD2nnevPM&t=866s))。
- PR 10 與最新 main 同步後,總管說可以合,但**同步後的新提交審查根本還沒看過**;要求再審,又抓出兩個 bug(舊記錄編號重複導致刪不掉、雙頁交替刪除後重開網頁記錄「詐屍」),([15:07](https://www.youtube.com/watch?v=wqBD2nnevPM&t=897s))。
- 全部合併、5 個 issue 自動關閉後,作者**自己打開網頁**才發現:**刷新按鈕被擠成直排、撐破卡片**([16:20](https://www.youtube.com/watch?v=wqBD2nnevPM&t=970s))。35 項測試連跨分頁 bug 都抓到,卻沒人發現按鈕歪了,原因是**作者第一天自己立的規則「測試只用 Node 跑、不要開瀏覽器」**([4:15](https://www.youtube.com/watch?v=wqBD2nnevPM&t=245s)),Bot 全程只在程式層面盲測。

### 五、用量與額度([17:17](https://www.youtube.com/watch?v=wqBD2nnevPM&t=1027s))

| 數字 | 作者說法 | 核實 |
|---|---|---|
| 夜班總量 | 約 2,800 萬 token,其中 **94% 命中快取**,實際輸出約 17 萬 | ❓ 作者查 Codex 日誌,畫面未顯示出處,**未能核實**;「94%」指快取命中,不是省下的比例 |
| 先前建三個 Bot 加修兩個 bug | 約 400 萬 | ❓ 同上 |
| 巡視(預設開) | 工作日 8:00–20:00 每 4 小時醒一次,每次每個 Bot 約 14–21 萬 token;3 個 Bot 一天 4 次約 220 萬 | ✅ 設定畫面確有「巡視 4 小時」與「記憶維護」開關([17:55](https://www.youtube.com/watch?v=wqBD2nnevPM&t=1065s)),repo 搜尋 `patrol` 無對應字眼,**頻率只能以畫面為準**;220 萬與 14–21 萬×12 次的範圍(約 168–252 萬)**算術一致**,但單次用量是作者實測 |
| 記憶維護 | 每天凌晨 3 點後,一次約 2 萬 | ✅ repo(`src/shared/bots/bot-tidy-up.ts`):每晚 3 點後、預設開、每週選項;主機睡過了會在 3–8 點補跑到下一晚前;約 2 萬 token 是作者數字 |
| 「錯過排程 12 小時內醒來會補跑」 | 作者用命令列查設定 | ❓ **未能核實**:我只在 repo 找到記憶維護的補跑邏輯,自動化排程的 12 小時視窗沒查到 |

隔天 8:53 作者的 Codex 額度用完,三個 Bot 同時停擺,**儲值後**才合併最後的修按鈕 PR 11([17:55](https://www.youtube.com/watch?v=wqBD2nnevPM&t=1065s)附近)。

### 六、三條作者的鐵律與我的補充([20:25](https://www.youtube.com/watch?v=wqBD2nnevPM&t=1215s))

1. **測試全過 ≠ 真的能用**:UI 一定要自己打開看一遍。補充:這次漏掉是因為**自己下的「不開瀏覽器」規則**,不是 Bot 能力問題;要審 UI 就得給審查 Bot 瀏覽器或截圖能力。
2. **合併前確認審查看的是最新提交**:這次兩度出現「同步 main 後的新提交沒人審」。補充:規則可寫進總管提示詞:「任何新提交都要重新點名審查才算通過」。
3. **最後的合併永遠自己按**。

作者自己也承認的限制([20:01](https://www.youtube.com/watch?v=wqBD2nnevPM&t=1191s)):專案很小、需求明確;**幾十萬行的大專案或模糊需求能不能跑通沒測**,電腦必須整晚開著。

### 七、應用案例

- **個人專案想試「夜班」**:先用 3 個 issue、每次只派一個、返工上限 2,隔天早上只做驗收;不要第一次就掛一整週。
- **多分支同檔案**:作者的衝突不是 Bot 問題,是任務切得相互依賴。夜班指令改成「一個 PR 合併後才開下一個」,或把相依任務合成一個。
- **預算有限**:先關巡視(預設工作日每 4 小時一次,3 個 Bot 一天就約 220 萬 token),需要時手動叫醒。

### 八、字幕還原(Whisper 誤聽,依畫面)

| 轉錄寫法 | 校正為 | 依據 |
|---|---|---|
| Oka、奥卡、Orca | **Orca** | 畫面、說明欄標題 |
| Grogbot、Glockbot | **Grok Bot** | 與上一支同頻道說法;本片畫面未直接顯示 |
| GPT6.2Soul / Astra | **GPT-6.2-Sol / GPT-6.2-Astra** | 畫面截圖([3:26](https://www.youtube.com/watch?v=wqBD2nnevPM&t=196s)、[6:14](https://www.youtube.com/watch?v=wqBD2nnevPM&t=364s)) |
| 反攻、漏的跑 | 返工、Node 跑 | 語意 |
| 夜半開工 | 夜班開工 | 語意 |

## 十二、增補:Orca 桌面端七個功能走一遍(YAHA學堂,2026-12-23)

來源:〈[Orca 完整教程：Claude Code + Codex 多 Agent 并行实战](https://www.youtube.com/watch?v=27h5cTnSNi0)〉(2026-12-14,13 分 42 秒;無字幕,Whisper 轉錄;macOS、Orca 1.4.309)。說明欄無贊助或聯盟連結;示範倉庫 [shipwithclaude/bean-counter](https://github.com/shipwithclaude/bean-counter) 是故意埋三個 bug 的小網頁。

| 功能 | 做法與時間 |
|---|---|
| 權限 | 先看 Settings → Agents:有 Ask for approval、Approve for me、Full access。作者裝好時預設是 **Full access**,他改成 Approve for me([2:36](https://www.youtube.com/watch?v=27h5cTnSNi0&t=146s))。同頁看得到實際拼出的啟動參數 |
| Worktree | 一任務一分支一目錄;`orca.yaml` 的 `scripts.setup` 在建立時跑、`defaultTabs` 開分頁;`.worktreeinclude` 把 `.env` 之類被忽略的檔複製過去([4:52](https://www.youtube.com/watch?v=27h5cTnSNi0&t=282s)) |
| 信任提示 | repo 自帶的指令執行前會列出來要你確認([3:45](https://www.youtube.com/watch?v=27h5cTnSNi0&t=215s))。`orca.yaml` 是 repo 作者寫的、會在你機器上跑,陌生 repo 要先讀 |
| Design Mode | 內建瀏覽器點元素加註解,DOM、computed CSS、截圖一起送給 Agent([6:35](https://www.youtube.com/watch?v=27h5cTnSNi0&t=385s)) |
| Diff 批注 | 在 diff 行上留言再 send,和 code review 一樣;AI 生成 commit 訊息前要先 stage([7:06](https://www.youtube.com/watch?v=27h5cTnSNi0&t=416s)) |
| CLI | `orca status`;同一提示詞開兩個 worktree 讓 Claude 與 Codex 並跑(10 秒對 17 秒,單次小任務,不能當效能比較);`orca snapshot` 給頁面元素短編號供 Agent 點擊驗收([10:07](https://www.youtube.com/watch?v=27h5cTnSNi0&t=597s)) |
| Automations 與 Bots | 排程 prompt,可選每次開新 worktree,有「錯過補跑」寬限(影片設 12 小時)([11:05](https://www.youtube.com/watch?v=27h5cTnSNi0&t=655s));Bot 在本機常駐,不需另註冊帳號 |

其他:`⌘J` 切換、`⌘⇧J` 終端與聊天檢視互換、`⌘D` 分割、`⌘P` 搜檔;刪 worktree 前有未提交改動會先擋,確認不要才 force delete([12:28](https://www.youtube.com/watch?v=27h5cTnSNi0&t=738s))。

**核實**(clone `main`,2026-12-22 的 `772cdaac`,只讀):`orca.yaml` / `.worktreeinclude`(`docs/site/content/docs/model/orca-yaml.mdx`)、Design Mode 帶 DOM、CSS、截圖、Automations 的 missed-run grace、MIT 授權皆**已核實**;示範倉庫的 `orca.yaml` 與影片一致,其中 `npm test || true` 讓測試失敗不擋建立。文件另寫 `.worktreeinclude` 只複製**已被 gitignore** 的字面路徑,不支援萬用字元。影片的「18.1 萬星」未能核實歷史值(2026-12-23 查得約 20.6 萬)。CPU 佔用、整合功能(Slack、Linear、SSH、手機、Orchestration)影片未展開。

**應用案例**:改前端時先建 worktree,`.worktreeinclude` 寫 `.env`;按鈕太淡就用 Design Mode 點它直接講要求,邏輯問題在 diff 行上留註解;只跑一個 Agent、串行做事的人,用原本的終端機就夠(作者自己的結論,[13:21](https://www.youtube.com/watch?v=27h5cTnSNi0&t=791s))。

---

## 相關筆記

- [[ai-orchestrators-32-tools-seven-dimensions]] — 32 款編排器七個維度比較,Orca 在其中
- [[deepseek-super-agent-router-walker-xuanyuan]] — 同一頻道實測:Agent 要用專用帳號、觀察模式、注意力是瓶頸
- [[herdr-terminal-runtime-agent-to-agent]] — 同一頻道的另一款編排工具:讓 Agent 互相指揮
- [[hermes-main-agent-orchestration]] — 用主 Agent 當調度者的另一種分工
- [[superpowers-vs-matt-skills-strong-model]] — 同一頻道:精簡 Skills 的取捨
- [[eight-multi-agent-orchestration-patterns-orca-flow-stage]] — 在 Orca 裡實作串行、並行、主管、黑板
- [[sleepytoken-overnight-quota-burner-yaha]] — 無人值守夜跑的另一種做法與權限邊界

## 來源

- [三少科技〈Orca bot 完整上手教程,全程实操!保姆级新手教程〉](https://www.youtube.com/watch?v=wqBD2nnevPM)(2026-11-30,§十一;Whisper 轉錄,非官方字幕)
- Orca repo `src/shared/bots/bot-tidy-up.ts`(記憶維護:每晚 3 點後、補跑視窗 3–8 點;經 GitHub code search 讀取,**未 clone 全 repo**)
- [AI随风〈Grok Bot、Claude Duet 用不了?Orca 免费上手 AI 员工Bot〉](https://youtu.be/CsyDVkVUp9E)(2026-11-25)
- [stablyai/orca](https://github.com/stablyai/orca) —— 已 clone 核實:`README.md`、`src/shared/connector-bot-github-contract.ts`、`src/shared/bot-soul.ts`、`src/shared/bot-memory-lines.ts`、`src/shared/bots/bot-template-catalog/`
- [Orca 官網](https://orca.dev)、[Orca Bots](https://orca.dev/bots)(影片畫面;官方文件頁本次**未讀**)
- Claude Duet、Grok Bot、Dots 的發表日期:WebSearch 彙整,含 [Fortune](https://www.fortune.com/2026/10/23/anthropic-joins-meta-and-openais-personal-ai-assistant-race-with-duet/) 與 [9to5Mac](https://9to5mac.com/2026/10/21/anthropic-takes-on-chatgpt-dots-and-meta-muse-with-claude-duet/),**二手報導,未核對官方頁**
- YAHA學堂〈Orca 完整教程〉(§十二,Whisper 轉錄):https://www.youtube.com/watch?v=27h5cTnSNi0
