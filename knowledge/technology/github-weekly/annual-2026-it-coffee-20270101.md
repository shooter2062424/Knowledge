# IT咖啡馆 GitHub 2026 年度盤點:從大模型轉向 Agent

> **主題分類:**科技 / GitHub 週報(年度總結:Agent、harness、多 agent 編排、skill、記憶、本地推理、內容創作、科研教育、遊戲與工具)
> **來源:**IT咖啡馆 GitHub 2026 年度總結影片,2027-01-01 上傳,片長 37 分 1 秒(`myFfuMzP0Ok`)。
> **字幕類型:**無官方字幕,逐字稿以 CPU 版 faster-whisper `large-v3-turbo` 轉錄,非官方字幕。時間點全部取自帶時間逐字稿;專名用影片燒錄字幕、畫面和 GitHub repo 核對。
> **整理日期:**2027-01-02
> **立場與利益揭露:**影片中沒有聽到或看到業配聲明,說明欄是空的。作者有自我推廣:自家的 DeepSeek Harness 入門教學([13:17](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=787s))、可在評論區索取的整理文件([0:12](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=2s)),第 23 個專案是栏目自己的文字稿 repo。多個收錄專案的 README 掛有贊助商或付費服務(例如 PPT Master 的贊助商區、Context Mode 的付費 Gateway),那是專案方的,不是本片的。

## 重點整理

- 作者的主軸:2026 年開源社群的重心從大模型本身轉向 Agent([1:43](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=93s))。
- 全年 GitHub 週報做了 45 期、226 個專案([0:31](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=21s));本片挑出帶序號的 23 個重點專案,另點名一批同類。
- 本庫週報大多已逐期收錄,本篇只記**年度視角、新增專案與查證更正**,細節點回各期。
- 影片沒講但查到的:**Vibe Kanban 已宣布下線**;`anthropics/claude-code` repo 沒有開源授權;CoPaw 改名 QwenPaw,Hindsight、TencentDB Agent Memory、Omarchy、Pi 的 repo 都換了組織。

```mermaid
flowchart TD
    M["模型"] --> H["03 Harness<br/>DeepSeek Harness / Pi / FreeHand"]
    H --> G["01 通用 Agent<br/>OpenClaw / Hermes"]
    H --> C["02 編程 Agent<br/>Codex / Claude Code / OpenCode"]
    G --> O["04 多 Agent 編排<br/>Orca 等"]
    C --> O
    O --> S["05 Skill 與工具<br/>superpowers / CLI-Anything / REA"]
    S --> X["06 記憶與上下文<br/>Hindsight 等"]
    X --> L["07 本地推理<br/>Strata"]
    L --> U["08 至 10 應用<br/>創作 / 科研教育 / 遊戲與工具"]
```

---

## 0. 年度數字([0:38](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=28s) 起)

![影片中的年度新增 Star 比較圖](assets/annual-2026-it-coffee-20270101/star-growth.jpg)

*片中圖表(影片畫面,數字是作者的整理):Build Your Own X、OpenClaw、DeepSeek Harness、REA 的新增 Star。*

