# Freehand:微軟把 Agent 框架砍到只剩 200 字加一個 Bash,為何反而更好更省?(Why QQ × 論文與程式碼核實)

> **來源影片:**〈微软把 Agent 框架砍掉一大半,效果反而提升了?〉Why QQ,2026-12-08 上傳,約 11 分 6 秒(`NkmnP1uJDuU`,官方字幕)。
> **整理方式:**時間標籤取自帶時間字幕,連結提前 10 秒。我讀了 **arXiv 論文 HTML 全文(約 12.5 萬字)**、專案頁、README,並 **clone repo 讀完** `src/freehand/prompt.md`、`docs/security.md`、`docs/benchmarks.md`、`docs/config.md`(暫存已刪)。
> **利益揭露:**說明欄只附專案頁連結,無業配字樣。⚠️ **所有成績是論文作者(微軟研究院、西安交大、浙大、復旦)自測**,尚無獨立複現;README 自稱 alpha。

## 一句話

> **論文《Freehand: The Bitter Lesson Comes to Agent Harnesses》:給強模型「一個 shell、自己管記憶、一個用量計」,其餘全讓模型決定,在 5 個領域、11 個「基準 × 模型」設定裡分數更高、成本更低、時間更短。**但這**只對前沿模型成立**;換成次一級模型,有預設框架的官方 harness 反而贏 5.1 至 6.7 分。**影片的機制舉例(「50 行讀取限制」「3 秒超時」)在論文裡找不到**,見下表。

```mermaid
flowchart TD
    A["傳統 harness<br/>長 prompt 加 20 多個工具<br/>固定超時 自動壓縮記憶"] --> B["前沿模型<br/>被框架拖累 稱為牢籠"]
    A --> C["次級模型<br/>框架是拐杖 分數較高"]
    D["Freehand<br/>約 200 字 加 單一 bash"] --> E["前沿模型<br/>分數高 成本約低一半"]
    D --> F["次級模型<br/>輸 5.1 至 6.7 分"]
    D -.-> G["代價 無沙箱<br/>要放在隔離容器"]
```

## 一、核實總表

