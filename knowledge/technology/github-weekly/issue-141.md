# 第 141 期:Freehand、AutoClip、Orca、CrossDesk 與 OpenUI

> **主題分類:**科技 / GitHub 週報(agent harness、影片剪輯、多 agent 編排、遠端桌面、生成式 UI)
> **來源:**IT咖啡馆〈「Github一周热点141期」微软的极简 harness、AI 剪切片视频工具、多 Agent 并发编排、跨平台远程桌面和生成式 UI 框架〉,2026-12-12 上傳,片長 8 分 38 秒(`_NIE5FS_tF8`)。
> **字幕類型:**該片無字幕,逐字稿以 CPU 版 faster-whisper `large-v3-turbo` 轉錄,非官方字幕。時間點取自帶時間逐字稿。專案名稱以說明欄和 GitHub 為準(Whisper 把 Orca 聽成「ORAC / orak」、把 Gemini CLI 聽成「DramNet CRI」,見附錄「字幕還原」)。
> **整理日期:**2026-12-13
> **立場:**說明欄沒有業配字樣。作者提到自己剛動完小手術、上週停更([0:19](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=9s))。⚠️ AutoClip 與 CrossDesk 的 README 有贊助商區塊(CrossDesk 的贊助商是兩家 LLM API 中轉服務),影片沒提。片尾兩份報告是頻道的資料包,沒有附連結。

## 重點整理

- **Freehand(微軟)**:agent harness 只給模型三樣東西:一段 202 字的執行環境說明(`src/freehand/prompt.md`)、一個 `bash` 工具、一份模型可以自己改的對話紀錄檔 `transcript.json`。每輪結束後,harness 會附一行用量計:輪數、context 大小、token、花費、經過時間。論文在 5 個基準、11 個「模型 × 基準」設定裡,Freehand 的分數和成本都勝過第一方 harness。這些成績是作者自己測的。**影片說 OpenCode 讀財報花 43.09 美元,論文寫的是 13.09 美元**(Freehand 2.66 美元,分數 0.915 對 0.914,差 0.001 這點正確)。只有 macOS 和 Linux 能用,目前是 alpha 版,沒有沙箱。
- **AutoClip**:把長影片(播客、訪談、直播回放)自動切成短影音的桌面工具,MIT 授權。可以吃本機檔或連結,會依講者重新取景並燒入字幕。剪輯和渲染都在本機跑,模型可接自己的 API,也能用 Ollama / LM Studio 加本機 Whisper / SenseVoice 完全離線。原始碼裡確實有剪映、CapCut、Premiere XML、FCPXML、EDL 五種工程匯出。
- **Orca(stablyai)**:本期 star 最多(17.7 萬),第 123 期介紹過。這次重點是 **Orca Bots**:每個 bot 有名字、頭像、自己的資料夾(`~/.orca/bots/`)、記憶與自動化,背後跑你本機的 Claude Code、Codex、Grok 等 agent。可以接 Slack、GitHub、Linear、Discord 等,收到 issue 後自己改程式、跑測試、發 PR。
- **CrossDesk**:C++ 寫的跨平台遠端桌面,GPL-3.0。Windows、macOS、Linux 都能當被控端;瀏覽器、手機、終端機可以當控制端。可用 9 位數裝置 ID 加密碼連線,也可以區網 IP 直連(預設埠 52888)。DeskHub 就是影片說的「桌面牆」。MCP 功能還在開發中。
- **OpenUI(Thesys)**:生成式 UI 框架。核心是 **OpenUI Lang**,一種給模型輸出、可邊串流邊渲染的精簡語言。開發者先用 Zod schema 註冊元件,再由元件庫自動產生 system prompt,模型就只能從這些元件裡挑。官方自測 token 用量最多比 JSON 少 67%。
- 片尾兩份報告:「AI 視頻行業深度研究」(逐字稿寫 2020 年,推定是 Whisper 聽錯年份)和 UNDP《2026 人類發展報告》(中國 HDI 0.813、第 74 名)。**兩份都沒附連結,未能核實。**

```mermaid
flowchart TD
    W["第 141 期"] --> A["Freehand<br/>一個 bash 加自管 context"]
    W --> B["AutoClip<br/>長片自動切短影音"]
    W --> C["Orca<br/>多 agent 加 Bots"]
    W --> D["CrossDesk<br/>跨平台遠端桌面"]
    W --> E["OpenUI<br/>生成式 UI 語言"]
```

