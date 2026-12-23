# 碼上 AI 日報 2026-12-13:OpenAI 也證出黎曼猜想(Claude Code 幫忙驗)、Astra 聽鍵盤聲還原打字、Claude 幫人申訴房產稅(Mia + 一手來源核實)

**主題分類:** AI 產業 — AI 數學成果、多模態模型的隱私風險、AI 工具實用案例
**來源:** YouTube「Mia 码上 AI」〈OpenAI 也说证出黎曼猜想,帮它验证明的却是 Claude|Astra 听键盘声猜出你打的字|Claude 帮人少交 1400 美元税|码上 AI 日报〉(2026-12-13,8 分 37 秒,影片 ID `i0gUlZosWJ0`)。
**字幕類型:** 該片無字幕,逐字稿以 CPU 版 Whisper(faster-whisper `large-v3-turbo`)轉錄取得,非官方字幕;**沒有看畫面**。專有名詞依說明欄連結與官方來源校正,見附錄「字幕還原」。
**整理日期:** 2026-12-14
**立場:** 說明欄只有頻道會員連結與自家舊片推薦,沒有業配。
**核實方式:** 說明欄十條連結中,openai/math 倉庫(`history.md`、`README.md`、`CONTENTS.md`、`lean/docs/384.md`)、MIT Sutherland 檢查頁(ERH 與 abc 兩頁)、Logan Kilpatrick / Tibo / TestingCatalog 三則 X 貼文(經 fxtwitter API 讀原文)、MacAmp 倉庫(clone 後讀 README、AGENTS.md、CHANGELOG)、No Slop UI 網站與 HN 討論串、PC Gamer 內文(加讀 GamesIndustry.biz)都讀了原文。**兩則 Reddit 貼文(Astra 聽鍵盤、房產稅申訴)抓取被擋,沒有核實。** 延伸部分另讀 Alpöge 12/7 的 X 貼文與他公開的 Lean 陳述檔、Lean Comparator README、兩篇鍵盤聲學側通道論文、德州主計長的房產稅申訴頁。

## 重點整理

- **OpenAI 12/12 在 GitHub `openai/math` 放出 12 篇新手稿**,分三個家族:超越數(8 篇,含 Schanuel 猜想)、丟番圖問題(3 篇,含 abc 猜想)、**Dedekind zeta 函數的擴展黎曼猜想(ERH)**(1 篇)。ERH 取有理數域時就是黎曼猜想本身;Lean 形式化同時證了經典 RH 與原始 Dirichlet 特徵的 GRH。產出者是 OpenAI「未命名的內部模型」,OpenAI 自稱這些手稿是「原始研究資料」,不是潤飾過的論文。
- **這和 11 月 Alpöge 那件不是同一件事,但有重疊。** 11/20 Alpöge(Anthropic)與 Claude 證的是 RH 與 Dirichlet L 函數的 GRH(見 [[riemann-hypothesis-alpoge-claude-lean-proof-agent-alchemist-why-qq|Alpöge 那篇]]);12/7 Alpöge 又在 X 宣布他和一位匿名同事「大量使用 Claude」拿到 abc、Vojta、有效 Zilber–Pink、ERH 新證明等一批結果,但**只公開了 41 個 Lean 陳述檔,沒放證明**。OpenAI 的 `history.md` 用 N.B. 段落點名了 Alpöge 12/7 的宣布,說想分享「自己的方法」,README 則寫「功勞與優先權完全交給數學界判斷」。方法也不同:OpenAI 走「張量的歐氏幾何 → 算術張量幾何」,Alpöge 兩次都說是 Stepanov 方法的後代。
- **驗證者是 MIT 的 Andrew Sutherland,用 Claude Code 跑檢查**(已核實,檢查頁首行就寫「checks run with Claude Code」)。ERH 那份證明加上倉庫內依賴共 1,081 個模組、199,784 行 Lean;在 192 核 AWS 機器上、所有會執行證明程式碼的步驟都斷網跑;與 abc 那份合計 2,008 個模組逐一重播全部通過。ERH 的兩組題目「every check passes」。
- **影片漏講的細節:abc 那頁是「4 組題目 3 組全過」**,`MinimalFourTermException` 在 `lake comparator` 被拒,原因是挑戰檔與解答檔裡某個自動產生的型別類別實例證明項不同(陳述相同、證明項不同)。這比較像比對工具的嚴格度問題,但仍是「未全過」。
- **Sutherland 自己的保留**(已核實):「檢查的是 OpenAI 挑戰檔裡的陳述;陳述是否真的說了論文宣稱的內容,是另一個問題,這些檢查不能回答。」影片轉述正確。
- **影片說「e+π 能不能寫成分數,以前沒人證出來,OpenAI 說不能」**:出自同批的〈Schanuel's conjecture〉手稿,它宣稱 e、π 代數獨立,e+π 因而是超越數,自然不是分數。這是 OpenAI 的宣稱,目前已有 Lean 檢查,但人類審稿還沒完成。
- **Astra 聽鍵盤聲還原打字(未證實)**:來源是 Reddit 貼文,讀不到。但「用聲音還原鍵盤輸入」本身是有 20 年研究的側通道攻擊:2005 年 Berkeley 用 10 分鐘錄音、免標註就能還原最多 96% 字元;2023 年的深度學習研究用手機錄音達 95%、Zoom 錄音達 93%。
- **Gemini 也要有持久模式**:Logan Kilpatrick 回覆 David Marcus「Astra 6.3 in persistent mode is insanely great」說「we will have this with Neon soon」(已核實)。TestingCatalog「會放進 Antigravity」那句沒找到原文(未證實)。
- **Tibo 送 500 個 Pro 100 月卡**(已核實原文)。Pro 100 是 OpenAI 2026-04 推出的 100 美元方案,Codex 用量是 Plus 的 5 倍(MacRumors 內文)。
- **Claude 網頁版藏著「合併聊天與 Claude Code」開關**(TestingCatalog 爆料,已核實原文;Anthropic 未宣布)。原文也確實寫了「Claude 本來就是聊天與 Claude Code 共用額度」以及 Google 反向把聊天與任務分開。
- **MacAmp**(alexrel/macamp):MIT 授權、Swift 寫的 Winamp 2.95 Mac 復刻,216 star。倉庫的 `AGENTS.md` 寫明「外觀、選單、偏好設定、對話框、快速鍵都照 Winamp 2.95(截圖在 `docs/UI-screens/`)」「不要時代錯置」。影片說的「Claude 老想改進 Winamp」不在倉庫裡,出處未找到(未證實)。
- **No Slop UI**:Leo Stehlik 寫的 Claude Code / Codex 前端 skill,MIT 授權;網站前後對比的發布清單例子(改前一屏 3 張卡、要找的排第五;改後表格一屏 8 條)與「I've outsourced my nagging」都已核實。
- **CD Projekt**:財務長 Piotr Nielubowicz 接受路透社專訪,員工由約 1,500 人增至 2027 年底 1,800 人以上;「玩家看到與體驗的一切,劇情、畫面、動畫與音樂,都是人做給人的」;不想被收購(已核實,PC Gamer 與 GamesIndustry.biz 內文)。
- **房產稅申訴少交 1,400 美元(未證實)**:Reddit 貼文讀不到。影片數字內部一致:估值降約 10 萬美元、年省 1,400 美元,隱含有效稅率約 1.4%。申訴的核心證據就是「相似房屋的近期成交價」,這點與各州官方申訴指引一致。

