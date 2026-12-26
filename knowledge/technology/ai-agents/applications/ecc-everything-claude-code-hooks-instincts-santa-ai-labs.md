# ECC(Everything Claude Code):用 hooks 強制流程、用 instincts 學你的習慣、用雙盲審查把關(AI LABS)

> 影片:[This GitHub's #1 Trending Tool Just Replaced Every Claude Code Workflow](https://youtu.be/PBkk_NYlM38)|頻道:AI LABS|2026-12-24|13:15
> ⚠️ **贊助**:影片含 Teamily AI 付費置入([6:31](https://youtu.be/PBkk_NYlM38?t=381)–[7:28](https://youtu.be/PBkk_NYlM38?t=448));片尾推作者自家社群 AI Labs Pro,說明欄另有接案服務 Autometa。
> 逐字稿為 YouTube 自動翻譯的繁中字幕(翻譯品質差,「commands」常譯成「團隊」、「subagent」譯成「特工」),**本文以畫面截圖與 [affaan-m/ECC](https://github.com/affaan-m/ECC) 原始碼校正**(clone 於 commit `88e768f`,2026-12-23,版本 2.2.3,MIT)。我沒有安裝或執行 ECC。

## 重點整理

- ECC 是一套大型 Claude Code 工作流包:**329 個 skill、72 個 agent、99 個指令**(與 repo 目錄數量一致),也支援 Codex 等其他工具。
- 它和多數工作流的差別:一部分規則寫成 **hook**(由程式執行,agent 不能忘記或略過),不只是提示詞。
- **持續學習**把你的習慣記成 instinct,信心分數達 0.7 才載入新 session;背景觀察器**預設關閉**,而且 **原生 Windows 上開了也不會跑**(影片沒提)。
- 審查可用 `santa-method`:兩個互不知情的 reviewer 都通過才算過,最多三輪。
- 代價:作者的示範 app 用了約 **7,400 萬 token**,一次完整雙盲審查約 45 分鐘(作者自述)。小東西不必用。
- 建議裝最小版,需要什麼再請 agent 加。

## 流程

```mermaid
flowchart LR
    A["plan-prd<br/>追問需求"] --> B["plan<br/>拆單一任務"]
    B --> C["plan-canvas<br/>瀏覽器批註"]
    C --> D["TDD 實作<br/>GateGuard 攔寫檔"]
    D --> E["子 agent 審查<br/>santa-method 雙盲"]
    E --> F["click-path-audit<br/>逐鈕走查"]
    F --> G["ui-demo<br/>錄示範影片"]
    D -.-> H["instinct 學習<br/>需手動開啟"]
```

## 1. 它多做了什麼([0:39](https://youtu.be/PBkk_NYlM38?t=29))

- **量多**:除了寫程式,還有競品分析、影片剪輯等;`council` skill 讓四個視角(架構師、懷疑者、務實者、批評者)辯論拿不定的決定([1:34](https://youtu.be/PBkk_NYlM38?t=84))。
- **hook 與提示詞的差別**([2:25](https://youtu.be/PBkk_NYlM38?t=135)):session 拉長後 agent 會忘掉提示詞規則,hook 是程式,不會忘。
- **GateGuard(事實閘門)**:第一次建檔或改檔先拒絕,要 agent 說明誰引用它、影響哪些 API、資料格式、使用者原話,再重試([2:47](https://youtu.be/PBkk_NYlM38?t=157)、[7:56](https://youtu.be/PBkk_NYlM38?t=466))。

![示範畫面:寫檔被 GateGuard 擋下,訊息顯示本次 session 已第 22 次拒絕](assets/ecc-everything-claude-code-hooks-instincts-santa-ai-labs/gateguard-deny.jpg)

畫面右上方訊息寫著 `denial #22 this session`,並附關閉方式 `ECC_GATEGUARD=off`、路徑豁免 `GATEGUARD_EXEMPT_GLOBS`。每次拒絕都多一輪往返,這是 token 成本的一部分。

- **獨立審查子 agent**([3:00](https://youtu.be/PBkk_NYlM38?t=170)):✅ `rules/common/agents.md` 要求寫完程式後用 `ecc:code-reviewer`。**注意這是 rule(提示詞),不是 hook**,agent 仍可能略過;影片把兩者放在一起講,容易誤以為審查也是強制的。

## 2. 安裝([4:19](https://youtu.be/PBkk_NYlM38?t=249))

```bash
# 最小版:rules、agents、commands、核心流程,不含 hook
npx ecc-universal@2.2.3 install --profile minimal --target claude

# core = minimal + hooks-runtime;hook 一定要明確同意或拒絕
./install.sh --profile core --enable-hooks --target claude
./install.sh --profile core --no-hooks --target claude

# 之後才要 hook
./install.sh --target claude --modules hooks-runtime --enable-hooks
```

- 影片建議拿小版指令改成啟用 hooks([4:43](https://youtu.be/PBkk_NYlM38?t=273))。README 寫明 `minimal` **刻意不含** `hooks-runtime`;安裝器遇到會帶入 hook 的組合,沒給 `--enable-hooks` 或 `--no-hooks` 就停下來不寫任何東西。
- 也可用 plugin:`/plugin marketplace add https://github.com/affaan-m/ECC` 加 `/plugin install ecc@ecc`。兩種方式**擇一**,README 警告重複安裝會讓 hook 跑兩次。
- `ui-demo`(media-generation 模組)與設計類 skill 不在最小版,需另外請 agent 加([8:11](https://youtu.be/PBkk_NYlM38?t=481)、[9:57](https://youtu.be/PBkk_NYlM38?t=587))。✅ 對照 `manifests/install-modules.json`。
- 另一個做法:直接把 repo 連結貼給 agent,說你要做什麼,讓它挑著裝([12:34](https://youtu.be/PBkk_NYlM38?t=744))。這等於讓 agent 執行第三方安裝腳本,建議先看它要裝什麼。

## 3. 規劃([5:13](https://youtu.be/PBkk_NYlM38?t=303))

1. `/plan-prd`:先追問使用者是誰、解決什麼問題,寫成 PRD。
2. `/plan`:挑一個任務轉成實作計畫。
3. `/plan-canvas`:計畫在瀏覽器打開,點任一段留言送回 agent,改到滿意再核准。

## 4. 實作、測試、示範([7:28](https://youtu.be/PBkk_NYlM38?t=438))

- 每個任務**先寫會失敗的測試**,再寫程式讓它通過(`tdd-workflow`)。
- 建完自動在瀏覽器用桌機與手機尺寸測,再交子 agent 審。
- `click-path-audit`([8:43](https://youtu.be/PBkk_NYlM38?t=513)):指定範圍,逐個按鈕走使用者路徑找壞掉的地方。
- `santa-method`([9:07](https://youtu.be/PBkk_NYlM38?t=537)):兩個沒有建置脈絡的 reviewer 分頭檢查,互不知道對方存在;**兩人都過才算通過**,否則修掉後換兩個新的,最多三輪。✅ `skills/santa-method/SKILL.md` 的 `MAX_ITERATIONS = 3`。
- `ui-demo`([9:53](https://youtu.be/PBkk_NYlM38?t=583)):沿主要路徑錄一支帶游標與字幕的示範影片,改版後重跑即可。

## 5. 學你的習慣:instincts([10:28](https://youtu.be/PBkk_NYlM38?t=618))

- hook 記錄你的操作,背景觀察器分析後產生 instinct,附信心分數 0.3–0.9;反覆出現就加分,被你糾正就扣分。
- **SessionStart 只載入信心 0.7 以上**的(`scripts/hooks/session-start.js` 的 `DEFAULT_INSTINCT_CONFIDENCE_THRESHOLD = 0.7`)。
- `/instinct-status` 看清單;`/evolve` 把相關 instinct 併成 skill;`/hookify` 把你一再糾正的事做成 hook。
- `skill-compliance`(`skill-comply` skill,[11:25](https://youtu.be/PBkk_NYlM38?t=675)):用難度遞增的情境量 agent 實際照做多少。很花額度,只測重要的。

![示範專案學到 17 條 instinct,只有 3 條達 70% 以上,其餘 14 條都是 50%](assets/ecc-everything-claude-code-hooks-instincts-santa-ai-labs/instinct-status.jpg)

畫面值得注意:17 條裡只有 3 條過門檻,所以跑完一個專案,**實際會帶到下次的很少**。

影片沒講、repo 有寫的限制:

| 項目 | 內容 |
|---|---|
| 預設 | `observer.enabled: false`,要手動開 |
| **Windows** | 原生 Windows(Git Bash/MSYS2)上觀察器會回報啟動成功,但 hook 結束時被系統一起關掉,**永遠不分析**(issue #2489)。需 WSL2、Linux 或 macOS |
| 模型與頻率 | 預設用 `haiku`,每 5 分鐘、累積至少 20 筆觀察才分析 |
| 資料 | 觀察器把 session 紀錄文字送給模型分析,走你自己的額度 |
| 版本 | 受限模式需要 Claude Code 2.1.314 以上,較舊版本只保留觀察不分析 |

## 6. 什麼時候用([12:00](https://youtu.be/PBkk_NYlM38?t=710))

- 出錯代價高的工作:值得。作者稱完整流程抓到只有很徹底測試才看得到的問題。
- 小東西:跳過,agent 自己做就行。
- 這是工作流,不是模型;效果仍取決於你用的模型(示範畫面是 Opus 5.6)。

## 應用案例

- **金流或權限功能上線前**:只對這一塊跑 `santa-method`,兩個 reviewer 用同一份檢查清單,不讓寫程式的 agent 自己審。
- **改舊專案怕 agent 亂建檔**:只開 GateGuard 類 hook,並把產生檔、素材目錄加進 `GATEGUARD_EXEMPT_GLOBS`,避免像示範一樣一直被擋圖檔。
- **不裝整包,只抄做法**:「寫檔前先列出誰引用它、使用者原話是什麼」可以自己寫成一個 PreToolUse hook,成本和行為都看得清楚。
- **Windows 使用者**:別期待開了 instinct 學習就有效果;要嘛在 WSL2 跑,要嘛用 CLAUDE.md 或自家記憶機制記習慣。

## 附錄:查證紀錄

| 影片說法 | 結果 | 依據 |
|---|---|---|
| 超過 30 萬星 | ✅ 已核實 | GitHub API,2026-12-26 查得 329,296 星、47,992 fork |
| Google、OpenAI、Anthropic 沒有任何 repo 有這麼多星 | ✅ 已核實 | 查各組織最高星:anthropics/skills 212,378、openai/codex 140,117、tensorflow 200,307 |
| 329 skill、72 agent、99 指令 | ✅ 已核實 | repo 目錄計數 |
| 「GitHub 排名第一的 trending」 | ❓ 未能核實 | 沒有查 trending 歷史 |
| 每個 session 都指示用獨立子 agent 審查 | ⚠️ 需補充 | 是 rule 文字要求,不是 hook 強制 |
| 信心達 70% 才載入 | ✅ 已核實 | `session-start.js` |
| santa-method 兩人全過、最多三輪 | ✅ 已核實 | skill 文件與示範畫面 |
| 示範用約 7,400 萬 token、雙盲審查約 45 分鐘 | ❓ 作者自述 | 無法重現;token 組成(快取讀取占比)未公開 |

安全提醒:hook 會在你的電腦上執行第三方程式,涵蓋幾乎每次工具呼叫(`hooks/hooks.json` 掛在 PreToolUse、PostToolUse、Stop、SessionStart 等)。裝之前讀一遍、固定版本號;README 也提醒只從官方來源安裝。我沒有做安全審查。

## 相關筆記

- [[issue-108]]:ECC 改名前(everything-claude-code)的首次介紹
- [[superpowers-vs-matt-skills-strong-model]]:模型變強後,大型工作流包還要不要裝
- [[ub-mode-uncle-bob-quality-gate-skill-crapper-dryer-mutator]]:另一套用程式量測把關 agent 的做法
- [[cross-model-review-claude-codex-harness]]:跨模型互審,對照同模型雙盲
- [[skill-evaluation-four-layer-checklist-google-qq]]:怎麼量 skill 有沒有被照做
- [[antigravity-project-lifecycle-google-ecosystem-hooks-fail-open-kele]]:hook 失敗時放行的風險

## 來源

- 影片:[https://youtu.be/PBkk_NYlM38](https://youtu.be/PBkk_NYlM38)(AI LABS,2026-12-24,YouTube 自動翻譯繁中字幕+畫面截圖;含 Teamily AI 贊助)
- [affaan-m/ECC](https://github.com/affaan-m/ECC)(commit `88e768f`;讀 `README.md`、`manifests/`、`hooks/`、`rules/common/`、相關 `skills/`)
- GitHub API(星數查詢,2026-12-26)
