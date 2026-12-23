# 0 追蹤也能被看到:Threads 怎麼挑貼文,以及照 Meta 建議改寫(Agent 煉金術士)

> **來源影片:** Agent 煉金術士〈[0 追蹤也能破萬？Threads 負責人教大家貼文怎麼爆紅](https://www.youtube.com/watch?v=3U1VEv8Y-kA)〉,12:23,2026-12-23。繁中字幕(帶時間),未看畫面;時間點連結提前 10 秒。
> **立場:** 說明欄未見業配或聯盟連結;片尾為頻道自我推廣。
> **查證做法:** 讀 [Meta 官方說明(2026-12-07)](https://about.fb.com/news/2026/12/how-to-make-your-posts-go-further-on-threads/)、[Meta Transparency Center 的 Threads 動態 AI 系統卡](https://transparency.meta.com/features/explaining-ranking/ig-threads-feed/)(標示 2026-12-14 更新)、[Buffer 回覆研究](https://buffer.com/resources/replying-to-comments-boosts-engagement/),以及 TBPN 訪談的[第三方摘要](https://tbpn-digest.vercel.app/story/2026-02-13/connor-hayes-on-threads-dear-algo-feature-creator-strategy-and-why-taste-is-the-word-of-2026)(訪談原片字幕抓取遭 429,未讀原片)。

## 重點整理

- Threads 沒有一份大家共用的排行:每人每次打開,從**幾千則**候選裡看到平均**幾十則**。
- AI 先依興趣訊號抓候選,再**預測**你會做什麼(按讚、回覆、分享、追蹤、停留、滑過、檢舉等),綜合排序。
- **早期表現**影響是否推給更多人;多早算早期,Meta 沒說。
- **回覆本身也是貼文**,可以推給沒追蹤你、也沒追蹤原作者的人。
- Meta 明講:**不保證任何一則貼文的觸及人數。**

```mermaid
flowchart LR
    A["幾千則候選"] --> B["依訊號收斂<br/>追蹤、興趣、相似貼文、社群"]
    B --> C["預測反應<br/>讚、回覆、停留、滑過..."]
    C --> D["排序後的幾十則"]
    D --> E["早期反應"]
    E -->|"好"| F["推給更多人"]
    E -->|"跳過、不感興趣、靜音"| G["較少出現"]
```

## 1. AI 在猜什麼([2:22](https://www.youtube.com/watch?v=3U1VEv8Y-kA&t=132s))

系統卡列出 10 項預測,每項附輸入訊號。對發文者最有用的幾個:

| 預測 | 系統卡列出的部分訊號 |
|---|---|
| 會不會滑過 | 過去 15 分鐘滑過 / 看過哪些帳號;過去一小時看了幾則 |
| 會看多久 | 過去 15 分鐘滑過 / 看過哪些帳號;貼文會出現在動態的位置 |
| 會不會打開分享選單 | **過去一週有多少未追蹤作者的人按讚**、總按讚數、過去一個月大家快速滑過的頻率 |
| 會不會回覆 | 你過去一週回覆數、你怎麼回應該帳號貼文下的回覆 |

影片說的「看過去 15 分鐘」與「陌生人的讚算在分享預測」([5:06](https://www.youtube.com/watch?v=3U1VEv8Y-kA&t=296s))都和系統卡一致。注意官方只把後者列在分享那一項,影片也如實說了。

## 2. 時效與使用者控制

- Threads 負責人 Connor Hayes 2 月受訪:超過 **3 天**的貼文不再推薦給沒追蹤你的人([5:38](https://www.youtube.com/watch?v=3U1VEv8Y-kA&t=328s))。第三方摘要有相同內容;Meta 12 月的兩份文件**沒有寫這條**,且是 2 月的說法,可能已調整。同一訪談描述的機制是「先抽樣給一小批人,表現好再擴大」,樣本小時誤差大,要跑幾輪。
- 看的人可以用「不感興趣」、Dear Algo / Your Algo、隱藏字詞自己調整([7:50](https://www.youtube.com/watch?v=3U1VEv8Y-kA&t=460s))。所以只讓人停下來不夠,**看完覺得煩**會害你的下一則。

## 3. Meta 的三個建議與改寫([8:30](https://www.youtube.com/watch?v=3U1VEv8Y-kA&t=500s))

三個建議(說自己的觀點、認真回覆、寫得具體)是 Meta 原文;下列改寫是**影片自編的示範**,沒有成效數據。

| 建議 | 原本 | 改寫 |
|---|---|---|
| 自己的觀點 | 冬季新品上市,歡迎來店品嚐! | 我把冬季拿鐵的糖減一半,賣了三天。熟客說終於喝得到咖啡味,也有兩個人問是不是忘了加糖。你喝拿鐵要甜還是不甜? |
| 認真回覆 | 同意樓上+1 | 帶水杯。我第一天公司只有紙杯,主管還以為我是訪客。另外帶本小筆記本,第一週會聽到很多縮寫。 |
| 具體 | 今天畫的圖,大家喜歡嗎? | 畫貓毛以前一根根畫,一張 6 小時;現在鋪三塊深淺再補 20 根線,2 小時。畫動物的人怎麼畫毛?(加主題標籤) |

Meta 另外建議用相關社群或主題標籤,話題熱的時候就發。

## 應用案例

影片的一週行動表([10:13](https://www.youtube.com/watch?v=3U1VEv8Y-kA&t=603s),一天約 20 分鐘):

1. 週一:選一個真懂的主題與社群;抄下最近 5 則瀏覽數,**取中位數**當起點(避免一則爆文拉高)。
2. 週二、週四:各回 3 則別人當天的貼文,每則給一個細節、一次經驗或不同觀點。
3. 週三、週五:自己各發一則,當天回覆留言者。
4. 週日:貼文比貼文、回覆比回覆;有人看沒人回,下一則結尾問一個一句話能答的問題。連兩週低於起點就把主題縮小(「咖啡」改「在家修咖啡機」)。

情境:做小型軟體工具的人,與其發「我的工具上線了」,不如寫「我把匯出功能從 40 秒改到 3 秒,卡在哪一步」,並到相關社群回別人的同類問題。(數字為舉例。)

⚠️ 一週兩三則的樣本很小,瀏覽數波動大,**不能據此判定某種寫法有效**;這是起步習慣,不是實驗。

## 附錄:查證紀錄

| 影片說法 | 結果 |
|---|---|
| 幾千則候選、平均看幾十則;回覆可推給非追蹤者;早期表現有影響 | **已核實**(Meta 12/7) |
| 10 項預測、15 分鐘與一小時訊號、非追蹤者的讚 | **已核實**(系統卡) |
| Buffer 超過 128,000 則:作者有回覆的貼文互動高約 42% | **已核實**(Buffer 原文;相關性,非因果) |
| 3 天後不再推薦給非追蹤者;LLM 能認出車款、品牌、產地 | **僅第三方摘要相符**,未讀原片 |
| Metricool:粉絲 2,000 以下帳號每則平均約 761 次瀏覽 | **未能核實**(公開頁面沒有此數字,完整報告需填表下載) |
| 雅房貼文約 27 萬瀏覽、0 粉絲;二手書回覆約 2 萬讚 | **未能核實**(影片沒給連結) |
| Mosseri 2024 年說回覆要遠多於發文 | **未能核實** |

「陌生人看到你是因為 AI 猜你會停下來」是影片自己的推論([1:27](https://www.youtube.com/watch?v=3U1VEv8Y-kA&t=77s)),它只是多項預測之一;Meta 說沒有單一訊號能決定結果。

## 相關筆記

- [[meta-muse-beginner-guide-instagram-threads-gary-chen]] — Meta 生態裡用 Agent 幫忙經營 Threads / Instagram
- [[youtube-ai-slop-crackdown-shorts-pool-agent-alchemist]] — 另一個平台怎麼調整推薦與分潤
- [[pamela-reif-creator-to-entrepreneur-business-model]] — 觸及之後怎麼變成生意
- [[chatgpt-ads-stack-llm-orchestrator]] — 「候選、訊號、排序」在廣告系統的工程版本

## 來源

- 影片:https://www.youtube.com/watch?v=3U1VEv8Y-kA
- https://about.fb.com/news/2026/12/how-to-make-your-posts-go-further-on-threads/
- https://transparency.meta.com/features/explaining-ranking/ig-threads-feed/
- https://buffer.com/resources/replying-to-comments-boosts-engagement/
- https://tbpn-digest.vercel.app/story/2026-02-13/connor-hayes-on-threads-dear-algo-feature-creator-strategy-and-why-taste-is-the-word-of-2026
- TBPN 訪談原片(未能讀取):https://www.youtube.com/watch?v=w7uUIiyAKzo
