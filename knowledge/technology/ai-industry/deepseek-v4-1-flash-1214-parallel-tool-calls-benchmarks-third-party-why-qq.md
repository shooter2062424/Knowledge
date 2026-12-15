# DeepSeek V4.1 Flash 1214:價格沒動、並行工具調用成主打,官方自報與第三方實測對帳(Why QQ)

> **主題分類:** AI 產業 / 開放權重模型 / Agent 工程
> **來源:** YouTube 頻道 Why QQ〈[DeepSeek Flash 1214:模型没涨价,Agent 却能更快干活了?](https://www.youtube.com/watch?v=Efzph92EDnQ)〉,2026-12-15,7:16;官方 zh-Hans 字幕(含時間)。
> **整理日期:** 2026-12-16
> **立場:** 說明欄與片尾無業配、無自家產品、無聯盟連結;影片自述「全用公開資料」。**說明欄沒有附任何連結**(影片說「原連結放簡介」,但實際上簡介空缺),所以第三方測試的原始頁面我是自己找的,找不到的標未能核實。

## 重點整理

- **這是 V4.1 Flash 的小版本更新(1214)。** 官方更新日誌:模型名仍是 `deepseek-flash`,API 呼叫方式與價格不變;網頁、App、API 同步切換。權重在 Hugging Face 與魔搭,模型卡寫 **MIT 授權**。Hugging Face 建立日 2026-12-12、最後修改 2026-12-14。
- **現行牌價(官方定價頁)**:每百萬 token,離峰 輸入未命中快取 0.15 美元、輸出 0.6 美元、命中快取 0.003 美元;尖峰剛好兩倍(0.3 / 1.2 / 0.006)。**尖峰時段是 UTC 週一至週五 01:00–04:00 與 06:00–10:00,中國法定假日除外**,其餘都是離峰。
- **官方自報五項基準全部上升**:Terminal-Bench 4.1 39.2 → 61.1、Terminal-Bench Science 0.1 11.3 → 46.5、SWE-sweep 4.9 → 13.1、OSWorld V2.1 74.9 → 83.3、THU-ResearchMath 42.7 → 65.7。官方公告自己承認「與領先閉源模型仍有差距」。
- **比較要看條件**:模型卡註明 1214 的程式 Agent 基準用 Claude Code harness;OSWorld 帶星號是官方離線 82 題子集,**不帶星號的(MiniMax M4 80.0、Kimi K3.1 Pro 79.6)是引自各家官方報告,不是同一口徑**;THU-ResearchMath 是清華 65 題私有題,外界看不到題目。
- **官方最強調的是「並行工具調用」**:輸出長度相近,但等工具結果的輪數與端到端時間大幅減少。公告的「時間對分數」圖是圖片,我讀不到具體分鐘數(影片讀作 DeepSWE 低檔約 14 分鐘 vs 舊版約 47 分鐘,**未能核實**)。
- **第三方實測方向不一致**:Bug Hunt Bench 上 1214 分數升、同分組耗時下降(據影片轉述)、但帳單升高;HN 上有人貼榜單耗時反而變長(未能找到原貼)。結論:官方圖的省時,不保證在你的框架上重現。
- **接 API 的實務重點**:模型一輪可能吐多個 tool call;迴圈必須**保留完整 assistant 訊息,並依每個 call ID 各回一則 tool 訊息**,只回第一個會 HTTP 400(AIHubMix 的遷移文章摘要有此說法,見附錄)。

## 一、官方更新了什麼

```mermaid
flowchart TD
    A["1017 版 deepseek-flash"] --> B["1214 版<br/>同名 deepseek-flash 原地切換"]
    B --> C["價格與呼叫方式不變"]
    B --> D["並行工具調用<br/>輸出長度相近、等待次數減少"]
    B --> E["Computer Use<br/>讀螢幕、背景操作電腦"]
    B --> F["遞迴自我改進敘述<br/>算子與框架設計能力"]
    D --> G["效果取決於框架能否真並發執行"]
```

- **原地切換**:官方 API 沒有保留 1017 的獨立名稱([0:21](https://www.youtube.com/watch?v=Efzph92EDnQ&t=11s) 影片說「切不回 1017」;官方日誌只寫模型名為 `deepseek-flash`,**沒有看到明說舊版下線的句子,屬影片推論**)。
- **Computer Use**:官方稱在合適的 agent 框架、權限與明確指示下,模型可讀螢幕、在背景操作電腦,設定指南在官方 `/guides/computer_use/`。影片列的演示場景(加購等你確認付款、投履歷、Blender 配 PS 做海報、PPT 換主題加動效)[6:07](https://www.youtube.com/watch?v=Efzph92EDnQ&t=357s) 我沒有逐項對到官方文字,**場景部分未能核實**。
- **遞迴自我改進(RSI)**:官方公告說模型強化了寫算子(kernel)、設計框架等自我訓練能力,並建了兩套內部評測 Internal-RSI-Infra-Bench 與 Internal-Ascend-Kernel-Bench(Ascend 950DT 加速器算子)。**結果只在圖片,外界無法核實**,影片([6:22](https://www.youtube.com/watch?v=Efzph92EDnQ&t=372s))也是原樣轉述。

## 二、官方基準表逐格對帳

我讀的是 Hugging Face 1214 模型卡內文,數字與影片一致:

| 基準 | 1214 | 1017 | MiniMax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---|---|---|---|---|---|
| Terminal-Bench 4.1 | 61.1 | 39.2 | 56.6 | 68.2 | 61.5 | 66.4 |
| Terminal-Bench Science 0.1 | 46.5 | 11.3 | 42.9 | 38.1 | 67.1 | 63.3 |
| SWE-sweep | 13.1 | 4.9 | 3.9 | 2.9 | 11.6 | 10.1 |
| OSWorld V2.1 | 83.3* | 74.9* | 80.0 | 79.6 | 75.5* | 87.2* |
| THU-ResearchMath | 65.7 | 42.7 | 44.3 | 53.9 | 86.2 | 81.3 |

影片的讀法([1:25](https://www.youtube.com/watch?v=Efzph92EDnQ&t=75s) 起):Terminal-Bench 4.1 幾乎追平 GPT 6.2 Sol(61.1 對 61.5)、輸 Opus 5.5(66.4)與 Kimi(68.2);SWE-sweep 反超 GPT(13.1 對 11.6);Science 與研究數學落後 GPT(46.5 對 67.1、65.7 對 86.2);OSWorld 高過 GPT(83.3 對 75.5)、低於 Opus(87.2)。**以上數字全部屬實。**

兩個容易讀偏的地方:

1. **SWE-sweep 的領先不只贏 GPT**:1214 的 13.1 同時高於 Opus 5.5(10.1)、MiniMax M4(3.9)、Kimi(2.9),但該表只標了 1214 用 Claude Code harness,**別家用什麼 harness 模型卡沒寫**,絕對值不能跨列當同條件比。
2. **OSWorld 的星號**:1214、1017、GPT、Opus 是官方離線 82 題子集;MiniMax、Kimi 是引用各家官方報告,所以「83.3 對 80.0 / 79.6」是**不同口徑**的比較,只有帶星號的列之間才算同口徑。

Science 漲幅 46.5 − 11.3 = 35.2,影片計算正確([1:20](https://www.youtube.com/watch?v=Efzph92EDnQ&t=70s))。

## 三、第三方實測:三個方向

```mermaid
flowchart LR
    O["官方自報<br/>並行省等待"] --> T1["Bug Hunt Bench<br/>分數升、帳單升"]
    O --> T2["HN 榜單貼文<br/>分數微升、耗時變長"]
    O --> T3["AIHubMix 測接口<br/>只測行為、沒測速度"]
    T1 --> R["結論:先用自己的任務跑<br/>看完成率、耗時、token 帳單"]
    T2 --> R
    T3 --> R
```

### 3.1 Bug Hunt Bench(獨立維護者,盲評)

BenchLM 頁面(資料快照 2026-12-14)顯示:基準是**兩個 TypeScript 正式專案、105 個被埋入的 bug,獨立評審對照隱藏答案盲評,只算驗證過的修復**。

| 模型 / 推理檔位 | 次數 | 分數 | 費用 |
|---|---|---|---|
| V4.1 Flash 1214 Max | 3 | 49.0 | 3.25 美元(實付) |
| V4.1 Flash 1214 High | 3 | 47.3 | 2.44 美元(實付) |
| V4.1 Flash 1017 Max | 7 | 42.7 | 1.84 美元(實付) |
| V4.1 Flash 1017 High | 5 | 39.2 | 1.27 美元(實付) |
| GPT-6.2 Sol Xhigh | 3 | 49.0 | 3.89 美元(**牌價估算**) |

- 影片數字([3:42](https://www.youtube.com/watch?v=Efzph92EDnQ&t=212s) 起:49 分 3.25 美元、1017 為 42.7 分 1.84 美元、High 檔 39.2 → 47.3、1.27 → 2.44)**與頁面完全吻合**。
- ⚠️ **影片「同樣 49 分的 GPT 6.2 Sol 要 3.89 美元」要加註**:GPT 那列是 **Xhigh 檔、費用為牌價估算(list-rate estimate)**,1214 是實付帳單,成本計法不同;而且 GPT 的 Max 檔是 54.7 分、7.00 美元,影片未提。
- 「1017 High 跑 53 分鐘、1214 縮到 31.7 分鐘」([4:09](https://www.youtube.com/watch?v=Efzph92EDnQ&t=239s)):**頁面不提供耗時**,只能是作者在 X 上的貼文,我讀不到,**未能核實**。
- 作者自己的解釋是 token 消耗變多,這與「單價沒動、帳單升」一致。每次樣本只有 3–7 次,**分數的誤差範圍沒公布**。

### 3.2 反例:HN 榜單貼文

影片說有人貼自己的榜:1214 得 127.5、1017 得 123.5,耗時從約 18 分鐘變成 43 分鐘,工具調用 312 次對 220 次,作者沒回覆也沒給配置([4:36](https://www.youtube.com/watch?v=Efzph92EDnQ&t=266s))。我讀了 HN 主串的前 10 萬字元,**找不到這則貼文**(主串在我取樣時已有 2321 分、991 則留言,資料很長,我只讀了前段)。**未能核實**,而且影片自己也說「只能當反例,猜不出原因」,別用它推論。

### 3.3 AIHubMix:接口行為,不是速度

AIHubMix 官方部落格有〈DeepSeek V4.1 Flash 1214 Migration: Fix 400s From Parallel Tool Calls〉(2026-12-14)。我讀到的內容(摘要層級)與影片 [3:11](https://www.youtube.com/watch?v=Efzph92EDnQ&t=181s) 的講法一致:

- 只處理第一個 tool call 的 Chat Completions 迴圈,在模型一輪吐多個呼叫時,下一次請求可能 HTTP 400。
- 解法是**保留完整 assistant 訊息,並對每個 call ID 各回一則 tool 訊息**;DeepSeek 沒有可靠方法限制一輪只呼叫一次。

「巴黎與東京天氣與時間、一輪 4 個呼叫、關掉並行開關仍吐 4 個」這個具體測試,我在摘要裡**沒看到**,未能核實(摘要只說文章有此主題)。

### 3.4 其他

- 影片提到 YouTube 博主 AI WITH Rithesh 的 33 題自測(62.4%、0.39 美元、8 題 token 用完、11 道視覺題對 3)([5:05](https://www.youtube.com/watch?v=Efzph92EDnQ&t=295s)):說明欄無連結,我沒找到該片,**未能核實**。
- HN 社群:影片說到 15 日早上 1838 讚、795 則留言([5:36](https://www.youtube.com/watch?v=Efzph92EDnQ&t=326s))。我查到 HN 上同名主串**目前**是 2321 分、991 則(2026-12-14 發布),量級合理,但影片取樣時刻的數字無從重現;**留言內容的「1017 常搞混工具調用」「一小時算哪門子長任務」我在讀到的前段沒找到**,屬未核實的社群體感。另有獨立的「DeepSeek v4.1 Flash 1214 after an hour of use」貼文(186 分、77 則),可能是影片所指,但我沒有讀內文。
- 我在 HN 留言看到的一則直接對立意見:有人說「單任務成本數字和我的經驗不符,可能被基準扭曲」,另一人說 1017 在真實測試比 Sol 更聰明——印證影片說的「體感兩極」。

## 四、並行工具調用:模型一輪多個呼叫 ≠ 框架真的並發

影片的工程重點([2:55](https://www.youtube.com/watch?v=Efzph92EDnQ&t=165s))是對的:

| 情況 | 能不能並行 | 例子 |
|---|---|---|
| 互相獨立的讀取 | 可以,省時間 | 同時讀三個檔案、查兩個城市天氣 |
| 有先後依賴 | 必須串行 | 先讀檔再依內容改檔 |
| 迴圈沒回全 | 會出錯 | 一輪 4 個呼叫只回 1 個,HTTP 400 |

官方公告只說「輸出長度相近下以並行大幅縮短端到端時間」,沒有拆解「模型少輪數」與「框架並發執行」各占多少。因此**省多少時間取決於你的 harness 能否同時執行多個工具**。

## 應用案例

1. **你已經用 `deepseek-flash` 寫 Agent 迴圈**:先做一個只回第一個 tool call 的測試案例(兩個互相獨立的查詢),確認遇到一輪多呼叫時你的程式是否報 400;修法是遍歷 `tool_calls`、依各自 `id` 回 `role: tool` 訊息,必要時用 `asyncio.gather` 並發執行互相獨立的工具。
2. **評估要不要從 1017 的固定版本遷移**:官方名稱已原地換成 1214,沒有獨立 1017;若你的流程高度依賴舊版行為,先自備 20 題真實任務跑完成率、耗時、token 帳單三項,再看是否要改接其他提供者鎖版本(**能否鎖舊版未能核實**)。
3. **看榜單時挑對欄位**:想知道和 GPT 6.2 Sol 差多少,Terminal-Bench 4.1 看 61.1 對 61.5 近乎持平,但 Science 與研究數學差 20 分以上;選型前先判斷你的任務更像哪一類。
4. **成本估算**:Bug Hunt Bench 顯示同為 49 分,1214 Max 實付 3.25 美元,但每筆請求若落在 UTC 工作日 01:00–04:00 / 06:00–10:00 尖峰,單價是離峰兩倍;批次任務排到離峰時段可直接減半。

## 附錄:查證紀錄

| 主張 | 影片時間 | 一手來源 | 結果 |
|---|---|---|---|
| 1214 發布、MIT、HF 與魔搭上線 | [0:07](https://www.youtube.com/watch?v=Efzph92EDnQ&t=0s) | HF 模型卡(MIT)、官方 news261214(含兩個連結) | ✅已核實 |
| 模型名仍 `deepseek-flash`、API 與價格不變 | [0:21](https://www.youtube.com/watch?v=Efzph92EDnQ&t=11s) | 官方更新日誌英文版 | ✅已核實 |
| 「價格不變只寫在英文日誌,中文公告只說調用方式不變」 | [0:29](https://www.youtube.com/watch?v=Efzph92EDnQ&t=19s) | 英文日誌確有「pricing unchanged」;中文版我只讀到 news261214 英文頁 | ❓未能核實(中文頁沒讀到) |
| 官方 API 切不回 1017 | [0:23](https://www.youtube.com/watch?v=Efzph92EDnQ&t=13s) | 日誌只寫名稱不變 | ❓未能核實(影片推論) |
| 離峰 0.15 / 0.6、尖峰翻倍 | [0:34](https://www.youtube.com/watch?v=Efzph92EDnQ&t=24s) | 官方定價頁 | ✅已核實(另加:快取命中 0.003 / 0.006、尖峰為 UTC 工作日兩段) |
| 五項基準 1017 → 1214 數字 | [0:58](https://www.youtube.com/watch?v=Efzph92EDnQ&t=48s) | HF 模型卡 | ✅已核實 |
| 與 GPT、Opus、Kimi 的對比數字 | [1:25](https://www.youtube.com/watch?v=Efzph92EDnQ&t=75s) | HF 模型卡 | ✅已核實(⚠️口徑:非星號欄引自各家報告) |
| 官方承認與頂尖閉源有差距 | [2:05](https://www.youtube.com/watch?v=Efzph92EDnQ&t=115s) | news261214 | ✅已核實 |
| Claude Code harness、OSWorld 82 題離線子集、清華 65 題私有題 | [2:14](https://www.youtube.com/watch?v=Efzph92EDnQ&t=124s) | HF 模型卡腳註 | ✅已核實 |
| 並行工具調用、輸出長度相近、等待減少 | [2:27](https://www.youtube.com/watch?v=Efzph92EDnQ&t=137s) | news261214 / 更新日誌 | ✅已核實 |
| DeepSWE 1214 低檔約 14 分鐘 vs 舊版約 47 分鐘 | [2:42](https://www.youtube.com/watch?v=Efzph92EDnQ&t=152s) | 官方圖為圖片,文字無分鐘數 | ❓未能核實(讀不到圖) |
| AIHubMix 部分回覆 400、全回才 200 | [3:11](https://www.youtube.com/watch?v=Efzph92EDnQ&t=181s) | AIHubMix 遷移文章摘要 | ✅已核實(原則);❓巴黎東京案例細節與「關開關仍吐 4 個」未能核實 |
| Bug Hunt Bench 49 / 3.25、42.7 / 1.84、39.2 → 47.3、1.27 → 2.44 | [3:42](https://www.youtube.com/watch?v=Efzph92EDnQ&t=212s) | BenchLM 頁面(2026-12-14 快照) | ✅已核實 |
| GPT 6.2 Sol 同為 49 分要 3.89 美元 | [4:00](https://www.youtube.com/watch?v=Efzph92EDnQ&t=230s) | BenchLM:Xhigh 檔、牌價估算 | ⚠️需修正(檔位與計費基礎不同;Max 檔 54.7 / 7.00) |
| 1017 耗時 53 分、1214 為 31.7 分 | [4:09](https://www.youtube.com/watch?v=Efzph92EDnQ&t=239s) | BenchLM 無耗時欄 | ❓未能核實 |
| HN 榜單 127.5 / 123.5、43 分鐘、312 / 220 次 | [4:36](https://www.youtube.com/watch?v=Efzph92EDnQ&t=266s) | HN 主串前段無此貼文 | ❓未能核實 |
| Rithesh 33 題自測 | [5:05](https://www.youtube.com/watch?v=Efzph92EDnQ&t=295s) | 未找到原片 | ❓未能核實 |
| HN 1838 讚 / 795 則 | [5:36](https://www.youtube.com/watch?v=Efzph92EDnQ&t=326s) | HN 現為 2321 / 991(不同時刻) | ❓未能核實(量級合理) |
| Computer Use 能力 | [6:07](https://www.youtube.com/watch?v=Efzph92EDnQ&t=357s) | news261214 能力描述屬實;演示場景清單未對到 | ✅核實能力;❓未能核實場景 |
| 遞迴自我改進、兩套內部評測 | [6:22](https://www.youtube.com/watch?v=Efzph92EDnQ&t=372s) | news261214 | ✅已核實存在;結果為圖片、外界無法核實 |

**字幕還原**:官方簡中字幕,專有名詞(Terminal-Bench、SWE-sweep、OSWorld、Bug Hunt Bench、AIHubMix)皆與官方拼法一致,無需校正。「1214」為 12 月 14 日版本號。我沒有看影片畫面截圖,畫面上標的第三方來源連結未讀。

## 相關筆記

- [[agent-runtime-deepseek-harness-cordis]] — DeepSeek 自家 harness 與 agent runtime
- [[deepseek-search-fetch-api-agent-evidence]] — 1017 同日發布的搜尋與抓取 API,與 1017 模型卡數字
- [[axel-labs-deepseek-v4-1-flash-748b-single-rtx-4090-host-ram-why-qq]] — 同一模型家族的規格核實與本地部署
- [[deepseek-v4-engineering]] — DeepSeek V4 架構工程
- [[gemini-4-neon-harness-swe-sweep-12-8-vs-39-why-qq]] — 同一頻道,同樣談 harness 對基準成績的影響
- [[kimi-k3-1-pro-open-weight-coding-acceptance]] — 對照組 Kimi K3.1 Pro 的開放權重驗收

## 來源

- 影片:https://www.youtube.com/watch?v=Efzph92EDnQ
- DeepSeek 更新日誌:https://api-docs.deepseek.com/updates
- DeepSeek 1214 公告:https://api-docs.deepseek.com/news/news261214
- DeepSeek 定價頁:https://api-docs.deepseek.com/quick_start/pricing/
- Hugging Face 模型卡:https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- 魔搭:https://modelscope.cn/models/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Bug Hunt Bench(BenchLM):https://benchlm.ai/benchmarks/bug-hunt-bench
- AIHubMix 遷移文章:https://aihubmix.com/blog
- HN 主串:https://news.ycombinator.com/item?id=50889013