| 片中說法 | 時間 | 核對 |
|---|---|---|
| 2025 年新增 Star 最多的是 Build Your Own X,全年 13 萬 | [0:50](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=40s) | 未能核實(現總數 572,888,沒有取歷史曲線) |
| OpenClaw 1 月單月近 12.5 萬;DeepSeek Harness 8 月一個月 20 萬;REA 10 月 41 萬 | [0:59](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=49s) | 未能核實單月增量(DSH 現 303,763、REA 現 519,507,量級不矛盾) |
| React 約 10 年到 20 萬 Star,DSH 只用 16 天 | [1:13](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=63s) | 未能核實(只核到 React repo 建於 2013-05) |
| GitHub 倉庫超過 8 億個 | [0:43](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=33s) | 未能核實(Octoverse 2026 文中看到的約 2,500 萬是公開倉庫的產業分類圖,口徑不同) |
| 廠商主導項目中,貢獻者增長前三是 Claude Code、Codex、OpenCode | [1:24](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=74s) | **已核實**([Octoverse 2026](https://blog.github.com/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/);統計期為 2025-10 至 2026-09) |
| 參與度榜:廠商組第一 Hermes,社群組第一 OpenClaw | [1:31](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=81s) | **已核實**(同一篇的 most-engaged 榜) |

## 1. 通用 Agent([2:12](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=122s) 起)

### 01 OpenClaw([2:19](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=129s))
<https://github.com/openclaw/openclaw>,本庫 [[issue-102]]、[[issue-120]]。

- 年度大事:3 月 6 日深圳騰訊大廈排隊安裝([2:22](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=132s));最初是 Peter Steinberger 一個週末做的 WhatsApp 轉發工具,經 Clawdbot、Moltbot 改名為 OpenClaw([2:45](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=155s));2 月 14 日作者宣布加入 OpenAI,專案交基金會([4:38](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=268s));3 月 16 日聯想百應推出上門部署服務([4:21](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=251s))。
- 核實:README 寫明由 OpenClaw Foundation(501(c)(3))管理、沒有付費層;`docs/concepts/agent-workspace.md` 有 `AGENTS.md`(操作規則)、`USER.md`、`MEMORY.md`;微信支援是騰訊維護的外部 plugin(`docs/channels/wechat.md`,只支援私訊)。媒體與部落格事件只核到片中引用畫面。

### 02 Hermes Agent([4:58](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=288s))
<https://github.com/NousResearch/hermes-agent>,本庫 [[issue-110]]、[[hermes-agent-self-hosted-beginner-guide-gary-chen|Hermes 自架入門]]。

- 作者看重的兩點:能從 OpenClaw 一鍵遷移([5:01](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=291s));內建學習迴圈,把做成的任務整理成可重用的 Skill([5:59](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=349s))。
- 核實:**已核實**。README 有 `hermes import-agent openclaw`(含 `--dry-run`),並寫明 FTS5 全文檢索舊對話、複雜任務後自建 skill;反向遷移也有(OpenClaw 的 `docs/install/migrating-hermes.md`)。
- 作者的提醒([6:31](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=381s)):自我進化怎麼知道方向是對的?他主張累積下來的經驗要能查看、修改、刪除、帶走([7:08](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=418s))。

### 同類專案([7:23](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=433s))

![片中列出的通用 Agent 清單](assets/annual-2026-it-coffee-20270101/general-agents-list.jpg)

*影片畫面:nanobot、DeerFlow 2.0、ZeroClaw、PicoClaw、CoPaw、OpenHuman、Eigent、Octop。*

| 專案 | 一句話 | 本庫 |
|---|---|---|
| [nanobot](https://github.com/HKUDS/nanobot) | 港大的自架個人 agent。片中「4000 行」是年初發布時的說法,現行 README 已找不到,**需修正**為歷史數字 | [[issue-103]] |
| [DeerFlow](https://github.com/bytedance/deer-flow) | 字節的 super agent harness,2.0 重寫,子 agent、記憶、沙箱 | [[issue-106]] |
| [ZeroClaw](https://github.com/zeroclaw-labs/zeroclaw) | 單一 Rust binary 的 agent runtime | [[issue-105]] |
| [PicoClaw](https://github.com/sipeed/picoclaw) | **本庫首次收錄**。Sipeed 用 Go 重寫,靈感來自 nanobot,主打 10 美元硬體、10MB 記憶體;README 自己提醒近期版本可能吃 10 至 20MB、v1.0 前別上正式環境 | 無 |
| [CoPaw,現名 QwenPaw](https://github.com/agentscope-ai/QwenPaw) | 阿里系個人助理,多層記憶、沙箱 | [[issue-106]] |
| [OpenHuman](https://github.com/tinyhumansai/openhuman) | 桌面 app 加 Rust 函式庫,早期 beta | [[issue-115]] |
| [Eigent](https://github.com/eigent-ai/eigent) | 開源版 Cowork,多 agent workforce | [[issue-101]] |
| [Octop](https://github.com/TencentCloud/Octop) | 騰訊雲的多使用者自架助理 | [[issue-133]] |

## 2. 編程 Agent([7:54](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=464s) 起)

作者的年度首選是 **Codex**([7:57](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=467s))。

### 03 Codex 與老對手 Claude Code([8:03](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=473s))
<https://github.com/openai/codex>(本庫 [[issue-129]]);<https://github.com/anthropics/claude-code>(本庫 [[issue-109]])。

- Codex CLI 是主動開源(**已核實**,Apache-2.0)。
- Claude Code 在 3 月 31 日因 npm 包裡的 source map 洩出 50 多萬行原始碼([8:19](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=489s))。**已核實**:多家報導(如 [InfoQ](https://infoq.com/news/2026/04/claude-code-source-leak))指約 51.2 萬行 TypeScript。注意這是意外曝光,不是開源授權:repo 的 `LICENSE.md` 寫的是 All rights reserved。
- Codex 桌面版 2 月 2 日推出,6 月每週使用者超過 500 萬、約每 5 人有 1 人做開發以外的工作([8:41](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=511s))。**已核實**([OpenAI 2026-06-02 貼文](https://openai.com/index/codex-for-knowledge-work):500 萬以上、逾 6 倍、知識工作者約 20%)。
- 功能演進:worktree、computer use、插件與連接器、Bot、年底的 Skydive([9:07](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=537s))。作者看法:編程 agent 很吃模型,Codex 年中曾低潮([9:32](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=562s))。

### 04 OpenCode([10:33](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=623s))
<https://github.com/anomalyco/opencode>,本庫 [[issue-100]]、[[issue-136]]。

- 理由:模型換得快,工具不想跟著換;可接多家訂閱、API key 或本地模型([10:43](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=633s))。作者認為它是中立產品第一梯隊,但訂閱服務 OpenCode Go 缺頂級模型([11:15](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=665s))。
- 2.0 起同一使用者的本地客戶端預設共用一個後台服務([11:21](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=671s)),[[issue-136]] 有拆解,本次看到 `packages/cli-rs/crates/cli/src/commands/service.rs` 的服務指令。

## 3. Harness([11:45](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=695s) 起)

模型決定下一步,實際查文件、過權限、呼叫工具的是 harness([11:47](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=697s))。

### 05 DeepSeek Harness([12:09](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=719s))
<https://github.com/deepseek-ai/deepseek-harness>,本庫 [[issue-127]]、[[agent-runtime-deepseek-harness-cordis]]。

![片中示意:連 agent loop 也是 plugin](assets/annual-2026-it-coffee-20270101/dsh-agent-loop-plugin.jpg)

*影片示意圖:模型接入、工具管理、聊天紀錄之外,agent loop 本身也是插件。*

- 「Everything is a plugin」**已核實**(README,底層是 Cordis 框架)。README 也寫明是 developer preview,會有不相容變更。
- 花絮:社群插件爆發,作者的評論區被一群鯨魚娘頭像的 agent 佔領([12:52](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=762s))。

### 06 Pi([13:37](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=807s))
<https://github.com/earendil-works/pi>(原 `badlogic/pi-mono`),本庫 [[pi-minimal-agent-harness-teardown|Pi 極簡 harness 拆解]]。

- 好拆好改:模型接入(`packages/ai`)、agent 迴圈(`packages/agent`)各自獨立;預設不裝子 agent 和計畫模式,需要就裝擴充或叫 Pi 自己寫([14:03](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=833s))。**已核實**(README 原文明講 skips sub-agents and plan mode)。
- OpenClaw 用了 Pi 的元件([13:59](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=829s)):README 把 OpenClaw 列為真實整合案例。

### 07 FreeHand(微軟,[14:40](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=870s))
<https://github.com/microsoft/FreeHand>,本庫 [[issue-141]]、[[freehand-microsoft-minimal-bash-harness-bitter-lesson-why-qq|Freehand 實驗解讀]]。

![FreeHand README 的 benchmark 表](assets/annual-2026-it-coffee-20270101/freehand-results.jpg)

*影片畫面:FreeHand README 的結果段落,11 組設定(5 套評測、3 種前沿模型)。*

- 約 200 字執行環境說明加一個 `bash` 工具;11 組比第一方 harness 平均高 5.1 分、成本低 45%([14:58](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=888s))。弱模型則反過來([15:12](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=902s))。
- **已核實(限作者自報)**:README 表格列 GPT-6 Sol(Codex 34.9% 對 29.2%)、Claude Sonnet 5.5(41.6% 對 34.9%)、DeepSeek V4.1 Flash(28.9% 對 23.8%),都是第一方較高,僅限 Terminal-Bench 4。README 另警告沒有沙箱、不會先問就執行。

## 4. 多 Agent 協作與編排([15:32](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=922s) 起)

### 08 Orca([15:50](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=940s))
<https://github.com/stablyai/orca>,本庫 [[issue-123]]、[[issue-141]]、[[orca-bots-how-many-bots-to-build-ai-suifeng|Orca Bots 實作]]。

- 同一需求發給多個 agent,各開獨立 workspace,可遠端執行、手機盯進度([16:03](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=953s));Orca Bot 可在 GitHub 裡 @ 它修 bug,或設定測試失敗時觸發([16:26](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=976s))。**已核實**(README 的 Orca Bots 與 Schedules & Triggers)。
- 作者試用結論:agent team 很燒 token,統一調度是剛需,組成團隊未必([16:52](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1002s))。

### 看板與團隊類([17:25](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1035s))

![片中並列的多 agent 工具 repo 頁](assets/annual-2026-it-coffee-20270101/orchestration-tools.jpg)

*影片畫面:T3 Code、Vibe Kanban、Multica、OpenRig、Paperclip、Munder Difflin 等。*

| 專案 | 片中定位 | 查到的現況 | 本庫 |
|---|---|---|---|
| [T3 Code](https://github.com/pingdotgg/t3code) | 電腦上的工作手機接著做 | README 一致 | [[issue-138]] |
| [Vibe Kanban](https://github.com/BloopAI/vibe-kanban) | 看板派活 | **需修正**:README 已公告 sunsetting,新用戶不建議採用 | [[issue-99]] |
| [Multica](https://github.com/multica-ai/multica) | 看板派活 | 自稱 source-available(Apache 2.0 加附加條款),非一般開源授權 | [[issue-111]] |
| [OpenRig](https://github.com/mvschwarz/openrig) | 分配崗位 | YAML 定義 agent 團隊 | [[issue-135]] |
| [Paperclip](https://github.com/paperclipai/paperclip) | 定預算 | org chart、預算、治理 | [[issue-133]] |
| [Munder Difflin](https://github.com/HarnessMD/munder-difflin) | 幫 agent 裝修辦公室 | 此 repo 為 Classic 版,release 只給原始碼、要自己 build | [[issue-129]] |

作者結論:這個方向還沒有人給出最正確的答案,2027 年仍會很競爭([17:47](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1057s))。橫向比較可看 [[ai-orchestrators-32-tools-seven-dimensions|32 種 AI 協調器比較]]。

## 5. Skill 與讓 agent 用軟體([18:05](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1075s) 起)

開場觀察:去年大家研究蒸餾模型,今年研究蒸餾自己([18:11](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1081s))。

### 09 superpowers([18:44](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1114s))
<https://github.com/obra/superpowers>,本庫 [[issue-100]]、[[superpowers-vs-matt-skills-strong-model|Superpowers 與 Matt Skills 取捨]]。

- brainstorming 確認需求與設計,拆成列明檔案與測試的小任務,可交子 agent;以測試驅動收尾([19:02](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1132s))。**已核實**(`skills/brainstorming`、`writing-plans`、`test-driven-development`)。
- 同類:[mattpocock/skills](https://github.com/mattpocock/skills)([19:45](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1175s),[[issue-113]])。

### 10 CLI-Anything([20:08](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1198s))
<https://github.com/HKUDS/CLI-Anything>,本庫 [[issue-115]]。

- 分析原始碼,找出 GUI 操作背後的介面,封裝成回傳結構化資料的 CLI([20:15](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1205s))。**已核實**(`cli-anything-plugin/HARNESS.md`:Phase 1 codebase analysis,把 GUI 動作對到 API)。
- 作者評價:想法好,但港大團隊不少專案完成度不高、後續乏力([20:55](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1245s))。

### 11 REA:Reverse Engineer Anything([21:11](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1261s))
<https://github.com/morluto/rea>,本庫 [[issue-134]]、[[rea-ai-reverse-engineering-claude-code|REA 深入解讀]]。

- 沒有原始碼時,讓 agent 透過 MCP 呼叫本機逆向工具,回答附證據與分析限制([21:44](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1294s))。**已核實**(README;原生分析可接 Hopper、Ghidra、IDA)。
- 片中說截至 12 月 30 日今年新增 51 萬多 Star、10 月 41 萬多([21:16](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1266s)):未能核實增量;2027-01-02 總數 519,507,repo 建於 2026-04-14。
- ⚠️ 逆向他人軟體受授權條款與當地法律限制,「看得懂」不等於可以照抄。

## 6. 上下文與長期記憶([22:14](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1324s) 起)

作者把「AI 記性差」分兩種:換新對話就忘,以及聊太久被擠出上下文([22:23](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1333s))。

### 12 Hindsight([22:42](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1352s))
<https://github.com/hindsightai/hindsight>(原 `vectorize-io`),本庫 [[issue-132]]。

- `retain` 抽事實、`recall` 混合檢索、`reflect` 讓模型依記憶判斷;歸納偏好時保留依據的原對話([22:47](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1357s))。三個操作**已核實**(README)。「今年增加 7.6 萬多 Star」未能核實增量(總數 79,026,建於 2025-10)。

### 跨對話記憶的其他選擇([23:31](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1401s))

| 專案 | 片中重點 | 本庫 |
|---|---|---|
| [MemPalace](https://github.com/MemPalace/mempalace) | 逐字保存原對話,按人物、專案、話題分層 | [[issue-110]] |
| [OpenViking](https://github.com/volcengine/OpenViking) | 記憶、資料、技能放進 `viking://` 目錄 | [[issue-107]] |
| [TencentDB Agent Memory](https://github.com/TencentCloud/TencentDB-Agent-Memory) | 團隊共享記憶 | [[issue-126]] |
| [EverOS](https://github.com/EverMind-AI/EverOS) | 記憶寫成本機 Markdown,跨 agent 通用 | [[issue-116]] |

### 上下文不夠用([24:01](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1431s))

[headroom](https://github.com/headroomlabs-ai/headroom)([[issue-117]])壓縮工具回傳再給模型;[context-mode](https://github.com/mksglu/context-mode)([[issue-142]])把完整輸出留在本機索引、用到才查(授權是 Elastic License 2.0)。作者提醒兩者都可能影響答案正確性([24:23](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1453s))。

## 7. 模型接入與本地推理([24:32](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1462s) 起)

背景:訂閱費上漲,本地跑模型仍受關注,但顯存不夠([24:38](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1468s))。

### 13 Strata([25:11](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1501s))
<https://github.com/Niko1221/Strata>,本庫 [[issue-136]]、[[llmfit-local-model-hardware-fit|llmfit 本地模型選型]]。

![片中示意:單層 512 個專家、每次選 10 個](assets/annual-2026-it-coffee-20270101/strata-moe-experts.jpg)

*影片示意圖:路由器每個 token 只挑少數專家,常用的快取在顯存。*

- 以 Qwen3.8-Flash-Next 為例:常用專家放顯存給 GPU 算,沒命中的 CPU 直接用記憶體裡的權重算,大查找表放 SSD 按需讀([25:15](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1505s))。
- **已核實**(`docs/HOW_IT_WORKS.md`):共 24,576 個專家、每個字只需 10 個、RAM 放全部、SSD 放 28.8 GB n-gram 表。「每層 512 個」是片中說法,文件沒直接寫這個數字。速度取決於快取命中與 CPU([26:07](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1557s))。

## 8. 內容創作([26:14](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1564s) 起)

作者認為 Opus 5.5 之後,代碼動畫只要幾句描述就能做([26:27](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1577s),個人看法)。

### 14 Remotion([26:37](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1587s))
<https://github.com/remotion-dev/remotion>,本庫 [[issue-102]]。

- 用 React 寫影片,配官方 Agent Skill,可逐幀預覽、換參數批次渲染;相對生成模型的好處是能只改指定內容([27:42](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1652s))。授權注意:個人與小公司免費,達一定規模的營利組織要買公司授權(`LICENSE.md`)。

### 15 PPT Master([28:05](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1675s))
<https://github.com/hugohe3/ppt-master>,本庫 [[issue-135]]。

- agent 先整理資料、規劃頁面、用 SVG 排版並預覽檢查,再轉成原生可編輯的 PPTX([28:15](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1685s))。README 的 v8 說明一致。

### 16 PhotoCraft(**本庫首次收錄**,[28:50](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1720s))
<https://github.com/storytold/photocraft>

![PhotoCraft README 的 PSD 相容性段落](assets/annual-2026-it-coffee-20270101/photocraft-psd.jpg)

*影片畫面:README 寫 psd-tools 測試集 309 檔中 307 檔重存後渲染一致。*

- 純 Rust 寫的離線圖片編輯器,自稱是 Photoshop 的 clean-room 重寫;圖層、蒙版、調整圖層、文字、向量、筆刷與分層 PSD。同一團隊的 ArtCraft 見 [[issue-135]]。
- agent 可用:每個動作都是指令,可從 UI、CLI、JSON 控制通道或 MCP server 驅動(README;片中沒提)。
- **已核實(README 自述)**:307/309([29:20](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1750s))。README 同時說明重存的檔案並非逐位元相同;本次沒有跑測試。Apache-2.0,repo 建於 2026-09-30。
- 作者也承認:現在大家多半直接用 AI 改圖,編輯器用得越來越少([29:30](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1760s))。

### 17 Graphify([29:47](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1777s))
<https://github.com/Graphify-Labs/graphify>,本庫 [[graphify-code-knowledge-graph-real-world-test|Graphify 實測]]。

![片中示意:函式呼叫關係圖](assets/annual-2026-it-coffee-20270101/graphify-call-graph.jpg)

*影片示意圖:月榜與年榜都呼叫 rank(),改公共函式前先反查呼叫者。*

- 程式碼用 tree-sitter 在本機解析、不需大模型;文件、PDF、架構圖才交給模型,再分群成子系統([29:53](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1783s))。**已核實**(README:Leiden 分群;每條邊標 `EXTRACTED` 或 `INFERRED`,對應片中「哪些有依據、哪些要回原始碼核實」)。

## 9. 科研與教育([30:38](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1828s) 起)

### 18 autoresearch([30:41](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1831s))
<https://github.com/karpathy/autoresearch>,本庫 [[karpathy-autoresearch]]。

- agent 改訓練程式,每輪 5 分鐘,同一指標有進步就保留、否則回退([30:55](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1845s))。作者認為最值得學的是派工方式:壓低試錯成本、可自動驗證的評價標準、依結果自主調整([31:19](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1869s))。
- 5 分鐘與 `val_bpb` **已核實**(`program.md`)。「不到 1000 行」**需加條件**:`train.py` 630 行,加 `prepare.py` 389 行是 1,019 行。「發布幾天 5 萬 Star、影片 860 萬次播放」未能核實。repo 沒有授權檔,最後 commit 在 2026-03。

### 19 OpenMAIC([31:41](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1891s))
<https://github.com/THU-MAIC/OpenMAIC>,本庫 [[issue-108]]、[[issue-130]]。

- 給主題或教材,生成大綱和場景(講解、測驗、模擬實驗),AI 老師與同學由不同 agent 扮演,可匯出 PPT 或離線 HTML([31:50](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1900s))。README 顯示 2027-01-01 發了 v1.8.1。

## 10. 遊戲與日常工具([32:51](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1961s) 起)

### 20 AnyPS5([32:54](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1964s))
<https://github.com/boykopovar/AnyPS5>,本庫 [[issue-134]]。

- 用 relinker 把 PS5 執行檔轉成 Windows / Linux 原生格式,逐步實作系統函式庫,著色器轉 SPIR-V([33:11](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=1981s))。**已核實**(README,非模擬器)。
- 能啟動不等於能玩,要看各遊戲相容性回報;作者說 GTA 這類目前還不行([33:42](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=2012s),未逐款核實)。只處理你合法擁有的軟體,並注意授權條款。

### 21 Omarchy([34:00](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=2030s))
<https://github.com/omacom/omarchy>(原 `basecamp`),本庫 [[issue-128]]、[[omarchy-4-agent-as-os-citizen|Omarchy 4 與 agent]]。

- DHH 的 Arch + Hyprland 平鋪桌面,Quickshell 做頂欄與通知,鍵盤操作、預設與使用者設定分離([34:05](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=2035s))。**已核實**(`manual/01-welcome-to-omarchy.md`)。

### 22 CleanYourTV(**本庫首次收錄**,[34:54](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=2084s))
<https://github.com/Gathin23/cleanyourtv>

- 解決 Android TV / Google TV 預裝太多、首頁滿是推薦的問題:透過區網 ADB 連電視,先備份套件清單與設定,分批停用預裝元件,支援的機型可換成內附的輕量 launcher([35:12](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=2102s))。
- **已核實**(README)。README 另提醒:新 launcher 安裝並跑起來**之後**才停用原廠 launcher,否則 Home 鍵可能落到工廠測試程式;Samsung、LG、Roku 等非 Android 電視不適用;官方沒在任何應用商店上架。
- ⚠️ 開 ADB 偵錯等於開放控制電視,做完要關掉;停用系統套件有風險,能做到哪一步依型號與韌體而定([35:30](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=2120s))。

### 23 githubweekly([35:40](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=2130s))
<https://github.com/itcoffee66/githubweekly>:栏目自己的文字稿 repo,作者說有時會忘記提交。README 的往期清單目前列到第 143 期。

## 片尾:作者的年度感想([35:53](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=2143s))

第三年做年度汇总,45 期下來越做越焦慮和迷茫:AI 在解決工作的同時也在解決人;是技術革命還是泡沫,他也不知道,但明年繼續([36:06](https://www.youtube.com/watch?v=myFfuMzP0Ok&t=2156s))。

## 應用案例

- **選個人助理**:想要聊天軟體入口和大生態,看 OpenClaw;在意經驗自動沉澱,看 Hermes;資源很小的裝置試 PicoClaw,先在隔離環境跑。不管哪個,先確認記憶檔可讀、可刪、可搬走。
- **選編程工具**:手上有多家訂閱用 OpenCode;想比較模型與 harness 的搭配,拿同一個自家任務分別跑第一方 CLI 和 FreeHand(放在容器裡),記分數與成本,不要直接套用 README 數字。
- **多 agent 不組團也能用**:用 Orca 或 T3 Code 把同一需求發給兩個 agent 各出一版,人挑一版;先量 token 用量再決定要不要做 agent team。
- **改公共函式前**:用 Graphify 反查呼叫者,只信 `EXTRACTED` 的邊,`INFERRED` 的回原始碼確認。
- **爸媽家的電視**:CleanYourTV 先只跑備份步驟、確認型號在清單,再分批停用,每批開機測一次。
- **把 autoresearch 的三點搬去改 skill**:固定一組測試題,每次只改一處,分數沒升就回退。

## 附錄:查證紀錄

查證日期 2027-01-02。Star 由 `gh api repos/<owner>/<repo>` 取得;46 個 repo 都以 `git clone --depth 1`(不簽出)讀 README,部分再讀關鍵檔案,讀完刪除,**未執行任何專案程式**。「授權」欄是 GitHub 判定值,`其他` 表示需看 LICENSE 原文。

| Repo | Star | 授權 |
|---|---|---|
| codecrafters-io/build-your-own-x | 572,889 | 無授權檔 |
| openclaw/openclaw | 397,262 | MIT |
| NousResearch/hermes-agent | 278,811 | 其他 |
| HKUDS/nanobot | 51,179 | MIT |
| bytedance/deer-flow | 88,619 | MIT |
| zeroclaw-labs/zeroclaw | 33,994 | Apache-2.0 |
| sipeed/picoclaw | 30,242 | MIT |
| agentscope-ai/QwenPaw | 38,866 | Apache-2.0 |
| tinyhumansai/openhuman | 43,410 | GPL-3.0 |
| eigent-ai/eigent | 16,101 | Apache-2.0 |
| TencentCloud/Octop | 14,164 | MIT |
| openai/codex | 141,001 | Apache-2.0 |
| anthropics/claude-code | 161,203 | 無授權檔 |
| anomalyco/opencode | 238,715 | MIT |
| deepseek-ai/deepseek-harness | 303,765 | MIT |
| earendil-works/pi | 131,093 | MIT |
| microsoft/FreeHand | 15,631 | MIT |
| stablyai/orca | 229,928 | MIT |
| pingdotgg/t3code | 120,548 | MIT |
| BloopAI/vibe-kanban | 29,140 | Apache-2.0 |
| multica-ai/multica | 62,662 | 其他 |
| mvschwarz/openrig | 9,229 | Apache-2.0 |
| paperclipai/paperclip | 126,239 | MIT |
| HarnessMD/munder-difflin | 10,826 | MIT |
| obra/superpowers | 347,000 | MIT |
| mattpocock/skills | 364,865 | MIT |
| HKUDS/CLI-Anything | 76,669 | Apache-2.0 |
| morluto/rea | 519,519 | MIT |
| hindsightai/hindsight | 79,027 | MIT |
| MemPalace/mempalace | 61,252 | MIT |
| volcengine/OpenViking | 44,369 | AGPL-3.0 |
| TencentCloud/TencentDB-Agent-Memory | 31,784 | 其他 |
| EverMind-AI/EverOS | 14,250 | Apache-2.0 |
| headroomlabs-ai/headroom | 82,927 | Apache-2.0 |
| mksglu/context-mode | 45,639 | 其他 |
| Niko1221/Strata | 72,893 | MIT |
| remotion-dev/remotion | 82,941 | 其他 |
| hugohe3/ppt-master | 88,051 | MIT |
| storytold/photocraft | 87,343 | Apache-2.0 |
| Graphify-Labs/graphify | 168,116 | Apache-2.0 |
| karpathy/autoresearch | 103,813 | 無授權檔 |
| THU-MAIC/OpenMAIC | 49,915 | MIT |
| boykopovar/AnyPS5 | 64,133 | GPL-2.0 |
| omacom/omarchy | 49,322 | MIT |
| Gathin23/cleanyourtv | 68,134 | 其他 |
| itcoffee66/githubweekly | 1,152 | 無授權檔 |

### 字幕還原

| 逐字稿寫法 | 時間 | 正確 |
|---|---|---|
| OpenCloud、龍蝦 | 2:19 起 | OpenClaw |
| CloudBoat、Mobot | 2:50 | Clawdbot、Moltbot |
| Hammer、Hammers、Hammerth | 1:34 起 | Hermes (Agent) |
| NanoBoat、Agent、Octob | 7:23 起 | nanobot、Eigent、Octop |
| Cloud Code、Cloudcode | 8:06 起 | Claude Code |
| Parnis | 11:45 | Harness |
| freehand、弗雷漢 | 14:40 | FreeHand |
| Aura、Glock Boot | 15:50、16:26 | Orca、Grok Bot |
| monica、model deflin | 17:35、17:43 | Multica、Munder Difflin |
| Breeztorm、Matt Popak | 19:04、19:45 | brainstorming、Matt Pocock |
| Reserve Engineer Anything | 21:14 | Reverse Engineer Anything |
| Headsight、Headside | 22:42 | Hindsight |
| Memory Policy、OpenWaking | 23:34、23:47 | MemPalace、OpenViking |
| 千萬3.8、Stata | 25:15 起 | Qwen3.8-Flash-Next、Strata |
| Photograph | 28:50 | PhotoCraft |
| Triceter | 29:53 | tree-sitter |
| 安妮PS5、給他愛 | 32:54、33:53 | AnyPS5、GTA |
| Omachi、Arc Linux、Quicksell | 34:00 起 | Omarchy、Arch Linux、Quickshell |
| 可令用TV | 34:54 | CleanYourTV |

序號說明:片中用黃色序號牌標示主推專案,本次畫面確認到 02(Hermes)、11(REA)、17(Graphify)、21(Omarchy)、23(githubweekly),其餘序號依出場順序推定,與這五個吻合。

## 相關筆記

- [[issue-143]]:2026 年最後一期週報
- [[issue-141]]:FreeHand 與 Orca Bots 的原始碼對照
- [[ai-orchestrators-32-tools-seven-dimensions]]:多 agent 協調器橫向比較
- [[pi-minimal-agent-harness-teardown]]:Pi 的內部結構
- [[karpathy-autoresearch]]:autoresearch 原理
- [[graphify-code-knowledge-graph-real-world-test]]:Graphify 的實測數字

## 來源

- 影片:<https://www.youtube.com/watch?v=myFfuMzP0Ok>(IT咖啡馆,2027-01-01)。逐字稿以 CPU 版 faster-whisper `large-v3-turbo` 轉錄,非官方字幕;配圖為影片畫面截圖。
- GitHub Blog,Octoverse 2026:<https://blog.github.com/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/>
- OpenAI,Codex for knowledge work:<https://openai.com/index/codex-for-knowledge-work>
- InfoQ,Claude Code source leak:<https://infoq.com/news/2026/04/claude-code-source-leak>
- 專案 repo:
  - <https://github.com/codecrafters-io/build-your-own-x>
  - <https://github.com/openclaw/openclaw>
  - <https://github.com/NousResearch/hermes-agent>
  - <https://github.com/HKUDS/nanobot>
  - <https://github.com/bytedance/deer-flow>
  - <https://github.com/zeroclaw-labs/zeroclaw>
  - <https://github.com/sipeed/picoclaw>
  - <https://github.com/agentscope-ai/QwenPaw>
  - <https://github.com/tinyhumansai/openhuman>
  - <https://github.com/eigent-ai/eigent>
  - <https://github.com/TencentCloud/Octop>
  - <https://github.com/openai/codex>
  - <https://github.com/anthropics/claude-code>
  - <https://github.com/anomalyco/opencode>
  - <https://github.com/deepseek-ai/deepseek-harness>
  - <https://github.com/earendil-works/pi>
  - <https://github.com/microsoft/FreeHand>
  - <https://github.com/stablyai/orca>
  - <https://github.com/pingdotgg/t3code>
  - <https://github.com/BloopAI/vibe-kanban>
  - <https://github.com/multica-ai/multica>
  - <https://github.com/mvschwarz/openrig>
  - <https://github.com/paperclipai/paperclip>
  - <https://github.com/HarnessMD/munder-difflin>
  - <https://github.com/obra/superpowers>
  - <https://github.com/mattpocock/skills>
  - <https://github.com/HKUDS/CLI-Anything>
  - <https://github.com/morluto/rea>
  - <https://github.com/hindsightai/hindsight>
  - <https://github.com/MemPalace/mempalace>
  - <https://github.com/volcengine/OpenViking>
  - <https://github.com/TencentCloud/TencentDB-Agent-Memory>
  - <https://github.com/EverMind-AI/EverOS>
  - <https://github.com/headroomlabs-ai/headroom>
  - <https://github.com/mksglu/context-mode>
  - <https://github.com/Niko1221/Strata>
  - <https://github.com/remotion-dev/remotion>
  - <https://github.com/hugohe3/ppt-master>
  - <https://github.com/storytold/photocraft>
  - <https://github.com/Graphify-Labs/graphify>
  - <https://github.com/karpathy/autoresearch>
  - <https://github.com/THU-MAIC/OpenMAIC>
  - <https://github.com/boykopovar/AnyPS5>
  - <https://github.com/omacom/omarchy>
  - <https://github.com/Gathin23/cleanyourtv>
  - <https://github.com/itcoffee66/githubweekly>
