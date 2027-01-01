# 人人都用 AI 交出漂亮作品，公司怎麼看出誰厲害？

> 來源：<https://www.youtube.com/watch?v=EFqNPqtMyc4>｜頻道：Agent 煉金術士（Alchemist）｜上傳：2026-12-27｜時長：10:39｜官方 zh 字幕,含時間

## 重點整理

- **問題**：AI 讓弱的人和強的人都能交出幾乎一樣漂亮的成品，光看成品已經選不出人。影片的答案是把焦點從「成品」移到「修改過程」：你在哪裡動手改 AI 的答案，為什麼改。
- **案例**：影片以 Cloudflare 工程師 Kenton Varda 與 AI 的對話紀錄為例。AI 寫的登入程式多存了一把「備用鑰匙」，和被加密的資料放在一起，等於沒鎖。Varda 質疑後，AI 版本被刪掉這把鑰匙。這段對話公開在 GitHub，本文已逐字核對兩個 commit。
- **修改紀錄四格**：①原本是什麼 ②我改了什麼 ③為什麼 ④什麼證據會讓我改回去。影片認為第四格最能看出判斷力，Varda 的原始紀錄沒有這格，是影片作者補上的。
- **面試與求職**：影片提出一份 30 分鐘考題（先給一個藏有重大錯誤的 AI 答案，讓候選人自己查、改，最後問三題），以及一則私訊範本（先講對方在做的事、附成品與一頁修改紀錄、只問一個具體問題）。
- **自我練習**：挑一個你最熟的小領域，每週找出一個 AI 的錯，填一次四格；再請一位敢反對你的同事看，只問「哪一格你不同意？」。
- **注意**：影片引用的多數統計與研究（104 調查、Freelancer、Google 律師實驗、Canva、Sierra、Ashby 等）在說明欄沒有附來源，本文無法核實，列在附錄為「未能核實」。

## 影片架構

時間取自字幕檔的 `[m:ss]`；連結 t 為標籤秒數減 10 秒（最少 0）。

| 時間標籤 | 段落 | 重點 |
|---|---|---|
| [0:13] | 開場 | 以 YC 執行長 Garry Tan 的「看 AI 對話紀錄」問題開頭（來源未能核實，見附錄） |
| [0:49] | Rootly 兩份作業 | 兩份程式品質幾乎一樣，翻到對話紀錄才看出兩位工程師差異 |
| [1:41] | 只看成品為什麼不夠 | 104 調查、Freelancer 的 AI 求職信（統計未能核實） |
| [3:00] | 各公司怎麼考 | Canva（要求找出 AI 的錯）、Sierra（拿掉解題面試）、Datadog／Anthropic（預設不能用 AI） |
| [4:06] | 修改紀錄案例 | Cloudflare 備用鑰匙事件，示範四格怎麼填 |
| [5:40] | 什麼人看得出 AI 的錯 | 熟悉的領域比較容易看出小漏洞（引用 a16z Tom Hammer） |
| [6:55] | 找人看出你漏掉的錯 | AI 反對你沒有代價，人類合夥人或同事有（引用 a16z Emily Bennett） |
| [7:58] | 30 分鐘考題 | 5 分鐘說明、12 分鐘自己做、10 分鐘問三題、3 分鐘打分 |
| [9:01] | 怎麼讓對的人看到 | 主管直接私訊、Ashby 統計、私訊三段式 |
| [9:57] | 結論 | 「AI 寫的東西，你改過哪裡？」這一句就能分辨 |

## 核心論點

影片的論點（作者觀點，非客觀事實）是：當成品趨於同質，差異會出現在**判斷的過程**，也就是「看得出 AI 哪裡錯、知道怎麼補、並能說明代價」。

```mermaid
flowchart TD
    A["AI 產出看似完整的成品"] --> B{"你有沒有看出問題?"}
    B -->|"沒有，照單全收"| C["成品一樣，判斷看不見"]
    B -->|"有，去查證"| D["記下你改了什麼、為什麼"]
    D --> E{"能說出什麼證據會讓你改回去?"}
    E -->|"能"| F["修改紀錄完整，判斷可見"]
    E -->|"不能"| G["只是改字，判斷仍不明"]
    F --> H["面試或同事檢視時，能被看出強弱"]
```

影片也強調：強的人不一定是用 AI 最多的人。它引用 Canva 的 Simon Newton 說法：弱的應徵者「很難講清楚為什麼這樣寫」，因為決定不是自己做的。

![\[1:41] 畫面：四個儀表板與放大鏡，象徵「只看成品」的限制（字幕 [1:41]「以前看成品就能選人，現在為什麼不夠用了？」）](assets/everyone-uses-ai-polished-work-how-companies-tell-who-is-good-alchemist/04-finished-product-vs-process.jpg)

