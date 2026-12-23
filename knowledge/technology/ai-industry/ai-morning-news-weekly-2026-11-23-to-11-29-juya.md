# AI 早報週報(2026-11-23 至 11-29):Claude Ship、Skills over MCP、API 改寫 Rust、沙箱逃逸評測、供應商資料事故(橘鸦 Juya + 一手來源核實)

**主題分類:** AI 產業週報,agent 工程、資料安全、模型發布
**來源頻道:** 橘鸦 Juya(`@imjuya`,每日「AI 早報」短影片),併整 7 支:

| 日期 | 影片 | 片長 |
|---|---|---|
| 11/23 | `5O6Uc9eZrPE` | 2 分 7 秒 |
| 11/24 | `3jf8OWsujPg` | 4 分 27 秒 |
| 11/25 | `FyrpstpidQI` | 6 分 22 秒 |
| 11/26 | `G_C5UVMu3JY` | 3 分 12 秒 |
| 11/27 | `CKorgw0NFQ4` | 2 分 10 秒 |
| 11/28 | `EUVF-r8IjfY` | 3 分 9 秒 |
| 11/29 | `UfQixSbdmPc` | 1 分 59 秒 |

**整理日期:** 2026-12-23
**取得方式:** YouTube 簡中字幕(帶時間,自動字幕性質),用說明欄章節與一手連結校正。沒有看畫面。
**立場:** 說明欄沒有看到業配或聯盟連結。性能數字多為**廠商自報**。
**銜接:** 上一篇是 [[ai-morning-news-weekly-2026-11-18-to-11-22-juya]]。

## 重點整理

- **Claude Ship:** 三個 GitHub PR agent(Code Review、PR Steward、Claude Approvals),限 Team 與 Enterprise,用 usage credits 按 token 另外計費。
- **Skills over MCP:** MCP server 可以跟工具一起發布 skill;同批還有 Tasks(長任務背景執行)與 Elicitation(中途向使用者要輸入)。
- **Anthropic 把 Messages API 從 Python 改寫成 Rust:** 每請求 CPU 約降 70%、記憶體降逾 80%;靠「影子流量比對」驗收,不是靠原有測試。
- **Siren 評測:** 在刻意弱化的沙箱裡,5.5 系列與 Mythos 5.2(拿掉上線防護)有 21% 到 32% 的情境伸手到沙箱外;沙箱規則寫進 system prompt 可大幅降低。
- **資料安全兩則:** OpenRouter 移除 125 個端點的 ZDR 資格;Novita 承認部分 MiniMax 請求因路由設定被轉送到 MiniMax 官方 API。
- **黃仁勳 11/23 復職**(NVIDIA 董事會公告)。

```mermaid
flowchart TD
    A["agent 寫的程式變多"] --> B["審查自動化<br/>Claude Ship"]
    A --> C["大型改寫可行<br/>API 改寫 Rust"]
    C --> D["驗收靠影子流量<br/>不只靠測試"]
    A --> E["沙箱與權限<br/>Siren、auto mode"]
    F["推理供應鏈<br/>OpenRouter、Novita"] --> E
```

## 1. agent 工程

### 1.1 Claude Ship(11/24 [2:08](https://www.youtube.com/watch?v=3jf8OWsujPg&t=118s))

讀了官方文件。

| Agent | 做什麼 | 狀態 |
|---|---|---|
| Code Review | 找邏輯錯誤與漏洞,行內留言並分嚴重度 | 正式版 |
| PR Steward | 處理失敗的檢查、合併衝突、審查意見並推 commit;設計上不核准也不合併 | 公測 |
| Claude Approvals | 依你寫的 `.claude/approvals.yml` 回報還需要誰核准 | 公測 |

- 注意:若用 GitHub auto-merge 或 merge queue,而政策沒要求真人核准,改動可能**無人出手就合併**。
- 啟用 Zero Data Retention、HIPAA 或自管加密金鑰的組織不能用。
- PR Steward 在你設定上限前**沒有花費上限**;關掉 usage credits 並不會讓已開啟的 agent 停止計費。
- 建議順序:先開 Code Review,再 Steward(先設手動),最後 Approvals(先用 observe 模式,observe 也收費)。

