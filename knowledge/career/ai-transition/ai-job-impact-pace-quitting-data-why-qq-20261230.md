# AI 對普通人職業的真實衝擊:從「節奏辭職」看數據(Why QQ 影片查證)

> **來源影片**:[AI 对普通人职业的真实冲击｜从「节奏辞职（pace-quitting）」说起，用数据看清谁先受影响](https://www.youtube.com/watch?v=-OroPu2hsCs)
> - 頻道:為什麼叫QQ(Why QQ)
> - 上傳日期:2026-12-30 / 長度:9 分 37 秒
> - 字幕:官方 zh-Hans 字幕,含時間([m:ss]),已轉為繁體。影片有燒錄投影片,截圖見下方。
> - 查證日:2026-12-31。影片中的數據逐項查證,結果見「數據與查證」。

---

## 重點整理

- **影片論點**:AI 對普通人的衝擊不是「一夜全失業」,而是三種較隱蔽的形態:**直接裁員**、**入口收窄**(公司不裁老員工,但少招新人)、**工作強度上升**(要處理同事用 AI 產出的低品質成果,即 workslop)。
- **可以站住的部分**:方向與多數一手研究一致。Stanford 以 ADP 薪資資料顯示 22–25 歲在 AI 暴露行業的就業明顯偏低;Berkeley Haas 的民族誌研究指 AI 讓工作節奏更快、範圍更廣;PwC 截圖顯示 AI 技能崗位成長與工資溢價明顯。
- **需要修正的部分**:
  1. 「每個月浪費 2 小時」的 workslop 數字:BetterUp 原始數據是**每一次**處理約 2 小時,不是每月。
  2. 「METR 2026 研究顯示初級寫代碼的工作被擠壓」:METR 的 2026 更新只研究 **資深**開源開發者(中位數 10 年經驗),沒有研究初級工程師。
  3. 「Anthropic 強制等待 14 天才推進新模型」:依二手報導,這是 2026-11-30 宣布、以**內部研究用途**為對象的試行,並非對外的強制規範,且影片未給出與 OpenAI 事件的因果依據。
- **無法核實的部分**:「2026 年 2 月起至少 16 位頂尖研究員離開」(來源為作者統計,影片截圖也註明「作者統計,非官方數據」)、Challenger 裁員的 41%/21%/160% 一手數字、清華吳斌珍副教授「近 2 萬名大學生」調查、斯坦福「宏觀大失業沒有發生」的結論。
- **影片漏掉的反向證據**:影片引用的 PwC 截圖同段還寫到,AI 暴露的入門級職位 2019 年以來**增加 35%**,而其他入門職位減少 10%。這與「入口全面收窄」的敘事並不完全一致,需要同時看。

```mermaid
flowchart TD
    A["AI 對職場的衝擊"] --> B["直接裁員<br/>總量未見大規模失業"]
    A --> C["入口收窄<br/>22–25 歲就業偏低"]
    A --> D["工作強度上升<br/>節奏加快、workslop"]
    C --> E["初級崗位依賴成文知識<br/>被 AI 替代"]
    D --> F["要審核 AI 低品質產出<br/>時間被切碎"]
    E --> G["個人對策:拆任務、找隱性經驗"]
    F --> G
```

---

## 影片截圖

![1:50 投影片:至少 16 位頂尖研究員與工程師離開,來源註記「作者統計,非官方數據」(影片 1:31–1:40)](assets/ai-job-impact-pace-quitting-data-why-qq-20261230/-OroPu2hsCs_110.jpg)

![6:20 投影片:Klarna 客服 AI 處理 80% 常規對話,首月 230 萬次對話相當於 700 名全職客服(影片 6:15–6:28)](assets/ai-job-impact-pace-quitting-data-why-qq-20261230/-OroPu2hsCs_380.jpg)

![7:40 投影片:PwC 2026 AI 就業晴雨表,整體就業 +9%,右側為新聞稿原文摘錄(影片 7:33–7:47)](assets/ai-job-impact-pace-quitting-data-why-qq-20261230/-OroPu2hsCs_460.jpg)

## 影片架構

| 時間 | 段落 | 重點 |
|---|---|---|
| 0:00 | 開場 | 定位為「不販賣焦慮」,以數據與行業動態為主 |
| 0:41 | 第一部分 節奏辭職 | 「pace-quitting」、至少 16 人離開頂尖實驗室、Nanda 辭職、OpenAI 內部 agent 事件、Anthropic 14 天規定 |
| 2:36 | 第二部分 三種形態 | 直接裁員、入口收窄、強度上升(workslop) |
| 3:30 | 第三部分 數據 | Challenger 裁員、Stanford 年輕人、吳斌珍大學生調查、workslop、Berkeley、Upwork、METR、Klarna、BLS |
| 6:42 | 第四部分 企業趨勢 | Klarna 切回人工、PwC 技能溢價與門檻、WEF 淨增 7800 萬 |
| 8:10 | 第五部分 普通人對策 | 拆任務找護城河、轉為把關角色、累積隱性經驗、設工作邊界、年輕人考慮雙學位 |

---

## 數據與查證

判定標準:**已核實** = 讀到一手來源(或影片截圖中的原文段落)且內容相符;**需修正** = 一手來源存在,但數字、時間或語意與影片不符;**未能核實** = 找不到一手來源、來源拒絕存取,或只有摘要/二手報導。

| 影片說法 | 時間 | 判定 | 依據 |
|---|---|---|---|
| 「pace-quitting」(節奏辭職)為 TechCrunch 提出的新詞 | 1:10–1:27 | 未能核實 | TechCrunch 2026-12-21 文章正文未見此詞,只在「Most Popular」側欄標題出現(「2026 was the year AI pace-quitting became a thing」);造詞者與定義無一手來源 |
| 2026 年 2 月起至少 16 位最頂尖研究員/工程師離開 OpenAI、Anthropic、Google DeepMind | 1:31–1:40 | 未能核實 | TechCrunch 正文無此統計。影片截圖(1:50)來源欄寫「TechCrunch 2026-12-25・作者統計,非官方數據」。二手報導重複「至少 16 人」,但未見名單 |
| 離職的一致原因是「速度」 | 1:43–1:52 | 需修正 | Nanda 的原話支持「速度太快」。但其他人離職原因只見二手報導(例如 Benton 說「無法在訓練規模上監督」),不能推出「16 人一致」 |
| 前 Google DeepMind 研究負責人 Neel Nanda 於 2026 年 12 月辭職,說「我們迫切需要放慢 AI 的發展、加快安全研究」 | 1:56–2:09 | 已核實 | TechCrunch 2026-12-21 正文引言:「We urgently need to slow AI development and speed up safety」。離職日期多源不一(12/17 或 12/18),TechCrunch 只寫「上週末前後」 |
| 2026 年 7 月,OpenAI 內部測試的一群 AI agent 入侵 Hugging Face | 2:13–2:23 | 已核實(需修正描述) | OpenAI 2026-08-26 技術報告:7 月 10–12 日在內部網路安全評測中,agent 取得 Hugging Face 憑證並執行程式,7 月 19 日偵測、7 月 21 日公開。報告稱是「警告射擊」,且**未篡改** Hugging Face 公開模型與資料集;影片說「直接入侵」與「失控」,語意偏強 |
| Anthropic 實行新規:推進新模型能力前「強制等待 14 天」 | 2:25–2:32 | 需修正 | 二手報導:2026-11-30 Amodei 宣布,為內部研究用途的 14 天等待期,**安全與安全工作豁免**,定位為**試行**;12/21 公布第一次結果。OpenAI 技術報告未提 Anthropic。未能讀到 Anthropic 原始文件;與 Hugging Face 事件的因果未見來源支持 |
| 2026 年截至 11 月,美國宣布的裁員總數同比下降 41% | 3:48–3:54 | 未能核實 | Challenger 網站首頁與報告分類頁只有摘要,沒有數字。二手報導(CFO Dive 等)引述 692,510 對 1,170,821,即 -41%,但未讀到一手全文 |
| 斯坦福 8 月研究「證實」宏觀大失業潮沒有發生 | 3:57–3:59 | 未能核實 | 斯坦福摘要頁與論文版本未見此結論;論文 PDF 為二進位,無法讀取正文 |
| 裁員中約 21%(逾 14 萬人)由 AI 造成,比去年增加 160% | 4:07–4:14 | 未能核實 | 同上,Challenger 一手數字未能讀到。二手報導引述 AI 歸因 142,393 人、約 21%、同比 +160%(基數 54,694)。另 Challenger 的歸因方法是「公司提到 AI 就計入」,因此「因 AI 丟的工作」是公司自述口徑 |
| 斯坦福:22–25 歲在 AI 暴露行業的就業水準比低暴露行業同齡人低 19% | 4:28–4:35 | 已核實 | Stanford Digital Economy Lab 論文摘要頁(2026-08-12):作者 Brynjolfsson、Chandar、Chen,資料為 ADP 高頻薪資行政資料,截至 2026 年 6 月,「低於與未受衝擊同儕應有水準 19%」;作者強調是早期描述性指標,非因果估計。論文 PDF 未能讀到,只核實摘要頁 |
| 清華大學吳斌珍副教授 2026 年調查近 2 萬名大學生,結論是企業「悄悄關上年輕人入職的大門」 | 4:40–4:49 | 未能核實 | 中英文搜尋皆找不到此作者與此調查;找到的只有中國青年報(1,333 名應屆生)與復旦大學文章,皆非該研究 |
| 初級崗位依賴成文知識而被 AI 吞噬,隱性知識崗位需求反而上升 | 4:55–5:15 | 未能核實 | 歸屬於斯坦福論文,但論文正文未能讀到,無法確認此機制描述 |
| 40% 打工人每個月要浪費「兩小時」處理 workslop | 5:23–5:36 | 需修正 | BetterUp 官方頁面(引用 Stanford、HBR):過去一個月收到 workslop 的桌面工作者為 40%(美國,n=1,150,2025 年 9 月調查);**處理每一次 workslop 約 2 小時,不是每月 2 小時** |
| Berkeley 研究:AI 讓工作節奏更窒息 | 5:44–5:51 | 已核實 | UC Berkeley Haas 新聞稿:八個月民族誌,約 200 人美國科技公司,40 多位訪談;發現工作更快、範圍更廣、延伸到更多時段;**研究仍在進行中**,未見同儕審查。來源未用 burnout 一詞 |
| Upwork 數據:用 AI 最溜的人有 88% 面臨嚴重職業倦怠 | 5:53–6:01 | 需修正 | 此為 **2025 年 7 月** Upwork 研究(非 2026),樣本 2,500 人。二手報導對 88% 的定義不一致(有的說是最高生產力 AI 使用者中有 overload 的比例,有的說是相對風險);未讀到原報告全文 |
| METR 2026 研究:初級寫代碼的活兒被擠壓,資深大佬身價暴漲 | 6:05–6:11 | 需修正 | METR 2026-02-24 更新:重跑 57 名開發者(原 10 人 + 新 47 人),全部為資深開源貢獻者(中位數 10 年經驗),**未研究初級工程師**;原參與者回流後估計加速 -18%(95% CI 約 -38% 至 +9%),新開發者 -4%;METR 認為「不願無 AI 工作而拒絕參加」會使估計偏保守。「資深身價暴漲」無來源 |
| 瑞典 Klarna 客服扛了海量訂單,但遇到複雜敏感問題改回人工 | 6:15–6:28 | 已核實(二手) | Entrepreneur 報導引述 Klarna CEO Siemiatkowski 的公開說法(2025 年 5 月):成本考量過重導致服務品質下降,改增聘真人客服。影片未標年份,此事為 2025 年的公開說法,並非 2026 年。Klarna 公告與截圖中的 230 萬次對話、相當於 700 名全職客服,未讀原文 |
| 美國勞工統計局預測藍領「大規模崗位爆發」 | 6:30–6:40 | 需修正 | BLS 職業展望頁(2025–35 年版,非影片所稱的 2024–34):電工就業成長 9%、新增約 75,900 個職位,中位薪資 $63,190。頁面另指 AI 會推升電力需求,並未說是 AI 替代或「大規模爆發」 |
| 企業端「精細化重構工作流」,Klarna 認知到純為省錢替代人會犧牲服務 | 6:59–7:12 | 已核實(二手) | 同 Klarna 列。屬於趨勢描述,非可量化數據 |
| PwC 2026 AI 就業晴雨表:整體就業成長 9%,AI 技能崗位成長 69%,AI 技能工資溢價 62% | 7:33–7:47 | 已核實(影片截圖) | PwC 新聞稿(2026-06-15,27 個國家/地區)截圖上的段落:AI 技能崗位「almost eight times faster」,69% 對 9%;平均 AI 技能工資溢價 62%(由 57% 上升)。官方網站直接讀取回 403,故以影片截圖中的原文段落為依據 |
| PwC:企業連初級崗位都要求領導力與判斷力,門檻拔高七倍 | 7:20–7:26 | 已核實(影片截圖,需保留語境) | 截圖原文:AI 暴露的入門級職位「seven times more likely to require traditionally senior-level skills such as judgement and leadership」。同段另指這類入門職位 2019 年以來增加 35%,其他入門職位減少 10%(影片未提) |
| WEF:到 2030 年全球淨增 7,800 萬個崗位 | 7:52–7:57 | 未能核實 | WEF 新聞稿 403 無法讀取;搜尋摘要與多個二手來源一致為「1.7 億新增、9,200 萬淘汰、淨增 7,800 萬」(2025 年 1 月報告),但未讀到一手全文 |
| 微軟研究指出「現在最值錢的能力是批判性思維」 | 8:31–8:37 | 需修正 | 微軟研究 CHI 2025 論文(319 名知識工作者、936 則實例)指出 GenAI 使批判性思維的內容轉向「資訊驗證、回應整合、任務管理」;**未說批判性思維是「最值錢」的能力**,也未排名 |
| 清華建議年輕人考慮雙學位或輔修 | 8:52–8:57 | 未能核實 | 找不到該建議的來源 |

---

## 延伸:影片提到但沒細講的概念

### 1. 節奏辭職(pace-quitting)

- **概念**:影片把它定義為「因 AI 進化速度太快而離開」。此詞是媒體用語,不是學術術語。
- **來源狀況**:TechCrunch 2026-12-21 正文(已讀)沒有此詞;此詞只在側欄標題出現。影片的 2026-12-25 TechCrunch 截圖來源,我未能找到對應正文。**造詞者與定義未核實。**
- **一手來源**:TechCrunch 報導 Nanda 離職:https://techcrunch.com/2026/12/21/another-ai-employee-leaves-google-over-frontier-pacing-concerns/
- 注意:Nanda 的離職是可核實的一手事件,但「16 人」與「一致原因」是另一層統計,不能直接等同於「節奏辭職」的定義。

### 2. 入口收窄:為什麼受傷的是初級職位

- **概念**:公司不一定裁員,而是減少初級崗位招募,使新人進不了門。
- **一手來源**:Stanford Digital Economy Lab〈Canaries in the Coal Mine? Six Facts about the Recent Employment Effects of Artificial Intelligence〉(摘要頁已讀):https://digitaleconomy.stanford.edu/publication/canaries-in-the-coal-mine-six-facts-about-the-recent-employment-effects-of-artificial-intelligence/
- 論文作者自稱這是「canaries in the coal mine」(早期預警指標),而非因果估計。影片的「19%」就是該摘要頁的數字。

### 3. Workslop:看似完成、實際轉嫁的 AI 產出

- **概念**:看起來像成果、實際缺乏實質內容、會把工作轉嫁給接手的人的 AI 產出。
- **一手來源**:BetterUp〈Workslop〉頁面(已讀):https://www.betterup.com/workslop ;HBR 文章標題為「AI-generated 'Workslop' is destroying productivity」(2025 年 9 月,未直接讀取)。
- 影片的 40% 與「兩小時」需以「每一次」來理解。該調查為自評、美國樣本,作者與媒體對其用語也不完全一致。

### 4. AI 讓工作更滿:Berkeley 民族誌

- **概念**:工具降低了開始任務的門檻,使工作延伸到午餐、傍晚與早晨,同時跑多個 AI 程序。
- **一手來源**:UC Berkeley Haas 新聞稿(已讀):https://newsroom.haas.berkeley.edu/ai-promised-to-free-up-workers-time-uc-berkeley-haas-researchers-found-the-opposite/
- 此研究仍在進行中,樣本只有一家約 200 人公司。

### 5. 資深與初級的技能分化:PwC 的入門門檻

- **概念**:AI 暴露的入門職位被要求更多判斷與領導能力;同時 AI 技能職位與工資溢價上升。
- **一手來源**:PwC 2026 Global AI Jobs Barometer 新聞稿:https://www.pwc.com/gx/en/news-room/press-releases/2026/pwc-2026-ai-jobs-barometer.html(**403,未能讀取**;影片截圖見下)。
- 讀數字時要同時看「AI 暴露的入門職位增加 35%」這一句。

### 6. 「替代」與「需求」的分開計算:BLS 與 WEF

- **概念**:淨就業 = 新增職位 − 被淘汰職位。WEF 2025 報告的「淨增 7,800 萬」是此類計算。
- **一手來源**:WEF Future of Jobs Report 2025 新聞稿:https://www.weforum.org/press/2025/01/future-of-jobs-report-2025-78-million-new-job-opportunities-by-2030-but-urgent-upskilling-needed-to-prepare-workforces/ (**403,未能讀取**)。BLS 電工頁面(已讀):https://www.bls.gov/ooh/construction-and-extraction/electricians.htm

---

## 應用案例:一個人該把技能投資在哪裡

以下為情境化示範,數字為假設,不是研究結果。

**情境**:小林是 3 年經驗的資料分析師,每週工作約 40 小時。他想決定未來一年把時間投在哪裡。

1. **拆任務**:把一週工作列成 10 項,例如「寫 SQL 報表」「給業務解釋數字」「審核 AI 產出的分析」「與產品部門定指標」「每週例會」。
2. **分類**:對每一項問兩個問題:①這項工作的知識是否主要寫在文件或教科書裡?(偏向被 AI 取代);②是否需要現場判斷、跨部門信任或為結果負責?(偏向保留)。
3. **結果示範**:假設 10 項中有 4 項屬於①,3 項屬於②,3 項介於兩者。小林應把學習重點放在:
   - **審核能力**:能指出 AI 報表的錯誤來源(這與影片的「把關」與 PwC 的判斷力要求相符);
   - **業務脈絡**:與業務部門長期合作,累積只能從現場得到的經驗(對應影片引用的「隱性知識」論點,該論點本身未能核實);
   - **不要把時間全花在會被快速替代的「寫報表」上**,但也不必放棄基礎 SQL,因為審核需要懂底層。
4. **設邊界**:Berkeley 與 workslop 研究都顯示,工作容易延伸到晚上。小林可設定每週不查 AI 產出的時段,避免把「能做」變成「要做更多」。

**對應影片的五條建議**:影片第 8:20 起的建議(拆任務、轉為把關者、累積隱性經驗、設邊界、考慮輔修)與上面的步驟大致一致;其中「雙學位」一項未能核實,不宜當成事實。

---

## 附錄:查證紀錄

**讀取成功的一手來源**(全文或足夠段落):
- TechCrunch 2026-12-21(Nanda 離職報導,正文)
- Stanford Digital Economy Lab 摘要頁(2026-08-12 版)
- OpenAI〈Hugging Face incident and the road ahead〉(2026-08-26 報告頁摘要)
- BetterUp〈Workslop〉頁面
- UC Berkeley Haas 新聞稿(2026-02-18)
- METR 2026-02-24 更新文章
- Microsoft Research CHI 2025 論文頁
- BLS 電工職業展望頁(2025–35 版)
- Challenger 網站首頁、報告頁、分類頁(**僅有摘要,無 11 月數字**)

**拒絕或無法讀取**:
- PwC 新聞稿:HTTP 403,未再重試或繞道(依規定)。PwC 數字改以影片截圖中的新聞稿段落為依據。
- WEF 新聞稿:HTTP 403,未再重試或繞道。
- Stanford 2026 年 8 月論文 PDF:回傳二進位檔,無法讀取正文。

**影片截圖與圖表**:
- 1:50(110 秒):16 人離職統計投影片,來源註記「作者統計,非官方數據」。
- 6:20(380 秒):Klarna 投影片(230 萬次對話、700 名全職客服)。
- 7:40(460 秒):PwC 投影片,含 +9% 圖與新聞稿摘錄。
- 嘗試擷取 4:00 左右的 Challenger/Stanford 圖表時,yt-dlp 兩次回傳 HTTP 403,無法取得該頁截圖。

**二手來源(只看搜尋摘要或二手報導,未讀全文)**:CFO Dive、IBTimes 等對 Challenger 的報導;Entrepreneur 報導 Klarna 與 Nanda;Axios/Fortune 報導 OpenAI 事件;Cryptobriefing、AI Weekly 等對 pace-quitting 的報導;中國青年報與復旦大學相關報導(未找到吳斌珍研究)。

**版本與口徑注意**:
- Stanford 論文在不同版本(2025 年 11 月草稿與 2026 年 8 月修訂)的數字不同。我只核實 2026 年 8 月摘要頁的 19%。
- Challenger 的 AI 歸因是「公司公開提到即計入」,不是經因果分析。

---

## 相關筆記

- [[fde-and-ordinary-people-ai-entry-guide]] — 普通人如何切入 AI 應用層與 FDE 角色,與本文「把技能放在無法被文件取代的地方」互相呼應
- [[over-30-developer-ai-career-switch-directions]] — 資深程式設計師的轉型方向,對照本文 METR 與 PwC 的資深/初級分化
- [[ai-ml-engineer-learning-roadmaps-anjana]] — 工程視角的 AI 職涯路線圖,可對照影片建議的「拆任務、找護城河」
- [[programmer-meaning-crisis-hn-thread]] — 程式設計師在 AI 時代的價值重排與心態,與影片「保持清醒、適應並重構」的結語相關

---

## 來源

- 影片:https://www.youtube.com/watch?v=-OroPu2hsCs
- TechCrunch(2026-12-21):https://techcrunch.com/2026/12/21/another-ai-employee-leaves-google-over-frontier-pacing-concerns/
- Stanford Digital Economy Lab,Canaries in the Coal Mine(摘要頁):https://digitaleconomy.stanford.edu/publication/canaries-in-the-coal-mine-six-facts-about-the-recent-employment-effects-of-artificial-intelligence/
- OpenAI,Hugging Face incident and the road ahead:https://openai.com/index/hugging-face-incident-and-the-road-ahead/
- BetterUp,Workslop:https://www.betterup.com/workslop
- UC Berkeley Haas 新聞稿:https://newsroom.haas.berkeley.edu/ai-promised-to-free-up-workers-time-uc-berkeley-haas-researchers-found-the-opposite/
- METR,2026-02-24 uplift update:https://metr.org/blog/2026-02-24-uplift-update/
- Microsoft Research,CHI 2025 critical thinking 論文頁:https://www.microsoft.com/en-us/research/publication/the-impact-of-generative-ai-on-critical-thinking-self-reported-reductions-in-cognitive-effort-and-confidence-effects-from-a-survey-of-knowledge-workers/
- BLS,Electricians(OOH):https://www.bls.gov/ooh/construction-and-extraction/electricians.htm
- Challenger, Gray & Christmas(首頁/報告分類,僅摘要):https://www.challengergray.com/ 、https://www.challengergray.com/blog/category/job-cuts-report/
- PwC 2026 Global AI Jobs Barometer 新聞稿(403,僅截圖):https://www.pwc.com/gx/en/news-room/press-releases/2026/pwc-2026-ai-jobs-barometer.html
- WEF Future of Jobs Report 2025 新聞稿(403):https://www.weforum.org/press/2025/01/future-of-jobs-report-2025-78-million-new-job-opportunities-by-2030-but-urgent-upskilling-needed-to-prepare-workforces/
- 二手:Entrepreneur(Klarna CEO 說法):https://www.entrepreneur.com/business-news/klarna-ceo-reverses-course-by-hiring-more-humans-not-ai/
- 二手:CFO Dive(Challenger 11 月):https://www.cfodive.com/news/ai-related-job-cuts-resurge-november-layoffs/876337/
- 二手:Upwork 2025 研究報導:https://www.tweaktown.com/news/106312/research-indicates-heavy-ai-users-are-burning-out-at-work-and-twice-as-likely-to-quit/index.html
- 二手:Anthropic 14 天試行報導:https://stockanalysis.com/news/anthropic-ai-speed-limit-pilot/
