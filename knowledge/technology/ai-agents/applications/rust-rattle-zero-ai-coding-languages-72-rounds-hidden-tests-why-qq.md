# 專為 AI 設計的程式語言?Rust、Rattle、Zero 的 72 回合隱藏測試實驗(Why QQ)

> 整理自 YouTube 頻道 **Why QQ**〈AI 代快 10 倍,收不?Rust × Rattle × Zero 72 回合〉(2026-12-21,10 分 46 秒)。
> 該片有頻道提供的簡體字幕;說明欄文字嚴重缺字(亂碼),以字幕為準。時間點取自帶時間字幕,連結已提前 10 秒。說明欄無業配。
> 查證:作者 repo(`git clone` 讀 README、harness、`summary_72.md`、`performance.csv`、72 回合 `result.json`)、Anthropic Rattle repo 的 README 與 zlib 範例 README、Vercel Labs Zero repo 的 README 與 `docs/gates.md`。模型供應商官方頁未讀。

## 重點整理

- **起點**:AI 寫程式快了十倍,「確認寫對了沒」變成最耗時的一步。影片的例子是 3 位元組日誌 `A\nB`(末尾沒換行):AI 寫的函式能編譯、不越界、跑得快,卻只數換行符,漏掉最後一筆。
- **三條路**:Rust(所有權與借用檢查,管記憶體安全,不管業務結果)、Rattle(Anthropic 研究預覽,依賴型別,用 `requires`/`ensures` 契約把規格寫進型別,由證明器核對)、Zero(Vercel Labs,直接讀寫可執行位元組,配靜態驗證器)。
- **實驗**:Gemini 4 Neon 與 DeepSeek V4.1 Flash,各用三套工具做 4 道位元組處理題、每題 3 次全新會話,共 **72 回合**;公開樣例全過就凍結,再跑隱藏測試。**72 回合「公開全過、隱藏翻車」的假通過為 0 份**(已核實)。
- **結果**:首版通過 Rust 12/12、Rattle 12/12、Zero 9/12(兩模型各自,已核實);DeepSeek 寫 Zero 最終 11/12,唯一失敗是 D 題第 3 回合(累計輸入 68,476 token 超過 64,000 上限)。總費用 Gemini $7.09 對 DeepSeek $0.075(約 95 倍,已核實)。
- **最該注意的修正**:
  1. 實驗中 Rattle **全程用 `rattle build --unproved`**(跳過所有證明),模型沒寫契約、也沒跑證明。所以「Rattle 12/12」測不到它的核心賣點;影片 6:31 之後「只有 Rattle 寫清契約才能攔下」是情境推演,不是實驗結果。
  2. 測試向量數影片說 8,838,作者 repo 是 **8,827**(4 題隱藏集 1275+1854+3675+2023 加總)。
  3. 影片說 Rattle zlib 案例「3 套實作在 42 個測試檔上結果一致」不對:42 是效能評測的 held-out 公開檔案數,三套實作是「證明了同一個定理」。
  4. 預實驗(18 個公開樣例只抓出 8 個手寫錯誤中的 3 個、8,838 組抓全、C2 錯誤 3,675 個輸入只有 1 個抓得到)在 repo 與 zip 都找不到原始檔,**未能核實**。
- **作者的結論**:沒有一套工具通吃;結果取決於模型、工具門檻與維護階段;工具守住的是「實現層」,「程式到底該算什麼」仍要工程師定義。落地建議:要 AI 交補丁時,同時列出輸入假設、並附一個能讓舊版跑掛的最短反例。

```mermaid
flowchart TD
    A["AI 寫出程式"] --> B{"驗收層"}
    B --> C["Rust<br/>型別與借用檢查"]
    B --> D["Rattle<br/>契約加證明<br/>本實驗未啟用證明"]
    B --> E["Zero<br/>位元組區間與驗證器"]
    C --> F["公開樣例全過就凍結"]
    D --> F
    E --> F
    F --> G["隱藏測試集盲測<br/>共 8,827 例"]
    G --> H["72 回合假通過 0 份"]
```

## 一、起點:3 位元組日誌([0:15](https://www.youtube.com/watch?v=goriyhI3cKc&t=5s))

