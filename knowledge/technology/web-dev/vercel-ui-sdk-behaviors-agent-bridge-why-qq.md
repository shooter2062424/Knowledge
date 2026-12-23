# Vercel UI SDK:把互動行為拆成積木,再給 Agent 一條直接操作介面的通道(Why QQ)

> **來源影片:** Why QQ(為什麼叫 QQ)〈[AI 都会写 UI 了,Vercel 却开始重写组件库](https://www.youtube.com/watch?v=HNF1Ch35uno)〉,8:55,2026-11-24。影片沒有字幕,逐字稿以 CPU 版 Whisper(`large-v3-turbo`)轉錄,非官方字幕;時間點連結提前 10 秒。轉錄裡的「Verso」「SALNET」「Payden」「聊天矿」等依上下文與原始碼**推定**為 Vercel、Sonnet、`data-agent-hidden`、「聊天框」。
> **立場:** 影片無業配聲明。
> **查證做法:** shallow clone `vercel-labs/ui`(commit 616d49c,2026-12-22,`@ui-sdk/core` 0.1.0-beta.26),讀 README、agents 與 permissions 文件、`benchmarks/agent/README.md`;**只讀不執行**,讀完刪除。

## 重點整理

- UI SDK 不是又一套視覺元件,而是把鍵盤導覽、焦點、選取、彈窗、拖放和對應的 ARIA 放在 `@ui-sdk/core`,再用 adapter 接 React、Vue、Svelte、Solid、Web Components(現在 repo 另有 Angular)。目前仍是 beta。
- **Agent Bridge** 讓已接入的元件直接提供狀態與可用操作(`snapshot`、`query`、`act`),Agent 不必反覆從 DOM 猜。
- 官方基準的省錢效果**來自 bridge,不是元件庫本身**:同一個 ui-sdk 畫面改用瀏覽器工具,和 Base UI 差不多。
- 頁面上的標記(`data-agent-confirm` 等)**不是安全邊界**,伺服器端仍要驗身分與授權。

## 1. 兩層抽象([0:57](https://www.youtube.com/watch?v=HNF1Ch35uno&t=47s))

```mermaid
flowchart TD
    A["行為 behaviors<br/>焦點、選取、彈窗、拖放"] --> B["definePrimitive<br/>state、api、slots"]
    B --> C["createParts 接到框架"]
    C --> D["React、Vue、Svelte<br/>Solid、Web Components、Angular"]
    B --> E["Agent Bridge<br/>snapshot、query、act"]
    E --> F["allow 回呼與 change 回呼"]
```

- 行為舉例([1:14](https://www.youtube.com/watch?v=HNF1Ch35uno&t=64s)):`createRovingFocus`(一組控件只占一個 Tab 停靠點,內部用方向鍵)、`createTypeahead`(依輸入文字找選項)、`createPopup`(單層開關與焦點復原)。可以只借其中的鍵盤導覽,不必整套採用。
- `definePrimitive` 把 state、API、slots 放在一起,輸入事件和清除按鈕走同一個修改方法,有清楚的單元測試邊界([1:52](https://www.youtube.com/watch?v=HNF1Ch35uno&t=102s))。
- 跨框架共用的是底層行為與部件定義,生命週期、更新與 SSR 仍由 adapter 處理,不是把 React 元件翻譯成 Vue([2:37](https://www.youtube.com/watch?v=HNF1Ch35uno&t=147s))。
- 官方附 Agent skill:`npx skills@latest add vercel-labs/ui --skill ui-sdk`([3:30](https://www.youtube.com/watch?v=HNF1Ch35uno&t=200s))。

影片引官方「50 多個行為」;我看到的文件行為頁是 43 個左右(含總覽類頁面),**50+ 未能核實**(頁面數不等於行為數)。

## 2. Agent Bridge 與基準

### 影片數字(11 月中的版本)與現行官方數字

| 組合 | 影片([5:08](https://www.youtube.com/watch?v=HNF1Ch35uno&t=298s),稱 11/15 測試) | 現行 repo(2026-11-24 測試) |
|---|---|---|
| Base UI + 瀏覽器工具 | 17 次呼叫、53 秒、約 0.139 美元 | 17 次、56 秒、0.138 美元 |
| ui-sdk + Agent Bridge | 7 次、31 秒、約 0.044 美元 | **2 次、13 秒、0.021 美元** |
| ui-sdk + 瀏覽器工具(對照) | 17 次、56 秒、約 0.14 美元 | 17 次、59 秒、0.140 美元 |

影片的數字**已過時**(官方後來重跑,差距更大)。條件:單一任務(專案設定畫面:改名、改可見度、改成員權限、移除成員、改通知、存檔),每列三次取中位數,Sonnet 透過 Claude Code;影片提醒不能推廣到所有網站([5:46](https://www.youtube.com/watch?v=HNF1Ch35uno&t=336s))。這是廠商自家基準。

- 改值走元件自己的 API 與 callback,並標記 `source: "agent"`([4:45](https://www.youtube.com/watch?v=HNF1Ch35uno&t=275s))。**一般 HTML 不會自動進清單**([4:51](https://www.youtube.com/watch?v=HNF1Ch35uno&t=281s))。
- `act` 回報成功後仍建議重新 `snapshot` 確認,再核對儲存 API 與業務結果;元件狀態改了不等於後端寫入([4:53](https://www.youtube.com/watch?v=HNF1Ch35uno&t=283s))。

## 3. 權限與可見性(官方文件已核實)

| 機制 | 效果 |
|---|---|
| `allow` 回呼 | 決定哪些動作可執行;回 `false` 時 `act` 回 `ok: false` 並停止,**之前的步驟已生效** |
| `data-agent-confirm="說明"` | 需要人確認;沒有 `allow` 時按下去直接失敗 |
| `data-agent-hidden` | 整塊不出現在 `snapshot` 與 `query`(但變更仍進 `observe`,方便自己記錄) |
| `data-agent-secret` | 值顯示為 `[redacted]`,Agent 仍可輸入;密碼、卡號、一次性代碼欄位預設視為機密 |
| `details.cancel()` | 在 change 回呼裡拒絕某個值 |

⚠️ 最容易漏的坑([6:07](https://www.youtube.com/watch?v=HNF1Ch35uno&t=357s)):**自己寫的 `allow` 無條件回 `true`,等於替使用者按下所有確認**,官方文件也明寫這點。`allow` 只管動作,看不見要靠 `data-agent-hidden`。

實驗性的 `createHistory`、`stageChanges` 可記錄與還原控件值([6:40](https://www.youtube.com/watch?v=HNF1Ch35uno&t=390s)),但改的是真實畫面,不是沙盒;已送出的網路請求、已刪的資料庫紀錄不會跟著復原。

## 4. 測試與採用

- Testing 工具可查常見互動模式(Tabs 方向鍵、Dialog 的 Escape 與關閉後焦點復原、ARIA 關係、SSR)([6:59](https://www.youtube.com/watch?v=HNF1Ch35uno&t=409s)),**通過不代表整站無障礙合格**,仍要在瀏覽器用真實鍵盤與螢幕閱讀器驗。
- 不必急著把 Radix、Base UI、React Aria 全換掉;挑一個自訂互動重、Agent 常操作的區域小範圍試,比較維護成本、無障礙、任務正確率與呼叫成本([7:31](https://www.youtube.com/watch?v=HNF1Ch35uno&t=441s))。

## 應用案例

- **內部後台讓 Agent 代操作:** 先只接「專案設定」這一頁;`allow` 僅放行 `setValue`,刪除成員、付款類按鈕加 `data-agent-confirm`,API Token 欄位加 `data-agent-secret`;伺服器端照樣做權限與稽核。
- **驗收 Agent 寫的元件:** 把「搜尋無結果、焦點去哪、怎麼用鍵盤退出」寫進需求([3:50](https://www.youtube.com/watch?v=HNF1Ch35uno&t=220s)),不要只看截圖。
- **自己做基準:** 照官方做法保留「同一畫面、瀏覽器工具」對照組,才分得出是元件庫還是操作通道帶來差異。
- **看板動態介面(影片的構想,非 SDK 現成功能,[8:04](https://www.youtube.com/watch?v=HNF1Ch35uno&t=474s)):** Agent 用受控工具取資料、從審核過的元件白名單產生 UI schema、React 渲染;白名單、資料權限、預覽確認與業務回滾都要自己做。

## 附錄:查證紀錄

- 已核實(repo):adapter 清單、安裝與 skill 指令、bridge 三工具與 `source: "agent"`、權限標記行為、基準條件與現行數字。
- 需修正:影片基準 7 次/31 秒/0.044 美元為舊版結果,現行 README 為 2 次/13 秒/0.021 美元;framework 清單現為六種。
- 未能核實:11/12 發布日(二手報導有 13 日之說)、11/15 版基準原始數字(shallow clone 看不到歷史)、「50 多個行為」。

## 相關筆記

- [[modern-web-guidance-chrome-agent-skill-why-qq]] — 用 skill 讓 Agent 寫出符合現行標準的前端
- [[brainless-shadcn-registry-fake-claude-code-ui]] — 另一種元件分發方式
- [[molmoweb2-ollama-local-browser-agent-benchmark-why-qq]] — 瀏覽器 Agent 靠看畫面操作的另一條路
- [[mcp-2026-07-28-stateless-rewrite]] — Agent 呼叫工具的協定面
- [[skill-evaluation-four-layer-checklist-google-qq]] — skill 與 Agent 行為怎麼驗收
- [[bun-1-5-aot-compile-vs-jit-why-qq]] — 同頻道:JS 工具鏈的另一次大改版

## 來源

- 影片:https://www.youtube.com/watch?v=HNF1Ch35uno (Why QQ,2026-11-24;Whisper 轉錄)
- Repo:https://github.com/vercel-labs/ui ,文件:https://ui-sdk.dev/docs
- 二手報導(僅搜尋摘要):https://www.marktechpost.com/2026/11/13/vercel-ui-sdk-agent-ui-behaviors/