![\[4:23] 畫面：保險箱與 GitHub 上的程式註解「This serves as a backup of the encryption key in case all tokens are lost」（字幕 [4:23]「就多存了一把備用鑰匙」，對應 Cloudflare 第一版 commit）](assets/everyone-uses-ai-polished-work-how-companies-tell-who-is-good-alchemist/01-cloudflare-backup-key.jpg)

![\[7:21] 畫面：同事指著四格修改紀錄，問「哪一格你不同意？」（字幕 [7:21]）](assets/everyone-uses-ai-polished-work-how-companies-tell-who-is-good-alchemist/02-colleague-review-four-boxes.jpg)

![\[9:57] 畫面：私訊範本三段式，並標出先刪掉客戶資料與前公司機密（字幕 [9:57]「所以，公司怎麼看出誰厲害？」）](assets/everyone-uses-ai-polished-work-how-companies-tell-who-is-good-alchemist/03-dm-template.jpg)

## 應用案例

**案例一：團隊主管的招募面試**

某團隊要招一位後端工程師，只看 GitHub 作品集已分不出高下。主管改用影片的 30 分鐘考題，並把 AI 答案預先埋入一個錯誤：例如「快取設計沒有處理失效時間，導致權限資料可能過期」。候選人拿到題目後，主管觀察三件事：

1. 是否找出那個錯誤（查程式或規格）。
2. 保留了哪個方案、放棄了哪個（例如保留 AI 的快取，但縮短 TTL 並加上失效事件）。
3. 能否說出「什麼證據會讓我改回去」（例如壓測結果顯示更新延遲不可接受）。

主管不需要候選人會寫出完美程式，只需要看出他在哪裡下判斷。這與影片的邏輯一致，但本文作者也提醒：影片自己承認，只看人怎麼用 AI 可能漏掉演算法思考，因此這個考題要和其他考法一起用。

**案例二：個人每週練習**

一位在金融 IT 工作的工程師，每週挑一個 AI 產出的 SQL 報表，填一份四格：

| 格 | 內容範例 |
|---|---|
| 原本是什麼 | AI 的查詢用 `LEFT JOIN` 把已停用客戶也算進去 |
| 我改了什麼 | 加上 `WHERE status = 'active'`，並加註解 |
| 為什麼 | 報表定義是「活躍客戶」，停用客戶會虛增數字 |
| 什麼證據會讓我改回去 | 若業務確認停用客戶仍需計入（例如追蹤流失），就改回原查詢 |

一個月後，他把四格交給資深同事，只問「哪一格你不同意？」——這就是影片所說的「找一位敢反對你的同事」。

## 附錄：查證紀錄

查證方式：Cloudflare 兩個 commit 以 `.patch` 原始檔（curl）讀取；a16z 文章以 curl 取得 HTML 後去標籤讀取全文；YC 連結以 WebFetch 讀取。說明欄未列來源者一律標「未能核實」。