## 1. 黎曼猜想:兩家 AI、三次宣布,關係怎麼理

### 1.1 時間線(以一手來源為準)

```mermaid
flowchart TD
    A["2026-09-30<br/>OpenAI 準黎曼猜想手稿<br/>零點不在 Re s 大於 7/8"] --> B["2026-11-20<br/>Alpöge 與 Claude<br/>RH 與 Dirichlet GRH<br/>Lean 約 1,700 萬行"]
    B --> C["2026-11-21<br/>Lean FRO 與 Mathlib 聯合聲明"]
    B --> D["2026-12-07<br/>Alpöge 與匿名同事<br/>abc、Vojta、ERH 新證明等<br/>只公開 41 個 Lean 陳述檔"]
    D --> E["2026-12-12<br/>OpenAI 12 篇手稿<br/>abc、Schanuel、Dedekind ERH<br/>附 Lean 證明"]
    E --> F["2026-12-12<br/>MIT Sutherland 用 Claude Code 檢查<br/>ERH 全過、abc 4 組過 3 組"]
```

- **2026-09-30**:openai/math 第 003 家族〈The Quasi-Riemann Hypothesis〉手稿日期,宣稱所有 Dirichlet L 函數(含 ζ)在 Re s > 7/8 沒有零點。倉庫建立於 2026-10-06。這就是 [[riemann-hypothesis-alpoge-claude-lean-proof-agent-alchemist-why-qq|Alpöge 那篇]]第三節標「未能核實」的「十月 OpenAI 準黎曼猜想」,出處就在這個倉庫。
- **2026-11-20**:Alpöge 與 Claude 的 RH 證明,細節見該篇。
- **2026-11-25**:Sutherland 主頁另列「shorter Lean proofs of the Riemann Hypothesis」的檢查。
- **2026-12-07**:Alpöge 在 X 發文(我經 fxtwitter API 讀到原文)。內容是:GRH 之後幾天,他和「一位暫時匿名的同事」在「heavily heavily using Claude」的情況下得到 abc(數域上、一致、Szpiro…)、有效 Roth、有效 Mordell、Vojta(Bombieri–Lang…)、所有混合 Shimura 簇的有效 Zilber–Pink、ERH / Artin / Dedekind 的新證明等。他說關鍵是「找到正確的定義」,並預期這個證明會比第一份 GRH 證明更持久。**證明「很快會放出」,當時只有 `statements_only.tar.gz`**。我下載解開,裡面是 41 個只有陳述、證明全是 `sorry` 的 Lean 檔(檔案時間 2026-12-08 02:35),包含 `ExtendedRiemannHypothesis.lean`、`AbcInequalityRationals.lean`、`VojtaConjecture.lean`、`ZilberPinkConjecture.lean` 等。
- **2026-12-12**:OpenAI 在 `history.md` 宣布 12 篇新手稿,N.B. 段落寫:「12 月 7 日 Levent Alpöge 宣布他和一位同事用 Claude 在這裡處理的幾個問題上取得結果(家族 383 與 384),並公開了 Lean 形式陳述。我們想分享自己的方法,特別是它揭示的數論與張量歐氏幾何之間的連結。」

**所以三者的關係是:**

