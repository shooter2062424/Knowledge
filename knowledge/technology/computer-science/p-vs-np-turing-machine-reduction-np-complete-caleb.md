# P vs NP:圖靈機、多項式時間、化約與 NP 完全(Caleb Writes Code)

> **來源影片:** Caleb Writes Code〈[P vs NP explained in 12min..](https://www.youtube.com/watch?v=SWj4o8QadPM)〉(2026-11-22,11 分 52 秒,英文)。
> **逐字稿:** 該片無字幕,以 CPU 版 faster-whisper(`--language en`)轉錄取得,非官方字幕。
> ⚠️ **業配:** 本片由 **Verda Inference** 贊助,說明欄附折扣碼與追蹤連結。

## 重點整理

- 問題的核心:**解答能快速驗證,是否代表也能快速找到?** 尚未解決,是 Clay 千禧年難題之一。
- P:有多項式時間演算法可解;NP:給一份解答能在多項式時間驗證。
- NP 完全:屬於 NP,且 NP 裡每個問題都能在多項式時間化約到它;只要其中一個有多項式演算法,P = NP。
- NP-hard:至少和 NP 裡所有問題一樣難,但本身不一定在 NP。

```mermaid
flowchart TD
    A["1928 判定問題<br/>Hilbert 與 Ackermann"] --> B["1936 圖靈機<br/>什麼可計算"]
    B --> C["1956 哥德爾寫給馮紐曼<br/>要算多少步"]
    C --> D["1971 Cook<br/>SAT 是 NP 完全"]
    D --> E["P 是否等於 NP<br/>未解"]
```

## 一、從旅行推銷員看爆炸成長

- [0:19](https://www.youtube.com/watch?v=SWj4o8QadPM&t=9s) 4 個城市靠直覺就能找最短路線;[0:27](https://www.youtube.com/watch?v=SWj4o8QadPM&t=17s) 15 個城市的暴力法要檢查超過 430 億條(14!/2 = 43,589,145,600,已核算)。
- [0:44](https://www.youtube.com/watch?v=SWj4o8QadPM&t=34s) 影片稱在他的 RTX 5080 Super 上約 48 分鐘;[0:51](https://www.youtube.com/watch?v=SWj4o8QadPM&t=41s) 25 個城市則要 6.55 億年。以同一速度核算約 6.5 億年,量級一致。
- 要注意:實務上 TSP 有分支定界、切割平面與啟發式,不會真的暴力列舉([3:09](https://www.youtube.com/watch?v=SWj4o8QadPM&t=179s) 影片也提到現有演算法有很多聰明捷徑)。

## 二、驗證容易、尋找困難

- [1:31](https://www.youtube.com/watch?v=SWj4o8QadPM&t=81s) 填好的數獨很好檢查,放大到更大的盤面,驗證成本仍只是多項式成長。
- 小修正:影片說檢查每行每列「加起來是 45」;只看總和不夠(九個 5 也是 45),要檢查 1 到 9 各出現一次,宮格也要檢查。
- [2:49](https://www.youtube.com/watch?v=SWj4o8QadPM&t=159s) 多數研究者傾向 P 不等於 NP。Gasarch 的調查中,相信不等的比例是 2001 年 61%、2011 年 83%、2018 年 88%。

## 三、圖靈、哥德爾、Cook

- [4:06](https://www.youtube.com/watch?v=SWj4o8QadPM&t=236s) 圖靈 1936 年用圖靈機回答 Hilbert 的判定問題(1928 年提出)。影片把它當作電腦的理論原型。
- [7:51](https://www.youtube.com/watch?v=SWj4o8QadPM&t=461s) 1956 年哥德爾寫信給馮紐曼,問「是否存在長度在某範圍內的證明」能否用很少步數判定(他問的是二次或線性步數)。
- [8:57](https://www.youtube.com/watch?v=SWj4o8QadPM&t=527s) 1971 年 Cook 發表〈The complexity of theorem-proving procedures〉;Levin 在 1973 年獨立提出(影片沒提)。
- [9:34](https://www.youtube.com/watch?v=SWj4o8QadPM&t=564s) 多項式時間化約:能快速把數獨翻成另一個判定問題,那個問題有快解,數獨就有快解。
- [9:57](https://www.youtube.com/watch?v=SWj4o8QadPM&t=587s) 所有 NP 問題都能化約到布林可滿足性(SAT)。
- [10:55](https://www.youtube.com/watch?v=SWj4o8QadPM&t=645s) TSP 的「找最短路線」最佳化版本是 NP-hard;「有沒有長度不超過 L 的路線」判定版本才是 NP 完全。

## 應用案例

1. **排班、排程卡住時:** 先問它像不像已知的 NP-hard 問題。是的話就別追求「保證最佳且快」,改用整數規劃求解器、近似演算法或啟發式,並訂可接受的誤差。
2. **設計 AI agent 的任務:** 「產生很貴、驗證很便宜」的任務最適合讓 agent 反覆嘗試,例如跑測試、型別檢查、Lean 檢查。
3. **資安直覺:** 很多公鑰密碼依賴「驗證容易、反推困難」。要分清楚:RSA 依賴的分解問題並未被證明是 NP 完全,所以即使 P 不等於 NP 也不能保證 RSA 安全。

## 附錄:查證紀錄

| 說法 | 判定 | 依據 |
|---|---|---|
| Clay 千禧年難題、未解 | 已核實 | Clay 頁面(獎金 100 萬美元是通說,該頁未寫金額) |
| Cook 1971、化約、SAT、NP 完全 | 已核實 | Wikipedia P versus NP(只讀前 10 萬字元) |
| 判定問題懸置 8 年 | 已核實 | 1928 提出、1936 解決(Wikipedia) |
| 15、25 城市的數字 | 已核實(自行核算) | 階乘計算;48 分鐘的實測未能核實 |
| 七大難題很多正被前沿模型攻克 | 未能核實 | 影片概括說法 |

## 相關筆記

- [[riemann-hypothesis-alpoge-claude-lean-proof-agent-alchemist-why-qq]] — 同一系列:另一個千禧年難題與機器驗證
- [[rsa-260-factored-verifiability-as-design]] — 驗證遠比求解便宜,如何當成設計原則
- [[openai-integer-multiplication-below-n-log-n-karatsuba-fft-mia]] — 演算法複雜度界線被改寫的例子
- [[openai-navier-stokes-agent-swarm-and-attribution]] — 另一個千禧年難題的 AI 爭議
- [[huffman-coding-prefix-free-tree]] — 有多項式最佳解的對照例子

## 來源

- 影片:https://www.youtube.com/watch?v=SWj4o8QadPM
- [Clay:P vs NP](https://www.claymath.org/millennium/p-vs-np/)、[Wikipedia:P versus NP problem](https://en.wikipedia.org/wiki/P_versus_NP_problem)、[Wikipedia:Entscheidungsproblem](https://en.wikipedia.org/wiki/Entscheidungsproblem)
