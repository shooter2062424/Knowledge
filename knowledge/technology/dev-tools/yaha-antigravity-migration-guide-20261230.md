# Antigravity 遷移指南:把 Claude Code、Codex、Cursor 的設定搬進 Antigravity(逐項對照官方文件)

> 來源:YouTube 頻道 **YAHA学堂**〈[The Ultimate Guide to Google Antigravity Migration (Claude Code + Cursor + Codex one command)](https://www.youtube.com/watch?v=uYAiOv4iTA4)〉
> 頻道:YAHA学堂(YAHA) ・ 上傳:2026-12-30 ・ 片長:30:35 ・ 整理日期:2027-01-01
> 無官方字幕,以 faster-whisper large-v3-turbo 轉錄,非官方字幕(可能有少量聽寫誤差)。影片的操作與畫面另以截圖核對,見下方「附錄」。
> 影片標題寫「一條命令」,實際上「一條 shell 命令」只涵蓋 Claude Code 與 Gemini CLI;Cursor 與 Codex 是 App 內的遷移技能。詳見「數據與查證」。

## 重點整理

1. ⭐ **影片標題的「一條命令搬三家」需修正。** 官方 CLI 只有 `agy plugin import claude` 與 `agy plugin import gemini`(來源:[plugins](https://antigravity.google/docs/plugins/))。Cursor 與 Codex 走 App 內的 `/migrate-agent-settings` 遷移技能(來源:[migration/cursor](https://antigravity.google/docs/migration/cursor/)、[migration/codex](https://antigravity.google/docs/migration/codex/))。
2. ⭐ **三家的原設定檔不會被動到。** Codex 頁寫「Leaves `~/.codex/` untouched」,Cursor 頁寫「never modifies or deletes your `.cursor/` files」。Claude Code 頁沒有同樣的明文句子,這點只核實到 Codex 與 Cursor。
3. **匯入結果寫進單一外掛**,預設路徑是 `~/.gemini/config/plugins/migrated-settings/`。停用用 `agy plugin disable`,移除用 `agy plugin uninstall`。
4. ⭐ **預設外掛名不是影片說的 `Migrated Settings`**,官方是 `migrated-settings`(小寫加連字號)。影片畫面上也顯示 `migrated-settings (default)`。改名成 `mig` 這個動作在畫面上可見(已核實)。
5. ⭐ **影片說的「hooks 一起翻譯」要分開看。** App 的遷移技能**不匯入** `~/.claude/settings.json` 裡的 hooks 與 permissions(Claude 頁明寫跳過)。CLI 的 `agy plugin import claude` 則會把 Claude 外掛裡的 `hooks/hooks.json` 轉成 Antigravity 的 hooks(CHANGELOG 第 1208 行)。兩條路徑不一樣。
6. ⭐ **規則檔名與格式要照官方寫。** 官方清單檔是 `rules.json`(影片說 `rows.json`),引用語法是 `@[label](path)`(內聯)與 `@filename`(不內聯)。規則的 `globs` 是「逗號分隔的單一字串」,不是 YAML 陣列。
7. ⭐ **Hooks 是 fail-open。** 使用者與工作區的 hook 若逾時、非 0 退出或輸出壞 JSON,動作照樣執行。要做門禁,必須 `exit 0` 並在 stdout 輸出 `{"decision": "deny", ...}`(來源:[hooks](https://antigravity.google/docs/hooks/))。
8. **Codex 專屬的覆寫與專案設定不搬。** `AGENTS.override.md` 不匯入;`.codex` 專案層設定不掃描,專案 MCP 要手動放進 `.agents/mcp_config.json`。
9. **Cursor 的使用者規則存在 App 的本機資料庫**,遷移器讀不到,必須手動複製到 Antigravity 的規則目錄。
10. **斜線指令名稱多處被聽錯。** 影片的 `grillme` 是 `/grill-me`,`Go` 是 `/goal`。`/rewind`、`/loop`、`/batch` 不在官方斜線指令清單內。

## 操作流程

以下步驟依官方文件排列。影片的示範細節(例如把插件名改成 `mig`)以括號標示為影片做法。

### 1. 確認來源與觸發方式

App 的遷移技能會掃描:`~/.claude.json`(`mcpServers`)、`<workspace>/.mcp.json`、`~/.claude/skills/*/SKILL.md`、`~/.claude/commands/*.md`、`~/.claude/agents/*.md`、`~/.claude/CLAUDE.md`(來源:[migration/claude-code](https://antigravity.google/docs/migration/claude-code/))。

觸發方式有三種:首頁按鈕、`/migrate-agent-settings`、自然語言。

- 首頁按鈕「Bring over my setup from other Agentic Developer Tools」只在 onboarding 選了「軟體工程」方向時出現(來源:[migration/codex](https://antigravity.google/docs/migration/codex/))。
- 在任意對話輸入斜線指令:

```text
/migrate-agent-settings
```

- 或用自然語言:

```text
Import my setup from Claude Code into Antigravity.
```

影片的口述是「Migrate Agent Settings」,官方的斜線名是 `/migrate-agent-settings`。另外 CLI 參考頁把這個指令標為 CLI only,與遷移頁說的 App 觸發不一致,實際以你的版本為準。

### 2. 先開工作區,再跑遷移

若要匯入工作區的 `.mcp.json` 或 `.cursor/mcp.json`,要先在 App 打開專案工作區(來源:[migration/cursor](https://antigravity.google/docs/migration/cursor/)、[migration/claude-code](https://antigravity.google/docs/migration/claude-code/))。

### 3. 確認清單:排除工作區 MCP、取短名

影片的示範在確認訊息中回覆(畫面上的 Exact Prompt,照抄):

```text
回复明确排除工作区 .mcp.json，并把插件名锁定为短名 mig
```

理由:工作區 MCP 若被收進全域外掛,會對你所有專案生效。影片畫面顯示警告「will become GLOBAL if imported into a plugin」。Cursor 頁也說明可以排除這類項目(來源:[migration/cursor](https://antigravity.google/docs/migration/cursor/))。

### 4. 補跑 Claude 本機插件(CLI)

App 的遷移不會處理 `~/.claude/plugins/`。這部分要在終端機執行(來源:[migration/claude-code](https://antigravity.google/docs/migration/claude-code/)、[plugins](https://antigravity.google/docs/plugins/)):

```bash
agy plugin import claude
agy plugin list
```

要重新匯入已經匯入過的插件,加上 `--force`(官方頁的程式註解寫「Re-import plugins that were already imported earlier.」):

```bash
agy plugin import claude --force
```

Gemini CLI 的擴充則用:

```bash
agy plugin import gemini
```

不帶參數的 `agy plugin import` 也列在官方頁上(來源:[plugins](https://antigravity.google/docs/plugins/))。

### 5. 驗證

官方 CLI 參考列出 `agy plugin validate` 與 `--strict`、`--json`。`--strict` 會把警告當成錯誤(來源:[CHANGELOG](https://github.com/google-antigravity/antigravity-cli/blob/09e22ec/CHANGELOG.md) 第 1464 行)。

```bash
agy plugin validate --strict ./my-plugin
```

`./my-plugin` 是占位字,換成你的插件路徑。

### 6. 含變數的插件:進 App 填表後再啟用

若 `mcp_config.json` 宣告了 `${VAR}` 變數,插件會預設為 **Disabled**。在 App 的 Plugins > Installed 找到它,填入變數後再開啟。Codex 頁與 Cursor 頁都寫了這條規則。

影片畫面(14:17)顯示「AUTO-DISABLED ON INSTALL: 檢測到 mcp_config.json 聲明了 5 個環境變量,插件默認保持 Disabled」。

### 7. 回滾

官方 Codex 與 Claude 頁給的回滾命令是:

```bash
agy plugin list
agy plugin disable migrated-settings
agy plugin uninstall migrated-settings
```

如果你改過插件名(例如影片的 `mig`),把上面的名字換掉。

## 數據與查證

判定說明:**已核實** = 在官方頁或 repo 檔案中看到相同文字;**需修正** = 文件與影片不同;**未能核實** = 文件沒寫、或無法在讀到的來源中找到。

| 主張 | 時間標籤 | 判定 | 依據 |
|---|---|---|---|
| 一條命令同時搬 Claude Code、Cursor、Codex | [0:00] | 需修正 | CLI 只有 `agy plugin import claude` / `gemini`(plugins 頁);Cursor、Codex 是 App 技能(migration/cursor、migration/codex 頁) |
| 不改動原 `.cursor` / `.codex` 設定 | [0:10] | 已核實 | migration/cursor:「never modifies or deletes your `.cursor/` files」;migration/codex:「Leaves `~/.codex/` untouched」。Claude 頁未見明文 |
| 匯入結果集中在一個外掛資料夾,可關閉或刪除 | [0:16]-[0:27] | 已核實 | 三份遷移頁皆寫「one plugin」與 disable/uninstall |
| 外掛位置 `~/.gemini/config/plugins/<名稱>/` | [0:16] | 已核實 | plugins 頁與 migration/claude-code 頁 |
| 預設外掛名 `Migrated Settings` | [0:31] | 需修正 | 官方預設為 `migrated-settings`(migration/claude-code、codex、cursor 頁);影片畫面亦顯示 `migrated-settings (default)` |
| 預設名稱因含空白產生 4 條警告 | [0:41] | 未能核實 | CHANGELOG 第 1327 行說 `validate` 會警告非小寫連字號的插件名,但未驗證「4 條」這個數字 |
| MCP 工具名整串上限 64 字元 | [0:51] | 已核實 | CHANGELOG 第 773 行:`mcp_<plugin>_<server>_` 前綴會檢查 64 字元上限 |
| 改名為 `mig` 後校驗顯示 4 技能、1 代理、6 規則、7 MCP、警告歸零 | [1:13]-[1:24] | 未能核實 | 影片畫面(14:17)可見 `mig` 的 4 skills / 1 agent / 6 rules / 7 MCP;但「警告歸零」的校驗輸出未在文件中找到 |
| App 內斜線指令 `/migrate-agent-settings` | [1:35] | 已核實 | migration/claude-code、codex、cursor 頁。影片口述的名稱有誤 |
| 自然語言觸發遷移 | [1:43] | 已核實 | migration/claude-code 頁的 natural-language prompt |
| 首頁按鈕只在選軟體工程方向時出現 | [1:48]-[1:52] | 已核實 | migration/codex 頁 |
| 遷移內部四步「掃描、確認、落盤、交接」 | [1:58] | 未能核實 | 官方頁未列這四步名稱 |
| 對話中不印出 API Key、Token,只顯示變數名 | [2:00]-[2:07] | 已核實 | migration/claude-code 頁:「never prints secret values such as API keys, tokens, or `Authorization` headers in chat」 |
| 落盤前可排除工作區設定、改短名 | [2:18]-[2:22] | 已核實 | 影片畫面(4:12)確認步驟;Cursor 頁說明可排除 |
| 外掛在全域目錄,所有專案都會載入 | [2:28]-[2:33] | 已核實 | plugins 頁:「activates across all workspaces on your workstation」 |
| 團隊專用插件放進專案的 `.agents/plugins/` | [2:35]-[2:39] | 已核實 | plugins 頁:Workspace 路徑為 `.agents/plugins/` |
| App 與 CLI 共用全域插件目錄,改一邊另一邊自動同步 | [2:42]-[2:48] | 未能核實 | 共用路徑已核實(CLI 參考頁列 `~/.gemini/config/plugins/<plugin_name>/`);「自動同步」文件沒寫 |
| 一個插件可包六類:技能、MCP、子代理、規則、生命週期鉤子、Sidecar | [2:52]-[2:58] | 已核實 | plugins 頁:「any combination of customization components」列出六類 |
| 帶 `agent_permissions` 的 Sidecar 預設禁用,要在插件頁審核開啟 | [3:01]-[3:05] | 已核實 | plugins 頁:Review permissions 在 Plugins > Installed |
| 遠端雲端 Agent 只帶市場插件,本地 stdio MCP 與互動登入插件不帶過去 | [3:07]-[3:14] | 已核實 | plugins 頁:「Local-only plugins … aren't carried over to remote sessions」 |
| Claude 子代理與內建代理撞名時加來源前綴,不覆蓋 | [5:16]-[5:29] | 已核實 | migration/claude-code 頁:名稱衝突加 `claude-` 前綴(例:`claude-reviewer`)。影片口述的 `cloud research` 應為 `claude-` 誤聽 |
| 轉換後子代理設為後台、關閉主代理開關,丟棄 model 與 color | [5:33]-[5:40] | 已核實 | migration/claude-code 頁:`subagent: true`、`mainAgent: false`,drop `model` 與 `color` |
| 工具對應:讀取/查找/搜尋→檔案讀取;編輯→檔案編輯;寫入→檔案寫入;命令→執行命令加後台任務;網頁→聯網搜尋 | [5:44]-[6:04] | 已核實 | migration/claude-code 頁的 Subagent tool mapping(`read_file`、`edit_file`、`write_file`、`run_command`/`manage_task`、`search_web`) |
| 子代理省略工具列表時補上六個常用工具 | [6:07]-[6:12] | 未能核實 | 文件未寫補權規則 |
| 全域 `CLAUDE.md` 轉為常駐規則 | [6:16] | 已核實 | migration/claude-code 頁:`~/.claude/CLAUDE.md` → `rules/claude.md`,`trigger: always_on` |
| App 遷移不導入 Claude 本機插件目錄,要用終端命令 | [6:23]-[6:26] | 已核實 | migration/claude-code 頁:「CLI: needed only for plugins under `~/.claude/plugins/`」 |
| 一條命令做五件事(清單與技能、命令轉技能、MCP 展開根路徑、鉤子與工具名翻譯) | [6:28]-[6:37] | 已核實 | CHANGELOG 第 1207、1208、1312 行(插件匯入的命令轉技能與 hooks 轉換);MCP 根路徑展開見 CHANGELOG 第 1312 行 |
| 有 Gemini CLI 擴充時,不帶參數跑匯入命令 | [6:40]-[6:43] | 已核實 | plugins 頁:`agy plugin import` 與 `agy plugin import gemini` |
| 重複匯入會跳過,要重新匯入需加強制參數 | [7:21]-[7:30] | 已核實 | migration/claude-code 頁:`agy plugin import claude --force`;CHANGELOG 第 815 行 |
| 專案級插件被匯入時靜默忽略 | [7:32]-[7:43] | 未能核實 | 文件與 CHANGELOG 未找到此行為 |
| 驗證器漏抓嵌套規則、舊工具名、未加引號的路徑匹配 | [8:09]-[8:37] | 未能核實 | CHANGELOG 第 1449 行說 validate 會檢查規則與 skill,未見這三類盲點的說明 |
| 專案根目錄的 `CLAUDE.md` 不被 Antigravity 讀取 | [8:45]-[8:50] | 已核實 | customization-discovery 頁只列 `AGENTS.md` 與 `GEMINI.md`;migration/claude-code 頁建議改名為 `AGENTS.md` |
| 規則清單檔叫 `rows.json`,可保留子目錄層次 | [9:27]-[9:33] | 需修正 | 正確檔名是 `rules.json`(`.agents/rules.json`,用 `entries`、`include_only`)(rules 頁) |
| 規則的 `globs` 寫成 YAML 陣列或單行字串 | [9:00]-[9:07] | 已核實 | rules 頁:`globs` 是「comma-separated file glob patterns」單一字串,例:`"*.py, *_test.py"` |
| `@[label](path)` 內聯、`@filename` 不內聯 | [9:43]-[10:06] | 已核實 | rules 頁。影片口述是「at」,實際符號是 `@` |
| 內聯後的體積也計入 24,000 位元組上限 | [9:56] | 已核實 | rules 頁:上限是在 `@[label](path)` 展開後計算 |
| 單檔超過 24,000 位元組會被截斷 | [20:01] | 已核實 | rules 頁:「truncates any single rule file over 24,000 bytes」 |
| 常駐規則共用 20,000 token 預算,超過時降為路徑指標 | [20:03]-[20:07] | 已核實 | rules 頁:超過時最大的規則檔改為 `- <path>: <description>` 指標 |
| 規則是累加制,不互相覆蓋 | [14:54]-[15:03] | 已核實 | rules 頁:「cumulative, not replacement-based」 |
| 生命週期鉤子有六個事件 | [10:33]-[10:38] | 已核實 | hooks 頁:SessionStart、PreToolUse、PostToolUse、PreInvocation、PostInvocation、Stop |
| 使用者與工作區的前置鉤子在逾時或非 0 退出時預設放行 | [10:45]-[10:48] | 已核實 | hooks 頁:「Execution failures are logged and ignored」 |
| 攔截動作要 `exit 0` 並在 stdout 輸出拒絕 JSON | [10:50]-[10:54] | 已核實 | hooks 頁:「exit with code `0` and write valid JSON to `stdout`」,`{"decision": "deny", ...}` |
| Claude 的 `settings.json` 內的 hooks 不會自動遷移 | [10:21]-[10:24] | 已核實 | migration/claude-code 頁:「hooks and permissions from `~/.claude/settings.json`」不被匯入 |
| CLI 設定檔裡寫的 hooks 不會被載入 | [10:26]-[10:33] | 已核實 | hooks 頁:「hooks in `~/.gemini/antigravity-cli/settings.json` aren't loaded」 |
| 匹配器只做原樣比對,不會自動改寫舊工具名 | [10:56]-[11:02] | 已核實 | hooks 頁:「Matching is against the tool name verbatim」 |
| `call_mcp_tool` 與 `mcp_<server>_<tool>` 兩種 MCP 名稱要分開寫 | [11:06]-[11:13] | 已核實 | hooks 頁的範例 `call_mcp_tool\|mcp_.*` |
| 終端機輸入 `/hooks` 可查看已載入的鉤子 | [11:15]-[11:18] | 已核實 | hooks 頁:「Run `/hooks` in the interactive TUI」。但斜線指令清單頁沒有列 `/hooks` |
| App 與 CLI 權限分庫儲存,互不同步 | [11:31]-[11:35] | 未能核實 | 文件未找到此說明 |
| 權限衝突時 Deny > Ask > Allow | [11:37]-[11:41] | 已核實 | migration/codex 頁:「`Deny > Ask > Allow` precedence」 |
| Cursor 規則 `alwaysApply` → 常駐;有 globs → glob;只有 description → model_decision;皆空 → manual | [17:14]-[18:00] | 已核實 | migration/cursor 頁的 Trigger modes |
| Cursor 的花括號多後綴會展開成兩條 | [17:34]-[17:40] | 未能核實 | 官方頁與 rules 頁都未提及花括號展開 |
| Cursor App 內的使用者規則存在本機資料庫,要手動複製 | [18:40]-[19:01] | 已核實 | migration/cursor 頁:「must be copied manually」 |
| Cursor 的專案技能、子代理、hooks 不自動遷移 | [19:04]-[19:31] | 已核實 | migration/cursor 頁:不匯入 `.cursor/skills/`、`.cursor/agents/`、`.cursor/hooks.json` |
| Codex 的 `config.toml` `[mcp_servers]` → `mcp_config.json`;全域 skills 與 prompts 轉為技能;全域 `AGENTS.md` → `rules/codex.md` | [13:08]-[15:37] | 已核實 | migration/codex 頁 |
| 環境變數不讀系統環境,只用宣告的 `variables` | [13:50]-[14:05] | 已核實 | migration/codex 頁:「not from arbitrary OS environment variables」 |
| Cursor 的 `${env:VAR}` 轉成 `${VAR}` 並加入變數表 | [18:13]-[18:18] | 已核實 | migration/cursor 頁 |
| `AGENTS.override.md` 不匯入 | [15:51]-[15:55] | 已核實 | migration/codex 頁:「Not imported」 |
| Antigravity 向上讀到 repo 根目錄的 `AGENTS.md`,不向下掃描子目錄 | [15:58]-[16:02] | 已核實 | customization-discovery 頁:「It doesn't search subfolders below the workspace folder」 |
| Codex 專案層設定不掃描,要手動放 `.agents/mcp_config.json` | [15:42]-[15:46] | 已核實 | migration/codex 頁 |
| 老式 SSE MCP 不會原樣搬入,要改用 Streamable HTTP 或 `npx -y mcp-remote <url>` | [19:38]-[19:52] | 已核實 | migration/claude-code、codex、cursor 頁:「flagged rather than copied」;`npx -y mcp-remote <url>` 見 codex 頁 |
| 工作區 MCP 若收進全域外掛會影響所有專案 | [4:03]-[4:10] | 已核實 | 影片畫面(4:12)與 migration/cursor 頁 |
| `codex exec` 對應 Antigravity 的 `agy -p` | [26:06]-[26:11] | 已核實 | migration/codex 頁:「`codex exec` → `agy -p "<prompt>"`」 |
| 無頭模式有 `--output-format json`、`--json-schema`、`stream-json` | [26:16]-[27:01] | 已核實 | cli-reference 頁列出 `--output-format`、`--json-schema`、`--input-format`;但 `--json-schema` 後面要接什麼參數格式,文件未寫 |
| `stream-json` 是逐行 NDJSON,可供監控腳本使用 | [26:43]-[26:58] | 未能核實 | 文件只寫 `stream-json` 選項,未寫 NDJSON 格式細節 |
| Demo 的 JSON 回傳 2.14.3 等數值與耗時、Token 統計 | [26:21]-[26:36] | 未能核實 | 影片示範的輸出,未在官方文件中找到相同輸出 |
| 斜線 `/grillme` | [22:37] | 需修正 | 官方名稱為 `/grill-me`(slash-commands 頁) |
| 斜線 `Go` 直到測試全綠才停 | [23:25]-[23:26] | 需修正 | 官方名稱為 `/goal`(slash-commands 頁);`/goal` 只改停止行為,不繞過核准 |
| `/goal` 不繞過審批 | [23:35]-[23:47] | 已核實 | migration/codex 頁:「`/goal` changes only stopping behavior and does not bypass approval prompts」 |
| `/schedule` 支援一次性與定時 | [23:00]-[23:07] | 已核實 | slash-commands 頁:「once or on a recurring schedule」。影片說的 Cron 格式未在頁面中找到 |
| `/automation` 任務收在左側自動化頁籤 | [23:16]-[23:17] | 已核實 | slash-commands 頁:「Manage in the Automations tab」 |
| `/swarm`、`/run-workflow` | [24:01]-[24:24] | 已核實 | slash-commands 頁 |
| `/btw` 旁路提問不污染主線 | [24:26]-[24:36] | 已核實 | slash-commands 頁:「read-only fork」 |
| `/learn` 把修正沉澱為規則或技能 | [25:28]-[25:31] | 已核實 | slash-commands 頁:「after you approve a proposal」 |
| `/usage` 只在命令列可用,VS Code 不認 | [25:33]-[25:36] | 未能核實 | slash-commands 頁寫「CLI, some IDE extensions」,沒有說 VS Code 不認 |
| `/compact`、`/context` | [25:45]-[25:49] | 已核實 | slash-commands 頁 |
| `/rewind` 連對話與文件一起回滾 | [25:51]-[25:55] | 未能核實 | `/rewind` 不在斜線指令頁上 |
| `/effort` 對話中途切換推理深度 | [25:59]-[26:01] | 已核實 | slash-commands 頁:「(CLI)」 |
| 遠端控制可用手機審批、`agy remote-control` | [28:09]-[28:11] | 已核實(指令存在) | cli-reference 頁列出 `agy remote-control`;手機操作流程未核實 |
| `agy plugin validate --strict` 把警告當錯誤 | [29:58]-[30:03] | 已核實 | CHANGELOG 第 1464 行 |

## 應用案例

**案例一:個人從 Claude Code 搬到 Antigravity。**(情境化假設)你在 `~/.claude/` 有幾個 skills、子代理與 `CLAUDE.md`。流程:在 App 任意對話輸入 `/migrate-agent-settings`,確認時排除工作區 `.mcp.json`,把插件名改成 `mig`。接著在終端機跑 `agy plugin import claude` 補上 Claude 本機插件。最後用 `agy plugin list` 確認。原來的 `~/.claude/` 不會被改動。

**案例二:團隊共用一個 repo。** 工作區裡的 `.mcp.json` 不要排除在全域之外就直接搬,因為它會對你所有專案生效。正確做法是把專案專用的 MCP 留在 repo 的 `.agents/` 目錄,並把團隊規則寫進 `AGENTS.md`。這樣四個工具(Claude Code、Codex、Cursor、Antigravity)都讀得到同一份規則。影片末尾的「四工具共存模板」也是這個想法。

**案例三:含 token 的 MCP 插件。** 若 `mcp_config.json` 宣告了 `${GITHUB_TOKEN}`,插件會預設 Disabled。正確流程是進 App 的 Plugins > Installed 填入 token 後才啟用。影片說明若跳過表單、直接強開含變數的插件,佔位字串會被原樣送到伺服端,導致連線失敗(影片口述,未在本機重現)。

**案例四:把 pre-commit 門禁搬成 hook。** 在 `.agents/hooks.json` 寫 `PreToolUse`,腳本內以 `exit 0` 並在 stdout 印 `{"decision": "deny", "reason": "..."}` 攔截危險命令。如果腳本逾時或非 0 退出,動作會放行。所以關鍵的安全檢查要自己確認腳本可正常執行。

**案例五:CI 改用無頭模式。** 原本 Codex 用 `codex exec --output-schema`,在 Antigravity 改為 `agy -p "<prompt>" --output-format json`。`--json-schema` 的參數格式官方頁沒寫,要先在本機試跑一次。

## 附錄:查證紀錄

**讀過的一手來源**

- 官方文件(以 WebFetch 讀取頁面內容,回傳的是擷取後的摘要;引用的字句為頁面原文):
  - [antigravity.google/docs](https://antigravity.google/docs)(索引頁,用來找到遷移頁的正確網址)
  - [plugins](https://antigravity.google/docs/plugins/)
  - [CLI 參考](https://antigravity.google/docs/cli-reference)
  - [migration/claude-code](https://antigravity.google/docs/migration/claude-code/)
  - [migration/codex](https://antigravity.google/docs/migration/codex/)
  - [migration/cursor](https://antigravity.google/docs/migration/cursor/)
  - [rules](https://antigravity.google/docs/rules/)
  - [hooks](https://antigravity.google/docs/hooks/)
  - [slash-commands](https://antigravity.google/docs/slash-commands/)
  - [customization-discovery](https://antigravity.google/docs/customization-discovery/)
- 官方 repo:`google-antigravity/antigravity-cli`(shallow clone,commit `09e22ec`,讀完後已刪除)。
  - README 全文讀完。
  - 此 repo 沒有遷移程式碼,只有 README、CHANGELOG、examples。
  - CHANGELOG 以關鍵字(`import`、`migrat`、`--force`、`--strict`、`64`、`PLUGIN_ROOT`)搜尋後讀相關條目,未逐行讀完 2,459 行。以上以行號引用。
- 影片截圖(4 張,見下方「截圖」)。

**失敗與限制**

- 幾個猜測的網址回 HTTP 404(`/docs/migrate-from-claude-code`、`/docs/migrate-from-codex`、`/docs/migrate-from-cursor`)。這是網址錯誤,不是拒絕存取。正確網址從索引頁找到,未再重試猜測。
- 搜尋結果只用來找網址,沒有當作證據。
- 第三方文章(developertoolkit、gist、memorylake)內容與官方頁不同(例如舊的 `.agent` 或 GEMINI.md 對應),未採用。
- 影片中的 demo 數字(例如 JSON 回傳的版本號、耗時、Token)只能當作影片示範,沒有在本機重現。

**截圖**

| 截圖 | 時間標籤 | 內容 |
|---|---|---|
| ![App 統一入口:/migrate-agent-settings](assets/yaha-antigravity-migration-guide-20261230/frame-1m35-slash-entry.png) | [1:35] | App 新對話,三來源(Claude Code、Codex、Cursor)與斜線入口 |
| ![確認清單:排除工作區 MCP、插件名 mig](assets/yaha-antigravity-migration-guide-20261230/frame-4m12-scope-warning-mig.png) | [4:12] | 工作區 `.mcp.json` 的全域生效警告,預設插件名 `migrated-settings (default)` |
| ![插件頁:5 個變數,預設 Disabled](assets/yaha-antigravity-migration-guide-20261230/frame-14m17-plugin-disabled-variables.png) | [14:17] | `mig` 插件 4 skills、1 agent、6 rules、7 MCP;偵測到 5 個變數,預設 Disabled |
| ![無頭模式:codex exec 對照 agy -p](assets/yaha-antigravity-migration-guide-20261230/frame-26m14-headless-agy-p.png) | [26:14] | `codex exec --output-schema` 對照 `agy -p --json-schema` |

## 相關筆記

- [[antigravity-cli-agy-hooks-plugins-headless-yaha]] — `agy plugin import claude`、hooks、無頭模式的 CLI 功能核實
- [[antigravity-project-lifecycle-google-ecosystem-hooks-fail-open-kele]] — 同樣的 fail-open hook 與 Remote Agent 預設權限
- [[antigravity-swarm-board-coordinator-verifier-sdk-source]] — `/swarm`、sidecar 與 SDK 的 workflow 原語
- [[cross-model-review-claude-codex-harness]] — Claude Code 與 Codex 共存的 harness 做法
- [[vibe-coding-stack-model-agent-workflow]] — 多工具協作的 agent 工作流

## 來源

- 影片:[The Ultimate Guide to Google Antigravity Migration](https://www.youtube.com/watch?v=uYAiOv4iTA4)(YAHA学堂,2026-12-30)
- 官方文件:
  - https://antigravity.google/docs
  - https://antigravity.google/docs/plugins/
  - https://antigravity.google/docs/cli-reference
  - https://antigravity.google/docs/migration/claude-code/
  - https://antigravity.google/docs/migration/codex/
  - https://antigravity.google/docs/migration/cursor/
  - https://antigravity.google/docs/rules/
  - https://antigravity.google/docs/hooks/
  - https://antigravity.google/docs/slash-commands/
  - https://antigravity.google/docs/customization-discovery/
- 官方 repo:https://github.com/google-antigravity/antigravity-cli(commit `09e22ec`;讀取的檔案:README.md、CHANGELOG.md)