| 項目 | Alpöge(11/20) | Alpöge 與同事(12/7) | OpenAI(12/12) |
|---|---|---|---|
| 主結果 | RH、Dirichlet L 函數 GRH | abc、Vojta、Zilber–Pink、ERH 新證明等 | abc、Vojta、Zilber–Pink、Schanuel、Dedekind ERH 等 |
| AI | Claude | Claude | OpenAI 未命名內部模型 |
| 方法線索 | Stepanov 方法、theta lift 鏈 | 「正確的定義」,仍走 Stepanov | 張量歐氏幾何 → 算術張量幾何 |
| 公開物 | 4 頁短文 + 約 1,700 萬行 Lean | 只有 41 個陳述檔 | 手稿 PDF + Lean 證明(ERH 約 20 萬行) |
| 第三方檢查 | Lean FRO 聲明、Sutherland | 無(沒有證明可查) | Sutherland(用 Claude Code) |

兩家的題目清單高度重疊(abc、Vojta、Zilber–Pink、ERH),但**目前能被外人檢查的只有 OpenAI 那份**。影片說「Anthropic 的數學家 Alpöge 靠 Claude 拿下了 ABC 猜想」([1:50](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=100s)),要加上「12/7 宣布、證明尚未公開」這個限定。

### 1.2 OpenAI 這批 12 篇在說什麼

- **超越數家族(382,8 篇)**:〈Schanuel's conjecture〉宣稱證明 Schanuel 猜想。若 z₁…zₘ 在有理數上線性獨立,則它們與 e^z₁…e^zₘ 這 2m 個數中至少有 m 個在 ℚ 上代數獨立。取 z = 1 與 iπ,就得到 e 與 π 代數獨立,所以 e+π、eπ 都是超越數。摘要還寫了 e、π、log π、e^π、π^e 一起代數獨立;依 Macintyre–Wilkie 定理,實指數域的一階理論可判定(回答 Tarski 的問題)。同家族還有 π、ζ(3)、ζ(5)… 代數獨立、Mumford–Tate、Leopoldt 與 Gross–Kuz'min 等。
- **丟番圖家族(383,3 篇)**:〈The abc conjecture〉對互質正整數 a+b=c 給出 c / rad(abc)^(1+ε) 的明確上界,ε 為有理數時可算出最小常數;並證明任意固定數域上的 abc。另兩篇是有效 Vojta 與有效 Zilber–Pink。
- **ERH 家族(384,1 篇)**:對每個數域 K,ζ_K(s) 在 0 < Re s < 1 的零點實部都是 1/2。Lean 範圍文件(`lean/docs/384.md`)寫明同時證了經典 RH、原始 Dirichlet 特徵的 GRH、有限階 Hecke L 函數與 Artin L 函數的對應陳述。
- **方法脈絡**:`history.md` 說超越數家族建立在 11/24 那批〈Euclidean geometry in the asymptotic spectrum of tensors〉上。那批也包含矩陣乘法指數、整數乘法、有限 Fourier 變換的結果,整數乘法的科普見 [[openai-integer-multiplication-below-n-log-n-karatsuba-fft-mia]]。
- **倉庫自己的保留**:README 說並非所有結果都有 Lean 形式化(約 42%),「未形式化的結果可能有問題」;10/7 曾因符號錯誤撤回 3 篇 Hodge 相關手稿。

### 1.3 Lean 形式化驗證:電腦保證了什麼、沒保證什麼

影片用一句話講 Lean:「每一步都由電腦來查,錯一步就編譯不過」([1:23](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=73s))。Sutherland 的檢查頁剛好能完整示範「AI 數學證明怎麼被驗收」:

```mermaid
flowchart LR
    A["挑戰檔<br/>只寫陳述,證明是 sorry<br/>由 OpenAI 撰寫"] --> C["比對<br/>con-leche、con-ron、<br/>lake comparator"]
    B["解答檔<br/>同名定理加完整證明<br/>1,081 模組、199,784 行"] --> C
    B --> D["多個獨立內核重播<br/>Lean 預設、paranoid、<br/>lean4lean、nanoda"]
    B --> E["公理檢查<br/>只用 propext、<br/>Classical.choice、Quot.sound"]
    C --> F["結論:證明確實證了<br/>挑戰檔上的陳述"]
    D --> F
    E --> F
    F --> G["仍需人類判斷:<br/>陳述是否等於數學上的猜想"]
```

- **挑戰檔 / 解答檔**:Lean FRO 的 Comparator(現已併入 Lean v4.35 起的 `lake comparator`)要求一份由驗收方控制、只有陳述的 `Challenge.lean`,和一份由宣稱者提供、同名定理附完整證明的 `Solution.lean`,並列出允許的公理清單(通常是 `propext`、`Quot.sound`、`Classical.choice`)。Comparator README 的前提是:**挑戰檔與它的匯入要由你控制或可信**。
- **這次的信任缺口正好在這裡**:挑戰檔是 OpenAI 自己寫的。Sutherland 用一份乾淨的 Mathlib 重新編譯挑戰檔、確認證明用的 Mathlib 與乾淨版位元組相同,但「陳述是否說了論文宣稱的內容」他明確說不在檢查範圍內。影片「題目有沒有出對要靠人來看」([1:47](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=97s))說的就是這個。
- **一個具體的「題目怎麼出」例子**:Mathlib 的 `NumberField.dedekindZeta` 只是 Dirichlet 級數,在 Re s ≤ 1 的地方取「垃圾值 0」。如果直接寫「dedekindZeta 的零點實部都是 1/2」,那句話要嘛空洞、要嘛錯。所以 OpenAI 的挑戰檔改成「對所有在 s≠1 處全純、且在 Re s > 1 與級數相等的函數 Z」量化;Alpöge 的陳述檔則寫成「存在一個整函數 Z,在 Re s > 1 等於 (s−1)·ζ_K(s)」。**兩家把同一個猜想翻成 Lean 的寫法不同**,這正是需要數學家逐字審陳述的原因。
- **多內核**:同一份匯出交給 Lean 預設內核、paranoid 內核、Rust 寫的 nanoda、con-leche、con-ron 分別檢查。OpenAI 的設定檔把 nanoda 關掉(`"enable_nanoda": false`),Sutherland 照樣跑了,也通過。
- 這套流程的前因(Lean 內核本身也出過漏洞、MIT 第一份檢查頁的限制)見 [[riemann-hypothesis-alpoge-claude-lean-proof-agent-alchemist-why-qq|Alpöge 那篇]]第五節。

