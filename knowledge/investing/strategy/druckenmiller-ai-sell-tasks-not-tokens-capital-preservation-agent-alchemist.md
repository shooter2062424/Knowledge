# Druckenmiller:看不清未來 12 個月就不下注,但 AI 實驗室下一步是「賣任務不賣 token」(Agent 煉金術士)

**主題分類:** 投資 / 策略 — 部位管理、AI 商業模式
**來源:** YouTube〈[不賣 token 改賣任務：Druckenmiller 看到的 AI 下一步](https://www.youtube.com/watch?v=3O6Ncr3UpWQ)〉(Agent 煉金術士,2026-11-21,11 分 23 秒,官方 zh-Hant 字幕);原訪談〈[Stan Druckenmiller on AI, Markets and the Next Ten Years](https://www.youtube.com/watch?v=6r3D-CMJkuI)〉(iConnections TomorrowX,奧斯汀;我讀了英文自動字幕)
**整理日期:** 2026-12-23
**業配:** 無。⚠️非投資建議。受訪者的部位與觀點是他個人在某一天的狀態。

## 重點整理

- 他說 50 年來「對 12 個月後最看不清的一次」:**不做多也不做空**股票(部位大致打平,有一些多空混雜),只留少量美元部位,以保本為先。
- 看得清時下大注,看不清就幾乎不玩;以損益表(P&L)而不是 VaR 當訊號。
- 十年級預測很敢給機率;短期看不清不代表沒有看法。
- AI 基礎設施可能不再是主引擎,他找**應用**,並認為最有意思的應用可能是 AI 實驗室自己:不再公開發布模型,改賣任務,資安是最明顯的起點。

## 1. 從一月到十一月翻轉

他在年初看多:聯邦資金利率 3.5%、市場預期再降息、原物料(含銅)創高、信用利差很窄、Claude Code 讓圈內看到 AI 加速。到訪談時:聯準會在升息、原物料見頂(他放空銅)、市場寬度高點在 8/14、信用利差擴大([2:03](https://youtu.be/3O6Ncr3UpWQ?t=113) 起;原訪談約 [4:00](https://youtu.be/6r3D-CMJkuI?t=230) 起)。他另提到 2027 下半年經濟可能令人失望(影片沒講)。

## 2. 四個可搬用的做法

| 做法 | 原話重點 |
|---|---|
| 看不清就縮手 | 這段休息可能 2 天也可能 6 個月([3:03](https://youtu.be/3O6Ncr3UpWQ?t=173)) |
| 看 P&L 不看 VaR | 部位不照預期相關就開始減;危機時相關性失效([3:21](https://youtu.be/3O6Ncr3UpWQ?t=191)) |
| 手感冷打短打 | 冷的時候小部位換資訊,打擊率回升才加大([3:55](https://youtu.be/3O6Ncr3UpWQ?t=225)) |
| 先投資再研究 | 用約 15% 的資訊先下「看錯會痛」的注,研究團隊 2–3 週後決定加碼或砍掉([4:29](https://youtu.be/3O6Ncr3UpWQ?t=259)) |

他也說 2000 年 1 月賣掉 Nasdaq 後因 FOMO 在最高點買回,「沒學到什麼,我本來就知道」(原訪談,影片沒收)。

## 3. 賣任務

```mermaid
flowchart LR
    T["按 token 收費<br/>價格跟著賣方成本走"] -->|"同級能力價格每年約掉 10 倍"| X["容易比價與替換"]
    K["按任務收費<br/>價格跟著客戶省下的價值走"] --> M["成本下降<br/>價差留給賣方"]
    K --> S["資安:漏洞可重跑驗證<br/>最容易包成任務"]
```

- token 通縮:a16z 估同等能力(MMLU 42)從 2021-11 GPT-3 的 60 美元/百萬 token 到 2024-11 的 0.06 美元(✅ 原文,他們自己說方法不完美)。
- 已有按結果收費的例子:Intercom 的 Fin 每個「outcome」0.99 美元(✅ 官方價目;outcome 包含客戶沒再追問等情形,不是嚴格的「解決」)。
- 資安素材(影片整理):
  - Anthropic 2025-11 揭露一起攻擊,高度確信為中國國家支持團體,約 30 個目標,AI 執行約 80–90%(✅)。
  - Project Glasswing(2026-04-07):Mythos Preview 只給夥伴,明言不打算一般發布;官方寫「thousands of high-severity vulnerabilities」(✅);影片說的「約 50 夥伴、一萬多漏洞」未能核實。
  - Claude Code Security(2026-02-20)公布當天 CrowdStrike、Cloudflare 各跌約 8%(✅ Bloomberg 數字,經搜尋)。
- 影片自己給的平衡:今天實驗室收入主要仍靠 token,資安廠仍是合作夥伴,責任歸屬未定、修補仍需人核准。比較精確的說法是**已經把 token 包成任務,但計價仍按 token**。

## 應用案例

- **部位規則化**:寫下「三件事翻轉就降部位」(利率方向、信用利差、市場寬度),每季打勾,不靠感覺。
- **先投資再研究的小版**:任何新主題先用「虧光也只影響總資產 1%」的部位,設 3 週研究期限,到期只能加碼、維持、清掉三選一。
- **做 AI 服務報價**:能用「修好一個漏洞/處理一張客服單」計價的,優先選可重跑驗證的任務,否則會落入「結果算不算完成」的爭議。

## 附錄:查證紀錄

| 影片說法 | 結果 |
|---|---|
| 不做多不做空、保本、「auto reply」、P&L 不用 VaR、冷熱手感、invest then investigate 約 15% | ✅ 原訪談自動字幕 |
| 賣任務不賣 token、資安、癌症/核融合/太空資料中心機率 | ✅(核融合 20%、太空資料中心至少 70%、癌症十年內可控) |
| Gavin Baker 那通 Zoom | ✅ 原訪談提到 ChatGPT 後約一個月;**買 Nvidia 的加碼順序(影片引今年一月另一訪談)未讀** |
| 聯準會九月升息至 3.75–4% | 訪談只說在升息;本庫其他筆記記 10 月維持 3.75–4% |
| GPT-3 60 美元 → 0.06 美元 | ✅ a16z;時間點是 2024-11,影片說「三年後」一致 |
| OpenAI 財務長、Anthropic 公開說明書的「每任務成本」、前 5% 花費 20 倍、79% 營收按 token | **未能核實**(本次未讀 S-1 原文段落) |
| OpenAI Codex Security、DeepMind CodeMender | 本次未另核 |

## 相關筆記

- [[us-stocks-2018-analog-december-fed-warsh-meitoujun-20261129]] — 同期升息環境下的另一套框架
- [[trading-math-expectancy-variance-risk]] — 下注大小與期望值的數學
- [[cybersecurity-ai-agent-identity-platformization]] — AI agent 對資安公司的影響
- [[commanding-heights-ai-moat-distribution-payment-rails-agent-alchemist]] — token 通縮下利潤留在哪
- [[anthropic-s1-ipo-claude-code-unit-economics]] — 實驗室現在怎麼收錢

## 來源

- [不賣 token 改賣任務：Druckenmiller 看到的 AI 下一步(Agent 煉金術士)](https://www.youtube.com/watch?v=3O6Ncr3UpWQ)
- [原訪談(TomorrowX)](https://www.youtube.com/watch?v=6r3D-CMJkuI)
- [a16z:LLMflation](https://a16z.com/llmflation-llm-inference-cost/)
- [Fin 價目](https://fin.ai/pricing)
- [Anthropic:揭露 AI 主導的間諜行動](https://www.anthropic.com/news/disrupting-AI-espionage)
- [Anthropic:Project Glasswing](https://www.anthropic.com/glasswing)
- [Bloomberg:Claude Code Security 與資安股](https://www.bloomberg.com/news/articles/2026-02-20/cyber-stocks-slide-as-anthropic-unveils-claude-code-security)(僅見搜尋摘要)
- 影片說明欄另列 Morgan Stanley〈Invest, then investigate〉 https://youtu.be/z_pk4eBDaLA (未看)
