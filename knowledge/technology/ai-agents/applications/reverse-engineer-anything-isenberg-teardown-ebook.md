# 用 AI Agent 逆向拆解任何東西:Greg Isenberg 免費電子書(2027 版)與 REA 工具

> 來源:@gregisenberg 原帖整理的免費電子書《如何用 AI Agent 逆向拆解任何東西》(2027 版,共 10 頁)。使用者提供**全部 10 頁**(第 8 頁於 2026-12-28 補上)。
> 書中提到的工具 REA 已用網路查證(見附錄)。

## 重點整理

- 核心主張:**只要你看得見,Agent 就能拆開它,並告訴你它為什麼有效**。書中把這件事叫「逆向拆解」(teardown)。
- 工具 REA(Reverse Engineer Anything)讓編程 Agent 讀取公開可見的產品,逐一說明功能怎麼運作。書中認為這讓拆解成本趨近於零。
- 全書只教**兩種深度**:
  1. **看**:任何人都看得到的東西,如介面、定價、廣告、評價。
  2. **用**:以付費用戶身份實際使用產品,看它一步步怎麼運作。
- 第三層(打開產品的文件、程式碼)書中**不教**,作者認為很少需要。
- 安全做法:每條發現都標來源,猜測標成「推斷」,**不複製**代碼、文字、圖示或設計。
- 「乾淨室」流程:一個 Agent 研究、另一個全新會話只依據規格說明來建造,從不接觸原產品。
- 線上 / 線下:線上是陌生人能看到的東西;線下是信任、數據、權利、經驗與社區等難以複製的部分。書中主張優勢應放在線下。

## 全書結構

| 章 | 主題 | 重點 |
| --- | --- | --- |
| 1 | 全書濃縮圖 | 上一行是看得見的(會被複製),下一行是價值轉移的地方 |
| 2 | 為什麼現在行得通 | 逆向工程成本降到接近零;粗糙仿製品也能吸引大量關注 |
| 3 | 兩種深度 | 看 vs 用;第二層何時進入 |
| 4 | 搭好拆解 Agent | 資料夾結構與三條規則 |
| 5 | 工具箱 | MCP、skill、公開資料庫,按深度分類 |
| 6 | 拆解一個功能 | 五步驟:挑功能 → 收集 → 貼標籤 → 寫規格 → 按規格建造 |
| 7 | 拆解內容 | 找出爆款的結構,不照抄文字與畫面 |
| 8 | 拆解轉化漏斗 | 七個公開地方;每週檢查;Pawbook 怎麼找出對手沒有的郵件 |
| 9 | 五個可直接複製的提示詞 | 每個提示詞只做一件事 |
| 10 | 什麼看得見,什麼看不見 | 線上 / 線下對照表與快速測試 |

## 全書濃縮圖

![第 1 頁:全書濃縮成一張圖](assets/reverse-engineer-anything-isenberg-teardown-ebook/p01.jpg)

*第 1 頁。上排是看得見、會被複製的東西;下排是價值轉移的地方。*

## 方法流程

```mermaid
flowchart LR
    A["挑一個功能"] --> B["收集你能看到的東西"]
    B --> C["給每條發現貼標籤"]
    C --> D["用你自己的話寫規格說明"]
    D --> E["按規格說明來做"]
    C -.標籤.-> L1["看到的"]
    C -.標籤.-> L2["推斷的"]
    C -.標籤.-> L3["未知的"]
```

![第 6 頁:拆解一個功能的五個步驟與兩個房間](assets/reverse-engineer-anything-isenberg-teardown-ebook/p06.jpg)

*第 6 頁。五個步驟,以及「乾淨室」的兩個會話。*

## 兩種深度與成本

![第 3 頁:兩種深度與研究樣本](assets/reverse-engineer-anything-isenberg-teardown-ebook/p03.jpg)

*第 3 頁。書中提到 Nick Saraev 讓 Claude 重建同一個 Mac 應用兩次,一次用 REA、一次不用,兩者都能用,只是速度不同。*

書中估計,研究兩個競品的主要花費是**註冊各自的產品**,而不是 Agent 本身的聊天費用。

## 為什麼粗糙的仿製品也有人看

![第 2 頁:成本與 REA 星標走勢](assets/reverse-engineer-anything-isenberg-teardown-ebook/p02.jpg)

*第 2 頁。書中列出 2026 年 10 月的 REA GitHub 星標走勢(單位:千),實際數字以 GitHub 當下為準(見附錄)。*

書中的論點:一個帶 Agent 的小團隊能重建知名軟體裡看得見的部分,人們一旦相信這點,就會問「公司還有什麼看不見的」。

## 工具箱與 skill

![第 5 頁:按深度劃分的工具箱](assets/reverse-engineer-anything-isenberg-teardown-ebook/p05.jpg)

*第 5 頁。書中列出 Playwright MCP、Chrome DevTools MCP、Firecrawl、各家廣告資料庫、Wayback Machine、Whisper,以及你自己的 skill 文件。工具清單截至 2026 年 12 月,書中提醒會過時。*

書中示範的 skill 規則:先讀 target.md 與 findings.md、每條發現寫來源、猜測標「推斷」、不複製任何東西、只用顧客看得到的內容。

## 資料夾與三條規則

![第 4 頁:拆解資料夾結構與三條規則](assets/reverse-engineer-anything-isenberg-teardown-ebook/p04.jpg)

*第 4 頁。資料夾包含 target.md、evidence/、findings.md、spec.md、ours.md。三條規則:每條發現寫來源、猜測要標明、不照搬代碼、文字、圖示或設計。*

## 內容拆解

![第 7 頁:拆解內容的結構](assets/reverse-engineer-anything-isenberg-teardown-ebook/p07.jpg)

