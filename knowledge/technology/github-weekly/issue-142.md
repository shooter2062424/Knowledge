# 第 142 期:Freefall、Decepticon、Ponytail、Context Mode 與 Horizon

> **主題分類:**科技 / GitHub 週報(螢幕操作 agent、紅隊評估、少寫程式的 skill、context 管理、Rust 版 Minecraft)
> **來源:**IT咖啡馆〈「Github一周热点142期」开源版 Skydive、让 AI 少写代码的 Skill、用 Rust 重写的《我的世界》〉,2026-12-19 首播,片長 8 分 51 秒(`xmRKlzMYS_w`)。
> **字幕類型:**抓取時沒有字幕,逐字稿以 CPU 版 faster-whisper `large-v3-turbo` 轉錄,非官方字幕。時間點取自帶時間逐字稿,關鍵處另截影片畫面(片內有燒錄字幕)核對。專名以說明欄和 GitHub 為準。
> **整理日期:**2026-12-19
> **立場:**說明欄只有五個專案清單,沒有業配字樣。作者提到自己另發過一支 Skydive 試用影片。影片沒提但要知道:Freefall 的 README 有贊助商橫幅(looot),Context Mode 作者同時販售付費的 Context Mode Gateway,Ponytail 有贊助商(GreenPT)。

## 重點整理

- **Freefall**:OpenAI Skydive 的開源替代品(MIT)。語音加螢幕操作,模型可自選。作者實測速度比 Skydive 差很多。
- **Decepticon**:授權範圍內用的多 agent 紅隊工具(Apache-2.0)。每個任務目標開乾淨 context,發現寫進 Neo4j 知識圖譜。
- **Ponytail**:讓 coding agent 先找現成做法、少寫程式的 skill(MIT)。官方自測程式碼少 53%、費用少 26%。
- **Context Mode**:把工具輸出留在本機 SQLite 索引,只把需要的部分送進 context(授權是 ELv2)。「省 99%」指的是工具輸出位元組,不是帳單。
- **Horizon**:用 Rust 重寫的 Minecraft 26.3 客戶端與伺服器(LGPL-3.0)。需自備正版。
- 片尾兩份資料:微軟《New Future of Work Report 2026》(查到官方 PDF)和北師大老師的 Vibe Coding 投影片(沒有連結)。

```mermaid
flowchart TD
    W["第 142 期"] --> A["Freefall<br/>語音操作螢幕"]
    W --> B["Decepticon<br/>多 agent 紅隊"]
    W --> C["Ponytail<br/>少寫程式的 skill"]
    W --> D["Context Mode<br/>工具輸出不進 context"]
    W --> E["Horizon<br/>Rust 版 Minecraft"]
```

---

## 1. Freefall:開源版 Skydive([1:28](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=78s))

- **連結:**<https://github.com/walidboulanouar/freefall>(官網 <https://freefall.run>)
- **背景:**片頭先介紹 OpenAI 的 Skydive([0:20](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=10s)):反應快約 17 倍、最快 26 倍,任務平均時間約 11 分鐘降到 2 分鐘。這些是 OpenAI 自報數字,本庫另有 [[openai-skydive-realtime-computer-use-mac-17x-26x-gary-agent-alchemist-mia|Skydive 專篇]]。
  - ⚠️ 影片說 Pro 100「每**個月**也只能用 5 個小時」([1:20](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=70s)),依本庫 Skydive 筆記核實過的官方公告,應是每**週**約 5 小時。Business Premium 也能用,不限 Pro。
- **用途:**Mac、Windows、Linux(後兩者為預覽版)上的語音加螢幕 agent。模型用 `vendor:model` 字串指定,支援 OpenAI、Anthropic、Gemini、OpenRouter、Ollama、LM Studio、vLLM。
- **模式**([1:34](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=84s)):

| 模式 | 行為(README) |
|---|---|
| Background(app 預設) | 用輔助使用 API 在目標 app 裡操作,不搶滑鼠 |
| Dry-run | 只規劃並顯示會做什麼,不送出任何輸入 |
| Drive | 真的操作滑鼠鍵盤,要另外在設定裡開啟;你一動滑鼠就停 |
| Guide | 解釋、指位置、畫圈,從不動手([1:57](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=107s)) |

- **為什麼快**([2:05](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=115s)):規劃模型一行輸出一個指令,每行一完成就過安全閘門並執行。「這步做完沒、危不危險」這類有限選項的問題交給快速的決策模型。

