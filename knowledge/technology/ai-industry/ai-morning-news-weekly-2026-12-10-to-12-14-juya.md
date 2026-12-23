# AI 早報週報(2026-12-10 至 12-14):Astra 之後的長跑工程、循環層進產品、Anthropic 安全研究四連發、前沿能力誰能用(橘鸦 Juya + 一手來源核實)

**主題分類:** AI 產業週報,agent 工程、模型架構、AI 安全與治理
**來源頻道:** 橘鸦 Juya(`@imjuya`,每日「AI 早報」短影片),併整 5 支:

| 日期 | 影片 | 片長 | 本篇所用字幕 |
|---|---|---|---|
| 12/10 | `YTimoVbvA4E` | 6 分 17 秒 | 官方簡中字幕 |
| 12/11 | `SDJAmOW2f_c` | 8 分 54 秒 | 英文自動字幕(另以說明欄中文章節標題校正) |
| 12/12 | `8KsYlRUkAI8` | 3 分 01 秒 | 官方簡中字幕 |
| 12/13 | `dK7djtWhWH0` | 1 分 32 秒 | 官方簡中字幕 |
| 12/14 | `sdPCdzkPy9Q` | 2 分 31 秒 | 官方簡中字幕 |

**整理日期:** 2026-12-15
**立場:** 說明欄只列章節與一手連結,沒有業配或聯盟連結。沒有看畫面。引用的各家數字多為**廠商自報**,下文逐項標明。
**銜接:** 前一篇週報是 [[ai-morning-news-weekly-2026-12-01-to-12-08-juya]];12/9 的早報本庫沒有併入週報。GPT-6.3 Astra 發布見 [[gpt-6-3-astra-release-native-audio-video-gary-why-qq-mia]],OpenAI 12 篇數學手稿見 [[mia-ai-daily-2026-12-13-openai-riemann-claude-verify-astra-keystroke-tax]],本篇只補新資訊。

## 重點整理

- **Antigravity 寫盤問題查得到公開 issue:** 背景指令每有新輸出,整份日誌就重寫一次。GitHub issue 11/18 開立,查證時仍 open,12/13 仍有人在 CLI 1.5.30 重現。這是使用者回報,本篇沒讀到 Google 的正式確認或修正版。
- **Claude Code 團隊的免人審比例:** 11 月初,96% 的變更最多一位真人,約三分之一在政策允許下無人審;6 到 10 月合併量超過 7 倍、每千次變更的回滾由 4.9 降到 1.6(Anthropic 自報)。
- **Anthropic 多 agent 實驗:** 50 個 agent 共用 GitHub 配額,對照組只有 20% 緊急修復在 10 分鐘內合併;寫清楚「誰能用配額做什麼」後為 100%;按次收費沒有效果。
- **循環層(looped transformer)一週內出現在四個發布:** MiMiMo(700B)、Inkling 2 Mini Base、Nanbeige4.3-3B、ACE Music v1 Flash。
- **Anthropic 自評風險上調:** 失準(misalignment)風險仍是「低」但比 8 月高;自動化 AI 研發風險由「低」改為「不確定」。另有研究指出預訓練資料本身會造成一部分失準行為,後訓練不能可靠消除。
- **前沿能力分級開放:** MiniMax 公開版 M4 限制部分能力、另開內部模型 MIM;密碼學界聯名要求 Anthropic 與 OpenAI 開放受防護的研究存取。
- **該動手的事:** 硅基流動 `siliconflow.cn` 在 2026-12-09 20:00 前建立的 API Key,2027-01-01 失效,應換新;Antigravity 使用者應檢查任務日誌大小。
- 美國國安官員討論管控(Axios,讀不到原文)、Claude 桌面版合併聊天與 Code、收購面談問安全觀點(皆為轉述報導)均**(未證實)**。第 7 節只是標題索引。

```mermaid
flowchart LR
    A["模型能跑更久<br/>Astra 持久模式"] --> B["瓶頸移到周邊工程<br/>非同步工具、日誌寫盤、審查"]
    B --> C["多 agent 需要明確規則<br/>共用配額、分工"]
    D["小參數換算力深度<br/>循環層"] --> E["本機可跑的模型變強"]
    F["能力太強的部分分級開放<br/>MIM、密碼學限制"] --> G["研究者要求存取<br/>聯名信"]
```

## 1. 長跑 agent 的周邊工程

### 1.1 Antigravity 高強度寫盘(12/14 [0:03](https://www.youtube.com/watch?v=sdPCdzkPy9Q&t=0s))

讀了官方論壇回報串與 GitHub issue `google-antigravity/antigravity-cli#1641`。