---

## 1. Freehand:微軟的極簡 harness([0:28](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=18s))

- **連結:**<https://github.com/microsoft/FreeHand>(專案頁 <https://microsoft.github.io/FreeHand/>、論文 arXiv 2612.02442)
- **用途:**給前沿模型用的 coding agent harness,把「怎麼做、用什麼工具、等多久、記什麼」全部交給模型決定。
- **跟本庫既有筆記的關係:**這和 [[freehand-microsoft-minimal-bash-harness-bitter-lesson-why-qq|Why QQ 那篇 Freehand 筆記]] 是同一個專案。那篇以論文為主,逐條核實 Why QQ 影片的說法(11 個設定、49% 對 45% 的成本差、次一級模型反轉等)。本週報補兩件事:一是我讀了 runtime 原始碼,把三個機制對到實際函式;二是本期影片財報案例的金額和論文對不上(見下)。

### 實際架構(讀 `src/freehand/runtime/agent.py`)

我 clone 了 repo(最後 commit 2026-12-11),runtime 共約 5,300 行標準函式庫 Python。README 說它能在 Python 3.9 上跑,所以可以整包複製進 benchmark 容器。對模型那一側真的只有下面三件事:

```mermaid
flowchart LR
    P["prompt.md<br/>202 字執行環境說明"] --> M["模型"]
    M -->|"呼叫 bash<br/>command 與 timeout_s"| B["tool_bash<br/>bash -lc 子行程"]
    B -->|"stdout 與 stderr<br/>加 exit code"| T["transcript.json"]
    T --> S["status_line<br/>輪數 context token 花費 時間"]
    S --> M
    M -.->|"用 bash 改寫<br/>transcript.json"| T
```

1. **唯一的工具 `bash`**:`_tool_specs()` 只回傳一個 function,參數只有 `command` 和 `timeout_s`。工具描述直接教模型長時間任務要用 `nohup CMD > LOG 2>&1 &` 丟到背景,之後再讀 LOG。
2. **超時由模型決定**:`tool_bash()` 預設 120 秒(`bash_timeout_s`),模型每次呼叫可自己指定 1 到 86,400 秒,超出範圍就拒絕執行。逾時會用 `os.killpg` 殺掉整個行程群組,並回傳 `[killed after Ns timeout]`。輸出超過 40,000 字元時會截掉中段,完整內容留在檔案裡(`tool_output_max_chars`)。
3. **模型自己管 context**:`prompt.md` 告訴模型「你的可編輯 context 存在 `{transcript_path}`」。每輪開始前,`load_transcript_if_edited()` 會比對 `transcript.json` 的 SHA。檔案被模型改過就採用新版,並插入一行 `[harness] loaded your edited transcript.json (a -> b items)` 讓模型知道。這就是影片說的「把用完的大段輸出從上下文清掉」([1:49](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=99s))。
4. **用量計**:`status_line()` 每輪產生一行 `[harness] turn N | context X tokens | total in … (cached …) out … | $成本 | 分鐘 elapsed`,對應影片「每一輪都會告訴模型上下文佔了多少、花了多少錢、跑了多久」([1:39](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=89s))。

自動壓縮仍保留,但預設關閉(實作改自 pi)。只有 context 真的塞不進模型視窗時,才會啟動最後一道摘要。

### 財報案例:數字要對論文

影片舉了 Agents' Last Exam 的 `sec_10k_financial_parsing` 題([1:05](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=55s))。OpenCode 的 read 工具把整份 78 頁 PDF 讀進 context,之後每次呼叫都重送一遍。Freehand 先用 `pdftotext` 把財報轉成文字存在磁碟上,再用 `grep` / `sed` 只取需要的報表片段。論文原文的數字是:

| | 呼叫次數 | 輸入 token | 花費 | 分數 |
|---|---|---|---|---|
| OpenCode | 44 | 9.09M | **$13.09** | 0.914 |
| Freehand | 27 | 1.16M | $2.66 | 0.915 |

影片說 OpenCode 花了「43.09 美元」([1:28](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=78s)),論文是 13.09 美元。可能是口誤,也可能是 Whisper 聽錯,但兩者差距從約 16 倍變成約 5 倍,引用時要用論文的數字。

### 安裝

