# 如何把更大的工作交給 Claude Code:Addy Osmani 的十二個方法(圖解與原文核實)

> **來源**:使用者貼上的 10 張圖解(9 張投影片 + X 貼文封面),以及 YouTube 社群貼文連結 `youtube.com/post/UgkxB3bYgVNIGvYucZ6R_wFPHQuoUcHyCI_F`。圖解是第三方整理的中文版,**不是 Osmani 原作**。
> **原文**:Addy Osmani 於 Substack 發表的 *How to hand Claude Code bigger work*(2026-12-27)。本筆記只讀到 Substack 頁面的**模型摘要**,未能讀到全文;X 原貼文回 HTTP 402,未讀。
> ⚠️ 文中「已核實」僅指「摘要與截圖可對照」;逐字引文與指令細節**都要以原文為準**才能引用。

## 重點整理

- 主旨:把大任務交給 Claude Code,同時保持方向與品質在人手上。核心是讓 Claude **自己驗證自己的工作**。
- 圖解與摘要的對應大致如下,但**圖解只有 9 個主題,原文摘要是 12 項**,兩者不是一一對應。

| 圖解主題 | 摘要中的對應(未逐字核實) |
|---|---|
| 放手,但不失控 | 整體定位 |
| 說出真正目標:結果、限制、怎樣才算完成 | 描述結果與衡量方式,方法交給 AI |
| 開工前先讓 AI 發問:一次一題,附上它的猜測 | 開工前先訪談,並維護實作筆記 |
| 教 AI 自己試用,關卡自動檢查 | 讓 Claude 會啟動並測試應用;用 Stop hook 在回報「完成」前跑測試 |
| 換一雙眼睛來看:第二個 AI 推翻結論 | 用全新的 subagent 嘗試推翻第一個結論(成本高,留給關鍵程式碼) |
| 同一件事講兩次就寫成規則 | 糾正兩次就寫成 CLAUDE.md 規則或 skill |
| 哪些不能碰:軟性規則與硬性規則 | 用白話描述 auto mode 的允許與禁止事項,並用權限 deny 規則保護資料夾 |
| 闔上筆電工作照樣進行 | 耗時工作搬到雲端,重複工作排成定期執行 |
| AI 負責收尾,人守最後一關 | 讓 Claude 準備可合併的 PR;決定哪些變更要先人工檢查(最難回復的優先) |

## 圖解內容(可複製的文字)

![X 貼文封面:How to hand Claude Code bigger work,Close the laptop and the task keeps going(使用者貼圖 1/10)](assets/claude-code-hand-bigger-work-osmani-twelve-tips-20261227/x-post-cover-01.jpg)

*圖:X 貼文截圖(使用者貼圖,第 1/10 張)。原文標題與「關上筆電任務照常」的示意,與第 9 項相呼應。*

![車內示意:說出真正目標,做法留給 AI(使用者貼圖 3/10)](assets/claude-code-hand-bigger-work-osmani-twelve-tips-20261227/slide-03.jpg)

*圖:第三方圖解第 3/10 張(使用者貼圖)。「目的地講清楚,路讓它找」的示意,對應摘要第 2 項。*

![雙 AI 推翻示意:第一個 AI 提出結論,第二個 AI 推翻(使用者貼圖 6/10)](assets/claude-code-hand-bigger-work-osmani-twelve-tips-20261227/slide-06.jpg)

*圖:第三方圖解第 6/10 張(使用者貼圖)。「換一雙眼睛來看」的示意,對應摘要第 5 項 subagent 推翻。*



以下是圖解上的文字,逐張轉寫:

1. **2/10**:把更大的工作放心交給 AI — 放手,但不失控 — Claude Code 團隊 Addy Osmani 的十二個方法
2. **3/10**:別只交代小事,說出真正目標 — 目的地講清楚,路讓它找 — 做法留給 AI,結果要講明白:想要什麼結果 / 有哪些限制不能違反 / 怎樣才算完成。明確的數字很有用,AI 可以自己量、自己改到達標。
3. **4/10**:開工之前先讓 AI 發問 — 猜錯再重做代價很高 — 把忘了交代的事先問出來:一次只問一題 / 先問影響大方向的 / 每題附上它的猜測。問完把決定整理好,再開始動工。
4. **5/10**:AI 說做完了,真的能用嗎 — 教 AI 自己試用,沒過就不能收工 — 試用:教它打開成品,實際用用看。關卡:收工前自動檢查,沒過就退回去修。自動測試只抓得到事先想到的問題,所以還是要實際試用。
5. **6/10**:自己檢查自己很難看到盲點 — 換一雙眼睛來看 — 第一個 AI 提出結論 → 第二個 AI 動手推翻 → 只留下推翻不了的。花費比較高,留給重要的工作用。
6. **7/10**:同一件事講兩次就寫成規則 — 不然下週又重講 — 該寫規則:同樣的錯,糾正到第二次。該補資料:問它當初要看到什麼,才能一次做對。規則太長效果會變差,要定期清理。
7. **8/10**:哪些不能碰先用白話講明 — AI 不會自己知道什麼特別重要 — 軟性規則:平常擋下,人明確要求時可以放行。硬性規則:完全不能破例。絕對不能動的東西,除了告示,還要上鎖。
8. **9/10**:闔上筆電,工作照樣進行 — 散步回來再看成果 — 耗時的工作交給雲端,用手機看進度;重複的雜事請 AI 做過兩次,就設成每週自動執行。成果不必照單全收(圖中有一個修改數字的例子,**截圖下緣文字被裁切,無法讀出完整數字**)。
9. **10/10**:AI 負責收尾,人守最後一關 — 先看最難挽回的 — 細看成果之前,先問這幾題:哪些修改錯了最難挽回?每項是怎麼檢查的?有哪些沒檢查?它自己做了哪些決定?別先把任務縮小,提出完整的要求,再找出極限。