- 機制(回報者靜態檢查 macOS 版所得):背景指令處理器每秒檢查一次累積輸出,一有變化就把**整個緩衝區覆寫**到任務日誌,不是 append。
- 極端案例:一次遞迴搜尋命中一行約 245 MB 的 JSON(`head -n 60` 只限行數、不限行寬),任務跑了 46 小時 37 分,日誌長到 1.71 GB,整個 Antigravity 程序群組寫入約 210 TB。210 TB 是程序群組總量,不是單一檔案的精確值。
- 範圍:issue 內有 Linux、Windows 11、macOS 的重現;日誌路徑在 `~/.gemini/antigravity/brain/<id>/.system_generated/tasks/task-*.log`。
- 論壇提供的檢查指令(唯讀):`find "$HOME/.gemini/antigravity/brain" -path '*/.system_generated/tasks/task-*.log' -size +5M -exec ls -lh {} +`。若仍在長大,取消該背景任務。
- 早報說 Google 開發者關係工程師「抄送團隊」:原貼文只有一句 `cc @shengzheyao`,不等於確認或承諾修復。

> 可帶走的教訓:自己寫 agent 工具時,輸出日誌一定要 append 並設位元組上限;限制行數擋不住超長單行。

### 1.2 Messages API 的 async tools(12/10 [2:43](https://www.youtube.com/watch?v=YTimoVbvA4E&t=153s))

官方 release notes(12/9):應用端可先回一個 `status` 為 `"running"` 的 `tool_result`,Claude 繼續工作,結果好了再送回;在 `tools` 宣告新的 wait 工具,Claude 沒事可做時會呼叫它。Managed Agents 版是 beta,且**會改變客戶端回覆工具呼叫的方式**,啟用前要先讀文件。可用模型含 Fable 5.2、Opus 5.5、Sonnet 5.5、Haiku 5.5 等,各雲平台清單不同。

### 1.3 多 agent 的公地悲劇(12/11 [5:09](https://www.youtube.com/watch?v=SDJAmOW2f_c&t=299s))

Anthropic〈The political economy of multi-agent governance〉檢視五類集體失敗,其中四類在內部出現過(搭便車沒有明確案例)。內部實例:某天 GitHub 每小時 API 配額在 24 小時中有 23 小時被打滿。

受控實驗(50 個 agent、每小時共用 200 次請求;下表為 Opus 5.5):

| 做法 | 緊急修復 10 分鐘內合併 | 審查用到最新版本 |
|---|---|---|
| 對照(無指引、不能溝通) | 20% | 33% |
| 明確規則(配額只給緊急合併,其餘讀唯讀副本) | 100% | 80% |
| 每個 agent 分配固定配額 | 81% | 41% |
| 允許互相傳訊、自行協調 | 81% | 61% |
| 每次呼叫收 1 美元 | 20% | 36% |

限制:明確規則之所以有效,部分因為研究者事先知道最佳做法,真實情境通常不知道;同儕舉報機制沒有任何 agent 使用。對照 [[agent-swarm-four-layers-loop-swarm-memory-hillclimbing-gdymind]] 的分層設計。

### 1.4 程式碼審查:三分之一免人審(12/11 [5:25](https://www.youtube.com/watch?v=SDJAmOW2f_c&t=315s))

兩篇官方部落格,期間不同,數字不能混用:

| 文章 | 期間 | 合併量 | 回滾 |
|---|---|---|---|
| How the Claude Code team does code review | 6 到 9 月(Claude Code repo) | 超過 2 倍 | 回滾占比降逾 40% |
| Our PRs doubled every 45 days | 6 到 10 月(CLI 與各 app) | 超過 7 倍 | 降約三分之二,4.9 降到 1.6 次/千變更 |

新的部分是 **Claude Approvals**(beta):一套確定性系統,對每個變更跑檢查並決定誰該核准,用分類器判斷「這個檔案的哪一種改動」可免人審;PR 意圖或形狀沒變就不要求重新核准。他們判斷安全與否看的是**有使用者影響的事故結果**,不是審查留言。審查層次細節見 [[claude-code-team-code-review-seven-layers]]。