```mermaid
flowchart LR
    S["螢幕串流<br/>只送有變化的畫格"] --> P["規劃模型<br/>一行一個指令"]
    V["語音<br/>邊說邊轉文字"] --> D["決策模型"]
    D --> P
    P --> G["安全閘門"]
    D --> G
    G --> E["滑鼠鍵盤執行器"]
    E --> S
```

- **原始碼看到的兩個細節:**
  - `src/freefall/safety/gate.py` 的檢查順序:硬性拒絕規則、固定要確認的按鍵組合、決策模型風險分數(逾時改用離線啟發式),最後再用目標元件名稱兜底(按鈕叫 Delete、Send、Pay 時,即使分數低也要問)。
  - `src/freefall/brain/stream_guard.py` 解決逐行執行的副作用:串流重送或重試時,同一行 `click` 不能點兩次;若重試內容和已執行的不同,就整輪停止重看螢幕。
- **裝法**(macOS 14+、Apple silicon):

```bash
curl -fsSL https://walidboulanouar.github.io/freefall/install.sh | sh   # 會先驗 SHA-256
freefall run --dry-run --text "search for Jev in the browser" \
  --provider openrouter:anthropic/claude-haiku-5.5 --decider openai:gpt-6-luna
freefall mcp   # 讓 Claude Code / Codex / Cursor 透過同一個安全閘門看螢幕、下任務
```

- **限制:**
  - 作者用 OpenAI 模型實測,和 Skydive 仍差很多([2:47](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=157s));Live 模式他打不開,README 也標 preview([3:01](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=171s))。
  - 整個螢幕會串流給你選的模型供應商(Private 模式可限單一 app);要完全不出機器需用本地模型。
  - macOS 版沒有 Apple 開發者簽章。
- **熱度和成熟度**([3:11](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=181s)):作者說只有幾十次提交、卻有幾百個 issue。已核實:錄影畫面是 55–57 commits、293 個開啟的 issue。repo 建立於 2026-12-15(Skydive 發布隔天),四天就到約 3 萬星,這種成長速度本身值得保留看待。

## 2. Decepticon:多 agent 紅隊評估([3:27](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=197s))

> ⚠️ 只能用在有書面授權的系統與網路。README 明寫未授權入侵是違法的。

- **連結:**<https://github.com/BitterSecurity/Decepticon>(文件 <https://docs.decepticon.red>)
- **用途:**讓安全團隊在授權範圍(RoE)內執行偵察、利用、提權、橫向移動的完整攻擊鏈評估。
- **亮點:**
  - README 說有 16 個專職 agent([3:40](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=210s))。`docs/agents.md` 的子 agent 清單其實列了 18 個,文件也說固定數字不能當依據。
  - 每個目標開**乾淨的 context**,發現寫到 `workspace/` 檔案和 Neo4j 知識圖譜,後面的 agent 查圖譜,不用重讀前面幾十輪對話([3:43](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=213s))。這是 [[agent-swarm-four-layers-loop-swarm-memory-hillclimbing-gdymind|多 agent 記憶層]] 的具體例子。
  - 指令跑在 Kali 沙箱容器裡,和管理平面分網路。但 `docs/architecture.md` 提醒:LangGraph 和 Neo4j 兩邊都接,網路分段不等於完全隔離。
  - 另有 `finding_verifier`(用重現與對照組獨立判定)和 `finding_reporter`(沒有 shell 工具)兩個角色,發現和寫報告的人分開。
- **作者觀點**([4:11](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=241s)):報告是 AI 寫的,但負責的仍是人,所以把結論依據留下來讓人核對很重要。
- **現況:**安裝版只有終端機 CLI 加 Docker Compose。首頁展示的圖形介面(桌面 app)還沒發布([4:18](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=248s)),Rust runtime 是原始碼預覽。
- **官方成績:**XBOW validation benchmarks 102/104。注意測試時有把每題的漏洞類型標籤當提示給 agent,不是完全黑箱。
- **安裝:**

```bash
curl -fsSL https://decepticon.red/install | bash
decepticon onboard   # 設定模型供應商
decepticon           # 起核心服務並進 CLI
claude mcp add --scope user decepticon -- decepticon mcp serve
```

## 3. Ponytail:讓 AI 少寫程式([4:25](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=255s))

