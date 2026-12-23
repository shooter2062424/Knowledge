# USACiv:Karpathy 讓 Claude Opus 5.5 把美國真實資料畫成《文明》風格地圖(Why QQ)

> **來源影片:** Why QQ(為什麼叫 QQ)〈[Karpathy 让 Claude 用 7 小时,把美国做成了《文明》!](https://www.youtube.com/watch?v=ZcCQeUlDCZw)〉,10:44,2026-12-01。逐字稿用 YouTube 字幕(帶時間),全程已讀;時間點連結提前 10 秒。
> **立場:** 影片無業配聲明;片尾求一鍵三連。
> **查證做法:** 下載官方原始碼壓縮檔 `usaciv-source.zip`,只讀 `README.md`、`LICENSE`、`hexgrid.py`,並以腳本統計行數、測試函式與資料筆數;**沒有執行任何程式**,讀完即刪。

## 重點整理

- USACiv 是「**視覺化工具,不是遊戲**」(README 開宗明義):用回合制策略遊戲的畫法呈現真實的美國,地形來自高程與地表覆蓋資料,城市收益來自 GDP 與就業數,資源是真實的電廠、礦場與頁岩油氣區。
- 純靜態網站:原生 ES module 加 Canvas 2D,無框架、無 npm、無建置步驟;資料由只用 Python 標準函式庫的管線產生,來源都是免 API key 的公開下載。
- 對工程師最有價值的部分是**資料管線設計**:`source → interim → builder → web/data` 的分層、下載快取與來源清單(URL、sha256、大小、日期)、缺值保持 null、`check` 指令當品質閘門。
- 「7 小時、4.5 萬行」是 Karpathy 自述(經二手媒體轉述),沒有獨立工程基準;行數本身也不是品質指標。

## 1. 遊戲語言對應真實資料

| 遊戲元素 | 真實資料 | 影片時間 | 查證 |
|---|---|---|---|
| 金幣 | GDP(BEA) | [1:18](https://www.youtube.com/watch?v=ZcCQeUlDCZw&t=68s) | 已核實(README) |
| 糧食、生產力、科技、文化 | 依產業的就業人數(ACS,以居住地計) | [1:19](https://www.youtube.com/watch?v=ZcCQeUlDCZw&t=69s) | 已核實(README) |
| 奇觀 52 個 | 遊客最多的國家公園、研發支出最高的 R1 大學與一組地標,規則寫在資料檔裡 | [1:41](https://www.youtube.com/watch?v=ZcCQeUlDCZw&t=91s) | 已核實 |
| 商路 | FAF5 最大的跨州都會貨運流 | [1:46](https://www.youtube.com/watch?v=ZcCQeUlDCZw&t=96s) | 已核實 |
| 城區與城市類型徽章 | BLS QCEW 的區位商 | [4:41](https://www.youtube.com/watch?v=ZcCQeUlDCZw&t=271s) | 已核實 |

### 區位商(Location Quotient)

```
LQ = (某地某產業就業 / 某地總就業) / (全國該產業就業 / 全國總就業)
```

影片例子([4:57](https://www.youtube.com/watch?v=ZcCQeUlDCZw&t=287s)):某市 20% 從事科技相關行業、全國 5%,LQ = 4。LQ 只說明「相對集聚」,不代表規模或利潤([5:34](https://www.youtube.com/watch?v=ZcCQeUlDCZw&t=324s))。

## 2. 工程架構

```mermaid
flowchart LR
    A["31 個公開資料來源<br/>CSV、邊界檔、柵格、流量"] --> B["sources<br/>fetch 與 process<br/>下載快取加來源清單"]
    B --> C["data/interim<br/>整理後的 JSON"]
    C --> D["builders<br/>投到同一張 25 公里六角格<br/>Albers 等積投影"]
    D --> E["web/data 約 6 MB"]
    E --> F["Canvas 2D 前端<br/>圖層、鏡頭、城市檢視、顧問面板"]
    D --> G["check 品質閘門<br/>PASS NOTE WARN FAIL"]
```

- 六角格是尖頂的 odd-r 偏移佈局,每格約 1,600 km²;`pipeline/core/hexgrid.py` 與前端 `web/js/hex.js` 必須同步。程式註解特別提醒:要用 `floor(v + 0.5)` 對齊 JavaScript 的 `Math.round`,因為 Python 的 `round()` 遇 .5 取偶數,兩邊會在邊界分歧。這是跨語言共用幾何邏輯很容易漏掉的坑。
- 前端用擴充 API(`registerStaticLayer`、`registerOverlay`、`registerMode`、`loadData` 等),城市檢視與九位顧問都是建在這組 API 上的擴充。
- 首次完整重建要下載約 500 MB 原始資料([4:19](https://www.youtube.com/watch?v=ZcCQeUlDCZw&t=249s),README 一致)。
- 30 秒預告片由 `/dev/trailer.html` 在瀏覽器裡逐格渲染(WebCodecs H.264、AAC、手寫 MP4 封裝),配樂用 Web Audio API 合成([7:54](https://www.youtube.com/watch?v=ZcCQeUlDCZw&t=464s),README 一致)。

## 3. 數字核對

| 影片說法 | 我讀到的 | 判定 |
|---|---|---|
| 4.5 萬行程式([0:36](https://www.youtube.com/watch?v=ZcCQeUlDCZw&t=26s)) | 壓縮檔內 `.js`、`.py`、`.css`、`.html` 共 43,748 行(含測試與開發頁) | 已核實(量級相符) |
| 31 個資料來源 | README 明寫 31;`pipeline/sources/` 有 28 個模組(部分模組涵蓋多個來源) | 已核實 |
| 176 項單元測試([7:08](https://www.youtube.com/watch?v=ZcCQeUlDCZw&t=418s)) | `def test_` 計數 176 | 已核實(數量);「本地全數通過」我沒執行,未能核實 |
| 19 種資料視角([5:44](https://www.youtube.com/watch?v=ZcCQeUlDCZw&t=334s)) | `lenses.json` 內 19 個 | 已核實 |
| 524 個都會區([5:52](https://www.youtube.com/watch?v=ZcCQeUlDCZw&t=342s)) | `cities.json` 524 筆 | 已核實 |
| 3,100 多個縣([6:03](https://www.youtube.com/watch?v=ZcCQeUlDCZw&t=353s)) | `counties.json` 3,109 列 | 已核實 |
| 九位顧問([5:59](https://www.youtube.com/watch?v=ZcCQeUlDCZw&t=349s)) | README 列九個領域 | 已核實 |
| Claude Opus 5.5、約 7 小時、跳過部分州與領地([8:43](https://www.youtube.com/watch?v=ZcCQeUlDCZw&t=513s)) | 多家二手媒體轉述 Karpathy 的 X 貼文;README 列「阿拉斯加與夏威夷插圖」為待辦 | 二手一致;原貼文未讀(X 回 402) |
| 聖荷西約 4 名勞動者就有 1 名工程師等,全國約 14 人 1 名([5:23](https://www.youtube.com/watch?v=ZcCQeUlDCZw&t=313s)) | 沒逐筆重算資料檔 | 未能核實 |

## 應用案例

- **自己做區域分析看板:** 照 `source → interim → builder` 分層,台灣可接主計總處或內政部開放資料;每個來源寫清楚發布者、授權、用途與下載雜湊,日後數字有疑問可以追回原檔。
- **給 Agent 的任務寫法:** 要求它「每個數字都能追回公開來源、缺值保持 null 不得補 0、寫一個會讓建置失敗的 check 指令」。這些是 USACiv 裡可以直接抄走的驗收條款。
- **一次性資料應用:** 想看「各縣教育程度和收入的關係」,讓 Agent 做一個含散點圖與地圖連動的單頁工具,不必自己先學 GIS;但產出後仍要抽查幾個縣的原始數字。
- **讀示範時的檢查清單:** 先分清楚是視覺化還是模擬(USACiv 沒有回合、經濟模型、AI 對手,[9:01](https://www.youtube.com/watch?v=ZcCQeUlDCZw&t=531s)),再問資料年份是否一致(ACS 1 年 2025、5 年 2024、NLCD 2021 混用)。

## 附錄:查證紀錄

- 已核實:架構、資料來源表、授權(程式碼 MIT,資料另依各自條款;宗教普查資料須署名 ASARB 與 ARDA)、上表各項數量。
- 需修正:影片把它稱作「一張《文明》風格的策略地圖」沒問題,但若理解成遊戲就不對,README 寫的是 visualizer。
- 未能核實:測試是否全過、Karpathy 原貼文措辭、個別城市比例。
- 線上版首頁以自動抓取只得到載入畫面,互動功能我沒有實際操作。

## 相關筆記

- [[opus-5-5-video-agent-tool-selection-self-check]] — 同一代 Opus 做多步驟產出時的工具選擇與自我檢查
- [[claude-fable-5-2-one-prompt-games-saltline-gears-snes-why-qq]] — 一次下指令、長時間自主開發的另一組案例與帳單
- [[long-running-agents-goal-evaluation]] — 長時間 Agent 的目標與驗收怎麼寫
- [[claude-opus-5-6-sonnet-5-6-release-cost-effort-safeguards-why-qq-alchemist]] — Opus 系列後續版本的成本與 effort 取捨
- [[pixelfx-code-pixel-effects-agent-render-feedback-loop]] — 用程式碼畫面讓 Agent 看渲染結果自我修正

## 來源

- 影片:https://www.youtube.com/watch?v=ZcCQeUlDCZw (Why QQ,2026-12-01)
- 原始碼:https://karpathy.ai/usaciv/usaciv-source.zip (已讀 README、LICENSE、hexgrid.py 與資料檔統計)
- 線上版:https://karpathy.ai/usaciv/
- 二手轉述:[IBTimes](https://www.ibtimes.co.uk/karpathy-claude-interactive-us-map-31-data-sources-1835504)、[FourWeekMBA](https://fourweekmba.com/ai-karpathy-had-claude-build-a-civilization-map-of-the-us/)(僅讀搜尋摘要)
