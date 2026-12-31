# GPT-6.3 Astra 發布:原生音視訊、持久模式(最長 24 小時)與「分數小贏、成本大降」(Gary Chen × Why QQ × Mia)

**主題分類:** AI 產業,模型發布、跑分口徑與選型
**來源影片:**
1. YouTube〈Astra 6.3 拯救了 OpenAI,為什麼我又想用回 Codex 了?〉(Gary Chen,2026-12-12,13 分 20 秒,**官方 zh-TW 字幕**)
2. YouTube〈GPT-6.3 Astra 深度解读:能听能看、跑满 24 小时,值不值得程序员上手?〉(Why QQ / 為什麼叫 QQ,2026-12-12,10 分 28 秒,**官方 zh-Hans 字幕**)
3. YouTube〈GPT-6.3 Astra 首发实测:它听出了电话里的麻将声〉(Mia 码上 AI,2026-12-12,13 分 35 秒,**該片無字幕,逐字稿以 CPU 版 faster-whisper `large-v3-turbo` 轉錄,非官方字幕**;專有名詞已依官方來源校正,見附錄「字幕還原」)

**整理日期:** 2026-12-13
**立場揭露:**
- Gary Chen 說明欄第一行推自家 Skool 社群(「查看完整文章還有提示詞模板」),屬自家付費產品;本文只整理影片公開內容,不轉述付費內容。
- Why QQ 說明欄沒有業配,自述「案例均為作者公開分享,未經我們複現;跑分以 OpenAI 公布為主」。
- Mia 說明欄只有頻道會員連結,沒有業配;她的四場「視聽考試」是自己出題、自己計費的摸底測試,沒有公開題目檔。

**一手來源(本篇已讀):** OpenAI 發布文、`gpt-6.3-astra` 模型頁(含長上下文定價)、Latest model / Persistent reasoning / Audio understanding / Video understanding 四份 API 文件、Deployment Safety(System Card)、Artificial Analysis 模型頁與專文、Anthropic 官方定價頁、Simon Willison 部落格、Hacker News 發布主帖(含 OpenAI 員工 Ted Sanders 留言)、Theo 的實測影片字幕。X 貼文(Sam Altman、OpenAIDevs、各 demo 作者)全部回 HTTP 402 讀不到,相關內容標「未能核實」。

---

## 一句話總結

GPT-6.3 Astra(2026-12-11 發布,距 [[gpt-6-2-astra-sol-reliability-regression-theo-system-card-why-qq|GPT-6.2 Astra]] 不到一個月)在官方 9 項跑分拿 7 項第一,但綜合智能只追平、略輸 Claude Fable 5.2(Artificial Analysis 64 對 64.8)。真正的變化有三個:**同樣的單價下,完成任務花的 token 少很多**;**聲音直接當 token 處理、影片用 `video_read` 工具自己挑片段看**;**新增最長 24 小時的持久模式**。三位作者的共同結論是 6.2「難合作」的老毛病大致修好了,但持久模式又貴又不保證更好,音視訊能力也不能當測量儀器用。

## 重點整理

- **規格與價格(已核實,官方模型頁):** model id `gpt-6.3-astra`;上下文 1,050,000 token(最大輸入 922,000)、最大輸出 128,000;知識截止 2026-05-18;輸入模態 text / image / audio,輸出只有 text。單價和 6.2 相同:輸入 8、快取讀取 0.40、輸出 40 美元 / 百萬 token。**單次輸入超過 272,000 token,整個請求改用 16 / 0.80 / 60 美元**。Batch 半價,fast mode 兩倍。
- **可用性(已核實,發布文):** ChatGPT 與 Codex 的 Plus、Pro、Business、Edu、Enterprise;Plus / Pro / Business 的用量上限提高到 6.2 的 3 倍;API 標準與 fast 模式服務速度提升 25%。官方名單沒有 Free 與 Go。Ted Sanders 在 HN 補充:提高的是「上限」,不是消耗速度。
- **原生音訊(已核實,API 文件):** Responses API 直接收音檔,單段最長 20 分鐘;上下文約每分鐘 600 token,計費按每分鐘 1,200 輸入 token(含 2 倍音訊乘數),一小時 72,000 token。以 8 美元 / 百萬換算約 0.58 美元 / 小時(Mia 的「58 美分」算法正確)。
- **影片理解(已核實,API 文件):** 透過原生 `video_read` 工具,模型自己決定看哪段、用幾 fps、什麼解析度,可以重看同一段;相似畫格會壓縮以省 token。可選擇伺服器端或客戶端執行。Codex CLI 目前還不收影音附件,要靠 FFmpeg(Why QQ 引 CyberQ,未能核實)。
- **持久模式(已核實,發布文與 API 文件):** 在 Codex 和 Responses API 提供,API 端是 beta。設定方式是 `reasoning.experimental.persistent.deadline = "24h"`(目前唯一值),要搭配 hosted `clock` 工具,而且不能同時設定 `reasoning.effort`。官方內部評測:數學研究題 67.3%(max)提升到 78.5%;KernelGen 1P 60.8% 提升到 76.5%。
- **第三方(已核實,Artificial Analysis):** 智能指數 Astra max 64(比 6.2 多 2 分),Fable 5.2 約 65,排第 2;每題成本 6.13 對 26.54 美元,約四分之一;Fable 每題多用約 23 萬輸出 token。**持久模式只得 63、比 max 低 1 分,成本是 max 的 3 倍**,但 AA 把截止時間設成各評測自己的時限,沒有測 24 小時長跑。
- **官方頭條「Terminal-Bench 4.1 贏、成本十分之一」(已核實,但口徑是官方自報):** 67.3% / 4.40 美元,對 Opus 5.5 65.8% / 14.30、Fable 5.2 65.8% / 49.98、Gemini 4 Neon 61.2% / 5.82。分數只領先 1.5 個百分點,成本差約 11 倍;對手的推理等級與測試環境沒有完整揭露。
- **安全(已核實,System Card):** 「尊重警告」測試的違規率由 17.4% 升到 29.3%,AgentReplay 由 12.30% 升到 30.25%,主要是低嚴重度動作。模型更堅持繞過障礙,需要許可時更可能不問就做。另外,良性生物題的「避免不必要拒答」率由 92.0% 降到 70.1%,官方自己標為退步。
- **反向訊號(已核實,AA 專文):** Coding Agent Index 是「模型 + 外殼」一起評,Codex + Astra 55,低於 Claude Code + Fable 5.2 的 58 與 Antigravity CLI + Gemini 4 Neon 的 59;AA-Omniscience 幻覺率 64%,上升 5 點。
- **未證實:** Sam Altman「Please forgive us for the last model」貼文、持久模式「想 44 分鐘 / 跑 13 小時」、長影片問答「成本 1/20、準確率只漲 1 點」、「最省檔位新一代輸給上一代」、Codex 裡的無限符號開關,以及各 demo 的細節(都在 X 上,讀不到)。