> 我的讀法:Mia 下的標題「OpenAI 的證明 Claude 來驗」好記,但要知道 Claude Code 在這裡是**操作員**,真正的裁判是 Lean 內核與比對工具;而最終仍沒被驗的,是陳述本身是否等於數學上的猜想。

## 2. Astra 聽鍵盤聲:聲學側通道攻擊

### 2.1 影片說了什麼(未能核實)

網友用手機拍自己打字,鏡頭只拍到臉、鍵盤沒入鏡、手只露一點([2:09](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=119s))。先用隨機詞產生器出一串詞,最後打「我的密碼是 Something1234」([2:22](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=132s))。GPT-6.3 Astra 開持久模式想了 12 分鐘,整段還原([2:29](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=139s))。它說主要靠聲音:先找出反覆出現、又和拇指動作對得上的聲音,判定是空白鍵,再逐詞拼出([2:35](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=145s));密碼那段它自己打了碼([2:48](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=158s))。來源 Reddit 貼文讀不到,以上全是影片轉述。Astra 的原生音訊與持久模式規格見 [[gpt-6-3-astra-release-native-audio-video-gary-why-qq-mia]]。

### 2.2 這類攻擊的研究脈絡(已讀一手)

| 研究 | 做法 | 結果 |
|---|---|---|
| Asonov & Agrawal,IEEE S&P 2004(〈Keyboard Acoustic Emanations〉) | 神經網路辨識按鍵聲,需要有標註的訓練錄音 | 開創性工作(我只讀到 Wikipedia 摘要,數字未讀原文) |
| Zhuang、Zhou、Tygar,ACM CCS 2005(〈Keyboard Acoustic Emanations Revisited〉) | **不需要標註**:10 分鐘英文打字錄音,用倒頻譜特徵、HMM、語言統計約束反推文字,再迭代自我訓練 | 還原最多 96% 字元;純字母 5 字元隨機密碼 90% 在 20 次內猜中,10 字元密碼 80% 在 75 次內猜中 |
| Harrison、Toreini、Mehrnezhad,EuroS&PW 2023(arXiv 2308.01074) | MacBook Pro 16 吋(2021)36 個鍵各按 25 次;iPhone 13 mini 放在 17 公分外錄音,轉梅爾頻譜圖用 CoAtNet 分類 | 手機錄音 95%、Zoom 錄音 93%(不用語言模型) |

影片描述的手法(先找空白鍵、再靠詞彙拼)和 2005 年 Berkeley 的思路是同一類:**用語言本身的統計規律當作免費標註**。差別在於,傳統研究要先針對鍵盤做訓練或至少要較長錄音,影片宣稱的是通用模型「零樣本」做到,外加畫面裡的手部動作。這一點正是需要核實、但目前讀不到原帖的部分。

### 2.3 防禦(Harrison 等人整理的緩解方式)

- **改變打字方式**:引用的研究中,盲打讓辨識率由 64% 降到 40%。
- **用含大小寫的隨機密碼**:語言模型攻擊對「含完整單字」的密碼特別有效;文獻中還沒有人成功辨識 Shift 鍵的「放開」聲。
- **在通話音訊中混入假按鍵聲**:比白噪音有效,因為白噪音容易被濾掉;但只應在偵測到按鍵時啟用。
- **兩步驟驗證**:即使密碼被聽走,還差第二因子。
- 影片給的建議是「開會要輸密碼,先靜音」([2:51](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=161s))。這是最便宜的一招。

## 3. 其他新聞

### 3.1 Gemini 也要上持久模式([2:57](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=167s))

David Marcus(PayPal 前總裁)12/13 發文:「Astra 6.3 in persistent mode is insanely great. Just wow.」Logan Kilpatrick 回覆:「we will have this with Neon soon」。Whisper 寫的「Gemini for Neon」應是 Gemini 4 Neon(推定)。影片另說 TestingCatalog 爆料 Google 打算把它放進 Antigravity([3:23](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=193s)),這則原文沒找到(未能核實)。

### 3.2 Tibo 送 500 張 Pro 100 月卡([3:35](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=205s))

原文:「If you have FOMO and feel that you are on the wrong subscription, then DM me and will gift you a free month of Pro 100 to try out GPT-6.3 Astra. I have 500 codes to hand out.」我讀到時約 2.4 萬讚、324 萬次瀏覽。Pro 100 是 2026-04-09 推出的每月 100 美元方案,Codex 用量是 Plus 的 5 倍(200 美元方案是 20 倍)。「Astra 上線時把付費額度調成三倍」([4:02](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=232s))已在 Astra 那篇核實。

