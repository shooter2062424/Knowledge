# vLLM 在做什麼:PagedAttention、chunked prefill、連續批處理、多卡切分與前綴快取(對回論文與原始碼)

**主題分類:** 科技 / LLM 內部機制 / 推論(inference)
**來源:** YouTube〈How vLLM helps with inference.. / vLLM explained simply..〉(Caleb Writes Code,2026-12-15 上傳,14:13,英文;**YouTube 自動英文字幕**,含時間)
**整理日期:** 2026-12-16
**立場:** 說明欄第一行是 PostHog 追蹤連結,[6:42](https://www.youtube.com/watch?v=_kpG-y6DGWY&t=392)–[7:51](https://www.youtube.com/watch?v=_kpG-y6DGWY&t=461) 為 **PostHog 業配段**(PostHog MCP),本文略過。頻道為個人頻道,無自家產品。
**核實依據:** 讀了 vLLM 論文全文(arXiv 2309.06180)、vLLM 官方文件與 V1 部落格,並 `git clone --depth 1` vLLM(`1cc16e7`,2026-12-15)讀 `vllm/v1/core/` 的 scheduler、kv_cache_manager、block_pool、kv_cache_utils 與 `vllm/config/`(已刪除 clone)。GitHub star:98,898(`gh api`,2026-12-16)。

## 重點整理

- **vLLM 是跑在 CPU 上的調度層**:GPU 放權重與 KV cache,vLLM 決定每一步哪些 token 進 GPU、KV cache 放哪。兩個目標是 throughput(每秒產生的 token 數)與 concurrency(同時服務的使用者數)。
- **PagedAttention**:KV cache 不再要求一整段連續記憶體,而是切成固定大小的 block,用 block table 對應邏輯位置與實體 block(論文 §4.2)。論文實測舊系統只有 **20.4%–38.2%** 的 KV cache 記憶體真正存 token 狀態,浪費主要來自預留、內部碎片與外部碎片。論文宣稱同延遲下吞吐為既有系統的 **2–4 倍**。
- ⚠️ **影片的「16 tokens 一個 block、4096 token 切成 256 塊」是論文的預設,不是現在 vLLM 的預設**:論文把預設 block size 設為 16,但 2026-12 的 `main` 原始碼 `CacheConfig.DEFAULT_BLOCK_SIZE = 64`(平台可覆寫)。算術本身(4096 ÷ 16 = 256)沒錯,影片也只說 "let's say"。
- **chunked prefill 現在預設開啟**(V1 引擎,2025-01 公布;官方優化文件寫「whenever possible」)。V1 排程器沒有「prefill 階段」與「decode 階段」的區分,每個請求只有「已算 token 數」與「目標 token 數」,每步在固定 token 預算內分配,所以長 prompt 自然被切塊並和 decode 混批。
- **連續批處理(continuous batching)不是 vLLM 發明的**,論文引用的是 iteration-level scheduling(Orca,論文參考文獻 [60]);vLLM 的貢獻是讓記憶體管理跟得上它。
- **多卡切分**:tensor parallel(TP,層內切)、pipeline parallel(PP,按層切)、data parallel(DP,整份複製)在 vLLM 都是參數(`tensor_parallel_size`、`pipeline_parallel_size`、`data_parallel_size`),MoE 另有 `enable_expert_parallel`(預設 False)。
- **前綴快取(APC)**:V1 預設開啟,以 block 為單位算 hash(含前綴所有 token),只快取「完整 block」,空閒 block 以 **LRU** 回收,**沒有 TTL**。這和 Anthropic 的 prompt caching(5 分鐘或 1 小時 TTL,按寫入/讀取倍率計價)是不同機制:vLLM 是「記憶體滿了才淘汰最久沒用的」。
- **影片講得鬆的地方**:「權重也像 KV cache 一樣被轉成小 block 分散到多卡」只是類比,TP/PP 是依張量維度或層切分,不是 PagedAttention 的分頁;見查證附錄。

## 1. 問題:幾何形狀不可預測 [0:42]

影片先把挑戰講成「geometry」:每個請求進來多少 token、之後會生成多少 token,事先都不知道([0:31](https://www.youtube.com/watch?v=_kpG-y6DGWY&t=21) 起)。預留太多 → 同時能服務的人變少(concurrency 降);預留太少 → 不夠要重來或搬資料,throughput 降。論文 §3 的量化版本是:既有框架要求 tensor 放在連續記憶體,於是替每個請求預留「最大可能長度」的整塊空間,造成三種浪費(預留、內部碎片、外部碎片)。

## 2. 記憶體:PagedAttention([2:01](https://www.youtube.com/watch?v=_kpG-y6DGWY&t=111) 起)

影片說注意力 kernel 預期 KV cache 連續擺放;vLLM 改成固定大小 block,用「虛擬表」對照([2:40](https://www.youtube.com/watch?v=_kpG-y6DGWY&t=150),字幕寫 "virtual table in the CPU")。對回論文:

- KV block manager 在 CPU 維護 **block table**,記錄每個邏輯 block 對應的實體 block 與已填位置數(論文 §4.2)。
- 不必一開始就預留到最大長度,**需要才配新 block**;一個請求最多浪費最後一個 block 的尾巴。
- block size 是取捨:太小則 GPU 一次處理的位置少、利用率差;太大則內部碎片多。論文 §7.2:ShareGPT 上 16–128 都不錯,Alpaca(序列短)上大 block 明顯變差,故預設 16。
- 原始碼 `kv_cache_manager.py` 的 `allocate_slots()`、`free()` 管理配置與釋放,`block_pool.py` 管 block 池與空閒佇列。

```mermaid
flowchart LR
    A["請求 token 序列<br/>例:4096 個 token"] --> B["切成邏輯 block<br/>每塊 16 個 token(論文預設)"]
    B --> C["CPU 端 block table<br/>邏輯 block 對應實體 block"]
    C --> D["GPU 記憶體<br/>實體 block 不必相鄰"]
    D --> E["PagedAttention kernel<br/>依 block table 逐塊讀取"]
```

## 3. 計算:prefill 與 decode 互相打架 [3:21]

影片的情境:三個人在 vibe coding、持續生成 token(decode),此時新使用者丟進 10,000 token 文件(prefill)([3:21](https://www.youtube.com/watch?v=_kpG-y6DGWY&t=191))。prefill 一次吃大量 token、偏運算受限;decode 一次一個 token、偏記憶體頻寬受限。若讓 10,000 token 整塊先跑,另外三個人的下一個 token 就被卡住。

- **chunked prefill**([4:28](https://www.youtube.com/watch?v=_kpG-y6DGWY&t=258)):把 prefill 按預算切塊,與 decode 混在同一步。`vllm/config/scheduler.py` 中 `enable_chunked_prefill: bool = True`,註解寫實際值由 `EngineArgs.create_engine_config` 決定。官方優化文件(`docs/configuration/optimization.md`)寫 V1 中「chunked prefill is enabled by default whenever possible」,且**排程優先處理 decode**,剩餘的 `max_num_batched_tokens` 預算才分給 prefill,放不下就自動切塊。
- **連續批處理**([5:23](https://www.youtube.com/watch?v=_kpG-y6DGWY&t=313)):decode 內部不能把同一個請求的多個 token 並行(自迴歸),但可以把多個請求的下一個 token 湊成一批;每步結束後完成的請求離開、新請求補進來。
- **兩者合併**([5:42](https://www.youtube.com/watch?v=_kpG-y6DGWY&t=332)):影片稱 "unified continuous batching and chunked prefill"。原始碼 `scheduler.py` 的 `schedule()` 開頭註解正是這個意思:

```python
# There's no "decoding phase" nor "prefill phase" in the scheduler.
# Each request just has the num_computed_tokens and num_tokens_with_spec ...
# This is general enough to cover chunked prefills, prefix caching,
# speculative decoding ...
```

  每步有一個 `token_budget`,先服務執行中的請求,再看等待佇列;每個請求被分配的 token 數可能是 1(純 decode)或一大塊(prefill 的一段)。

```mermaid
flowchart TD
    S["每個排程步驟"] --> T["token 預算<br/>max_num_batched_tokens"]
    T --> R["先排執行中請求<br/>多半是 decode,每人 1 個 token"]
    R --> W["剩餘預算給等待中請求<br/>長 prompt 只取一段"]
    W --> G["同一步一起送進 GPU"]
    G --> S
```

## 4. 多卡切分:TP / PP / DP / expert parallel([8:00](https://www.youtube.com/watch?v=_kpG-y6DGWY&t=470) 起)

影片用「8 張 GPU」的圖說明:垂直切成層段是 pipeline、水平切開每層是 tensor,再整份複製是 data。對回官方文件(`docs/serving/parallelism_scaling.md`、`docs/configuration/optimization.md`):

| 方式 | 參數 | 官方描述 |
|---|---|---|
| Tensor parallel | `tensor_parallel_size` | 模型放得進單機多卡時使用;實作含 Megatron-LM 的 tensor parallel 算法;單節點內建議用它 |
| Pipeline parallel | `pipeline_parallel_size` | 沿層切分,支援不均勻切;跨節點時常與 TP 並用(例:TP=8、PP=2 為兩個 8 卡節點);沒有 NVLink 的卡(如 L40S)偏好 PP |
| Data parallel | `data_parallel_size` | 可與其他並行策略組合 |
| Expert parallel | `enable_expert_parallel`(預設 False) | MoE 專家分散到多卡 |

增加 TP 或 PP 還有一個作用:讓每張卡的權重變少、留出更多 KV cache 空間(官方在「搶占」段落建議)。影片的例子:`vllm serve` 跑 70B Llama 時加這些旗標([8:41](https://www.youtube.com/watch?v=_kpG-y6DGWY&t=511))。

## 5. 更高一層:disaggregated inference 與路由([11:22](https://www.youtube.com/watch?v=_kpG-y6DGWY&t=672) 起)

影片說 llm-d(字幕寫 "LLaMA-D",推定)與 NVIDIA Dynamo 是比 vLLM 再高一層的抽象,負責協調跨叢集的多個引擎;並提到「prefill 與 decode 分開、各用專長硬體」([11:57](https://www.youtube.com/watch?v=_kpG-y6DGWY&t=707)),例如 H100 做 prefill、H200 做 decode([12:26](https://www.youtube.com/watch?v=_kpG-y6DGWY&t=736)),甚至本機 RTX 5090 做 prefill、Mac Studio 做 decode([12:57](https://www.youtube.com/watch?v=_kpG-y6DGWY&t=767))。

vLLM 官方 `docs/features/disagg_prefill.md` 確實有這個(**標示實驗性**),把 prefill 與 decode 放在不同 vLLM 實例,透過 NixlConnector、MooncakeConnector、LMCache 等傳 KV;好處是分別調 TTFT 與 ITL、控制尾端延遲,**文件明寫「不提升 throughput」**。這和影片「看起來大材小用但可混搭硬體」的說法方向一致,但官方沒有指定 H100/H200 分工,該搭配的理由本次未能核實。`docs/deployment/integrations/dynamo.md` 存在,代表 vLLM 文件有整合 Dynamo 的頁面。

## 6. 前綴快取(APC)與 Anthropic prompt caching 的差別([13:11](https://www.youtube.com/watch?v=_kpG-y6DGWY&t=781) 起)

影片:vLLM 用 hash table 把 token 前綴對應到 KV block,記憶體滿時依 recency 淘汰,沒有 TTL。原始碼與文件的對照:

- `docs/design/prefix_caching.md`:每個 block 的 hash = 父 block hash + 本 block token + 額外值(LoRA ID、多模態輸入 hash、cache salt)。**只快取完整 block**。v0.11 起預設 `sha256`(`prefix_caching_hash_algo`),也有 `sha256_cbor`、`xxhash`。
- `vllm/config/cache.py`:`enable_prefix_caching: bool = True`。
- `kv_cache_utils.py` 的 `FreeKVCacheBlockQueue`:雙向鏈結串列,最久沒用的在最前面(LRU);同一時間釋放的 block 中,前綴鏈更尾端的先被淘汰。
- V1 部落格:「near-zero overhead,所以 V1 預設開啟」,命中率 0% 時吞吐只掉不到 1%。
- Anthropic 官方 prompt caching 文件:預設 5 分鐘 TTL(寫入 1.25 倍),可選 1 小時(寫入 2 倍);讀取倍率依模型為 0.1 倍或更低(Opus 5.5、Sonnet 5.5 為 0.05 倍)。那是**計費與保留時間的產品設計**,vLLM 沒有等價的 TTL 與計價層。
- 命中規則的細節:APC 只重用「從 prompt 開頭起最長的、完整且已快取的 block 連續段」;因為每個 block 的 hash 含前面所有 token,中間改一個 token,後面全部重算。

## 7. 增補:60 秒版,給沒聽過 vLLM 的人(2026-12-26,來源:xajeel Short)

> **來源影片:** xajeel〈[How vLLM actually works (in 60 seconds)](https://www.youtube.com/shorts/ReQZ8PqCQM0)〉,1:08,2026-12-22。該片沒有抓到字幕,逐字稿用 faster-whisper large-v3-turbo 轉錄,非官方字幕。作者說明是四支系列的第一支;未見業配。

**一句話版本**([1:00](https://www.youtube.com/watch?v=ReQZ8PqCQM0&t=50s)):模型是大腦,GPU 是肌肉,vLLM 是交通指揮。

影片講的順序:

1. 每個輸出 token 都要經過推論引擎;模型權重放在 GPU 的高頻寬記憶體(HBM)。
2. vLLM 的排程部分跑在 CPU,像作業系統一樣決定 token 怎麼生成、送回給誰([0:16](https://www.youtube.com/watch?v=ReQZ8PqCQM0&t=6s))。
3. 一個人聊天很簡單;數百個使用者與 coding agent 同打一張 GPU 時,卡在吞吐與併發([0:35](https://www.youtube.com/watch?v=ReQZ8PqCQM0&t=25s))。
4. 解法三件:作業系統式的 GPU 記憶體管理(PagedAttention)、動態批次、跨多卡切分。

和本文其他段落對照後要補的:

| 影片或畫面說法 | 判定 | 說明 |
|---|---|---|
| 畫面寫 PagedAttention 區塊「zero waste」 | ⚠️ 需修正 | [vLLM 2023 部落格](https://vllm.ai/blog/2023-06-20-vllm):浪費只出現在序列最後一個 block,實務上低於 4%,不是零;舊系統浪費 60%–80% |
| 說明欄「吞吐最高 24 倍」 | ✅ 已核實,要帶條件 | 同一部落格:相對 HuggingFace Transformers 最高 24 倍(LLaMA-7B/A10G 與 LLaMA-13B/A100,ShareGPT 長度分佈);相對 TGI 最高 3.5 倍。是 2023 年的比較,不能套到今天的其他引擎 |
| vLLM 跑在 CPU 上調度 | ✅ 已核實,補一點 | [V1 架構文件](https://github.com/vllm-project/vllm/blob/main/docs/design/arch_overview.md):API server 與 engine core(排程、KV cache)是 CPU 行程,每張 GPU 另有一個 worker 行程執行模型。「vLLM 在 CPU、模型在 GPU」是簡化 |
| 「vLLM 源自 UC Berkeley」 | ✅ 已核實 | 部落格 |

**應用案例:** 要向非工程同事解釋「為什麼自架模型不能只買 GPU」,用這支 68 秒短片加上一個數字就夠:同一張卡,記憶體管理不同,能同時服務的人數差很多。要調參數時再看 [[vllm-pagedattention-engine-parameters-xiaobai-debug]]。

## 應用案例

1. **客服機器人固定 2,000 token 的系統提示詞**:每次請求前綴相同,APC 讓這段 KV block 直接重用,首 token 時間下降。注意 block 對齊:只有「完整 block」會被重用,所以把易變內容(使用者名稱、時間戳)放到 prompt 後面,別放前面,否則整段前綴 hash 都不同。
2. **十位同事共用一台 8 卡機器跑 coding agent**:長上下文的 prefill 容易卡住別人的 decode。保持 chunked prefill 開啟,並用 `max_num_batched_tokens` 控制每步預算(官方文件說明調大偏向吞吐與 TTFT、調小偏向 ITL;細節見[[vllm-pagedattention-engine-parameters-xiaobai-debug]])。
3. **模型太大單卡放不下**:單機 4 卡先試 `tensor_parallel_size=4`;跨兩個 8 卡節點用 TP=8、PP=2。官方也提醒 TP 過大會增加同步開銷,所以不是越大越好。
4. **log 出現搶占(preemption)警告**:官方建議的處理是調高 `gpu_memory_utilization`、增加 TP/PP 讓每卡留更多 KV cache,或減少 `max_num_seqs`;搶占的請求之後會被重算,延遲會變差。

## 附錄:查證紀錄

| 主張 | 影片時間 | 一手來源 | 結果 |
|---|---|---|---|
| KV cache 分成固定大小 block、用表對照實體位置 | [2:21](https://www.youtube.com/watch?v=_kpG-y6DGWY&t=131) | 論文 §4.2 block table;`kv_cache_manager.py`、`block_pool.py` | ✅已核實 |
| 「16 tokens/block;4096 → 256 塊」 | [2:21](https://www.youtube.com/watch?v=_kpG-y6DGWY&t=131)、[2:28](https://www.youtube.com/watch?v=_kpG-y6DGWY&t=138) | 論文 §7.2 預設 16;`vllm/config/cache.py` 現為 `DEFAULT_BLOCK_SIZE = 64` | ⚠️需修正:算術正確但現行預設已不是 16(影片僅說 "let's say") |
| 「虛擬表在 CPU、區塊在 GPU」 | [2:40](https://www.youtube.com/watch?v=_kpG-y6DGWY&t=150) | 論文 §4.2:KV block manager 在 CPU 維護 block table | ✅已核實 |
| 計算在暫存器、不在記憶體 | [3:00](https://www.youtube.com/watch?v=_kpG-y6DGWY&t=170) | 屬一般 GPU 架構常識,本次未讀專屬一手來源 | ❓未能核實 |
| 自 2025 年初 vLLM 預設 chunked prefill | [4:28](https://www.youtube.com/watch?v=_kpG-y6DGWY&t=258) | V1 部落格(2025-01-27);`optimization.md`;`config/scheduler.py` | ✅已核實(部落格只談 V1 排程器統一 token 預算,「預設開啟」的證據是文件與現行程式碼) |
| decode 不能並行單請求、但可批多請求(連續批處理) | [5:10](https://www.youtube.com/watch?v=_kpG-y6DGWY&t=300) | 論文 §2.3/§3 iteration-level scheduling(Orca [60]) | ✅已核實(該技術非 vLLM 原創) |
| 連續批處理與 chunked prefill 合併成統一排程 | [5:42](https://www.youtube.com/watch?v=_kpG-y6DGWY&t=332) | `scheduler.py` `schedule()` 註解與 `token_budget`;V1 部落格 | ✅已核實 |
| 權重也「轉成小 block」分散到多 GPU | [8:28](https://www.youtube.com/watch?v=_kpG-y6DGWY&t=498) | `parallelism_scaling.md`:TP 依 Megatron 算法切張量、PP 按層切 | ⚠️需修正:是類比,不是 PagedAttention 的分頁 |
| TP、PP、DP 三個旋鈕控制切分 | [8:41](https://www.youtube.com/watch?v=_kpG-y6DGWY&t=511) | `config/parallel.py` 三個 size 欄位與預設 1 | ✅已核實 |
| MoE 專家可分散到多卡,vLLM 支援 | [10:44](https://www.youtube.com/watch?v=_kpG-y6DGWY&t=634) | `config/parallel.py` `enable_expert_parallel` | ✅已核實 |
| 專家「各有自己的 bias」 | [10:36](https://www.youtube.com/watch?v=_kpG-y6DGWY&t=626) | 未讀任何 MoE 模型一手資料 | ❓未能核實(字幕可能聽錯) |
| llm-d、NVIDIA Dynamo 是 vLLM 之上的一層 | [11:27](https://www.youtube.com/watch?v=_kpG-y6DGWY&t=677) | vLLM `docs/deployment/integrations/dynamo.md`、`docs/deployment/k8s.md` 提及;未讀 llm-d 與 Dynamo 本身原始碼 | ❓未能核實(僅確認 vLLM 文件有整合頁) |
| prefill/decode 分離 | [11:57](https://www.youtube.com/watch?v=_kpG-y6DGWY&t=707) | `docs/features/disagg_prefill.md`(實驗性;不提升 throughput) | ✅已核實 |
| H100 做 prefill、H200 做 decode 各有專長 | [12:26](https://www.youtube.com/watch?v=_kpG-y6DGWY&t=736) | 官方文件沒有指定硬體搭配 | ❓未能核實 |
| 本機 RTX 5090 做 prefill、Mac Studio 做 decode | [12:57](https://www.youtube.com/watch?v=_kpG-y6DGWY&t=767) | 說明欄與畫面無出處 | ❓未能核實(影片自述「有些人」) |
| vLLM 的 APC 以 hash table 對應前綴與 block | [13:28](https://www.youtube.com/watch?v=_kpG-y6DGWY&t=798) | `prefix_caching.md`、`kv_cache_utils.py`、`block_pool.py` | ✅已核實 |
| 依 recency 淘汰、沒有 TTL | [13:31](https://www.youtube.com/watch?v=_kpG-y6DGWY&t=801) | `FreeKVCacheBlockQueue` 註解寫 LRU;`vllm/v1/core/` 內搜尋 ttl 無相關實作 | ✅已核實(對照 Anthropic prompt caching 有 5 分鐘/1 小時 TTL ✅) |
| Anthropic 與 OpenAI 的快取模式與 vLLM 不同 | [13:44](https://www.youtube.com/watch?v=_kpG-y6DGWY&t=814) | Anthropic 官方文件已讀;OpenAI 文件本次未讀 | ❓OpenAI 部分未能核實 |
| 低階:llama.cpp 把多出的權重溢到 RAM/SSD | [8:03](https://www.youtube.com/watch?v=_kpG-y6DGWY&t=473) | 本次未讀 llama.cpp 原始碼(另見[[inference-engines-llamacpp-vllm-sglang-tensorrt]]) | ❓未能核實 |
| PostHog MCP 有 1,300+ 工具 | [7:41](https://www.youtube.com/watch?v=_kpG-y6DGWY&t=451) | 業配段、與主題無關,未查 | ❓未能核實 |

**字幕還原(自動字幕 → 推定正確詞)**

| 字幕寫法 | 推定正確 | 依據 |
|---|---|---|
| page attention、Page attention | PagedAttention | 論文與官方文件拼法 |
| LLaMA-D | llm-d(推定) | 上下文是 vLLM 之上的分散式推論框架,與 NVIDIA Dynamo 並列 |
| VLLM / vLLM 大小寫混用 | vLLM | 專案名稱 |
| APC 「automatic prefix caching」 | Automatic Prefix Caching | `docs/features/automatic_prefix_caching.md` |
| "each with their own bias"([10:36](https://www.youtube.com/watch?v=_kpG-y6DGWY&t=626)) | 語意不明(推定為專家各自權重) | 未能確定 |

## 相關筆記

- [[inference-engines-llamacpp-vllm-sglang-tensorrt]] — 同頻道前一支:四大推論引擎各解哪個問題
- [[vllm-pagedattention-engine-parameters-xiaobai-debug]] — vLLM 實際參數與調參順序(讀過原始碼預設值)
- [[kv-cache]] — KV cache 本身是什麼、為何吃記憶體
- [[inference-12x-training-yc-paper-club-decode-batching-kv-cache-provider-gap-mia]] — decode 頻寬上限、批次與前綴快取實測
- [[defeating-nondeterminism-batch-invariance]] — 批次組成如何影響輸出一致性
- [[nvidia-moat-memory-bandwidth-cuda-software]] — 記憶體頻寬與軟體堆疊為何是護城河

## 來源

- 影片:[How vLLM helps with inference..](https://www.youtube.com/watch?v=_kpG-y6DGWY)(Caleb Writes Code,2026-12-15;YouTube 自動英文字幕)
- 論文:[Efficient Memory Management for Large Language Model Serving with PagedAttention(Kwon et al., SOSP 2023)](https://arxiv.org/abs/2309.06180)
- 原始碼:[vllm-project/vllm](https://github.com/vllm-project/vllm)(`vllm/v1/core/sched/scheduler.py`、`vllm/v1/core/kv_cache_manager.py`、`vllm/v1/core/block_pool.py`、`vllm/v1/core/kv_cache_utils.py`、`vllm/config/cache.py`、`vllm/config/scheduler.py`、`vllm/config/parallel.py`)
- 文件:[Automatic Prefix Caching 設計文件](https://github.com/vllm-project/vllm/blob/main/docs/design/prefix_caching.md)、[Optimization and Tuning](https://github.com/vllm-project/vllm/blob/main/docs/configuration/optimization.md)、[Parallelism and Scaling](https://github.com/vllm-project/vllm/blob/main/docs/serving/parallelism_scaling.md)、[Disaggregated Prefilling](https://github.com/vllm-project/vllm/blob/main/docs/features/disagg_prefill.md)
- 部落格:[vLLM V1 Alpha Release(2025-01-27)](https://vllm.ai/blog/2025-01-27-v1-alpha-release)
- Anthropic:[Prompt caching 官方文件](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- 短片:[How vLLM actually works (in 60 seconds)](https://www.youtube.com/shorts/ReQZ8PqCQM0)(xajeel,2026-12-22;faster-whisper 轉錄,非官方字幕)
- 部落格:[vLLM: Easy, Fast, and Cheap LLM Serving with PagedAttention(2023-06-20)](https://vllm.ai/blog/2023-06-20-vllm)
- 文件:[vLLM V1 架構總覽](https://github.com/vllm-project/vllm/blob/main/docs/design/arch_overview.md)
