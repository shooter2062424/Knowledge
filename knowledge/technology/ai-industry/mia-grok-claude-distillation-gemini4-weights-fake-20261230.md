# 馬斯克陣營被爆用 Claude 蒸餾 Grok?Gemini 4「權重外流」與 Gemini 生圖標示規則:Mia 12-30 影片查證

> **來源**
> - 影片:〈馬斯克公司偷拿 Claude 訓練 Grok 被抓包!｜疯传的 Gemini 4 权重是假的｜Gemini 生图谎称自己…〉,Mia 码上 AI
> - 網址:[https://www.youtube.com/watch?v=rKqmgIHobrM](https://www.youtube.com/watch?v=rKqmgIHobrM)
> - 上傳日期:2026-12-30(畫面片頭標示「码上 AI 日报 · 12.31」)
> - 片長:10:54
> - 逐字稿:無官方字幕,以 faster-whisper large-v3-turbo 轉錄,非官方字幕(可能有少量聽寫誤差;已依畫面與一手來源校正)
> - 時間標記:影片時間 `[m:ss]`;連結 `t` = 標記減 10 秒
> - 增補影片(增補 1):〈Gemini 4 代码泄露:从 8-K 和 Torrent 元数据拆解 5TB 种子疑云〉,Why QQ,2027-01-01,6:39,[https://www.youtube.com/watch?v=I-vUJDdCmJI](https://www.youtube.com/watch?v=I-vUJDdCmJI);官方字幕

## 重點整理

影片三則新聞,查證結果差異很大:

1. **Grok 被指用 Claude 輸出蒸餾訓練(影片 [0:00]–[0:40])**:影片引用「紐約時報」與 Electrek 報導,說 SpaceX(含 xAI)工程師把 Claude 的回答餵給 Grok,持續一年多;Anthropic 在 2026 年 1 月停權後,有人改用私人帳號續抄。**我無法讀到 NYT 原文**(NYT 網域對我的讀取端不可存取,依規則未重試)。次級報導 The Decoder(2026-06-06)引用 *The Information* 的報導,描述相似指控(xAI 數月用 Claude 輸出訓練 coding 模型、1 月撤權後走私人帳號與 Blackbox AI),但那是另一篇、時間點也不同;**兩篇的關係未能確認**,也沒有讀到 Anthropic 或 xAI/SpaceX 的正式回應。
2. **Google 生圖「別說自己拍的」規則(影片 [1:24]–[2:02])**:這點可以核實。Google 生成式 AI 禁用政策第 4.5 項,舊版限於「宣稱內容『完全由人類創作』且意圖欺騙」;新版 2027-01-05 生效,改為「Misrepresenting the provenance of generated content」(謊報生成內容的來源),删去「完全由人類創作」與「為了欺騙」。**注意:今天是 2027-01-01,新規尚未生效。**
3. **Gemini 4 外流(影片 [2:23]–[3:09])**:Google 官方部落格已讀:攻擊者於 12/24–25 利用員工憑證漏洞,取得 **Gemini 4 Hydrogen 與 Carbon 兩個模型的程式碼副本**;文中**沒有提到權重**,也沒有說明程式碼真偽。影片說「網傳 5TB 權重種子是假的」,我找不到任何一手證據支持或反駁,**判定未能核實**。

## 數據與查證

| 主張 | 時間標記 | 判定 | 依據 |
|---|---|---|---|
| 紐約時報報導 SpaceX/xAI 工程師用 Claude 輸出蒸餾訓練 Grok | [0:05](https://www.youtube.com/watch?v=rKqmgIHobrM&t=0) | 未能核實 | NYT 網域無法讀取(未重試)。次級:[The Decoder](https://the-decoder.com/elon-musks-xai-reportedly-trained-its-coding-models-on-claude-outputs-for-months-before-getting-cut-off/) 引 *The Information*,是相似但不同的報導 |
| Anthropic 1 月停權後,工程師改用私人帳號續抄 | [0:17](https://www.youtube.com/watch?v=rKqmgIHobrM&t=7)–[0:20](https://www.youtube.com/watch?v=rKqmgIHobrM&t=10) | 未能核實 | 僅次級 The Decoder 描述「1 月撤銷官方存取、轉私人帳號與 Blackbox AI」,與影片一致,但未讀一手 |
| 4 月 SpaceX 把算力租給 Anthropic、兩家和好 | [0:23](https://www.youtube.com/watch?v=rKqmgIHobrM&t=13) | 未能核實 | 本次未查證 |
| Anthropic 商業條款禁止用 Claude 輸出訓練競爭模型 | [0:13](https://www.youtube.com/watch?v=rKqmgIHobrM&t=3) | 未能核實 | 只有次級報導轉述;未讀 Anthropic 條款原文 |
| SpaceX 條款也禁止用 Grok 輸出訓練其他 AI | [0:40](https://www.youtube.com/watch?v=rKqmgIHobrM&t=30) | 未能核實 | 未讀 SpaceX/xAI 條款 |
| SpaceX 沒有回應 | [0:15](https://www.youtube.com/watch?v=rKqmgIHobrM&t=5) | 未能核實 | 未讀到 xAI/SpaceX 回應或其「不予回應」的紀錄(次級文章也未提) |
| Google 新規 2027-01-05 生效 | [1:31](https://www.youtube.com/watch?v=rKqmgIHobrM&t=81) | **已核實** | 讀 [Google 禁用政策更新頁](https://policies.google.com/terms/generative-ai/use-policy/update?hl=en-IN):新版第 4.5 項「Misrepresenting the provenance of generated content」,生效日 2027-01-05 |
| 舊版含「為了騙人」,新版整段刪掉 | [1:38](https://www.youtube.com/watch?v=rKqmgIHobrM&t=88)–[1:44](https://www.youtube.com/watch?v=rKqmgIHobrM&t=94) | **已核實** | [現行政策頁](https://policies.google.com/terms/generative-ai/use-policy)第 4.5 項原文:「claiming it was created solely by a human, in order to deceive」,最後修訂 2024-12-17 |
| 新版只剩一句「不可以謊報內容的來源」 | [1:44](https://www.youtube.com/watch?v=rKqmgIHobrM&t=94) | **已核實**(中譯為影片意譯) | 英文新版即為該單句;我讀的是英文版,未讀中文譯文 |
| 違規可限制、暫停 Google 服務乃至停用 | [1:46](https://www.youtube.com/watch?v=rKqmgIHobrM&t=96)–[1:51](https://www.youtube.com/watch?v=rKqmgIHobrM&t=101) | 未能核實 | 未讀政策的執行條款全文 |
| 一個月前 Google 說 Gemini 違規只停該項服務;新規沒寫 | [1:53](https://www.youtube.com/watch?v=rKqmgIHobrM&t=103)–[1:59](https://www.youtube.com/watch?v=rKqmgIHobrM&t=109) | 未能核實 | 未找到該月前聲明 |
| 平安夜 Gemini 4 程式碼被抄走(Hydrogen、Carbon) | [2:23](https://www.youtube.com/watch?v=rKqmgIHobrM&t=133) | **已核實** | 讀 [Google 官方部落格](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/):攻擊者於 12/24–25 取得 Hydrogen、Carbon「程式碼」副本,經員工憑證漏洞;影片用詞「平安夜」與官方日期相符 |
| 網傳截圖:Gemini 4 權重種子 5TB、8000 多檔 | [2:26](https://www.youtube.com/watch?v=rKqmgIHobrM&t=136)–[2:33](https://www.youtube.com/watch?v=rKqmgIHobrM&t=143) | 未能核實 | 未見截圖原件與來源貼文;Google 公告只提程式碼,未提權重 |
| 種子網站搜不到該檔;發圖帳號以前騙過人 | [2:36](https://www.youtube.com/watch?v=rKqmgIHobrM&t=146)–[2:44](https://www.youtube.com/watch?v=rKqmgIHobrM&t=154) | 未能核實 | 影片作者自行搜尋的結果,未能重現,也未讀任何來源 |
| Financial Times 報導 FBI 在查此案 | [2:46](https://www.youtube.com/watch?v=rKqmgIHobrM&t=156)–[2:49](https://www.youtube.com/watch?v=rKqmgIHobrM&t=159) | 未能核實 | 找不到 FT 原文可讀;只有搜尋摘要與轉述。Google 官方頁未提 FBI |
| Google 到現在沒回答權重有沒有流出 | [2:53](https://www.youtube.com/watch?v=rKqmgIHobrM&t=163) | **需修正** | Google 公告並未回答「權重」問題:它只說「obtained copies of code」,既沒肯定也沒否認權重外流;說「沒回答」的前提可以接受,但它是已經公告的內容,不是「完全沒有回應」 |
| Gemini 4 權重種子是假的 | [3:09](https://www.youtube.com/watch?v=rKqmgIHobrM&t=179) | 未能核實 | 無一手證據。Google 公告未提權重、未說真偽。影片的依據(找不到種子)不足以證明為假 |

畫面證據(影片來源標示,只說明畫面上的來源字樣,不代表內容已核實):

![\[0:05] 畫面標示來源「New York Times · Electrek」,Grok 新聞片頭](assets/mia-grok-claude-distillation-gemini4-weights-fake-20261230/frame-0-05-grok-source-label.png)

![\[1:26] 畫面標示來源「Google 官方政策」,Gemini 生圖「別說自己拍的」片頭](assets/mia-grok-claude-distillation-gemini4-weights-fake-20261230/frame-1-26-google-policy-source.png)

![\[2:26] 畫面標示來源「The Verge」,「Gemini 4 外流種子是假的」片頭(該來源我未能找到)](assets/mia-grok-claude-distillation-gemini4-weights-fake-20261230/frame-2-26-gemini4-seed-source.png)

> ⚠️ **兩個需修正之處**:(a) 影片說「Google 沒回答」,其實 Google 已發公告,只是沒有談權重;(b) 影片標題把「權重是假的」當成定論,實際上只有「找不到」的觀察。

## 延伸：影片提到但沒細講的概念

- **生成式 AI 內容「來源」(provenance)的政策定義**:影片只講新版一句話。現行與新版的全文都在政策頁,值得直接讀:[Google 生成式 AI 禁用政策](https://policies.google.com/terms/generative-ai/use-policy)、[2027 更新頁](https://policies.google.com/terms/generative-ai/use-policy/update?hl=en-IN)。已讀的部分見上表第 4.5 項;其餘條款未讀。
- **「權重」與「程式碼」的區別**:影片把兩者混在一起說「Gemini 4 代碼被抄」與「權重流出」。Google 公告只寫程式碼,且沒有提權重。一手原文:[Google 官方部落格](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/)。
- **「蒸餾」(distillation)**:影片用「抄學霸作業」比喻,但我沒有讀到一手的技術定義或 Anthropic 的條款原文,因此這裡不下定義。若要深入,應先讀 Anthropic 商業條款的原文(未能取得,待查)。

## 應用案例

- **AI 生成照片的發文說明**:假設你用 Gemini 生了一張夜景煙火照,想發社群。新規 2027-01-05 生效後,若在貼文中說「這是我拍的」就可能違規;較安全的寫法是直接標註「此圖由 Gemini 生成」。以影片的例子來說,「用 Gemini 加一場煙火」這類照片,發出去時說清楚來源即可。
- **判斷「權重外流」類消息**:看到「XX 模型權重流出,種子 5TB」的截圖,先找該公司的官方公告(本例是 Google 部落格),確認它說的是「程式碼」還是「權重」;再查種子是否真的存在。本例的結果是:官方只確認程式碼副本,權重仍是未能核實的傳言。
- **讀「公司被抓包」的報導**:看到「XX 公司偷用 Claude 訓練模型」這類新聞,分三層看:第一層是記者原報導(本例是 NYT,無法讀取);第二層是次級轉述(本例 The Decoder 引 *The Information*,是相似但不同的報導);第三層是公司回應(本例未找到)。三層都沒確認前,只能寫「被指控」。

## 附錄：查證紀錄

- **搜尋**:以 WebSearch 找 Grok/Claude 原報導、Gemini 4 外流、Google 政策更新。搜尋摘要只用來找連結,**不當作證據**。
- **讀取成功的一手/次級來源(以 WebFetch 讀取,回傳為節錄而非逐字全文)**:
  - Google 官方部落格(Gemini 4 外流聲明):取得攻擊時間、憑證漏洞、「obtained copies of code」、未提權重、無客戶資料外洩。
  - Google 生成式 AI 禁用政策頁:第 4.5 項現行文字、最後修訂 2024-12-17。
  - Google 禁用政策更新頁(en-IN):第 4.5 項新文字與生效日 2027-01-05。
  - The Decoder(2026-06-06,次級):描述 The Information 報導的相似指控;文中未附 Anthropic 或 xAI/SpaceX 回應。
- **未能讀取**:
  - **NYT**:WebSearch 回 API 錯誤,網域對本讀取端不可存取。依規則未重試或繞道。
  - **Financial Times**:只有搜尋摘要(Decrypt、CryptoSlate 等轉述),沒有讀到原文。
  - **The Verge(影片標示的 Gemini 4 種子來源)**:搜尋找不到該篇報導,無法核對。
- **畫面**:影片 [0:05]、[1:26]、[2:26] 有來源標示(分別為 NYT·Electrek、Google 官方政策、The Verge)。[0:28] 的畫面只是動畫時間軸,沒有證據價值,未收錄。第一次截圖遇 HTTP 403,重試一次成功。
- **逐字稿校正**:`Grock`/`Grog` → Grok;`Cloud` → Claude;`权众` → 權重(weights);`Gemini 4 代码` 與官方用詞「程式碼」一致。

## 增補 1:Why QQ 2027-01-01 拆解「5TB 權重種子」

影片:〈Gemini 4 代码泄露:从 8-K 和 Torrent 元数据拆解 5TB 种子疑云〉(6:39)。官方字幕(帶時間)。本段**沒有本片截圖**:影片下載回 HTTP 403,重試一次仍失敗,沒有看畫面。

影片結論三點([5:37](https://www.youtube.com/watch?v=I-vUJDdCmJI&t=327)–[6:10](https://www.youtube.com/watch?v=I-vUJDdCmJI&t=360)):入侵屬實;官方只說 code、沒提 weights;網傳種子大概率不可信。

| 主張 | 時間 | 判定 | 依據 |
|---|---|---|---|
| 12/24–25 利用員工憑證漏洞進入獨立雲端測試環境,取得 Gemini 4 Hydrogen、Carbon 的程式碼副本 | [1:03](https://www.youtube.com/watch?v=I-vUJDdCmJI&t=53) | **已核實** | [8-K](https://www.sec.gov/Archives/edgar/data/1652044/000165204426000091/goog-20261224.htm)、[Google 部落格](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/) |
| 8-K 申報項目是 Item 1.05,須在認定事件重大後四個工作日內揭露 | [1:28](https://www.youtube.com/watch?v=I-vUJDdCmJI&t=78) | **已核實** | [8-K](https://www.sec.gov/Archives/edgar/data/1652044/000165204426000091/goog-20261224.htm);[Form 8-K 表格說明](https://www.sec.gov/files/form8-k.pdf) |
| 官方沒有公開重大性認定日 | [1:41](https://www.youtube.com/watch?v=I-vUJDdCmJI&t=91) | **已核實**(限本次讀到的內容) | 8-K 節錄與摘要中沒有認定日 |
| 公告與 8-K 只說 code,沒提 weights,既未承認也未排除權重外流 | [2:07](https://www.youtube.com/watch?v=I-vUJDdCmJI&t=117) | **已核實** | 同上兩份一手來源均未提 weights |
| `ocdbt.process_0/d` 是 Orbax 使用 OCDBT 時的目錄結構 | [3:20](https://www.youtube.com/watch?v=I-vUJDdCmJI&t=190) | **已核實**(路徑本身) | [Orbax 文件](https://orbax.readthedocs.io/en/latest/guides/checkpoint/optimized_checkpointing.html)的程式範例有 `0/default/ocdbt.process_0/d`;截圖原件未見 |
| OCDBT 會把大量參數合併成較少的大檔 | [3:33](https://www.youtube.com/watch?v=I-vUJDdCmJI&t=203) | **已核實** | [Orbax 文件](https://orbax.readthedocs.io/en/latest/guides/checkpoint/optimized_checkpointing.html) |
| 截圖宣稱 8199 個檔案、5.02TB | [3:00](https://www.youtube.com/watch?v=I-vUJDdCmJI&t=170) | 未能核實 | 只有次級報導:[文章](https://pasqualepillitteri.it/en/news/49928/gemini-4-leak-weights-torrent) 寫 8,199 檔、約 5TB;未見截圖原件 |
| 截圖在 Google 公告發布幾小時後才出現 | [3:06](https://www.youtube.com/watch?v=I-vUJDdCmJI&t=176) | 未能核實 | [次級文章](https://pasqualepillitteri.it/en/news/49928/gemini-4-leak-weights-torrent) 只說 12/29 發文,與公告同一天;先後時距沒有依據 |
| 名稱中的 5p1 與被盜的 Gemini 4 對不上 | [3:42](https://www.youtube.com/watch?v=I-vUJDdCmJI&t=212) | **需修正**(說法不完整) | 次級報導的名稱為 `gemini-5p1-rev27-carbon`:5p1 確實不像 Gemini 4,但 carbon 與代號 Carbon 相同 |
| 社群稱截圖偽造,公開索引與 DHT 找不到,沒有 infohash 或磁力連結 | [3:48](https://www.youtube.com/watch?v=I-vUJDdCmJI&t=218)–[3:56](https://www.youtube.com/watch?v=I-vUJDdCmJI&t=226) | 未能核實 | [次級文章](https://www.mindstudio.ai/blog/gemini-4-weights-leak-fact-check/) 稱有 Community Note 指該站沒有此種子;[另一篇](https://pasqualepillitteri.it/en/news/49928/gemini-4-leak-weights-torrent) 只提特定站點搜尋無結果,兩篇都沒提 DHT 查詢。本次未自行搜尋外流檔案 |
| 發圖帳號以前發過假外流消息 | [4:00](https://www.youtube.com/watch?v=I-vUJDdCmJI&t=230) | 未能核實 | 僅[次級文章](https://www.mindstudio.ai/blog/gemini-4-weights-leak-fact-check/) 提及,未讀原貼文 |
| 只含中繼資料的 .torrent 可以宣稱任意大小 | [5:10](https://www.youtube.com/watch?v=I-vUJDdCmJI&t=300) | **已核實**(格式層面) | [BEP 3](https://www.bittorrent.org/beps/bep_0003.html):檔案清單的 `length` 是宣告值,另附各分片的 SHA-1;.torrent 本身不含檔案資料 |
| 本機實驗 0.13 秒、7.3MB 捏出 8199 檔 / 5.02TB 假種子 | [4:45](https://www.youtube.com/watch?v=I-vUJDdCmJI&t=275)–[5:04](https://www.youtube.com/watch?v=I-vUJDdCmJI&t=294) | 未能核實 | 未重現,影片字幕沒給腳本與分片大小;僅檔案大小量級合理(見下) |

**大小估算(本筆記自行計算,非影片資料)**:若分片為 16 MiB、5.02 以 TiB 計,分片數約 32.9 萬,每片 20 bytes 的 SHA-1 合計約 6.6MB,再加 8199 筆檔案路徑,與影片的 7.3MB 同一量級。分片大小是假設值。

> ⚠️ 「種子大概率不可信」是合理的懷疑,但不是證明。「.torrent 很容易偽造」只說明 5.02TB 這個數字沒有證明力,不能推出該截圖一定是假的,更不能推出權重沒有外流(影片 [6:22](https://www.youtube.com/watch?v=I-vUJDdCmJI&t=372) 也這樣提醒)。

**應用案例**:看到「模型權重外流」的種子截圖時,依序問三件事:(1) 公司公告寫的是 code 還是 weights;(2) 畫面上的檔名、大小、目錄結構是否只是中繼資料就能寫出來;(3) 有沒有可信第三方驗證過內容。三項沒過就記為「未能核實」。不要自己去下載驗證,影片也提醒可能是釣魚陷阱([6:26](https://www.youtube.com/watch?v=I-vUJDdCmJI&t=376))。

## 相關筆記

- [[ai-morning-news-daily-2026-12-29-mia]]:同一波 Gemini 4 外流報導的 12-29 版,當時的 Google 公告未讀到
- [[gemini-4-argon-release-benchmarks-pricing]]:Gemini 4 發表與規格
- [[china-frontier-model-gap-compute-distillation-post-training-why-qq]]:蒸餾與模型差距的相關討論
- [[claude-opus-5-6-cpu-design-5x-vs-gpt-6-3-astra-mia-20261228]]:同系列 Mia 12-28 日報
- [[mia-grok5-release-chatgpt-mac-code-upload-20261231]]:同頻道 12-31 影片,Grok 5 測試版發布與 ChatGPT Mac 上傳疑慮的查證

## 來源

- 影片:[https://www.youtube.com/watch?v=rKqmgIHobrM](https://www.youtube.com/watch?v=rKqmgIHobrM)
- Google 官方部落格:[https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/)
- Google 生成式 AI 禁用政策:[https://policies.google.com/terms/generative-ai/use-policy](https://policies.google.com/terms/generative-ai/use-policy)
- Google 禁用政策更新頁(en-IN):[https://policies.google.com/terms/generative-ai/use-policy/update?hl=en-IN](https://policies.google.com/terms/generative-ai/use-policy/update?hl=en-IN)
- The Decoder(次級,引 The Information):[https://the-decoder.com/elon-musks-xai-reportedly-trained-its-coding-models-on-claude-outputs-for-months-before-getting-cut-off/](https://the-decoder.com/elon-musks-xai-reportedly-trained-its-coding-models-on-claude-outputs-for-months-before-getting-cut-off/)
- 影片(增補 1):[https://www.youtube.com/watch?v=I-vUJDdCmJI](https://www.youtube.com/watch?v=I-vUJDdCmJI)
- Alphabet 8-K(2026-12-29,SEC EDGAR):[https://www.sec.gov/Archives/edgar/data/1652044/000165204426000091/goog-20261224.htm](https://www.sec.gov/Archives/edgar/data/1652044/000165204426000091/goog-20261224.htm)
- SEC Form 8-K 表格說明:[https://www.sec.gov/files/form8-k.pdf](https://www.sec.gov/files/form8-k.pdf)
- Orbax 文件:[https://orbax.readthedocs.io/en/latest/guides/checkpoint/optimized_checkpointing.html](https://orbax.readthedocs.io/en/latest/guides/checkpoint/optimized_checkpointing.html)
- BitTorrent BEP 3:[https://www.bittorrent.org/beps/bep_0003.html](https://www.bittorrent.org/beps/bep_0003.html)
- MindStudio(次級):[https://www.mindstudio.ai/blog/gemini-4-weights-leak-fact-check/](https://www.mindstudio.ai/blog/gemini-4-weights-leak-fact-check/)
- Pasquale Pillitteri(次級):[https://pasqualepillitteri.it/en/news/49928/gemini-4-leak-weights-torrent](https://pasqualepillitteri.it/en/news/49928/gemini-4-leak-weights-torrent)