### 3.3 Claude 聊天與程式碼合一([4:14](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=244s))

TestingCatalog 12/12 原文:Anthropic 加了隱藏開關,可在「unified」體驗與舊版之間切換;OpenAI 最近也往同方向走,很多人擔心共用額度;「However, Claude already works this way: Claude and Claude Code activity counts against the same usage limits」;Google 則把聊天與任務分開推給所有使用者。影片內容全部對得上。這是第三方爆料,Anthropic 沒有宣布。

### 3.4 MacAmp:Claude Code 復刻 Winamp([4:56](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=286s))

我 clone 了倉庫(讀完已刪除):142 個 Swift 檔、約 3.8 萬行,SwiftUI + AppKit,MIT 授權,支援 macOS 14 以上,最新版 0.17。README:「Winamp 2.95 for the Mac: the classic skinned player, pixel for pixel」,經典 `.wsz` 皮膚可直接讀,About 視窗有那隻羊駝(llama)。

影片說作者把原版對話框截圖與安裝包裡的檔案放進專案、在給 AI 的說明裡寫明要一模一樣([5:18](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=308s))。倉庫的 `AGENTS.md` 對得上:「look, menus, Preferences, dialogs and hotkeys follow Winamp 2.95 (screenshots in `docs/UI-screens/`)」「no anachronisms」,`docs/` 內有 `winamp295-extracted` 但不進版控;另外它把皮膚與行為細節對照 Webamp。值得記的是這份 `AGENTS.md` 開頭還有一段「lazy senior dev」規則(最小完整改動、能刪就不加)。**「Claude 老想幫他改進 Winamp」「顏色差一點 Claude 看不出來」不在倉庫裡**,出處未找到(未能核實);倉庫內也沒有提到 Claude 的字樣(只有 `.gitignore`)。

### 3.5 No Slop UI([5:45](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=335s))

Leo Stehlik 做的前端設計 skill,給 Claude Code 與 Codex 用,MIT 授權。安裝:`npx skills@1.10.1 add https://github.com/LeoStehlik/no-slop-ui --skill no-slop-ui`。網站開頭就是他一再重複的三句話:「Put the owner next to the release. Keep the filters. Show me the phone version.」另有「失敗的請求和空清單要給不同訊息」。發布清單的前後對比:1280×800 下改前只看得到 3 張完整卡片,要找的那筆排第 5;改後換成表格,8 筆全在一屏,封鎖中的「Audit log export」與負責人 Maya Chen 同列。HN 的 Show HN 貼文我查時 197 分、131 則留言;作者在留言裡說「Quintessentially, I've outsourced my nagging」,也坦承網站文案本身是叫 agent 寫的、被留言者嫌「有 AI 味」。這一類「把設計修正寫成 skill」的做法,可對照 [[impeccable-frontend-design-skill-ai-slop|Impeccable]]。

### 3.6 CD Projekt:內容全是人做的([6:42](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=392s))

財務長 Piotr Nielubowicz 接受路透社專訪(PC Gamer 12/12、GamesIndustry.biz 12/9 轉述):公司在開發內部 AI 工具提升效率,但「everything the player sees and experiences, that is, the storyline, graphics, animations and music, is created by people for people」;總員工由約 1,500 人增加到 2027 年底 1,800 人以上(增幅超過 20%),支撐 Witcher 4、Cyberpunk 2、Hadar、Sirius 等專案;「we certainly do not want to become an acquisition target ourselves. We believe we have everything we need to conquer the world, and we want to conquer it on our own.」影片全部對得上。補充:路透社原文網址的代稱寫「developer workforce over 1,300」,可能是開發人員子集的數字,我讀不到路透社原文。

### 3.7 靠 Claude 申訴房產稅([7:17](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=427s))

影片:房子住了 5 年、房價沒怎麼漲,縣政府年年調高估值;有公司寫信要代辦申訴,成功後抽省下金額的 35%([7:32](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=442s));他改把自家資料與附近今年成交房屋貼給 Claude,Claude 挑出最像的幾套比較、算出有數據支撐的估價,帶他走完縣府流程([7:42](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=452s));幾個月後估值降約 10 萬美元,年省 1,400 美元([7:59](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=469s))。Reddit 原帖讀不到,州縣不明(未能核實)。

**延伸:美國房產稅申訴怎麼運作。** 規則依州縣而異,以下用德州主計長的官方說明當例子:

- **時限**:多數情況是 5 月 15 日,或估值通知寄出後 30 天,取較晚者。錯過就要等明年。
- **理由**:市場價值高估,或「不公平估價」(同類房屋被估得比你低)。
- **證據**:可比較房屋的照片與成交價等,「舉證責任在你」;官方頁寫「你不能只到場說估價單位錯了」。
- **流程**:可先申請與估價單位非正式會談,談不攏再到估價審查委員會(ARB)聽證,可親自、電話視訊或宣誓書出席;不服可走具約束力仲裁或在收到書面決定 60 天內向地方法院起訴。ARB 的決定只對該稅年有效,所以估值每年都可能再被調高。

**數字檢查**:年省 1,400 ÷ 估值降 100,000 ≈ 1.4% 的有效稅率,落在美國常見範圍內,影片的兩個數字彼此一致。代辦公司抽 35%,第一年就是約 490 美元;若那家公司的合約也抽後續年份,差距更大(影片沒說)。

## 應用案例

### 案例一:讀到「AI 證明了某猜想」時的五步查核(用本集當範本)

