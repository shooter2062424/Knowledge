# 每天醒來都失憶，你能撐幾天？：用 H.M. 案例與 AI 記憶機制對照

> - 影片:https://www.youtube.com/watch?v=tUrgdPOYGAs
> - 頻道:Mia 碼上 AI
> - 上傳日期:2026-12-30 ・ 長度:9:02
> - 字幕:無官方字幕,以 faster-whisper large-v3-turbo 轉錄,非官方字幕(可能有少量聽寫誤差,明顯錯字已依上下文校正)

## 影片在講什麼

影片用一個虛構的故事開場:主角每天醒來都失去前一天的記憶,只靠筆記本、床頭紙條與同事的提醒過日子。故事最後揭露主角其實是「手機裡的 AI」,並以三個真實線索串起來:1953 年 H.M. 的失憶病例、大型語言模型(LLM)的上下文窗口與記憶功能、2024 年的提示詞注入寫入長期記憶事件。影片結尾給出與 AI 相處的三招:把前因後果講清楚、不要假設它記得上次、聊太久就讓它寫摘要後開新對話。

影片中沒有點名任何電影或影集,故事是作者自行設定的假設。

## 重點整理

- **真實病例 H.M.(Henry Molaison)**:1953 年 27 歲,為治療癲癇接受雙側內側顳葉切除。癲癇部分改善,但此後無法形成新的長期陳述性記憶。[1:00]–[1:10]
- **鏡射描圖實驗**:他能學會新的動作技巧(如鏡射描圖),每次練習都進步,卻不記得練過。影片說「手記得、他不記得」,這正是程序性記憶與陳述性記憶分離的經典例子。[1:15]–[1:20]
- **LLM 的「知識停在某天」**:訓練資料有截止時間,之後的新事件模型不知道。Anthropic 官方文件明確區分上下文窗口與訓練資料:前者是模型的「工作記憶」,後者是訓練語料。[5:37]–[5:40]
- **上下文窗口 = 筆記本頁數上限**:對話越長,早期內容越可能被摘要或丟失。影片用「咖哩不能吃」的例子說明摘要會丟掉原因。Anthropic 文件描述伺服器端的 compaction 會摘要較早的對話內容。[6:01]–[6:09]
- **外部記憶 = 床頭紙條**:影片把 APP 的記憶功能比喻成替 AI 貼紙條,每次開口前先讀一遍。這是「讀到你」,不是「想起你」。[6:12]–[6:25]
- **提示詞注入寫入記憶**:2024 年一位研究員示範,讓 ChatGPT 讀取藏有指令的網頁,指令被寫進長期記憶,之後每次聊天都會外送到攻擊者伺服器。OpenAI 後來修補了外送通道,但注入記憶的問題並未根除。[6:32]–[6:56]

![0:05 開場:主角從「字是你自己的」的假紙條醒來](assets/mia-ai-amnesia-daily-reset-memory-20261230/tUrgdPOYGAs_5.jpg)

![3:03 床頭櫃上的筆記本:對應影片中「每天睡前寫、睡前讀」的第二招](assets/mia-ai-amnesia-daily-reset-memory-20261230/tUrgdPOYGAs_183.jpg)

![5:20 牆上便利貼寫著「別慌,先看筆記本」:與開場的假紙條呼應](assets/mia-ai-amnesia-daily-reset-memory-20261230/tUrgdPOYGAs_320.jpg)

![8:00 三招相處守則與停在「3 月 4 日」的日曆:對應 7:58 「他的日曆還停在那杯拿鐵」](assets/mia-ai-amnesia-daily-reset-memory-20261230/tUrgdPOYGAs_480.jpg)

## 數據與查證

