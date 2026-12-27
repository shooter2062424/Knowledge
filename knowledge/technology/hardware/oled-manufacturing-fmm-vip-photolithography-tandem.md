# OLED 螢幕怎麼造:蒸鍍、精細金屬遮罩(FMM)、維信諾 ViP 光刻與雙層 Tandem

> 頻道:Redknot-乔红|[用最好的动画为你讲解--OLED是如何制造的](https://www.youtube.com/watch?v=IBC2sW6FP9I)|2026-11-24|15:35
> ⚠️ **業配/廠商合作(推定)**:影片後半以單一公司(維信諾 Visionox)的 ViP 技術與搭載它的榮耀手錶 6 Pro 為主,結尾再次稱讚該公司,明顯屬合作內容;但說明欄與逐字稿**沒有明示**贊助字樣。優劣比較是從支持 ViP 的角度敘述的。
> 逐字稿以 Whisper 轉錄,非官方字幕;同音字已依半導體常識校正。本片畫面無法下載(影片串流回 403),**未做截圖校對**。

---

## 重點整理

1. OLED 的核心是「電子與電洞在有機材料中復合發光」;實際元件是五層:電洞注入(HIL)、電洞傳輸(HTL)、發光層(EML)、電子傳輸(ETL)、電子注入(EIL)。
2. 主流量產用**精細金屬遮罩(FMM)**:紅、綠、藍發光層各換一張穿孔金屬網蒸鍍。瓶頸在金屬網本身,以及整面共用層造成的**像素間橫向漏電**。
3. **ViP(Visionox intelligent Pixelization)** 用光刻取代金屬網:先做上寬下窄的金屬隔離柱,整面蒸鍍一種顏色,覆蓋無機保護膜,再光刻、乾式蝕刻掉不要的部分,紅綠藍各做一輪。
4. **Tandem(雙層)OLED** 靠電荷產生層(CGL)把兩組發光單元串聯,同電流下亮度約加倍;代價是驅動電壓也升高(影片沒提)。
5. 影片主張:FMM 做雙層要對位 6 次,ViP 不論幾層都只要光刻對位 3 次。

---

## 1. 發光原理:從矽到有機材料([0:24](https://youtu.be/IBC2sW6FP9I?t=14))

- 矽最外層 4 個電子,純單晶矽幾乎不導電;摻**磷**(5 個外層電子)多出自由電子,摻**硼**(3 個)形成電洞([1:01](https://youtu.be/IBC2sW6FP9I?t=51))。
- 兩者接在一起,高能量的自由電子落入電洞並釋放能量。矽多以熱放出;**氮化鎵**等材料以光放出,這就是 LED([2:31](https://youtu.be/IBC2sW6FP9I?t=141))。
- OLED 改用有機材料,一側富電子、一側富電洞,原理相同([2:58](https://youtu.be/IBC2sW6FP9I?t=168))。
- 靠近電極處要重摻雜:耗盡層變窄後,**量子穿隧**讓載子順利通過,降低注入電壓([3:49](https://youtu.be/IBC2sW6FP9I?t=219))。[[ssd-nand-flash-floating-gate-engineering|浮閘]]寫入資料用的也是穿隧。

```mermaid
flowchart TB
    C["陰極(銀鎂合金,半透明,整面共用)"] --> EIL["EIL 電子注入層"]
    EIL --> ETL["ETL 電子傳輸層"]
    ETL --> EML["EML 發光層(摻染料分子決定紅/綠/藍)"]
    EML --> HTL["HTL 電洞傳輸層"]
    HTL --> HIL["HIL 電洞注入層"]
    HIL --> A["陽極(每像素獨立)"]
    A --> TFT["TFT 薄膜電晶體背板(玻璃上)"]
```

## 2. 主流製程:蒸鍍 + FMM([5:06](https://youtu.be/IBC2sW6FP9I?t=296))

1. 玻璃上做 TFT 電路,覆蓋絕緣層,露出陽極。
2. 真空腔底部加熱有機粉末,面板倒扣在上方,材料凝結成膜(蒸鍍)。
3. HIL、HTL 整面蒸鍍;紅、綠、藍發光層各用一張 **FMM** 對位蒸鍍;ETL、EIL、陰極再整面蒸鍍([7:14](https://youtu.be/IBC2sW6FP9I?t=424))。

**問題**:四個共用層讓相鄰像素可能橫向串電,像素越密越嚴重([7:43](https://youtu.be/IBC2sW6FP9I?t=453));金屬網受重力下垂,限制精度與尺寸([8:19](https://youtu.be/IBC2sW6FP9I?t=489))。

## 3. ViP:用光刻取代金屬網([8:09](https://youtu.be/IBC2sW6FP9I?t=479))

```mermaid
flowchart LR
    S1["做上寬下窄的<br/>金屬隔離柱"] --> S2["整面蒸鍍紅色五層<br/>(柱側面在陰影中)"]
    S2 --> S3["傾斜蒸鍍陰極<br/>讓陰極接上柱側面"]
    S3 --> S4["鍍無機保護膜"]
    S4 --> S5["上光刻膠、曝光、顯影"]
    S5 --> S6["乾式蝕刻:先保護膜<br/>再有機層與光刻膠"]
    S6 --> S7["同法做綠、藍"]
```

關鍵是**無機保護膜**:有機發光材料怕水、氧、溶劑,先封起來才禁得起光刻膠與顯影液([9:23](https://youtu.be/IBC2sW6FP9I?t=553))。蝕刻分兩種離子,一種只吃保護膜,一種只吃有機物([10:20](https://youtu.be/IBC2sW6FP9I?t=610))。已完成的紅色像素有自己的保護膜,做綠色時不受傷([11:28](https://youtu.be/IBC2sW6FP9I?t=678))。最後每個像素連共用層都是獨立的([11:44](https://youtu.be/IBC2sW6FP9I?t=694))。

### 一手論文怎麼說(維信諾 SID 2025 邀請論文,廠商自家研究)

| 主張 | 論文內容 |
|---|---|
| 隔離柱的角色 | 兼作**輔助陰極**,把陰極切成子像素等級,降低大面積面板的電壓降(IR drop) |
| 漏電 | FMM 單層樣品低灰階亮度掉到紅 74%、綠 78%、藍 98%;ViP 單層為 98%、104%、100% |
| 開口率 | 穿戴產品同時做 FMM 與 ViP 兩版,ViP 開口率約 2 倍,壽命明顯較長 |
| FMM 的極限 | 量產 FMM 一般低於 600 ppi(電鑄、雷射加工可到約 800,仍需改善) |

論文是廠商自述,非第三方實測;它寫「即將量產」,發表時尚未量產。

## 4. 雙層 Tandem OLED([12:19](https://youtu.be/IBC2sW6FP9I?t=729))

- 想更亮可以加大電流,但會傷壽命;把兩組發光單元疊起來,同電流亮度可加倍([12:37](https://youtu.be/IBC2sW6FP9I?t=747))。
- 直接疊會在 EIL/HIL 交界形成反向的耗盡層。中間加 **CGL(電荷產生層)**:重摻的 p 型與 n 型材料,耗盡層極薄,電子可穿隧([13:27](https://youtu.be/IBC2sW6FP9I?t=797))。
- **補充**:一篇 Tandem 白光 OLED 綜述指出,N 個發光單元在相近電流密度下可得 N 倍亮度,壽命可提升 N 倍級,但**驅動電壓通常也約 N 倍**,功耗不會因此免費下降。

FMM 做雙層:CGL、HIL、HTL 整面蒸鍍,RGB 發光層兩層各對位 3 次,共 6 次;ViP 則把一種顏色的雙層一次整面鍍完,只光刻一次,三色共 3 次([14:00](https://youtu.be/IBC2sW6FP9I?t=830))。

影片舉的量產例:**榮耀手錶 6 Pro**,局部峰值 5500 尼特、全局 4500 尼特([12:01](https://youtu.be/IBC2sW6FP9I?t=711))。

---

## 5. 追加:參訪維信諾第 8.6 代全 ViP 新產線(2026-12-26)

影片:[【探厂Vlog】去了一趟维信诺,看看中国OLED新工厂长什么样?](https://www.youtube.com/watch?v=d65hUNNm7s8)(Redknot-乔红,2026-12-26,3:32;官方字幕)。
> ⚠️ 作者自述**受維信諾邀請**參加點亮儀式([0:02](https://www.youtube.com/watch?v=d65hUNNm7s8&t=0s));是否付費合作,說明欄與影片都沒有說明。

- **「點亮儀式」的意思**:工廠做出首批樣品並點亮,代表製程串通、從建設期轉入生產期;之後還要爬良率才能交付([0:13](https://www.youtube.com/watch?v=d65hUNNm7s8&t=3s)–[0:38](https://www.youtube.com/watch?v=d65hUNNm7s8&t=28s))。點亮不等於量產。
- 舊廠是 ViP 與金屬網製程並存,新廠**全部是 ViP 光刻**([1:46](https://www.youtube.com/watch?v=d65hUNNm7s8&t=96s));預計 2027 年量產出貨,機械革命表示 2027 年推出搭載 ViP 屏的筆電([3:04](https://www.youtube.com/watch?v=d65hUNNm7s8&t=174s))。
- **展廳裡兩種「模板」長相不同**([2:04](https://www.youtube.com/watch?v=d65hUNNm7s8&t=114s)–[2:48](https://www.youtube.com/watch?v=d65hUNNm7s8&t=158s)):FMM 金屬網霧面,網眼小到肉眼看不清;ViP 的光刻掩膜板光滑如鏡,但燈光下有明顯彩色衍射紋,代表表面有肉眼分辨不出的週期微結構(週期結構像光柵,把白光分成彩色)。

![展廳中的 FMM 精細金屬遮罩](assets/oled-manufacturing-fmm-vip-photolithography-tandem/visionox-fmm-metal-mask.jpg)

![ViP 光刻掩膜板在射燈下的衍射光斑](assets/oled-manufacturing-fmm-vip-photolithography-tandem/visionox-vip-photomask-diffraction.jpg)

**補充查證(媒體轉述的公司資訊,非公告原文)**:點亮日期 2026-12-20,合肥新站高新區,總投資 550 億元,設計月產能 3.2 萬片 2290 × 2620 mm 玻璃基板,2027 年量產;公司宣稱開口率可由 29% 提升到 69%、理論像素密度 1700 ppi 以上、配合 Tandem 可達 6 倍壽命或 4 倍亮度(中國科學報,經北京國際科創中心網站轉載)。**產能是設計值,性能是廠商自述,良率與成本仍沒有公開數據。**

**應用**:看到「某新面板廠點亮」的新聞,把時間線拆成四段:點亮、良率爬坡、客戶交付、終端上市。本案只到第一段,2027 年的筆電能否如期上市要看後三段。

---

## 應用案例

1. **看懂手機/手錶規格表**:「峰值 5500 尼特」是局部值,戶外整屏顯示看的是全局亮度(這款為 4500)。比較不同品牌時要比同一種定義。
2. **理解 Tandem 筆電與平板的賣點**:[[macbook-pro-proled-m5-max-agent-laptop-local-ai-luv-letter|MacBook Pro PROLED]] 這類 Tandem OLED,亮度與壽命的好處來自「分攤電流」,不是材料突然變強。
3. **拆解廠商技術影片**:先找出影片拿誰當對照組。本片的對照是 FMM,沒有提 ViP 的代價(多輪光刻與蝕刻、良率爬坡、量產成本);要判斷值不值得,需要良率與成本數據,影片與上述論文都沒給。
4. **選顯示技術時的取捨**:近眼顯示要超高 ppi,OLED 可走 ViP 類光刻路線;要超高亮度則常見 Micro-LED,例如 [[ar-waveguide-nanoimprint-vs-duv-lithography|AR 眼鏡的光引擎]]。

---

## 附錄:查證紀錄

| 主張 | 結果 |
|---|---|
| ViP 不用金屬遮罩,改用光刻定義子像素 | **已核實**(SID 2025 論文) |
| 隔離柱切斷共用層、消除橫向漏電 | **已核實**(同上,論文數據為廠商自測) |
| Tandem 同電流亮度加倍、壽命不縮短 | **已核實原理**(綜述);影片漏了電壓升高 |
| 榮耀手錶 6 Pro 用維信諾 ViP+Tandem,5500/4500 尼特 | **已核實媒體轉述的官方數字**(LEDinside,2026-09-29);無第三方實測 |
| 「無機 LED 很難用於螢幕」([2:47](https://youtu.be/IBC2sW6FP9I?t=157)) | **需修正**:說法過強。Micro-LED 就是無機 LED 做的顯示器,只是大面積巨量轉移困難;同頻道下一支影片的 AR 光引擎即用 Micro-LED |
| ViP 不論幾層都只要對位 3 次 | 邏輯上成立;三層以上的量產結果**未能核實** |
| 無機保護膜與兩段蝕刻的細節 | **未能核實**(論文未詳述) |
| 新廠全 ViP、2027 年量產、550 億元、月產能 3.2 萬片 | **已核實媒體轉述**(中國科學報、證券日報);未讀公司公告 |
| 開口率 29% 到 69%、1700 ppi、6 倍壽命或 4 倍亮度 | **未能核實**(廠商宣稱,無第三方實測) |

## 相關筆記

- [[macbook-pro-proled-m5-max-agent-laptop-local-ai-luv-letter]]:Tandem OLED 進到筆電的實例
- [[ar-waveguide-nanoimprint-vs-duv-lithography]]:同頻道,另一個把光刻搬出晶圓廠的案例
- [[lithography-euv-light-source-and-asml-light-control]]:光刻本身的原理
- [[ssd-nand-flash-floating-gate-engineering]]:量子穿隧的另一個應用
- [[magnetic-switch-keyboard-hall-effect-principle]]:同頻道的硬體原理拆解

## 來源

- 影片:<https://www.youtube.com/watch?v=IBC2sW6FP9I>
- 影片(參訪新廠):<https://www.youtube.com/watch?v=d65hUNNm7s8>
- [北京國際科創中心:全球首條無 FMM(ViP)第 8.6 代 AMOLED 產線點亮(中國科學報)](https://www.ncsti.gov.cn/kjdt/kjrd/202612/t20261221_270418.html)
- [同花順轉載證券日報:維信諾第 8.6 代 AMOLED 生產線在合肥點亮](https://news.10jqka.com.cn/20261220/c683068547.shtml)
- [C.C. Lee 等,Technical and Industrialization Progress on ViP OLED Display Technology,SID 2025 Digest 27-3](https://sid.org/Portals/sid/Files/SID-Digest/docs/27-3.pdf)
- [Tandem 白光 OLED 綜述(PMC6337303,讀了前段)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6337303)
- [LEDinside:首發 ViP+Tandem,維信諾供屏榮耀智能手錶 6 Pro](https://m.ledinside.cn/news/20260929-62700.html)