*第 7 頁。書中建議找出自己領域裡表現最好的 20 條帖子(播放量至少達到帳號平時的 5 倍),把每條的開頭三秒、承諾、結構、轉折、評論記成表格,再找出超過一半共有的結構。*

注意:書中的示範是虛構的寵物美容品牌 Pawbook,並非真實案例。

## 拆解轉化漏斗

![第 8 頁:拆解轉化漏斗與七個公開地方](assets/reverse-engineer-anything-isenberg-teardown-ebook/p08.jpg)

*第 8 頁。書中列出七個公開地方:廣告庫、今昔定價頁(Wayback Machine 可查舊版)、註冊流程、一星與五星評價、招聘信息、幫助文檔與更新日誌,以及用 AI 詢問競品的描述。*

書中的做法:
- 用**真實姓名**註冊最直接的競品,只做真實顧客,不用假帳號、不冒充他人。
- 每週檢查這七個地方,只把**有變化**的內容發給你;沒有變化就保持安靜。
- 把 30 天內的郵件與界面逐一截圖存檔。

書中的虛構示範 Pawbook 註冊了 GroomDesk,發現對手的郵件節奏是第 3 天上手通話、第 7 天折扣、第 14 天之後停發;於是 Pawbook 加上第 21 天的郵件,附上每家沙龍的爽約報告。書中的重點是:**對手可以複製郵件,但複製不了郵件裡的數據**。

## 五個提示詞

![第 9 頁:五個可直接複製的提示詞](assets/reverse-engineer-anything-isenberg-teardown-ebook/p09.jpg)

*第 9 頁。每個提示詞只做一件事;第二個房間只讀 spec.md,不打開原產品。*

## 線上與線下

![第 10 頁:線上 / 線下對照](assets/reverse-engineer-anything-isenberg-teardown-ebook/p10.jpg)

*第 10 頁。快速測試:想像競品明天做出一模一樣的線上內容,價格只有你的一半。如果你的線下優勢(信任、數據、權利、經驗、社區)不見了,那才是生意的全部。*

## 應用案例

- **競品研究**:挑一個你付費使用的工具,只用顧客看得到的東西,寫一頁規格說明,每行標「看到的 / 推斷的 / 未知的」。
- **爆款結構分析**:收集自己領域的 20 條高表現內容,記下開頭、承諾與結構,找出共同模式(不抄文字與畫面)。
- **乾淨室建造**:第一個會話研究產品、寫規格;第二個全新會話只讀規格來做,避免照抄代碼。
- **自我檢視**:用第 10 章的線上 / 線下表格,列出你的生意在線下有哪些難以被複製的東西。

## 附錄:查證紀錄

| 書中說法 | 判定 | 依據 |
| --- | --- | --- |
| REA 是免費工具,2026 年 4 月首次發布 | ✅ 已核實 | GitHub `morluto/rea`(MIT);多篇報導與 LinkedIn 貼文提到 2026 年 4 月 |
| REA 讓編程 Agent(Claude Code、Codex、Cursor)讀取軟體 | ✅ 已核實 | 專案說明;同時支援原生二進位、Electron、APK 等 |
| 2026 年 10 月 REA 星標約 417K(書中圖表) | ⚠️ 需補充 | 不同快照數字不一:GitHub 頁面顯示約 445.8K,InfoQ 報導超過 20 萬,LinkedIn 貼文宣稱超過 30 萬。書中數字不能當固定值 |
| REA 不能保證覆蓋所有格式 | ⚠️ 補充 | 有評論指出不應把名稱理解為「萬能」;也有評論指出它無法解 CAPTCHA |
| 仿製品來自 Codeatic 與 BriefFlash | ❓ 未核實 | 書中引述,未逐一查證 |
| Pawbook 的數字(400 家沙龍、49 美元) | ❓ 虛構示範 | 書中自述為虛構品牌 |
| 第 8 頁的 Pawbook 郵件時程(第 3、7、14、21 天) | ❓ 虛構示範 | 書中自述為虛構品牌,不能當真實數據 |
| Nick Saraev 的 REA 重建實驗 | ❓ 未核實 | 書中轉述 Lucija Tomsic 的整理,未找到原影片 |
| 「乾淨室」是書中提到的方法 | ✅ 符合一般用法 | clean room 是軟體工程常見的隔離實作方法 |

**風險提醒**:搜尋結果提到 REA 有仿冒網站,安裝前只從官方 GitHub、rea.tools 或 npm 套件 `rea-agents` 取得。REA 也能逆向二進位與 APK,受軟體授權與使用條款限制,書中的「拆解」應限於公開可見的功能。

## 相關筆記

- [[mcp-server-first-build-four-pitfalls]] — 自己寫 MCP server 的常見坑
- [[agent-paid-api-cost-guardrails-mcp]] — Agent 使用付費 API 的成本護欄
- [[vibe-coding-security-threat-modeling]] — 用 AI 寫程式時的安全威脅建模
- [[unreal-engine-mcp-claude-game-dev-reality-check]] — 用 agent 操作產品工具的實際水位

## 來源

- Greg Isenberg(@gregisenberg)原帖整理之電子書《如何用 AI Agent 逆向拆解任何東西》(2027 版)。使用者提供全部 10 頁圖片,圖片保留於 `knowledge/technology/ai-agents/applications/assets/reverse-engineer-anything-isenberg-teardown-ebook/`。
- [morluto/rea](https://github.com/morluto/rea)
- [rea.tools](https://rea.tools)
- [InfoQ:Reverse Engineer Anything(2026 年 10 月)](https://infoq.com/news/2026/10/reverse-engineer-anything)