- **連結:**<https://github.com/DietrichGebert/ponytail>(官網 <https://ponytail.dev>)
- **名字:**README 描繪一位綁馬尾、戴橢圓眼鏡、比版本控制系統還資深的工程師,看完 50 行程式一言不發改成 1 行。
- **本體就是一份 prompt:**`skills/ponytail/SKILL.md`。動手前依序停在第一個可行的階梯:

```mermaid
flowchart TD
    R["先讀懂任務與會碰到的程式"] --> Q1["1. 需要存在嗎"]
    Q1 --> Q2["2. 專案裡已經有了嗎"]
    Q2 --> Q3["3. 標準函式庫或平台功能"]
    Q3 --> Q4["4. 已安裝的相依套件"]
    Q4 --> Q5["5. 一行能寫清楚嗎"]
    Q5 --> Q6["6. 最少可用程式碼"]
```

- 同一份規則也列出**永遠不能砍**的東西:信任邊界的驗證、防資料遺失的錯誤處理、安全、無障礙、使用者明講要的功能。有分支、迴圈、解析、金錢或安全的邏輯要留一個小測試。
- **怎麼套到各 agent:**Claude Code 用 `SessionStart` hook 注入規則。因為 session 開頭的內容不會傳到子 agent,另有 `hooks/ponytail-subagent.js` 在 `SubagentStart` 再注入一次。
- **日期選擇器例子**([4:53](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=283s)):不加 skill 手刻日曆 335 行;加了之後沿用專案的 `Input` 元件,把 type 改成 `date`,10 行。
- **數字**([5:18](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=308s)):39 個任務、每個跑 5 次、Opus 5.5。和不加 skill 比,程式行數 -53%、費用 -26%、時間 -41%。作者自測;有隱藏檢查的 18 題正確率三組打平(86/90、86/90、87/90),所以結論是「少寫沒有變差」,不是「變更好」。
- **安裝與指令:**

```
/plugin marketplace add DietrichGebert/ponytail
/plugin install ponytail@ponytail
/ponytail-review    # 審查目前 diff
/ponytail-audit     # 審查整個 repo
/ponytail-debt      # 收集刻意走捷徑的 shortcut: 註解
```

## 4. Context Mode:工具輸出不要整包進 context([5:31](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=321s))

- **連結:**<https://github.com/mksglu/context-mode>
- **問題:**才剛開工 context 就用掉一大塊,多半是 agent 讀了很多檔案和文件([5:36](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=326s))。
- **做法**(讀 `src/core/`):
  1. `PreToolUse` hook 攔下大檔案 Read、WebFetch、curl 等,回覆該改呼叫哪個 `ctx_*` 工具。
  2. `ctx_execute` 讓 agent 寫小腳本在本機跑,只有印出來的部分進 context。回覆上限 `OUTPUT_CAP` 16,384 位元組。
  3. 完整輸出切成最多 4,096 位元組的區塊,存進 SQLite FTS5。一張表做詞幹比對,一張 trigram 表找路徑和片段。
  4. `ctx_search` 兩邊各用 BM25 排序,再以 Reciprocal Rank Fusion(k=60)合併。
  5. 對話壓縮後,用不超過 2,048 位元組的狀態區塊接回進度。

```mermaid
flowchart LR
    A["agent 要讀大量資料"] --> H["PreToolUse hook"]
    H --> X["ctx_execute 本機執行"]
    X --> O["印出的結果進 context"]
    X --> I["完整輸出進 SQLite FTS5"]
    I --> S["ctx_search 取片段"]
    S --> O
```

- **Linux 日誌例子**([6:09](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=359s)):約 2,000 行、216,485 位元組的 syslog 統計登入失敗,送進模型的只有 566 位元組(README 記錄的單次實跑,Claude Haiku 5.5)。
- **作者提醒得很好**([6:27](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=377s)):「省 99%」是工具回傳給模型的資料量,不是最後省多少錢。查固定文件很適合;內容一直在變的工作,索引查詢可能影響回答正確性([7:01](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=411s),這是他的使用感受)。
- **影片沒提的兩件事:**
  - 授權是 **Elastic License 2.0**,原始碼公開但不是 OSI 開源,不能拿去做託管服務。
  - 這裡的「sandbox」是指輸出不進 context,**不是安全隔離**。`ctx_execute` 的程式用你的帳號、檔案和網路在本機執行,agent 的權限詢問要保持開啟。
- **安裝:**

