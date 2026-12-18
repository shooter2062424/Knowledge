# Agensh 1.5:16 個 Agent 並行為什麼可能比 1 個更快更省錢——自組織生命週期與跨認領建議

> **主題分類**:AI Agent / 多 Agent 協作 / 長時間編程任務
> **來源**:YouTube 頻道 **Why QQ(为什么叫QQ)**〈[16 个 AI Agent，为什么可能比一个更快、更省钱？拆解微软 Agensh 1.5](https://www.youtube.com/watch?v=oto5zgSshbc)〉,2026-12-17 上傳,10:03,**官方 zh-Hans 字幕**(簡中,已轉繁中台灣用語)。
> **整理日期**:2026-12-18
> **立場**:說明欄只有論文、repo、基準連結與主題標籤,**無業配、無聯盟連結**。影片自述有本地小型驗證(`ts-telemetry-bench`),但說明欄沒給該 repo,見附錄。
> **名稱**:說明欄與官方 repo 都寫 **Agensh**(microsoft/Agensh),字幕「Agensh」即正確拼法。

## 重點整理

- **Agensh 是去中心化(無中央調度器)的多 Agent harness**:每個 Worker 跑同一套協作循環,用 Gitea(共享工作區)、Mattermost(訊息)、Shared Context board(共享上下文,借鑑 DeLM)三件開源元件協調;底層單 Agent 可掛 Copilot、Codex、Claude Code、Pi。(已核實,官方 README 與 `core/` 原始碼)
- **1.0**(arXiv 2609.26781,2026-09-22)證明可擴到 1,024 個 Agent:5 項最難 ProgramBench 任務(GPT-5.6-sol high,6 小時)平均通過率由 1 Agent 的 19.31% 升到 128 Agent 的 28.78%;Pandoc 由 33.89% 升到 1,024 Agent 的 55.06%。(已核實,自報)
- **1.5(2026-12-15 發布)補兩個機制**:
  1. **Self-Organized Lifecycle**:Agent 自己決定何時結束 session——先 commit、把持久結論寫進共享上下文、`retire` 退場,框架補一個全新 Agent 從「當前倉庫狀態 + 共享文件」接手,**不繼承前任對話歷史**。目的是解決 1.0 中 Agent 被最初認領的區塊「錨定」的問題。
  2. **Peer Suggestions**:可對**自己沒認領**的區域發 `SUGGESTION`(格式 `change= | evidence=`,上限 300 字、沒有證據欄會被 board 拒收);**不轉移所有權**,官方設計是負責人要「採納或附理由婉拒」。
- **頭條數字要看清比較對象**:影片用來證明「值得」的逐小時表,比較的是 **Agensh 1.5 vs Agensh 1.0(兩邊都是 16 Agent、6 小時)**,不是「16 個 vs 1 個」。「16 個 vs 1 個(同樣 96 Agent-小時)」的 Pareto 前緣只在官方的圖(SVG)裡,本篇未能讀出圖中數值。
- **逐小時結果(5 項最難 ProgramBench 平均,官方自報)**:Claude Opus 5.5 隊伍第 1 小時 1.5 落後(30.9% vs 46.6%),第 3 小時反超(70.6% vs 68.0%),第 6 小時 75.7% vs 75.0%,估算 token 花費 $2,140 vs $2,542(省約 15.8%)。GPT 6.1 Sol 隊伍則是 53.1% vs 43.9%,但花費 $670 vs $408(貴約 64%)。**所以「1.5 一定更省」不成立,影片自己也這樣說。**
- **DeepSWE 20 題(Opus 5.5、1.5 小時、3 個隨機種子平均)**:1.5 在 1 Agent 就由 26.7% 升到 31.7%(來自 session 輪替);1.0 由 2 Agent 的 35.0% 掉到 4 Agent 的 28.3%,1.5 則 31.7 → 35.0 → 36.7 → 43.3%(1/2/4/8 Agent)。
- **所有結果都是微軟自報**,說明欄沒有第三方獨立複現;成本是 token 估算,不含多容器基礎設施與運維。

## 1. 為什麼不用「包工頭」

[0:37](https://www.youtube.com/watch?v=oto5zgSshbc&t=27s) 影片先講主流「包工頭模式」:一個主 Agent 負責拆任務、派工、催進度、合併程式,Worker 只做事。任務一大、週期一長,狀態彙總、依賴協調、錯誤回傳全擠在主 Agent 的上下文視窗,它先變成吞吐與注意力瓶頸([1:03](https://www.youtube.com/watch?v=oto5zgSshbc&t=53s));主節點一旦迷糊,底下十幾個 Worker 一起空轉燒錢。Agensh 從 1.0 起([1:15](https://www.youtube.com/watch?v=oto5zgSshbc&t=65s))直接砍掉中央調度,每個 Worker 跑一樣的循環。

> 這是影片的論述,官方 README 只說「without a central orchestrator」,並未實測「包工頭模式」的對照;對照組在本篇範圍內未驗證。

## 2. 三層基礎設施與協作循環

[1:36](https://www.youtube.com/watch?v=oto5zgSshbc&t=86s) 三層:Gitea(分支與 PR 記錄誰在提案、誰在做、誰已驗證合入)、Mattermost(頻道與私訊的非同步溝通)、Shared Context([1:55](https://www.youtube.com/watch?v=oto5zgSshbc&t=105s),借鑑 DeLM,沉澱可重用結論與工作意圖)。

從 `core/board-service/shared_lessons.py` 讀到的 board 訊息型別:`FACT / OBSERVED / FAIL / CLAIM / PATCH_SUMMARY / SUGGESTION / ONBOARD / RETIRE`。內容上限:前四種 100 字、`PATCH_SUMMARY` 與 `SUGGESTION` 300 字;`CLAIM` 預設 1 小時後從即時讀取中隱藏;`PATCH_SUMMARY` 與 `SUGGESTION` 沒有 `evidence=` 欄,或證據是 `tbd/pending/unverified` 這類佔位字,會被拒收。

```mermaid
flowchart LR
  A["讀上下文<br/>Gitea + board + 訊息"] --> B["認領子任務<br/>CLAIM"]
  B --> C["寫程式與執行"]
  C --> D["分享發現<br/>FACT / FAIL / SUGGESTION"]
  D --> E["跑測試驗證"]
  E --> F["合入分支<br/>PATCH_SUMMARY"]
  F --> G{"認領完成或卡住?"}
  G -- "是" --> H["commit + 寫共享上下文<br/>retire 退場"]
  H --> I["框架補上全新 Agent<br/>只讀倉庫與共享文件"]
  I --> A
  G -- "否" --> A
```

影片([2:00](https://www.youtube.com/watch?v=oto5zgSshbc&t=110s))列六步:讀上下文、認領、寫程式執行、分享發現、跑測試、合入;官方 README 的循環圖是「gather context、claim、take action、verify、merge」五步,「分享」包含在說明文字裡,不算矛盾。底層單 Agent 可替換([2:11](https://www.youtube.com/watch?v=oto5zgSshbc&t=121s)):2026-10-29 起支援 Copilot、Codex、Claude Code、Pi。

## 3. 機制一:Self-Organized Lifecycle

- **1.0 的問題**([2:43](https://www.youtube.com/watch?v=oto5zgSshbc&t=153s)):Worker 從開始到結束都在同一個 session,幾小時後上下文塞滿錯誤堆疊、廢棄嘗試與舊檔案片段,模型被最早認領的區塊「錨定」(影片稱「鑽牛角尖」),真正卡脖子的缺口反而沒人處理。官方原文對應:「persistent agents stay anchored to their starting point and mostly refine the area they first claimed」。1.0 的 idle detector 只會催它「繼續」,所以上下文一直累積。
- **1.5 的作法**([3:16](https://www.youtube.com/watch?v=oto5zgSshbc&t=186s)):不是定時強制清零,而是由 Agent 自己判斷何時結束(做完認領範圍,或階段性卡住需要交接)。流程是 commit → 把持久發現寫進共享上下文 → 退場;並行數維持不變、session 長度不一。接班者「完全不繼承前任對話歷史」,從目前的 repo 狀態與共享文件挑最緊要的活。
- **原始碼印證**:board 有 `RETIRE`/`ONBOARD` 兩種獨立生命週期事件;worker 端 MCP 工具有 `board_write`、`board_grep`、`board_unfold`、`retire`;`retire` 會寫下 RETIRE,board 通知該 worker 的橋接層結束 session。帶有他代 turn ID 的 `PATCH_SUMMARY`/`RETIRE` 會被以 `stale-worker-session` 拒收,避免舊世代干擾。REPRODUCE.md 說 ProgramBench 預設「every worker that retires before T-15 is replaced」(T-15 的單位 REPRODUCE 內文未在該句說明,本篇不推定)。
- **一句話**:把連續性從「易腐爛的個人聊天記錄」搬到「結構化的組織狀態(repo、PR 驗證記錄、共享文件)」。

## 4. 機制二:Peer Suggestions

- **1.0**([4:15](https://www.youtube.com/watch?v=oto5zgSshbc&t=245s)):協調重點是「防撞車」,別人認領的模組不要碰;發現同伴區域有 bug 時,既不改、也不通知。
- **1.5**([4:42](https://www.youtube.com/watch?v=oto5zgSshbc&t=272s)):任何 Agent 可對未認領區域發正式建議到共享上下文。**提建議不自動轉移所有權**([4:52](https://www.youtube.com/watch?v=oto5zgSshbc&t=282s));官方說法是負責人要「採納,或回覆婉拒理由」,每個建議以「修改或有理由的回覆」收尾,把問題由「別人怎麼避開我」改成「別人怎麼更好地配合我」。
- **原始碼印證**:`SUGGESTION` 單獨渲染成一段「improvements peers propose for an area owned by others」並指向該區負責人。**但 board 的程式本身只做文字檢查與渲染,不檢查負責人是否真的回覆**;「必須閉環」是 prompt/流程層的設計,不是 board 強制(我在 `core/board-service/` 讀到的範圍內看不到強制回覆的邏輯,`skills/` 內的 prompts 未逐一讀完,故此點標需注意而非定論)。

## 5. 官方基準:條件與數字怎麼讀

**條件**(官方 blog 與 README):5 項最難 ProgramBench 任務(FFmpeg、GROMACS、Pandoc、PHP-src、ctags);Claude Opus 5.5(xhigh,Claude Code)與 GPT 6.1 Sol(high,Codex);同樣 96 Agent-小時(1 Agent 跑 96 小時,或 16 Agent 跑 6 小時);每 1/6 預算記錄一次通過率與 token 預算。Claude 與 GPT 兩邊的 harness 與推理檔位不同(Claude Code 2.1.328 + prompt 936,000 tokens;Codex 0.164.0 + 272,000 tokens、0.8 壓縮),**絕對價格不能跨表比**(影片 [7:48](https://www.youtube.com/watch?v=oto5zgSshbc&t=458s) 同樣提醒)。

| 小時 | Opus 1.5 | Opus 1.0 | GPT 1.5 | GPT 1.0 |
|---|---|---|---|---|
| 1h | 30.9%,$273 | 46.6%,$377 | 38.0%,$94 | 38.1%,$73 |
| 2h | 64.1%,$793 | 65.8%,$932 | 42.8%,$205 | 41.8%,$141 |
| 3h | 70.6%,$1,156 | 68.0%,$1,368 | 49.1%,$322 | 42.5%,$206 |
| 4h | 73.0%,$1,472 | 70.4%,$1,761 | 51.4%,$443 | 43.4%,$275 |
| 5h | 75.0%,$1,848 | 71.4%,$2,163 | 52.4%,$566 | 43.7%,$343 |
| 6h | 75.7%,$2,140 | 75.0%,$2,542 | 53.1%,$670 | 43.9%,$408 |

(以上為官方 blog 表格,16 Agent;花費為「每任務平均 token 預算(估算)」。)

```mermaid
flowchart TD
  A["同一預算<br/>96 Agent-小時"] --> B["1 Agent 跑 96h"]
  A --> C["16 Agent 跑 6h"]
  C --> D["Agensh 1.0<br/>常駐 session"]
  C --> E["Agensh 1.5<br/>輪替 + 跨界建議"]
  D --> F["影片逐小時表比較的是這兩者"]
  E --> F
  B --> G["與 16 Agent 的 Pareto 前緣<br/>只見於官方圖"]
```

**讀法要點**:

1. 影片([5:45](https://www.youtube.com/watch?v=oto5zgSshbc&t=335s))指出 Opus 隊第 1 小時 1.5 落後 15.7 個百分點(46.6 → 30.9);官方解釋(影片說法)是前期在做交接與跨模組建議的組織開銷,本篇未見官方對此原因的明文,**原因屬推論**。
2. 第 3 小時反超([6:02](https://www.youtube.com/watch?v=oto5zgSshbc&t=352s)):70.6% vs 68.0%,累計花費 $1,156 vs $1,368,少約 $212,與影片「兩百多美金」一致。
3. 第 6 小時 75.7% vs 75.0% 只差 0.7 個百分點([6:10](https://www.youtube.com/watch?v=oto5zgSshbc&t=360s)),官方表未附變異數或種子數(ProgramBench 部分),**本篇不把 0.7 點視為顯著差異**(推論);較有意義的是成本差($2,542 → $2,140,約省 15.8%)。
4. GPT 隊([6:27](https://www.youtube.com/watch?v=oto5zgSshbc&t=377s)):1.0 由第 2 小時 41.8% 到第 6 小時 43.9%,四小時幾乎原地踏步;1.5 升到 53.1%(+9.2 點),代價是 $408 → $670。官方原文:GPT 6.1 Sol 在約 $200/任務之後 1.5 的同預算通過率較高;Opus 則 1.0 開局較快、1.5 從第 3 小時領先並以較低成本收尾。
5. **DeepSWE**([6:57](https://www.youtube.com/watch?v=oto5zgSshbc&t=407s)):20 題最難、固定 1.5 小時、Opus 5.5、3 個種子平均。

| Agent 數 | Agensh 1.5 | Agensh 1.0 |
|---|---|---|
| 1 | 31.7%,$10.54 | 26.7%,$7.86 |
| 2 | 35.0%,$22.28 | 35.0%,$14.94 |
| 4 | 36.7%,$41.70 | 28.3%,$30.37 |
| 8 | 43.3%,$72.39 | 33.3%,$62.99 |

注意:1.5 在每個 Agent 數的花費都比 1.0 高(例如 8 Agent $72.39 vs $62.99),DeepSWE 這組「更省錢」並不成立,贏的是通過率。

6. **Pareto 前緣**不是「每個點都又便宜又高分」([7:36](https://www.youtube.com/watch?v=oto5zgSshbc&t=446s))。官方原文是 16 Agent 前緣多半在 1 Agent 前緣上方,「除了單 Agent 最早的幾個檢查點,前緣上的點都是 16 Agent 隊」;牆鐘時間前緣上,16 Agent 的 1–6 小時檢查點落在單 Agent 16–96 小時檢查點的左邊。

## 6. 影片最後的三個邊界與本地驗證

[7:48](https://www.youtube.com/watch?v=oto5zgSshbc&t=458s) 三條邊界:(1) 每任務數百到兩千多美元是官方的極端基準 token 估算,未含多容器並行的基礎設施與維運;(2) Claude 與 GPT 組的 harness 與推理檔位不同,不能橫比價格;(3) 這是微軟自報,社群還沒有同規模的第三方完整複現。這三條與官方資料一致(REPRODUCE.md 也證實兩組只在模型與 harness 不同)。

[8:17](https://www.youtube.com/watch?v=oto5zgSshbc&t=487s) 起影片自述的本地部分:固定在 commit `b1b4a11`、核對 Shared Context 看板型別與 Suggestion 格式、自製 TypeScript 驗收倉庫 `ts-telemetry-bench`([8:34](https://www.youtube.com/watch?v=oto5zgSshbc&t=504s)),Vitest 24 例,基線 18 綠、6 個專打跨模組陷阱的紅([8:40](https://www.youtube.com/watch?v=oto5zgSshbc&t=510s));Claim/Fail/Suggestion/Retire/Onboard 軌跡整理成演示日誌。**`b1b4a11` 與我 clone 時的 HEAD 完全一致**(b1b4a11e67d5…),型別名稱與格式與原始碼相符;但 `ts-telemetry-bench` 與演示產物說明欄沒有連結,無法核實。另外說明欄寫「本地拉起 Docker 容器栈完成」,而影片 [8:17](https://www.youtube.com/watch?v=oto5zgSshbc&t=487s) 說「這台機器沒有 Docker Engine、無法拉起官方 Compose 全棧」,兩者互相矛盾,以影片為準(只做冒煙/靜態核對,沒有實跑多 Agent)。

## 7. 可帶走的工程習慣

影片結尾([9:08](https://www.youtube.com/watch?v=oto5zgSshbc&t=538s))的主張:別急著開 16 個並行 Agent,要學的是**單個 Agent 的聊天歷史是消耗品**,真正有價值的連續性放在 repo、PR 驗證記錄與結構化共享文件。就算只用單 Agent:階段目標完成就寫進度文件、主動清空上下文開新視窗、跨模組改動先留痕再審查。DeepSWE 的 1 Agent 就 +5.0 點(26.7 → 31.7),是這個習慣有效的官方旁證(僅 3 種子、20 題,幅度需保守看待)。

## 應用案例

1. **個人用 Claude Code 做大型重構**:不要開 16 個 Agent,先採用 Lifecycle 的精神——每完成一個子系統就把「已做、踩過的坑、下一步」寫進 `PROGRESS.md` 與 commit,然後 `/clear` 或開新 session 讓新窗口只讀這兩份,避免被早期失敗嘗試錨定。
2. **三人小隊各負責一個模組**:Agent B 在寫聚合層時發現 Agent A 的解析器漏了轉義邊界。參考 Peer Suggestions,B 在 PR/共享頁以 `change=在 parser 處理 \: 轉義 | evidence=測試 X 失敗輸出` 留建議,A 必須採納或回覆理由,B 不直接改 A 的檔案,也不在呼叫端寫髒補丁。
3. **評估要不要上多 Agent**:先估算 token 成本曲線。依官方數據,GPT 1.5 在 $200/任務之後才優於 1.0,DeepSWE 1.5 每檔都更貴;若預算低於這種規模,先改善單 Agent 的 session 輪替較划算。
4. **自己要複現**:依 `REPRODUCE.md` §3.4 先跑 4 Worker、1 小時的 Pandoc 冒煙;需要 Docker Engine、Docker Compose v2、passwordless sudo 與可用的模型 API 閘道(repo 先決條件),別期待在單機筆電重現 96 Agent-小時。

## 附錄:查證紀錄

查證日 2026-12-18。一手來源:官方 blog(agens-harness.github.io/project/v1-5/)、`microsoft/Agensh` repo(`git clone --depth 1`,HEAD `b1b4a11`,讀 README、REPRODUCE.md、`core/board-service/`、`skills/library/publish_nudge.py`,已刪除暫存 clone)、arXiv 摘要頁。**repo 狀態**:MIT 授權、建立於 2026-08-27、最近推送 2026-12-15、GitHub 1,097 stars(`gh api`,2026-12-18)。

| 主張 | 影片時間 | 一手來源 | 結果 |
|---|---|---|---|
| 96 Agent-小時:1 Agent 96h 或 16 Agent 6h | [0:02](https://www.youtube.com/watch?v=oto5zgSshbc&t=0s)、[5:26](https://www.youtube.com/watch?v=oto5zgSshbc&t=316s) | blog、README | ✅已核實 |
| 去中心化、Gitea + Mattermost + Shared Context(DeLM) | [1:36](https://www.youtube.com/watch?v=oto5zgSshbc&t=86s) | README、`core/board-service/README.md` | ✅已核實 |
| 可掛 Claude Code、Codex、Copilot、Pi | [2:11](https://www.youtube.com/watch?v=oto5zgSshbc&t=121s) | README News 2026-10-29 | ✅已核實 |
| 1.0 做過 1,024 Agent 測試 | [2:28](https://www.youtube.com/watch?v=oto5zgSshbc&t=138s) | arXiv 2609.26781 摘要、README | ✅已核實 |
| Lifecycle:commit、寫共享上下文、退場、新 Agent 不繼承歷史 | [3:16](https://www.youtube.com/watch?v=oto5zgSshbc&t=186s) | blog、board RETIRE/ONBOARD 程式 | ✅已核實 |
| 「不是一刀切定時清零」 | [3:24](https://www.youtube.com/watch?v=oto5zgSshbc&t=194s) | blog 說 agent 自行決定;本篇未逐檔查是否另有強制輪替 | ❓未能完全核實(自主結束已證實,「無任何強制」未證) |
| Peer Suggestions 不轉移所有權,負責人採納或解釋 | [4:52](https://www.youtube.com/watch?v=oto5zgSshbc&t=282s) | blog、`SUGGESTION` 型別與渲染 | ✅已核實(設計層;board 程式不強制回覆) |
| Opus 第 1 小時 46.6% vs 30.9% | [5:45](https://www.youtube.com/watch?v=oto5zgSshbc&t=335s) | blog 表 | ✅已核實 |
| 開局落後原因是交接與建議的組織開銷 | [5:54](https://www.youtube.com/watch?v=oto5zgSshbc&t=344s) | 官方未明文解釋 | ❓未能核實(推論) |
| 第 3 小時 70.6%,花費少兩百多美元 | [6:02](https://www.youtube.com/watch?v=oto5zgSshbc&t=352s) | blog 表($1,156 vs $1,368,差 $212) | ✅已核實 |
| 第 6 小時 75.7% vs 75.0%,$2,542 → $2,140,省近 16% | [6:10](https://www.youtube.com/watch?v=oto5zgSshbc&t=360s) | blog 表(省 15.8%) | ✅已核實(0.7 點差未附變異,不宜視為顯著) |
| GPT 1.0 第 2→6 小時 41.8%→43.9% | [6:37](https://www.youtube.com/watch?v=oto5zgSshbc&t=387s) | blog 表 | ✅已核實 |
| GPT 1.5 達 53.1%(+9.2),成本 $408 → $670 | [6:41](https://www.youtube.com/watch?v=oto5zgSshbc&t=391s) | blog 表 | ✅已核實 |
| DeepSWE:20 題、Opus 5.5、1.5 小時、3 種子 | [6:57](https://www.youtube.com/watch?v=oto5zgSshbc&t=407s) | blog | ✅已核實 |
| 1 Agent:26.7% → 31.7% | [7:10](https://www.youtube.com/watch?v=oto5zgSshbc&t=420s) | blog 表 | ✅已核實 |
| 1.0 由 2 到 4 Agent 35.0% → 28.3% | [7:20](https://www.youtube.com/watch?v=oto5zgSshbc&t=430s) | blog 表 | ✅已核實 |
| 1.5 由 1/2/4 到 8 Agent 一路升到 43.3% | [7:31](https://www.youtube.com/watch?v=oto5zgSshbc&t=441s) | blog 表(31.7/35.0/36.7/43.3) | ✅已核實 |
| 「16 個 Agent 比 1 個更快更省」(標題) | [0:02](https://www.youtube.com/watch?v=oto5zgSshbc&t=0s) | README/blog 文字宣稱 Pareto 前緣更佳;數值在 SVG 圖中 | ⚠️需修正:影片表比較的是 1.5 vs 1.0,「16 vs 1」的數值本篇未能讀出(❓),且為自報 |
| 1.5 較省錢 | [6:16](https://www.youtube.com/watch?v=oto5zgSshbc&t=366s) | blog 表 | ⚠️需修正:僅 Opus/ProgramBench 成立;GPT 與 DeepSWE 各檔 1.5 皆更貴(影片也有說 GPT) |
| 估算成本、Claude/GPT harness 不同、無第三方複現 | [7:48](https://www.youtube.com/watch?v=oto5zgSshbc&t=458s) | REPRODUCE.md §3.9、README | ✅已核實(第三方複現:搜尋未涉,僅就官方資料判斷為自報) |
| commit `b1b4a11`、board 型別與 Suggestion 格式 | [8:25](https://www.youtube.com/watch?v=oto5zgSshbc&t=495s) | 本機 clone HEAD `b1b4a11`;`shared_lessons.py` | ✅已核實 |
| `ts-telemetry-bench`、Vitest 24 例(18 綠 6 紅) | [8:34](https://www.youtube.com/watch?v=oto5zgSshbc&t=504s) | 說明欄無連結 | ❓未能核實(原始碼不在可讀範圍) |
| 說明欄「拉起 Docker 容器栈」 vs 影片「沒有 Docker」 | [8:17](https://www.youtube.com/watch?v=oto5zgSshbc&t=487s) | 影片與說明欄互相矛盾 | ⚠️需修正:以影片為準 |

**字幕還原**:字幕寫「Agensh」(正確拼法,與說明欄一致);「Harne ss」= Harness;「DeLM」字幕作「DeLM」。字幕「一点五」「一点零」= 1.5 / 1.0。

## 相關筆記

- [[agent-swarm-four-layers-loop-swarm-memory-hillclimbing-gdymind]]:Swarm 四層架構,與 Agensh 的去中心化協作可對照
- [[antigravity-swarm-board-coordinator-verifier-sdk-source]]:另一套 board、coordinator、verifier 的 Swarm 原始碼拆解
- [[long-running-agents-goal-evaluation]]:長時間 Agent 的目標與評估
- [[dhh-16-threads-bottleneck-migration]]:多執行緒並行與瓶頸轉移的類比
- [[codex-multi-agent-v2-graph-engineering]]:Codex 多 Agent 設計
- [[multi-agent-data-consistency-reliability]]:多 Agent 的資料一致性
- [[hydra-1-flash-multi-agent-rl-latency-penalty-why-qq]]:把協作行為用 RL 訓進權重的另一條路線

## 來源

- Why QQ 影片:https://www.youtube.com/watch?v=oto5zgSshbc
- Agensh 1.5 官方 blog:https://agens-harness.github.io/project/v1-5/
- GitHub:https://github.com/microsoft/Agensh(README、REPRODUCE.md)
- Agensh 1.0 論文:https://arxiv.org/abs/2609.26781
- ProgramBench:https://arxiv.org/abs/2605.03546
- DeepSWE:https://arxiv.org/abs/2607.07946
