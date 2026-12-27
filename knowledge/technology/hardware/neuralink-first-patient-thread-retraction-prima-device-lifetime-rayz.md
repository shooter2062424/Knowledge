# 腦機介面兩年多的實況:Neuralink 首位受試者電極線回縮、PRIMA 視網膜晶片,以及「植入物能用多久」(Rayz)

> 影片:[馬斯克首位腦芯片受試者出事了!他求醫生再開一次刀,醫生為什麼不願意?](https://www.youtube.com/watch?v=e7ZW-HYEEOw)|頻道:Rayz調查中|2026-12-23|15:35
> 逐字稿取自 YouTube 字幕(含時間);插圖為影片畫面截圖。未見業配。敘事型影片,情節與對話多為轉述受訪內容。
> 查證讀了 Neuralink 官方進度更新、NEJM PRIMA 論文(PMC 全文)、ClinicalTrials.gov、IEEE Spectrum、Wikipedia。

## 重點整理

- Neuralink 首位受試者 Noland Arbaugh 2024 年 1 月植入,數週後多條電極線回縮;公司**沒換硬體**,改解碼演算法後表現超過回縮前。
- 「85% 滑出」是估計值(影片畫面標為《衛報》估算),**Neuralink 官方沒有公布數字**。
- 盲人側:PRIMA 視網膜下晶片 38 人植入,32 人一年後平均多認 25.5 個字母;代價是 19 人發生 26 件嚴重不良事件。
- 真正沒解的問題:試驗結束後植入物怎麼辦。試驗登記**沒寫**取出、停用或試驗後維護。

```mermaid
flowchart LR
    A["2024/1 植入<br/>64 條線 1024 電極"] --> B["數週後<br/>電極線回縮<br/>游標失靈"]
    B --> C{"再開刀?"}
    C -->|"否:感染與出血風險"| D["改解碼器<br/>讀整群神經元訊號"]
    D --> E["BPS 回升並超過原紀錄"]
    E --> F["試驗期滿後<br/>能否續用:未定"]
```

## 1. 植入與意外([0:16](https://www.youtube.com/watch?v=e7ZW-HYEEOw&t=6s))

- Noland 2016 年在賓州夏令營打工時游泳受傷、頸髓損傷,肩膀以下癱瘓([1:30](https://www.youtube.com/watch?v=e7ZW-HYEEOw&t=80s)–[1:53](https://www.youtube.com/watch?v=e7ZW-HYEEOw&t=103s))。
- 2024 年 1 月底在鳳凰城 Barrow 神經研究所,由 R1 手術機器人把柔性電極線插入運動皮層([0:45](https://www.youtube.com/watch?v=e7ZW-HYEEOw&t=35s))。
- 脊髓受傷切斷的是往下傳的路,運動皮層仍會在「想動右手」時放電,解碼後變成游標移動([3:39](https://www.youtube.com/watch?v=e7ZW-HYEEOw&t=209s)–[3:54](https://www.youtube.com/watch?v=e7ZW-HYEEOw&t=224s))。

![R1 手術機器人與成排的柔性電極線](assets/neuralink-first-patient-thread-retraction-prima-device-lifetime-rayz/r1-robot-threads.jpg)

畫面 0:48;影片引用的示範畫面。

## 2. 電極線回縮與軟體補救([4:15](https://www.youtube.com/watch?v=e7ZW-HYEEOw&t=245s))

- 約一個月後游標越來越不聽使喚,原來是線滑出原位([4:36](https://www.youtube.com/watch?v=e7ZW-HYEEOw&t=266s)–[4:44](https://www.youtube.com/watch?v=e7ZW-HYEEOw&t=274s))。
- Noland 想再開刀,神經外科不願意:二次開顱要再冒感染與出血風險([6:36](https://www.youtube.com/watch?v=e7ZW-HYEEOw&t=386s))。
- 成因之一:團隊估大腦每次搏動移動約 1 mm,他的到 3 mm([6:28](https://www.youtube.com/watch?v=e7ZW-HYEEOw&t=378s),**Noland 轉述,未能核實**)。
- 補救:解碼器改成對**整群神經元**的訊號更敏感,不只抓單一神經元尖峰([7:10](https://www.youtube.com/watch?v=e7ZW-HYEEOw&t=420s))。

官方 2024-05-08 更新的說法:「modified the recording algorithm to be more sensitive to neural population signals」,並改進翻譯成游標動作的方法與介面。第一次使用的紀錄 4.6 BPS(每秒位元,量游標操作速度與準確度),回縮期間掉到約 2,改版後到約 8.0;同文稱用滑鼠的 Neuralink 工程師約 10。
後續做法:之後的手術減少術中大腦移動、縮小晶片與腦表面間隙([7:53](https://www.youtube.com/watch?v=e7ZW-HYEEOw&t=463s)),影片稱第二位受試者未見回縮。

![植入物與電極線樣件,畫面標示約 85% 回縮](assets/neuralink-first-patient-thread-retraction-prima-device-lifetime-rayz/retracted-threads.jpg)

畫面 4:44;左上角寫明 85% 是《衛報》估算,不是 Neuralink 公布的數字。

## 3. 從游標到語言([8:29](https://www.youtube.com/watch?v=e7ZW-HYEEOw&t=499s))

- 漸凍症患者用腦控剪片、以舊錄音克隆的聲音配音([8:41](https://www.youtube.com/watch?v=e7ZW-HYEEOw&t=511s),未能核實)。
- VOICE 試驗:晶片放在控制發聲的語言運動區,解碼「想說話」的運動訊號,再合成本人聲音([9:12](https://www.youtube.com/watch?v=e7ZW-HYEEOw&t=542s)–[9:58](https://www.youtube.com/watch?v=e7ZW-HYEEOw&t=588s))。這是解碼**試圖說話的動作指令**,不是讀任意念頭。
- 「最高每分鐘 75 字」([10:34](https://www.youtube.com/watch?v=e7ZW-HYEEOw&t=624s)):媒體轉述 Neuralink 10/28 貼文(第一週、詞錯率 5.8%、12.5 萬詞表),**受試者未具名、無同儕審查資料**。

## 4. PRIMA:另一條路,給盲人([10:40](https://www.youtube.com/watch?v=e7ZW-HYEEOw&t=630s))

- 對象:地圖狀萎縮(晚期乾性黃斑病變)。晶片 2×2 mm、厚 30 μm、378 個光伏像素,放在視網膜下;眼鏡上的鏡頭用近紅外雷射投影,晶片照光自供電,不需穿出眼球的電線([10:56](https://www.youtube.com/watch?v=e7ZW-HYEEOw&t=646s)–[11:17](https://www.youtube.com/watch?v=e7ZW-HYEEOw&t=667s))。
- 結果([11:37](https://www.youtube.com/watch?v=e7ZW-HYEEOw&t=687s)):38 人植入、32 人完成 12 個月;自選戴不戴眼鏡時平均 +25.5 個字母(logMAR 0.51),戴眼鏡固定條件為 +24.5。
- 安全性([11:49](https://www.youtube.com/watch?v=e7ZW-HYEEOw&t=699s)):19 人共 26 件嚴重不良事件,21 件在前 2 個月,其中 20 件兩個月內緩解。
- 限制:恢復的是一小塊黑白畫面,要訓練才會看。試驗是單組、與自身基線比較,沒有對照組。
- 影片說這是 Neuralink 共同創辦人 Max Hodak 的 Science Corp 成果([10:43](https://www.youtube.com/watch?v=e7ZW-HYEEOw&t=633s))。**需補充**:PRIMA 原本是法國 Pixium Vision 開發、奠基於史丹佛 Daniel Palanker 的研究;Science 2024 年 4 月在 Pixium 清算時收購其資產。

![PRIMA 晶片與鑰匙的大小對照](assets/neuralink-first-patient-thread-retraction-prima-device-lifetime-rayz/prima-chip-size.jpg)

畫面 11:00。

![原廠示範:左為鏡頭畫面,右為處理後投進眼內的黑白影像](assets/neuralink-first-patient-thread-retraction-prima-device-lifetime-rayz/prima-output.jpg)

畫面 11:52;可看出恢復的是一小塊高對比黑白影像,不是一般視力。

## 5. 植入物能用多久([13:32](https://www.youtube.com/watch?v=e7ZW-HYEEOw&t=802s))

- Noland 2026-11-28 自己算:五年研究還剩 26 個月,到 2029 年 1 月([13:39](https://www.youtube.com/watch?v=e7ZW-HYEEOw&t=809s))。
- 他說團隊無法保證任何事:若事先答應升級,這個承諾本身就可能變成誘使他繼續參與的條件([14:17](https://www.youtube.com/watch?v=e7ZW-HYEEOw&t=847s))。這是研究倫理上的「不當誘因」考量。
- 登記資料(NCT06429735,PRIME):次要指標追蹤到植入後 72 個月,預計 2031-01 完成;**沒有任何取出、停用、試驗後使用的條款**。
- 前車之鑑:Second Sight 的視網膜植入物公司停產後,全球 350 多名使用者失去支援。

影片另稱有使用者最後開刀取出([14:54](https://www.youtube.com/watch?v=e7ZW-HYEEOw&t=884s))。**需修正/未能核實**:IEEE Spectrum 那篇提到的 Argus II 使用者考慮過但沒有取出;文中唯一取出的案例是另一個腦皮層裝置 Orion 試驗,原因是要做 MRI。

## 應用案例

- **評估任何植入式或訂閱式醫療裝置**:簽同意書前問四件事:廠商停業誰維護、試驗結束能否續用、取出手術誰付、資料與軟體更新由誰管。
- **軟硬體系統設計**:硬體不可回收時,把可調整性放在軟體。這次靠解碼器更新救回,前提是裝置能遠端改演算法。
- **讀 BCI 新聞**:分清「公司公告」「患者自述」「同儕審查」。本篇只有 PRIMA 有同儕審查的數據。
- **看試驗成效**:「平均多認 25.5 個字母」要和「19/38 人發生嚴重不良事件」一起看。

## 附錄:查證紀錄

| 影片說法 | 結果 | 依據 |
|---|---|---|
| 64 條線、1,024 電極 | ✅ | Wikipedia(二手) |
| 回縮後改解碼器,超過原紀錄 | ✅ | Neuralink 2024-05-08 更新 |
| 85% 滑出 | ⚠️ 估計值 | 影片畫面 4:44 標《衛報》估算;官方只說「a number of threads」 |
| PRIMA 38/32 人、25.5 字母、19 人 26 件、21 件與 20 件 | ✅ | [PMC7618305](https://pmc.ncbi.nlm.nih.gov/articles/PMC7618305/) |
| 整個研究約六年 | ✅ | 登記追蹤至 72 個月 |
| 植入逾 30 人、FDA 批准首個關鍵試驗(2026-11) | ⚠️ 部分核實 | 媒體轉述公司公告([MassDevice](https://www.massdevice.com/neuralink-receives-fda-go-ahead-for-pivotal-brain-implant-trial/),只看搜尋摘要) |
| 中位數約 50 字/分、Noland 4.0 績點、《衛報》《生活》引述、第三位受試者細節 | ❓ 未能核實 | 沒有讀到一手來源 |
| 有使用者取出 Second Sight 視網膜植入物 | ⚠️ 需修正 | 見第 5 節 |

## 相關筆記

- [[openai-perplexity-intelligence-ruler-stop-line-mia]]:提到腦機介面的另一篇
- [[ai-insiders-doomsday-prep-blackout-coordination-mia]]:依賴科技系統失效時的備案思維
- [[claude-text-watermark-remover-repo-check-yaha]]:讀宣稱要回到原始來源的查核做法

## 來源

- 影片:[https://www.youtube.com/watch?v=e7ZW-HYEEOw](https://www.youtube.com/watch?v=e7ZW-HYEEOw)(Rayz調查中,2026-12-23,YouTube 字幕)
- [Neuralink:PRIME Study Progress Update(2024-05-08)](https://neuralink.com/blog/prime-study-progress-update-user-experience/)
- [NEJM PRIMA 論文(PMC 全文)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7618305/)
- [ClinicalTrials.gov NCT06429735](https://clinicaltrials.gov/study/NCT06429735)
- [IEEE Spectrum:Their Bionic Eyes Are Now Obsolete](https://spectrum.ieee.org/bionic-eye-obsolete)
- [Wikipedia:Noland Arbaugh](https://en.wikipedia.org/wiki/Noland_Arbaugh)
- [Science Corporation 收購 PRIMA 公告(2024-04-25)](https://www.businesswire.com/news/home/20240425683676/en/)(只看搜尋摘要)
- [TeslaNorth:75 字/分轉述](https://teslanorth.com/2026/10/28/neuralink-als-patient-75-words-minute-week-one/)(只看搜尋摘要)
