# Claude Code 2.1.333–2.1.335:七項實測功能與三個避坑,逐項對照官方更新日誌

> 整理自 YouTube 頻道 **YAHA学堂**〈[Claude Code 2.1.335 重大更新实测!7 个最实用新功能 + 3 个必看避坑](https://www.youtube.com/watch?v=-49ZjWMDKNA)〉(2026-12-03,約 8 分鐘)。
>
> ⚠️ 該片 YouTube 字幕下載被 429 限流(`NO_SUBS`),**逐字稿以 CPU 版 Whisper(`large-v3-turbo`)轉錄,非官方字幕**,有少量聽寫誤差(已依說明欄、章節與官方日誌校正,見「字幕還原」)。時間點都來自帶時間逐字稿。
>
> ⭐ 結論先講:七項功能**官方日誌都找得到對應條目**,版本歸屬與影片一致;但三個「避坑」是影片作者的實測,日誌沒寫,下面標清楚哪些是官方、哪些只是單一實測。

---

## 一、七項功能一覽與核實

官方日誌:[code.claude.com/docs/en/changelog](https://code.claude.com/docs/en/changelog)(2.1.333 = 2026-11-30、2.1.334 = 2026-12-01、2.1.335 = 2026-12-03;三版加起來數百條,下表只列影片提到的)。

| # | 功能 | 影片時間 | 官方日誌 | 判定 |
|---|---|---|---|---|
| 1 | `/model`、`/effort`、`/mcp` 等的 **Tab 參數補全** | [0:07](https://www.youtube.com/watch?v=-49ZjWMDKNA&t=0s) | 2.1.335:Tab 補全涵蓋 `/model`、`/effort`、`/mcp`、`/advisor`、`/tui`、`/color`;「Enter 執行你打的字,除非你用方向鍵選到某一列」 | ✅ 影片只講到三個指令 |
| 2 | **自動壓縮視窗約 400K**,`/config` 有調整列,`/autocompact` 看滑桿 | [0:45](https://www.youtube.com/watch?v=-49ZjWMDKNA&t=35s) | 2.1.334:對多數 1M 模型,auto 設定改為**接近 400K**,`-p` 與 SDK 也適用;**「rolling out」(逐步推出)**;`/config` 新增 Auto-compact window 列 | ✅ 但影片沒提「逐步推出」,不是每個人現在都已生效 |
| 3 | **`/code-review` 讀 REVIEW.md**(根目錄 + 子目錄) | [1:43](https://www.youtube.com/watch?v=-49ZjWMDKNA&t=93s) | 2.1.333:遵循預設分支上的**根目錄** REVIEW.md;2.1.334:新增**資料夾層級**,提交變更上方各資料夾的 REVIEW.md 也會遵循 | ✅ 版本歸屬一致 |
| 4 | **點檔案路徑,在側邊直接看檔** | [3:45](https://www.youtube.com/watch?v=-49ZjWMDKNA&t=215s) | 2.1.335:全螢幕、非 VS Code、在 git 倉庫、視窗寬 ≥110 欄時,點回覆或工具列中的路徑,在對話旁顯示檔案並跳到指定行 | ✅ 前提完全吻合 |
| 5 | **`Interrupt` hook 事件** | [4:30](https://www.youtube.com/watch?v=-49ZjWMDKNA&t=260s) | 2.1.335:turn 被中斷時觸發,**說明是人、另一個 session 還是系統停的** | ✅ 影片只實測了「使用者按 Esc」一種,自己也有說 |
| 6 | **`/claude-api harness-audit`** | [5:17](https://www.youtube.com/watch?v=-49ZjWMDKNA&t=307s) | 2.1.335:找為舊模型寫的 agent harness 程式碼(輪數上限、子代理、context 管理、注入提醒、session 啟動碼),**以 diff 形式提出修正** | ✅ |
| 7 | **`/plugin` Built-in 分頁**、`/access` | [6:11](https://www.youtube.com/watch?v=-49ZjWMDKNA&t=361s) | 2.1.333:`/plugin` 新增 Built-in 分頁,依組別以白話名列出內建外掛;`/access`(2.1.335)查看 claude.ai 帳號加入的驗證計畫,例如 Cyber Verification Program | ✅ 影片講「驗證計畫」一詞,日誌有具體例子 |

其他(影片 [6:42](https://www.youtube.com/watch?v=-49ZjWMDKNA&t=392s) 起快速帶過),日誌皆有:
- `claude mcp add --web`:從終端機把遠端 MCP 伺服器加成 claude.ai connector,**付費方案**(2.1.335)。影片作者**沒實測**,理由是會同步改動所有裝置的帳號設定。
- `/model` 清單超過 25 個模型時出現搜尋框(2.1.334)。
- Linux 的 `/desktop` 與 `claude --desktop`(2.1.335)。
- Claude 可以只停掉工作流中的**單一 agent**,其他繼續(2.1.333)。

---

## 二、三個避坑:官方沒寫,是影片的實測

| 坑 | 影片說法(時間) | 核實 |
|---|---|---|
| **A. `/model sonnet` 直接 Enter 會把它設成新會話預設** | [0:35](https://www.youtube.com/watch?v=-49ZjWMDKNA&t=25s) 起;只想試用就先清空該行(`Ctrl + U`,見說明欄) | ✅ 與官方「Enter 執行你打的字」相容,屬同一個行為的實務後果;「設成預設」這一句是影片實測,日誌沒寫 |
| **B. `/autocompact` 選單游標預設就停在總開關,按一次 ↓ 就 Enter 會把自動壓縮關掉,要按兩次 ↓** | [1:29](https://www.youtube.com/watch?v=-49ZjWMDKNA&t=69s) 起 | ❓ **未能核實**:日誌沒有這個選單行為的描述,視為單一實測;自己先看清游標位置再 Enter |
| **C. `/code-review` 沒配遠端預設分支時,REVIEW.md 規則被跳過** | [2:44](https://www.youtube.com/watch?v=-49ZjWMDKNA&t=164s) 起;修法 `git remote set-head origin --auto` | ⚠️ 日誌只說「遵循**預設分支上的** REVIEW.md」,**沒提 `origin/HEAD`**。影片中是 Claude 自己解釋「審查會拿改動去對比 origin/HEAD」,作者再用實驗證實(未配 0/1 次命中、配好後 2/2 次命中,每次約 25 秒);**樣本只有 3 次**,可信但不是官方保證 |

---

## 三、值得多講的兩項

### 1. REVIEW.md:把團隊的審查規則寫成自然語言

影片的實驗設計很乾淨:兩條規則(殘留 `console.log` 算 Important、每個 API 必須有獨立測試檔),故意同時違反,再跑 `/code-review medium`。

- 規則放**子目錄**的 REVIEW.md,只對該目錄生效。
- 未配遠端預設分支時 0/1 命中;配好後 2/2 命中,並**直接引用**規則(缺測試檔那條是靠子目錄的 REVIEW.md 標出來的)。
- 這和 Anthropic 自家做法同源:團隊用 REVIEW.md 告訴審查器「這塊程式碼什麼算出事」。見 [[claude-code-team-code-review-seven-layers]] 第二節「規則寫在兩個檔案」。

### 2. `/claude-api harness-audit`:給舊 harness 做健檢

- 影片用故意寫滿舊習慣的小客服 agent 測試:約 **2 分 30 秒**、查出 **12 項**,預先埋的舊寫法一個沒漏;最亮眼的兩項是「模型 ID 已退役、agent 根本跑不起來」與「截斷歷史的邏輯其實永遠不會觸發」;每項修正附 diff 與驗證方法,**全程沒有擅自改檔**。
- ⚠️ 這是**自己埋題自己測**:埋的是作者已知的舊寫法,所以「一個沒漏」說明它抓得到**典型**舊寫法,不代表在真實專案裡的召回率。
- 概念背景:harness 是會過期的東西,模型變強後舊的拐杖(輪數上限、重複提醒)反而礙事,見 [[claude-code-team-how-they-work]] 的「把 harness 當會過期的東西維護」。

---

## 四、字幕還原(Whisper 誤聽,依說明欄與官方日誌校正)

| 轉錄寫法 | 校正為 | 依據 |
|---|---|---|
| Cloud Code / Cloud API / Cloud MCP | **Claude** Code / `/claude-api` / `claude mcp` | 說明欄、日誌 |
| 補權參數 | **補全**參數 | 日誌 Tab completion |
| 預值、滑快 | 閾值、**滑桿** | 語意 |
| review.md、指目錄 | **REVIEW.md**、子目錄 | 說明欄章節 |
| 理零次、理兩次、權重 | 「一次里零次」「兩次里兩次」命中 | 語意:0/1、2/2(**推定**) |
| Configure理 | `/config` 裡 | 日誌 |
| Gate 倉庫 | Git 倉庫 | 日誌 |
| Mcp Eddy --Web | `claude mcp add --web` | 日誌 |
| Agence.MD | **AGENTS.md**(**推定**,日誌此處列的是內建外掛各模組) | 未能核實 |
| 助推按鈕 | 「推薦/分享」類按鈕(**推定**,不影響內容) | 語意 |

---

## 五、應用案例:升級後 10 分鐘自檢清單

1. `claude update`;打 `/model ` + Tab 試補全,**Enter 前先看一眼是不是真的要改預設**。
2. `/autocompact` 看目前窗口;若你的專案常跑長對話,決定要不要手動調;操作選單時**先確認游標在哪列**。
3. 團隊倉庫:在根目錄與重點子目錄各放一個短 REVIEW.md(什麼算出事、nit 上限、要跳過的路徑、要求引用檔案與行號),跑 `git remote show origin` 確認有 HEAD branch,沒有就 `git remote set-head origin --auto`。
4. 有自建 agent:跑一次 `/claude-api harness-audit`,**只當清單**,逐項自己判斷再改。
5. 用 hooks 的人:在 `Interrupt` 事件記下中斷來源,順便清掉做到一半的暫存任務。hook 基礎見 [[claude-code-hooks-complete-guide]]。

---

## 六、增補:2.1.339 的 123 項變更(2026-12-23)

來源:YAHA学堂〈[Claude Code 2 1 339 重磅更新:123 项变更全解析](https://www.youtube.com/watch?v=CtKztpfAR_g)〉(上傳 2026-12-08,6 分 43 秒;無字幕,Whisper 轉錄)。對照官方 [CHANGELOG.md](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md) 的 `2.1.339` 段落全文。抓取時日誌最新已到 2.1.356,這段是回頭整理。

**數字已核實**:共 123 條(新增 16、修復 69、變更 25、改善 10、移除 2、回滾 1),其中 `[VSCode]` 42 條、含 28 條修復。日誌沒有 2.1.338。

### 6.1 升級前要注意的

| 項目 | 影片時間 | 日誌內容 | 判定 |
|---|---|---|---|
| Auto Mode 安全檢查 | [0:56](https://www.youtube.com/watch?v=CtKztpfAR_g&t=46s) | 這版是**警告**內建檢查即將結束;對象是直連或經閘道、且拿不到「取代它的伺服器端檢查」的 session | ⚠️ 需修正:是改由伺服器端檢查取代,不是單純下線 |
| 檢查跑不起來時改為詢問 | [1:16](https://www.youtube.com/watch?v=CtKztpfAR_g&t=66s) | 動作與沙箱指令要連的新主機都改問你 | ✅ |
| 移除首次讀取目錄外檔案的詢問 | [1:22](https://www.youtube.com/watch?v=CtKztpfAR_g&t=72s) | `permissions.blockReadsOutsideWorkingDirectories` 仍會擋 | ✅ |
| Remote Control | [1:34](https://www.youtube.com/watch?v=CtKztpfAR_g&t=84s) | 預設開啟前先在終端機問;要恢復就刪掉 `disableRemoteControl: true` | ✅ |
| 預先編譯的執行檔 | [1:54](https://www.youtube.com/watch?v=CtKztpfAR_g&t=104s) | Linux/macOS 堆疊上限至少 540 KB;Linux `vm.overcommit_memory=2`、部分 `ulimit -d` 低於 7 GB 或開快取的 Rosetta 可能啟動失敗 | ✅ |
| 自架 Runner 兩項 breaking | [2:15](https://www.youtube.com/watch?v=CtKztpfAR_g&t=125s) | `--trust-workspace false` 與 Kubernetes 唯讀設定的讀法 | ✅ |

### 6.2 新功能與修復

- Haiku 5.5 進 `/model`:日誌寫的是 **Bedrock、Vertex、Foundry** 上加入。影片([2:35](https://www.youtube.com/watch?v=CtKztpfAR_g&t=145s))講成「進模型選擇器,並支援」三家,範圍說大了。
- 換帳號或組織續接對話前會先問;選擇題可直接打字回答;`/plugin install <名稱>@<市集>` 直接裝到 user scope,開著的 session 自動載入;Code Mode 加上 Remote Control、`/background`、`/fork`。
- 修復:停頓或續接後第一則訊息重複送出並重複計量;`/btw` 讓下一則重付整段對話;worktree 被誤刪;Edit 改寫混用 CRLF/LF 檔案的換行;`64k` 現在是 64000;權限提示時輸入的中日韓文字不再遺失。
- 子代理較不會自己挑比目前 session 貴的模型。

### 6.3 影片沒講、但值得看的

- ⭐ **排程**:修掉續接或重啟後漏跑一次,以及 `*/11`、`*/55` 多跑的問題。
- ⭐ **Windows**:`%TEMP%` 是 8.3 短名時,暫存路徑改成長名;**寫死短名的 hooks 與權限規則要把長名也加上**。雲端硬碟上 online-only 的 `.claude.json` 不再被預設值蓋掉。worktree 改用主 checkout 的信任與 MCP 設定,在 worktree 加的 server 要重加。
- 公司 proxy 加 Bash 沙箱時,HTTP hook 的主機要列進 `sandbox.network.allowedDomains`。
- 本機資料夾市集載入的 plugin,修改前會先問。
- Stop hook 在回合沒有文字時拿到上一回合回覆的問題已修。

---

## 相關筆記

- [[claude-code-team-code-review-seven-layers]] — REVIEW.md 在 Anthropic 自家審查流程中的角色
- [[claude-code-hooks-complete-guide]] — hooks 完全指南(`Interrupt` 是新增事件)
- [[claude-code-2026-feature-timeline]] — Claude Code 2026 功能時間線
- [[ai-morning-news-weekly-2026-12-01-to-12-08-juya]] — 400K 自動壓縮在更新日誌的原文,以及「並行請求排隊」查無條目的紀錄
- [[claude-code-advanced-configs-context-and-interruptions-yaha]] — 同頻道:進階設定、context 與中斷
- [[claude-code-team-how-they-work]] — harness 會過期的維護觀
- [[claude-code-code-mode-test-vs-docs-yaha]] — 同頻道:Code Mode 實測與官方文件對照

## 來源

- YAHA学堂〈Claude Code 2.1.335 重大更新实测!7 个最实用新功能 + 3 个必看避坑〉:https://www.youtube.com/watch?v=-49ZjWMDKNA(該片字幕 429 無法下載,逐字稿以 CPU 版 Whisper `large-v3-turbo` 轉錄,非官方字幕)
- Anthropic 官方更新日誌(2.1.333–2.1.335):https://code.claude.com/docs/en/changelog
- YAHA学堂〈Claude Code 2 1 339 重磅更新:123 项变更全解析〉:https://www.youtube.com/watch?v=CtKztpfAR_g(無字幕,faster-whisper `large-v3-turbo` 轉錄,非官方字幕)
- Claude Code CHANGELOG(2.1.339):https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