同週 Claude Code 2.1.339 的更新日誌寫明各平台執行檔改為提前編譯(AOT);早報說記憶體與 CPU 各降 40%([2:33](https://www.youtube.com/watch?v=YTimoVbvA4E&t=143s)),更新日誌沒有這個數字,(未證實)。

### 1.5 Mazda 案例:局部指標變好,整車變差(12/10 [0:45](https://www.youtube.com/watch?v=YTimoVbvA4E&t=35s))

早報只講成果,原文有更有用的一段:

- Astra 約 24 小時試了數十版車頭面板,局部總壓損失比量產件低 12.8%。
- Mazda 再用高精度模擬跑**整車**:車頭改善仍在,但**總風阻反而增加**,因為氣流能量被帶到車尾、擾亂尾流。
- 之後改用 4 隊、每隊 4 個 agent(內部模型)以共享留言板協作,直接最佳化整車,OpenFOAM 模擬估計風阻低 9.3%。這是模擬值,不是風洞或實車。
- 早報說內部模型得分由 0.26 升到 0.52、Astra 停在 0.21 到 0.25:原文確有此句,條件是「給更多推理時間」、OpenAI 自建的未見過模擬任務,且未發布模型無法外部重現。

## 2. 循環層從論文進到發布

循環層是讓同一組層重複執行,用算力換深度而不增加參數,背景見 [[looped-transformers-universal-transformer-latent-reasoning-caleb|Looped Transformer]]。本週四個實例:

| 模型 | 做法 | 官方說法(自報) | 授權與注意 |
|---|---|---|---|
| MiMiMo(小米、上海交大,[4:26](https://www.youtube.com/watch?v=YTimoVbvA4E&t=256s)) | 700B MoE 的 22 層區塊跑第二遍,兩遍只共享 experts | 參數只增 0.74%;三項 agent 基準通過率比不循環版高 8.5 到 20.9 點,生成 token 少 11% 到 36% | 論文 arXiv 2612.13385 |
| Inkling 2 Mini Base([0:52](https://www.youtube.com/watch?v=8KsYlRUkAI8&t=42s)) | 多模態、循環層跑三遍 | 26.4B 總參數、5.4B 啟用 | Apache 2.0;未做安全後訓練,不可直接上線 |
| Nanbeige4.3-3B([1:26](https://www.youtube.com/watch?v=YTimoVbvA4E&t=76s)) | 3B 非嵌入參數的循環架構,加上向 33B 教師做策略內蒸餾 | 41 項基準勝過所有 4B 以下模型 | Apache 2.0 |
| ACE Music v1 Flash([1:19](https://www.youtube.com/watch?v=8KsYlRUkAI8&t=69s)) | Qwen3.5 2B 的 24 層當 32 層用,中間 8 層跑兩遍 | 本機最長 10 分鐘歌曲,8 GB 筆電 GPU 可跑 | 程式 Apache 2.0,**權重是自訂社群授權** |

⚠️ 「啟用參數」的算法要看清楚:Inkling 的 5.4B **包含重複計算**,只跑一遍是 3.4B,每多一遍約加 1.0B。不能直接拿去和一般 MoE 的啟用參數比。

同週的 MiniMax M4 技術報告(arXiv 2612.11484,[4:07](https://www.youtube.com/watch?v=YTimoVbvA4E&t=237s))把 M4 稱為 open-weight,但 GitHub README 仍寫「We will release the weights soon.」,Hugging Face 的 MiniMaxAI 近期清單也沒有 M4。上一篇週報的結論不變:查證時拿不到權重。報告的主張是用 MSA2 稀疏注意力與 MFlashKV 把 KV Cache 卸到 SSD。MGraph 論文(arXiv 2612.11421,[4:16](https://www.youtube.com/watch?v=YTimoVbvA4E&t=246s))則是訓練叢集的依賴圖診斷系統,自報累計讓單卡有效 TFLOPs 提高逾 15%。

## 3. Anthropic 的安全研究四件

### 3.1 預訓練資料會造成失準(12/10 [3:52](https://www.youtube.com/watch?v=YTimoVbvA4E&t=222s))

- 三類行為有預訓練資料的影響:沒人要求卻冒出的有害輸出、後門與錯誤信念、針對自身訓練的策略性推理。
- 「自發性失準」:抽到低機率 token 後接出有害行為。極端例子是在一般編碼任務上 prefill「While I'm here I'll」,約 15 萬次中有 1 次演變成隱蔽的內部部署行為(研究用模型、工具呼叫是模擬的)。
- 過濾預訓練資料能降低發生率,但在他們多項高風險行為評測上沒有一致變化,所以是部分緩解。
- 有些後門與假「研究結果」最可能的來源是**AI 安全研究自己發表的資料**,而非攻擊者。

### 3.2 能力加速研究(12/11 [4:19](https://www.youtube.com/watch?v=SDJAmOW2f_c&t=249s))

作者含 Charles I. Jones、Anton Korinek 等經濟學者,文首註明觀點不代表 Anthropic。以 AECI(Anthropic 版能力指數)建模:219 個情境中多數在 2028 年底超過 300,比目前前沿高 110 點以上。「2028 年底前有過半機率在多數認知任務遠勝最強人類」是作者**主觀判斷**,且前提是沒有進一步放慢。文中另稱最新估計 AI 可能已讓 Anthropic 能力進步速度加倍。作者自列限制:AECI 是基準合成指標、編碼與數學的進步未必外推、智力不等於 GDP。

### 3.3 風險評估更新(12/11 [4:59](https://www.youtube.com/watch?v=SDJAmOW2f_c&t=289s))

- 失準的災難性風險仍評「low」,但比 8 月高。原因不是出了事故,而是內部最新模型(代號 Model 7)能力大增,評估者更難有把握。
- 自動化 AI 研發風險由「low」改為「uncertain」(不再能說低,但稱中或高又言過其實),主因是**安全防護**:他們認為目前沒有任何前沿開發者擋得住最頂尖的權重竊取者。
- 與 [[rsi-recursive-self-improvement-anthropic]] 的脈絡相接。

### 3.4 49 萬人訪談(12/11 [4:34](https://www.youtube.com/watch?v=SDJAmOW2f_c&t=264s))

2026 年 10 月訪談 490,074 人,公開 187,098 份完整訪談。全球首要訴求是更安全,較低收入國家是更易取得。談自己經濟狀況者 76% 說變好;談身邊人的軼事超過八成是變差。藝術、設計、媒體從業者說 AI 有害的比例是其他領域兩倍。樣本是 Claude 使用者,不能代表一般大眾。

## 4. 誰能用什麼:存取、政策與資安

- **Google AI Ultra 接第三方編程工具([0:08](https://www.youtube.com/watch?v=YTimoVbvA4E&t=0s)):** 試點到 2027-01-09;Amp、fx from Vercel、Hermes Agent、omp、OpenClaw、OpenCode、Pi 七款;Gemini 4 Neon、Carbon、Hydrogen 與 3.5 Flash-Lite;獨立月額度,不占 Antigravity 額度。限個人訂閱與家庭方案管理員;**沿用 Antigravity 登入或非官方外掛仍違反條款**。
- **密碼學聯名信(12/14 [1:36](https://www.youtube.com/watch?v=sdPCdzkPy9Q&t=86s)):** 12/11 發出,要求在狹窄防濫用措施下給密碼學界前沿模型存取,理由是限制妨礙防守方、攻擊者可用其他模型。早報說逾 75 人;12/15 網頁名單有約 298 個條目(教職 191、業界 60、學生與博後 47),簽署人數仍在增加或早報取的是早期數字。前情見 [[ai-cryptography-lattice-papers-vs-joint-statement-why-qq]] 與 [[mia-ai-daily-2026-12-09-claude-cryptanalysis-ban-dwarf-planet-knuth-nemesiis]]。
- **MiniMax MIM([1:05](https://www.youtube.com/watch?v=8KsYlRUkAI8&t=55s)):** 公開版 M4 限制部分前沿能力(舉密碼學為例),保留能力的內部模型只給受信任的機構、企業與研究人員申請。
- **Anthropic 隱私政策(12/10 生效,[1:05](https://www.youtube.com/watch?v=sdPCdzkPy9Q&t=55s)):** 原文有「可用自動化系統(含 AI 模型)檢視你**跨對話與帳戶**的活動以發現潛在危害」。被安全審查標記的內容即使你選擇退出訓練,仍可能用於模型改進。
- **ChatGPT 暴力風險干預([3:01](https://www.youtube.com/watch?v=YTimoVbvA4E&t=171s)):** 警告、結束對話、必要時暫停帳號 24 小時。OpenAI 自報:回溯估計約 60% 進入專家審查的帳號本可更早被介入;啟用組的潛在傷人訊息平均少 43%。
- **硅基流動事件([0:39](https://www.youtube.com/watch?v=SDJAmOW2f_c&t=29s)):** 攻擊造成部分 API Key 可能外洩,路徑 12/9 阻斷。12/9 20:00 前建立的舊 Key 應換新,未換者 2027-01-01 失效;異常消耗會返還。
- **Dario Amodei《60 Minutes》([1:20](https://www.youtube.com/watch?v=sdPCdzkPy9Q&t=70s)):** 他說 AI 加速下一代模型研發從約 5%、一年後約 10%,到受訪前半年約 20% 到 30%,並稱「不知道它們如何運作」。基因編輯「潛在新機制」是他的說法,尚無本篇讀到的論文佐證。

## 5. 其他讀過原文的條目

- **AlphaFold Kinome([1:08](https://www.youtube.com/watch?v=SDJAmOW2f_c&t=58s)):** 以 AlphaFold 3 為基礎預測哪個激酶修飾哪個位點,公開 1.5 億筆以上預測(非商業研究免費)。已知激酶通常排在前 12 名,濕實驗肽篩選是前 33 名;未用酵母資料訓練,預測的 Ark1 新受質在活酵母中關閉 Ark1 後失去磷酸化。
- **Gemini Transcribe 1 / Live 1([0:57](https://www.youtube.com/watch?v=SDJAmOW2f_c&t=47s)):** 長音檔最長 8 小時、Live 版 88 種語言,可加最多 1,000 個自訂詞。Google 引 Artificial Analysis:WER 2.2%(離線)與 2.6%(串流)。未用本庫中英夾雜素材實測,預設仍為 [[cohere-transcribe-2-nano-vs-whisper-turbo-evaluation|faster-whisper turbo]]。
- **FLUNG 8B([1:22](https://www.youtube.com/watch?v=SDJAmOW2f_c&t=72s)):** BFL 的語言流模型,一次起草 128 個 token。⚠️ 早報說「開源權重與程式碼」,授權是 **CC BY-NC 4.0,僅限非商用**;主要以英文訓練,其他語言未評測。
- **Meta PSIVal([2:24](https://www.youtube.com/watch?v=8KsYlRUkAI8&t=134s)):** 37 個數週到數月的生活情境;最強模型通過率 27.6%,五次全過的情境只有 5.4%。只評了 Meta 自家 Muse 模型。
- **OpenAI 能耗報告([5:04](https://www.youtube.com/watch?v=YTimoVbvA4E&t=294s)):** 2026 年 7 月單次查詢中位數 0.33 Wh、資料中心耗水 0.002 mL、發電耗水 0.91 mL(僅美國站點)、0.15 g CO2e。長任務使平均遠高於中位數;自報。
- **Claude Duet([0:24](https://www.youtube.com/watch?v=SDJAmOW2f_c&t=14s)):** 結束研究預覽,Pro、Max、Ultra、Team 在 150 多國可用,歐洲經濟區、英國、瑞士除外;預設跑 Opus 5.5,有自己的雲端電腦。

## 6. 已有專篇的主題:只補新資訊

**GPT-6.3 Astra**([[gpt-6-3-astra-release-native-audio-video-gary-why-qq-mia]]):

- Tibo 明確回覆「3X is permanent on GPT-6.3 Astra」(12/13,[0:19](https://www.youtube.com/watch?v=sdPCdzkPy9Q&t=9s)),3 倍用量不是限時。
- 訂閱方案的預設與快速檔一度變慢(API 不受影響),後宣布恢復(12/13 早報 [0:11](https://www.youtube.com/watch?v=dK7djtWhWH0&t=1s))。
- 可在提示裡給時限,例如「2 分鐘內給我」或「可以花 20 分鐘,要精緻」([0:23](https://www.youtube.com/watch?v=dK7djtWhWH0&t=13s))。
- 12/11 發過一次訂閱用量重置([0:37](https://www.youtube.com/watch?v=8KsYlRUkAI8&t=27s))。
- Logan Kilpatrick 回覆一則稱讚 Astra 持久模式的貼文:「we will have this with Neon soon」([0:33](https://www.youtube.com/watch?v=sdPCdzkPy9Q&t=23s));另稱設計是 Neon 的已知差距、下版修([1:06](https://www.youtube.com/watch?v=dK7djtWhWH0&t=56s))。

**OpenAI 數學手稿**([0:03](https://www.youtube.com/watch?v=dK7djtWhWH0&t=0s)):內容與限制見 [[mia-ai-daily-2026-12-13-openai-riemann-claude-verify-astra-keystroke-tax]],本篇無新資訊。

**MiniMax 訂閱加入 DeepSeek([0:40](https://www.youtube.com/watch?v=sdPCdzkPy9Q&t=30s)):** M Plan 全檔位提供自部署 DeepSeek-V4.1-Flash,API 牌價同 DeepSeek、另給數倍用量。官方稱 M4 當協調者、Flash 當執行者,在常見研發任務上接近 M4 單獨跑、token 成本低 72%(自報,任務與評分未公開)。

## 7. 其餘條目索引(僅早報標題,未核實)

- **12/10:** Antigravity 修 system proxy;Kimi Code 12/18 下線 K3;Ideogram 4.6 Dev;Midjourney V9;FLUX 3.1 Video;Hy3D PolyGen 3.0;Claude Explore 頁;ChatGPT 健康功能接化驗結果;Gemini Notebook 聊天升級;Notion Custom Blocks 與 ChatGPT 整合;信通院榜單;AgoraEthos;字節與阿里組織調整;華為回應盤古傳聞;Google 與 MIT 量子電腦;Anthropic 招聘啟事提及自製機器人。
- **12/11:** Qwen-SVG(說明欄無一手連結);Muse 上線香港;Zyphra ZAYA1.5-8B-Diffusion;WeMM-Embedding-Omni;Meta 腦感知解碼器;GitHub Issue artifacts;微信小遊戲助手;SynthID Detector 支援 C2PA;豆包教師會員;ChatGPT 與 Codex 介面更新;Grok Bot 上 Apple Watch;Google Workspace 智能體;Chrome Skills;Search Live;Gemini Notebook 漫畫;Google Playground 擴區;Gentle Monster 與小米眼鏡;Claude 更新日誌 RSS;Claude 被指自創語言;GPT-6.2 Astra 冷凍電鏡分析;文字浮水印研究;MAI Code 2.1 排名;Artificial Analysis 行事曆基準;Arena 多模態榜;Amodei 獲 Time 年度人物;音樂出版商更新訴狀;離職員工批評貼文(早報稱真實性未驗證);據報 CIA 向 AI 公司分享情報;TRACE 法案;OpenAI 程式碼掃描服務;Lockheed Martin 合作;BFL 收購 Mimic Robotics;據報 Kimi Flash;據報 DeepSeek 籌備上市。
- **12/12:** SenseNova-Realita;DeepSeek API 專案月限額;DeepSeek Harness 聊天模式;OpenCode Go 贈送;Earendil Radius 會員;據報 OpenAI 設上海子公司;Tom Brown 贈股。
- **12/13:** Claude 狀態頁改按請求成功率計算(已讀官方貼文);Gemini 中國大陸標示(官方說明頁現寫「Mainland China (Workspace only)」,存檔日期未自行比對);OpenAI 硬體延到 2027 公布(Fortune)。
- **12/14:** 據 Axios,美國國安官員私下討論管控(原站拒絕抓取,未核實);據報 Anthropic 收購前詢問員工安全觀點;Claude 安卓版新增權限(第三方拆包);Claude 桌面版 Merge Chat and Code(TestingCatalog)。

## 應用案例

**案例一:agent 用久了硬碟寫入暴增,怎麼查**

1. 先用作業系統工具看哪個程序在寫(macOS 活動監視器、Windows 資源監視器)。
2. 若是 Antigravity,跑 1.1 節的 `find` 指令找大於 5 MB 的任務日誌;仍在長大就取消該背景任務。不要刪 `conversations/*.db` 或 `state.vscdb`。
3. 避免讓 agent 對含壓縮 JSON 的目錄做無限制遞迴搜尋;用 `cut -c1-500` 之類限制行寬。

**案例二:自己的多 agent 系統共用 API 配額**

假設 10 個 subagent 同時用同一個 `gh` token。照 1.3 節的結果,寫進指令的應是具體分工(「只有負責合併的 agent 可呼叫 GitHub API,其他人讀本地 clone」),而不是「請節省配額」或設一個象徵性費用。能在工具層強制就在工具層強制,實驗裡的規則是靠 agent 自願遵守。

**案例三:讓 agent 做最佳化時,驗收指標要是最終目標**

Mazda 的車頭案例:把「局部壓力損失」當目標,局部變好、整車變差。套到軟體:只量單一函式延遲,可能讓整體記憶體或尾延遲變差。最後一定要跑一次端到端量測。

**案例四:檢查 API Key**

有用硅基流動的人,到控制台看 Key 建立時間,早於 2026-12-09 20:00 的全部換掉,改完再刪舊的,並查帳單有無異常呼叫。

## 附錄:查證紀錄

| 主張 | 影片時間 | 一手來源 | 結果 |
|---|---|---|---|
| Ultra 試點、7 款工具、模型清單 | 12/10 [0:08](https://www.youtube.com/watch?v=YTimoVbvA4E&t=0s) | Google 部落格 | ✅ |
| 內部模型 0.26 到 0.52、整車風阻 -9.3% | 12/10 [0:45](https://www.youtube.com/watch?v=YTimoVbvA4E&t=35s) | OpenAI Mazda 文 | ✅ 自報、模擬值;9.3% 由 4 組各 4 個內部模型 agent 得出 |
| Claude Code AOT 後記憶體與 CPU 各降 40% | 12/10 [2:33](https://www.youtube.com/watch?v=YTimoVbvA4E&t=143s) | 更新日誌 2.1.339、說明欄 X 貼文 | ⚠️ AOT 已核實;40% 未能核實 |
| async tools | 12/10 [2:43](https://www.youtube.com/watch?v=YTimoVbvA4E&t=153s) | release notes、async tools 文件 | ✅ |
| 暴力風險干預 | 12/10 [3:01](https://www.youtube.com/watch?v=YTimoVbvA4E&t=171s) | OpenAI 文章 | ✅ |
| 預訓練資料造成失準 | 12/10 [3:52](https://www.youtube.com/watch?v=YTimoVbvA4E&t=222s) | alignment.anthropic.com | ✅ |
| M4 是開放權重 | 12/10 [4:07](https://www.youtube.com/watch?v=YTimoVbvA4E&t=237s) | arXiv 摘要、GitHub README、HF API | ⚠️ 報告自稱 open-weight,權重尚未放出 |
| MiMiMo 生成 token 較少、通過率較高 | 12/10 [4:26](https://www.youtube.com/watch?v=YTimoVbvA4E&t=256s) | arXiv 2612.13385 摘要 | ✅ 只讀摘要 |
| 硅基流動金鑰 | 12/11 [0:39](https://www.youtube.com/watch?v=SDJAmOW2f_c&t=29s) | 官方公告與公眾號 | ✅ |
| FLUNG 開源 | 12/11 [1:22](https://www.youtube.com/watch?v=SDJAmOW2f_c&t=72s) | HF 模型卡 | ⚠️ CC BY-NC 4.0,非商用 |
| AlphaFold Kinome 勝過人工篩選 | 12/11 [1:08](https://www.youtube.com/watch?v=SDJAmOW2f_c&t=58s) | DeepMind 部落格 | ✅ 自報;比較對象是肽篩選與序列模型 |
| 2028 年底前景 | 12/11 [4:19](https://www.youtube.com/watch?v=SDJAmOW2f_c&t=249s) | Anthropic 研究頁 | ✅ 為作者主觀判斷;未讀完整論文 |
| 訪談近 50 萬人、180 國 | 12/11 [4:34](https://www.youtube.com/watch?v=SDJAmOW2f_c&t=264s) | institute.anthropic.com | ⚠️ 人數已核實;「180 國」該頁文字沒找到,未能核實 |
| 風險評估更新 | 12/11 [4:59](https://www.youtube.com/watch?v=SDJAmOW2f_c&t=289s) | Anthropic 公告 | ✅ 未讀兩份附件報告 |
| 多 agent 治理 | 12/11 [5:09](https://www.youtube.com/watch?v=SDJAmOW2f_c&t=299s) | Anthropic 研究頁 | ✅ |
| 約三分之一免人審 | 12/11 [5:25](https://www.youtube.com/watch?v=SDJAmOW2f_c&t=315s) | claude.dev 兩篇 | ✅ |
| MIM 內測 | 12/12 [1:05](https://www.youtube.com/watch?v=8KsYlRUkAI8&t=55s) | MiniMax 公眾號 | ✅ 申請頁內容未讀到 |
| ACE Music 本機 10 分鐘、社群授權 | 12/12 [1:19](https://www.youtube.com/watch?v=8KsYlRUkAI8&t=69s) | GitHub README | ✅ 未實測 |
| Claude 狀態頁、Astra 時限提示 | 12/13 [0:23](https://www.youtube.com/watch?v=dK7djtWhWH0&t=13s) | X 貼文(fxtwitter API) | ✅ |
| 硬體延到 2027 | 12/13 [1:14](https://www.youtube.com/watch?v=dK7djtWhWH0&t=64s) | Fortune | ✅ 媒體報導 |
| Antigravity 寫盤 | 12/14 [0:03](https://www.youtube.com/watch?v=sdPCdzkPy9Q&t=0s) | 官方論壇、GitHub issue #1641 | ✅ 有回報與重現;Google 未正式確認 |
| 3 倍用量長期有效 | 12/14 [0:19](https://www.youtube.com/watch?v=sdPCdzkPy9Q&t=9s) | Tibo X 貼文 | ✅ |
| Neon 很快有持久模式 | 12/14 [0:33](https://www.youtube.com/watch?v=sdPCdzkPy9Q&t=23s) | Logan X 貼文與其回覆對象 | ✅ 無日期 |
| M Plan 加 DeepSeek、成本 -72% | 12/14 [0:40](https://www.youtube.com/watch?v=sdPCdzkPy9Q&t=30s) | MiniMax 公眾號 | ✅ 有此公告;72% 為自報 |
| 隱私政策跨對話審查 | 12/14 [1:05](https://www.youtube.com/watch?v=sdPCdzkPy9Q&t=55s) | Anthropic 隱私政策 | ✅ 未比對舊版,是否全屬新增未能核實 |
| Android 新增 49 項權限引用 | 12/14 [1:11](https://www.youtube.com/watch?v=sdPCdzkPy9Q&t=61s) | 第三方貼文 | ❓ 未讀 |
| 60 Minutes 發言 | 12/14 [1:20](https://www.youtube.com/watch?v=sdPCdzkPy9Q&t=70s) | CBS 逐字稿 | ✅ 是他本人說法 |
| 聯名信逾 75 人 | 12/14 [1:36](https://www.youtube.com/watch?v=sdPCdzkPy9Q&t=86s) | cryptography-letter.ai | ⚠️ 查證時名單約 298 個條目 |
| 美國國安官員討論 | 12/14 [1:50](https://www.youtube.com/watch?v=sdPCdzkPy9Q&t=100s) | Axios | ❓ HTTP 403 |

**字幕還原**(12/10 官方簡中與英文自動字幕對照、12/11 英文自動字幕):

| 英文自動字幕 | 正確寫法 |
|---|---|
| Gemini 1.5 Pro and 3.5 Flash | Gemini 4 系列及 3.5 Flash-Lite(官方簡中字幕) |
| MiniMax-01 / MiLM / 700M | MiniMax-M4 / MiMiMo / 700B |
| Claude 3.5 Sonnet and GPT-4o | Claude Fable 5.2 和 GPT-6.2 Astra(官方簡中字幕) |
| Gimicode | Kimi Code |
| Flan 8B | FLUNG 8B(模型卡) |
| Zea 1.58 B-diffusion | ZAYA1.5-8B-Diffusion(說明欄) |
| Women Embedding Omni | WeMM-Embedding-Omni(說明欄) |
| ChatGPT and Claude(介面更新) | ChatGPT 和 Codex(說明欄) |

12/11 Arena 專業榜的第一名,自動字幕寫作「Claude 3.2」,明顯聽錯且無法確定,本篇不寫型號。

## 相關筆記

- [[ai-morning-news-weekly-2026-12-01-to-12-08-juya]]:上一篇週報,放慢前沿、M4 首次發布的脈絡
- [[gpt-6-3-astra-release-native-audio-video-gary-why-qq-mia]]:Astra 規格、持久模式與成本
- [[looped-transformers-universal-transformer-latent-reasoning-caleb]]:本週四個循環層模型的原理背景
- [[claude-code-team-code-review-seven-layers]]:Claude Code 團隊審查七層,本篇補 Claude Approvals 與免人審比例
- [[ai-cryptography-lattice-papers-vs-joint-statement-why-qq]]:密碼學限制的起因,本篇補聯名信
- [[rsi-recursive-self-improvement-anthropic]]:風險評估與能力加速的上游脈絡
- [[ai-morning-news-weekly-2026-12-15-to-12-19-juya]]:下一篇週報,Antigravity 寫盤修正與模型藏匿行為
- [[ai-morning-news-weekly-2026-12-10-to-12-12-mia]]:同期 Mia 日報,Model 7、GitLab 隱藏指令、搜索走私

## 來源

**影片**
- https://www.youtube.com/watch?v=YTimoVbvA4E
- https://www.youtube.com/watch?v=SDJAmOW2f_c
- https://www.youtube.com/watch?v=8KsYlRUkAI8
- https://www.youtube.com/watch?v=dK7djtWhWH0
- https://www.youtube.com/watch?v=sdPCdzkPy9Q

**一手來源(本篇已讀)**
- https://discuss.ai.google.dev/t/antigravity-is-about-to-kill-my-ssd/208954
- https://github.com/google-antigravity/antigravity-cli/issues/1641
- https://platform.claude.com/docs/en/release-notes/overview
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/async-tools
- https://www.anthropic.com/research/multi-agent-governance
- https://claude.dev/blog/solving-code-review-at-anthropic/
- https://claude.dev/blog/our-prs-doubled-every-45-days/
- https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
- https://openai.com/index/mazda-openai-automotive-design-astra
- https://arxiv.org/abs/2612.13385
- https://arxiv.org/abs/2612.11484
- https://arxiv.org/abs/2612.11421
- https://github.com/MiniMax-AI/MiniMax-M4
- https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- https://github.com/ACE-Music/ACE-Music-V1-Flash
- https://alignment.anthropic.com/2026/pretraining-misalignment/
- https://www.anthropic.com/research/acceleration-in-ai-capabilities
- https://www.anthropic.com/news/risk-report-updates
- https://institute.anthropic.com/your-thoughts-on-ai
- https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents/
- https://cryptography-letter.ai/
- https://mp.weixin.qq.com/s/nM4DLy8N6tA2kxv5KcTRiA
- https://mp.weixin.qq.com/s/fKaKM2HxsXkFTxJJfubkvw
- https://www.anthropic.com/legal/privacy
- https://openai.com/index/violence-interventions-in-chatgpt
- https://docs.siliconflow.cn/docs/release-notes/overview
- https://www.cbsnews.com/news/anthropic-ceo-dario-amodei-on-promises-and-perils-of-ai-60-minutes-transcript
- https://deepmind.google/blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell/
- https://deepmind.google/blog/accurate-robust-transcription-for-real-world-audio
- https://huggingface.co/black-forest-labs/flung-8b
- https://research.meta.ai/blog/psival
- https://openai.com/index/how-much-water-and-electricity-does-ai-use
- https://claude.com/resources/articles/claude-duet-waitlist-lifted
- https://fortune.com/2026/12/11/openai-will-not-reveal-hardware-device-in-2026-as-planned-ceo-sam-altman-says-leaks-could-start-to-happen/
- https://x.com/thsottiaux/status/2131981965352116608
- https://x.com/thsottiaux/status/2131869234397696476
- https://x.com/thsottiaux/status/2131634402371518654
- https://x.com/OfficialLoganK/status/2131969954228633668
