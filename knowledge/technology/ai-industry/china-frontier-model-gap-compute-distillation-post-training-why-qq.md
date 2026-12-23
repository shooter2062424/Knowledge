# 中國大模型被卡住了嗎?算力、防蒸餾與後訓練三條線的證據盤點(Why QQ)

> **來源影片:** Why QQ(為什麼叫 QQ)〈[中国大模型被卡住了吗?](https://www.youtube.com/watch?v=VKD4v_a03Vk)〉,8:54,2026-11-20。影片沒有字幕,逐字稿以 CPU 版 Whisper(`large-v3-turbo`)轉錄,非官方字幕;時間點取自轉錄結果,連結提前 10 秒。轉錄裡的「Quins Max」「DeepSeq RE-ZERO」「蒸瘤」依說明欄與上下文**推定**為 Qwen4-Max、DeepSeek-R1-Zero、蒸餾。
> **立場:** 影片無業配聲明。本篇涉及中美科技政策爭議,蒸餾指控全部出自單方(Anthropic),被點名公司的回應不在本篇查證範圍。

## 重點整理

- 影片的結論很克制:**算力限制已有實際影響、美國廠商確實在加強防蒸餾,但把兩者直接歸因為中國模型發布節奏變化,還缺關鍵證據**([8:07](https://www.youtube.com/watch?v=VKD4v_a03Vk&t=477s))。
- 算力面:騰訊在 2026-11-18 財報會上直接表示新一輪晶片限制可能拖慢下一代模型(已核實)。
- 蒸餾面:Anthropic 自述已把可被提取的推理資料壓低 10 到 100 倍以上,但這是「資料取得量」,不是「中國模型能力下降多少」。
- 下一個觀察點:中國實驗室能否靠自建任務與驗證環境,持續提升後訓練效率。

```mermaid
flowchart TD
    Q["中國模型追趕是否變慢?"] --> C["算力:晶片與遠端存取限制"]
    Q --> D["蒸餾:外部教師資料變難取得"]
    C --> C2["實驗次數與規模受限"]
    D --> D2["資料生產與探索成本上升"]
    C2 --> T["後訓練效率"]
    D2 --> T
    T --> E["自建任務、可自動驗證的環境<br/>自己累積回饋"]
```

## 1. 能力差距([1:03](https://www.youtube.com/watch?v=VKD4v_a03Vk&t=53s))

影片引 Artificial Analysis 綜合智能指數:Claude Fable 5.2 65、GPT-6.2 Astra 62、Gemini 4 Neon 61、Kimi K3.1 Pro 46、Qwen4-Max 43、DeepSeek V4.1 Flash 33。

⚠️ 我在 2026-12-23 讀到的排行頁已更新過:Fable 5.2 62、Gemini 4 Neon 59、Kimi K3.1 Pro 43、Qwen4-Max 39、DeepSeek V4.1 Flash 1214 為 38,GPT-6.2 Astra 不在頁上(GPT-6.3 Astra 61)。**影片當時的分數現在無法重現**;相對順序(美國頭部領先)仍一致。影片自己也提醒推理預算與價格不同,不能當絕對排名([1:31](https://www.youtube.com/watch?v=VKD4v_a03Vk&t=81s))。

## 2. 算力([1:47](https://www.youtube.com/watch?v=VKD4v_a03Vk&t=97s))

- 騰訊總裁劉熾平在 Q3 財報會說,新規之下短期內下一版模型可能要花更久(安納杜魯通訊社 2026-11-18 報導,已讀)。新規要求供應商對超過算力門檻、供中國等地公司使用的海外資料中心出貨先取得美國許可,堵住遠端租用的缺口。
- 影片引 Epoch AI:截至 2026 Q2,美國約占全球 AI 算力 72%、中國約 10%([2:07](https://www.youtube.com/watch?v=VKD4v_a03Vk&t=117s))。二手報導顯示這是**2022 年以來累計交付晶片**的占比,不是現役可用訓練叢集;我沒讀到 Epoch 原始頁面。
- 有晶片不等於有訓練能力:高頻寬記憶體、互連、集合通訊效率與訓練穩定性都會影響吞吐([2:31](https://www.youtube.com/watch?v=VKD4v_a03Vk&t=141s))。算力多的團隊能同時試更多配方,久了技術路線的廣度會拉開。

## 3. 蒸餾([3:05](https://www.youtube.com/watch?v=VKD4v_a03Vk&t=175s))

- Anthropic 9 月威脅情報報告把超過 1.51 億次互動歸因到阿里相關活動,另點名月之暗面、DeepSeek、智譜等。本庫已對照官方原文核過,細節見 [[anthropic-threat-intelligence-2026-09]];**歸因是 Anthropic 單方結果,外界無法直接驗證,也看不出多少資料進了哪一代模型**([3:37](https://www.youtube.com/watch?v=VKD4v_a03Vk&t=207s))。
- 路透 2026-11-17 的調查審閱 300 多份中文論文、專利、企業揭露等,指出用美國模型輸出訓練本土模型已從學術實驗進入產業主流;美方官員認為蒸餾是差距縮小的主因,兩名熟悉中國開發者的人士說它只是因素之一(我讀的是 bdnews24 轉載版)。
- 為什麼推理軌跡值錢([4:47](https://www.youtube.com/watch?v=VKD4v_a03Vk&t=277s)):最終答案可能只有幾十行程式,中間的分析、方案比較與除錯才是學生模型能學的步驟。
- Anthropic 2026-10-12〈[distillation defenses](https://www.anthropic.com/news/distillation-defenses)〉(已讀):用 Claude Opus 4.8 的完整軌跡訓練的模型,SWE-bench Verified 80.4%,改用摘要軌跡 71.8%;防線包含摘要推理、限制推理的流向(含保留思考區塊)、兩階段分類器(誤判率低於 0.1%)、對重複嘗試者收緊額度與封號。官方說蒸餾者提取的推理 token 減少 **10 到 100 倍以上**(影片換算成約 90%–99%,算術相符),且承認效果能撐多久未知。

## 4. 後訓練:不只靠外部教師([6:02](https://www.youtube.com/watch?v=VKD4v_a03Vk&t=352s))

- 寫程式、工具呼叫、長時間 Agent 任務,需要模型在環境裡持續行動:寫、跑測試、改、再收回饋。回饋系統設計不好,模型會學會迎合測試甚至鑽獎勵漏洞([6:30](https://www.youtube.com/watch?v=VKD4v_a03Vk&t=380s))。
- 影片舉 DeepSeek-R1-Zero:不以監督微調為起點、靠大規模強化學習長出推理能力([6:58](https://www.youtube.com/watch?v=VKD4v_a03Vk&t=408s))。DeepSeek-R1 論文摘要確實寫「以純強化學習激發推理能力」(R1-Zero 名稱出現在內文,我只讀了摘要)。
- 影片的三種可能走向([7:29](https://www.youtube.com/watch?v=VKD4v_a03Vk&t=439s)):①架構、國產晶片適配與訓練效率;②自產任務、自我驗證、自累回饋;③轉向更便宜的推理、實用的程式模型與 Agent 系統。三條可同時發生。

## 5. 2026-12-23 增補:中美以外的「第三名」去哪了(Mia 码上 AI)

> 影片:[AI 只剩中美](https://www.youtube.com/watch?v=Jb3uG8JWjyo)(Mia 码上 AI,2026-12-11,11:35;無字幕,**CPU 版 Whisper 轉錄、非官方字幕**)。⚠️ 頻道自我推廣(訂閱)。⚠️ 非投資建議(片中提到多家公司估值與投資額)。

影片的框架是三堵牆,夾住想當老三的國家:

```mermaid
flowchart TD
    T["想做第三極的模型公司"] --> W1["入場費:算力資本支出"]
    T --> W2["高價客戶集中在最頂尖的美國模型"]
    T --> W3["夠用的一檔由中國開放權重免費供應"]
    W1 --> R["轉向掌握供應鏈,或採用他人模型"]
    W2 --> R
    W3 --> R
```

([4:11](https://www.youtube.com/watch?v=Jb3uG8JWjyo&t=241s)、[5:14](https://www.youtube.com/watch?v=Jb3uG8JWjyo&t=304s)、[5:47](https://www.youtube.com/watch?v=Jb3uG8JWjyo&t=337s))「收過路費」的環節:ASML 的 EUV、台積電代工、SK 海力士的 HBM([8:01](https://www.youtube.com/watch?v=Jb3uG8JWjyo&t=471s) 起)。

| 主張 | 時間 | 查到什麼 | 判定 |
|---|---|---|---|
| Mistral 2026 年 9 月融 30 億歐元、估值 210 億歐元,三星領投 | [1:07](https://www.youtube.com/watch?v=Jb3uG8JWjyo&t=57s) | [TechCrunch](https://techcrunch.com/2026/09/08/mistral-raises-e3b-as-sovereign-ai-becomes-big-business/):Series D,投後逾 210 億歐元,三星電子領投 | ✅ |
| Mistral 12/2 在自家雲端上架智譜 GLM-5.4 | [1:26](https://www.youtube.com/watch?v=Jb3uG8JWjyo&t=76s) | [Mistral 公告](https://mistral.ai/news/glm-5-4/):歐洲基礎設施、歐盟端點、零資料保留 | ✅ |
| Aleph Alpha 2026 年 4 月被 Cohere 併走 | [1:57](https://www.youtube.com/watch?v=Jb3uG8JWjyo&t=107s) | 搜尋摘要:4 月宣布、9 月簽定合併協議,尚待監管核准 | ⚠️ 4 月是宣布,未確認完成 |
| 斯坦福 2026 AI 指數:AI 硬體供應鏈依賴台灣單一代工廠 | [8:36](https://www.youtube.com/watch?v=Jb3uG8JWjyo&t=506s) | [AI Index 2026](https://hai.stanford.edu/ai-index/2026-ai-index-report):台積電製造幾乎所有領先 AI 晶片;同報告稱美中模型效能差距「實質上已消失」 | ✅ |
| 德拉吉報告:50 年沒有從零長出市值逾 1,000 億歐元的歐盟公司 | [7:44](https://www.youtube.com/watch?v=Jb3uG8JWjyo&t=454s) | 多家二手引述一致;原報告未讀。原句比較對象是美國 6 家逾 1 兆歐元公司 | ✅(二手) |
| 6/12 美國商務部指令,Anthropic 全球下架兩款模型 | [9:12](https://www.youtube.com/watch?v=Jb3uG8JWjyo&t=542s) | [Mayer Brown](https://www.mayerbrown.com/en/insights/publications/2026/06/commerce-department-extends-export-controls-to-advanced-ai-models-authorizes-release-to-specific-trusted-partners):要求對任何外國人出口或境內轉移先取得許可;Anthropic 稱短時間內無法只擋外國人,全面停用;6/26 部分豁免 | ✅ |
| 前後 18 天完全恢復 | [9:41](https://www.youtube.com/watch?v=Jb3uG8JWjyo&t=571s) | 搜尋摘要:6/30 解除管制、7/1 起恢復 | ✅(摘要層級) |
| 只給 90 分鐘 | [9:28](https://www.youtube.com/watch?v=Jb3uG8JWjyo&t=558s) | 讀到的資料沒有這個數字 | ❓ |
| 四大雲 2026 資本支出約 7,300 億美元、全球算力美七成中一成歐盟 5%、SoftBank 投 OpenAI 646 億、Anthropic 估值 9,650 億、各榜單名次與價格 | [2:47](https://www.youtube.com/watch?v=Jb3uG8JWjyo&t=157s)–[6:28](https://www.youtube.com/watch?v=Jb3uG8JWjyo&t=378s) | 本次未逐一讀一手;算力占比與第 4 節的二手摘要一致 | ❓ |

**和本筆記前四節的關係:** 前面問「中國追得多近」,這支問「中美之外為什麼沒人」。同一個事實的兩面:開放權重讓中國模型成為第三國的預設底座(影片舉新加坡 SEA-LION 換用 Qwen、西班牙業者基於 GLM,[6:42](https://www.youtube.com/watch?v=Jb3uG8JWjyo&t=392s),本次未核實)。

**應用:** 依賴單一國家 API 的產品,應預先備好第二供應者或可自架的開放權重模型;6 月事件說明「服務突然停用」不是假想情境。

## 應用案例

- **讀「某國模型落後了」的報導時**:把句子拆成三問:分數是哪一版評測、哪一天讀的?歸因是算力、資料還是訓練法?哪些是當事人自述、哪些可由第三方驗證?
- **自建微調資料時**:先檢查你能否合法使用教師模型的輸出(多數服務條款禁止用輸出訓練競品);想要穩定的訓練訊號,優先投資在可自動驗證的環境(測試套件、模擬器),而不是大量收集別人的答案。
- **小團隊版的「自累回饋」**:寫程式任務讓模型產生解答、跑真實測試、只保留通過且無作弊跡象(例如改測試、寫死答案)的軌跡,這就是影片說的驗證環境的最小版本。

## 附錄:查證紀錄

| 說法 | 判定 |
|---|---|
| 騰訊 11/18 表示限制可能拖慢下一代模型 | 已核實(AA 通訊社) |
| Anthropic 1.51 億次歸因阿里 | 已核實為官方指控內容(見 [[anthropic-threat-intelligence-2026-09]]);指控本身無法獨立驗證 |
| 路透 300 多份文件調查 | 已核實(轉載版) |
| SWE-bench 80.4% 與 71.8%、提取量下降 | 已核實(Anthropic 官方文章);下降幅度是其自述 |
| 智能指數六個分數 | 未能核實(排行頁已改版,現值不同) |
| Epoch 72% 與 10% | 二手一致,原頁未讀 |
| Fable 5.2(11/9)、Astra 6.2(11/17)、Gemini 4 Neon(11/18)發布日 | 本庫其他筆記的記載一致,本次未重查官方公告 |

## 相關筆記

- [[china-compute-crunch-six-flagship-architectures-2026-q4-baibai]] — 算力受限下六大旗艦的架構取捨與查證
- [[anthropic-threat-intelligence-2026-09]] — 蒸餾指控的原始報告與質疑
- [[encrypted-reasoning-traces-portable-key-flaw]] — 推理軌跡保護機制的另一面
- [[gpt-6-2-astra-sol-reliability-regression-theo-system-card-why-qq]] — 同期美國前沿模型的另一組評測與落差
- [[gemini-4-neon-harness-swe-sweep-12-8-vs-39-why-qq]] — 分數受 harness 影響,比較排名要小心
- [[tian-yuandong-rsi-recursive-self-improvement]] — 自我回饋與後訓練的長期方向

## 來源

- 影片:https://www.youtube.com/watch?v=VKD4v_a03Vk (Why QQ,2026-11-20;Whisper 轉錄)
- Anthropic,distillation defenses(2026-10-12):https://www.anthropic.com/news/distillation-defenses
- 安納杜魯通訊社,騰訊財報會(2026-11-18):https://aa.com.tr/en/artificial-intelligence/chinese-tech-giant-tencent-warns-us-chip-restrictions-could-delay-next-ai-model/4129523
- 路透調查轉載(2026-11-17):https://bdnews24.com/technology/1cvvjvxd8c
- Artificial Analysis 排行(2026-12-23 讀取):https://artificialanalysis.ai/leaderboards/models
- DeepSeek-R1 論文:https://arxiv.org/abs/2501.12948
- Epoch AI 二手摘要:https://dealroom.co/news/167570-us-holds-72-of-global-ai-compute-eu-trails-at-5/ (僅搜尋摘要)
- 第 5 節影片:[AI 只剩中美(Mia 码上 AI,2026-12-11,Whisper 轉錄)](https://www.youtube.com/watch?v=Jb3uG8JWjyo)(其餘連結見該節表格)
