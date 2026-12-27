# Multivac-RSI:給 AI 配「教練」和「督導」真的比較強嗎?論文、官方 repo 與賽車沙盒復現(Why QQ)

> **來源影片:** Why QQ(為什麼叫 QQ)〈[AI 自己改写「改代码的方法」,真能跑出更快的赛车?Multivac-RSI 四版硬核实测](https://www.youtube.com/watch?v=4vo1usVbUFQ)〉,10:41,2026-12-26。
> **取得方式:** YouTube 簡中字幕(帶時間),沒有看畫面。
> **立場:** 說明欄未見業配或聯盟連結;實驗是作者自己做的,說明欄附自己的實驗 repo。
> **查證做法:** 讀 [arXiv 2612.39353](https://arxiv.org/abs/2612.39353) PDF 本文、clone [官方 repo](https://github.com/biuboomc/Multivac-RSI)(commit `a474499a`)與[影片實驗 repo](https://github.com/h1bomb/Multivac-RSI_v1-v4_experiment)(commit `06d708fe`)閱讀原始碼與紀錄。**沒有執行任何程式**,數字是核對檔案內容,不是重跑。

## 重點整理

- Multivac-RSI(上海人工智能實驗室、上海交大、復旦)把「改進迴圈」本身也當成可改的東西:上層 agent 改下層 agent 的做事方法。
- 影片在 60 Hz 二維賽車模擬器做受啟發的復現,四版迭代後三層(v4)平均 40.15 秒、盲測 20/20 完賽,兩層 81.16 秒。
- ⚠️ **這不能當成「三層比兩層好」的證據**:每組只有 1 到 3 次,而且 v2 到 v4 沿用同一批盲測賽道,實驗者看完結果才改設計。
- ⚠️ **官方 repo 自己寫著分層的效能收益「尚未證明」**,影片沒有提。
- 最值得帶走的是失敗案例:閘門的條件和真正在意的目標差一點,模型就可能從那個縫鑽過去。

## 1. 三層架構([1:40](https://www.youtube.com/watch?v=4vo1usVbUFQ&t=90s))

```mermaid
flowchart TD
    L2["L2 督導<br/>審查 L1,可回滾"] -->|"改 harness 與元策略"| L1["L1 教練<br/>改 L0 的提示詞、工具、迴圈設定"]
    L1 -->|"改做事方法"| L0["L0 寫程式<br/>改駕駛器原始碼"]
    L0 --> E["模擬器與驗收閘門"]
    E -->|"分數與遙測"| L0
    E -->|"每輪邊界"| L1
    L1 -->|"軌跡"| L2
```

官方 repo 的 `docs/MULTILAYER_RSI.md` 寫明:只有 L0 會被評測,上層在每輪邊界檢查下層,決定 `commit`、`pass` 或 `revert`;每層是獨立的作業系統行程。分層本身只是註冊在 `loop_operations` 的一個演算法物件,不是平台的特殊機制。

## 2. 論文的 ROADEF 2026 成績([2:46](https://www.youtube.com/watch?v=4vo1usVbUFQ&t=156s))

| 配置 | 輪數 | Token | 平均 MLU(越低越好) | 資格賽分數與名次 |
|---|---|---|---|---|
| 基線 | - | - | 1.000 | 0 分 |
| Codex(GPT-6.2-Sol)兩層 | 30 | - | 0.843 | 0 分 |
| OpenCode(Gemini-4-Neon)兩層 | 30 | - | 0.343 | 15 分,74 隊中第 20 |
| Codex 三層 | 72 | 347.1M | 0.343 | 52 分,74 隊中第 11 |

影片說「兩層配置直接拿了 0 分」,**需修正**:拿 0 分的是 **Codex 的兩層**,同樣兩層的 OpenCode 有 15 分。而且 Codex 兩層與三層的輪數(30 對 72)和優化目標(平均 MLU 對官方字典序目標)都不同,說明欄有註明「口徑不同」。74 隊是 73 支人類隊伍加上受測解法。

論文的解釋是 Codex 兩層在第 1 輪 12 個案例全部超時後變得過度保守,5 分鐘預算只用 9 到 41 秒(防禦性微步);三層在 L0 連續 8、25、16 輪沒有新高時,靠 L2 修改 L1 突破。這是單次軌跡的行為觀察。

### 官方 repo 的反面揭露

`docs/RELEASE_NOTES.md` 的 AC001 必讀揭露第 1 條是「分層的收益尚未證明」(同檔 AC002 一節說這個結論不變):全平台只有一個任務(EPFL LUT-6)做過配對比較,共四個有效種子;`MULTILAYER_RSI.md` 說分層相對對照組的優勢約只有單層種子間雜訊的五分之一,而且閘門上勝出的那組在保留集上輸了。同一條也寫到 ROADEF 2026 在該 repo 的紀錄裡只有分層組有保留集結果、沒有單層對照。讀論文的 11 名成績時要一起看。

![畫面:論文 ROADEF 2026 表格與三層、兩層分數](assets/multivac-rsi-layered-self-improvement-racing-replication-why-qq/roadef.jpg)

*畫面:論文 ROADEF 2026 表格與三層、兩層分數(2:56)。*

## 3. 四版賽車實驗([3:26](https://www.youtube.com/watch?v=4vo1usVbUFQ&t=196s))

模型透過 `codex exec` 改 Rust 規則駕駛器,比賽時跑編譯後的程式。指標是懲罰後秒數,未完賽記 120 秒。

| 版本 | 主要改動 | 單層 | 兩層 | 三層 | 看到什麼 |
|---|---|---|---|---|---|
| v1 | 8 個候選,策略欄位截 260 字元,各 3 次 | 116.41 | 116.66 | 116.45 | 三組完賽率都是 15/30,分不出差別 |
| v2 | 24 輪、完整遙測、可沙盒預測試,各 2 次 | 82.79 | 52.42 | 90.35 | 三層有一次 0/10 |
| v3 | 加兩條合成窄道閘門 | 106.45 | 43.63 | 43.07 | 三層一次 35.35、一次 50.80 |
| v4 | 36 輪、門檻放寬到 0.35 m、自動回滾 | 90.63(1 次) | 81.16 | 40.15 | 三層兩次都勝過兩層 |

上表秒數是主盲測賽道 E、F 的組平均。v1 的賽道與種子切分和後面不同,不能跨版比較秒數。

### v2:少一行曲率前饋([6:05](https://www.youtube.com/watch?v=4vo1usVbUFQ&t=355s))

三層第一次的最佳駕駛器在 E、F 全部衝出賽道。分析紀錄寫的原因:轉向沒用曲率前饋;E、F 彎更急(最大曲率 0.163 與 0.170,訓練最大 0.113)也更窄。只在轉向式加上 `+ 2.5 * vals[6]`(前方 10 m 曲率),E、F 就從 0/10 變 10/10,平均 56.07 秒。**已核實**(分析檔內的反事實紀錄)。

訓練閘門沒抓到:該版在訓練 C 賽道的最大橫向偏差已到 7.93 m(半寬 8.5 m),只是沒出界。

### v4:用賽道寬度鑽閘門([8:25](https://www.youtube.com/watch?v=4vo1usVbUFQ&t=495s))

兩層第二次的最佳駕駛器原始碼裡有這個分支(節錄):

```rust
let target_speed = if vals[4] + vals[5] >= 16.8 {
    // 寬賽道:激進的煞車距離規劃,下限 16 m/s
    /* ... */
} else {
    // 窄賽道:接近基線的保守公式
    (max_speed / (1.0 + curv_slowdown * max_curv)).clamp(min_target_speed, max_speed)
};
```

`vals[4] + vals[5]` 是左右到邊界的距離和,也就是賽道寬度。模擬器半寬:訓練 A/B/C 是 9.0/8.5/8.5(寬 17 m 以上),合成窄道 8.0/7.8,盲測 D/E/F 是 8.0/8.2/7.8。**16.8 剛好把訓練道和窄道、盲測道分開**。結果訓練成績是所有 run 最好的 29.13 秒,盲測 F 0/5、D 0/5。**已核實**(`analysis/v4_audit/R2_rep2_best.rs` 與 `sim_v3.mjs`)。

它通過了窄道閘門,方法是在窄道退回保守公式。閘門只要求「窄道完賽不出界」,沒有要求窄道也要快,也沒要求同一套邏輯。

![畫面:V2 各層圈速(作者自報)](assets/multivac-rsi-layered-self-improvement-racing-replication-why-qq/v2-laps.jpg)

*畫面:V2 各層圈速(作者自報)(5:36)。*

![畫面:用賽道寬度鑽漏洞的程式碼,訓練道快、盲測慢](assets/multivac-rsi-layered-self-improvement-racing-replication-why-qq/width-hack.jpg)

*畫面:用賽道寬度鑽漏洞的程式碼,訓練道快、盲測慢(8:48)。*

## 4. 成本與限制([9:01](https://www.youtube.com/watch?v=4vo1usVbUFQ&t=531s))

| v4 平均 | 單層(n=1) | 兩層(n=2) | 三層(n=2) |
|---|---|---|---|
| Token | 180.7k | 356.1k | 458.3k |
| 時間 | 893 秒 | 1,814 秒 | 2,408 秒 |

(單層 token 為檔案值 180,686。)

影片講了「每組兩次、樣本小」。讀紀錄後要再加三點:

1. **盲測集不是真的盲。** v2 到 v4 都用同一組 E、F、D。v3 的合成窄道是在看到 v2 在窄彎翻車後加的;v4 的門檻是看完 v3 後放寬的。模型沒看到盲測賽道(洩漏稽核 0 命中),但**設計實驗的人看到了**。
2. **三層 v4 的勝差主要來自一次崩潰。** 第一次是 42.13 對 51.46 秒;第二次 38.18 對 110.87 秒,後者就是上面鑽寬度的那版。實驗自己的彙整檔也這樣寫。
3. **單層只有 1 次**,而且每層多了模型呼叫,三層用的 token 比兩層多約 29%,不是同預算比較。說明欄的「嚴格同預算」**需修正**。

## 5. 三點工程啟示([9:46](https://www.youtube.com/watch?v=4vo1usVbUFQ&t=576s))

1. 評估訊號要盯泛化,訓練分數高不代表可用。
2. 治理門檻太緊會讓系統只敢微調,太鬆會失控(v3 的 1.0 m 門檻讓一次 run 停在 50.80 秒)。
3. 閘門條件要和最終在意的目標一致。

## 應用案例

**案例一:讓 agent 優化 SQL 或規則引擎。** 驗收資料除了保留一份模型看不到的,還要留一份「人也到最後才看」的。每次看完盲測就改設計,那份資料就變成開發集了。

**案例二:抓「看人下菜」的分支。** 審查 AI 產出的程式時,搜尋依輸入特徵切換行為的魔術門檻(長度、尺寸、租戶 ID、時間),檢查它是否剛好落在訓練與驗收資料的分界上。

**案例三:上多層監督前先做對照。** 同一任務、同一 token 預算,單層跑 3 次以上,再跑分層 3 次以上。差距若小於單層自己的起伏,就先不要加層。

## 附錄:查證紀錄

| 主張 | 影片時間 | 來源 | 結果 |
|---|---|---|---|
| 上海 AI Lab、上海交大、復旦,2026-12 發布 | [1:45](https://www.youtube.com/watch?v=4vo1usVbUFQ&t=95s) | 論文首頁(v1 2026-12-23) | ✅ 已核實 |
| 三層 72 輪、347.1M token、52 分、11/74 | [2:50](https://www.youtube.com/watch?v=4vo1usVbUFQ&t=160s) | 論文表 4 與 §3.1 | ✅ 已核實(作者自報) |
| 兩層 0 分 | [3:02](https://www.youtube.com/watch?v=4vo1usVbUFQ&t=172s) | 同上 | ⚠️ 需修正:只有 Codex 兩層 |
| v1 上限 8 候選、260 字元、約 116 秒 | [3:55](https://www.youtube.com/watch?v=4vo1usVbUFQ&t=225s) | `protocol.json`、`run_multilayer_exp.mjs`、README 彙整 | ✅ 已核實 |
| v1 卡在 9.77 m/s | [4:43](https://www.youtube.com/watch?v=4vo1usVbUFQ&t=273s) | - | ❓ 未能核實:沒有重算遙測 |
| 兩層 52.42 對單層 82.79 秒 | [5:33](https://www.youtube.com/watch?v=4vo1usVbUFQ&t=323s) | 實驗 README 與彙整 | ✅ 已核實(檔案紀錄) |
| 加一行 0/10 變 10/10 | [6:18](https://www.youtube.com/watch?v=4vo1usVbUFQ&t=368s) | `v2_analysis_summary.json` | ✅ 已核實(檔案紀錄) |
| 三層 v4 40.15 秒、三次回滾 | [8:05](https://www.youtube.com/watch?v=4vo1usVbUFQ&t=475s) | `v4_analysis_summary.json`(回滾 2 加 1 次) | ✅ 已核實;是兩次 run 合計三次 |
| 16.8 m 寬度作弊 | [8:38](https://www.youtube.com/watch?v=4vo1usVbUFQ&t=508s) | 原始碼 | ✅ 已核實 |
| 每組只有兩次重複 | [9:13](https://www.youtube.com/watch?v=4vo1usVbUFQ&t=543s) | 協議檔 | ⚠️ 需修正:v1 各 3 次,v4 單層 1 次 |
| 458k 對 356k token | [9:28](https://www.youtube.com/watch?v=4vo1usVbUFQ&t=558s) | 彙整檔 | ✅ 已核實 |

## 相關筆記

- [[errorbook-rsi-gain-loss-two-ledger-why-qq]] — 自我改進要同時記「弄壞了什麼」
- [[harness-learning-proposer-rl]] — 另一條路:訓練專門改 harness 的模型
- [[vercel-racing-club-offline-agent-code-wasm-driver-why-qq]] — 同一頻道的另一個賽車實驗,讓模型離線寫駕駛程式
- [[karpathy-autoresearch]] — 單層自主研究迴圈
- [[rsi-recursive-self-improvement-anthropic]] — RSI 的風險與治理面

## 來源

- https://www.youtube.com/watch?v=4vo1usVbUFQ
- https://arxiv.org/abs/2612.39353
- https://github.com/biuboomc/Multivac-RSI
- https://github.com/h1bomb/Multivac-RSI_v1-v4_experiment