## 數據與查證

| 說法 | 判定 | 依據 |
|---|---|---|
| 作者是 Addy Osmani,且與 Claude Code 團隊相關 | ✅ 已核實 | Substack 頁面與 X 貼文截圖的作者帳號 |
| 文章發表於 2026-12-27 | ✅ 已核實(Substack) | Substack 頁面;搜尋摘要稱 X 貼文為 12-26,兩者相差一天 |
| 文章共 12 項建議 | ⚠️ 未能核實 | 數字來自摘要模型,未讀到原文全文 |
| 摘要的 12 項內容與指令(`claude --cloud`、`claude --teleport`、Stop hook 寫法、`/ship`、`/goal`、`/doctor prompt-audit` 等) | ❓ 未能核實 | 摘要列出,**未逐字讀原文**;指令名稱要以 Claude Code 官方文件對照 |
| 「33 份修改、採用 1?0 份」的例子 | ❓ 未能核實 | 圖解截圖數字被裁切 |
| 圖解與原文的對應 | ⚠️ 未能核實 | 圖解是第三方整理,只有 9 個主題,與 12 項不完全對應 |

## 應用案例

**案例一:大任務前先訪談**。要讓 Claude Code 重構一個認證模組前,先讓它用問答釐清範圍(一次一題,每題附它的猜測),把決定寫進實作筆記,再開工。圖解的「一次只問一題」就是為了避免使用者被大量問題淹沒。

**案例二:收工前自動關卡**。在 Stop hook 裡跑測試,測試沒過就退回修正,不讓 Claude 用一句「完成了」結案。圖解也提醒:自動測試只抓得到事先想到的問題,所以最後仍要實際操作一次。

**案例三:重要結論交給第二個 agent 推翻**。關鍵程式碼的變更,另開一個新 subagent 專門找漏洞。成本比較高,所以只用在最難回復的部分。

## 附錄:查證紀錄

- 圖解:10 張 JPEG,已壓縮到寬 ≤1100px、單檔 ≤220KB,存於 `assets/claude-code-hand-bigger-work-osmani-twelve-tips-infographic/`。為避免整頁文字投影片貼成大圖,只保留 3 張(X 貼文封面、車內目標示意、雙 AI 推翻示意),其餘文字已轉寫到正文。
- 原文:`addyosmani.com/blog/hand-claude-code-bigger-work/` 回 404;Substack `addyo.substack.com/p/how-to-hand-claude-code-bigger-work` 可開,但只得到摘要;X `x.com/addyosmani/article/2136723307953262903` 回 402。
- 社群貼文 `youtube.com/post/UgkxB3bYgVNIGvYucZ6R_wFPHQuoUcHyCI_F` 可開,內容只讀到前段(稱「十二個方法」,但內容被截斷),未能核實。

## 相關筆記

- [[claude-code-team-how-they-work]] — Claude Code 團隊的工作方式(同一團隊脈絡)
- [[claude-code-self-verification-loop-22-rules-osmani-why-qq-20261229]] — Osmani 自我驗證迴圈的另一組整理
- [[claude-code-hooks-complete-guide]] — Stop hook 與自動關卡的基礎
- [[loop-engineering-buzzword-critique]] — 「迴圈」式工程流程的批判

## 來源

- [Addy Osmani:How to hand Claude Code bigger work(Substack,摘要核實)](https://addyo.substack.com/p/how-to-hand-claude-code-bigger-work)
- [Addy Osmani X 貼文(HTTP 402,未讀)](https://x.com/addyosmani/article/2136723307953262903)
- [YouTube 社群貼文(截斷,未能核實)](https://www.youtube.com/post/UgkxB3bYgVNIGvYucZ6R_wFPHQuoUcHyCI_F)
- 使用者於對話中貼上的 10 張圖解(第三方中文整理;其中 3 張已附入正文)
