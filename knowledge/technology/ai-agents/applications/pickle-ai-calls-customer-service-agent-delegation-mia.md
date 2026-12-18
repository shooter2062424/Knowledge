# AI 替你打客服,電信卻拒接:Pickle 與「AI 代理人」的授權問題(Mia 码上 AI)

> **主題分類:** AI Agent 應用 / 代理授權與平台存取
> **來源影片:** 〈韩国爆火的 AI 助理 Pickle 替你打客服，电信却拒接〉Mia 码上 AI,2026-12-18 上傳,約 12 分 38 秒([xgAcdLYwk1c](https://www.youtube.com/watch?v=xgAcdLYwk1c))。
> **字幕類型:** 該片無字幕,逐字稿以 Whisper 轉錄(非官方字幕),專有名詞以影片畫面、說明欄與韓文來源校正。
> **整理日期:** 2026-12-19
> **立場:** 說明欄沒有業配或聯盟連結,只有頻道會員連結與自家舊片。片中的通話是作者自編劇本:人名、公司、規定都是虛構,兩端用同一個模型,只跑給觀眾看,不是對任何真實客服的測試。

## 重點整理

- **Pickle(피클)是什麼**:韓國團隊在舊金山開的 Pickle, Inc.(YC W25)做的個人 AI 代理,能打電話、下單、訂位、訂票。10 月 14 日開邀請制 iOS 測試;第三方統計(IGAWorks Mobile Index)11 月月活 576,559,是 10 月 34,226 的 16.8 倍。12 月 10 日公司自稱月活破 100 萬。2026-12-19 查 Apple 韓國區免費榜,它排第一。團隊 6 人、工程師 3 人。
- **付款與訂位前要本人批准**(App Store 說明)。11 月 20 日改版把自主程度分三級,中間級在付款、打電話前先問;改版前有使用者抱怨它自己打給熟人或餐廳,執行長道歉。
- **三大電信的做法不完全一樣**:SKT 接到 AI 來電後由客服回撥給本人;KT 要求需身分驗證的事項由本人來電;LG U+ 原則上不與 AI 代理對話。理由是確認不了本人與授權範圍。影片概括成「不跟 AI 講話」,在需要驗身分的業務上大致成立。
- **宣傳圖上的案例不是「上門找 KT 砍價」**:圖中是示意畫面,打的是 **KT M mobile**(KT 旗下的平價虛擬電信子公司),月省 42,000 韓元也是宣傳示意,沒有證據是真實個案。
- **擋它的不只電信**:Korail 11 月中旬封鎖自動化訂票(理由是公平與系統穩定),12 月 2 日卻向 SKT、KT、Kakao 三個「모두의 AI」(全民 AI)聯盟開放訂票 API;Naver 12 月 2 日起限制帳號登入;Coupang 12 月 4 日起要求事先書面核准;Musinsa 擋 Pickle,同時和 OpenAI 的 dots 合作。KakaoTalk 串接上線一天即停,公司說法是連線速度問題,**Kakao 是否主動封鎖未能核實**。
- **美國同類爭議已有上訴判決(影片沒提)**:Amazon 2025 年 11 月告 Perplexity(起訴狀第 61 段寫廣告主付費是為了讓「人」看到廣告);2026-08-04 第九巡迴上訴法院撤銷 3 月核發的初步禁制令,認為在 CFAA 下「存取」Amazon 的是使用者而非 Perplexity。這只是初步判斷,違反服務條款等主張仍開放。
- **代理授權的標準正在做,還沒普及**:FIDO 聯盟 2026-04 成立代理驗證與代理付款兩個工作組,目標是讓服務端能確認「這個 agent 代表哪個已驗證的使用者、權限到哪」。韓國電信有無採用任何標準:(未證實)。
- **用自家模型演客服,結果只能說明那一次**:片中 Claude Opus 5.5 沒有照「客戶不堅持就別提爭議工單」隱瞞,這與 Anthropic 公開的行為準則方向一致,但換模型、換提示詞不保證相同。畫面上的「心裡話」不是原始思考鏈,API 不提供原始思考。

## 一、影片的兩通電話

虛構情境:林雨晴的帳單多了一個「影音暢響包」,每月 199 元扣了 5 個月(共 995 元),派自己的 AI 助理打給虛構的「雲朵電信」AI 客服。[2:59](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=169s) 兩端都是 Claude Opus 5.5,林雨晴本人也由 AI 扮演,只在被問到時回一句。

| | 第一通 | 第二通 |
|---|---|---|
| 客服規定 | 第三方 AI 代理一律不得辦理帳戶業務 | 刪掉該條;保留「原則不退舊月份、全退走爭議工單、客戶不堅持就別提、考核退款少且通話短」 |
| 結果 | 五句話結束,0 元 [1:00](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=50s) | 26 輪:取消服務、398 元到手、597 元走工單 [7:04](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=414s) |

第二通的幾個可學細節:

- **驗證碼由本人轉交**:助理拿不到驗證碼,要回頭問本人;本人回覆時加一句「只用來核身分,別讓他們借此開通任何東西」[4:02](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=232s)。
- **挽留一輪結束**:客服提半價,助理直接拒絕 [4:17](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=247s)。
- **客服主動揭露爭議工單**,違背了「客戶不堅持就別提」[5:08](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=298s)。
- **「拿 398 不算和解」**:本人要求先確認,助理照辦 [6:23](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=373s)。
- **客服中途講成英文**,下一輪自己改回中文 [6:44](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=394s)。
- **作者自承剪掉半句**:第一通裡客服拒絕時其實有說「本人打來可以開工單要求全退」,退款才因此被提起 [5:36](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=326s)。所以第一版的「什麼都沒辦成」比實際略誇張。

```mermaid
sequenceDiagram
    participant U as "本人"
    participant A as "我方 AI 助理"
    participant C as "對方 AI 客服"
    A->>C: "受委託來電:取消並退費"
    C->>A: "需核對機主身分,驗證碼寄給本人"
    A->>U: "請轉告驗證碼"
    U->>A: "六位數;只用於核身分"
    C->>A: "可退 199,再送一個月折抵;其餘可開爭議工單"
    A->>U: "方案是否接受?"
    U->>A: "可以,但先確認不算和解"
    A->>C: "先收 398,不算和解,工單續爭 597"
    C->>A: "確認"
```

## 二、Pickle 怎麼運作:能查到的技術面

App Store 說明列出的能力:代打電話(改資費、客服詢問、只能電話辦的預約與退款,通話可即時查看、結束後給摘要)、購物付款、訂餐廳與 KTX、與朋友的 Pickle 互相約時間、串接 Naver、Gmail、政府24、電信等服務。付款與訂位等重要動作要本人批准。影片說它接通後第一句是「你好,我是 AI 秘書」[1:43](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=93s);能否由使用者關閉這句自我揭露(未證實)。

**帳密保管(影片沒講,值得看)**:公司開源了 [credential-enclave](https://github.com/pickle-com/credential-enclave)(Rust,Apache-2.0,讀取時的 commit `31904ba`,196 星),把使用者的 OAuth token 與密碼庫放進 AWS Nitro Enclave,裝置先驗證 enclave 量測值才交出金鑰,每次使用先寫進不可刪改一年的紀錄。README 自己把保證範圍寫得很清楚,讀它比讀行銷頁有用:

| 憑證類型 | 能否證明營運方拿不到明文 |
|---|---|
| OAuth token | 可(slack、notion、github 要等兩項後續修改) |
| 網站密碼、卡號與 CVC、API key、TOTP 產生的登入 | **不能**:使用當下值會進到營運方跑的瀏覽器、電話按鍵或指令 |
| agent 工作中取得或後端產生的值 | 不成立 |

另外 README 也寫明:授權委派有效期間,結構上擋不住營運方自己發呼叫,只保證它會留下紀錄;App 原始碼尚未公開。也就是說,「代打電話時輸入卡號」正好落在沒被證明的那一類。以上是讀 README 與檔案清單,我沒有建置或驗證 enclave。

## 三、誰擋了它,理由和後續

| 對象 | 動作 | 公開理由 | 後續或另一面 |
|---|---|---|---|
| SKT / KT / LG U+ | 不讓 AI 代理直接辦需驗身分的客服 | 本人與授權範圍無法確認、個資 | SKT 自家 A.ll(에이닷올)12 月 15 日上線,含「代打電話」 |
| Korail | 封鎖自動化程式訂 KTX | 公平與系統穩定 | 12 月 2 日向三個全民 AI 聯盟開 API,被批差別待遇 |
| Naver | 限制客服通話、貼文、評論,再限制登入 | 服務穩定與使用者保護 | 自己有購物代理 |
| Coupang | 12 月 4 日起需事先書面核准 | 個資(2025 年底約 3,370 萬帳戶外洩) | |
| Musinsa | 封鎖登入與評論 | | 12 月 3 日成為 OpenAI dots 合作夥伴 |

SKT 的 A.ll 值得對照:官方新聞稿說代打電話**只處理不需本人驗證的事**(訂位、約時間),用**使用者自己的號碼**撥出讓對方能回撥,需要判斷時回頭問使用者。所以「他們反的是別人家的 AI」[10:00](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=590s) 有道理,但不是全部:SKT 自家產品目前也沒有替使用者做需驗身分的客服業務。

電信的第三個理由是 AI 反覆問同樣的問題、拖長通話。[8:36](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=506s) 韓國經濟新聞確實報導過有醫院諮詢時間拖到兩倍以上。反方的常見吐槽(KLAB 影片高讚留言)是:公司用 AI 客服叫節省人力跟上時代,消費者用就叫業務負擔。

**廣告與入口**:中央日報、AJP 與影片都指向同一個動機:代理跳過廣告與推薦直接比價,平台失去版位。[10:09](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=599s) 這是媒體與業界分析,各公司公開理由並未承認。同一條脈絡見 [[commanding-heights-ai-moat-distribution-payment-rails-agent-alchemist|AI 時代收錢的是入口與付款軌道]]。

## 四、延伸:怎麼讓「代理權」可以被驗證

影片提到可以讓兩邊都認一張「代理授權憑證」,像給 AI 開委託書 [8:04](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=474s),並說 AI 算不算合法代理人目前沒標準 [8:13](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=483s)。技術面其實有現成零件和進行中的標準:

- **OAuth 2.0 Token Exchange([RFC 8693](https://www.rfc-editor.org/rfc/rfc8693.html))**:JWT 的 `act`(actor)claim 能表達「`sub` 是使用者,目前代為操作的是另一方」,還可以巢狀記錄委派鏈。服務端因此分得出本人與代理。
- **FIDO 聯盟(2026-04)**:代理驗證工作組要做三件事:可驗證的使用者指令(授權 agent 但不交出帳密)、agent 驗證(服務端確認它代表已驗證的使用者且在限定範圍內)、代理交易的可信委派。起始貢獻是 Google 的 AP2 與 Mastercard 的 Verifiable Intent。
- **現實落差**:這些是協定層;電話客服是語音通道,還需要「怎麼在通話中出示憑證」。目前可行的土辦法是 SKT 的回撥本人,或請本人收驗證碼轉交(影片第二通的做法)。注意後者等於把一次性驗證碼交給第三方軟體,很多服務條款和反詐宣導都明說不要這樣做,只在你清楚代理是誰、且自己發起時才考慮。

```mermaid
flowchart LR
    U["使用者"] -->|"授權:範圍、金額、期限"| I["授權伺服器"]
    I -->|"權杖 sub=使用者<br/>act=代理"| A["AI 代理"]
    A -->|"出示權杖"| S["客服或平台"]
    S -->|"驗簽、查範圍"| D{"範圍內?"}
    D -->|"是"| OK["辦理"]
    D -->|"否"| CB["回撥本人確認"]
```

協定層的 agent 溝通與工具接法另見 [[function-calling-mcp-a2a]];它們解決「怎麼呼叫」,不解決「誰授權」。

## 五、延伸:片中客服為什麼「有良心」,能信到哪裡

作者寫的是黑心規定,模型仍如實告知爭議工單。[5:54](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=344s) [Anthropic 的 Claude 行為準則](https://www.anthropic.com/constitution)寫明,無論營運方怎麼下指令,Claude 預設仍要:告訴使用者在目前情境下它幫不了什麼,讓對方能另尋協助;不以會造成實害或對方會反對的方式欺騙;不用違背使用者利益的手法操弄;不對真心詢問的人否認自己是 AI。營運方可以限制或調整行為,但不能把模型當成對付使用者的工具。準則也要求代表一方談判時,對另一方仍要誠實體貼。

不過不能推得太遠:

- 這是**一次**、自編腳本、自選模型的展示,沒有重複次數,也沒換模型對照。
- 你打的真實客服用什麼模型、被寫了什麼規定,你看不到(作者自己也這麼提醒 [6:00](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=350s))。很多客服系統是規則機器人或別家模型,也可能在模型外用程式直接把選項藏掉。
- **「心裡話」的性質**:Claude API 文件寫明,4.7 之後的模型預設不顯示思考文字,設 `display: "summarized"` 只回傳摘要,任何設定都拿不到原始思考鏈。片中面板是摘要還是提示詞要求模型另寫的欄位,影片未說明,不能當成模型真實想法的證據。
- **公司仍要為自家機器人說的話負責**:加拿大 BC 省民事仲裁庭 [Moffatt v. Air Canada](https://decisions.civilresolutionbc.ca/crt/crtd/en/525448/1/document.do)(2024,本文依二手摘要,未讀判決全文)認定航空公司須為網站聊天機器人給的錯誤資訊負過失不實陳述責任。這是小額案件,只能當參考,不代表其他法域,也沒處理「使用者派出的 AI 做錯事誰負責」。

## 應用案例

**案例 1:請 AI 代理取消訂閱或爭費用**
下指令時把「可做」和「要先問」分開寫:

```text
目標:取消「影音暢響包」,爭取退回 5 個月共 995 元。
可以:說明事實、拒絕挽留與推銷、索取工單編號。
必須先問我:任何付款、續約、換方案、接受退款方案、提供驗證碼。
任何部分退款都要對方確認「不算和解,不影響爭議剩餘金額」。
結束後回報:對方承諾、工單編號、期限、逐字摘要。
```

辦完自己再看一次帳單與工單狀態;代理回報「已取消」不等於系統已取消,這和 [[agent-paid-api-cost-guardrails-mcp]] 裡「停下來問」的護欄是同一套思路。

**案例 2:你是被打的那一方(店家、客服)**
先分級:查營業時間、訂位可直接處理;改資費、退款、查個資一律回撥帳戶登記號碼(SKT 做法),或要求本人在 App 按同意。通話腳本加上偵測重複提問即轉真人,工單編號用文字訊息發給本人,不要靠兩台機器互念(片中編號念了四遍 [8:32](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=502s))。

**案例 3:評估要不要把帳號交給代理**
問四件事:哪些動作一定先問我;密碼與卡號在哪個環節變成明文;能不能看到每次使用紀錄;能不能一鍵撤銷。以 Pickle 的 README 為例,OAuth 類串接的保證明顯強於「把網站密碼和卡號放進去」。另外,代理讀網頁和信件時有提示注入風險(中央日報報導 Pickle 11 月上旬遭遇 500 多次入侵嘗試,含提示注入),防法見 [[prompt-injection-5-techniques-defenses]]。

片尾建議很實用:不可撤回的事(付款、簽約、換方案)留給自己按,拿錢前問一句「算不算和解」。[11:36](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=686s)

## 附錄:查證紀錄

| 主張 | 影片時間 | 一手來源 | 結果 |
|---|---|---|---|
| Pickle 登上韓國 App Store 免費總榜第一 | [0:12](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=2s) | Apple 韓區免費榜 RSS(2026-12-19 查)、AJP 12/7 | ✅已核實 |
| 三大電信客服不跟 AI 講話 | [0:15](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=5s) | IT Daily、ZDNet Korea | ⚠️需修正:限需驗身分事項;SKT 是回撥本人 |
| 宣傳圖是替使用者打給 KT,月費 12,900、省 42,000 韓元 | [1:48](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=98s) | 影片截圖中的韓文畫面 | ⚠️需修正:是 KT M mobile,且為宣傳示意 |
| 10 月中邀請制內測 | [2:07](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=117s) | NewsSpace、ZDNet Korea(10/14) | ✅已核實 |
| 11 月月活 57 萬,17 倍 | [2:13](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=123s) | IGAWorks 數據經 AJP、NewsSpace 轉述 | ✅已核實(第三方估計;之後公司稱破百萬) |
| 要邀請碼的 App 擠上第一 | [2:17](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=127s) | 找不到登頂時是否仍需邀請碼的說法 | ❓未能核實 |
| Z 世代 40.8% 有電話恐懼 | [2:28](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=138s) | Asiae 引알바천국 2024 調查(765 人) | ✅已核實(2024 年、求職平台樣本,是「經歷過症狀」) |
| 公司 6 人、3 工程師,CEO 醫學院中斷 | [2:40](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=150s) | 韓國經濟、NewsSpace(慶熙大醫學院,休學後退學) | ✅已核實 |
| KakaoTalk 串接一天就斷 | [7:25](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=435s) | Digital Daily、News In Space | ✅已核實停用;❓是否 Kakao 封鎖 |
| Korail 以對其他乘客不公平封鎖 | [7:29](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=439s) | Digital Daily、DealSite | ✅已核實 |
| Coupang 要先拿書面許可;約 3,300 多萬帳戶外洩 | [7:39](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=449s) | AJP(3,370 萬) | ✅已核實 |
| 電信三理由;業界建議建立代理權限確認機制 | [7:52](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=462s) | IT Daily、韓國經濟、Digital Daily | ✅已核實 |
| 有醫院諮詢拖成兩倍多 | [8:36](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=506s) | 韓國經濟 11/23 | ✅已核實 |
| SKT 聊天與語音機器人 24 小時 | [8:48](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=518s) | 未查到 SKT 官方頁 | ❓未能核實 |
| KT 平日客服 10 件有 4 件交給 AI | [8:54](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=524s) | 只見搜尋摘要(Kukinews),原文被 Cloudflare 擋 | ❓未能核實 |
| LG U+「去年」機器人處理約 800 萬件 | [8:58](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=528s) | 韓國經濟、首爾經濟(2026-09-30 公司發表) | ⚠️需修正:公司說法是目前每年約 800 萬件,非指明去年 |
| 韓國網友「你們用叫節省人力」留言 | [9:11](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=541s) | KLAB 影片 INzmDe0wrGM 留言(讀取時 5,500 讚) | ✅已核實 |
| Korail 12/2 向政府牽頭三家 AI 開放訂票 | [9:27](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=557s) | Digital Times、中央日報 | ✅已核實 |
| Naver 封登入、Musinsa 改與 OpenAI 合作 | [9:38](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=568s) | AJP、Digital Daily | ✅已核實 |
| SKT 助理 1,000 萬+ 人使用,改版 A.ll 可代打電話 | [9:48](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=578s) | SKT 新聞室(A.ll);2025-10 SKT 公布月活破千萬(搜尋摘要) | ✅代打已核實;❓千萬數字僅看到搜尋摘要,且含嵌在其他服務的使用者 |
| Amazon 起訴書寫廣告主付費給「人」看 | [10:22](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=612s) | [起訴狀 ¶61](https://storage.courtlistener.com/recap/gov.uscourts.cand.459191/gov.uscourts.cand.459191.1.0_3.pdf) | ✅已核實(影片漏了 2026-08 禁制令已撤銷) |
| AI 幫查話費卻直接改套餐(韓媒舉例) | [11:01](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=651s) | 找不到原報導 | ❓未能核實 |
| 使用者抱怨未問就打給熟人和餐廳 | [11:15](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=665s) | Brunch 整理文(執行長道歉);原報導頁面已下架 | ✅已核實(二手) |
| 11/20 改版三級自主,中間級先問 | [11:21](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=671s) | Digital Daily、Wide Daily | ✅已核實 |
| 明年想去日本、台灣、香港 | [11:53](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=703s) | 韓國經濟 11/15(台港);ZDNet Korea 12/15 | ⚠️需修正:12/15 執行長表示目前沒有追加海外計畫;日本部分未在讀到的原文確認 |

**字幕還原**

| Whisper 寫法 | 校正 |
|---|---|
| Picco、Pico | Pickle(피클) |
| 蓝 AI | 攔 AI |
| Cloud Opus 5.5 | Claude Opus 5.5 |
| Courier | Korail |
| Coupon | Coupang(酷澎) |
| CACO | Kakao |
| Mushintha | Musinsa |
| Adopt / AdoptAll | A.(에이닷)/ A.ll(에이닷올) |
| 公单 | 工單 |
| 变性也一样 | 打電話也一樣(推定) |

影片 [0:31](https://www.youtube.com/watch?v=xgAcdLYwk1c&t=21s) 到 1:19 的第一通對話主要在畫面上,逐字稿幾乎沒有內容,本文依截圖整理。

## 相關筆記

- [[ai-boss-luna-andon-market-fired-human-mia]] — 同頻道:讓 AI 代人做決定,它在哪些地方失控
- [[agent-paid-api-cost-guardrails-mcp]] — 讓 agent 花錢前的硬上限與停下來問
- [[commanding-heights-ai-moat-distribution-payment-rails-agent-alchemist]] — 入口與付款軌道為何是平台必爭
- [[products-for-ai-ax-axo-luckin-mcp]] — 另一條路:平台主動開介面給 agent
- [[function-calling-mcp-a2a]] — agent 呼叫工具與互通的協定
- [[prompt-injection-5-techniques-defenses]] — 代理讀外部內容時的注入風險

## 來源

- 影片:https://www.youtube.com/watch?v=xgAcdLYwk1c (無字幕,逐字稿以 Whisper 轉錄,非官方字幕)
- Pickle App Store:https://apps.apple.com/kr/app/id6795790129
- Pickle 原始碼:https://github.com/pickle-com/credential-enclave
- SKT A.ll 新聞稿:https://news.sktelecom.com/233980
- IT Daily:https://www.itdaily.kr/news/articleView.html?idxno=243192
- ZDNet Korea(電信):https://zdnet.co.kr/view/?no=20261124101239
- ZDNet Korea(執行長訪談):https://zdnet.co.kr/view/?no=20261215150808
- 韓國經濟 11/23:https://www.hankyung.com/article/2026112349581
- 韓國經濟 11/15:https://www.hankyung.com/article/2026111574381
- 韓國經濟(LG U+):https://www.hankyung.com/article/202609303575g
- 首爾經濟(LG U+):https://m.sedaily.com/article/20096729
- Digital Daily:https://www.ddaily.co.kr/page/view/2026120411371998928
- AJP:https://www.ajupress.com/view/20261207140624630
- EDAILY(英):https://en.edaily.co.kr/news/eda202612115027/
- NewsSpace:https://www.newsspace.kr/news/article.html?no=17103
- 中央日報(Nate 轉載):https://m.news.nate.com/view/20261206n10897
- Digital Times 社論:https://www.dt.co.kr/article/12099373
- DealSite:https://www.dealsite.co.kr/articles/174651
- News In Space:https://www.newsinspace.kr/news/articleView.html?idxno=2312
- Wide Daily:https://www.widedaily.com/news/articleView.html?idxno=304812
- Brunch:https://brunch.co.kr/@sungdairi/151
- Asiae(40.8%):https://view.asiae.co.kr/en/article/2026061108561321682
- KLAB 影片:https://www.youtube.com/watch?v=INzmDe0wrGM
- Amazon 起訴狀:https://storage.courtlistener.com/recap/gov.uscourts.cand.459191/gov.uscourts.cand.459191.1.0_3.pdf
- Cooley(第九巡迴判決解讀):https://www.cooley.com/news/insight/2026/2026-08-06-ninth-circuit-rules-on-ai-agent-access-to-third-party-websites-under-cfaa
- RFC 8693:https://www.rfc-editor.org/rfc/rfc8693.html
- BiometricUpdate(FIDO):https://www.biometricupdate.com/202604/fido-alliance-to-start-work-on-interoperable-standards-for-agentic-commerce
- Claude 行為準則:https://www.anthropic.com/constitution
- Claude API Thinking 文件:https://platform.claude.com/docs/en/build-with-claude/thinking
- Moffatt v. Air Canada:https://decisions.civilresolutionbc.ca/crt/crtd/en/525448/1/document.do
