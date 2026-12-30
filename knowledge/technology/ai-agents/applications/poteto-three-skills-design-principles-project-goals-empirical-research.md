# poteto 推文的三個基本技能:design-principles、project-goals、empirical-research 延伸

> 來源:Lauren Tan(@poteto)2026-12-29 上午 3:23 的推文截圖(使用者提供,70.8 萬次查看,X 自動翻譯)。截圖見下方,已存入 `assets/`。
> 查證方式:`git clone --depth 1` `cursor/plugins`(pstack 0.15.51,2026-12-29 的 commit `af458a9`),列出 `pstack/skills/`(60 個資料夾)並讀其中相關的 SKILL.md;另以網路搜尋三個技能名稱。
> ⚠️ **找不到這三個技能的來源**:在 pstack 與網路上都找不到 `design-principles`、`project-goals`、`empirical-research` 這三個名稱。以下是把它們對照到 pstack 中功能相近的技能,**不是原作者的定義**。

![poteto 推文截圖:三個技能與觀點](assets/poteto-three-skills-design-principles-project-goals-empirical-research/tweet-screenshot.jpg)

*推文原文(截圖):作者說新專案用了三個技能,並認為到 2027 年,代理人只需要這三個基本技能就能更自主地工作。*

## 重點整理

- 推文列了三個技能:**/design-principles**(做決策的持久原則)、**/project-goals**(衡量整個專案與子系統成功的標準)、**/empirical-research**(依原則與技能,用實證檢視新需求與想法)。
- 作者的主張:一開始需要持續參與,慢慢完善原則與目標;累積足夠的內容並評估後,模型就會很擅長替你做決策。這是**觀點**,沒有附證據。
- 在 pstack 裡,最接近的對應是 24 個 `principle-*` 技能、`principle-outcome-oriented-execution`、`principle-prove-it-works`、`principle-explain-the-number`、`benchmark-checklist` 與 `interrogate`。
- **缺口**:pstack 沒有「專案層級的成功指標」技能。`project-goals` 這一項在 pstack 裡沒有直接對應,要自己寫。

## 三個技能對照 pstack

```mermaid
flowchart TB
    A["/design-principles<br/>持久的決策原則"] --> A1["principle-* 系列(24 個)"]
    A --> A2["poteto-mode 的非協商原則"]
    B["/project-goals<br/>專案與子系統的成功標準"] --> B1["principle-outcome-oriented-execution<br/>目標終態"]
    B --> B2["principle-prove-it-works<br/>用真實成品驗證"]
    B -.缺口.-> B3["沒有對應的專案指標技能"]
    C["/empirical-research<br/>以實證檢視需求"] --> C1["principle-explain-the-number<br/>數字要先定決策"]
    C --> C2["benchmark-checklist<br/>效能數字的八題檢查"]
    C --> C3["interrogate<br/>只有執行可證明的發現才算數"]
```

| 推文的技能 | pstack 最接近的技能(已讀 SKILL.md) | 相同之處 | 不同或缺口 |
| --- | --- | --- | --- |
| /design-principles | `principle-*`(24 個),`poteto-mode` 的非協商原則 | 用一組持久的原則約束決策 | pstack 的原則是單一原則一個檔,有明確的觸發時機(例如 `principle-prove-it-works` 在完成任務後、宣告完成前使用) |
| /project-goals | `principle-outcome-oriented-execution`、`principle-prove-it-works` | 都以可驗證的終態為準 | 前者偏重遷移與重寫;沒有「整個專案與子系統的成功指標」 |
| /empirical-research | `principle-explain-the-number`、`benchmark-checklist`、`interrogate` | 要求用執行結果,不用推論或自述 | pstack 的檢查偏向效能與審查;沒有「新需求與想法」的研究流程 |

**實際差異**:pstack 的寫法是每個原則都附觸發條件與理由(例如 `principle-explain-the-number` 要求先寫下決策與噪音門檻,再跑實驗)。推文的三個名稱較短,沒有觸發條件,因此要寫成可以執行的技能,就得自己補上「什麼時候用」與「用什麼證據」。

## 觀點的檢驗

推文的主張是「到 2027 年,只需要這三個基本技能」。我們的判斷:

- **可以同意的部分**:原則、目標與實證檢查三件事,在 pstack 裡都有對應的、可執行的技能,說明這三類需求確實存在。
- **無法支持的部分**:「只需要三個」與「模型已經非常擅長替你做決策」沒有證據。pstack 本身有 60 個技能資料夾,作者的三個技能更像是把它們壓縮成三類。
- **需要注意**:「持續參與、逐步完善原則」是人力成本,推文沒有估算。

## 應用案例

把三個概念寫成一個新專案的起手檔(自己寫,不抄推文或 pstack 的內容):

- **原則檔**:一頁,列出 5 到 8 條決策原則,每條附「什麼情況下用」與「違反時的代價」。
- **目標檔**:寫下專案的終態與可以量測的指標;子系統各自一份,並說明它如何影響整體指標。
- **實證檔**:新需求進來時,先寫決策與要證明的結果,再用執行結果驗證;沒有執行結果的說法標為推測。

## 附錄:查證紀錄

| 說法 | 判定 | 依據 |
| --- | --- | --- |
| 推文內容(三個名稱與說明) | ✅ 已核實(截圖) | 使用者提供的截圖 |
| 作者是 Lauren Tan(@poteto) | ✅ 部分核實 | pstack 的 `plugin.json` 的 author 為 Lauren Tan;@poteto 的身分由截圖與 pstack 的 `poteto-mode` 名稱推定 |
| 三個技能在 pstack 中存在 | ❌ 未找到 | `cursor/plugins` 全文搜尋無結果 |
| 三個技能在網路上存在 | ❌ 未找到 | 網路搜尋無結果 |
| pstack 0.15.51 有 24 個 `principle-*` 技能 | ✅ 已核實 | 讀取 repo 資料夾 |
| `principle-prove-it-works` 的內容 | ✅ 已核實 | SKILL.md |
| `principle-explain-the-number` 的內容 | ✅ 已核實 | SKILL.md |
| `benchmark-checklist` 的內容 | ✅ 已核實(開頭段落) | SKILL.md |
| `interrogate` 的內容 | ✅ 已核實(開頭段落) | SKILL.md |
| 「到 2027 年只需要三個基本技能」 | ⚠️ 觀點 | 推文本身,無證據 |
| 推文 70.8 萬次查看 | 截圖顯示 | 截圖 |

## 相關筆記

- [[pstack-poteto-mode-cursor-plugin]] — pstack 的架構、原則與後續更新
- [[all-code-is-slop-lauren-tan-deterministic-checks-agent-alchemist]] — Lauren Tan 的確定性檢查觀點
- [[agent-verification-before-scale-lauren-tan-reaction]] — 人工抽檢與自動合併的反應
- [[ub-mode-uncle-bob-quality-gate-skill-crapper-dryer-mutator]] — 另一個代理品質門禁技能

## 來源

- Lauren Tan(@poteto)推文,2026-12-29 上午 3:23(使用者提供截圖)
- [cursor/plugins(pstack 0.15.51)](https://github.com/cursor/plugins/tree/main/pstack)
- [pstack `poteto-mode` SKILL.md](https://github.com/cursor/plugins/tree/main/pstack/skills/poteto-mode)
- [pstack `principle-prove-it-works` SKILL.md](https://github.com/cursor/plugins/tree/main/pstack/skills/principle-prove-it-works)
- [pstack `principle-explain-the-number` SKILL.md](https://github.com/cursor/plugins/tree/main/pstack/skills/principle-explain-the-number)
