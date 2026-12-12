# 所有程式碼都是垃圾,除了我的:Lauren Tan 把每次糾正變成確定性檢查(Agent 煉金術士)

> 整理自 YouTube 頻道 **Agent 煉金術士**〈[SpaceX 主任工程師教你:讓 AI 少寫垃圾](https://www.youtube.com/watch?v=OPAdcgNb4ts)〉(2026-11-18,9 分 33 秒)。影片是對 Lauren Tan(poteto)在 AI Engineer Code Summit 2026 演講〈All Code Is Slop (Except Mine)〉的中文整理。
> 字幕:官方 zh-Hans/zh-Hant 字幕(抓取時遇 429,最後成功取得帶時間檔);時間點取自帶時間逐字稿。
> 立場:說明欄無業配或聯盟連結;片尾 [9:15](https://www.youtube.com/watch?v=OPAdcgNb4ts&t=545s) 是頻道自我介紹與訂閱呼籲,屬自家宣傳。
> ⚠️ **核實範圍:原演講錄影([YouTube 直播回放](https://www.youtube.com/watch?v=ZZ19zhYnDKY&t=3600s))與她在 X 的貼文我都沒能讀到**;下表的「二手交叉」指我讀到的三份第三方整理文章數字一致,不是一手。

## 一、一句話

寫垃圾的不只 AI,AI 會**照抄程式碼庫現有的寫法並放大**。Lauren 的做法:**每次糾正 agent,不要再往 AGENTS.md 加一行,而是變成 lint、型別、測試這類確定性檢查,或乾脆把錯的選項禁掉**;人不再逐行審,改看 agent 交回的驗證證據;環境整理好之後才談「軟體工廠」(自動觸發、無人值守)。

```mermaid
flowchart TD
    A["agent 犯錯被糾正"] --> B{"能不能寫成<br/>確定性檢查?"}
    B -->|"能"| C["lint、型別、測試<br/>每次都跑、寫錯就擋"]
    B -->|"整類問題"| D["直接禁用<br/>例:產品碼禁 useEffect"]
    B -->|"都不行"| E["才寫進 AGENTS.md<br/>文件偏貴、沒人保證遵守"]
    C --> F["累積檢查,人審越來越少"]
    D --> F
    F --> G["人改看證據<br/>影片、截圖、圖表"]
    G --> H["地基夠好,才加自動觸發<br/>發版後自動用一遍 App"]
```

## 二、影片重點與查證

| 時間 | 影片說法 | 查證 |
|---|---|---|
| [0:36](https://www.youtube.com/watch?v=OPAdcgNb4ts&t=26s) | 寫垃圾不只 AI,AI 放大身邊環境;「垃圾」多半指「不是我寫的」 | 二手交叉一致:演講主旨是「關注程式碼周圍的環境」 |
| [1:21](https://www.youtube.com/watch?v=OPAdcgNb4ts&t=71s) | agent 照現有程式碼寫法抄 | 二手交叉:「你的程式碼庫是 agent 最大的輸入」 |
| [1:35](https://www.youtube.com/watch?v=OPAdcgNb4ts&t=85s) | 她三月 68 個 PR,十月 3,127 個,約一天一百個;每天收約三百個同事 PR(2024 年約三個) | 十月約 3,000 個與每天約 300 個**二手交叉一致**;三月 68 個**未能核實** |
| [2:37](https://www.youtube.com/watch?v=OPAdcgNb4ts&t=147s) | Cursor 的例子:agent 愛用計時器遮閃爍,9/9 出現第一個、10/3 被抄進共用模組、10/17 已有 183 個計時器 | 183 個與 9/9、10/17 日期**二手交叉**(Webreactiva);種類為 setTimeout、requestAnimationFrame、requestIdleCallback |
| [3:05](https://www.youtube.com/watch?v=OPAdcgNb4ts&t=175s) | 倒金字塔:程式碼與 API 最便宜,往下依序是確定性檢查、驗證、文字(AGENTS.md 等)、人審最貴 | 二手交叉:五層為 codebase、static analysis、verification、prose、human review |
| [4:11](https://www.youtube.com/watch?v=OPAdcgNb4ts&t=241s) | 註解從六萬五千多個砍到一千兩百多個 | **二手交叉**:7/31 為 65,824,演講當天 1,227;「禁 99% 註解」也有 |
| [4:17](https://www.youtube.com/watch?v=OPAdcgNb4ts&t=247s) | 難用的東西整類禁掉,例:產品碼禁 `useEffect`,只留自家框架 Dune 內部用 | **二手交叉**;Dune 規則細節未公開,文章只給示意範例 |
| [4:46](https://www.youtube.com/watch?v=OPAdcgNb4ts&t=276s) | 確定性檢查七月 7 條、十一月累積 167 條 | **二手交叉**(七月 7、八月 38、九月初 90、十一月 167) |
| [5:32](https://www.youtube.com/watch?v=OPAdcgNb4ts&t=322s) | TLA+ 驗證跨裝置通知;Lean 證明自家清單元件捲動不閃、不抖 | **二手交叉**(Lean 證的是自製虛擬化清單函式庫);抓到的 bug 數文章都沒給 |
| [5:55](https://www.youtube.com/watch?v=OPAdcgNb4ts&t=345s) | Bombadil 函式庫自動亂點介面找違規,抓到幾個 UI bug | ✅ 一手:[antithesishq/bombadil](https://github.com/antithesishq/bombadil) 為 MIT,自述「web 與終端 UI 的 property-based testing,自主探索並驗證正確性屬性」,可跑在本機、CI、Antithesis;頁面約 3.0k stars(搜尋摘要曾顯示 1.5k,時間不同) |
| [6:15](https://www.youtube.com/watch?v=OPAdcgNb4ts&t=365s) | Cindy Sridharan 每天 70% token 花在驗證 | **二手交叉**;ai-heartland 註明這是另一位工程師的數字,不是 Lauren 的 |
| [6:42](https://www.youtube.com/watch?v=OPAdcgNb4ts&t=392s) | 十月 10,926 個 PR(六月八百多個)、227 人送 PR | 227 人與約一萬一千**二手交叉**;六月八百多個**未能核實** |
| [7:13](https://www.youtube.com/watch?v=OPAdcgNb4ts&t=423s) | 撤回率六月 0.98%、十月 0.47% | 「穩定約 0.5%」**二手交叉**;**0.98% 與 0.47% 精確值未能核實**;ai-heartland 註明只計「被撤回」,不含後續 PR 修掉的 bug |
| [7:24](https://www.youtube.com/watch?v=OPAdcgNb4ts&t=434s) | 冷啟動 2.3 秒→1.4 秒;記憶體更高、調整視窗變慢 | **二手交叉**:冷啟動 2,304→1,395 ms(−39%)、閒置記憶體 +12%、視窗縮放 3→6.9 ms |
| [8:23](https://www.youtube.com/watch?v=OPAdcgNb4ts&t=493s) | 每次發版自動派 agent 把整個 App 用一遍,找到 bug 自己開 PR 並自動合併 | **二手交叉**(Webreactiva 舉 Linux 模糊測試一次去重後 56 個 bug) |
| [0:27](https://www.youtube.com/watch?v=OPAdcgNb4ts&t=17s) | Lauren 是 SpaceXSI 主任工程師,負責 Grok Bot | **身份說法不一致**:搜尋結果有稱 SpaceXSI、SpaceX、xAI Grok Bot 團隊;本庫舊筆記 [[pstack-poteto-mode-cursor-plugin]] 寫 Cursor。**未能核實,不寫死單一頭銜** |

### 2.1 影片沒講、二手文章有的反面數字

- 啟動時載入的 JS+CSS 從 2 MB 增至 7.7 MB(約四倍);閒置 CPU 從 0.40% 增至 0.80%;冷開長對話 +8%(Webreactiva 整理自投影片)。影片只提「記憶體更多、調整視窗更慢」,**沒提體積與 CPU 也變差**。
- 撤回率 ≈ 0.5% 只代表「被整個撤回」的 PR;小 bug 以後續 PR 修掉的不在內。

## 三、延伸:為什麼「變成程式碼」比「寫進文件」可靠

- **文件靠自覺,檢查靠機制**:影片用鹽匙比喻([4:00](https://www.youtube.com/watch?v=OPAdcgNb4ts&t=230s)),AGENTS.md 是牆上紙條,lint 規則是固定份量的鹽匙,而且「寫錯就擋下來,還告訴它怎麼修」。實務上 lint 的錯誤訊息本身就是對 agent 最即時的提示。
- **成本層級**:同一條糾正,放在越上層(改 API 讓錯誤寫不出來)成本越低、可重現性越高;放最下層(人審)最貴。這與本庫 [[claude-code-team-code-review-seven-layers]] 把審查分成多層、讓機器先擋大部分問題的想法一致。
- **「禁用」的邏輯**:`useEffect` 這類需要分寸才用得好的 API,對 agent 的錯誤率高;整類禁掉比逐條 review 便宜(二手文章也提到 `electron-main` 與 `electron-renderer` 目錄禁止互相 import)。
- **驗證越來越便宜**:TLA+(模型檢查)、Lean(定理證明)、property-based testing 都不是新東西,以前貴,現在 agent 讓「測到以前不划算的程度」變可行([6:23](https://www.youtube.com/watch?v=OPAdcgNb4ts&t=373s))。
- **不要先蓋軟體工廠**:生產線十個壞一個,速度調快十倍就壞十倍([7:47](https://www.youtube.com/watch?v=OPAdcgNb4ts&t=457s))。先讓 agent 寫得好又自檢,最後才加自動觸發。

## 四、我的判讀

1. **方向可信、數字別當基準**:主旨與多份二手整理一致;但精確的撤回率、六月與三月數字我讀不到一手,不要拿去當自己團隊的目標。
2. **0.5% 撤回率不是品質全貌**:它只計整個被撤回的 PR;而且同一張成績單上體積、CPU、記憶體都變差,代表這套做法是「用部分指標換品質與速度」,不是全面變好。
3. **前提是投資很多**:167 條檢查、形式化驗證、自建框架 Dune、六個月整理環境;小團隊可從「一條 lint + 一個禁用規則」開始,不必照搬。
4. 與本庫 [[agent-verification-before-scale-lauren-tan-reaction]](同一位 Lauren 的訪談 Reaction)互補:那篇講人肉代理與抽檢,這篇講確定性檢查與禁用。

## 五、應用案例

**案例一:把糾正變成 lint 規則**
agent 又在 React 元件裡亂用 `useEffect`?不要在 AGENTS.md 寫「請少用 useEffect」,改在 ESLint 加 `no-restricted-syntax` 規則並在錯誤訊息寫「改用 X」。下次 agent 寫錯,CI 直接擋下並告訴它怎麼改。

**案例二:追蹤「糾正 → 檢查」的累積數**
開一個表,每次 code review 提出的重複意見都記一列,下一輪把能機械化的轉成規則。像影片那張圖,看規則數隨時間上升、review 意見隨之下降。

**案例三:先量再放行**
要讓 agent 自動合併前,先用兩週統計「被撤回或回滾比例」與「後續修補 PR 數」,兩者都穩了才開自動合併,再加發版後自動全流程巡一遍。

**案例四:UI 先用屬性式測試**
前端專案用 [Bombadil](https://github.com/antithesishq/bombadil) 寫幾條「頁面永遠不應出現 X」的屬性,讓它在 CI 自動亂點,抓 agent 改完後的 UI 回歸。

## 五之二、補充(2026-12-06):可樂AI實驗室把這套做成「一次性初始化 skill」

> 影片:可樂AI實驗室〈[删掉注释!提升 Vibe Coding 效率,降低 token 消耗|十天学会 Vibe Coding 第3期](https://www.youtube.com/watch?v=YFu_EjlTk_w)〉(2026-11-24,約 13 分 23 秒)。
> 2026-12-06 初版時 YouTube 字幕被 429 擋掉,先用 CPU 版 Whisper(`large-v3-turbo`)轉錄。**2026-12-13 重新取得官方簡中字幕(人工上傳,非自動),本節時間點與字眼已全部改用官方字幕重新對過**(差異見本節末「字幕還原」)。作者自述是「看完整場演講後,發現和自己平時做法不謀而合」,屬**個人二創,不是演講本人**。

**這支影片多給了什麼**:前面兩篇是演講本身。這支影片在演講主旨上加了一個實作:作者寫了一份 `dune_init_skill.md`(畫面檔名,[2:58](https://www.youtube.com/watch?v=YFu_EjlTk_w&t=168s)),新專案或舊專案整修時只跑一次,自動偵測語言與框架,把確定性的 lint 規則寫進程式碼庫;另一份 `grokbot_global_governance.md` 給 Grok Bot 當「總秘書」的治理規則,程式碼工作全派給 Cursor。兩份文件在評論區,我**讀不到內容**,下面只寫影片口述的部分。

### 影片說法與核實

| 影片說法 | 時間 | 核實 |
|---|---|---|
| 團隊一個月合併 11,000+、本人單月 3,000+,回滾率 0.47% | [0:05](https://www.youtube.com/watch?v=YFu_EjlTk_w&t=0s) | ✅ 演講逐字稿(sozai.app)原話:"our team shipped a ridiculous 11,000 pull requests to production""I shipped 3,000 pull requests"。⚠️ 影片說「分支」,原話是 pull request。⚠️ 回滾率原話是 "about half a percent"(稱「約 0.5%」),**0.47% 一手未能核實**(同 §二) |
| 刪掉程式碼庫 99% 註解 | [0:12](https://www.youtube.com/watch?v=YFu_EjlTk_w&t=2s) | ✅ 原話 "we decided to just ban 99% of comments" |
| 業務程式碼封殺 `useEffect`,只允許出現在少數底層工具 | [3:56](https://www.youtube.com/watch?v=YFu_EjlTk_w&t=226s) | ✅ 原話 "just ban it in product code";「你得有個博士學位才能夠把它用對」([4:07](https://www.youtube.com/watch?v=YFu_EjlTk_w&t=237s))摘錄中找不到 |
| 用頂層資料夾物理隔開不該混用的功能,再用檢查禁止互相引用 | [4:49](https://www.youtube.com/watch?v=YFu_EjlTk_w&t=279s) | ⚠️ 方向一致,但演講的具體例子是 `electron-renderer` 與 `electron-main` 兩個頂層目錄(Cursor 是 Electron 應用,主程序引入渲染層曾造成卡頓);影片把它泛化成「Cursor 和 Grok Bot 團隊架構」 |
| 註解的四個缺點:不能自動驗證、容易過期、人不讀、給 agent 留逃生口 | [7:11](https://www.youtube.com/watch?v=YFu_EjlTk_w&t=421s) | ✅ 前三點與演講主旨相符;「逃生口」是作者自己的觀察(遇難就寫「已記錄、待後續」) |
| 用工具把「繞過檢查的後門」也封掉:TS 開 no-inline-config | [9:07](https://www.youtube.com/watch?v=YFu_EjlTk_w&t=537s) | ✅ ESLint 確有 `linterOptions.noInlineConfig: true`(CLI `--no-inline-config`),會讓 `eslint-disable` 類內嵌註解失效;另有 `reportUnusedDisableDirectives` 報告無用的 disable。演講逐字稿**找不到**這個設定名,屬作者補充 |
| 「Python 也可以攔截」 | [9:10](https://www.youtube.com/watch?v=YFu_EjlTk_w&t=540s) | ✅ 官方字幕即寫「Python可以拦截」(Whisper 初版聽成「帕森」)。ruff 文件確有 `RUF100`(清無用的 `noqa`);影片說的具體做法**未能核實** |
| 批評「寫 loop」 | [1:32](https://www.youtube.com/watch?v=YFu_EjlTk_w&t=82s) | ⚠️ **需修正(依官方字幕重讀)**:這句不是演講內容。影片作者在批評 Claude 官方工具「那幾個經常對外發言的工程師」說「自己平時最重要的是寫 Loop」,再接「我靠寫 loop,這不是誤人子弟嗎」——是作者對 Anthropic 工程師的意見,與 Lauren Tan 無關 |
| 對抗性測試多半浪費 token | [12:44](https://www.youtube.com/watch?v=YFu_EjlTk_w&t=754s) | ❓ 官方字幕明確說「正如這個勞潤探在原視頻中所講的那樣,其實對抗性測試大部分時間也都是浪費 TOKEN」,歸給演講;但演講逐字稿摘錄中**找不到**(摘錄由小模型整理,不是逐句比對,只能說「未能核實」)。演講談的是 fuzzing 與 property-based testing |
| 「一次寫對」比打磨提示詞省 token(提示詞只省 5–10%) | [6:38](https://www.youtube.com/watch?v=YFu_EjlTk_w&t=388s) | ❓ 作者經驗,沒有數據;標題與開場說的「省 80% token」影片後半**沒給出實測**,不能當結論 |

### 可帶走的三件事

1. **反向驗證**:作者要求 skill 初始化後「反向的驗證攔截」([10:40](https://www.youtube.com/watch?v=YFu_EjlTk_w&t=630s)),確認規則真的有牙齒,而不是裝了沒效。這和本篇 §三「變成程式碼才可靠」同一精神,值得抄。
2. **每次被 agent 惹毛,補一條規則而不是補一句提示詞**([11:05](https://www.youtube.com/watch?v=YFu_EjlTk_w&t=655s)):這正是演講的「糾正 → 檢查」迴圈,影片把它做成指令。
3. **舊程式碼要一起清**([11:42](https://www.youtube.com/watch?v=YFu_EjlTk_w&t=692s)):舊的壞寫法留著當上下文,agent 下次照抄,可對照 [[repoclean-coding-agents-obsolete-code-cleanup-23-percent-why-qq]]。

### 我的判讀

- **立場提醒**:影片措辭很激烈(批評 Claude 官方工具與工程師「誤人子弟」),這些是作者意見,不是演講內容;**不要因此把「禁用註解」讀成「所有人都該禁」**。演講的前提是有大量工程投入(167 條檢查等,見 §四),小專案只需先加一條 lint 加一條禁用規則。
- 「禁 99% 註解」對**人類讀者**的代價影片只用一句「代碼對人類友好和對機器友好是兩回事」帶過([6:09](https://www.youtube.com/watch?v=YFu_EjlTk_w&t=359s)),沒討論;對需要長期交接的團隊要自己評估。
- Grok Bot 部分只有口述,看不到治理文件的內容,所以不寫成可照做的步驟。

### 字幕還原(Whisper 初版誤聽,2026-12-13 以官方字幕對照)

| 轉錄寫法 | 校正為 | 依據 |
|---|---|---|
| downinit / 鎮地 | **`dune_init_skill.md`**(官方字幕 [2:47](https://www.youtube.com/watch?v=YFu_EjlTk_w&t=157s) 寫「dune init」) | 畫面截圖([2:58](https://www.youtube.com/watch?v=YFu_EjlTk_w&t=168s)) |
| grokbot / groveport | **Grok Bot**(`grokbot_global_governance.md`) | 畫面、說明欄 |
| Laren Tan、Laurantan | Lauren Tan | 說明欄 |
| 帕森 | Python(✅ 已核實) | 官方字幕 [9:10](https://www.youtube.com/watch?v=YFu_EjlTk_w&t=540s) 寫「Python」;但 [7:54](https://www.youtube.com/watch?v=YFu_EjlTk_w&t=464s) 講作者量化系統「本來是纯购的,現在又加入了帕森」,官方字幕也照寫「帕森」,依語意仍是 Python(「纯购」推定為「純 Go」,未能確認) |
| 科手 | Cursor(推定,語意) | 上下文 |
| for code is slow | All Code Is Slop(推定) | 演講標題 |

## 六、相關筆記

- [[agent-verification-before-scale-lauren-tan-reaction]] — Lauren Tan 訪談:人肉代理、抽檢與自動合併
- [[pstack-poteto-mode-cursor-plugin]] — poteto 的 agent 工作流技能庫(讀過原始碼)
- [[claude-code-team-code-review-seven-layers]] — 多層審查,讓機器先擋
- [[ci-cd-for-ai-coding-gary]] — 用 CI/CD 約束 AI 寫程式
- [[always-on-agent-grok-bot-lee-robinson]] — Grok Bot 的產品側
- [[ai-coding-fragile-codebase-merz-needle-in-repo-dora-why-qq]] — AI 寫程式與脆弱程式碼庫

## 七、來源

- Agent 煉金術士〈SpaceX 主任工程師教你:讓 AI 少寫垃圾〉:https://www.youtube.com/watch?v=OPAdcgNb4ts (官方 zh 字幕)
- 影片說明欄所列原演講回放(未讀到全文):https://www.youtube.com/watch?v=ZZ19zhYnDKY&t=3600s
- Lauren Tan 的 X 貼文(說明欄所列,未能讀取):https://x.com/poteto/status/2109110547824378140
- AI Engineer Guide 摘要(僅主旨、AGENTS.md 與禁用規則、目錄分離):https://aiengineerguide.com/til/all-code-is-slop-except-mine-by-lauren-tan/
- Webreactiva(數字最完整的二手整理):https://www.webreactiva.com/blog/all-code-is-slop-poteto
- ai-heartland(撤回率口徑與 70% token 出處提醒):https://ai-heartland.com/agent/code-is-slop/
- 可樂AI實驗室〈删掉注释!提升 Vibe Coding 效率…第3期〉(§五之二;初版 Whisper 轉錄,2026-12-13 改以官方簡中字幕校對時間與字眼):https://www.youtube.com/watch?v=YFu_EjlTk_w
- 演講逐字稿(第三方自動轉錄,§五之二用來核對 11,000 PR、3,000 PR、約 0.5%、禁 99% 註解、useEffect):https://sozai.app/transcript/all-code-is-slop-lauren-tan-spacexsi/
- ESLint 設定文件(`noInlineConfig`、`reportUnusedDisableDirectives`):https://eslint.org/docs/latest/use/configure/rules
- ruff 文件(`RUF100`):https://docs.astral.sh/ruff/linter/
- Bombadil 專案(MIT):https://github.com/antithesishq/bombadil
- INSIDE 報導(HTTP 403,未能讀取):https://www.inside.com.tw/article/42920-lauren-tan-spacexsi-trust-pyramid-ai-engineer-code-2026

## 相關筆記

- [[repoclean-coding-agents-obsolete-code-cleanup-23-percent-why-qq]] — AI 刪不掉舊程式:RepoClean 基準 23% 與回歸 72/115(Why QQ)
- [[more-ambitious-with-models-altitude-depth-range-rieseberg]] — Poteto「妄想型提示」:目標要超出人的成本直覺,但要附檢查器(§九)
