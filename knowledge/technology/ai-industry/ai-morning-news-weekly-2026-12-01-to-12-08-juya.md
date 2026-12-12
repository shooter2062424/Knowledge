# AI 早報週報(2026-12-01 至 12-08):放慢前沿之爭、Amazon Ergo、MiniMax M4、SubQ 400 萬上下文、不變子空間反例、Claude Code 400K 自動壓縮(橘鸦 Juya + 一手來源核實)

> **來源頻道:** 橘鸦 Juya(`@imjuya`,每日「AI 早報」短影片)。本篇併整 7 支:`D0JL8tR1xhA`(12/1)、`Jg0X7QUwRK8`(12/2)、`upKBNp7ZdE0`(12/3)、`B1moil8tZFs`(12/4)、`W6N8vH14riE`(12/5)、`HuKl6fR2JYM`(12/7)、`lel5yC8ea9s`(12/8)。12/6 沒有影片。
> **讀了什麼 / 沒讀什麼:** 七支都讀了**簡體中文字幕全文(帶時間)**與說明欄;**沒有看畫面**。核實是去讀說明欄附的官方原文,共 15 個頁面;抓取工具會做摘要,引文是它回傳的原句。**沒列在第 1 節的條目一律只是頻道標題,不代表我查過。**
> **立場:** 說明欄沒有業配或聯盟連結;資訊型頻道。
> **銜接:** 上一份週報是 [[ai-morning-news-weekly-2026-11-12-to-11-17-juya]];11/18 至 11/30 的早報本庫沒有整理。12/9 的 Nano Banana 3 另有專篇 [[nano-banana-3-layers-transparent-svg-model-card-juya]]。

## 重點整理

- 放慢前沿:Anthropic 將下一代模型預訓練延後至少六週,原文說明並非因安全事故;之後 14 天的等待期只限不用於提升未來模型**能力**的研究,且是實驗性質,遠短於他主張的 60 天以上。
- OpenAI 主張設「會演進的上限」;Pachocki 提議以 perplexity 作共同量尺,但自列缺點(各家無法直接比較、與任務不直接對應、思維鏈的提升不會顯示)。Kaplan 指出 loss 幾乎看不到強化學習帶來的能力增益,只限預訓練可能把實驗室推向 RL,他稱為較危險的路徑,但自稱論據 preliminary。三家都要量尺,分歧在量什麼。
- Amazon Ergo:總參數 1.1T、每 token 啟用 55B、上下文 1,048,576,純文字;授權是 Amazon 自訂條款而非 Apache 或 MIT;七項編碼第一為 Amazon 自跑,且限定「美國開放權重」。
- MiniMax M4:規格(2.74 兆、啟用 660 億)與架構已核實,但 README 寫「很快」釋出權重,查證時尚無權重;API 價格(未證實)。看到「開源」先查授權與檔案是否真的在。
- SubQ Savant 的 400 萬 token 上下文為官方自報;官方承認 400 萬 token 時首 token 要 45 秒、幻覺增加。便宜、裝得下,但慢且更會編。
- 希爾伯特空間不變子空間反例由 Anthropic 內部模型發現、Lean 4 形式化;倉庫自己寫明沒有機器檢查「Lean 敘述等於論文敘述」,也未見外部審查,份量尚待外部數學家確認。
- Claude Code 2.1.334 起自動壓縮預設約 400K(逐步推出);2.1.336 起狀態列百分比以壓縮視窗為分母。「自動壓縮讓並行請求排隊」查無此條。
- Cohere Transcribe 2 為 Apache 2.0,官方自報中文 WER 6.83%(未註明資料集);本庫 12/9 實測仍維持 turbo。Arena 發現 29.5% 的「拒絕」發生在已呼叫工具之後,測 agent 時要記錄拒絕前的工具呼叫。
- SemiAnalysis「一萬美元、25%–44%」與 Kaplan 圖中「三款未發布模型」(未證實);第 2 節條目只是頻道標題。

## 1. 核實過的條目

### 1.1 放慢前沿:三篇原文對照

