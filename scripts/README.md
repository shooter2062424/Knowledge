# scripts/ 腳本總覽

整理資料時會用到的腳本,按功能分四類。所有指令都在 repo 根目錄執行。

```mermaid
flowchart LR
    A["YouTube 頻道/影片"] --> B["youtube/collect_channel.py<br/>抓清單與字幕"]
    B -->|"needs_whisper"| C["media/whisper_transcribe.py<br/>語音轉文字"]
    A --> D["youtube/transcript_tools.py<br/>fetch / find / frames"]
    C --> E["校正:tw_stock_lookup.py<br/>stock_name_aliases.csv"]
    D --> E
    F["new/ 收件匣 PDF/圖片"] --> G["media/extract_images.py<br/>文字與配圖"]
    E --> H["knowledge/ 筆記"]
    G --> H
    H --> I["lint_mermaid.py<br/>build_source_index.py<br/>autolink_keywords.py<br/>hybrid_search.py"]
```

## media/ 音訊與圖片

| 腳本 | 用途 | 常用指令 |
|---|---|---|
| `whisper_transcribe.py` | 語音轉文字唯一入口。固定 faster-whisper `large-v3-turbo` int8(CPU)。吃本機檔或 YouTube ID,輸出 `[m:ss] 文字`,最後一行 `segments N` 判斷成敗,並偵測幻覺迴圈 | `python scripts/media/whisper_transcribe.py <ID或檔案> -o out.txt`;定點重轉:`--clip 2:00-2:30 --prompt "詞表"`;`--language auto/ko/en` |
| `extract_images.py` | 從 PDF/圖片產生筆記用的壓縮圖(寬 ≤1100px、≤220KB),存 `assets/<slug>/` 並印出 Markdown 片段 | 子命令 `scan`、`text`、`figures`、`pages`、`embedded`、`crop`、`shrink` |

## youtube/ 頻道與影片

| 腳本 | 用途 | 常用指令 |
|---|---|---|
| `collect_channel.py` | 抓頻道影片清單(含秒級 `timestamp`)與逐字稿;字幕順序:官方 → 自動 → 標 `needs_whisper` | `--channel @Handle --since 2026-03-01 [--list-only]` |
| `discover_channels.py` | 用 `ytsearch` 反向找頻道並篩選(會員限定比率、字幕比率、片長中位數、近期比例) | `--queries-file q.txt`、`--screen @A @B`、`--profile @A` |
| `transcript_tools.py` | 時間校正工具:`fetch` 帶時間字幕、`find` 片語精確時間與連結(提前 10 秒)、`frames` 影片截圖讀投影片/燒錄字幕 | `fetch ID --out DIR`;`find DIR/ID.txt "詞A\|詞B" --video ID`;`frames ID 281 284 --out DIR` |

## market/ 行情與股票名稱

| 腳本 / 檔案 | 用途 | 常用指令 |
|---|---|---|
| `tw_stock_lookup.py` | 台股代號/名稱查詢,校正字幕把股票名聽成同音字(代號、全名、別名表、拼音相似度) | `update`;`query 華晶 6148 聯帽` |
| `stock_name_aliases.csv` | 已確認的「字幕寫法 → 正確股票」別名表,使用者確認後追加 | — |
| `candlestick.py` | 因果安全的 K 線回測:評估某人某時點的多空判斷(進場價 = 下一個未開盤交易日開盤價,預設看超額報酬) | `check --ticker NVDA --at <ISO時間> --direction long`;`score --calls calls.jsonl` |

## knowledge/ 本庫維護

| 腳本 | 用途 | 常用指令 |
|---|---|---|
| `lint_mermaid.py` | 檢查 Mermaid 標籤特殊字元是否加引號、`<br/>` 是否在引號內;唯讀,退出碼 1 = 有問題 | `python scripts/knowledge/lint_mermaid.py [檔案.md]`(不給 = 掃全庫) |
| `build_source_index.py` | 重建 `INDEX-SOURCES.md`(影片 ID / arXiv 編號 → 筆記),排程去重用 | `python scripts/knowledge/build_source_index.py` |
| `autolink_keywords.py` | 依關鍵字表在其他筆記插入 `[[slug\|keyword]]` 連結,跳過程式碼、標題、表格、來源區 | `KEYWORDS.json [--apply]`(不加 `--apply` 只預覽) |
| `hybrid_search.py` | 筆記混合檢索:BM25 + NVIDIA NIM 向量 + 重排;需 `NVIDIA_API_KEY`,筆記文字會送雲端 | `index`、`search "問題"`、`eval` |

## 應用案例:整理一支無字幕的股票影片

1. `transcript_tools.py fetch <ID>`:確認沒有字幕。
2. `whisper_transcribe.py <ID> -o t.txt`:轉出帶時間逐字稿。
3. 讀稿,遇到「聯帽」這類怪名稱:`tw_stock_lookup.py query 聯帽`,不確定就問使用者,確認後追加 `stock_name_aliases.csv`。
4. 專有名詞看不清:`transcript_tools.py find t.txt "詞" --video <ID>` 取時間,`frames` 截圖讀畫面。
5. 寫完筆記:`lint_mermaid.py 筆記.md`,再 `build_source_index.py` 更新來源索引。

## 雲端環境(Claude Code on the web)實測備註(2026-12-06)

- `whisper_transcribe.py` 可在雲端容器跑:`pip install faster-whisper "av<17"`,模型從 Hugging Face 下載約 10 秒。
- ⚠️ `av` 19.x 會讓 faster-whisper 1.2.1 報 `TypeError: open() got an unexpected keyword argument 'metadata_errors'`,要固定 `av<17`。
- ⚠️ YouTube 擋雲端 IP(`yt-dlp`:「Sign in to confirm you're not a bot」;`youtube-transcript-api`:`IpBlocked`),雲端只能轉本機已有的音訊檔;YouTube 下載請在本機做。
- 4 核 CPU 速度約 0.6–0.75× 即時(含每批模型載入)。FLEURS 各 12 句測試:中文 CER 7.3%(錯在同音字,如「钙、钾」→「钙甲」、「银和金」→「银河金」,且輸出為簡體)、韓文 CER 1.5%、英文 WER 4.5%;`--language auto` 對韓/英偵測正確,準確率與指定語言相同。
