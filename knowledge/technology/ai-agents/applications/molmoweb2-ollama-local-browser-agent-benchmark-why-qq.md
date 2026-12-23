# 本機視覺瀏覽器 agent:MolmoWeb2 × Ollama 0.40.24 的原理、部署與 90 輪對照實測

- **主題分類:** 科技 / AI Agent 應用 — 瀏覽器代理(browser agent / computer use)、本機推論
- **來源:** YouTube 頻道「为什么叫QQ」(Why QQ)〈不用云端大模型，AI 也能自己操作浏览器？ ｜Ollama 0.40.24 × MolmoWeb2 实测〉,2026-12-19 上傳,約 7 分鐘,Whisper 轉錄(簡中)
- **整理日期:** 2026-12-20
- **立場:** 說明欄與字幕未見業配或聯盟連結。實測資料由作者自己放在 [h1bomb/ollama_molmoweb2_benchmark_project](https://github.com/h1bomb/ollama_molmoweb2_benchmark_project)(2026-12-19 建立、0 star、未標授權)

## 重點整理

- **是什麼**:MolmoWeb2 是 Ai2 的開放權重網頁 agent,以 Qwen3.5(27B 版是 Qwen3.6)微調加上線上 RL,有 2B / 4B / 9B / 27B 四種尺寸,Apache 2.0。它只看**目前這一張截圖**,加上最近 30 步的**文字**紀錄,每次回一個動作。
- **Ollama 支援**:0.40.24(2026-12-17 22:05 UTC)透過 [PR #20604](https://github.com/ollama/ollama/pull/20604) 加入 MolmoWeb2 的瀏覽器動作渲染。模型本身不會操作瀏覽器,要搭配 Ai2 的 agent server 與 Chrome 擴充功能。
- **座標**:模型輸出 0–1000 的正規化座標,由 agent 程式換算成像素,不是直接輸出像素座標。
- **量化與大小**:`q4_K_M` 版 2B 為 2.0 GB、9B 為 6.6 GB。`:latest` 指向 **4B**(3.4 GB),不是 9B。模型參數預設 `num_ctx` 65536。
- **官方成績**(Online-Mind2Web 真實網站,GPT-6 Luna 當評審,Ai2 自報):2B 45.1%、4B 60.3%、9B 66.8%、27B 75.3%。
- **作者的本機靶場實測**(Colab T4,10 題各 3 輪):Playwright 腳本 30/30、平均 1.10 秒;2B 26/30、24.2 秒、峰值顯存 3.3 GB;9B 22/30、56.7 秒、8.5 GB。
- **9B 輸給 2B 主要是 90 秒時限**:9B 的 8 次失敗耗時全部超過 90 秒,沒有一次是用完 16 步。這不代表 9B 能力較差。
- **原生下拉選單是弱點**:依截圖座標點 `<select>` 的選項沒有生效,模型改用方向鍵。第 5 題(一個表單兩個下拉)兩種模型 6 輪全敗。
- **限制**:模型只用英文訓練與評測;登入與付款流程不是訓練重點;本機推論只保證截圖不送到雲端模型,瀏覽器仍會照常連網。
- **實測無法完整重現**:repo 有逐輪軌跡與彙總腳本,但靶場與執行腳本(4 支)遺失。

## 1. 控制迴圈

[0:42](https://www.youtube.com/watch?v=nYMURfBExRo&t=32s) Ai2 的架構分三段:Chrome 擴充功能截圖並執行動作,本機 agent server 組 prompt 與換算座標,模型伺服器(這裡是 Ollama 的 11434 埠)只做推論。

```mermaid
flowchart LR
    U["任務文字<br/>英文"] --> E["Chrome 擴充功能<br/>截圖 1280x720"]
    E -->|"POST /step"| S["agent_server.py<br/>埠 8001"]
    S -->|"OpenAI 相容 API"| O["Ollama 埠 11434<br/>molmoweb2"]
    O -->|"想法加一個 computer_use 呼叫<br/>座標 0 到 1000"| S
    S -->|"換算成像素座標"| E
    E -->|"執行後再截圖"| E
```

從 `agent/molmoweb2_vllm.py`(commit `f51da237`)讀到的細節:

- 系統提示固定是字串 `molmoweb`,動作空間固定,請求裡不傳工具定義。
- 只有最新一輪帶圖片;更早的輪次全是文字。保留「任務那一對訊息 + 最近 30 步」。
- 可用動作:`left_click` / `right_click` / `double_click` / `triple_click`、`key`、`type`、`scroll`、`visit_url`、`history_back`、`wait`、`terminate`(回答並結束)。
- 座標換算就一行:`x = round(x / 1000 * img_w)`。

[1:00](https://www.youtube.com/watch?v=nYMURfBExRo&t=50s) 因為不解析 DOM,Canvas 或 Shadow DOM 上看得到的按鈕都能當目標。代價是每一步都要重新編碼截圖,而且座標偏一點就可能點錯。

影片說多輪截圖堆進上下文會讓注意力衰減([1:55](https://www.youtube.com/watch?v=nYMURfBExRo&t=105s))。就程式而言,舊截圖**不會**留在上下文裡,累積的只有文字紀錄。模型卡寫的訓練序列長度上限是 16,384 token,65536 是服務端保留的餘裕。

## 2. 部署步驟

需求:Ollama 0.40.24 以上、Python 3.10 以上、Chrome、Git(Ollama 模型頁)。

```bash
ollama pull molmoweb2:9b          # 硬體較小改用 molmoweb2:2b

git clone https://github.com/allenai/molmoweb.git
cd molmoweb
python3 -m venv .venv && source .venv/bin/activate
pip install openai numpy pillow tenacity "pydantic>=2"

python extension/server/agent_server.py \
  --vllm http://localhost:11434 \
  --model-name molmoweb2:9b \
  --host 127.0.0.1 --port 8001 \
  --temperature 0 --top-p 1

curl http://localhost:8001/health  # 回應要有 "ok": true
```

接著在 `chrome://extensions` 開啟開發人員模式,「載入未封裝項目」選 `extension` 資料夾,側欄的伺服器位址填 `http://localhost:8001`。

三個容易卡住的地方([2:17](https://www.youtube.com/watch?v=nYMURfBExRo&t=127s)):

1. **參數叫 `--vllm`,但接任何 OpenAI 相容端點都行**,直接指向 Ollama。
2. **網站白名單**:`extension/allowed_sites.txt` 約 550 個常見網站,子網域要分開列。要測本機頁面得自己加 `127.0.0.1`、`localhost`,改完重新載入擴充功能。
3. **視窗大小**:訓練用 1280×720。按側欄的 resize,網頁縮放維持 100%。

另外注意取樣參數:`agent_server.py` 的預設是 temperature 0.7、top_p 0.8(Ai2 跑分用的設定),Ollama 模型頁的指令改成 0 與 1。

## 3. 尺寸與硬體

| 尺寸 | q4_K_M 磁碟 | 官方 Online-Mind2Web | 作者實測峰值顯存 |
|---|---|---|---|
| 2B | 2.0 GB | 45.1% | 3.3 GB |
| 4B(`:latest`) | 3.4 GB | 60.3% | 未測 |
| 9B | 6.6 GB | 66.8% | 8.5 GB |
| 27B | 18 GB | 75.3% | 未測 |

[1:31](https://www.youtube.com/watch?v=nYMURfBExRo&t=81s) 磁碟大小不等於執行時顯存,視覺投影層(2B 約 0.67 GB、9B 約 0.92 GB)與 65536 的 KV cache 都要佔位置。作者說 8 GB 顯卡塞不下 9B;精確的說法是「無法整個放進 8 GB 顯存」,Ollama 通常會把部分層放到 CPU,結果是更慢,本次沒有實測。

Ai2 部落格另寫 2B 需要 8 GB GPU 記憶體(可在筆電本機跑),並在 M5 Max 的 MacBook Pro 上示範。兩者的推論引擎與量化不同,不能直接和 3.3 GB 比。

## 4. 90 輪實測怎麼讀

環境:Colab Tesla T4、Ollama 0.40.24、視口 1280×720、每輪上限 90 秒或 16 步、指令用英文、頁面全是虛構資料。

| 組別 | 通過 | 平均耗時 | 平均步數 | 誤點數 | 單步推論 |
|---|---|---|---|---|---|
| Playwright 確定性腳本 | 30/30 | 1.10 秒 | 不適用 | 0 | 不適用 |
| 2B | 26/30 | 24.20 秒 | 8.33 | 37 | 約 2.2 秒 |
| 9B | 22/30 | 56.68 秒 | 7.83 | 30 | 約 6.5 秒 |

| 類別 | 2B | 9B |
|---|---|---|
| 搜尋過濾(9 輪) | 8/9 | 5/9 |
| 表單彈窗(12 輪) | 9/12 | 8/12 |
| 分頁多跳表格(9 輪) | 9/9 | 9/9 |

判讀時要加三個但書:

- **兩組的比較條件是時間受限的**。9B「誤點較少、步數較少」有一部分是因為它被時限提早切斷;總步數 2B 250 步、9B 235 步,誤點比例(誤點 / 點擊)約 20% 對 17%,差距不大。只看成功的輪次,9B 平均 6.4 步、2B 7.2 步,但兩者成功的題目集合不同。
- **時限像是在步與步之間檢查**(推定):9B 有成功輪次耗時 92.5 秒。
- **樣本很小**:每題只有 3 輪,一台 T4。換一張快一點的卡,9B 的名次很可能改變。

### 下拉選單的失敗軌跡

[4:58](https://www.youtube.com/watch?v=nYMURfBExRo&t=288s) 第 5 題要在一張錯誤回報表單改兩個原生下拉。軌跡顯示:

1. 模型點開 Severity,看到 Low / Medium / High / Critical,點「High」的座標,值沒有變。
2. 再試一次同樣失敗後,改按 `ArrowDown` 兩次選到 High。2B 和 9B 都是這樣。
3. 到第二個下拉(Component),2B 又從點選項開始試錯,16 步用完;9B 超過時限。

影片的解釋是無頭瀏覽器把下拉清單畫在系統合成層,座標點擊打不到。現象可由軌跡證實,機制因為執行腳本遺失而無法驗證。第 9 題同樣有下拉選單,2B 用方向鍵解掉後仍通過,所以下拉不是必敗,而是很吃步數。

### 外連

[5:56](https://www.youtube.com/watch?v=nYMURfBExRo&t=346s) 本機靶場 90 輪外連 0 次;另外開 `example.com` 做對照記到 2 次外網請求。這只說明造訪外部網頁本來就會連網,要隔離得靠白名單或網路層限制。

## 5. 安全

Ai2 模型卡與擴充功能說明的提醒:

- 擴充功能用 Chrome 的除錯介面(`chrome.debugger`)點擊打字,用的是**你的登入身分**。建議開獨立的 Chrome profile。
- 登入與付款流程不是訓練重點,不要給它帳密或付款資料。
- 在沙箱化的瀏覽器裡跑,旁邊要有人能看、能按停止;多步驟錯誤會累積。
- 拒絕有害任務的比率不是 100%:模型卡記 9B 最終版在 WebTailBench-Refusals 拒絕 88.9%。

## 應用案例

**案例一:沒有 API 的舊內網後台做唯讀巡檢。** 每天早上到老舊監控頁翻到第 3 頁,找某個資料集,點「檢視結構」。作法:獨立 Chrome profile、唯讀帳號、`allowed_sites.txt` 只放那一個主機名稱、先用 `molmoweb2:2b`。介面是中文時指令仍用英文下,並引用畫面上的原文字串,例如 `Open the report named "每日彙總" on page 3`(中文介面的成功率沒有任何實測數據,上線前要自己量)。

**案例二:同一流程的分工。** 欄位固定的回歸測試寫 Playwright(本次 1.1 秒、30/30)。版面常改、寫選擇器很煩的一次性查詢才交給視覺 agent。表單裡有原生下拉時,腳本直接 `select_option()`,不要讓模型用座標點。

**案例三:自己量一次再決定尺寸。** 取 5 到 10 個自己的真實任務,每個跑 3 次,記成功與否、秒數、步數、誤點。時限不要直接沿用 90 秒:若你的任務不趕時間,把時限放寬再比 2B 與 9B,結論可能和影片相反。8 GB 顯卡從 2B 或 4B 開始。

**不適合的情況:** 付款、刪除、寄信這類做錯不可逆的動作;要求零誤點的流程;需要中途追問使用者的多輪任務(模型只訓練過單一指令)。

## 附錄:查證紀錄

| 主張 | 影片時間 | 一手來源 | 結果 |
|---|---|---|---|
| Ollama 0.40.24 於北京時間 12/18 06:05 發布,PR #20604 加入 MolmoWeb2 瀏覽器動作 | [0:10](https://www.youtube.com/watch?v=nYMURfBExRo&t=0s) | GitHub release 與 PR API | ✅已核實 |
| 有 2B / 4B / 9B / 27B 四種尺寸 | [0:27](https://www.youtube.com/watch?v=nYMURfBExRo&t=17s) | Ollama 模型頁、Ai2 README | ✅已核實 |
| 以前要自架 vLLM「叢集」 | [0:21](https://www.youtube.com/watch?v=nYMURfBExRo&t=11s) | Ai2 README:單一 `vllm serve` 即可(27B 在 80 GB GPU 需雙卡) | ⚠️需修正 |
| 模型直接預測像素座標 | [0:52](https://www.youtube.com/watch?v=nYMURfBExRo&t=42s) | `molmoweb2_vllm.py`:輸出 0–1000,程式換算 | ⚠️需修正 |
| 主推 9B,Q4_K_M,6.6 GB;2B 為 2.0 GB | [1:23](https://www.youtube.com/watch?v=nYMURfBExRo&t=73s) | Ollama 模型頁與 tags(`:latest` 為 4B) | ✅已核實 |
| 上下文 65536 | [1:47](https://www.youtube.com/watch?v=nYMURfBExRo&t=97s) | Ollama registry 的模型參數 `num_ctx` | ✅已核實 |
| 多輪截圖累積導致注意力衰減 | [1:57](https://www.youtube.com/watch?v=nYMURfBExRo&t=107s) | 程式只送目前一張截圖;衰減無量測 | ⚠️需修正 |
| 白名單、`--vllm` 指向 Ollama、1280×720 | [2:19](https://www.youtube.com/watch?v=nYMURfBExRo&t=129s) | Ollama 模型頁、擴充功能 README | ✅已核實 |
| 2B 3.3 GB、9B 8.5 GB 峰值顯存 | [1:36](https://www.youtube.com/watch?v=nYMURfBExRo&t=86s) | `summary.json`(3315 / 8487 MB,作者自測) | ✅已核實(僅 repo 紀錄,未重跑) |
| 30/30、26/30、22/30 與平均耗時、步數、誤點 | [3:36](https://www.youtube.com/watch?v=nYMURfBExRo&t=206s) | `runs.jsonl`、`summary.json` | ✅已核實(同上) |
| 第 6 題 Playwright 0.9 秒、2B 14 秒、9B 27.7 秒 | [3:28](https://www.youtube.com/watch?v=nYMURfBExRo&t=198s) | `bench.log` 第 1 輪:0.93 / 14.08 / 27.73 秒 | ✅已核實 |
| 9B 第 3 題三輪全超時 | [4:20](https://www.youtube.com/watch?v=nYMURfBExRo&t=250s) | `runs.jsonl`(91.1 / 96.4 / 90.8 秒) | ✅已核實 |
| 第 9 題「看懂列名排序並歸檔高優工單」 | [4:38](https://www.youtube.com/watch?v=nYMURfBExRo&t=268s) | 軌跡:第 9 題是跨頁比較節點延遲;排序後歸檔的是第 10 題,對象是發票 INV-2026-088 | ⚠️需修正 |
| 第 7 題遇紅字錯誤後補填重交 | [4:41](https://www.youtube.com/watch?v=nYMURfBExRo&t=271s) | `runs.jsonl`:兩模型 6 輪都是 7 步通過(點三次、打三次、送出一次),沒有送出後補填的步驟 | ⚠️需修正 |
| 第 5 題 6 輪全敗、改用方向鍵 | [4:49](https://www.youtube.com/watch?v=nYMURfBExRo&t=279s) | `runs.jsonl` 軌跡 | ✅已核實 |
| 下拉清單渲染在系統合成層所以點不到 | [5:01](https://www.youtube.com/watch?v=nYMURfBExRo&t=291s) | 執行腳本遺失 | ❓未能核實 |
| 中文複雜後台準確率再降 | [5:52](https://www.youtube.com/watch?v=nYMURfBExRo&t=342s) | 模型卡僅列語言為英文,無中文量測 | ❓未能核實 |
| 靶場零外連,開外部頁面 2 次請求 | [6:01](https://www.youtube.com/watch?v=nYMURfBExRo&t=351s) | `summary.json` | ✅已核實 |
| 90 輪日誌與版本號已歸檔 | [6:50](https://www.youtube.com/watch?v=nYMURfBExRo&t=400s) | repo README:靶場與 4 支執行腳本遺失,原始錄屏未收錄 | ✅已核實(但不含可重跑的程式) |

字幕還原:影片標題與說明欄已足以確認產品名;逐字稿未發現需要推定的專有名詞。本次未截影片畫面,數字以作者 repo 為準。

## 相關筆記

- [[vercel-ui-sdk-behaviors-agent-bridge-why-qq]] — 網站主動提供狀態與操作,省去看畫面猜測
- [[chatgpt-browser-extension-agent]] — 同樣是在自己的瀏覽器裡代操作,雲端模型路線
- [[claude-haiku-5-5-cheap-model-computer-use]] — 便宜雲端小模型做 computer use 的對照
- [[openai-skydive-realtime-computer-use-mac-17x-26x-gary-agent-alchemist-mia]] — 跳出「截圖再推論」迴圈的另一種作法
- [[llm-quantization-q4-q8-gguf-qat-explained-mia]] — Q4_K_M 量化是什麼
- [[llmfit-local-model-hardware-fit]] — 先估自己的硬體放得下哪個尺寸

## 來源

- 影片:https://www.youtube.com/watch?v=nYMURfBExRo
- 實測 repo:https://github.com/h1bomb/ollama_molmoweb2_benchmark_project
- Ollama 0.40.24 release:https://github.com/ollama/ollama/releases/tag/v0.40.24
- Ollama PR #20604:https://github.com/ollama/ollama/pull/20604
- Ollama 模型頁:https://ollama.com/library/molmoweb2
- Ai2 部落格:https://allenai.org/blog/molmoweb2
- Ai2 程式碼(commit `f51da237`):https://github.com/allenai/molmoweb
- 9B 模型卡:https://huggingface.co/allenai/molmoweb2_9B
