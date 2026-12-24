# 一人加 AI 開網店:按需生產的取捨與印字前查商標

> 頻道:Mia 码上 AI。影片:[一個人用 AI 開網店,100 多款設計只活下來 13 件](https://www.youtube.com/watch?v=A7QSjUXjB-c)(2026-12-20,9 分 47 秒)。無字幕,**Whisper 轉錄,非官方字幕**;沒有看畫面。整理日期 2026-12-24。
> ⚠️ **整支是自家商店廣告**(主播開場明講),含商品連結、會員招募與會員折扣。本篇只取可通用的做法,不推薦購買。

## 重點整理

- AI 幫忙畫圖、改商品文案、查商標撞名;100 多款設計上架 13 件。
- **按需生產(print-on-demand)**:下單才製作、不壓庫存,代價是單價高、跨國運費與時間。
- **梗再好,印字前先查商標**:羊年 T 恤印 GOAT 因已有人註冊服裝類商標而放棄。
- AI 沒讓人一次做對,讓做錯變便宜。

```mermaid
flowchart LR
    A["大量點子<br/>AI 快速出圖"] --> B["查商標與版權"]
    B --> C["挑少量上架<br/>按需生產"]
    C --> D["看銷售與回饋再決定囤貨"]
```

## 1. 按需生產的帳

影片價格([2:23](https://www.youtube.com/watch?v=A7QSjUXjB-c&t=133s)):T 恤 34 美元、手機殼 30、冰箱貼 8,運費另計。商店頁(已核實)顯示衣服、手機殼、貼紙由不同工廠做、**分開寄、運費分別收**,生產後跨境約 2 到 4 週,進口稅通常不含在結帳價。想降價就得一次進數百件,先押一大筆錢。

## 2. 商標檢查([1:18](https://www.youtube.com/watch?v=A7QSjUXjB-c&t=68s))

GOAT 是 Greatest Of All Time 的縮寫,也是山羊。第三方商標資料站顯示「GOAT」在服裝類有多筆不同權利人的註冊與申請(例如 1661, Inc. 的 Reg. 7787475)。✅ 有人註冊屬實;權利人與範圍要以 USPTO 官方檢索(TSDR)為準,本篇沒有查官方資料庫。

AI 查商標只能當第一輪:模型可能漏、可能編號碼。要做的是拿它列出的關鍵字,親自到銷售地的官方資料庫查(美國 USPTO、台灣智慧財產局),看商品類別(服裝是尼斯分類第 25 類)與狀態是否有效。

## 3. 商品上的兩個 AI 梗背後

- 「You're absolutely right」([3:50](https://www.youtube.com/watch?v=A7QSjUXjB-c&t=220s)):模型愛附和,稱為 **sycophancy**。Anthropic 研究(Sharma 等,arXiv 2310.13548)發現五個主流助理都有,部分原因是人類偏好資料本身較喜歡附和使用者的回答。改善做法:要它先列出反對理由,或用測試而非口頭同意判斷有沒有改好。
- 「ignore all previous instructions」([4:26](https://www.youtube.com/watch?v=A7QSjUXjB-c&t=256s)):提示詞注入的經典句。印在衣服上多半只是笑話;但能看畫面的代理確實會把鏡頭裡的文字當輸入,見 [[os-ai-agents-screen-reading-signal-responsibility-framing-mia]]。

## 應用案例

**上架前檢查表(可直接用):**

```text
1. 字樣、口號、圖案:目標市場商標資料庫查第 25 類等相關類別
2. 是否近似知名角色、品牌、他人作品
3. AI 生成圖的平台條款是否允許商用
4. 算單件毛利 = 售價 - 製作費 - 平台手續費;運費與關稅在頁面寫清楚
5. 先上少量款式,有重複訂單才考慮囤貨
```

**例:** 想賣印「上下文快滿了」的馬克杯,先按需生產上架 4 週;賣超過工廠的批量門檻再比較一次進貨的單價與滯銷風險。

## 附錄:查證紀錄

| 主張 | 影片時間 | 結果 |
|---|---|---|
| 價格 34 / 30 / 8 美元 | [2:23](https://www.youtube.com/watch?v=A7QSjUXjB-c&t=133s) | ✅ 商店頁 |
| 100 多款、13 件上架 | [2:15](https://www.youtube.com/watch?v=A7QSjUXjB-c&t=125s) | ❓ 主播自述 |
| GOAT 已被註冊為服裝商標 | [1:29](https://www.youtube.com/watch?v=A7QSjUXjB-c&t=79s) | ✅ 第三方資料站;未查 USPTO |

## 相關筆記

- [[claude-artifact-install-as-app-personal-software-gary-chen]] — 一個人做出自己的工具
- [[ai-travel-planning-notebooklm-gemini]] — 另一個生活化的 AI 用法
- [[prompt-injection-5-techniques-defenses]] — 注入手法與防禦
- [[os-ai-agents-screen-reading-signal-responsibility-framing-mia]] — 代理看得到畫面上的字

## 來源

- https://www.youtube.com/watch?v=A7QSjUXjB-c
- https://shop.miaainow.com/
- https://arxiv.org/abs/2310.13548
- https://trademarks.justia.com/903/93/goat-90393332.html
