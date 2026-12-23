# 黃仁勳 12/3 參議院聽證會:一顆輝達晶片賣出後的四站,與 Megaspeed、走私、租算力新規(Why QQ × Agent 煉金術士,核實版)

> **來源影片(兩支合併):**
> ① 〈黄仁勋被国会追问婚外情,这场听证会太精彩了〉Why QQ,2026-12-05,約 10 分(`iYtjUFH8xB0`,官方字幕)。
> ② 〈黃仁勳聽證會一次看懂:輝達晶片如何走私到中國?〉Agent 煉金術士,2026-12-04,約 10 分(`aPprnmM1f7g`,官方字幕;說明欄列有聽證會頁與一手影片)。
> **整理方式:**時間標籤取自帶時間字幕,連結提前 10 秒(下表以 W = Why QQ、A = Agent 煉金術士標示)。我另派人**逐項查證一手與直接來源**(Nvidia 8-K 與新聞稿、DOJ 新聞稿、Senate 聽證逐字稿、Fortune、CNAS 等),**參議院聽證頁(403)與聯邦公報 PDF 沒能打開**,相關項目標 ❓。
> **立場與利益揭露:**兩支都沒有業配字樣。Why QQ 影片自述「基於公開聽證會、企業公告與新聞報道,尚待調查的指控不代表已經證實」;Agent 煉金術士的「打分數」是頻道自訂的三項標準。⚠️ 本篇**只整理出口管制與公司治理的事實層面**,涉及個人私事與間諜疑慮的部分**都是議員指控或個人陳述,未被證實**。

## 一句話

> 聽證會的真正重點不是八卦,而是**「輝達知道自己賣給誰,但不知道客戶的客戶的客戶在做什麼」**:黃仁勳**在宣誓下說他相信有裝著輝達晶片的電腦正被走私**,也說公司沒有賣管制晶片給它認為會轉運的客戶;漏洞出在第三、第四站(資料中心與租用者)。**租算力**本來就不受舊規管,美國 11 月新規與輝達的晶片定位軟體才剛開始補。

```mermaid
flowchart LR
    A["第一站 輝達<br/>賣給電腦廠"] --> B["第二站 電腦廠<br/>如美超微 組成伺服器"]
    B --> C["第三站 資料中心<br/>如新加坡 Megaspeed 買機再出租"]
    C --> D["第四站 租用者<br/>付費用算力 最難查"]
    C -. "漏洞所在" .-> D
    D --> E["算力租用<br/>晶片不必進中國"]
```

## 一、核實總表