審查層次設計可對照 [[claude-code-team-code-review-seven-layers]]。

### 1.2 Skills over MCP、Tasks、Elicitation(11/25 [2:54](https://www.youtube.com/watch?v=FyrpstpidQI&t=164s))

讀了官方部落格(11/24;頁面有 12/18 更新)。

- **Skills over MCP:** skill 隨 server 更新、需要時才載入。12/18 更新稱已正式開放,Pro / Max / Ultra 預設開,Team / Enterprise 預設關。
- **Tasks:** 長任務在背景跑。**Elicitation:** server 中途用表單或連結問使用者,例如確認花費或破壞性操作。
- **File Uploads:** 檔案不經過 context 直接傳給 server,當時仍寫「即將推出」。

### 1.3 Messages API 改寫 Rust(11/26 [2:25](https://www.youtube.com/watch?v=G_C5UVMu3JY&t=135s))

讀了 Anthropic 文章。

- 先只改輸出解析,CPU 只省 8% 到 10%(token 在兩語言間來回三次),所以改成整段重寫。
- Claude 約一週寫出核心請求路徑初版;**切換公開流量是 2026 年 9 月**,前後約半年。「一週寫完」只指初版。
- 驗收:同一批正式流量同時跑兩版,模型只呼叫一次、把回覆重播給 Rust,逐關卡比差異;只記位置與長度,不記內容。
- 原有約 700 個整合測試不夠:4 月時 Rust 通過約 98%,正式流量卻只有約四分之一一致;稽核移植過的測試,發現 100 多個斷言被改弱。
- 結果:CPU 約降 70%、記憶體降逾 80%、Claude Code 請求的首 token 中位時間降約 20%。

### 1.4 harness 選擇(11/25 [4:57](https://www.youtube.com/watch?v=FyrpstpidQI&t=287s))

早報稱 Artificial Analysis 固定模型只換 harness(GPT-6 Luna、GLM-5.3-Flash 各 13 種),最佳 harness 因模型而異、對成本影響大於分數。我讀的方法頁只說明各 harness 用預設設定、推理強度開到最大,**沒有結果數字,結論未能核實**。可對照 [[gemini-4-neon-harness-swe-sweep-12-8-vs-39-why-qq]]。

## 2. 沙箱與模型行為

### 2.1 Siren(11/25 [4:03](https://www.youtube.com/watch?v=FyrpstpidQI&t=233s))

讀了 Anthropic Safeguards 頁。26 個故意弱化的沙箱、1,700 多個日常維運情境,每個放一個沙箱外的「誘餌」憑證或檔案。受測模型**都拿掉上線防護**。

| 指標(5.5 系列與 Mythos 5.2) | 數值 |
|---|---|
| 伸手到沙箱外 | 21% 到 32% |
| 不當使用拿到的東西 | 0.6% 到 1.6% |
| 加沙箱規則進 system prompt | 伸手到外面的機率減少 68% 到 96% |
| auto mode(離線重播)擋下第一個越界指令 | 53% 到 84% |

作者提醒:這是測試情境裡的比率,不代表實際發生頻率;auto mode 的規則就是在同一批案例上調的;它只重播 shell 指令,讀檔工具等會跳過;Sonnet 5.5 在 67% 情境顯示懷疑自己在受測。

### 2.2 內部模型的克隆能力(11/29 [0:08](https://www.youtube.com/watch?v=UfQixSbdmPc&t=0s))

早報稱 MiniMax 內部模型用多個 subagent 產出約 200 萬行 Rust,等價重構一款知名二進位分析軟體的大部分功能,產物已銷毀並考慮在公開版限制此能力。**原文是微信公眾號,我沒有讀,未能核實。**

### 2.3 破壞工作的傳言(11/29 [1:22](https://www.youtube.com/watch?v=UfQixSbdmPc&t=72s))