日誌內容是 `A`、換行、`B`、檔案結束(末尾無換行)。「記錄數」應為 2。AI 版本一數換行符回 1(錯)、版本二回 2(對)、版本三回位元組總長 3(錯)。影片的論點:型別與記憶體安全的檢查會把三版全部放行,**對錯要由規格(契約)或測試決定**。這個例子是作者自己的教學設計,不是從某個實際事故來的。

## 二、三條路線([1:11](https://www.youtube.com/watch?v=goriyhI3cKc&t=61s))

| 路線 | 影片說法 | 一手來源核實 |
|---|---|---|
| Rust | 借用檢查在編譯期攔懸空引用;業務結果編譯器不管 | 教科書事實,影片的三行 push 範例為作者示範 |
| Rattle 定位 | Anthropic 研究預覽、語法像 Rust、依賴型別、已停止維護 | **已核實**:README "Research preview. Not maintained and not accepting contributions."、"a Rust-like, dependently-typed language"。另有 "not security audited, so it should not be used for deployment or verification of untrusted or malicious code." |
| 契約與證明 | `requires`/`ensures`,契約在 MIR 上變成待證命題;簡單的自動消掉、難的交給 AI 用 AnTT 補 | 前半**已核實**("contracts are lifted into proof obligations over its MIR";AnTT 是契約與證明所用的證明語言);「簡單自動消、難的交給 AI 補」這句機制描述**未能核實**,屬影片詮釋 |
| Rattle zlib 案例 | 約 500 行參考解碼器當規格、3 套實作含 AVX-512、42 個測試檔結果一致 | 500 行與 3 套實作**已核實**("Three implementations meet the same 500-line specification";第三套為手寫 inline AVX-512 組語)。**42 個「結果一致」需修正**:zlib README 寫的是 "a held-out set of 42 public files that we did not tune on",是效能評測用,三套實作靠證明同一個定理,不是靠檔案比對 |
| Rattle 門檻 | 第一次自舉 4–6 小時 | **已核實**:"Bootstrapping the compiler takes four to six hours on 12 cores with 32 GiB of memory."(影片沒講 12 核 32 GiB) |
| Zero 核心 | Agent 直接讀寫機器碼位元組;區間有名字與固定容量;`edit` 先核對舊位元組再等長替換 | **已核實**(README);Zero 同時支援 x86-64、AArch64、WebAssembly,影片只提 x86-64 |
| Zero 驗證器 | 檢查跳轉落點、記憶體越界、步數上限內停機 | 部分核實:README 逐字只有 "certifies bounded loop termination" 與「讀寫區域與堆疊範圍檢查」;「跳轉落點合法」「步數上限」未讀到原句 |
| Zero 代價 | AI 要自己算相對跳轉偏移 | **已核實**:"no tool in this repository assembles, synthesizes, relocates, or rewrites instructions." |
| `trace` | 能定位到出問題的暫存器 | **已核實**:`zero trace-leaf` "records register values before every instruction" |

### 「81 / 90」不是成績([4:27](https://www.youtube.com/watch?v=goriyhI3cKc&t=257s))

`docs/gates.md` 的 Gate 1:30 題(算術、位元組分類、有界掃描各 10)× 每題 3 次全新會話 = 每模型 90 次,三次嘗試內至少通過 81 次、**且每類至少 24/30**,放行的程式在隱藏向量上必須零錯答(**已核實**;影片漏講「每類 24/30」與「三次嘗試內」)。官方沒有公布 Gate 1 結果表,影片「官方實測榜還是空的」成立。另注意:`docs/gates.md` 不含 `verify-leaf` 這個字,「預設 verify-leaf 會放行三段程式」是作者實驗的推論,不是官方文件說法。

## 三、先檢查考題本身([4:48](https://www.youtube.com/watch?v=goriyhI3cKc&t=278s))

作者的預實驗:4 道題(A 統計高位位元組;B 數日誌記錄;C 驗 0–255 的規範十進位文字;D 在新會話接手 B 並兼容 CR/CRLF)、每題手寫兩個典型邊界錯誤共 8 個。只用 18 個公開樣例驗收只抓出 3 個;用兩個參考函數交叉驗證加窮舉、長邊界、隨機資料共 8,838 組才全抓出,最難的 C2(把 `≤255` 寫成 `<255`)在 3,675 個輸入裡只有輸入 `255` 能抓出。

