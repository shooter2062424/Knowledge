# 推理比訓練重要 12 倍?輸出為何比輸入貴、拼車(批次)、KV Cache 與「同一模型換家店就變笨」(Mia 码上 AI × YC Paper Club,核實版)

**主題分類:** 科技 / LLM 內部 — 推論(解碼瓶頸、批次、前綴快取、供應商品質差異)
**來源:** YouTube〈推理比训练重要 12 倍?我拿显卡验证了 YC 这堂课〉(Mia 码上 AI,2026-12-10,10 分 47 秒)
**原講座:** Y Combinator〈Why Inference Matters 12x More Than Training | YC Paper Club〉(2026-10-24,1 小時 50 分 48 秒)
**整理日期:** 2026-12-11

> ⚠️ **逐字稿說明:** Mia 這支無字幕,逐字稿以 CPU 版 faster-whisper(large-v3-turbo)轉錄,非官方字幕;錯字還原見文末。YC 原片用英文自動字幕,專有名詞也有聽錯(見 §6)。
> ⚠️ **查證範圍:** 派人讀了 YC 原片逐字稿全文與六張投影片截圖、作者實驗頁全文、DeepSeek-V3 論文摘要、Anthropic 與 DeepSeek 官方價格頁、Anthropic fast mode 文件、DeepSeek DeepInfer 倉庫的部署問答(含兩個舊版)。**作者的實驗我沒有重跑。**
> ⚠️ **立場:** 作者在說明欄推廣頻道會員。
> 📎 KV Cache 原理見 [[kv-cache]];推理引擎比較見 [[inference-engines-llamacpp-vllm-sglang-tensorrt]]。

---

## 1. 一句話

模型寫字時,每吐一個 token 都要把整份權重從顯存搬到運算單元一次,所以輸出慢又貴。業界靠三招回本:很多人共用同一趟搬運(批次)、把讀過的前綴存起來(KV Cache)、把讀題與寫字拆到不同 GPU。講座的「12 倍」是一個粗估,而且建立在「權重檔用兩年」的假設上。

```mermaid
flowchart LR
    A["讀題 prefill<br/>可平行,吃運算"] --> B["寫字 decode<br/>逐字,吃記憶體頻寬"]
    B --> C["批次:一趟搬運<br/>替 64 人各寫一字"]
    A --> D["KV Cache:<br/>前綴相同就不重讀"]
    C --> E["每 token 成本下降"]
    D --> E
    E --> F["風險:供應商量化過頭、<br/>解析錯誤、掛錯模型"]
```

## 2. 影片重點(Mia)

