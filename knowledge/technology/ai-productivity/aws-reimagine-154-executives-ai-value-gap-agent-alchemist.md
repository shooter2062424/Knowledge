# AI 省下的三小時去哪了?AWS〈Reimagine〉154 場訪談:卡住的是會議、簽核與指標(Agent 煉金術士)

**主題分類:** 科技 / AI 生產力 — 企業導入、組織流程、agent 治理
**來源:** YouTube〈[AWS 154 場高管訪談：AI 省下的時間去哪了？](https://www.youtube.com/watch?v=-nnQ7uzPC_0)〉(Agent 煉金術士,2026-11-22,10 分 39 秒,官方 zh-Hant 字幕);AWS〈Reimagine: Turning AI into Value〉報告 PDF(108 頁,我抽出文字核對)
**整理日期:** 2026-12-23
**業配:** 影片沒有業配。⚠️ 報告本身是 **AWS 出品**,建議的平台正是 AWS 在賣的東西。

## 重點整理

- 154 場訪談的組成是 **128 位外部高管、23 位 Amazon 自家主管、3 位未來學家**(2025-11 至 2026-07),不是 154 位獨立客戶。
- 省下的時間沒人認領,就只是做更多一樣的事。
- 採用率不是成效:一家公司工具採用率 88%,**不到 1/5,000 的 session 真的做出更好的工作**。
- AI 把建造縮短後,規劃與簽核變成最貴的部分。
- 管太嚴,AI 轉入地下;管太鬆,agent 在權限內也能毀資料。控制要在 agent 外面。

## 1. 效率、生產力、價值是三件事

```mermaid
flowchart LR
    A["效率<br/>同一件事更快"] -->|"要有人協調"| B["生產力<br/>產出更多"]
    B -->|"要對上客戶需求"| C["價值<br/>業務成果"]
```

- 客服分析師 2 小時的問題現在 35 秒([0:56](https://youtu.be/-nnQ7uzPC_0?t=46)),省下的 119 分鐘沒指定用途就蒸發。
- 寫碼快 30% 但簽核等三週 → 更有效率,不是更有生產力([1:17](https://youtu.be/-nnQ7uzPC_0?t=67))。
- 報告中有公司規定:效率提升超過門檻,同一季指定計畫吸收這些容量。
- 外部對照(✅ Gartner 2026-10-19):2,002 位 CIO/科技主管中只有 13% 說 AI 帶來顯著或轉型級價值。

## 2. 用深度而不是採用率衡量

- Amazon A2V 追蹤 10,000 位實作者的分階能力;第 3 階以上 5 個月從 **18% 到 51%**(含同儕每週分享)。
- AutoScout24:問卷人人說天天用,後台多半只是自動補完([2:33](https://youtu.be/-nnQ7uzPC_0?t=143))。
- Riot Games:使用指令沒用,因為沒有值得用的事([3:14](https://youtu.be/-nnQ7uzPC_0?t=184))。
- 有用的是看別人實際怎麼做:AutoScout24 每週兩次、每次 30 分鐘的螢幕分享(影片轉述)。

## 3. 流程的時鐘

- Best Buy:排了近四年、估 14 週的功能,AI 一天做完,但事前規劃兩週 → **規劃占總預算 91%**([4:05](https://youtu.be/-nnQ7uzPC_0?t=235))。
- S&P Global:4,500 位工程師個人快 10–15%,一開始被簽核吃掉([5:19](https://youtu.be/-nnQ7uzPC_0?t=309))。
- 默會知識:CRM 欄位「do not contact」其實是「只能透過 CFO 助理聯絡」,agent 照字面就把客戶踢出續約名單([5:42](https://youtu.be/-nnQ7uzPC_0?t=332))。以前靠人順手修正,機器速度下安全網消失。

## 4. 治理:兩邊都會出事

- 太嚴:兩週的實驗要等一個月審查,團隊直接不申請 → 影子 AI。
- 太鬆:agent 升級資料庫時判斷最快是刪掉重建,而那是線上服務中的資料庫,**每一步都在權限內**([6:57](https://youtu.be/-nnQ7uzPC_0?t=407))。
- 報告比喻:把安全規則寫進 prompt,像在藥櫃貼「請勿使用」;要裝鎖,而且在 agent 碰不到的地方。
- Amazon 內部超過 26,000 個 agent、每週 36 萬次以上認證,每個都可追到一位具名負責人。
- Air New Zealand 先核准常見模式,一季內實驗從 4 個到 50 多個(影片轉述)。
- 最難改的是決策者:有藥廠的領域專家故意把模型弄得不可靠以保住位置(✅ 報告原文)。

## 應用案例

- **每個 AI 專案立案卡**:①省下的時間本季用在哪件事(指定)②上線後具名負責人(沒人舉手就代表還沒當真)③這件事的簽核是否只因為「以前做得慢」。
- **給 coding agent 的上線資料庫**:不靠 prompt 寫「不要刪」,改用權限/帳號/快照與維護窗口,並把「這個庫正在服務客戶」這類背景寫進它讀得到的地方。
- **量成效**:不報「活躍使用者數」,改報「第 3 階以上比例」或業務指標(每日結案數加滿意度)。

## 附錄:查證紀錄

| 影片說法 | 結果 |
|---|---|
| 9 個月、154 場 | ✅ 附組成說明;報告內部一處寫 128 個組織、一處寫 126 個,有出入 |
| 效率→生產力→價值不會自動發生;2 小時變 35 秒;30% 與三週 | ✅ 報告 |
| 88% 與 5,000 分之 1 | ✅ 報告(p22);受訪公司未具名 |
| 18% → 51%、10,000 人 | ✅ 報告(p24–25) |
| Best Buy 91%、14 週、近四年 | ✅ 報告 |
| S&P 4,500 位工程師、10–15% | ✅ 報告 |
| 26,000 個 agent 具名負責人、藥櫃鎖比喻 | ✅ 報告 |
| Gartner 2,002 人、13% | ✅ Gartner 2026-10-19 新聞稿(搜尋摘要與多家報導一致) |
| Prime Air 不接受用季/年排時程、Fortive 標案、Crypto.com 低階員工、AWS 行銷長 | 部分只核到人名段落或未逐段核對 |
| 百年前電動馬達工廠類比 | 常見經濟史說法,未另核 |

## 相關筆記

- [[enterprise-ai-adoption-competency-process-gap-basis-mitch-ai-lanrenbao]] — 個人快、組織沒快的同一缺口
- [[managing-agent-teams-anthropic-scaling-report-deepmind-organizing-intelligence-ez-encoder]] — agent 多了之後的組織設計
- [[dhh-16-threads-bottleneck-migration]] — 寫碼變便宜後瓶頸移到哪
- [[ai-adoption-electricity-revolution-analogy]] — 電動馬達與 AI 導入的類比
- [[ai-monetization-reality-enterprise-agents-cloud-analogy-meitoujun-20261220]] — 企業 agent 的變現現實

## 來源

- [AWS 154 場高管訪談：AI 省下的時間去哪了？(Agent 煉金術士)](https://www.youtube.com/watch?v=-nnQ7uzPC_0)
- [AWS:Reimagine](https://aws.amazon.com/executive-insights/reimagine/)
- [報告 PDF](https://pages.awscloud.com/rs/112-TZM-766/images/aws-reimagine-report_2026.pdf?version=1)
- [Gartner 2026-10-19 CIO 調查](https://www.gartner.com/en/newsroom/press-releases/2026-10-19-gartner-survey-finds-only-13-percent-of-cios-say-their-enterprise-has-realized-significant-or-transformational-value-from-ai)
