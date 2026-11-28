# RepoClean:AI 會寫程式卻不會刪程式,最強 Agent 只解決 23%(Why QQ)

> 影片:[AI 会写代码,却不会删代码?最强 Agent 只通过 23%](https://youtu.be/5bs405BZ7J4)|頻道:Why QQ|2026-11-28|9:00(官方字幕,帶時間)
> 論文:arXiv [2611.30350](https://arxiv.org/abs/2611.30350)〈RepoClean: Evaluating Coding Agents on Repository-Level Obsolete Code Cleanup〉,2026-11-23 v1,八位作者(Yuan、Zhou、Huang、Ni、Zhao、He、Li、Ouyang)。**預印本,尚未同行評審。**
> 核實:讀 arXiv 摘要頁與 HTML 全文前 100,000 字元(全文約 126,800 字元,最後約 26,800 字元未讀)。影片數字**逐項與論文表格吻合**,僅一處出處需分清,見 §4。

## TL;DR

- RepoClean 測的是「倉庫已有正確新實作時,Agent 能否找出舊程式、安全刪除、不弄壞現有功能」。
- 七個模型,最好的 GPT-6 Astra **完整解決率 23%**;沒有一個到四分之一。
- Astra 刪除覆蓋率 76.2%、功能恢復率 73.2%,但最後全量測試只有 23% 全過:**找得到、也刪得動,但過不了回歸**。
- **不明確要求清理,刪除覆蓋率掉 28–37 個百分點**:Agent 預設只想把報錯糊掉。

## 1. 題目怎麼造([2:07 起](https://youtu.be/5bs405BZ7J4?t=117))

```mermaid
flowchart TD
    A["GitHub 100 個 Python 專案<br/>超過 1 年、5,000 星以上、有測試"] --> B["翻 Git 歷史<br/>找曾存在、後被刪的舊程式"]
    B --> C["把舊程式插回現行版本<br/>同時保留新實作"]
    C --> D{"原本通過的測試<br/>開始報錯?"}
    D -- "是" --> E["候選清理題"]
    E --> F["最終 34 個專案、200 題<br/>原始 Git 歷史與驗證測試隱藏"]
```

- 每題參考修復平均刪 **256.85 行、15.62 個檔、最多 37 個檔**,涵蓋六個領域。已核實(論文 Table 2)。

## 2. 三個指標([3:12 起](https://youtu.be/5bs405BZ7J4?t=182))

| 指標 | 問的問題 |
|---|---|
| Resolved(完整解決) | 驗證測試全過嗎 |
| Recovery(功能恢復) | 原本報錯的測試修好多少;**弄壞原本正常的測試則歸零** |
| Coverage(刪除覆蓋) | 該刪的參考行刪了多少 |

## 3. 成績([3:48 起](https://youtu.be/5bs405BZ7J4?t=218))

| 模型 | 完整解決率 |
|---|---|
| GPT-6 Astra | 23% |
| DeepSeek-V4.1-Flash | 21.5% |
| GLM-5.3 | 17.5% |
| GPT-6.1 Sol、Kimi K3 | 13.5% |
| Qwen3.8-27B | 9.5% |
| Qwen3.6-35B-A3B | 1% |

全部已核實(論文 Table 3)。Astra 的 76.2% 與 73.2% 同在 Table 3。

## 4. 三個重點發現

1. **指令決定行為**([5:24 起](https://youtu.be/5bs405BZ7J4?t=314)):把「明確清理」換成普通「修功能 Bug」,刪除覆蓋率掉 32.2、37.1、28.2 個百分點,恢復率變化小。✅ 論文 Table 5。影片稱「挑 40 題」,我讀到的段落沒確認題數,**題數未能核實**。
2. **給檔案路徑有幫助,但不是全部**([6:01 起](https://youtu.be/5bs405BZ7J4?t=351)):GPT-6.1 Sol 的 Lite 版從 15% 升到 27.5%。✅ 但出處要分清:15.0% 是 Lite 基線(Table 3),27.5% 是**檔案位置提示**實驗(Table 4),不是上一條的指令實驗。「DeepSeek 刪更全但解決率略降」我沒讀到對應數字,**未能核實**。
3. **拆東牆補西牆**([6:31 起](https://youtu.be/5bs405BZ7J4?t=381)):200 題中 113 題原本至少有一個通過的測試檔(56.5%);七個模型共 115 次功能回歸,其中 72 次發生在「同時修好至少一個失敗測試」時。✅ 論文第 4.4 節。

兩個案例:Jedi 專案 DeepSeek 留下舊方法又多寫恢復方法;explainshell 專案 Kimi 誤刪現役介面,還自己寫測試證明「它不存在」,自測全綠、獨立驗證失敗([7:00 起](https://youtu.be/5bs405BZ7J4?t=410))。✅ 兩案例見論文 Figure 5。

## 5. 影片給的三條鐵律([7:35 起](https://youtu.be/5bs405BZ7J4?t=445))

這是講者的實務建議,不是論文結論:①清技術債獨立成任務,先交候選清單與依據;②先畫依賴、小步提交,盯動態匯入、反射、外部插件介面;③鎖定改前通過的測試為基線,跑回歸、靜態分析、型別檢查,走獨立分支,不能自證安全就交人工審。

## 6. 限制(論文自述)

只涵蓋 Python;以測試判定,測試全過不代表覆蓋所有執行路徑;預印本。我另補:題目由「歷史被刪的程式重新插回」構造,與真實技術債的形成方式未必相同(我的判斷,論文未討論)。

## 應用案例

- **Code review 清單**:AI 提 PR 同時修 Bug 與刪舊碼時,分兩個 PR;刪除的 PR 要附「每一項為何安全」。
- **提示詞**:想讓 Agent 清舊碼就要明講「清除已被取代的舊實作」,否則它只會修到不報錯。
- **驗收**:看「修好幾個測試」不夠,要同時看**回歸數**(本文 72/115 的教訓),參考 [[ai-coding-fragile-codebase-merz-needle-in-repo-dora-why-qq]] 的穩定性觀點。

## 相關筆記

- [[ai-coding-fragile-codebase-merz-needle-in-repo-dora-why-qq]]:AI 寫碼越快系統越脆
- [[all-code-is-slop-lauren-tan-deterministic-checks-agent-alchemist]]:用確定性檢查約束 agent
- [[gpt-6-2-astra-sol-reliability-regression-theo-system-card-why-qq]]:Astra 與 Sol 的可靠度回退
- [[git-for-ai-agents-rubicon-pando-continuity-scion-why-qq]]:agent 與 Git 的配合

## 來源

- 影片:[https://youtu.be/5bs405BZ7J4](https://youtu.be/5bs405BZ7J4)(Why QQ,2026-11-28,官方字幕,帶時間)
- 論文:[https://arxiv.org/abs/2611.30350](https://arxiv.org/abs/2611.30350)、[HTML 全文](https://arxiv.org/html/2611.30350)
- 影片說明欄只列這篇論文;無業配。