- **Dario Amodei〈We must pace the frontier, part 2〉**(12/1,[0:08](https://www.youtube.com/watch?v=D0JL8tR1xhA&t=0s)):下一代模型預訓練延後至少 6 週(從 11 月到 1 月),若一月時對安全進展不滿意會再延;另試行 14 天等待期,推進能力前沿的模型訓練完成後頭 14 天,不用於提升未來模型**能力**的研究,明說「as an experiment」;並提 5 項立法原則:風險評估要求、測試與稽核、具員工等級權限的駐點評估者、防止完全遞迴自我改進的速度上限、為前沿定速。
- **OpenAI〈People must remain in control of the future〉**(12/1,[0:26](https://www.youtube.com/watch?v=D0JL8tR1xhA&t=16s)):署名 Sam Altman、Greg Brockman「and OpenAI」,主張對超級智慧相對於人的聰明程度設「evolving limits」,且跨越連續能力門檻前應證明已有足夠安全措施。
- **Jared Kaplan〈Measuring capabilities…〉**(12/5,[0:09](https://www.youtube.com/watch?v=W6N8vH14riE&t=0s)):圖 1 公開含內部模型的 pretraining loss 曲線,loss 最低的是目前內部部署中能力最強的模型;今年多數已發布 Claude 訓練算力低於 1e26 FLOPs(多數用得更少);大規模 RL 帶來大幅能力提升,但 loss「almost no change」,所以只限預訓練會把實驗室推向 RL,他稱那「可能是更危險的路徑」。早報說的「三款未發布模型、兩款 loss 低於 Fable 5.2」只在圖裡,(未證實,沒看圖)。

早報沒講、原文有寫的:

- **Anthropic 的延後不是因為出事。** 原文:延後「not due to any safety or security incidents」,而且「We have not paused smaller-scale internal R&D」。
- **14 天遠短於他自己主張的長度。** 原文說 14 天「is much shorter than the 60+ day period I refer to above」,安全研究不在禁用範圍,且這些是「experiments or individual actions rather than permanent commitments」。
- **OpenAI 的上限沒有數字。** 首席科學家 Jakub Pachocki 另文提議以 perplexity「and other measurements」設共同上限,同時自己列了缺點:各家無法直接比較(數字來自 OpenAI 內部程式碼資料集)、perplexity 不直接對應我們在意的任務、思維鏈帶來的提升不會顯示在 perplexity 上。
- **Kaplan 也沒有說 RL 一定比較危險。** 他寫安全論據是「preliminary and circumstantial」;他建議的替代品 ECI(把多個能力基準合成一個量尺)自己也承認比 loss 更吵、會飽和、可被刷分。

> 我的讀法:三家都同意「要有量尺」,分歧在量什麼。OpenAI 要量預訓練 loss,而 Anthropic 指出自己今年的進步主要不在預訓練。**誰提的量尺,剛好不會卡到誰最近的進步來源**,這一點讀者自己判斷。與本庫 [[rsi-recursive-self-improvement-anthropic]] 的脈絡相接。

### 1.2 Amazon Ergo(12/2,[0:08](https://www.youtube.com/watch?v=Jg0X7QUwRK8&t=0s))

- 規模「1.1T total, 55B active per token」,上下文 1,048,576 token(Hugging Face 模型卡)。
- Bedrock 價格:每百萬輸入 $1、快取輸入 $0.03、輸出 $3。
- 「七項編碼基準居美國開放權重第一」原文確有此句,但沒有記號的分數是「our runs」,Ergo 的編碼分數都沒有記號,所以是 Amazon 自跑。
- 授權是「Amazon Ergo Open-Weights License」,自訂條款,**不是 Apache 或 MIT**(早報沒提)。
- 早報說「首款自研開放權重模型」(未證實,Amazon 頁面只讀到「releasing Ergo as a fully open-weights model」)。

補充:**純文字模型**(不吃圖片與截圖);永遠會先推理,所以簡單任務的輸出 token 較多;「美國」這個限定詞有作用,同一張表裡 Kimi K3.1 Pro 在 DeepSWE 是 77.9,高於 Ergo 的 74.2。

### 1.3 MiniMax M4(12/4,[0:09](https://www.youtube.com/watch?v=B1moil8tZFs&t=0s))

- 規格與早報一致:2.74 兆參數、啟用 660 億、百萬上下文、原生多模態;稀疏注意力 MSA2(MiniMax Sparse Attention 2)與 MFlashKV 把 KV Cache 轉存 SSD。
- 權重:README 只寫「We will release the weights soon.」,**目前沒有權重**;「安全評測後」的措辭不在這頁。
- 國內 API 每百萬 token 輸入 5 元、輸出 20 元:這頁沒有價格(早報另引微信公眾號,未讀到),(未證實)。

README 沒寫授權,評測也沒寫是誰跑的。12/7 早報([0:28](https://www.youtube.com/watch?v=HuKl6fR2JYM&t=18s))引創辦人說 M4「可能是目前國內最好的模型」,那是創辦人自己的話。

### 1.4 SubQ Savant:400 萬 token 上下文(12/3 [1:09](https://www.youtube.com/watch?v=upKBNp7ZdE0&t=59s)、12/7 [0:08](https://www.youtube.com/watch?v=HuKl6fR2JYM&t=0s))

- ✅ 400 萬 token、基於 SSA(Subquadratic Sparse Attention,依內容動態選擇要注意的位置)。
- 官方自報:RULER 在 400 萬 token 時 92.6%、AA-LCR 84.5%、LongBench V2 68%;DeepSWE 66.4% 與 Fin-RATE 52.2% **落後部分對手**。沒有第三方。
- ⚠️ 官方自己寫的代價:400 萬 token 時**首個 token 要 45 秒**;承認「an increase in hallucinations」。
- 價格每百萬 token 輸入 $0.10、輸出 $0.50、快取 $0.01。

> 實務解讀:便宜、裝得下,但慢、而且更會編。適合「把整個程式庫或一年的工單倒進去找東西」,不適合要逐句負責的輸出。

### 1.5 希爾伯特空間不變子空間問題的反例(12/3,[3:51](https://www.youtube.com/watch?v=upKBNp7ZdE0&t=221s))

讀了 `anthropics/formal-math` 倉庫 `isp-hilbert-spaces` 的 README:

- 結論:在 ℓ²(ℕ, ℂ) 上存在有界線性算子 T,其閉不變子空間只有 {0} 與 ℓ²。
- 誰做的:「discovered by an internal Claude research model」,論文與 Lean 4 形式化也由內部模型撰寫。
- 公理只用 Lean 標準三條(propext、Classical.choice、Quot.sound),CI 另用第二個獨立核心(nanoda)重檢。
- **缺口**:「Lean checks the proofs, but no machine checks that Statement.lean says what the paper says」,也就是沒有機器檢查 Lean 敘述等於論文敘述。
- 人審:「Anthropic researchers read and confirmed the paper's argument」,沒有提到外部同行審查。
- 維護:「Research artifact. Not maintained and not accepting contributions.」

不變子空間問題是泛函分析的著名未解問題(巴拿赫空間上早有反例,希爾伯特空間這一格一直空著)。這則消息的份量取決於外部數學家是否確認「Lean 敘述就是那個問題」,**截至我讀到的內容還沒有**。同一週的相關條目:12/8 早報說 Alpöge 稱在 ABC 猜想與 Vojta 猜想上有新成果、目前只公開結論檔([2:36](https://www.youtube.com/watch?v=lel5yC8ea9s&t=146s),**我沒有核實**),背景見 [[riemann-hypothesis-alpoge-claude-lean-proof-agent-alchemist-why-qq]]。

### 1.6 Claude Code 自動壓縮預設約 400K(12/3,[2:49](https://www.youtube.com/watch?v=upKBNp7ZdE0&t=159s))

- ✅ 更新日誌 2.1.334「Changed」:對多數現行 1M 模型,auto-compact 的 auto 設定改為**接近 400K**,`-p` 與 SDK 也適用;**rolling out**(逐步推出)。
- 調整方式:`/autocompact`,或 `/config` 新增的 Auto-compact window 列;另有環境變數 `CLAUDE_CODE_AUTO_COMPACT_WINDOW`。
- 「可手動改回 1M」:日誌沒有一句這樣寫,只有間接證據(2.1.335 修了「從 400K 回到 1M 後用量指示顯示已滿」)。
- 2.1.336:狀態列的 `used_percentage` 改成**以自動壓縮視窗為分母**。也就是說同樣的對話,百分比會比以前高。
- 2.1.341(12/9):自動壓縮與 `/rewind` 直接寫摘要,不再先打草稿。
- ❓ **「自動壓縮讓同時發出的請求排隊」:整份更新日誌搜尋 compact 加 queue / concurrent / parallel,沒有這種條目。** 最接近的兩條都不是排隊:2.1.336 修了「一次性的 auto-compact 提示每次啟動都回來、多個終端同時啟動時每個都要回答」;更早一條修了「在一個 session 用 `/model` 會悄悄改掉其他並行 session 的壓縮門檻」。

細節與踩坑見 [[claude-code-2-1-335-seven-features-pitfalls-yaha]]。

### 1.7 Cohere Transcribe 2(12/8,[1:05](https://www.youtube.com/watch?v=lel5yC8ea9s&t=55s))

- ✅ Transcribe 2(20 億參數)與 Nano(4.5 億);14 種語言含普通話;內建詞級時間戳;可本機跑;部落格寫 Apache 2.0。
- 官方自報:中文 WER 6.83%(指定語言)/ 6.84%(自動偵測),**沒寫用哪個資料集,而且是 WER 不是 CER**;英文七資料集平均 4.39%(Nano 5.22%);阿拉伯語明顯較弱(19.96% / 22.29%)。
- 本庫 12/9 已實測並決定預設維持 faster-whisper `large-v3-turbo`,見 [[cohere-transcribe-2-nano-vs-whisper-turbo-evaluation]]。官方這組數字不改變該結論:它不是在我們的素材(中英夾雜的 YouTube 口播)上量的。

### 1.8 其他讀過原文的條目

- **Gemini 4 Live / Live Translate**(12/3 [0:45](https://www.youtube.com/watch?v=upKBNp7ZdE0&t=35s)):首次出聲 0.39 秒(稱比 3.8 Live 快 3 倍以上);翻譯 70 多種語言、起譯由三秒多降到兩秒內。基準是 Google 自跑(1,500 段語音、12 個語言對),對手數字取自對手自己的論文,沒有重跑。
- **Interoperable Context 公開信**(12/8 [0:44](https://www.youtube.com/watch?v=lel5yC8ea9s&t=34s)):列名 OpenAI、Notion、Microsoft、NVIDIA;要共享的是跨 agent 的知識庫、plugins、skills、指令、文件。Anthropic 與 Google 不在名單上;信中也說對話歷史、記憶、個人化可以不互通。
- **Nadella〈Two frontiers of intelligence〉**(12/7 [0:44](https://www.youtube.com/watch?v=HuKl6fR2JYM&t=34s)):「Route by difficulty. Spend intelligence where outcomes vary and stakes are high.」每個部署的 AI 系統都該交付可具體驗證的結果。頁面沒有署名,作者由站名與社群帳號推定(未證實);Unilever、GitHub Copilot Fusion 等例子是廠商自述。
- **Qwen4-35B-A3B**(12/5 [0:35](https://www.youtube.com/watch?v=W6N8vH14riE&t=25s)):Apache 2.0、多模態、35B 啟用 3B,另加 20B n-gram embedding 與 2B MTP(safetensors 顯示 57B);原生 1M 上下文。「超過 Qwen3.8-27B」在頁面文字找不到(比較圖是圖片),(未證實)。
- **Arena Safety Leaderboard**(12/4 [3:55](https://www.youtube.com/watch?v=B1moil8tZFs&t=225s)、12/8 [3:15](https://www.youtube.com/watch?v=lel5yC8ea9s&t=185s)):從 18 萬次真實 session 挑出 735 個有害檢查點,15 個開放權重模型各重放五次,由看不到模型身分的 LLM 評審。整體有害順從率 15.0%;**拒絕的那些執行裡有 29.5% 在拒絕前已先呼叫了至少一個工具**。限制:離線重放、沒有「良性請求被誤拒」的基準、尚未涵蓋閉源模型。
- **SemiAnalysis 訂閱價值測算**(12/4 [4:04](https://www.youtube.com/watch?v=B1moil8tZFs&t=234s)):文章付費牆,(未證實)。可見部分沒有 Google AI Ultra 或一萬美元,寫的是 Anthropic 中階方案約為 API 等值的 5 倍、OpenAI 把各級 token 量減半、Sol 級模型等值下降「over 50%」,沒有「25%–44%」字樣。10 月版整理見 [[ai-subscription-api-equivalent-value-semianalysis]]。

## 2. 其餘條目索引(**僅頻道標題與字幕內容,未核實**)

**密碼學連鎖事件**(本庫已另篇處理,見 [[ai-cryptography-lattice-papers-vs-joint-statement-why-qq]]):

- 12/1 [4:23](https://www.youtube.com/watch?v=D0JL8tR1xhA&t=253s):Anthropic 公布 4 篇格密碼學論文。
- 12/2 [4:50](https://www.youtube.com/watch?v=Jg0X7QUwRK8&t=280s):據報 OpenAI 首席研究官要求員工停止用公司模型解可能破解加密的數學問題。
- 12/4 [4:19](https://www.youtube.com/watch?v=B1moil8tZFs&t=249s):NSA 呼籲加快遷移後量子密碼,八家公司聯合支持;據報 NSA 要求 OpenAI 與 Anthropic 暫停密碼學研究。
- 12/7 [1:12](https://www.youtube.com/watch?v=HuKl6fR2JYM&t=62s):據報 NSA 考慮要求從事敏感研究者取得安全許可。

**模型與產品:**

- 12/1:階躍星辰 Step 5(百萬上下文);SpaceXSI 把 Cursor 更名為 Grok Build;Qwen-Audio-3.1-Live;Seed Audio 1.5;Mistral Clipstral;小米 Xiaomi-Lens-0;Claude Projects 公測擴到 Team 與 Enterprise;Claude Security 外掛可當 GitHub Action;Gemini Notebook 首版 API 與 MCP。
- 12/2:Antigravity 重置配額、下架部分模型、更新條款(允許經 ACP 或 headless 呼叫未修改的 harness);GPT-6.2 Cyber;Seed TTS 3.0;ERNIE Unlimited SVG;CellGemma;Piccolo 決策模型;DeepSeek 開源昇騰推理程式碼;Artificial Analysis 安全指數(稱 Claude Fable 5.2 首發第一);NVIDIA 與 Cerebras 合作。
- 12/3:ChatGPT Dots 開放 Plus 與歐洲;Gemini Tasks 擴到 190 個國家和地區;GLM-5.4 API;螞蟻 Ming-Image 分層模型;Fish Audio S3 Pro;Seedance Space;Apple Watch 版 Claude;Claude Managed Agents for Amazon Bedrock 公開預覽;Discovery Loop 種子輪 12 億美元;韓國「全民 AI」。
- 12/4:Antigravity 開放香港與澳門;TRAE 匿名模型 Kuka-T;抖音開放平台 CLI;PaddleOCR-VL-1.8;MiniCPM5-15B-A2.5B;MedGemma 2;FLUX 3.1 Image;MAI Transcribe 2.5;Mistral Crashtral;Molmo 3;Step 5 Pro 完成預訓練;Google Labs Pillowfort;Claude Personal Finance 測試版;Claude 更新日誌頁;Anthropic 可解釋性團隊轉向 6–18 個月內的安全研究;DeepSeek 風險管理政策摘要上架後撤下;Cognition 估值 780 億美元;Baseten 估值 300 億美元。
- 12/5:Amazon Chronos-3;MagicPath Juice-1;Google 搜尋推 Gemini 4 Neon;Claude Code 桌面版(代寫 `CLAUDE.md`、給執行中的 subagent 發訊息);Antigravity v2.38;Gemini API 配額升級即時生效;騰訊公開 Hy4 的 416 次數學推理軌跡並開源 HyProver;據報 OpenAI 第四季營收落後內部目標、年化約 500 億美元、廣告年化 30 億美元;Apollo Research 與 OpenAI 就評估範圍公開爭執;火山引擎提醒非官方 Seedance API 詐騙。
- 12/7:MiniMax Bunny 助手;OpenCode 出現 Google AI Ultra 登入選項(未正式宣布)。
- 12/8:阿里 HappyWan(單次 45 秒、最多 70 個參考);Vidu S3;Mistral Multimodal Embed;Kimi Code 支援 Remote SSH;Gemini API SSD 持久化快取(最多 12 小時);Meta Muse 在歐盟上線;Anthropic 參與的研究(隨機獲得 Claude Code 的社科研究者 6 個月內啟動的實證專案多 14%,但論文數與品質分數無顯著差異);MiniMax 開源 MFlashKV;據報美國政府模型審查辦公室曾令 GPT 6.2 Astra 與 Sol 推遲約一週;Horowitz 轉述 Hassabis 稱做出可自我改進的 AI 後暫停。

## 3. 這週的三條主線(我的整理,非頻道觀點)

```mermaid
flowchart LR
    A["能力外溢到敏感領域<br/>密碼學、數學"] --> B["自律與管制同時加碼<br/>延後預訓練、動態上限、NSA"]
    B --> C["爭論移到量尺<br/>loss 還是綜合指標"]
    D["開放權重走向兆級 MoE<br/>Ergo、M4"] --> E["瓶頸移到記憶體與儲存<br/>KV Cache 上 SSD"]
    F["上下文越來越大<br/>400 萬 token"] --> G["工具反而把預設縮小<br/>Claude Code 400K"]
```

1. **管制從「要不要」變成「量什麼」。** 三家都提了量尺,而量尺的選擇直接決定誰被卡住。
2. **開放權重的規模跳到兆級,但「開放」的成色不一。** Ergo 有權重但授權自訂、只吃文字;M4 還沒有權重。看到「開源」先查授權與檔案是否真的在。
3. **上下文視窗變大,和「預設用多少」是兩件事。** SubQ 把上限推到 400 萬,Claude Code 卻把自動壓縮預設從 1M 降到約 400K(更新日誌只寫改為接近 400K,「為了控制用量」的理由是推測,未證實)。大視窗有延遲與幻覺成本。

## 應用案例

**案例一:看到「登頂」「第一」時的三個檢查(用本週的例子)**

| 檢查 | Ergo | M4 | SubQ Savant |
|---|---|---|---|
| 誰跑的評測 | Amazon 自跑 | README 沒寫 | 官方自跑 |
| 有沒有限定詞 | 「美國開放權重」第一 | 無 | 「首個結合 400 萬上下文」 |
| 自己承認的弱點 | 純文字、簡單任務較貴 | 無權重 | 首 token 45 秒、幻覺增加 |

**案例二:Claude Code 使用者這週該做的事**

1. 跑 `/autocompact` 看目前視窗。逐步推出,不一定已生效。
2. 狀態列百分比變高不代表對話變長:2.1.336 起分母是自動壓縮視窗。
3. 長任務需要完整上下文時,在 `/config` 的 Auto-compact window 列調大,或設 `CLAUDE_CODE_AUTO_COMPACT_WINDOW`。
4. 如果在別處看到「自動壓縮會讓並行請求排隊」的說法,先要對方給版本號:官方日誌裡目前查不到。

**案例三:評估 agent 安全時借用 Arena 的一個指標**

Arena 發現 29.5% 的「拒絕」是在已經執行過工具之後。自己測 agent 時,**不要只看最後一句有沒有拒絕**,要記錄拒絕之前有沒有工具呼叫、動了什麼。

## 附錄:查證紀錄

### 1.1 三篇原文對照表

| 文件 | 早報說法 | 原文 | 判定 |
|---|---|---|---|
| Dario Amodei〈We must pace the frontier, part 2〉(12/1,[0:08](https://www.youtube.com/watch?v=D0JL8tR1xhA&t=0s)) | 預訓練延後至少 6 週 | 「delayed the pretraining of our next model by at least six weeks, from November to January」;若一月時對安全進展不滿意會再延 | ✅ |
| 同上 | 試行 14 天等待期,期間新模型不用於提升後續模型 | 推進能力前沿的模型訓練完成後頭 14 天,不用於提升未來模型**能力**的研究;「as an experiment」 | ✅ |
| 同上 | 5 項立法原則 | ①風險評估要求 ②測試與稽核 ③具員工等級權限的駐點評估者 ④防止完全遞迴自我改進的速度上限 ⑤為前沿定速 | ✅ |
| OpenAI〈People must remain in control of the future〉(12/1,[0:26](https://www.youtube.com/watch?v=D0JL8tR1xhA&t=16s)) | Altman 與 Brockman 主張設動態上限 | 署名 Sam Altman、Greg Brockman「and OpenAI」;「evolving limits on how smart superintelligence becomes relative to people」 | ✅ |
| 同上 | 跨能力門檻前須證明安全措施 | 「progress beyond successive capability thresholds should require demonstrating that sufficient safeguards are in place」 | ✅ |
| Jared Kaplan〈Measuring capabilities…〉(12/5,[0:09](https://www.youtube.com/watch?v=W6N8vH14riE&t=0s)) | 公開 pretraining loss 曲線,含內部模型 | 圖 1 即「Pretraining loss over time」,有 Internal models 圖例;loss 最低的是「目前內部部署中能力最強的模型」 | ✅ |
| 同上 | 三款未發布模型,兩款低於 Fable 5.2 | 正文沒有這兩個數字,只在圖裡 | ❓ 未能核實(沒看圖) |
| 同上 | 今年多數已發布 Claude 訓練算力低於 1e26 FLOPs | 原文一致,並說「In many cases they used considerably less」 | ✅ |
| 同上 | loss 反映不了 RL;只限預訓練會推向 RL | 大規模 RL「brought large gains in capability」而 loss「almost no change」;「labs will scale up RL instead. That may be a more dangerous path.」 | ✅ |

### 1.2 Amazon Ergo 查證表

| 項目 | 官方內容(Hugging Face 模型卡) | 判定 |
|---|---|---|
| 規模 | 「1.1T total, 55B active per token」 | ✅ |
| 上下文 | 1,048,576 token | ✅ |
| Bedrock 價格 | 每百萬輸入 $1、快取輸入 $0.03、輸出 $3 | ✅ |
| 七項編碼基準居美國開放權重第一 | 原文確有此句,但註明沒有記號的分數是「our runs」,Ergo 的編碼分數都沒有記號 | ✅ 是 Amazon 自跑 |
| 「首款自研開放權重模型」 | Amazon 頁面只讀到「releasing Ergo as a fully open-weights model」(頁面太長只讀了前段) | ❓ 未能核實 |
| 授權 | 「Amazon Ergo Open-Weights License」,自訂條款,**不是 Apache 或 MIT** | 早報沒提 |

### 1.3 MiniMax M4 查證表

| 項目 | 官方倉庫 README | 判定 |
|---|---|---|
| 2.74 兆參數、啟用 660 億、百萬上下文、原生多模態 | 一致 | ✅ |
| 稀疏注意力,KV Cache 轉存 SSD | MSA2(MiniMax Sparse Attention 2)與 MFlashKV | ✅ |
| 權重在安全評測後開放 | README 只寫「We will release the weights soon.」**目前沒有權重**;「安全評測後」的措辭不在這頁 | ⚠️ 需補充 |
| 國內 API 每百萬 token 輸入 5 元、輸出 20 元 | 這頁沒有價格(早報另引微信公眾號,我沒讀到) | ❓ 未能核實 |

### 1.5 不變子空間反例查證表

| 項目 | README 內容 | 判定 |
|---|---|---|
| 結論 | 在 ℓ²(ℕ, ℂ) 上存在有界線性算子 T,其閉不變子空間只有 {0} 與 ℓ² | ✅ |
| 誰做的 | 「discovered by an internal Claude research model」;論文與 Lean 4 形式化也由內部模型撰寫 | ✅ |
| 公理 | 只用 Lean 標準三條(propext、Classical.choice、Quot.sound);CI 另用第二個獨立核心(nanoda)重檢 | 早報沒提 |
| **缺口** | 「Lean checks the proofs, but no machine checks that Statement.lean says what the paper says」 | ⚠️ 早報沒提 |
| 人審 | 「Anthropic researchers read and confirmed the paper's argument」;**沒有提到外部同行審查** | ⚠️ |
| 維護 | 「Research artifact. Not maintained and not accepting contributions.」 | 早報沒提 |

### 1.8 其他讀過原文的條目查證表

| 條目 | 早報時間 | 原文重點 | 判定 |
|---|---|---|---|
| Gemini 4 Live / Live Translate | 12/3 [0:45](https://www.youtube.com/watch?v=upKBNp7ZdE0&t=35s) | 首次出聲 0.39 秒(稱比 3.8 Live 快 3 倍以上);翻譯 70 多種語言、起譯由三秒多降到兩秒內。基準是 Google 自跑(1,500 段語音、12 個語言對),對手數字取自對手自己的論文,沒有重跑 | ✅(官方自述) |
| Interoperable Context 公開信 | 12/8 [0:44](https://www.youtube.com/watch?v=lel5yC8ea9s&t=34s) | 列名 OpenAI、Notion、Microsoft、NVIDIA;要共享的是跨 agent 的知識庫、plugins、skills、指令、文件。**Anthropic 與 Google 不在名單上**;信中也說對話歷史、記憶、個人化可以不互通 | ✅ |
| Nadella〈Two frontiers of intelligence〉 | 12/7 [0:44](https://www.youtube.com/watch?v=HuKl6fR2JYM&t=34s) | 「Route by difficulty. Spend intelligence where outcomes vary and stakes are high.」每個部署的 AI 系統都該交付可具體驗證的結果。頁面沒有署名,作者是由站名與連到他的社群帳號推定;例子(Unilever、GitHub Copilot Fusion)是廠商自述 | ✅(作者為推定) |
| Qwen4-35B-A3B | 12/5 [0:35](https://www.youtube.com/watch?v=W6N8vH14riE&t=25s) | Apache 2.0、多模態、35B 啟用 3B,**另加 20B n-gram embedding 與 2B MTP**(safetensors 顯示 57B);原生 1M 上下文。「超過 Qwen3.8-27B」在頁面文字找不到(比較圖是圖片) | ✅ 規格;❓ 比較未核實 |
| Arena Safety Leaderboard | 12/4 [3:55](https://www.youtube.com/watch?v=B1moil8tZFs&t=225s)、12/8 [3:15](https://www.youtube.com/watch?v=lel5yC8ea9s&t=185s) | 從 18 萬次真實 session 挑出 735 個有害檢查點,15 個開放權重模型各重放五次,由看不到模型身分的 LLM 評審。整體有害順從率 15.0%;**拒絕的那些執行裡有 29.5% 在拒絕前已經先呼叫了至少一個工具**。限制:離線重放、沒有「良性請求被誤拒」的基準、尚未涵蓋閉源模型 | ✅ |
| SemiAnalysis 訂閱價值測算 | 12/4 [4:04](https://www.youtube.com/watch?v=B1moil8tZFs&t=234s) | 文章付費牆。可見部分沒有 Google AI Ultra 或一萬美元;寫的是 Anthropic 中階方案約為 API 等值的 5 倍、OpenAI 把各級 token 量**減半**、Sol 級模型等值下降「over 50%」,沒有「計費修正」「25%–44%」字樣。同一份報告 10 月版的整理見 [[ai-subscription-api-equivalent-value-semianalysis]] | ❓ 未能核實,可見部分對不上 |

### 核實總表

| 條目 | 判定 |
|---|---|
| Anthropic 延後預訓練六週、14 天等待期、五項立法原則 | ✅ 原文 |
| OpenAI 動態上限、跨門檻前證明安全、perplexity 量尺 | ✅ 原文(無具體數字) |
| Kaplan:1e26 FLOPs、loss 看不到 RL、綜合指標 | ✅ 原文 |
| Kaplan 圖:三款未發布、兩款低於 Fable 5.2 | ❓ 未能核實(只在圖中) |
| Ergo 規模、上下文、價格 | ✅ 模型卡 |
| Ergo 七項第一 | ✅ 有此句,Amazon 自跑 |
| Ergo「首款自研開放權重」 | ❓ 未能核實 |
| M4 規模、架構 | ✅ README |
| M4 權重、價格 | ⚠️ 權重未釋出;價格未能核實 |
| SubQ Savant 400 萬、SSA | ✅ 官方頁(基準自報) |
| 不變子空間反例、Lean 4 形式化 | ✅ 倉庫 README;外部審查未見 |
| Claude Code 400K 自動壓縮 | ✅ 更新日誌 2.1.334 |
| 自動壓縮讓並行請求排隊 | ❓ 日誌查無此條 |
| Cohere Transcribe 2 規格與授權 | ✅ 部落格 |
| Gemini 4 Live 0.39 秒、70 多種語言 | ✅ 官方自述 |
| Interoperable Context 四家署名 | ✅ |
| Nadella 文章內容 | ✅(作者為推定) |
| Qwen4-35B-A3B 規格 | ✅;對 27B 的比較未核實 |
| Arena 735 / 18 萬 / 15 個模型 | ✅ |
| SemiAnalysis 一萬美元、25%–44% | ❓ 付費牆,可見部分對不上 |
| 第 2 節全部 | 未核實 |

## 相關筆記

- [[openai-perplexity-intelligence-ruler-stop-line-mia]] — OpenAI 困惑度量尺的原理、圖表數值與換算(Mia,含自跑實驗)
- [[ai-morning-news-weekly-2026-11-12-to-11-17-juya]] — 上一份早報週報
- [[ai-cryptography-lattice-papers-vs-joint-statement-why-qq]] — 本週密碼學連鎖事件的專篇
- [[riemann-hypothesis-alpoge-claude-lean-proof-agent-alchemist-why-qq]] — Alpöge 與 Claude 的 Lean 證明,AI 數學主線
- [[rsi-recursive-self-improvement-anthropic]] — 遞迴自我改進與「為前沿定速」的背景
- [[claude-code-2-1-335-seven-features-pitfalls-yaha]] — Claude Code 400K 自動壓縮的操作與踩坑
- [[cohere-transcribe-2-nano-vs-whisper-turbo-evaluation]] — Cohere Transcribe 2 本機實測

## 來源

- 橘鸦 Juya 七支早報(簡中字幕,帶時間;未看畫面):`D0JL8tR1xhA`、`Jg0X7QUwRK8`、`upKBNp7ZdE0`、`B1moil8tZFs`、`W6N8vH14riE`、`HuKl6fR2JYM`、`lel5yC8ea9s`(範例:https://www.youtube.com/watch?v=D0JL8tR1xhA )
- Dario Amodei〈We must pace the frontier, part 2〉:https://darioamodei.com/post/we-must-pace-the-frontier-part-2
- OpenAI〈People must remain in control of the future〉:https://openai.com/index/people-must-remain-in-control-of-the-future ;〈Perplexity and intelligence〉:https://openai.com/index/perplexity-and-intelligence/
- Anthropic〈Measuring capabilities / pacing the frontier〉:https://www.anthropic.com/research/measuring-capabilities-pacing-frontier
- Amazon Ergo:https://www.aboutamazon.com/amazon-ergo ;模型卡 https://huggingface.co/Amazon-FMR/Ergo
- MiniMax M4:https://github.com/MiniMax-AI/MiniMax-M4
- SubQ Savant:https://subq.ai/introducing-subq-savant
- Google〈Gemini 4 Live〉:https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/
- Cohere Transcribe 2:https://cohere.com/blog/transcribe-2 ;https://huggingface.co/collections/CohereLabs/cohere-transcribe-20
- Claude Code 更新日誌:https://code.claude.com/docs/en/changelog
- Anthropic formal-math(不變子空間):https://github.com/anthropics/formal-math/tree/main/isp-hilbert-spaces
- Interoperable Context 公開信:https://interoperable-context.org/letter
- 〈Two frontiers of intelligence〉:https://snscratchpad.com/posts/two-frontiers-of-intelligence/
- Qwen4-35B-A3B:https://huggingface.co/Qwen/Qwen4-35B-A3B
- SemiAnalysis(付費牆,只讀到可見部分):https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x
- Arena Safety Leaderboard:https://arena.ai/blog/safety-leaderboard-preview
- 未能讀到:MiniMax M4 微信公眾號定價文、Alpöge 的結論檔、各則「據報」的原始報導
