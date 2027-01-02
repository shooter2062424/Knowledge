# Meta Muse 新手教學:免費個人 Agent、Soul/Memory 檔案、Instagram 與 Threads 連接器,以及「很主動」的代價

**主題分類:** 科技 / AI Agent 應用 — 消費級個人 Agent 的註冊、介面、連接器與權限
**來源:** YouTube〈Meta Muse 新手教學,社群功能最強的 AI Agent〉(Gary Chen @garychenai,2026-11-24,約 18 分 31 秒;**依官方繁中字幕整理**)
**增補來源:** YouTube〈讓 Muse 讀帳單信,找出你忘記取消的訂閱〉(Agent 煉金術士,2026-12-10;見 §8,台灣上線後的設定、定價與官方說明核實)
**整理日期:** 2026-11-25(2026-12-11 增補 §8)

> ⚠️ **立場揭露:** 作者在說明欄推廣自己的 Skool 付費社群(「完整文章與提示詞模板」放在社群內),片尾也推廣自家「AI 實戰營」。**本文不轉述付費內容**。說明欄另附作者自己的 Muse 邀請碼,作者與被邀請者**雙方各得 token**,所以作者在推薦註冊上有利益。作者在 [11:59](https://www.youtube.com/watch?v=UrFrDJ-G6h8&t=709s) 自述「這支影片沒有贊助商」。
> ⚠️ **性質說明:** 這是個人實測示範(作者在台灣、用 VPN 註冊)。**定價與額度是會變的**,影片說的月費與官方報導不一致(以 §8 更正為準)。
> 📎 同一產品的產業面(為何爆紅、成本、誰會贏)見 [[personal-agent-muse-meta-google-race]];同類產品比較見 [[always-on-agent-grok-bot-lee-robinson]]。

---

## 重點整理

- Muse 是 Meta 的個人 Agent:每人一台含瀏覽器的雲端 Linux 電腦(muse.ai 官方說明),可長期記憶、會主動推事情給你;FB、IG、Threads 若在同一個 Accounts Center 會自動連上,而且只看得到使用者本人看得到的內容(Meta 新聞稿 2026-11-23)。
- 台灣已於 2026-12-10 上線(中央社、iThome 報導),不再需要 VPN;需滿 18 歲、iOS 18 以上,App Store 供應商為 Meta Platforms。影片一的 VPN 註冊流程已過時。
- 付費方案以 §8 為準:美國 Power 每月 20 美元、Maximum 每月 100 美元(Meta 說明中心)。影片一說的「每月 16 美金」是錯的;影片二說台灣 530 元與 2,700 元,但聯合報與 VOCO 報導是 650 元與 3,300 元,差異未查到解釋,下單前以 app 內升級頁為準(價格未證實)。
- 設定上先做兩件事:到「資料控制」關掉 AI 訓練開關(預設開啟,關掉後回溯適用);權限先選 Always ask,不要按 Always allow。
- Always allow 的範圍是「同一連接器的同一類動作」,比直覺大。財星報導(2026-10-19)的 Marketplace 事件中,使用者給了 always allow,Muse 在未確認下分享了住家地址,Meta 回應承認 agent 錯誤。
- 條款面:財務損失由使用者承擔、Meta 可監看並保留行為紀錄、刪除不等於忘記、免費方案可隨時取消;寄出的信收不回來。
- 實用做法:從低風險任務開始(IG 收藏轉 Google 地圖、整理帳單信找訂閱);用 @muse.ai 專屬信箱,主信箱只給讀取;對外發送一律設「詢問」並自己讀確認卡。
- 邀請碼:48 小時內兌換,雙方各得 10 億 token(媒體佐證,官方頁未找到);推廣 token 不過期但條款留有到期可能,且不可轉讓。@muse.ai 信箱在台灣是否已全面開放未證實(VOCO 稱仍未全面開放)。
- 作者(Gary Chen、Agent 煉金術士)皆在說明欄附自己的邀請碼,有推廣利益;Muse 的「主動」是雙面刃,對個人注意力的影響取決於用法。

## 1. 一句話

Muse 是 Meta 的個人 Agent:有自己的雲端電腦與瀏覽器、可長期記憶、會**主動推**事情給你,最特別的是可用 Meta Accounts Center 一鍵連到 Instagram、Threads、Facebook(作者說其他 Agent 沒有)。作者結論:寫程式交給 Claude Code / Codex,日常雜務交給 Grok Bot,**社群與生活交給 Muse**。

```mermaid
flowchart LR
    A["註冊<br/>VPN 連美國"] --> B["領額度<br/>48 小時內兌換邀請碼"]
    B --> C["介面:聊天室、動態、構想、目標、檔案、空間"]
    C --> D["連接器<br/>Gmail、日曆、IG、Threads、FB"]
    D --> E["權限設成「詢問」<br/>對外發送先確認"]
    E --> F["案例:IG 收藏轉 Google 地圖、補回留言、Threads 情報"]
```

## 2. 註冊與額度(影片 1:00–3:10)

| 項目 | 影片說法 | 時間 |
|---|---|---|
| 地區 | 影片拍攝時主要在美國、加拿大等少數地區(後查另有日本、新加坡);台灣要用「大牌」VPN 連美國(免費 VPN 註冊失敗)。**已過時:台灣 2026-12-10 上線,見 §8** | [0:53](https://www.youtube.com/watch?v=UrFrDJ-G6h8&t=43s)、[1:06](https://www.youtube.com/watch?v=UrFrDJ-G6h8&t=56s) |
| 註冊 | muse.ai → 手機或 Email → 生日 → 綁信用卡(作者稱不會扣款) | [1:13](https://www.youtube.com/watch?v=UrFrDJ-G6h8&t=63s) |
| 替代法 | 舊的 Gemini Spark 雲端電腦對話還在的話,可從那台雲端電腦的瀏覽器註冊(作者自稱小眾) | [1:22](https://www.youtube.com/watch?v=UrFrDJ-G6h8&t=72s) |
| 免費額度 | 每週一億 token | [2:07](https://www.youtube.com/watch?v=UrFrDJ-G6h8&t=117s) |
| 邀請碼 | 註冊後 **48 小時內**輸入,雙方各得 10 億 token,「永久有效」(§8 已有媒體佐證;條款留有到期可能) | [2:13](https://www.youtube.com/watch?v=UrFrDJ-G6h8&t=123s) |
| 付費版 | 影片說每月 16 美金(**有誤,美國實為 Power 20 美元、Maximum 100 美元,見 §6、§8**);每週 5 億 token;升級到 Muse Wonder;專屬 muse.ai 信箱;美國境內可代打電話給商家 | [2:41](https://www.youtube.com/watch?v=UrFrDJ-G6h8&t=151s) |

⚠️ 影片說免費版跑 Muse Spark 模型,付費才升級 Muse Wonder。

## 3. 介面七區(影片 3:10–8:16)

| 區塊 | 功能(依影片) | 值得注意 |
|---|---|---|
| 主聊天室 | 與同一個 Agent 一對一從頭聊;可開副聊天室分主題 | 不像 Claude Code 按專案/資料夾分,也不像 Grok Bot 開多個 bot |
| 動態消息 | 長得像 Threads/Facebook 動態,推你可能要的東西;每則可看「為什麼推這則」 | 例:發現使用者在整理台北餐廳,推新開幕餐廳;連上信箱後巡檢出 GitHub CI 失敗,做成卡片附「現在就開始」鈕 |
| 構想 | 把生活拆成人際、購物、生產力、健身、財務等維度,主動提出可交辦的事 | 新用戶會先看到「把其他 AI 的記憶搬過來」:給你一段 prompt 貼到 ChatGPT/Claude,再把結果貼回 Muse,寫入 Soul 與 Memory |
| 目標 | 長期目標(健康、人際、財務…)影響之後的動態與提醒 | 一次性任務在聊天室、長期追蹤在目標面板 |
| 檔案 | 文件、照片、影音;可建每日 Podcast;「系統檔案」放 Soul、Memory、AGENTS.md | 見 [7:24](https://www.youtube.com/watch?v=UrFrDJ-G6h8&t=434s):這些檔案**攤開可編輯**,作者認為比 Grok Bot 的黑盒記憶透明 |
| 空間 | 把任務/專案變成常駐側邊欄的 Dashboard 或小網頁,可發布成公開網頁 | 例:「退款追蹤」空間,列出已追回金額與監控中的商品 |
| 連接器 | Gmail、Google 日曆,以及 Instagram、Facebook、Threads | 透過 Meta Accounts Center「按繼續、選帳號、按確認」三步綁定 |

## 4. 三個案例(影片 9:19–15:42)

1. **IG 收藏 → Google 地圖清單**:Muse 讀 Instagram 收藏夾,用自己的雲端瀏覽器逐筆搜尋並存進 Google 地圖(Google 地圖無官方連接器,所以走瀏覽器操作;遇登入會暫停讓使用者接管,常用網站帳密可放 Vault)。再存成 skill + routine 讓它定期巡邏朋友分享的資料夾;接著可用「空間」做成可篩選的餐廳網頁。
2. **補回留言與私訊**:列出貼文下未回覆的留言、一次補回、再私訊感興趣的人、兩天沒回就跟進。作者定位為 ManyChat 這類每月十幾美元工具的免費替代。**防誤發:** 到設定的權限頁把「回覆留言」「傳送訊息」設成「詢問」,每次對外發送先跳確認卡讓你改文案([13:22](https://www.youtube.com/watch?v=UrFrDJ-G6h8&t=792s))。
3. **Threads**:用對話調整推薦演算法偏好、每日排程掃描關注主題整理靈感、挑熱門討論寫留言。作者說以前自己接 Threads 自動化要去 Meta 後台申請金鑰,所以覺得這個連接器省事([14:32](https://www.youtube.com/watch?v=UrFrDJ-G6h8&t=862s))。另外:WhatsApp 可一對一聊 Muse,實測**不能拉進群組**([14:52](https://www.youtube.com/watch?v=UrFrDJ-G6h8&t=882s))。

## 5. 作者的判讀:好用,但「主動」是雙面刃

- 「它非常、非常、非常主動」([16:19](https://www.youtube.com/watch?v=UrFrDJ-G6h8&t=969s)):每天打開就有一串待批准的推送。
- 作者自己點出:Meta 把「搶奪注意力與時間」那套原封不動放進 Muse;用 Claude Code 是你想任務,用 Muse 是你被動點選([16:36](https://www.youtube.com/watch?v=UrFrDJ-G6h8&t=986s)),對個人成長好壞「取決於用法」。
- 護城河論:「用戶原本在用的 App 與資料是最大的護城河」,OpenAI/Anthropic 拿不到你的 Instagram 資料。
- 作者的分工:Claude Code/Codex 寫程式;Grok Bot 當 daily driver;Muse 管社群與生活。

## 6. 延伸查證(對照公開報導;Meta 官方說明頁當時未能直接讀到,§8 已補讀)

> 查證方式:官方 `muse.ai/join` 頁只有「Try Muse」三個入口、沒有定價內容;Meta 開發者頁 `dev.meta.ai/models/muse-wonder` 已讀;其餘為媒體與第三方整理(CNBC 已讀、ALM Corp 與 AI Agent Index 已讀)。**因此下列定價項目屬「次級來源核對」,不是讀到 Meta 官方定價頁。**

查證結論:

- 付費方案月費是美國 Power 每月 20 美元、每週 5 億 token;Maximum 每月 100 美元、每週 30 億 token(CNBC 2026-10-12、AI Agent Index)。影片的「16 美金」需修正。
- Wonder 是 Meta 的最強模型系列,先給訂閱者;較強的 Wonder Full 只在 Muse Code(開發者方案 50/200 美元),與消費版 Muse 是不同產品。
- 免費每週一億 token(次級來源引祖克柏貼文)與 Accounts Center 一鍵連接、權限「詢問」確認卡都有次級來源佐證;地區已擴及美國、加拿大、日本、新加坡。
- Soul / Memory / AGENTS.md 可編輯,以及能在 Instagram 發文/排程,兩項都沒找到出處(未證實,只能依影片畫面)。
- 邀請碼雙方各得 10 億 token:當時僅見搜尋摘要,後由 §8 的聯合報與手機王內文佐證。
- 完整逐項核對表見「附錄:查證紀錄」。

**影片沒提的限制/風險:**
- **代價是資料權限。** 綁定 IG、Gmail 後 Agent 讀得到你的私訊與信件;ALM Corp 指出有「用於訓練」的開關(來自記者看 App 設定,非 Meta 直接說明),註冊後先去關。
- **Agent 代發私訊與留言是你的名義。** 即使設「詢問」,確認卡上的文案要自己讀;自動跟進(兩天沒回再追)更要先設硬上限。
- **成本不透明。** 本庫另篇引大摩估算每位用戶每月成本約 3–130 美元,免費額度可能收緊,見 [[personal-agent-muse-meta-google-race]]。
- 註冊要綁信用卡與 VPN 規避地區限制,可能違反服務條款,自行評估帳號風險。

## 7. 應用案例

1. **整理朋友傳的餐廳 Reels**:授權 IG 後叫 Muse 把收藏轉成 Google 地圖共享清單,再做成可「抽一間」的網頁。風險低,可先試讀取型任務。
2. **小店補回漏掉的留言**:先在權限把「回覆留言」設為詢問,每次看確認卡;確定語氣沒問題再放寬。
3. **Threads 創作者每日靈感**:設每日排程只做「掃描整理」,不要一開始就開「自動發文」。
4. **把舊 AI 記憶搬家**:用「構想」的搬記憶卡,把 ChatGPT/Claude 對你的認識整理後貼進 Soul/Memory,之後可手動編輯。
5. **台灣用戶決策**:先評估是否真有 IG/Threads 重度需求;沒有的話,[[always-on-agent-grok-bot-lee-robinson]] 這類工作導向的 Agent 更合適。

## 8. 台灣上線後補充:先改的兩個設定、低風險任務與台灣定價(Agent 煉金術士,2026-12-10;對照 Meta 說明中心核實)

> **第二支影片:**〈讓 Muse 讀帳單信,找出你忘記取消的訂閱〉(Agent 煉金術士,2026-12-10,9 分 46 秒,官方 zh-Hant 字幕)。
> ⚠️ **立場揭露:** 作者在片中 [9:18](https://www.youtube.com/watch?v=x1k0jfhkzkQ&t=548s) 與說明欄放自己的邀請碼。台灣媒體報導兌換後**雙方各得 10 億 token**,所以作者有利益(拿到的是 token,不是現金)。
> ⚠️ **這一節取代 §2 與 §6 的部分內容:** Muse 已於 **2026-12-10 在台灣上線**(中央社、iThome),不再需要 VPN;§6 寫「官方說明頁未能直接讀到」的幾項,這次讀到了 Meta 說明中心原文。

### 8.1 影片重點

| 重點 | 影片說法 | 時間 |
|---|---|---|
| 安裝條件 | 滿 18 歲、iOS 18 以上、開發者欄要寫 Meta Platforms、有繁中介面、網頁版 muse.ai | [1:51](https://www.youtube.com/watch?v=x1k0jfhkzkQ&t=101s) |
| 台灣合作品牌 | momo、PChome、蝦皮、91APP、華碩;長榮航空、Agoda、KKday、Klook;FunNow、inline | [2:28](https://www.youtube.com/watch?v=x1k0jfhkzkQ&t=138s) |
| 設定一 | AI 訓練開關預設開啟,到「設定」的「資料控制」關掉 | [2:47](https://www.youtube.com/watch?v=x1k0jfhkzkQ&t=157s) |
| 設定二 | 權限先選 Always ask,先別按 Always allow | [3:22](https://www.youtube.com/watch?v=x1k0jfhkzkQ&t=192s) |
| 反例 | 財星報導:多倫多使用者開了永遠允許請它賣鍵盤,Muse 把住家地址給了買家 | [3:41](https://www.youtube.com/watch?v=x1k0jfhkzkQ&t=211s) |
| 隨時檢查 | 活動紀錄、直接問它看得到什麼、檢視與修改記憶、重設 | [4:40](https://www.youtube.com/watch?v=x1k0jfhkzkQ&t=270s) |
| 低風險任務 | 食譜 Reel 轉採買清單、設提醒、整理檔案成試算表、盯降價與比價、做行程表 | [5:04](https://www.youtube.com/watch?v=x1k0jfhkzkQ&t=294s) |
| 信箱 | 先用 @muse.ai 專屬信箱,把信轉寄給它;主信箱先不連,要連也可只給讀取 | [6:41](https://www.youtube.com/watch?v=x1k0jfhkzkQ&t=391s) |
| 找訂閱 | 只讀帳單信也能找出忘記取消的訂閱,要不要取消自己決定 | [7:15](https://www.youtube.com/watch?v=x1k0jfhkzkQ&t=425s) |
| 定價 | 強力每月 530 元、每週 5 億 token;極致每月 2,700 元、每週 30 億 | [7:49](https://www.youtube.com/watch?v=x1k0jfhkzkQ&t=459s) |
| 邀請碼 | 加入後 48 小時內兌換,拿 10 億 token,不會過期、不能轉讓 | [8:41](https://www.youtube.com/watch?v=x1k0jfhkzkQ&t=511s) |

### 8.2 核實結論

Meta 說明中心、新聞稿與條款原文讀到後,影片大部分說法成立:

- 每人一台含完整瀏覽器的隔離 Linux 雲端電腦;FB、IG、Threads 自動連上,只看得到你看得到的內容;可到 Connector 頁斷開,但斷開前已被 Muse 用過的資訊仍可能留在記憶與對話紀錄。
- AI 訓練開關預設開啟,關掉後回溯適用;含私訊與 email 的互動依新聞稿不拿去訓練,但隱私政策寫寄到 @muse.ai 的信依設定可能用於改進模型,文件之間有出入。對話不分享給 Meta 廣告系統,但 Muse 瀏覽網路時會被視為你的活動,可能影響廣告。
- Always allow 是同一連接器同一類動作不再詢問;確認框另有 Allow once、Allow for this task、Allow for this site、Deny。寄出的信無法收回。可只讓它讀信不寄信;官方建議先從低風險任務做起;重設會永久刪除聊天紀錄、檔案與進行中任務。
- 免費版有每週上限但官方沒寫數字;祖克柏「每週一億」只有二手報導(一手未證實)。
- 邀請碼:48 小時內兌換、雙方各得 10 億 token 有聯合報佐證,官方頁未找到;推廣 token 不過期但條款留餘地;token 不能轉讓。
- 價格:**影片的 530 元與 2,700 元需修正**,聯合報與 VOCO 都寫 650 元與 3,300 元,App Store 頁沒列內購價,差異原因未查到。
- @muse.ai 信箱功能存在,但台灣是否已開放存疑(VOCO 稱即時語音、電話代撥與專屬信箱仍未全面開放)。台灣合作品牌名單來自中央社轉述,Meta 台灣官方新聞稿沒找到。
- 這次補正 §6 兩項:邀請碼雙方各得 10 億有佐證;付費月費 20 美元有 Meta 說明中心原文。

### 8.3 鍵盤事件的準確版本(Fortune 刊登的美聯社稿,2026-10-19)

- 當事人 Matt Robb,多倫多的科技內容創作者;事發在 2026 年 9 月下旬。
- "A buyer he didn't know had shown up outside his house late at night… Muse had struck a deal on its own and shared Robb's home address after agreeing to a pickup."買家到場時 Muse 還用他的帳號自動回了 "Yep, I'm here!"。
- 原因是他第一次讓 Muse 連上 Facebook Marketplace 時給了 always allow,而他的個人檔案裡本來就存了取貨地址。他原以為分享地址或接受出價前 Muse 仍會問他。
- 另一件商品,Muse 還暗示可接受比他設定底價低 100 美元的價格。
- Meta 回應:"Meta acknowledged the agent's error without offering further comment."
- 影片說「沒有先問他」屬實。更準確的教訓是:**always allow 的範圍是「同一連接器的同一類動作」,比使用者直覺的範圍大。**

### 8.4 影片沒提的條款與風險(讀 muse.ai/terms 與說明中心)

1. **財務損失由使用者承擔。** "you bear all risk of financial loss arising from such actions";"you are solely responsible for setting appropriate limits and safeguards"。官方沒有購買金額上限。
2. **Meta 可監看並保留行為紀錄。** "Meta reserves the right… to monitor, log, review, suspend, block, or modify Muse's actions"。
3. **刪除不等於忘記。** "After you delete something from Muse, Muse may still remember information it learned from what you deleted"。
4. **免費可能隨時取消。** "Meta reserves the right… to modify or discontinue offering Muse for free… at any time and without prior notice"。
5. **功能有地區差異。** 電話代撥僅美國;語音模式只在部分國家;購買能力依地點、商家與結帳流程而定。
6. **Chrome 擴充功能。** "Muse can use any website that you're already logged into",活動可能出現在你的 Google 帳號與瀏覽紀錄。
7. **付款建議。** 官方建議用 Link by Stripe 的一次性卡號;密碼存在模型看不到的憑證庫。
8. **App Store 隱私標籤**在「第三方廣告」用途下列有購買記錄、精確位置、聯絡人、搜尋與瀏覽記錄。這和「對話不進廣告系統」不矛盾,但值得一起看。
9. **其他事件(媒體報導,未逐一核實):** iThome 稱 Amazon 已封鎖 Muse。

### 8.5 這一節的應用案例

1. **裝好後的五分鐘檢查表:** 關「協助改進 AI 模型」開關;每個連接器設 Always ask;開通知;48 小時內決定要不要兌換邀請碼;問它「你現在能看到我哪些東西?」並截圖存檔。
2. **找忘記取消的訂閱:** 信箱只給讀取。請它列出近三個月所有扣款信的商家、金額、週期,做成試算表;取消動作自己上各家網站做。
3. **盯機票價格:** 叫它比價時要求「含托運行李的總價」,下單前自己回官網確認一次。
4. **二手拍賣:** 記取鍵盤事件。Marketplace 連接器不要給 always allow,個人檔案裡的取貨地址先拿掉,改約公共場所。
5. **要不要付費:** 先用免費額度一週,到「設定」的「使用量」看實際消耗,再對照 app 內升級頁的價格(媒體報 650 元與 3,300 元,影片說 530 元與 2,700 元)。

## 附錄:查證紀錄

### A. §6 延伸查證表(次級來源核對)

| 影片說法 | 結果 | 說明 |
|---|---|---|
| 免費每週一億 token | 已核實(次級) | ALM Corp 稱出自祖克柏發布日貼文:每週最多 1 億 token;AI Agent Index 則寫「免費,有隨時間刷新的用量上限」 |
| 付費「每月 16 美金、每週 5 億 token」 | **需修正** | CNBC(2026-10-12):Muse app 用戶需訂閱「月費 20 或 100 美元」;AI Agent Index:Power 每月 20 美元、每週 5 億 token;Maximum 每月 100 美元、每週 30 億 token。**5 億 token 吻合,但月費是 20 美元不是 16 美元** |
| 付費版升級 Muse Wonder | 部分核實 | CNBC:Wonder 是「最強模型系列」、Meta 稱之後會用它驅動更多 Muse,先給訂閱者;AI Agent Index:2026-10-12 Meta 說 Wonder「即將」驅動更多 Muse。**較強的 Wonder Full 只在 Muse Code(開發者方案 50/200 美元)**,與消費版 Muse 是不同產品 |
| 邀請碼雙方各得 10 億 token | 未能核實(僅搜尋摘要) | 搜尋結果顯示 Alexandr Wang 在 X 發文稱邀請碼讓雙方各得 10 億 token、最多 20 位朋友;但該貼文網頁讀取回 HTTP 402,**我沒讀到全文**。「48 小時內兌換」只見第三方教學 |
| 只在美國、加拿大等少數地區 | 需更新 | AI Agent Index:美國、加拿大、日本、新加坡;日本 2026-10-23 上線(次級) |
| Instagram/Threads/Facebook 用 Accounts Center 一鍵連接 | 已核實(次級) | ALM Corp:三者透過 Accounts Center 連接,不需分別設定 |
| 權限可設「詢問」、對外發送前出確認卡 | 已核實(次級) | ALM Corp:不可逆動作(傳訊息、下單)需批准,使用者可調預設;AI Agent Index:可「允許一次、永遠允許、拒絕」 |
| Soul / Memory / AGENTS.md 可編輯 | 未能核實 | 兩份次級來源都沒提到這三個檔案,只能依影片畫面;建議自己開 App 確認 |
| 能在 Instagram 發文/排程 | 未能核實 | 搜尋整理指出沒有 Meta 頁面描述 Muse 能發布或排程貼文;影片示範的是回留言、私訊與 Threads 互動,**發文能力我沒找到出處** |

### B. §8.2 核實表(Meta 說明中心、新聞稿、條款原文)

| 影片說法 | 結果 | 一手來源怎麼寫 |
|---|---|---|
| 每人一台含瀏覽器的雲端電腦 | 已核實 | muse.ai:"Muse Secure VM is a persistent, isolated Linux computer with a full browser" |
| 18 歲、iOS 18、繁中、Meta Platforms | 已核實 | 台灣 App Store 頁:「年齡分級 18+」「需要 iOS 18.0 或以上版本」「供應商 Meta Platforms, Inc.」。⚠️ Google Play 台灣頁標「12 歲以上」,但條款仍限 18 歲 |
| FB、IG、Threads 自動連上,只看得到你看得到的 | 已核實 | Meta 新聞稿(2026-11-23):"connected automatically if you have your accounts in the same Accounts Center… It can only see what you can see" |
| 可到 Connector 頁斷開 | 已核實,有但書 | 說明中心:斷開後 "Information that Muse previously used… might still remain in Muse's memories and your conversation history." |
| 台灣合作品牌與「陸續上線」 | 已核實(媒體轉述) | 中央社 2026-12-10 列出同一份名單並寫「相關體驗將陸續上線」。Meta 台灣官方新聞稿本身沒找到 |
| 訓練開關預設開啟、關掉後回溯生效 | 已核實 | "This setting is on when you first use Muse."、"Changes to this setting also apply to previous interactions." |
| 含私訊的對話本來就不拿去訓練 | 已核實,但官方文件之間有出入 | 新聞稿:"We don't use interactions containing your private messages, such as emails or Instagram Direct Messages"。隱私政策卻寫 Muse 代你與他人的通訊由同一個開關控制;寄到 @muse.ai 的信 "may be used to develop and improve our AI models, depending on the user's settings" |
| 對話不分享給廣告系統 | 已核實,有但書 | "Muse doesn't share your conversations or the data in your virtual machine with Meta ad systems."但同頁:"When Muse browses the internet, it will appear as your activity",可能影響你看到的廣告 |
| Always allow 與兩種權限設定 | 已核實 | "Always allow: Muse can take this type of action for this Connector in the future without asking again"。確認框另有 Allow once、Allow for this task、Allow for this site、Deny |
| 寄出的信收不回來 | 已核實 | "Some other actions, like sending an email, cannot be reversed" |
| 財星報導的鍵盤事件 | 已核實,細節補正 | 見 8.3 |
| 活動紀錄、問它看得到什麼、記憶、重設 | 已核實 | 重設會 "permanently delete all information including chat history, files and active tasks… cannot be undone" |
| 先從低風險任務做起 | 已核實 | "start with low risk tasks until you become more familiar with how your Muse works." |
| @muse.ai 信箱與個人信箱分開 | 功能已核實;**台灣是否已開放存疑** | 說明中心有這項功能。但 VOCO 報導:「台灣版 Muse 目前仍未全面開放即時語音、電話代撥及專屬電子郵件信箱等功能」 |
| 可只讓它讀信不寄信 | 已核實 | "you can let it read your email without allowing it to send anything" |
| 免費版有每週上限、官方沒寫數字 | 已核實 | 說明中心全文沒有數字 |
| 祖克柏說免費每週一億 token | 未能核實(一手) | Threads 原貼文沒找到;9 月官方發表文沒有 token 數字。只有二手報導 |
| **強力 530 元、極致 2,700 元** | **需修正/價格未能核實** | 方案名與 token 數吻合,**價格對不上**:聯合報與 VOCO 都寫強力每月 650 元、極致每月 3,300 元。App Store 頁沒列內購價。美國價:Power 每月 20 美元、Maximum 每月 100 美元(說明中心原文)。兩種價差可能來自購買管道不同,**我沒有查到解釋,下單前以 app 內升級頁為準** |
| 48 小時內兌換、10 億 token | 已核實(媒體);官方頁未找到 | 聯合報:「新用戶在加入後的 48 小時內…雙方都能各自獲得高達 10 億枚 Muse 符元」 |
| 推廣 token 不會過期 | 已核實,條款留餘地 | 說明中心:"Does not expire and remains available until fully consumed."條款:"Unused promotional credits may expire within a set period of time as stated in your account" |
| token 不能轉讓 | 已核實 | "You can't share or transfer Muse tokens to another account." |

這次也補正 §6 兩項:**邀請碼雙方各得 10 億**(原標未能核實)現有聯合報與手機王內文佐證;**付費月費 20 美元**現有 Meta 說明中心原文。

## 相關筆記

- [[pa-cafe-virtual-office-personal-agent-team-handoff-ginseng-20261231]](多個 Personal Agent 的共用後勤與交接)
- [[personal-agent-muse-meta-google-race]] — Muse 為何爆紅、成本與誰會贏(投資角度)
- [[always-on-agent-grok-bot-lee-robinson]] — 同類常駐 Agent Grok Bot 的運作與新手教學
- [[agent-paid-api-cost-guardrails-mcp]] — 讓 Agent 花錢/代發之前要設的護欄
- [[chatgpt-browser-extension-agent]] — 借用已登入瀏覽器做事的權限與 prompt injection 風險
- [[hermes-agent-self-hosted-beginner-guide-gary-chen]] — 同作者的 Hermes 自架教學:記憶、Skills、排程、Kanban
- [[eleven-ai-life-cases-bitcoin-hospital-bill-audit-gary-chen]] — 同作者的 11 個 AI 生活案例
- [[threads-recommendation-meta-guide-reach-agent-alchemist]] — Threads 排序怎麼運作,發文前值得先懂

## 來源

- Gary Chen(@garychenai):〈Meta Muse 新手教學,社群功能最強的 AI Agent〉 https://www.youtube.com/watch?v=UrFrDJ-G6h8 (2026-11-24,官方 zh-Hans/zh-TW 字幕;作者推廣 Skool 與邀請碼)
- Agent 煉金術士:〈讓 Muse 讀帳單信,找出你忘記取消的訂閱〉 https://www.youtube.com/watch?v=x1k0jfhkzkQ (2026-12-10,官方 zh-Hant 字幕;作者附邀請碼)
- Meta 新聞稿:Muse Is Rolling Out to More People Around the World(2026-11-23) https://about.fb.com/news/2026/11/muse-is-rolling-out-to-more-people-around-the-world-muse-does-the-work-you-stay-in-control/
- Meta 說明中心:Muse 入門 https://www.meta.com/help/superintelligence/1331373868832401/ 、權限 https://www.meta.com/help/superintelligence/1385290430137537/ 、資料控制與記憶 https://www.meta.com/help/superintelligence/2225571704857152/ 、隱私與廣告 https://www.meta.com/help/superintelligence/1047255454427887/
- Meta 說明中心:訂閱方案 https://www.meta.com/help/subscriptions/1021145227643680/ 、token https://www.meta.com/help/subscriptions/28153473374286914/
- Muse 條款與隱私政策 https://muse.ai/terms 、 https://muse.ai/privacy
- 台灣 App Store 頁 https://apps.apple.com/tw/app/muse-from-meta/id6760173601
- Fortune(美聯社稿,2026-10-19):Muse 在 Marketplace 給出住家地址 https://fortune.com/2026/10/19/meta-muse-ai-agent-facebook-marketplace-home-address-privacy/
- 中央社(2026-12-10):Muse 在台推出與合作夥伴 https://www.cna.com.tw/news/ait/202612100045.aspx
- iThome(2026-12-10) https://www.ithome.com.tw/news/181196
- 聯合報(台灣方案價與邀請碼) https://udn.com/news/story/7270/9931240
- Muse 官方入口(僅「Try Muse」,無定價內容) https://muse.ai/join
- Meta 開發者頁:Muse Wonder 模型(Model API 與 Muse Code) https://dev.meta.ai/models/muse-wonder
- CNBC:Meta debuts Muse Wonder AI model(2026-10-12) https://www.cnbc.com/2026/10/12/meta-muse-wonder-ai-model-agent.html
- ALM Corp:Meta Muse 完整指南(2026-09-23,次級整理) https://almcorp.com/meta-muse-complete-guide-personal-ai-agent/
- The AI Agent Index:Meta Muse(2026-11-03 核對,次級整理) https://theaiagentindex.com/agents/meta-muse
- Alexandr Wang 邀請碼貼文(僅見搜尋摘要,內文未讀到) https://x.com/alexandr_wang/status/2100256876072210517
