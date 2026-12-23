# Bun 1.5 的 `bun compile`:提前編譯換來啟動與記憶體,穩態吞吐未必贏 JIT(Why QQ)

> **來源影片:** Why QQ(為什麼叫 QQ)〈[Bun 1.5 AOT 真相:内存直降 40%,为何 2.5 秒后跑输 JIT?](https://www.youtube.com/watch?v=XXav_eWWO5M)〉,8:04,2026-12-23。逐字稿為影片的簡體中文字幕(帶時間),未看畫面;時間點連結提前 10 秒。
> **立場:** 說明欄未見業配或聯盟連結。
> **查證做法:** 讀 [Bun 1.5 官方部落格](https://bun.com/blog/bun-v1.5)、GitHub issue [#50824](https://github.com/oven-sh/bun/issues/50824) 與 [#51275](https://github.com/oven-sh/bun/issues/51275)、修正 PR 狀態;shallow + sparse clone `oven-sh/bun`(commit f4d77acea,2026-12-23)讀 `docs/compiler/`。**只讀不執行**,讀完刪除。下列效能數字全是**官方或 issue 回報者自測**,本筆記沒有重跑。

## 重點整理

- `bun compile` 把 TS / JS 與 npm 套件編成原生可執行檔;**執行檔裡沒有 JIT**。官方文件仍標示 **AOT 為實驗性**。
- 官方 Linux x64 基準:Express 首次回應 22 ms(Bun JIT 78 ms、Node 26.15 112 ms),峰值記憶體 53 MiB(88、98)。
- 代價:沒型別的程式、`eval` / `new Function` 可能比 JIT 慢;不能交叉編譯;型別錯誤會讓建置失敗;OpenTelemetry 自動埋點失效。
- 「暖機後輸給 JIT」**只限部分情境**:官方寫 Express 慢 11%、Fastify 慢 20%;但同一張表裡 `node:http` 暖機後仍是 AOT 較省 CPU。

```mermaid
flowchart TD
    Q{"程式的生命週期?"} -->|"短:CLI、serverless、常駐小工具很多份"| A["試 AOT<br/>啟動快、記憶體低"]
    Q -->|"長:高負載服務"| B{"熱路徑是否動態生成程式<br/>或大量無型別?"}
    B -->|"是"| C["留在 JIT<br/>bun compile --no-aot"]
    B -->|"否"| D["兩種都建,同一負載壓測比較"]
```

## 1. 官方數字([0:34](https://www.youtube.com/watch?v=XXav_eWWO5M&t=24s)、[1:20](https://www.youtube.com/watch?v=XXav_eWWO5M&t=70s))

**Claude Code(v2.1.339 改用 AOT,對比 2.1.337):** 記憶體與 CPU 各少 40%、啟動快 20%、執行檔小 22%。macOS 記憶體 135 MiB、-59%。影片有提醒這是官方跨版本自測([1:02](https://www.youtube.com/watch?v=XXav_eWWO5M&t=52s)),版本間其他改動無法排除。

| Linux x64(官方) | bun compile | Bun JIT | Node 26.15 |
|---|---|---|---|
| Express 首次回應 | 22 ms | 78 ms | 112 ms |
| Express 峰值記憶體 | 53 MiB | 88 MiB | 98 MiB |
| Express 暖機 20 秒後,10 萬請求 CPU | 5.1 s | 4.8 s | 8.5 s |
| Fastify 同上 | 4.4 s | 3.6 s | 6.1 s |
| Hono 同上 | 3.7 s | 3.4 s | 6.9 s |
| node:http 同上 | 3.1 s | 3.6 s | 5.1 s |

官方首圖的「快 3.5 倍、省 39% 記憶體、CPU 少 17%」是相對 Bun JIT 的 Express 數字。「記憶體減半」([7:08](https://www.youtube.com/watch?v=XXav_eWWO5M&t=418s))是口語誇大,Express 實際少約四成。

## 2. 型別只拿來優化,不拿來相信([1:54](https://www.youtube.com/watch?v=XXav_eWWO5M&t=104s)、[2:49](https://www.youtube.com/watch?v=XXav_eWWO5M&t=159s))

`bun compile` 先用 `bun check` 做型別檢查,再依型別生成機器碼。型別不會丟例外、也不會轉換值;實際值和型別不符時改走較慢的路徑,結果與 `bun run` 相同。例:`double(n: number)` 收到 `JSON.parse` 出來的字串 `"3"`,照樣回 6。另有 `import type { int32 } from "bun"`,編譯器證明不了值放得下時建置直接失敗。想知道哪一行變慢,用 `bun compile --explain`。

## 3. 三個代價

**(1) 穩態可能被 JIT 追上**([3:22](https://www.youtube.com/watch?v=XXav_eWWO5M&t=192s)、[4:06](https://www.youtube.com/watch?v=XXav_eWWO5M&t=236s))。部落格的 Express 圖標示 Bun JIT 在 2.5 秒追上;這個「2.5 秒」是特定基準、單核、64 連線的結果,不是通則。

**(2) 執行期生成的程式只能直譯**([4:31](https://www.youtube.com/watch?v=XXav_eWWO5M&t=261s))。issue #50824(仍 open)的重現(macOS arm64、1.5.0 canary):`new Function` 迴圈 249 ms,編進執行檔的同一迴圈 25 ms,`--bytecode`(有 JIT)39 ms。所以「約 10 倍」是**對比編進去的版本**,對比 JIT 約 6 倍。zod 4.6.7 的 `safeParse` 為 3.3 µs 對 0.8 µs(約 4 倍);同一回報的 SvelteKit 實際資料路由只慢約 10%,HTML 路由反而快 7–20%。官方文件點名 zod 4、ajv、fast-json-stringify、Elysia。維護端回覆這是設計取捨(執行檔不含 JIT)。可試 `z.config({ jitless: true })` 比較。

**(3) 相容性與工程限制**([5:30](https://www.youtube.com/watch?v=XXav_eWWO5M&t=320s)):

- 型別錯誤使建置失敗;只能編目前平台。
- 預設不讀 `.env`、`bunfig.toml`;`import()` 只能載入建置時看到的程式,否則要 `--aot-allow-code-from-disk`。
- `node:fs` / `Bun.file()` 讀的檔案要用 `--asset` 內嵌(影片沒提,搬到別台機器最容易中)。
- 多數內建物件不能改寫;OpenTelemetry 這類掛模組載入的 tracer 會「什麼都沒埋到」。

## 4. 發布後三天的編譯崩潰([6:08](https://www.youtube.com/watch?v=XXav_eWWO5M&t=358s))

1.5.0 於 12/18 發布,12/19 有人回報 AOT link 階段非決定性 abort(多執行緒資料競爭;同一輸入 8 次崩 2 次),12/21 以 [PR #51472](https://github.com/oven-sh/bun/pull/51472) 合併修正並關閉。**需修正的理解:** 影片說「徹底修好」,但查證時(12/24)最新正式版仍是 1.5.0,**用穩定版仍可能踩到**;暫時解法是 `--aot-threads=1`(回報者的建置時間因此由 13 秒拉長到 2–4 分鐘)。

## 應用案例

1. **內部 CLI(例如 commit 訊息檢查器、部署腳本):** 每天啟動上百次、每次跑一秒內。用 `bun compile ./cli.ts`,並在 CI 針對 Linux / macOS / Windows 各跑一次建置(不能交叉編譯)。要讀的範本檔用 `--asset` 帶上。
2. **常駐 API 服務、用 zod 驗證請求:** 先不要直接換。`bun compile --no-aot ./server.ts --outfile server-jit` 與 `bun compile ./server.ts --outfile server-aot` 各建一份,用同一份正式流量壓測至少數分鐘,比較 p99、CPU、RSS;同時跑 `--explain` 找慢路徑。
3. **有用 OpenTelemetry 自動埋點的服務:** 換 AOT 前先確認 trace 還收得到,否則要改手動埋點或留在 JIT。

## 附錄:查證紀錄

| 影片說法 | 結果 |
|---|---|
| Claude Code 記憶體、CPU 各 -40%,macOS 135 MiB、-59% | **已核實**(官方自測) |
| Express 冷啟動 22 / 78 / 112 ms、峰值 53 MB | **已核實**(單位是 MiB) |
| 型別不符走慢路徑,不報錯 | **已核實** |
| 2.5 秒後 JIT 反超;Fastify 穩態慢約 20% | **已核實**;但不適用 `node:http` |
| 動態程式慢約 10 倍、zod 4 慢約 4 倍 | **需修正**:10 倍是對比編譯版,對 `--bytecode` 約 6 倍;皆為單一回報者數字 |
| 不能交叉編譯、不讀 `.env`、OpenTelemetry 失效 | **已核實** |
| 12/19 爆出、12/21 修好 | **已核實**(issue 狀態);尚無含修正的正式版 |

## 相關筆記

- [[mia-ai-daily-2026-12-09-claude-cryptanalysis-ban-dwarf-planet-knuth-nemesiis]] — 當時 Claude Code 改用預先編譯的消息,本篇是正式發布後的官方數字
- [[claude-code-architecture-deep-dive]] — 受益最大的案例 Claude Code 本身的架構
- [[vercel-ui-sdk-behaviors-agent-bridge-why-qq]] — 同頻道的前端工具鏈拆解
- [[python-3-15-new-features]] — 另一個語言生態在 JIT 與啟動成本上的做法

## 來源

- 影片:https://www.youtube.com/watch?v=XXav_eWWO5M
- https://bun.com/blog/bun-v1.5
- https://github.com/oven-sh/bun/issues/50824
- https://github.com/oven-sh/bun/issues/51275
- https://github.com/oven-sh/bun/pull/51472
- https://github.com/oven-sh/bun/tree/main/docs/compiler
