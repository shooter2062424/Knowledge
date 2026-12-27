# ErrorBook-RSI:自我改進的 Agent 要分兩本帳,學會的記一本、弄壞的記一本

**主題分類:** AI Agent / 基礎 —— 遞迴自我改進(RSI)與能力回歸控制
**來源:** YouTube 頻道 Why QQ(為什麼叫 QQ)〈[AI 开始修改自己的代码，结果把旧能力弄丢了？](https://www.youtube.com/watch?v=G1yaY4u-vZM)〉,2026-12-14 上傳,約 12 分 22 秒,**官方 zh-Hans 字幕**
**一手素材:** [arXiv 2612.16674](https://arxiv.org/abs/2612.16674)《Better at Tasks, Better at Self-Improvement?》(哈爾濱工業大學、騰訊,2026-12-10,預印本)全文;程式庫 [zampttt/rsi-recursion-audit](https://github.com/zampttt/rsi-recursion-audit) 原始碼
**整理日期:** 2026-12-15
**立場:** 影片未見業配或聯盟連結。論文數字皆為作者自報,本文沒有重跑實驗。

---

## 重點整理

- **問題:** Agent 改自己的程式後,新解開一些題目(Gain),同時把原本會的改壞(Loss)。只看總分看不出兩者各是多少。
- **這裡的 RSI 不動模型權重。** 改的是 Python 寫的 task agent(解題)與 improver(負責改別人的程式)。
- **自我演化的審計結果:** 在 157 題沒看過的數學證明評分題上重放 HyperAgents(DGM-H)的歷史修改,演化後的 meta-agent 新解出較多(16.3% 對 10.5%),但改壞的仍有 17.8%,高於不改程式重跑也會翻盤的 13.0%。淨變化是 −1.5 個百分點(未演化版是 −9.6)。
- **方法:** 父版本與候選版本跑同一批題,分出「改壞清單」和「改好清單」,組成錯題本,讓模型做**一次**定向修補,再過一道扣除雜訊的驗收門檻。
- **任務層結果:** 論文審查(Peer Review)上,相對貪心挑最高分的做法,退化率少 4.0 個百分點;準確率多 1.7 個百分點,但不顯著(p=0.1211)。
- **數學評分那組的 +3.6 個百分點要打折看:** 事先登記的控制器版本平均約 60.0%,沒有贏過貪心的 60.3%;63.9% 來自看到失敗案例後修過三條規則的版本,而且在同一批盲測題上重評(見 §5)。
- **改進器層結果:** 超額退化比初始改進器少約 90%(+5.9 → +0.6 個百分點),但改出來的子代準確率仍略低於父代(71.8% 對 72.5%),每個方案只跑一輪三代。
- **限制:** 需要有標準答案或自動判分才能分帳;只測了數學證明評分與論文審查兩個任務,模型固定是 gpt-6.1-sol(改進器)配 gpt-6-luna(解題)。程式庫沒有附資料、日誌、結果,也沒有授權條款。

---

## 1. 兩本帳怎麼記

設 Parent 是目前穩定版,Candidate 是 AI 改出來的版本,同一批題各跑數次([5:28](https://www.youtube.com/watch?v=G1yaY4u-vZM&t=318s))。

| 符號 | 意思 | 白話 |
|---|---|---|
| G(Gain) | 父版本原本錯、候選版本答對 | 新學會的 |
| L(Loss) | 父版本原本對、候選版本答錯 | 改壞的 |
| N | G − L | 淨賺多少 |
| ν(self-noise) | 父版本**一行都不改**,重複跑時兩次之間的翻盤率 | 模型本來就會抖 |
| L_ex | L − ν | 扣掉抖動後,真的是這次修改惹的禍 |

L_ex 小於等於 0,代表候選版本弄壞的沒有比「原封不動重跑一次」多。

![論文 Figure 1:DGM-H 的 Gain 與 Loss 不對稱,以及 ErrorBook-RSI 的修補迴圈](assets/errorbook-rsi-gain-loss-two-ledger-why-qq/fig1-p2-crop5-4-95-30.jpg)

左圖是審計結果:演化讓 Gain 上升,Loss 卻沒有顯著下降(p=0.1041),兩組都在雜訊線 13.0% 之上。右圖是修補迴圈。

## 2. 審計:演化過的改進器,有比較會改進嗎

研究團隊先檢查 [HyperAgents](https://github.com/facebookresearch/HyperAgents)(DGM-H,[arXiv 2603.19461](https://arxiv.org/abs/2603.19461))。做法是讓「未演化的 M0」與「演化後的 MT」從同一個起點出發,再到沒看過的 IMO-Confirm(157 題)重放它們改過的 `task_agent.py`([2:46](https://www.youtube.com/watch?v=G1yaY4u-vZM&t=156s))。

| 指標 | M0 | MT |
|---|---|---|
| 改進定位(targeting) | 29.2%(19/65) | 93.3%(14/15) |
| Gain | 10.5% | 16.3% |
| Loss | 20.1% | 17.8% |
| 淨變化 | −9.6 pp | −1.5 pp |

- **targeting 的實際定義很窄。** 程式庫的 `audit_replay.py` 算的是 `touches_ta / total`,也就是「產出的修改有沒有動到 `task_agent.py`」。影片說「AI 找優化點的積極性翻了三倍」([4:06](https://www.youtube.com/watch?v=G1yaY4u-vZM&t=236s))並不準確:是**比例**上升,MT 的修改總數(15)反而比 M0(65)少很多。
- MT 並非完全沒進步:6/14 個修改是正收益(M0 是 0/14),修掉格式問題的起點上,MT 也比 M0 高 5.6 pp(p=0.0159)。只是兩者都還低於起點版本。
- 論文另做 24 個診斷修改:留出集成績的波動主要跟 Loss 走(相關係數 −0.91),跟 Gain 的關係較弱(+0.73)。

## 3. ErrorBook-RSI:不直接丟掉,先修一次

直接淘汰有退化的候選版本,演化會停住([4:43](https://www.youtube.com/watch?v=G1yaY4u-vZM&t=273s))。要注意論文的對照組「Loss-Gate Only」**不是**「改壞一題就退回」,它本來就容許到「雜訊 + 5 個百分點」(`tcrsi_v2.py` 的 `loss_val <= noise_loss + 0.05`),即使這樣,它在第 1 代就卡在 60.5%。

```mermaid
flowchart TD
  P["Parent 穩定版"] --> C["模型提出 Candidate"]
  C --> E["同一批題重複評估<br/>算 G、L、ν、L_ex"]
  E --> Q{"不合格,或有收益但超額退化"}
  Q -->|"否"| A
  Q -->|"是"| B["編錯題本:統計、混淆表、<br/>最多 6 個改壞例、3 個改好例"]
  B --> R["呼叫模型一次做定向修補"]
  R --> V["驗證:退化要下降,<br/>Gain 最多少 3 個百分點"]
  V --> A{"驗收門檻"}
  A -->|"通過"| N["成為下一代 Parent"]
  A -->|"未通過"| P
```

任務層(EB-Task)的實際門檻([6:36](https://www.youtube.com/watch?v=G1yaY4u-vZM&t=386s)):

- **合格:** 無效輸出不超過 2 題,且 L ≤ ν + 5 pp;第 2 代起也可改跟最初的種子版本比(避免中間版本剛好很穩、把復原路徑鎖死)。
- **晉級:** 配對 t 值大於 1.0;或是「乾淨的小步」(沒有無效輸出、N > 0、L ≤ ν)。

所以影片說「老能力救回來、新收益也保住才晉級」是簡化版,門檻其實容許一定量的退化。

## 4. 兩個層級

| 層級 | 改誰 | 做法 |
|---|---|---|
| EB-Task([6:58](https://www.youtube.com/watch?v=G1yaY4u-vZM&t=408s)) | 解題的 task agent | §3 的迴圈 |
| EB-Meta([7:34](https://www.youtube.com/watch?v=G1yaY4u-vZM&t=444s)) | 改進器本身 `improve(parent_code, env)` | 同樣的兩本帳,改用「哪些父代版本被改得更差」當錯題 |

EB-Meta 的防護([7:54](https://www.youtube.com/watch?v=G1yaY4u-vZM&t=464s)):AST 靜態檢查只准 13 個純標準庫模組,禁用 `open`、`exec`、`eval`、dunder 屬性,並用正則擋掉任務專屬字眼(例如 `peer review`、`accept/reject`),避免改進器靠背題取巧;在 Docker 裡執行,每個父代最多 3 次 LLM 呼叫、2 次評估。

演化出來的改進器 MEB(372 行)有一個有意思的行為:偵測到某些類別幾乎全錯時,不做小修補,改從父版本重新提一個結構性假設。

## 5. 數字該怎麼讀

### 5.1 任務層

| 實驗 | EB-Task | 貪心 | 備註 |
|---|---|---|---|
| IMO-Reserve 準確率(10 組) | 63.9% | 60.3% | 8 勝 2 平 0 負;控制器為修正版 |
| IMO-Reserve 退化率 | 11.4% | 14.0% | 同上 |
| PR-Blind 準確率(10 組,3 代) | 77.0% | 75.3% | p=0.1211,不顯著 |
| PR-Blind 退化率 | 8.3% | 12.3% | p=0.0039 |

**IMO 那組的問題。** 論文附表列了兩個版本:事先登記的 EB-Task (init) 與正文主打的 EB-Task。由 Table 2 換算,init 版十組平均約 60.0%(M0 58.9%、MT 61.0%),沒有超過貪心。程式庫 `tcrsi_v2.py` 的檔頭註解寫明三條控制器修正是為了修 `MT_3` 第 1 代與 `M0_2` 的問題,並沿用第一版快取的 val、train、blind 結果。也就是說,規則是看過失敗之後才改,再到同一批盲測題評分。論文有公開 init 版,但讀者容易只記得 +3.6。

**Peer Review 那組較乾淨:** 腳本註明沿用鎖定後的規則做前瞻實驗(預先登記文件 `PAPER_REVIEW_PREREG.md` 沒有附在程式庫,無法查核)。這組支持的結論是「少改壞」,不支持「更準」。另有一個執行註記:第 2 代 9 個修補候選有 7 個漏掉回傳格式,作者收緊提示後只重生這 7 步,貪心組沒有受影響。

### 5.2 錯題本裡要不要放例題

40 組配對研究(影片未提):

| 版本 | 準確率 | 退化率 | Gain | 新收益保留率 |
|---|---|---|---|---|
| 原候選版 | 66.4% | 27.5% | 34.5% | 100% |
| 完整錯題本(EB-Full) | 68.7% | 6.8% | 16.1% | 46.7% |
| 只給統計(EB-Stats) | 71.0% | 8.4% | 20.1% | 58.2% |

兩點值得記住:

1. **修補不是只修壞的。** 退化大降的同時,新收益也掉了一半上下。
2. **例題未必有幫助。** 在二分類的論文審查上,只給類別統計反而比附 6 個改壞例題更好。作者推測具體稿件讓模型變得更保守。這不代表寫程式的情境也一樣。

### 5.3 改進器層

未見過的 4 個 Peer Review 父代上([8:00](https://www.youtube.com/watch?v=G1yaY4u-vZM&t=470s)):

| 改進器 | 子代準確率(父代 72.5%) | 淨變化 | 超額退化 | 有改動的父代 |
|---|---|---|---|---|
| M0 | 71.3% | −1.3 pp | +5.9 pp | 4/4 |
| 貪心演化 | 72.3% | −0.3 pp | −0.3 pp | 1/4 |
| MEB | 71.8% | −0.8 pp | +0.6 pp | 2/4 |

「砍掉接近 90%」成立,但貪心版的超額退化更低(它幾乎不改),而且三者的子代都沒有超過父代。零樣本遷移到 IMO-Test 的 56.7% 高於父代 53.2% 與 M0 的 54.7%,不過只有 3 個父代,其重跑雜訊 9–16%。作者自己稱這層是小型探索(pilot probe)。

## 6. 社群脈絡

- **Hacker News([8:30](https://www.youtube.com/watch?v=G1yaY4u-vZM&t=500s)):** 對得上的是 Sakana AI [MASS](https://pub.sakana.ai/mass/) 的[討論串](https://news.ycombinator.com/item?id=50048522),裡面有人爭論「改外圍程式算不算自我改進」。要補充一點:MASS 本身**會**用 LoRA 微調共享模型的權重,不只是改 harness。
- **SIM([8:55](https://www.youtube.com/watch?v=G1yaY4u-vZM&t=525s)):** [Self-Improvement Memory](https://arxiv.org/abs/2611.18856) 讓 harness 優化器記住每次修改的理由、預測與實測結果,換模型或換基準時可以接著做。它管的是「修改史不要忘」,ErrorBook-RSI 管的是「這次修改別弄壞舊的」。影片說的 Reddit 討論串未能核實。

## 應用案例

### 案例一:讓 Coding Agent 改程式時分兩本帳

影片示範用 TypeScript + Vitest 做最小版([10:00](https://www.youtube.com/watch?v=G1yaY4u-vZM&t=590s)):`parseQuery` 原有 10 個測試(Stage A),加「重複參數合併成陣列」與 5 個新測試後弄壞 2 個舊的(Stage B),把清單餵回去做最小修補到 15/15(Stage C)。這是示範腳本,不是論文實驗。

下面是本文另寫的比對腳本(用自製假報告跑過)。它補上影片沒做的一步:父版本跑 3 次,把時好時壞的測試分到 `flaky`,不算在 AI 頭上。

```js
// ledger.mjs 用法: node ledger.mjs parent1.json parent2.json parent3.json -- cand.json
import { readFileSync } from 'node:fs';
const load = (f) => new Map(
  JSON.parse(readFileSync(f, 'utf8')).testResults.flatMap((s) =>
    s.assertionResults.map((t) => [t.fullName, t.status === 'passed'])));
const args = process.argv.slice(2);
const cut = args.indexOf('--');
const parents = args.slice(0, cut).map(load);
const cand = load(args[cut + 1]);
const gain = [], loss = [], flaky = [];
for (const name of new Set([...parents.flatMap((p) => [...p.keys()]), ...cand.keys()])) {
  const passes = parents.filter((p) => p.get(name)).length;
  const now = cand.get(name) === true; // 被刪掉或跳過的測試一律算沒過
  if (passes > 0 && passes < parents.length) flaky.push(name);
  else if (passes === 0 && now) gain.push(name);
  else if (passes === parents.length && !now) loss.push(name);
}
console.log(JSON.stringify({ gain, loss, flaky }, null, 2));
process.exit(loss.length ? 1 : 0);
```

```bash
# 父版本(改之前的 commit)跑三次,候選版跑一次
for i in 1 2 3; do npx vitest run --reporter=json --outputFile=parent$i.json; done
npx vitest run --reporter=json --outputFile=cand.json
node ledger.mjs parent1.json parent2.json parent3.json -- cand.json
```

配套規則([11:38](https://www.youtube.com/watch?v=G1yaY4u-vZM&t=688s)):基線鎖定、回歸必測、增損分帳、裁判獨立(測試檔放在 Agent 寫不到的地方)、隨時回滾(每階段獨立 commit)。

修補提示可以這樣寫:

```text
上一版修改弄壞了 loss 清單裡的測試,同時讓 gain 清單裡的測試通過。
只做最小修改:救回 loss,保住 gain。不可修改任何測試檔,不可整段還原到舊版。
```

### 案例二:改 Skill 或系統提示詞

手上有 40 題固定評測,改了一版 Skill 後總分從 30 升到 32。分帳後可能是「新對 7 題、壞掉 5 題」,跟「新對 2 題、壞掉 0 題」完全不同。做法:

1. 舊版 Skill 先跑 3 次,記下本來就會翻盤的題目,估出 ν。
2. 新版跑同一批,列出 G 與 L。
3. L 超過 ν 太多就把壞掉的題目貼回去修一次,修完重跑全部。
4. 保留一批**從沒拿來修補過**的題目做最後驗收。§5.1 的問題就出在用看過的盲測題調規則。

## 附錄:查證紀錄

| 主張 | 影片時間 | 一手來源 | 結果 |
|---|---|---|---|
| 論文 2026-12-10 上 arXiv,哈工大與騰訊 | [0:55](https://www.youtube.com/watch?v=G1yaY4u-vZM&t=45s) | arXiv 2612.16674 | ✅已核實 |
| 只改程式,不改底層權重 | [2:01](https://www.youtube.com/watch?v=G1yaY4u-vZM&t=111s) | 論文 §4、§5.1 | ✅已核實 |
| 改進定位 29.2% → 93.3% | [3:07](https://www.youtube.com/watch?v=G1yaY4u-vZM&t=177s) | Table 1、`audit_replay.py` | ✅已核實(定義見 §2) |
| Gain 10.5% → 16.3%;Loss 20.1% / 17.8%;雜訊 13.0% | [3:20](https://www.youtube.com/watch?v=G1yaY4u-vZM&t=190s) | Table 1 | ✅已核實 |
| 淨變化 −9.6 / −1.5 pp | [3:57](https://www.youtube.com/watch?v=G1yaY4u-vZM&t=227s) | Table 1 | ✅已核實 |
| 「找優化點的積極性翻了三倍」 | [4:06](https://www.youtube.com/watch?v=G1yaY4u-vZM&t=236s) | `audit_replay.py` | ⚠️需修正:是動到目標檔的比例,分母也不同 |
| 一有退化就打回會讓演化停滯 | [4:43](https://www.youtube.com/watch?v=G1yaY4u-vZM&t=273s) | §3.3、`tcrsi_v2.py` | ⚠️需修正:對照組本來就容許雜訊 + 5 pp |
| 救回舊能力且保住新收益才晉級 | [6:36](https://www.youtube.com/watch?v=G1yaY4u-vZM&t=386s) | §4.2、附錄 B | ⚠️需修正:簡化,實際門檻見 §3 |
| IMO-Reserve:+3.6 pp、退化 −2.6 pp、8 勝 2 平 0 負 | [6:58](https://www.youtube.com/watch?v=G1yaY4u-vZM&t=408s) | Table 2、Table 8、`tcrsi_v2.py` | ⚠️需修正:數字相符,但屬事後修正的控制器 |
| Peer Review:退化 −4.0 pp、準確率 +1.7 pp(p=0.1211) | [7:15](https://www.youtube.com/watch?v=G1yaY4u-vZM&t=425s) | §5.2、Table 2 | ✅已核實(作者自報) |
| AST 檢查與 Docker 沙箱 | [7:54](https://www.youtube.com/watch?v=G1yaY4u-vZM&t=464s) | 附錄 B | ✅已核實(論文敘述) |
| 超額退化少接近 90%;IMO 56.7% | [8:00](https://www.youtube.com/watch?v=G1yaY4u-vZM&t=470s) | Table 4 | ✅已核實(限定條件見 §5.3) |
| Meta 層每方案只跑一次三代 | [8:11](https://www.youtube.com/watch?v=G1yaY4u-vZM&t=481s) | §5.4 | ✅已核實 |
| HN 對 Sakana 研究的爭論 | [8:30](https://www.youtube.com/watch?v=G1yaY4u-vZM&t=500s) | HN 50048522、MASS 頁面 | ✅大致對得上(推定是這串);MASS 有微調權重 |
| Reddit 上關於 SIM 的討論 | [8:55](https://www.youtube.com/watch?v=G1yaY4u-vZM&t=525s) | 只核到 arXiv 2611.18856 | ❓未能核實(沒找到該討論串) |
| 程式庫有審計框架與上游補丁,沒有中間程式與日誌 | [9:32](https://www.youtube.com/watch?v=G1yaY4u-vZM&t=562s) | README、檔案清單 | ✅已核實 |
| 各實驗成績可重現 | — | 程式庫缺資料、結果、預先登記文件 | ❓未能核實(未重跑) |

## 相關筆記

- [[self-harness]] — 讓 agent 改自己的 harness,採「不退化才收」的驗收;本文多了修補這一步
- [[harness-learning-proposer-rl]] — 另一條路:用強化學習訓練專門改 harness 的模型
- [[agentic-harness-engineering-observability-evolution]] — harness 自我演化的瓶頸在可觀測性:每次修改都要能驗證預測
- [[skill-doctor-self-improving-agent-loop]] — Agent 改自己的說明書時走 PR、CI 與人工審查
- [[skill-evaluation-four-layer-checklist-google-qq]] — Skill 改版前後要跑對照實驗
- [[rsi-recursive-self-improvement-anthropic]] — RSI 的風險與治理面
- [[tinkerbench-agents-fine-tune-small-models-pareto-lift-why-qq]] — TinkerBench:Agent 自己訓練小模型的評測設計與復現限制
- [[multivac-rsi-layered-self-improvement-racing-replication-why-qq]] — 多層自我改進的復現實驗:上層監督與閘門漏洞

## 來源

- [AI 开始修改自己的代码，结果把旧能力弄丢了？— Why QQ](https://www.youtube.com/watch?v=G1yaY4u-vZM)
- [arXiv 2612.16674:Better at Tasks, Better at Self-Improvement?](https://arxiv.org/abs/2612.16674)
- [zampttt/rsi-recursion-audit](https://github.com/zampttt/rsi-recursion-audit)(2026-12-15 查:2 stars,未附授權)
- [facebookresearch/HyperAgents](https://github.com/facebookresearch/HyperAgents)、[arXiv 2603.19461:Hyperagents](https://arxiv.org/abs/2603.19461)
- [arXiv 2611.18856:Self-Improvement Memory](https://arxiv.org/abs/2611.18856)
- [Sakana AI:MASS](https://pub.sakana.ai/mass/)、[Hacker News 討論串](https://news.ycombinator.com/item?id=50048522)
