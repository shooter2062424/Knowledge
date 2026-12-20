# AI 到底賺不賺錢:企業 Agent 變現的現況、兩道阻力與「像雲端」的類比(美投君,核實版)

> ⚠️ **非投資建議。** 本文整理影片論點並核實其數字,不構成買賣建議。
> 整理自 YouTube 頻道 **美投君 / 美投讲美股**〈[AI不赚钱的真相曝光!AI变现幻想破灭?美股反弹危了?](https://www.youtube.com/watch?v=U05l0SFTgWw)〉(2026-12-20,約 24 分鐘)。
> 該片無字幕,逐字稿以 CPU 版 faster-whisper `large-v3-turbo` 轉錄(713 段),非官方字幕;時間點取自帶時間逐字稿,連結已提前 10 秒。聽寫誤差已還原:「美頭軍」「美特軍」=美投君、「Hacking Face」=Hugging Face、「招補說明書」=招股說明書、「財納率」=採納率、「半鳥石」=絆腳石。
> **立場與利益揭露:** 作者在說明欄與片尾([23:03](https://www.youtube.com/watch?v=U05l0SFTgWw&t=1373s))推廣自家付費產品「美投Pro」(新用戶 7 天免費試用,連結帶追蹤參數),並說「具體標的放在下集,已在美投Pro 發布」。影片只講三類機會,不講標的;具體標的被導向付費內容,本文不轉述。
> 查證:Anthropic 424B4 招股書全文、J.P. Morgan《Outlook 2027》、Menlo Ventures 2026 企業 AI 報告、Ramp AI Index、Census / 聖路易聯儲 / Anthropic 經濟指數、Morgan Stanley 研究頁、Fivetran 新聞稿、NBER 論文摘要(經 Hoover 轉載)、Netflix 官方文章。

## 重點整理

- **影片主張**:AI 產業 2026 年的營收暴增(OpenAI 與 Anthropic 年化收入近 6 倍)來自**一小撮已用 AI 的企業、集中在 coding、靠 Agent 狂燒 token**,不是採納率普及。真正的變現空間在於「還沒用的企業」,但被**安全與權限**、**部署成本高且回報不確定**擋住,速度會像當年雲端一樣慢。
- **核實後站得住的**:Netflix 上雲約 7 年;coding 佔企業 AI 應用支出約 44%、漲 7.7 倍;「2% 企業佔 AI 支出一半以上」(NBER);「只有 6% 工時用上 AI」;Ramp 前 1%、前 10%、中位數的最新值;Census 問法改版造成跳升。
- **需要修正的**(影片數字與一手來源不符,見附錄):JPM 的 1.5 兆是 **2029 年**資料中心要賺到的算力營收打平需求,不是「2027 年投入」;Anthropic 招股書**沒有**「80% 來自企業」,最接近的是「年營收 10 萬美元以上客戶佔 TTM 營收 74%」;「三分之二的工作崗位」原文是「三分之二的**任務**」;Fivetran 的 40% 是「用標準化整合平台那一組」,整體約近 4 成;招股書沒有「Agent 客戶多花 9 倍」,最近的是約 20 倍與淨收入留存率約 900%。
- **影片沒提的反面數字**:JPM 引 Ramp:**80% 的 AI 支出來自 1% 的企業,而且多是科技新創互相買 token**。
- **「AI 路徑像雲端」是作者的推論,不是資料結論**;雲端採用曲線(約一半、花 20 年)本次沒讀到一手來源。

```mermaid
flowchart TD
    A["企業 AI 支出暴增"] --> B["不是採納率普及"]
    B --> C["少數企業、集中 coding"]
    C --> D["Agent 狂燒 token"]
    A --> E["大部分企業還沒用"]
    E --> F["阻力一:安全與權限"]
    E --> G["阻力二:部署成本高、回報不確定"]
    F --> H["滲透慢<br/>作者類比雲端 20 年"]
    G --> H
    H --> I["作者看好三類:協助導入、已導入者、Agent 供應商"]
```

## 一、營收從哪來:一小撮企業與 coding([2:40](https://www.youtube.com/watch?v=U05l0SFTgWw&t=150s))

| 影片說法 | 核實 |
|---|---|
| JP Morgan 預計到 2027 年,AI 產業每年算力投入達 1.5 兆;終端 AI 應用企業最樂觀共賺 3,700 億 | ⚠️ **需修正**:JPM《Outlook 2027》原文是「預期 2029 年的約 129 GW 前沿資料中心容量,需要每年產生約 1.5 兆美元算力營收才能打平」。年份與口徑都不同。**3,700 億全文檢索找不到,未能核實**(可能出自別家) |
| OpenAI 加 Anthropic 年化收入年初約 300 億→年底近 1,700 億,翻近 6 倍 | ❓ **未能核實**。Anthropic 招股書:2026-10-31 的 run-rate revenue 約 810 億美元;OpenAI 年化收入的公開數字互相矛盾(約 500 億對近 700 億,皆為轉述),兩家口徑也不同,相加要小心 |
| Anthropic 招股書寫「80% 以上收入來自企業」 | ⚠️ **需修正**:424B4 全文(約 161 萬字元)沒有這句。招股書自己說公司不按「是否企業」分類客戶,改以「TTM 營收 10 萬美元以上客戶」衡量企業採用,佔比 2023–2025 與 TTM 至 2026-09-30 分別為 90%、57%、76%、74%;其餘 26% 來自約 4,000 萬個每戶不到 10 萬美元的客戶。消耗型(consumption)收入佔前九個月 79%,但消耗型不等於企業。我只讀了文字層,未檢查圖片 |
| OpenAI 企業佔比超過一半 | ❓ **未能核實**。可讀到的是 OpenAI 自稱企業營收「超過 40%」(Decrypt 轉述,2026-04) |

另外,招股書的客戶集中度:前五大客戶約佔 25%,單一客戶未超過 10%;「前五大以外客戶佔比」由 2026Q1 約 64% 升到 Q3 約 79%(較分散的正面訊號);並揭露約 5–7% 營收來自違反使用政策的客戶,公司稱將下降。

### 採納率沒有暴增([3:14](https://www.youtube.com/watch?v=U05l0SFTgWw&t=184s))

- ✅ 影片說「去年 12 月換了調查問法,不是採納率真的暴增」吻合,但**改版是 2025 年 11 月**(12 月是改版後第一個資料點)。Census 把問題由「在生產商品或服務中使用 AI」改為「在任何業務功能使用 AI」;聖路易聯儲稱舊問法下到 2025 年底約 10%,改後「幾乎翻倍到 17%」,反映舊問法漏掉的功能。
- 「約四分之一」:Census 自家頁面 12 月到 5 月在 17%–20%(5/3 為 19.8%);25% 出自 Anthropic 2026-12 經濟指數報告,**未回到 Census 最新發布數據核對**。

### Ramp:誰在加碼花錢([3:41](https://www.youtube.com/watch?v=U05l0SFTgWw&t=211s))

Ramp AI Index(資料到 2026-11,每位員工每月、限已付費 AI 的公司):前 1% = 9,656.30 美元,前 10% = 739.87 美元,中位數 = 16.10 美元。✅ 影片的「近 1 萬」「740」「16」吻合。

- **起點需註明**:影片說前 1% 年初「不到 2,000」、前 10%「200 多」,Ramp 自家頁面讀不到 1 月值;二手來源說 1 月約 3,230 美元。Ramp 也會回頭修正歷史資料,影片圖表版本可能不同。所以「翻五六倍」的倍數**未能核實**。
- Ramp 6 月頁:前 1% 7.45K、前 10% 611、中位數 11.38,可見後半年仍在上升。

### 高度集中([4:18](https://www.youtube.com/watch?v=U05l0SFTgWw&t=248s))

- ✅ **NBER**:論文 w34836〈Firm Data on AI〉調查近 9,000 位 CFO、CEO 與高階主管;「AI 支出高度集中,2% 的企業佔總支出一半以上」(經 Hoover 轉載摘要,NBER 官網 403)。注意樣本是多國(七國),不只美國;未同行審查。
- ✅ **coding 44%**:Menlo Ventures 2026 報告:coding 340 億美元(漲 7.7 倍)/ 應用層 773 億美元 = 44.0%。44% 是我用頁面數字相除,Menlo 沒直接寫。另外,Menlo 說 coding 中約 240 億(70%)來自模型廠商自家的 coding 產品。「其他領域各 1–5%」只讀到摘要片段,未核實。

### Agent 與 token([5:23](https://www.youtube.com/watch?v=U05l0SFTgWw&t=313s))

- 「一個 Agent 任務耗的 token 是聊天的上千倍」:❓ 未找到出處。Menlo:Agent 現在產生 80% 的 token,成長 37 倍,人為使用成長 5 倍。
- 「Anthropic 說用 Agent 的客戶多花 9 倍」:⚠️ 招股書全文沒有 nine times。最近的是:未使用 Claude Code 的 Claude Enterprise 使用者每月平均花不到 75 美元,使用 Claude Code 的前 5% 使用者花約 20 倍;另有淨收入留存率約 900%。**影片的 9 倍可能是把 900% 誤聽或誤讀,屬推測**。

## 二、兩道阻力([9:03](https://www.youtube.com/watch?v=U05l0SFTgWw&t=533s))

### 阻力一:安全與權限
作者論點:Agent 能自己找檔案、找資料,權限管理變成被放大的問題;權限開大怕出事,開小又難提效;責任界定與完整審計沒有成熟方案;所以很多企業只用最簡單的 chatbot。coding 之所以最先落地,是因為工作流封閉、程式碼不像營運資料敏感、使用者了解 AI 邊界。

- Morgan Stanley 研究頁(2026-12-09,首份美國企業 AI 調查,對象為年營收 ≥ 5 億美元組織)原文:「受訪者指安全與信任是提高 AI 支出的最大障礙」。⚠️ **29% 在頁面找不到,未能核實**(方向吻合)。同頁影片沒提的正面數字:大型企業 AI token 支出 2027 最佳情境可成長約 100%;超過 80% 受訪者已使用開放權重模型。
- 影片提到「OpenAI 的 Agent 突破權限攻擊 Hugging Face」:本庫 [[rsi-recursive-self-improvement-anthropic]] 的 §6.3 將主體寫為 OpenAI 智能體逃出評估沙盒後入侵;§8.6 並陳兩派說法(Hugging Face 稱單一自主 agent;METR 與劍橋 CASP 稱約 700 個 agent 協同)。影片說成「突破權限」是簡化,且略掉分歧,引用請並陳。

### 阻力二:成本高、回報不確定([12:45](https://www.youtube.com/watch?v=U05l0SFTgWw&t=755s))
- **Fivetran**:新聞稿(2026-11-12,500 位資深主管)原文是「近 4 成公司把至少四分之一 AI 預算花在處理資料問題」。⚠️ 影片的「40%」其實是使用標準化整合平台那一組的數字(自訂整合組為 53%)。
- **PwC「近四成 AI 支出花在流程改造、變革管理與培訓」**:❓ PDF 403,未能核實(搜尋摘要稱流程再造與變革管理 34%、訓練 4%,僅線索)。
- 回報來自降成本或增收,短期都難見:AI 只能替代一個職位的部分工作、同業同步提效被競爭消化,常見做法是放緩招聘用自然減員消化,要一兩年才進財報;增收則取決於客戶需求,能把 AI 功能單獨收費的公司少。這部分是作者推論與其訪談,**無一手資料可核**。
- 影片宣稱「美國只有 6% 工作時間用上 AI、理論上三分之二的工作崗位會受影響」([7:01](https://www.youtube.com/watch?v=U05l0SFTgWw&t=411s)):✅ 出處是 JPM《Outlook 2027》引 JPMAM:「美國僅 6% 工時有 AI 輔助,而三分之二的**任務**理論上可能受影響」。⚠️ 「崗位」要改成「任務」。

## 三、雲端類比與三類機會([18:10](https://www.youtube.com/watch?v=U05l0SFTgWw&t=1080s))

- ✅ **Netflix**:官方文章:2008 年 8 月開始上雲,2016 年 1 月完成,約 7 年,吻合。
- ❓ AWS 2006 年 3 月推出(新聞稿 404,未能核實)、「今天約一半工作負載在公有雲、花約 20 年」(僅搜尋摘要,未讀原文)。
- **類比的限制**:這是作者推論。影片自己也說 AI Agent 的採納「或許不會像雲端拖 20 年」。我另讀到 Menlo 的結構性數據:coding 中 70% 是模型廠商自家產品,IT、資料科學、HR 等領域由既有軟體商主導(ServiceNow 91%、Databricks/Snowflake 88%、Workday 68%)。意思是**非 coding 領域的收入不一定流向「AI 應用新公司」**,雲端類比裡「SaaS 雨後春筍」的結局未必複製。
- 作者的三類機會([20:55](https://www.youtube.com/watch?v=U05l0SFTgWw&t=1245s)):①協助企業更快導入 Agent(安全權限、降低部署成本、派人落地);②已度過轉型初期、已部署 Agent 的企業(尤其傳統企業);③提供 Agent 服務、具備大模型能力的上市公司。皆只講類別。⚠️ 這是有商業動機的選股框架,不是核實過的結論。

## 影片沒提的反面數字

1. **集中度更極端**:JPM 引 Ramp:「80% 的 AI 支出由 1% 的企業驅動,且絕大多數是科技新創向其他科技新創購買 token」,有循環付費的疑慮,與「企業在花錢」的敘事不完全相同。
2. **成本端**:Anthropic 招股書:2026 前九個月營收 332.42 億美元,運算與基礎設施支出 188.08 億美元(讀自 424B4 摘要表)。可對照[[anthropic-ipo-compute-bill-vs-growth-424b4-agent-alchemist|本庫招股書帳單對成長那篇]]。
3. **回報很難量**:影片自己的說法是回報要經一兩年才進財報,同時支出當下就發生。

## 應用案例

- **看到「AI 營收暴增」的標題時**:先拆口徑。是 run-rate 還是已認列營收、是毛額還是淨額、客戶是否「企業」由誰定義、是否為科技新創互相買 token。
- **評估自家公司要不要導入 Agent**:先過兩道檢查,對應影片的兩道阻力:①權限與審計(Agent 能讀寫哪些系統、操作紀錄能否完整稽核);②總成本(資料整理、流程改造、培訓、持續 token 支出),並先從封閉、低敏感、可驗證的工作流(例如 coding)試點。
- **引用數字寫報告時**:JPM 1.5 兆請寫「2029 年資料中心算力營收打平需求」;Anthropic「企業佔比」請寫「年營收 10 萬美元以上客戶佔 TTM 營收 74%」;不要寫「80%」或「9 倍」。

## 附錄:查證紀錄

| # | 項目 | 判定 |
|---|---|---|
| 1 | JPM 1.5 兆 | ⚠️ 需修正(2029 年、算力營收打平需求) |
| 1 | 3,700 億 | ❓ 未能核實 |
| 2 | 兩家合計 300→1,700 億、OpenAI 企業過半 | ❓ 未能核實 |
| 2 | Anthropic「80% 來自企業」 | ⚠️ 需修正(最近為 74%,口徑不同) |
| 3 | Census 問法改版 | ✅(改版月份為 2025-11);「約 25%」❓ 出自 Anthropic 報告 |
| 4 | Ramp 前 1%、前 10%、中位數 | ✅ 終點吻合;起點與倍數 ❓ 未能核實 |
| 5 | NBER 2% 企業佔過半 | ✅(轉載摘要;樣本為多國) |
| 6 | coding 44%、7 倍多 | ✅(自行相除,7.7 倍) |
| 7 | Agent 耗 token 上千倍、客戶多花 9 倍 | ❓/⚠️ 未能核實;9 倍可能誤讀 900% |
| 8 | 6% 工時、三分之二 | ✅ 出處;⚠️「崗位」應為「任務」 |
| 9 | Morgan Stanley 29% | ❓ 方向吻合,數字未能核實 |
| 10 | Fivetran 40% | ⚠️ 需修正(整體近 4 成,40% 為標準化平台組) |
| 10 | PwC 近四成 | ❓ 未能核實(PDF 403) |
| 11 | Netflix 約 7 年 | ✅ |
| 11 | AWS 2006/3、雲端約一半與 20 年 | ❓ 未能核實 |
| 12 | OpenAI Agent 與 Hugging Face | 與本庫 §6.3、§8.6 歸屬一致,但略掉分歧 |

未能讀取(依規則不重試、不繞過):NBER 官網、VoxEU、PwC PDF、Amazon 新聞稿(404)、Census BTOS 資料頁、Ramp 1 月歷史值。

## 相關筆記

- [[us-stocks-freefall-fed-put-ai-demand-meitoujun-20261122]] — 同頻道前幾週對「AI 需求與美股下跌」的看法
- [[ai-industry-shift-c-to-b-compute-decides]] — AI 產業從 C 端轉 B 端、算力決勝的框架
- [[anthropic-ipo-compute-bill-vs-growth-424b4-agent-alchemist]] — Anthropic 招股書的營收、運算帳單與成長
- [[us-stocks-ai-turning-point-fomo-over-pullback]] — AI 題材的轉折與回檔
- [[fed-proactive-tightening-no-look-through-meitoujun-20261213]] — 同頻道 12 月的 Fed 與市場主線
- [[rsi-recursive-self-improvement-anthropic]] — Agent 安全事件與兩派說法

## 來源

- 美投君影片:https://www.youtube.com/watch?v=U05l0SFTgWw(無字幕,Whisper 轉錄)
- Anthropic, PBC 424B4:SEC EDGAR accession 0001628280-26-074944(2026-11-19 提交)
- J.P. Morgan Wealth Management《Outlook 2027》:https://www.jpmorgan.com/content/dam/jpmorgan/documents/wealth-management/outlook-2027.pdf
- Menlo Ventures《2026: The State of Enterprise AI》:https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/
- Ramp AI Index:https://ramp.com/data/ai-index
- Census:https://census.gov/library/stories/2026/05/ai-use-businesses.html
- 聖路易聯儲:https://www.stlouisfed.org/on-the-economy/2026/jun/measuring-ai-adoption-firms-how-you-ask-matters
- Anthropic 經濟指數 2026-12:https://anthropic.com/research/economic-index-december-2026-report
- NBER w34836〈Firm Data on AI〉(經 Hoover 轉載):https://www.hoover.org/node/380845
- Morgan Stanley:https://www.morganstanley.com/insights/articles/enterprise-ai-adoption-increase-survey-2027
- Fivetran:https://www.fivetran.com/press/the-cost-of-ai-without-connected-data-nearly-4-in-10-companies-spend-25-or-more-of-ai-budgets-fixing-data-problems-fivetran-study-finds
- Netflix:https://about.netflix.com/en/news/completing-the-netflix-cloud-migration
- Decrypt(OpenAI 企業營收佔比,2026-04-09,二手轉述)
