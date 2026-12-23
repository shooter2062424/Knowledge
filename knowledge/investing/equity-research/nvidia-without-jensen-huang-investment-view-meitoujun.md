# 沒有黃仁勳的英偉達還能投資嗎?美投君的四個「不可估量的損失」與核實

> ⚠️ 非投資建議。本篇整理美投君的個人觀點並核實事件事實,作者自述已減持英偉達一半倉位,不代表任何人應該買賣。
> 來源:美投君〈没有黄仁勋的英伟达,还能投资吗?〉`wcx2A_31VcU`。該片**無字幕**,逐字稿由 faster-whisper large-v3-turbo 轉錄(694 段,非官方字幕,可能有聽寫誤差)。
> 🔔 **影片含業配與自家推廣**:[8:21 起](https://www.youtube.com/watch?v=wcx2A_31VcU&t=491s) 約一分鐘為富途牛牛(moomoo,影片中聽成「富途木木 / MUMU」)的產品與轉倉活動介紹,末段 [24:00 起](https://www.youtube.com/watch?v=wcx2A_31VcU&t=1430s) 推自家付費頻道「美投 Pro」。這兩段與投資分析無關,本篇略過。

## 重點整理

- ⚠️ **後續更新:黃仁勳已於 2026-11-23 復職**(見 §七);以下各節是離職當下的分析。
- 2026-11-12 SEC 8-K:黃仁勳辭去總裁、CEO 與董事,即時生效;Colette Kress 任臨時 CEO 並續任 CFO,前 Synopsys CEO Harvey C. Jones 任首任董事長。他 1993 年共同創辦、領導 33 年。
- 8-K 未說明辭任原因;PBS 彙整的媒體報導涉及婚外情、與被懷疑為中國間諜的商人關係、與直屬高管的關係,英偉達與中方均未證實,本庫不作定論。
- 依 PBS 報導,離職當天股價收盤跌逾 4%;另有二手報導該週累計跌約 13%、連續第六週下跌(本篇未逐筆核對行情,未證實)。
- 美投君的論點:短期一兩年業績大概率不受影響(路線圖、CUDA 與 NVLink 護城河、訂單與產能已鎖定),長期「增量價值」受損於四件事:技術路線判斷、創辦人冒險魄力、關係網、市場信任。這是推論框架,影片也承認新 CEO 不一定做不成事。
- 影片稱「大股東公開希望董事會請他回來」「馬斯克在 X 發文說很多交易只是握手」「CFO 反對 2,500 億美元 OpenAI 兜底」均未找到報導(未證實);只找到 WSJ 2026-07 報導英偉達評估約 2,500 億美元 OpenAI 融資擔保(雙方未證實),沒有報導說 Kress 反對。
- 賈伯斯離職後蘋果一年漲 77%、目前本益比 12–13 倍、NV1/Riva 128 創業史皆未核實(待查);影片自己對蘋果對照的解釋是「當時蘋果已成熟、AI 還早期」,是觀點不是證據。
- 作者已減持一半英偉達倉位,屬個人風險偏好,不宜套用到他人;FY27 Q3 財報(2026-11-17)的管理層措辭比影片推論更新。⚠️非投資建議。
- 可轉用的方法:對創辦人主導的公司用「技術判斷、冒險決策、關係網、市場信任」四項檢查離任風險,並把短期(訂單鎖定)與長期(判斷力)分層。

## 一、一句話結論

美投君認為:**短期一兩年業績大概率不受影響(產品路線圖、護城河、訂單與產能已鎖定),但長期的「增量價值」受損**,因為黃仁勳留下的是技術路線判斷、創辦人的冒險魄力、人脈與市場信任這四樣職業經理人難以替代的東西。他自己因此把英偉達倉位砍了一半。

```mermaid
flowchart TD
    A["黃仁勳離職"] --> B["短期不變"]
    A --> C["長期四個損失"]
    B --> B1["產品路線到 2028"]
    B --> B2["CUDA 與 NVLink 護城河"]
    B --> B3["訂單與台積電產能已鎖定"]
    C --> C1["技術路線判斷力"]
    C --> C2["創辦人的冒險魄力"]
    C --> C3["對內威望與對外人脈"]
    C --> C4["市場對他的信任溢價"]
    C --> D["不確定性升高,估值折價"]
```

## 二、影片內容(含時間)

- [0:00](https://www.youtube.com/watch?v=wcx2A_31VcU&t=0s) 作者休假兩週返回,不談離職的個人作風或政治陰謀,只談投資角度:沒有他還值得投資嗎、像沒有賈伯斯的蘋果一樣還會漲嗎、他會不會回來
- [1:35](https://www.youtube.com/watch?v=wcx2A_31VcU&t=85s) 回顧 33 年:1995 年 NV1 失敗幾乎破產 → 黃仁勳主張放棄封閉架構、擁抱微軟標準,與共同創辦人普里姆(Priem)決裂 → 1997 年 Riva 128 救活公司
- [3:47](https://www.youtube.com/watch?v=wcx2A_31VcU&t=217s) 管理風格:每天工作約 14 小時、公開檢討失敗,被員工視為「最愛罵人的 CEO」
- [5:02](https://www.youtube.com/watch?v=wcx2A_31VcU&t=292s) 2000 年代 CPU 內建顯示核心威脅 GPU;2006 年推 CUDA,被華爾街與股東質疑十年;2012 年 AlexNet 後轉型 AI 公司
- [9:23](https://www.youtube.com/watch?v=wcx2A_31VcU&t=553s) 對照賈伯斯 2011 年辭職後蘋果一年內漲 77%;拆成「沒問題的」與「會巨變的」(蘋果 +77% 為影片數字,未證實)
- [10:01](https://www.youtube.com/watch?v=wcx2A_31VcU&t=591s) 沒問題的三件:產品路線到 2028 年、護城河(CUDA、NVLink)、上下游訂單與產能鎖定
- [10:43](https://www.youtube.com/watch?v=wcx2A_31VcU&t=633s) 損失一:技術路線判斷(Vera Rubin 的液冷、機架設計 2024 年就已出現在路線圖,才有今天的產業鏈配合)
- [12:30](https://www.youtube.com/watch?v=wcx2A_31VcU&t=740s) 損失二:創辦人的冒險魄力;職業經理人(庫克、納德拉)是在行業成熟後接手「守天下」,AI 還在「打天下」;例:循環融資與 OpenAI 兜底
- [14:36](https://www.youtube.com/watch?v=wcx2A_31VcU&t=866s) 損失三:關係網;對內威望(核心高管少有出走)、對外與供應商、客戶、政府的「握手交易」,引馬斯克的說法(馬斯克說法未證實)
- [16:38](https://www.youtube.com/watch?v=wcx2A_31VcU&t=988s) 損失四:市場信任與估值;「中庸」與靈活應變,比喻「投資的是航行風浪中的巨輪,要的是船長」
- [20:25](https://www.youtube.com/watch?v=wcx2A_31VcU&t=1215s) 結論:短期財報仍好看,長期增量價值受損;現在 12、13 倍本益比便宜,但這種便宜可能成常態;作者已砍一半倉位,可能繼續減(12、13 倍本益比未證實)
- [22:46](https://www.youtube.com/watch?v=wcx2A_31VcU&t=1356s) 一線生機:大股東公開希望董事會請他回來,程序上可透過股東大會施壓;作者不把決策押在這個小機率事件(大股東公開表態未證實)
- [23:30](https://www.youtube.com/watch?v=wcx2A_31VcU&t=1400s) 提到 AMD 可能受益,詳細邏輯在自家付費影片(略)

## 三、事件事實(8-K 與媒體)

- **離職與接任**:2026-11-12 8-K 確認辭任即時生效;Kress 任臨時 CEO 並續任 CFO;Harvey C. Jones 任首任董事長。影片逐字稿把 Kress 聽成 Cress / Chris。
- **離職原因**:8-K 未說明。媒體報導涉及婚外情、與一名被美國情報部門懷疑為中國間諜的商人關係(中方否認,英偉達未證實)、另有與直屬高管的關係;11-08/09 英偉達稱正調查他是否為「外國情報行動目標」,他致信員工道歉。
- **股價**:離職當天收盤跌逾 4%(PBS)。
- **OpenAI 兜底**:2026-07 WSJ 報導英偉達評估約 2,500 億美元的 OpenAI 資料中心融資擔保(雙方未證實);Kress 在財報電話會上只承認外界會稱之為循環融資。

⚠️ 事件細節以媒體與 8-K 為準;報導中的外遇與間諜指控屬媒體引述情報來源,英偉達與中方均未證實,本庫不作定論。完整逐項核實表見附錄。

## 五、我的判讀(含限制)

- 作者的論證邏輯一致:**短期看財報、長期看治理與判斷力**。但「增量價值受損」是推論,不是已觀察到的結果;影片也承認新 CEO「不一定什麼都做不成」。
- 他拿蘋果對照:賈伯斯 2011 年離開後蘋果仍大漲,與他自己的結論(離開讓風險升高)其實需要解釋差異,影片的解釋是「當時蘋果已是成熟產品線,AI 還在早期」。這是觀點,不是證據。
- 本益比 12–13 倍是否便宜取決於盈利預期;**英偉達 FY27 Q3 財報預定 2026-11-17**(多家報導),屆時管理層措辭是比影片推論更新的資料。
- 作者減倉是個人風險偏好,他自己說追求「長期安心賺錢」,不能套用到別人。

## 六、應用案例

1. **關鍵人風險檢查表**:持有任何由創辦人主導的公司時,列出「技術判斷、冒險決策、關係網、市場信任」四項,各自問「離開後有誰能替代、有沒有制度化」。
2. **短中長分層**:把「已鎖定的訂單與產能」(短期)和「路線判斷與人才留任」(長期)分開看,避免用單一估值倍數決定。
3. **事件驅動的驗證順序**:先看 8-K 與財報電話會,再看媒體引述,最後才看影片或社群的說法;本篇的核實表就是這個順序。
## 七、「誰想要他下台」:六個誘因不等於動手,以及 11/23 復職(Agent 煉金術士,2026-11-13)

〈[扳倒黃仁勳的，真的是那段外遇嗎？](https://www.youtube.com/watch?v=jA48wHhIjxM)〉(9 分 1 秒,官方 zh-Hant 字幕;無業配)。影片在 11/13 發布。

> ⚠️ **重要更新:本篇前述是離職當下的狀態。NVIDIA 董事會已於 2026-11-23 全體一致恢復黃仁勳的總裁、CEO 與董事職務**([官方新聞稿](https://nvidianews.nvidia.com/news/nvidia-board-reinstates-jensen-huang-as-president-ceo-and-board-director)),Kress 回任 CFO,董事會另設國安與出口管制委員會,並由獨立委員會調查他是否被外國情報行動鎖定。細節見 [[jensen-huang-senate-hearing-megaspeed-chip-smuggling-four-stations-whyqq-agent-alchemist]]。上面各節「離任風險」的框架仍可用,但「他已離開」的前提不成立。

影片把事情分三層:舊聞與兩波新消息、為何沒有接班人、誰有誘因。

- 舊聞:情報據報約一年前就被掌握、5 月做空報告寫過;新消息是 11/7 FT、11/11 紐約時報報導他與直屬下屬 Kimberly Powell 的關係(⚠️ 匿名消息來源,當事人與公司未證實;本庫不作定論)。
- 公司結構([2:26](https://youtu.be/jA48wHhIjxM?t=136)):約 60 人直接向他報告、沒有營運長、沒公開接班人,一出事沒有緩衝。
- 六個「誰有誘因」(影片所稱「AI 集中派」,即希望 AI 集中在少數大公司手裡的人):①晶片定價權②缺貨時的分貨權(NVIDIA 也賣給 neocloud 與主權 AI)③他偏好模型便宜、開放權重普及④換個外來 CEO 較好談(影片自承是推論)⑤雙方往對方地盤走(Nemotron vs 自研晶片)⑥「每個國家要有自己的智慧」vs「前沿模型只能少數人掌握」。
- 影片自己的結論([7:14](https://youtu.be/jA48wHhIjxM?t=424)):**誘因只能告訴你誰想要他下台,不能告訴你誰動了手**;公開證據連不上任何一方,且大型 AI 公司仍大量向 NVIDIA 採購、NVIDIA 也投資多家 AI 公司。第二條線是國安(出口管制鷹派)。

**讀這類「誰得利」論述的判準:** ①分清誘因與行動證據;②檢查有沒有反向利益(供應商與大客戶互相綁定);③看後續事件是否推翻前提。本例十天後就復職了,說明「誰得利」分析不能預測董事會行為。

| 影片說法 | 核實 |
|---|---|
| 11/12 辭職、Kress 代理 | ✅ 官方新聞稿 |
| 董事會先表示對他有信心、川普 11/9 說應續任、集體訴訟、眾議院三主席要求閉門說明 | 本次未核 |
| Powell 關係違反行為準則 | ⚠️ 僅媒體引述紐約時報,未證實;紐時原文未讀 |
| 資料中心 GPU 市占九成以上、毛利約 75%、AI 伺服器漲價 15% 以上 | 本次未核 |

## 附錄:查證紀錄

### A. 事件事實核實表

| 影片說法 | 結果 |
|---|---|
| 黃仁勳離職,帶領英偉達 33 年 | ✅ 2026-11-12 SEC 8-K:黃仁勳辭去總裁、CEO 與董事,**即時生效**;PBS:1993 年共同創辦、領導 33 年 |
| 臨時 CEO 是 CFO Kress(影片逐字稿聽成 Cress / Chris) | ✅ 8-K:Colette Kress 任臨時 CEO,在董事會選出永久 CEO 前同時續任 CFO;董事會同時任命前 Synopsys CEO Harvey C. Jones 為首任董事長 |
| 離職原因(影片刻意不談) | ✅ 8-K **未說明原因**。PBS 彙整媒體報導:涉及婚外情、與一名被美國情報部門懷疑為中國間諜的商人關係(中方否認,英偉達未證實)、另有與直屬高管的關係;11-08/09 英偉達稱正調查他是否為「外國情報行動目標」,他致信員工道歉 |
| 離職當天股價 | PBS:收盤跌逾 4%;另有報導該週累計跌約 13%、連續第六週下跌(二手)。影片未給確切數字 |
| 大股東公開希望董事會請他回來 | ❌ 未能核實:我搜尋沒有找到相關報導 |
| 馬斯克在 X 發文說很多交易只是和黃仁勳握手、合約後補 | ❌ 未能核實:搜尋沒有找到該貼文,不能當成已發生 |
| CFO Kress 強烈反對 2,500 億美元的 OpenAI 兜底方案、被黃仁勳壓下去 | ❌ 未能核實:找到的是 2026-07 媒體報導英偉達評估約 2,500 億美元的 OpenAI 資料中心融資擔保(WSJ 報導,雙方未證實),**沒有任何報導說 Kress 反對**;Kress 在財報電話會上只承認外界會稱之為循環融資 |
| 賈伯斯 2011 年辭職後蘋果一年內漲 77% | 未核實(量級合理,未查歷史股價) |
| 目前本益比約 12、13 倍 | 未核實(未查行情;請以最新報價為準) |
| NV1、Riva 128 的銷量、當年欠款與每天工作 14 小時等創業史 | 未核實:屬傳記式敘述,影片未註明出處,我未讀一手資料 |
| 黃仁勳 2006 年推 CUDA、2012 年 AlexNet、2024 年路線圖已有 Vera Rubin | 未逐項核實,為公開常識層級 |

⚠️ 事件細節以媒體與 8-K 為準;報導中的外遇與間諜指控屬媒體引述情報來源,英偉達與中方均未證實,本庫不作定論。

### B. 逐字稿校正(Whisper 常見誤聽)

| 逐字稿寫法 | 推定正確寫法 |
|---|---|
| 黄云勋、黄人勋、黄文勋 | 黃仁勳 |
| 美特军 | 美投君(自稱) |
| 普利姆 | Curtis Priem(NV1 核心設計者之一),屬推定 |
| Riva / REVA / Riva 128 | RIVA 128 |
| Kuda | CUDA |
| Chang GPT、Alex Knight | ChatGPT、AlexNet |
| 28 點的飛滿、Vero Rubin | 2028 年 Feynman、Vera Rubin(推定) |
| Cress、Chris | Colette Kress |
| 富途木木、MUMU | 富途牛牛 moomoo(業配段) |
| Metal Pro | 美投 Pro(自家推廣) |

「全夜冷、無線中版設計」「全 CPU 機架」等 Vera Rubin 規格段落聽寫不通順,我沒有用一手資料核對,筆記中只引用其論點「路線圖早已定案」,不引用規格細節。

## 相關筆記

- [[jensen-huang-succession-and-vision]] — 黃仁勳接班與願景的先前整理
- [[nvda-fy27q2-guidance-and-circular-financing]] — 英偉達財測與循環融資,對照影片損失二
- [[nvidia-n1x-vs-x86]] — 英偉達產品線的另一個面向
- [[ai-proof-five-moat-stocks-nick]] — 護城河分析的類比框架
- [[meitoujun-why-blog-and-how-to-pick-finance-bloggers]] — 同作者,如何辨別財經博主(本片就含業配與自家推廣)
- [[nvidia-ceo-exit-ecosystem-commitments-three-scenarios-why-qq]] — 同事件:Why QQ 的財務與生態結構分析,對官方申報核實並補 11/17 第三季財報
- [[us-stocks-freefall-fed-put-ai-demand-meitoujun-20261122]] — 同作者 11/22:美股自由落體、Fed Put 與 AI 需求(美投君)
- [[us-stocks-2018-analog-december-fed-warsh-meitoujun-20261129]] — 同頻道下一週:股市與 2018 年的對照
- [[semianalysis-2028-ai-accelerator-forecast-cut-nvidia-agent-alchemist]] — 同一週 NVIDIA 的需求端壓力:晶片支出預測下修
- [[nick-nvidia-holder-ceo-crisis-barrons-rental-model]]:散戶股東角度的情緒檢查與 Barron's 喊賣

## 來源

- 美投君影片 `wcx2A_31VcU`:https://www.youtube.com/watch?v=wcx2A_31VcU (無字幕,faster-whisper large-v3-turbo 轉錄,非官方字幕)
- NVIDIA 8-K(2026-11-12 CEO 交接):https://www.sec.gov/Archives/edgar/data/0001045810/000104581026000082/nvidiaannouncesceotransiti.htm
- PBS NewsHour〈What we know after Jensen Huang's resignation as Nvidia's CEO〉:https://www.pbs.org/newshour/nation/what-we-know-after-jensen-huangs-resignation-as-nvidias-ceo
- CNBC 即時報導:https://www.cnbc.com/2026/11/12/nvidia-jensen-huang-ceo-live-updates.html (僅見搜尋摘要,未讀全文)
- Al Jazeera〈Why did Nvidia CEO Jensen Huang resign, and who is Colette Kress?〉:https://www.aljazeera.com/news/2026/11/12/why-did-nvidia-ceo-jensen-huang-resign-and-who-is-colette-kress (僅見搜尋摘要)
- OpenAI 兜底報導:https://axios.com/2026/07/27/nvidia-openai-financing-ai-jensen-huang-ssi (僅見搜尋摘要)
- [扳倒黃仁勳的，真的是那段外遇嗎？(Agent 煉金術士,2026-11-13)](https://www.youtube.com/watch?v=jA48wHhIjxM)
- [NVIDIA:CEO Transition(11/12)](https://nvidianews.nvidia.com/news/nvidia-announces-ceo-transition)
- [NVIDIA:Board Reinstates Jensen Huang(11/23)](https://nvidianews.nvidia.com/news/nvidia-board-reinstates-jensen-huang-as-president-ceo-and-board-director)
