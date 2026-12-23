# Antigravity 從需求到上線跑一遍:Google 生態好在哪,以及「硬門禁」其實沒那麼硬

> 整理自 YouTube 頻道 **可乐AI实验室**〈[去掉提示词管理,生态才是真降维打击! Antigravity是如何让Claude站如喽啰的](https://www.youtube.com/watch?v=3VqQi_80mng)〉(2026-12-22,28 分 50 秒,官方 `zh` 字幕),《10 天学会 Vibe Coding》系列最終章。整理日期 2026-12-23。
> 立場:影片推廣作者自家的 npm 套件 `kele-ai`([原始碼](https://github.com/kuidream/kele-ai-skills))與頻道;「Antigravity 碾壓其他工具」是作者意見,全片沒有同題對照測試。
> ⚠️ 示範專案是「AI 泡沫溫度計」,涉及估值與部位建議,**非投資建議**。

## 重點整理

1. **流程本身值得參考**:先在 Gemini 網頁版把需求與公式依據寫成兩份文件,再開 Antigravity 做專案初始化、Plan 模式實作、瀏覽器驗收、Firebase 上線。
2. ⭐⭐ **影片說 `kele` 內建的 Hook 掃到密鑰會直接攔下、AI 繞不過去。原始碼寫的相反**:2026-12-08 起,`kele` 的 Hook 明文「不做任何密鑰、私鑰、憑據或 `.env` 檢查」(需修正)。
3. ⭐⭐ **Antigravity 的使用者/工作區 Hook 是 fail-open**:腳本當掉、逾時、非 0 退出、JSON 壞掉,動作照樣放行(官方文件,已核實)。
4. ⭐ **雲端 Remote Agent 預設權限是 Always proceed (Turbo)**,指令不經核准就執行。影片沒提。
5. **App Hosting 要 Blaze 付費方案**;影片示範的一鍵部署不是零條件。
6. 額度分開、`@` 引用舊對話、連 Stitch、SSH Host、`/swarm` 這幾項大致屬實。

## 一、流程

```mermaid
flowchart TD
    A["Gemini 任務模式<br/>產出需求與理論依據兩份文件"] --> B["Antigravity 開專案<br/>私有 GitHub repo"]
    B --> C["/kele 初始化骨架"]
    C --> D["Plan 模式實作 MVP<br/>內建瀏覽器驗收"]
    D --> E["Stitch 重做前端"]
    E --> F["部署前:.env 隔離與 Hook"]
    F --> G["Firebase App Hosting 上線"]
    F --> H["或 SSH Host 部署到自己的主機"]
    G --> I["雲端 Automations 定時巡檢<br/>影片未示範"]
```

| 時間 | 做法 | 影片的理由 |
|---|---|---|
| [2:44](https://www.youtube.com/watch?v=3VqQi_80mng&t=154s) | 需求在 Gemini 網頁版「任務」模式做 | 多步任務、可聯網調研,文件沉澱在同一任務 |
| [6:39](https://www.youtube.com/watch?v=3VqQi_80mng&t=389s) | 要求每個公式附真實文獻出處 | 有出處才能查幻覺;先定演算法再做介面 |
| [10:23](https://www.youtube.com/watch?v=3VqQi_80mng&t=613s) | 到寫程式才開 Antigravity | 網頁聊天不扣 Antigravity 開發額度 |
| [12:16](https://www.youtube.com/watch?v=3VqQi_80mng&t=726s) | `npx kele-ai` 後用 `/kele` 初始化 | 約 12 分鐘跑完骨架 |
| [13:41](https://www.youtube.com/watch?v=3VqQi_80mng&t=811s) | 開新對話,`@` 引用舊對話 | 不把幾萬行紀錄整包帶進新 context |
| [14:36](https://www.youtube.com/watch?v=3VqQi_80mng&t=866s) | 大任務切 Plan 模式 | 先看實作計畫再放行 |
| [16:32](https://www.youtube.com/watch?v=3VqQi_80mng&t=982s) | 選取後 `Ctrl+L` 局部修改 | 省 token;示範 51 秒改完 |
| [17:34](https://www.youtube.com/watch?v=3VqQi_80mng&t=1044s) | 用 MCP 接 Stitch 出幾版設計 | 不必自己描述畫面 |
| [20:51](https://www.youtube.com/watch?v=3VqQi_80mng&t=1241s) | `.env` 進 `.gitignore`,再配 Hook | 口頭叮嚀 AI「別提交密鑰」沒用 |
| [23:43](https://www.youtube.com/watch?v=3VqQi_80mng&t=1413s) | SSH Host 直連 Linux 主機 | 讀本機 SSH 設定 |
| [25:06](https://www.youtube.com/watch?v=3VqQi_80mng&t=1496s) | Remote 雲端環境加 Automations | 關電腦仍可定時跑 |

影片有一句可以單獨帶走:**做需求時要自己追問**。示範中 AI 先漏了文獻、又選了作者不信任的資料源,都是被追問後才改。

## 二、「硬門禁」:三層都要看清楚

影片投影片寫「`.env` 隔離 + `hooks.json` 提交前硬門禁」,[20:51](https://www.youtube.com/watch?v=3VqQi_80mng&t=1241s) 說掃到密鑰就攔下、「AI 也推不了代碼,也繞不過去」。

### 2.1 `kele` 原始碼實際做什麼

讀 repo(最後 commit `7b1ee27`,2026-12-17,npm 版本 1.3.8):

- `skills/kele/references/hooks-init.md`:「Hooks 不做事前高危命令攔截(交給宿主原生審批),也不做任何密鑰、私鑰、憑據或 `.env` 檢查(留給安全步處理)」;**不配置或修改 `git pre-commit`**。
- Git 歷史:commit `bd332c3`、`201c21c` 版本**有**攔 `.env`、私鑰、`rm -rf`、強推 `main`;`81527c4`(2026-12-08)移除。
- 現在的兩層是:改檔後的快速 Lint/型別檢查(逾時就放行),以及結束時查 `.skip`、`it.only`、`@ts-ignore` 之類的作弊(只追問一次)。
- `references/security.md` 對密鑰只有文字約束(`.gitignore`、`git rm --cached`),加上「有裝 gstack `/guard` 就跑」;預設安裝**不含** gstack。
- 另一個 skill `dune-init` 會加 `git pre-commit`,但它檢查的是**程式註解**,不是密鑰。

結論:照影片裝 `kele`,**不會得到密鑰攔截**。要擋密鑰得另外做。

### 2.2 Antigravity Hook 的行為

[官方 Hooks 文件](https://antigravity.google/docs/hooks):

- 事件是 `SessionStart`、`PreToolUse`、`PostToolUse`、`PreInvocation`、`PostInvocation`、`Stop`,**沒有 git 專用事件**。
- 使用者與工作區的 `hooks.json`,**執行失敗一律放行**:找不到執行檔、非 0 退出、逾時(預設 30 秒)、JSON 不合法、`PreToolUse` 回不認得的 `decision`。
- 要擋,必須 **exit 0 並輸出 `{"decision": "deny"}`**;腳本自己出錯時也要走這條路。只有企業管理員強制的 Hook 是 fail-closed。

推論(文件沒示範 git):用 `PreToolUse` 配 `run_command` 檢查指令字串,只擋得到 **agent 發出的指令**,擋不到你自己在終端機打的 `git push`,字串比對也能被別的寫法繞過。

### 2.3 實務上該放哪

```mermaid
flowchart LR
    A["agent Hook<br/>早期提醒,會 fail-open"] --> B["git pre-commit 掃密鑰<br/>本機可用 --no-verify 跳過"]
    B --> C["伺服器端 push protection 與 CI<br/>本機繞不過"]
```

## 三、生態功能核實

| 影片主張 | 判定 | 補充限制 |
|---|---|---|
| Gemini 任務模式在雲端電腦跑代碼 | ✅ 已核實 | 個人版「子代理」未能核實;「回測」是跑代碼的用途之一,官方未提 |
| NotebookLM 併入成 Gemini Notebook、雙向同步 | ⚠️ 需修正措辭 | 改名與同步屬實,但仍是獨立產品 |
| Antigravity 與 Gemini App 額度分開 | ✅ 已核實 | |
| Stitch 額度也分開 | ❓ 未能核實 | |
| `@` 舊對話、按需讀取 | ✅ 已核實 | 本機 CLI 工作階段不支援 |
| `Ctrl+L` 引用選取 | ✅ 已核實 | CLI 的 `Ctrl+L` 是清畫面;Web 版用 `Ctrl+I` |
| MCP 連 Stitch | ✅ 已核實 | 需 Stitch API key |
| Firebase 外掛一句話部署 | ✅ 已核實,補條件 | **App Hosting 需 Blaze 付費方案**;傳統 Hosting 在免費 Spark 可用 |
| SSH Host 讀本機設定 | ✅ 已核實 | 遠端只支援 64 位元 Linux;強制 `ForwardAgent=no` |
| Remote 是「這個月」才有 | ⚠️ 需修正 | 主要功能 11 月推出,12 月只是增補 |
| 雲端 Automations 關機也跑 | ✅ 已核實 | 需付費方案;每次開新對話 |
| `/swarm` 多 agent 並行 | ✅ 已核實 | 全方案可用但仍是預覽版,耗額度快很多;詳見 [[antigravity-swarm-board-coordinator-verifier-sdk-source]] |
| SpaceX 收購 Cursor | ✅ 已核實 | 影片只說馬斯克「收完 Cursor」 |
| 「GeminiBot 已內測」 | ❓ 未能核實 | 查不到此名稱;最接近的是已發布的 Gemini agent |

模型名稱:示範全程用 **Neon**(見 [[gemini-4-neon-harness-swe-sweep-12-8-vs-39-why-qq]]),卡住才切 **Carbon**,兩者都是官方型號。[1:20](https://www.youtube.com/watch?v=3VqQi_80mng&t=70s) 字幕的「He 模型」推定是 **Gemini Helium**(官方部落格日期 2026-12-18,影片說「昨天剛發」,日期對不上)。

**「搬上雲」的範圍**:只帶 GitHub 型專案的設定;本機資料夾、本機的 MCP、外掛與 skills 不會跟過去。

## 四、示範成品要打折看

影片畫面(不是字幕)可見:

- [16:25 前後的儀表板](https://www.youtube.com/watch?v=3VqQi_80mng&t=975s)頂端有警示:部分資料源延遲,列出的是「Yale Shiller CAPE(**演示延迟源**)」與「xAI News(演示延迟源)」;Antigravity 背景任務列表也出現 `Seed data`。推定畫面上部分資料是示範用種子資料。
- 溫度 91.1°、「建議 AI 權益倉位上限 0–20%」都來自這個一次生成的 MVP,沒有回測或資料稽核。
- [25:45 前後的線上版](https://www.youtube.com/watch?v=3VqQi_80mng&t=1535s) 4×4 相關矩陣幾乎落在 0.87–1.00。四個不同面向相關到這種程度,值得懷疑是資料或算法問題(推定,未檢查原始資料)。

31 項單元測試通過,只代表程式照它自己的規格跑,不代表指標有意義。

## 應用案例

**案例 1:個人 side project 要真的擋住密鑰外洩**

不靠 `kele` 的 Hook。裝 `git pre-commit` 密鑰掃描(例如 gitleaks),再開 GitHub push protection。agent Hook 只當提早提醒。若仍要寫 Antigravity 的 `PreToolUse` 安全閘,照官方建議包一層:任何例外都 `exit 0` 並輸出 `deny`。寫完做兩次演練:正常指令放行、故意讓腳本拋例外也要被擋。

**案例 2:每天定時更新資料的儀表板**

雲端 Automations 前先檢查四件事:方案是否支援;權限預設改成 Request review 或確認環境裡沒有高權限憑證;API key 只放平台的 secret;失敗時有通知。儀表板上每個數字標資料時間與是否為種子資料。

**案例 3:只想借流程,不用 Google 生態**

「需求與理論依據兩份文件、公式附出處、大任務先出計畫、每個里程碑 push 一次」這四步,換 Claude Code 或 Codex 一樣成立。

## 附錄:查證紀錄

| 來源 | 方式 | 用於 |
|---|---|---|
| `kuidream/kele-ai-skills` | `git clone` 讀 `SKILL.md`、`hooks-init.md`、`security.md`、`dune-init`,看 commit 歷史;npm 套件 `npm pack --ignore-scripts` 解壓讀 `bin/cli.mjs`,**未執行** | 第二節 |
| antigravity.google/docs `hooks.md`、`remote-agents.md` | 直接下載讀原文 | fail-open、Turbo 預設 |
| Antigravity、Firebase、Google 官方部落格與說明中心、cursor.com | 由查證代理讀取後回報引文,屬摘錄層級 | 第三節 |
| 影片畫面 | 下載 720p 截 12 張圖判讀 | 第四節、型號與介面名稱 |

未能核實:Stitch 額度、個人版 Gemini 子代理、「GeminiBot」內測、「碾壓其他工具」(無對照測試)。

## 相關筆記

- [[antigravity-swarm-board-coordinator-verifier-sdk-source]] — `/swarm` 的看板、verifier 與 SDK 原始碼
- [[all-code-is-slop-lauren-tan-deterministic-checks-agent-alchemist]] — 同作者的 `kele`/`dune-init` 去註解檢查(§七)
- [[gemini-4-neon-harness-swe-sweep-12-8-vs-39-why-qq]] — Neon 模型與 harness 差異
- [[gemini-4-argon-release-benchmarks-pricing]] — Gemini 4 系列定價脈絡
- [[claude-code-team-code-review-seven-layers]] — 多層檢查,單一閘門不夠
- [[antigravity-cli-agy-hooks-plugins-headless-yaha]] — agy 的 Hook 改寫、無頭管線、外掛匯入與 Sidecar

## 來源

- [可乐AI实验室:去掉提示词管理,生态才是真降维打击!(YouTube)](https://www.youtube.com/watch?v=3VqQi_80mng)(官方 `zh` 字幕)
- [kuidream/kele-ai-skills](https://github.com/kuidream/kele-ai-skills)、[npm kele-ai](https://www.npmjs.com/package/kele-ai)
- [Antigravity Hooks](https://antigravity.google/docs/hooks)、[Remote Agents](https://antigravity.google/docs/remote-agents)、[@ mentions](https://antigravity.google/docs/at-mentions)、[SSH](https://antigravity.google/docs/ssh)、[Swarm](https://antigravity.google/docs/swarm)、[Models](https://antigravity.google/docs/models)、[Changelog](https://antigravity.google/docs/changelog)
- [Firebase App Hosting 費用](https://firebase.google.com/docs/app-hosting/costs)、[Firebase 定價](https://firebase.google.com/pricing)、[Antigravity 與 Firebase](https://firebase.google.com/docs/ai-assistance/agents/antigravity)
- [Gemini 任務模式](https://blog.google/innovation-and-ai/products/gemini-app/tasks-in-gemini-free-new-features/)、[NotebookLM 改名 Gemini Notebook](https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/)、[Google One 用量上限](https://support.google.com/googleone/answer/14534406)
- [Gemini Helium 發布](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/)、[Cursor 併入 SpaceX](https://cursor.com/blog/joining-spacex)