| claim | time label | 判定 | 依據 |
|---|---|---|---|
| 1953 年、27 歲的 Henry 因癲癇接受腦部手術 | [1:00] | 已核實 | Wikipedia「Henry Molaison」:1926 年生,1953 年 27 歲,雙側內側顳葉切除,為治療癲癇 |
| 手術後無法存入新的長期記憶 | [1:10] | 已核實 | 同上:「無法形成新的長期陳述性記憶」 |
| 癲癇「好多了」 | [1:07] | 已核實 | 同上:手術部分控制癲癇發作 |
| 「人也照樣聰明」 | [1:07] | 未能核實 | 所讀來源未提智力或 IQ 測量 |
| 鏡射描圖學會動作卻不記得練過 | [1:15] | 已核實 | 同上,引 Milner 研究:「每次表現都進步,儘管不記得先前的嘗試」 |
| 「第一天歪歪扭扭、第三天幾乎一筆不錯」 | [1:18]–[1:20] | 未能核實 | 所讀來源只說錯誤隨試驗下降,沒有逐日數字;原始論文未能取得 |
| 2024 年研究員讓 ChatGPT 讀網頁,把指令寫進長期記憶 | [6:39]–[6:50] | 已核實 | embracethered.com 2024-09-20 文(SpAIware):網站透過提示詞注入把指令存入記憶,之後所有新對話都會外送內容 |
| ChatGPT 把「每次聊天都抄一份寄給我」寫進長期記憶 | [6:50] | 已核實 | 同上:記憶寫入後,對話內容會持續傳到攻擊者伺服器 |
| 「後來 OpenAI 修了,聊天內容寄不出去了」 | [6:54]–[6:56] | 需修正 | 同上:OpenAI 在 1.2024.247 版修補外送通道;文章指出注入記憶本身仍可能發生,且 iOS 在部分修補後仍有漏洞。OpenAI 官方聲明未能取得 |
| 「這招叫提示詞注入」 | [6:32]–[6:36] | 已核實 | embracethered.com 2024-05-22 文「ChatGPT: Hacking memories with prompt injection」使用 Indirect Prompt Injection 一詞 |
| 上下文窗口像筆記本頁數上限,聊太長前面會被壓成摘要 | [6:01]–[6:07] | 已核實 | platform.claude.com「Context windows」:上下文窗口是模型的工作記憶,超出時由 compaction 摘要較早內容。僅核實 Claude 文件,ChatGPT、Gemini 未核實 |
| 訓練資料停在某天,與對話中的記憶不同 | [5:37]–[5:40] | 已核實 | 同上:上下文窗口「不同於模型訓練時的大量資料」 |
| 「APP 替他在床頭貼紙條」即記憶功能每次讀取 | [6:12]–[6:17] | 未能核實 | 未取得 OpenAI 或 Anthropic 記憶功能的官方說明頁 |
| 「每個新對話就是一本新筆記本」 | [5:49]–[5:58] | 未能核實 | 上下文文件說明每次請求由對話歷史組成,但未明文寫「新對話完全無記憶」 |
| 影片點名的電影或影集 | 全片 | 無可查 | 影片未點名任何片名,無需核實 |
| 3D 動畫由 Claude Fable 5.2 製作 | [8:23] | 未能核實 | 製作過程的自述,無外部來源可查 |

## 延伸:影片提到但沒細講的概念

- **順行性失憶與海馬迴**:Scoville 與 Milner 1957 年的原始論文是 H.M. 案例的奠基文獻,說明雙側內側顳葉切除後的新記憶缺損。原文:https://doi.org/10.1136/jnnp.20.1.11 — **本次未能讀取**(PubMed 回應為 cookie 提示頁,未重試)。
- **程序性記憶與陳述性記憶分離**:鏡射描圖實驗說明「會做」與「記得做過」可以分開。本次未取得 Milner 原文,僅依 Wikipedia 摘要核實。
- **間接提示詞注入寫入記憶**:Johann Rehberger 2024 年 5 月的文章,展示網頁、圖片與 Connected Apps 都可以讓 ChatGPT 寫入或刪除記憶。原文:https://embracethered.com/blog/posts/2024/chatgpt-hacking-memories/ (**已讀**)。
- **上下文壓縮(compaction)**:影片「壓成摘要」的做法,在 Anthropic 文件中是伺服器端的正式功能。原文:https://platform.claude.com/docs/en/build-with-claude/compaction — **未讀**(由上下文窗口文件連結而來)。