| 重點 | 影片說法 | 時間 |
|---|---|---|
| 自己量的 | 讀題速度是寫字的 53 倍 | [0:13](https://www.youtube.com/watch?v=zfScEvQh0hg&t=3s) |
| 12 倍怎麼來 | 訓練 DeepSeek V3 用 279 萬 GPU 小時;一年推理是 6 倍;乘 2 得 12 | [1:10](https://www.youtube.com/watch?v=zfScEvQh0hg&t=60s) |
| 她的批評 | 訓練只算最後一次、推理用舊資料;「12 倍聽個響就行」 | [1:38](https://www.youtube.com/watch?v=zfScEvQh0hg&t=88s) |
| 賺不賺 | DeepSeek 說每張卡每小時 38 美元;主持人估利潤率約八成 | [1:59](https://www.youtube.com/watch?v=zfScEvQh0hg&t=109s) |
| 為什麼慢 | Together 研究主管:每生成一個詞都要把整個模型權重從顯存搬到運算單元 | [2:45](https://www.youtube.com/watch?v=zfScEvQh0hg&t=155s) |
| 天花板 | 模型 5.67 GB、顯存頻寬 896 GB/s,上限每秒 158 token,實測 133 | [3:02](https://www.youtube.com/watch?v=zfScEvQh0hg&t=172s) |
| 帳單 | Claude Opus 5.5 輸入 4 美元、輸出 20 美元;DeepSeek 輸出是輸入 4 倍 | [3:49](https://www.youtube.com/watch?v=zfScEvQh0hg&t=219s) |
| 拼車 | 64 人排隊,最後一位等 131 秒;一起上車 17 秒;總吞吐 1,617 對 133 | [4:38](https://www.youtube.com/watch?v=zfScEvQh0hg&t=268s) |
| 電費 | 單人每百萬 token 半度多,拼車 0.04 度 | [5:20](https://www.youtube.com/watch?v=zfScEvQh0hg&t=310s) |
| 快速模式與批次 | Claude 快速模式價格翻倍、輸出最多快 2.5 倍;批次處理五折 | [5:36](https://www.youtube.com/watch?v=zfScEvQh0hg&t=326s) |
| KV Cache 實驗 | 《阿Q正傳》全文加八題:不快取每題 2.5 秒;快取後 0.1 秒 | [6:28](https://www.youtube.com/watch?v=zfScEvQh0hg&t=378s) |
| 一行字毀掉快取 | 最前面加「現在幾點幾分」,每題又回到 2.5 秒以上 | [7:02](https://www.youtube.com/watch?v=zfScEvQh0hg&t=412s) |
| 命中率 | SGLang 講者:命中率 95% 提到 99%,成本降到五分之一 | [7:55](https://www.youtube.com/watch?v=zfScEvQh0hg&t=465s) |
| 換家店就變笨 | 同一個 gpt-oss-120b,14 家最好最差差 28%;最好開源與最好閉源才差 21% | [8:19](https://www.youtube.com/watch?v=zfScEvQh0hg&t=489s) |
| Agent 放大 | 一個任務 15 步,每步一成機率遇壞車,八成任務會撞上 | [9:35](https://www.youtube.com/watch?v=zfScEvQh0hg&t=565s) |
| 怎麼抓 | Together 讓所有模型不停寫 Flappy Bird | [9:45](https://www.youtube.com/watch?v=zfScEvQh0hg&t=575s) |

## 3. 延伸閱讀與深度補充(一手來源核實)

YC 原片講者:主持人 Francois(全名未出現)、Dan Fu(Together AI 研究主管)、Jeff Morgan(Ollama 共同創辦人)、Joe Fioti(Luminal)、Liangsheng Yin(SGLang / RadixArk)。下表「YC」後的時間是原片時間。

### 3.1 核實表

| 影片說法 | 結果 | 一手來源怎麼寫 |
|---|---|---|
| 279 萬 GPU 小時 | 已核實 | DeepSeek-V3 論文摘要:"requires only 2.788M H800 GPU hours for its full training." |
| 6 倍再乘 2 得 12 | 已核實 | YC [0:01:58](https://www.youtube.com/watch?v=mHNKuH-9OxU&t=108s):"about 6x more flops on inference than train for that weight file per year. And if you believe the useful life of a weight file, I don't know, say 2 years, then it should be 12x more important." 投影片:每天 43.5K H800 小時推理;43,500 × 365 ÷ 2,790,000 ≈ 5.7 |
| 「推理用舊資料」 | 已核實 | 主持人自己說:"that's like old data, right? This is not recent data. So, it's probably much more than that." |
| 「訓練只算最後一次」 | 作者評論(原片沒說) | 論文措辭確為 "full training" 的 GPU 小時,不含前期實驗。每天 43.5K 小時的出處原片沒交代 |
| 一個集群一天 155 萬億 token | 已核實 | DeepSeek DeepInfer 部署問答:"A single cluster currently serves 155 trillion tokens per day." YC 投影片同數字,並註 96% 輸入快取命中 |
| 每張卡每小時「掙」38 美元、利潤率八成 | **需修正** | 38 美元是**營收**,而且是離峰價:"overall revenue of US$38 per GPU-hour (at valley pricing)"(2026-10-20 版)。**現行版已改寫**為依晶片分列:"US$17.6 for 950DT-PC16 UBL128 and US$47.5 for SM100"。八成是主持人估算,只扣 GPU 租金:"at $5–8/GPU-hour, that's ~80% margin on GPU costs alone" |
| Together 研究主管的話 | 已核實 | Dan Fu,YC [0:21:01](https://www.youtube.com/watch?v=mHNKuH-9OxU&t=1251s):"every time you generate one of those words, you have to load the entire model weights from uh GPU memory to the compute unit... It's a very memory-bound operation" |
| 5.67 GB、158 上限、實測 133、53 倍 | 已核實(作者頁) | Qwen3.5-9B Q4_K_M、llama.cpp b12808;讀題 7,086 token/秒、寫字 133.1;7,086 ÷ 133.1 ≈ 53.2 |
| 顯存頻寬 896 GB/s | 未能核實(一手) | 作者頁寫「標稱」。Nvidia 官網只列 16 GB GDDR7 與 256-bit,沒列速率;256 × 28 ÷ 8 = 896 的算術成立,但 28 Gbps 我沒讀到一手出處 |
| 寫字時算力只用到讀題的 2% | 未能核實為量測值 | 作者頁沒有這個量測;133.1 ÷ 7,086 ≈ 1.9% 是速度比。YC 主持人與 Dan Fu 給的說法是訓練與 prefill 的利用率可能 50%,decode "might be like 5%" |
| 功率讀題 300 W、寫字 266 W | 已核實(作者頁) | nvidia-smi 每 0.1 秒取樣 |
| Opus 5.5 輸入 4 美元、輸出 20 美元 | 已核實 | Anthropic 價格頁:"$4 / MTok … $20 / MTok" |
| DeepSeek 輸出是輸入 4 倍 | 已核實(限 flash) | deepseek-flash 未命中輸入 0.3 美元、輸出 1.2 美元;deepseek-v4-pro 是 1.32 與 3.96,3 倍 |
| 64 人實驗 131 秒對 17 秒 | 已核實(作者頁) | 130.9 秒對 17.0 秒 |
| 1,617 對 133(12 倍)、每人 25 | 已核實,**但來自另一組測試** | 這組是 `llama-batched-bench`(每人寫 128 token)。64 位顧客那組(`llama-server`)每人實際看到的是 16.4 token/秒,不是 25 |
| 電費 0.5 度多對 0.04 度 | 已核實(作者頁) | 0.56 度對 0.038 度,約 14.7 倍 |
| DeepSeek 一張卡約 60 路對話 | 已核實(出自 DeepSeek 文件,不是 YC) | "~60 concurrent sequences per rank" |
| 快速模式翻倍價、最多 2.5 倍、機制未公開 | 已核實 | "Fast mode delivers up to 2.5x higher output tokens per second at premium pricing." 機制只寫 "a faster inference configuration"。補:快速模式不能和 Batch API 併用;加快的是輸出速率,不是首字時間 |
| 批次五折 | 已核實 | "50 percent discount on both input and output tokens" |
| 《阿Q正傳》實驗 | 已核實(作者頁) | 21,718 字、15,934 token;快取 2.53 秒後 0.09–0.10 秒;不快取 2.54–2.73 秒;開頭加時間 2.62–2.81 秒 |
| Opus 5.5 抄上筆記「只收 1%」(逐字稿) | **需修正** | 官方是 **5%**:"Cache hits and refreshes on Claude Opus 5.5 and Claude Sonnet 5.5 are priced at 0.05x the base input price." 即每百萬 0.20 美元。逐字稿這裡疑似聽錯,原話不確定 |
| DeepSeek 快取命中價 | 以官方為準 | deepseek-flash 命中 0.006 美元對未命中 0.3 美元,**2%**;deepseek-v4-pro 0.044 對 1.32,約 3.3% |
| 100 多個 PB 硬碟、智能體快取留 3 天 | 已核實(DeepSeek 文件) | "roughly 100 PiB of SSD storage for the KV cache, with a TTL of 3 days for agent traffic and 7 days for chatbot traffic"。YC 只說保留 72 小時 |
| 主持人講媽媽開新對話問天氣 | 已核實 | YC [0:05:41](https://www.youtube.com/watch?v=mHNKuH-9OxU&t=331s) |
| 命中率 95%→99%,成本五分之一 | 已核實,講者自己前後不一 | Liangsheng Yin,YC [1:42:19](https://www.youtube.com/watch?v=mHNKuH-9OxU&t=6129s):"you reduce the expense by five times… use four times less computation"。只算 prefill,不含 decode。「未命中 5% 變 1%」的推導是 Mia 補的,算術成立 |
| 14 家店差 28%、開閉源差 21% | **需修正(措辭)** | 數字只在投影片上,Jeff 沒唸。是 **14 個 endpoint**,不是 14 家;兩個差距用**不同指標**:開閉源用 Intelligence Index(100% 對 79%),供應商用 Endpoint Accuracy Index(100% 對 72%),都以最佳者為 100% 正規化。Artificial Analysis 原始資料未讀 |
| 15 步、每步一成,八成中招 | 已核實(原片內容) | 投影片:"At 5% per call, 54% of 15-call tasks hit a bad call; at 10%, 79%!" |
| Flappy Bird 迴圈 | 已核實 | Dan Fu,YC [0:32:00](https://www.youtube.com/watch?v=mHNKuH-9OxU&t=1910s):"if something went wrong with the quantization, suddenly the Flappy Bird won't flap anymore"。脈絡是量化品質把關 |
| 變笨的原因:壓太糙、工具格式、掛錯模型 | 已核實,原片列得更多 | Jeff Morgan,YC [0:46:34](https://www.youtube.com/watch?v=mHNKuH-9OxU&t=2784s):過度量化、故障硬體、不同版本權重、取樣設定不同、工具呼叫解析、"models being served with the wrong name" |

### 3.2 「12 倍」該怎麼讀

- 算式是 `(每天推理 GPU 小時 × 365) ÷ 訓練 GPU 小時 × 權重檔壽命年數`。三個輸入都很粗:訓練只算正式那一次;推理量是舊數字(主持人說實際更多);壽命兩年是隨口假設。
- 投影片自己也寫了另一個範圍:把第三方代管算進去是每年 12–25 倍。
- 能帶走的結論是方向:同一份權重,花在推理的運算遠多於訓練。倍數本身不要引用。

### 3.3 為什麼輸出貴:頻寬上限的算法

- 解碼每步要讀過全部權重一次,所以 `每秒 token 上限 ≈ 記憶體頻寬 ÷ 模型大小`。作者的卡是 896 ÷ 5.67 ≈ 158,實測 133.1。
- 批次能救,是因為同一趟權重讀取可以同時替很多條序列各算一步。作者的曲線:

| 同時人數 | 合計 token/秒 | 每人 token/秒 | 倍數 |
|---|---|---|---|
| 1 | 133.2 | 133.2 | 1.0 |
| 4 | 452.0 | 113.0 | 3.4 |
| 16 | 1,150.3 | 71.9 | 8.6 |
| 64 | 1,617.2 | 25.3 | 12.1 |

- 倍數隨人數遞減:64 人只有 12 倍而不是 64 倍,因為批次大了以後運算量開始變成瓶頸。

### 3.4 自己重現(作者頁原文指令)

環境:RTX 5070 Ti 16 GB、llama.cpp b12808 CUDA 版、Qwen3.5-9B Q4_K_M、不開思考、溫度 0。

```bash
# 讀題與寫字速度
llama-bench -m Qwen3.5-9B-Q4_K_M.gguf -ngl 99 -fa 1 -p 512,4096 -n 128 -r 3

# 拼車曲線
llama-batched-bench -m Qwen3.5-9B-Q4_K_M.gguf -ngl 99 -fa on -c 20480 -b 2048 -ub 512 -npp 128 -ntg 128 -npl 1,2,4,8,16,32,64

# 64 個座位的服務
llama-server -m Qwen3.5-9B-Q4_K_M.gguf -ngl 99 -fa on --jinja -np 64 -c 26624 --port 8201
```

- `-np` 是座位數,`-c` 是所有座位共分的上下文(64 × 416 = 26,624)。
- 比速度時請求要加 `"ignore_eos": true` 與固定 `max_tokens`,讓每人寫一樣長。
- 關快取的對照組在請求加 `"cache_prompt": false`。
- 作者沒交代:作業系統與驅動版本、模型檔下載來源、功率取樣時長。

### 3.5 原片有、Mia 沒講的重點

1. **四個指標**(主持人,YC [0:04:49](https://www.youtube.com/watch?v=mHNKuH-9OxU&t=279s)):首字時間、每 token 時間、吞吐、goodput。
2. **DeepSeek 線上數字(投影片):** 輸入快取命中率 96%、首字平均 400 毫秒、P99 1,000 毫秒、平均輸入 77K token、輸出每秒 230 token。出處推定是 DeepSeek 的文章,我沒讀到原文。
3. **讀題與寫字拆到不同 GPU**(Dan Fu):prefill 吃運算、decode 吃記憶體,分開部署各自調。
4. **推測解碼**(Dan Fu,YC [0:23:16](https://www.youtube.com/watch?v=mHNKuH-9OxU&t=1386s)):"you always have a little model running at the same time that's trying to preempt the big model"。
5. **路由要看快取在哪台機器**(Dan Fu):負載平衡與前綴親和要一起算。
6. **更大的互連域**(Dan Fu):以前 8 張 GPU 高速互連,現在一櫃 72 張,可把 MoE 專家分散;代價是一張壞掉拖垮 72 張。
7. **查供應商的四種方法**(Jeff Morgan):跑評測(貴且慢);工具呼叫驗證器;和參考權重比輸出分佈(約 1 美元一次);logprobs 漂移偵測(最便宜,但多數 API 不給 logprobs)。
8. **2024 年的先例**(投影片引用 Gao、Liang、Guestrin 的 Model Equality Testing,ICLR 2025):9 家供應商 31 個 Llama endpoint 中,11 個的輸出分佈與 Meta 權重不同。論文本體我沒讀。
9. **長上下文會被偷改**(Jeff Morgan):超過 20 萬 token 後要量 next-token 準確度;有些供應商會偷偷限縮上下文視窗。
10. **RadixAttention**(Liangsheng Yin):用 radix tree 管 KV Cache,自動重用共同前綴,並依快取命中排序請求。階層快取(GPU、主機記憶體、儲存)實驗讓首字時間降 56%。
11. **編譯器路線**(Joe Fioti,Luminal):用 equality saturation 搜尋運算圖,直接在真實硬體上計時,不用成本模型。

## 4. 判讀

- Mia 的實驗頁寫得夠細,可重現,這是這支影片最有價值的部分。
- 三處說得比來源滿:38 美元說成「掙」、快取價比例、14「家」。引用時以 §3.1 為準。
- 「輸出貴是物理」只對一半。頻寬上限解釋了成本方向,但 5 倍或 4 倍的定價比是各家自己訂的(DeepSeek 兩個模型就一個 4 倍一個 3 倍)。

## 5. 應用案例

1. **寫 API 程式省錢:** 系統提示的固定內容放最前面,時間戳、使用者名、亂數放最後面。Claude 的快取讀取是原價 5%,前綴變一個字就整段重算。
2. **不急的批量工作:** 夜間摘要、資料標註走 Batch API 五折;注意它不能和快速模式併用。
3. **自架模型給小團隊用:** 用 `llama-server -np 8` 開 8 個座位。依作者曲線,8 人同時用時每人仍有約 100 token/秒,總吞吐是單人的 6 倍。
4. **挑供應商:** 拿自己的 20 個真實任務(含工具呼叫)到每家跑一次,記錄工具呼叫錯誤率與輸出長度;便宜得離譜的那家優先懷疑量化或模型名稱。
5. **Agent 可靠度預算:** 15 步任務要整體九成成功,每步失敗率得壓到約 0.7% 以下(1 − 0.9^(1/15))。這是我依原片公式反推的,用來決定要不要加重試或驗證步驟。
6. **減少客套話:** 在系統提示要求「直接回答,不要開場白」。輸出按 5 倍價計,省的是最貴的那一段。

## 6. 字幕還原

**Mia(Whisper 逐字稿):**

| 逐字稿 | 還原 | 依據 |
|---|---|---|
| 独提 | 读题 | 上下文、作者頁 |
| 131 鸟 | 131 秒 | 作者頁 130.9 秒 |
| 超上笔记 | 抄上笔记(快取命中) | 上下文 |
| KVCash | KV Cache | 說明欄標籤 |
| Cloud Opus | Claude Opus | 價格頁 |
| 家电 | 家店(供應商) | 章節標題「换家店就变笨」 |
| B 原模型 | 闭源模型 | YC 投影片 |
| 120 币 | 120B | 模型名 gpt-oss-120b |
| 原助理 | 原著里 | 上下文 |
| 比进命重率 | 缓存命中率(推定) | YC 原片 |
| 「只收 1% 的钱」「1% 的 50%」 | 原話不確定(推定為「一成」之類的比例) | 官方是 5% 與 2%,以官方為準 |

**YC 原片(英文自動字幕):** Ollama 被聽成 "Alama";SGLang 被聽成 "SG length";RadixArk 被聽成 "Red Hat Arc";Kimi 被聽成 "Kimmy" 或 "Gemini"(所以 "Gemini K2 tool verifier" 推定是 Kimi K2);KV 被聽成 "KB"。

## 相關筆記

- [[kv-cache]] — KV Cache 的原理與記憶體成本
- [[inference-engines-llamacpp-vllm-sglang-tensorrt]] — llama.cpp、vLLM、SGLang、TensorRT 的定位
- [[llm-quantization-q4-q8-gguf-qat-explained-mia]] — 同作者:量化壓太糙會怎樣
- [[token-saving-three-moves-context-control]] — prompt cache 與額度的實務
- [[ai-compute-token-economics]] — 算力與 token 的經濟帳
- [[jalapeno-inference-benchmark-boundaries]] — 推理跑分的邊界與讀法

## 來源

- Mia 码上 AI:〈推理比训练重要 12 倍?我拿显卡验证了 YC 这堂课〉 https://www.youtube.com/watch?v=zfScEvQh0hg (2026-12-10;該片無字幕,逐字稿以 CPU 版 faster-whisper 轉錄,非官方字幕)
- Y Combinator:〈Why Inference Matters 12x More Than Training | YC Paper Club〉 https://www.youtube.com/watch?v=mHNKuH-9OxU (2026-10-24,英文自動字幕)
- 作者實驗頁(指令與全部數字) https://miaainow.com/llm-inference/
- DeepSeek-V3 論文 https://arxiv.org/abs/2412.19437
- DeepSeek DeepInfer 倉庫(部署問答 `doc/inference_deployment_qa.md`) https://github.com/deepseek-ai/DeepInfer
- Anthropic 價格頁 https://platform.claude.com/docs/en/about-claude/pricing
- Anthropic fast mode 文件 https://platform.claude.com/docs/en/build-with-claude/fast-mode
- DeepSeek 價格頁 https://api-docs.deepseek.com/quick_start/pricing
- Nvidia RTX 5070 系列規格頁 https://www.nvidia.com/en-us/geforce/graphics-cards/50-series/rtx-5070-family/