```bash
claude plugin marketplace add mksglu/context-mode
claude plugin install context-mode@context-mode
# 進 agent 後:/ctx-doctor 檢查安裝,用一陣子後 /ctx-stats 看省了多少
```

- 和本庫的 [[rtk-rust-token-killer-report|RTK]] 同樣處理指令輸出太大的問題,Context Mode 多了可回查的索引。

## 5. Horizon:用 Rust 重寫的 Minecraft Java 版([7:10](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=420s))

- **連結:**<https://github.com/horizon-rust/horizon>(官網 <https://playhorizon.dev>)
- **用途:**客戶端和伺服器都重寫,對應 Minecraft 26.3;原有存檔可直接開,也能連原版伺服器。官方生存服 `play.playhorizon.dev` 跑的是它自己的伺服器,原版 26.3 客戶端不裝 Mod 就能進([7:29](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=439s))。
- **性能**(官方 benchmark 頁,ThinkPad T470、i7-7500U、HD 620、720p、12 區塊,對照**原版** Java,影片 [7:42](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=452s) 起):

![Horizon 與 Java 版平均幀率,影片畫面](assets/issue-142/horizon-fps.jpg)

![Horizon 與 Java 版遊戲中記憶體占用,影片畫面](assets/issue-142/horizon-memory.jpg)

| 項目 | Horizon | Java 版 |
|---|---|---|
| 平均 FPS | 209 | 126 |
| 1% low FPS | 39 | 29 |
| 遊戲中記憶體 | 約 0.8 GB | 約 2.0 GB |
| 啟動到進世界 | 50.8 秒 | 68.1 秒 |
| 載入新地形 | 59.7 秒 | **46.9 秒** |

- 影片只講好的部分:同一頁顯示這台舊筆電上**載入新地形是 Java 版比較快**。README 招牌圖另寫「比裝了 Sodium 的 Java 多 38% FPS、比模組版快 3.5 倍啟動」,我在上述頁面沒看到對應數據,未能核實。
- **伺服器**(repo 的 `docs/performance/server-benchmarks.md`,機器人壓測):100 個機器人時只有 Horizon 和 Pumpkin 維持 20 TPS,Horizon CPU 用量最低。
- **需要自備正版 Java 版 26.3**([8:05](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=475s)),repo 不含遊戲檔案;非 Mojang / Microsoft 官方產品。
- **影片沒提、很值得注意:**`docs/how-horizon-is-built.md` 寫明**大部分程式是 AI agent 寫的**,不是每一行都有人讀,靠 691 個把 Horizon 和原版做相同輸入比對的 harness 把關。這是 [[agentic-harness-engineering-observability-evolution|harness 工程]] 的大型實例。
- **限制:**程式未經 Apple 公證、Windows 執行檔未簽章;原生 Mod 是沒有沙箱的 Rust 程式。授權 LGPL-3.0 以上(較早的程式仍是 MIT),`THIRD_PARTY_NOTICES.md` 記載曾有三段授權不相容的程式碼,已移除。

## 6. 片尾兩份資料([8:11](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=481s))

- **微軟《New Future of Work Report 2026》**:73 頁,PDF 在 <https://aka.ms/nfw2026pdf>(檔案日期 2026-12-16)。
  - 影片畫面([8:26](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=496s))停在一頁很實用的內容:寫程式變快後瓶頸往下游移。微軟六個團隊的 PR 樣本中,第一則人類留言的中位等待時間從 1.21 小時變成 8.65 小時(約 7 倍),30 天合併率持平(57.7% 對 56.9%)。該頁註明是觀察到的變化,不是 AI 造成的因果證明。
- **北師大老師的 Vibe Coding 入門投影片**([8:28](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=498s)):畫面檔名是「Vibe Coding 入门到精通.pptx」(影片字幕寫成 Web coding),兩次課共 180 分鐘,含上下文工程、安全與邊界、識別假套件的實驗。作者說共 79 頁。**沒有附連結,頁數與出處未能核實。**

## 應用案例

