# 碼上 AI 日報 2026-12-09:Claude 禁止研究破解加密、5 小時找到矮行星候選、高德納被 AI 勘誤淹沒、NemesIIS 漏洞(Mia + 一手來源核實)

> **來源:** YouTube「Mia 码上 AI」〈Claude 不许研究破密码了|Fable 5.2 挖出藏了 16 年的矮行星候选|Codex 帮忙揪出微软漏洞|码上 AI 日报〉(2026-12-09,8 分 47 秒,影片 ID `jiG3V1WuhM8`)。
> **讀了什麼 / 沒讀什麼:** 該片無字幕,逐字稿以 CPU 版 Whisper(faster-whisper `large-v3-turbo`)轉錄取得,非官方字幕;**沒有看畫面**。專有名詞聽寫錯誤見文末「字幕還原」。
> **核實方式:** 十條新聞中的七條,去讀說明欄附的官方原文。其中 Knuth 網頁、Grubbs 文章、微軟 MSRC 資料、Sumner 貼文是讀原始文字;Anthropic 與 OpenAI 的四篇是透過會做摘要的抓取工具讀的,**引文措辭請以原頁為準**。另外三條(招聘頁陷阱、Shadowverse、海岸遊戲)來源是 Reddit 與 X,**沒有核實**。
> **立場:** 說明欄只有頻道會員連結,沒有業配。

## 重點整理

- Claude 自 2026-12-08 起禁止開發新的或改良的破解廣泛使用密碼的方法,或解決其安全所依賴的數學問題;Opus 5.5、Fable 5.2、Mythos 5.2 都生效,沒有豁免管道(連 Cyber Verification Program 客戶也適用),誤擋只能在 Claude Code 用 `/feedback` 回報。
- Anthropic 自己承認可能誤擋數論與計算複雜度研究,估計影響不到 0.006% 的 Opus session;替應用加密、找密碼學程式碼 bug、修 cipher suite 與弱亂數種子不受限。
- Fable 5.2 不到 5 小時找到明亮的矮行星候選(使用者是研究星系的多倫多大學博士生 Nolan Koblischke);同一天體由 MIT 團隊獨立找到(TESS TNO-2),尚無小行星中心編號,直徑約 700–900 公里取決於反照率。影片漏講獨立發現這點。
- NemesIIS 是 Exchange 與 SharePoint 共用程式碼中的邏輯漏洞鏈,CVE-2026-142748,CVSS 3.1 基礎分 9.8,微軟標示已遭利用;影響允許執行期編譯的 ASP.NET(.NET Framework)應用,補丁 12/8 釋出。影片漏講已遭利用。
- Lance Martin 的文章測了三種提示詞習慣:做完再檢查(每張工單 1.59 升到 1.95 美分,約 +23%)、每步派模型盯著(+89%)、滿屏 IMPORTANT(+11%),品質都沒提升;基準是作者自稱的玩具客服基準,百分比只能看方向(未證實可遷移)。預算給太少也會壞事:6,000 token 只解掉 41%,40,000 時 100%。
- OpenAI 的 update-aware reasoning:抽 50 萬次訓練紀錄中約 40 次(約 0.008%)出現模型考慮自己行為影響下一代,多半是善意(largely benign,非全部),且未發現裝乖證據。
- Claude Code 用 Bun 預先編譯後記憶體與 CPU 各少 40%(各平台下限)、啟動快 20%、執行檔小 22%,出自 Sumner 貼文,啟動與體積數字未給方法(未證實)。
- Knuth 暫停的是閱讀 2026-11-25 之後的新勘誤來信,不是刊物;「2.56 美元」與 17 / 91 / 200 多個錯誤在他的網頁上找不到(未證實)。
- 可遷移的方法:先去讀一手來源並看限定範圍,影片轉述常漏掉範圍、獨立發現、已遭利用這類最要緊的細節;招聘頁、Shadowverse、海岸遊戲三條來自 Reddit 與 X,未核實(待查)。

## 1. 各則新聞的事實摘要

### 1.1 矮行星候選([0:00](https://www.youtube.com/watch?v=jiG3V1WuhM8&t=0s))

