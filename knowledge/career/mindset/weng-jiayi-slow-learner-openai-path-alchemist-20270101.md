# 學得比別人慢、博士全沒錄取，翁家翌怎麼走進 OpenAI

> **來源影片**：Agent 煉金術士，〈[博士全拒仍進 OpenAI / 學得比別人慢怎麼贏](https://www.youtube.com/watch?v=5Mpvlfkl1G8)〉（2027-01-01，11:23，官方中文字幕；影片標題以頻道頁為準）。
> **一手素材**：[WhynotTV Podcast 訪談](https://www.youtube.com/watch?v=I0DrcsDf3Os)（2026-01-17，自動字幕，可能有聽寫誤差）、翁家翌的部落格回憶錄與技術文章、[履歷頁](https://trinkle23897.github.io/cv/)、GitHub、OpenAI 署名頁。
> 本文只寫上述來源支持的內容。星數為 2027-01-02 查詢值。

---

## 重點整理

主線是：**在別人訂的排名上不占優勢時，去做大家每天會卡住的東西，讓使用者成為成績單。** 這是影片的歸納，翁家翌本人的說法是「要創造自己的評價體系」（訪談 37:11）。

![程式競賽省隊唯一銅牌的影片圖示](assets/weng-jiayi-slow-learner-openai-path-alchemist-20270101/noi-bronze.jpg)

上圖是影片製作的示意圖（0:48），不是原始獎狀或榜單。

```mermaid
flowchart LR
    A["2015 NOI<br/>省隊唯一銅牌"] --> B["清華：公開作業與資料"]
    B --> C["2020 申請季<br/>博士沒錄取，進 CMU 碩士"]
    C --> D["重寫天授<br/>架簽證查詢站"]
    D --> E["2022 加入 OpenAI"]
    E --> F["後訓練 RL 基礎設施"]
    F --> G["2026 Heuristic Learning"]
```

### 1. 學得慢，就提早開始
- 他自述學新東西常要花別人 2 到 3 倍時間，但理解後用得很快（訪談 3:46）。所以初二就讀完高中數學（4:55）。
- NOI2015 他在部落格寫「手抖一下 60 分沒了」，連銀牌也沒了。訪談說福建省隊當年只有他一人是銅牌（12:38）。
- 高三時冒出的想法：人生若是一場遊戲，結算分數是記得你名字的人數（50:54）。他另外說明，想要的是對他人有益的影響力，不等於名氣（52:16）。

### 2. 公開作業：打破資訊差
- 他把自己的作業與蒐集到的資料放上 GitHub，有版權問題的不放；部分學長姐反對（16:19）。
- 現在的 [REKCARC-TSC-UHT](https://github.com/PKUanonym/REKCARC-TSC-UHT) 由多人貢獻，README 寫明繼承自他的專案並刪去侵權內容，約 3.8 萬星。

### 3. 申請博士落空，換掉畢業專題
- 他說「我是對著 PhD 申請的，但只拿到 Master」，自認暑研沒做出論文是不利因素（32:49 起）。
- [申請回憶錄](https://trinkle23897.github.io/posts/application/)記載：十連拒之後，2020-02-28 收到 CMU MCDS（授課型碩士）錄取。
- [大四回憶錄](https://trinkle23897.github.io/posts/thu-4th-year/)：想了兩天，畢業專題改成重寫天授。原版天授是實驗室 2018 年就有的 TensorFlow 平台，**名稱不是這次才取的**。

![影片用十二扇門表示十二個博士班沒有錄取](assets/weng-jiayi-slow-learner-openai-path-alchemist-20270101/phd-zero-offer.jpg)

（影片示意圖，3:00。「12 個」這個數字本文未能核實。）

### 4. 兩個從自己需求出發的工具
| 工具 | 起因 | 結果（出處） |
|---|---|---|
| [天授 Tianshou](https://github.com/thu-ml/tianshou) | 讀 RLlib 一個月仍不知道怎麼改 | 約兩週寫出第一版；他說抽象對了，一個演算法不到 20 行（訪談 43:33）。約 1.1 萬星 |
| [tuixue 簽證查詢站](https://github.com/Trinkle23897/tuixue.online-visa) | 2020-03 看到仲介傳的最早預約時間圖 | 當晚上線，初版爬蟲要手動輸入驗證碼、一天更新兩次；到 2020-06 累計訪問 200 萬以上 |

他在大四回憶錄引了「淘金不如賣鏟子」，訪談裡仍說自己比較喜歡賣鏟子（67:23）。

### 5. 求職：把 GitHub 當作差異化
- 他的指導老師提出三個指標：論文、比賽名次、三位數星的 GitHub repo（37:26）。他選擇重押第三項，同時保留論文與比賽成績。
- [找工回憶錄](https://trinkle23897.github.io/posts/job-application/)：約投近 100 家公司，offer 比例約 10%。不看薪水時排序是 FAIR > Nvidia Research 與 OpenAI > MSR；訪談說 FAIR 因流程問題沒給 offer（58:07）。
- 訪談中他回憶，John Schulman 出一道三小時的題目，他兩小時做完、現場修掉一個 bug；事後詢問，Schulman 認為他 GitHub 很漂亮、工程能力對任何專案都有幫助（59:47 至 60:47）。這是當事人轉述。

### 6. 在 OpenAI 做什麼
- 2022 年 7 月加入後訓練團隊，工作是大規模 RL 的分散式訓練基礎設施（履歷）。
- 他說 ChatGPT 上線時 3.5 仍用舊 infra，新 infra 先用在 GPT-4；GPT-4 的訓練 infra 中有 Greg Brockman 寫的部分（訪談 75:40、84:18）。
- GPT-4 署名頁列他為 RL Infrastructure author；GPT-4o 署名頁列三位 post-training infrastructure leads，他是其中之一。
- 他自述發布前對 ChatGPT 感覺普通，團隊預期可能只有一兩萬使用者（76:17、78:53）。
- 他認為強 infra 的價值在於提高單位時間迭代次數，例如從每週 30 次到 300 次（80:44）。

![訪談中談迭代次數與成功率](assets/weng-jiayi-slow-learner-openai-path-alchemist-20270101/interview-iteration.jpg)

（9:55 影片畫面，原片 WhynotTV Podcast。「成功率與迭代次數成正比」是他的觀點，訪談沒有附數據。）

### 7. 2026：讓 AI 改程式來學習
[Beating Neural Nets with Code](https://trinkle23897.github.io/beating-neural-nets/)（2026-12-24）把「看回饋、直接改策略程式碼」稱為 Heuristic Learning。本庫 [[harness-learning-proposer-rl|Harness Learning 筆記]]提過他前一篇 Learning Beyond Gradients。

| 實驗 | 作者回報的結果 | 讀的時候要注意 |
|---|---|---|
| 模擬靈巧手轉筆 | 365 bytes Python，1,024 次成功 89.2% | 只在模擬中；內容是編碼過的 8 組姿勢；和 Unitree 網路的 6.9% 比較時任務設定不同 |
| 19 路圍棋 | 6.3 Astra 直接下 32 盤贏 6 盤；改寫 300 輪後的程式 512 盤贏 384 盤（75%） | 對手是 Pachi 500 |
| ImageNet-1K | Top-1 66.0%，高於 AlexNet 56.5%，低於 ResNet-18 69.8% | Fisher Vector 加 ridge regression；不用神經網路與梯度下降，但程式由大型模型撰寫 |

![模擬機器手轉筆與 365 位元組程式](assets/weng-jiayi-slow-learner-openai-path-alchemist-20270101/pen-365-bytes.jpg)

他的推測（不是結果）：第一個 AGI 仍會是神經網路，之後可能由它寫出不依賴神經網路的 AGI。

---

## 數據與查證

| 主張 | 影片時間 | 判定 | 依據 |
|---|---|---|---|
| 省隊唯一銅牌、其餘銀牌以上 | 0:43 | 已核實（當事人自述） | 訪談 12:38 |
| 全國得獎 216 人、排第 139 | 0:49 | 未能核實 | 所讀來源沒有這兩個數字 |
| 手滑少 60 分 | 0:55 | 已核實（自述） | [NOI2015 回憶](https://trinkle23897.github.io/posts/my-senior-high-school/) |
| 學東西要花 2 到 3 倍時間、初二學完高中數學 | 1:01 | 已核實（自述） | 訪談 3:46、4:55 |
| 「老師」要求下架原版、刪侵權內容 | 2:29 | 部分 | README 證實刪去侵權內容；老師要求一事未能核實 |
| 作業庫 38,242 星、天授 11,141 星 | 2:34、4:02 | 已核實 | GitHub API：38,248、11,147 |
| 列 12 個博士班、全沒錄取 | 2:53 | 「沒拿到博士」已核實；「12」未能核實 | 訪談 33:38；回憶錄的選校清單混有碩士與博士，本文無法確定算法 |
| 2020-02 CMU 碩士錄取、想兩天改畢專 | 3:11 | 已核實 | 申請回憶錄、大四回憶錄 |
| 重寫後「取名叫天授」 | 3:52 | 需修正 | 實驗室原版天授早已存在，他重寫並覆蓋 |
| 簽證站當晚上線、手動更新 | 4:19 | 已核實（細節：有爬蟲，驗證碼手動） | 大四回憶錄 |
| 約三個月累計 200 萬次訪問 | 4:37 | 已核實（自述） | 大四回憶錄（2020-06） |
| 2021 年底開始找工作，一週投近 100 家 | 4:47 | 需修正 | 8、9 月起已投約 15 份；「一週近百家」是 12 月 |
| 約一成錄取 | 4:52 | 已核實（自述） | 找工回憶錄 |
| 幻方給 offer（後來的 DeepSeek 相關） | 4:58 | 已核實（自述） | 訪談 57:19 |
| 2022-03 選定 OpenAI；DeepSeek 2023 成立 | 5:24 | 未能核實 | 所讀來源沒有確切決定月份，也未查 DeepSeek 成立資料 |
| Schulman 面試三小時題、看重 GitHub | 5:57 | 已核實（當事人轉述） | 訪談 59:47 起 |
| 上線版 ChatGPT 用舊訓練系統，新系統先用於 GPT-4 | 7:09 | 已核實（自述） | 訪談 75:40、84:18 |
| GPT-4、GPT-4o 署名角色 | 7:28 | 已核實 | [GPT-4](https://openai.com/contributions/gpt-4/)、[GPT-4o](https://openai.com/gpt-4o-contributions/) 署名頁 |
| OpenAI 6 個頁面共出現名字 10 次 | 8:05 | 已核實 | 抓取 6 頁，可見文字合計 10 次 |
| 365 bytes、約九成成功、沒有神經網路 | 8:24 | 已核實為作者回報；未重現 | 部落格 |
| 圍棋 19% 到 75% | 8:53 | 已核實為作者回報 | 起點是 32 盤贏 6 盤（18.75%） |
| ImageNet 66%，勝 AlexNet、輸 2015 年網路 | 9:13 | 已核實為作者回報；未重現 | 部落格 |
| 半年前想像不出純程式解 ImageNet | 9:07 | 已核實 | [Learning Beyond Gradients](https://trinkle23897.github.io/learning-beyond-gradients/)（2026-05-07） |
| 迭代越多，成功率線性上升 | 9:41 | 僅為觀點 | 訪談 80:06，無數據 |

## 延伸

- 他對公司與博士的建議很直接：目標是進工業界，讀博士「浪費生命」（62:11）。這是他個人在 RL 基礎設施路線上的經驗，不能直接套到所有領域。他申請時的回憶錄也顯示，他當時手上已有期刊與會議論文（TCAD 一作、IJCAI 共一），並不是「沒有學術成績只靠 GitHub」。
- 他也承認自己本科時沒有完全擺脫 GPA 與「博士比碩士好」的氛圍（34:30、37:11）。
- 天授的維護：他認為程式一致性比人多重要，交棒後出現一些腐化，但可以接受（47:24 至 48:05）。他在 2022 年 8 月意識到學界 RL 多在玩具任務上過擬合後，逐步停止天授開發（72:04）。
- 一手連結：[訪談](https://www.youtube.com/watch?v=I0DrcsDf3Os)、[部落格首頁](https://trinkle23897.github.io/)、[EnvPool](https://github.com/sail-sg/envpool)、[轉筆與 ImageNet 程式碼](https://github.com/Trinkle23897/beating-neural-nets)（本文未閱讀其原始碼）。

## 應用案例

**案例 1：團隊裡找「每天都卡住」的點。** 假設你是新進工程師，排名比不過資深同事。列出同事一週內重複抱怨的三件事（例如環境建置要半天、測試資料要手動湊），挑自己也會遇到的一件，先做能用的最小版。仿照簽證站：第一版可以有手動步驟，但要先解決問題。兩週後用「幾個人在用、省了多少時間」檢查，而不是看程式寫得多漂亮。

**案例 2：求職時的差異化。** 假設你沒有頂尖學歷，可挑一個與目標職缺吻合的開源工具持續維護：寫清楚文件、回覆 issue、保留使用者回饋。履歷上寫可點開查證的事實（使用人數、issue 處理紀錄）。他自己也指出風險：有些招募者不看 GitHub，所以要同時多投。

**案例 3：縮短回饋迴圈。** 假設一次實驗要跑一天，先花時間做 5 分鐘能跑完的小型評測集，讓每天可以試很多次。前提是評測結果正確；他在訪談中強調的是「正確的 infra」加快速迭代（65:41）。

注意倖存者偏差：公開作品沒人用的例子不會出現在這類故事裡。

## 附錄：查證紀錄

- 已讀：影片字幕全文與說明欄；訪談自動字幕（讀取開頭至約 66 分、74 至 84 分段落，未讀完全部）；部落格 Beating Neural Nets 的相關段落；回憶錄（申請、找工、NOI2015、大四、研二下相關段落）；首頁與履歷頁；GitHub API 與兩個作業庫 README；OpenAI 六個頁面（以姓名比對）。
- 知乎回答回傳 403，未改用其他方式取得。
- 截圖 4 張取自影片；第一次抓取回傳 403，重試一次成功。
- 未重現任何實驗。

## 相關筆記

- [[designing-your-life-three-methods-good-time-journal-odyssey-prototype-weisway-20270102]](不知道自己要什麼時的三個生命設計方法)
- [[harness-learning-proposer-rl]]：用強化學習訓練改程式的模型，文中對照他的 Learning Beyond Gradients
- [[lisa-su-mit-commencement]]：主動挑難題解決的職涯觀
- [[google-tech-lead-three-lessons-tradeoffs-context-impact]]：從影響力角度看工程工作
- [[leetcode-0-to-200-grinding-experience]]：求職準備的另一條路
- [[everyone-uses-ai-polished-work-how-companies-tell-who-is-good-alchemist]]：公司如何分辨實力

## 來源

- [影片：Agent 煉金術士](https://www.youtube.com/watch?v=5Mpvlfkl1G8)
- [WhynotTV Podcast #4 翁家翌訪談](https://www.youtube.com/watch?v=I0DrcsDf3Os)
- [Beating Neural Nets with Code](https://trinkle23897.github.io/beating-neural-nets/)
- [Learning Beyond Gradients](https://trinkle23897.github.io/learning-beyond-gradients/)（僅讀 ImageNet 相關段落）
- [翁家翌首頁](https://trinkle23897.github.io/)、[履歷頁](https://trinkle23897.github.io/cv/)
- [申請回憶錄](https://trinkle23897.github.io/posts/application/)、[找工回憶錄](https://trinkle23897.github.io/posts/job-application/)、[NOI2015 回憶](https://trinkle23897.github.io/posts/my-senior-high-school/)、[大四回憶錄](https://trinkle23897.github.io/posts/thu-4th-year/)、[研二下學期](https://trinkle23897.github.io/posts/cmu-2nd-year-part2/)
- [REKCARC-TSC-UHT](https://github.com/PKUanonym/REKCARC-TSC-UHT)、[THU-CST-Cracker](https://github.com/Trinkle23897/THU-CST-Cracker)、[tianshou](https://github.com/thu-ml/tianshou)、[tuixue.online-visa](https://github.com/Trinkle23897/tuixue.online-visa)
- OpenAI 署名與發布頁：[ChatGPT](https://openai.com/index/chatgpt/)、[GPT-4](https://openai.com/contributions/gpt-4/)、[GPT-4o](https://openai.com/gpt-4o-contributions/)、[o1](https://openai.com/openai-o1-contributions/)、[Operator](https://openai.com/index/introducing-operator/)、[GPT-4.5](https://openai.com/index/introducing-gpt-4-5/)
