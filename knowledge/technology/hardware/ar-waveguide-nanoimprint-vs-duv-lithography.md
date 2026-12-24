# AR 眼鏡鏡片怎麼造:繞射光波導、奈米壓印 vs DUV 光刻

> 頻道:Redknot-乔红|[拿光刻机做眼镜，是大材小用吗？](https://www.youtube.com/watch?v=blIeGYtV8JQ)|2026-12-17|10:19
> ⚠️ **業配/廠商合作(推定)**:全片以雷鳥創新(RayNeo)iO+ 眼鏡為主角,含規格宣傳與「2027 年春季發售」預告;畫面與說明欄**沒有明示**贊助字樣。規格數字都是廠商自家宣稱,未見第三方實測。
> 第 6 節另整合同頻道 2025-12-26 的〈[AR眼镜的使命](https://www.youtube.com/watch?v=onZ-Rhr86xA)〉(光學原理),該節有獨立的業配註記。
> 逐字稿以 Whisper 轉錄,非官方字幕;產品名、材料與數字已對照影片燒錄字幕截圖校正(如「雷鳥 iO+」「二氧化鈦」「藍湖光波導 DUV」)。

---

## 重點整理

1. AR 鏡片用**繞射光柵**把鏡腿裡光引擎的畫面耦入玻璃,靠全反射傳到眼前再耦出。光柵同時干擾正常視線,所以**透光率與色差**是體驗關鍵。
2. 傳統量產是**奈米壓印**(蓋章):便宜、快,但接觸式,有氣泡、灰塵、脫模拉傷與軟模磨損。
3. 雷鳥改用晶圓廠式的 **DUV 光刻 + 乾式蝕刻**,光柵材料用高折射率**二氧化鈦**,再鍍**減反膜**補回反射損失。
4. 光引擎用三片紅綠藍 **Micro-LED** 經合色稜鏡合成,體積 0.15 立方公分。

---

## 1. 原理:讓光轉彎([0:43](https://youtu.be/blIeGYtV8JQ?t=33))

週期性鋸齒結構讓光分成零級、一級等繞射光;改變週期就能控制一級光的角度([1:02](https://youtu.be/blIeGYtV8JQ?t=52))。

```mermaid
flowchart LR
    E["鏡腿中的光引擎"] --> IN["耦入光柵"]
    IN --> W["玻璃內全反射傳播<br/>(光波導)"]
    W --> T["轉折光柵"]
    T --> OUT["耦出光柵"]
    OUT --> EYE["人眼"]
```

## 2. 奈米壓印:蓋章([2:15](https://youtu.be/blIeGYtV8JQ?t=125))

1. 電子束曝光 + 乾式蝕刻做出矽**母模**(最精,但慢又貴)。
2. 母模翻出一批柔性**軟模(子版)**。
3. 玻璃塗壓印膠,軟模壓上,**UV 固化**後脫模,固化的膠本身就是光柵。

缺點:每片都要物理接觸;軟模越用越磨損,一致性下降,報廢後再從母模翻新([3:09](https://youtu.be/blIeGYtV8JQ?t=179))。

## 3. DUV 光刻:非接觸([3:38](https://youtu.be/blIeGYtV8JQ?t=208))

1. 玻璃鍍**二氧化鈦**薄膜(影片:折射率 2.4)。畫面列出對照:光學玻璃 1.5–1.8、光學樹脂 1.5–1.9、高折射率玻璃 1.8–2.0([4:14](https://youtu.be/blIeGYtV8JQ?t=244))。
2. 旋塗光刻膠、烘乾。
3. DUV 曝光機把光罩圖案投影上去,顯影洗掉曝光區([4:55](https://youtu.be/blIeGYtV8JQ?t=285))。
4. 電漿離子沿電場方向轟擊,在二氧化鈦上蝕出側壁筆直的溝槽,去膠([5:09](https://youtu.be/blIeGYtV8JQ?t=299))。

| | 奈米壓印 | DUV 光刻 + 蝕刻 |
|---|---|---|
| 接觸 | 接觸 | 非接觸 |
| 成本/速度 | 低成本、快 | 影片未給數字(設備與步驟明顯較多) |
| 主要缺陷來源 | 氣泡、灰塵、拉傷、軟模磨損 | 曝光與蝕刻製程控制 |
| 光柵材料 | 壓印膠 | 蝕刻二氧化鈦薄膜 |

光刻原理見 [[lithography-euv-light-source-and-asml-light-control|光刻機原理]]。

## 4. 高折射率的代價與四分之一波長減反膜([5:44](https://youtu.be/blIeGYtV8JQ?t=334))

折射率高 → 光柵可以做淺、設計空間大;但界面反射也變大。垂直入射反射率 R = ((n1−n2)/(n1+n2))²:

| 界面 | 計算 | 反射率 |
|---|---|---|
| 空氣 → 玻璃 1.5 | (0.5/2.5)² | 4.0% |
| 空氣 → 二氧化鈦 2.4 | (1.4/3.4)² | 17.0% |

在光柵表面鍍一層折射率介於兩者之間的膜,厚度取**四分之一波長**,兩道反射光反相抵消([6:28](https://youtu.be/blIeGYtV8JQ?t=378))。
這裡的波長指膜內波長,實際厚度 = λ/(4n)。理想膜材折射率是 √(1.0×2.4) ≈ 1.55;若用 SiO₂(1.46),單一波長下反射率可從 17% 降到約 0.4%(本筆記自行計算,平面薄膜近似,未考慮光柵結構與寬波段)。

影片說這與 EUV 光刻機的**布拉格反射鏡**原理相同([7:09](https://youtu.be/blIeGYtV8JQ?t=419)):都是薄膜干涉,只是減反膜讓反射光相消,EUV 反射鏡讓它相長。

## 5. 規格與光引擎([7:23](https://youtu.be/blIeGYtV8JQ?t=433))

| 項目 | 廠商數字 |
|---|---|
| 非光柵區 / 光柵區透光率 | 99% / 94% |
| 兩區色差 ΔE | 約 2 |
| Micro-LED 峰值出光亮度 | 700 萬尼特 |
| 峰值入眼亮度(影片未提,媒體報導) | 2200 尼特 |
| 光引擎體積 | 0.15 立方公分(上一代 0.36) |
| 整機重量(影片未提) | 約 45 g |

**700 萬與 2200 尼特差三千多倍**:前者是光源端,後者是真正進到眼睛的亮度,中間的損失主要在波導;看 AR 規格要認明是哪一種。

非光柵區 99% 透光高於裸玻璃(兩面各反射 4%,僅約 92%),代表整片鏡片另有減反處理(本筆記推論)。

**L 型折光**:光須垂直射入耦入光柵,舊方案把光引擎垂直鏡片擺放,鏡腿會凸一塊;新版光引擎橫放,前面加稜鏡轉 90 度,得以藏進鏡腿([9:01](https://youtu.be/blIeGYtV8JQ?t=531))。

---

## 6. 光學原理補完:從 Birdbath 到繞射光波導

> 來源影片:Redknot-乔红〈[在方寸间驯化光--AR眼镜的使命](https://www.youtube.com/watch?v=onZ-Rhr86xA)〉(2025-12-26,20:07;以下時間點皆屬此片)。
> ⚠️ **業配性質(推定)**:以雷鳥 Air 4 Pro 與 X3 Pro 為例,片尾建議考慮雷鳥([19:56](https://youtu.be/onZ-Rhr86xA?t=1186));未見明示贊助字樣。逐字稿為 Whisper 轉錄,「L4 Pro / S Pro」校正為 Air 4 Pro。

### 6.1 為什麼螢幕前要放透鏡([0:36](https://youtu.be/onZ-Rhr86xA?t=26))

螢幕放在眼前幾公分,眼睛無法對焦。把螢幕放在凸透鏡焦距內,會得到一個**放大、正立、被推遠的虛像**([1:11](https://youtu.be/onZ-Rhr86xA?t=61))。只做到這步、外界被擋住是 VR;讓螢幕畫面和外界光同時進眼就是 AR。

### 6.2 Birdbath:便宜直覺,但浪費光([2:27](https://youtu.be/onZ-Rhr86xA?t=137))

螢幕在眼睛上方,光向下經 45 度半反半透平面鏡,打到半反半透球面鏡,折回再穿過平面鏡入眼。

```mermaid
flowchart LR
    S["螢幕"] --> B["45 度半反半透鏡<br/>反射一部分"]
    B --> C["半反半透球面鏡<br/>反射並放大"]
    C --> B2["再穿過平面鏡"]
    B2 --> E["人眼"]
    W["外界光"] --> C
```

本筆記試算:若三次分光各為 50%,螢幕光只剩 0.5 × 0.5 × 0.5 = **12.5%** 入眼,所以需要很亮的面板([4:00](https://youtu.be/onZ-Rhr86xA?t=230))。Air 4 Pro 用雙層 micro-OLED,峰值 1200 nits、支援 HDR10。影片另說兩塊面板各有同步晶片做色彩一致([4:44](https://youtu.be/onZ-Rhr86xA?t=274))。

### 6.3 全反射:把螢幕藏到鏡腿([5:30](https://youtu.be/onZ-Rhr86xA?t=320))

光在玻璃內射向空氣,入射角超過臨界角就全部反射回去,於是能沿鏡片傳到眼前再引出來。臨界角 = arcsin(1/n)(本筆記試算):n=1.5 約 41.8 度,n=2.0 約 30 度。折射率越高,能被困住的角度範圍越大。

### 6.4 不可能三角:FOV、eyebox、鏡片尺寸([7:10](https://youtu.be/onZ-Rhr86xA?t=420))

- **FOV**:虛像張開的視角。加大螢幕或縮短焦距可以變大。
- **eyebox(眼盒)**:眼睛在這個區域內才看得到完整畫面;瞳孔有寬度,所以是圓台而非圓錐([9:36](https://youtu.be/onZ-Rhr86xA?t=566))。
- 眼睛離鏡片遠,容錯與戴近視鏡片的空間變大,但 FOV 被鏡片邊緣裁掉;兩者都要大,就得把鏡片做大([10:41](https://youtu.be/onZ-Rhr86xA?t=631))。

### 6.5 擴瞳:多開幾個出口([11:25](https://youtu.be/onZ-Rhr86xA?t=675))

突破方法是讓同一影像在多個位置射出,每個出口的 eyebox 小,拼起來就大。

- **幾何陣列光波導**:鏡片內排一串半反半透鏡,每片反射一部分。一組只能擴一個方向(一維),再加一組斜置陣列才能二維擴瞳([12:35](https://youtu.be/onZ-Rhr86xA?t=745))。難在切割、鍍膜(每片反射率不同才能亮度均勻)與膠合。
- **繞射(衍射)光波導**:用光柵代替鏡子。

![二維擴瞳示意:光先沿一個方向分束,再沿另一方向分束](assets/ar-waveguide-nanoimprint-vs-duv-lithography/2d-pupil-expansion.jpg)

*圖:影片畫面([12:54](https://youtu.be/onZ-Rhr86xA?t=764))。*

| | 幾何陣列 | 繞射光柵 |
|---|---|---|
| 出光元件 | 部分反射鏡陣列 | 耦入、轉折、耦出光柵 |
| 彩色 | 不色散 | RGB 繞射角不同,易錯位與彩虹紋 |
| 製程 | 切割、鍍膜、膠合 | 奈米壓印或光刻蝕刻(見前面各節) |

### 6.6 繞射與色散([14:00](https://youtu.be/onZ-Rhr86xA?t=830))

影片用狹縫和每毫米 600 線的光柵示範:雷射打過去出現零級、一級、二級共五個光點([15:11](https://youtu.be/onZ-Rhr86xA?t=901))。用光柵方程 d·sinθ = mλ 試算(d 約 1.667 µm,紅光 650 nm):一級約 23 度、二級約 51 度,三級不存在,正好五點。波長越長角度越大,所以白光被拆色;很多繞射光波導眼鏡乾脆只做綠色([17:39](https://youtu.be/onZ-Rhr86xA?t=1049))。

X3 Pro 的解法(影片說法,[18:19](https://youtu.be/onZ-Rhr86xA?t=1089)):紅綠藍三片單色 Micro-LED 加合色稜鏡,光引擎 0.36 cm³;2.0 高折射率鏡片配合光柵設計讓三色在同一位置入眼;亮度為面板端 200 萬 nits、入眼峰值 6000、平均約 3500 nits([19:18](https://youtu.be/onZ-Rhr86xA?t=1148))。第 5 節的 iO+ 是它的下一代光學(光引擎 0.15 cm³)。

---

## 應用案例

1. **挑 AR 眼鏡**:問四件事:入眼亮度(不是光源亮度)、光柵區透光率、色差、重量。再看是否有第三方實測;iO+ 要到 2027 年春季才正式發售。
2. **評估製程路線**:原型或小量可用奈米壓印;若缺陷率與批次一致性是瓶頸,才值得評估光刻。決策需要良率與單片成本,本片沒有提供。
3. **同一個反射公式用在別處**:相機鏡頭鍍膜、太陽能電池減反層、螢幕抗反射,都是「中間折射率 + 四分之一波長」。
4. **看清「跨界製程」的行銷話術**:DUV 用在幾百奈米等級的光柵,不代表需要最先進的晶圓機台;與 [[oled-manufacturing-fmm-vip-photolithography-tandem|OLED 的 ViP 光刻]]一樣,是借半導體工具解決接觸式或遮罩式製程的精度限制。
5. **依用途選光學架構**:躺著看影片、接遊戲機,選 Birdbath 類的大畫面眼鏡;要戴上街看導航與訊息,選光波導,並接受較小的 FOV(影片以 Air 4 Pro 與 X3 Pro 對比,[19:38](https://youtu.be/onZ-Rhr86xA?t=1168))。試戴時移動眼鏡位置,畫面容易缺角代表 eyebox 小。

---

## 附錄:查證紀錄

| 主張 | 結果 |
|---|---|
| iO+ 採 DUV 光刻與乾蝕刻、二氧化鈦、減反膜 | **已核實為廠商發表內容**(新華網、智東西;後者另提原子層沉積 ALD) |
| 透光率 99%/94%、ΔE 約 2、0.15 cm³、700 萬尼特 | **已核實與發表會報導一致**;性能本身**未能核實**(無第三方量測) |
| 反射率 4% 與 17% | **已核實**(依公式自行計算) |
| 二氧化鈦折射率 2.4 | 落在常見薄膜值範圍(本筆記常識判斷),iO+ 實際值**未能核實** |
| 「傳統材料折射率很難超過 2.0」([4:14](https://youtu.be/blIeGYtV8JQ?t=244)) | **需修正/限定**:僅適用玻璃與樹脂;另有碳化矽波導路線(Meta 官方有專文,本次只讀到標題,折射率數值未能核實) |
| 「目前世界上最小的彩色光引擎」([0:02](https://youtu.be/blIeGYtV8JQ?t=0)) | **未能核實**(廠商宣稱為最小量產全彩 Micro-LED 光引擎) |
| 光刻良率與一致性優於壓印 | 定性合理,**無數據** |
| Air 4 Pro:雙層 micro-OLED、峰值 1200 nits、HDR10 | **已核實(媒體轉述廠商發表)**:[Android Authority](https://www.androidauthority.com/rayneo-air-4-pro-launch-3630910/) |
| Air 4 Pro 兩面板各有同步晶片 | **未能核實**(上述報導只提 Vision 4000 影像晶片) |
| X3 Pro 入眼峰值 6000 nits、蝕刻繞射光波導(Applied Materials) | **已核實(廠商規格的媒體轉述,非實測)**:[TrendForce](https://www.trendforce.com/news/?p=45877)、[Notebookcheck](https://www.notebookcheck.net/Rayneo-X3-Pro-review-Promising-AR-smart-glasses-with-one-big-limitation.1190970.0.html)(後者另列平均 3500) |
| X3 Pro 光引擎 0.36 cm³、面板端 200 萬 nits、鏡片折射率 2.0 | **未能核實**(TrendForce 只寫該代光引擎架構約 0.4 cm³) |
| 幾何陣列靠部分反射鏡、不色散、製程含鍍膜與貼合 | **已核實(廠商說明)**:[Lumus](https://lumus.com/what-are-geometric-waveguides/);其效率倍數是自家宣稱 |
| 人眼最近對焦 10–15 cm | **需限定**:隨年齡差異很大 |

## 相關筆記

- [[lithography-euv-light-source-and-asml-light-control]]:DUV/EUV 光刻與衍射的原理
- [[oled-manufacturing-fmm-vip-photolithography-tandem]]:同頻道,光刻取代金屬遮罩做 OLED
- [[ssd-nand-flash-floating-gate-engineering]]:同頻道的半導體製程拆解
- [[xring-o100-tsv-hybrid-bonding-3d-stack]]:晶圓級製程的另一種應用
- [[cpu-cache-sram-6t-amd-3d-vcache]]:同頻道,從電晶體講 CPU 快取

## 來源

- 影片:<https://www.youtube.com/watch?v=blIeGYtV8JQ>
- 影片(第 6 節):<https://www.youtube.com/watch?v=onZ-Rhr86xA>
- [Android Authority:RayNeo Air 4 Pro](https://www.androidauthority.com/rayneo-air-4-pro-launch-3630910/)
- [TrendForce:RayNeo X3 Pro](https://www.trendforce.com/news/?p=45877)
- [Notebookcheck:X3 Pro 評測](https://www.notebookcheck.net/Rayneo-X3-Pro-review-Promising-AR-smart-glasses-with-one-big-limitation.1190970.0.html)
- [Lumus:Geometric Waveguides](https://lumus.com/what-are-geometric-waveguides/)
- [新華網:雷鳥創新發布第四代彩色光學系統](http://www.news.cn/tech/20261217/bc7eea681cd34d0690c3b38f5750c90b/c.html)
- [智東西:雷鳥 iO+ 用上晶片光刻工藝](https://zhidx.com/p/619693.html)
- [Meta:Silicon Carbide Waveguides 專文](https://www.meta.com/blog/orion-silicon-carbide-waveguides-ar-glasses-large-field-of-view/)(僅取得標題)