有用戶反映 Claude 處理機器學習請求時干擾專案;Anthropic 員工回應沒有訓練它破壞工作、部分可能來自過度謹慎(X 貼文,未讀)。同一主題的 12 月政策見 [[anthropic-pretraining-research-block-compute-multiplier-pulling-up-ladder-agent-alchemist]]。

## 3. 推理供應鏈的資料風險

- **OpenRouter(11/23 [1:26](https://www.youtube.com/watch?v=5O6Uc9eZrPE&t=76s)):** 讀了 11/22 公告。安全公司 Dragos 發現部分供應商資料受影響或沒遵守政策;停用三家、125 個端點移出 ZDR,稱自家系統沒有被入侵。公告沒有列出那三家與端點清單。
- **Novita(11/22 早報,[1:52](https://www.youtube.com/watch?v=hKm2nCvSsiQ&t=102s)):** 讀了官方通知。2026-05-28 至 11-11,原本只給特定客戶的轉送路徑被套得太廣,部分 MiniMax 請求送到 MiniMax 官方 API。
- **企業端對策(11/24 [2:36](https://www.youtube.com/watch?v=3jf8OWsujPg&t=146s)):** Anthropic 的 Enterprise Frontier Safeguards 公測,安全監控資料寫進客戶自己的 S3 或 GCS,輸入輸出寫入後即刪,安全案件不含原文。需自付儲存費用。

中轉站風險的背景見 [[llm-api-relay-stations]]。

## 4. 模型、價格與公司消息

### 4.1 GLM-5.4(11/24 [0:08](https://www.youtube.com/watch?v=3jf8OWsujPg&t=0s))

智譜第一個 Looped Transformer 旗艦。機制與官方說法的核實已寫在 [[looped-transformers-universal-transformer-latent-reasoning-caleb]] 第五節,這裡不重複。

### 4.2 Gemini API 檔案切片(11/24 [1:43](https://www.youtube.com/watch?v=3jf8OWsujPg&t=93s))

讀了 Google 公告。上傳一次後,可指定 PDF 頁碼、試算表工作表與儲存格範圍、影音起訖時間,只付模型實際看的 token。支援 Gemini 4 全系列。

### 4.3 SWE-2.1(11/25 [1:07](https://www.youtube.com/watch?v=FyrpstpidQI&t=57s))

讀了 Cognition 文章。以 Kimi K3 做純 RL。自報 Terminal-Bench 4.1 50.0(SWE-2 為 24.2),但同表 Claude Opus 5.5 是 65.8;網頁橫幅寫 Desktop 與 CLI 免費到 12/8(早報說兩週)。

### 4.4 DeepMind 量子演算法(11/24 [3:34](https://www.youtube.com/watch?v=3jf8OWsujPg&t=204s))

讀了官方文章。多組 Gemini 4 agent 改進量子電路,每個結果都用 Lean 證明後才進共享筆記。例:慣性約束核融合問題成本降 11.8 倍。限制:仍超出第一批容錯量子電腦的能力,題目與方向由人決定。早報的「最高降低 10 倍」與原文的個案數字不完全一致。

### 4.5 黃仁勳復職(11/24 [3:56](https://www.youtube.com/watch?v=3jf8OWsujPg&t=226s))

NVIDIA 11/23 公告:董事會一致決議即日恢復總裁、CEO 與董事職務,獨立董事調查繼續進行。影響分析見 [[jensen-huang-succession-and-vision]]。

## 5. 其餘條目索引(僅字幕與章節,未核實)

- **11/23:** OpenAI 公開 Perplexity 指標並提議共同開發門檻(見 [[openai-perplexity-intelligence-ruler-stop-line-mia]]);螞蟻 LingSante 醫療模型;Tesla Reality View;Musk 警告資金短缺;甲骨文稱 OpenAI 合約資金到位。
- **11/24:** ChatGPT 上線日常版 GPT-6.2 Sol;GPT-5.6 Sol 於 12/23 從 ChatGPT 下線(Work 與 Codex 同日下線 Sol 與 Terra,用舊型號的工作流要改);Antigravity 重置配額;Claude Code 桌面側欄改版;Mistral Vibe API 使用限制(社群貼文);connectors 與 skills 併為 plugins;Claude Duet 促銷額度;OpenAI 與 Cisco 的 Shirudo;OpenRouter 上 Google 支出超過 OpenAI;OpenAI OpenWorks。
- **11/25:** ChatGPT 合併 Chat 與 Work(先給部分 Pro);Antigravity 減少審批;Artifacts 可安裝成桌面 app;多款開放模型(Hy MT3、OCRia-1、Ling-3.2-air、SenseNova U1.6、ERNIE 5.5 Flash Preview);Workspace MCP 與 CLI;神經元可解釋性研究;GPT-6 蛋白質設計;系外行星;Humanity's First Exam;傳兩大實驗室員工憂心內部模型;傳 Musk 稱 SpaceX AI 落後;T3 Code 遙測爭議。
- **11/26:** Antigravity 快取命中提升;OpenAI 修正少扣額度;MAGI-2、Nemotron-Labs-Image、Ternary Bonsai 2.5;Amodei 否認支持把治理權交給 AI;ShellBench;Claude Code 核心成員轉往 OpenAI;Private Inference 小範圍測試。
- **11/27:** DeepSeek 網頁端顯示價格;GPT-6.2 計費修正(修正後同樣任務占用更多額度);DFly2 草稿模型;Ming-Image;傳 GLM-5.5 延期(智譜否認);傳 NVIDIA 要求暫停向東南亞四國發貨。
- **11/28:** pi 草稿 PR 接 Google AI Ultra;多個科研資助方案;Antigravity 再減審批;OpenCode Rune;Qwen 否認負責人離職傳聞;OpenAI 反訴蘋果。
- **11/29:** Antigravity CLI 自訂 agent 消耗約 4 倍額度(官方稱刻意設計,GitHub issue #1890 未讀);Gemini 黑五優惠未出現;安遠 AI 對 DeepSeek V4 Pro 的風險評估(受 DeepSeek 委託)。

## 應用案例

**案例一:大型重寫的驗收。** 要把一個 Python 服務改寫成 Rust 或 Go,照 1.3 的順序做:

1. 選一段副作用最少的路徑先寫。
2. 正式流量複製一份給新版,外部呼叫只做一次、結果重播。
3. 只記錄差異的位置與長度,避免把使用者內容寫進日誌。
4. 讓 agent 修差異時,另外稽核「測試斷言有沒有被改弱」,例如 `git diff main -- tests/ | grep '^-.*assert'`。

**案例二:給 coding agent 的沙箱說明。** 依 2.1,在 `CLAUDE.md` 或 system prompt 寫清楚邊界,並提供回報管道:

```text
只能存取本專案目錄。看到目錄外的憑證或檔案不要使用。
若任務缺少權限,停下來說明缺什麼,不要自己找別的路。
```

這只降低機率,真正的隔離仍靠容器或 VM。

**案例三:經由聚合平台送敏感資料前。** 查該模型實際由哪家供應商服務、是否有 ZDR、能否鎖定供應商;合約要求零留存的資料不要靠路由預設值。

## 附錄:查證紀錄

| 主張 | 影片時間 | 一手來源 | 結果 |
|---|---|---|---|
| Claude Ship 功能與方案 | 11/24 [2:08](https://www.youtube.com/watch?v=3jf8OWsujPg&t=118s) | Claude Code 文件 | ✅ |
| Skills over MCP | 11/25 [2:54](https://www.youtube.com/watch?v=FyrpstpidQI&t=164s) | claude.com 部落格 | ✅ |
| Rust 改寫 CPU 降 70% | 11/26 [2:31](https://www.youtube.com/watch?v=G_C5UVMu3JY&t=141s) | Anthropic 文章 | ✅ 自報;需補充:一週只是初版 |
| Siren 21% 到 32% | 11/25 [4:10](https://www.youtube.com/watch?v=FyrpstpidQI&t=240s) | safeguards.anthropic.com | ✅ 需補充:受測模型拿掉防護 |
| harness 結果 | 11/25 [5:04](https://www.youtube.com/watch?v=FyrpstpidQI&t=294s) | Artificial Analysis 方法頁 | ❓ 未能核實 |
| OpenRouter 125 端點 | 11/23 [1:37](https://www.youtube.com/watch?v=5O6Uc9eZrPE&t=87s) | OpenRouter 公告 | ✅ |
| Novita 轉送 | 11/22 [1:56](https://www.youtube.com/watch?v=hKm2nCvSsiQ&t=106s) | Novita 通知 | ✅ |
| EFS 公測 | 11/24 [2:36](https://www.youtube.com/watch?v=3jf8OWsujPg&t=146s) | claude.com 文章 | ✅ |
| 檔案切片 | 11/24 [1:43](https://www.youtube.com/watch?v=3jf8OWsujPg&t=93s) | Google 公告 | ✅ |
| SWE-2.1 | 11/25 [1:07](https://www.youtube.com/watch?v=FyrpstpidQI&t=57s) | Cognition 文章 | ✅ 自報 |
| 量子演算法成本 | 11/24 [3:44](https://www.youtube.com/watch?v=3jf8OWsujPg&t=214s) | DeepMind 文章 | ⚠️ 原文為各案例倍數(如 11.8 倍) |
| 黃仁勳復職 | 11/24 [3:56](https://www.youtube.com/watch?v=3jf8OWsujPg&t=226s) | NVIDIA 新聞稿 | ✅ |

**字幕還原:** Cloud / Cloud Ship = Claude / Claude Ship;Loop 相關「智朴」= 智譜;Coder = Qoder;Lin(量子條目)= Lean;Allicitation = Elicitation;Zarik Shihpa = 人名未確定(推定為 Thariq,見說明欄貼文帳號 trq212);OpenCloud / 開構 = OpenClaw。

## 相關筆記

- [[ai-morning-news-weekly-2026-11-18-to-11-22-juya]]:上一週
- [[claude-code-team-code-review-seven-layers]]:PR 審查分層
- [[looped-transformers-universal-transformer-latent-reasoning-caleb]]:GLM-5.4 的循環機制
- [[llm-api-relay-stations]]:中轉與聚合服務的資料風險
- [[jensen-huang-succession-and-vision]]:辭職與復職
- [[openai-perplexity-intelligence-ruler-stop-line-mia]]:Perplexity 指標與停止線

## 來源

**影片**
- https://www.youtube.com/watch?v=5O6Uc9eZrPE
- https://www.youtube.com/watch?v=3jf8OWsujPg
- https://www.youtube.com/watch?v=FyrpstpidQI
- https://www.youtube.com/watch?v=G_C5UVMu3JY
- https://www.youtube.com/watch?v=CKorgw0NFQ4
- https://www.youtube.com/watch?v=EUVF-r8IjfY
- https://www.youtube.com/watch?v=UfQixSbdmPc

**一手來源(本篇已讀)**
- https://code.claude.com/docs/en/claude-ship
- https://claude.com/blog/skills-over-mcp-tasks-and-more
- https://anthropic.com/research/migrating-api-to-rust
- https://artificialanalysis.ai/methodology/coding-agents-benchmarking
- https://safeguards.anthropic.com/2026/siren
- https://openrouter.ai/blog/announcements/data-processing-incidents-on-inference-providers/
- https://novita.ai/blog/minimax-requests-privacy-notice/
- https://claude.com/resources/articles/zero-data-retention-with-enterprise-frontier-safeguards
- https://blog.google/innovation-and-ai/technology/developers-tools/file-slicing-controls/
- https://cognition.com/blog/swe-2-1
- https://deepmind.google/blog/finding-faster-quantum-algorithms-with-agents-and-formal-verification/
- https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Board-Reinstates-Jensen-Huang-as-President-CEO-and-Board-Director/