| 影片說法 | 判定 | 依據 |
|---|---|---|
| 11/12 輝達公告黃仁勳辭去總裁、CEO 與董事,CFO Kress 臨時接任;董事會主席 Harvey Jones 稱原因是個人行為與行為準則不符([0:36](https://youtu.be/iYtjUFH8xB0?t=26)、[0:46](https://youtu.be/iYtjUFH8xB0?t=36)) | ⚠️ 大致,日期與出處需補 | 8-K:董事會**11/11** 接受辭呈,即日生效,Kress 為 interim CEO、Jones 為 Chair,**8-K 與新聞稿都沒寫原因**;「與行為準則不符」是 Jones 在 **11/17 財報電話會**的說法(Fortune 引述:「personal behavior inconsistent with the company's code of conduct」) |
| 11/17 Jones 說董事會沒有讓他回來的打算([0:54](https://youtu.be/iYtjUFH8xB0?t=44)) | ✅ | Fortune:董事會「does not intend to reinstate Jensen as CEO」 |
| 11/22 投票恢復職務,11/23 公告([1:00](https://youtu.be/iYtjUFH8xB0?t=50)) | ✅ 11/23 公告;⚠️ 11/22 投票日只有第三方解析 | EDGAR 有 11/23 提交的 8-K(Items 5.02、9.01);新聞稿稱**全體一致**恢復為 President/CEO/董事,**我沒讀到 8-K 本文**,「11/22」來自 sec-api.io 的分析 |
| 12/1 眾議院兩委員會閉門詢問、12/2 GTC 華盛頓現身([1:16](https://youtu.be/iYtjUFH8xB0?t=66)) | ❓ 未能核實 | WLOS 報導「當週早些時候」有 12 小時閉門訪談,未寫日期,也沒提 GTC 華盛頓 |
| 12/3 參議院公開聽證,23 位參議員輪流問([0:50](https://youtu.be/aPprnmM1f7g?t=40)) | ✅ 12/3 公開聽證(TechPolicy 逐字稿)/ ❓ 「23 位」我沒在可讀範圍找到 | 逐字稿約讀前半(前 10 萬字元),未見出席人數;聽證頁 403 |
| 議員反覆問到的 Alice Huang 是 Megaspeed 前高管([1:35](https://youtu.be/iYtjUFH8xB0?t=85)) | ✅ | CFO Dive、WLOS 皆如此描述 |
| 黃仁勳承認與她有婚外關係,時間約 2024 下半年到 2026 初([1:41](https://youtu.be/iYtjUFH8xB0?t=91)、[2:01](https://youtu.be/iYtjUFH8xB0?t=111)) | ✅ | 逐字稿:「I was unfaithful to my wife」;Kennedy 問,答「Yes, sir. I did.」;時間「second half of 24, late 24, … early 26」(自動逐字稿,措辭不整齊) |
| 對 Alice Huang 與中國情報部門有關的指控「目前沒有被證實」,黃仁勳不認為她是情報人員([2:22](https://youtu.be/iYtjUFH8xB0?t=132)、[2:29](https://youtu.be/iYtjUFH8xB0?t=139)) | ✅ | 美方官員指控、中方否認;WLOS:黃仁勳不相信她是間諜。**輝達 11/23 新聞稿**只說有「他被外國情報行動鎖定」的報告,**獨立董事委員會仍在調查** |
| 商務部 2024 年起調查 Megaspeed 是否違反出口管制([2:13](https://youtu.be/iYtjUFH8xB0?t=123)) | ❓ 未能核實 | 我沒找到寫「2024 開始調查」的頁面(影片稱是議員在聽證會上的說法) |
| 黃仁勳:「我確實相信有裝著我們晶片的電腦正被走私」([4:41](https://youtu.be/iYtjUFH8xB0?t=271)、[0:31](https://youtu.be/aPprnmM1f7g?t=21)) | ✅ | 逐字稿:「Regretfully, I do believe that computers are being smuggled with our chips in it.」 |
| 2025/6 輝達把 Megaspeed 放進「不賣名單」([2:11](https://youtu.be/aPprnmM1f7g?t=121)) | ✅ | 逐字稿 Rounds:「in June of 2025, Nvidia placed Megaspeed on its no sell list」,黃仁勳稱 no ship list |
| 2026/11/23 商務部把 Megaspeed 列入實體清單,與停賣相隔約 17 個月([2:39](https://youtu.be/aPprnmM1f7g?t=149)、[2:51](https://youtu.be/aPprnmM1f7g?t=161)) | ✅(⚠️ 二手) | CASRAI:BIS 最終規則 2026-23999,**11/23 生效、11/25 公告、共 7 家實體**;聯邦公報 PDF 沒能讀;6/2025 到 11/2026 約 17 個月 |
| Warren:「我數過每一顆晶片」這句宣誓下是真的嗎?答:「我說的是實話」([5:28](https://youtu.be/iYtjUFH8xB0?t=318)、[3:07](https://youtu.be/aPprnmM1f7g?t=177)) | ✅(⚠️ 回答較長) | 逐字稿:Warren 引「I counted every one of those chips and I know where they went」;黃仁勳答「It was not a lie. It is my belief that Megaspeed had not diverted chips to China.」 |
| 2026/3 美國司法部起訴三人,2025/4 下旬到 5 中至少 5.1 億美元伺服器送進中國,擺假伺服器、用吹風機取下標籤([3:45](https://youtu.be/aPprnmM1f7g?t=215)、[4:01](https://youtu.be/aPprnmM1f7g?t=231)、[4:12](https://youtu.be/aPprnmM1f7g?t=242)、[4:17](https://youtu.be/aPprnmM1f7g?t=247)) | ✅ | DOJ 新聞稿(**3/19 解封**):三名被告;「at least about $510 million」,**約 25 億美元**伺服器總量;「non-working, physical replicas」;吹風機取標籤序號貼紙。**這是起訴指控,法院未判** |
| 2026/8 基隆檢方起訴九人含輝達員工,74 台伺服器、其中 50 台繞印尼([4:37](https://youtu.be/aPprnmM1f7g?t=267)、[4:42](https://youtu.be/aPprnmM1f7g?t=272)) | ⚠️ 人數有出入 | Focus Taiwan(8/24):輝達台灣經理(姓張)、74 台、50 台經印尼;**該報導算的是 8 人**,其他報導說 9 人,**未能對到官方起訴書** |
| 2026 年 11/19 新規開始管租算力([6:50](https://youtu.be/aPprnmM1f7g?t=400)) | ⚠️ 日期需修正 | CNAS:BIS 於 **11/16** 發布暫行最終規則;門檻 12M TPP;對印尼、馬來西亞、新加坡、泰國、巴西新增許可要求;**既有資料中心有 90 天申請許可**;**11/19 生效這個日期我只在搜尋摘要看到,❓** |
| 輝達 Fleet Intelligence 涵蓋超過 10 萬顆資料中心晶片,美國以外新興租算力公司都要用([7:17](https://youtu.be/aPprnmM1f7g?t=427)、[7:24](https://youtu.be/aPprnmM1f7g?t=434)) | ⚠️ 二手 | ITDaily(11/30):「more than 100,000 data centre GPUs」、非美國 neocloud 需用它驗證 GPU 身分與位置;**我沒打開輝達官方公告** |

## 二、影片補強的框架

1. **四站模型([0:40](https://youtu.be/aPprnmM1f7g?t=30))**:輝達 → 電腦廠(組成伺服器)→ 資料中心(買機、有時租出去)→ 租用者。輝達只能直接管第一、二站,「客戶的客戶的客戶」不可見([1:41](https://youtu.be/aPprnmM1f7g?t=91) 的原話)。
2. **序號不等於追蹤([5:40](https://youtu.be/iYtjUFH8xB0?t=330))**:出廠序號只能證明誰造的,不告訴你現在在哪;要追蹤要加設備身分認證、供應鏈記錄、最終用戶審查與跨國監管。起訴案顯示**標籤與序號都能被撕換**,所以才有輝達晶片回報位置的做法([7:17](https://youtu.be/aPprnmM1f7g?t=427))。
3. **租算力不必運晶片([6:17](https://youtu.be/aPprnmM1f7g?t=367))**:人在中國、晶片在新加坡機房,連線就能用,Britt 問「差別大嗎」黃仁勳答大致沒有差別([6:32](https://youtu.be/aPprnmM1f7g?t=382))。**「租算力是舊政策本來的設計,不是漏洞」**;新規才開始管。
4. **換手機不等於處理資安事件([6:52](https://youtu.be/iYtjUFH8xB0?t=402))**:設備若有被非授權接觸風險,要查登入記錄、異常授權、檔案存取與帳號重新認證;**這段只是 Why QQ 的類比,不代表他的設備真的被入侵**。
5. **關鍵人物風險(key man risk)與接班([8:39](https://youtu.be/iYtjUFH8xB0?t=509)、[9:01](https://youtu.be/iYtjUFH8xB0?t=531))**:議員提的治理概念;黃仁勳回應說不採指定接班人,而是培養領導梯隊;**這點正好與本庫** [[jensen-huang-succession-and-vision]] **的接班討論互相對照**。
6. **兩黨立場分歧([8:03](https://youtu.be/aPprnmM1f7g?t=473)、[8:18](https://youtu.be/aPprnmM1f7g?t=488))**:主席 Scott(共和黨)主張把門「用力關上」,Tillis(共和黨)擔心管過頭(以金融海嘯後法規為例);黃仁勳說完全與中國切開等於把世界一大塊讓給中國([8:26](https://youtu.be/aPprnmM1f7g?t=496))。

## 三、Agent 煉金術士的「五題打分」([8:41](https://youtu.be/aPprnmM1f7g?t=511))

頻道自訂三個標準(有沒有正面回答、有沒有可查證的事實、有沒有講下一步),每題三分:

| 題目 | 得分 | 頻道理由 |
|---|---|---|
| 有沒有走私 | 2 | 正面回答,沒給日期數字或做法 |
| 為何停賣 Megaspeed | 2 | 有回答與做法,沒講下一步 |
| 中國軍方是否很可能用過輝達晶片 | 1 | 沒正面回答,只說「發現會通報」 |
| 租算力與拿到晶片有差嗎 | 1 | 直接答,但無事實也無下一步 |
| 晶片位置查得到嗎 | 3 | 三項都有(Fleet Intelligence) |
| **合計** | **9 / 15(約六成)**([9:53](https://youtu.be/aPprnmM1f7g?t=583)) | |

**我的看法:**這是**頻道自己的主觀評分**,不是客觀指標;作用是提醒「輝達答得最好的是自己能做的事,答得最弱的是晶片賣出後誰在用」([9:57](https://youtu.be/aPprnmM1f7g?t=587))。

## 四、我的判斷

| 觀點 | 說明 |
|---|---|
| 核心是「可見度」,不是誰說謊 | 出口管制能管到的站數有限;越往後越看不見。評論一家晶片公司,要問**它能看到幾站、新規要它再多看幾站** |
| 兩支影片都有「只講一邊」的風險 | Why QQ 偏戲劇化(名場面),Agent 煉金術士偏檢方與議員視角;**輝達自己的辯詞與獨立董事調查仍未結案** |
| 指控與事實要分開 | Alice Huang 與情報部門的關聯、Megaspeed 轉運、基隆與 DOJ 兩案都是**指控或調查中**,法院未判 |
| 數字與日期要看來源層級 | 實體清單、新規生效日、Fleet Intelligence 數字我只讀到二手報導,**要用請回頭讀聯邦公報與輝達原公告** |

## 應用案例

### 案例 1|你的公司賣硬體或軟體給經銷商
- 把「四站模型」改成自己的通路:你能核實到第幾站?合約有沒有要求下游申報最終用戶?**可見度不夠的那一站,就是你的合規缺口**。

### 案例 2|評估雲端 GPU 租賃的合規風險
- 租算力公司要問清楚「資料中心客戶背後的總部在哪」([7:02](https://youtu.be/aPprnmM1f7g?t=412));對方不肯說,視為警訊。新規 90 天許可期對你的服務條款有什麼影響,要找法務。

### 案例 3|看新聞時分開三層
- 事實(8-K、DOJ 新聞稿)、指控(議員質詢、檢方起訴)、評論(頻道打分數);筆記標籤用這三層,避免把「指控」寫成「事實」。

### 案例 4|設計企業內部的利益衝突審查
- 影片提到的做法([8:21](https://youtu.be/iYtjUFH8xB0?t=491)):高管申報、關聯交易審查、決策迴避、審計;**董事會要有人主動問,不是等當事人主動說**(他說董事會直到最近才直接問過他,[7:40](https://youtu.be/iYtjUFH8xB0?t=450))。

---

## 五、補:Megaspeed 的資金與時間線(Caleb,11/17 的整理)

> **來源:** Caleb Writes Code〈[Jensen leaves NVIDIA for good..?](https://www.youtube.com/watch?v=HebScUFYFQA)〉(2026-11-17,英文;無字幕,CPU 版 Whisper 轉錄,非官方字幕)。⚠️ 本片有 JetBrains Junie Lite 業配。

⚠️ 影片標題問黃仁勳是否「永遠離開」,但上面第一節已記:**11/23 公告他恢復職務**,標題所問已過時。以下指控多半尚在調查中,不等於事實認定。

| 時間點 | 影片說法 | 判定 |
|---|---|---|
| 2023-03 | [1:42](https://www.youtube.com/watch?v=HebScUFYFQA&t=92s) Alice Huang 接手新加坡遊戲公司並改名 Megaspeed | 二手:原名 7Road International、2023-03 改名(僅見搜尋摘要) |
| 2023-11 | [2:11](https://www.youtube.com/watch?v=HebScUFYFQA&t=121s) 她卸任董事、股權轉給新加坡公司 SwiftData,4 天後公司進 NVIDIA 雲夥伴計畫 | 未能核實 |
| 2023 至 2024 | [3:09](https://www.youtube.com/watch?v=HebScUFYFQA&t=179s) 總資產由約 3,200 萬美元增到約 29 億 | 未能核實:只見搜尋摘要轉述申報,未讀原件 |
| 2024-06-18 | [4:13](https://www.youtube.com/watch?v=HebScUFYFQA&t=243s) 馬來西亞子公司 Speedmatrix 與阿里巴巴子公司 Apex 簽資產權利協議 | 未能核實:出自做空機構指控脈絡(逐字稿的 Copper research 推定為 Culper Research) |
| 2024-06 至 2026-01 | [4:49](https://www.youtube.com/watch?v=HebScUFYFQA&t=279s) 進口設備約 46 億美元 | 未能核實:搜尋摘要稱 46 億是 C4ADS 的數字、區間寫 2022 至 2025,與影片不同 |
| 2025-08-30 | [9:41](https://www.youtube.com/watch?v=HebScUFYFQA&t=571s) 她才正式離開公司 | 已核實:公司 2026-11-15 聲明(Mothership) |
| 2026-02 | [8:37](https://www.youtube.com/watch?v=HebScUFYFQA&t=507s) 新加坡警方約談、扣護照六個月,之後禁止入境 | 部分核實:警告並禁止再入境屬實;**同一報導指內政部稱證據不足以認定相關虛假申報罪行,且她未因間諜活動受調查**;扣護照期間未核實 |

影片自己也講了兩個重要保留:[3:50](https://www.youtube.com/watch?v=HebScUFYFQA&t=220s) 兩份財報的大數字**沒有直接交易紀錄可連起來**;[10:45](https://www.youtube.com/watch?v=HebScUFYFQA&t=635s) 沒有證據顯示她與中國政府有關。

```mermaid
flowchart TD
    A["可核實<br/>離職聲明、警方處置"] --> D["讀者判斷"]
    B["指控<br/>做空報告、研究機構推論"] --> D
    C["傳聞<br/>間諜、私人關係"] --> D
```

**應用案例:** 做客戶盡職調查時,照這條時間線設紅旗:公司剛改行、總資產一年放大數十倍、名義負責人卸任後仍出面代表公司、貨到後長期未上架([7:24](https://www.youtube.com/watch?v=HebScUFYFQA&t=434s) 影片稱美國商務部 2024-09 看到設備仍在箱中;未能核實)。任一項出現就要求最終使用者與資金來源文件。

## 相關筆記

- [[jensen-huang-succession-and-vision]] — 黃仁勳的接班與願景,對照這場聽證會談的關鍵人物風險
- [[nvidia-moat-memory-bandwidth-cuda-software]] — 輝達為什麼難被取代,理解為什麼晶片流向這麼重要
- [[nvidia-kyber-galaxy-space-gpu-rack-radiation-cooling-fcc-starmind-agent-alchemist]] — 同頻道(Agent 煉金術士)的輝達相關整理
- [[tpu-vs-gpu-systolic-array-cuda-anthropic-four-chips-agent-alchemist]] — 晶片供應與算力來源的產業背景

## 來源

- Why QQ:[https://youtu.be/iYtjUFH8xB0](https://youtu.be/iYtjUFH8xB0)(2026-12-05,官方字幕,帶時間)
- Agent 煉金術士:[https://youtu.be/aPprnmM1f7g](https://youtu.be/aPprnmM1f7g)(2026-12-04,官方字幕,帶時間;說明欄附聽證會頁與一手影片)
- [Senate Banking Committee 聽證頁](https://www.banking.senate.gov/hearings/protecting-americas-ai-advantage-oversight-of-us-export-controls)(**403,沒能打開**)
- [聽證逐字稿(TechPolicy.Press)](https://www.techpolicy.press/transcript-of-nvidia-ceo-jensen-huangs-testimony-before-the-senate-banking-committee)(讀前 10 萬字元,約一半)
- [Nvidia 8-K(2026-11-11 辭呈)](https://www.sec.gov/Archives/edgar/data/0001045810/000104581026000082/nvda-20261111.htm)、[輝達 11/23 新聞稿(恢復職務)](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000090/nov23pressrelease.htm)、[Nvidia 新聞稿](https://nvidianews.nvidia.com/news/nvidia-announces-ceo-transition)
- [Fortune:Jones 在 11/17 財報電話會的說法](https://fortune.com/2026/11/17/nvidia-chair-harvey-jones-jensen-huang-comeback-earnings-call-analysts-china-singapore/)
- [DOJ:三人被控轉運 AI 伺服器](https://justice.gov/opa/pr/three-charged-conspiring-unlawfully-divert-cutting-edge-us-artificial-intelligence)
- [Focus Taiwan:基隆起訴(2026-08-24)](https://focustaiwan.tw/society/202608240023)
- [CASRAI:BIS 把 Megaspeed 等 7 家列入實體清單](https://casrai.org/news/bis-adds-megaspeed-seven-entities-entity-list-final-rule-2026)(二手)、[CNAS:遠端存取新規](https://www.cnas.org/publications/cnas-insights/insights-unpacking-the-remote-access-rule)、[ITDaily:Fleet Intelligence](https://itdaily.com/news/business/nvidia-fleet-intelligence-mandatory-neoclouds/)(二手)、[WLOS 報導](https://wlos.com/news/nation-world/nvidia-ceo-jensen-huang-to-face-senate-banking-committee-grilling-over-china-chip-exports-alleged-spy-ties-alice-huang-megaspeed-national-security-artificial-intelligence-export-controls-technology-safeguards)、[CFO Dive](https://www.cfodive.com/news/senators-say-huang-prioritized-nvidia-profit-over-national-security/876363/)
- Caleb Writes Code:[https://www.youtube.com/watch?v=HebScUFYFQA](https://www.youtube.com/watch?v=HebScUFYFQA)(2026-11-17,Whisper 轉錄)
- [Mothership:Megaspeed 聲明與警方處置](https://mothership.sg/2026/11/alice-huang-megaspeed/)