```bash
pip install freehand-ai        # 或 uv tool install freehand-ai,需 Python 3.10+
freehand login                 # ChatGPT Plus/Pro;API key 用 freehand login openai | anthropic
cd your/project
freehand -p "fix the failing test"   # 無頭模式,最後摘要印在 stdout
```

影片說「有自己的 app 可以直接下載,macOS 和 Linux 也可以用 pip install」([2:20](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=130s))。README 的說法比較精確:CLI 和 web 介面支援 macOS、Linux(Windows 只能透過 WSL2);桌面 app 是 beta,目前只有**未簽章**的 macOS 和 Linux 安裝檔,原生 Windows 版「coming soon」。

### 限制

- 只有前沿模型能撐起來。README 舉 Terminal-Bench 4 為例,換成 GPT-6 Sol、Claude Sonnet 5.5、DeepSeek V4.1 Flash 時,第一方 harness 反而比較高。影片也提到「要看用的是哪個模型」([1:58](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=108s))。
- **沒有沙箱、也沒有核准提示**,指令用你的權限直接執行。不信任的程式碼要放進容器或 VM(`docs/container.md`)。

## 2. AutoClip:長影片自動切短影音([2:32](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=142s))

- **連結:**<https://github.com/zhouxiaoka/autoclip>(官網 <https://autoclip.tv/>)
- **用途:**自稱「開源版 OpusClip」。丟入連結、本機影片或直播回放,自動挑出能單獨成片的段落、依講者重新取景(橫轉直)、燒字幕、產封面和標題,再輸出到抖音、小紅書、TikTok、Shorts、Reels、B 站。
- **亮點:**
  - **本機優先**:剪輯和渲染都在本機跑。雲端分析只送逐字稿文字,視覺模型只收抽樣影格。改用 Ollama / LM Studio 加 Whisper / SenseVoice 就能完全離線([3:23](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=193s))。
  - **v1.6**:新增直播回放分頁(OBS、Twitch、YouTube、Kick、Discord、本機錄影六種來源)、遊戲高光偵測、AI 風格複製(把爆款短片的字型、配色、動態抽成可重用模板)([3:34](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=204s))。
  - **匯出剪輯工程**:影片說可以「直接導出剪映或者 PR 的工程」([3:41](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=211s))。原始碼 `backend/services/studio/nle_export_parts/ir.py` 定義了 `NLE_FORMATS = ('premiere_xml', 'jianying', 'capcut', 'fcpxml', 'edl')`。所有格式都從同一份 `NleTimelineIR` 產生,所以剪點、字幕時間和取景框跟 app 內預覽一致。寫入剪映草稿資料夾時會開一個新的 UUID 子資料夾,不會動到你既有的草稿。
  - **給 agent 用**:有 MCP 伺服器(`uvx autoclip-mcp`)和 skill(`npx skills add zhouxiaoka/autoclip`),Claude Code 可以 `claude mcp add autoclip -- uvx autoclip-mcp`。
- **處理流程**(`backend/pipeline/` 的六個步驟檔):

```mermaid
flowchart LR
    S1["step1 大綱<br/>從逐字稿抽話題"] --> S2["step2 時間線<br/>定位每個話題區間"]
    S2 --> S3["step3 評分<br/>篩出高品質段落"]
    S3 --> S4["step4 標題"]
    S4 --> S5["step5 聚類<br/>相似片段成合集"]
    S5 --> S6["step6 出片<br/>FFmpeg 剪切渲染"]
```

- **官方自測速度**(Apple Silicon Mac,LLM 用 qwen-plus 估價):1 小時 43 分、本來就有字幕的影片,7.5 分鐘出 10 支,LLM 成本約 ¥0.09;2 小時 52 分、沒字幕要先跑本機 Whisper 的影片,29.5 分鐘出 10 支,約 ¥0.20。不含雲端 ASR 和 AI 封面費用。
- **平台**:桌面版只有 Apple Silicon macOS(已簽章公證)和 Windows x64(**未簽章**,SmartScreen 要按「仍要執行」)。Intel Mac 和 Linux 要用 Docker。

## 3. Orca:多 agent 編排,新重點是 Bots([3:51](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=221s))