- **先用 Dry-run 驗收螢幕 agent**:想讓 Freefall 幫忙每週到舊後台匯出報表,先跑 `--dry-run` 看它打算點哪裡,確認沒問題再開 Background。涉及送出、刪除、付款的步驟保留確認提示。
- **內部靶場演練**:在隔離的測試 VPC 放幾台故意有漏洞的服務,寫好 RoE 再讓 Decepticon 跑。演練後由工程師沿知識圖譜核對每個發現的證據,只有重現成功的才開修補單。
- **前端小需求套 Ponytail**:「加一個匯出 CSV 按鈕」先看專案有沒有現成的下載工具函式,再看標準函式庫,最後才考慮新套件。同一任務開關 skill 各跑一次,比較 diff 行數和測試有沒有漏。
- **查長日誌**:排查線上問題時讓 agent 用 `ctx_execute` 統計 500 MB 日誌的錯誤分布,需要原文再 `ctx_search`。用 `/ctx-stats` 記下省掉的量,再對照實際帳單。
- **老筆電開 Minecraft**:有正版 26.3 的話,先備份存檔再用 Horizon 開,比較自己機器的 FPS 和記憶體,不要直接套官方數字。

## 附錄:查證紀錄

查證日期 2026-12-19。star 數由 `gh api repos/<owner>/<repo>` 取得;五個 repo 都 `git clone --depth 1` 到暫存讀 README 與關鍵檔,讀完已刪除。

### 專案資料

