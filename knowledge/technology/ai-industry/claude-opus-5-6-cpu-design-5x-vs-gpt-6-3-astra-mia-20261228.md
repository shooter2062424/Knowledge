# Claude Opus 5.6 的 CPU 速度是 GPT-6.3 Astra 的 5 倍？設計同一顆芯片的對照與查證

> **來源**
> - 影片:[Claude Opus 5.6 的 CPU 速度是 GPT-6.3 Astra 的 5 倍｜PlayStation 玩家料可 AI｜律師 靠 AI 保公司｜上 AI 日報](https://www.youtube.com/watch?v=dPhANS99TYI)
> - 頻道:Mia 码上 AI(馬上 AI 日報)
> - 上傳日期:2026-12-28;長度 10:03
> - 逐字稿說明:無官方字幕，逐字稿以 faster-whisper large-v3-turbo 轉錄（音訊以 `--remote-components ejs:github` 取得），非官方字幕。影片中的時間點皆取自帶時間的逐字稿;影片畫面截圖另於 2026-12-29 以 `transcript_tools.py frames` 取得。

## 重點整理

- **影片主張**:同一題目（由開發者 Alexei Normov 出題）要求設計一顆處理器（CPU）。影片說 GPT-6.3 Astra 用了 43 分鐘、花約 8.78 美元、1215 項測試全部通過;Claude Opus 5.6 寫了約 24 小時、花約 97 美元、還有兩項沒過,並稱兩顆 CPU 跑起來後 Opus 的速度是 Astra 的 5 倍（[0:01]、[0:05]、[0:15]、[0:20]、[0:29]）。
- **面積**:畫面顯示 Astra 佔用 38%、Opus 94%（[0:34]、[0:36]）。影片說 Opus「幾乎蓋滿」。
- **關鍵查證結論**:影片裡的「5 倍」沒有被畫面或任何可核實來源直接支撐。畫面上的速度圖只寫「0 趟」對「2 趟」，單位未定義（[0:29]）;影片沒有交代兩個設計的任務條件（同一套 harness？同一個 effort 設定？同一個時間預算？）。因此這個頭條數字判定為**未能核實**。
- **廠商官方資料沒有提到這個任務**:Anthropic 的 Opus 5.6 發布文（2026-12-21）與 OpenAI 的 GPT-6 Astra 頁，都沒有 CPU 設計、RISC-V 或這個 24 小時 CPU 任務的描述。OpenAI 的芯片設計文章講的是另一組評測（見延伸一），且只提到 GPT-6.2 Astra，沒有提到 GPT-6.3 Astra 或 Claude Opus 5.6。
- **Opus 的「24 小時」有一部分有佐證**:Anthropic 發布文引用合作夥伴的話，說 Opus 5.6「從單一提示詞開始，持續 24 小時保持動能」，但那是高階創意工作，不是 CPU 任務。
- **PlayStation 條目（影片的另一則新聞）已部分核實**:Sony 的 PlayStation 隱私政策（Version 10，2026.08）確實寫明可用個人資料「開發與訓練人工智慧與機器學習模型」，且政策「Your Choices and Rights」列出的選項中沒有 AI 訓練的退出選項（見延伸三）。

## 影片架構

| 時間標記 | 段落 | 重點 |
|---|---|---|
| [0:00]–[1:12] | 01 GPT 與 Claude 各設計一顆芯片 | 43 分鐘 vs 24 小時;8.78 美元 vs 97 美元;1215 項測試;面積 38% vs 94%;速度「5 倍」;第 20 小時 Opus 找出自己的錯誤、前 5 版作廢;只有 2.4 小時在動手 |
| [1:12]–[1:17] | 開場 | 主持人自介，進入 AI 日報 |
| [1:17]–[3:05] | 02 PlayStation 隱私政策 | Sony 把個人資料用於 AI 訓練;PS5 設定可選「只提供有限的資料」 |
| [3:05]–[4:00] | 03 Claude 桌面版被抓包 | 桌面版內含檢查電腦的程式;Anthropic 說是針對部分帳號的測試,已關閉 |
| [4:00]–[5:00] | 04 韓國教授靠 AI 打贏保險公司 | 不請律師,用 AI 逐項核對證據 |
| [5:00]–[6:00] | 05 冒牌 AI 網站與 Opus 5.6 生成的「真人」 | 真人假裝 AI 的服務;Opus 5.6 用 17000 行程式生成人臉 |
| [6:03]–[6:52] | 06 Opus 5.6 生成的 25 秒影片 | 光速僅 4 米/秒的世界 |
| [6:52]–[7:51] | 07 循環（loop）提升模型表現 | Grok 4.8、NVIDIA 小模型的「同一段路走一遍」 |
| [7:51]–[8:37] | 08 獨立遊戲作者與 AI | 作者停更、AI 讓非遊戲開發者快速做出畫面 |
| [8:37]–[9:14] | 09 Hacker News 的「我好累」 | AI 省下的時間沒變成休息 |
| [9:14]–[10:03] | 結語 | 「做完就停」與「等待佔 90% 時間」的說法 |

## 延伸：影片提到但沒細講的概念

### 一、CPU 設計任務（題目與評分方式）

影片只說「由 Alexei Normov 出題,設計一顆處理器（電腦的大腦）」（[0:09]–[0:13]），沒有說指令集（ISA）、時脈、測試套件或評分規則。

- **同類官方評測（非本片任務）**:OpenAI 的 [Advancing chip design with our models](https://openai.com/index/advancing-chip-design-with-our-models/) 談的是 PicoRV32 與 OpenTitan Ibex 兩顆 32 位元 RISC-V 核心。任務為 (1) RTL 最佳化、以吞吐量（每秒執行指令數）為目標，(2) 依規格從頭設計。評分規則是：模擬檢查失敗或面積超過原核心 16 倍者記 0 分;通過者以每週期指令數（IPC）乘上最高時脈計分。該文用了約 112,000 token 的預算，並提到 9,881 次評分執行，但**沒有說明 reasoning effort 與 harness 設定**。
- **判定**:本片的「CPU 設計題」與上述任務不是同一題。我們無法確認影片所指任務的指令集、測試或評分規則。→ **未能核實**（任務本身）;OpenAI 的評分定義可作為「芯片設計評測通常怎麼定義」的參考，已核實。

### 二、「速度」與「5 倍」的定義

- 影片沒有定義「速度」。畫面上是一個「0 趟」對「2 趟」的刻度（[0:29]），單位不明。
- OpenAI 上面那篇文章把吞吐量定義為「核心每秒能執行的指令數」，並以 IPC × 最高時脈計分。但那是 OpenAI 的評測定義，不是本片的定義。
- **判定**:「5 倍」在畫面上無法對應到可量化的數字，影片也沒說明哪一個指標。→ **未能核實**。依查證規則，條件（同一任務、同一 harness、同一 effort 設定）在影片與可取得的來源中都沒有顯示，故頭條數字不能當成事實。

### 三、模擬器 / 基準測試

影片只說「1200 多項測試」（[0:17]）（畫面實際顯示「1215 項全過」）與「還有兩項沒過」（[0:22]），沒有說出測試套件或模擬器名稱。

- Anthropic 的 Opus 5.6 發布文提到的模擬案例是「在瀏覽器分頁裡跑 Linux 桌面的虛擬電腦」與「模擬的電路板」，皆為該公司自己的示範，並非本片的 CPU 測試。
- OpenAI 的文章提到的驗證工具是 Yosys（估算最高時脈）與未命名的模擬檢查套件，同樣不是本片所指。
- **判定**:影片使用的測試套件與模擬器**未能核實**。

### 四、PlayStation 條目（Sony 隱私政策）

影片說：Sony 更新 PlayStation 隱私政策，個人資料可用於訓練 AI（[1:23]–[1:34]）；「新規則 9 月底就生效」（[1:51]）；PS5 設定中可把主機資料改成「只提供有限的資料」（[2:02]–[2:08]）。

- **Sony 官方隱私政策**（[PlayStation Privacy Policy, en-gb](https://www.playstation.com/en-gb/legal/privacy-policy/)，版本 Version 10 (2026.08)）確實寫有：個人資訊可用於「開發與訓練人工智慧與機器學習模型」（Services 段）。
- 同一頁的「Your Choices and Rights」寫明：「You can choose whether we collect only the limited data that is necessary to provide our Services, or full data to provide a richer experience.」並未列出 AI 訓練的退出選項。
- 官方頁沒有給出生效日期（只標版本號）。影片說的「9 月底生效」，我們只在搜尋摘要的二手報導中看到 "Effective September 29, 2026"，未打開原文核實。
- PS5 的具體選單路徑（用戶和帳號 → 隱私 → 主機資料）在官方頁沒有逐步寫出，我們也沒有打開 PS5 介面核實。

## 應用案例

**情境:想比較兩個 AI 模型在一個長任務上的表現，該怎麼看這種影片？**

假設你要比較 Astra 與 Opus 在某個工程任務上的差異。影片給的是「43 分鐘 vs 24 小時」與「8.78 美元 vs 97 美元」，這兩組數字各自都有可能成立，但要做出比較，你至少要確認：

1. 兩邊是否跑同一個任務、同一份規格（本片：只說是同一題，題目原文沒有放出）;
2. 兩邊的 effort 與 harness 是否相同（Anthropic 發布文寫明分數「取各模型最高 effort」，等於預設不一定同條件）;
3. 指標定義是什麼（本片的「速度」與「5 倍」都沒定義）。

對照做法:先找到廠商或獨立評測的原始定義（例如 OpenAI 芯片文章的 IPC × 時脈），再決定要不要相信影片的數字。在這個例子中，影片的 5 倍無法通過這三項檢查，所以它比較適合當作「有人這樣說」的線索，而非結論。

## 附錄：查證紀錄

| 主張 | 判定 | 依據 |
|---|---|---|
| Astra 用 43 分鐘交卷（[0:01]） | 未能核實 | 只有影片與作者的 X 貼文截圖來源，X 頁面回 402，未能讀取 |
| Opus 寫了 24 小時（[0:05]） | 未能核實 | 同上;Anthropic 發布文的 24 小時描述是創意工作，不是此 CPU 任務 |
| Astra 花約 8.78 美元（[0:15]、畫面 [0:20]） | 未能核實 | 畫面有 $8.78 字樣，但沒有成本計算方式與 token 數 |
| Opus 花約 97 美元（[0:20]） | 未能核實 | 只有旁白，取樣畫面中沒有看到此數字 |
| Astra 1215 項測試全過（[0:17]、畫面 [0:17]） | 未能核實 | 畫面有「1215 項全過」字樣;測試套件未公開，無法核實 |
| Opus 有兩項沒過（[0:22]） | 未能核實 | 只有旁白 |
| 兩顆 CPU 跑起來，Opus 的速度是 Astra 的 5 倍（[0:29]） | **未能核實** | 畫面為「0 趟 vs 2 趟」，單位未定義;影片未說明任務、harness、effort 條件 |
| Astra 面積 38%、Opus 94%（[0:34]、[0:36]） | 未能核實 | 畫面有數字，但沒有說明分母（題目給的面積上限）;無其他來源 |
| Opus 第 20 小時找出錯誤、5 版作廢（[0:38]–[0:42]） | 未能核實 | 只有旁白 |
| Opus 真正動手只有 2.4 小時（[0:58]） | 未能核實 | 只有旁白 |
| 出題者說會選 Opus 那顆（[0:53]、畫面 [0:53]） | 未能核實 | 畫面有字幕，來源是作者;無其他佐證 |
| 出題者為 Alexei Normov（[0:09]） | 未能核實 | 畫面來源標示為 X 帳號 @naumov_0，但 X 頁面回 402，無法確認名字與帳號的對應 |
| Anthropic Opus 5.6 發布日期 2026-12-21 | **已核實** | [Anthropic 發布文](https://www.anthropic.com/news/claude-opus-5-6)（WebFetch 摘要讀取） |
| Anthropic 發布文談 CPU 設計或 RISC-V | **不存在** | 同上，摘要中沒有相關段落 |
| Opus 5.6「24 小時從單一提示詞保持動能」 | 已核實（僅限創意工作） | 同上，引述 Sean Ward（iGent）;不適用於本片的 CPU 任務 |
| OpenAI 芯片文章談 GPT-6.2 Astra 的 RISC-V 評測 | 已核實（僅限該文） | [OpenAI 芯片設計文章](https://openai.com/index/advancing-chip-design-with-our-models/)（WebFetch 摘要讀取）;提到 GPT-6.2 Astra，無 GPT-6.3 或 Opus 5.6 |
| GPT-6.3 Astra 有官方 model card 或 CPU 結果 | 未能核實 | [GPT-6 Astra 頁](https://openai.com/index/gpt-6-astra/) 只有一則 2026-12-11 banner 連到「GPT-6.3 Astra」;`gpt-6-3-astra` 獨立頁回 404 |
| Sony 隱私政策寫明可用於 AI 模型訓練 | **已核實** | [PlayStation Privacy Policy (en-gb)](https://www.playstation.com/en-gb/legal/privacy-policy/)，Services 段（WebFetch 摘要讀取） |
| Sony 政策沒有 AI 訓練的退出選項 | **已核實** | 同上，Your Choices and Rights 段未列 AI 訓練 |
| PS5 可選「只提供有限的資料」 | **已核實**（選項存在） | 同上，Your Choices and Rights 段;PS5 介面路徑未核實 |
| 新規則 9 月底生效 | 未能核實 | 官方頁只標 Version 10 (2026.08);二手報導寫 Effective September 29, 2026，未打開原文 |

**需修正 / 補充說明**:影片本身沒有錯到可以直接判為需修正的具體事實,但頭條的「5 倍」與「24 小時」在本查證中無法成立為已核實的結論，應視為作者的主張。

## 相關筆記

- [[claude-opus-5-6-sonnet-5-6-release-cost-effort-safeguards-why-qq-alchemist]]:Opus 5.6 發布、成本與 effort 設定（本篇的官方發布文佐證）
- [[gpt-6-3-astra-release-native-audio-video-gary-why-qq-mia]]:GPT-6.3 Astra 發布與原生音訊影片能力
- [[gpt-6-2-astra-sol-reliability-regression-theo-system-card-why-qq]]:GPT-6.2 Astra 的 system card 與可靠性回歸
- [[gpt-6-astra-token-efficiency-and-harness]]:Astra 的 token 效率與 harness 條件
- [[claude-model-vs-effort-diagonal-fable-low-sonnet-max-agent-alchemist]]:模型與 effort 的對角比較（比較時條件一致的重要性）
- [[architect-replaced-opus-5-6-japan-word-ai-mia-20261227]]:同一頻道的 Opus 5.6 報導，可對照作者的報導風格
- [[mia-claude-photo-geolocation-privacy-20261230]]:同一頻道的 Claude 照片定位影片查證(Bellingcat 實測與隱私風險)

## 來源

以下為本次實際讀取（或嘗試讀取）的來源。WebFetch 為摘要式讀取，不是原文全文逐字閱讀。

- 影片:https://www.youtube.com/watch?v=dPhANS99TYI（逐字稿與畫面截圖）
- Anthropic 發布文:https://www.anthropic.com/news/claude-opus-5-6（讀取，已核實部分）
- OpenAI 芯片設計文章:https://openai.com/index/advancing-chip-design-with-our-models/（讀取）
- OpenAI GPT-6 Astra 頁:https://openai.com/index/gpt-6-astra/（讀取）
- PlayStation 隱私政策:https://www.playstation.com/en-gb/legal/privacy-policy/（讀取）
- 讀取失敗（未能核實）:
  - X 作者頁 https://x.com/naumov_0 回 HTTP 402
  - https://openai.com/index/gpt-6-3-astra/ 回 HTTP 404
- 只見於搜尋結果、未打開的二手報導（未作為已核實依據）:Invenglobal、GadgetReview、Analytics Insight 關於 PlayStation 政策的報導
- 搜尋結果中未打開的 HWBusters 比較文（hwbusters.com）：未作為依據

![Astra 花費 8.78 美元、通過 1215 項測試（影片 [0:17]–[0:20]）](assets/claude-opus-5-6-cpu-design-5x-vs-gpt-6-3-astra-mia-20261228/f20-cost-and-tests.jpg)

![速度對照「0 趟」vs「2 趟」，影片稱為 5 倍（影片 [0:29]）](assets/claude-opus-5-6-cpu-design-5x-vs-gpt-6-3-astra-mia-20261228/f30-speed-meter.jpg)

![面積佔用：Astra 38%、Opus 94%（影片 [0:36]）](assets/claude-opus-5-6-cpu-design-5x-vs-gpt-6-3-astra-mia-20261228/f38-area-occupancy.jpg)

![兩顆芯片的並列畫面，字幕寫「出題的人說會選 Opus 那顆」（影片 [0:53]）](assets/claude-opus-5-6-cpu-design-5x-vs-gpt-6-3-astra-mia-20261228/f55-two-chips.jpg)