| 主張 | 判定 | 依據 |
|---|---|---|
| Cloudflare 工程師 Kenton Varda 讓 AI 寫登入程式，AI 多存一把備用鑰匙 | 已核實 | commit `adcbb5de…` 的 .patch：作者 Kenton Varda，2025-03-05，訊息「Ask Claude to store the props encrypted.」，程式含註解「This serves as a backup of the encryption key in case all tokens are lost」 |
| 第一版之後約 18 分鐘刪掉備用鑰匙 | 已核實 | 第一版 17:35:13、第二版 17:53:45（-0600），相差約 18.5 分鐘 |
| 刪除版本的 commit 訊息含「Doesn't this backup defeat the end-to-end encryption」 | 已核實 | commit `901d6399…` 的 .patch，訊息「Ask Claude to remove the "backup" encryption key.」，內含該問句 |
| 這段對話公開在 GitHub | 已核實 | 兩個 commit 頁面與 .patch 皆可公開讀取 |
| 「修改紀錄」的四格中，Varda 沒有寫第四格 | 已核實（作者判斷） | commit 訊息與 diff 中沒有「什麼證據會讓我改回去」；第四格為影片作者補充 |
| a16z 文章〈Big Ideas 2027: Part 2〉發布於 2026-12-16 | 已核實 | 文章頁面顯示 Posted December 16, 2026 |
| a16z Charlie Keinath：給候選人「看似合理、藏有重大錯誤」的 AI 答案，觀察他查什麼、留什麼、改什麼 | 已核實 | 文章全文：“give candidates a plausible AI-generated answer with a consequential flaw. Watch what they investigate, what they keep, and what they change.” |
| Keinath 2027 年預測：前沿科技公司會更重視候選人的過程與修改歷史 | 已核實（預測） | 文章：“I expect technology companies at the frontier to make a candidate's process and revision history more central in hiring” |
| a16z Tom Hammer：熟悉的領域較易看出小漏洞，不熟的題目 AI 聽起來很有權威 | 已核實 | 文章 Gell-Mann amnesia 段落 |
| a16z Emily Bennett：AI 反對你沒有代價；合夥人會看出你躲客戶電話 | 已核實（引申需注意） | 文章：“A cofounder notices when you're polishing the product to avoid customer calls”；原文談的是共同創辦人，影片把它引申到一般同事，屬影片作者延伸 |
| a16z Katie Shwartz：2027 年用人主管會自己走到台前，候選人直接私訊 | 已核實（預測） | 文章標題「2027 will be the year of 'DMing the hiring manager'」與內文 |
| Garry Tan 在 YC 申請中測試「附上 AI 對話紀錄」，片頭引述（連結 PQU9o_5rHC4） | 未能核實 | WebFetch 回傳的頁面標題為「Inside Claude Code With Its Creator Boris Cherny」，與說明欄所述內容不符，無法確認該連結是否正確；需修正連結或補正確來源 |
| Rootly 收到兩份品質幾乎一樣的作業，技術長 Quentin Rousseau 的說法 | 未能核實 | 說明欄未附來源 |
| 104 人力銀行 2025 調查：56.7% 企業覺得面試落差變大 | 未能核實 | 說明欄未附來源 |
| Freelancer 研究：超過 75% AI 求職信點下後一分鐘內送出；雇主改看過去工作紀錄 | 未能核實 | 說明欄未附來源 |
| LinkedIn Catherine Fisher 於新聞節目的說法（ABC News Live，2026-10-01） | 未能核實 | 說明欄只列片名與日期，無 URL |
| Canva 要求找 AI 的錯；Simon Newton 的說法 | 未能核實 | 說明欄未附來源；無法確認 |
| Sierra 拿掉當場解程式題的面試；Datadog 與 Anthropic 預設不能用 AI | 未能核實 | 說明欄未附來源 |
| Google 找 133 位專利律師、三個月實驗；資深律師受益、資淺無差 | 未能核實 | 說明欄未附來源 |
| 2020 年白板實驗：48 位學生，有面試官看著的一組表現約一半 | 未能核實 | 說明欄未附來源 |
| Ashby：2025 年第二季錄取者超過一半是自己投履歷進來的 | 未能核實 | 說明欄未附來源；a16z 文章內亦無此數據 |
| Vin Bui 在 Nowadays 網站看到可改之處後私訊共同創辦人，成為首位全職員工 | 未能核實 | 說明欄未附來源；a16z 文章內亦無此案例 |
| 30 分鐘考題、四格修改紀錄、私訊三段式範本 | 觀點（影片作者方法論） | 影片自述為作者整理，非外部研究結論 |
| 「強的人不一定是用 AI 最多的人」 | 觀點 | 影片作者的歸納，依據為未核實的 Canva／Newton 說法 |

## 相關筆記

- [[all-code-is-slop-lauren-tan-deterministic-checks-agent-alchemist]]：同一頻道的另一支影片，談 AI 寫的程式如何用確定性檢查把關，與本文「找出 AI 的錯」互補。
- [[shopify-helix-checkpoints-and-gates]]：以檢查點與關卡控管 AI 產出的工程流程，對應「在哪裡介入、為什麼」的判斷。
- [[google-tech-lead-three-lessons-tradeoffs-context-impact]]：談工程取捨與脈絡，對應影片的「保留什麼、放棄什麼」。
- [[presentation-three-biases-curse-of-knowledge-primacy-spotlight]]：「知識的詛咒」等偏誤，有助理解為什麼同事能看出你漏掉的錯。
- [[company-mandates-ai-usage-token-meter-test-mia-20261227]]：同一主題的另一面：公司強制用 AI、以 token 用量考核，會如何導致刷量與指標失真。

## 來源

- 影片（說明欄、官方 zh 字幕）：<https://www.youtube.com/watch?v=EFqNPqtMyc4>
- a16z〈Big Ideas 2027: Part 2〉（2026-12-16）：<https://a16z.com/newsletter/big-ideas-2027-part-2/>
- Cloudflare workers-oauth-provider，commit `adcbb5de9c24f5b6a7dbea2e0a313a87c304d9bb`（2025-03-05）：<https://github.com/cloudflare/workers-oauth-provider/commit/adcbb5de9c24f5b6a7dbea2e0a313a87c304d9bb>（原始檔：`.../adcbb5de9c24f5b6a7dbea2e0a313a87c304d9bb.patch`）
- Cloudflare workers-oauth-provider，commit `901d6399d752240c619d6186879beb2c20dbd215`（2025-03-05）：<https://github.com/cloudflare/workers-oauth-provider/commit/901d6399d752240c619d6186879beb2c20dbd215>（原始檔：`.../901d6399d752240c619d6186879beb2c20dbd215.patch`）
- 說明欄所列 YC 連結（讀取結果與說明不符，未能核實）：<https://www.youtube.com/watch?v=PQU9o_5rHC4>
