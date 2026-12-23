# LLM 寫的 SQL 幾乎都對時,成本護欄擋掉的是什麼?(CS 329Z 田野筆記)

> 原文:[What a cost guardrail blocks when LLM-written SQL is almost always right](https://github.com/bohr109/cs329z-learning-notes/blob/main/field-notes/sql-cost-guardrail-what-it-blocks.md),貢獻者 Hubert Tang,收在 Stanford CS 329Z 的**非官方**社群 wiki(內容 CC BY 4.0)。實驗日期 2026-11-14,共 810 次模型呼叫。查詢日 2026-12-23。

## 重點整理

- 成本護欄是**控制花費**的工具,不是**檢查正確性**的工具。
- 在有對答案的 270 筆裡,267 筆正確。護欄擋下 4 筆,其中 3 筆是正確的查詢。
- 唯一真正的語意錯誤(用 `display_name` 分組,同名使用者被加在一起)順利通過:查詢便宜、語法合法、沒有 `SELECT *`。
- 在 prompt 加一段「按讀到的欄位計費」的成本說明,通過率從 71.5% 升到 86.3%,`SELECT *` 從 14 次降到 0。
- 固定的位元組門檻會誤傷「題目本身就很貴」的問題:有一題無論怎麼寫都超過 2 GB。
- 平均值會被少數巨大查詢帶著走,要同時看中位數和分位數。

## 一、問題是怎麼來的

預印本 [arXiv 2512.22364](https://arxiv.org/abs/2512.22364)(Deochake 與 Mukhopadhyay)讓六個 LLM 對 BigQuery 的 StackOverflow 公開資料集寫 SQL:正確率 96.7% 到 100%,但掃描量差很多。BigQuery 隨選計價按掃描位元組收費,論文建議加成本護欄,但沒有實測護欄。這篇田野筆記就補這一塊。

護欄是執行前檢查,三條規則:

```mermaid
flowchart LR
    Q["LLM 產生的 SQL"] --> A{"單一 SELECT?"}
    A -->|"否"| X["擋下"]
    A -->|"是"| B{"用了 SELECT 星號?"}
    B -->|"是"| X
    B -->|"否"| C{"dry run 掃描量超過 2 GB?"}
    C -->|"是"| X
    C -->|"否"| R["放行執行"]
```

實驗設計:

| 項目 | 內容 |
|---|---|
| 模型 | `gemini-3-flash-preview`(預設思考、低思考兩組)與 `deepseek-flash`,即 2 個模型 3 組 |
| 題目 | 論文的 30 題,每格重複 3 次 |
| 條件 A | 論文原 prompt |
| 條件 B | A 加 5 條題意說明(例如直接用 `comment_count` 欄) |
| 條件 C | B 加成本說明(按欄計費、日期過濾沒用、不要 `SELECT *`、避開大文字欄) |
| 對答案 | 30 題中挑 10 題,實際執行並和程式算出的參考答案比對 |

## 二、結果

| 條件(三組合計,各 270 筆) | 通過率 | `SELECT *` | 超過 2 GB | 平均 GB | 中位數 GB |
|---|---|---|---|---|---|
| A | 70.7% | 21 | 77 | 3.502 | 1.339 |
| B | 71.5% | 14 | 73 | 2.427 | 1.339 |
| C | 86.3% | 0 | 35 | 1.342 | 0.787 |

- A 到 B:平均掃描量降了三成,中位數沒動。改善集中在少數超大查詢。
- B 到 C:只多了成本說明,中位數才往下掉。超過 10 GB 的查詢從 A 的 21 筆降到 C 的 5 筆。
- 複雜題是例外:A 到 B 平均反而從 1.83 升到 2.40 GB,作者沒有追查原因。
- 代價:`gemini-default` 在 C 用了更多推理 token,LLM 費用從 0.2279 升到 0.3495 美元(+53%),平均掃描量從 4.48 降到 1.43 GB。划不划算要看查詢跑幾次。

對答案的 270 筆:

| | 護欄放行 | 護欄擋下 |
|---|---|---|
| 查詢正確(267) | 264 | 3 |
| 查詢錯誤(3) | 2 | 1 |

3 筆誤擋都是同一題:DeepSeek 用 JOIN `comments` 再計數(2.88 GB),答案正確;另兩組直接讀 `comment_count` 欄(1.67 GB)。補上欄位說明後誤擋消失。兩筆漏掉的錯誤裡,一筆是上面的分組鍵錯誤,另一筆其實是 HTTP 500(事後查 job 紀錄已完成且答案正確)。

> [!warning] 這個實驗量不到「護欄能抓多少錯」
> 錯誤查詢只有 2 到 3 筆,召回率無法估計。三組合計 810 筆中護欄擋了 193 筆(本篇由表格加總),但對答案的部分只擋 4 筆,所以多數被擋查詢**有沒有寫對並沒有檢查**。

## 三、可以帶走的做法

1. **把欄位語意寫進 prompt**:`comment_count` 這類「已經算好的欄」不說,模型可能自己 JOIN。
2. **把計費方式寫進 prompt**:按欄計費、日期過濾在未分區的表上沒用。
3. **護欄放行不等於答案對**:分組鍵、JOIN 條件、單位要另外驗(抽樣對帳、參考查詢、結果合理性檢查)。
4. **門檻按題型設**:「列出最近 10 則留言」這種回傳列的問題,用計數類題目算出的門檻會全部擋掉。
5. **基礎設施失敗另立一類**,不要算成模型錯誤。

## 延伸:BigQuery 本身就有的上限

原文的護欄自己做 dry run 再比門檻。BigQuery [成本最佳實務](https://docs.cloud.google.com/bigquery/docs/best-practices-costs)另有內建手段(原文沒提):

- **maximum bytes billed**:執行前估算超過上限,查詢直接失敗且**不收費**。clustered table 的估值是上界,可能誤擋。
- **custom quota**:按專案或使用者設每日處理量上限,用完就不能再查。
- 非 clustered table 上,`LIMIT` **不會**減少掃描成本。

```python
from google.cloud import bigquery

client = bigquery.Client()
LIMIT = 2_000_000_000  # 2 GB,依題型調整

dry = client.query(sql, job_config=bigquery.QueryJobConfig(dry_run=True, use_query_cache=False))
if dry.total_bytes_processed > LIMIT:
    raise ValueError(f"預估掃描 {dry.total_bytes_processed / 1e9:.2f} GB,超過上限")

# 伺服器端再擋一次
rows = client.query(sql, job_config=bigquery.QueryJobConfig(maximum_bytes_billed=LIMIT)).result()
```

(示意,未在本機執行。`SELECT *` 與單一敘述檢查需另用 SQL parser。)

## 應用案例

- **內部資料問答機器人**:每位使用者設 custom quota,每次查詢帶 maximum bytes billed;另外維護一小組「已知答案」的題目定期比對,抓語意錯誤。
- **agent 自動跑分析**:被護欄擋下時,把原因和掃描量回傳給模型重寫;同一題連續超標就改走人工,避免為「本身就貴」的題目一直重試。
- **驗收任何檢查器**:照混淆矩陣列出誤擋與漏放。母體裡沒有錯誤樣本時,不能宣稱它能抓錯。

## 附錄:查證紀錄

| 項目 | 結果 |
|---|---|
| 論文:六個 LLM、180 次執行、正確率 96.7% 到 100% | **已核實**(arXiv 摘要與 HTML 內文) |
| 論文建議做執行前成本估算與門檻 | **已核實** |
| 各表加總:通過數 191/193/233、2×2 的 264/3/1/2、267/270 | **已核實**(本篇重算) |
| 事前登記的 [Issue #156](https://github.com/bohr109/cs329z-learning-notes/issues/156) 建立於 2026-11-14 04:05 UTC,本文未再編輯 | **已核實**(GitHub API);第三組、參考答案、門檻固定於作者的私有 repo,**未能核實** |
| 原始呼叫紀錄、BigQuery 帳單 | **未能核實**(未公開於該 repo;本篇未重跑) |
| maximum bytes billed、custom quota、`LIMIT` 行為 | **已核實**(Google Cloud 官方文件) |
| StackOverflow 公開表未分區、未分群 | **未能核實**(未連 BigQuery 查)。注意:論文把超大查詢歸因於缺少分區過濾,與原文「日期過濾不減少掃描」的說法相衝突,引用論文那段歸因時要保留 |

其他限制(作者自述):只有兩個 Flash 級模型、單一資料集;10 題對答案的題目偏短偏易;評分器只比數值不比標籤;信賴區間沒有考慮同題群聚。

## 相關筆記

- [[stanford-cs329z-lecture1-what-are-ai-agents-diyi-yang]]:同一門課的第一講。
- [[agent-paid-api-cost-guardrails-mcp]]:另一類花費護欄,擋付費 API 呼叫。
- [[agent-harness-loop-llmops-eval-explained]]:評估與護欄在 harness 裡的位置。

## 來源

- [原文田野筆記](https://github.com/bohr109/cs329z-learning-notes/blob/main/field-notes/sql-cost-guardrail-what-it-blocks.md)(CC BY 4.0,本篇為中文整理與補充)
- [Deochake & Mukhopadhyay, arXiv 2512.22364](https://arxiv.org/abs/2512.22364)
- [BigQuery:Estimate and control costs](https://docs.cloud.google.com/bigquery/docs/best-practices-costs)