| 專案 | Star | 授權 | 建立日期 | 最後推送 | 主要語言 |
|---|---|---|---|---|---|
| [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | 30,518 | MIT | 2026-12-15 | 2026-12-18 | Python(另有 Swift app) |
| [BitterSecurity/Decepticon](https://github.com/BitterSecurity/Decepticon) | 19,966 | Apache-2.0 | 2025-06-06 | 2026-12-18 | Python |
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 216,014 | MIT | 2026-06-12 | 2026-12-14 | JavaScript |
| [mksglu/context-mode](https://github.com/mksglu/context-mode) | 42,499 | Elastic License 2.0 | 2026-02-23 | 2026-12-18 | JavaScript / TypeScript |
| [horizon-rust/horizon](https://github.com/horizon-rust/horizon) | 15,247 | LGPL-3.0 以上 | 2026-10-03 | 2026-12-18 | Rust |

### 主張核實

| 主張 | 影片時間 | 一手來源 | 結果 |
|---|---|---|---|
| Skydive 快約 17 倍、最快 26 倍、約 11 分鐘到 2 分鐘 | [0:29](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=19s) | 本庫 Skydive 筆記(引官方公告;openai.com 網址本次回 404,未重讀) | ✅已核實(沿用,OpenAI 自報) |
| Pro 100 每月只能用 5 小時 | [1:20](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=70s) | 同上:約 5 小時/週 | ⚠️需修正 |
| Freefall 有背景、Dry-run、Drive、Guide 模式 | [1:38](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=88s) | README「The macOS app」 | ✅已核實 |
| 一行一指令、決策模型、本地安全閘門 | [2:11](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=121s) | README How it works、`safety/gate.py` | ✅已核實 |
| Live 模式是預覽版,另有 Windows、Linux 預覽版 | [3:01](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=171s) | README | ✅已核實 |
| 幾十次提交、幾百個 issue | [3:16](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=186s) | 畫面與 GitHub API(57 commits、issue 累計 363) | ✅已核實 |
| Decepticon 有 16 個 agent | [3:40](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=210s) | README;`docs/agents.md` 清單較多 | ✅已核實(README 說法) |
| 用 Neo4j 記發現與關聯 | [3:51](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=221s) | `docs/agents.md`、`docs/architecture.md` | ✅已核實 |
| 圖形介面不在開源安裝包 | [4:18](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=248s) | README:desktop app is not released | ✅已核實 |
| 日期選擇器 335 行對 10 行 | [4:53](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=283s) | Ponytail README | ✅已核實(作者範例) |
| 39 任務各 5 次,程式碼 -53%、費用 -26% | [5:18](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=308s) | `benchmarks/results/2026-10-07-agentic.md` | ✅已核實(作者自測) |
| 2,000 行日誌只送 566 位元組 | [6:09](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=359s) | Context Mode README | ✅已核實(README 記錄) |
| Horizon 存檔可續用、官方服原版客戶端可連 | [7:25](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=435s) | README | ✅已核實 |
| 記憶體從 2 GB 降到 0.8 GB | [7:51](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=461s) | <https://playhorizon.dev/benchmarks>(ThinkPad) | ✅已核實(限該機器) |
| 支援 Windows、Mac、Linux,需正版 | [8:03](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=473s) | README | ✅已核實 |
| 微軟 2026 未來工作報告 | [8:13](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=483s) | <https://aka.ms/nfw2026pdf>、專案頁 | ✅已核實 |
| 北師大投影片 79 頁 | [8:30](https://www.youtube.com/watch?v=xmRKlzMYS_w&t=500s) | 無連結 | ❓未能核實 |
| README:比 Sodium 版 FPS 多 38%、啟動快 3.5 倍 | 影片未提 | 招牌圖,benchmark 頁未見 | ❓未能核實 |
| `itcoffee66/githubweekly` 的 `_weekly/142.md` | — | raw.githubusercontent.com → HTTP 404 | repo 仍未同步 |

### 字幕還原

| 逐字稿寫法 | 時間 | 正確 / 推定 |
|---|---|---|
| FreeFail、SkyDev | 1:28 起 | Freefall、Skydive |
| OS Word 2.1 | 0:31 | OSWorld 2.1 |
| 金蝉蝉 | 1:02 | 金鏟鏟之戰(畫面可見) |
| Dry-run 模式就是常規的 | 1:46 | Drive 模式(推定,依畫面選項與 README) |
| 综止、争相 | 1:52、1:40 | 中止、爭搶 |
| GAD 模式 | 1:57 | Guide 模式 |
| Leo 模式 | 3:01 | Live 模式 |
| 几百个艺术 | 3:19 | 幾百個 issue |
| Deception | 3:28 | Decepticon |
| 凯文的安装包 | 4:21 | 開源的安裝包 |
| 50 号、335 号、10 号 | 4:42 起 | 50 行、335 行、10 行 |
| cloudcode | 4:49 | Claude Code |
| 改成 data | 5:05 | 改成 date |
| 上下门、见好索引、CTX status | 0:11、6:01、6:40 | 上下文、建好索引、ctx stats |
| 扣端、Mode | 7:22、7:18 | 客戶端、Mod |
| 北市大、Webcoding | 8:26、8:28 | 北師大、Vibe Coding(依畫面) |

## 相關筆記

- [[issue-141]]:上一期
- [[issue-143]]:下一期
- [[openai-skydive-realtime-computer-use-mac-17x-26x-gary-agent-alchemist-mia]]:Freefall 要替代的原版 Skydive,含額度與隱私細節
- [[token-saving-three-moves-context-control]]:省 token 的一般手法,Context Mode 是其中控制 context 的工具化版本
- [[rtk-rust-token-killer-report]]:另一個壓縮指令輸出的工具
- [[agentic-harness-engineering-observability-evolution]]:Horizon 用 harness 把關 AI 寫的程式,可對照
- [[cloudflare-security-audit-skill-pipeline]]:另一種 AI 安全檢查流程(程式碼稽核),對照 Decepticon 的攻擊鏈評估

## 來源

- 影片:[「Github一周热点142期」开源版 Skydive、让 AI 少写代码的 Skill、用 Rust 重写的《我的世界》](https://www.youtube.com/watch?v=xmRKlzMYS_w)(IT咖啡馆,2026-12-19)。逐字稿以 CPU 版 faster-whisper `large-v3-turbo` 轉錄,非官方字幕。
- Freefall:<https://github.com/walidboulanouar/freefall>(讀 `README.md`、`BENCHMARKS.md`、`src/freefall/safety/gate.py`、`src/freefall/brain/stream_guard.py`)
- Decepticon:<https://github.com/BitterSecurity/Decepticon>(讀 `README.md`、`docs/agents.md`、`docs/architecture.md`、`docs/engagement-workflow.md`、`docs/models.md`、`benchmark/results/README.md`)
- Ponytail:<https://github.com/DietrichGebert/ponytail>(讀 `README.md`、`skills/ponytail/SKILL.md`、`hooks/`、`benchmarks/results/2026-10-07-agentic.md`)
- Context Mode:<https://github.com/mksglu/context-mode>(讀 `README.md`、`LICENSE`、`src/core/contracts/constants.ts`、`src/core/store/`、`src/core/sandbox/env.ts`)
- Horizon:<https://github.com/horizon-rust/horizon>(讀 `README.md`、`docs/how-horizon-is-built.md`、`docs/performance/server-benchmarks.md`、`THIRD_PARTY_NOTICES.md`)、<https://playhorizon.dev/benchmarks>
- 微軟報告:<https://aka.ms/nfw2026pdf>、<https://www.microsoft.com/en-us/research/project/the-new-future-of-work/>
