# AI 早報週報(2026-11-18 至 11-22):GPT-6.2、Gemini 4 Neon、披露期限縮短、黎曼猜想的機器驗證(橘鸦 Juya + 一手來源核實)

**主題分類:** AI 產業週報,模型發布、agent 工具、安全與治理
**來源頻道:** 橘鸦 Juya(`@imjuya`,每日「AI 早報」短影片),併整 5 支:

| 日期 | 影片 | 片長 |
|---|---|---|
| 11/18 | `yFGyelcqMr4` | 6 分 15 秒 |
| 11/19 | `bst5RVlKNFY` | 5 分 56 秒 |
| 11/20 | `qBG86MsdfE8` | 4 分 37 秒 |
| 11/21 | `3lQWDMhXPlg` | 5 分 13 秒 |
| 11/22 | `hKm2nCvSsiQ` | 2 分 36 秒 |

**整理日期:** 2026-12-23
**取得方式:** YouTube 簡中字幕(帶時間,自動字幕性質,專有名詞錯字多),用說明欄的章節與一手連結校正。沒有看畫面。
**立場:** 說明欄沒有看到業配或聯盟連結。引用的性能數字多為**廠商自報**。
**銜接:** 上一篇是 [[ai-morning-news-weekly-2026-11-12-to-11-17-juya]],下一篇是 [[ai-morning-news-weekly-2026-11-23-to-11-29-juya]]。

## 重點整理

- **GPT-6.2 Astra / Sol:** API 每百萬 token,Astra 輸入 8、輸出 40 美元;Sol 輸入 2、輸出 10 美元。上線首日出現差評潮,OpenAI 回應「還不夠順手」。
- **Gemini 4 Neon:** 每百萬 token 輸入 3、輸出 15 美元,1M 上下文,四個思考檔;Google 稱預設檔單任務成本比 Carbon 低 32%。
- **漏洞披露期限縮短:** Anthropic 對 2027-01-01 起回報的高危與嚴重漏洞,由 90 天改 30 天,其他由 90 天改 45 天。
- **黎曼猜想:** Alpöge 發布 1,700 萬行 Lean 證明,Lean FRO 與 Mathlib Initiative 聲明陳述與證明都正確;數學社群仍需消化其中想法。
- **工具鏈:** Claude Code 實驗性 Code Mode、Gemini API 工具按需載入、DeepSeek 模型觸發的搜尋不再另外收費。

```mermaid
flowchart LR
    A["模型發布<br/>GPT-6.2、Neon"] --> B["agent 成本結構<br/>快取、按需載入、免搜尋費"]
    A --> C["安全壓力<br/>蒸餾防護、30 天披露"]
    B --> D["harness 層功能<br/>Code Mode、Tool Retrieval"]
    E["AI 做研究<br/>黎曼猜想 Lean 證明"] --> C
```

## 1. 模型發布

### 1.1 GPT-6.2 Astra 與 Sol(11/18 [0:08](https://www.youtube.com/watch?v=yFGyelcqMr4&t=0s))

讀了 OpenAI 發布文。

| 型號 | 輸入 | 快取輸入 | 輸出(每百萬 token,美元) |
|---|---|---|---|
| Astra | 8 | 0.40 | 40 |
| Sol | 2 | 0.10 | 10 |

