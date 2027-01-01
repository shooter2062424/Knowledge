# Google Antigravity 31 個斜線指令真機全測:對照官方清單,兩個踩坑 /effort 與 /automation

> 來源:YouTube 頻道 **YAHA學堂**〈[Google Antigravity 31 個斜線指令真機全測::plan :swarm :compact 這 2 個坑別踩！](https://www.youtube.com/watch?v=fwZzTbU34ik)〉
> 頻道:YAHA學堂(YAHA) ・ 上傳:2026-12-31 ・ 片長:27:40 ・ 整理日期:2027-01-01
> 逐字稿:**官方 zh-Hans 字幕,含時間**(原為簡體,已轉繁體)。時間標記皆取自字幕 `[m:ss]`,YouTube 連結的 `t` 為標記減 10 秒(最少 0)。
> 標題寫的是 `:plan :swarm :compact`(冒號),但**官方文件與影片字幕的指令前綴都是斜線 `/`**,本文一律寫 `/`。

## 重點整理

- **指令數量對得上**:影片說的 31 個內建指令,與官方 [斜線指令總表](https://antigravity.google/docs/slash-commands.md) 的 31 列完全相同(逐一比對名稱)。影片歸類「11 個僅終端、3 個不在終端、2 個付費」也與官方表相符。
- **影片的「兩個坑」是 `/effort` 與 `/automation`**,不是標題點名的 `:plan` `:swarm` `:compact`。影片開頭明說:「臨時會話中輸入 `/effort high` 會悄悄覆蓋您的全域預設模型」、「終端機中由於模糊匹配,輸入 `/automation` 會導致不相關的命令」([0:11](https://www.youtube.com/watch?v=fwZzTbU34ik&t=1)、[0:17](https://www.youtube.com/watch?v=fwZzTbU34ik&t=7))。
  - `/effort`:官方文件寫明「選定新等級後,CLI 會為當前會話切換,並**將你的選擇持久化為後續會話的預設值**」,與影片的警告一致(見下方「兩個踩坑」)。
  - `/automation`:官方總表與指令頁都寫「App、Web」,所以終端找不到該指令**與官方一致**;而終端的模糊匹配(fuzzy fallback)是 CLI 自 1.0.6 起就有的設計(CHANGELOG 有記載)。
- **影片的版本敘述已過時**:影片以終端 **1.6.4** 測試,但 CLI 倉庫的 CHANGELOG 最新已到 **1.6.7**。影片提到的 1.6.4 新功能(無腳本終端標題、隱藏無頭會話)在 1.6.4 條目中確實有記載;不過我 grep 1.6.5–1.6.7 後,**沒有看到改動 `/effort` 持久化或 `/automation` 模糊匹配的條目**。
- **指令名稱有四處寫錯或聽錯**(需修正):影片的 `/copybw` 官方是 `/copy btw`;`/voicedictate` 官方是 `/voice dictate`;`/generativeui` 官方是 `/generative_ui`;字幕的 `/AJYcustomizations`、終端畫面的 `/AGY自定義`,官方都是 `/agy-customizations`。
- **多數指令的「影片實測時間與數字」無法獨立重現**:我沒有在本機跑 Antigravity CLI 實測,所以影片的秒數(例如 `/plan` 的 36 秒、`/effort` 的畫面數字)一律標為**未能獨立重現**。

```mermaid
pie showData title "31 個內建斜線指令的可用平台(依官方表)"
    "只在 CLI 終端" : 11
    "不在 CLI(App 或 App/Web)" : 3
    "App、CLI、IDE 等共通" : 17
```

上圖的 17 個共通指令裡,包含兩個付費限定指令 `/teamwork` 與 `/boost`(官方表標 Paid plans only)。

## 指令總表

![影片 1:12 截圖:輸入 `/` 後的選單,字母排序,下方還有 82 項(含已安裝的外掛與技能)](assets/yaha-antigravity-slash-commands-31-tested-20261231/slash-menu-1m12s.png)

*影片 1:12 的截圖:輸入 `/` 後的選單。影片說明列表下方的 82 項混有已安裝的外掛與技能,官方總表則只列內建指令。*

判定欄的標準:**已核實(官方)** = 官方頁面的描述與影片相符;**已核實(官方+CHANGELOG)** = 兩者皆可查;**未能獨立重現** = 影片的實測結果我沒有跑;**需修正** = 影片的指令名稱與官方不符;**有出入** = 官方頁與 CHANGELOG 或影片說法互相矛盾。「官方?」欄全部為 ✔,因為 31 個指令都在官方總表中。

| 指令 | 官方? | 官方描述(摘要) | 影片的結果 | 判定 |
| :-- | :-- | :-- | :-- | :-- |
| `/plan` | ✔ | 探索程式碼、釐清需求,在編輯前草擬可審查的實施計畫 | 唯讀讀取佇列、設定與測試檔,[1:58] 稱耗時 36 秒,之後產出「工件」審查文件 | 已核實(官方);36 秒 未能獨立重現 |
| `/grill-me` | ✔ | 開工前一次問一題、每題附建議答案 | [2:43] 讀取五個檔案後逐題提問,[3:01] 多選題卡片 | **有出入**:官方頁寫「一次一題」;CHANGELOG 1.6.2 寫「改為分輪提問」 |
| `/goal` | ✔ | 不中途停下確認,直到目標被驗證完成 | [4:12] 說明目標模式無回合上限,要先定義驗收標準 | 已核實(官方) |
| `/swarm` | ✔ | 將任務分給具名代理與驗證者,透過共享公告板協作 | [4:32] 兩個唯讀審查員加協調員與監控員;[4:38] `Alt+S` 開公告板,[5:12] `Alt+X` 收起狀態列 | 已核實(官方 CLI 參考的按鍵);App/CLI/Web 全方案可用 |
| `/automation` | ✔(App、Web) | 設定定期背景任務,於 Automations 分頁管理 | [5:38] 終端沒有此指令,模糊匹配跳到 `/agy-customizations` | 已核實(官方:App、Web);模糊匹配見踩坑 2 |
| `/run-workflow` | ✔(App、CLI) | 撰寫並執行腳本,協調多代理的平行與串行階段 | [7:02] 寫腳本耗時 6.7 秒,跳出權限面板;[7:31] 兩個唯讀代理 10 秒回傳 JSON | 已核實(官方);時間 未能獨立重現 |
| `/browser` | ✔(App、CLI、IDE) | 把 UI 測試與截圖交給瀏覽器子代理 | [8:25] 終端 1.6.4 未出現遠端偵錯精靈,降級用 curl 並遇沙箱網路封鎖 | 官方寫 CLI 需 Chrome 144+,並在 60 秒內按 Allow(影片的 144 與 60 秒相符);**「未出現精靈」與官方描述有出入**,未能獨立重現 |
| `/schedule` | ✔(App、CLI、IDE) | 在同一對話中稍後喚醒代理,可一次或定期 | [9:10] 設 8 秒計時器後立即回到輸入列;[9:23] 8 秒後自動喚醒並回報 | 已核實(官方);秒數 未能獨立重現 |
| `/teamwork` | ✔(付費) | 為多日專案、遷移與研究組隊 | [9:45] 只講官方設計的兩階段與完整性模式,**影片未實跑** | 官方:付費限定;影片未實測 |
| `/boost` | ✔(付費) | 針對併發死結、深度靜態分析等難題的多代理深度推理 | [10:50] 在 pausehook 倉庫實跑,出現 DeepInvestigator 雙層監視器 | 官方:付費限定;行為 未能獨立重現 |
| `/btw` | ✔(App、CLI、IDE) | 在唯讀分支回答側邊問題,不打斷主對話 | [12:18] 卡片懸浮、預設埠 3456、Tab 展開 Esc 收起;[12:51] 影片稱 `/copybw` 複製 | `/btw` 已核實(官方);**`/copybw` 需修正**,官方是 `/copy btw` |
| `/voice` | ✔(CLI) | 語音模式或語音聽寫(官方寫 `/voice live`、`/voice dictate`) | [13:08] 進入即時語音、F6 靜音、Esc 掛斷;[13:44] 稱 `/voicedictate` 報麥克風被佔用 | **`/voicedictate` 需修正**(官方無此名);語音行為 未能獨立重現 |
| `/generative_ui` | ✔(App) | 在側邊欄或對話內產生互動式小工具、圖表 | [14:00] 桌面限定,終端輸入後顯示「未知指令」 | 已核實(官方 App only);影片寫 `/generativeui`,**名稱需修正** |
| `/antigravity-guide` | ✔(App、CLI) | 從官方文件回答設定與使用問題 | [15:14] 讀兩份本地離線文件,4 秒內上網驗證,24 秒回答 | 已核實(官方);秒數 未能獨立重現 |
| `/diff` | ✔(CLI) | 以互動檢視器顯示工作區變更、提交歷史與代理回合 | [15:44] 四個視圖、`f` 看完整檔、`n` 跳下一處、`c` 留註解 | 已核實(官方);按鍵 未核實 |
| `/compact` | ✔(App、CLI) | 把對話摘要成檢查點,釋放上下文空間 | [16:18] 空對話輸入會提示無可壓縮、零成本;[16:56] 影片稱橫幅數字 37.4K→39.7K 是粗估,詳細檢視 45.3K→39.7K | 「空對話提示」已核實(官方 `Nothing to compact yet.`);數字 未能獨立重現;「橫幅是粗估」官方未提,**未能核實** |
| `/context` | ✔(CLI) | 顯示上下文視窗使用量 | [17:32] 512k 網格與九類分項;38.1k 固定底盤不可壓縮 | 已核實(官方 CLI);數字 未能獨立重現 |
| `/resume` | ✔(CLI) | 找到並重新打開過去的對話 | [18:08] 終端/其他分頁、`title:` 篩選、`Ctrl+F` `F2` `F4` | 已核實(官方);快捷鍵 未核實 |
| `/agents` | ✔(CLI) | 切換自訂代理並監看背景子代理 | [18:51] 面板列出自訂代理儲存位置;按 `K` 終止子代理 | 已核實(官方);`K` 鍵 未核實 |
| `/learn` | ✔(App、CLI、IDE) | 把修正轉成規則或技能,經你核准的提案才寫入 | [19:36] 先讀修正與設定目錄,產出提案文件而非直接改檔 | 已核實(官方:「through a proposal you approve」) |
| `/agy-customizations` | ✔(App、CLI、IDE) | 載入規則、技能、外掛、Hook、MCP 的參考手冊 | [20:22] 影片字幕寫 `/AJYcustomizations` | 已核實(官方);**名稱聽錯需修正** |
| `/mcp-app-development` | ✔(App) | 載入 MCP App 開發指南 | [20:46] 終端沒有此指令,輸入即「未知指令」 | 已核實(官方 App only) |
| `/plugin` | ✔(App、CLI、IDE) | 管理外掛、瀏覽 Marketplace | [21:25] 全螢幕管理器,影片稱「176 個外掛」;[21:52] 啟用含 Hook 的外掛需按 `Y` | 已核實(官方);176 個數量 未能核實 |
| `/theme` | ✔(App、CLI) | 桌面建立主題外掛;CLI 切換或管理配色 | [22:09] 影片稱 CLI 有九種內建方案,可從 GitHub 匯入 | 已核實(官方);九種數量 未能核實 |
| `/permissions` | ✔(CLI) | 在互動面板管理代理的權限規則 | [23:00] 規則面板,`a` 新增、`e` 編輯、`d` 刪除 | 已核實(官方) |
| `/effort` | ✔(CLI) | 設定模型推理努力程度(低到最高) | [23:36] 滑桿;[23:54] 與 [24:03] 警告臨時會話會覆寫全域預設 | **已核實(官方)**:持久化為預設值;影片畫面中的 settings.json 模型欄位被改寫 **未能獨立重現**(見踩坑 1) |
| `/statusline` | ✔(CLI) | 開關狀態列或設定其腳本 | [24:20] 開關;[24:37] 腳本路徑可顯示分支與模型 | 已核實(官方) |
| `/title` | ✔(CLI) | 開關即時終端標題 | [24:42] 1.6.4 起不需腳本、可於 `/config` 設定 | 已核實(官方+CHANGELOG 1.6.4「Terminal Title」條目) |
| `/usage` | ✔(CLI、JetBrains 等 IDE) | 顯示模型配額使用量 | [25:07] 配額面板;[25:49] 之外可執行 `agy usage` | 已核實(官方;`agy usage` 子指令亦有記載) |
| `/credits` | ✔(CLI) | 顯示 AI 點數餘額與購買連結 | [25:49] 只涵蓋個人帳戶,企業預算另行管理 | 已核實(官方) |
| `/changelog` | ✔(CLI) | 開啟 CLI 版本說明 | [26:17] 影片稱約 4800 行、預設顯示 1.6.4 | 已核實(官方);**「預設顯示 1.6.4」已過時**(CHANGELOG 最新為 1.6.7);行數 未核實 |

**影片沒有列入表格、但提到的功能**:[26:58] 自訂技能 `release-check` 會自動變成 `/release-check`(官方:使用者、工作區與外掛技能會自動出現在 `/` 選單中);[27:18] 在技能檔頭加 `disable-slash-command: true` 可隱藏(官方頁有同樣的 frontmatter 範例);[27:36] 串接 `/plan /grill-me <task>`(官方:以空白或換行串接前導指令)。

### /compact 的數字(影片畫面)

![影片 16:40 截圖:/context 細帳顯示壓縮前 45.3k、壓縮後 39.7k,其中 38.1k 為固定底盤不可壓縮](assets/yaha-antigravity-slash-commands-31-tested-20261231/compact-context-numbers-16m40s.png)

*影片 16:40 的截圖:影片把 38.1k 固定底盤與可壓縮的 7.2k 聊天加工具輸出分開說明。官方範例的數字是 182.4k→31.2k,兩者規模不同,我未能獨立重現影片的數字。*

## 兩個踩坑

### 踩坑 1:`/effort` 在臨時會話中改寫全域預設

影片說法:[0:11] 「臨時會話中輸入 `/effort high` 會悄悄覆蓋您的全域預設模型」;[23:54] 「我們在臨時會話中輸入 `/effort` 投入了大量精力,後來才意識到它用該臨時會話的模型和設定覆蓋了全域預設配置」;[24:03] 「如果只想加快某個會話的速度而不更改全域預設設置,請不要在那裡輸入;在啟動時使用 `--effort` 標誌是最安全的方法」。

**官方原文**(摘自 [`/effort` 指令頁](https://antigravity.google/docs/cli/commands/effort.md)):

> When you select a new effort level, the CLI switches to that model variant for the current session and **persists your choice as the default for future sessions**.

互動介面的 Enter 鍵說明也寫:「Confirm the highlighted effort level and **save it as your default**.」而 `--effort` 旗標的官方說明是:

> Unlike the interactive `/effort <level>` command, the `--effort` flag **applies only to the current invocation and doesn't change the default saved in your settings**.

**判定**:影片的警告與官方文件一致,「持久化為預設」已核實。影片畫面中 `settings.json` 的 `model` 欄位從「Gemini 4 Neon (XHigh)」被改寫成「Gemini Helium (High)」的差異,官方文件寫的是「切換到該模型變體」與「保存為預設」,沒有明確寫到 `model` 欄位會被改寫,我**未能獨立重現**該畫面。

![影片 23:32 截圖:/effort high 後的 diff 顯示 settings.json 全域預設被改寫(未能獨立重現)](assets/yaha-antigravity-slash-commands-31-tested-20261231/effort-global-override-23m32s.png)

*影片 23:32 的截圖:`/effort high` 後的 diff 顯示 settings.json 全域預設被改寫。這是影片畫面,我未能獨立重現。*

**實務規則**:只想讓某一次執行快一點,用 `agy -p "..." --effort low` 或 `agy --effort low`(官方:只對本次有效、不改預設);要永久改,才用互動的 `/effort`。

### 踩坑 2:終端的 `/automation` 會被模糊匹配到不相關的指令

影片說法:[5:38] 「終端機中沒有 `/automation` 指令。當你輸入時,模糊匹配會自動高亮顯示 `/AGY自定義`,按下回車鍵會立即把你引向歧途」。影片的 frame 顯示「0 exact matches · fuzzy fallback」,並高亮 `/agy-customizations`。

**官方原文**(摘自 [`/automation` 指令頁](https://antigravity.google/docs/commands/automation.md) 與 [斜線指令總表](https://antigravity.google/docs/slash-commands.md)):

> `/automation` is available in Antigravity App (local automations) and Antigravity Web (cloud automations on Remote Agents).

總表的 Available on 欄也只寫 `App, Web`。另外,總表說明輸入 `/` 後「keep typing to filter it」,官方沒有警告模糊匹配的風險。

**判定**:「終端沒有 `/automation`」與官方完全一致,「模糊匹配會跳到別的指令」在 CHANGELOG 中是**刻意的功能**:1.0.6 條目寫「Added fuzzy and partial substring matching across slash commands. E.g. `/el` -> shows `/help` and `/model`」。我在 1.6.5–1.6.7 沒有看到改動模糊匹配的條目,所以這個坑在最新版仍在。

![終端輸入 /automation 後的模糊匹配畫面:「0 exact matches · fuzzy fallback」,並高亮 /agy-customizations(影片 5:34 截圖)](assets/yaha-antigravity-slash-commands-31-tested-20261231/automation-fuzzy-terminal-5m34s.png)

*影片 5:34 的截圖:終端找不到 `/automation`,模糊匹配把 `/agy-customizations` 當成唯一建議。*

**實務規則**:在終端看到建議時,按 Enter 前要確認高亮的是你要的指令;`/automation` 只能在 App 或 Web 用。

## 應用案例

1. **串接 `/plan` 與 `/grill-me` 做架構決策**:要為計費事件加上 webhook 重試佇列時,先輸入 `/plan /grill-me Design the webhook retry queue for billing events`。官方說明串接用空白分隔,代理會先讀取程式碼、逐題問你,最後整理成計畫,編輯前不會動原始碼(官方串接範例)。
2. **用 `/compact` 保留關鍵發現再接續工作**:做完 API 結構審查後,輸入 `/compact Keep the API schema findings, and now add integration tests for the handler.`。官方說明只有行首的 `/compact` 會觸發壓縮,並以你的訊息引導摘要。
3. **Swarm 並行審查**:影片的 `/swarm` 例子是「把 `src/queue.js` 與 `src/server.js` 各交給一個唯讀審查員」。官方 CLI 參考給的按鍵是 `Alt+S` 開公告板、`Alt+X` 收起;影片的實測結果(兩個審查員、一個監控員、公告板上列出的問題)我未能獨立重現。

![影片 4:36 截圖:/swarm 把主對話變成協調器,拆出 queue-auditor 與 server-auditor 兩個唯讀審查員,狀態列顯示 Alt+S 公告板(影片截圖,未能獨立重現)](assets/yaha-antigravity-slash-commands-31-tested-20261231/swarm-board-4m36s.png)

*影片 4:36 的截圖:`/swarm` 拆出的兩個唯讀審查員與公告板入口。這是影片畫面,我未能獨立重現。*
4. **定時任務要先試跑**:`/automation` 建立後預設是 **Paused**,無人值守時未預先允許的命令會被自動拒絕。官方建議先做一次測試執行來記錄權限,再到 Automations 分頁開啟並按 Run Now。
5. **需要在某個時間點再回來時用 `/schedule`**:[9:10] 影片的例子是 8 秒計時器;官方範例是 `/schedule "0 9 * * 1-5" Run git fetch, prune stale local branches...`,與「同一對話中稍後喚醒」相符。要跨重開機保留的任務要改用 `/automation`。
6. **檢查 `/effort` 的影響範圍再動手**:要在某個臨時會話加快,用 `agy --effort low` 啟動;只有確定要改預設時,才在互動中執行 `/effort`。

## 附錄:查證紀錄

**主要來源讀取方式**:
- [slash-commands.md](https://antigravity.google/docs/slash-commands.md)(官方總表原始 Markdown):**全文讀取**,是 31 列比對的依據。
- [cli/commands/effort.md](https://antigravity.google/docs/cli/commands/effort.md):**全文讀取**。
- [commands/automation.md](https://antigravity.google/docs/commands/automation.md)、[commands/compact.md](https://antigravity.google/docs/commands/compact.md):以 Markdown 讀取,關鍵段落以 grep 核對(非逐字全讀)。
- [cli/reference.md](https://antigravity.google/docs/cli/reference.md):以 grep 讀取 `/plan`、`/swarm`、`/compact`、`/effort`、`/btw`、`--effort` 等列。**原始頁未列出 `/automation`、`/run-workflow`、`/generative_ui`、`/mcp-app-development`**;摘要工具曾把它們標成「App only」,那是摘要錯誤,不採信。
- [commands/grill-me.md](https://antigravity.google/docs/commands/grill-me.md)、[commands/browser.md](https://antigravity.google/docs/commands/browser.md):以 grep 讀取。
- [slash-commands 網頁版](https://antigravity.google/docs/slash-commands/)、[docs 首頁](https://antigravity.google/docs):只用 WebFetch 摘要;摘要的「僅終端/僅桌面」標示與原始 Markdown 有出入,**以原始 Markdown 為準**(例如 `/run-workflow` 摘要誤標為 CLI 不可用,原始頁為 App、CLI 皆可)。

**CHANGELOG 查證**:clone [google-antigravity/antigravity-cli](https://github.com/google-antigravity/antigravity-cli)(`--depth 1`),用關鍵字 grep,未通讀。讀取的條目:
- `## 1.6.4`:新增 `Terminal Title` 設定(無腳本)與 `Show Headless Sessions` 設定,與影片的 1.6.4 敘述相符。
- `## 1.0.6`(約第 2382 行):新增 slash 指令的模糊與部分子字串匹配,是踩坑 2 的來源。
- `## 1.6.2`(約第 296 行):「Improved `/grill-me` to ask related questions together in rounds」,與官方頁「一次一題」有出入。
- 1.6.5–1.6.7 的 grep:`/effort`、`/automation`、模糊匹配沒有改動持久化或匹配行為的條目。
- `/copy btw`:1751 行新增,證實影片的 `/copybw` 名稱不對。

**逐項判定摘要**:

| 聲稱 | 判定 | 依據 |
| :-- | :-- | :-- |
| 標題的指令前綴為 `:`(`:plan` `:swarm` `:compact`) | **需修正** | 官方全部用 `/`,影片字幕也寫 `/` |
| 影片的兩個坑是 `/effort` 與 `/automation` | 已核實(影片內文) | 影片 [0:11]、[0:17] 明說 |
| 31 個指令清單與官方相同 | 已核實 | slash-commands.md 31 列 |
| 「11 僅終端、3 不在終端、2 付費」 | 已核實 | 官方表的 Available on 欄推算 |
| `/effort` 持久化為預設 | 已核實 | effort 指令頁原文 |
| `/effort` 改寫 settings.json 的 model 欄位 | 未能獨立重現 | 文件只寫 effort 預設,未寫 model |
| `/automation` 終端不可用 | 已核實 | 官方 App、Web |
| `/automation` 會模糊匹配 | 已核實(CHANGELOG 1.0.6 設計) | CHANGELOG |
| 1.6.4 有無腳本終端標題 | 已核實 | CHANGELOG 1.6.4 |
| 1.6.4 是最新版 | **已過時** | CHANGELOG 最新 1.6.7 |
| `/grill-me` 一次一題 | **有出入** | 官方頁 vs CHANGELOG 1.6.2 |
| `/copybw` | **需修正** | 官方 `/copy btw`;CHANGELOG 1751 行 |
| `/voicedictate` | **需修正** | 官方 `/voice dictate` |
| `/generativeui` | **需修正** | 官方 `/generative_ui` |
| `/browser` 終端未觸發遠端偵錯精靈 | **有出入**,未能獨立重現 | 官方寫有 Remote Debugging Required 精靈 |
| `/compact` 橫幅 37.4K 是粗估 | **未能核實** | 官方頁未提橫幅;官方寫後估計與 `/context` 一致 |
| `/compact` 數字 45.3K→39.7K、1.6K 摘要 | 未能獨立重現 | 未實跑;官方範例為 182.4k→31.2k |
| `/plan` 36 秒、`/run-workflow` 6.7 秒 | 未能獨立重現 | 未實跑 |
| 「176 個外掛」、「九種主題」、「4800 行」 | 未能核實 | 官方頁未列數量 |

**未實測項目**:我沒有在本機執行 Antigravity CLI,影片所有的實測結果(計時、JSON 輸出、公告板畫面、`/voice` 的語音行為)都是**未能獨立重現**。

## 相關筆記

- [[antigravity-cli-agy-hooks-plugins-headless-yaha]] — `agy` 的 hook、無頭模式與外掛,與本文的 `--effort` 旗標與 `/plugin` 相關
- [[antigravity-swarm-board-coordinator-verifier-sdk-source]] — `/swarm`、公告板與 sidecar 的 workflow 原語
- [[antigravity-project-lifecycle-google-ecosystem-hooks-fail-open-kele]] — Hook fail-open 與 Remote 預設權限,與 `/automation` 的無人值守拒絕規則相關
- [[yaha-antigravity-migration-guide-20261230]] — 同頻道:從 Claude Code、Codex、Cursor 遷移設定的逐項核實

## 來源

- 影片:[Google Antigravity 31 個斜線指令真機全測](https://www.youtube.com/watch?v=fwZzTbU34ik)(YAHA學堂,2026-12-31)
- 官方斜線指令總表(原始 Markdown):[antigravity.google/docs/slash-commands.md](https://antigravity.google/docs/slash-commands.md)
- 官方斜線指令總表(網頁):[antigravity.google/docs/slash-commands](https://antigravity.google/docs/slash-commands/)
- 官方 `/effort`:[antigravity.google/docs/cli/commands/effort.md](https://antigravity.google/docs/cli/commands/effort.md)
- 官方 `/automation`:[antigravity.google/docs/commands/automation.md](https://antigravity.google/docs/commands/automation.md)
- 官方 `/compact`:[antigravity.google/docs/commands/compact.md](https://antigravity.google/docs/commands/compact.md)
- 官方 CLI 參考:[antigravity.google/docs/cli/reference.md](https://antigravity.google/docs/cli/reference.md)
- 官方 `/grill-me`:[antigravity.google/docs/commands/grill-me.md](https://antigravity.google/docs/commands/grill-me.md)
- 官方 `/browser`:[antigravity.google/docs/commands/browser.md](https://antigravity.google/docs/commands/browser.md)
- 官方文件首頁:[antigravity.google/docs](https://antigravity.google/docs)
- CLI 變更紀錄:[google-antigravity/antigravity-cli CHANGELOG.md](https://github.com/google-antigravity/antigravity-cli/blob/main/CHANGELOG.md)(本機 `--depth 1` clone,用後已刪除)