---

## 一、發布內容:能力、價格、可用性

### 1.1 原生音視訊:從「先轉文字、再抽截圖」到「直接聽、自己挑片段看」

以前的流程是先用 ASR 把語音轉成文字,再從影片抽單張截圖給模型看。語氣、背景聲、畫格之間的動作,都在轉換時丟掉了。6.3 的做法(發布文與 API 文件):

```mermaid
flowchart LR
    subgraph OLD["舊流程:先轉換再理解"]
        A1["錄音"] --> A2["ASR 轉文字"] --> A3["模型只看到字"]
        B1["影片"] --> B2["抽單張截圖"] --> B3["模型看靜態畫面"]
    end
    subgraph NEW["GPT-6.3 Astra"]
        C1["錄音"] --> C2["音訊直接當 token<br/>約 600 token / 分鐘"] --> C3["語氣、背景聲都在"]
        D1["影片"] --> D2["video_read 工具<br/>模型自選片段、fps、解析度"] --> D3["相似畫格合併編碼<br/>看不清就重看"]
    end
```

- **音訊**:檔案上傳(Files API)或 base64 內嵌皆可;格式 wav / mp3 / m4a / webm / ogg / pcm;單檔 100 MiB、內嵌 50 MiB,**每個請求解碼後音訊合計不能超過 64 MiB**(含先前回合),超過回 `audio_too_large`。一小時的通話,官方建議切成四段 15 分鐘分別分析,時間戳要自己加上每段的起點,而且各段的「Speaker 1」不保證是同一人。要完整逐字稿,官方建議改用轉錄 API。
- **影片**:`video_read` 是模型主動呼叫的工具。文件的例子是:提到 12:30 有變化,模型就去看 12:29–12:31,以每秒 2 格讀 4 格。**不另收「讀影片」費用,只收它實際看的畫格與音訊 token**,同一段讀兩次就算兩次。客戶端模式要依時間順序回傳 JPEG / PNG 與一段 WAV / M4A。
- **官方示範(已核實,發布文):** 給一段 AI 生成、只有發球方身後一個機位的網球影片,模型用擊球聲加球的運動還原三維軌跡,並產生俯視與透視兩個新視角。發布文還引了客服公司 Fin 的說法:音訊感知在 215 段中有 204 段與人類判斷一致,30 段電話壓縮音質的片段全對。

### 1.2 持久模式(persistent reasoning)

```mermaid
flowchart TD
    A["設定 deadline 24h<br/>加上 clock 工具<br/>不設 reasoning.effort"] --> B["嘗試一種做法"]
    B --> C["寫程式、跑測試、自我檢查"]
    C --> D{"通過驗收?"}
    D -- "是" --> E["提早收工"]
    D -- "否" --> F["質疑原本假設<br/>把這輪學到的帶進下一輪"]
    F --> B
    C --> G{"到截止時間?"}
    G -- "是" --> H["status incomplete<br/>reason: reasoning_deadline_exceeded"]
```

和 reasoning effort 的差別(API 文件原意):**effort 決定「這一次想多少 token」;持久模式則是讓模型在截止時間前自己安排時間,反覆嘗試與驗證**,適合能自我檢查的任務(排程、對照約束條件測試)。工程上要注意:

| 規則 | 內容 |
|---|---|
| 截止時間 | 新的使用者回合會重新給 24 小時;回傳工具結果、中途補充指示都不會延長;壓縮(compaction)後不會重給 |
| 等待時間 | 排隊時間、等工具的時間都算在截止時間內 → 建議用 `background: true` |
| 逾時 | 截止後才回的工具結果會被 HTTP 400 拒收 |
| 有副作用的工具 | 先記錄操作與 `call_id` 再執行、完成後存結果,避免當機重來時重複寫入外部系統 |
| 不支援 | Conversations API、`truncation` 參數、Responses API 的多代理 |
| 成本 | 文件只警告「可能增加 token 用量與成本」,沒有給價格公式 |

### 1.3 官方跑分表(OpenAI 自報,括號為每題成本)

| 基準 | GPT-6.3 Astra | Claude Opus 5.5 | Claude Fable 5.2 | Gemini 4 Neon |
|---|---|---|---|---|
| Vals Index v2.3(專業工作) | **71.7%**(15.94) | 68.6%(24.93) | 70.4%(17.93) | 69.8%(7.36) |
| AA Intelligence Index v5.0.2 | 64.0(6.13) | 59.1(10.04) | **64.8**(26.54) | 61.5(6.44) |
| Terminal-Bench 4.1 | **67.3%**(4.40) | 65.8%(14.30) | 65.8%(49.98) | 61.2%(5.82) |
| FrontierCode-AA 2.0 | 48.4%(7.78) | 46.9%(13.46) | **48.8%**(43.37) | 44.4%(8.65) |
| Vals Code Migration v1.1 | **89.6%**(46.77) | 80.5%(72.30) | 85.8%(68.68) | 75.8%(18.09) |
| Terminal-Bench-Science 0.1 | **78.9%**(10.28) | 63.3%(23.21) | 74.6%(—) | 70.5%(—) |
| Harvey Legal Agent-AA v1.1 | **17.5%**(13.22) | 4.2%(17.93) | 7.2%(39.84) | 5.8%(7.57) |
| Julius DeepFinance | **64.7%**(5.99) | 54.8%(8.63) | 62.0%(37.77) | — |
| Data Science(內部) | **51.0%**(13.83) | 38.9%(15.74) | 43.5%(42.31) | 45.7%(5.24) |

- 9 項中 Astra 拿 7 項第一,輸 Fable 的兩項分別差 0.8 與 0.4 分。Mia 說「7 項第一、輸兩項都只差零點幾分」正確。
- 其他官方能力:855 個網站需求中,評審約五分之四偏好 6.3 做的網站(對比 6.2);3D 模型轉 2D 工程圖、PCB 佈局、密集組裝與模擬(提到與 Mazda 的合作);做影片與動畫時更貼近分鏡。官方發布片就是模型用程式產生的。
- Datadog 的 Matt Lee 說它「用將近一半的 token、更少時間達到相同或更好的結果」。引文沒有寫明比較對象,Mia 說成「別家的一半」,屬於她的解讀。

### 1.4 價格怎麼和對手比

| 項目(每百萬 token) | GPT-6.3 Astra | Claude Fable 5.2 | Claude Opus 5.5 |
|---|---|---|---|
| 輸入 | 8 | 8 | 4 |
| 快取讀取 | 0.40 | 0.20 | 0.20 |
| 輸出 | 40 | 40 | 20 |
| 長上下文 | **超過 272K 整個請求改用 16 / 60** | 1M 內同價 | 1M 內同價 |

