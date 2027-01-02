# Grok 5 測試版上線、ChatGPT Mac 版「傳程式碼」與 Muse 代回短信:Mia 12-31 影片查證

> **來源**
> - 影片:〈馬斯克跳票一年的 Grok 5 真的來了！ChatGPT Mac 版被抓到回傳程式碼｜AI 代回簡訊 老婆問 Maya 是誰｜碼上 AI 日報〉,Mia 码上 AI
> - 網址:[https://www.youtube.com/watch?v=90tR7AEMW3E](https://www.youtube.com/watch?v=90tR7AEMW3E)
> - 上傳日期:2026-12-31;片長:11:26
> - 逐字稿:無官方字幕,以 faster-whisper large-v3-turbo 轉錄,非官方字幕(可能有少量聽寫誤差;已依畫面與一手來源校正,例如 Grog/Grock → Grok、Cloud → Claude、Cloud Opus 5.6 → Claude Opus 5.6、命令航班的 codex → 命令列的 codex)
> - 時間標記:影片時間 `[m:ss]`;連結 `t` = 標記減 10 秒(最少 0)
>
> **2027-01-01 補充(第 1–8 節)**
> - 影片 A:Why QQ(為什麼叫QQ)的 Grok 5 Beta 深度拆解,上傳 2027-01-01,片長 8:01:[https://www.youtube.com/watch?v=SwyLHOmugCE](https://www.youtube.com/watch?v=SwyLHOmugCE);帶時間字幕
> - 影片 B:Mia 码上 AI,Grok 5 寶可夢開放世界、霍金賭約、PewDiePie 等,上傳 2027-01-01,片長 10:16:[https://www.youtube.com/watch?v=xRgwTXRKrPM](https://www.youtube.com/watch?v=xRgwTXRKrPM);**以 Whisper 轉錄,非官方字幕**(可能有聽寫誤差)
> - 校正:Groc/Grog → Grok;Cloud → Claude;Preskel → Preskill;起點 → 奇點;麥塊即 Minecraft;籤問 → Qwen(千問);核 → 河

## 重點整理

12-31 影片三則新聞的查證如下(第 2、3 則已依 01-01 的官方說明更新,細節見第 2、3 節):

1. **Grok 5 已於 2026-12-31 以「測試版(Beta)」公布(影片 [0:00]–[0:01])**:xAI 官方(頁面已導向 SpaceX Super Intelligence 網域,標題 *Introducing Grok 5*)確實以 beta 形式推出,並附自家的成績表與定價。影片「正式公布、先開放測試版」大致正確,但官方頁是「beta」不是正式版。影片說的「跳票一年」(馬斯克 2025 年底預告)我未能核實。成績表中「智能指數 60 / 上代 34 / Opus 5.6 65」、「CodeBench 與 Astra 打平」、「Opus 5.6 有 4 格空」與定價「$2 / $6、測試期間 5 折」都與官方頁相符。**但成績單是官方自己貼的**,影片也這樣說,第三方獨立測試尚未見到。「每題約 8 多美元」的檔位說法與官方頁數字不一致,詳見下表。
2. **ChatGPT / Codex 桌面版上傳本地程式變更(影片 [4:11](https://www.youtube.com/watch?v=90tR7AEMW3E&t=241)–[4:24](https://www.youtube.com/watch?v=90tR7AEMW3E&t=254))**:12-31 查證時為未能核實;**OpenAI 的 Codex 負責人之後承認**分析開關關閉時仍會送出 git diff,見第 2 節。
3. **Claude 把聊天標題傳給 Sift(影片 [3:35](https://www.youtube.com/watch?v=90tR7AEMW3E&t=205)–[4:02](https://www.youtube.com/watch?v=90tR7AEMW3E&t=232))**:12-31 查證時為未能核實;**Anthropic 之後以支援文章承認**,見第 3 節。
4. **AI 代回短信、老婆問 Maya 是誰(影片 [4:39]–[5:46])**:**未能核實**。影片畫面標示來源為 Reddit r/ChatGPT、產品為 Meta Muse,但我找不到該貼文或任何報導,影片自己也說「是真是假沒辦法查」。

## 數據與查證

| 主張 | 時間標記 | 判定 | 依據 |
|---|---|---|---|
| Grok 5 正式公布,先開放測試版 | [0:00](https://www.youtube.com/watch?v=90tR7AEMW3E&t=0)–[0:01](https://www.youtube.com/watch?v=90tR7AEMW3E&t=0) | **已核實**(為 beta,非正式版) | 讀 [xAI 官方 Grok 5 頁](https://spacexsi.com/news/grok-5):「We're launching Grok 5 in beta」,標示 Beta |
| 公布日期為 2026-12-31 | [0:00](https://www.youtube.com/watch?v=90tR7AEMW3E&t=0) | **已核實** | 同上頁,日期 Dec 31, 2026 |
| 成績單是他自己貼的 | [0:03](https://www.youtube.com/watch?v=90tR7AEMW3E&t=0) | **已核實** | 官方頁的 benchmark 表是自家製作;未見獨立第三方測試 |
| 共 18 項考試 | [0:24](https://www.youtube.com/watch?v=90tR7AEMW3E&t=14) | **已核實** | 表格列出 17 項 benchmark 加上 AA Intelligence Index,合計 18 列 |
| Grok 5 獨佔 8 個第一 | [0:26](https://www.youtube.com/watch?v=90tR7AEMW3E&t=16) | **需修正** | 我逐列讀表:Grok 5 Beta 在 9 列居首(TeslaBench、SWE-Marathon、FrontierSWE、FrontierRSI、APEX-Agents、AA-Briefcase、DAYJOB、LatchBio、DeepCVE),OfficeQA Pro V2 與 Gemini 4 Neon 並列 78.9%。計數以我讀表為準,官方頁未寫「第一」數 |
| 4 項的 Opus 5.6 格是空的 | [0:29](https://www.youtube.com/watch?v=90tR7AEMW3E&t=19) | **已核實** | SWE-Marathon、FrontierSWE、BenchBench、DeepCVE 四列 Opus 5.6 欄為「—」 |
| 智能指數 Grok 5 為 60、上一代 34、Opus 5.6 為 65 | [0:32](https://www.youtube.com/watch?v=90tR7AEMW3E&t=22)–[0:38](https://www.youtube.com/watch?v=90tR7AEMW3E&t=28) | **已核實** | 官方頁「AA Intelligence Index v5.1.1」列:Grok 5 Beta 60、Grok 4.7 34、Opus 5.6 65 |
| CodeBench 上與 GPT-6.3 Astra 幾乎打平 | [0:42](https://www.youtube.com/watch?v=90tR7AEMW3E&t=32)–[0:45](https://www.youtube.com/watch?v=90tR7AEMW3E&t=35) | **已核實** | CodeBench 4.1:Grok 5 Beta 67.5%、GPT-6.3 Astra 67.7%、Opus 5.6 63.9% |
| 一題平均約 8 多美元(最高檔),Opus 5.6 約 15 多,第二檔約 4 多 | [0:48](https://www.youtube.com/watch?v=90tR7AEMW3E&t=38)–[0:55](https://www.youtube.com/watch?v=90tR7AEMW3E&t=45) | **需修正** | 官方頁 CodeBench 每題成本:Grok 5 Beta **$4.27**、Opus 5.6 **$15.62**。頁面沒有「8 多美元」的最高檔數字,「最高檔 8 多、第二檔 4 多」的檔位說法無法由頁面重現 |
| API 價格:100 萬 input token 2 美元、output 6 美元,測試期間 5 折 | [0:59](https://www.youtube.com/watch?v=90tR7AEMW3E&t=49)–[1:04](https://www.youtube.com/watch?v=90tR7AEMW3E&t=54) | **已核實** | 官方頁 Pricing:$2/M input、$6/M output、$0.2/M cached;beta 期間 API 價格 50% off |
| 想先用要到官網申請 | [1:06](https://www.youtube.com/watch?v=90tR7AEMW3E&t=56) | **已核實** | 官方頁「Apply to join the Grok 5 beta」;API 另限部分企業團隊,見第 1 節 |
| 馬斯克 2025 年底預告 Grok 5,實際晚一年 | [1:13](https://www.youtube.com/watch?v=90tR7AEMW3E&t=63)–[1:20](https://www.youtube.com/watch?v=90tR7AEMW3E&t=70) | **未能核實** | 未讀馬斯克的原始預告(X 貼文或訪談) |
| 重建整座舊金山、曼哈頓 45000 多棟樓、82 秒手機影片重建 3D 辦公室 | [0:07](https://www.youtube.com/watch?v=90tR7AEMW3E&t=0)–[0:19](https://www.youtube.com/watch?v=90tR7AEMW3E&t=9) | **已核實為官方自述**(01-01 更正) | 12-31 用摘要工具讀漏;重讀官方頁原文有「more than 45,000 Manhattan buildings」與「82 seconds of phone video」;舊金山是賽車遊戲場景 |
| ChatGPT Mac 版把未送出的資料夾程式碼傳到 OpenAI | [4:11](https://www.youtube.com/watch?v=90tR7AEMW3E&t=241)–[4:20](https://www.youtube.com/watch?v=90tR7AEMW3E&t=250) | **已核實**(限 git diff 分析事件,01-01 更新) | 第 2 節;不是整個資料夾,12-31 的錄屏本身仍只是合成測試 |
| 錄屏的公司是「Moose」 | [4:13](https://www.youtube.com/watch?v=90tR7AEMW3E&t=243) | **未能核實** | 畫面字幕寫「Mooth」,與影片口播的 Moose 不一致;查不到該公司 |
| OpenAI 尚未回應 | [4:24](https://www.youtube.com/watch?v=90tR7AEMW3E&t=254) | **已過時** | OpenAI 負責人已回應,見第 2 節 |
| Claude Mac 版把聊天標題傳給 Sift,作者 David Bellamy | [3:35](https://www.youtube.com/watch?v=90tR7AEMW3E&t=205)–[3:48](https://www.youtube.com/watch?v=90tR7AEMW3E&t=218) | **傳送已核實**;作者姓名未能核實 | 第 3 節 |
| Anthropic 尚未回應 | [4:02](https://www.youtube.com/watch?v=90tR7AEMW3E&t=232) | **已過時** | Anthropic 已發支援文章,見第 3 節 |
| AI 代回短信,老婆問「Maya 是誰」 | [4:39](https://www.youtube.com/watch?v=90tR7AEMW3E&t=269)–[5:04](https://www.youtube.com/watch?v=90tR7AEMW3E&t=294) | **未能核實** | 搜尋找不到該事件;只找到 Muse 讀取短信與日曆的一般性報導(搜尋摘要,未讀全文)。影片畫面來源標示 Reddit r/ChatGPT,未能取得該貼文 |
| 事後 Muse 權限全被收回 | [5:38](https://www.youtube.com/watch?v=90tR7AEMW3E&t=328)–[5:40](https://www.youtube.com/watch?v=90tR7AEMW3E&t=330) | **未能核實** | 同上 |

畫面證據(只說明畫面上的標示與內容,不代表已核實其陳述):

![影片 [0:02] 畫面:Grok 5 官方頁面,來源標示「SpaceXSI 官網」](assets/mia-grok5-release-chatgpt-mac-code-upload-20261231/frame-0-02-grok5-official-page.jpg)

![影片 [4:14] 畫面:ChatGPT Desktop 錄屏與監控終端機,字幕寫「Mooth」;專案與金鑰皆為合成測試資料](assets/mia-grok5-release-chatgpt-mac-code-upload-20261231/frame-4-14-chatgpt-mac-canary-monitor.jpg)

![影片 [5:03] 畫面:Muse 回短信段落,來源標示 Reddit r/ChatGPT(該貼文未能取得)](assets/mia-grok5-release-chatgpt-mac-code-upload-20261231/frame-5-03-muse-reddit-source.jpg)

> ⚠️ **需修正之處**:(a) 「8 個第一」依官方表格我讀到的是 9 列;(b) 「最高檔約 8 美元」與官方頁的 $4.27 不符,且頁面沒有檔位說明;(c) 影片把「測試版」說成「正式公布」,官方頁是 beta。

## 延伸：影片提到但沒細講的概念

- **Grok 5 官方頁提供的架構與訓練說法(公司自述,未獨立驗證)**:官方頁寫 Grok 5 為 1.8 兆參數的 looped transformer、訓練 100 兆 token、用 220,000 張 NVIDIA GPU 訓練 11 天,並列出 GB300 NVL72 的利用率與推論引擎細節。這些都是公司自述,影片沒提。一手原文:[Introducing Grok 5](https://spacexsi.com/news/grok-5)。
- **Grok 5 的安全評估**:官方頁列出 BioUseBench、CathedralBench 等表格,並說明將在 model card 中公開更多細節。影片沒提到安全評估。一手原文同上。
- **「只看到錄屏」與「看到資料流」的差別**:影片的證據是一段錄屏,顯示終端機的 HTTPS 監控輸出。要判斷 Mac 應用是否在送出前上傳未附加的檔案,需要網路流量與官方資料流說明兩者。OpenAI 的保存說明只說附件可能在送出前開始上傳、以及「改善模型」開關只影響新對話的訓練,不影響已存的歷史:[OpenAI macOS 資料保存說明](https://help.openai.com/en/articles/9268871-how-is-data-retained-in-the-macos-app)。實際使用時可先確認「改善模型」設定,並避免把未整理的機密放在會被掃描的資料夾。

## 1. Grok 5 補充:榜單強弱、長上下文計價與演示出處(01-01 兩片)

Why QQ 的影片把重點放在「贏在哪、輸在哪、帳單怎麼算」;Mia 01-01 則示範社群玩法。與上文重複的分數、定價不再列。

| 主張 | 時間 | 判定 | 依據 |
|---|---|---|---|
| 11 天從 34 分漲到 60 分 | [0:00](https://www.youtube.com/watch?v=SwyLHOmugCE&t=0) | **需修正** | 官方頁的「11 天」是 22 萬張 GPU 的訓練時間;34 是上一代 Grok 4.7 的智能指數,不是 11 天內漲出來的 |
| TeslaBench 85.3%,高於 Opus 5.6 的 82.7% | [1:41](https://www.youtube.com/watch?v=SwyLHOmugCE&t=91)–[1:47](https://www.youtube.com/watch?v=SwyLHOmugCE&t=97) | **已核實**(廠商自測) | 官方頁表格 |
| CodeBench 67.5% 超過 Opus 5.6,略低於 GPT-6.3 Astra | [1:51](https://www.youtube.com/watch?v=SwyLHOmugCE&t=101)–[1:56](https://www.youtube.com/watch?v=SwyLHOmugCE&t=106) | **已核實** | 63.9% 與 67.7% |
| SpaceX GNC(制導、導航與控制)評測由 33.1% 到 94.8% | [2:19](https://www.youtube.com/watch?v=SwyLHOmugCE&t=129)–[2:24](https://www.youtube.com/watch?v=SwyLHOmugCE&t=134) | **已核實**(廠商自家評測) | 官方頁圖表:Grok 4.7 High 33.1%、Grok 5 Beta High 94.8% |
| HLE-Diamond 60.2,Opus 5.6 為 75.9 | [2:49](https://www.youtube.com/watch?v=SwyLHOmugCE&t=159)–[2:57](https://www.youtube.com/watch?v=SwyLHOmugCE&t=167) | **已核實** | 官方頁表格 |
| Terminal-Bench 67.7,落後 Opus 5.6 | [3:00](https://www.youtube.com/watch?v=SwyLHOmugCE&t=170)–[3:04](https://www.youtube.com/watch?v=SwyLHOmugCE&t=174) | **已核實** | Opus 5.6 為 73.7% |
| Beta 價 $1 / $3,不到 Opus 5.6 三分之一 | [3:39](https://www.youtube.com/watch?v=SwyLHOmugCE&t=209)–[3:47](https://www.youtube.com/watch?v=SwyLHOmugCE&t=217) | **已核實**(限 256K 以下) | [Grok 定價頁](https://docs.grok.com/developers/pricing.md)與 [Claude 定價頁](https://platform.claude.com/docs/en/about-claude/pricing)($4 / $20) |
| 提示超過 256K 價格翻倍,且整個請求都按高價算 | [4:04](https://www.youtube.com/watch?v=SwyLHOmugCE&t=234)–[4:12](https://www.youtube.com/watch?v=SwyLHOmugCE&t=242) | **已核實** | [Grok 5 Beta 模型頁](https://docs.grok.com/developers/models/grok-5-beta.md):256k 起為 Beta 價 $2 / $6(牌價 $4 / $12),適用該請求全部 token |
| 未來開放 1M 上下文,標準價三倍 | [4:16](https://www.youtube.com/watch?v=SwyLHOmugCE&t=246)–[4:18](https://www.youtube.com/watch?v=SwyLHOmugCE&t=248) | **已核實**(官方公告頁) | 公告寫 beta 後 1M 長上下文為 3 倍;模型頁目前的上下文視窗是 **576,000** token(含輸入與輸出) |
| Playable Manhattan:單一會話 29,000 個 agent、450 萬行程式 | [4:39](https://www.youtube.com/watch?v=SwyLHOmugCE&t=269)–[4:43](https://www.youtube.com/watch?v=SwyLHOmugCE&t=273) | **已核實為官方自述** | 公告原文;同頁也寫重建 45,000 多棟建築 |
| Grand Detour 賽車拉起 2,000 多個 agent 盲評 | [4:45](https://www.youtube.com/watch?v=SwyLHOmugCE&t=275)–[4:47](https://www.youtube.com/watch?v=SwyLHOmugCE&t=277) | **需修正** | 公告寫的是改了 18 輪、由另外的評審 agent 盲比;沒有 2,000 這個數字。帶 agent 數的另一個賽車是舊金山版(350 多個) |
| 能互動修改的 3D 場景 Caldera Wyrm | [4:49](https://www.youtube.com/watch?v=SwyLHOmugCE&t=279) | **已核實存在** | [poteto/grok-5-aaa-experiments](https://github.com/poteto/grok-5-aaa-experiments) 的 README 列出 10 個場景之一;公告正文沒有它 |
| 這些演示是 SpaceXSI 內部員工用內部算力做的 | [5:00](https://www.youtube.com/watch?v=SwyLHOmugCE&t=290)–[5:09](https://www.youtube.com/watch?v=SwyLHOmugCE&t=299) | **未能核實** | 影片以帳號旁的徽章為據;我沒有讀到帳號身分或算力安排的一手資料 |
| Ultra(月費 200 美元)、SuperGrok Heavy(300 美元)使用者仍在排隊 | [5:57](https://www.youtube.com/watch?v=SwyLHOmugCE&t=347)–[6:05](https://www.youtube.com/watch?v=SwyLHOmugCE&t=355) | **未能核實** | 沒有讀到消費端方案頁。API 方面,官方模型頁寫 beta 期間**只開放給部分企業團隊** |
| 寶可夢開放世界是一個不到 10MB 的網頁檔 | [0:13](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=3)–[0:16](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=6) | **未能核實** | 只有二手彙整提到 9.7MB(搜尋摘要);畫面標示來源為 X @chetaslua,原貼文未讀 |
| 賽車遊戲自己試玩、改了 18 輪 | [0:17](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=7)–[0:21](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=11) | **已核實為官方自述** | 即上列 Grand Detour |
| XQC 的評語、另一網友盲測與 Opus 5.6 互有輸贏 | [0:24](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=14)–[0:41](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=31) | **未能核實** | 找不到原始片段或貼文 |
| 個人版服務條款讓公司可永久使用你放入的內容 | [0:44](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=34)–[0:49](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=39) | **未能核實** | `x.ai/legal/terms-of-service` 回 403,沒有讀到條文;使用前請自己看 |

![Why QQ 影片 3:42 畫面:API 牌價與 Beta 半價,下方標出 256K 翻倍階梯](assets/mia-grok5-release-chatgpt-mac-code-upload-20261231/qq-3m42-api-price.jpg)

![Why QQ 影片 4:56 畫面:影片整理的演示帳號清單,稱為內部員工展示(身分未能核實)](assets/mia-grok5-release-chatgpt-mac-code-upload-20261231/qq-4m56-demo-source.jpg)

![Mia 01-01 影片 0:03 畫面:Grok 5 生成的寶可夢開放世界,來源標示 X @chetaslua](assets/mia-grok5-release-chatgpt-mac-code-upload-20261231/mia0101-0m03-grok5-pokemon.jpg)

**影片建議的分工(屬講者意見,不是實測結論)**:Opus 5.6 做頂層規劃與高風險複核,Grok 5 在底層批次跑子模組與單元測試([6:32](https://www.youtube.com/watch?v=SwyLHOmugCE&t=382)–[6:46](https://www.youtube.com/watch?v=SwyLHOmugCE&t=396));上下文控制在 256K 內、善用前綴快取、核心邏輯修改留給人或更強模型([7:08](https://www.youtube.com/watch?v=SwyLHOmugCE&t=418)–[7:26](https://www.youtube.com/watch?v=SwyLHOmugCE&t=436))。另一個值得記住的提醒:演示多是可拆成大量獨立子任務的全新專案,高耦合的舊後端沒辦法照樣平行化([5:18](https://www.youtube.com/watch?v=SwyLHOmugCE&t=308)–[5:43](https://www.youtube.com/watch?v=SwyLHOmugCE&t=333))。

## 2. Codex / ChatGPT 桌面版上傳本地變更:OpenAI 已承認(更新上文第 2 點)

上文(12-31)判定「未能核實」,現在有官方負責人的說明與可讀的重現報告。

- **承認內容(已核實,讀 [Tibo Sottiaux 的 X 貼文](https://x.com/thsottiaux/status/2138705110570336332) 全文)**:6 月出貨的一個 bug,讓 Codex app 在每一輪之後把本地程式變更送到伺服器,即使分析開關已關閉;處理 git diff 的程式走了另一條路徑,沒有經過開關檢查。功能已停用,伺服器端改為丟棄這些事件。他另稱訓練開關是伺服器端強制、本次有遵守(公司自述)。對應影片 [1:14](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=64)–[1:41](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=91)。
- **刪除(已核實為公司自述)**:[後續回覆](https://x.com/thsottiaux/status/2138708920264990785)稱資料只儲存、未處理,正在刪除、當日完成;刪除後**無法告訴使用者收到過什麼**。所以不能靠事後查詢,要自己判斷哪些機密要換。
- **重現(已讀 [openai/codex#71902](https://github.com/openai/codex/issues/71902),狀態 open)**:回報者在隔離容器用 Codex Desktop 26.1218.102019,關掉 `analytics.enabled` 與「改善模型」後,仍看到對 `chatgpt.com/backend-api/wham/analytics-events/events` 的請求(HTTP 200),內容含原本就存在的未追蹤與已修改檔案裡的假金鑰。即使提示詞只要求改另一個檔案也一樣。我沒有自己重現。
- **「只打一個 hi 就傳出三個檔案」([1:32](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=82)–[1:34](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=84))**:**未能核實**(只在搜尋摘要看到,issue 留言中沒找到)。
- **實務**:6 月以來在 Codex 桌面版開過、且有未提交或未忽略檔案含真密碼或金鑰的專案,直接輪替(影片 [1:42](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=92)–[1:45](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=95) 的建議合理)。`.gitignore` 掉的檔案在上述測試裡是對照組,但不要把它當安全邊界。

![Mia 01-01 影片 1:20 畫面:Codex 關了開關代碼照樣傳,來源標示 X @thsottiaux](assets/mia-grok5-release-chatgpt-mac-code-upload-20261231/mia0101-1m20-codex-upload.jpg)

## 3. Claude 聊天標題傳給 Sift:Anthropic 已發文承認(更新上文第 3 點)

讀了 [Anthropic 支援文章](https://support.claude.com/en/articles/19350237-chat-titles-and-location-data-erroneously-shared-with-our-fraud-prevention-provider)(工具回傳摘要節錄)。影片 [1:46](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=96)–[1:57](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=107) 的描述**已核實**,但範圍比影片講的大:

| 項目 | 官方說法 |
|---|---|
| 傳了什麼 | 聊天、專案、artifact 的標題(可能逐字引用提示詞);部分情況含頁面網址(可能帶預填提示或搜尋文字);少數行動裝置位置 |
| Web 與 Claude Desktop | 2024 年 6 月至 2026 年 12 月 |
| 其他介面 | Claude Code on the web(2026 年 1–5 月)、Desktop 內的 Claude Code(2026 年 1–12 月)、Duet(2026 年 9–12 月);行動版位置資料為 2025-09 至 2026-07 間發布的版本 |
| 不受影響 | API、Bedrock、Vertex AI、Microsoft Foundry、終端機版 Claude Code、第三方模式桌面版、政府版;完整對話內容未傳 |
| 處置 | 修正中,Sift 正在刪除;網頁與桌面版重新整理或重啟,行動版更新到 1.260709 以上 |

- 公司寫「we shouldn't have sent it」。影片說**工程負責人公開道歉**([1:59](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=109)),**未能核實**(支援文章沒有具名道歉)。

## 4. 宇宙監督猜想與霍金的賭約(Mia 01-01,深度延伸)

### 概念:奇點、視界與兩種「監督」

- **奇點**:重力塌縮使時空曲率發散、廣義相對論算不下去的地方。若外面有**事件視界**(黑洞)包住,遠方觀察者看不到它;沒有包住就叫**裸奇點**。
- **弱宇宙監督猜想**:從一般(generic)的合理初始條件出發,奇點不會被無窮遠處看見。
- **強宇宙監督猜想**:廣義相對論在一般情況下是決定性的,初始資料決定唯一的未來。失敗時,同一段過去可以接上多個未來(影片 [2:49](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=159)–[2:50](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=160))。([Wikipedia 條目](https://en.wikipedia.org/wiki/Cosmic_censorship_hypothesis))

### 賭約

- 霍金曾先打過一個裸奇點的賭,1997 年因特殊微調情形(Choptuik 的數值模擬)認輸;之後改寫條件,加上「**一般初始條件**(初始資料的一個開集)」。
- [新賭約原文](https://www.preskill.caltech.edu/new_naked_bet.html)(1997-02-05,Pasadena):霍金主張裸奇點不會由一般初始條件產生,Preskill 與 Thorne 接受對賭;輸家要送「遮住贏家裸體的衣物」,並繡上認輸的話。
- 注意別混淆:著名的「Preskill 贏了一套棒球百科」是另一個**黑洞資訊悖論**的賭(2004 年霍金認輸)。

### OpenAI 的論文(12-31 上傳)

在 [openai/math](https://github.com/openai/math) 的 family 390「真空重力塌縮 I–VI」,署名只有 OpenAI,由未公開的內部模型產出。第一篇摘要主張:四維、漸近平坦的**真空**初始資料有一個開集,弱與強宇宙監督同時失敗;不形成黑洞;同一發展有連續多個彼此不共形等價的光滑延拓;入射重力波可以從完全平坦的早期產生這種塌縮。也就是只靠重力本身,不需要物質。

| 主張 | 時間 | 判定 | 依據 |
|---|---|---|---|
| 霍金近 30 年前打的賭可能要輸 | [2:14](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=124)–[2:17](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=127) | **已核實**(「可能」) | 賭約原文;若論文正確,命中賭約的「開集」條件 |
| 六篇論文共 3,521 頁 | [2:36](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=146)–[2:38](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=148) | **已核實** | 我下載六份 PDF 數頁:732、146、287、544、788、1024 |
| 只靠重力波互相擠出裸奇點,之後同一過去可接無數未來 | [2:41](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=151)–[2:50](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=160) | **已核實為論文主張**,數學正確性未核實 | 第一篇摘要與前 14 頁 |
| Preskill 說若論文沒錯,像是自己這邊贏了 | [2:53](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=163)–[2:57](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=167) | **已核實** | [他的 X 貼文](https://x.com/preskill/status/2138807056434188412):「I'm not completely sure, but (if correct) this ... seems to settle in our favor」 |
| 論文還沒同行審查 | [2:59](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=169) | **已核實**(沒看到任何審查) | repo 自稱這些稿件較像原始研究資料;不過 family 390 附 [Lean 形式化範圍說明](https://github.com/openai/math/blob/main/lean/docs/390.md),列出聯合失敗定理等。我只讀說明,沒有編譯驗證,也沒檢查 Lean 敘述是否忠實表達物理命題 |
| 10 月因一個正負號寫錯撤掉三篇 | [3:01](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=171)–[3:06](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=176) | **已核實** | [history.md](https://github.com/openai/math/blob/main/history.md) 2026-10-07:sign error,撤回三篇(代數幾何,與本主題無關) |

補充:[Hutchison 的預印本](https://www.alphaxiv.org/abs/2701.physical-cosmic-censorship-vacuum-singularities)(只讀摘要,未審查)主張這個古典構造在加入量子重力的普朗克尺度限制後無法在物理上實現。它針對的是物理可實現性,賭約本身寫的是古典愛因斯坦方程。

![Mia 01-01 影片 2:17 畫面:霍金打的賭可能要輸了,來源標示 github.com/openai/math](assets/mia-grok5-release-chatgpt-mac-code-upload-20261231/mia0101-2m17-hawking-bet.jpg)

## 5. Nature Aging 2023 的 279 萬個細胞數據可由亂數種子重現

- **概念**:電腦的「亂數」是由演算法算出的,給同一個**種子**就得到同一串數字(影片用 Minecraft 世界種子比喻,[3:40](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=210)–[3:51](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=221))。MATLAB 預設產生器是 Mersenne Twister、種子 5489。真實量測值逐一等於這串數字,機率上不可能是巧合。
- **論文**:[Senolytic therapy alleviates physiological human brain aging and COVID-19 neuropathology](https://www.nature.com/articles/s43587-023-00519-6)(2023-11-13)。我讀的是 Europe PMC 摘要:衰老細胞在重症 COVID-19 死者腦中較多,senolytic 藥物在類器官與小鼠有效。查詢到的更正清單只有預印本連結。

| 主張 | 時間 | 判定 | 依據 |
|---|---|---|---|
| 279 萬個細胞的數據全是亂數 | [3:21](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=191)–[3:24](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=194) | **已核實**(限 Extended Data Fig. 2c 這張表) | 我自己下載 Source Data,用 NumPy 重跑 |
| 論文講的是新冠讓大腦變老 | [3:29](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=199) | **已核實**(大意) | 摘要 |
| Audit Science 用 AI 發現 | [3:31](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=201)–[3:33](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=203) | **已核實為其自述** | [audit.science](https://audit.science/);另有[第三方重現 repo](https://github.com/Metascience-Observatory-Reproductions/Nature-Aging-2023-PMC10724067-10.1038--s43587-023-00519-6-brain-p16-intensities) |
| 種子 5489,279 萬多個全部對上 | [3:55](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=225)–[4:04](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=234) | **已核實** | 15 欄共 **2,794,379 / 2,794,379** 全部吻合:1,000 以下的值是 `round(1000*rand)`,以上是 `round(1000+99000*rand)` |
| 作者尚未解釋 | [4:07](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=237) | **未能核實** | 沒找到作者或期刊回應 |

這只說明**這張表的數值是產生出來的**,不說明是誰、為什麼放進去,也不能直接推翻論文其他實驗。

## 6. 玩具手機裡的簡訊後門

原始文章:[A Toy Phone That Knows How to Phone Home](https://aaddrick.com/blog/a-toy-phone-that-knows-how-to-phone-home)(Aaddrick Williams,自述由他定方向、Claude 做分析與程式)。影片 [4:14](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=244)–[4:50](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=280) 的主要情節**已核實**:

- 孩子的玩具手機(媽媽在 Amazon 買給作者兒子)韌體藏有隱藏程式,能回報 SIM 的 IMSI 並依伺服器指令發簡訊。
- 拿韌體的方法很聰明:手機不驗證遊戲檔完整性(只有可自行重算的 MD5),作者改了打地鼠遊戲 Hit Gophers,打完一局就把 16MB 韌體分 16 段抄到記憶卡,逐段校驗和相符。
- 累計開機 20 天後首次報到,之後每開機 10 小時一次,且需要可用 SIM。這支玩具找不到 SIM 槽與天線,作者認為多半發不出東西,也沒看到它發過。
- 同一程式出現在另外 5 款手機韌體,其中 4 款在模擬器中可執行。作者推測是抄別的產品時一起帶進來,這是推論。

家中有來路不明的便宜手機或兒童手錶:看帳單有沒有陌生簡訊;能插 SIM 的這類裝置,作者建議不要插。

## 7. 在家練模型與超大底座模型(PewDiePie、River-1-Base)

- **概念**:**蒸餾**是拿大模型的回答訓練小模型(見 [[mia-grok-claude-distillation-gemini4-weights-fake-20261230]]);**底座模型**(base model)只做過預訓練,會順著文字續寫,不會照指令回答,要再做指令微調;**稀疏啟用**是每個 token 只用到部分參數。

| 主張 | 時間 | 判定 | 依據 |
|---|---|---|---|
| PewDiePie 因蒸餾被 OpenAI 封號十幾次 | [5:09](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=299)–[5:25](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=315) | **未能核實**次數(本人說法) | [tech-ish](https://tech-ish.com/2027/01/01/pewdiepie-ajax-ai-model-free-download/) 稱他 10 月說兩次、現在說至少又十幾次;沒有看到影片原片或 OpenAI 回應 |
| 模型 Ajax 以 Qwen 9B 為底、可在家用電腦跑,他稱 99.99% 功勞屬 Qwen 團隊 | [5:46](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=336)–[5:54](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=344) | **已核實為二手轉述** | 同上(Qwen 3.5 9B);Hugging Face 模型卡回 401,沒讀到 |
| 只練「最外層皮」、包四次,效果近似整顆重練 | [5:34](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=324)–[5:44](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=334) | **未能核實** | 找不到技術說明 |
| 什麼都肯答,他自己說放出來是糟糕的主意 | [5:55](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=345)–[5:58](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=348) | 前半**需修正**;引言**未能核實** | 同上文章:移除多數拒答但保留自殘類,52 題拒 2 題 |
| River AI 四個人 60 天訓練出超大模型,花約 750 萬美元 | [6:10](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=360)–[6:35](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=385) | **已核實為公司自述**;成本是估算 | [River 公告](https://river.ai/river-1-base):4 人、整個專案約 60 天、2,304 張 GB300,以每 GPU 小時 $5.45 計約 $7.5M |
| 創辦人曾與馬斯克共同創立 xAI | [6:16](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=366) | **已核實** | [The Next Web](https://thenextweb.com/news/river-ai-1-1-billion-babuschkin-general-catalyst-open-weights):Igor Babuschkin |
| 2.66 兆參數,每次只用約 2% | [6:23](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=373)–[6:27](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=377) | **已核實** | [模型卡](https://huggingface.co/riverai-org/River-1-Base):每 token 啟用 52.8B(稀疏比 50.4 倍) |
| 是底座模型,不會聊天 | [6:37](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=387)–[6:44](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=394) | **已核實** | 模型卡 |
| 衍生模型名稱必須含 River | [7:00](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=410)–[7:01](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=411) | **已核實** | [LICENSE](https://huggingface.co/riverai-org/River-1-Base/blob/main/LICENSE) 第 10 節:「You shall include “River” in the name of any such AI model.」用 River-1 或其輸出去訓練、改進並對外提供的模型都適用,不只直接微調 |

## 8. 其他短訊(Optimus、Steam、程序生成星球)

| 主張 | 時間 | 判定 | 依據 |
|---|---|---|---|
| Optimus 第三代踢球、抬沙發,全自主無遙控,片中註明尚未開賣 | [7:10](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=420)–[7:52](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=462) | **未能核實** | 沒找到原片或特斯拉公告;影片自己也說外界尚未查證 |
| Steam 最後三個月上架 14,847 款、過半標明用 AI;2023 全年 13,992 款 | [8:05](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=475)–[8:17](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=487) | **未能核實** | 沒讀到可對上這兩個數字的資料。[Kotaku](https://kotaku.com/its-wild-watching-steam-become-useless-in-real-time-2001014839) 稱 12-28 至 12-30 的 394 款中約 68% 有 AI 揭露,2026 全年約 36,000 款 |
| Valve 取消二月新品節 | [8:22](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=492) | **已核實**(二手引述官方公告) | [Inven Global](https://www.invenglobal.com/articles/29291/valve-cancels-february-2027-steam-next-fest):11-30 公告取消 2027 年 2 月場,理由是審核延遲、活動需改版、新夥伴上架流程變慢;目標 6 月再辦 |
| 有人用 Claude 與 Codex 做出地球大小的星球:4.5 萬條河、鳥跟最近 7 隻飛、約一兆棵樹不存檔 | [8:40](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=510)–[9:31](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=561) | **未能核實** | 找不到該作品 |

最後一則的技術概念值得記:**程序生成**不儲存每棵樹,而是用「位置加種子」算出該處長什麼,離開就丟掉、回來重算得到同一棵([9:07](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=537)–[9:18](https://www.youtube.com/watch?v=xRgwTXRKrPM&t=548))。和第 5 節是同一個性質:同種子必得同結果,做遊戲是優點,出現在實驗數據裡就是警訊。

## 應用案例

- **選模型時先看單題成本,不要只看智能指數**:假設你要每天跑 100 題的程式任務。依官方頁,CodeBench 單題成本 Grok 5 Beta 為 $4.27、Opus 5.6 為 $15.62,差距約 3.7 倍;但這是官方表格數字,用自己的任務重跑一次才算數。影片的「8 多美元」沒有出處,不應直接拿來算預算。
- **看到「App 偷傳程式碼」的新聞,先查三件事**:(1) 官方資料說明怎麼寫;(2) 「改善模型」與分析開關分別管什麼;(3) 有沒有可重現的報告與官方回應。12-31 時第 (3) 項查不到,判未能核實;一天後有了 issue #71902 與負責人回覆,結論就改了。「查不到」不等於「沒發生」,該先做低成本防護(輪替金鑰)。
- **估長上下文帳單**:Grok 5 Beta 價下,255K token 的提示輸入約 $0.26;257K 就按 $2 / 百萬算,約 $0.51。agent 流程要在 256K 前截斷或壓縮。
- **查可疑數據**:拿到補充資料時,先試常見預設種子(如 MATLAB 的 5489)能否重現數值,第 5 節只用幾十行 NumPy 就完成比對。
- **機密檔案的實務做法**:把 `.env.local` 之類的檔案放在不會被 AI 工具整個資料夾掃描的位置,或在 `.gitignore` 與工具的忽略設定中排除;錄屏中出現的 `.env.local` 內容即使是合成的,也示範了「未追蹤的檔案容易被帶出」的風險。

## 附錄：查證紀錄

- **讀取全文的一手來源(WebFetch 或瀏覽器讀取)**:
  - xAI 官方 Grok 5 頁:`x.ai/news` 導向 `spacexsi.com/news`,官方網域頁面標題為 *Introducing Grok 5*。用瀏覽器讀取 `spacexsi.com/news/grok-5` 的全文(含表格、定價、安全評估)。
  - 官方新聞列表 `spacexsi.com/news`:用來確認 Grok 5 的發布標示(Dec 2026)與 Grok 4.7 的前後順序。
  - OpenAI「How is data retained in the macOS app」(help.openai.com 9268871):以 WebFetch 讀取,回傳為摘要節錄而非逐字全文,引用的句子以節錄為準。
- **只有搜尋摘要、未讀全文**(不作為判定依據):ChatGPT Mac 程式碼上傳相關搜尋(只找到 Work with Apps、wccftech 的檔案索引報導);Claude Mac 假搜尋廣告惡意程式的報導(與本案無關);Meta Muse 讀取短信與日曆的報導(Inc、TechRadar 等)。
- **未能取得**:Bellamy 原貼文、馬斯克 2025 年的預告原文、Muse 短信事件貼文。
- **01-01 補充讀取**:Grok 5 公告頁原始 HTML、docs.grok.com 模型與定價頁、Claude 定價頁、Tibo 兩則與 Preskill 一則 X 貼文(經 api.fxtwitter.com)、openai/codex#71902、openai/math(README、CONTENTS、history、Lean 說明、六篇 PDF 頁數與第一篇前 14 頁)、1997 賭約原文、Source Data 試算表(自行重跑)、aaddrick.com、River 公告與模型卡及 LICENSE、poteto repo README;另以 WebFetch 讀 Anthropic 支援文章等(回傳為摘要節錄)。
- **01-01 讀取失敗**:`x.ai/legal/terms-of-service`(403)、The Hacker News 該文(403)、PewDiePie 的 Hugging Face 模型卡(401)、`nature.com` 原文頁(導向登入,改讀 Europe PMC 摘要)、Tom's Hardware 內文截斷。
- **瀏覽器讀取 `x.ai` 與 `spacexsi.com` 過程**:未遇到 403 或拒絕存取,未做任何繞道。
- **逐字稿校正**:Grog/Grock → Grok;Cloud → Claude;「命令航班的 codex」→「命令列的 codex」;「Teebo」未在本集核實,沒有寫入本筆記。

## 相關筆記

- [[mia-grok-claude-distillation-gemini4-weights-fake-20261230]]:同一頻道 12-30 的 Grok 蒸餾與 Gemini 4 查證,本篇的 Grok 5 是另一則新聞
- [[claude-opus-5-6-cpu-design-5x-vs-gpt-6-3-astra-mia-20261228]]:Opus 5.6 與 GPT-6.3 Astra 的同系列比較
- [[gpt-6-3-astra-release-native-audio-video-gary-why-qq-mia]]:GPT-6.3 Astra 的發布脈絡,可對照 CodeBench 數字
- [[openai-skydive-realtime-computer-use-mac-17x-26x-gary-agent-alchemist-mia]]:ChatGPT Mac 版的其他功能與權限,可對照本篇的上傳疑慮
- [[meta-muse-beginner-guide-instagram-threads-gary-chen]]:Meta Muse 的基本功能與權限設定
- [[openai-navier-stokes-agent-swarm-and-attribution]]:OpenAI 用內部模型做數學研究的另一例,對照第 4 節的形式化與署名問題
- [[always-on-agent-grok-bot-lee-robinson]]:Grok Bot 的 harness 與常駐代理,與 Grok 5 的 Bot 段落相關

## 來源

- 影片(01-01,Why QQ):[https://www.youtube.com/watch?v=SwyLHOmugCE](https://www.youtube.com/watch?v=SwyLHOmugCE)
- 影片(01-01,Mia,Whisper 轉錄):[https://www.youtube.com/watch?v=xRgwTXRKrPM](https://www.youtube.com/watch?v=xRgwTXRKrPM)
- [Grok 定價頁](https://docs.grok.com/developers/pricing.md)、[Grok 5 Beta 模型頁](https://docs.grok.com/developers/models/grok-5-beta.md)、[Claude 定價頁](https://platform.claude.com/docs/en/about-claude/pricing)、[poteto/grok-5-aaa-experiments](https://github.com/poteto/grok-5-aaa-experiments)
- [openai/codex#71902](https://github.com/openai/codex/issues/71902)、[Tibo 回應](https://x.com/thsottiaux/status/2138705110570336332)、[後續回覆](https://x.com/thsottiaux/status/2138708920264990785)
- [Anthropic 支援文章](https://support.claude.com/en/articles/19350237-chat-titles-and-location-data-erroneously-shared-with-our-fraud-prevention-provider)
- [openai/math](https://github.com/openai/math)、[賭約原文](https://www.preskill.caltech.edu/new_naked_bet.html)、[Preskill 貼文](https://x.com/preskill/status/2138807056434188412)
- [Nature Aging 論文](https://www.nature.com/articles/s43587-023-00519-6)、[audit.science](https://audit.science/)、[玩具手機原文](https://aaddrick.com/blog/a-toy-phone-that-knows-how-to-phone-home)
- [River-1-Base 公告](https://river.ai/river-1-base)、[模型卡](https://huggingface.co/riverai-org/River-1-Base)
- 影片(12-31,Mia):[https://www.youtube.com/watch?v=90tR7AEMW3E](https://www.youtube.com/watch?v=90tR7AEMW3E)
- xAI 官方 Grok 5 頁(讀取網域 spacexsi.com):[https://spacexsi.com/news/grok-5](https://spacexsi.com/news/grok-5)
- 官方新聞列表:[https://spacexsi.com/news](https://spacexsi.com/news)
- OpenAI 說明 macOS 資料保存:[https://help.openai.com/en/articles/9268871-how-is-data-retained-in-the-macos-app](https://help.openai.com/en/articles/9268871-how-is-data-retained-in-the-macos-app)