1. **找一手倉庫,看是誰宣稱**:OpenAI 這次是 `openai/math/history.md`;Alpöge 是 X 貼文加 `alpo.ge`。
2. **看公開了什麼**:有證明(OpenAI)還是只有陳述(Alpöge 12/7)。只有陳述就無從驗證。
3. **看誰驗、驗了什麼**:找 Sutherland 這類檢查頁,讀「Current state」與「What fails」。這次 ERH 全過,abc 有一組沒過。
4. **讀挑戰檔**:陳述是誰寫的?有沒有像 `dedekindZeta` 垃圾值這種要特別處理的定義?
5. **查優先權與重疊**:OpenAI 的 N.B. 與 README「credit 交給數學界」都是線索,不要只看影片的一句「不爭先後」。

### 案例二:視訊會議時輸密碼的習慣

- 輸密碼前先按靜音(最便宜、立即有效)。
- 用密碼管理器自動填入,根本不在鍵盤上打出密碼;或用 passkey。
- 一定要手打時,用大小寫混合的隨機字串,不要用「單字+數字」。Zhuang 等人的研究顯示語言統計是攻擊者的主要武器,「Something1234」正好是最容易猜的型態。
- 重要帳號開兩步驟驗證,讓單靠聲音竊聽拿不到完整登入。

### 案例三:自己用 AI 準備房產稅申訴(以德州流程為例)

1. 收到估值通知當天,在行事曆標出申訴截止日(5/15 或通知後 30 天)。
2. 從郡估價單位網站下載自家物件資料(面積、屋齡、房間數),再找半徑約 1 公里內、今年成交、條件相近的 5–10 筆房屋。
3. 把資料貼給 Claude,要求:「挑出最相近的 3–5 筆,逐項說明面積、屋齡、車位的調整方式,算出調整後的每平方英尺價格與估價區間,並列出估價單位可能的反駁。」
4. **自己逐筆核對成交價與面積**,AI 算錯或抄錯就會在聽證被當場推翻。
5. 先申請非正式會談;不成再上 ARB,帶列印的比較表與照片。
6. 對照代辦公司的抽成(本例 35%)與自己花的時間,再決定要不要委外。

### 案例四:把重複的 UI 修正寫成 agent 規則(No Slop UI / MacAmp 的共同做法)

- 同一句修正對 agent 說到第三次,就寫進 `AGENTS.md` 或 skill。
- 要「照原樣復刻」時,像 MacAmp 一樣放參考截圖與原始素材,並在規則裡明寫「不要時代錯置、不要自行改良」。
- 寫具體的可檢查條件(「負責人放在發布旁邊」「保留篩選」「附手機版截圖」),不要寫「做得好看一點」。

## 附錄:查證紀錄