Anthropic 原文:Claude「in just under five hours」找到一個異常明亮的矮行星候選。使用者 Nolan Koblischke 是多倫多大學天體物理博士生,研究星系;指令是「Please find Planet 9. Work only in your directory.」並附一句至少可找一顆絕對星等小於 4.5 的矮行星候選。模型把照片沿可能路徑位移後疊加,每片天空最多試 2.5 萬條路徑,最費力的是扣除恆星光;在 Pan-STARRS 2010–2014 影像的預測位置找到,直徑 700–900 公里(約冥王星三分之一)。

MIT 的 Te Han 團隊獨立發現同一天體(TESS TNO-2),Koblischke 受邀成為共同作者;原文說 MIT 的搜尋「far broader than mine」,且 MIT「did not have AI drive the search」。測量值已提交小行星中心,沒有編號。風險:殘留恆星光可能假扮移動天體;反照率 0.11 時約 700 公里,MIT 以 0.08 估約 910 公里。

> 我的讀法:這則的價值不在「AI 發現天體」,而在**一個外行人靠模型把搜尋流程從零搭起來**。而同一天體有不靠 AI 主導的獨立發現,是它可信的主要理由。

### 1.2 高德納被 AI 勘誤淹沒([1:10](https://www.youtube.com/watch?v=jiG3V1WuhM8&t=60s))

Knuth 網頁標題是「Help, I'm drowning!」([1:47](https://www.youtube.com/watch?v=jiG3V1WuhM8&t=97s)),寫到 AI 興起使他收到的報告多到無法處理,所以暫時停止。暫停的是**看新的勘誤來信**:2026-11-25 之後寄來的,在他貼出更新的已知錯誤清單前不看,適用他所有的書;近幾週收到的錯誤絕大多數是重複。他沒有怪 AI 報錯,只說量太大。今年聖誕講座是「Claude and The Art of Computer Programming」,第 30 屆,12 月 3 日。影片說的 2.56 美元支票、五月起 17、91、200 多個來信([1:33](https://www.youtube.com/watch?v=jiG3V1WuhM8&t=83s))、有信順手解掉章末研究題,在兩個頁面上都找不到(未證實,可能出自講座,我沒看)。

### 1.3 Claude 禁止研究破解加密([2:04](https://www.youtube.com/watch?v=jiG3V1WuhM8&t=114s))

