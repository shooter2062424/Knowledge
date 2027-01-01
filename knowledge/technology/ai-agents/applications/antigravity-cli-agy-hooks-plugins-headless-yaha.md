# Antigravity 實戰:CLI 進階玩法(Hook、無頭管線、匯入外掛)與桌面端新手流程,逐項對照官方文件

> 2027-01-01 相關筆記增補:同頻道〈[Google Antigravity 31 個斜線指令真機全測](https://www.youtube.com/watch?v=fwZzTbU34ik)〉(2026-12-31,27 分 40 秒)已逐項對照官方斜線指令總表,見 [[yaha-antigravity-slash-commands-31-tested-20261231]]。

> 整理自 YouTube 頻道 **YAHA學堂**〈[別只把 Antigravity CLI 當聊天框!Hook 改寫指令、直接匯入 Claude 外掛與 GitHub 驗證教學](https://www.youtube.com/watch?v=a2AqVK4X9dc)〉(2026-11-28,11 分 2 秒)。整理日期 2026-12-23。
> 逐字稿:**YouTube 自動字幕**(有明顯機器翻譯痕跡,指令名稱多處聽錯,已依說明欄、官方文件與 CHANGELOG 校正)。說明欄只附 Google 官方連結,未見贊助或聯盟連結。
> 我讀了 antigravity.google 的 Hooks、CLI Reference、Plugins、Sidecars、Skills、Remote Control 頁,以及 clone [google-antigravity/antigravity-cli](https://github.com/google-antigravity/antigravity-cli)(commit `d394863`,最新版 1.6.2)讀 CHANGELOG。**影片裡的終端操作我沒有重現。**
>
> **2026-12-24 增補第六節**:同頻道〈[Google Antigravity 完整新手教程:35 分钟跑通反重力 App + CLI(数字人版)](https://www.youtube.com/watch?v=D-7EKmATKDk)〉(2026-12-23,34 分 42 秒)。逐字稿以 CPU 版 Whisper 轉錄,非官方字幕;沒有看畫面。片頭把片長講成 45 分鐘,推定是轉錄誤聽。未見贊助或聯盟連結,配套資料放在作者自己的 GitHub repo,片尾請觀眾訂閱與點 Hype。

## 重點整理

1. **`PreToolUse` hook 不只能放行或拒絕,還能用 `overwrite` 改寫工具參數**,改了哪些鍵會附一則通知在工具結果前面(官方文件,已核實)。
2. ⭐ **但使用者與工作區 Hook 是 fail-open**:腳本不存在、逾時、非 0 退出、JSON 壞掉,指令照原樣執行(官方文件,已核實)。影片把它當「護欄」示範,沒講這一點。
3. **`Stop` hook 可以不准 agent 收工**:回傳 `decision: "continue"`;要先看輸入的 `continuationActive`,否則可能無限迴圈(已核實)。
4. **`agy plugin import claude` 是真的**,會轉換指令、skills、hooks;早期版本有多個轉換錯誤,請先更新(CHANGELOG,已核實)。
5. **`--strict` 不是「唯讀驗證」旗標**,而是把警告當錯誤(需修正)。
6. **用 `GEMINI_API_KEY` 登入時,遠端控制、`--remote-agent`、語音聽寫都不提供**(1.5.12 起,已核實)。

**第六節(新手流程)多出的重點:** 免費版就能用 `/swarm`;別為 Antigravity 買 Google AI Plus(與免費版同檔);無頭模式寫入被擋仍回傳 0;影片兩處說法在上片前後已過時(Remote Agents 方案限制、官方介面語言)。

## 一、擴充點全貌

```mermaid
flowchart TD
    A["AGENTS.md 與 Rules<br/>建議性質"] --> M["agy agent 迴圈"]
    H["hooks.json<br/>SessionStart / PreToolUse / Stop"] --> M
    S["--settings 檔<br/>只影響本次 session"] --> M
    P["Plugins 與 Skills<br/>含從 Claude Code 匯入"] --> M
    M --> O["無頭輸出<br/>stream-json 與 json-schema"]
    M --> R["Remote Control / acp 接編輯器"]
    C["Sidecar 排程"] --> M
```

## 二、Hook:改寫、看板、不准收工

| 技巧 | 影片做法([時間](https://www.youtube.com/watch?v=a2AqVK4X9dc&t=45s)) | 核實 |
|---|---|---|
| 改寫指令 | 危險的 force push 改成預演;`npm test` 自動加上 JSON reporter 與 fail-fast([0:53](https://www.youtube.com/watch?v=a2AqVK4X9dc&t=43s)) | ✅ `overwrite` 淺層合併進 `toolCall.args` |
| 零 token 看板 | `SessionStart` hook 顯示分支與防護狀態,只給使用者看([1:50](https://www.youtube.com/watch?v=a2AqVK4X9dc&t=100s)) | ⚠️ CHANGELOG 有 `systemMessage.metadata.user_markdown`;Hooks 頁沒寫這個欄位;「模型 token 為 0」是作者觀察 |
| 測試不過不准停 | `Stop` hook 自己跑測試,失敗就要求繼續([2:25](https://www.youtube.com/watch?v=a2AqVK4X9dc&t=135s)) | ✅ 含 `continuationActive` 防迴圈 |

官方文件的重點行為:

- `decision` 可為 `allow`、`auto_approve`、`deny`、`ask`、`force_ask`、`deny_unless_prior_grant`,省略時為 `allow`。
- 預設逾時 30 秒;要擋下動作必須以 0 退出並輸出合法 JSON。
- 只有組織管理員要求的 `PreToolUse` hook 是 fail-closed。

## 三、session 設定、雙模型、長對話

- **`--settings`**:傳 JSON 字串或檔案路徑,只覆蓋本次 session,不寫回全域 `settings.json`([5:00](https://www.youtube.com/watch?v=a2AqVK4X9dc&t=290s))。✅
- **Orchestrator**:在 `/model` 分別選 Planner 與 Executor 的模型和 effort;兩邊相同時退回單一 agent([5:34](https://www.youtube.com/watch?v=a2AqVK4X9dc&t=324s))。✅(CHANGELOG 1.5.14、1.5.17;可用方案依版本不同)
- **`AGY_CLI_AUTO_COMPACT_OVERRIDE`**:可寫 `700000`、`800K`、`0.5M`,影片設 800K([6:13](https://www.youtube.com/watch?v=a2AqVK4X9dc&t=363s))。✅(CHANGELOG 1.5.15;CLI Reference 頁沒列)
- **壓得越晚不代表越好**:context 越長每一輪越貴,調高前先量自己的用量。

## 四、接進管線與編輯器

- **無頭模式**:`--input-format stream-json --output-format stream-json` 加 `--json-schema`,輸出直接接 `jq`([6:50](https://www.youtube.com/watch?v=a2AqVK4X9dc&t=400s))。✅
- **`run_workflow`**:內建 Python 工作流,可限制 token、agent 數與時間(`with_budget`);影片用分支工作區平行修三處再交給同一個 reviewer([7:28](https://www.youtube.com/watch?v=a2AqVK4X9dc&t=438s))。✅ 功能存在;影片講的「只取失敗指令日誌」用法(`trajectory`)未能核實。
- **`agy acp`**:以 Agent Client Protocol 接編輯器([3:48](https://www.youtube.com/watch?v=a2AqVK4X9dc&t=218s))。✅ 子命令存在;「讀到未存檔緩衝區、權限提示穿透到編輯器」為影片示範,未能核實。
- **`agy mic-serve`**:本機提供麥克風,經 SSH 反向隧道給遠端 CLI 做語音輸入([3:08](https://www.youtube.com/watch?v=a2AqVK4X9dc&t=178s))。✅(影片用的 4713 埠未在文件中查到)
- **`agy remote-control start`**:瀏覽器或手機接手、核准權限([10:22](https://www.youtube.com/watch?v=a2AqVK4X9dc&t=612s))。✅ 需 Google 帳號;企業管理員可停用。

## 五、外掛、Skills、排程

- **匯入**:`agy plugin import claude`(或 `gemini`)把現有擴充搬過來([8:12](https://www.youtube.com/watch?v=a2AqVK4X9dc&t=482s))。CHANGELOG 顯示 1.4.11 才讀得到 marketplace 安裝的外掛、1.5.5 才正確轉換指令與 `hooks/hooks.json`。匯入後逐一確認 hook 真的有觸發。
- **驗證**:`agy plugin validate --strict --json <目錄>` 適合放進 CI。影片說可直接給 GitHub 網址,官方 Plugins 頁只列本機路徑(未能核實)。
- **1.6.2 新增**:`/plugin` 安裝或啟用前顯示外掛的 hook 與它會跑的指令,未審查者保持停用。裝第三方外掛前要看這一頁。
- **`PLUGIN_DATA`**:外掛 hook 可用的持久資料夾(CHANGELOG 1.5.3)。✅
- **團隊 skills 繼承**(`skills.json` 的 `inherits`、`exclude`,[8:54](https://www.youtube.com/watch?v=a2AqVK4X9dc&t=524s)):未能核實,Skills 頁只說明可在 `.agents/skills.json` 登記其他來源。
- **Sidecar 定時任務**:五欄 cron,時區用 `CRON_TZ=`;`agent_permissions` 預先核准它建立的 agent([9:12](https://www.youtube.com/watch?v=a2AqVK4X9dc&t=542s))。✅ 授權寫到具體指令,例如 `command(git log)`。
- **本機 ConversationService 介面**(腳本標記、置頂對話,[9:42](https://www.youtube.com/watch?v=a2AqVK4X9dc&t=572s)):未能核實。

## 六、桌面端 0 到 1:新手流程與安全設定

實作題是從空資料夾做出訂閱開支儀表板 SubTracker(純 HTML/CSS/JS)。影片實測環境為 App 2.42.0、CLI 1.6.0、macOS。

```mermaid
flowchart TD
    A["設定:中文回覆規則<br/>權限與 Deny 清單"] --> B["/grill-me 對齊需求"]
    B --> C["/plan 產出 Implementation Plan<br/>行內批注後 Proceed"]
    C --> D["/browser 內建瀏覽器驗收"]
    D --> E["/swarm 分工加 verifier"]
    E --> F["/compact 壓縮上下文"]
    F --> G["/learn 沉澱 Rules 與 Skill"]
    G --> H["/automation 定時任務<br/>agy -p 無頭巡檢"]
```

### 6.1 帳號、模型與額度

| 主張 | 判定 |
|---|---|
| Workspace 訂閱不含 Antigravity 額度([3:16](https://www.youtube.com/watch?v=D-7EKmATKDk&t=186s)) | ✅ 已核實;另可買 Gemini Team 方案或 pay-as-you-go |
| 地區不支援時到 Google 國家/地區關聯表單申請變更([3:30](https://www.youtube.com/watch?v=D-7EKmATKDk&t=200s)) | ✅ 已核實(FAQ 指的是實際關聯錯誤的情況) |
| Google AI Plus 與免費版同一個模型與額度檔位([5:42](https://www.youtube.com/watch?v=D-7EKmATKDk&t=332s)) | ✅ 已核實:兩者同列,每週刷新,模型為 Gemini Helium 與 Hydrogen |
| 試用版 Pro 模型與額度少於正式付費版([6:15](https://www.youtube.com/watch?v=D-7EKmATKDk&t=365s)) | ✅ 已核實 |
| Neon、Carbon、Orchestrator、Claude 5.5 要付費 Pro 以上([6:07](https://www.youtube.com/watch?v=D-7EKmATKDk&t=357s)) | ✅ 已核實;Claude 要非試用的 Pro |
| 個人帳號可在桌面端填自己的 Gemini API key,啟用期間不能用 Claude([7:05](https://www.youtube.com/watch?v=D-7EKmATKDk&t=415s)) | ✅ 已核實;key 出錯或超量不會自動退回方案額度 |

### 6.2 三檔權限([7:35](https://www.youtube.com/watch?v=D-7EKmATKDk&t=445s))

官方文件(已核實):2.39.0 起 Default 與 Request Review 合併,剩三檔;規則衝突一律 Deny 優先於 Ask、Ask 優先於 Allow。

| 預設 | 終端沙盒 | 行為 |
|---|---|---|
| Request Review(預設) | 可用時開啟 | 沙盒內直接跑、不能連網;要出沙盒才問 |
| Auto | 開啟 | 出沙盒的指令自動評估,有風險或不可逆才問 |
| Turbo | 關閉 | 指令與整個檔案系統全部放行 |

- 影片推薦個人日常用 Auto,這是作者意見。
- 影片建議在 Deny 清單加 `command(rm -rf)`([8:28](https://www.youtube.com/watch?v=D-7EKmATKDk&t=498s))。這是指令前綴比對,換寫法(例如 PowerShell 的 `Remove-Item -Recurse -Force`)不在這條規則裡(推論)。
- **Windows 使用者注意**(影片在 macOS 實測,沒講):終端沙盒需 Windows 11 24H2 加 2026 年 8 月或之後的更新;使用者設定檔以外的資料夾在沙盒內仍可讀、不可寫。`~/.ssh`、`.env` 預設擋下。
- ⚠️ 雲端 Remote Agents 用另一套權限,**預設是 Turbo**,且還不支援 Auto。影片沒提。
- 2.43.0 開始逐步推出 workspace trust:不信任的資料夾會停用 repo 層的 MCP、hooks、agents 與 workflows。

### 6.3 對齊需求與驗收

- `/grill-me` 一次問一題並附推薦答案([11:19](https://www.youtube.com/watch?v=D-7EKmATKDk&t=669s));`/plan` 先產出可批注的 Implementation Plan([11:50](https://www.youtube.com/watch?v=D-7EKmATKDk&t=700s))。兩者可串用(官方寫法 `/plan /grill-me <任務>`,✅)。
- 提示詞帶四樣:目標、範圍與輸入、不能碰的紅線、驗收方式([11:04](https://www.youtube.com/watch?v=D-7EKmATKDk&t=654s))。
- 內建瀏覽器代理([13:59](https://www.youtube.com/watch?v=D-7EKmATKDk&t=829s)):2.30.0 起個人帳號免設定,官方註明逐步推送中;CLI 與企業帳號要接本機 Chrome(✅)。
- 2.42.0 可在內建瀏覽器點選元素後 Add to Chat([14:45](https://www.youtube.com/watch?v=D-7EKmATKDk&t=875s),✅ changelog)。
- 反悔([15:25](https://www.youtube.com/watch?v=D-7EKmATKDk&t=915s)):Cancel 急停、Undo 回到某則訊息(可選擇是否一併還原檔案)、Fork 分支。

### 6.4 指令分組與多 agent

| 時機 | 指令 |
|---|---|
| 對齊需求 | `/grill-me`、`/plan` |
| 派更多人手 | `/swarm`、`/browser`、`/goal`(影片聽起來像「go」,推定)、`/run-workflow`;付費限定 `/boost`、`/teamwork` |
| 省額度 | `/compact`、`/btw` |
| 求助與視覺化 | `/generative_ui`(僅桌面 App)、`/antigravity-guide` |
| 沉澱與擴充 | `/learn`、`/plugin` |

- `/swarm` 全方案可用,閒置成員不耗 token([19:41](https://www.youtube.com/watch?v=D-7EKmATKDk&t=1171s),✅)。機制細節見 [[antigravity-swarm-board-coordinator-verifier-sdk-source]]。
- Orchestrator 在驗證連續失敗兩次時交回規劃模型([17:21](https://www.youtube.com/watch?v=D-7EKmATKDk&t=1031s),✅ Models 頁);僅付費方案。
- 影片示範的驗收數字(月費 121.21、年費 1454.51 美元,[18:27](https://www.youtube.com/watch?v=D-7EKmATKDk&t=1097s)):我用 repo 的 CSV 手算相符(✅)。25:07 轉錄出現「14,054.51」,推定是誤聽。

### 6.5 Rules、Skills、Plugins、定時任務

- Rules 是常駐底線,全域與 `always_on` 規則共用 20,000 token 預算([22:56](https://www.youtube.com/watch?v=D-7EKmATKDk&t=1366s),✅);超過時最大的規則檔會降級成指標。
- Skills 平時只放名稱與描述,命中才展開;`/learn` 可請它先給提案再寫入,並指定專案或全域([24:05](https://www.youtube.com/watch?v=D-7EKmATKDk&t=1435s))。
- `/schedule` 綁在目前對話;`/automation` 是獨立的定時任務,新建時在 Paused,審過權限再啟用,之後可 Run Now([26:18](https://www.youtube.com/watch?v=D-7EKmATKDk&t=1568s) 到 [27:25](https://www.youtube.com/watch?v=D-7EKmATKDk&t=1635s),✅)。本機任務需要電腦開著。
- Remote Control([27:45](https://www.youtube.com/watch?v=D-7EKmATKDk&t=1655s))遙控本機;Remote Agents([28:08](https://www.youtube.com/watch?v=D-7EKmATKDk&t=1678s))跑在 Google 雲端沙盒。**影片說 Remote Agents 只開放 Pro 和 Ultra,需修正**:2.43.0(12/22)已擴到所有個人方案,含免費版;但**雲端定時 Automations 仍要 Pro、Ultra 或合格的工作方案**。
- **影片說沒有官方中文介面([4:41](https://www.youtube.com/watch?v=D-7EKmATKDk&t=271s)),已部分過時**:2.43.0 起桌面 App(個人帳號)與 Web 逐步推出 Settings > Appearance > Language,30 種語言含簡繁中文;CLI 仍只有英文。影片提到的第三方語言包沒有核實,不建議改安裝檔。

### 6.6 CLI 銜接([28:25](https://www.youtube.com/watch?v=D-7EKmATKDk&t=1695s))

桌面端與 CLI 共用登入、規則、skills 與外掛。可用 `agy login --status`、`agy usage`、`/context`、`/diff`、`/rewind`(✅ CLI Reference)。執行模式按 Shift+Tab 循環;1.5.7 起在支援沙盒的個人帳號預設是 Auto(✅)。

```bash
agy -p "檢查 logic.js 的金額換算和 README.md 是否一致,只輸出結果,不要改檔。" \
  --model gemini-helium-medium --sandbox --output-format json --print-timeout 2m
```

⚠️ 無頭模式遇到需要核准的動作會軟性拒絕,流程繼續、**退出碼仍是 0**,只在 stderr 印通知([32:41](https://www.youtube.com/watch?v=D-7EKmATKDk&t=1951s),✅ Headless 頁)。腳本不能只看退出碼;JSON 的 `status` 表示執行的終態,也要讀 stderr。

## 應用案例

### 案例 1:團隊不准 force push
在 `PreToolUse` 偵測 `git push --force`,回傳 `deny` 與原因(比偷偷改成 `--dry-run` 清楚,agent 不會以為推上去了)。因為 fail-open,伺服器端的分支保護仍要開。

### 案例 2:修 bug 時不讓 agent 提早宣告完成
`Stop` hook 跑 `npm test`;失敗且 `continuationActive` 為假時回 `continue`,附上失敗摘要。第二次仍失敗就放行並交給人,避免燒額度。

### 案例 3:CI 裡做結構化稽核
`agy -p` 加 `--output-format json --json-schema audit.json`,下游用 `jq` 判斷;認證用 API key 即可,遠端控制那組功能在 CI 本來就用不到。

### 案例 4:從 Claude Code 雙邊並用
先 `agy plugin validate --strict` 檢查匯入結果,再手動觸發一次每個 hook;沒觸發的當作沒裝。

### 案例 5:新手第一天的最小設定
權限留在 Request Review;Deny 清單加危險指令;先 `git init` 做基準提交,再讓 agent 改;中文回覆寫進 `~/.gemini/AGENTS.md`(或 `/learn` 先看提案)。Windows 先確認系統版本支援沙盒,不支援時每個指令都會詢問。

### 案例 6:每週續費提醒
`/automation 每週一 9 點檢查 sample-subscriptions.csv,列出 7 天內續費的訂閱與總額,只讀不改檔`。建好後先看權限,啟用,按 Run Now 驗一次。電腦不常開就改用雲端 Automations(需付費方案),或用系統排程跑 `agy -p` 並同時檢查 stderr。

## 附錄:查證紀錄

| 影片說法 | 判定 | 依據 |
|---|---|---|
| `PreToolUse` 可回傳 overwrite 改寫參數 | ✅ 已核實 | Hooks 頁 |
| Stop hook 可讓 agent 繼續,有防迴圈旗標 | ✅ 已核實 | Hooks 頁 |
| `user_markdown` 顯示、零 token | ⚠️ 部分 | CHANGELOG 有欄位名;token 數未重現 |
| `mic-serve`、`acp`、`remote-control`、`--settings`、`--json-schema`、stream-json | ✅ 已核實 | CLI Reference、CHANGELOG |
| API key 模式不支援遠端控制等功能 | ✅ 已核實(退出碼 2 未能核實) | CHANGELOG 1.5.12 |
| `agy plugin import claude` | ✅ 已核實 | Plugins 頁、CHANGELOG |
| `--strict` 做唯讀驗證 | ❌ 需修正 | Plugins 頁:「`--strict` treats warnings as errors」 |
| skills.json `inherits` / `exclude`、ConversationService、未存檔緩衝區 | ❓ 未能核實 | 所讀頁面沒寫 |

**第六節查證來源**(2026-12-24 直接下載 antigravity.google/docs 的 Markdown 讀):plans、models、permissions、sandbox、slash-commands、automation、schedule、swarm、browser、remote-agents、rules、settings、faq、changelog、cli/headless、cli/modes、cli/reference;並 clone [YAHAClass-Document](https://github.com/buildinpublichub/YAHAClass-Document)(commit `509e057`)讀 prompts 與 CSV,未執行程式。未能核實:第三方中文語言包、影片畫面上的操作結果與耗時。

## 相關筆記

- [[antigravity-project-lifecycle-google-ecosystem-hooks-fail-open-kele]] — Hook fail-open 與 Remote 預設權限的詳細核實
- [[antigravity-swarm-board-coordinator-verifier-sdk-source]] — `/swarm`、sidecar 與 SDK 的 workflow 原語
- [[yaha-antigravity-migration-guide-20261230]] — 從 Claude Code、Codex、Cursor 遷移設定的逐項核實(同頻道)
- [[yaha-antigravity-slash-commands-31-tested-20261231]] — 同頻道〈Google Antigravity 31 個斜線指令真機全測〉逐項對照官方總表,含 `/effort` 持久化與 `/automation` 模糊匹配兩個踩坑的官方原文
- [[claude-code-hooks-complete-guide]] — 對照 Claude Code 的 hook 事件與阻擋方式
- [[gemini-skills-and-claude-code-shared-skill-md-yaha]] — 同一份 SKILL.md 在 Gemini 與 Claude Code 之間共用
- [[claude-code-2-1-335-seven-features-pitfalls-yaha]] — 同頻道:Claude Code 同類功能的更新實測

## 來源

- [YAHA學堂:別只把 Antigravity CLI 當聊天框!](https://www.youtube.com/watch?v=a2AqVK4X9dc)(YouTube 自動字幕)
- [YAHA學堂:Google Antigravity 完整新手教程](https://www.youtube.com/watch?v=D-7EKmATKDk)(該片逐字稿以 CPU 版 Whisper 轉錄,非官方字幕)
- [Plans](https://antigravity.google/docs/plans)、[Models](https://antigravity.google/docs/models)、[Permissions](https://antigravity.google/docs/permissions)、[Sandbox](https://antigravity.google/docs/sandbox)、[Slash commands](https://antigravity.google/docs/slash-commands)、[Remote Agents](https://antigravity.google/docs/remote-agents)、[Headless](https://antigravity.google/docs/cli/headless)、[Changelog](https://antigravity.google/docs/changelog)
- [Antigravity Hooks](https://antigravity.google/docs/hooks)、[CLI Reference](https://antigravity.google/docs/cli/reference)、[Plugins](https://antigravity.google/docs/plugins)、[Sidecars](https://antigravity.google/docs/sidecars)、[Skills](https://antigravity.google/docs/skills)、[Remote Control](https://antigravity.google/docs/remote-control)
- [google-antigravity/antigravity-cli CHANGELOG](https://github.com/google-antigravity/antigravity-cli/blob/main/CHANGELOG.md)
