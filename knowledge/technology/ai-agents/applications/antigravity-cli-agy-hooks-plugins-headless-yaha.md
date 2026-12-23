# Antigravity CLI(agy)進階玩法:Hook 改寫指令、無頭管線、匯入 Claude Code 外掛,逐項對照官方文件

> 整理自 YouTube 頻道 **YAHA學堂**〈[別只把 Antigravity CLI 當聊天框!Hook 改寫指令、直接匯入 Claude 外掛與 GitHub 驗證教學](https://www.youtube.com/watch?v=a2AqVK4X9dc)〉(2026-11-28,11 分 2 秒)。整理日期 2026-12-23。
> 逐字稿:**YouTube 自動字幕**(有明顯機器翻譯痕跡,指令名稱多處聽錯,已依說明欄、官方文件與 CHANGELOG 校正)。說明欄只附 Google 官方連結,未見贊助或聯盟連結。
> 我讀了 antigravity.google 的 Hooks、CLI Reference、Plugins、Sidecars、Skills、Remote Control 頁,以及 clone [google-antigravity/antigravity-cli](https://github.com/google-antigravity/antigravity-cli)(commit `d394863`,最新版 1.6.2)讀 CHANGELOG。**影片裡的終端操作我沒有重現。**

## 重點整理

1. **`PreToolUse` hook 不只能放行或拒絕,還能用 `overwrite` 改寫工具參數**,改了哪些鍵會附一則通知在工具結果前面(官方文件,已核實)。
2. ⭐ **但使用者與工作區 Hook 是 fail-open**:腳本不存在、逾時、非 0 退出、JSON 壞掉,指令照原樣執行(官方文件,已核實)。影片把它當「護欄」示範,沒講這一點。
3. **`Stop` hook 可以不准 agent 收工**:回傳 `decision: "continue"`;要先看輸入的 `continuationActive`,否則可能無限迴圈(已核實)。
4. **`agy plugin import claude` 是真的**,會轉換指令、skills、hooks;早期版本有多個轉換錯誤,請先更新(CHANGELOG,已核實)。
5. **`--strict` 不是「唯讀驗證」旗標**,而是把警告當錯誤(需修正)。
6. **用 `GEMINI_API_KEY` 登入時,遠端控制、`--remote-agent`、語音聽寫都不提供**(1.5.12 起,已核實)。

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

## 應用案例

### 案例 1:團隊不准 force push
在 `PreToolUse` 偵測 `git push --force`,回傳 `deny` 與原因(比偷偷改成 `--dry-run` 清楚,agent 不會以為推上去了)。因為 fail-open,伺服器端的分支保護仍要開。

### 案例 2:修 bug 時不讓 agent 提早宣告完成
`Stop` hook 跑 `npm test`;失敗且 `continuationActive` 為假時回 `continue`,附上失敗摘要。第二次仍失敗就放行並交給人,避免燒額度。

### 案例 3:CI 裡做結構化稽核
`agy -p` 加 `--output-format json --json-schema audit.json`,下游用 `jq` 判斷;認證用 API key 即可,遠端控制那組功能在 CI 本來就用不到。

### 案例 4:從 Claude Code 雙邊並用
先 `agy plugin validate --strict` 檢查匯入結果,再手動觸發一次每個 hook;沒觸發的當作沒裝。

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

## 相關筆記

- [[antigravity-project-lifecycle-google-ecosystem-hooks-fail-open-kele]] — Hook fail-open 與 Remote 預設權限的詳細核實
- [[antigravity-swarm-board-coordinator-verifier-sdk-source]] — `/swarm`、sidecar 與 SDK 的 workflow 原語
- [[claude-code-hooks-complete-guide]] — 對照 Claude Code 的 hook 事件與阻擋方式
- [[gemini-skills-and-claude-code-shared-skill-md-yaha]] — 同一份 SKILL.md 在 Gemini 與 Claude Code 之間共用
- [[claude-code-2-1-335-seven-features-pitfalls-yaha]] — 同頻道:Claude Code 同類功能的更新實測

## 來源

- [YAHA學堂:別只把 Antigravity CLI 當聊天框!](https://www.youtube.com/watch?v=a2AqVK4X9dc)(YouTube 自動字幕)
- [Antigravity Hooks](https://antigravity.google/docs/hooks)、[CLI Reference](https://antigravity.google/docs/cli/reference)、[Plugins](https://antigravity.google/docs/plugins)、[Sidecars](https://antigravity.google/docs/sidecars)、[Skills](https://antigravity.google/docs/skills)、[Remote Control](https://antigravity.google/docs/remote-control)
- [google-antigravity/antigravity-cli CHANGELOG](https://github.com/google-antigravity/antigravity-cli/blob/main/CHANGELOG.md)
