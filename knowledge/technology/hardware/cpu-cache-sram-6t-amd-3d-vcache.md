# CPU 快取怎麼存資料:6T SRAM 的讀寫,以及 AMD X3D 為什麼吃香

> Redknot(喬紅)同一主題的中英兩版,本篇合併:
> - 中文版〈[AMD X3D 为什么牛？CPU 缓存的原理](https://www.youtube.com/watch?v=6GbTk753Muk)〉(2026-02-08,16:27)
> - 英文版〈[Why AMD X3D CPUs Are So Fast? How CPU Cache Works](https://www.youtube.com/watch?v=k-2ziov7GIE)〉(2026-02-12,16:33)
>
> 兩支都沒有中文字幕,逐字稿以 CPU 版 Whisper 轉錄(非官方字幕),以中文版為主;英文版在 [5:01]–[5:30] 一段轉錄亂掉,該段只用中文版。說明欄與影片未見業配或贊助揭露。

---

## 重點整理

1. CPU 讀主記憶體慢,把常用資料放在晶片內的快取;快取越大,跑到主記憶體的次數越少,遊戲這類頻繁存取的負載受益最大。
2. 快取的基本單元是 **SRAM**:兩個反相器首尾相接(交叉耦合)記住 1 bit,再加兩顆存取電晶體,共 **6 顆 MOSFET(6T)**。
3. 讀取靠「先把兩條位線充到高電位,再看哪一條掉得比較多」,只要幾十毫伏的差就能判斷,所以快。
4. 寫入靠位線上的驅動電路硬把單元翻過去。
5. 6T 比用正反器省很多電晶體,但面積仍大;AMD X3D 用 **3D 堆疊**把額外的 L3 SRAM 疊在運算晶粒上下。

---

## 1. 從反相器到記憶單元([1:00](https://youtu.be/6GbTk753Muk?t=50))

- 一顆 PMOS 加一顆 NMOS 上下串接、閘極相連,就是反相器(非門):輸入高,輸出低([1:16](https://youtu.be/6GbTk753Muk?t=66))。
- 兩個反相器互接,高低電位會不斷互相確認,於是有兩個穩定狀態([3:02](https://youtu.be/6GbTk753Muk?t=172))。影片的比喻:兩個健忘的人互相提醒,但要一直餵飯(供電)。
- 光這樣無法控制狀態。一條路是插入邏輯閘做成 **RS 鎖存器**,兩個鎖存器再組成 **D 型正反器**(CPU 暫存器用的做法),但電晶體太多([4:26](https://youtu.be/6GbTk753Muk?t=256))。
- 快取改用另一條路:接一條控制線直接把電位壓過去,控制線上放一顆 NMOS 當門([5:36](https://youtu.be/6GbTk753Muk?t=326))。

## 2. 陣列:字線與位線([7:22](https://youtu.be/6GbTk753Muk?t=432))

```mermaid
flowchart TB
    WL["字線 word line<br/>拉高:整列開門"] --> C["6T 單元<br/>交叉耦合反相器"]
    BL["位線 BL"] <--> C
    BLB["位線 BLB"] <--> C
    BL --> SA["差動感測放大器"]
    BLB --> SA
    SA --> D["輸出 0 或 1"]
```

同一直欄的單元共用一對位線,同一橫列的存取電晶體閘極連成字線([13:19](https://youtu.be/6GbTk753Muk?t=789))。

## 3. 讀與寫:本質是類比電路

**讀([9:06](https://youtu.be/6GbTk753Muk?t=536))**

1. 長位線本身是一個電容,等它被小單元充放到底太慢。
2. 所以先把兩條位線預充到電源電壓,然後**斷開**充電電源。
3. 打開存取電晶體。儲存 0 的那一側把位線電荷慢慢拉走,影片示意掉 50–100 mV;另一側受擾動也掉約 20 mV([11:19](https://youtu.be/6GbTk753Muk?t=669))。
4. 比較兩邊電壓差即可判讀,不必等放到 0。

![讀取時兩條位線的示意電壓:左 0.98V、右 0.93V](assets/cpu-cache-sram-6t-amd-3d-vcache/read-bitline.jpg)

*圖:影片畫面([12:02](https://youtu.be/6GbTk753Muk?t=712)),數值為動畫示意,不是量測值。左高右低代表存 1。*

**讀取時不能翻掉原值**:存取電晶體的導通電阻要遠大於單元內接地的 NMOS,兩者分壓後,中間節點升得很少,另一個反相器就不會翻轉([10:41](https://youtu.be/6GbTk753Muk?t=631))。

**寫([12:39](https://youtu.be/6GbTk753Muk?t=749))**:兩條位線一高一低同時驅動。寫入反而希望存取電晶體電阻小,可提高字線電壓。讀要弱、寫要強,這個拉鋸就是 SRAM 電晶體尺寸設計的難處。

加速手段([12:12](https://youtu.be/6GbTk753Muk?t=722)):短暫高壓充電、把長位線分段降低電容、利用處理資料的空檔先預充。

## 4. X3D:把快取疊起來([14:03](https://youtu.be/6GbTk753Muk?t=833))

| 方案 | 影片給的每 bit 電晶體數 | 用在哪 |
|---|---|---|
| D 型正反器 | 約二十顆(中文版 [14:06](https://youtu.be/6GbTk753Muk?t=836);英文版只說十幾顆) | 暫存器 |
| 6T SRAM | 6 | L1 到 L3 快取 |

影片說大片地毯狀的重複結構幾乎都是快取,有些處理器 L2+L3 佔晶粒面積過半。X3D 的作法是一層放運算、一層放快取。

**補充(影片講得太簡化)**

- 疊的只是額外的 **L3 SRAM**,不是全部快取。
- 第二代 3D V-Cache(Zen 5,如 9800X3D)把 64 MB 的 SRAM 晶粒放到運算晶粒**下方**,第一代是放上方;翻過來後熱阻降低。V-Cache 的 L3 命中比一般版多約 4 個時脈週期([Chips and Cheese](https://chipsandcheese.com/p/amds-9800x3d-2nd-generation-v-cache))。
- 雙 CCD 的 9950X3D 只有一個 CCD 帶 V-Cache,L3 合計 128 MB;9850X3D 是 96 MB L3、104 MB 總快取。

影片開場的「9850X3D 遊戲平均領先 Core Ultra 9 285K 27%」是 AMD 自家測試:官方新聞稿寫的是「**up to** 27% better gaming performance」,兩邊記憶體不同(DDR5-6000 對 DDR5-7200),不是獨立評測。

---

## 應用案例

1. **寫出吃得到快取的程式**:遍歷二維陣列時照記憶體排列順序(C 語言先列後欄),資料才會留在快取裡。改成先欄後列,常常一樣的運算量但明顯變慢。
2. **選 CPU**:模擬、策略、大型線上遊戲這類資料存取零散的負載,大 L3 常有感;影像輸出、編譯等吃時脈和核心數的工作,要看該軟體的實測,不要只看快取容量。
3. **看懂「頻寬不等於延遲」**:快取加大是減少去主記憶體的次數;HBM 加寬匯流排則是拉高每次搬運的量,兩者解不同問題,見 [[hbm-high-bandwidth-memory-principle|HBM]]。

---

## 附錄:查證紀錄

| 主張 | 結果 |
|---|---|
| 9850X3D 比 285K 遊戲快 27% | **需修正**:官方寫「最高 27%」,影片寫「平均」;廠商自測([AMD 新聞稿](https://ir.amd.com/news-events/press-releases/detail/1270/amd-expands-ai-leadership-across-client-graphics-and-software-with-new-ryzen-ai-and-amd-rocm-announcements-at-ces-2026)) |
| 9850X3D 總快取 104 MB | **已核實**(同一新聞稿) |
| 9950X3D L3 128 MB、僅一個 CCD 帶 V-Cache | **已核實(二手)**:[Wikipedia Zen 5](https://en.wikipedia.org/wiki/Zen_5);AMD 產品頁未讀到 |
| SRAM:兩反相器加兩存取電晶體、預充位線、差動感測、寫入靠強驅動 | **已核實**([MIT 6.004 講稿](https://www.ocw.mit.edu/courses/6-004-computation-structures-spring-2017/26dcfdfea5f3a5be023ef6c6ce8f34b1_GBL28_Tw6UQ.pdf)) |
| 位線壓降 50–100 mV / 20 mV | **未能核實**,視為示意值。MIT 講稿只說偵測很小的電壓差 |
| X3D「一層運算、一層快取」 | **需限定**(見第 4 節;[Chips and Cheese](https://chipsandcheese.com/p/amds-9800x3d-2nd-generation-v-cache)) |
| L2+L3 可佔晶粒面積一半以上 | **未能核實** |

## 相關筆記

- [[hbm-high-bandwidth-memory-principle]]:另一個「記憶體靠堆疊解瓶頸」的例子
- [[ssd-nand-flash-floating-gate-engineering]]:斷電不失憶的儲存,和 SRAM 正好相反
- [[xring-o100-tsv-hybrid-bonding-3d-stack]]:晶粒堆疊用的 TSV 與混合鍵合怎麼做
- [[advanced-packaging-explained]]:3D 封裝的整體脈絡
- [[tpu-vs-gpu-systolic-array-cuda-anthropic-four-chips-agent-alchemist]]:晶片架構如何圍繞資料搬運設計

## 來源

- 影片(中):<https://www.youtube.com/watch?v=6GbTk753Muk>
- 影片(英):<https://www.youtube.com/watch?v=k-2ziov7GIE>
- [AMD CES 2026 新聞稿](https://ir.amd.com/news-events/press-releases/detail/1270/amd-expands-ai-leadership-across-client-graphics-and-software-with-new-ryzen-ai-and-amd-rocm-announcements-at-ces-2026)
- [Chips and Cheese:9800X3D 的第二代 V-Cache](https://chipsandcheese.com/p/amds-9800x3d-2nd-generation-v-cache)
- [MIT 6.004 SRAM 講稿](https://www.ocw.mit.edu/courses/6-004-computation-structures-spring-2017/26dcfdfea5f3a5be023ef6c6ce8f34b1_GBL28_Tw6UQ.pdf)
- [Wikipedia:Zen 5](https://en.wikipedia.org/wiki/Zen_5)
