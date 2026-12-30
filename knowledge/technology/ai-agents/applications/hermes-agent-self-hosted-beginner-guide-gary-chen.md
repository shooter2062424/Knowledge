# 自架 Hermes Agent 新手教學:VPS 部署、接模型、記憶與 Skills、排程、Kanban 與 /goal(Gary Chen)

> 影片:[你還是會需要一支 Hermes Agent](https://youtu.be/YoQtlLDjk0I)|頻道:Gary Chen|2026-12-03|33:01(官方 zh-TW 字幕,帶時間)
>
> ⚠️ **本片由 Hostinger 贊助**(說明欄附折扣碼與連結),部署示範用的是 Hostinger VPS;作者也導流自家 Skool 付費社群。**本筆記不轉述付費內容,也不推薦特定主機商**。
> ⚠️ 核實:`git clone --depth 1` NousResearch/hermes-agent(`ded88261`,v0.23.6 發行於 2026-12-02)讀原始碼;**官網與 Hostinger 的安裝畫面我沒操作**,UI 操作步驟屬作者示範,標未能核實。

## 一句話

> 開箱即用的雲端 agent(Grok Bot、Muse、Dots)主機與資料都在廠商手上;**自架 Hermes 換來的是「資料、模型、環境都自己掌控」**,代價是第一天比 Claude Code 難用,要像帶新人一樣一週一週磨([1:54 起](https://youtu.be/YoQtlLDjk0I?t=104)、[30:07 起](https://youtu.be/YoQtlLDjk0I?t=1797))。

```mermaid
flowchart TD
    H["住的地方<br/>24 小時不關機、與私人檔案隔開"] --> M["配大腦<br/>ChatGPT 訂閱或 OpenRouter"]
    M --> G["接通訊<br/>Telegram 經 Gateway"]
    G --> K["記憶與 Skills<br/>USER.md 與 MEMORY.md、自動整理"]
    K --> C["排程 Cron<br/>每天自己上班"]
    C --> A["分工<br/>子代理、Bot、Kanban、斜線 goal"]
    A --> U["可控性延伸<br/>無審查模型、GitHub 管理個人資產"]
```

## 0. 核實總表

| 影片說法 | 判定 | 依據(repo `ded88261`) |
|---|---|---|
| Hermes 是 Nous Research 開發的開源 agent、免費 | ✅ | MIT 授權;GitHub 約 26.9 萬星,最新 v0.23.6(2026-12-02) |
| 約每 10 輪對話在背景整理記憶,寫入 USER.md 與 MEMORY.md | ✅ | `agent/agent_init.py`:`_memory_nudge_interval` 預設 10,設定項 `nudge_interval`;MEMORY.md 與 USER.md 是持久記憶檔 |
| 兩個檔案**故意設字數上限**,寫滿就得自己刪舊的 | ✅ | 預設 `memory_char_limit` 2200、`user_char_limit` 1375(皆為**字元**,可設定) |
| 解決複雜任務後自動存成 Skill、壞了會自己修 | ✅ | `skills.creation_nudge_interval` 預設 10;背景有審查 agent 可 patch/consolidate skill |
| 定期清理太久沒用的舊 Skill | ✅ | `agent/curator.py`:預設閒置 14 天標為 stale、30 天**封存(只封存不刪除、可復原)**;釘選的不動;策展預設週期 7 天 |
| 出廠內建「九十幾個」官方維護 Skills(含 Apple 備忘錄、Obsidian) | ⚠️ **口徑不同** | repo 內 `skills/` 目錄有 **44** 個 SKILL.md(含 apple-notes、obsidian、google-workspace),另有 `optional-skills/` 141 個,合計 185。「九十幾個」我對不到,可能是安裝後的實際啟用數或版本差異 |
| 子代理、Profile/Bot、Kanban 三種分工 | ✅ | `hermes_cli/kanban*.py` 一整組模組;子代理與 Bot 在 README 有說明 |
| 斜線 `/goal`:背景檢查目標達成與否、一輪輪往下推 | ✅ | `hermes_cli/goals.py`:「Persistent session goals — the Ralph loop」,每輪由**輔助模型當評審**判斷是否達成,**評審失敗時預設繼續(fail-open),輪數預算是最後防線** |
| 通訊軟體:Telegram、Discord、Slack、LINE | ⚠️ 部分 | README 列 Telegram、Discord、Slack、WhatsApp、Signal、CLI;**LINE 我在 README 沒看到**,影片說可接,未能核實 |
| 「Claude 訂閱目前沒辦法直接用訂閱額度」 | ❓ 未能核實 | 政策常變,以 Anthropic 當下說法為準 |
| Hugging Face 資安事件:兩家商業模型誤擋、改用開源 GLM;David Sacks 說開源模型修了 15 個嚴重漏洞 | ❓ 未能核實 | 影片轉述,我沒查原始報導。庫內另有 RSI 筆記記載 Hugging Face 事件的不同說法,見相關筆記 |
| Venice AI 不留存資料、免實名;GLM 5.3 Flash、DeepSeek 4.1 Flash 為 uncensored | ❓ 未能核實 | 我沒開 Venice 官網;「不留存」是廠商自述 |

## 1. 先弄懂零件([2:35 起](https://youtu.be/YoQtlLDjk0I?t=145))

Hermes 本身**沒有大腦**,真正思考的是背後接的 GPT、Claude 或 Gemini,Hermes 是包在外面的 **harness**([2:35 起](https://youtu.be/YoQtlLDjk0I?t=145)–[2:47 起](https://youtu.be/YoQtlLDjk0I?t=157));**Gateway** 是總機,不管從 Telegram、Discord 或網頁找它,背後都是同一個 Hermes([2:49 起](https://youtu.be/YoQtlLDjk0I?t=159))。其餘零件:Tools、記憶與 Skills(筆記本與工作手冊)、MCP/plugins(轉接頭)、排程(給自己的提醒)([3:19 起](https://youtu.be/YoQtlLDjk0I?t=189))。

## 2. 安裝與部署([3:42 起](https://youtu.be/YoQtlLDjk0I?t=212))

- **住處兩條件**:24 小時不關機,且與放私人檔案的主力電腦隔開,因為 Hermes 有權操作電腦內所有資料([3:43 起](https://youtu.be/YoQtlLDjk0I?t=213)–[4:00 起](https://youtu.be/YoQtlLDjk0I?t=230))。最主流做法是舊電腦或 Mac mini([4:10 起](https://youtu.be/YoQtlLDjk0I?t=240))。
- 桌面 App 一鍵安裝;舊電腦裝不了就叫 Claude 或 Codex 讀官網安裝頁幫你裝([4:16 起](https://youtu.be/YoQtlLDjk0I?t=246)–[4:33 起](https://youtu.be/YoQtlLDjk0I?t=263))。
- 防休眠:Mac mini 開「顯示器關閉時避免自動進入睡眠」與斷電自動開機;Apple 筆電用 Amphetamine;Windows 睡眠改永不、蓋上螢幕不動作([4:41 起](https://youtu.be/YoQtlLDjk0I?t=271)–[5:10 起](https://youtu.be/YoQtlLDjk0I?t=300))。
- **租 VPS**(每月幾百台幣):Hostinger 後台 Application catalog 搜 hermes、選 KVM 1 或 KVM 2、Deploy 後在 Docker Manager 看到 Running([5:24 起](https://youtu.be/YoQtlLDjk0I?t=314)–[6:46 起](https://youtu.be/YoQtlLDjk0I?t=396))。⚠️ 贊助內容,折扣碼與退款保證為商家條件,我未核對。
- 同一台 VPS 可順便放 OpenClaw、n8n 或自己的網站與資料庫([7:11 起](https://youtu.be/YoQtlLDjk0I?t=421))。

## 3. 模型與通訊([7:57 起](https://youtu.be/YoQtlLDjk0I?t=467))

- 作者建議:**接 ChatGPT 訂閱當主力**,成本是固定月費、不怕半夜跑出帳單([8:03 起](https://youtu.be/YoQtlLDjk0I?t=473)–[8:19 起](https://youtu.be/YoQtlLDjk0I?t=489));再接 **OpenRouter** 一把 key 換各家模型,需要好好聊天或寫文章時切 Gemini 或 Claude([8:54 起](https://youtu.be/YoQtlLDjk0I?t=524)–[9:13 起](https://youtu.be/YoQtlLDjk0I?t=543));有訂 Grok 可接,能讀 X 即時資訊([8:28 起](https://youtu.be/YoQtlLDjk0I?t=498))。
- **Telegram 串接**:控制台 Channels → Telegram → Create with QR → 手機掃碼建 bot → Save → 重啟 gateway,看到 Connected 即可([9:46 起](https://youtu.be/YoQtlLDjk0I?t=576)–[10:09 起](https://youtu.be/YoQtlLDjk0I?t=599));其他平台直接在 Telegram 叫 Hermes 幫你設([10:12 起](https://youtu.be/YoQtlLDjk0I?t=602)–[10:27 起](https://youtu.be/YoQtlLDjk0I?t=617))。

## 4. 記憶與 Skills([10:39 起](https://youtu.be/YoQtlLDjk0I?t=629))

- **傳統 agent 的毛病**:只會往記憶塞新東西,不回頭清理,越用越肥、燒 token、被舊雜訊干擾([11:02 起](https://youtu.be/YoQtlLDjk0I?t=652)–[11:16 起](https://youtu.be/YoQtlLDjk0I?t=666))。Hermes 的做法:每約十輪對話自動挑重點寫入 **USER.md(你是誰)** 與 **MEMORY.md(它的環境與踩坑)**,兩檔故意設上限,寫滿就得刪舊的,塞不下的歷史收進資料庫([11:30 起](https://youtu.be/YoQtlLDjk0I?t=680)–[12:00 起](https://youtu.be/YoQtlLDjk0I?t=710))。✅ 上表已核實預設是 10 輪、2,200 與 1,375 字元。
- **Skill 自己長、自己修、自己清**([12:03 起](https://youtu.be/YoQtlLDjk0I?t=713)–[12:30 起](https://youtu.be/YoQtlLDjk0I?t=740))✅。
- **作者的 Skill 習慣**([12:44 起](https://youtu.be/YoQtlLDjk0I?t=754)):不建議到處裝別人的 Skill,工作流多半不合你;改成**直接丟任務,在對話裡跑順,完成後請它存成 Skill,並要它把原文給你看、自己確認邏輯**([13:07 起](https://youtu.be/YoQtlLDjk0I?t=777)–[13:36 起](https://youtu.be/YoQtlLDjk0I?t=806))。只有要操作特定軟體或串外部服務才裝現成的,且**只裝官方或持續維護的**([13:38 起](https://youtu.be/YoQtlLDjk0I?t=808)–[13:48 起](https://youtu.be/YoQtlLDjk0I?t=818));沒用到的內建 Skill 先關掉,免得佔每次對話的 context([14:01 起](https://youtu.be/YoQtlLDjk0I?t=831))。第三方他常用兩個:Agent Reach(讓 VPS 能讀 Reddit、X 等被防火牆擋的站)與 Caveman([14:10 起](https://youtu.be/YoQtlLDjk0I?t=840)–[14:35 起](https://youtu.be/YoQtlLDjk0I?t=865));**裝前先讀原文確認沒有奇怪指令**([14:37 起](https://youtu.be/YoQtlLDjk0I?t=867))。
- **接 Google**:作者建議用 **gog CLI** 而不是原生 Google Workspace skill,因為能綁多個帳號(個人、工作、AI 專用)([15:20 起](https://youtu.be/YoQtlLDjk0I?t=910)–[15:37 起](https://youtu.be/YoQtlLDjk0I?t=927));**Google 憑證預設測試模式,滿 7 天授權就被踢**,要切成正式發布([15:46 起](https://youtu.be/YoQtlLDjk0I?t=936)–[15:54 起](https://youtu.be/YoQtlLDjk0I?t=944))。權限先小後大:先只讀信、看日曆、只開一個專屬雲端資料夾([16:31 起](https://youtu.be/YoQtlLDjk0I?t=981)–[16:44 起](https://youtu.be/YoQtlLDjk0I?t=994))。

## 5. 排程([16:49 起](https://youtu.be/YoQtlLDjk0I?t=999))

- 對它說「每天早上八點幫我做什麼」就會建好([17:03 起](https://youtu.be/YoQtlLDjk0I?t=1013)–[17:09 起](https://youtu.be/YoQtlLDjk0I?t=1019))。
- **好排程的判準**:別每天丟一堆沒篩選、跟你無關的資訊流;**注意力才是最稀缺的資源**,排程要真的把事情往前推或讓生活更輕鬆([17:11 起](https://youtu.be/YoQtlLDjk0I?t=1021)–[17:28 起](https://youtu.be/YoQtlLDjk0I?t=1038))。
- **作者的健康排程**:iPhone 用 Health Auto Export 定時把睡眠、心率、運動消耗匯出到 Google Drive;Hermes 每早讀資料並交叉比對 Google Calendar,告訴他今天適合什麼強度的訓練、排在哪個時段([18:04 起](https://youtu.be/YoQtlLDjk0I?t=1074)–[19:12 起](https://youtu.be/YoQtlLDjk0I?t=1142))。⚠️ 這是把個人健康資料經雲端資料夾餵給 AI 的做法,隱私面請自評;非醫療建議。
- **提醒**:排程越建越多會吃光主機資源或訂閱每小時額度,定期叫它復盤、砍掉沒用的([19:15 起](https://youtu.be/YoQtlLDjk0I?t=1145)–[19:36 起](https://youtu.be/YoQtlLDjk0I?t=1166))。

## 6. 多 Agent 分工([19:37 起](https://youtu.be/YoQtlLDjk0I?t=1167))

| 方式 | 本質 | 適用 | 時間 |
|---|---|---|---|
| 子代理 subagents | 主 Hermes 臨時叫出小弟平行跑,做完解散 | 最簡單最常用,例如旅行規劃同時開四個子代理查住宿、餐廳、一日遊、交通;可指定不同模型跑同一題比結果 | [19:50 起](https://youtu.be/YoQtlLDjk0I?t=1180)–[20:56 起](https://youtu.be/YoQtlLDjk0I?t=1246) |
| Profile/Bot | 常駐正職員工,有自己的記憶、技能、個性、模型 | 長期固定職責;大量讀資料的用便宜模型、最後決策用強模型 | [20:59 起](https://youtu.be/YoQtlLDjk0I?t=1249)–[21:14 起](https://youtu.be/YoQtlLDjk0I?t=1264) |
| Kanban 看板 | 大專案拆成有先後順序的任務卡自動推進 | 跨階段、步驟有依賴的專案 | [22:32 起](https://youtu.be/YoQtlLDjk0I?t=1342)–[23:12 起](https://youtu.be/YoQtlLDjk0I?t=1382) |

- **給 Bot 目標而不是雜事**:別只說「把發票記進表格」,要給「幫我提早財務自由、堵住不必要開銷」這種最終目標([21:14 起](https://youtu.be/YoQtlLDjk0I?t=1264)–[21:48 起](https://youtu.be/YoQtlLDjk0I?t=1298))。
- **作者自己很少用多 Bot**:Hermes 沒有自己的手機 App,每個新 Bot 在 Telegram 都要另申請 bot 帳號,不如 Grok Bot 直觀([21:50 起](https://youtu.be/YoQtlLDjk0I?t=1300)–[22:28 起](https://youtu.be/YoQtlLDjk0I?t=1338))。
- **Kanban 範例**:美金換台幣自動盯盤,一次丟三件事(最終目標、中間步驟、交付成品),看板拆成七張卡,研究卡先進 Done 再跑策略回測([23:15 起](https://youtu.be/YoQtlLDjk0I?t=1385)–[24:02 起](https://youtu.be/YoQtlLDjk0I?t=1432))。⚠️ 涉及匯率策略,屬作者示範,非投資建議。
- **斜線 /goal**:跑連續十幾小時的單一大任務,背後檢查機制不斷確認目標是否達成、測試是否通過([24:15 起](https://youtu.be/YoQtlLDjk0I?t=1445)–[24:34 起](https://youtu.be/YoQtlLDjk0I?t=1464))。✅ 原始碼確認機制是「輔助模型當評審 + 輪數預算」。**別直接丟「幫我做一個 App」**,先在一般對話把需求、限制、驗收標準盤清楚,再整理成完整 goal 提示詞([24:39 起](https://youtu.be/YoQtlLDjk0I?t=1469)–[24:56 起](https://youtu.be/YoQtlLDjk0I?t=1486))。

## 7. 無審查模型與可控性([24:59 起](https://youtu.be/YoQtlLDjk0I?t=1489))

- 作者的論點:模型也要自己可控,不因為不符合 OpenAI 或 Anthropic 規範就不能做([25:09 起](https://youtu.be/YoQtlLDjk0I?t=1499)–[25:19 起](https://youtu.be/YoQtlLDjk0I?t=1509))。舉 Hugging Face 事件:把攻擊 log 餵商業模型被誤擋,改用自架 GLM([25:31 起](https://youtu.be/YoQtlLDjk0I?t=1521)–[26:01 起](https://youtu.be/YoQtlLDjk0I?t=1551));⚠️ 我沒查原始報導(見上表)。
- 他列三種用途([26:16 起](https://youtu.be/YoQtlLDjk0I?t=1566)–[27:21 起](https://youtu.be/YoQtlLDjk0I?t=1631)):掃自己 vibe coding 網站的漏洞、遭遇異常時追查攻擊腳本、處理帶敏感字眼的正常業務(詐騙話術分類、刑事判例、藥理毒理)。
- **兩種接法**:雲端 VPS 用 Venice AI API([27:36 起](https://youtu.be/YoQtlLDjk0I?t=1646));本機大記憶體電腦叫 agent 檢查硬體後經 Ollama 或 LM Studio 下載([28:18 起](https://youtu.be/YoQtlLDjk0I?t=1688)–[28:45 起](https://youtu.be/YoQtlLDjk0I?t=1715))。8GB 的小 VPS 跑不動本地模型([28:22 起](https://youtu.be/YoQtlLDjk0I?t=1692))。
- **我的判斷**:這節是整支影片風險最高的部分。「無審查」不等於「合法授權」;用來測試**自己擁有的**網站與主機是正當用途,但同樣的工具也能被拿去做不該做的事。**只對自己有授權的系統做安全測試**,並注意第三方 API 的資料留存聲明是廠商自述。

## 8. 卡住怎麼辦、與使用心法([28:46 起](https://youtu.be/YoQtlLDjk0I?t=1716))

- **排查順序**:先看額度是否撞上限 → 網頁控制台 Restart Gateway → Docker Manager 重啟容器 → 都不行就用另一個 AI(Claude Code、Codex、Antigravity)經連接器進主機看日誌([28:55 起](https://youtu.be/YoQtlLDjk0I?t=1725)–[29:35 起](https://youtu.be/YoQtlLDjk0I?t=1765))。
- **心法**:別第一天就把它當魔法員工(掛十幾個用不到的工具、什麼都塞永久記憶、想到就開排程),不到三天就被通知轟炸、帳單亂噴、記憶塞滿雜訊([29:50 起](https://youtu.be/YoQtlLDjk0I?t=1780)–[30:07 起](https://youtu.be/YoQtlLDjk0I?t=1797));**一次只帶它跑順一件真實工作,穩定後再擴張**([30:31 起](https://youtu.be/YoQtlLDjk0I?t=1821)–[30:37 起](https://youtu.be/YoQtlLDjk0I?t=1827))。
- **起手練習**:設每天早上九點主動問三個問題(最重要的第一優先、手上待辦、哪件事最煩),它再挑出能接手的事並更新對你的記憶([30:48 起](https://youtu.be/YoQtlLDjk0I?t=1838)–[31:12 起](https://youtu.be/YoQtlLDjk0I?t=1862))。
- **選型**:要百分之百掌握就 Hermes;追求開箱即用與多 Bot 體驗選 Grok Bot;重度用 Instagram/Threads 選 Meta Muse;專心寫程式選 Codex 與 Claude Code([31:36 起](https://youtu.be/YoQtlLDjk0I?t=1886)–[31:55 起](https://youtu.be/YoQtlLDjk0I?t=1905))。
- **個人資產模組化**:用 GitHub 管理 Skill repo,其他 agent 定期拉取就能共用,「個人 context 與 AI 資產模組化,隨插隨拔,才不被模型商綁手綁腳」([32:07 起](https://youtu.be/YoQtlLDjk0I?t=1917)–[32:37 起](https://youtu.be/YoQtlLDjk0I?t=1947))。

## 9. 2026-12-30 增補:桌面改版、跨機群聊與官方手機 App(Gary Chen〈十分鐘帶你看完 Hermes Agent 大更新!〉)

> 影片:[十分鐘帶你看完 Hermes Agent 大更新!](https://youtu.be/DcoAgpOORBk)|頻道:Gary Chen|2026-12-30|12:28|字幕取自 YouTube(zh-TW,含時間)
> ⚠️ 影片贊助商為 Hostinger(說明欄附優惠碼與連結),本節不推薦任何主機方案。手機 App 的付費內購價格以 App Store 頁面為準。

### 9.1 影片說法與查證

| 影片說法 | 判定 | 依據 |
| --- | --- | --- |
| 桌面版左側欄改為 Chats、Agents、Connections、Hermes Market、Library、Routines、Inbox | ✅ 已核實 | 影片截圖(2:53 附近)與 `apps/desktop/src` 含 Hermes Market、Routines 字樣 |
| 多 Agent 集中管理,群聊(Group chats) | ✅ 已核實(程式碼) | `apps/desktop` 含 group chat 的測試與 `docs/canonical-groups.md` |
| 跨電腦、跨模型的群組聊天 | ⚠️ 部分核實 | 群聊程式碼已核實;跨機連線程式碼有 Tailscale 相關檔(`connection-config.ts`、`connection-registry.ts`),但未實際連線測試 |
| Routines 排程集中在同一頁、標出哪隻 Agent 在跑 | ✅ 已核實(截圖) | 影片截圖(2:53 附近)顯示 Routines 頁與「Paused」狀態 |
| 官方手機 App 上架 iOS、iPad、Android 免費下載 | ⚠️ 部分核實 | App Store 頁面:Hermes Agent by Nous Research,賣家 Nous Research Inc,免費(內購);**Google Play 未取得,Android 未能核實** |
| 手機 App 可用 Tailscale 連回自己的電腦,免費連自架伺服器 | ✅ 已核實(App Store 頁面) | App Store 頁面寫明 self-hosted 連線免費、Hermes Cloud 與 Nous Portal 用量需內購 |
| 手繪(Drawings)傳訊給 Agent | ❓ 未能核實 | 桌面源碼搜尋無此功能;手機端原始碼不在本 repo |
| 記憶與 Skill 的網狀圖 | ❓ 未能核實 | 同上 |
| 「Hermes 更新後 UI 與 Grok Bot、Muse 相近」的比較 | 觀點 | 影片作者判斷,未做比較測試 |

**版本號提醒**:本 repo 的 `pyproject.toml` 版本為 **1.0.6**(HEAD 2026-12-30),與前文「v0.23.6(2026-12-02)」不同。這裡只是讀到的數字,未追查版本規則的變化;使用時以 repo 的 release 為準。

### 9.2 截圖

![桌面版左側欄與 Routines 頁(影片 2:53 附近)](assets/hermes-agent-self-hosted-beginner-guide-gary-chen/hermes-desktop-nav-routines-2-53.jpg)

*影片截圖。左側欄依序為 Chats、Agents、Connections、Hermes Market、Library、Routines、Inbox;右側為一個暫停中的每日排程。*

![App Store 上的 Hermes Agent 頁面(影片 9:29 附近)](assets/hermes-agent-self-hosted-beginner-guide-gary-chen/hermes-mobile-app-store-9-29.jpg)

*影片截圖。iOS、iPad、Android 三個平台標示為免費;App Store 頁面確認賣家與內購項目。*

### 9.3 應用案例

- **電腦上的 Agent 也能從手機管理**:出門時用手機 App 看排程有沒有失敗、叫 Agent 追加任務。須先設定 Tailscale,否則手機連不回家裡的電腦。
- **排程清理**:把不再看的 Routines 暫停或刪除,避免它每天照跑、耗用 token。
- **敏感資料分工**:需要本地檔案的工作留在本機;寄信、收通知交給雲端的 Hermes。影片說明這種做法,實際行為未測。

## 我的判斷

| 觀點 | 說明 |
|---|---|
| 最有價值的是記憶設計 | 用字元上限逼它汰舊,這個思路與庫內省 token 的「別讓常駐內容變胖」一致;可借用到任何 agent 的記憶檔 |
| 「自己確認 Skill 原文」是好習慣 | 跟[[claude-skills-governance-man-group|Skill 治理]]同方向:自動產生的 Skill 要有人審 |
| 贊助與選型要拆開看 | 部署示範是廣告段;「24 小時 + 與主力電腦隔離」才是通則,舊電腦或 Mac mini 同樣成立 |
| 無審查模型要有授權前提 | 見第 7 節 |

## 應用案例

### 案例 1|把舊筆電變成 24 小時助理
- 用舊電腦裝桌面 App,設不休眠,接 Telegram;第一週只讓它做一件事,例如每早九點問你三個問題。

### 案例 2|每週一份「這週哪些排程沒用」復盤
- 每週請它列出所有排程的觸發次數與你實際回覆的比例,沒有人看的先砍,控制額度。

### 案例 3|旅行規劃用子代理
- 「同時開四個子代理查住宿、餐廳、一日遊、交通,最後由你匯整成三天行程」,速度比單線快;再指定 Claude 與 GPT 各跑一份比對。

### 案例 4|跨階段專案用 Kanban
- 一次講清最終目標、步驟、成品,例如「蒐集三家廠商報價、做比較表、寫給主管的一頁建議」,讓卡片依序推進。

## 相關筆記

- [[hermes-main-agent-orchestration]]:同一個 Hermes 的進階改造,做主 Agent 路由中樞
- [[meta-muse-beginner-guide-instagram-threads-gary-chen]]:同作者的 Muse 教學,影片中的選型對照
- [[always-on-agent-grok-bot-lee-robinson]]:Grok Bot 與全天候 agent 的另一個視角
- [[long-running-agents-goal-evaluation]]:`/goal` 這類長時間任務的目標評估
- [[claude-skills-governance-man-group]]:Skill 要審、要治理

## 來源

- 影片(§9 增補):[https://youtu.be/DcoAgpOORBk](https://youtu.be/DcoAgpOORBk)(Gary Chen,2026-12-30,zh-TW 字幕,含時間)
- App Store:[Hermes Agent by Nous Research](https://apps.apple.com/app/id6807440627)(賣家 Nous Research Inc,2026-12-30 讀取)
- Hermes 桌面原始碼:[NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent)(淺 clone `e5cdfcbf`,2026-12-30;讀 `apps/desktop/src` 的 Routines、Hermes Market、group chat 相關檔)
- 影片:[https://youtu.be/YoQtlLDjk0I](https://youtu.be/YoQtlLDjk0I)(Gary Chen,2026-12-03,官方 zh-TW 字幕;說明欄章節 0:00/3:42/7:57/10:39/16:49/24:59)
- [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent)(淺 clone `ded88261`,MIT;讀 `agent/agent_init.py`、`agent/curator.py`、`hermes_cli/goals.py`、`hermes_cli/kanban*.py`、`skills/` 與 `optional-skills/` 目錄、README)
- [Hermes Agent 官網](https://hermes-agent.nousresearch.com/)(影片所稱桌面 App 下載處;我未操作)
- 說明欄:Hostinger 贊助與折扣碼、Gary Chen Skool 社群(自我推廣)
