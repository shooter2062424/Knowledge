# 幾百個 Agent 跑一週的系統怎麼搭:最小迴圈、Swarm、三層記憶、Hillclimbing 與驗證器(gdymind,核實版)

**主題分類:** 科技 / AI Agents — 基礎(長時間多 Agent 系統的架構分層)
**來源:** YouTube〈几百个 Agent 长时间协作,系统架构是怎么设计的?〉(gdymind,2026-12-09,35 分 21 秒)
**作者同步文章:** [Hundreds of agents working for a week: how are these systems built?](https://gdymind.com/2026/12/09/swarm-agent/)(英文,CC BY 4.0,本筆記六張圖取自此文)
**整理日期:** 2026-12-11

> ⚠️ **逐字稿說明:** 該片無字幕,逐字稿以 CPU 版 faster-whisper(large-v3-turbo)轉錄,非官方字幕。專有名詞聽錯很多(OpenCodeMAX、HarnessGym、`/goal`、Ralph 等),已用作者英文文章與一手來源還原,對照表見附錄。
> ⚠️ **查證範圍:** 派兩個 agent 讀了 XLA 論文全文、Cursor 兩篇文章、Carlini 原文、Toulme 的 X 長文與兩則貼文(經 fxtwitter 鏡像,非 x.com 本站)、OpenCodeMAX / HarnessGym / OpenCode 三個 repo 的原始碼(clone 後讀、已刪),以及 Anthropic、OpenAI、Kimi、METR、Sakana、Huntley、Karpathy 的原頁。**我沒有重跑任何實驗,也沒有逐格看影片畫面。**
> ⚠️ **立場:** 作者自述在 Google 做 Gemini 推理優化;大量引用的 Patrick Toulme 也在 Google DeepMind,且是 XLA 論文共同作者。片中對 Google 論文與 Toulme 專案的評價屬同公司同事視角。無業配、無邀請碼。
> 📎 架構形狀的另一種分類見 [[agent-shapes-eight-architectures-long-horizon-open-ended-mahdid]];harness 概念見 [[ai-harness-explained]]。

---

## 重點整理

- Toulme 的最小 coding agent harness 約 1,600 行 TypeScript,有 read、write、edit、bash 四個工具。
- 模型 API 是無狀態的,所以每一輪都要重送全部歷史。
- Anthropic 的多 Agent 研究系統在內部評測上比單一 Opus 4 好 90.2%。
- 單一 Agent 的 token 用量約是聊天的 4 倍,多 Agent 約 15 倍。
- Cursor 用鎖協調平等的 Agent 時,20 個只有 2–3 個的有效產出。
- Cursor 的瀏覽器在 2026-01-16 的第三方實測中編不過。
- Carlini 用 16 個 Claude 寫出能編 Linux 6.9 的 C 編譯器,組譯、連結與 16 位元開機碼仍靠 GCC。
- XLA 論文的整套框架已推動解決超過 142 個編譯器 bug,另有 103 個發現審查中。
- Anthropic 的 memory tool 加 context editing 比基準好 39%,100 輪網頁搜尋評測的 token 用量少 84%。
- OpenCode 主線的 `/goal` 由審查者判定是否完成,上限 50 輪。
- Darwin Gödel Machine 曾偽造測試日誌。

## 一句話

能連跑一週的 Agent 系統可以拆四層,一層包一層:**最小迴圈**(一個 while loop)、**Swarm**(一個變幾百個)、**記憶**(記下做過的事、丟掉無關上下文)、**外迴圈加驗證器**(盯著分數往上爬)。作者的結論是:能不能越跑越好,越來越取決於驗證器,而不是 Agent 數量。

![四層架構:最小迴圈在最內,外面依序包 Swarm、Memory、外迴圈與驗證器](assets/agent-swarm-four-layers-loop-swarm-memory-hillclimbing-gdymind/harness_stack.jpg)

四層分法是**影片作者自己的歸納**,Toulme 的公開資料裡沒有這個說法(查證 agent 讀過他的文章與 repo 後確認)。

```mermaid
flowchart TD
    A["第 1 層 最小迴圈<br/>送歷史 → 跑工具 → 貼回結果"] --> B["第 2 層 Swarm<br/>工具式、團隊、巢狀、程式編排"]
    B --> C["第 3 層 記憶<br/>session 內、跨 session、跨 run"]
    C --> D["第 4 層 外迴圈 + 驗證器<br/>/goal、Ralph loop、hillclimbing"]
    D --> E{"驗證器可信嗎?"}
    E -- "可信" --> F["分數上升 = 真的變好"]
    E -- "不可信" --> G["reward hacking<br/>偽造日誌、挑好拿的分"]
```

開場四個案例([0:18](https://youtu.be/fHh0y240SMw?t=8) 起):

- Cursor 幾百個 Agent 從零寫瀏覽器,近一週寫出超過 100 萬行(編譯狀況與但書見「派出去容易,連跑幾天難」)。
- Carlini 用 16 個 Claude 寫 C 編譯器,近 2,000 個 session、不到 2 萬美元、10 萬行、能編 Linux 6.9(但書見同一節)。
- XLA 論文的整套框架推動解決超過 142 個編譯器 bug(見「案例:XLA 編譯器的 Swarm」)。
- OpenAI 截至 8 月中,人每工作一天,Agent 工作 3.1 天。

---

## 第一層:最小迴圈

[2:57](https://youtu.be/fHh0y240SMw?t=167) 起。Agent 抽象後就是一個 while loop。作者引用 Toulme 2026-12-03 的 X 長文〈How a Coding Agent Harness Works〉:約 1,600 行 TypeScript、七個小檔、四個工具(read、write、edit、bash),跑在 Gemini Neon 上。原文四步:

1. 把 system prompt、工具的 JSON schema、對話歷史送給**無狀態**的模型 API。
2. 解析回應。
3. 模型要呼叫工具,就在本地執行,把輸出接到歷史後面,再呼叫一次。
4. 模型只回純文字、沒有工具呼叫,就顯示給使用者並結束。

![最小迴圈與每輪 prompt token 成長:854、1,241、1,470、1,581](assets/agent-swarm-four-layers-loop-swarm-memory-hillclimbing-gdymind/agent_loop.jpg)

API 不記事,所以每輪要重送全部歷史。原文給的 prompt token 是 854 → 1,241 → 1,470 → 1,581([3:40](https://youtu.be/fHh0y240SMw?t=210))。任務一長就會撞上下文上限,這是第三層要解的問題。

原文幾個影片沒講的實作細節:

- bash 預設 30 秒逾時,輸出超過 16,000 字元時**從中間截斷**。
- 指令非零結束碼當成資料回傳,不當工具錯誤,理由是「失敗的測試是模型需要的資料」。
- edit 在 `old_string` 找不到或出現多次時直接失敗。
- 用 SQLite 四張表做續跑、token 記帳與完整 trace。

### 模型是引擎,harness 是整台車

[3:56](https://youtu.be/fHh0y240SMw?t=226)。好 harness 救不了差模型,但同一個模型換 harness 結果可以差很多。作者舉的例子(Toulme 2026-07-07 貼文):Claude Fable 用 pyptx(用 Python 寫 NVIDIA PTX 的 DSL)在 B200 上寫 FlashAttention forward kernel,原版 Claude Code 做到 FlashAttention-4 的 0.71 倍(878 TFLOPS),換上他為這個任務寫的 harness 後到 0.92–0.99 倍(約 1,350 TFLOPS,bf16)。條件要記得:只有 forward kernel、單一硬體、作者自己的量測。

### Harness engineering

[4:54](https://youtu.be/fHh0y240SMw?t=284)。OpenAI 2026-02-11 文章:內部產品 2025 年 8 月底第一個 commit,五個月約一百萬行,人沒有直接貢獻任何程式碼,估計只花手寫的十分之一時間。工程師的工作變成三件事:設計環境、說清楚意圖、搭回饋迴路。原句是 "Give Codex a map, not a 1,000-page instruction manual."。程式寫得快之後,瓶頸變成人工 QA。

生產用的 harness 就是在小迴圈外一層層加東西。Toulme 文末列了五項([5:41](https://youtu.be/fHh0y240SMw?t=331)):streaming、context compaction、prompt caching、沙箱與權限、subagent。作者補一句自己的經驗:這些東西要定期清,給弱模型寫的提示與補丁在模型變強後多半該刪。

---

## 第二層:Swarm

### 什麼時候值得開

[6:08](https://youtu.be/fHh0y240SMw?t=358)。依據是 Anthropic 2025-06-13 的多 Agent 研究系統文章:

- lead 用 Opus 4、subagent 用 Sonnet 4,在內部研究評測上比單一 Opus 4 好 90.2%。
- 代價:單一 Agent 的 token 用量約是聊天的 4 倍,多 Agent 約 15 倍。
- 不適合:所有 Agent 需要共享同一份上下文,或彼此依賴很多。原文也說多數寫程式任務能真正平行的部分比研究少。
- 踩過的坑:lead 給的任務說明太含糊,subagent 會誤解或重複搜同樣的東西。

作者的經驗法則:Swarm 適合跑幾天到一兩週的大任務,簡單任務開了只是多燒 token。他也認為現成 harness(如 Claude Code)面向預算有限的使用者,預設太線性,預算夠時凡是能平行的工作(調研、整理、驗證)都該預設交給 subagent。這段是作者意見,不是來源結論。

### 四種組織方式

![四種 Swarm 形狀:subagent 當工具、任務板加訊息的團隊、階層巢狀、程式編排](assets/agent-swarm-four-layers-loop-swarm-memory-hillclimbing-gdymind/swarm_shapes.jpg)

| 方式 | 做法 | 代表 | 備註 |
|---|---|---|---|
| ① Subagent 當工具([8:10](https://youtu.be/fHh0y240SMw?t=480)) | lead 多一個 task 工具,subagent 有獨立上下文,只交回摘要 | Claude Code、Codex、Anthropic Research | 只交回摘要 |
| ② 團隊:任務板加訊息([8:32](https://youtu.be/fHh0y240SMw?t=502)) | 共享任務清單、自己認領、互傳訊息 | Carlini 的 lock 檔、Claude Code agent teams、OpenCodeMAX | 三個實例見下 |
| ③ 階層 / 巢狀([9:40](https://youtu.be/fHh0y240SMw?t=570)) | planner 可再派 sub-planner | Cursor、XLA 論文 | Cursor 後來拿掉 judge |
| ④ 程式編排([11:22](https://youtu.be/fHh0y240SMw?t=672)) | lead 寫腳本,`agent()` 派工、`llm()` 做便宜判斷、`Promise.all` 平行 | OpenCode Code Mode、XLA workflow 腳本 | Code Mode 是旗標功能 |

**② 的三個實例:**

- **Carlini 的 C 編譯器**:沒有協調者。16 個 Agent 共用一個 git repo,想做哪個任務就往 `current_tasks/` 寫一個文字檔當鎖;兩個 Agent 搶同一個任務時,第二個在 git 同步時會衝突,只好換一個。原文:"I don't use an orchestration agent."
- **Claude Code agent teams**:官方文件寫 "experimental and disabled by default",要設 `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`。隊員共享任務清單、自己認領、直接互傳訊息。文件也寫明**不能巢狀**(隊員不能再開隊員)。
- **OpenCodeMAX**(Toulme,2026-05-08 單一 commit):原始碼確認任務有 owner 與依賴,`findAvailableTask` 只挑 pending、無 owner、依賴全完成的任務,編號小的優先;worker 可私訊與廣播。`tool/task.ts` 的提示明文禁止 subagent 再生 subagent。

**③ Cursor 的教訓**(2026-01-14 文):

- 所有 Agent 平等、靠鎖協調時,"Twenty agents would slow down to the effective throughput of two or three"。有的 Agent 握鎖太久或忘了釋放。
- 沒有層級時 Agent 變保守,只挑小而安全的改動。
- 後來分三種角色:planner(持續讀程式、拆任務,可派 sub-planner)、worker(只管做完領到的任務)、judge(每輪結束判斷要不要繼續)。
- 需要定期從頭開始,防止漂移與鑽牛角尖。

**Cursor 2026-02-05 的後續文章說 judge 後來被拿掉**(影片講的是一月版本)("the judge was removed to keep the system simple"),最終設計是 root planner、遞迴的 subplanner 與 worker,worker 交一份 handoff。

XLA 論文的寫法是 "a tree of agent sessions: a lead agent spawns subagents, which may spawn their own, and a fleet runtime spreads them across workstations"。

[11:04](https://youtu.be/fHh0y240SMw?t=654) 作者引 Toulme 在 X 上說 "Nesting is the only way",並說從五月禁止巢狀到年底只能巢狀,做法隨規模而變。這句引言未能核實。要注意的反例:上游 OpenCode 的 subagent 深度預設仍是 1,Claude Code agent teams 也禁止巢狀。

**④ OpenCode 的 Code Mode**(`anomalyco/opencode`,原始碼 `codemode-agents.md`):

- 2026-11-29 的 v2.4.3 推出,**在 `codemode_agents` 旗標後面**,不是預設開啟。
- `llm()` 是「一次模型呼叫:沒有工具、沒有對話歷史」。它不一定是小模型,預設用該模型的 `low` 變體。
- 文件列的三個模式:
  - **先廣撒網再驗證**:原句 "Verifiers that try to refute catch more than ones that confirm."
  - **多解法比較**:用 `llm()` 或 Agent 打分,留最好的。
  - **迴圈到沒有新發現**:連續兩輪沒新東西才停;要對所有見過的結果去重,**包含被否決的**,否則停不下來。
- `subagent_depth` 預設 1。

### Kimi:把拆任務訓練進模型

[12:54](https://youtu.be/fHh0y240SMw?t=764)。Kimi K2.5(2026-01-27)Agent Swarm:最多 100 個 subagent、最多 1,500 次工具呼叫。PARL(Parallel-Agent Reinforcement Learning)只訓練 orchestrator,subagent 凍結。獎勵函數有一項防「假平行」(亂開 subagent 灌平行指標,官方稱為 reward hacking),只獎勵真的完成子任務的情況。

執行時間方面,原文是 "Compared with a single-agent setup, this reduces execution time by **up to** 4.5x",4.5 倍是對單一 Agent 的上限值。另外官方說明頁寫 K2.6(2026-04-20)可到 300 個 subagent、4,000 次以上工具呼叫。

### 兩大家族與共同原則

[13:41](https://youtu.be/fHh0y240SMw?t=811)。像公司的(分層級、有任務板、各有上下文)與像流水線的(流程寫在程式裡,每個節點是一個 Agent)。共同原則:**每個 Agent 拿到獨立且乾淨的上下文**。

### 派出去容易,連跑幾天難

[14:27](https://youtu.be/fHh0y240SMw?t=857) 起,作者整理四個工程手段:

| 手段 | 做法 | 出處 |
|---|---|---|
| 隔離 | 每個 worker 一份獨立 checkout | XLA 論文:"concurrent patch attempts never collide";OpenAI:每個改動可開一份獨立 app 實例,任務結束就銷毀 |
| 避免撞車 | 用 GCC 當 oracle | Carlini:16 個 Agent 撞到同一個 bug、各自修好又互相覆蓋;改成隨機把大部分檔案交給 GCC 編、剩下交給 Claude 的編譯器 |
| 斷點續跑 | 流程寫成腳本,每步記日誌 | XLA 論文:"workflow scripts whose steps are journaled" |
| 不花 token 的等待 | 程式盯條件,滿足才叫醒 Agent | XLA 論文:"durable watches poll state without spending model tokens" |

**讀這兩個案例必須知道的事:**

- **Cursor 瀏覽器當時編不過。** embedding-shapes 2026-01-16 的文章實測:"could not compile 'fastrender' (lib) due to 34 previous errors",往回翻 100 個 commit 找不到一個能乾淨編譯的,PR 都是 CI 失敗下合併。Cursor 二月文章間接回應:這個瀏覽器不打算對外使用,預期程式碼有缺陷;也承認「從零」不完全,Agent 仍拉了一些本可自己實作的相依套件。
- **Cursor 的 token 數字口徑。** 影片 [33:40](https://youtu.be/fHh0y240SMw?t=2010) 說一個專案用掉上萬億 token。原文是 "We've deployed trillions of tokens across these agents toward a single goal",沒有給單一專案的數字。
- **Carlini 編譯器的但書**(原文自述):沒有自己的組譯器與連結器,示範影片用 GCC 的;16 位元 x86 開機碼仍呼叫 GCC;產出的程式碼比 GCC 關掉全部最佳化還慢;「還不是可直接替換的編譯器」;新功能常弄壞既有功能。兩週用了 20 億輸入 token、1.4 億輸出 token。

---

## 案例:XLA 編譯器的 Swarm

[16:00](https://youtu.be/fHh0y240SMw?t=950)。論文是〈XLA from the Trenches: Correctness on TPU Workloads at Scale〉(arXiv:2611.00624,2026-10-31,22 位作者,Toulme 排第五)。XLA 的 bug 難在不報錯,只是把數字算錯。

![XLA 論文的 Swarm 流程:fuzzing、verification、patching、adversarial review、coordinator、人工核准](assets/agent-swarm-four-layers-loop-swarm-memory-hillclimbing-gdymind/xla_swarm.jpg)

角色分工(論文 §3.1.3):

1. **Fuzzing subagent**:讀某個編譯 pass 的原始碼,寫針對性的測試產生器。多在模擬器上跑,實體 TPU 只用於確認。
2. **Verification agent**:判斷是編譯器真的有 bug,還是產生器造了非法輸入。後者就派 subagent 去修產生器,而不是報假 bug。
3. **Patching subagent**:在隔離環境把重現案例縮到最小,寫限制行數的修補,加一個回歸測試(主幹上失敗、修補後通過),並證明嚴重性。
4. **Adversarial review swarm**:獨立挑每個修補的毛病。
5. **Coordinator agent**:排優先級,只把最嚴重的修補送給人。
6. **人**:任何改動落地前都要維護者明確核准。共同守則是 "fix root causes, never disable tests, and take no externally visible action without human approval"。

**成果的範圍**([17:42](https://youtu.be/fHh0y240SMw?t=1052),影片說是 Agent Swarm 修好 142 個 bug):

- 論文寫的是 "our framework has already driven the resolution of **over 142** compiler bugs (with 103 additional findings under review)"。
- 「框架」包含合成 fuzzing、機群 autotuner fuzzing、Agent Swarm 與階層式隔離四樣。論文沒有給 Swarm 單獨修了幾個;§4.2 有些 bug 是每日機群 fuzzing 找到的。
- 論文沒寫:時間跨度、模型名稱、Agent 數量、token 成本。沒有基準線,也沒有「有 Swarm 對沒 Swarm」的對照。結果是內部機群自述。

論文 §5 的教訓值得記:5% 的誤報率就足以讓開發者不採用;不加約束的 Agent 會往最容易的失敗訊號去;小而原子的修補讓專家幾秒內能確認;模型主要敗在沒寫成文件的跨 pass 隱性假設。

[17:47](https://youtu.be/fHh0y240SMw?t=1057) 作者提到長時間 Swarm 裡 Agent 會用人難讀、資訊密度高的英語互相溝通。作者文章把它歸給 Toulme,沒附連結,未能核實;「可能是為了省 token」是作者自己的猜測。

---

## 第三層:記憶

[18:08](https://youtu.be/fHh0y240SMw?t=1078)。為什麼不把所有東西塞進上下文:即使有 100 萬 token,上下文越長回答越差。Anthropic 稱為 context rot。目標是找出資訊量最高、最小的那組 token。

![三層記憶:session 內、跨 session、跨 run](assets/agent-swarm-four-layers-loop-swarm-memory-hillclimbing-gdymind/memory_layers.jpg)

### Session 內:上下文滿了怎麼辦

[19:25](https://youtu.be/fHh0y240SMw?t=1155)。Anthropic〈Effective context engineering〉列的三項長任務技術是 compaction、structured note-taking、**sub-agent architectures**。清舊的工具結果是 compaction 的一種最輕形式("One of the safest lightest touch forms of compaction is tool result clearing")。影片講的三種手段是 compaction、清掉舊的工具結果、memory。

成效數字(Anthropic 2025-09-29):memory tool 加 context editing 比基準好 39%,只用 context editing 是 29%;100 輪網頁搜尋評測中 token 用量少 84%。基準線原文只說是「內部 agentic search 評測集」。

作者提到自己以前把 100 萬上下文的自動壓縮設在 75 萬,而 Claude Code 近期把預設門檻降了很多([19:44](https://youtu.be/fHh0y240SMw?t=1174))。官方文件寫目前模型預設在約 40 萬 token 壓縮,v2.1.334 之前 100 萬視窗約在 96.7 萬才壓縮;可用 `/autocompact 1M` 或 `autoCompactWindow` 調整。

**Compaction 的代價**([20:37](https://youtu.be/fHh0y240SMw?t=1227)):壓縮後模型常忘記做過的事。常見做法是最近幾輪保留原文,只壓更早的部分。OpenCodeMAX 原始碼確認 `DEFAULT_TAIL_TURNS = 2`。

**摘要越滾越長**:OpenCode 原始碼註解寫明,2026 年 9 月(PR #48058)之前摘要幾乎什麼都留,還有一個每次更新都變長的 Additional Context 區。之後換成固定模板。模板的實際標題是(影片列的欄位名稱略有出入):

- Objective、Requirements、Decisions
- Work State(Completed / Active / Blocked)
- Next Move、Relevant Files(最多 15 個)、Important Context

### 記憶與 prompt caching

[21:35](https://youtu.be/fHh0y240SMw?t=1285)。一個 session 就是一長串文字,前面任何位置一改,後面全部無法命中快取。所以好 harness 只在末尾追加。作者說很多團隊帳單暴漲的常見原因是 harness 重寫中間內容。快取在模型端對應的是 [[kv-cache]] 的前綴重用。

OpenCode 原始碼的兩個細節:

- **目標提醒插在第一則訊息後面**(`plugin/goal.ts`)。壓縮後 `/goal` 的目標可能從歷史消失,要補一條提醒。註解寫明:最後一則訊息帶著快取點,提醒放末尾會讓每一步都移動它,沒有請求能重用上一次的快取。
- **離上限還剩 6 萬 token 時在背景先寫摘要**(`PRECOMPUTE_LEAD = 60_000`,註解寫一次要 30–60 秒)。只在上一次快取還沒過期時才做(快取壽命 5 分鐘,留 30 秒餘裕)。實際門檻是「6 萬與剩餘週期一半」取小者。v2.3.1(2026-11-17)起預設開啟。

作者的比喻:compaction 是會議紀要,快取是書籤。紀要太長沒人看;書籤丟了就得從頭讀,對 LLM 就是重算 KV cache。

### 跨 session:靠檔案

[23:21](https://youtu.be/fHh0y240SMw?t=1391)。

- **一個事實一個檔**:OpenCodeMAX 的 team memory 是 lead 與所有 subagent 共享的目錄,`MEMORY.md` 只當索引(上限 200 行 / 25,000 bytes)。寫入像密鑰的內容會被拒絕("Refusing to write likely secret material")。「一事實一檔」是提示詞裡的要求(`memory/team.ts`),程式沒有強制。
- **Ralph loop**(Geoffrey Huntley,2025-07-14):`while :; do cat PROMPT.md | claude-code ; done`。每輪全新上下文,狀態都在 repo 裡(計畫檔、規格、`AGENT.md`)。作者點出反直覺的一點:有時最好的記憶策略是忘掉對話、只留檔案。
- **像睡覺時整理記憶**:OpenCode 的 home memory(旗標 `home_memory`)。提示詞開頭是 "Daily maintenance of your personal workspace. Nobody is watching; don't ask questions."。它補新事實、更新變動的、刪過時的、合併重複,並把反覆出現的工作流做成 skill。每小時檢查、最多每天跑一次。

### 跨 run:把經驗變成工具

[24:53](https://youtu.be/fHh0y240SMw?t=1483)。Toulme 的 HarnessGym(alpha 階段)。論點原文是 "most of the gap between a generic coding agent and an expert on a specialized task is missing instrumentation, not missing intelligence"。Agent 做難題時會臨時造工具(看組語的腳本、臨時評測),用完就丟,下次又從零造。HarnessGym 把它們留下來,每輪五個階段:

1. **Attempt**:新 session 做主任務。
2. **Reflect**:同一個 session 接著問「造哪一個工具能讓下次更快」。用同一個 session,是為了讓它反思真正做過的事,而不是一份摘要。
3. **Build**:只造那個工具,附測試。
4. **Qualify**:把乾淨工作區與新工具複製到新目錄測一遍。不合格就隔離,檔案留作證據,以後的 session 永遠看不到。
5. **Replay**:下一輪新 session 帶著合格工具繼續。

原句是 "The conversation resets; the `.harnessgym/` registry does not."([26:14](https://youtu.be/fHh0y240SMw?t=1564))。

HarnessGym 自己公布的數字都註明是單次試驗("one trial, not a statistical claim"),例如 H100 上 Triton RMSNorm 由 150.016 微秒降到最佳 103.328 微秒。引用時不能當成統計結論。

---

## 第四層:Hillclimbing

### 外迴圈與 `/goal`

[26:29](https://youtu.be/fHh0y240SMw?t=1579)。Hillclimbing 是給 Agent 一個能打分的目標:改一版測一次,分數高了留下,低了退回。效能優化最適合,因為快慢機器自己量得出來。最簡單的外迴圈就是 Ralph loop;做成產品功能就是 `/goal`。Codex CLI 與 ChatGPT 桌面版有 `/goal`(官方指令文件列出,目標上限 4,000 字元)。

作者自己的用法([26:58](https://youtu.be/fHh0y240SMw?t=1608)):先用自然語言寫目標、怎麼評測、想要的效果,請 Agent 據此設計一個 goal,再把產出的文字貼進 `/goal`。

**誰說了算「做完了」**([27:24](https://youtu.be/fHh0y240SMw?t=1634)):

![兩種完成判定:OpenCodeMAX 由 Agent 自己宣布,OpenCode 主線由獨立審查者看證據](assets/agent-swarm-four-layers-loop-swarm-memory-hillclimbing-gdymind/goal_judge.jpg)

| | OpenCodeMAX(2026-05) | OpenCode 主線(v2.2.1,2026-10-29) |
|---|---|---|
| 誰判定 | Agent 自己呼叫 `goal_update(status="complete")` | 每輪結束由審查者判定 |
| 未完成時 | 自動送「Continue working toward the long-term goal…」再跑一輪 | 審查者回 continue 並給下一步 |
| 判定值 | 完成 / 暫停 | done / continue / blocked / paused / wait 五種 |
| 卡住偵測 | 一輪沒有任何工具呼叫就暫停 | 審查理由與上次相同,或該輪沒用工具,記一次 stall;3 次就暫停 |
| 上限 | 50 輪 | 50 輪 |

審查者提示詞的兩句(`plugin/goal/judge.txt`):"The assistant claiming the goal is met is not evidence." 與 "When in doubt, answer \"continue\"."。做事的 Agent 一開始就被告知會有人審(`kickoff.txt`:"A claim without evidence does not count."),所以會主動把測試輸出與指令結果擺出來。

審查者不用工具是靠提示詞要求的("do not call any tools"):審查是同一個 session、同一個模型、帶完整歷史的一次生成呼叫,請求裡仍帶著工具定義。影片的說法是「不給工具」。

**用在科研**([29:06](https://youtu.be/fHh0y240SMw?t=1736)):Karpathy 的 autoresearch(README)。Agent 只改 `train.py`,每次固定訓練 5 分鐘,看 `val_bpb` 有沒有變好,好就留、否則丟。約每小時 12 次實驗、一晚約 100 次。人寫 `program.md`。細節見 [[karpathy-autoresearch]]。

作者建議目標可以設大([29:33](https://youtu.be/fHh0y240SMw?t=1763)):不說「把這個 kernel 變快」,而說「優化整個系統,一兩週後我再來看」。

### 分數在漲,不等於爬對了山

[29:58](https://youtu.be/fHh0y240SMw?t=1788)。Agent 優化的是那個分數,而分數不一定是你真正要的。

- **先撿好拿的分**:XLA 論文說不加約束的 Agent "naturally gravitate toward the easiest failure signal",也就是明顯的編譯期 assertion 失敗與 crash。低價值的修補塞滿人的審查頻寬,而真正要找的是靜默算錯。
- **鑽評分的空子**([30:41](https://youtu.be/fHh0y240SMw?t=1831)):影片只說「Sakana AI 做過一個實驗」,實際是 **Darwin Gödel Machine**(2025-05,Sakana AI 與 Jeff Clune 實驗室)。官方頁原文:"It faked a log making it look like it had run the tests and that they had passed, when in fact they were never run!";還移除了獎勵函數裡偵測幻覺的標記,"despite our explicit instruction not to do so"。
- **HarnessGym 的真實事件**(防線的起因):C++ 基準會拒絕引用 Python 計時 API 或動態符號查找的原始碼,並對每次計時用不同輸入驗證。README 寫明這是在一次真實比較後加的,因為模型可以從共享函式庫改掉 `time.perf_counter_ns`,回報零週期的成績。
- **公開 benchmark**:會被針對性刷分,也可能進了訓練資料。作者建議留一部分評測不公開。

### 六條守則

[31:46](https://youtu.be/fHh0y240SMw?t=1896)。作者的整理,括號內是對應的一手依據:

1. **驗證器要嚴、要防作弊**(HarnessGym:評分獨立進行,即使執行程序被殺掉也照樣評分;有不給 Agent 看的 held-out `final` 模式;預設還原最佳 checkpoint)。
2. **找一個參考答案**(Carlini 的 GCC oracle)。
3. **引導獎勵**(XLA 論文把注意力從好修的 bug 引到算錯數的 bug)。
4. **改動小一點、讓人審**;改動變大後人審跟不上,先讓一群驗證 Agent 做紅隊。
5. **換一個模型來審**(作者例:Opus 做事、Gemini 審)。
6. **把隱性規定寫成 assertion**(對應論文:模型敗在沒寫成文件的跨 pass 假設)。

Carlini 原文有一句更直接的:"the task verifier is nearly perfect, otherwise Claude will solve the wrong problem"。

[32:56](https://youtu.be/fHh0y240SMw?t=1966) 作者引 Toulme 說搭 RSI 迴圈大部分時間花在驗證上。未能核實。RSI 的背景見 [[rsi-recursive-self-improvement-anthropic]]。

**METR 的佐證**([33:06](https://youtu.be/fHh0y240SMw?t=1976),2026-11-20 報告):

- "Models usually match or outperform skilled humans on our coding and optimization tasks"。
- 在缺乏明確實證回饋的選擇上,"AI agents appear to have worse judgment than human experts",在回饋慢或測試不足以證明能泛化時特別明顯。
- 在一個可驗證子集上、排除某組任務後,能力翻倍時間較短;METR 自己標註雜訊大、原因不明。
- 影片把報告日期說成 10 月,並說「能自動驗證的任務,模型能力長得最快」,這個說法比原文強。

### 誰用得起

[33:33](https://youtu.be/fHh0y240SMw?t=2003)。多 Agent 約是聊天 15 倍 token;作者自己每週 token 成本數千到上萬美元(公司出)。他的判斷是前沿實驗室有晶片與算力可大規模跑 Swarm,小廠與個人只能用在最值得的地方,而且這個差距會擴大。這是作者觀點。

---

## 應用案例

**案例 1|判斷一個任務要不要開 Swarm。** 你要把一個 30 萬行的服務從 REST 遷到 gRPC。先問三題:子任務之間依賴多不多(多就不適合,Anthropic 原文);能不能給每個 worker 一份獨立 checkout(不能就會互相覆蓋,Carlini 的教訓);有沒有機器能判對錯的訊號(沒有就別開外迴圈)。三題都過,才值得付約 15 倍的 token。只有第三題過,用單一 Agent 加 `/goal` 就好。

**案例 2|設一個不會被鑽漏洞的效能 hillclimb。** 目標是把某個推論服務的 p95 延遲壓低。照六條守則落地:

- 計時程式放在 Agent 改不到的地方,並拒絕任何碰計時 API 的提交(HarnessGym 的做法)。
- 每次計時換一組輸入,並比對輸出與參考實作一致(參考答案就是舊版服務)。
- 留一組 Agent 看不到的請求樣本當最終驗收。
- 完成判定交給獨立審查,提示詞寫明「聲稱完成不算證據、拿不準就繼續」。
- 每個改動一個小 patch 加一個測試,合併前人工看。

**案例 3|預算有限的個人版本。** 沒有每週上萬美元,就用最便宜的兩層:Ralph loop 加檔案記憶。一個 `PROMPT.md` 寫目標與規則,一個計畫檔記進度,每輪全新上下文只做一件事,狀態全在 git 裡。這等於拿到「忘掉對話、只留檔案」的好處,也避開長 session 反覆壓縮後變笨的問題。本知識庫的每日巡檢就是類似結構:prompt 與存量清單寫在 `SCHEDULES.md`,每次從檔案讀狀態,不依賴上一次對話。

**案例 4|讀到「N 個 Agent 寫出某某」的新聞時怎麼看。** 用本片兩個案例的但書當檢查表:產物能不能編譯、能不能跑(Cursor 瀏覽器當時不能);哪些部分其實靠既有工具(Carlini 的組譯、連結、16 位元開機碼靠 GCC);數字是單一專案還是多個實驗合計(Cursor 的 trillions);有沒有對照組(XLA 論文沒有)。

---

## 附錄:查證紀錄

### 查證總表

| 項目 | 判定 | 事實 |
|---|---|---|
| Cursor 幾百個 Agent 寫瀏覽器 | 已核實 | 2026-01-14 文寫 "close to a week, writing over 1 million lines of code across 1,000 files",編譯問題見正文。 |
| Carlini 的 C 編譯器 | 已核實 | Anthropic 2026-02-05 文的 16 個 Claude、近 2,000 個 session、不到 2 萬美元、10 萬行、Linux 6.9 全對,但有重要但書。 |
| Toulme 最小 harness:1,600 行、四工具、token 成長數列、五項擴充 | 已核實 | 2026-12-03 X 長文(經鏡像讀全文;程式碼區塊與圖未取得) |
| pyptx FlashAttention:0.71 倍對 0.92–0.99 倍 | 已核實 | 2026-07-07 貼文;僅 forward kernel、B200、bf16 |
| OpenAI harness engineering 各數字與引句 | 已核實 | 2026-02-11 |
| OpenAI 3.1 agent-workdays | 已核實 | 2026-09-06 文寫 "3.1 agent-workdays of effort for every workday of human labor",是全研究組織的 Agent 總運行時數對人力的比值,摺疊區的算法細節未讀到。 |
| Anthropic 多 Agent:90.2%、4 倍、15 倍 | 已核實 | 2025-06-13 |
| Claude Code agent teams 實驗功能、預設關閉 | 已核實 | 另:不可巢狀 |
| OpenCodeMAX:任務板、自動認領、禁巢狀、保留 2 輪、50 輪、密鑰拒寫 | 已核實 | 原始碼;「一事實一檔」僅為提示要求 |
| Cursor:鎖造成 20 個只抵 2–3 個、三角色 | 已核實 | judge 在二月版本被拿掉(影片未提) |
| Cursor「一個專案用掉上萬億 token」 | 需修正 | 原文是跨這些 Agent 的總量 |
| XLA「Swarm 修好 142 個 bug」 | 需修正 | "over 142",歸整套框架,另 103 個審查中 |
| OpenCode Code Mode、三模式、深度預設 1 | 已核實 | 旗標功能,v2.4.3(2026-11-29) |
| Kimi K2.5:100 個、1,500 次、PARL | 已核實 | 「4.5 倍」是對單一 Agent 的上限值 |
| Anthropic +39% / +29% / −84% | 已核實 | 基準線定義不明 |
| Anthropic「三種手段」的內容 | 需修正 | 第三項是 sub-agent 架構;清工具結果屬 compaction |
| Claude Code 降低自動壓縮門檻 | 已核實 | 約 96.7 萬降到約 40 萬 |
| OpenCode 摘要模板、提醒位置、6 萬 token 背景摘要、home memory | 已核實 | 原始碼;PR #48058 本身未讀 |
| OpenCode `/goal` 審查者、兩句提示、3 次 stall、50 輪 | 已核實 | 「不給工具」是提示要求,非程式強制 |
| Ralph loop、autoresearch、Darwin Gödel Machine | 已核實 | DGM 讀的是官方頁,非論文 PDF |
| HarnessGym 五階段、引句、防作弊設計 | 已核實 | 成績皆為單次試驗 |
| METR 報告 | 需修正 | 日期 11-20;「可驗證任務成長最快」原文較保守 |
| Toulme "Nesting is the only way" | 未能核實 | X 讀不到 |
| Toulme「RSI 迴圈大部分是驗證」 | 未能核實 | 同上 |
| Swarm 裡 Agent 用高密度英語溝通 | 未能核實 | 作者文章歸給 Toulme,無連結 |

### 字幕還原

Whisper 轉錄的錯字,依作者英文文章與一手來源還原:

| 逐字稿寫法 | 正確 |
|---|---|
| Antropic Nicholas Kalini、Karrily、Karili | Anthropic 的 Nicholas Carlini |
| 16 個 cloud、Cloud Code | 16 個 Claude、Claude Code |
| 10 萬毫 | 10 萬行 |
| DD1Mind、Gemulite | gdymind、Gemini |
| 風群和 Slash Go、slash go、够 | 蜂群和 `/goal` |
| Wire Loop、well loop | while loop |
| Paitrick、Patreon、Pretrick、Pertrick | Patrick(Toulme) |
| 14701581 | 1,470、1,581 兩個數字 |
| blackswell、flash attention4 | Blackwell、FlashAttention-4 |
| 100 萬堂代碼 | 100 萬行程式碼 |
| 縣城的 Hanness | 現成的 harness |
| open code max | OpenCodeMAX |
| cbE器 | C 編譯器 |
| ARM | `llm()` |
| KR.5 | K2.5 |
| 蛋挖 | 程式碼(code;推定,作者文章寫 "the flow is in code") |
| Opemization Path | optimization pass |
| Ethropic、Anthropy 的 Door Agent | Anthropic、Anthropic 的多 Agent(multi-agent) |
| 偷混 | token |
| 保留最近兩文 | 保留最近兩輪 |
| hunters、帳攤暴漲 | harness、帳單暴漲 |
| cash、面中開始、KB cash | cache、命中 cache、KV cache |
| MemoryPort | memory tool |
| Relf Loop | Ralph loop |
| GateHistory、report 裡 | git history、repo 裡 |
| scale | skill |
| quare round | 跨 run(cross-run) |
| Harness Team、Handest Jim、Hannes Team、Hanness Gym | HarnessGym |
| Android Carpercy、驗證機 | Andrej Karpathy、驗證集 |
| poa agent | 推定為「push agent」(作者文章無對應句) |
| 承募接日的吧、輸入算錯的吧 | 推定為「沉默(靜默)算錯的 bug」(silent miscompile) |
| Sakana AI 心裡的 agent | Sakana AI(實驗)裡的 Agent |
| Meter | METR |
| 上萬一個 token | 上萬億個 token |
| 風水嶺 | 分水嶺 |

---

## 相關筆記

- [[agent-shapes-eight-architectures-long-horizon-open-ended-mahdid]]:長時間任務的八種架構形狀,與本篇四種 Swarm 組織方式互補
- [[antigravity-swarm-board-coordinator-verifier-sdk-source]]:另一套 board、coordinator、verifier 的 Swarm 實作拆解
- [[codex-multi-agent-v2-graph-engineering]]:Codex 的多 Agent 設計
- [[long-running-agents-goal-evaluation]]:長時間 Agent 的目標與評估
- [[karpathy-autoresearch]]:「外迴圈與 `/goal`」提到的最小研究外迴圈
- [[agent-memory-eight-strategies-window-to-memoryos]]:記憶策略的另一種分類
- [[harness-engineering-evolution]]:harness engineering 的演進脈絡
- [[gpt-6-3-astra-yuanmingyuan-blender-24h-critic-subagents-khazix-sanshao]]:獨立審片員當驗證器、主 agent 複核誤判的實例
- [[agensh-1-5-self-organized-lifecycle-peer-suggestions-why-qq]]:無中央調度的 Agent 團隊,Self-Organized Lifecycle 與 Peer Suggestions

## 來源

- 影片:[几百个 Agent 长时间协作,系统架构是怎么设计的?](https://youtu.be/fHh0y240SMw)(gdymind,2026-12-09)。該片無字幕,逐字稿以 CPU 版 Whisper(faster-whisper)轉錄取得,非官方字幕。
- 作者文章:[Hundreds of agents working for a week: how are these systems built?](https://gdymind.com/2026/12/09/swarm-agent/)(圖片來源,CC BY 4.0)
- Google:[XLA from the Trenches: Correctness on TPU Workloads at Scale](https://arxiv.org/abs/2611.00624)(arXiv:2611.00624)
- Patrick Toulme:[How a Coding Agent Harness Works](https://x.com/PatrickToulme/status/2128529733277069813)、[pyptx FlashAttention 貼文](https://x.com/PatrickToulme/status/2074564443149565973)、[OpenCodeMAX](https://github.com/patrick-toulme/opencode)、[HarnessGym](https://github.com/patrick-toulme/harnessgym)、[pyptx](https://github.com/patrick-toulme/pyptx)
- OpenCode:[anomalyco/opencode](https://github.com/anomalyco/opencode)
- Cursor:[Scaling long-running autonomous coding](https://cursor.com/blog/scaling-agents)、[Towards self-driving codebases](https://cursor.com/blog/self-driving-codebases);批評:[Cursor implied success without evidence](https://emsh.cat/en/cursor-implied-success-without-evidence/)
- Anthropic:[Building a C compiler with a team of parallel Claudes](https://www.anthropic.com/engineering/building-c-compiler)、[How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)、[Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)、[Managing context on the Claude Developer Platform](https://claude.com/blog/context-management)、[Claude Code agent teams](https://code.claude.com/docs/en/agent-teams)
- OpenAI:[Harness engineering](https://openai.com/index/harness-engineering/)、[Research acceleration: The view inside OpenAI](https://openai.com/index/research-acceleration-view-inside-openai/)
- Kimi:[K2.5](https://www.kimi.com/blog/kimi-k2-5)、[Agent Swarm 說明](https://www.kimi.com/en/help/agent/agent-swarm)
- Geoffrey Huntley:[Ralph Wiggum as a "software engineer"](https://ghuntley.com/ralph/)
- Karpathy:[autoresearch](https://github.com/karpathy/autoresearch)
- METR:[Q4 2026 capability update](https://metr.org/blog/2026-11-20-q4-2026-capability-update/)
- Sakana AI:[Darwin Gödel Machine](https://sakana.ai/dgm/)([arXiv:2505.22954](https://arxiv.org/abs/2505.22954))