- **連結:**<https://github.com/stablyai/orca>(官網 <https://orca.dev>)
- **用途:**在一個 IDE 裡並行跑多個 coding agent。每個任務開一個獨立 worktree,讓 Claude Code、Codex 各寫一版再比較,或由一個 agent 拆工作、派出 worker 再收回結果。[[issue-123|第 123 期]]介紹過([4:07](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=237s))。
- **本期重點:Orca Bots**([4:26](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=256s))。README 標題現在就是「Bots inside your agent IDE」。我讀了 `src/shared/bots/bot-record-schemas.ts` 的 `BotSchema`:
  - 每個 bot 有 `name`、`avatar`(還能設顏色和吉祥物服裝)、`folder`(放在 `~/.orca/bots/` 底下,只存名稱不存路徑,避免指到外部),以及 `agent`。
  - `agent` 可選 `claude`、`codex`、`antigravity`、`grok`、`opencode`、`pi`、`cursor`、`hermes`、`copilot` 等(`bot-agents.ts`)。跑的是**你自己的訂閱**,不是 Orca 代付。
  - `src/main/bots/` 有近 500 個檔案,包含記憶(`bot-memory-*`)、自動化(`bot-automation-*`)和背景執行。
  - 連接器支援 Slack、Linear、GitHub、Discord、Telegram、Lark。README 的流程是:在 Slack / Linear / GitHub 叫 bot 修 bug,回來就拿到測試過的 PR([4:51](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=281s))。
- **bot 之間轉交**:影片說執行途中可以把工作轉交給另一個 bot,再轉回來([5:14](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=304s))。原始碼裡對應的是群組對話的 `bot-group-mention-handoffs.ts`:回覆中用 `@名字` 點名另一個成員,就會喚醒它。至於「再轉回給自己」,我沒找到專門的機制說明。
- **其他功能**:手機 app(iOS / Android)可接收通知並回覆、Remote Orca Server 或 SSH 主機讓 agent 在筆電睡眠時繼續跑、在 diff 上逐行留註解回饋給 agent、Design Mode(點瀏覽器元素就能複製 HTML 和 selector)。
- 影片說 Orca Bots「實現了 grockbot 類似的能力」([5:12](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=302s)),還說「T3 Code 也爆雷了」([5:34](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=324s))。前者推定是 [[always-on-agent-grok-bot-lee-robinson|Grok Bot]](常駐型 agent,同樣有多個具名 bot、連接器與觸發器;Orca 的 agent 清單裡也有 `grok`)。後者影片沒說是什麼事,我也沒查到一手來源,**未能核實**。T3 Code 本身可參考 [[t3-code-multi-machine-load-balancing-delegation-mobile-agent-alchemist]]。

## 4. CrossDesk:跨平台遠端桌面([5:40](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=330s))

- **連結:**<https://github.com/kunkundi/crossdesk>(官網 <https://www.crossdesk.cn>、Web 客戶端 <https://web.crossdesk.cn/>)
- **用途:**輕量的開源遠端桌面,建在作者自己的 MiniRTC(WebRTC)上,可以自架伺服器。
- **平台**(README 表格):Windows 10+、macOS 14+、Ubuntu 20.04+ 可以當**控制端也可以當被控端**。iOS、Android、Web、終端機 CLI、MCP **只能當控制端**。鴻蒙版開發中。
- **連線方式:**
  1. **裝置 ID**:被控端安裝執行後,在「Local Desktop」看 ID 和密碼。另一台輸入 9 位數 ID、再輸入密碼就能連([6:12](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=362s))。可以發有期限和連線次數上限的臨時密碼。
  2. **區網 IP 直連**:輸入 `192.168.1.20:52888` 這類位址,配合 6 字元密碼,由被控端在本機驗證,不經過伺服器([6:24](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=374s))。
  3. **可信裝置**(選用):除了密碼,還要求控制端持有配對私鑰。
- **DeskHub**:多台裝置即時預覽、分組、點一台放大操作、群組輸入、批次發檔。這就是影片說的「桌面牆」([6:28](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=378s))。
- **Agent / MCP**:透過本機 MCP 服務授權 agent 觀察和操作遠端電腦,可以隨時手動接管([6:37](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=387s))。README 平台表把 MCP 和 CLI 都標為**開發中**。
- **影音**:預設優先 H.265,不支援時退回 H.264,也可選 AV1。支援的主機最高 144 FPS 擷取。媒體走 SRTP 加密,可以 P2P 直連或走 TURN 中繼。
- ⚠️ README 頂部的「Special Sponsors」是兩家 LLM API 中轉服務。這和遠端桌面功能無關,但使用前要知道 README 上有廣告。

