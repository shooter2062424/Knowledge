# Grok 5 測試版上線、ChatGPT Mac 版「傳程式碼」與 Muse 代回短信:Mia 12-31 影片查證

> **來源**
> - 影片:〈馬斯克跳票一年的 Grok 5 真的來了！ChatGPT Mac 版被抓到回傳程式碼｜AI 代回簡訊 老婆問 Maya 是誰｜碼上 AI 日報〉,Mia 码上 AI
> - 網址:[https://www.youtube.com/watch?v=90tR7AEMW3E](https://www.youtube.com/watch?v=90tR7AEMW3E)
> - 上傳日期:2026-12-31;片長:11:26
> - 逐字稿:無官方字幕,以 faster-whisper large-v3-turbo 轉錄,非官方字幕(可能有少量聽寫誤差;已依畫面與一手來源校正,例如 Grog/Grock → Grok、Cloud → Claude、Cloud Opus 5.6 → Claude Opus 5.6、命令航班的 codex → 命令列的 codex)
> - 時間標記:影片時間 `[m:ss]`;連結 `t` = 標記減 10 秒(最少 0)

## 重點整理

影片三則新聞,查證結果差異很大:

1. **Grok 5 已於 2026-12-31 以「測試版(Beta)」公布(影片 [0:00]–[0:01])**:xAI 官方(頁面已導向 SpaceX Super Intelligence 網域,標題 *Introducing Grok 5*)確實以 beta 形式推出,並附自家的成績表與定價。影片「正式公布、先開放測試版」大致正確,但官方頁是「beta」不是正式版。影片說的「跳票一年」(馬斯克 2025 年底預告)我未能核實。成績表中「智能指數 60 / 上代 34 / Opus 5.6 65」、「CodeBench 與 Astra 打平」、「Opus 5.6 有 4 格空」與定價「$2 / $6、測試期間 5 折」都與官方頁相符。**但成績單是官方自己貼的**,影片也這樣說,第三方獨立測試尚未見到。「每題約 8 多美元」的檔位說法與官方頁數字不一致,詳見下表。
2. **ChatGPT Mac 版「未送出的程式碼被傳到 OpenAI」(影片 [4:11]–[4:24])**:**未能核實**。影片的錄屏是一段合成測試(專案名 `canary-secret-project`、金鑰都標為 FAKE/CANARY),畫面上有「Analytics Disabled」與一個未追蹤的 `.env.local`;但我找不到研究者的完整報告,也找不到 OpenAI 的回應。OpenAI 的說明只確認「附件在送出前就可能開始上傳」,而這指的是使用者附上的檔案,不是整個資料夾。
3. **Claude Mac 版把聊天標題傳給 Sift(影片 [3:35]–[4:02])**:**未能核實**。搜尋找不到 David Bellamy 或 Sift 的原貼文;搜到的是另一件(2026 年 5 月前後)Mac 上假 Claude 搜尋廣告散布惡意程式的報導,與本案無關。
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
| 想先用要到官網申請 | [1:06](https://www.youtube.com/watch?v=90tR7AEMW3E&t=56) | **已核實** | 官方頁「Apply to join the Grok 5 beta」 |
| 馬斯克 2025 年底預告 Grok 5,實際晚一年 | [1:13](https://www.youtube.com/watch?v=90tR7AEMW3E&t=63)–[1:20](https://www.youtube.com/watch?v=90tR7AEMW3E&t=70) | **未能核實** | 未讀馬斯克的原始預告(X 貼文或訪談) |
| 重建整座舊金山、曼哈頓 45000 多棟樓、82 秒手機影片重建 3D 辦公室 | [0:07](https://www.youtube.com/watch?v=90tR7AEMW3E&t=0)–[0:19](https://www.youtube.com/watch?v=90tR7AEMW3E&t=9) | **未能核實** | 官方頁列出「Racing through San Francisco」「Playable Manhattan」「Convert videos to 3D」等 demo,但未見棟數與「82 秒」的細節 |
| ChatGPT Mac 版把未送出的資料夾程式碼傳到 OpenAI | [4:11](https://www.youtube.com/watch?v=90tR7AEMW3E&t=241)–[4:20](https://www.youtube.com/watch?v=90tR7AEMW3E&t=250) | **未能核實** | 讀 [OpenAI 的 macOS 資料保存說明](https://help.openai.com/en/articles/9268871-how-is-data-retained-in-the-macos-app):「The upload can start before you send your message」,但指的是使用者附加的檔案;未提未附加的程式碼。未找到研究者的完整報告。錄屏為合成金鑰測試,不能當作鑑識結果 |
| 錄屏的公司是「Moose」 | [4:13](https://www.youtube.com/watch?v=90tR7AEMW3E&t=243) | **未能核實** | 畫面字幕寫「Mooth」,與影片口播的 Moose 不一致;查不到該公司 |
| OpenAI 尚未回應 | [4:24](https://www.youtube.com/watch?v=90tR7AEMW3E&t=254) | **未能核實** | 未找到 OpenAI 的聲明(但也無法確定沒有) |
| Claude Mac 版把聊天標題傳給 Sift,作者 David Bellamy | [3:35](https://www.youtube.com/watch?v=90tR7AEMW3E&t=205)–[3:48](https://www.youtube.com/watch?v=90tR7AEMW3E&t=218) | **未能核實** | 搜尋只得到無關的假 Claude 搜尋廣告惡意程式報導(搜尋摘要,未讀全文),找不到本案原貼文 |
| Anthropic 尚未回應 | [4:02](https://www.youtube.com/watch?v=90tR7AEMW3E&t=232) | **未能核實** | 同上,未找到回應 |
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

## 應用案例

- **選模型時先看單題成本,不要只看智能指數**:假設你要每天跑 100 題的程式任務。依官方頁,CodeBench 單題成本 Grok 5 Beta 為 $4.27、Opus 5.6 為 $15.62,差距約 3.7 倍;但這是官方表格數字,用自己的任務重跑一次才算數。影片的「8 多美元」沒有出處,不應直接拿來算預算。
- **看到「App 偷傳程式碼」的新聞,先查三件事**:(1) 官方資料保存說明對「附件上傳時機」怎麼寫;(2) 「改善模型」與分析類開關分別影響什麼;(3) 有沒有研究者的完整報告或官方回應。本例只有 (1) 找到部分說明,(2) 找到,(3) 找不到,因此判定未能核實。
- **機密檔案的實務做法**:把 `.env.local` 之類的檔案放在不會被 AI 工具整個資料夾掃描的位置,或在 `.gitignore` 與工具的忽略設定中排除;錄屏中出現的 `.env.local` 內容即使是合成的,也示範了「未追蹤的檔案容易被帶出」的風險。

## 附錄：查證紀錄

- **讀取全文的一手來源(WebFetch 或瀏覽器讀取)**:
  - xAI 官方 Grok 5 頁:`x.ai/news` 導向 `spacexsi.com/news`,官方網域頁面標題為 *Introducing Grok 5*。用瀏覽器讀取 `spacexsi.com/news/grok-5` 的全文(含表格、定價、安全評估)。
  - 官方新聞列表 `spacexsi.com/news`:用來確認 Grok 5 的發布標示(Dec 2026)與 Grok 4.7 的前後順序。
  - OpenAI「How is data retained in the macOS app」(help.openai.com 9268871):以 WebFetch 讀取,回傳為摘要節錄而非逐字全文,引用的句子以節錄為準。
- **只有搜尋摘要、未讀全文**(不作為判定依據):ChatGPT Mac 程式碼上傳相關搜尋(只找到 Work with Apps、wccftech 的檔案索引報導);Claude Mac 假搜尋廣告惡意程式的報導(與本案無關);Meta Muse 讀取短信與日曆的報導(Inc、TechRadar 等)。
- **未能取得**:Bellamy/Sift 原貼文、研究者的 ChatGPT Mac 完整報告、Muse 短信事件貼文、馬斯克 2025 年的預告原文。
- **瀏覽器讀取 `x.ai` 與 `spacexsi.com` 過程**:未遇到 403 或拒絕存取,未做任何繞道。
- **逐字稿校正**:Grog/Grock → Grok;Cloud → Claude;「命令航班的 codex」→「命令列的 codex」;「Teebo」未在本集核實,沒有寫入本筆記。

## 相關筆記

- [[mia-grok-claude-distillation-gemini4-weights-fake-20261230]]:同一頻道 12-30 的 Grok 蒸餾與 Gemini 4 查證,本篇的 Grok 5 是另一則新聞
- [[claude-opus-5-6-cpu-design-5x-vs-gpt-6-3-astra-mia-20261228]]:Opus 5.6 與 GPT-6.3 Astra 的同系列比較
- [[gpt-6-3-astra-release-native-audio-video-gary-why-qq-mia]]:GPT-6.3 Astra 的發布脈絡,可對照 CodeBench 數字
- [[openai-skydive-realtime-computer-use-mac-17x-26x-gary-agent-alchemist-mia]]:ChatGPT Mac 版的其他功能與權限,可對照本篇的上傳疑慮
- [[meta-muse-beginner-guide-instagram-threads-gary-chen]]:Meta Muse 的基本功能與權限設定
- [[always-on-agent-grok-bot-lee-robinson]]:Grok Bot 的 harness 與常駐代理,與 Grok 5 的 Bot 段落相關

## 來源

- 影片:[https://www.youtube.com/watch?v=90tR7AEMW3E](https://www.youtube.com/watch?v=90tR7AEMW3E)
- xAI 官方 Grok 5 頁(讀取網域 spacexsi.com):[https://spacexsi.com/news/grok-5](https://spacexsi.com/news/grok-5)
- 官方新聞列表:[https://spacexsi.com/news](https://spacexsi.com/news)
- OpenAI 說明 macOS 資料保存:[https://help.openai.com/en/articles/9268871-how-is-data-retained-in-the-macos-app](https://help.openai.com/en/articles/9268871-how-is-data-retained-in-the-macos-app)
