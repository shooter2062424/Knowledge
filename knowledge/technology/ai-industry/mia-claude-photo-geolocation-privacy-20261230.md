# Claude 一張照片就找出拍照地點？AI 圖像定位能力與隱私風險查證

> **來源**
> - 影片:[Claude 一張照片就找出拍照的人在哪｜Mia 码上 AI](https://www.youtube.com/watch?v=sHFovCrVLA8)
> - 頻道:Mia 码上 AI(繁中標題由本筆記轉換)
> - 上傳日期:2026-12-30;長度:16:18
> - 逐字稿:**無官方字幕,以 faster-whisper large-v3-turbo 轉錄,非官方字幕**(可能有少量聽寫誤差;同音錯字以畫面與一手來源校正)
> - 時間標記一律取自帶時間逐字稿的 `[m:ss]`;YouTube 連結的 `t` 為標記秒數減 10 秒

## 重點整理

- **影片主張**:把一張照片丟給 AI(影片中用 GPT 6.3 Astra 與 Claude Opus 5.6 示範),AI 就能推出拍攝地點。影片給了四類「告密」線索:天上的星星與山脊輪廓([0:59]–[1:31])、收費站與口岸的車與牆([6:12]–[7:02])、鐵軌與相機高度([7:05]–[8:11])、以及橋梁與谷底地形([8:47]–[9:50])。
- **對照人類高手**:影片引用 Trevor Rainbolt 的 GeoGuessr 紀錄。這部分與 PIGEON 論文一致(見下表第 4 列)。
- **影片自己的免責**:影片字幕提到說明欄寫「部分過程是藝術化演繹」([0:28]–[0:32]);本筆記**沒有讀取說明欄原文**,因此只能記為影片的自述、未能核實。
- **真正能核實的部分**是「AI 圖像定位能力確實存在,而且已被獨立測試」,以及「影片的隱私提醒在一手來源中有支持」。影片中 Opus 5.6 的逐場戰績、8 公尺誤差、各式照片實測,都無法從一手來源重現。
- **隱私面**:Privacy International 與 arXiv 2508.19967 都指出,照片內容本身就可能洩露位置,抹除 GPS 中繼資料不等於隱藏位置。這是真實的風險,但也應該用來保護自己的照片,而不是拿來定位他人。

## 影片畫面截圖

![\[0:59] 字幕「先核那張夜景」,右上角為影片自帶的座標疊圖](assets/mia-claude-photo-geolocation-privacy-20261230/frame-0-59-night-coordinates.jpg)

![\[1:31] 字幕「把照片放到 2000 個像素寬」,黃線為山脊輪廓疊圖](assets/mia-claude-photo-geolocation-privacy-20261230/frame-1-31-skyline-overlay.jpg)

![\[4:11] 畫面標註「Leo(@synthwavedd)」,新紀錄 24,993 分,並非 GPT 6.3 Astra 的操作畫面](assets/mia-claude-photo-geolocation-privacy-20261230/frame-4-11-game-record-24993.jpg)

![\[9:00] 字幕「169,698」,影片中桥梁候選點的數量](assets/mia-claude-photo-geolocation-privacy-20261230/frame-9-00-bridge-169698-points.jpg)

![\[10:42] 地圖標註「希臘 克里特島」,影片中 Opus 5.6 的照片定位結果](assets/mia-claude-photo-geolocation-privacy-20261230/frame-10-38-crete-location.jpg)

## 數據與查證

判定說明:**已核實** = 我讀過該一手來源全文或其主要段落,且內容相符;**需修正** = 來源與影片說法不符;**未能核實** = 找不到可讀的一手來源,或來源未涵蓋此說法。

| 主張 | 時間標記 | 判定 | 依據 |
|---|---|---|---|
| 把照片交給 AI,AI 能推出拍照地點(以山景、星空、建築等線索) | [0:00]–[0:26] | 已核實(能力層面) | Bellingcat 2026-10-22 實測:52 張未公開照片,多個模型能把至少 10 張放進 1 公里內;見下方延伸第 3 點 |
| 影片示範的「夜景山脊比對」(把山脊輪廓疊上照片,誤差不到 3 像素、星星位置吻合) | [0:59]–[1:33] | 未能核實 | 影片自己的示範,無一手來源重現;只能確認影片畫面有此操作(見附錄截圖) |
| GPT 6.3 Astra 能在 5 局內拿到 24,993 / 25,000 分 | [4:01]–[4:11] | 未能核實 | 找不到該模型的 GeoGuessr 成績一手來源。畫面 [4:11] 的 24,993 紀錄卡上註明的是「畫面:Leo(@synthwavedd)」,並未顯示 Astra 的操作 |
| Claude Opus 5.6 在 7 分 44 秒內自行下載地形資料、寫程式,結果與 GPT 6.3 Astra 相差約 8 公尺 | [1:49]–[2:04] | 未能核實 | 無一手紀錄;Bellingcat 測試的是 Opus 5.5 的代理技能,版本不同,且無 Opus 5.6 的獨立數字 |
| Stanford PIGEON 以六戰全勝擊敗 Rainbolt,Rainbolt 一場都沒贏 | [2:34]–[2:47] | 已核實 | arXiv 2307.05845 摘要:「a series of six matches」,PIGEON「won all six games」;論文首次提交於 2023-07-11,CVPR 2024 收錄 |
| PIGEON 是「斯坦福學生的課堂作業」 | [2:39] | 未能核實 | 只看過搜尋摘要(NPR 提及 CS 330 課程),未讀 NPR 全文;論文摘要本身未提課程 |
| Rainbolt 先前兩次對 AI 都贏 | [2:34]–[2:36] | 未能核實 | 只看到 The Register 的搜尋摘要,未讀全文 |
| 2025 年 AI(O3)用 9 分鐘猜出的動物園位置,座標實為停車場 | [3:27]–[3:57] | 未能核實 | 無一手來源 |
| Bellingcat 52 張未公開照片中,成績最好的模型只有 23 張在 1 公里內 | [10:08]–[10:17] | 未能核實(數字) | Bellingcat 2026-10-22 全文讀取:測試設計為 52 張、「several models placed at least 10 … within one kilometre」,但全文表格未在讀取內容中出現,無法確認 23 這個數字。**注意**:Bellingcat 文中確有 **23.1%、23.7%** 兩個 1 公里內比例,出自 Anthropic 的 6,000 張測試,是另一個測試,可能被混淆 |
| Bellingcat 的 52 張測試中,頂尖的是 Anthropic 的 Opus 與 Fable,以及 Google Gemini 4 Argon | [10:08]–[10:17] | 已核實(定性) | Bellingcat 2026-10-22:「Top performers: Anthropic's Opus and Fable, and Google's Gemini 4 Argon」 |
| Anthropic 稱其模型接近「superhuman」的外景照片定位能力 | (影片未提) | 未能核實 | Anthropic 9 月部落格未找到原文(搜尋未出現原站連結);只有 Bellingcat 轉述。上方 assets.claude.ai 圖表頁面只確認資料集為 6,000 張 YFCC100M 照片與人類基準來自 Haas et al. (2024),**圖表數字在文字層不存在** |
| Anthropic 報告 Mythos 中位誤差 37.0 km / 47.2 km,1 公里內 23.7% / 23.1% | (影片未提) | 未能核實 | 只有 Bellingcat 轉述,未能自原站核對;系統卡 PDF 下載超過 10 MB 上限(見附錄) |
| Anthropic 的位置收集只涉及帳號的粗略位置(IP 推得的城市/地區或國家/地區),不分析照片 | (影片未提) | 已核實 | privacy.claude.com「Does Claude use my location」全文摘要:IP 推得「city/region level」與強制「country/region level」;文中**沒有**提到分析照片內容判定位置 |
| 抹除 GPS 中繼資料後,AI 仍可能從照片內容推出位置,大多數人不知道 | (影片 [14:08]–[14:16] 相關) | 已核實 | Privacy International「Nowhere to Hide」報告頁面:「even when Global Positioning System (GPS) metadata has been removed」 |
| 視覺語言模型(VLM)對社群媒體風格照片的定位準確度約 61%,具有跟蹤與監控風險 | (影片未提) | 已核實 | arXiv 2508.19967 摘要:測試 25 個 VLM;「notably high accuracy (61%) on images resembling social media content」;提到 stalking 與 surveillance 風險 |
| 手機開啟定位拍的原圖含經緯度 | [14:08]–[14:12] | 未能核實 | 本次未讀 EXIF 規格的一手來源。這是常見的相機行為,但此處不採信為已核實 |
| 台灣電線杆小牌子寫坐標、新加坡炒麵攤與美食部落格比對、「只差 15 公尺」等個案 | [3:17]–[3:26]、[11:22]–[13:48] | 未能核實 | 影片個案示範,無一手紀錄 |
| 「後排的觀眾穿同一身衣服」可用來定位 2004 年籃球比賽照片,並找到父子合影 | [14:34]–[15:20] | 未能核實 | 影片個案故事,無一手來源 |

## 延伸：影片提到但沒細講的概念

1. **圖像地理定位(Image geolocation)與人類基準**:PIGEON 論文把 GeoGuessr 資料訓練成模型,並與人類玩家比較。
   - 一手來源:[PIGEON: Predicting Image Geolocations(arXiv 2307.05845)](https://arxiv.org/abs/2307.05845)(**已讀摘要**)。
   - 影片提到的「六戰全勝」就在摘要中;論文還指出其模型在盲測中排名前 0.01%。
2. **VLM 的地理定位與隱私風險**:系統性評測 25 個視覺語言模型,發現在一般街景上表現差,但在社群媒體風格照片上準確度高。
   - 一手來源:[Assessing the Geolocation Capabilities, Limitations and Societal Risks of Generative Vision-Language Models(arXiv 2508.19967)](https://arxiv.org/abs/2508.19967)(**已讀摘要**,未讀全文表格,故不列 Claude 的個別數字)。
3. **獨立實測:OSINT 機構如何看待 LLM 定位**:Bellingcat 用 52 張未公開照片與多家模型比較,並指出 AI 仍需要人工把關。
   - 一手來源:[Can LLMs Supercharge Geolocations? Our Tests Show Big Improvements But Humans Remain Key(Bellingcat, 2026-10-22)](https://www.bellingcat.com/resources/how-tos/2026/10/22/can-llms-supercharge-geolocations-our-tests-show-big-improvements-but-humans-remain-key/)(**已讀全文主要段落**,表格未在讀取內容中)。
   - Bellingcat 的重要結論:模型可以「confidently claim a wrong position」,因此應把 AI 當作助手而不是可以盲目交付的工具。
4. **隱私與中繼資料**:影片說「把位置信息去掉再傳原圖」。一手來源支持「去掉 GPS 不夠」,但沒有提供完整的去識別標準。
   - 一手來源:[Nowhere to Hide? Privacy Risks and Policy Implications of AI Geolocation(Privacy International)](https://privacyinternational.org/report/5736/nowhere-hide-privacy-risks-and-policy-implications-ai-geolocation)(**已讀頁面摘要**,完整報告未讀)。
5. **Anthropic 的位置政策範圍**:官方說明只談帳號位置,不談照片。
   - 一手來源:[Does Claude use my location?(Anthropic 隱私說明)](https://privacy.claude.com/en/articles/11186740-does-claude-use-my-location)(**已讀全文摘要**)。

## 應用案例

- **調查記者與 OSINT 人員**:Bellingcat 把 LLM 當作地理定位的加速器。它們用衛星圖與 OpenStreetMap 工具,把候選位置縮到可以人工核對的範圍,最後仍由人類確認建築、角度與來源。這是 AI 作為助手的正當用法。
- **自己發照片前的自查**:假設你要發一張旅遊照,先看看照片裡有沒有招牌、路牌、車牌、特殊建築或背景山景。影片的「涂掉背景、只留主體」與「人離開再發」建議,正是基於這個風險;但它的效果未被一手來源量化。
- **不應用的場景**:用 AI 去找陌生人或前任住在哪裡、或從別人的合照推出其住址,是把這種能力用於跟蹤與監控。影片自己也把這種做法稱為「缺德」(約 [14:18]),而 arXiv 2508.19967 與 Privacy International 都把這類風險列為重點。

## 附錄：查證紀錄

**截圖(影片畫面,由 `scripts/youtube/transcript_tools.py frames` 擷取,已轉為 JPEG 並壓縮)**

| 時間標記 | 畫面內容 |
|---|---|
| [0:59] | 字幕「先核那張夜景」,右上角顯示影片自帶的座標 45.889644°N 6.779870°E;這是影片的畫面,並非本筆記核實的結果 |
| [1:31] | 字幕「把照片放到 2000 個像素寬」,黃線為山脊輪廓疊圖 |
| [4:11] | 畫面標註「Leo(@synthwavedd)」,新紀錄 24,993 分;與 GPT 6.3 Astra 無直接關聯 |
| [9:00] | 字幕「169,698」,為影片的桥梁候選點數量 |
| [10:42] | 地圖標註「希臘 克里特島」 |

**讀過的一手來源(WebFetch 讀取,非搜尋摘要)**

1. Bellingcat 2026-10-22 全文主要段落(測試設計、評比、Anthropic 數字之轉述、結論)。
2. arXiv 2508.19967 摘要頁。
3. Privacy International「Nowhere to Hide」報告頁面摘要。
4. arXiv 2307.05845 摘要頁(PIGEON)。
5. assets.claude.ai「YFCC100M Photo Geolocation」圖表頁(只讀到文字層,數字在圖表中)。
6. privacy.claude.com「Does Claude use my location」全文摘要(經工具回報的 301 跳轉後讀取)。

**未能核實 / 失敗紀錄**

- **Anthropic 系統卡 PDF**(「Claude Fable 5 & Claude Mythos 5 System Card」):302 跳轉至 assets.claude.com 後回報「maxContentLength size of 10485760 exceeded」(超過 10 MB)。**未重試、未改用其他副本**,因此關於 Mythos 或地理定位的系統卡內容**未能核實**。
- **Anthropic 9 月部落格**:搜尋只找到 Bellingcat 與其他二手報導的轉述,未找到原站文章,因此不作為一手來源。
- **影片說明欄**:未讀取,因此「部分過程是艺术化演绎」的說法只記為影片自述。
- **搜尋摘要而未讀全文**(僅作背景,不作為核實依據):The Register(2023-07-15,PIGEON 與 Rainbolt);NPR(2023-12-19,PIGEON 課程起源);Bellingcat 2025-06-06 文章;arXiv 2502.14412 與 2508.01608(同主題的其他評測)。
- **Bellingcat 表格**:讀取時未出現完整表格,因此「23 張」與各模型的 1 公里內個別數字**未能核實**。

**不確定點**

- 影片中的「Claude Opus 5.6」與 Bellingcat 測試中的 Opus / Fable 版本是否相同,無法確認。
- Bellingcat 的 Anthropic 數字(37.0 km / 47.2 km,23.7% / 23.1%)只來自 Bellingcat 的轉述,無原文可核對。

## 相關筆記

- [[gpt-6-3-astra-release-native-audio-video-gary-why-qq-mia]]:GPT 6.3 Astra 的發布與能力,與影片的 Astra 示範相關。
- [[claude-opus-5-6-cpu-design-5x-vs-gpt-6-3-astra-mia-20261228]]:同一頻道的 Opus 5.6 與 Astra 對照。
- [[four-ai-texas-holdem-deception-test-mia-20261229]]:同一頻道的 AI 行為測試,方法論可對照。
- [[claude-haiku-5-5-cheap-model-computer-use]]:Claude 模型與 computer use 的定位,相關於模型用工具上網查資料的做法。
- [[ai-morning-news-weekly-2026-12-10-to-12-14-juya]]:Anthropic 隱私政策更新(12/10 生效)的整理,與隱私議題相關。

## 來源

- 影片:https://www.youtube.com/watch?v=sHFovCrVLA8(讀取逐字稿與截圖;說明欄未讀)
- Bellingcat(2026-10-22):https://www.bellingcat.com/resources/how-tos/2026/10/22/can-llms-supercharge-geolocations-our-tests-show-big-improvements-but-humans-remain-key/
- arXiv 2508.19967:https://arxiv.org/abs/2508.19967
- Privacy International「Nowhere to Hide」:https://privacyinternational.org/report/5736/nowhere-hide-privacy-risks-and-policy-implications-ai-geolocation
- arXiv 2307.05845(PIGEON):https://arxiv.org/abs/2307.05845
- Anthropic 圖表頁「YFCC100M Photo Geolocation」:https://assets.claude.ai/brand/artifacts/blog/frt/YFCC100M%20Photo%20Geolocation.html?embed=true
- Anthropic 隱私說明「Does Claude use my location?」:https://privacy.claude.com/en/articles/11186740-does-claude-use-my-location