## 5. OpenUI:生成式 UI 的開放標準([6:42](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=392s))

- **連結:**<https://github.com/thesysdev/openui>(官網 <https://www.openui.com>,有 Playground)
- **用途:**讓模型在聊天中直接回傳圖表、表格、表單等可互動元件,而不是一大段文字。影片舉的例子是:「查幾個專案的數據」時,直接出折線圖,點某個專案再看細節([6:49](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=399s))。
- **OpenUI Lang**([7:11](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=421s)):語法很像「變數 = 元件(參數)」,而且可以先引用、後定義,所以串流到一半就能開始畫。repo 裡的範例 `benchmarks/samples/chart-with-data.oui`:

```text
root = Stack([header, layout], "column", "l")
header = TextContent("Revenue Dashboard", "large-heavy")
layout = Stack([metricCard, chartCard], "row", "l", "stretch", "start", true)
chartCard = Card([chartHeader, revenueChart], "card")
revenueChart = BarChart(monthLabels, [revenueSeries], "grouped", "Month", "Revenue (USD)")
monthLabels = ["Oct", "Nov", "Dec", "Jan", "Feb", "Mar"]
revenueSeries = Series("Revenue", [198000, 205000, 214000, 210000, 223000, 234000])
```

- **運作流程**(README 自己的圖,影片 [7:29](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=439s) 講的就是這段):

```mermaid
flowchart LR
    A["元件庫<br/>defineComponent 加 Zod"] --> B["library.prompt<br/>自動產生 system prompt"]
    B --> C["LLM"]
    C --> D["OpenUI Lang 串流"]
    D --> E["Renderer<br/>邊收邊畫"]
    E --> F["可互動 UI"]
```

```ts
import { defineComponent, createLibrary } from "@openuidev/react-lang";
import { z } from "zod/v4";

const Greeting = defineComponent({
  name: "Greeting",
  description: "Displays a greeting message",
  props: z.object({ name: z.string(), mood: z.enum(["happy", "excited"]).optional() }),
  component: ({ props }) => <div>Hello {props.name}</div>,
});
const library = createLibrary({ components: [Greeting], root: "Greeting" });
const systemPrompt = library.prompt({ examples: [`root = Greeting("Alice", "happy")`] });
// 前端:<Renderer response={模型輸出} library={library} isStreaming={...} />
```

- **生態**:核心 `@openuidev/lang-core` 不綁框架,另有 React、Vue、Svelte、Angular、SwiftUI、Jetpack Compose runtime。`@openuidev/channels` 能把同一份輸出編譯成 Slack Block Kit、Teams Adaptive Cards、Discord、Telegram、WhatsApp 的原生互動訊息。也有 LangChain / LangGraph 和 A2UI 整合。
- **token 效率**:官方用 tiktoken 測七種 UI 情境,跟 Vercel JSON-Render 和自家 Thesys C1 JSON 比,少 45% 到 67%。這是自家基準,比較的是同一份 UI 的兩種編碼,條件一致,但沒有第三方複現。串流 UI 的事件設計可對照 [[agent-streaming-format-design]]。

## 6. 片尾兩份資料([7:49](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=459s))

- 「AI 視頻行業深度研究報告」:逐字稿寫「2020 年」([7:51](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=461s)),推定是 2025 或 2026 年版,Whisper 聽錯。作者認為 AI 短劇會衝擊傳統影視,這是他個人的看法。
- 聯合國開發計劃署(UNDP)《2026 人類發展報告》([8:07](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=477s)):影片說中國 HDI 在 2025 年達 0.813、全球第 74 名、首次列入「極高人類發展水準」組,並說全人類發展進程放緩到歷史最低。**我沒讀到報告原文,這些數字未能核實。**

## 應用案例