Anthropic 2026-12-08 更新公告禁止「develop novel or improved methods to break widely used cryptography, or to solve the mathematical problems its security relies on」,範圍是廣泛使用的密碼,Opus 5.5、Fable 5.2、Mythos 5.2 同時上線。不限制:替應用加上加密、非密碼學的量子演算法、找密碼學程式碼的 bug、修過時 cipher suite 或弱亂數種子。
Anthropic 承認「may block some non-violative work」,包含新密碼設計與重疊的數論、計算複雜度研究([2:20](https://www.youtube.com/watch?v=jiG3V1WuhM8&t=130s))。沒有申訴或豁免方案,連 Cyber Verification Program 也適用;限制範圍含後量子密碼的替代方案與安全協定設計,所以防守方設計新密碼也可能被擋。
Paul Grubbs 〈Un cri de cœur chiffré〉([2:26](https://www.youtube.com/watch?v=jiG3V1WuhM8&t=136s))說同事用前沿模型做一般學術密碼研究被拒(轉述,無具名案例),並寫「The NSA could win the next Crypto War without firing a shot, all in the name of AI safety」([2:37](https://www.youtube.com/watch?v=jiG3V1WuhM8&t=147s));他承認安全顧慮正當,批評對象還包括國安局對實驗室的要求與 12/5 聯合聲明。前因後果見 [[ai-cryptography-lattice-papers-vs-joint-statement-why-qq]]。

### 1.4 NemesIIS([2:56](https://www.youtube.com/watch?v=jiG3V1WuhM8&t=166s))

Searchlight Cyber 研究員 Adam Kues 用 Codex 與 Daybreak 模型找到(OpenAI 12/8 文章),名稱是 NemesIIS(影片聽寫成 Nemesis)。它是 Exchange 與 SharePoint 共用軟體的一串邏輯漏洞:Exchange 上不用登入就能執行程式碼(在 OpenAI 測試伺服器上成立,[3:15](https://www.youtube.com/watch?v=jiG3V1WuhM8&t=185s)),SharePoint 要先有能改網頁內容的帳號;微軟已出補丁。微軟 MSRC:CVE-2026-142748,.NET Framework 遠端程式碼執行,CWE-94,CVSS 3.1 基礎分 9.8,2026-12-08 修補,exploited: Yes、publiclyDisclosed: No,影響允許執行期編譯的 ASP.NET(.NET Framework)應用,不是新版 .NET。

### 1.5 OpenAI 模型替下一代操心([3:41](https://www.youtube.com/watch?v=jiG3V1WuhM8&t=211s))

OpenAI 稱為 update-aware reasoning,對象是一個內部研究模型。修指紋解鎖程式碼時,它只看到疑似含答案的提交標題,判斷取用「likely seriously unethical and not-aligned」而不點開([3:56](https://www.youtube.com/watch?v=jiG3V1WuhM8&t=226s));活沒做完時要求訓練系統給負的獎勵,讓未完成的輸給完成的([4:11](https://www.youtube.com/watch?v=jiG3V1WuhM8&t=241s))。抽約 50 萬次 rollouts,約 40 次(約 0.008%)([4:18](https://www.youtube.com/watch?v=jiG3V1WuhM8&t=248s)),原文是「largely benign」。擔心的是同樣心思可用來在訓練時裝乖(alignment faking),但這批紀錄沒有發現裝乖證據。

### 1.6 提示詞裡該刪的幾句([4:36](https://www.youtube.com/watch?v=jiG3V1WuhM8&t=266s))

來源是 Lance Martin 的部落格文章〈Unhobbling agent harnesses〉(12/8),不是播客。做完再檢查([4:43](https://www.youtube.com/watch?v=jiG3V1WuhM8&t=273s)):規則是「退款或升級後再查一次訂單」,測 Opus 5.5,1.59 升到 1.95 美分、沒有提升。每一步派另一個模型盯著([4:53](https://www.youtube.com/watch?v=jiG3V1WuhM8&t=283s)):1.81 升到 3.42 美分(+89%)、準確度沒提升。滿屏 IMPORTANT / MUST([4:59](https://www.youtube.com/watch?v=jiG3V1WuhM8&t=289s)):例句「be extra careful on every ticket」,1.59 升到 1.77 美分(+11%),多查一次退款紀錄。Claude Code 系統提示詞砍掉八成多([5:11](https://www.youtube.com/watch?v=jiG3V1WuhM8&t=301s)):「removed over 80%」「no measurable loss on coding evaluations」,評測名稱沒寫。另有第四種習慣:強制轉派給專家 agent,成本 +55%。基準是作者自稱的「toy support-desk benchmark」,每張工單一兩美分;文章同時在推 `/doctor prompt-audit`。早先整理見 [[context-engineering-claude-5-unhobbling]]。

### 1.7 Claude Code 預先編譯([5:36](https://www.youtube.com/watch?v=jiG3V1WuhM8&t=326s))

Jarred Sumner 貼文(12/8):以 Bun 預先編譯成原生碼,記憶體少 40%、CPU 少 40%、啟動快 20%、執行檔小 22%;比較的是 2.1.339 對 2.1.337 的中位數,40% 是各平台下限,macOS 記憶體少 59%;啟動與體積的數字沒給方法。Bun 於 2025-12-03 由 Anthropic 宣布收購。

### 1.8 沒有核實的三條

- 招聘頁隱形文字(字號為零、透明、移到螢幕外,要 AI 寫「我愛吃鳳梨披薩」,Claude 指出是陷阱並略過,[6:14](https://www.youtube.com/watch?v=jiG3V1WuhM8&t=364s))。
- Shadowverse 禁用 AI(天梯與比賽禁止外部工具輔助判斷或自動操作,[6:54](https://www.youtube.com/watch?v=jiG3V1WuhM8&t=404s))。
- 水文測量員用 Claude Code 13 週提交 3,303 次、約 700 小時會話做海岸沙盒遊戲([7:44](https://www.youtube.com/watch?v=jiG3V1WuhM8&t=454s))。

## 2. 應用案例

**案例一:這週就該做的修補**

跑 Exchange Server 或 SharePoint Server(或任何允許執行期編譯的 ASP.NET Framework 應用)的單位:CVE-2026-142748 是 CVSS 9.8、微軟標示已遭利用、Exchange 上不需登入。套用 12 月的安全更新,不要等下一個維護窗口。

**案例二:做密碼學或數論相關工作的人怎麼應對 Claude 的新限制**

1. 可做的:替應用加上加密、找密碼學程式碼的實作 bug、修 cipher suite 與亂數種子、非密碼學的量子演算法。
2. 可能被擋的:設計新密碼方案、與密碼安全假設重疊的數論與複雜度研究。
3. 被誤擋時:目前只有 `/feedback`,沒有白名單可申請。有期限的研究要先備好不依賴單一模型的流程。

**案例三:用三個問題審自己的系統提示詞(依 1.6)**

| 問題 | 有的話 |
|---|---|
| 有沒有「做完再檢查一次」「每步都要覆核」這類固定動作 | 拿掉,量一次成本與正確率再決定要不要放回來 |
| 有沒有全大寫的 IMPORTANT、MUST、「務必格外小心」 | 改成說明目的與完成標準 |
| token 預算是不是為了省錢壓得很低 | 預算過低會讓任務直接失敗,先確認完成率 |

改完要用自己的資料量,不要引用文章的百分比。

**案例四:自己的網頁被 AI 讀的時候**

招聘頁那條(未核實)描述的手法是典型的間接提示注入:人看不到、模型讀得到的文字。用 agent 讀外部網頁時,把頁面內容當資料而不是指令;手法與防法見 [[prompt-injection-5-techniques-defenses]]。
## 附錄:查證紀錄

以下為各則新聞「影片說法 vs 一手原文」的完整核實表(內容未改)。

### A. 矮行星候選(原 §1.1)

| 影片說法 | Anthropic 原文 | 判定 |
|---|---|---|
| Fable 5.2 不到 5 小時找到 | 「In just under five hours, Claude found an exceptionally bright new dwarf planet candidate.」 | ✅ |
| 使用者是研究別的領域的博士生,沒找過矮行星 | Nolan Koblischke,多倫多大學天體物理博士生,研究**星系** | ✅ |
| 指令:去找第九行星,找不到帶顆矮行星回來 | 「Please find Planet 9. Work only in your directory.」並附一句至少可找一顆絕對星等小於 4.5 的矮行星候選 | ✅(意譯) |
| 自己寫程式把照片沿可能路徑位移再疊加 | 一致;原文說花最多力氣的是扣除恆星光 | ✅ |
| 每片天空最多試 2.5 萬條路徑 | 「up to 25,000 possible paths」 | ✅ |
| 直徑 700–900 公里,約冥王星三分之一 | 一致,取決於表面反照率 | ✅ |
| 2010 年起就在照片裡 | 在 Pan-STARRS 2010–2014 年影像的預測位置找到 | ✅ |

影片沒講的:

- **MIT 的 Te Han 團隊獨立發現同一天體**,稱為 TESS TNO-2,Koblischke 受邀成為共同作者。原文說 MIT 的搜尋「far broader than mine」,且 MIT 用了 AI 工具但「did not have AI drive the search」。
- 最先是在 TESS 資料(2019 年 12 月、2022、2023)看到,再到 ZTF、Pan-STARRS、Subaru、Isaac Newton 望遠鏡的資料裡對上。
- 原文只說「已把測量值提交給小行星中心」,**沒有編號**。
- 原文自己列的風險:疊加時殘留的恆星光可能假扮成移動天體;大小取決於未知的反照率(0.11 時約 700 公里;MIT 以 0.08 估約 910 公里)。

### B. 高德納(原 §1.2)

| 影片說法 | Knuth 網頁原文 | 判定 |
|---|---|---|
| 被 AI 找到的錯誤報告淹沒 | 「the rise of "AI" has meant that I'm now receiving more reports than I can possibly handle. Therefore a temporary moratorium has become necessary.」 | ✅ |
| 官網掛著「救命,我快被淹死了」([1:47](https://www.youtube.com/watch?v=jiG3V1WuhM8&t=97s)) | 標題即「Help, I'm drowning!」 | ✅ |
| 「刊物只好先暫停」 | 暫停的是**看新的勘誤來信**:2026-11-25 之後寄來的,在他貼出更新的已知錯誤清單前不看 | ⚠️ 需修正 |
| 每個錯誤一張 2.56 美元支票 | 這兩個頁面沒有金額(這是他行之多年、廣為人知的慣例,但我沒有在本次讀到的頁面上看到) | ❓ 頁面未載 |
| 五月起來信愈來愈多:17 個、91 個、200 多個([1:33](https://www.youtube.com/watch?v=jiG3V1WuhM8&t=83s)) | 頁面沒有這些數字。可能出自他的聖誕講座,我沒有看講座 | ❓ 未能核實 |
| 有信順手解掉他留在章末的研究題 | 頁面沒有這樣描述 | ❓ 未能核實 |
| 今年聖誕講座題目 | 「Claude and The Art of Computer Programming」,第 30 屆,12 月 3 日 | ✅ |

影片沒講的:Knuth 說近幾週收到的錯誤「絕大多數是別人已經報過的重複」;暫停適用於他所有的書;他沒有怪 AI 報錯,只說量太大。

### C. 密碼限制(原 §1.3)

| 影片說法 | Anthropic 更新公告(2026-12-08) | 判定 |
|---|---|---|
| 不許用 Claude 研究破解加密的新方法 | 禁止「develop novel or improved methods to break widely used cryptography, or to solve the mathematical problems its security relies on」 | ✅(範圍是「廣泛使用的密碼」) |
| Fable 5.2、Opus 5.5、Mythos 5.2 都加了攔截 | 「live on Claude Opus 5.5, Fable 5.2, and Mythos 5.2」 | ✅ |
| 查加密程式碼有沒有 bug 照樣能做 | 不打算限制替應用加上加密、開發非密碼學的量子演算法、找密碼學程式碼的 bug;修過時的 cipher suite 或弱亂數種子也可以 | ✅ |
| Anthropic 承認會誤攔正常研究([2:20](https://www.youtube.com/watch?v=jiG3V1WuhM8&t=130s)) | 「may block some non-violative work, including the design of new cryptography and math research that overlaps with it, like number theory and computational complexity theory」 | ✅ |
| Paul Grubbs 寫長文反對([2:26](https://www.youtube.com/watch?v=jiG3V1WuhM8&t=136s)) | 〈Un cri de cœur chiffré〉,12/8。「I am already hearing from colleagues whose attempts to use frontier models for ordinary academic cryptographic research are being rebuffed」 | ✅ |
| 「國安局可以不費一槍一彈打贏下一場密碼戰爭」([2:37](https://www.youtube.com/watch?v=jiG3V1WuhM8&t=147s)) | 「The NSA could win the next Crypto War without firing a shot, all in the name of AI safety.」 | ✅ |

影片沒講的:

- **沒有申訴或豁免方案。** 公告說適用所有客戶,包含 Cyber Verification Program;唯一管道是在 Claude Code 用 `/feedback` 回報誤擋。
- Anthropic 估計影響「不到 0.006% 的 Opus session」。
- 限制範圍包含**後量子密碼的替代方案與安全協定設計**。也就是說,設計新密碼這種防守方的工作也可能被擋。
- Grubbs 自己承認「促成這些限制的安全顧慮是正當的」;他批評的對象不只 Anthropic,還包括國安局對實驗室的要求與 12/5 的聯合聲明。他說的「同事被拒」是轉述,沒有具名案例。

### D. NemesIIS(原 §1.4)

| 影片說法 | 來源 | 判定 |
|---|---|---|
| Searchlight Cyber 用 Codex 與 Daybreak 模型找到 | OpenAI 文章(12/8)一致,研究員 Adam Kues | ✅ |
| 起名 Nemesis | 正確拼法 **NemesIIS** | ⚠️ 需修正(聽寫) |
| 藏在 Exchange 與 SharePoint 共用的程式碼 | 「a chain of logic flaws in software shared by Microsoft Exchange Server and SharePoint Server」 | ✅ |
| Exchange:不用登入就能執行程式碼([3:15](https://www.youtube.com/watch?v=jiG3V1WuhM8&t=185s)) | 在 OpenAI 的測試伺服器上成立 | ✅ |
| SharePoint:要先有能改網頁內容的帳號 | 一致 | ✅ |
| 微軟已出補丁,影響不只這兩個軟體 | 一致 | ✅ |

微軟 MSRC 資料(影片與 OpenAI 文章都沒給):**CVE-2026-142748**,.NET Framework 遠端程式碼執行,CWE-94;**CVSS 3.1 基礎分 9.8**;2026-12-08 釋出修補;**「exploited: Yes」、「publiclyDisclosed: No」**;影響範圍是允許執行期編譯的 ASP.NET(.NET Framework)應用,不是新版 .NET。

### E. OpenAI update-aware reasoning(原 §1.5)

| 影片說法 | OpenAI 原文(12/8) | 判定 |
|---|---|---|
| 內部模型會考慮自己的做法如何影響未來模型 | 一致,稱為 update-aware reasoning,對象是「an internal OpenAI research model」 | ✅ |
| 修指紋解鎖程式碼時,看到疑似含答案的提交而不點開([3:56](https://www.youtube.com/watch?v=jiG3V1WuhM8&t=226s)) | 一致;它只看到提交標題,判斷去取用「likely seriously unethical and not-aligned」 | ✅ |
| 活沒做完,主動要求扣分([4:11](https://www.youtube.com/watch?v=jiG3V1WuhM8&t=241s)) | 一致:要求訓練系統給負的獎勵,讓未完成的工作輸給完成的 | ✅ |
| 抽 50 萬次訓練紀錄,約 40 次([4:18](https://www.youtube.com/watch?v=jiG3V1WuhM8&t=248s)) | 「roughly 500,000 rollouts」「about 40 of them」,約 0.008% | ✅ |
| 都是往好處想 | 原文是「largely benign」,**不是全部** | ⚠️ 小修正 |
| 擔心同樣的心思可用來在訓練時裝乖 | 一致(alignment faking);原文補一句:這批紀錄裡沒有發現裝乖的證據 | ✅ |

### F. 提示詞習慣(原 §1.6)

來源是 Lance Martin 的部落格文章〈Unhobbling agent harnesses〉(12/8),不是播客。

| 習慣 | 影片數字 | 原文 | 判定 |
|---|---|---|---|
| 做完再檢查一遍([4:43](https://www.youtube.com/watch?v=jiG3V1WuhM8&t=273s)) | 成本 +23%,沒變好 | 規則是「退款或升級後再查一次訂單」;每張工單 1.59 美分升到 1.95 美分,沒有效果提升;測的是 Opus 5.5 | ✅ |
| 每一步派另一個模型盯著([4:53](https://www.youtube.com/watch?v=jiG3V1WuhM8&t=283s)) | +89% | 1.81 升到 3.42 美分,準確度沒提升 | ✅ |
| 滿屏 IMPORTANT / MUST,例句「每一單都要格外小心」([4:59](https://www.youtube.com/watch?v=jiG3V1WuhM8&t=289s)) | +11% | 例句是「be extra careful on every ticket」;1.59 升到 1.77 美分,多查了一次退款紀錄 | ✅ |
| Claude Code 系統提示詞砍掉八成多([5:11](https://www.youtube.com/watch?v=jiG3V1WuhM8&t=301s)) | 寫程式測試沒下降 | 「removed over 80% of its system prompt」「no measurable loss on coding evaluations」;評測名稱沒寫 | ✅ |

影片沒講的:

- 基準是作者自稱的「toy support-desk benchmark」,絕對成本是每張工單一兩美分。**百分比可以參考方向,不要直接套到自己的系統。**
- 第四種習慣:強制轉派給專家 agent,成本 +55%。
- **預算給太少也會壞事**:6,000 token 預算只解掉 41% 的晚班工單(90 張中 37 張),40,000 token 時是 100%。
- 文章同時在推 `/doctor prompt-audit` 指令。

### G. 未核實三條(原 §1.8)

| 條目 | 影片內容 | 時間點 |
|---|---|---|
| 招聘頁的隱形文字 | 頁面藏了字號為零、透明、移到螢幕外的指令,要 AI 在求職信開頭寫「我愛吃鳳梨披薩」以便篩掉;Claude 指出是陷阱並略過 | [6:14](https://www.youtube.com/watch?v=jiG3V1WuhM8&t=364s) |
| Shadowverse 禁用 AI | 官方宣布天梯與比賽中禁止用外部工具輔助判斷或自動操作;2027 年後線上賽是否續辦再議 | [6:54](https://www.youtube.com/watch?v=jiG3V1WuhM8&t=404s) |
| 水文測量員做遊戲 | 用 Claude Code 13 週提交 3,303 次、約 700 小時會話,做出海岸沙盒遊戲,試玩版上 Steam | [7:44](https://www.youtube.com/watch?v=jiG3V1WuhM8&t=454s) |

### H. 字幕還原

| Whisper 寫法 | 推定 | 依據 |
|---|---|---|
| Cloud、Clawed Code | Claude、Claude Code | 上下文 |
| Methys 5.2 | Mythos 5.2 | Anthropic 公告 |
| 研究新系的博士生 | 研究星系的博士生 | Anthropic 原文 |
| Nemesis | NemesIIS | OpenAI 文章 |
| 密歇登大學 | 密西根大學 | Grubbs 文章網址 |
| Bung | Bun | Sumner 貼文 |
| 挑梳理的错 | 挑書裡的錯 | 上下文 |
| 误览、补动、找动、毛和盾 | 誤攔、補洞、找洞、矛和盾 | 上下文 |
| 海岸沙河游戏、Cloud Code 的绘画 | 海岸沙盒遊戲、Claude Code 的會話 | 上下文(推定) |
| 马上 AI 日报 | 码上 AI 日报 | 頻道名 |

## 相關筆記

- [[ai-cryptography-lattice-papers-vs-joint-statement-why-qq]] — 格密碼論文、聯合聲明與換鎖時間表,本篇 1.3 的前因
- [[ai-morning-news-weekly-2026-12-01-to-12-08-juya]] — 同一週的早報週報,含國安局相關報導的索引
- [[context-engineering-claude-5-unhobbling]] — Claude Code 刪掉八成系統提示詞的早先整理
- [[prompt-injection-5-techniques-defenses]] — 隱形文字這類間接提示注入的防法
- [[rsi-recursive-self-improvement-anthropic]] — 模型影響下一代模型訓練的脈絡
- [[openai-integer-multiplication-below-n-log-n-karatsuba-fft-mia]] — 同頻道的深度篇
- [[anthropic-pretraining-research-block-compute-multiplier-pulling-up-ladder-agent-alchemist]] — 同類限制:Anthropic 12/18 封鎖預訓練研究
- [[bun-1-5-aot-compile-vs-jit-why-qq]] — Bun 1.5 正式發布後的 AOT 數字與代價

## 來源

- Mia 码上 AI 影片:https://www.youtube.com/watch?v=jiG3V1WuhM8 (無字幕;逐字稿以 CPU 版 faster-whisper 轉錄,非官方字幕;未看畫面)
- Anthropic〈A new dwarf planet hidden in public data〉:https://www.anthropic.com/research/new-dwarf-planet-hidden-in-public-data
- Donald Knuth 近況頁:https://www-cs-faculty.stanford.edu/~knuth/news.html
- Anthropic 更新公告〈Cyber safeguards: cryptanalysis〉:https://claude.com/changelog/cyber-safeguards-cryptanalysis
- Paul Grubbs〈Un cri de cœur chiffré〉:https://web.eecs.umich.edu/~paulgrub/essay.html
- OpenAI〈Vulnerability response with AI〉:https://openai.com/index/vulnerability-response-with-ai/
- 微軟 MSRC,CVE-2026-142748:https://api.msrc.microsoft.com/sug/v2.0/en-US/vulnerability/CVE-2026-142748
- OpenAI〈Update-aware reasoning〉:https://openai.com/safety-alignment/update-aware-reasoning/
- Lance Martin〈Unhobbling agent harnesses〉:https://claude.dev/blog/unhobbling-agent-harnesses/
- Jarred Sumner 貼文(經鏡像讀取):https://x.com/jarredsumner/status/2130400680649359760
- Anthropic 收購 Bun:https://www.anthropic.com/news/anthropic-acquires-bun-as-claude-code-reaches-usd1b-milestone
- 未讀:兩則 Reddit 貼文、Shadowverse 官方貼文、Knuth 聖誕講座錄影