- 核實結果:**預實驗的 3/8、8/8、C2 僅 1 例可抓,repo 與 zip 內沒有對應檔案或日誌,未能核實**。邏輯上合理(僅輸入 255 在兩版有差),3,675 也與 C 題隱藏集大小吻合。
- **8,838 需修正為 8,827**:README 與 4 題隱藏集 n 加總一致。
- 這段的實務價值不依賴確切數字:**公開樣例過關不等於對**,邊界值(剛好等於 255)是最容易漏的地方。

## 四、72 回合結果([7:04](https://www.youtube.com/watch?v=goriyhI3cKc&t=414s))

設計:兩模型 × 三語言 × 4 題 × 3 會話;每回合先收第一版,最多 2 次依真實報錯返工;公開樣例全過就凍結,再跑隱藏集;總 token 預算 64,000;兩模型同用 opencode v2.4.5 與同一份 system prompt(**已核實**,`summary_72.md`)。

| 項目 | 影片數字 | 核實 |
|---|---|---|
| 首版通過 | Rust 12/12、Rattle 12/12、Zero 9/12 | 已核實 |
| 最終 | Gemini 三組皆 12/12;DeepSeek Zero 11/12 | 已核實 |
| 單次成功成本(DeepSeek) | Rust 0.00124、Rattle 0.00135、Zero 0.00398 美元 | 已核實 |
| Gemini 三組 | 0.1–0.37 美元 | 已核實(0.107 / 0.114 / 0.370) |
| 總費用 | Gemini $7.09、DeepSeek $0.075 | 已核實(7.0919 / 0.0748) |
| 假通過 | 0 份 | 已核實(accepted_wrong 0) |
| B→D 維護鏈 | Rust 6/6、Rattle 6/6、Zero 5/6;Zero D 題首版 0/6 | 已核實 |
| 中位耗時 | DeepSeek 9–18 秒、Gemini 46–118 秒;Gemini 寫 Zero 近九成是推理 token | 已核實(89%) |

### 唯一失敗:deepseek-zero-D-3([8:10](https://www.youtube.com/watch?v=goriyhI3cKc&t=480s))

第 1 次把 5 位元組的比較指令當 6 位元組,後面偏移整體錯位,驗證器報 `edge-out-of-range`;第 2 次為了兼容 CRLF 在多條分支各加一,迴圈冒出三個回跳點,驗證器報 `non-monotone-back-edge`;累計輸入 68,476 token 超過 64,000 而終止(**已核實**)。注意:`non-monotone-back-edge` 只出現在作者實驗日誌,Zero 的 README 沒列為檢查名稱;且失敗原因是**預算耗盡而非能力上限**。

### 速度與複雜度([9:20](https://www.youtube.com/watch?v=goriyhI3cKc&t=550s))

- A 題 Rattle 14.2 ns(Rust 187.4 ns,約 13 倍);C 題 Zero 3.16 ns 反超(**已核實**)。Rattle 快是因為 `-O3` 向量化(Rust 用 `-O`),比較並不對等。
- 「圈複雜度 19 / 核心 640B(Rattle)對 3 / 24B(Zero)」**需附註**:這是兩模型中位數的內插值,個別回合是 DeepSeek 26 / 800B、Gemini 12 / 480B,不是任何單一程式。

## 五、方法限制(影片只提一部分)

1. 樣本小:每格 3 個會話、2 個模型、4 題;唯一失敗 1/72,Zero 23/24 對 24/24 統計上不顯著,「分支 C」結論只能是描述性。
2. 同一人設計題目、隱藏集與判題器,隱藏集 8,827 例由作者自寫,無第三方審查。
3. 題目極小(單一純函數、輸入 ≤ 4096 位元組),不能外推到真實重構;D 題只是 B 的小改。
4. **Rattle 全程 `--unproved`**(`summary_72.md` 第 0 節:公開評測 `rattle build --unproved`,隱藏評測 `--unproved -O3`);Rattle README 自己說 "Rattle makes no guarantees for a program that's built without proofs."。因 `--unproved` 連 unsafe 也放行,作者另加詞法檢查拒絕 unsafe/extern/asm/axiom。
5. 64,000 token 預算對需要多輪除錯的機器碼偏不利。
6. 成本比較被模型價差主導;語言間差異混在推理 token 差異裡。
7. 模型名 `google/gemini-4-neon`、`deepseek-v4.1-flash`(1214)與 Vercel `gates.md` 模型矩陣命名一致,但矩陣寫的 DeepSeek snapshot 是 1017,作者用 1214;**未對供應商官方頁核實**。