- **想自己做極簡 agent**:照 Freehand 的三個機制搭最小骨架:只開一個 `bash` 工具並讓模型指定 timeout;把對話存成 JSON 檔,允許模型自己改寫;每輪在 tool result 後附一行「context N tokens / $花費 / 分鐘」。接著拿你常做的一類任務(例如從 100 份 PDF 財報抽數字),比較「先 `pdftotext` 再 `grep`」和「整份讀進 context」的 token 帳單。論文的實測是 1.16M 對 9.09M。記得放在 Docker 裡跑,因為 Freehand 沒有沙箱。
- **播客做短影音**:一集 90 分鐘、有字幕的訪談丟進 AutoClip,選「抖音 + podcast 直式」,本機 Ollama 跑 qwen 系列,出 10 支候選。挑出 3 支,匯出成剪映草稿,在剪映裡把 AI 漏掉的前一句補回來再發,不用從頭看完 90 分鐘。
- **讓 bot 接 GitHub issue**:在 Orca 建一個「文件修正 bot」,資料夾指向 repo、agent 選 Claude Code、連接 GitHub。之後有人開「README 安裝步驟過期」的 issue,bot 會開 worktree 修改、跑測試、發 PR,你只要在 Orca 裡看 diff、逐行留註解,再退回給它修。適合範圍明確的小修;大功能仍建議人來拆。
- **家裡多台機器管理**:Mac mini、Linux 伺服器、Windows 筆電都裝 CrossDesk。在家用區網 IP 直連(`192.168.x.x:52888`),出門用瀏覽器開 Web 客戶端輸入 9 位數 ID。DeskHub 一眼看完所有機器狀態,再開啟「只允許可信裝置」,即使 ID 和密碼外洩也連不進來。
- **AI 報表聊天介面**:內部 BI 助手先用 `defineComponent` 註冊 `BarChart`、`Table`、`Card` 三個元件,用 `library.prompt()` 產生 system prompt。使用者問「上半年各區營收」,模型回 OpenUI Lang,前端 `Renderer` 邊收邊畫出長條圖。模型只能用你註冊的元件,不會吐出任意 HTML。

## 附錄:查證紀錄

查證日期 2026-12-13。star 數由 `gh api repos/<owner>/<repo>` 取得;五個 repo 都 `git clone --depth 1` 到暫存讀過 README 和關鍵檔,讀完已刪除。

### 專案資料

