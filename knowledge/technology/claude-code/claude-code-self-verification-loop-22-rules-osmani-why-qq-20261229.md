# 別再當 AI 監工！Claude Code 自驗收閉環：影片拆解的規則與官方文件查證

> 來源影片:[別再當 AI 監工！Claude Code 自驗收閉環 22 條鐵律（Addy Osmani 76 萬瀏覽實戰全拆解）](https://www.youtube.com/watch?v=bNP1TlXZiRA)
> 頻道:為什麼叫QQ(Why QQ)｜上架:2026-12-29｜片長:10:26
> 字幕:官方 zh-Hans 字幕,含時間([m:ss]),本文已轉為繁體。時間標記一律取自字幕檔;YouTube 連結的 `t` = 標記時間減 10 秒。
> 查證範圍:影片宣稱的「Addy Osmani 原文」**未能取得**(見附錄),因此每條規則的「歸屬」一律未核實;表中判定針對規則內容與 Claude Code 功能描述,依 code.claude.com 官方文件核對。

## 重點整理

- **核心主張**:不要當「人肉監工」(每 5 分鐘盯一次、喂一步盯一步),而是把驗收做成閉環 —— 先定義可自動檢查的成功條件,讓 Claude 自己跑測試、啟動應用、修到通過,人只在閉環卡住時介入。
- **三個機制是影片的核心**:(1) **Stop Hook** 在 `.claude/settings.json` 掛測試指令,Claude 想收工時自動跑,失敗就以返回碼 2 拽回去修;(2) **驗收測試不可被改**,否則運動員能改裁判的尺;(3) **獨立的零上下文審查**(紅藍對抗),避免同一會話自己查自己、順著原有偏見驗證。
- **影片自稱 22 條實戰經驗**:字幕開場(0:20 前後)寫「團隊重度使用 Claude Code 的 22 條實戰經驗」。但口述沒有編號 1–22 的清單,投影片也只標 `PRINCIPLE #01` 等單頁編號;依口述拆出的**可執行條目共 30 條**(見下方規則表),與 22 無法一一對應。
- **官方文件能支撐的部分**:Stop Hook 與返回碼 2、8 次連續續跑上限、子代理的獨立上下文、`.worktreeinclude`、`autoMode` 設定、內建 `/verify` 與 `/ship` 指令、auto memory 會依使用者糾正寫筆記。**官方文件對不上或只部分支持的部分**:`/rewind` 的描述、`/verify` 與影片自建技能同名的命名風險、`soft_deny` 鍵名、`/btw` 與 `/schedule` 指令在讀到的文件中未出現。
![影片投影片:第一原則「Give the Goal, Not the Steps」,輸入為清晰目標與硬約束、自主探索實作路徑、端到端可運行交付(時間標記 1:06 附近)](assets/claude-code-self-verification-loop-22-rules-osmani-why-qq-20261229/bNP1TlXZiRA_69.jpg)

*圖:1:09 前後投影片,對應規則 1、2(影片的第一條反常識原則)。*

- **實用度**:影片把「每天最多幾十輪無意義返工」歸因於缺少自動驗收。這個論點在方法上合理,但數字(例如 3 輪、80 倍提速、388 個 PR)全部來自影片或投影片,未能獨立核實。

## 影片架構

| 時間標記 | 段落 | 重點 |
| :- | :- | :- |
| [0:00](https://www.youtube.com/watch?v=bNP1TlXZiRA&t=0s) | 開場與問題 | 盯 AI 寫程式只能看住 2–3 個視窗;要把 AI 調教到半天才需插手一兩次 |
| [0:24](https://www.youtube.com/watch?v=bNP1TlXZiRA&t=14s) | 示範專案 | 以 Addy Osmani 的 3D 滑雪遊戲 Shred 與 17 鏡頭、1400 幀預告片為例(影片宣稱) |
| [0:55](https://www.youtube.com/watch?v=bNP1TlXZiRA&t=45s) | 主旨 | 停止當人肉監工,給 AI 搭一套自驗收閉環 |
| [1:06](https://www.youtube.com/watch?v=bNP1TlXZiRA&t=56s) | 第一幕:破局 | 直接要完整結果、給硬指標與約束;修 Bug 時整包日誌丟給它 |
| [2:05](https://www.youtube.com/watch?v=bNP1TlXZiRA&t=115s) | 第二幕:對齊與基礎 | 動工前反向面試;一次只問一個架構問題;臨時 Artifact 校準主觀手感 |
| [2:55](https://www.youtube.com/watch?v=bNP1TlXZiRA&t=165s) | 應用可自啟、可測量 | 用 run-skill-generator 固化 verify 技能;留機器專用後門(固定種子、步進時鐘、自動駕駛) |
| [3:51](https://www.youtube.com/watch?v=bNP1TlXZiRA&t=231s) | 驗收鐵律 | 嚴禁 Claude 修改驗收測試本身 |
| [4:02](https://www.youtube.com/watch?v=bNP1TlXZiRA&t=232s) | 自動門:Stop Hook | 收工前自動跑測試;失敗返回碼 2 拽回;連續 8 次後強制結束;提示詞不要與門禁打架 |
| [4:50](https://www.youtube.com/watch?v=bNP1TlXZiRA&t=280s) | 深水區 Bug | 零上下文子代理做紅藍對抗;設上限,約 3 輪未收斂即人工介入 |
| [5:26](https://www.youtube.com/watch?v=bNP1TlXZiRA&t=316s) | 形式化與屬性測試 | TLA+ 模型檢查器、fast-check、Hypothesis;反例必須在真實程式碼中重現後才修 |
| [6:17](https://www.youtube.com/watch?v=bNP1TlXZiRA&t=367s) | 大活與並行 | 雲端跑重活、本機多 worktree 當收件箱、`.worktreeinclude` 帶入環境變數 |
| [7:06](https://www.youtube.com/watch?v=bNP1TlXZiRA&t=426s) | 安全圍欄 | Auto Mode 前設全域 soft_deny 與核心資料目錄的 Edit 拒絕規則 |
| [7:39](https://www.youtube.com/watch?v=bNP1TlXZiRA&t=449s) | 防失憶 | CLAUDE.md 壓在 200 行內;NOTES.md 記架構取捨;/btw 隔離支線、/rewind 回滾 |
| [8:18](https://www.youtube.com/watch?v=bNP1TlXZiRA&t=488s) | 交付最後一公里 | 讓 Claude 寫插件;/schedule 定時任務;/ship 提 PR 前先查 git status |
| [8:54](https://www.youtube.com/watch?v=bNP1TlXZiRA&t=524s) | 審閱長 diff | 先反問三個問題:哪處最難回滾、每處跑了什麼驗證、哪些邊界未測 |
| [9:45](https://www.youtube.com/watch?v=bNP1TlXZiRA&t=575s) | 平民三步 | 固化 /verify、本地輕量 Stop Hook、CLAUDE.md 與 NOTES.md 精簡配套 |
| [10:08](https://www.youtube.com/watch?v=bNP1TlXZiRA&t=598s) | 收尾 | Claude 卡住時,先問它缺了哪個資訊,再補上 |

## 22 條規則與查證

判定說明:**已核實** = 規則所指的 Claude Code 功能或事實有官方文件支持;**需修正** = 官方文件與影片說法有出入或需更正命名;**未能核實** = 原文與官方文件都無法確認。「歸屬 Osmani」一項全部未能核實(見附錄)。

影片口述的條目超過 22 條,以下逐條列出(30 條),方便比對。

| # | 規則(簡述) | 時間標記 | 判定 | 依據 |
| :- | :- | :- | :- | :- |
| 1 | 直接要完整結果,放開實作路徑 | 1:06 | 未能核實 | 提示詞策略,官方文件無對應機制;原文未取得 |
| 2 | 只給硬指標與約束邊界(效能、輸出一致、測試全過) | 1:32 | 未能核實 | 同上;影片的 3.2 秒→40 毫秒數字無獨立來源 |
| 3 | 修 Bug 時整包崩潰日誌丟給它,聚類根因、批次重現 | 1:50 | 未能核實 | 實務做法,無官方對應 |
| 4 | 動工前先讀 repo,列出不明確處(反向面試) | 2:10 | 未能核實 | 實務做法;無官方對應 |
| 5 | 一次只問一個會改架構的問題 | 2:13 | 未能核實 | 同上 |
| 6 | 每個問題附上你的最佳猜測 | 2:15 | 未能核實 | 同上 |
| 7 | 偏離預案寫入 implementation-notes 文件 | 2:21 | 未能核實 | 自訂文件名,非內建機制 |
| 8 | 主觀手感用臨時 Artifact 預覽加參數滑桿,再複製成 Prompt | 2:31 | 未能核實 | 官方設定頁提到 Artifact 工具(`enableArtifact`)存在;「複製為 Prompt」按鈕細節未核實 |
| 9 | 把應用改造成 Claude 能啟動、能操作、能測量 | 2:55 | 未能核實 | 工程實務;無官方對應 |
| 10 | 用 run-skill-generator 把啟動與冒煙驗證固化成 verify 技能存進 repo | 3:03 | 需修正 | 官方文件已有內建 `/verify` 指令(建置並執行應用以確認修改)。影片把 verify 寫成自建技能,命名與內建同名,建議改名避免混淆。`run-skill-generator` 未能核實 |
| 11 | 應用留機器專用後門(固定隨機種子、步進時鐘、自動駕駛、無頭測試) | 3:21 | 未能核實 | 應用設計做法,非 Claude Code 功能 |
| 12 | 嚴禁 Claude 修改驗收測試本身 | 3:51 | 未能核實 | 實務原則;官方文件無此內建鎖定機制 |
| 13 | Stop Hook:收工前自動跑測試,失敗返回碼 2 拽回修正 | 4:02 | 已核實 | hooks 文件:`Stop` 事件的 exit code 2「Prevents Claude from stopping, continues the conversation」;共享設定放 `.claude/settings.json` |
| 14 | 連續拦截 8 次後,第 9 次強制結束回合 | 4:33 | 已核實 | hooks 文件 Stop input:「after stop hooks have continued the turn eight times in a row, Claude Code overrides the next block and ends the turn」;計數在每次工具呼叫時重置;上限可用 `CLAUDE_CODE_STOP_HOOK_BLOCK_CAP` 調整(影片未提) |
| 15 | 提示詞限制與 Stop Hook 不要打架;測試套件重就只掛核心冒煙 | 4:16 | 未能核實 | 實務建議;與第 14 條的上限機制相容,但「打架」情境屬影片案例 |
| 16 | 證偽式審查:開零上下文子代理做紅藍對抗 | 4:50 | 已核實 | 子代理文件:「Each subagent starts with a fresh, isolated context window. It doesn't see your conversation history」;可用 `tools` 限制工具 |
| 17 | 對抗設上限,約 3 輪未收斂即人工介入 | 5:15 | 未能核實 | 數字來自影片;官方無對應規定 |
| 18 | 形式化或屬性測試(TLA+、fast-check、Hypothesis),用白話寫不變量 | 5:26 | 未能核實 | 第三方工具與方法,非 Claude Code 功能 |
| 19 | 反例必須在真實程式碼中重現後才修 | 6:11 | 未能核實 | 實務原則 |
| 20 | 重活丟雲端,本機多 worktree 當收件箱;`.worktreeinclude` 帶入環境變數 | 6:17 | 已核實 | worktrees 文件:`.worktreeinclude` 使用 gitignore 語法,複製「gitignored」且符合 pattern 的檔案(如 `.env`);雲端會話存在。「每分支獨立端口與資料庫」屬實務建議,未核實 |
| 21 | Auto Mode 前扎緊圍欄:全域 soft_deny 擋危險終端指令,repo 內對核心資料目錄加 Edit 拒絕規則 | 7:06 | 需修正 | 設定參考有 `autoMode`(「Add your own allow and deny rules to the auto mode classifier」)與 `autoMode.classifyAllShell`;讀到的段落未出現 `soft_deny` 鍵名,應以 `autoMode` 為準。權限 `Read`/`Edit` 拒絕規則的機制已核實 |
| 22 | 防失憶:根目錄 CLAUDE.md 壓在 200 行內 | 7:41 | 未能核實 | 官方 memory 文件讀取被截斷,未找到 200 行建議的原文;影片投影片中的紅線為影片作者的說法 |
| 23 | 長任務實時維護 NOTES.md,記架構取捨與禁改紅線,壓縮後第一時間重讀 | 7:53 | 未能核實 | 實務慣例;官方 auto memory 只說明 Claude 會依糾正自動寫筆記,未提 NOTES.md |
| 24 | 同一錯誤糾正兩次,立刻提煉成規則寫進文件 | 8:03 | 已核實 | memory 文件:auto memory 是「notes Claude writes itself based on your corrections and preferences」;手動寫規則則是 CLAUDE.md |
| 25 | 支線閒聊用 /btw 隔離;走彎路用 /rewind 回滾,別在主線污染上下文 | 8:07 | 需修正 | /rewind 文件描述為「restores only the files Claude had already edited」,即還原檔案,未描述清理對話上下文;/btw 在讀到的指令文件中未出現 |
| 26 | 請 Claude 替高頻工具寫插件(上下文餘量、高危指令前的 Blast Radius 預覽) | 8:18 | 未能核實 | Claude 自寫插件之功能未核實;Blast Radius 與上下文餘量顯示為影片展示 |
| 27 | 用 /schedule 設雲端定時任務;用 /ship 自動提 PR、盯 CI | 8:31 | 未能核實 | `/ship` 在官方指令文件中存在(內建,可與同名自訂 skill 衝突);`/schedule` 在讀到的文字中未出現,行為細節未核實 |
| 28 | 改完先跑 git status 清臨時檔;ship 只按檔名掃密鑰,分支保護不可省 | 8:40 | 未能核實 | 影片自述的 ship 行為未在讀到的文件中核實;分支保護為一般 git 實務 |
| 29 | 審閱長 diff:先反問三題(最難回滾處、每處驗證、未測或自行決定的邊界) | 8:54 | 未能核實 | 實務做法,無官方對應 |
| 30 | 卡住時先問 Claude 缺了什麼資訊,再補上 | 10:08 | 未能核實 | 實務做法,無官方對應 |

## 應用案例

**案例一:在專案設定掛 Stop Hook(對應規則 13、14)**

影片投影片的示意設定如下(以 `npm test` 為例;實際格式請以官方 hooks 文件為準):

```json
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          { "type": "command", "command": "npm test" }
        ]
      }
    ]
  }
}
```

流程:Claude 寫完程式想收工 → Stop Hook 跑 `npm test` → 失敗時以返回碼 2 把錯誤丟回,Claude 接著修 → 測試通過才真正結束。若連續 8 次都被擋,第 9 次會被強制結束,因此測試套件要輕,只放核心冒煙測試。

![影片投影片:在 .claude/settings.json 掛 Stop Hook,收工前強制過檢(時間標記 4:02 附近)](assets/claude-code-self-verification-loop-22-rules-osmani-why-qq-20261229/bNP1TlXZiRA_242.jpg)

*圖:4:02 前後投影片(影片標示原圖為 Addy Osmani 的 Stop Hook 圖示,原文未能核實)。畫面中的「連續被拒 8 次後第 9 次結束回合」與官方文件的上限行為一致。*

**案例二:把驗收指令固化成 `/verify`(對應規則 9、10)**

影片的第一步是「花 30 秒把啟動命令、測試端口、登入態固化成可複用技能」。官方文件有內建的 `/verify`:建置並執行應用,確認修改是否如預期,而不是只跑測試或型別檢查。自建技能若也叫 verify,就會與內建指令同名,建議改成 `smoke-verify` 之類的名稱。

![影片投影片:第一步,花 30 秒固化 .claude/skills/verify(時間標記 9:47 附近)](assets/claude-code-self-verification-loop-22-rules-osmani-why-qq-20261229/bNP1TlXZiRA_587.jpg)

*圖:9:47 前後投影片,列出「啟動命令、測試端口、登入態」三項要固化的內容。*

**案例三:限制子代理的工具,做證偽式審查(對應規則 16)**

子代理以 Markdown 檔加 YAML frontmatter 定義,例如放在 `.claude/agents/`(官方文件範例):

```yaml
---
name: safe-researcher
description: Research agent with restricted capabilities
tools: Read, Grep, Glob, Bash
---
```

審查代理拿到的是全新上下文(看不到開發會話的對話歷史),任務只有「找出能讓應用失效的反例」。注意官方文件提醒:Bash 仍能寫檔,要擋特定指令需另加 Bash 拒絕規則。

**案例四:多 worktree 收件箱加環境檔(對應規則 20)**

官方文件的 `.worktreeinclude` 範例:

```text
.env
.env.local
config/secrets.json
```

每個新 worktree 建立時,這三個被 gitignore 的檔案會自動複製過去,避免並行會話因缺環境變數而失敗。

**案例五:把返工原因寫進規則(對應規則 22、24)**

同一個錯誤被糾正兩次,就寫進 CLAUDE.md 或要求 Claude 寫入 auto memory。影片投影片把 CLAUDE.md 的紅線畫在 200 行:200 行內高權重嚴格執行,超過後指令互相稀釋。官方 memory 文件的 200 行原文本次未能讀到,因此只建議「保持精簡」,不把 200 行當成官方數字引用。

![影片投影片:CLAUDE.md 行數紅線,0–200 行為高權重嚴格執行,超過後指令互相稀釋(時間標記 7:41 附近)](assets/claude-code-self-verification-loop-22-rules-osmani-why-qq-20261229/bNP1TlXZiRA_461.jpg)

*圖:7:41 前後投影片,對應規則 22。200 行為影片作者的說法,未能核實。*

## 附錄：查證紀錄

**一、Addy Osmani 原文（未能核實）**

- 嘗試 Osmani 部落格索引 `https://addyosmani.com/blog/`(已讀):首頁列出的 2026 年文章包括 *Agentic Code Review*(2026-06-15)、*Agentic Code Quality*(2026-08-08)、*Brownfield Agentic Engineering*(2026-09-14)、*Practical Loop Engineering*(2026-08-14)等,**沒有「22 條」或「Claude Code 自驗收」的文章**。最接近的是 *Agentic Code Review* 與 *Agentic Code Quality*,但未開啟全文。
- X 平台未嘗試:搜尋未提供可直接開啟的 post 連結,且依任務規定,若遇 402/403 即記為未能核實。
- 搜尋摘要(未開啟原文,**不計入查證**):多篇第三方文章稱 Osmani 的 Claude Code 工作流為「10 條規則/10 個技巧」,並提到 `verify` 技能與錄影證明;影片所稱的「22 條」與「76 萬瀏覽」無法從這些摘要對應。
- 結論:影片標題的 22 條、76 萬瀏覽、兩篇長文,**全部未能核實**。

**二、影片內的數字與陳述(未能核實,不計入規則表)**

- 「76 萬瀏覽」、「兩篇刷屏長文」:未能核實(見上)。
- 「3.2 秒壓到 40 毫秒、提速 80 倍」、「三個性能瓶頸」:示範數據,無獨立來源。
- 「Boris Cherny 每天自動跑、跨倉庫 388 個 PR、審核合併 180 個」:未能核實。
- 「Boris Cherny 用 Lean 抓出 Agent SDK 的 16 個漏洞」(影片第 6:05–6:10 附近):未能核實。
- 「Option 點擊分屏」、「手機上用 rc 遠控」:未在讀到的官方段落中核實;`rc`/遠端控制在官方文件中僅以「Remote Control」概念出現。
- 「上下文 40 萬 token 自動摘要」:未核實。

**三、官方文件讀取範圍與限制**

- `code.claude.com/docs/en/hooks`:讀取約 30 萬字元中的大部分段落,包括 Stop input 段的 8 次續跑上限;Stop decision control 段在分段讀取中未單獨出現,但事件表與返回碼行為已核實。
- `code.claude.com/docs/en/memory`:讀取被截斷,未找到「200 行」與「compact 後重載 CLAUDE.md」的原文,因此相關規則標未能核實。
- `code.claude.com/docs/en/slash-commands`:前段已讀;`/goal`、`/btw`、`/schedule`、`/rc`、`/clear` 在讀到的文字中未出現。
- `code.claude.com/docs/en/settings-reference`:只讀前 10 萬字元;`autoMode` 的子鍵未完整看到,`soft_deny` 未能確認。
- `code.claude.com/docs/en/settings`、`worktrees`:完整讀取。
- `code.claude.com/docs/en/sub-agents`:前 10 萬字元,足以確認 context 隔離與 `tools` 欄位。
- 未有任何站台回 403 或拒絕;未嘗試繞過。

**四、影片截圖**

從影片抽取 4 張投影片截圖(1:09、4:02、7:41、9:47 附近)。投影片為影片作者的製作內容,用於對照字幕,不視為原文證據。

## 相關筆記

- [[claude-code-hooks-complete-guide]]:Stop、PreToolUse 等 Hook 的完整說明與官方事件表,本文第 13、14 條的 Hook 行為以此為背景。
- [[claude-code-advanced-configs-context-and-interruptions-yaha]]:上下文與中斷處理,對應影片的防失憶與 /rewind 段。
- [[claude-md-cut-82-percent-and-maintain-it]]:CLAUDE.md 精簡與維護,對應影片的 200 行建議。
- [[claude-md-from-zero-to-mastery]]:CLAUDE.md 從入門到進階的寫法。
- [[claude-code-30-hidden-shortcuts]]:Claude Code 隱藏快捷與指令整理,可作為本文指令類規則的延伸閱讀。
- [[claude-code-rethinking-best-practices-reversible-checkpoints-lydia-hallie-adam-lil]]:可還原檢查點與審閱的最佳實務。

## 來源

本文實際讀取的來源(全文或已讀的段落):

- 影片:https://www.youtube.com/watch?v=bNP1TlXZiRA(官方 zh-Hans 字幕檔與投影片截圖)
- Addy Osmani 部落格索引:https://addyosmani.com/blog/(僅首頁摘要列表,未開啟任何文章內文)
- Claude Code Hooks:https://code.claude.com/docs/en/hooks
- Claude Code 指令:https://code.claude.com/docs/en/slash-commands(部分)
- Claude Code 設定檔:https://code.claude.com/docs/en/settings
- Claude Code 設定參考:https://code.claude.com/docs/en/settings-reference(部分)
- Claude Code 子代理:https://code.claude.com/docs/en/sub-agents(部分)
- Claude Code 記憶(CLAUDE.md 與 auto memory):https://code.claude.com/docs/en/memory(截斷,部分)
- Claude Code worktree:https://code.claude.com/docs/en/worktrees

僅搜尋摘要、未開啟、未計入查證的來源:Towards AI 與 MindStudio 等第三方文章(摘要中提到 Osmani 的規則與 `verify` 技能)。
