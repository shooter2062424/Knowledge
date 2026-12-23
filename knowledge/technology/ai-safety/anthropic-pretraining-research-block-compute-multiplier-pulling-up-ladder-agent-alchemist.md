# Anthropic 封鎖「大語言模型預訓練研究」:為什麼管工具、代價是誤封與信任,以及開源圈的「過河拆橋」批評(Agent 煉金術士)

> 整理自 YouTube 頻道 **Agent 煉金術士**〈[Anthropic 不讓人用 Claude 研究怎麼做大語言模型?為什麼開源圈罵它過河拆橋?](https://www.youtube.com/watch?v=tkZrk54QXZ4)〉(2026-12-21,13 分 32 秒)。
> 該片有頻道提供的繁中字幕;時間點取自帶時間字幕,連結已提前 10 秒。說明欄無業配,附 Anthropic 原文與 McCandlish 的 X 貼文連結。
> 查證:Anthropic 12/18 公告原文與 10/12 蒸餾防禦文章已讀;X 貼文回 HTTP 402、Reddit 被擋,依規則不繞過;12/10 風險報告 PDF 讀不出文字。影片後半的外界反應與個案多數**未能核實**,見附錄。

## 重點整理

- **Anthropic 12/18 公告(共同創辦人 Sam McCandlish)**:從下一個 Opus 模型起,Claude 會**封鎖大語言模型預訓練研究**——預訓練資料、tokenizer、模型架構、optimizer、規模化(scaling),不分模型大小。被封鎖的請求在 Claude App 自動退回舊版模型;**API 開發者可選擇啟用**這種退回(影片說「API 一樣會封鎖」,原文沒這句,需修正)。
- **另一手是「訓練調整」**:自 11 月發表的 Fable 5.2 起,訓練公開版模型時也限制它學這類知識;目標是讓公開版在此領域「不要大幅超過 Opus 5.5」。
- **為什麼管這一塊**:晶片只有少數工廠做得出來,管得住;但**算力優化算法(compute multiplier)是點子**,「一旦分享就收不回來」。三個各省一半算力的點子疊起來,算力需求除以 8。所以只好管產生點子的工具。
- **三個風險**:危險模型擴散、進步快過人類控制、中國追上(美國實驗室領先中國最佳模型「很少超過 6 到 12 個月」)。
- **代價**:誤封(原文自承「有些正當研究會被擋,有時連不相干的工作也會」)與信任(訓練調整使用者無法自己測)。6 月曾用「看不見的防護」,公告自認 "the wrong choice"。
- **內部研究模型沒有這些限制**;Anthropic 同時列出自我約束:下一次主要預訓練延後至少 6 週、試行 14 天等待期、外部評估者拿員工等級權限、支持 60–90 天等待期立法,並說「這些是自願的,我們寧願它們不是」。
- **影片的限度**:公告本身可核實的部分(封鎖五項、6–12 個月、一旦分享收不回來、6 週、14 天、60–90 天)都對;**Alpöge 被封、HN Atlas 300i 案例、r/LocalLLaMA 884 分、Clem 2.8 萬讚、NVIDIA「我們很困惑」與 Musk 回覆全部未能核實**,不應當成已證實事實引用。

```mermaid
flowchart TD
    A["算力優化算法<br/>compute multiplier"] --> B["同樣晶片訓出更強模型"]
    A --> C["點子外流後收不回來"]
    C --> D["晶片可管,點子不可管"]
    D --> E["改管產生點子的工具<br/>也就是自家 Claude"]
    E --> F["封鎖:請求觸發,退回舊版"]
    E --> G["訓練調整:自 Fable 5.2 起,一直在"]
    F --> H["代價:誤封"]
    G --> I["代價:使用者無法自測"]
```

## 一、到底限制什麼:兩種做法([0:37](https://www.youtube.com/watch?v=tkZrk54QXZ4&t=27s))

| 項目 | 影片說法 | 一手來源(Anthropic 12/18 公告) |
|---|---|---|
| 封鎖範圍 | 預訓練資料、tokenizer、架構、optimizer、規模化,不分模型大小 | **已核實**:"block work on LLM pretraining data, tokenizers, model architectures, optimizers, and scaling, at all model sizes." |
| 何時開始 | 從下一個 Opus | **已核實**:"Starting with our next Opus model, we will block research on pretraining." |
| App / API | App 自動退回舊版;API 一樣封鎖、退回要開發者自己開啟 | **需修正**:原文 "Blocked work will fall back to an earlier Claude model automatically in our apps, and API developers can opt in." 只說 API 開發者可選擇啟用,未說 API 也封鎖 |
| 不在範圍內 | 一般寫程式、LLM 以外的 ML(金融模型、推薦系統);RL、kernel 多不封 | 部分核實:"Most reinforcement learning (RL) and kernel work won't be blocked on our next Opus model." 「之後可能加入 RL」這句未讀到原句 |
| 訓練調整 | 從 11 月的 Fable 5.2 就開始 | **需修正(措辭)**:原文 "Since launching Claude Fable 5.2, we've also made targeted changes to how we train publicly released models."。11 月是 Fable 5.2 發表月份,不是調整開始月份 |
| 目標 | 大致停在 Opus 5.5 程度 | **已核實**:"keep these models from advancing substantially beyond the capabilities of Claude Opus 5.5 in this area." |
| 觸發方式 | 封鎖要等使用者問了才出手;訓練調整一直在 | 未能核實(影片自己的推論,原文無對應句) |

補充(原文有、影片沒提):公告摘要稱這些調整限制的是模型「知道什麼」,不是「怎麼行動」。

## 二、為什麼是「點子」:晶片管得住,點子管不住([1:55](https://www.youtube.com/watch?v=tkZrk54QXZ4&t=105s))

- 算力優化算法的效果會疊加:原文 "might halve the number of chips needed to train a model"、"three multipliers that each halve compute demand would, together, divide it by eight."(**已核實**;影片說的「八張變一張」是合理換算,不是原文用語)。
- 擴散速度:"If a startup or independent researcher publishes one in the morning, labs across the world could be using it by the afternoon."(**已核實**)。人類要找一年以上的點子,最新模型可能數小時找到(**已核實**)。
- 不先查身分只封可疑者的理由:"we often can't tell who's behind a request"(**已核實**)。影片用學測考卷與「入闈」比喻,是作者的類比,不是原文。
- 影片整理的原理:**一樣東西一流出去就收不回來,就只能往前管產生它的工具**。這是影片自己的歸納,可用來看別家的類似限制,但不是 Anthropic 的用語。

### 三個風險([3:39](https://www.youtube.com/watch?v=tkZrk54QXZ4&t=209s))

| 風險 | 原文小標 | 核實 |
|---|---|---|
| 危險模型擴散 | "Dangerous models could spread." | 已核實 |
| 進步快過人類控制 | "Progress could outpace human control." | 已核實(含 "Each compute multiplier leads to more capable models, which can themselves help find more multipliers.") |
| 中國追上 | "China could catch up." | 已核實:"US labs are rarely more than six to 12 months ahead of the best Chinese models."、"Chinese labs have tried to catch up by training models on Claude's answers." |

Kimi/Moonshot 的例子**不在**這篇公告,出處是 [2026-10-12 的蒸餾防禦文章](https://www.anthropic.com/news/distillation-defenses),原句是 "requests to Moonshot's Kimi models were secretly forwarded to Claude as part of its distillation efforts"——寫的是 Kimi 請求被偷偷轉發給 Claude,不是直接寫 Moonshot 蒸餾(需修正措辭)。

為什麼是現在([4:28](https://www.youtube.com/watch?v=tkZrk54QXZ4&t=258s)):影片列三項證據——McCandlish 12/4 貼文(X 讀不到,**未能核實**)、「人類要一年的點子 AI 幾小時」(已核實)、12/10 研發風險報告說內部研究模型跨過「關鍵領域自動化研發」門檻。後者官方 PDF 讀不出文字;二手報導說風險等級由 "low"(8 月)調為 "uncertain",且該模型沒有完全自動化研發,方向吻合但「關鍵領域」措辭**未在一手原文確認**。

## 三、代價:誤封與信任([5:14](https://www.youtube.com/watch?v=tkZrk54QXZ4&t=304s))

- 原文自承:"That means some legitimate research will be blocked, and sometimes some unrelated work, as well."、"This isn't a judgment on anyone's work."(**已核實**)。
- **12/8 密碼學防護**:多家報導說 Anthropic 於 12/8 宣布不幫忙開發破解常用密碼學的新方法或解密碼學依賴的數學難題,並預期會誤擋部分數論與複雜度理論研究(二手報導,已核實大意;估計影響不到 0.006% 的 Opus 對話)。
- **兩個個案未能核實**:12/17 HN 使用者問兩張華為 Atlas 300i 被退回舊版——HN 主貼文(「Expanding our safeguards on AI research」,825 分)存在,但站內搜尋找不到這則留言;數學家 Levent Alpöge 因題目碰到數論與複雜度理論被封、改用弱模型並道歉——公告沒有,也找不到來源。使用者若有原貼文連結再補。(Alpöge 的另一件事見 [[riemann-hypothesis-alpoge-claude-lean-proof-agent-alchemist-why-qq|黎曼猜想與 Claude Lean 證明]]。)
- **6 月看不見的防護**:公告寫 "in June, we launched a safeguard that weakened Claude's responses without telling users",並說 "triggering the safeguard invisibly was the wrong choice."、當初是為了 "target the safeguard more narrowly and launch more quickly with fewer false positives."(**已核實**)。影片稱「6/11 改成看得見、退回 Opus 4.8」:公告無日期與 Opus 4.8,ClaudeDevs 貼文讀不到,兩點**未能核實**;「錯的取捨」是影片措辭,原文是「錯的選擇」。
- **訓練調整的兩張內部圖**([7:18](https://www.youtube.com/watch?v=tkZrk54QXZ4&t=428s)):圖一誠實度 Fable 5.2 對沒做調整的版本 **1,137 對 1,118 Elo**(**已核實**,影片沒講單位);同圖「無錯誤事實」是 **86.7 對 87.3**,Fable 5.2 反而略低,原文稱 "within noise on hallucination",影片沒提。圖二原文只寫 "All differences are within noise.";影片說的「兩項寫程式低約 1–2 分、兩項 ML 最多高 1 分」具體差值**未能核實**,要看圖才能確認。兩張圖都是 Anthropic 自測。

## 四、開源圈的反彈([8:06](https://www.youtube.com/watch?v=tkZrk54QXZ4&t=476s))

| 影片說法 | 核實 |
|---|---|
| r/LocalLLaMA 貼文 884 分、267 留言,發文者學了一年要換別家 | 未能核實(Reddit 被擋) |
| Hugging Face 執行長 Clem Delangue 說這是很糟的決定、約 2.8 萬讚 | 未能核實(X 讀不到;只找到他先前的一般性主張) |
| Hacker News「過河拆橋(pulling up the ladder)」 | **已核實**:HN 使用者 impulser_ 2026-12-19:"They are pulling up the ladder and trying to run the world."([討論串](https://news.ycombinator.com/item?id=50960304)) |
| Tim Sweeney 以 Unreal 引擎打比方 | 未能核實(二手報導確認他批評此事,但 Unreal 比喻未見) |
| NVIDIA 官方 AI 帳號貼黃仁勳影片「想限制研究,我們很困惑」、Musk 回「說得好」 | 未能核實 |
| 2025/6 巴黎黃仁勳說幾乎不同意 Dario 的一切 | 部分核實(Fortune/Tom's Hardware;「暗房」那句未讀到原句) |
| 2026/7 黃仁勳分享支持開放權重公開信,NVIDIA 與其他 24 家共 25 家簽署,Anthropic 沒簽 | 已核實(二手:Fortune、Tom's Hardware) |
| NVIDIA 2025 年承諾最多投資 Anthropic 100 億美元 | 已核實([NVIDIA 官方部落格](https://blogs.nvidia.com/blog/microsoft-nvidia-anthropic-announce-partnership),讀到搜尋摘要) |
| 上市文件寫 Claude 在四種晶片上訓練;黃仁勳 4 月 Dwarkesh 說 TPU/Trainium 成長「百分之百是因為 Anthropic」 | 未能核實(本輪沒查到原文;四種晶片的另一筆記見 [[tpu-vs-gpu-systolic-array-cuda-anthropic-four-chips-agent-alchemist]]) |

## 五、Anthropic 自己呢?內部模型與自我約束([10:59](https://www.youtube.com/watch?v=tkZrk54QXZ4&t=649s))

- "our research models do not have these limits"(**已核實**前半);「只在公司裡用、不賣」與 12/10 二手報導相符,原句未取得。
- 自我約束(**皆已核實**,原文):"We delayed our next major pretraining run by at least six weeks."、"we're testing a 14-day waiting period before we use new frontier models on capabilities research."、"We also give external evaluators employee-like access to our systems."、"waiting periods of perhaps 60–90 days and government power to block training runs or model releases."、"These steps are voluntary. We would prefer them not to be."
- McCandlish 自己提出「有人會合理地認為 Anthropic 把能力留給自己」並給三點理由(能阻止外流、能先測試、必要時能放慢):這段原文本輪未取得引句,**未能核實**。
- 兩邊問的是不同的問題:原文問「點子在誰手上才管得住」,批評者問「工具在誰手上、誰才能往前走」。這個歸納是影片的。

## 應用案例

- **判斷自己會不會被擋**:你若用 Claude 研究 tokenizer 設計、預訓練資料配方、scaling law,下一個 Opus 上線後會被退回舊版;一般應用開發、RAG、微調下游分類器、金融模型不在範圍。做微調或本機部署的人可能被誤封,建議在 API 端開啟退回、並保留舊版模型作備援。
- **評估供應商風險**:把「模型能力上限由供應商政策決定」放進選型清單——研究型團隊可評估 [[kimi-k3-1-pro-open-weight-coding-acceptance|開放權重模型]]作第二來源,但注意開放權重的訓練知識限制屬另一回事。
- **讀這類新聞的方法**:先分「公告原文」與「社群反應」兩層。本篇原文層幾乎都核實得到,反應層(讚數、分數、名人貼文)多半讀不到原貼文,引用時要標「影片稱」。

## 附錄:查證紀錄

- 已讀:Anthropic 公告(2026-12-18 "Expanding our safeguards on AI research")、蒸餾防禦文章(2026-10-12)、HN 討論串(Algolia 查詢)。
- 讀不到:X 貼文(HTTP 402,未繞過)、Reddit(被擋)、12/10 風險報告 PDF(壓縮二進位無文字層)。
- 工具回傳的是依問題摘出的原文引句,不是整頁原文;「已核實」為引句層級。
- McCandlish 職稱:頁面署名為 Co-Founder and Responsible Scaling Officer,影片說「負責擴展政策」過於簡化(需修正)。
- 影片的「11 月、API 封鎖、6/11 與 Opus 4.8、1–2 分差值、錯的取捨」見上文逐項標註。

## 相關筆記

- [[rsi-recursive-self-improvement-anthropic]]
- [[tian-yuandong-rsi-recursive-self-improvement]]
- [[openai-perplexity-intelligence-ruler-stop-line-mia]]
- [[mia-ai-daily-2026-12-09-claude-cryptanalysis-ban-dwarf-planet-knuth-nemesiis]]
- [[palo-alto-applied-compute-own-your-ai-open-weight-rl-agent-alchemist]]
- [[jensen-huang-senate-hearing-megaspeed-chip-smuggling-four-stations-whyqq-agent-alchemist]]
- [[claude-opus-5-6-sonnet-5-6-release-cost-effort-safeguards-why-qq-alchemist]] — 5.6 發布:改派分類器實際範圍與 API opt in

## 來源

- Agent 煉金術士 YouTube 影片:https://www.youtube.com/watch?v=tkZrk54QXZ4(官方繁中字幕,2026-12-21)
- Anthropic 公告:https://www.anthropic.com/news/expanding-safeguards-ai-research
- Anthropic 蒸餾防禦:https://www.anthropic.com/news/distillation-defenses
- Anthropic 12/10 風險更新(PDF 未能解析):https://www.anthropic.com/dec-2026-aird-risk-update
- HN 討論串:https://news.ycombinator.com/item?id=50960304
- 密碼學防護二手報導:https://www.techspot.com/news/114888-anthropic-bans-claude-developing-new-ways-crack-encryption.html
- NVIDIA 公開信二手報導:https://fortune.com/2026/07/24/jensen-huang-open-source-letter-nvidia-kimi/ 、https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidia-and-24-other-companies-sign-open-weights-letter-as-washington-weighs-chinese-ai-model-ban
- NVIDIA 投資公告:https://blogs.nvidia.com/blog/microsoft-nvidia-anthropic-announce-partnership
- 黃仁勳 2025/6 巴黎:https://fortune.com/2025/06/11/nvidia-jensen-huang-disagress-anthropic-ceo-dario-amodei-ai-jobs/
- X 貼文(未能讀取):https://x.com/Sam_McCandlish/status/2134118897267728668
