# MFlashKV:把 KV cache 放到 SSD 上,推理速度還能接近全放顯存(MiniMax,模型與儲存協同設計)

> 整理自 YouTube 頻道 **轩辕的编程宇宙**〈[GPU被卡脖子，MiniMax把KV Cache放到硬盘，绝地反击，一个动画彻底搞懂！](https://www.youtube.com/watch?v=jlzn0KLOFik)〉(2026-12-10,22:14,動畫講解)。
>
> 該片無字幕,**逐字稿以 CPU Whisper 轉錄、非官方字幕**。
>
> ⚠️ **自我推廣**:說明欄附作者自己的圖文教程(xuanyuancode.com)與自家動畫製作網站(svganimate.ai)。
>
> ✅ 已讀 **MFlashKV 論文**(repo 內 `docs/MFlashKV-MiniMax.pdf`,35 頁,抽文字閱讀)與 `MiniMax-AI/MFlashKV` 的 README、DESIGN.md(clone 閱讀,未執行)。**論文數字是 MiniMax 在自家叢集上量的,沒有獨立第三方復現。**

## 重點整理

- **問題**:agent 的上下文一路追加,一個會話的 KV cache 中位數 5.48 GB,等工具回來時也不能丟;兩台伺服器組成的推理單元掛著 1,700–4,000 個會話,要 9.4–21.9 TB。
- **價格**(論文估算):HBM 220 美元/GB、DRAM 10–34 美元/GB、SSD 1.25 美元/GB。
- **解法**:只有稀疏注意力挑中的少數區塊需要回到顯存。難處是「要讀哪些」太晚才知道,所以 MiniMax **改模型**:讓第 ℓ 層的索引器直接用第 ℓ−2 層的狀態決定要讀哪些區塊,騰出 1.5 層的時間去讀盤。
- **結果**(論文):KV 還塞得進顯存時,吞吐是全 HBM 的 99.3%;比同樣用 SSD 的 Janus 高 1.5–1.8 倍;比把 KV 放 DRAM 的 HiSparse 峰值高 25.3%。
- ⚠️ **不是外掛式加速器**:一大半效果來自模型是為它訓練的。開源的是底層讀寫引擎與一個 GPU 端 LRU 庫。

## 一、為什麼會想到硬碟([0:58 起](https://www.youtube.com/watch?v=jlzn0KLOFik&t=108s))

前情提要是長上下文的注意力成本與稀疏注意力,本庫見 [[long-context-attention-mha-to-csa-xuanyuan|MHA 到 CSA]] 與 [[kv-cache]]。

| 介質 | 成本(每 GB) | 4 KiB 讀取延遲(論文 Table 1,P50) |
|---|---|---|
| HBM(顯存) | 220 美元 | 不在此表 |
| DRAM(主記憶體) | 10–34 美元 | 不在此表 |
| 本機 NVMe SSD | 1.25 美元 | 32.3 µs |
| 遠端 SSD(走 RoCEv2) | 同上 | 65.6 µs;16 塊一個接一個完成要 802.1 µs;64 塊批次提交只要 137.0 µs |

一層 decode 約 812 µs,所以「一塊一塊串行讀」會吃掉整層時間([3:50 起](https://www.youtube.com/watch?v=jlzn0KLOFik&t=220s)、[16:55 起](https://www.youtube.com/watch?v=jlzn0KLOFik&t=1005s))。

目標模型是 MiniMax-M4(3 兆參數級、68 層),稀疏注意力以 **16 個 token 為一塊**挑選。

## 二、先看「猜」的做法為什麼不行([5:29 起](https://www.youtube.com/watch?v=jlzn0KLOFik&t=319s))

把模型當黑盒子的系統(影片說的「Genos」,論文是 **Janus**)用上一層的狀態**預測**這層要讀哪些塊,到了再用真正的輸入算一次、補讀漏掉的。MiniMax 在自家模型上量到三個問題:

1. **猜不準**:中位層漏掉 12.4%(提前一層的 attention 前狀態)到 18.0%(提前兩層),最差的層漏掉 47–54%。
2. **索引器算兩遍**:就算全猜中,也要等第二遍算完。
3. **提前量不夠**:直接用兩層前的狀態又不訓練,RULER-32K 多鍵檢索準確率 81.8% 掉到 70.2%([6:44 起](https://www.youtube.com/watch?v=jlzn0KLOFik&t=394s))。

## 三、MFlashKV 的四招

```mermaid
flowchart LR
    A["第 ℓ-2 層<br/>pre-MoE 狀態"] --> B["第 ℓ 層索引器<br/>掃壓縮後的 FP4 索引"]
    B --> C["最終要讀的區塊清單<br/>不再重算、不補讀"]
    C --> D["GPU 端 LRU 快取<br/>只把沒命中的交給 SSD"]
    D --> E["GPU 透過 RDMA<br/>寫遠端 NVMe 佇列與 doorbell"]
    E --> F["第 ℓ 層注意力<br/>使用前檢查完成"]
```

### 1. 兩層前瞻(Two-Layer Lookahead,[7:16 起](https://www.youtube.com/watch?v=jlzn0KLOFik&t=426s))

兩層前的狀態和本層輸入很接近(依目標層正規化後,餘弦相似度 0.85 到 0.90 以上),所以**訓練時就規定**索引器用它來挑,挑出來的就是最終答案。挑選在第 ℓ−2 層的 MoE 區塊期間做,讀取在整個第 ℓ−1 層期間做,合計約 1.5 層的窗口([8:39 起](https://www.youtube.com/watch?v=jlzn0KLOFik&t=509s))。

訓練細節(影片沒講):索引分支用 **KL 蒸餾損失**去對齊主分支實際的注意力分布,並且 `stop gradient` 不讓它動到主幹;不必從零重訓,是在中途的 checkpoint 上分兩階段接著訓練。這和 [[kv-cache]] §10.6 的 MSA「讓選擇器學精確注意力會要什麼」是同一條線。

### 2. Softmax Pool 加 FP4:把索引壓小([9:14 起](https://www.youtube.com/watch?v=jlzn0KLOFik&t=544s))

稀疏注意力省下算力後,瓶頸搬到索引器(要掃全部歷史)。解法是每 4 個索引 K 合成 1 個,權重由一個可訓練的探針向量做 softmax 決定,再用 FP4 存:一個 16-token 區塊的索引從 4,096 B 降到 288 B(**14.2 倍**),索引因此可以常駐顯存。

為什麼不能直接平均:4 倍 AvgPool 不訓練時,RULER-32K 多鍵檢索從 81.8% 掉到 **28.2%**([10:24 起](https://www.youtube.com/watch?v=jlzn0KLOFik&t=614s))。⚠️ 影片沒提的同表數字:Softmax Pool **同樣不訓練**時是 53.2%,和兩層前瞻一起開且不訓練只剩 32.8%。也就是說「探針」只是起點,**真正把準確率拉回來的是繼續訓練**。

⚠️ **需修正**:影片說「100 萬 token 時,索引器佔每層一半以上時間」。論文是**在大 batch 才成立**:decode 時 batch 2 只有 16%,batch 64 是 56%,batch 128 是 63%。

### 3. 一個區塊正好一個 4 KiB 頁([11:26 起](https://www.youtube.com/watch?v=jlzn0KLOFik&t=676s))

128 個查詢頭共用**同一條 256 維向量**當 K 和 V(MQA 推到極致):K 用全部 256 維,前 64 維加 RoPE;V 直接用後 192 維。FP8 一維一位元組,16 token × 256 B = 4,096 B。於是**模型挑的單位、顯存快取的單位、SSD 讀取的單位三者相同**,缺一塊就讀一頁,沒有浪費(若只讀單個 token 的 256 B,也要傳 4 KiB,93.8% 是浪費)。

再加兩個快取手段:每張 GPU 一個跨層、跨請求共享的 **exact-LRU 池**;prefill 結束時把尾段 token 挑中的塊**預熱**進 decode 端快取。論文:單請求命中率 81.6% → **90.5%**,decode 期間的 SSD 讀取少 25%([13:24 起](https://www.youtube.com/watch?v=jlzn0KLOFik&t=794s))。

### 4. 讓 GPU 直接驅動 SSD([13:43 起](https://www.youtube.com/watch?v=jlzn0KLOFik&t=813s))

DMA 只解決搬資料,**發命令、按 doorbell、處理中斷仍是 CPU 的事**。用 CPU 驅動 8 顆 SSD 做 4K 隨機讀,fio 要 27.8 個核心,加到 42.4 個核心吞吐不再增加;GPU 直接發命令則幾乎隨 SSD 數線性成長(每顆一個 job 就到 28.2 MIOPS)。

做法:儲存節點裝核心模組接管 SSD 控制器,把提交佇列、完成佇列、doorbell、暫存區暴露成可遠端存取的記憶體;GPU 用 RDMA 寫命令。讀取拆成 **submit**(發完立刻返回,GPU 去算第 ℓ−1 層)與 **finish**(用之前才檢查完成佇列)兩個核心,因為 GPU 沒有中斷機制,原地輪詢會佔住算力。批次提交加上不等待,讓 SSD 延遲藏進計算時間。

## 四、效果與限制

| 指標(論文) | 數值 |
|---|---|
| 768 會話(顯存裝得下) | 全 HBM 38.8K、MFlashKV 38.5K tokens/s(99.3%) |
| 25 ms 中位 TPOT 下的最高吞吐 | MFlashKV 53.8K、DRAM 版 42.9K、HiCache 38.6K、全 HBM 38.8K;Janus 在任何負載都達不到 |
| 對 Janus | 吞吐 1.5–1.8 倍,每 token 延遲少 48–52% |
| 測試資料 | 429 個 DeepSWE 編程 agent 會話、51,225 個請求回放;32 顆 SSD 分在 4 個節點 |

**為什麼放硬碟反而比放記憶體快**([18:16 起](https://www.youtube.com/watch?v=jlzn0KLOFik&t=1086s)):影片說是省掉 CPU 這個中間人。論文還給了另一個原因:DRAM 各節點各管各的,會話下一輪路由到別的節點就留下重複副本,排程被迫偏向舊節點、負載不均;共享的分離式 SSD 池讓任何 decode rank 都能取到歷史,排程自由得多。

**影片自己潑的冷水,核實後成立**([18:24 起](https://www.youtube.com/watch?v=jlzn0KLOFik&t=1094s)):數字是自家量的;repo 只有讀寫引擎與 PureLRU,**沒有 vLLM / SGLang 整合**;模型側的三項改動要在訓練時配合。

**影片沒講、部署前一定要知道的**:

- ⚠️ 目標端模組會**獨占 NVMe 控制器**,原生驅動解綁後該碟的檔案系統就看不到了;`write` 範例**繞過檔案系統**按區塊號寫入,寫到中繼資料會讓整個檔案系統掛不起來,README 要求用**專用的離線 SSD**。
- 影片(12/10)說支援 NVIDIA 與昇騰 950;README 顯示 **12/15 又加了 AMD HIP 與摩爾線程 MUSA**,12/10 加了沒有 RDMA 網卡也能用的本機 SSD 模式。
- 影片開頭提到「受出口管制買不到先進 GPU 與 HBM」是作者的背景詮釋,論文的動機寫的是 DRAM 的成本與容量上限。

## 應用案例

### 案例 1|估算 agent 服務要多少 KV 儲存

`需要的 KV 容量 ≈ 同時掛著的會話數 × 每會話 KV 中位數`。自己的服務先量出這兩個值:例如 3,000 個會話、每個 5 GB,就是 15 TB,超過兩台機器的 4 TB DRAM,這時才值得看 SSD 分層;若只有 300 個會話(1.5 TB),DRAM 層更簡單。

### 案例 2|判斷自己能不能用

| 你的情況 | 建議 |
|---|---|
| 用現成開源模型加 vLLM / SGLang | 目前用不上;改用 DRAM 層、前綴快取或 [[axel-labs-deepseek-v4-1-flash-748b-single-rtx-4090-host-ram-why-qq\|主記憶體卸載]] |
| 自己訓練稀疏注意力模型 | 可參考「兩層前瞻加 KL 蒸餾」的訓練方式 |
| 只需要 GPU 端快取管理 | `PureLRU` 可獨立編譯(Hopper 以上),不需要 SSD 與網路堆疊 |

### 案例 3|借用思路做一般系統

「**讓上游早一步決定要讀什麼**」不只用在 KV:資料庫或 RAG 管線若能在生成前一步就確定要取的文件 ID,就能把 I/O 和模型計算重疊,而不是等到最後一刻串行讀取。前提是早一步的決定夠準,否則要付補讀的代價(本例的教訓)。

## 附錄:查證紀錄

| 影片說法 | 判定 | 依據 |
|---|---|---|
| HBM 1 GB 約 200 多美元、SSD 約 1 美元出頭 | ✅ | 論文 Figure 1:220 / 10–34 / 1.25 美元 |
| 會話 KV 中位數 5.48 GB、兩台機器需 10–20 多 TB | ✅ | 論文:DeepSWE 軌跡;9.4–21.9 TB 是用 Little 定律推算 |
| 本機讀 30 多 µs、遠端 60 多 µs、一層 800 多 µs | ✅ | Table 1:32.3 / 65.6 / 812 µs |
| 提前兩層不訓練掉 11 個百分點、直接平均掉到 28.2% | ✅ | Figure 5、Table 4 |
| 索引器在 100 萬 token 佔每層一半以上 | ⚠️ 需修正 | 只在大 batch(64 以上)成立,batch 2 是 16% |
| 索引 4,000 多位元組壓到 280 多(14 倍多) | ✅ | 4,096 → 288 B,14.2 倍 |
| 預熱後命中率 81.6% → 90.5%、讀盤少四分之一 | ✅ | 論文 6.3 節 |
| CPU 驅動 8 顆盤要近 28 核 | ✅ | Figure 3(b):27.8 個等效 fio 核心 |
| 顯存裝得下時差不到 1%、比 Janus 1.5–1.8 倍、比記憶體方案高 25% | ✅ | 8.2 節與摘要(25.3% 是對 HiSparse) |
| 「400 多個真實會話」 | ✅ | 429 個 |
| 支援 NVIDIA 與昇騰 950 | ✅ 但已不完整 | README:之後增加 AMD、MUSA |

**字幕還原**(Whisper 誤聽,依論文還原):「M-KV / M Flash KV」→ MFlashKV;「KVCASH」→ KV cache;「悉數注意力 / 吸收注意力」→ 稀疏注意力;「Genest / Genos / Genius」→ Janus(**推定**,論文唯一的對照系統);「第48層 / 第二次層」→ 第 ℓ−2 層;「索引 K」→ index keys;「虎皮鷹鹉」→ 虎皮鸚鵡;「生存950」→ 昇騰 950;「第二層的 index」指第 ℓ 層索引器。

## 相關筆記

- [[long-context-attention-mha-to-csa-xuanyuan]]:同作者前作,DSA / CSA 與索引器的由來
- [[kv-cache]]:KV cache 基礎與 §10 稀疏注意力、MSA 區塊選擇
- [[hbm-high-bandwidth-memory-principle]]:為什麼 HBM 貴又缺
- [[inference-engines-llamacpp-vllm-sglang-tensorrt]]:推理引擎與記憶體階層(本引擎尚未整合進任何一個)
- [[axel-labs-deepseek-v4-1-flash-748b-single-rtx-4090-host-ram-why-qq]]:另一條路,把模型卸載到主記憶體

## 來源

- YouTube:轩辕的编程宇宙〈GPU被卡脖子，MiniMax把KV Cache放到硬盘，绝地反击，一个动画彻底搞懂！〉 https://www.youtube.com/watch?v=jlzn0KLOFik (2026-12-10;無字幕,Whisper 轉錄、非官方字幕)
- [MiniMax-AI/MFlashKV](https://github.com/MiniMax-AI/MFlashKV)(clone 讀 README、DESIGN.md;MIT;2026-12-23 查詢約 3,400 星)
- 論文:[MFlashKV: LLM Model and Storage Infrastructure Co-Design for High-Performance Sparse Attention Serving](https://github.com/MiniMax-AI/MFlashKV/blob/main/docs/MFlashKV-MiniMax.pdf)
