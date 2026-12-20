# 8 種多 Agent 編排模式,與 Orca 上的 4 種實作

> 整理自 YouTube 頻道 **畅的科技工坊**〈一口气讲透 8 种 AI 智能体工作流编排模式｜Orca 实战演示〉(2026-12-17,16:50,[原片](https://www.youtube.com/watch?v=undgVBOeTrQ))。
> 逐字稿為上傳者提供的 zh-CN 字幕;動畫圖解與三段 prompt 是逐格看畫面轉寫。影片示範用的外掛 Flow Stage 由作者自製,說明欄沒有附連結。

## 重點整理

- 8 種模式:串行、並行、路由、主管、交接、群聊、黑板、動態規劃(Magentic)。
- 分辨的三個問題:**任務有沒有先後依賴、誰決定下一步、資訊怎麼共享**。
- 影片實作了串行、並行、主管、黑板 4 種,案例都是做 2048 網頁遊戲。
- 路由和主管的差別:路由只分派;主管要**驗收**後才回覆使用者。
- Microsoft 官方指南的提醒:**單一 agent 能穩定解決就別上多 agent**;這點影片沒講。

## 一、8 種模式圖解

### 由誰決定下一步

```mermaid
flowchart LR
    A["寫死的流程"] --> A1["串行"]
    A --> A2["並行"]
    B["一次分派"] --> B1["路由"]
    C["中央角色決定"] --> C1["主管"]
    C --> C2["動態規劃 Magentic"]
    D["agent 自己決定"] --> D1["交接 Handoff"]
    D --> D2["群聊"]
    E["共享狀態觸發"] --> E1["黑板"]
```

### ① 串行 Pipeline([1:12](https://www.youtube.com/watch?v=undgVBOeTrQ&t=62s))

```mermaid
flowchart LR
    I["選題"] --> A["策劃"] --> B["撰稿"] --> C["校對"] --> O["定稿"]
```

後一步吃前一步的輸出。最常用。

### ② 並行 Parallel([1:26](https://www.youtube.com/watch?v=undgVBOeTrQ&t=76s))

```mermaid
flowchart LR
    I["競品調研"] --> A["定價"] --> M["彙總報告"]
    I --> B["功能"] --> M
    I --> C["口碑"] --> M
```

子任務互不依賴;可以各自交付,也可以再派一個 agent 彙整。

### ③ 路由 Routing([1:50](https://www.youtube.com/watch?v=undgVBOeTrQ&t=100s))

```mermaid
flowchart LR
    I["Issue:按鈕在手機上錯位"] --> R{"路由 agent 分類"}
    R -->|"前端"| F["前端 agent"]
    R -.-> P["權限 agent"]
    R -.-> D["資料 agent"]
```

像客服分機。只分一次,不負責驗收。

### ④ 主管 Supervisor([2:22](https://www.youtube.com/watch?v=undgVBOeTrQ&t=132s))

```mermaid
flowchart TB
    U["使用者"] <--> S["主管:分派、驗收、回報"]
    S <--> A["查日誌"]
    S <--> B["修程式"]
    S <--> C["查設定"]
```

需要哪些專家**一開始就知道**,主管對結果負責。

### ⑤ 交接 Handoff([2:54](https://www.youtube.com/watch?v=undgVBOeTrQ&t=164s))

```mermaid
flowchart LR
    A["分析崩潰日誌"] -->|"發現是渲染錯誤"| B["前端排查"]
    B -->|"發現和設計有關"| C["設計 agent"]
    C -.-> Q["下一棒走到哪才知道"]
```

需要哪些專家**一開始不知道**;執行權跟著任務走,連同排查記錄一起交出去。

### ⑥ 群聊 Group Chat([3:49](https://www.youtube.com/watch?v=undgVBOeTrQ&t=219s))

```mermaid
flowchart LR
    M["聊天管理員:控發言次序與輪數"] --> T["同一條對話串"]
    P["產品"] --> T
    D["設計"] --> T
    E["工程"] --> T
    T --> O["收斂出方案"]
```

用在專案初期腦力激盪。

### ⑦ 黑板 Blackboard([4:14](https://www.youtube.com/watch?v=undgVBOeTrQ&t=244s))

```mermaid
flowchart LR
    Dev["開發 agent"] -->|"寫:建置產物就緒"| BB[("黑板:共享狀態")]
    Test["測試 agent"] -->|"寫:自動測試通過"| BB
    BB -->|"條件滿足才啟動"| Dep["部署 agent<br/>持有部署金鑰"]
```

agent 彼此不直接通訊。影片舉的好處:開發端碰不到部署金鑰。

> 提醒:「不通訊」本身不等於安全隔離。部署金鑰要靠**權限與執行環境**隔開;如果部署 agent 讀黑板後照著內容執行,開發端寫進黑板的東西仍會影響它。這是我的補充,影片沒談。

### ⑧ 動態規劃 Magentic([5:03](https://www.youtube.com/watch?v=undgVBOeTrQ&t=293s))

```mermaid
flowchart TB
    G["模糊目標:做一款會議工具"] --> P["規劃者"]
    P --> L["行動計畫 v2<br/>訪談、工具提取待辦、原型"]
    L --> W["臨時組裝需要的 agent"]
    W -->|"依回饋改計畫"| P
```

路徑事先不存在,階段目標也邊做邊定。

## 二、選哪一種

```mermaid
flowchart TD
    Q0{"單一 agent 能穩定做完嗎"} -->|"能"| S["不用編排"]
    Q0 -->|"不能"| Q1{"步驟事先知道嗎"}
    Q1 -->|"知道,有先後依賴"| P1["串行"]
    Q1 -->|"知道,互不依賴"| P2["並行"]
    Q1 -->|"依輸入種類二選一"| P3["路由"]
    Q1 -->|"不知道"| Q2{"要有人驗收總結果嗎"}
    Q2 -->|"要,專家名單已知"| P4["主管"]
    Q2 -->|"要,連計畫都得邊做邊定"| P5["Magentic"]
    Q2 -->|"邊做邊發現下一位"| P6["交接"]
    Q2 -->|"要多方觀點"| P7["群聊"]
    Q2 -->|"靠狀態觸發、長期迭代"| P8["黑板"]
```

這張決策圖是我依影片與下面兩份官方文件整理的,不是影片原圖。

## 三、Orca 上的 4 種實作

Orca 是在多個 git worktree 裡並排跑 Claude Code、Codex 等 agent 的開源工具(MIT)。建 Bot 的做法見 [[orca-bots-how-many-bots-to-build-ai-suifeng]]。

### 前置([6:37](https://www.youtube.com/watch?v=undgVBOeTrQ&t=387s))

更新到最新版(影片是 1.4.312)→ 設定 → Experimental 區找 Plugins。Flow Stage 做兩件事:播放 8 種模式的動畫,以及監看實際 Run 的任務圖。

四個示範都是由 Antigravity CLI(Gemini)當協調者,對它下一段英文 prompt。

### 串行([8:38](https://www.youtube.com/watch?v=undgVBOeTrQ&t=508s))

```mermaid
flowchart LR
    T1["Codex<br/>調研,寫 PLAN.md"] --> T2["OMP + DeepSeek<br/>照計畫實作"] --> T3["Antigravity<br/>審查,寫 TEST_REPORT.md"] --> T4["Pi<br/>啟動伺服器,回傳網址"]
```

prompt 的關鍵句(畫面轉寫):

```text
Use a single Run. Create all four tasks upfront
with explicit dependencies using task-create --deps.
Execute strictly in sequence. Never run tasks concurrently.
Each agent must consume the previous agent's output. Stop if a task fails.
Verify the dependency graph before execution.
```

### 並行([11:14](https://www.youtube.com/watch?v=undgVBOeTrQ&t=664s))

4 個 agent 各做一版 2048,各用一個連接埠,禁止共用程式碼與整合任務,做完人工試玩挑一個。畫面上 4 版風格明顯不同(一般版、像素風等)。

### 主管([13:02](https://www.youtube.com/watch?v=undgVBOeTrQ&t=772s))

```mermaid
sequenceDiagram
    participant S as 主管
    participant E as OMP 工程
    participant Q as Antigravity QA
    participant P as Pi 產品
    S->>E: 第 1 輪:只調查,不改碼
    S->>Q: 第 1 輪:只調查,不改碼
    S->>P: 第 1 輪:只調查,不改碼
    Note over S: 第 2 輪:排優先序
    S->>E: 第 3 輪:實作
    S->>Q: 第 3 輪:驗證,必要時退回
    S->>P: 第 4 輪:最終驗收
```

值得抄的限制條款:

```text
All workers must report directly to you.
No worker-to-worker communication or blackboard.
Make decisions dynamically based on actual results.
Allow up to three revision cycles.
```

### 黑板([14:25](https://www.youtube.com/watch?v=undgVBOeTrQ&t=855s))

```mermaid
flowchart TB
    subgraph BB["./blackboard/run-id/ 每份貢獻一個檔"]
      S1["DISCOVERED"] --> S2["PROPOSED"] --> S3["IMPLEMENTED"] --> S4["VERIFIED"]
    end
    C["Codex:架構與遊戲邏輯"] <--> BB
    O["OMP:UI/UX"] <--> BB
    A["Antigravity:找 bug、驗證"] <--> BB
    P["Pi:彙整、解衝突"] <--> BB
```

做法很簡單:黑板就是**一個資料夾**。讀寫之後要送訊息給協調者,主旨前綴 `[board_written]`、`[board_read]`,監看工具靠這兩個標記畫圖。

## 四、影片說法與查證

| 影片說法 | 查到的內容 | 判定 |
|---|---|---|
| 黑板模式「不會有任何監督」 | 示範的 prompt 仍有協調者管排程;黑板架構的研究也是由控制單元依黑板內容挑 agent([arXiv:2507.01701](https://arxiv.org/abs/2507.01701),只讀摘要) | 需修正 |
| 黑板可以一直迭代下去([15:56](https://www.youtube.com/watch?v=undgVBOeTrQ&t=946s)) | 畫面上的 prompt 寫「最多 3 輪協作」 | 需修正 |
| 沒有相關性的任務並行「一定能節省時間」([11:55](https://www.youtube.com/watch?v=undgVBOeTrQ&t=705s)) | 牆鐘時間通常較短,但 token 成本與挑選、整合的人力會增加;Microsoft 指南提醒無法協調共享狀態時不要用 | 說法偏滿 |
| 套用合適的團隊架構「一定就是最好的編排方案」([16:37](https://www.youtube.com/watch?v=undgVBOeTrQ&t=987s)) | Anthropic 與 Microsoft 都建議從最簡單的做法開始 | 需修正 |
| Orca 有外掛系統 | 官方文件有外掛頁,可從 Git URL 或資料夾安裝;**外掛的 worker 是有整台電腦權限的 Node.js 程式**([文件](https://orca.dev/docs/plugins/overview)) | 已核實,裝第三方外掛前要看碼 |
| Orca 的 orchestration | 官方文件要求先在 Experimental 開啟,屬實驗功能([文件](https://orca.dev/docs/cli/orchestration)) | 已核實 |
| Flow Stage 外掛 | GitHub 搜尋一次沒找到公開 repo | 未能核實 |
| 外掛市場約 1,161 個、版本 1.4.312 | 只有影片說法 | 未能核實 |

### 和官方分類的對照

| 本片 | [Microsoft Azure 指南](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/ai-agent-design-patterns) | [Anthropic](https://www.anthropic.com/engineering/building-effective-agents) |
|---|---|---|
| 串行 | Sequential | Prompt chaining |
| 並行 | Concurrent | Parallelization |
| 路由 | 併在 Handoff 的別名與確定性路由 | Routing |
| 主管 | 未單列 | 接近 Orchestrator-workers |
| 交接 | Handoff | — |
| 群聊 | Group chat(建議 3 個 agent 以內) | — |
| 黑板 | 未列 | — |
| 動態規劃 | Magentic | — |

- Magentic 出自 Microsoft Research 的 [Magentic-One](https://www.microsoft.com/en-us/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks/):外層維護 Task Ledger(事實與計畫),內層用 Progress Ledger 檢查進度,卡住超過門檻就回外層改計畫。
- Handoff 的典型故障是無限互踢;群聊和「生成—檢查」迴圈要設輪數上限。

## 應用案例

1. **寫一篇研究報告**:搜集資料用並行(3 個子題各一個 agent),寫作與查核用串行。混用比硬套單一模式常見。
2. **線上事故**:先用路由丟給值班領域;查到一半發現跨領域,改交接,交接時附上排查記錄,並限制最多轉 3 次。
3. **小團隊的發版流程**:黑板用一個 `status/` 資料夾,CI agent 寫 `tests-passed`,部署端只認這個檔,金鑰只放部署環境。
4. **照抄影片的第一步**:挑主管模式那段 prompt,保留「第 1 輪只調查不改碼」與「最多 3 次修訂」兩條,在自己的小專案試一次,記下 token 用量再決定要不要常用。

## 附錄:查證紀錄

- 已讀:Microsoft Azure 指南(2026-12-09 版)、Anthropic〈Building effective agents〉(2024-12-19,頁面註記工具已有更新)、Magentic-One 介紹文、Orca README 與 CLI/外掛文件;arXiv:2507.01701 只讀摘要。
- 沒有做:未安裝 Orca、未重跑四個示範,示範結果以影片畫面為準。

## 相關筆記

- [[seven-agent-architectures-selection-guide]] — 7 種 Agent 架構的選型與代價,黑板模式另一個角度
- [[five-agent-patterns]] — Anthropic 的五種工作流模式
- [[orca-bots-how-many-bots-to-build-ai-suifeng]] — Orca 的 Bot 怎麼切、夜班實測的踩坑
- [[herdr-terminal-runtime-agent-to-agent]] — 另一款讓 agent 互相指揮的工具
- [[codex-multi-agent-v2-graph-engineering]] — Codex 原生多 agent 的做法
- [[multi-agent-data-consistency-reliability]] — 多 agent 共享狀態的一致性問題

## 來源

- [畅的科技工坊〈一口气讲透 8 种 AI 智能体工作流编排模式〉](https://www.youtube.com/watch?v=undgVBOeTrQ)(2026-12-17)
- [Microsoft Learn — AI agent orchestration patterns](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/ai-agent-design-patterns)
- [Anthropic — Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- [Microsoft Research — Magentic-One](https://www.microsoft.com/en-us/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks/)
- [stablyai/orca](https://github.com/stablyai/orca)、[Orca orchestration 文件](https://orca.dev/docs/cli/orchestration)
- [arXiv:2507.01701](https://arxiv.org/abs/2507.01701)
