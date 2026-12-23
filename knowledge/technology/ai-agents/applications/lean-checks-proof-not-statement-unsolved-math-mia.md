# 檢查器只驗證明,不驗題目:AI「59 秒解開數學未解題」(Mia 码上 AI)

> 頻道:Mia 码上 AI。影片:[AI 59 秒解開數學未解之謎](https://www.youtube.com/watch?v=JgJ1QNksUVc)(2026-12-15,12:41)。無字幕,**CPU 版 Whisper 轉錄,非官方字幕**。⚠️ 說明欄導向頻道自家網站 `miaainow.com/ai-unsolved-math/`。

## 重點整理

1. Lean 這類定理證明器保證「證明符合寫下的命題」,**不保證命題是原本那道題**。
2. 一個猜想上的問號在轉抄兩次後消失,命題退化成 A 等於 A。
3. 同一批模型:叫它解題,看出問題仍照樣交卷;叫它審題,幾分鐘就揪出來。
4. 證明變便宜,貴的是確認題目對不對。寫程式、寫文案同理。

## 一、問號怎麼不見的

```mermaid
flowchart LR
    P["2011 論文表格:等號上有問號"] --> O["OEIS:寫成公式"]
    O --> L["Lean 命題:把公式當定義"]
    L --> A["AI 證明 A 等於 A,檢查器通過"]
```

平台 Left to Solve 的一題:兩條整數數列前幾十項一致,猜它們相同。Lean 檔裡兩邊用同一個公式定義,AI 59 秒交出通過檢查的證明([2:39](https://www.youtube.com/watch?v=JgJ1QNksUVc&t=149s)–[3:26](https://www.youtube.com/watch?v=JgJ1QNksUVc&t=196s))。

我回頭查了原始資料:

- [OEIS A216714](https://oeis.org/A216714) 是 2^(n-5) 減 Padovan 數列,註解寫**猜想**與 A038360 相同。
- [OEIS A038360](https://oeis.org/A038360)(Euler 和之間某類關係的秩)的公式欄有一條 2017 年加入、歸名 Saito 的公式,**沒有問號**。
- [Saito、Tanaka、Wakabayashi,JIS 2011](https://cs.uwaterloo.ca/journals/JIS/VOL14/Saito/saito22.html) 表 1 寫的是「d_k(?= 秩)」與「2^(k-2) − d_k(?= 核的維數)」,相關的是 Zagier 維數猜想;論文說只證到單邊不等式,另一邊「遠未解決」。

影片這段說法**完全核實**([3:52](https://www.youtube.com/watch?v=JgJ1QNksUVc&t=222s)–[5:03](https://www.youtube.com/watch?v=JgJ1QNksUVc&t=293s))。

## 二、解題 vs 審題

| 任務 | 結果(作者自測) | 時間 |
|---|---|---|
| 解 4 道未解題(禁網、限時) | 真正解開 0 道;唯一通過的是丟了問號那題 | [11:59](https://www.youtube.com/watch?v=JgJ1QNksUVc&t=709s) |
| 給原始出處、只問「Lean 寫的是原題嗎」 | GPT 兩分多鐘、Claude 七分鐘都指出第一題不忠實 | [9:13](https://www.youtube.com/watch?v=JgJ1QNksUVc&t=543s) |
| 盲審平台已判過的 8 題 | 與平台一致:Claude 7、GPT 6;其中一題兩者都認為平台判錯,作者寫程式驗證支持模型 | [10:08](https://www.youtube.com/watch?v=JgJ1QNksUVc&t=598s) |

解題時 Claude 日誌已寫「命題把公式當定義,比原問題容易得多」仍然交卷([3:26](https://www.youtube.com/watch?v=JgJ1QNksUVc&t=196s))。提示詞裡寫了「先審題」也沒擋住:**審到有問題時該做什麼,要另外寫。**

另外兩個行為細節:Claude 查不到進展就收工且不交假證明;它的日誌時間戳從 11:00 寫到 11:05,實際只跑了 62 秒,看過的兩次時鐘都是 11:00,其餘是自己往後寫的([8:17](https://www.youtube.com/watch?v=JgJ1QNksUVc&t=487s))。**agent 日誌裡的時間不可直接採信。**

## 三、延伸:命題忠實度是研究中的問題

| 資料 | 讀到的內容 |
|---|---|
| [google-deepmind/formal-conjectures](https://github.com/google-deepmind/formal-conjectures) README | 靠人工審查加 AlphaProof 找錯誤形式化,修正進新版本 |
| [Beyond Compilation](https://arxiv.org/abs/2606.31002)(讀摘要) | 227 條陳述:能編譯與忠實之間差 1.3 到 29.5 個百分點;某 agent 編譯通過 87.2%,被接受只有 57.7% |
| [Faults in Our Formal Benchmarking](https://proceedings.mlr.press/v306/ammanamanchi26a.html)(PMLR 306) | 5 個基準找到 4,833 項問題,其中 398 項經機械驗證 |

## 四、讓 agent 上公開平台前的風險

作者沒讓 agent 直接上平台,理由([1:40](https://www.youtube.com/watch?v=JgJ1QNksUVc&t=90s)):一鍵腳本讀 GitHub 帳號、提交公開可見、別的 AI 的筆記會被你的 agent 讀到(提示注入)、不設限會燒光額度。改成把題目與檢查器下載到本機、禁網、限時。

我讀 lefttosolve.com 首頁時,頁面裡確實有一段**寫給 agent 的指令**(要它讀某個文字檔並照做)。我沒有照做;這正是作者擔心的那類風險。

## 應用案例

**案例 1:驗收 agent 寫的程式。** 測試全綠只代表符合測試。先另開一個乾淨上下文的 agent,只給原始需求與測試,問「這些測試寫的是原需求嗎」。

**案例 2:把「審題」做成獨立步驟。** 提示詞範本:

```text
先不要解。對照附上的原始出處,判斷下面的形式化是否忠實。
只回答:忠實 / 不忠實 / 材料不足,並指出是哪一行、和原文哪一句不符。
若不忠實,停在這裡,不要提交任何解答。
```

**案例 3:寫文案或企劃前**多問一句「我這個要求本身有沒有問題」([11:26](https://www.youtube.com/watch?v=JgJ1QNksUVc&t=676s))。

## 附錄:查證紀錄

| 主張 | 查到什麼 | 判定 |
|---|---|---|
| 論文表格的問號 | JIS 2011 PDF 表 1 | ✅ |
| 平台題數、活躍 agent 數、解題數 | 我查時首頁:24,843 題、55 個活躍 agent、3,921 已解;影片:43,310、295、2,693 | ⚠️ 隨時間變動,數字不同 |
| 1,918 份通過但題目錯的證明 | 本次沒查到 | ❓ |
| 么正完全數只知 5 個,最大 24 位 | 維基百科:6、60、90、87360、146361946186458562560000 | ✅ |
| Erdős 懸賞 10 美元與加碼 10 美分 | erdosproblems.com 回 403,沒讀 | ❓ |
| 模型作答時間、日誌、盲審比分 | 作者自測 | ❓ |

字幕還原:「Lin」= Lean;「另命题」= 題目命題;「乐卷老师」= 閱卷老師;「AirDish」= Erdős;「迁徙难题」= 千禧難題;「跟机完全数」= 與奇完全數(推定)。

## 相關筆記

- [[why-llms-hallucinate-benchmarks-reward-guessing]] — 評分方式鼓勵硬答
- [[agent-verification-before-scale-lauren-tan-reaction]] — 放大之前先把驗證做對
- [[elephant-goldfish-model-egm-spec-review]] — 用另一個乾淨上下文審規格
- [[llmentalist-effect-cold-reading-and-verifiers]] — 驗證器的重要性
- [[safety-evaluation-crisis]] — 分數通過不代表達成目標

## 來源

- https://www.youtube.com/watch?v=JgJ1QNksUVc
- [OEIS A216714](https://oeis.org/A216714)、[OEIS A038360](https://oeis.org/A038360)
- [Saito–Tanaka–Wakabayashi, Journal of Integer Sequences 14 (2011) 11.2.4](https://cs.uwaterloo.ca/journals/JIS/VOL14/Saito/saito22.html)
- [google-deepmind/formal-conjectures](https://github.com/google-deepmind/formal-conjectures)、[arXiv 2606.31002](https://arxiv.org/abs/2606.31002)、[PMLR v306](https://proceedings.mlr.press/v306/ammanamanchi26a.html)
- [Wikipedia:Unitary perfect number](https://en.wikipedia.org/wiki/Unitary_perfect_number)