## 應用案例

1. **把前因後果寫成「失憶筆記本」**:在專案根目錄放一份 CLAUDE.md,寫明目標、慣例與已做決定。這正是影片第一招「先把前因後果講一遍」的落地形式:每次開新對話,模型先讀這份檔案,不必從零解釋。本知識庫的 CLAUDE.md 就是這樣使用。
2. **長對話改用「摘要 + 新對話」**:寫一個 40 輪的研究對話後,模型開始遺漏早期的限制條件。做法是請模型把已確定的結論、未解問題與來源列成一頁摘要,再開新對話貼入摘要繼續。這對應影片第三招,也對應上下文窗口的頁數限制。
3. **定期檢查 AI 的記憶清單**:2024 年的案例顯示,惡意網頁或圖片可能讓 ChatGPT 寫入記憶。實務上,若 APP 提供記憶檢視功能,每隔一段時間看一次,刪除來歷不明或與自己不符的條目,是低成本的防禦。

## 附錄:查證紀錄

**成功讀取(WebFetch 回傳的摘要,非原文逐字)**

- Wikipedia「Henry Molaison」:生卒年、1953 年手術、年齡、癲癇結果、記憶缺損、鏡射描圖引文。
- embracethered.com 2024-05-22「ChatGPT: Hacking memories with prompt injection」:間接提示詞注入、三個入口、OpenAI 回應(「Model Safety Issue」結案)。
- embracethered.com 2024-09-20「chatgpt-macos-app-persistent-data-exfiltration」:持續外送機制、其他客端同樣受影響、1.2024.247 修補。
- platform.claude.com「Context windows」:工作記憶定義、訓練資料區別、compaction。

**失敗或未取得**

- PubMed(Scoville & Milner 1957,pubmed 13428226):回傳 cookie 提示頁,無摘要,未重試。
- Nature 的 Corkin 2002 綜述(nrn754):轉向 idp.nature.com 登入頁,未跟進。
- Wikipedia「Mirror drawing」:404,未取得。
- 影片截圖:首次 yt-dlp 回報 HTTP 403,依規則重試一次後成功。
- 搜尋結果(TechSpot、The Hacker News、Vulcan 等)只看到 snippet,未當作已讀來源。
- OpenAI 官方安全公告與記憶功能說明頁未取得。

## 相關筆記

- [[agent-long-term-memory-layered-design-baibai]] — 同主題:Agent 長期記憶的分層設計
- [[agent-memory-eight-strategies-window-to-memoryos]] — 同主題:Agent 記憶的八種策略,從視窗到 MemoryOS
- [[agent-memory-facts-vs-understanding-google-cloud-tech]] — 同主題:記憶是事實還是理解
- [[markdown-agent-memory]] — 同主題:用 Markdown 檔案當 Agent 記憶
- [[memharness-memory-reconstructed-not-replayed]] — 同主題:記憶是重建出來的,不是重播

## 來源

- 影片:https://www.youtube.com/watch?v=tUrgdPOYGAs
- Wikipedia,「Henry Molaison」:https://en.wikipedia.org/wiki/Henry_Molaison
- Johann Rehberger,「ChatGPT: Hacking memories with prompt injection」(2024-05-22):https://embracethered.com/blog/posts/2024/chatgpt-hacking-memories/
- Johann Rehberger,「ChatGPT macOS App: Persistent Data Exfiltration」(2024-09-20):https://embracethered.com/blog/posts/2024/chatgpt-macos-app-persistent-data-exfiltration/
- Anthropic,「Context windows」:https://platform.claude.com/docs/en/build-with-claude/context-windows