| 影片說法 | 判定 | 依據 |
|---|---|---|
| 微軟研究院放出名叫 Freehand 的論文([0:06](https://youtu.be/NkmnP1uJDuU?t=0)) | ✅ | arXiv 2612.02442,2026-12-01 提交 v1,標題〈Freehand: The Bitter Lesson Comes to Agent Harnesses〉;作者 Zezi Zeng 等 10 人 |
| 系統提示詞約 200 字、只給一個原生 Bash、20 多個專用工具全拿掉([1:44](https://youtu.be/NkmnP1uJDuU?t=94)、[1:56](https://youtu.be/NkmnP1uJDuU?t=106)) | ✅ | repo `src/freehand/prompt.md` **202 個字**;README:「about 200-word runtime description, one `bash` tool」「20+ preset tools」 |
| 模型自己決定規劃、寫拋棄式腳本、設超時([2:00](https://youtu.be/NkmnP1uJDuU?t=110)) | ✅ | 論文:`timeout_s` 可由模型指定 1 至 86,400 秒,**省略時預設 120 秒**(`config.json`) |
| 錯誤訊息原封不動彈回、幾乎沒寫重試邏輯([2:08](https://youtu.be/NkmnP1uJDuU?t=118)) | ❓ 未能核實 | 我讀到的全文與 repo 沒有這句;論文只說回傳合併的 stdout/stderr 與退出碼 |
| 橫跨五大領域 11 項基準測試([2:26](https://youtu.be/NkmnP1uJDuU?t=136)) | ⚠️ 需修正 | 是 **5 個基準 × 3 個前沿模型家族 = 11 個「模型 × 基準」設定**,不是 11 個基準。五個基準:Terminal-Bench 4(63 題)、Terminal-Bench Science(70)、Agents' Last Exam(105)、OSWorld 2.1、AutomationBench |
| 平均高出 5.1 分([2:41](https://youtu.be/NkmnP1uJDuU?t=151)) | ✅ | 摘要:「by 5.1 points on average at 49% lower cost」 |
| API 成本下降 49%([2:48](https://youtu.be/NkmnP1uJDuU?t=158)) | ⚠️ 論文 49%,README 與專案頁寫 **45%** | 論文:加總 49.2%、等權平均 46.4%;README 的 45% 與論文不一致,**引用請標明用哪個** |
| 傳統框架每次對話吞掉幾千個 Token 的工具 JSON 定義([3:09](https://youtu.be/NkmnP1uJDuU?t=179)) | ⚠️ 數字不同 | 論文 Table 1:靜態前綴(指令加工具 schema)**Codex CLI 約 15.1K、Gemini CLI 約 9.5K、Claude Code 約 8.5K、DeepSeek Harness 約 6.5K token,Freehand 約 0.35K**。影片說「幾千」偏低 |
| 規定單次讀 50 行,1000 行檔案要連續呼叫 20 次([3:17](https://youtu.be/NkmnP1uJDuU?t=187)) | ❌ 論文與 repo 找不到 | 全文與 repo 都搜過;最近的是 Pi 的「2,000 行 / 50 KiB 頭尾截斷」。**影片這個舉例應視為影片自己的說明,不是論文數字** |
| 框架寫死 3 秒超時,命令被掐斷([3:30](https://youtu.be/NkmnP1uJDuU?t=200)) | ❌ 論文找不到 3 秒 | 論文實際:**mini-swe-agent 寫死 30 秒超時**(強迫它 334 次輪詢)、**Claude Code 120 秒截止**;「3 秒」疑為 30 秒之誤 |
| 遇到 1000 行日誌,模型自己 grep/awk,不分頁([3:56](https://youtu.be/NkmnP1uJDuU?t=226)) | ✅ 方向 | 論文 (b):「OpenCode 的讀檔會整份 PDF 載入且每次重送,Freehand 改用 grep 轉換後的文字」 |
| Hacker News 一篇談 Agent 記憶系統的帖子 500 多贊、160 多位工程師分享([4:33](https://youtu.be/NkmnP1uJDuU?t=263)、[5:17](https://youtu.be/NkmnP1uJDuU?t=307)) | ❓ 未能核實 | 我在 HN 沒找到對應的貼文(搜尋只出現較小的討論串) |
| 自動摘要記憶會把關鍵細節抹平([4:39](https://youtu.be/NkmnP1uJDuU?t=269)) | ✅ 方向 | 論文把「該帶什麼證據進下一輪」列為三個決策之一,批評主流 harness 用**門檻式自動壓縮**:Codex 在視窗 90% 自動摘要、Gemini CLI 門檻壓縮加輸出遮罩、DeepSeek 以 8,192 字元輸出修剪加 80% 自動摘要 |
| Sutton《苦澀的教訓》2019 年([6:01](https://youtu.be/NkmnP1uJDuU?t=351)) | ✅ | 論文標題與核心論點;Sutton 該文為 2019 年 |
| 換成次一級小模型,結果反轉,傳統框架高 5.1 至 6.7 分([7:37](https://youtu.be/NkmnP1uJDuU?t=447)、[7:52](https://youtu.be/NkmnP1uJDuU?t=462)) | ✅(⚠️ 與前面的 5.1 不是同一個數) | Figure 5:各第一方 harness 比 Freehand 高 5.1–6.7 pp;**「5.1」只是巧合**:前面的 +5.1 是前沿模型平均增益,這裡是 DeepSeek Harness 的最小差距 |
| 生產環境不能直接給 Bash,需要沙箱([8:18](https://youtu.be/NkmnP1uJDuU?t=488)) | ✅ | README:「Freehand has no sandbox: the model's commands run with your permissions」;論文影響聲明:要在隔離容器或虛擬機中跑;`docs/security.md`:「Repository content is untrusted input」 |

## 二、論文給的更完整數據

### 小模型反轉(Terminal-Bench 4,第一方減 Freehand)

| 模型 | 第一方 harness | 第一方 | Freehand | 差距 |
|---|---|---|---|---|
| GPT-6 Sol | Codex | 34.9% | 29.2% | 5.7 |
| Claude Sonnet 5.5 | Claude Code | 41.6% | 34.9% | **6.7** |
| DeepSeek V4.1 Flash | DeepSeek Harness | 28.9% | 23.8% | **5.1** |

### 前沿模型舉例(分數與每題成本)

| 基準 | 模型 | Freehand | 第一方 |
|---|---|---|---|
| Terminal-Bench 4 | Claude Opus 5.5 | 61.9%,$3.38 | Claude Code 54.9%,$4.91 |
| Terminal-Bench 4 | GPT-6-astra | 57.1%,$3.34 | Codex 54.6%,$6.13 |
| OSWorld 2.1 | GPT-6-astra | 76.2%,$4.51 | Codex 68.3%,$15.33 |

- **Freehand 在 11 / 11 個設定裡同時分數最高、成本最低;**其他 harness 耗時多 17%–62%。
- 比較對象:Codex、Claude Code、Gemini CLI、OpenCode、Pi、DeepSeek Harness,另有 mini-swe-agent(只在 Terminal-Bench 4 搭 GPT-6-astra)。

### 作者自己寫的限制
- **統計力不足:**「63–70 題的二元任務、3–5 輪,無法單獨分辨 2–6 個百分點的差異」。
- **成本口徑:**用牌價算;部分基準線的用量記錄不完整,論文稱報告的成本是**下限**;等待 429/5xx 退避的時間不計入。repo 的基準轉接器用統一單價(輸入 $10、快取輸入 $1、輸出 $50 / 百萬 token)。
- **沙箱與模型等級:**見上表;README 明講「Use it with a frontier model」「With lower-tier models the order reverses」。

## 三、影片重點

### 1. 為什麼說框架在「和模型吵架」([從 0:31 開始](https://youtu.be/NkmnP1uJDuU?t=21))
- Reddit 高讚評語:省 49% 代表以前近一半帳單是框架在和模型吵架([0:31](https://youtu.be/NkmnP1uJDuU?t=21))。
- 過去兩年的標準動作:長系統提示、20–30 個封裝工具、外掛記憶管理、固定超時熔斷([0:49](https://youtu.be/NkmnP1uJDuU?t=39)–[1:19](https://youtu.be/NkmnP1uJDuU?t=69))。

### 2. Freehand 做了什麼([1:31](https://youtu.be/NkmnP1uJDuU?t=81)–[2:13](https://youtu.be/NkmnP1uJDuU?t=123))
- 提示詞砍到約 200 字、工具列只剩一個 Bash,任務規劃、批次腳本、超時設定都交給模型。
- **論文用的說法是**:給模型「a shell, its own memory, and a meter」(一個 shell、自己的記憶、一個用量計)。

### 3. 為什麼更省([3:02](https://youtu.be/NkmnP1uJDuU?t=172)–[4:27](https://youtu.be/NkmnP1uJDuU?t=257))
- 真正有論文數據的是:**靜態前綴 token**(15.1K 對 0.35K)、**寫死的超時迫使輪詢**(30 秒 → 334 步)、**整份 PDF 被反覆重送**。
- 影片的「50 行」「3 秒」要當成**情境舉例**,不要當論文數字。

### 4. 記憶:別替模型做壓縮([4:39](https://youtu.be/NkmnP1uJDuU?t=269)–[5:54](https://youtu.be/NkmnP1uJDuU?t=344))
- 自動摘要會把行號、環境變數這類關鍵細節抹平;影片稱不少工程師改成「讓模型自己寫一份純文字 Markdown 備忘」。
- 論文的做法類似:**讓模型自己管記憶**。HN 那篇我沒找到,不能引為證據。

### 5. 苦澀教訓與拐杖變牢籠([6:01](https://youtu.be/NkmnP1uJDuU?t=351)–[7:22](https://youtu.be/NkmnP1uJDuU?t=432))
- 能力弱時,框架是拐杖;能力越過臨界點,框架變牢籠。論文章節名 "From crutch to cage" 就是這個意思。

### 6. 邊界:小模型與安全([7:37](https://youtu.be/NkmnP1uJDuU?t=447)–[9:03](https://youtu.be/NkmnP1uJDuU?t=533))
- 小模型要保留框架(上表差 5.1–6.7 分);企業環境不能直接給最高權限 Bash:提示詞注入、誤刪、洩漏金鑰([8:35](https://youtu.be/NkmnP1uJDuU?t=505)–[8:46](https://youtu.be/NkmnP1uJDuU?t=516))。

### 7. 影片的建議:未來把「安全」放在作業系統邊界([9:03](https://youtu.be/NkmnP1uJDuU?t=533)–[9:40](https://youtu.be/NkmnP1uJDuU?t=570))
- 輕量隔離沙箱、網路出入站白名單、檔案系統快照回滾、高危動作人工審批;**圍欄在外、圍欄內放手**。

## 四、我的判斷

| 觀點 | 說明 |
|---|---|
| 結論可信但有前提 | 數字都在論文裡找得到,但是作者自測、統計力有限(63–70 題);要說「全面更好」還太早 |
| 影片的機制舉例要降級 | 「50 行」「3 秒」不是論文數字;**論文有的才是 token 前綴與 30 秒/120 秒超時** |
| 成本要看口徑 | 49%(論文)與 45%(README)不一致;成本是下限且用牌價 |
| 最實用的是「刪減實驗」 | 影片最後的三個小測試(刪八成套話、撤重複工具、關自動摘要)成本低,可直接在自己的 Agent 上試 |

## 應用案例

### 案例 1|做自己的 Agent:先做刪減實驗
- 把系統提示刪掉八成套話,只留目標與硬性禁忌([9:51](https://youtu.be/NkmnP1uJDuU?t=581)–[10:03](https://youtu.be/NkmnP1uJDuU?t=593));把功能重疊的查詢工具撤掉,換成通用腳本或檔案檢索([10:07](https://youtu.be/NkmnP1uJDuU?t=597)–[10:11](https://youtu.be/NkmnP1uJDuU?t=601))。**每次只改一項,記錄品質與 token**。

### 案例 2|選模型與框架的搭配
- 用前沿模型:試著降低框架介入;用小模型或端側模型:保留預設工具與步驟引導([7:55](https://youtu.be/NkmnP1uJDuU?t=465)–[8:11](https://youtu.be/NkmnP1uJDuU?t=481))。**框架的厚度要隨模型能力調整**。

### 案例 3|讓長任務的記憶可審視
- 與其開自動摘要,不如讓模型自己維護一份結構化進度文件([10:14](https://youtu.be/NkmnP1uJDuU?t=604)–[10:21](https://youtu.be/NkmnP1uJDuU?t=611));出問題時你能看見它記了什麼。

### 案例 4|上線前的安全清單
- 沙箱、網路白名單、快照回滾、高危動作審批([9:19](https://youtu.be/NkmnP1uJDuU?t=549)–[9:30](https://youtu.be/NkmnP1uJDuU?t=560));**不要把這個 harness 直接放在有生產金鑰的機器上**。

## 相關筆記

- [[agentic-harness-engineering-observability-evolution]] — harness 工程與可觀測性的演進
- [[agent-harness-launches-august-2026]] — 2026 年 8 月各家 Agent harness 發布對照
- [[codex-as-a-platform-open-agent-harness]] — Codex 作為開放 harness 的設計
- [[graph-engineering-node-edge-state]] — 與「固定工作流」相對的另一種 Agent 結構
- [[issue-141]] — GitHub 週報第 141 期:Freehand runtime 原始碼對照,財報案例 OpenCode 實為 $13.09

## 來源

- 影片:[https://youtu.be/NkmnP1uJDuU](https://youtu.be/NkmnP1uJDuU)(Why QQ,2026-12-08,官方字幕,帶時間)
- [Freehand 專案頁](https://microsoft.github.io/FreeHand/)、[arXiv 2612.02442(HTML v1)](https://arxiv.org/html/2612.02442v1)(讀約 12.5 萬字全文)、[GitHub microsoft/FreeHand](https://github.com/microsoft/FreeHand)(clone 讀完,暫存已刪)
- [Sutton:The Bitter Lesson(2019)](http://www.incompleteideas.net/IncIdeas/BitterLesson.html)(影片引用,我未重新開啟)
