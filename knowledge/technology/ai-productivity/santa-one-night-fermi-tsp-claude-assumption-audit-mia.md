# 聖誕老人送得完嗎:費米估算、旅行商問題,以及「讓 AI 攤開假設」

> 頻道:Mia 码上 AI。影片:[聖誕老人一晚送得完禮物嗎?我讓 Claude 算了一整晚](https://www.youtube.com/watch?v=2C4ORSPN33Y)(2026-12-20,10 分 34 秒)。無字幕,**Whisper 轉錄,非官方字幕**;沒有看畫面。
> 主要來源:主播的[提示詞與路線頁](https://miaainow.com/santa-one-night/)(自家網站;另有頻道會員連結)。路線程式本篇沒有執行。整理日期 2026-12-24。

## 重點整理

1. **費米估算**:查不到的大數拆成幾個猜得出的小數相乘。82 億人、兒童約四分之一、每戶兩個,得約 10 億戶。
2. ⭐ **挑最可疑的假設拿真資料重算**:「房子均勻撒在陸地」算出 3.16 億公里;改用 1 公里人口格網排路線,變 8,157 萬公里,約四分之一。
3. 路線用 Hilbert 曲線排序,再用 2-opt、Or-opt 改良;不求最短,求夠短。
4. 結論仍是送不完;瓶頸是**停留 1 分鐘**,不是路程:取消停留,聖誕老人從 215 萬降到約 1.1 萬位。
5. 平均值會騙人:八成人家擠在 15 小時的時區段。

```mermaid
flowchart LR
    A["問一句大問題"] --> B["拆成可估的假設"]
    B --> C["算出第一版"]
    C --> D["挑最可疑的假設<br/>換真資料重算"]
    D --> E["改規則看哪個變數主導"]
```

## 1. 第一版帳([0:39](https://www.youtube.com/watch?v=2C4ORSPN33Y&t=29s))

- 可用時間:22:00 到 06:00 共 8 小時,加上時區差 25 小時(Kiritimati 是 UTC+14,美屬薩摩亞 UTC-11)得 33 小時。
- 3.16 億公里 / 33 小時,約每秒 2,660 公里(本篇重算相符),約為 Parker 太陽探測器最高速(NASA:70 萬公里/時,約每秒 192 到 194 公里)的 14 倍;每戶約萬分之一秒。
- 「承受 365 億倍重力」取決於假設的煞車距離(用這個數回推約 10 公尺);頁面摘要沒有寫,未能核實。量級結論(人體不可能承受)不受影響。
- 20 億份禮物各 1 公斤、每頭馴鹿拉 150 公斤,需約 1,330 萬頭(算術相符)。
- 馴鹿的角:公鹿多在發情期後的秋末冬初脫落(部分年長公鹿到 12 月下旬),母鹿保留到產仔後,所以聖誕夜還有角的多半是母鹿。影片說公鹿「一入冬就掉光」略簡化。

## 2. 旅行商問題與「夠好就好」([4:37](https://www.youtube.com/watch?v=2C4ORSPN33Y&t=267s))

旅行商問題:走遍所有點一次、回到起點的最短路線。走法數是 (n-1)!/2:5 點 12 種,10 點約 18 萬種,70 點約 10^98,超過可觀測宇宙原子數的常見估計 10^80。它屬 NP-hard,目前沒有已知的多項式時間精確解法。

實務做法:

| 步驟 | 作用 |
|---|---|
| Hilbert 曲線排序 | 空間填充曲線,讓相鄰的格子在順序上也相鄰,當起始路線 |
| 2-opt(Croes, 1958) | 拿掉兩段、反向重接;消掉交叉就變短(三角不等式) |
| Or-opt | 把 1 到 3 個點搬到別處 |

作者報告小規模測試距最優約 7%,大規模約高於理論下界 8%;他的自算下界約 6,400 萬公里。([5:38](https://www.youtube.com/watch?v=2C4ORSPN33Y&t=328s) 影片說跑 8 分鐘、比草稿短六分之一,未能核實。)

**UPS 的例子**([5:30](https://www.youtube.com/watch?v=2C4ORSPN33Y&t=320s)):✅ Transport Topics 引述 UPS 主管:每位司機每天少開 1 英里,一年值 5,000 萬美元。

## 3. 限制條件怎麼改變答案

作者規定「一個時區送完才能去下一個」,所以出現澳洲南部只有 8 戶的小時區害他來回近兩萬公里([6:09](https://www.youtube.com/watch?v=2C4ORSPN33Y&t=359s)),以及上一區末戶直跳下一區首戶的 11,800 公里長程。影片稱目的地小島以《魯賓遜》原型 Alexander Selkirk 命名:⚠️ 名為 Alejandro Selkirk 的島他很可能沒去過;他受困四年四個月的是現名 Robinson Crusoe 的另一座島。

| 規則([8:29](https://www.youtube.com/watch?v=2C4ORSPN33Y&t=499s)) | 需要的聖誕老人 |
|---|---|
| 時速 900 公里、每戶停 1 分鐘 | 2,146,798(理論下界約 911,078,跨區自由排班) |
| 同速、不停 | 11,305 |
| 步行 5 公里/時、停 1 分鐘 | 4,125,897 |
| 每戶陪 8 小時 | 約每戶一位(10.24 億) |

## 應用案例

**案例一:估自家專案工作量。** 要處理多少份文件?拆成「客戶數 x 每客戶年均單量 x 保存年數」,再挑最沒把握的一項查實際資料庫計數,看總數變幾倍。

**案例二:給 AI 的固定提示。**

```text
請分步估算,每一步列出假設、數值與來源,標出哪些是猜的。
最後指出「哪一個假設改變會讓結論翻盤」。
```

接著自己挑最可疑的那條,要它用真資料重算。注意:模型第一次說「路短十倍結論也不變」是主張,重算才是驗證。

**案例三:跑多個地點的行程。** 在地圖上連線,看到兩段交叉就交換順序(手動 2-opt)。有時間窗(店家營業時間)時,最短路不一定可行,先分時段再排序。

## 附錄:查證紀錄

| 主張 | 影片時間 | 結果 |
|---|---|---|
| 8,157 萬公里、約四分之一 | [7:53](https://www.youtube.com/watch?v=2C4ORSPN33Y&t=463s) | ✅ 與作者頁一致(程式未重跑) |
| 214 萬 6,798、1.1 萬、413 萬 | [8:40](https://www.youtube.com/watch?v=2C4ORSPN33Y&t=510s) | ✅ 同上 |
| 庫克 1777 平安夜抵達聖誕島 | [1:16](https://www.youtube.com/watch?v=2C4ORSPN33Y&t=66s) | ✅ 12/24 抵達 |
| Parker 每秒 192 公里 | [2:16](https://www.youtube.com/watch?v=2C4ORSPN33Y&t=126s) | ✅ 量級 |
| 8 成人家在東八區到歐洲的 15 小時 | [8:04](https://www.youtube.com/watch?v=2C4ORSPN33Y&t=474s) | ❓ 未能核實 |
| UPS 5,000 萬美元 | [5:32](https://www.youtube.com/watch?v=2C4ORSPN33Y&t=322s) | ✅ |

## 相關筆記

- [[ai-secret-santa-ask-three-questions-before-gifting-mia]] — 四個 AI 交換禮物:先問再送
- [[openai-integer-multiplication-below-n-log-n-karatsuba-fft-mia]] — 同頻道的演算法科普
- [[defining-tasks-not-prompts]] — 把問題定義清楚再交給 AI
- [[claude-opus-5-6-sonnet-5-6-release-cost-effort-safeguards-why-qq-alchemist]] — 「藏答案」驗證法
- [[llmentalist-effect-cold-reading-and-verifiers]] — 為什麼要有驗證器

## 來源

- https://www.youtube.com/watch?v=2C4ORSPN33Y
- https://miaainow.com/santa-one-night/
- https://en.wikipedia.org/wiki/2-opt
- https://ttnews.com/articles/ups-routing-program-orion-helps-drivers-trim-miles-reduce-costs
- https://science.nasa.gov/mission/parker-solar-probe/
- https://en.wikipedia.org/wiki/Kiritimati
- https://en.wikipedia.org/wiki/Reindeer
- https://en.wikipedia.org/wiki/Alexander_Selkirk