| 專案 | 描述(GitHub) | Star | 授權 | 建立日期 | 主要語言 |
|---|---|---|---|---|---|
| [microsoft/FreeHand](https://github.com/microsoft/FreeHand) | The bitter lesson, applied to agent harnesses… one bash tool, a ~200-word prompt… | 10,937 | MIT | 2026-11-17 | Python |
| [zhouxiaoka/autoclip](https://github.com/zhouxiaoka/autoclip) | The open-source OpusClip alternative — local-first AI clipping & MCP server | 23,958 | MIT | 2025-07-08 | Python |
| [stablyai/orca](https://github.com/stablyai/orca) | Orca lets you run a fleet of bots with your own subscription… | 177,707 | MIT | 2026-03-17 | TypeScript |
| [kunkundi/crossdesk](https://github.com/kunkundi/crossdesk) | A lightweight, cross-platform remote desktop software with support for Web Client access | 13,628 | GPL-3.0 | 2023-11-20 | C++ |
| [thesysdev/openui](https://github.com/thesysdev/openui) | The Open Standard for Generative UI | 23,116 | MIT | 2024-12-02 | TypeScript |

### 主張核實

| 主張 | 影片時間 | 一手來源 | 結果 |
|---|---|---|---|
| Freehand 只給約 200 字說明、一個 bash、自管上下文 | [0:35](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=25s) | `prompt.md`(202 字)、`agent.py` `_tool_specs()` | ✅已核實 |
| 五個基準、三個模型家族,對比 Codex、Claude Code、Gemini CLI、OpenCode、Pi、DeepSeek Harness | [0:48](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=38s) | README Results 段 | ✅已核實 |
| 全部設定分數最高、成本最低、平均耗時最短 | [0:56](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=46s) | README:「scored highest and cost least in every setting… fastest on average」 | ✅已核實(作者自測) |
| OpenCode 把 78 頁財報整份讀進會話並重複送出 | [1:08](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=58s) | arXiv 2612.02442v1 HTML:「a single Turn-3 call loads a full 78-page filing into context」 | ✅已核實 |
| Freehand 轉文字存磁碟、用到哪張報表搜哪幾行 | [1:17](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=67s) | 論文:pdftotext 加 grep / sed | ✅已核實 |
| 兩邊分數只差 0.001 | [1:25](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=75s) | 論文:0.915 vs. 0.914 | ✅已核實 |
| OpenCode 花 43.09 美元 | [1:28](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=78s) | 論文:44 calls、9.09M input tokens、**$13.09** | ⚠️需修正(應為 13.09 美元) |
| Freehand 花 2.66 美元 | [1:31](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=81s) | 論文:27 calls、1.16M tokens、$2.66 | ✅已核實 |
| 每輪告訴模型 context、花費、時間 | [1:39](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=89s) | `agent.py` `status_line()` | ✅已核實 |
| 模型自己決定命令等多久、可清掉用完的輸出 | [1:46](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=96s) | `tool_bash()` timeout 1–86,400 秒;`load_transcript_if_edited()` | ✅已核實 |
| 有 app 可下載,macOS / Linux 可 pip install,alpha 版 | [2:20](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=130s) | README Install、Desktop app (beta)、「Alpha」 | ✅已核實(桌面 app 為未簽章 beta) |
| AutoClip 可拖本機影片或貼連結 | [2:54](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=164s) | README Overview | ✅已核實 |
| 依說話人調整橫豎屏取景、配字幕 | [3:02](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=172s) | README:「tracks the speaker, burns in captions」 | ✅已核實 |
| 剪輯渲染在本機;可接自己 API 或 LM Studio / Ollama;本機語音辨識 | [3:20](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=190s) | README Overview、FAQ | ✅已核實 |
| v1.6 加入遊戲高光與直播回放 | [3:34](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=204s) | README「What's New in v1.6」 | ✅已核實 |
| 可匯出剪映或 PR 工程 | [3:41](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=211s) | `nle_export_parts/ir.py` `NLE_FORMATS`、`jianying.py`、`xml_edl.py` | ✅已核實 |
| Orca 第 123 期介紹過 | [4:07](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=237s) | 本庫 [[issue-123]] | ✅已核實 |
| 自動識別本機已安裝的 agent | [4:19](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=249s) | `bot-agent-choices.ts` 依主機啟用的 agent 過濾 | ✅已核實(方向) |
| 官網寫「bots inside your agent IDE」 | [4:29](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=259s) | README h2「Bots inside your agent IDE.」 | ✅已核實 |
| bot 有名字、頭像、職責描述、記憶、自動化規則、資料夾、指定 agent | [4:40](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=270s) | `BotSchema`(name、avatar、folder、agent);`bot-memory-*`、`bot-automation-*` | ✅已核實(「職責描述」欄位未逐一確認) |
| bot 可連 Slack、GitHub,處理 issue 後發 PR | [4:51](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=281s) | README Orca Bots 段 | ✅已核實 |
| 執行途中轉交給另一個 bot 再轉回 | [5:14](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=304s) | `bot-group-mention-handoffs.ts`(@ 點名喚醒) | ❓未能核實「轉回」細節;轉交機制存在 |
| T3 Code「爆雷」 | [5:34](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=324s) | 無 | ❓未能核實(影片未說明事件) |
| CrossDesk 可控制 Windows、macOS、Linux | [5:44](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=334s) | README 平台表 | ✅已核實 |
| 支援客戶端、手機、瀏覽器 | [6:04](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=354s) | README 平台表(行動與 Web 僅控制端) | ✅已核實 |
| 被控端裝好,另一台在 Web 客戶端填 ID 與密碼 | [6:12](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=362s) | README Quick start(9 位數 ID) | ✅已核實 |
| 區網可 IP 直連 | [6:24](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=374s) | README「Connect directly over LAN」(預設埠 52888) | ✅已核實 |
| 桌面牆功能 | [6:28](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=378s) | README DeskHub | ✅已核實 |
| 增加 agent 與 MCP 使用方式 | [6:37](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=387s) | README Agent / MCP(標註開發中) | ✅已核實 |
| OpenUI 是 Thesys 開源的生成式 UI 開放標準 | [6:43](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=393s) | repo 描述、README | ✅已核實 |
| OpenUI Lang 是精簡、串流優先的模型生成 UI 語言;定義元件、從元件庫生成指令、串流渲染 | [7:11](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=421s) | README「What is OpenUI」逐句對應 | ✅已核實 |
| 先註冊折線圖、表格、卡片等元件,OpenUI 依元件生成模型說明 | [7:29](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=439s) | `react-lang` README `defineComponent` / `createLibrary` / `library.prompt()` | ✅已核實 |
| AI 視頻行業深度研究報告 | [7:51](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=461s) | 無連結 | ❓未能核實 |
| UNDP 2026 HDR:中國 HDI 0.813、第 74 名、首入極高組;全球發展放緩至歷史最低 | [8:11](https://www.youtube.com/watch?v=_NIE5FS_tF8&t=481s) | 未讀到報告原文 | ❓未能核實 |
| `itcoffee66/githubweekly` 的 `_weekly/141.md` | — | `curl` raw.githubusercontent.com → **HTTP 404** | ❓repo 仍未同步第 141 期 |

### 字幕還原

| 逐字稿寫法 | 時間 | 正確 / 推定 |
|---|---|---|
| Freehand | 0:28 | FreeHand(repo 名)/ Freehand(README 寫法) |
| Cloud Code | 0:50 | Claude Code |
| DramNet CRI | 0:52 | Gemini CLI |
| DeepSick Harness | 0:54 | DeepSeek Harness |
| 三個模型架主 | 0:48 | 三個模型家族 |
| 讀進了繪畫 | 1:11 | 讀進了會話(context) |
| 存在詞牌上 | 1:21 | 存在磁碟上 |
| 放緩給模型 | 2:15 | 放權給模型(推定) |
| autoclip | 2:33 | AutoClip |
| 渲轉 | 3:20 | 渲染 |
| Olama | 3:25 | Ollama |
| ORAC / orak / aurac / Cloudcode | 3:52 起 | Orca / Claude Code |
| orakbot、boss、boot | 4:26 起 | Orca Bots、bots、bot |
| 點擊架號 | 4:38 | 點擊加號 |
| grockbot | 5:12 | Grok Bot(推定) |
| 遠程做面 / 座面 | 0:09、5:42 | 遠端桌面 |
| 扣端 | 6:05 | 客戶端 |
| 外部客戶端 | 6:18 | Web 客戶端 |
| TheSys | 6:43 | Thesys(thesysdev) |
| OpenUI 浪 | 7:11 | OpenUI Lang |
| 流逝為先 / 流逝渲染 | 7:14、7:26 | 串流優先 / 串流渲染 |
| 主件 | 7:29 | 元件(組件) |
| 2020 年 AI 視頻行業 | 7:51 | 2025 或 2026 年(推定) |

## 相關筆記

- [[issue-140]]:上一期
- [[issue-142]]:下一期(Freefall、Ponytail、Context Mode 等)
- [[issue-123]]:第一次介紹 Orca 的那期
- [[freehand-microsoft-minimal-bash-harness-bitter-lesson-why-qq]]:同一個 Freehand 專案的論文級核實
- [[agentic-harness-engineering-observability-evolution]]:harness 工程與可觀測性的演進
- [[ai-orchestrators-32-tools-seven-dimensions]]:Orca 這類多 agent 編排器的比較維度
- [[agent-streaming-format-design]]:串流格式是應用層介面,對照 OpenUI Lang

## 來源

- 影片:[「Github一周热点141期」微软的极简 harness、AI 剪切片视频工具、多 Agent 并发编排、跨平台远程桌面和生成式 UI 框架](https://www.youtube.com/watch?v=_NIE5FS_tF8)(IT咖啡馆,2026-12-12)。該片無字幕,逐字稿以 CPU 版 faster-whisper `large-v3-turbo` 轉錄,非官方字幕。
- Freehand:<https://github.com/microsoft/FreeHand>(淺 clone 讀 `README.md`、`src/freehand/prompt.md`、`src/freehand/runtime/agent.py`、`docs/benchmarks.md`)、<https://microsoft.github.io/FreeHand/>、[arXiv 2612.02442v1 HTML](https://arxiv.org/html/2612.02442v1)(查財報案例原文)
- AutoClip:<https://github.com/zhouxiaoka/autoclip>(讀 README、`backend/pipeline/step1`–`step6`、`backend/services/studio/nle_export.py` 與 `nle_export_parts/ir.py`)、<https://autoclip.tv/>
- Orca:<https://github.com/stablyai/orca>(讀 README、`src/shared/bots/bot-record-schemas.ts`、`src/shared/bots/bot-agents.ts`、`src/main/bots/bot-group-mention-handoffs.ts`)、<https://orca.dev>
- CrossDesk:<https://github.com/kunkundi/crossdesk>(讀 README)、<https://www.crossdesk.cn>
- OpenUI:<https://github.com/thesysdev/openui>(讀 README、`packages/react-lang/README.md`、`benchmarks/samples/chart-with-data.oui`)、<https://www.openui.com>
- 週報 repo 同步檢查:<https://raw.githubusercontent.com/itcoffee66/githubweekly/main/_weekly/141.md>(2026-12-13 回 404)
