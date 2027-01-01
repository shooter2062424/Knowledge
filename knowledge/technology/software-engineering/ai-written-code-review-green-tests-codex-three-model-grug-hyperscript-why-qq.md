# AI 寫的程式碼，測試全綠還需要看懂嗎？三檔模型實測與 _hyperscript 共用解析器案例

> **來源**:[為什麼叫QQ / Why QQ 影片](https://www.youtube.com/watch?v=7rfoVr-CPgY) · 頻道「為什麼叫QQ / Why QQ」 · 上傳日期 2026-12-27 · 長度 6:56
> **逐字稿取自 YouTube 字幕(官方 zh-Hans,含時間)**。本筆記的實驗數字全部來自影片作者自己的跑分,標為「作者自報」;可獨立查證的部分以一手來源核對(見附錄)。

## 重點整理

- **核心主張**:AI 產生的 PR 即使測試全綠,也不代表安全。影片的論點是「改動範圍」與「被改動的函式還有誰在用」比測試結果更能預測風險。
- **案例一(三檔模型)**:同一個 `_hyperscript` bug,三檔模型都修好且測試全綠,但 token 用量差很多(作者自報:M2 中位數約 103 萬,M1 不到 20 萬),而且 M2 多改了共用的 `parser.js` 與 `tokenizer.js`。
- **案例二(共用解析器)**:`fetch URL as JSON` 與 `go to URL as string` 都會呼叫同一個讀網址函式 `parseURLOrExpression()`,`as` 的歸屬在這裡容易搞混。影片說 M1、M3 的修法是在 `fetch` 自己的解析路徑裡「臨時攔截」`as`;我們在原始碼中確認了這個機制(見下節)。
- **案例三(45 輪演化)**:作者自報在一個收銀系統的 5 次需求變更中,M1 跑了 3 組起點 × 各 15 次(共 45 輪)零回歸;其結論是「邊界清楚 + 測試網夠強,就能放心交給 AI」。
- **合併前三個問題**:①被改的函式還有誰在用?②哪些隱性規則不能碰?③能不能立刻想出一個反例,說明哪個功能最先壞?

## 實驗與機制

### 實驗一:全綠背後的共用解析器

影片的第一個實驗在 Codex CLI 上重現 `_hyperscript` 的一個 bug,比較三檔模型。作者自報的數字(畫面截圖來自影片本身):

![三檔模型單次修復中位數 token(影片 2:15 畫面,作者自報)](assets/ai-written-code-review-green-tests-codex-three-model-grug-hyperscript-why-qq/token-chart-2-15.png)

*圖一:影片 [2:13] 附近的圖表。M1 `gpt-6.3-astra` 19.7 萬、M3 `gpt-6.1-terra` 56.8 萬(2.9 倍)、M2 `gpt-6.2-sol` 103.1 萬(5.2 倍)。三組都是 3/3 全綠。[2:13](https://www.youtube.com/watch?v=7rfoVr-CPgY&t=123s)*

影片的解釋是:M2 把手伸進共用的解析器(`parser.js`、`tokenizer.js`),改動範圍是 M1 與 M3 的兩倍(兩檔對四檔)。[2:48](https://www.youtube.com/watch?v=7rfoVr-CPgY&t=158s)、[3:52](https://www.youtube.com/watch?v=7rfoVr-CPgY&t=222s)

### 機制:`as` 與 `parseURLOrExpression()`

影片的關鍵畫面是共用解析函式:

![fetch 與 go to 共用 parseURLOrExpression(影片 3:27 畫面)](assets/ai-written-code-review-green-tests-codex-three-model-grug-hyperscript-why-qq/shared-parser-3-27.png)

*圖二:影片 [3:24] 附近的示意圖。`fetch URL as JSON` 與 `go to URL as string` 都經過 `parseURLOrExpression()`。[3:24](https://www.youtube.com/watch?v=7rfoVr-CPgY&t=194s)*

我們 shallow clone 了 `bigskysoftware/hyperscript`(快照提交時間 2026-10-23),只讀原始碼、讀完即刪。確認到的結構如下:

- `parseURLOrExpression()` 定義在 `src/core/parser.js`,由 `fetch`(`basic.js`)、`go`(`basic.js`)、`eventsource.js`、`socket.js` 共用。
- `FetchCommand.parse` 先 `pushFollow("as")` 再呼叫共用函式,解析完 `popFollow()`。也就是說,URL 解析時遇到 `as` 會停下來,不會把 `as JSON` 吃進 URL。這正是影片說的「臨時攔截、用完還回去」。
- `go` 的同一段程式碼改用 `pushFollow("in")`,註解寫著「same class of bug as fetch's "as"」,防的是 `in new window`。**但目前這份原始碼的 `go` 解析器沒有處理 `as`**,所以影片用「go to URL as string」當作 `as` 衝突的例子,在這個快照中無法直接對應,標為未能核實(可能是舊版行為,也可能是影片簡化)。

```mermaid
flowchart TD
  A["fetch URL as JSON"] --> P["FetchCommand.parse"]
  B["go to URL in new window"] --> G["GoCommand.parse"]
  P --> F1["pushFollow('as')<br/>URL 解析時暫時擋住 as"]
  G --> F2["pushFollow('in')<br/>擋住 in new window"]
  F1 --> U["parseURLOrExpression()<br/>共用讀網址函式"]
  F2 --> U
  U --> R["回傳 URL 字串"]
  F1 --> C["popFollow() 後才解析 as JSON 轉換"]
```

*圖三:依上面原始碼整理的呼叫關係。`go` 的分支依據快照原始碼畫出,並未包含 `as`。*

### 實驗二:45 輪演化(作者自報)

影片第二個實驗是收銀系統的重構演化,起點有三種架構(分層純函數、單檔直接計算、策略註冊表),每組 15 次,共 45 輪,每組都要連續承接 5 次需求變更(會員折扣、折上折、按比例退款、跨店滿減、明細收據)。

![45 輪錄屏:45/45 全綠通過、0 回歸錯誤(影片 4:51 畫面,作者自報)](assets/ai-written-code-review-green-tests-codex-three-model-grug-hyperscript-why-qq/45-rounds-recording-4-51.png)

*圖四:影片 [4:51] 的錄屏畫面,左上角顯示「45 / 45 全綠通過 · 0 回歸錯誤」。[4:51](https://www.youtube.com/watch?v=7rfoVr-CPgY&t=281s)*

![三組架構的 token 中位數(影片 5:24 畫面,作者自報)](assets/ai-written-code-review-green-tests-codex-three-model-grug-hyperscript-why-qq/exp2-token-chart-5-24.png)

*圖五:影片 [5:24] 附近的圖表。分層純函數 30.8 萬、單檔直接計算 32.6 萬、策略註冊表 33.9 萬,三組都是 15/15 零回歸。標題寫「暴降約 35%」,但副標題寫「較上代省近四成」,兩者不一致,而且圖上沒有上一代模型的數字。[5:13](https://www.youtube.com/watch?v=7rfoVr-CPgY&t=303s)*

影片的推論是:當模組邊界清楚、兼容條件都寫進測試,AI 就能穩定地接住變更。這個推論只在「邊界清楚 + 測試網強」時成立;實驗一的 `parser.js` 共用結構正好是反例。

## 合併前三個問題

影片最後給的檢查表,我們照它的邏輯整理成可以直接用的版本:

1. **被改的函式還有誰在用?** 不是只看 diff 裡的呼叫點,要搜全倉庫。例如 `parseURLOrExpression` 在 hyperscript 裡有 6 處呼叫(fetch、go、eventsource、socket)。
2. **有哪些隱性規則不能碰?** 例如 `as` 在 fetch 裡靠 `pushFollow` 保護,這種「看不出來但不能動」的約定,通常只存在於註解或舊 issue 裡。
3. **能不能立刻想出反例?** 問自己:如果這裡改壞了,哪個命令會先壞?`go to URL in new window` 會不會被影響?

## 應用案例

**案例:審查一個 AI 產生的 PR,標題是「修復 fetch 的 as JSON 解析錯誤」,改了 `parser.js` 一行、測試全綠。**

檢查步驟(可直接貼進 PR 模板):

```text
[ ] 1. 列出 diff 裡被修改的函式與檔案;若涉及共用函式,用 grep 找出所有呼叫點
        例:grep -rn "parseURLOrExpression" src
            -> basic.js:576 (fetch)、basic.js:965 (go)、eventsource.js:121、socket.js:53
[ ] 2. 每個呼叫點都要說明修改後的行為;若只有一個呼叫點受益,另一個要有測試
[ ] 3. 檢查 pushFollow / popFollow 是否成對;被改動的 follow token 是否還會被其他命令需要
[ ] 4. 反例:寫一個 `go to URL in new window` 與 `fetch URL as JSON` 的組合測試
[ ] 5. 若 diff 超出原本 bug 的檔案範圍(例如動到 tokenizer),要求 AI 說明為何需要,否則退回
```

這個流程的重點不是測試綠不綠,而是確認改動範圍與 bug 範圍一致。影片裡的 M2 就是「修一個邊角 bug,卻改了整個系統的共用層」。

## 附錄:查證紀錄

| 影片主張 | 判定 | 依據 |
|---|---|---|
| (1) Carson Gross 寫了 "Grug Brained Developer" 文章,大意是邊界隨時間浮現、先不要過早抽象 | 部分核實 | [grugbrain.dev](https://grugbrain.dev/) 經 WebFetch 取得摘要(作者為 Carson Gross;內容含「等到邊界清楚再拆分」)。全文因來源拒絕逐字轉載而未能直接讀取;標題與發表日期在頁面上未見到。 |
| (1b) 作者在自己的專案 _hyperscript 中踩過 bug | 未能核實 | 摘要未提到這個故事。原始碼中 `basic.js` 有註解「same class of bug as fetch's "as"」,顯示過去有同類修正,但無法確認影片的敘述。 |
| (2) `fetch URL as JSON` 與 `go to URL as string` 共用讀網址的程式碼 | 部分核實 | 原始碼確認 `parseURLOrExpression()` 被 fetch、go、eventsource、socket 共用(快照 2026-10-23)。但目前 `go` 的解析器不處理 `as`,影片的 `go ... as string` 例子在此快照中無法對應。 |
| (2b) fetch 在解析 URL 時臨時攔截 `as`,用完還回去 | 已核實 | `FetchCommand.parse` 在共用函式前後呼叫 `pushFollow("as")` / `popFollow()`。 |
| (3) Codex CLI 版本為 0.180.0 | 已核實(版本存在) | `gh release view rust-v0.180.0 --repo openai/codex`:name `0.180.0`,publishedAt 2026-12-23,非 prerelease。 |
| (3b) 實驗確實使用 0.180.0 | 未能核實 | 只能從影片畫面與旁白得知,無法由外部驗證。作者自報。 |
| (4) 模型名稱 gpt-6.3-astra(M1) | 已核實 | [OpenAI 官方發表頁](https://openai.com/index/introducing-gpt-6-3-astra/) 本文寫明「in the API as `gpt-6.3-astra`」。 |
| (4b) 模型名稱 gpt-6.2-sol(M2)、gpt-6.1-terra(M3) | 未能核實 | 官方發表頁本文未提到 gpt-6.2-sol 或 gpt-6.1-terra;[開發者模型頁 gpt-6-astra](https://developers.openai.com/api/docs/models/gpt-6-astra.md) 只列出 `gpt-6-astra`;猜測的 gpt-6-1-terra 頁面回 404(不再重試)。搜尋摘要中有 GPT-6.1 Terra 的描述,但未讀到官方頁正文。 |
| (4c) 中位數 token:M1 不到 20 萬、M2 約 103 萬 | 作者自報 | 影片圖表:M1 19.7 萬、M2 103.1 萬、M3 56.8 萬(影片 2:15 畫面)。 |
| (4d) M2 約為 M1 的 5 倍 token | 作者自報 | 圖表標示 5.2 倍。 |
| (4e) M2 耗時約 3 倍 | 未能核實 | 圖表只列 token;「3 倍」出現在旁白,但在畫面上沒有對應數字。旁白中的 2.9 倍是 M3 的 token 比值,不是時間。 |
| (4f) M2 改了 4 個檔案、M1/M3 改了 2 個 | 作者自報 | 影片旁白;無法由外部驗證。 |
| (4g) M2 改了 `parser.js` 與 `tokenizer.js` | 作者自報 | 影片旁白;原始碼結構支持「這兩檔是共用層」的論點,但無法證明 AI 的實際 diff。 |
| (5) 45 輪、零回歸,M1 處理五次需求變更 | 作者自報 | 畫面:錄屏「45/45 全綠通過 · 0 回歸錯誤」;圖表 15/15 三組。 |
| (5b) 相較於舊模型 token 與時間省約 35% | 作者自報 | 圖表標題寫 35%,副標題寫「近四成」,兩者不一致;圖上沒有舊模型的數字。 |
| (6) 三個合併前問題 | 作者觀點 | 屬於建議,非可驗證的事實。 |

## 相關筆記

- [[gpt-6-astra-token-efficiency-and-harness]](同一批模型的 token 效率與 harness 討論,可對照 token 數字)
- [[gpt-6-3-astra-yuanmingyuan-blender-24h-critic-subagents-khazix-sanshao]](GPT-6.3 Astra 的另一組實測)
- [[all-code-is-slop-lauren-tan-deterministic-checks-agent-alchemist]](AI 程式碼需要確定性檢查的論點)
- [[ai-coding-fragile-codebase-merz-needle-in-repo-dora-why-qq]](脆弱程式庫中 AI 寫碼的風險)
- [[vibe-coding-security-threat-modeling]](AI 寫碼的安全威脅建模)
- [[cross-model-review-claude-codex-harness]](跨模型 review 的做法)
- [[flask-armin-ronacher-ai-architecture-snapshot-gate-why-qq-20261231]](同頻道:Armin Ronacher 年底認錯與快照門禁實驗,延伸「Mock 全綠不等於安全」)

## 來源

- 影片:[為什麼叫QQ / Why QQ — AI写的代码，人还有必要看懂吗？新版Codex三档模型54轮实测与真实录屏](https://www.youtube.com/watch?v=7rfoVr-CPgY)
- Carson Gross, Grug Brained Developer:[https://grugbrain.dev/](https://grugbrain.dev/)
- _hyperscript 原始碼:[https://github.com/bigskysoftware/hyperscript](https://github.com/bigskysoftware/hyperscript)
- Codex release rust-v0.180.0:[https://github.com/openai/codex/releases/tag/rust-v0.180.0](https://github.com/openai/codex/releases/tag/rust-v0.180.0)
- Codex releases 列表:[https://github.com/openai/codex/releases](https://github.com/openai/codex/releases)
- OpenAI 發表頁 GPT-6.3 Astra:[https://openai.com/index/introducing-gpt-6-3-astra/](https://openai.com/index/introducing-gpt-6-3-astra/)
- OpenAI 開發者模型頁 GPT-6 Astra:[https://developers.openai.com/api/docs/models/gpt-6-astra](https://developers.openai.com/api/docs/models/gpt-6-astra)
