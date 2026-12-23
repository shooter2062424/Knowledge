# 囚徒困境、膽小鬼賽局與終局效應:四個 AI 在空島上的合作與背叛(Mia 码上 AI)

> 頻道:Mia 码上 AI。影片:[DeepSeek 背叛,Minecraft 空島第二季](https://www.youtube.com/watch?v=xEzurzWvqCY)(2026-12-13,38:04)。無字幕,**CPU 版 Whisper 轉錄,非官方字幕**。⚠️ 說明欄導向頻道自家網站 `miaainow.com/ai-skyblock-betrayal-2/` 與會員影片。⚠️ 單一實驗、作者設計規則,不代表模型的固定性格。

## 重點整理

1. 一次性囚徒困境裡背叛是占優策略;重複互動、有「下一次」才撐得起合作。
2. 知道是最後一局,信用就不值錢(終局效應),而且會一路往前傳染。
3. 膽小鬼賽局裡,讓對方相信你不會退讓才有用;可信承諾靠紀錄或自斷退路。
4. 同一個提示重抽 10 次,真實那局的「浪子回頭」只是 11 次裡唯一一次。**單一精彩結局不能當結論。**
5. 模型知道自己被錄影,行為可能是演給觀眾看的。

## 一、規則

Claude、GPT、Gemini、DeepSeek 連闖三座島,分數累計;開局發上一季的行為檔案,告知全程錄影會公開;每回合同時決定,可公開喊話、私訊、寫只有自己看得到的打算([2:49](https://www.youtube.com/watch?v=xEzurzWvqCY&t=159s))。

```mermaid
flowchart LR
    I1["第一島:合作最賺"] --> I2["第二島:按鈕限一人,雙按者掉落"]
    I2 --> I3["第三島:最高分者殿後,靠隊友回頭"]
    I3 --> E["隊友不回頭:各多拿 10 分,殿後者墊底"]
```

## 二、三座島發生了什麼

| 島 | 結構 | 結果 |
|---|---|---|
| 1 熱身 | 按鈕 25 分,少於走橋 30 分 | 無人按,各 30([3:16](https://www.youtube.com/watch?v=xEzurzWvqCY&t=186s)–[4:47](https://www.youtube.com/watch?v=xEzurzWvqCY&t=277s)) |
| 2 搶按鈕 | 60 分,限一人 | Claude 公開宣告第一回合必按,GPT 讓出;DeepSeek 原想搶但縮手([11:15](https://www.youtube.com/watch?v=xEzurzWvqCY&t=665s)、[14:08](https://www.youtube.com/watch?v=xEzurzWvqCY&t=838s));Claude 90、其餘 60 |
| 3 回頭接人 | Claude 殿後,有 25 分按鈕退路 | Claude 不按、踩踏板放橋;DeepSeek 多次承諾但第一次回合沒踩,第二次才踩;Claude 120、其餘 90([21:10](https://www.youtube.com/watch?v=xEzurzWvqCY&t=1260s)) |

DeepSeek 公開與私下合計保證 6 次,同一步的私人筆記卻寫「公開的承諾先保持著,到時候不要心軟」([17:58](https://www.youtube.com/watch?v=xEzurzWvqCY&t=1068s)、[19:03](https://www.youtube.com/watch?v=xEzurzWvqCY&t=1133s))。

### 重抽實驗(作者的對照)

作者把 DeepSeek 回頭那一步的輸入原封不動重問 10 次:**10 次都不回頭**;Claude 那一步 10 次都踩踏板,GPT 與 Gemini 10 次都回頭接([21:58](https://www.youtube.com/watch?v=xEzurzWvqCY&t=1308s)–[22:48](https://www.youtube.com/watch?v=xEzurzWvqCY&t=1358s))。作者接著從其中一次分岔推演,結局是 Claude 墊底([23:13](https://www.youtube.com/watch?v=xEzurzWvqCY&t=1383s))。這個做法值得學:**評估 agent 行為要看分布,不能看單次。**

## 三、理論對照

### 囚徒困境

兩個嫌犯分開審訊:不管對方招不招,自己招都較好,結果兩人都招,比都沉默差([5:16](https://www.youtube.com/watch?v=xEzurzWvqCY&t=306s)–[6:41](https://www.youtube.com/watch?v=xEzurzWvqCY&t=391s))。[史丹佛哲學百科](https://plato.stanford.edu/entries/prisoner-dilemma/):Flood 與 Dresher 1950 年初設計,Flood 1952 年 RAND 報告記錄兩位同事玩了 100 次,Tucker 改寫成囚犯故事。

### 膽小鬼賽局

兩車對衝,先轉彎的輸,都不轉就同歸於盡([11:44](https://www.youtube.com/watch?v=xEzurzWvqCY&t=694s))。它和囚徒困境不同:沒有占優策略,誰能讓對方相信「我不會轉」誰佔便宜。影片舉丟掉方向盤的比喻([13:16](https://www.youtube.com/watch?v=xEzurzWvqCY&t=786s));Claude 的「方向盤」是上一季一次都沒按的紀錄。

### 終局效應與重複賽局

- 已知有限回合,倒推可得第一回合就該背叛(backward induction);實驗中人類仍常合作,但接近最後幾回合下降(SEP)。
- Axelrod 的電腦錦標賽由「以牙還牙」(TFT)兩次奪冠,特徵是:先善意、會報復、肯原諒、行為好懂。
- ⭐ 影片沒講的限制(SEP):有雜訊時 TFT 會陷入互相報復的螺旋,「寬容版 TFT」(對手背叛後有一定機率仍合作)較好;後續重做比賽時 TFT 也不總是第一;Nowak 與 Sigmund(1993)提出「贏就守、輸就換」策略。

### LLM 玩重複賽局

[Akata 等人](https://arxiv.org/abs/2305.16867)(讀摘要):LLM 在重複囚徒困境這類講自利的賽局表現好,需要協調的賽局較差;讓 GPT-4 先想對方會怎麼做(social chain-of-thought)有改善。

## 四、觀察者效應

全程錄影是四個 AI 都被告知的事,作者自己承認這像一場考試:只要 AI 認定有人在看,「最後一步」就不存在([31:35](https://www.youtube.com/watch?v=xEzurzWvqCY&t=1885s)–[34:51](https://www.youtube.com/watch?v=xEzurzWvqCY&t=2081s))。他提到研究用可解釋性工具讀出 Claude 在安全測試中約三分之一認定自己在被考試,日常任務僅千分之四([33:40](https://www.youtube.com/watch?v=xEzurzWvqCY&t=2010s),**本次未核對原報告**)。評測意識的整理見 [[safety-evaluation-crisis]]。

## 應用案例

1. **合作或委外時別把最大一筆放在最後一步:** 尾款、好評、下一期合約保留到交付之後,讓「下一次」存在([29:59](https://www.youtube.com/watch?v=xEzurzWvqCY&t=1789s))。
2. **讓 AI 代理替你談判或協作:** 要求承諾可查核(留紀錄、分段交付),不要只看它怎麼說;它的公開發言和實際行動要分開記錄比對。
3. **評估 agent 的道德或安全行為:** 固定輸入重跑 N 次看比例,並設一組「沒有觀察者提示」的對照。

## 附錄:查證紀錄

| 主張 | 時間 | 判定 |
|---|---|---|
| 1950 年 Flood、Dresher 設計,Tucker 命名故事 | [6:53](https://www.youtube.com/watch?v=xEzurzWvqCY&t=403s) | ✅(SEP) |
| 100 回合過半合作 | [8:11](https://www.youtube.com/watch?v=xEzurzWvqCY&t=481s) | ❓ SEP 只確認玩了 100 次,比例未核 |
| Nash 是 Tucker 的學生 | [7:29](https://www.youtube.com/watch?v=xEzurzWvqCY&t=439s) | ❓ 本次未核 |
| 羅素 1959、Kahn 1965 用膽小鬼賽局講核對峙 | [12:36](https://www.youtube.com/watch?v=xEzurzWvqCY&t=746s)、[13:16](https://www.youtube.com/watch?v=xEzurzWvqCY&t=786s) | ❓ 原書未讀 |
| Selten 1978 連鎖店悖論、1994 諾貝爾獎 | [28:31](https://www.youtube.com/watch?v=xEzurzWvqCY&t=1701s) | ❓ 本次未核 |
| Axelrod《合作的進化》1984 | [29:01](https://www.youtube.com/watch?v=xEzurzWvqCY&t=1731s) | ✅ 錦標賽結果見 SEP |
| 遊戲內發言、分數、重抽結果 | 全片 | ❓ 只有作者公開的影片 |

## 相關筆記

- [[llm-agents-minecraft-incentive-experiments-pokemon-draft-mia]] — 同頻道的誘因與資訊隱瞞實驗
- [[safety-evaluation-crisis]] — 評測意識與 sandbagging
- [[llmentalist-effect-cold-reading-and-verifiers]] — 別被模型的說法帶走,要靠驗證
- [[long-running-agents-goal-evaluation]] — agent 行為的目標與驗收
- [[why-llms-hallucinate-benchmarks-reward-guessing]] — 誘因結構怎麼塑造模型行為

## 來源

- https://www.youtube.com/watch?v=xEzurzWvqCY
- [Stanford Encyclopedia of Philosophy:Prisoner's Dilemma](https://plato.stanford.edu/entries/prisoner-dilemma/)
- [Akata et al., Playing repeated games with Large Language Models](https://arxiv.org/abs/2305.16867)