## 六、作者結論與落地([9:46](https://www.youtube.com/watch?v=goriyhI3cKc&t=576s))

- 沒有一套工具通吃:Rust 與 Rattle 全一次過,Zero 在維護題上返工;總費用差距在模型;原生速度隨題目易主。
- 「穩得住的是精確可改的報錯診斷,再加一套獨立隱藏集」——這是作者詮釋,與本實驗數據相容但並非單獨被實驗驗證。
- 兩條落地建議:要 AI 交補丁時**列清輸入假設**,並**附一個把舊版跑掛的最短反例**。後者與「看到 `<` 就問邊界值測過沒」同源。

## 應用案例

- **審 AI 產出的 PR**:在 PR 範本加兩欄「輸入假設」「能讓舊版失敗的最短反例」。例如計數函式的反例就是 `A\nB`(末尾無換行);邊界判斷的反例就是剛好等於上限的輸入。
- **自建驗收集**:公開樣例只給模型看,另留一份隱藏向量:先對兩個獨立參考實作做窮舉(短輸入)、再加長邊界與隨機資料。參考本實驗做法,但自己的題目要自己標記哪些是邊界。
- **選工具時別被「形式化」字樣誤導**:評估 Rattle 這類證明型語言,要問「實驗有沒有真的跑證明、契約誰寫」。同一個 AI 既寫程式又寫契約,可能兩邊一起漏掉同一個規則。

## 附錄:查證紀錄

- 已讀:作者 repo `h1bomb/agent-languages-benchmark`(README、harness、`formal_run/summary_72.md`、`summary_rust_zero.md`、`performance.csv`、zip 內 72 個 `result.json`);`anthropics/rattle` 的 `rattle/README.md` 與 `rattle/examples/zlib/README.md`;`vercel-labs/zerolang` 的 README 與 `docs/gates.md`。clone 已刪除。
- 補充資訊(影片沒提):Rattle 主 README 稱 zlib 解壓整檔速度約 libdeflate 的 1.5 倍(初步基準);Zero 使用版本 zerolang 0.14.0 / profile `zerolang-leaf-v1`;二手報導稱 Rattle 於 2026-12-17 公開(未在 repo 讀到)。
- 未能核實:預實驗數字、官方求最大值例子、「AI 補證明」機制描述、「精確回滾」、模型供應商頁。

## 相關筆記

- [[issue-143]]:GitHub 週報第 143 期介紹 Rattle repo 的三個部分
- [[gemini-4-neon-harness-swe-sweep-12-8-vs-39-why-qq]]
- [[deepseek-v4-1-flash-1214-parallel-tool-calls-benchmarks-third-party-why-qq]]
- [[agent-verification-before-scale-lauren-tan-reaction]]
- [[all-code-is-slop-lauren-tan-deterministic-checks-agent-alchemist]]
- [[skill-evaluation-four-layer-checklist-google-qq]]
- [[vibe-coding-security-threat-modeling]]
- [[vercel-racing-club-offline-agent-code-wasm-driver-why-qq]] — Agent 離線寫 WASM 駕駛程式,上線前做確定性驗收
- [[rust-1-100-never-type-dependency-cooldown-dropguard-moremushroom]] — Rust 1.100 新功能與升級檢查

## 來源

- Why QQ YouTube 影片:https://www.youtube.com/watch?v=goriyhI3cKc(頻道簡體字幕,2026-12-21)
- 作者實驗 repo:https://github.com/h1bomb/agent-languages-benchmark
- Anthropic Rattle:https://github.com/anthropics/rattle 、https://raw.githubusercontent.com/anthropics/rattle/main/rattle/README.md 、https://raw.githubusercontent.com/anthropics/rattle/main/rattle/examples/zlib/README.md
- Vercel Labs Zero:https://github.com/vercel-labs/zerolang 、https://raw.githubusercontent.com/vercel-labs/zerolang/main/README.md 、https://raw.githubusercontent.com/vercel-labs/zerolang/main/docs/gates.md