| 主張 | 影片時間 | 一手來源 | 結果 |
|---|---|---|---|
| 上個月 Anthropic 數學家靠 Claude 先證出黎曼猜想,Lean 官方驗過 | [0:02](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=0s) | Alpöge 短文、Lean FRO 聲明(見 Alpöge 那篇) | ✅已核實 |
| 黎曼猜想懸賞 100 萬美元、160 多年未解 | [0:22](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=12s) | Clay 千禧年問題;1859 年提出 | ✅已核實 |
| OpenAI 在 GitHub 一口氣放出 12 篇 | [0:26](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=16s) | `history.md`:「a total of twelve new manuscripts」 | ✅已核實 |
| 其中一篇是擴展黎曼猜想,一整組函數零點全在線上,最簡單的就是 RH | [0:30](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=20s) | `history.md`、家族 384:每個數域的 Dedekind zeta;有理數情形即 RH | ✅已核實 |
| 同批還有 abc 猜想 | [0:41](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=31s) | 家族 383〈The abc conjecture〉 | ✅已核實 |
| e+π 能不能寫成分數,OpenAI 說不能 | [0:43](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=33s) | 家族 382〈Schanuel's conjecture〉:e、π 代數獨立 ⇒ e+π 超越 | ✅已核實(是 OpenAI 的宣稱,人類審稿未完成) |
| MIT 數學家 Andrew Sutherland 用 Claude Code 驗 | [1:15](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=65s) | MIT ERH 檢查頁:「checks run with Claude Code」 | ✅已核實 |
| 驗的是擴展黎曼猜想那篇、Lean 寫的 | [1:21](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=71s) | 同上 | ✅已核實 |
| 證明將近 20 萬行 | [1:30](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=80s) | 1,081 模組、199,784 行 | ✅已核實 |
| 192 核伺服器、斷網從頭跑 | [1:33](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=83s) | 192 核 AWS(AMD EPYC 9R45);會執行證明程式碼的步驟都在無網路沙盒 | ✅已核實 |
| 連同 abc 那份 2,008 個模組全部通過 | [1:36](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=86s) | ERH 頁:逐模組重播 2,008/2,008 通過;但 abc 頁「4 組題目 3 組全過」,`MinimalFourTermException` 被 `lake comparator` 拒 | ⚠️需修正(模組重播全過屬實,abc 題目層級未全過) |
| 電腦只保證答案對得上題目,題目是 OpenAI 自己出的 | [1:40](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=90s) | 檢查頁:「whether they say what the papers claim is a separate question」 | ✅已核實 |
| Alpöge 靠 Claude 拿下 abc 猜想 | [1:50](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=100s) | Alpöge 12/7 X 貼文(fxtwitter 讀原文)與 41 個陳述檔 | ⚠️需修正(是宣布,只公開陳述、未公開證明;且是與匿名同事合作) |
| OpenAI 論文也提了,說不爭先後 | [1:55](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=105s) | `history.md` N.B. 點名 Alpöge;README「defer to the math community completely on matters of credit, precedence」 | ✅已核實 |
| Astra 從打字影片還原文字、持久模式 12 分鐘、主要靠聲音、先認空白鍵 | [2:09](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=119s)–[2:46](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=156s) | Reddit r/OpenAI 1yj4jm9,抓取被擋 | ❓未能核實 |
| David Marcus 誇 Astra 6.3 持久模式 | [3:00](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=170s) | Marcus 12/13 原文「insanely great. Just wow.」 | ✅已核實 |
| Logan Kilpatrick 回「Neon 很快也會有」 | [3:06](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=176s) | 原文「we will have this with Neon soon」 | ✅已核實 |
| TestingCatalog:Google 打算放進 Antigravity | [3:23](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=193s) | 說明欄沒附這則;讀到的 TestingCatalog 貼文沒提 | ❓未能核實 |
| Tibo 有 500 個兌換碼,各送一個月 Pro 100 | [3:39](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=209s) | Tibo 12/13 原文 | ✅已核實 |
| Pro 100 是每月 100 美元那檔 | [3:51](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=221s) | MacRumors 2026-04-09 內文 | ✅已核實 |
| Astra 上線時付費額度調成三倍 | [4:02](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=232s) | OpenAI 發布文(見 Astra 那篇) | ✅已核實 |
| Claude 網頁版藏「合併聊天和代碼」開關、可切回舊版、官方未宣布 | [4:16](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=246s) | TestingCatalog 12/12 原文 | ✅已核實(第三方爆料) |
| Claude 聊天與 Claude Code 本來就共用額度;Google 反向拆分 | [4:40](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=270s) | 同上原文 | ✅已核實 |
| MacAmp 開源免費、窗口選單同 Winamp 2.95、老皮膚可用、羊駝 | [5:07](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=297s) | 倉庫 README、MIT 授權 | ✅已核實 |
| 用 Claude Code 做的;Claude 老想改進 Winamp | [4:59](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=289s)、[5:18](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=308s) | 倉庫無此說法;HN 貼文由他人張貼、無作者說明 | ❓未能核實 |
| 把原版截圖與安裝包檔案放進專案、說明裡寫明照原樣 | [5:22](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=312s) | `AGENTS.md`:`docs/UI-screens/`、`winamp295-extracted`、「no anachronisms」 | ✅已核實 |
| No Slop UI 作者 Leo Stehlik、給 Claude Code 與 Codex 的 skill | [5:52](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=342s) | 網站、HN Show HN | ✅已核實 |
| 負責人放發布旁、篩選別刪、給我看手機版 | [6:04](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=354s) | 網站原句 | ✅已核實 |
| 改前一屏 3 條、要找的排第五;改後表格一屏 8 條 | [6:16](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=366s) | 網站前後對比(1280×800) | ✅已核實 |
| 「把嘮叨外包出去」 | [6:26](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=376s) | 網站標題與 HN 留言「I've outsourced my nagging」 | ✅已核實 |
| CDPR 財務長接受路透社採訪,在做 AI 開發工具 | [6:46](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=396s) | PC Gamer、GamesIndustry.biz 內文(路透社原文未讀) | ✅已核實 |
| 劇情、畫面、動畫、音樂全是人做給人的 | [6:55](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=405s) | 同上,引文一致 | ✅已核實 |
| 員工 1,500 人左右加到 2027 年底 1,800 多人 | [7:01](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=411s) | 同上 | ✅已核實 |
| 不想被收購、「我們有征服世界需要的一切」 | [7:07](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=417s) | 同上,引文一致 | ✅已核實 |
| 網友靠 Claude 申訴少交 1,400 美元房產稅、估值降近 10 萬、代辦抽 35% | [7:19](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=429s)–[7:59](https://www.youtube.com/watch?v=i0gUlZosWJ0&t=469s) | Reddit r/ClaudeAI 1yjg2qa,抓取被擋;兩個數字的隱含稅率約 1.4%,內部一致 | ❓未能核實 |

### 字幕還原

| Whisper 寫法 | 還原 | 依據 |
|---|---|---|
| Lin官方 | Lean 官方(Lean FRO) | Alpöge 那篇 |
| 一家派 | e+π | Schanuel 手稿摘要、片尾「e+π 是不是分數」 |
| 以前没人挣出来 | 以前沒人證出來 | 上下文 |
| 每一部、错一部 | 每一步、錯一步 | 上下文 |
| Alperge | Alpöge | `history.md` |
| Claud、Cloud、Cloth、Cloth Code | Claude、Claude Code | 上下文 |
| 她(指 Astra) | 它 | 上下文 |
| 密码那一段自己打了嘛 | 打了碼 | 上下文 |
| 先把麦克风(句子截斷) | 先把麥克風靜音 | 說明欄「先静音」 |
| Gemini for Neon | Gemini 4 Neon(推定;Logan 原文只寫 Neon) | Logan 貼文 |
| Anti-Gravity | Antigravity | Google 產品名 |
| Teebo | Tibo(Thibault Sottiaux) | X 帳號 thsottiaux |
| 帮你制FOMO、可马只有500个 | 幫你治 FOMO、可碼只有 500 個 | 上下文 |
| 定错了 | 訂錯了 | 上下文 |
| Macamp | MacAmp | 倉庫名 |
| 拿原版逐像素的笔 | 拿原版逐像素地比 | 上下文(推定) |
| Leo Stelic | Leo Stehlik | 網站、GitHub |
| 一瓶 | 一屏 | 上下文 |
| 做界面前线照着来 | 做界面前先照著來 | 上下文 |
| 把唠到外包出去 | 把嘮叨外包出去 | 「outsourced my nagging」 |
| CD Project | CD Projekt | 公司名 |
| 马上AI日报 | 码上 AI 日报 | 頻道名 |

## 相關筆記

- [[riemann-hypothesis-alpoge-claude-lean-proof-agent-alchemist-why-qq]] — Alpöge 與 Claude 11 月的 RH 證明、Lean 驗證的限制,本篇第 1 節的前情
- [[gpt-6-3-astra-release-native-audio-video-gary-why-qq-mia]] — GPT-6.3 Astra 的原生音訊、持久模式與額度,本篇第 2 節與 3.1、3.2 的背景
- [[openai-integer-multiplication-below-n-log-n-karatsuba-fft-mia]] — 同一個 openai/math 倉庫的整數乘法結果,張量幾何這條方法線的前身
- [[claude-fable-5-2-1000-agents-os-fermat-harness-why-qq]] — 用 Lean 當驗收器的另一個例子(費馬大定理形式化)
- [[impeccable-frontend-design-skill-ai-slop]] — 另一個「去 AI 味」前端 skill,對照 No Slop UI
- [[mia-ai-daily-2026-12-09-claude-cryptanalysis-ban-dwarf-planet-knuth-nemesiis]] — 同頻道前一期日報
- [[ai-morning-news-weekly-2026-12-14-to-12-18-mia]] — 同頻道下一週的日報週報

## 來源

- Mia 码上 AI 影片:https://www.youtube.com/watch?v=i0gUlZosWJ0 (無字幕;逐字稿以 CPU 版 faster-whisper `large-v3-turbo` 轉錄,非官方字幕;未看畫面)
- OpenAI `openai/math` 更新紀錄:https://github.com/openai/math/blob/main/history.md ;README:https://github.com/openai/math/blob/main/README.md ;手稿清單:https://github.com/openai/math/blob/main/CONTENTS.md ;ERH 形式化範圍:https://github.com/openai/math/blob/main/lean/docs/384.md (倉庫 20,008 star,我查時)
- MIT Andrew Sutherland,ERH 檢查頁:https://math.mit.edu/~drew/erh/ ;abc 檢查頁:https://math.mit.edu/~drew/abc/ ;檢查頁總表:https://math.mit.edu/~drew/
- Levent Alpöge 12/7 X 貼文(經 api.fxtwitter.com 讀原文):https://x.com/__alpoge__/status/2130080183470411888 ;陳述檔:https://alpo.ge/statements_only.tar.gz
- Lean FRO Comparator README:https://github.com/leanprover/comparator
- Wikipedia〈Schanuel's conjecture〉(推論整理):https://en.wikipedia.org/wiki/Schanuel%27s_conjecture
- Zhuang、Zhou、Tygar〈Keyboard Acoustic Emanations Revisited〉(ACM CCS 2005,PDF):https://people.eecs.berkeley.edu/~tygar/papers/Keyboard_Acoustic_Emanations_Revisited/ccs.pdf
- Harrison、Toreini、Mehrnezhad〈A Practical Deep Learning-Based Acoustic Side Channel Attack on Keyboards〉:https://arxiv.org/abs/2308.01074
- Wikipedia〈Acoustic cryptanalysis〉(Asonov & Agrawal 2004 摘要):https://en.wikipedia.org/wiki/Acoustic_cryptanalysis
- David Marcus 貼文:https://x.com/davidmarcus/status/2131957206950236635 ;Logan Kilpatrick 回覆:https://x.com/OfficialLoganK/status/2131969954228633668
- Tibo 貼文:https://x.com/thsottiaux/status/2131982894872789205 ;MacRumors〈OpenAI Adds New $100/Month ChatGPT Subscription Tier〉:https://www.macrumors.com/2026/04/09/openai-pro-subscription-tiers/
- TestingCatalog 貼文:https://x.com/testingcatalog/status/2131898784644772256
- MacAmp:https://github.com/alexrel/macamp (216 star,MIT)
- No Slop UI:https://no-slop-ui.dev/ ;GitHub:https://github.com/LeoStehlik/no-slop-ui ;Show HN:https://news.ycombinator.com/item?id=50865101
- PC Gamer(2026-12-12):https://www.pcgamer.com/games/the-witcher/cd-projekt-says-everything-you-experience-in-its-games-will-continue-to-be-created-by-people-though-it-is-working-on-ai-tools-for-development ;GamesIndustry.biz(2026-12-09):https://www.gamesindustry.biz/cdpr-developing-internal-ai-tools-for-efficiency-everything-the-player-sees-and-experiences-is-created-by-people-for-people
- 德州主計長〈Property Tax Protests and Appeals〉:https://comptroller.texas.gov/taxes/property-tax/protests/
- 未讀(抓取被擋):Reddit r/OpenAI 1yj4jm9(Astra 聽鍵盤)https://www.reddit.com/r/OpenAI/comments/1yj4jm9/ 、Reddit r/ClaudeAI 1yjg2qa(房產稅)https://www.reddit.com/r/ClaudeAI/comments/1yjg2qa/ 、路透社 CDPR 專訪原文