所以 Mia 說「兩家標價一模一樣」只對輸入與輸出成立:Astra 的快取讀取貴一倍,而且有 272K 價格懸崖;Fable 在 1M 內不加價(Anthropic 定價頁)。Gary 說「單價是 Opus 5.5 的兩倍」正確。**官方頭條的十倍差距不是來自單價,而是來自 token 用量**:AA 量到 Fable 每題多用約 23 萬輸出 token,約是 Astra 的 6 倍。這和本庫 [[gpt-6-astra-token-efficiency-and-harness|GPT-6 那篇]]講的「token 效率不等於成本效率」是同一條主線。不過在長上下文場景,272K 懸崖會把差距吃掉一部分。

---

## 二、三位作者各自的實測與觀點

### 2.1 Gary Chen:成本與速度才是重點,「6.2 的老毛病」大致修好

- **開場**([0:05](https://www.youtube.com/watch?v=XUHZnUieOqA&t=0s)):Gary 轉述 Sam Altman 的發文「Please forgive us for the last model / We are so back」(X 讀不到,未能核實)。他形容 6.2 跟它合作很累:沒看完檔案就說做完、話太省、額度燒很快([0:43](https://www.youtube.com/watch?v=XUHZnUieOqA&t=33s))。
- **跑分只講一分鐘**:AA 綜合聰明度 64 對 Fable 64.8,成本約四分之一([1:17](https://www.youtube.com/watch?v=XUHZnUieOqA&t=67s));Terminal-Bench 每題 4.4 對 Opus 5.5 約 14、Fable 近 50 美元([1:46](https://www.youtube.com/watch?v=XUHZnUieOqA&t=96s))。
- **真實專案(Theo)**([2:12](https://www.youtube.com/watch?v=XUHZnUieOqA&t=122s)):拿 T3 Code 的真實 issue 同時丟給幾個模型,第一輪花費約 Fable / Opus 的一半,總時長 1 小時 27 分,第二快的 Opus 5.5 要 2 小時 59 分。我讀了 Theo 的字幕確認吻合,但 **Gary 漏了一點:第一輪 Gemini 4 Neon 是 12.49 美元,Astra 是 12.85 美元,兩者幾乎打平**。Theo 解釋快的原因是「知道跑大型測試要花時間」,Gary 延伸成「不會每改一點就重跑整套測試」([2:34](https://www.youtube.com/watch?v=XUHZnUieOqA&t=144s))。
- **Demo 三組**:Sutro Baths 用 Blender 重建,只下兩個 prompt([3:32](https://www.youtube.com/watch?v=XUHZnUieOqA&t=202s));Matthew Berman 的紐約街區剖面([4:19](https://www.youtube.com/watch?v=XUHZnUieOqA&t=249s));巴黎地鐵模擬器([4:57](https://www.youtube.com/watch?v=XUHZnUieOqA&t=287s));三行 prompt 的模型火車([5:34](https://www.youtube.com/watch?v=XUHZnUieOqA&t=324s));Ethan Mollick 的 Mossmere 小鎮,模型一度想用生圖模型交差,被教授擋下([6:07](https://www.youtube.com/watch?v=XUHZnUieOqA&t=357s));梅西進球的防守分析加旁白加配樂,30 分鐘完成([6:43](https://www.youtube.com/watch?v=XUHZnUieOqA&t=393s));獨木舟暴風雨,18 分鐘、瀏覽器即時 3D([7:29](https://www.youtube.com/watch?v=XUHZnUieOqA&t=439s));Linea GT 賽車遊戲,持久模式連跑 24 小時、約 10 億 token([8:14](https://www.youtube.com/watch?v=XUHZnUieOqA&t=484s))。Sutro Baths 這件 Simon Willison 也點名推薦(已核實作品存在),其餘細節都在 X 上(未能核實)。這類「用程式碼做 3D」的做法,可對照 [[blender-threejs-three-ways-glb-mcp-code-only-oceanads|Blender 與 Three.js 的三種做法]]。
- **持久模式**([8:38](https://www.youtube.com/watch?v=XUHZnUieOqA&t=508s)):Gary 把它說成「讓你跟 AI 脫鉤,下班前丟、隔天看結果」。數學題「想 44 分鐘答對 67%、持久模式做 13 小時答對 78.5%」([9:09](https://www.youtube.com/watch?v=XUHZnUieOqA&t=539s)):67.3% 與 78.5% 已核實,**44 分鐘與 13 小時在發布文找不到**(說明欄把它歸給發布文與 OpenAIDevs 貼文,後者讀不到)。
- **自己的測試**:一句 prompt 要一支 30 秒、一鏡到底的「太空俯衝到台北便利商店」動畫,約 20 分鐘完成。模型自己寫 C++ 逐格渲染、程式合成配樂,還留下逐格檢查工具;但街道與便利商店都是編的([10:46](https://www.youtube.com/watch?v=XUHZnUieOqA&t=636s))。
- **三個老毛病**([11:52](https://www.youtube.com/watch?v=XUHZnUieOqA&t=702s)):①說做完就是真的做完;②卡住會自己繞路,不會雙手一攤;③回覆先講結論、像人話。這和官方提示指南「區塊只影響部分任務時,先完成其餘部分並說明沒做完的」一致,AA 的個性評測也顯示 Warmth 由第 63 百分位升到第 81。**結論**:「沒什麼 trade-off 的升級」,要把 Codex 從冷宮放出來([12:41](https://www.youtube.com/watch?v=XUHZnUieOqA&t=751s))。

### 2.2 Why QQ:工程師視角,處處提醒口徑

- **音視訊**([0:52](https://www.youtube.com/watch?v=iURy280LsuU&t=42s)):講法和官方文件一致,包括「連續幾格一起編碼」「關鍵片段回頭用更高幀率重看」。網球示範見 [1:18](https://www.youtube.com/watch?v=iURy280LsuU&t=68s)。
- **模型能力和客戶端能力要分開**([1:37](https://www.youtube.com/watch?v=iURy280LsuU&t=87s)):引用台灣媒體 CyberQ 的實測,Codex CLI 附件還不收影音,6.3 會自己叫 FFmpeg 切出音軌;英文語音一字不差,影片仍要拆格。API 端的影片理解則走 `video_read`([9:33](https://www.youtube.com/watch?v=iURy280LsuU&t=563s))。CyberQ 原文找不到(未能核實),但「API 有、CLI 未必有」的提醒本身成立。
- **持久模式**([2:01](https://www.youtube.com/watch?v=iURy280LsuU&t=111s)):他說得最精確:「把推理等級換成截止時間,最長 24 小時」([2:09](https://www.youtube.com/watch?v=iURy280LsuU&t=119s));兩組內部評測的數字([2:22](https://www.youtube.com/watch?v=iURy280LsuU&t=132s)、[2:30](https://www.youtube.com/watch?v=iURy280LsuU&t=140s))都已核實。
- **成本**([3:07](https://www.youtube.com/watch?v=iURy280LsuU&t=177s)):把 Terminal-Bench 四家的分數與每題成本完整唸出,算出「差了約十一倍」,並提醒這是 OpenAI 自己公布、對手推理等級沒完整揭露([3:39](https://www.youtube.com/watch?v=iURy280LsuU&t=209s))。價格、3 倍額度、提速 25%、105 萬上下文都已核實([3:51](https://www.youtube.com/watch?v=iURy280LsuU&t=221s))。
- **第三方評測**([6:09](https://www.youtube.com/watch?v=iURy280LsuU&t=359s)):HN 主帖(我查時 1,712 分、965 則留言)與 Ted Sanders 的留言「持久模式比較貴,而且不一定更好」(已核實,原文 "fairly expensive and not always better");AA 持久模式 63 分、成本是 max 的 3 倍、沒測 24 小時長跑([6:57](https://www.youtube.com/watch?v=iURy280LsuU&t=407s),已核實);Simon Willison 的鵜鶘騎腳踏車,max 版後腿與踏板畫到後輪前面([7:14](https://www.youtube.com/watch?v=iURy280LsuU&t=424s),圖層錯誤已核實;「他更喜歡 xhigh」部落格沒有明說,是隱含的)。CyberQ 的另一組對比:Agent 題 token 少三成,前端題成本反而上升([7:32](https://www.youtube.com/watch?v=iURy280LsuU&t=442s),未能核實)。
- **五點建議**([8:08](https://www.youtube.com/watch?v=iURy280LsuU&t=478s)):①提示詞寫成「目標 + 驗收 + 可自行決定的事項」(對得上官方 Latest model 指南);②推理等級依任務分配,先用低檔,失敗再升級([8:28](https://www.youtube.com/watch?v=iURy280LsuU&t=498s));③注意 272K 價格斷點,新費率作用於整個請求([8:47](https://www.youtube.com/watch?v=iURy280LsuU&t=517s),已核實);④「外硬內軟」:內部給模型自主空間,外層守住權限隔離、預算上限、Git 快照、獨立測試與人工審批([9:06](https://www.youtube.com/watch?v=iURy280LsuU&t=536s));⑤升級模型後要檢查外殼、Skills 與回歸測試。

### 2.3 Mia:四場「視聽考試」,耳朵眼睛很好,但不是儀器

**官方部分**:Mia 把公告整理成五件事:能聽能看、寫程式、碰硬體、用程式做影片、持續模式([1:33](https://www.youtube.com/watch?v=XjGJHa7URPQ&t=83s))。值得記的細節:
- 單段錄音最長 20 分鐘([2:35](https://www.youtube.com/watch?v=XjGJHa7URPQ&t=145s),已核實);一小時錄音約 58 美分([2:42](https://www.youtube.com/watch?v=XjGJHa7URPQ&t=152s),用文件的每小時 72,000 token × 8 美元重算吻合)。
- 「一小時長影片答一題,花費只有上一代的二十分之一,但準確率只漲一個點」([2:47](https://www.youtube.com/watch?v=XjGJHa7URPQ&t=157s)):發布文只有一句 LVBench 的圖說,沒有文字數字,可能在圖表裡(未能核實)。
- 「思考開到最省那一檔,新一代反而輸給上一代,只在一張小圖裡」([5:36](https://www.youtube.com/watch?v=XjGJHa7URPQ&t=326s)):文字版發布文與 AA 專文都沒有低檔對比(未能核實)。
- Codex 開關在「檔位滑桿旁的無窮符號」,按鈕寫「可能消耗更多額度」,但她自己的 Codex 還沒看到([4:33](https://www.youtube.com/watch?v=XjGJHa7URPQ&t=263s))。發布文只說「可以在 Codex 設定裡開啟」(UI 細節未能核實)。
- 安全小字([6:12](https://www.youtube.com/watch?v=XjGJHa7URPQ&t=362s)):「更容易無視警告繼續做」已核實,System Card 的數字見重點整理。她的做法是「動文件前先把不許碰的說死」。

**她的考試規則**([6:34](https://www.youtube.com/watch?v=XjGJHa7URPQ&t=384s)):Astra 只准用耳朵和眼睛、不准寫程式;Claude Fable 5.2 不能直接聽、看,所以工具隨便用。兩邊開同一檔思考,Astra 每題答 3 遍,Fable 只跑 1 遍。她自己說「不公平,故意的」。

| 場次 | 題目 | GPT-6.3 Astra(只用耳朵或眼睛) | Claude Fable 5.2(寫程式硬解) |
|---|---|---|---|
| 1 加班電話([7:02](https://www.youtube.com/watch?v=XjGJHa7URPQ&t=412s)) | 說在加班,背景有麻將聲 | 3 遍都判斷撒謊、都聽出麻將;最快 28 秒,約 11 美分 | ASR、頻譜圖、聲音分類模型,30 次工具呼叫、7 分 41 秒、2 美元;判斷「像娛樂場所」,麻將、乒乓或台球不敢下定論 |
| 2 奶茶店三人點單([7:47](https://www.youtube.com/watch?v=XjGJHa7URPQ&t=457s)) | 每人 5 項,共 15 項 | 3 遍約 30 多秒交卷,2 遍全對、1 遍錯 1 項 | 錯開版:按音高拆人聲,15 項全對,25 分 37 秒、9.3 美元;同時開口版 30 分鐘超時 |
| 2b 五人同時點單([8:47](https://www.youtube.com/watch?v=XjGJHa7URPQ&t=517s)) | 25 項 | 三遍分別對 11、16、17 項;聽不清就編飲料名(如「芋泥波波抹茶拿鐵」),但都標了哪些是猜的 | 未測 |
| 3 找錯音([9:22](https://www.youtube.com/watch?v=XjGJHa7URPQ&t=552s)) | 兒歌某音低半音 | 9 遍對 8 遍 | 頻率分析,20 多秒,全對 |
| 3b 低 40 音分([9:53](https://www.youtube.com/watch?v=XjGJHa7URPQ&t=583s)) | 不到半音的一半 | 3 遍 3 個答案,全錯;最久聽了 7 分鐘 | 25 秒答出「第 10 個音、偏低 40 音分」 |
| 4 猜杯子([10:23](https://www.youtube.com/watch?v=XjGJHa7URPQ&t=613s)) | 最難:5 杯,0.14 秒換一次 | 自己把幀率調到 30 fps,10 段各 3 遍,30 遍全對 | 拆成 232 張圖寫程式追蹤,最難三段全對,每段 5–6 分鐘、約 2 美元 |

- **帳單**([11:36](https://www.youtube.com/watch?v=XjGJHa7URPQ&t=686s)):Astra 答了 54 遍、Fable 答了 10 遍,都約 24 美元;每遍 0.44 對 2.4 美元,約 5 倍多,不是官方的 10 倍。她自己提醒這是按 API 標價折算,Fable 每題只跑一遍,只能算摸底([11:55](https://www.youtube.com/watch?v=XjGJHa7URPQ&t=705s))。
- **彩蛋**([12:02](https://www.youtube.com/watch?v=XjGJHa7URPQ&t=712s)):拿掉「不准寫程式」後,Astra 三題都先寫程式。猜杯子 44 秒答對,比用眼睛快也更省;加班電話則放慢、濾波、抠掉人聲,折騰五分鐘後改判「台球廳」。所以想讓它用耳朵時,提示詞要寫「直接聽,別寫程式分析」([12:32](https://www.youtube.com/watch?v=XjGJHa7URPQ&t=742s))。
- **她的判斷**([12:38](https://www.youtube.com/watch?v=XjGJHa7URPQ&t=748s)):耳朵和眼睛不是噱頭,但不要當儀器用;像「差幾音分」這種要測量的事,讓它寫程式。

### 2.4 三人觀點對照

| 面向 | Gary Chen | Why QQ | Mia |
|---|---|---|---|
| 最在意 | 成本、速度、好不好合作 | 口徑、工程邊界、成本斷點 | 音視訊到底多可靠 |
| 對持久模式 | 正面,「下班丟、隔天看」;有提醒很耗額度 | 謹慎:AA 63 分比 max 低、貴 3 倍,只給長任務 | 中性,提醒「加班費你出」 |
| 對跑分 | 簡短帶過,強調成本 | 逐項標「官方自報」 | 「好看的才上桌」,用自己的帳單驗 |
| 結論 | 沒什麼 trade-off 的升級 | 外硬內軟,區分模型與客戶端能力 | 感知交給 Astra,測量交給程式 |

---

## 三、和前代、競品比較(先看條件是否相同)

```mermaid
flowchart TD
    A["官方:Terminal-Bench 4.1<br/>成本只有 Fable 的 1/10"] --> B{"條件相同嗎?"}
    B --> C["OpenAI 自報<br/>對手推理等級未完整揭露"]
    B --> D["單一基準<br/>分數只差 1.5 個百分點"]
    E["AA 智能指數<br/>每題成本約 1/4"] --> F["第三方、同一套題<br/>Astra 用 max"]
    G["Mia 帳單<br/>約 5 倍"] --> H["自出題、Fable 每題 1 遍<br/>只算摸底"]
    I["Theo 真實 issue<br/>首輪約一半"] --> J["個人專案<br/>Neon 幾乎同價"]
    C --> K["十倍是上限,不是平均"]
    D --> K
    F --> K
    H --> K
    J --> K
```

| 比較 | 數字 | 條件 | 判讀 |
|---|---|---|---|
| vs GPT-6.2 Astra | AA 智能指數 +2(62 → 64),每題只多約 4k 輸出 token | 第三方,max 對 max | 小幅進步,幾乎不加成本 |
| vs GPT-6.2 Astra | 網站偏好約 4/5 | OpenAI 內部 855 題 | 官方自評 |
| vs Fable 5.2 | AA 64 對 64.8,成本 6.13 對 26.54 | 第三方,同套題 | 「追平、便宜約 4 倍」是最可靠的版本 |
| vs Fable 5.2 | TB4.1 成本 4.40 對 49.98 | 官方自報 | 十倍是特定基準的上限 |
| vs Fable 5.2 | Coding Agent Index 55 對 58 | 第三方,模型加官方外殼一起評 | 搭配外殼後 Codex + Astra 反而落後,呼應 [[gemini-4-neon-harness-swe-sweep-12-8-vs-39-why-qq\|harness 決定分數]] |
| vs Opus 5.5 | 單價 Astra 是兩倍,TB4.1 每題成本約 1/3 | 官方定價 + 官方自報 | 單價不能直接當成本 |
| vs Gemini 4 Neon | TB4.1 每題 4.40 對 5.82;Theo 首輪 12.85 對 12.49 | 官方自報 / 個人實測 | 和 Neon 成本差距小 |
| 持久模式 vs max | AA:63 對 64,成本 3 倍 | 截止時間依各評測時限,不是 24h | 短任務用持久模式不划算 |
| 持久模式 vs max | 數學 67.3 → 78.5,KernelGen 60.8 → 76.5 | OpenAI 內部,每題最多 24h | 只對「能自我驗證的長任務」有效 |

> ⚠️ 同名不同口徑:System Card 自我改進章節也有 KernelGen 1P,數字是 90.04%,和發布文的 60.8% / 76.5% 對不上。兩邊的設定與計分方式沒寫清楚,不要混著引用。

---

## 四、判讀

1. **這代的賣點是「單位任務成本」,不是智能上限。** AA 綜合分數只追平 Fable;但同樣的單價下 token 少很多,所以「便宜」來自行為(不繞路、知道何時收手),不是降價。這種優勢會隨任務形態變動:Mia 的帳單是 5 倍,CyberQ 前端題甚至變貴(未能核實),長上下文還有 272K 懸崖。
2. **6.2 的問題是「可合作性」,6.3 修的也是這個。** Gary、Ted Sanders、Theo 都把重點放在「說做完就是真做完、話講清楚」。這呼應本庫 6.2 那篇:綜合分數高,不等於長時間委託靠得住。不過 System Card 也顯示「更堅持」的代價:越過警告、不問就做的比率上升。所以[[long-running-agents-goal-evaluation|長時間 Agent]] 的外層護欄要更硬,不能放鬆。
3. **持久模式是「時間預算」旋鈕,不是更聰明的旋鈕。** 官方的大幅提升都出現在「有明確驗收、可以反覆試」的題目(數學證明、kernel 效能)。AA 用短時限評測時反而低 1 分、貴 3 倍。適用條件是:任務能自我驗證、值得花 24 小時、有冪等的副作用紀錄。
4. **音視訊是「感知」,不是「測量」。** Mia 的 40 音分題和五人點單題剛好畫出邊界:辨識情境(麻將聲、誰點了什麼)很強;精確數值與高重疊語音會猜、會編。好在它會標出哪些是猜的,下游流程應該讀這個標記。
5. **模型能力不等於客戶端能力。** API 有 `video_read`,Codex CLI 附件未必收影音;持久模式在 API 是 beta,Codex 開關還在陸續開放。升級前先確認外殼支援什麼。

---

## 應用案例

### 案例 1:客服通話稽核(音訊原生理解的成本試算)
一家電商每天要抽查 200 通、平均 12 分鐘的客服電話,看客人語氣有沒有轉怒、背景有沒有異常。
- 每通 12 分鐘小於 20 分鐘上限,不用切段。計費 12 × 1,200 = 14,400 輸入 token,約 0.115 美元;200 通約 23 美元 / 天(不含輸出與提示詞)。
- 超過 20 分鐘的長通話切成 15 分鐘一段,時間戳自己加上段落起點,不要假設各段的 Speaker 1 是同一人。
- 要逐字稿存檔的仍走轉錄 API;要「語氣、背景聲」判斷的才走 6.3 原生音訊。
- 照 Mia 的彩蛋,提示詞寫明「直接聽,不要寫程式分析」,否則它可能先去做濾波。

### 案例 2:推理等級的升級階梯(Coding Agent)
照 Why QQ 的第二點,把 Codex 任務分成四級:
- 日常元件、簡單 bug 用 `low` / `medium`;跨模組問題用 `high` / `xhigh`;疑難演算法用 `max`。
- 大型遷移、效能搜尋才考慮持久模式。
- 規則是「先低檔,失敗才升一級」,並記錄每級的通過率與花費。兩週後若 `medium` 的通過率已經夠,就不要因為「新模型」預設開 `max`。

### 案例 3:用持久模式跑一晚效能優化(含護欄)
目標:「把首頁的渲染耗時降低 20%,達到驗收或用完預算就停」。
- 驗收:固定的 benchmark 腳本加完整回歸測試,寫進提示詞(官方指南的 outcome + verification)。
- API:`background: true`、`clock` 工具、`deadline: "24h"`,不設 `effort`。
- 外層(外硬內軟):在獨立分支或容器裡跑,每輪 Git 快照;部署類工具先記 `call_id` 再執行;設帳單上限;早上由人審 diff。
- 對照組:同一任務用 `max` 跑一次,比較品質與 token。AA 的結果提醒持久模式未必更好。

### 案例 4:長上下文的價格懸崖
一次把整個 monorepo(350K token)塞進請求,會讓**整個請求**改用 16 / 60 美元,而不只是超出的部分加價。改成檢索相關檔案、壓縮歷史,把每次輸入壓在 272K 以下;同類任務若必須常態超過 1M 內的 272K,Fable 5.2 的「1M 內同價」反而可能比較省,要實際算。

### 案例 5:感知與測量分工
樂器教學 App 要判斷學生「彈錯哪個音、偏多少」:
- 「哪一段聽起來不順、節奏亂」交給 6.3 直接聽。
- 「偏低幾音分」改由模型寫音高偵測程式(或直接用 DSP 函式庫)計算。Mia 的 40 音分題顯示用耳朵是在抽籤。

---

## 附錄:查證紀錄

| 主張 | 影片時間 | 一手來源 | 結果 |
|---|---|---|---|
| 上下文 105 萬 token | Why QQ [4:05](https://www.youtube.com/watch?v=iURy280LsuU&t=235s) | 官方模型頁:1,050,000 | ✅已核實 |
| 輸入 8、快取 0.4、輸出 40 美元,單價和 6.2 相同 | Gary [2:58](https://www.youtube.com/watch?v=XUHZnUieOqA&t=168s);Why QQ [3:51](https://www.youtube.com/watch?v=iURy280LsuU&t=221s) | 發布文、模型頁 | ✅已核實 |
| 超過 272K 輸入,整個請求改用 16 / 60 美元 | Why QQ [8:47](https://www.youtube.com/watch?v=iURy280LsuU&t=517s) | 模型頁 | ✅已核實 |
| 單價比 Opus 5.5 貴一倍 | Gary [3:05](https://www.youtube.com/watch?v=XUHZnUieOqA&t=175s) | Anthropic 定價頁:Opus 5.5 為 4 / 20 | ✅已核實 |
| Astra 與 Fable 標價一模一樣 | Mia [5:22](https://www.youtube.com/watch?v=XjGJHa7URPQ&t=312s) | Anthropic 定價頁:Fable 8 / 40,但快取讀取 0.20 對 0.40,且 Fable 在 1M 內不加價 | ⚠️需修正(只有輸入與輸出相同) |
| Plus / Pro / Business 用量 3 倍、API 提速 25%、Free 與 Go 沒有 | Why QQ [3:58](https://www.youtube.com/watch?v=iURy280LsuU&t=228s);Mia [5:49](https://www.youtube.com/watch?v=XjGJHa7URPQ&t=339s) | 發布文(名單為 Plus/Pro/Business/Edu/Enterprise) | ✅已核實 |
| 聲音直接當 token、可聽語氣與背景聲 | Why QQ [1:00](https://www.youtube.com/watch?v=iURy280LsuU&t=50s);Mia [1:33](https://www.youtube.com/watch?v=XjGJHa7URPQ&t=83s) | 發布文、Audio understanding 文件 | ✅已核實 |
| 影片連續幾格一起編碼、可回頭高幀率重看 | Why QQ [1:09](https://www.youtube.com/watch?v=iURy280LsuU&t=59s);Mia [2:22](https://www.youtube.com/watch?v=XjGJHa7URPQ&t=132s) | 發布文、Video understanding 文件 | ✅已核實 |
| 網球單機位還原三維軌跡、生成俯視與透視視角 | Why QQ [1:18](https://www.youtube.com/watch?v=iURy280LsuU&t=68s);Mia [1:54](https://www.youtube.com/watch?v=XjGJHa7URPQ&t=104s) | 發布文 | ✅已核實 |
| 鋼琴「左手手腕先走」示範 | Mia [2:07](https://www.youtube.com/watch?v=XjGJHa7URPQ&t=117s) | 發布文文字版沒有;可能在官方發布影片 | ❓未能核實 |
| 單段錄音最長 20 分鐘 | Mia [2:35](https://www.youtube.com/watch?v=XjGJHa7URPQ&t=145s) | Audio understanding 文件 | ✅已核實 |
| 一小時錄音約 58 美分 | Mia [2:42](https://www.youtube.com/watch?v=XjGJHa7URPQ&t=152s) | 文件:每小時 72,000 計費 token × 8 美元 = 0.576 | ✅已核實(重算) |
| 長影片一題成本為上一代 1/20、準確率只漲 1 點 | Mia [2:47](https://www.youtube.com/watch?v=XjGJHa7URPQ&t=157s) | 發布文只有 LVBench 圖說,無文字數字 | ❓未能核實 |
| 855 個網站需求、近五分之四偏好 6.3 | Why QQ [4:10](https://www.youtube.com/watch?v=iURy280LsuU&t=240s);Mia [3:02](https://www.youtube.com/watch?v=XjGJHa7URPQ&t=172s) | 發布文 | ✅已核實 |
| 程式語言遷移四模型最高 | Mia [3:02](https://www.youtube.com/watch?v=XjGJHa7URPQ&t=172s) | 發布文:Vals Code Migration 89.6% | ✅已核實 |
| Datadog:token 只有「別家」一半 | Mia [3:17](https://www.youtube.com/watch?v=XjGJHa7URPQ&t=187s) | 發布文引文 "almost half the tokens",沒寫比較對象 | ⚠️需修正(比較對象未明) |
| Dan Shipper(Every):「把我喜歡 OpenAI 模型的東西帶回來了」 | Mia [1:17](https://www.youtube.com/watch?v=XjGJHa7URPQ&t=67s) | 發布文引文 "brings back" | ✅已核實 |
| 3D 轉工程圖、PCB 佈局 | Mia [3:33](https://www.youtube.com/watch?v=XjGJHa7URPQ&t=203s) | 發布文 | ✅已核實 |
| 持久模式在 Codex 與 Responses API、API 為 beta、最長 24h | Why QQ [2:01](https://www.youtube.com/watch?v=iURy280LsuU&t=111s) | 發布文、Persistent reasoning 文件 | ✅已核實 |
| 數學研究題 67.3% → 78.5% | Why QQ [2:22](https://www.youtube.com/watch?v=iURy280LsuU&t=132s);Mia [4:24](https://www.youtube.com/watch?v=XjGJHa7URPQ&t=254s);Gary [9:09](https://www.youtube.com/watch?v=XUHZnUieOqA&t=539s) | 發布文 | ✅已核實 |
| 「想了 44 分鐘」「實際做 13 小時」 | Gary [9:09](https://www.youtube.com/watch?v=XUHZnUieOqA&t=539s) | 發布文沒有;OpenAIDevs 貼文讀不到(402) | ❓未能核實 |
| KernelGen 60.8% → 76.5% | Why QQ [2:30](https://www.youtube.com/watch?v=iURy280LsuU&t=140s) | 發布文;System Card 另有 90.04%(口徑不同) | ✅已核實(注意同名不同口徑) |
| Codex 開關是無窮符號、標「可能消耗更多額度」 | Mia [4:33](https://www.youtube.com/watch?v=XjGJHa7URPQ&t=263s) | 發布文只寫「可在 Codex 設定開啟」 | ❓未能核實 |
| 9 項 7 項第一,輸 Fable 的兩項只差零點幾分 | Mia [4:53](https://www.youtube.com/watch?v=XjGJHa7URPQ&t=283s) | 發布文跑分表(0.8、0.4 分) | ✅已核實 |
| TB4.1:67.3% / 4.40;Fable、Opus 65.8%;Neon 61.2% / 5.82;Opus 14.30;Fable 49.98 | Why QQ [3:11](https://www.youtube.com/watch?v=iURy280LsuU&t=181s);Gary [1:46](https://www.youtube.com/watch?v=XUHZnUieOqA&t=96s) | 發布文 | ✅已核實(官方自報) |
| 「最省檔位新一代輸給上一代」 | Mia [5:36](https://www.youtube.com/watch?v=XjGJHa7URPQ&t=326s) | 發布文文字與 AA 專文都沒有 | ❓未能核實 |
| AA 智能指數 64 對 Fable 64.8,成本 6.13 對 26.54 | Gary [1:17](https://www.youtube.com/watch?v=XUHZnUieOqA&t=67s);Why QQ [6:40](https://www.youtube.com/watch?v=iURy280LsuU&t=390s) | AA 模型頁(max 64、6.13)、AA 專文(Fable 約 65)、發布文表(64.8) | ✅已核實 |
| AA 持久模式 63、比 max 低 1 分、成本 3 倍、截止時間依各評測時限 | Why QQ [6:57](https://www.youtube.com/watch?v=iURy280LsuU&t=407s) | AA 專文 | ✅已核實 |
| Theo:首輪約 Fable/Opus 一半,1h27m 對 Opus 2h59m | Gary [2:12](https://www.youtube.com/watch?v=XUHZnUieOqA&t=122s) | Theo 影片字幕(Astra 12.85、Neon 12.49) | ✅已核實(漏提 Neon 同價) |
| HN 主帖 1,400 多讚、近 800 則留言 | Why QQ [6:09](https://www.youtube.com/watch?v=iURy280LsuU&t=359s) | HN Algolia:我查時 1,712 分、965 則 | ✅已核實(數字隨時間增加) |
| Ted Sanders:持久模式貴、不一定更好 | Why QQ [6:14](https://www.youtube.com/watch?v=iURy280LsuU&t=364s) | HN 留言原文 | ✅已核實 |
| Simon Willison:max 版後腿與踏板畫在後輪前、偏好 xhigh | Why QQ [7:14](https://www.youtube.com/watch?v=iURy280LsuU&t=424s) | Simon 部落格 2026-12-11 | ⚠️需修正(圖層錯誤屬實;「偏好 xhigh」為隱含) |
| CyberQ:Codex CLI 用 FFmpeg 切音軌;Agent 題 token 少三成、前端題 0.96 → 1.37 美元 | Why QQ [1:37](https://www.youtube.com/watch?v=iURy280LsuU&t=87s)、[7:32](https://www.youtube.com/watch?v=iURy280LsuU&t=442s) | 搜尋不到 CyberQ 原文 | ❓未能核實 |
| Reddit Pro 用戶:兩個 Agent 跑 15 分鐘用不到 1% 額度 | Why QQ [6:26](https://www.youtube.com/watch?v=iURy280LsuU&t=376s) | 未查到原帖 | ❓未能核實 |
| 越過警告、超出要求的操作增加 | Why QQ [9:06](https://www.youtube.com/watch?v=iURy280LsuU&t=536s);Mia [6:12](https://www.youtube.com/watch?v=XjGJHa7URPQ&t=362s) | 發布文;System Card:17.4% → 29.3%、AgentReplay 12.30% → 30.25% | ✅已核實 |
| API 影片理解走 `video_read` | Why QQ [9:33](https://www.youtube.com/watch?v=iURy280LsuU&t=563s) | Video understanding 文件 | ✅已核實 |
| Sam Altman「Please forgive us for the last model」 | Gary [0:05](https://www.youtube.com/watch?v=XUHZnUieOqA&t=0s) | X 貼文 402;搜尋找不到原句 | ❓未能核實 |
| Sutro Baths 用 Blender 重建 | Gary [3:32](https://www.youtube.com/watch?v=XUHZnUieOqA&t=202s) | Simon 部落格點名推薦 Sharif Shameem 的作品;製作細節在 X | ✅作品存在;細節❓ |
| Linea GT:24 小時、約 10 億 token | Gary [8:14](https://www.youtube.com/watch?v=XUHZnUieOqA&t=484s) | X 貼文 402 | ❓未能核實 |
| 其餘 demo(紐約剖面、巴黎地鐵、Mossmere、梅西、獨木舟、Strata、澳式足球) | Gary [4:19](https://www.youtube.com/watch?v=XUHZnUieOqA&t=249s) 起;Why QQ [5:00](https://www.youtube.com/watch?v=iURy280LsuU&t=290s) 起 | 作者公開貼文(X 402) | ❓未能核實 |
| Mia 的四場考試成績與帳單 | Mia [7:02](https://www.youtube.com/watch?v=XjGJHa7URPQ&t=412s)–[11:55](https://www.youtube.com/watch?v=XjGJHa7URPQ&t=705s) | 自出題,無公開題檔;54 × 0.44 ≈ 24 的算術吻合 | ❓未能核實(算術✅) |

### Mia 影片字幕還原(Whisper 轉錄)

| 時間 | 原字幕 | 還原 | 依據 |
|---|---|---|---|
| 0:56 等 | Cloud Fable 5.2 | Claude Fable 5.2 | Anthropic 官方型號 |
| 1:17 | 科技媒體 Avery 的老闆 Dan Schipper | Every 的 Dan Shipper | 發布文引文署名 |
| 2:35 | 街口里一段录音 | 接口(API)裡 | 上下文、音訊文件 |
| 2:31 | 捣回去再看 | 倒回去再看 | 上下文 |
| 2:50 | 上一代的 1.20 分 | 二十分之一 | 上下文(推定) |
| 3:23 | AIG 费用的字数 | AI 計費的字數 | 上下文(推定) |
| 4:17 | 凭我能熬 | 比我能熬 | 上下文(推定) |
| 4:33 | 档位滑桿 | 檔位滑桿 | 用字 |
| 5:18 | 成本只要 1.10 | 十分之一 | 發布文「one-tenth」 |
| 5:59 | 免费版和购版 | 免費版和 Go 版 | ChatGPT 方案名 |
| 6:09 | Oken AI | OpenAI | — |
| 6:42 | 背首 Cloud Fable 5.2 | 對手 Claude Fable 5.2 | 上下文(推定) |
| 7:12 | 折成钱是 11 每分 | 11 美分 | 上下文(推定) |
| 7:21 | 再画平谱图 | 頻譜圖 | 上下文 |
| 7:23 | 人生盖不到的高音 | 人聲蓋不住的(背景)聲音 | 上下文(推定) |
| 7:44 | 升学鉴定报告 | 聲學鑑定報告 | 上下文(推定) |
| 8:08 | 30 多秒胶卷 | 交卷 | 上下文 |
| 8:59、11:24、11:37 | 三变 / 每到达三遍 / 达了 | 三遍 / 每道答三遍 / 答了 | 上下文 |
| 9:46 | 拆成频率一两 | 拆成頻率(分析) | 推定,原字無法確定 |
| 9:55、11:30 | 40 音分 / 40 英分 | 40 音分(cent) | 音樂術語 |
| 10:27 | 拆杯子 | 猜杯子 | 說明欄章節「第四場:猜杯子」 |
| 12:19、12:28、13:08 | 内通 / 抬球厅 / 抬球听 | 那通 / 台球廳 | 上下文 |
| 13:17 | 翻公道的时间 | 翻公告的時間 | 上下文(推定) |

---

## 相關筆記

- [[openai-skydive-realtime-computer-use-mac-17x-26x-gary-agent-alchemist-mia]] — 同週發布的 Skydive:即時畫面串流操作 Mac,與 Astra 原生音訊/影片同一脈絡
- [[gpt-6-2-astra-sol-reliability-regression-theo-system-card-why-qq]] — 前一代 6.2 的可靠度退步訊號,也就是本篇「老毛病修好了沒」的背景
- [[gpt-6-astra-token-efficiency-and-harness]] — GPT-6 Astra 的 token 效率與 harness 爭議、272K 價格懸崖
- [[claude-fable-5-2-one-prompt-games-saltline-gears-snes-why-qq]] — 主要對手 Fable 5.2 的長時間 Agent 成本結構
- [[gemini-4-neon-harness-swe-sweep-12-8-vs-39-why-qq]] — 同一模型換外殼分數差三倍,對照 AA Coding Agent Index
- [[long-running-agents-goal-evaluation]] — 長時間 Agent 的目標、驗收與成本,對應持久模式
- [[openai-devday-2026-dots-sol-codex]] — OpenAI 的 Codex 與模型產品線脈絡
- [[mia-ai-daily-2026-12-13-openai-riemann-claude-verify-astra-keystroke-tax]] — 後續:Astra 聽鍵盤聲還原打字(未核實)與聲學側通道研究、Gemini 跟進持久模式、Pro 100 月卡
- [[gpt-6-3-astra-yuanmingyuan-blender-24h-critic-subagents-khazix-sanshao]]:持續模式的實際長跑案例:24 小時用 Blender 重建圓明園
- [[openai-voyager-gpt-ada-one-engineer-70-agents-linghu]] — 後續:GPT-Ada 與 Astra 的對照數字及查證
- [[ai-morning-news-daily-2026-12-29-mia]] — 12/29 日報:Astra 翻瓶子「作弊」的單一 X 來源與畫面數字不一致,未能核實
- [[mia-claude-photo-geolocation-privacy-20261230]]:同一頻道的 Astra 與 Opus 5.6 照片定位示範查證(未能核實的 24,993 分等數字) — 12/29 日報:Astra 翻瓶子「作弊」的單一 X 來源與畫面數字不一致,未能核實
- [[four-ai-buzzer-race-first-two-characters-mia-20261227]] — 同一批四模型搶答實測,Astra 的「把握」與按鈴行為

## 來源

- 影片:Gary Chen〈Astra 6.3 拯救了 OpenAI,為什麼我又想用回 Codex 了?〉 https://www.youtube.com/watch?v=XUHZnUieOqA
- 影片:Why QQ〈GPT-6.3 Astra 深度解读:能听能看、跑满 24 小时,值不值得程序员上手?〉 https://www.youtube.com/watch?v=iURy280LsuU
- 影片:Mia 码上 AI〈GPT-6.3 Astra 首发实测:它听出了电话里的麻将声〉 https://www.youtube.com/watch?v=XjGJHa7URPQ(無字幕,逐字稿以 CPU 版 Whisper 轉錄取得,非官方字幕)
- [OpenAI:Introducing GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/)
- [OpenAI Deployment Safety:GPT-6.3 Astra System Card](https://deploymentsafety.openai.com/gpt-6-3-astra)
- [OpenAI API:gpt-6.3-astra 模型頁(規格、長上下文定價)](https://developers.openai.com/api/docs/models/gpt-6.3-astra)
- [OpenAI API:Latest model 指南](https://developers.openai.com/api/docs/guides/latest-model)
- [OpenAI API:Persistent reasoning](https://developers.openai.com/api/docs/guides/persistent-reasoning)
- [OpenAI API:Audio understanding](https://developers.openai.com/api/docs/guides/audio-understanding)
- [OpenAI API:Video understanding(video_read)](https://developers.openai.com/api/docs/guides/tools-video-understanding)
- [Artificial Analysis:GPT-6.3 Astra 模型頁](https://artificialanalysis.ai/models/gpt-6-3-astra)
- [Artificial Analysis:GPT-6.3 Astra is the new #2 in intelligence](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)
- [Anthropic:Claude API Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- [Simon Willison:GPT-6.3 Astra(2026-12-11)](https://simonwillison.net/2026/Dec/11/gpt-63-astra/)
- [Hacker News 發布主帖(含 Ted Sanders 留言)](https://news.ycombinator.com/item?id=50857431)
- [Theo:真實專案實測影片](https://www.youtube.com/watch?v=yvVo3eq0UKE)
- 讀不到(HTTP 402)、僅作出處登記:[Sam Altman 發表貼文](https://x.com/sama/status/2131470192236515461)、[OpenAIDevs 持久模式介紹](https://x.com/OpenAIDevs/status/2131467829304320247)、[Artificial Analysis X 貼文](https://x.com/ArtificialAnlys/status/2131467789378683090)
