# Claude Code 團隊怎麼做 code review:七層流水線,PR 翻倍、回滾降四成

> 整理自 YouTube 頻道 **Why QQ**〈[AI 写了九成代码,回滚率反降四成](https://www.youtube.com/watch?v=-snid-l-rOA)〉(2026-10-19,約 10 分鐘,官方 zh-Hans 字幕)。
>
> ⭐ 影片是 Anthropic 工程部落格〈[How the Claude Code team does code review](https://claude.dev/blog/solving-code-review-at-anthropic/)〉(2026-10-15,作者 Addy Osmani、Morgan Westlee Lunt、Qing Wang)的導讀。**片中數字已逐項比對原文**,見第七節。
>
> ⚠️ 所有成效數字都是 **Anthropic 內部統計、自報**,沒有外部驗證。立場:影片與說明欄沒有業配。

---

## 一句話總結

> ⭐⭐⭐ **寫程式變便宜之後,稀缺的是人的判斷力。** 審查的問題從「有沒有人讀過這段程式碼」變成「**這個變更可能出什麼事、哪一道檢查最適合抓住它**」。七層檢查疊起來,才撐得起「PR 翻倍、回滾降四成」;沒有任何單一模型或審查工具能單獨做到。

---

## 一、背景:瓶頸換了位置

| 數字(原文) | 範圍 |
|---|---|
| Claude 寫了約 **90%** 的 Claude Code 程式碼 | Claude Code 產品 |
| 6 月到 9 月,合併 PR **增加一倍以上**;需要回滾的比例**下降超過 40%** | Claude Code 的獨立 repo |
| 每天落地的變更:5 月約 **2,500**,9 月超過 **30,000** | Anthropic monorepo |

> ⚠️ 影片特別提醒(也是原文的口徑):**monorepo 的變更量**和 **Claude Code repo 的 PR / 回滾數字**是兩個範圍,不要混用。

一天三萬處變更,靠人逐行讀 diff 已經不可能。

---

## 二、七層流水線

```mermaid
flowchart TD
    L1["① 提交前驗證<br/>可執行的測試、建置或截圖<br/>乾淨上下文的 subagent 讀 diff"] --> L2["② 每個 PR 都先給 AI 審<br/>多 agent 找 bug 再投票驗證"]
    L2 --> L3["③ 獨立安全審查<br/>有未關閉的發現就不能合併"]
    L3 --> L4["④ 確定性 CI<br/>lint、型別、全平台測試、建置"]
    L4 --> L5["⑤ 依風險分級的人類批准<br/>低 0 人、中 1 人、高 2 人"]
    L5 --> L6["⑥ 合併佇列 + feature flag + 灰度<br/>latest 通道先、stable 後"]
    L6 --> L7["⑦ 快速偵測、快速回滾<br/>flag 免發版直接關、每週值班"]
    L7 -->|"事故復盤:本該被哪一層抓住"| E["回歸樣本集<br/>每天評估審查器"]
    E --> L2
```

### 官方兩張圖:起司模型與一個變更的一生(2026-12-02 增補)

> 以下兩張是 Anthropic 部落格的原圖(經 Addy Osmani 的 X 貼文流傳),屬流程與結構圖,不是文字頁面截圖。

![Layers, not one gate:六層檢查加底下的快速回滾,像瑞士起司的洞](assets/claude-code-team-code-review-seven-layers/layers-not-one-gate.jpg)

怎麼讀這張:
- 每層是一片有洞的板子(verification、required CI、AI review、security review、human approval、merge queue + flags);**紅點是問題,掉進洞就漏到下一層,撞到實心板面就被擋下**。
- 每層的洞開在**不同位置**,所以多數問題會被某一層攔住;只有正中間那條紅色虛線穿過每一層的洞,代表「前六層全漏」的少數變更,最後落到底部的 **fast rollback**。
- 圖說寫「六層檢查,回滾墊在底下」,所以「六層」與「七層」是同一套東西的兩種數法(見第七節)。重點不是層數,而是**沒有單一關卡、也不奢望任何一層完美**。

![The life of a change:從作者機器到使用者的九個步驟,分提交前、每個 PR、合併、合併後四段](assets/claude-code-team-code-review-seven-layers/life-of-a-change.jpg)

怎麼讀這張:
- 圖例三種符號:**打勾圈 = 自動化**、**橘色菱形 = 人決定,依風險調整**、**回轉箭頭 = 復原**。九個步驟裡只有「Risk-based approval」是菱形,即全流程只有這一步需要人,而且人數由分類器按風險決定(0 / 1 / 2 人,部分路徑一定要人)。
- 分段:提交前(驗證)→ 每個 PR(CI、Claude code review、安全審查、風險批准)→ 合併(merge queue)→ 合併後(flag 內部先用、灰度發布、觀察後前修或回滾)。
- ⚠️ 圖裡 Required CI 排在 Claude code review 之前,正文清單則把 AI 審查排在第 2 層、CI 第 4 層。**這是呈現順序不同,不是執行順序**:兩者都在 PR 上自動跑,任一紅燈或未結案發現都擋合併。

### ① 提交前驗證

- 派任務給 Claude 時,附上**可執行的驗證手段**(測試、建置、可比對的截圖)。Claude 必須展示執行結果,不能只說「做完了」。
- Boris Cherny 的判斷:給 agent 自我驗證的途徑,可能是最重要的一件事,讓最終結果好上**兩到三倍**。
- 提交前再用**全新上下文的 subagent** 讀 diff。寫程式的上下文容易自我合理化。

### ② AI 審查每個 PR

- 對著整個 repo 讀 diff,檢查三件事:改動有沒有解決它聲稱的問題、和系統其他部分合不合、會不會弄壞別處。
- **多個 agent 並行找 bug,另一組 agent 對每個候選發現投票驗證**,票數夠才發成評論。純風格、純清理的意見直接丟掉。
- 依嚴重度標成 **Important / Nit / Pre-existing**。Pre-existing 表示 bug 早就在程式碼裡,不算到這個 PR 作者頭上。
- 上線初期,拿到實質審查意見的內部 PR 從 **16% 升到 54%**。⚠️ 這是**評論覆蓋率**,不是缺陷檢出率。

### 規則寫在兩個檔案

| 檔案 | 誰寫 | 內容 |
|---|---|---|
| `CLAUDE.md` | 專案 | 專案是什麼:技術棧、慣例、目標、不做什麼。每次審查都會載入,大 repo 要寫短,細節用連結 |
| `REVIEW.md` | 程式碼負責人 | 這塊程式碼**什麼算出事**。篇幅短、描述失敗長什麼樣、限制次要意見數量、列出要跳過的路徑、每條發現都要附檔案與行號 |

原文例子:對文件來說,出事是**說謊**;對設定檔來說,出事是**路由錯誤**。

### ③④ 安全審查與確定性檢查

- 安全審查獨立運行。**任何一條安全發現沒關掉,PR 就合不進去**;可以關,但要寫理由(誤報就是這樣清掉的)。
- lint、型別檢查、全平台測試、建置。一個典型 CLI repo 的 PR,在人看之前可能已經過了幾十項檢查。
- PR 範本兩個問題值得抄:**這個改動怎麼測的?出事怎麼撤回?** Claude 可以幫忙填,簽字確認的是人。

### ⑤ 依風險分級的人類批准

| 風險 | 範例 | 人類批准 |
|---|---|---|
| 低 | 文件、文案、僅內部使用的功能、藏在 flag 後的新增改動 | 自動審查與安全檢查全綠後,**不需要** |
| 中 | 一般產品變更,以及快取、自動更新器、系統提示詞等敏感區域 | 1 人 |
| 高 | 風險最高的程式碼,加上一小批固定要兩人的路徑 | 2 人 |

硬約束:
- 檔位由**變更內容**決定,不是作者職位。
- 只有 repo 可信名單上的作者能走低風險路徑。
- **agent 的批准永遠不能頂替人的名額。**
- 有新 commit 進來,之前的批准作廢重來。

### ⑥⑦ 合併佇列、灰度與回滾

- 合併佇列把變更和最新主幹組合後**重跑全部檢查**,防止兩個各自通過的 PR 合起來把主幹弄壞。
- 新功能先藏在 feature flag 後給員工用;公開版本先走 latest 通道,stable 在後。
- flag 可以不發版直接關掉;每週有值班輪替。
- 事故復盤只問一個問題:**這本該被哪一層抓住?**
- ⚠️ 原文坦承:**還沒有**依事故率自動收緊審批條件的熔斷機制,團隊希望在更多程式碼走向零人審之前補上。

---

## 三、失敗史:AI 作者 vs AI 審查者的無限迴圈

- 有個 CLI PR **一夜之間經歷五十多輪**審查與修復,最後由作者手動叫停。
- 事後用 `git blame` 查審查者反覆標記的程式碼:約 **59%** 在審查者第一輪看的時候就已經存在。後面幾十輪不是在找新 bug,而是每輪翻出幾個舊毛病。
- 團隊自己也有責任:每多跑一輪總能抓到點東西,就默認多跑幾輪。**發現更多問題和更快交付可用程式碼,是兩回事。**

### 四個修法與成效

1. **三輪上限**:第三輪還不收斂,審查者不再挑刺,改要求作者退一步重新考慮方案。
2. **增量複審**:頭幾輪之後只看新增的 diff。
3. **按 bug 類別修**:發現一類問題就一次修掉所有實例。
4. **去重**:發過的發現不再重複出現。

| 指標 | 之前 | 之後 |
|---|---|---|
| 一輪就通過 | 65% | **78%** |
| 需要五輪以上 | 8.9% | **1.5%** |
| 平均通過輪數 | 2.08 | **1.32** |

> 給 AI 的迴圈設終止條件,是設計者的責任。

---

## 四、審查器怎麼變好:事故變成考題

- 收集過去引發事故的 PR,連同修復與回滾紀錄,請熟悉程式碼的工程師逐一確認 bug 與位置,做成**回歸樣本集**,審查器每天對著跑。
- 每次改審查器的提示詞、工具或模型,都拿這個集合打分,**分數上升才保留**。
- 評估不只看召回率,還看錯誤評論數、修復輪數、人類審批時間、回滾與事故。

### 噪音的價格翻倍

人類作者看到無聊意見,兩秒滑過去;**agent 作者看到意見會真的去改**:多一個 commit、多一輪審查、多花一份 token。所以他們:
- 依收到評論的人的反應分類:修了 / 說錯了 / 故意的 / 無所謂。
- 拿已知乾淨的 PR 去跑審查器,數它會報多少條可能誘導有害修改的意見。
- 優先序寫明:先抓真 bug,再減少審查輪數。

---

## 五、機器讀了大部分程式碼,人做什麼

原文列五件:
1. **決定該不該做**:方向、品味、範圍。
2. **審高風險程式碼**:帳單、自動更新器、CI workflow。
3. **審會被照抄的架構決策。**
4. **讀證據**:測試輸出、跑了什麼命令回傳什麼、截圖、審查者的發現。說不出檢查會漏什麼,就別快速點批准。
5. **為結果負責**:誰合進去誰負責,不管字是誰打的。

另外,審查有個隱藏功能是讓團隊理解程式碼。他們的回答:沒人需要完整的腦內模型。想懂某塊程式碼,就讓 Claude 替這一小塊寫一份講解,幾分鐘生成、反映今天的樣子。逐行讀一個改文案的 PR 幾乎學不到東西。

---

## 六、應用案例

### 案例 1:小團隊的最小可行版

不需要七層全上。先做三件事:
```text
1. PR 範本加兩題:「怎麼測的?」「出事怎麼撤?」
2. 寫一份 REVIEW.md:列出這個 repo「什麼算出事」與要跳過的路徑,
   規定每條意見要附 檔案:行號
3. AI 審查設三輪上限;第三輪不收斂就停,回頭檢討方案
```

### 案例 2:把風險分級寫成路徑規則

```text
低風險(AI 全綠即可合):docs/**、*.md、flag 後的新增檔
中風險(1 人):src/**
高風險(2 人):billing/**、.github/workflows/**、updater/**
```
可以用 GitHub CODEOWNERS 加上 branch protection 實作人數規則;重點是**檔位跟著路徑走,不跟著作者走**,而且 agent 的 approve 不算人頭。

### 案例 3:事故復盤直接變成評估資料

每次復盤後,把「該被哪一層抓住」那個 PR 加進回歸樣本集。下次換模型或改審查提示詞,先跑樣本集,分數掉了就不上。這和本庫 [[llm-evals-how-to-know-ai-works]] 的評估方法是同一套邏輯。

### 案例 4:和 pstack 對照

[[pstack-poteto-mode-cursor-plugin]] 的 `prove-it-works` 與 `interrogate`(多家模型互審),對應的就是本文第 ① 層與第 ② 層。兩邊的共同結論:**證據優先、審查要有終止條件**。

---

## 七、核實(對照 Anthropic 原文)

| 項目 | 影片 | 原文 | 判定 |
|---|---|---|---|
| Claude 寫的比例 | 約九成 | 「about 90 percent of Claude Code's own code」 | ✅ |
| PR 合併量、回滾比例 | 翻一倍多、降 40% 以上 | 「more than doubled」「fell by more than 40 percent」(6–9 月) | ✅ |
| monorepo 每日變更 | 2,500 到 30,000 以上 | 5 月約 2,500,9 月超過 30,000 | ✅ |
| 實質審查覆蓋率 | 16% 到 54% | 同 | ✅ |
| 五十多輪、59% | 同 | 同 | ✅ |
| 收斂成效 | 65 到 78%、8.9 到 1.5%、2.08 到 1.32 | 同 | ✅ |
| 風險三檔 | 0 / 1 / 2 人 | 同,範例一致 | ✅ |
| 熔斷機制 | 還沒有 | 「We don't yet have circuit breakers」 | ✅ |
| 層數 | 七層 | 正文七節;圖說寫「六層檢查,回滾墊在底下」 | ✅ 兩種算法一致 |

補充:
- 二手報導常引用的「誤報率低於 1%」出自 2026-03 Code Review 產品上線時的說法,**這篇原文沒有給誤報率數字**,只描述了量測方法。
- 「90%」是 Claude Code 這個產品的比例。Anthropic 全公司的口徑不同,不要外推。
- 所有成效都是 Anthropic 自報,而且 6–9 月同期還有模型升級等其他變因,不能把回滾下降全歸功於審查流程。
- 相關:[[claude-code-team-how-they-work]] §4(團隊訪談中 code review 怎麼演化成 workflows)、[[ai-native-sdlc-landing-checklist]]。

---

## 八、增補:2026-12-02 貼文對照(Addy Osmani X 貼文的繁中導讀)

來源是一則繁中社群貼文(附上述兩張圖,原出處為 [Addy Osmani 的 X 貼文](https://x.com/addyosmani/status/2114604912520921136)),標題〈人工 Code Review 撐不住了:七層防線〉。已逐項對照 Anthropic 原文:

| 貼文說法 | 原文 | 判定 |
|---|---|---|
| 90% 程式碼是 Claude 寫的 | 約 90%(僅指 Claude Code 這個產品) | ✅ |
| monorepo 每天變更 5 月約 2,500、9 月超過 30,000 | 同 | ✅ |
| 6 到 9 月 PR 翻倍以上、需 revert 比例降 40% 以上 | 同 | ✅ |
| Boris Cherny 估計驗證讓品質好 2 到 3 倍 | 原文是「final result two to three times better」(最終結果好兩到三倍),是他的**個人估計**,不是實測 | ✅ 但要標明是估計 |
| 一個 PR 的 agent 作者與審查者一夜來回 50 多輪,約 59% 是第一輪就存在的程式碼 | 同(原文說是一個 CLI PR) | ✅ |
| 三輪後要求作者重想、之後只審新 diff、指出一類 bug、不重複回報 | 同 | ✅ |
| 風險看變更不看作者;計費、自動更新、CI 一定要人審;agent 核准不算數 | 原文列的敏感例子是快取、自動更新器、系統提示詞;**任何 CI workflow 檔一定要人**。「計費」是原文「人還要審的風險程式碼」那段的例子(billing、auto-updater、CI workflows) | ✅ 兩處皆有出處,貼文把兩段合併 |
| 把造成事故的 PR 收集成評測集,每天考審查機器人 | 同,且須經熟悉程式碼的工程師確認每個 bug | ✅ |
| 「每層都會漏,但很少有 bug 能連過七層」 | 原文沒有這個量化說法,是貼文作者(借起司模型圖)的**修辭**,沒有「連過幾層的機率」這種數據 | ⚠️ 修辭,非原文數字 |

貼文漏掉、值得補的三點(原文有,前面章節已涵蓋大半,這裡只標新增):
- ⭐ **「誰下指令誰算必要審查者」**:agent 寫的 PR,**叫 agent 做事的那個人**算一個必要審查者;這是避免「agent 寫、agent 審、沒人負責」的設計。
- ⭐ **批准綁定特定 commit**:新 commit 進來,系統無法擔保的變更要重新批准(前面「硬約束」已有,這裡補「為什麼」:批准的是當時那份 diff,不是整個 PR)。
- **兩個分類器**:一個決定檔位,另一個判斷「這個變更是否無論檔位都需要人」;後者讓敏感路徑不會被低檔位偷渡。

應用案例(對照本圖在小團隊落地,屬我的整理,**不是原文做法**):
- 圖二的「打勾圈」多半可以直接用現成工具:必過 CI 用 GitHub 的 required status checks;合併佇列用 merge queue;「新 commit 讓批准作廢」用 dismiss stale approvals;「敏感路徑一定要人」用 CODEOWNERS。
- 圖二唯一的菱形,就是你自己要決定的:**哪些路徑算高風險**。先列三條(認證、計費、CI 設定)就夠,再逐步調。
- 最後一格「觀察、前修或回滾」要先有東西可回:至少做到新功能藏 flag、部署可一鍵還原,再談放寬人工審批。

---

## 九、增補:用 /eval-builder 拿自己的舊 bug 考 /code-review(2026-12-23)

來源:YAHA學堂〈[Claude Code 代码审查 /eval-builder 实测教程](https://www.youtube.com/watch?v=YzRgr-pETBk)〉(2026-12-16,6 分 8 秒;無字幕,Whisper 轉錄)。說明欄無贊助或聯盟連結。第四節講的「事故變考題」,這個指令是給一般人用的版本。

**做法**:在 repo 根目錄開 `claude` → `/eval-builder` → 它從 git 歷史挑出「後來被修掉的 bug」的 PR 與健康 PR → 你**逐一核對** bug 真的由該 PR 引入([1:23](https://www.youtube.com/watch?v=YzRgr-pETBk&t=73s))→ 存到 `.claude/code-review/eval/` → 每個 PR 預設以 `high` effort 審三次。過半次數把某問題標為重要才算抓到([2:25](https://www.youtube.com/watch?v=YzRgr-pETBk&t=135s))。

**影片在 `pallets/click` 上的五輪**:

| 輪次 | 結果 |
|---|---|
| 無規則,第一次 / 原樣重跑 | 2/3、2/3 |
| 加一條 `REVIEW.md`(被測程式新增存取真實系統的能力一律算重要) | 3/3([3:22](https://www.youtube.com/watch?v=YzRgr-pETBk&t=192s)) |
| 另開乾淨一輪、不加規則 | **也是 3/3**([3:40](https://www.youtube.com/watch?v=YzRgr-pETBk&t=210s)) |

所以三個樣本分不出規則有沒有用。官方文件要求測規則前**至少 20 個有 bug 的 PR 加同數量健康 PR**,改規則前先把同一組原樣跑兩次看波動;滿 20 個後約三分之一保留當最終檢查,只給你總分。每次新建的測試集挑的 bug 可能不同,跨輪分數不能直接比。

**噪音分數不能直接信**:影片第一輪健康 PR 平均每次約 7 則意見,其中一個「健康」PR 的意見是真 bug:打錯指令時的建議清單會把刻意隱藏的指令也推薦出來([4:31](https://www.youtube.com/watch?v=YzRgr-pETBk&t=261s))。本文查 Click `8.5.1`:`core.py` 丟 `NoSuchCommand(cmd_name, possibilities=self.commands)`,`self.commands` 含隱藏指令,**已核實**。把它標成真 bug 後就不算噪音。

**使用條件**(官方文件,2026-12-23):公開 beta;需 Claude 訂閱(API key 不行,shell 裡有 `ANTHROPIC_API_KEY` 要先移除)、v2.1.346 以上、遙測不能關(`DISABLE_TELEMETRY` 等會讓指令停用)、完整 clone、session 模型不可是 Claude Opus 5、原生 Windows 要 Git Bash、啟用 HIPAA 的組織不可用。建集與跑評測都算用量;影片五輪折合 API 價約 8 美元([5:36](https://www.youtube.com/watch?v=YzRgr-pETBk&t=326s),自述)。`REVIEW.md` 要合併進預設分支,`/code-review` 才照做;託管的 Code Review 服務也讀同一份,但它另跑自己的審查,分數不代表它。

**應用案例**:改根目錄 `REVIEW.md` 前,先 `claude code-review eval show` 看基準;原樣再跑一次;加一條針對漏掉類型的規則再跑,只有 Claude 判定「超過隨機波動」才合併。健康 PR 上的重要意見用 `claude code-review eval show --extras` 逐則看。沒沙箱的機器跑評測時,審查 Agent 的指令只靠權限檢查擋([2:08](https://www.youtube.com/watch?v=YzRgr-pETBk&t=118s))。

官方文件:https://code.claude.com/docs/en/eval-builder

---

## 相關筆記

- [[claude-code-team-how-they-work]] — §10:軟體奇點、路線圖消失,與審查瓶頸的企業資料
- [[ub-mode-uncle-bob-quality-gate-skill-crapper-dryer-mutator]] — 同主題:ub-mode:Bob 大叔給 coding agent 的「工程質量門禁」技能
- [[ai-coding-fragile-codebase-merz-needle-in-repo-dora-why-qq]] — AI 寫太快:Merz 脆弱代碼庫與 Needle in the Repo、DORA 核實
- [[linus-llm-kernel-patch-vs-gcc-ai-policy]] — 同主題:Linus 用 Claude Code 寫內核補丁、GCC 劃下 15 行紅線:
- [[claude-code-rethinking-best-practices-reversible-checkpoints-lydia-hallie-adam-lil]] — 同主題:人是爛審核員、「收得回來嗎」與檢查點
- [[ai-native-sdlc-landing-checklist]] — 同主題:AI 原生 SDLC 落地清單(評審從逐行朗讀改成證據判斷)
- [[claude-code-2-1-335-seven-features-pitfalls-yaha]] — 2.1.333–335 七項功能實測(REVIEW.md 子目錄、Interrupt hook 等)對照官方日誌
- [[ai-morning-news-weekly-2026-12-10-to-12-14-juya]]:後續:Claude Approvals 與約三分之一變更免人審

## 來源

- Why QQ〈AI 写了九成代码,回滚率反降四成〉:https://www.youtube.com/watch?v=-snid-l-rOA(官方 zh-Hans 字幕)
- Anthropic(claude.dev 部落格)〈How the Claude Code team does code review〉,2026-10-15:https://claude.dev/blog/solving-code-review-at-anthropic/
- Addy Osmani X 貼文(兩張原圖出處):https://x.com/addyosmani/status/2114604912520921136
- 繁中貼文導讀〈人工 Code Review 撐不住了〉(2026-12-02 貼入,對照原文見第八節)
- InfoQ 報導:https://infoq.com/news/2026/11/claude-code-review(65→78%、8.9→1.5% 與原文一致)
- YAHA學堂〈Claude Code 代码审查 /eval-builder 实测教程〉(§九,Whisper 轉錄):https://www.youtube.com/watch?v=YzRgr-pETBk
- Claude Code Docs,eval-builder:https://code.claude.com/docs/en/eval-builder