- Astra 的輸入與輸出單價比 GPT-6 Astra 低 20%,快取輸入低 60%。
- OpenAI 稱 Sol 在 FrontierCode 2.0(max 檔)距 Astra 0.5 分以內、成本約五分之一。
- 兩者在 ChatGPT、Codex、API 上線;高風險資安請求有更嚴的攔截,部分正當測試也可能被擋。
- 上線後的體感爭議與 system card 迴歸見 [[gpt-6-2-astra-sol-reliability-regression-theo-system-card-why-qq]]。早報另記:OpenAI 員工稱評測博主拿到的版本是上線前一週的,之後 3 到 4 天改動很多(11/19 [4:50](https://www.youtube.com/watch?v=bst5RVlKNFY&t=280s),來自 X 貼文,未讀)。

### 1.2 Gemini 4 Neon(11/19 [0:08](https://www.youtube.com/watch?v=bst5RVlKNFY&t=0s))

讀了 Google 公告(11/18 發布,11/23 更新)。

- 定價 3 / 15 美元(每百萬輸入 / 輸出),快取輸入 0.15 美元,1M 上下文。
- 思考檔四級,預設 high,最高 xhigh。
- 自報:high 檔單任務成本比 Carbon 低 32%;Artificial Analysis Intelligence Index xhigh 61(第 3);Coding Agent Index 58.6(第 1);Terminal-Bench 4.1 65.2%。
- 上線於 AI Studio 付費層、Android Studio、Antigravity(AI Pro / Ultra)、Gemini app(Pro / Ultra)。
- harness 與跑分的關係見 [[gemini-4-neon-harness-swe-sweep-12-8-vs-39-why-qq]]。

### 1.3 其他開放權重(僅早報所述,未核實)

Inkling 2 Mini(總參數 26.4B、啟用 3.4B,11/21 [0:25](https://www.youtube.com/watch?v=3lQWDMhXPlg&t=15s))、騰訊 Hy4(770B / 啟用 49B,[1:09](https://www.youtube.com/watch?v=3lQWDMhXPlg&t=59s))。Looped Transformer 的原理見 [[looped-transformers-universal-transformer-latent-reasoning-caleb]]。

## 2. agent 工具鏈

### 2.1 Claude Code 的 Code Mode(11/18 [2:29](https://www.youtube.com/watch?v=yFGyelcqMr4&t=139s))

讀了官方文件。Claude 改成寫一段 JavaScript 一次串多個工具呼叫,由 Claude Code 執行。

- 實驗功能、預設關閉,用環境變數開啟:

```bash
CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1 claude
```

- 需 2.1.323 以上(雲端供應商需 2.1.331),模型限 Opus 5.5、Sonnet 5.5、Haiku 5.5、Fable 5.2 或更新。
- 權限注意:auto 模式的分類器審**整段程式**而不是逐次工具呼叫,也看不到執行時才算出的值;沙箱只管 shell 指令,JavaScript 本身與檔案、網路、MCP 呼叫在沙箱外。
- 開啟後的 session 只能在開啟狀態下 resume。
- 專案層的設定檔無法開啟它(clone 來的 repo 不能替你打開)。

### 2.2 Gemini API 工具按需載入(11/20 [0:58](https://www.youtube.com/watch?v=qBG86MsdfE8&t=48s))

讀了 Google 公告。加一個 `tool_search` 工具、把其餘工具標 `defer_loading: true`,模型先只看到名稱與描述,要用時才載入參數 schema,且延後的 schema 不在 prompt 前綴裡,前綴快取仍有效。預覽版,限 Interactions API、Gemini 3.6 以上。**公告沒有給任何節省數字。**

### 2.3 DeepSeek 搜尋計費(11/19 [0:54](https://www.youtube.com/watch?v=bst5RVlKNFY&t=44s))

讀了官方搜尋指南:模型觸發的服務端搜尋與抓取只收 token 費;客戶端直接呼叫搜尋或抓取 API 仍按每 1,000 次成功請求 5 元。用 Codex 的 Alpha Search 或 DeepSeek Harness 的「DeepSeek Search API」供應商屬後者。

### 2.4 Codex 沙箱(11/19 [3:03](https://www.youtube.com/watch?v=bst5RVlKNFY&t=173s))

讀了 OpenAI 技術文。macOS 用 Seatbelt,Linux 用 bubblewrap 加 seccomp,Windows 改用微軟的 MXC;內建 `:workspace` 設定預設斷網。文中列出的限制值得記住:

- 預設可讀範圍很寬,機器上別處的敏感檔案可能讀得到。
- 被改過的套件(例如 `node_modules` 裡的 formatter)之後可能在沙箱外執行。
- stdio MCP server 的啟動指令**預設不在沙箱內**。

## 3. 安全與治理

### 3.1 漏洞披露期限(11/18 [5:07](https://www.youtube.com/watch?v=yFGyelcqMr4&t=297s))

讀了 Anthropic 公告,早報說法一致:2027-01-01 起新回報者,高危與嚴重 90 天改 30 天,其他改 45 天;維護者無回應 15 天就升級給協調者;修補後 30 天公開完整細節。理由是 AI 找洞與撞洞的速度變快。正在被利用的漏洞仍是 7 天;難部署的軟體或要改規格的缺陷可另議。

### 3.2 推理內容蒸餾防護(11/21 [3:29](https://www.youtube.com/watch?v=3lQWDMhXPlg&t=199s))

讀了 OpenAI 文章。自家紅隊的攻擊成功率(GPT-6 Astra 原防護對 GPT-6.2 Astra 新防護):跨請求 54.0% 降到 0.2%,同一請求 22.9% 降到 0.9%。早報只提前者。做法包括對抗訓練、輸入輸出分類器、把推理綁在原對話(改寫前文就丟棄後面的推理)、跨帳號與模型家族限制讀取。

### 3.3 同週其他

Center for AI Safety 聯署批評 Anthropic(11/19 [3:30](https://www.youtube.com/watch?v=bst5RVlKNFY&t=200s));美國白宮傳出考慮要求企業揭露使用中國 AI 模型(11/19 [4:36](https://www.youtube.com/watch?v=bst5RVlKNFY&t=266s));台積電傳暫停中國客戶先進製程訂單(11/22 [2:06](https://www.youtube.com/watch?v=hKm2nCvSsiQ&t=116s))。以上皆**未核實**。Megaspeed 與出口管制整理見 [[jensen-huang-senate-hearing-megaspeed-chip-smuggling-four-stations-whyqq-agent-alchemist]]。

## 4. 黎曼猜想:一週內從聲稱到機器驗證

- 11/21 [0:08](https://www.youtube.com/watch?v=3lQWDMhXPlg&t=0s):Alpöge 稱與 Claude 合作得到證明,當時尚無獨立驗證。
- 11/22 [1:39](https://www.youtube.com/watch?v=hKm2nCvSsiQ&t=89s):Lean FRO 與 Mathlib Initiative 發聯合聲明。我讀了聲明:陳述用的是 Mathlib 既有的 `RiemannHypothesis` 定義,1,700 萬行證明用多個檢查器(含 Lean kernel)在惰性匯出檔上驗過。聲明同時說明,理解證明裡的新想法仍是數學社群的工作。

完整整理見 [[riemann-hypothesis-alpoge-claude-lean-proof-agent-alchemist-why-qq]]。

## 5. 其餘條目索引(僅字幕與章節,未核實)

- **11/18:** 微軟 Ignite 七款 MAI 模型;Gemini Tasks 六國免費;Kling Image 4.0;SenseNova-Loop-9B;AI Studio 自訂網域;DeepMind 機器人插件;Claude Platform 關聯計費;Devin Bots;Perplexity Orchestrator API;ChatGPT for Sales;Isomorphic Labs 募 50 億美元;NVIDIA 成立出口管制委員會;黃仁勳稱願回任;微軟透明度倡議。
- **11/19:** Genie 4;Perplexity Context API;ChatGPT Live Dictation 與會計插件;Stitch Loop;Hy4 flash 權重;OpenAI 晶片設計進展;Arena Agent Index;微信小微日活 3,000 萬;NVIDIA 驅動寫盤;Nginx 修 10 個漏洞(其中兩個可遠端執行程式碼,有用 nginx 的人應查官方公告)。
- **11/20:** ChatGPT dots 開放 Business Standard;ChatGPT 健康功能;Antigravity SSH;Mac 版 Gemini computer use;GPT-Live-1.1;Cloudflare Clairic;Ideogram 4.6;OpenAI 研究加速(見 [[ai-morning-news-weekly-2026-12-15-to-12-19-juya]] 4.5 節);Anthropic 上市首日漲 17%(見 [[anthropic-ipo-compute-bill-vs-growth-424b4-agent-alchemist]]);DeepSeek 融資(據報);OpenCode 自有 GPU。
- **11/21:** Antigravity 擴快取;ChatGPT Space 給 Plus;WeMM-Video;Codex WebSocket 上限 128 MB;GPT-6.2 跨輪推理複用;OpenAI 用數千 agent 做 CRISPR 分析;MedChemBench;美眾院報告稱 Cursor 考慮停用中國模型;Isomorphic 與默沙東合作。
- **11/22:** Antigravity 重置配額、`/btw` 可開支線;傳 Cursor 更名 Grok Build;OpenCode 降價 60%;Novita 坦承 5/28 至 11/11 部分 MiniMax 請求被轉送 MiniMax 官方 API(見下篇第 3 節);騰訊下一代 Hy 路線圖。

## 應用案例

**案例一:agent 工具多到塞爆 context。** 手上有 50 個以上 MCP 工具時,用 2.2 的延後載入。先記錄一週內實際被叫到的工具,常用的幾個不延後,其餘延後;前後比較輸入 token 與任務成功率,公告沒給數字,只能自己量。

**案例二:在自己的 repo 試 Code Mode。** 挑一個「跨 30 個檔案改同一個參數」的任務,分別在開與關的情況跑一次,比較耗時與 token。因為分類器審的是整段程式,`git push` 之類要靠 `ask` 規則或 hook 另外攔:

```json
{ "permissions": { "ask": ["Bash(git push *)"] } }
```

**案例三:維護開源專案的人。** 2027 年起收到 AI 工具找到的高危回報,窗口只有 30 天。現在就把 `SECURITY.md`、回報信箱的值班人、修補與發版流程準備好。

## 附錄:查證紀錄

| 主張 | 影片時間 | 一手來源 | 結果 |
|---|---|---|---|
| GPT-6.2 價格與 Sol 成本比 | 11/18 [0:08](https://www.youtube.com/watch?v=yFGyelcqMr4&t=0s) | OpenAI 發布文 | ✅ 自報 |
| Neon 價格、成本低 32% | 11/19 [0:20](https://www.youtube.com/watch?v=bst5RVlKNFY&t=10s) | Google 公告 | ✅ 自報 |
| Code Mode | 11/18 [2:29](https://www.youtube.com/watch?v=yFGyelcqMr4&t=139s) | Claude Code 文件 | ✅ |
| Tool Retrieval | 11/20 [0:58](https://www.youtube.com/watch?v=qBG86MsdfE8&t=48s) | Google 公告 | ✅ 無量化數字 |
| DeepSeek 搜尋計費 | 11/19 [0:54](https://www.youtube.com/watch?v=bst5RVlKNFY&t=44s) | 官方指南 | ✅ |
| Codex 沙箱 | 11/19 [3:03](https://www.youtube.com/watch?v=bst5RVlKNFY&t=173s) | OpenAI 文章 | ✅ |
| 披露期限 30 / 45 天 | 11/18 [5:07](https://www.youtube.com/watch?v=yFGyelcqMr4&t=297s) | Anthropic 公告 | ✅ |
| 竊取推理成功率 54% 到 0.2% | 11/21 [3:41](https://www.youtube.com/watch?v=3lQWDMhXPlg&t=211s) | OpenAI 文章 | ✅ 自報,僅「跨請求」那一項 |
| 黎曼猜想證明通過認證 | 11/22 [1:39](https://www.youtube.com/watch?v=hKm2nCvSsiQ&t=89s) | Lean 社群部落格 | ✅ 形式正確性 |

**字幕還原:** Soul / 骚 = Sol;Carbon、Hydrid = Carbon、Hydrogen;Clean AI = Kling AI;Cloud Devs = ClaudeDevs;Table = Tibo;Levend Alpage = Levent Alpöge;Code(黎曼條目)= Claude。

## 相關筆記

- [[ai-morning-news-weekly-2026-11-12-to-11-17-juya]]:上一週
- [[ai-morning-news-weekly-2026-11-23-to-11-29-juya]]:下一週
- [[gpt-6-2-astra-sol-reliability-regression-theo-system-card-why-qq]]:GPT-6.2 的迴歸爭議
- [[gemini-4-neon-harness-swe-sweep-12-8-vs-39-why-qq]]:Neon 與 harness
- [[riemann-hypothesis-alpoge-claude-lean-proof-agent-alchemist-why-qq]]:黎曼猜想全貌
- [[looped-transformers-universal-transformer-latent-reasoning-caleb]]:Inkling、GLM 的循環架構

## 來源

**影片**
- https://www.youtube.com/watch?v=yFGyelcqMr4
- https://www.youtube.com/watch?v=bst5RVlKNFY
- https://www.youtube.com/watch?v=qBG86MsdfE8
- https://www.youtube.com/watch?v=3lQWDMhXPlg
- https://www.youtube.com/watch?v=hKm2nCvSsiQ

**一手來源(本篇已讀)**
- https://openai.com/index/introducing-gpt-6-2-astra-sol/
- https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/
- https://code.claude.com/docs/en/code-mode
- https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-tool-retrieval/
- https://api-docs.deepseek.com/zh-cn/guides/search/
- https://openai.com/index/inside-the-codex-sandbox/
- https://www.anthropic.com/research/coordinated-vulnerability-disclosure-timelines
- https://openai.com/index/combatting-adversarial-distillation/
- https://leanprover-community.github.io/blog/posts/riemann-hypothesis/
