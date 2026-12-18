# Freehand:微軟把 Agent 框架砍到只剩 200 字加一個 Bash,為何反而更好更省?(Why QQ × 論文與程式碼核實)

> **來源影片:**〈微软把 Agent 框架砍掉一大半,效果反而提升了?〉Why QQ,2026-12-08 上傳,約 11 分 6 秒(`NkmnP1uJDuU`,官方字幕)。
> **整理方式:**時間標籤取自帶時間字幕,連結提前 10 秒。我讀了 **arXiv 論文 HTML 全文(約 12.5 萬字)**、專案頁、README,並 **clone repo 讀完** `src/freehand/prompt.md`、`docs/security.md`、`docs/benchmarks.md`、`docs/config.md`(暫存已刪)。
> **第二支影片(2026-12-19 併入):**〈AI模型需要Harness吗?〉程序员老王,2026-12-17 上傳,11 分 49 秒(`TWQ6m6lnH64`,官方中文字幕)。**立場:**說明欄放了作者自己的付費 AI/Python 訓練營連結(本筆記不轉述)。
> **論文版本:**第一次整理讀的是 v1(2026-12-01);2026-12-19 改讀 **v2(2026-12-09)PDF 全文含附錄**,兩版數字有差,見第六節。整理日期 2026-12-19。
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
| 微軟研究院放出名叫 Freehand 的論文([0:06](https://youtu.be/NkmnP1uJDuU?t=0)) | ✅ | arXiv 2612.02442,2026-12-01 提交 v1、12-09 更新 v2;西安交大、浙大、復旦與微軟合著,作者 v1 列 10 人、v2 列 15 人 |
| 系統提示詞約 200 字、只給一個原生 Bash、20 多個專用工具全拿掉([1:44](https://youtu.be/NkmnP1uJDuU?t=94)、[1:56](https://youtu.be/NkmnP1uJDuU?t=106)) | ✅ | repo `src/freehand/prompt.md` **202 個字**;README:「about 200-word runtime description, one `bash` tool」「20+ preset tools」 |
| 模型自己決定規劃、寫拋棄式腳本、設超時([2:00](https://youtu.be/NkmnP1uJDuU?t=110)) | ✅ | 論文:`timeout_s` 可由模型指定 1 至 86,400 秒,**省略時預設 120 秒**(`config.json`) |
| 錯誤訊息原封不動彈回、幾乎沒寫重試邏輯([2:08](https://youtu.be/NkmnP1uJDuU?t=118)) | ⚠️ 需修正 | 指令結果確實原樣回傳(合併 stdout/stderr 與退出碼);但 API 層有重試,`docs/config.md`:`request_max_retries` 預設 4、`stream_max_retries` 預設 5,斷線預設持續等待 |
| 橫跨五大領域 11 項基準測試([2:26](https://youtu.be/NkmnP1uJDuU?t=136)) | ⚠️ 需修正 | 是 **5 個基準 × 3 個前沿模型家族 = 11 個「模型 × 基準」設定**,不是 11 個基準。五個基準:Terminal-Bench 4(63 題)、Terminal-Bench Science(70)、Agents' Last Exam(105)、OSWorld 2.1、AutomationBench |
| 平均高出 5.1 分([2:41](https://youtu.be/NkmnP1uJDuU?t=151)) | ✅ | 摘要:「by 5.1 points on average at 45% lower cost」(v2;v1 寫 49%) |
| API 成本下降 49%([2:48](https://youtu.be/NkmnP1uJDuU?t=158)) | ⚠️ 舊版數字 | **49% 是 v1;v2(12-09)改為 45%**,與 README、專案頁一致。先前本筆記寫「README 與論文不一致」,是因為只讀了 v1 |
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
- **成本口徑:**用牌價算;部分基準線的用量記錄不完整,所以**基準線**的成本是下限(對 Freehand 的節省幅度偏保守);等待 429/5xx 退避的時間不計入。repo 的基準轉接器用扁平單價(輸入 $10、快取輸入 $1、輸出 $50 / 百萬 token),論文 v2 的 GPT-6-astra 另計快取寫入 $12.50。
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
| 成本要看版本與口徑 | 引用時用 v2 的 45%;49% 是 v1。金額用牌價計算 |
| 最實用的是「刪減實驗」 | 影片最後的三個小測試(刪八成套話、撤重複工具、關自動摘要)成本低,可直接在自己的 Agent 上試 |

## 五、第二支影片(程序员老王)的解說角度

Why QQ 那支偏重「框架和模型吵架」與安全邊界;老王這支的差異有四點。

1. **先解釋 Harness 為什麼會長大**([1:53](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=103s)–[3:30](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=200s)):一年前模型單靠自己做不完複雜任務,於是疊上三層:干活流程(長提示詞,第三方如 Superpowers、OpenSpec 再加更多)、二三十個專用工具與規則、門檻式上下文壓縮。三層對應論文的 A1 策略、A2 執行、A3 記憶。
2. **用三個軌跡案例講**「工具與限制如何讓模型多花錢」(PDF 財報、30 秒超時、桌面訂票),見下一節的圖。
3. **拐杖與牢籠**([9:58](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=588s)):同一套框架對弱模型是拐杖,對強模型是牢籠。
4. **工程師的心情**([10:40](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=630s)–[11:30](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=680s)):辛苦磨好的輔助輪,模型已經用不上;挑戰是在模型學會之後體面放手。這段是講者感想,不是研究結論。

![論文 Figure 7:四個軌跡案例](assets/freehand-microsoft-minimal-bash-harness-bitter-lesson-why-qq/fig7-cases-p12-crop10-7-91-57.jpg)

*論文 Figure 7(v2)。(a)–(c) 是**單次執行**,不是平均值。(d) 是老王沒講的第四例:良性任務的誤拒答。*

### 老王影片需要小心的地方

- **$70.77 對 $2.28 是挑出來的單次執行**(圖上數字,同 v1 內文)。v2 內文同一例寫 $71.45 與 $2.47(論文自己圖文不一);5 輪平均是 **$42.60 對 $4.27**,仍約 10 倍([7:41](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=451s))。
- **Codex 的 15.1K token 已含系統提示與工具定義**,不是「工具之外另有 5000 多 token」([1:40](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=90s))。
- **Freehand 並非完全不設限**:指令沒指定 `timeout_s` 時預設 120 秒,API 失敗有重試([4:46](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=276s))。
- **狀態列的最大上下文長度**只有在設定了 `context_window` 才顯示;`docs/benchmarks.md` 寫明基準測試的工作階段沒有記錄視窗,只顯示目前大小([4:59](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=289s))。

## 六、v1 到 v2 改了什麼

| 項目 | v1(12-01) | v2(12-09) |
|---|---|---|
| 相對第一方的成本降幅 | 49% | **45%**(只算 Astra 與 Opus 十組為 47%) |
| 十組平均每題成本(Freehand / 第一方) | $3.23 / $6.70 | $3.41 / $6.48 |
| GPT-6-astra 計價 | 輸入 $10、快取 $1、輸出 $50 | 加上**快取寫入 $12.50** |
| Terminal-Bench 4 astra,Freehand / mini-swe-agent | $3.12 / $4.21 | $3.34 / $4.33 |
| OSWorld 2.1 astra,Freehand 每題 | $3.96 | $4.51 |
| 附錄 | 無其他極簡框架比較 | 新增附錄 I(Terminus-2、DeepSeek Harness Minimal) |

平均分數增益 +5.1、11 組全勝、17–62% 耗時差在兩版摘要相同。成本變動與新增快取寫入單價方向一致(推定,論文沒有附版本差異說明)。老王影片 12-17 上傳,用的仍是 49%。

## 七、論文裡先前沒寫到的方法

### 1. Freehand 的上下文編輯怎麼運作(附錄 B)

```mermaid
flowchart LR
    A["第 t 輪結束<br/>對話寫入 transcript.json"] --> B["第 t+1 輪<br/>模型用 bash 改檔"]
    B --> C{"檔案有變且格式正確"}
    C -->|"是"| D["採用編輯後的內容"]
    C -->|"否"| E["維持原內容<br/>格式錯誤時回報"]
    D --> F["附上工具輸出與狀態列<br/>第 t+2 輪送出"]
    E --> F
```

- `transcript.json` 用供應商原生訊息格式。模型要看圖,就用 bash 把截圖 base64 後插成圖片區塊,看完再刪,因此**不需要任何看圖工具**。
- 沒改到的前綴照吃提示快取;改了要付一次部分快取重建,換取之後每輪少送。
- 狀態列格式:`[harness] turn <t> | context <c> tokens | total in <i> (cached <k>) out <o> | $<d> | <m> min elapsed`。
- repo 現況(HEAD `3a712af`,2026-12-17;GitHub 約 1.3 萬星、MIT):自動摘要壓縮是**可選功能,預設關閉**(`compaction.py`:`enabled: False`);0.1.5 版起,關閉狀態下若上下文塞不進視窗,仍會做一次保底摘要。repo 也長出網頁與桌面介面、MCP 等功能,和論文評測用的最小形態不是同一個範圍。

### 2. 模型實際怎麼管記憶(表 9、§5.3)

| 基準 | 平均輪數(astra / Opus) | 有編輯上下文的任務比例(astra / Opus) |
|---|---|---|
| AutomationBench | 15.9 / 10.6 | 0.2% / 2.2% |
| Agents' Last Exam | 19.9 / 20.7 | 23.8% / 6.7% |
| Terminal-Bench 4 | 30.1 / 54.0 | 39.7% / 28.6% |
| Terminal-Bench Science | 62.9 / 110.4 | 64.3% / 58.6% |
| OSWorld 2.1(含插入截圖) | 59.2 / 60.3 | 91.7% / 77.8% |

任務越長,模型越常自己整理,提示詞裡沒有任何「何時該刪」的規則。例:TB-Science 的 microarch-modeling,Codex 上下文一路漲到 241.6K、花 $25.13;Freehand 六次鋸齒式重置,峰值 48.7K、$9.32。

其他軌跡差異:Agents' Last Exam(astra)上,Freehand 有 85.1% 的呼叫是多段管線或自寫 Python,Codex 為 51.5%;Codex 每題平均 11.6 次 PTY 輪詢,Freehand 為 0;Claude Code 每題注入 38–199 則執行期提醒。

### 3. 重提示詞造成的誤拒答與依賴使用者(§5.4)

- 良性的蛋白質對接評分任務(zdock):原生 Codex 3/3 第一輪就拒絕,Freehand 3/3 完成。只把 Freehand 的提示詞換成 Codex 系統提示(其中沒有生物安全條款),10/10 拒絕;不換則 10/10 完成。
- `ff5_public_reconstruction` 遇到 SSRN 回 403:Codex 3/3 停下來向使用者要 PDF;Freehand 3/3 改用 SEC EDGAR 等公開來源重建。

這兩例是單一任務,說明機制可能發生,不代表發生率。

## 八、消融、統計檢定與弱模型

![論文 Figure 5:弱模型與前沿模型的反轉](assets/freehand-microsoft-minimal-bash-harness-bitter-lesson-why-qq/fig5-crutch-to-cage-p10-crop9-12-86-31.jpg)

*論文 Figure 5(v2):只在 Terminal-Bench 4、5 輪平均。*

### 消融(GPT-6-astra;表 7)

| 變體 | TB4 分數 / 每題成本 | ALE 分數 / 每題成本 |
|---|---|---|
| Freehand | 57.1% / $3.34 | 67.5% / $2.06 |
| 拿掉自管記憶,改 90% 自動摘要 | 56.8% / $3.52 | 67.7% / $2.43 |
| 裝回 Codex 提示詞與工具 | 54.6% / $5.07 | 63.7% / $3.44 |
| 原生 Codex | 54.6% / $6.13 | 63.6% / $4.64 |

**分數增益主要來自拿掉流程與專用工具;自管記憶主要省錢,分數沒有差別**(ALE 通過 ±3 個百分點的等效檢定;TB4 區間較寬,只能說沒測出差異)。

### 極簡不等於交權(附錄 I,v2 新增)

| 框架(astra) | TB4 | ALE |
|---|---|---|
| mini-swe-agent(30 秒寫死超時、六步流程) | 53.7% / $4.33 | 未測 |
| Terminus-2(tmux 按鍵注入、每步 60 秒) | 55.2% / $4.36 | 61.2% / $2.42 |
| DeepSeek Harness Minimal(單一 bash、固定 300 秒) | 54.6% / $3.91 | 67.2% / $3.17 |
| Freehand | 57.1% / $3.34 | 67.5% / $2.06 |

部分極簡基準線的用量記錄有缺漏,成本是下限。

### 統計檢定(附錄 G)

- 以「題目」為單位做配對置換檢定。11 組合併:+5.1 個百分點(95% CI 3.3–7.0),成本 -45.4%(36.1%–52.0%),皆 p<0.001。
- **單一設定就沒那麼穩:**第一方比較的 11 組中,7 組未校正 p<0.05,多重比較校正後只剩 4 組。
- 弱模型反轉的交互作用:Claude 家族 +13.7 個百分點(p<0.001);**GPT-6 家族 +8.3,95% CI -1.6 到 18.1,p=0.053,踩在邊界上**。DeepSeek 只有方向一致,沒有同家族的前沿對照。
- 弱模型組 Freehand 分數低但較便宜:GPT-6 Sol $1.02 對 $2.42,Sonnet 5.5 $1.32 對 $1.70。

### 讀數字前要知道的條件

- **「慢 17–62%」**出自 44 題(略過長尾、只取所有框架都正常跑完的題)的同機重跑,取各格「相對倍率」的平均。同一張表用平均分鐘直接相除只有 **10%–39%**(6.25 分對 6.89–8.70 分,本筆記自算)。主表正規化時間是 31.7 分對第一方 33.0 分,差約 4%;TB-Science astra 上 Freehand 反而比 Codex 慢 23.5 分。
- OSWorld 2.1 的基準線接官方桌面 GUI MCP(外加 shell),Freehand 只用 bash。
- Claude Opus 5.5 上,Freehand 遇分類器拒答會降級到 claude-opus-5 或 4.8 重試(比照 Claude Code 的做法,照實價計費)。
- 弱模型只測 Terminal-Bench 4;DeepSeek V4.1 Flash 是自架部署、沒有金額。
- 排除因 API 大小、圖片張數上限或拒答而中斷的題目後,Freehand 仍領先第一方 4.3 個百分點(十組口徑,排除前為 4.8)。
- 作者自己定位:這是「把決定權還給模型」方向的訊號,不主張自己做出了最強的極簡框架。

## 應用案例

### 案例 1|做自己的 Agent:先做刪減實驗
- 把系統提示刪掉八成套話,只留目標與硬性禁忌([9:51](https://youtu.be/NkmnP1uJDuU?t=581)–[10:03](https://youtu.be/NkmnP1uJDuU?t=593));把功能重疊的查詢工具撤掉,換成通用腳本或檔案檢索([10:07](https://youtu.be/NkmnP1uJDuU?t=597)–[10:11](https://youtu.be/NkmnP1uJDuU?t=601))。**每次只改一項,記錄品質與 token**。

### 案例 2|選模型與框架的搭配
- 用前沿模型:試著降低框架介入;用小模型或端側模型:保留預設工具與步驟引導([7:55](https://youtu.be/NkmnP1uJDuU?t=465)–[8:11](https://youtu.be/NkmnP1uJDuU?t=481))。**框架的厚度要隨模型能力調整**。

### 案例 3|讓長任務的記憶可審視
- 與其開自動摘要,不如讓模型自己維護一份結構化進度文件([10:14](https://youtu.be/NkmnP1uJDuU?t=604)–[10:21](https://youtu.be/NkmnP1uJDuU?t=611));出問題時你能看見它記了什麼。

### 案例 4|上線前的安全清單
- 沙箱、網路白名單、快照回滾、高危動作審批([9:19](https://youtu.be/NkmnP1uJDuU?t=549)–[9:30](https://youtu.be/NkmnP1uJDuU?t=560));**不要把這個 harness 直接放在有生產金鑰的機器上**。

### 案例 5|大檔案任務:先落地到硬碟再挑著讀
- 要從 100 份申報 PDF 找幾個科目:先 `pdftotext` 全部轉文字,再 `grep`/`sed` 只把命中段落讀進對話,不要讓讀檔工具整份載入後每輪重送(論文例:$13.09 對 $2.66,分數 0.914 對 0.915;影片 [6:11](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=361s)–[7:04](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=414s))。

### 案例 6|驗證自己的框架改動
- 固定模型與題組,一次只改一項(例如把固定超時改成模型可指定),每題跑數輪後**按題配對**比較分數與成本。論文顯示 63–70 題的二元任務分不出 2–6 個百分點,題數不夠時不要下結論。

## 附錄:老王影片查證紀錄

| 主張 | 影片時間 | 一手來源 | 結果 |
|---|---|---|---|
| 廠商各自配官方框架,含 Antigravity | [0:25](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=15s) | 論文評測的是 Gemini CLI,沒有測 Antigravity | ⚠️需修正(勿理解為論文測過) |
| 提示詞有好幾萬字 / 上萬字 | [0:34](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=24s)、[2:05](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=115s) | §2:Gemini CLI 3.9K 詞、Codex 3.3K 詞、OpenCode 1.5K 詞 | ⚠️需修正 |
| Codex 第一條指令 15000 多 token、23 個工具 | [1:18](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=68s) | 表 1、附錄 A | ✅已核實(含指令與工具定義) |
| 其中有找工具的工具 | [1:37](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=87s) | 附錄 A 的 Codex 23 入口清單沒有列工具搜尋 | ❓未能核實(未讀 Codex 原始碼) |
| 除此之外還有 5000 多 token 系統提示 | [1:40](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=90s) | 表 1 的 15.1K 已含預設指令 | ⚠️需修正 |
| 2026 年 3 月 Mythos Preview 發布 | [3:36](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=206s) | [Project Glasswing](https://www.anthropic.com/glasswing):2026-04-07 | ⚠️需修正 |
| 講者是第一批體驗者;年底常用模型都到 Mythos 水準 | [3:39](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=209s)、[3:58](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=228s) | 無 | ❓未能核實 |
| 系統提示約 200 詞、只有一個 Bash | [4:26](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=256s)、[4:36](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=266s) | `prompt.md` 202 詞、附錄 B | ✅已核實 |
| 不再管超時、重試 | [4:46](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=276s) | 附錄 B(預設 120 秒)、`docs/config.md`(重試) | ⚠️需修正 |
| 告訴模型目前與最大上下文長度 | [4:59](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=289s)–[5:02](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=292s) | `agent.py` 狀態列、`docs/benchmarks.md` | ⚠️需修正(最大值要有設定才顯示) |
| 何時、如何壓縮由模型決定 | [5:05](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=295s) | 附錄 B、`compaction.py` | ✅已核實(另有保底摘要) |
| 11 組全勝、平均高 5.1 分 | [5:40](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=330s)、[5:43](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=333s) | 表 2、表 10 | ✅已核實 |
| 花費少 49% | [5:46](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=336s) | v2 為 45% | ⚠️需修正(v1 數字) |
| 官方框架多花 17%–62% 時間 | [5:53](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=343s) | §4.2、附錄 H | ✅已核實(口徑見第八節;原文是其他各框架,不只官方) |
| 13.8 萬 token、909 萬、$13.09;27 輪、116 萬、$2.66 | [6:23](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=373s)–[7:02](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=412s) | Figure 7b | ✅已核實 |
| 讀完 PDF 後「又跑 44 輪」 | [6:29](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=379s) | 44 是總呼叫數,PDF 在第 3 次讀入 | ⚠️需修正 |
| 不到五分之一 | [7:04](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=414s) | $2.66 / $13.09 = 20.3% | ⚠️需修正(約五分之一) |
| mini-swe-agent 30 秒中斷、403 次、$70.77;Freehand 42 次、$2.28 | [7:29](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=439s)–[7:52](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=462s) | Figure 7c;v2 內文為 $71.45、$2.47 | ✅已核實(單次執行) |
| Codex 430 次、76 分、$57.45;Freehand 139 次、316 動作、21 分、$9.95 | [8:18](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=488s)–[8:53](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=523s) | Figure 7a | ✅已核實(單次執行) |
| Codex 因多次壓縮失去目標 | [8:25](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=495s) | 論文只記失敗,沒寫原因 | ❓未能核實 |
| 弱模型通過率低 5–7 個百分點;41.6% 對 34.9% | [9:27](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=557s)–[9:35](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=565s) | 表 8 | ✅已核實 |
| 弱模型容易迷路、腳本寫不對、不知何時清理 | [9:38](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=568s) | 論文對弱模型只給分數與用量 | ❓未能核實(講者解釋) |
| Sutton 總結 70 年規律,例子含自動駕駛 | [10:12](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=602s)–[10:36](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=626s) | [原文](http://www.incompleteideas.net/IncIdeas/BitterLesson.html)(2019-03-13):西洋棋、圍棋、語音、視覺 | ⚠️需修正(沒有自動駕駛) |

字幕還原:[4:10](https://www.youtube.com/watch?v=TWQ6m6lnH64&t=240s)「驗究」應為「研究」。影片數字以官方字幕與論文圖表核對,未另外截影片畫面。

## 相關筆記

- [[agentic-harness-engineering-observability-evolution]] — harness 工程與可觀測性的演進
- [[agent-harness-launches-august-2026]] — 2026 年 8 月各家 Agent harness 發布對照
- [[codex-as-a-platform-open-agent-harness]] — Codex 作為開放 harness 的設計
- [[graph-engineering-node-edge-state]] — 與「固定工作流」相對的另一種 Agent 結構
- [[issue-141]] — GitHub 週報第 141 期:Freehand runtime 原始碼對照,財報案例 OpenCode 實為 $13.09

## 來源

- 影片:[https://youtu.be/NkmnP1uJDuU](https://youtu.be/NkmnP1uJDuU)(Why QQ,2026-12-08,官方字幕,帶時間)
- 影片:[https://youtu.be/TWQ6m6lnH64](https://youtu.be/TWQ6m6lnH64)(程序员老王,2026-12-17,官方字幕)
- [arXiv 2612.02442v2 PDF](https://arxiv.org/pdf/2612.02442v2)(全文含附錄,2026-12-19 讀)、[v1](https://arxiv.org/pdf/2612.02442v1)(比對版本差異)
- [Anthropic:Project Glasswing](https://www.anthropic.com/glasswing)
- [Freehand 專案頁](https://microsoft.github.io/FreeHand/)、[arXiv 2612.02442(HTML v1)](https://arxiv.org/html/2612.02442v1)(讀約 12.5 萬字全文)、[GitHub microsoft/FreeHand](https://github.com/microsoft/FreeHand)(clone 讀完,暫存已刪)
- [Sutton:The Bitter Lesson(2019)](http://www.incompleteideas.net/IncIdeas/BitterLesson.html)(2026-12-19 開啟核對)
