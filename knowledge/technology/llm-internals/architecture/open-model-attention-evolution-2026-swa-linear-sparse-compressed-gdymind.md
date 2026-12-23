# 2026 開源大模型注意力演化:為何沒人每層都用 Full Attention?SWA、Linear、Sparse、Compressed 四條省法(gdymind 年終盤點)

> gdymind(做大模型推理優化)〈年终盘点:半小时总结26年大模型演化〉(2026-12-03,約 37 分鐘)。把 2026 年約 9 家主流開源模型的技術報告與 Model Card 攤開,回答四個問題:**①為什麼沒人每層用 Full Attention ②Full Attention 為什麼沒被完全拿掉 ③四種更便宜的 Attention 各省在哪、丟了什麼 ④MoE 是否已收斂**。最難的 Linear Attention 花了最多篇幅。
>
> 歸 llm-internals/architecture。與 [[kv-cache]]、[[long-context-attention-mha-to-csa-xuanyuan]]、[[deepseek-v4-engineering]] 互補:本文是**跨模型對照地圖**。
>
> ⚠️ 本文的模型、版本與數字多為 2026 年下半年發布,部分只有廠商自家報告;核實欄標明哪些我查到一手/可靠來源、哪些只是影片說法。

---

## TL;DR

- **Full Attention 的兩筆帳**:計算(prefill)隨序列長度平方成長;存儲(decode)的 KV cache 隨長度線性成長,而 decode 每步要把整份 KV 從顯存讀一遍,**長上下文 decode 常卡在顯存頻寬**。
- **結論**:2026 的開源旗艦已**沒有任何一家每層都用 Full Attention**,主流是「少量 Full(約 1/4〜1/6)+ 大量更便宜的 Attention」混搭;另一派是每層都用 Sparse。
- **四種省法**(翻書比喻):只翻最近幾頁 = **SWA**;把整本書壓成一張便箋 = **Linear**;每幾頁總結成一頁 = **Compressed**;整本留著只翻書籤頁 = **Sparse**。
- **哪種最終會贏沒有收斂**:SWA 簡單好部署、Linear 狀態大小固定但推理要重做、Sparse/Compressed 看得到全局但 Infra 複雜。
- **MiniMax 是反面教材也是最好的教材**:M1 走 Linear → M2 退回全 Full Attention → M3 改走 Sparse。**他們自己寫了退回的理由**(評估盲區、Infra 不成熟、數值精度敏感)。
- 看新模型架構只需問兩題:**Full 與其他層的比例?那個「便宜 Attention」省的是計算、存儲,還是兩者?**

```mermaid
flowchart TD
    Q["想降低 Attention 成本"] --> K{"主要想省什麼?"}
    K -->|"省 KV cache"| S1["SWA<br/>只存最近 W 個 token<br/>該層 KV 為常數"]
    K -->|"省 KV 也省計算"| S2["Linear 或 Compressed<br/>看全局但看得粗"]
    K -->|"只省計算"| S3["Sparse<br/>KV 全存,只挑 top-k 計算"]
    S1 --> R["⚠️ 都要混搭少量 Full 層<br/>負責長程與精確檢索"]
    S2 --> R
    S3 --> R
```

---

## 零、核實結果一覽

| 影片說法 | 結果 | 說明 |
|---|---|---|
| Beam:52 層全用 Full 每 token KV 208 KB;實際 9 層 Global,只漲 36 KB;1M 上下文 208 GB vs 36 GB | ✅ 算術核實 | 52 層 ×2(K、V)×8 KV 頭 ×128 維 ×2 bytes = **208 KiB**;9 層為 **36 KiB**;乘 1,048,576 token 得 208 GiB / 36 GiB。vLLM 的 Beam 部落格也給 43 層 SWA + 9 層全域、36 KiB(BF16)。「208」是我由架構反推,未在來源逐字看到。 |
| SWA 模型比例:Gemma 4 為 5:1、Step 3.5 Flash 為 3:1、Inkling 為 5:1、Beam 為 43:9;視窗皆 512 | ✅ 畫面核實 | 影片畫面(5:1 / 3:1 / 5:1 / 43:9,W=512)。Beam 技術報告也寫本地:全域 5:1、視窗 512。Amazon Ergo 3:1 只在字幕出現,未另查。 |
| Beam 與 Ergo 的全域層不加位置編碼(NoPE);Kimi K3 的 MLA 層也是 NoPE | ✅ 部分核實 | vLLM 文章:Beam 為「NoPE full attention」;Raschka 的 K3 筆記:K3 全面改用 NoPE。Ergo 未查。 |
| GLM-5 九億級實驗:Full 換成 SWA,128K Ruler 78.25 → 6.51,精挑層仍只回 53.95 | ⚠️ 未能核實 | 落差大到可疑,未查到報告原表。**引用前請對報告原圖。** |
| Step 3.5 Flash:SWA 層 query 頭 64→96 加 gate,多 ~1% 計算補回大部分差距 | ⚠️ 未能核實 | 只有影片說法。 |
| Linear Attention 本質是 RNN,狀態是矩陣 S;每頭 128×128,不隨長度成長 | ✅ 一般知識 | 與 Gated DeltaNet 論文(arXiv:2412.06464)、Kimi Linear 論文(arXiv:2510.26692)的框架一致。 |
| 演進:Linear → DeltaNet → Gated DeltaNet(純量遺忘)→ KDA(逐通道遺忘) | ✅ 已核實 | Gated DeltaNet 論文:資料依賴的純量門 (0,1) 控制遺忘;後續論文描述 KDA 把純量衰減換成**逐通道向量**,delta 更新的學習率仍為純量。 |
| Kimi Linear:48B 總 / 3B 激活,3:1 KDA:MLA 混搭,KV cache 最多省 75% | ✅ 已核實 | 論文摘要同。1M 上下文解碼最多 **6×**(圖說 6.3× TPOT)。 |
| 影片說 K3 在 1M 時 prefill 快 2.9×、decode 快 7× | ⚠️ 未能核實 | 與 Kimi Linear 論文的 6×/6.3× 不同;可能來自 K3 報告,我沒讀到。 |
| KDA 混搭 > Gated DeltaNet 混搭 > 純 MLA(短上下文);128K 時 GDN 混搭落到純 MLA 之後 | ⚠️ 廠商自家對比 | 論文結論;Kaitchup 評論指出 Moonshot 報告**沒有調好的 Full Attention 基線**,「贏過全注意力」說得偏滿。 |
| 3:1 最佳;7:1 訓練 loss 相近但驗證集變差;1:1 驗證差不多但更貴 | ⚠️ 未能核實 | 我沒讀到消融表。 |
| K3:69 層 KDA + 24 層 MLA(=3:1 近似),上一代 K2 為 61 層全 MLA | ✅ 已核實 | Raschka 的 K3 架構筆記:69 KDA + 24 gated MLA。K2 的 61 層屬一般知識。 |
| Kimi K3 的 Prefix Cache 以 512 token 為單位、物理分配 6144 token 為塊,KDA 快照只存在部分雜湊邊界 | ⚠️ 未能核實 | 只有影片說法。重點概念(狀態是原地更新,不能在任意位置切)則是合理推論。 |
| 推測解碼的 replay:只快取輸入投影,驗證後重放被接受的 token 以重建狀態 | ⚠️ 未能核實 | 搜尋沒找到 K3 報告中的這段;影片畫面有「replay → bonus token → 下一輪 draft = 1 fused kernel」。 |
| DeepSeek V4:CSA(4 倍壓縮 + Lightning Indexer top-k)與 HCA(128 倍壓縮、稠密注意),1M 上下文 V4 Pro 計算為 V3.2 的 27%、KV 為 10% | ✅ 已核實(二手) | 兩個壓縮率與設計與 arXiv:2606.19348、HF 部落格一致;27%/10% 由 NYU 與 NVIDIA 轉述,**非報告表格原文**。V4 Flash 10%/7% 僅單一來源,V4.1 Flash 的 CSA2、FP4、每 token 890 bytes **未能核實**。 |
| GLM-5.2 index share(每 4 層只跑一次 indexer)、計算剩約 1/3 | ⚠️ 未能核實 | 只有影片說法。 |
| MiniMax M3:block=128 token,每組挑 16 個 block=2048 token | ✅ 算術核實 | 128×16=2048。其餘(428B/23B、prefill 9×、decode 15×)為影片說法。 |
| MiniMax 退回 Full 的三個理由:規模後複雜推理有短板而排行榜看不出;Infra 不成熟;Linear 對數值精度敏感 | ✅ 已核實 | MiniMax 官方部落格〈Why Did M2 End Up as a Full Attention Model?〉:評估才是瓶頸、Infra 不成熟、對精度更敏感,並提到 prefix cache 與推測解碼。部落格另說他們試過 SWA 混搭但失敗。M1 的 7:1 Linear 為一般知識。 |
| 「國內比較激進、美國比較保守」的原因:互相接力、算力受限;Ipsos 87% 對 42%;Pew 52% 擔心、9% 興奮 | ⚠️ 推測 + 未核實 | 因果是影片的猜測,民調與架構選擇的關聯很薄,我沒查民調原文。影片自己也舉了反例(階躍用 SWA、NVIDIA Nemotron 用 Mamba 混搭)。 |
| MoE:「激活比例落在 3%〜6%」 | ⚠️ 口徑混用 | **專家個數比**只有約 1.6%〜3.1%;**參數激活比**才是 3%〜4.6%。見第七節。 |
| DeepSeek V4 把 SwiGLU 截斷在 [−10, 10] | ✅ 畫面核實 | 影片畫面同。 |
| Inkling 2 Mini:24 層分 4 個 6 層塊,首尾各跑 1 遍、中間 12 層共享跑 3 遍=48 層運算;循環中間比循環首尾更有效 | ✅ 已核實 | 多個來源與廠商文:6-12-6、48 次層運算;中間 12 層優於末 12 層(28 項評測中 27 項)。 |
| 這個循環有一道「一開始關著的 gate」讓訓練平滑起步 | ⚠️ 未能核實 | 搜尋結果沒有提到 gate。 |
| GLM 5.4 也是 Loop Transformer、尚未公開層數與次數 | ⚠️ 未能核實 | 只有影片說法;見 [[looped-transformers-universal-transformer-latent-reasoning-caleb]]。 |

---

## 一、Full Attention 的兩筆帳([2:49 起](https://youtu.be/0Gu49i0iL3k?t=159))

| 開銷 | 發生在 | 公式感 | 後果 |
|---|---|---|---|
| **計算** | prefill | 每個 token 與前面所有 token 算相關度,**隨長度平方** | 上下文到 1M 時壓過其他所有計算 |
| **存儲** | decode | 每層存所有歷史 K、V,**隨長度線性**;每生成一個 token 要把整份 KV 從顯存讀一遍 | 長上下文 decode 卡在**顯存頻寬**,不是算力 |

Reflection 的 Beam 例子([3:34](https://youtu.be/0Gu49i0iL3k?t=204)):52 層若全部 Full,每 token KV 208 KiB;實際只有 9 層是 Global,每 token 36 KiB。放到 1M 上下文就是 **208 GiB vs 36 GiB**。

> 💡 影片提醒([3:54](https://youtu.be/0Gu49i0iL3k?t=224)):**GQA、MLA、KV 量化是「每個 token 存多少」**,這集講的是「**每層看哪些 token**」,兩者可以疊加。

## 二、四種省法的 2×2 地圖([4:27](https://youtu.be/0Gu49i0iL3k?t=257))

| | **KV 全留** | **KV 變少** |
|---|---|---|
| **看全局(粗略或挑選)** | **Sparse**:只計算挑出的 top-k,省計算、不省存儲 | **Linear**(狀態常數)、**Compressed**(每 n 個壓成 1):KV 與計算都省 |
| **只看局部** | (最後一格:沒人這樣做,又傻又貴) | **SWA**:只存最近 W 個,省 KV |

另一個維度是**怎麼和 Full 混**:主流是**層間混搭**(每隔幾層便宜 Attention 就插 1 層 Full,固定比例循環);DeepSeek V4 與 MiniMax M3 更進一步,**同一層內**並放一個局部分支加一個稀疏/壓縮分支([5:26](https://youtu.be/0Gu49i0iL3k?t=316))。

## 三、SWA:最保守、最好部署([5:52](https://youtu.be/0Gu49i0iL3k?t=342))

- 每個 token 只看前 W 個 token,**2026 這幾家的 W 都是 512**;視窗外直接丟,所以這些層的 KV 是**常數**。長程資訊靠穿插的 Global 層傳遞。
- 比例:Gemma 4 為 5:1、Step 3.5 Flash 為 3:1、Inkling 為 5:1、Beam 為 43:9(畫面核實)。
- **位置編碼分工**([6:45](https://youtu.be/0Gu49i0iL3k?t=395)):Beam 與 Ergo 的 Global 層不加位置編碼(**NoPE**),只在 SWA 層用 RoPE;K3 的 MLA 層也是 NoPE。可理解為「**局部負責順序、全局只憑內容找東西**」,上下文往百萬外推較容易。Inkling 則改用可學習的相對位置編碼;Beam 另給 NoPE 層加了隨位置變動的 query 縮放,避免超長上下文時注意力被攤得太平。
- **代價**([7:36](https://youtu.be/0Gu49i0iL3k?t=446)):簡單交錯 SWA 會掉分。GLM-5 的消融顯示 128K Ruler 大幅下滑(⚠️數字未核實),**這是智譜最後改選 Sparse 的原因之一**;階躍的 Step 3.5 Flash 也發現朴素 3:1 不如全 Full,補救是加 query 頭並加輸出 gate(⚠️未核實)。階躍不選 Linear 的理由很工程:Linear 狀態原地更新,**對推測解碼的 draft tree 不好驗證**。
- **TPU 友善**([8:36](https://youtu.be/0Gu49i0iL3k?t=506)):窗口固定、連續讀、形狀靜態,對 XLA 編譯、DMA 與 double buffering 都友好;Sparse 的 top-k 是東一塊西一塊的隨機讀,Linear 要專門 kernel,在 TPU 上比 GPU 難受。Gemma 4 在 TPU 上訓練、續用 5:1,與此契合。
- **缺點**:中間層看不遠;只省 SWA 層的 KV,**Global 層的 KV 仍隨長度成長**(Beam 的 36 KB 全來自 9 層 Global)。

## 四、Linear Attention:最激進、也最難([10:15 起](https://youtu.be/0Gu49i0iL3k?t=605))

### 4.1 它其實是 RNN

一次讀一個 token,手裡只有**固定大小的記憶 S(矩陣)**;新記憶由舊記憶與當前輸入算出,輸出由記憶算出。比喻:書只有一張便箋,每讀一頁可以改便箋,但下一頁只能看便箋。Kimi 模型每頭的 S 是 **128×128**,**不管上下文多長都這麼大**;decode 的讀寫量與上下文長度無關([11:44](https://youtu.be/0Gu49i0iL3k?t=694))。

### 4.2 S 裡存的是什麼

最原始的 Linear Attention:每來一個 token 就往 S 疊一個**外積** `v kᵀ`,讀取用 `q` 乘 S。若各個 key 近似正交單位向量,用 `k₂` 去查 S 會得到 `v₂`(交叉項約 0)——所以 S 是**被壓縮的字典**。**問題**:128 維空間裡近似正交的方向有限,上下文一長交叉項不再為 0,記憶互相干擾,這是 Linear Attention **做精確檢索偏弱**的根源([12:50](https://youtu.be/0Gu49i0iL3k?t=760))。

### 4.3 換個視角:S 是小模型的權重(TTT)

把 S 看成一個小線性模型的權重,每個 token 的 (k, v) 是一筆訓練資料,**每次更新是一步梯度下降**([13:22](https://youtu.be/0Gu49i0iL3k?t=792);此視角來自 test-time training,Kimi Linear 論文用一張表把各種 linear attention 寫成此形式)。更新規則是什麼,就等於 loss 選了什麼:

- 最原始版本的 loss 是「查出來的答案與目標的負內積」,**對 S 線性、沒有下界**,梯度下降永遠不收斂,只會一直疊;重複內容被重複記、過時內容永遠不消失(便箋寫了不擦)。這是 loss 設計缺陷,**不能靠調學習率解決**。

### 4.4 四步演進:學會寫、學會改、學會忘、按通道忘([14:53](https://youtu.be/0Gu49i0iL3k?t=883))

前提:**讀的規則(q 乘 S)不變,變的只有寫的規則**;無論怎麼演進,decode 讀寫量都是常數。以下公式是我依 Gated DeltaNet 與 Kimi Linear 論文的標準寫法整理,影片以文字描述:

| 步驟 | 名稱 | 寫入規則(S 為 d×d 矩陣) | 新增了什麼 |
|---|---|---|---|
| ① 學會寫 | 原始 Linear Attention | S ← S + v kᵀ | 只疊不擦 |
| ② 學會改 | DeltaNet | S ← S(I − β k kᵀ) + β v kᵀ | **先擦再寫**:loss 改成回歸誤差(平方差),有下界,梯度下降終於有地方去;β 是學習率 |
| ③ 學會忘 | Gated DeltaNet | S ← α·S(I − β k kᵀ) + β v kᵀ | 多一個隨輸入變化的**純量衰減 α∈(0,1)**(相當於 weight decay);**整個頭只有一個旋鈕,要忘就一起忘**。Qwen 3.5→3.8 用這個 |
| ④ 按通道忘 | KDA(Kimi Delta Attention) | S ← Diag(α)·S(I − β k kᵀ) + β v kᵀ | 純量 α 變成 **128 維向量**:每個 key 通道有自己的遺忘速度。Kimi K3 用這個 |

```mermaid
flowchart LR
    L1["① 原始 Linear<br/>只疊不擦"] --> L2["② DeltaNet<br/>先擦再寫<br/>回歸 loss"]
    L2 --> L3["③ Gated DeltaNet<br/>加一個純量遺忘門"]
    L3 --> L4["④ KDA<br/>遺忘門變 128 維向量<br/>逐通道遺忘"]
```

**細粒度遺忘真的有用嗎?**([17:06](https://youtu.be/0Gu49i0iL3k?t=1016))Kimi Linear 論文在 48B/3B 規模、同配方(影片說 1.4T token)比三種模型:KDA 混搭、Gated DeltaNet 混搭、純 MLA。短上下文(預訓練、SFT 任務)KDA 混搭第一、GDN 混搭第二、純 MLA 第三;但到 128K 長上下文,**GDN 混搭掉到純 MLA 後面**。影片的解釋:上下文越長,「留什麼丟什麼」越需要細粒度判斷。⚠️ 這是廠商自家對比,且評論指出缺少調好的 Full Attention 基線。

**比例與細節**([18:06](https://youtu.be/0Gu49i0iL3k?t=1076)):影片稱 3 層 KDA 配 1 層 MLA 最好;7:1 驗證集明顯變差;1:1 驗證差不多但推理更貴;「純 Full 反而較差」較反直覺(⚠️這幾項我未讀到消融表)。MLA 層用 NoPE,因為 KDA 的遺忘衰減本身就帶「離多遠」的資訊,可看成**從資料學出來的位置編碼**,MLA 在推理時也能轉成更高效的 MQA、外推不必調 RoPE base。效率:KV cache 最多省 75%(四層只有一層要存)。

### 4.5 Linear Attention 的代價:推理要重做([19:24](https://youtu.be/0Gu49i0iL3k?t=1154))

- **Prefix caching**:KV cache 天然支援前綴復用(序列在哪裡切都行);但 KDA 狀態是每條序列一個矩陣、**原地更新**,要在第 2560 個 token 復用就必須當時存過快照,不可能每個 token 都存。K3 的做法(影片說法,⚠️未核實):prefix cache 以 512 token 為粒度、物理分配 6144 token 一塊,KDA 快照只存在部分雜湊邊界(通常對齊對話輪次邊界),命中 B 邊界就恢復 B 的快照往後做 prefill。
- **推測解碼**([20:35](https://youtu.be/0Gu49i0iL3k?t=1225)):draft 4 個只接受 2 個,但狀態已多走兩步,**退不回去**;逐位置存快照則讀寫量翻數倍。影片描述的 K3 方案(⚠️未核實):draft token 的投影輸入比狀態小得多,只快取這些輸入,驗證後**重放被接受的 token** 重建狀態並只寫回通過的部分;「重放 + bonus token + 下一輪 draft」共用一個 fused kernel。影片說 FlashAttention 的作者實驗室同期獨立提出類似思路(畫面字幕為「FlashAttention 的作者」,未標人名),稱為 replay SSM。
- 這也是 MiniMax 後來退回 Full 的理由之一。

### 4.6 誰在用 Linear([21:55](https://youtu.be/0Gu49i0iL3k?t=1305))

| 模型 | 配置(影片說法) |
|---|---|
| 千問 3.5 | 397B/17B 激活;60 層分 15 組,每組 3 層 Gated DeltaNet + 1 層 Gated Attention |
| 千問 3.8(8 月) | 2.4T 參數,首次開源 Max 級;仍 3:1 |
| 千問 3.8 Flash Next | 把 Gated Attention 換成千問自家 Sparse Attention,Model Card 稱是千問 4 架構的實驗預覽 |
| Kimi K3 | 每 4 層為 3 層 KDA + 1 層 Gated MLA,共 **69 KDA + 24 MLA**(✅);上代 K2 為 61 層全 MLA |
| 智譜 GLM-5.3 Flash | 官方稱 Sparse 與 Linear 的混合架構 |

## 五、Sparse 與 Compressed:全局都看,只是看得少或看得粗([23:10](https://youtu.be/0Gu49i0iL3k?t=1380))

- **DeepSeek Sparse Attention(DSA)**:用輕量的 **Lightning Indexer** 給所有歷史 token 打分,每個 query 只對 top-k 做真正的 attention。**省的是計算,不是存儲**,KV 仍全存。智譜 GLM-5 在 MLA 上加 DSA,每 query 挑 2K token;GLM-5.2 加 **index share**(每 4 層只跑一次 indexer,後 3 層復用結果),官方說 1M 時每 token 計算剩約 1/3(⚠️未核實),**但 index share 不會同比例減少 KV 存儲**。
- **DeepSeek V4**(4 月;Pro 1.6T/49B 激活,Flash 284B/13B,皆 1M 上下文)([24:13](https://youtu.be/0Gu49i0iL3k?t=1443)):把 V3 的 MLA 換成兩種新 Attention。
  - **CSA(Compressed Sparse Attention)**:沿序列把相鄰 **4 個 token 壓成一個 KV 項**,再用 Lightning Indexer 挑 top-k。
  - **HCA(Heavily Compressed Attention)**:每 **128 個 token 壓成一項**,不挑,直接做稠密注意。
  - 兩種層都額外帶一個 SWA 分支,保留最近 128 個 token 不壓縮;CSA 與 HCA 逐層交替。1M 上下文下 V4 Pro 每 token 計算為 V3.2 的 27%、KV 為 10%(二手核實)。
  - V4.1 Flash(9 月):CSA2 讓 KV 跨層復用、用 FP4 存、Global KV 每 token 890 bytes(約 V4 Flash 的 1/4)、40 層拆成 Encoder/Decoder 各 20 層(⚠️以上未能核實)。
  - **DeepSeek 的 Attention 軌跡**([26:06](https://youtu.be/0Gu49i0iL3k?t=1556)):MLA(壓每 token 存多少)→ DSA(挑著看)→ CSA+HCA(先壓縮再挑)→ CSA2(跨層共享)——「**不斷找新的能共享、能壓縮的地方**」。
- **MiniMax Sparse Attention(MSA)**(M3:428B/23B 激活,1M 上下文):以 **block** 為粒度挑——indexer 給整個 KV block 打分,每個 GQA 組各自挑 top-k block;block=128 token、每組挑 16 個=每個 query 看 2048 個 token,**local block 一定被選中**。影片說同計算量下 SWA 的困惑度一直比 MSA 好一些。

## 六、MiniMax:走了三條路才學到的教訓([26:11](https://youtu.be/0Gu49i0iL3k?t=1561))

M1 用 7:1 Linear 混搭 → M2 退回純 Full Attention 並寫了一篇文章解釋 → M3 走 Sparse(保留 Softmax 的表達力,只是少看一點);M3.1 Flash 把剩下的前三層 Full 也換成 Sparse,並用 DSpark 的 draft head 取代類 Eagle 的 MTP。

**MiniMax 官方給的理由**(✅ 已核實,與影片三點吻合):

1. **評估才是瓶頸**:小規模混搭模型在排行榜上看不出問題,規模上去後在**複雜推理**才顯出短板;常規 benchmark 看不出。
2. **Infra 不成熟**:Linear 與 Sparse 的訓練/推理基建遠不如 Full 成熟,許多 Linear 架構連訓練都記憶體受限。
3. **數值精度**:Linear 對精度遠比 Full 敏感。
4. (影片這段沒講、部落格有)prefix cache 命中率在對話場景極高;推測解碼在 Linear 骨幹上仍是開放問題;他們也試過 SWA 混搭但失敗。

> ✅ **影片的結論**:Full Attention,**或至少是 Softmax 式的精確檢索,是推理能力的保險**;Hybrid 的本質是在保住性能的前提下把部分計算換成更便宜的東西。

**整理表**(影片[28:36](https://youtu.be/0Gu49i0iL3k?t=1706)):要省 KV → SWA / Linear / Compressed;要省 prefill 計算 → Sparse / Linear / Compressed;**DeepSeek V4 是唯一兩種都要的**。但越省 Infra 越複雜:SWA 很快能在 SGLang / vLLM 上跑;Linear 要專門 kernel 與狀態快取;DSA 要 indexer 與稀疏 kernel;V4 要一整套能存壓縮 KV 的新 serving stack。

## 七、國別差異與 MoE

### 7.1 「國內激進、美國保守」(影片觀察與猜測)

- **觀察**([29:30](https://youtu.be/0Gu49i0iL3k?t=1760)):國內幾乎每家旗艦自研各種 Attention(DeepSeek 從 MLA 一路到 CSA2、千問 GDN 換自家 Sparse、Kimi 做 KDA、智譜接 DSA 再做 index share、MiniMax 三條路);美國的新模型(Inkling、Beam、Ergo、Gemma 4)多用現成 SWA + 少量 Global,差別在比例與位置編碼。反例:階躍(國內)用 SWA;NVIDIA Nemotron 用 Mamba 混搭、Thinking Machines 的 Inkling 2 Mini 用 Looped Transformer。
- **影片的猜測**:開源讓成果接力(MLA 被 Kimi K2 用、DSA 被智譜接去);算力受限(智譜 GLM-5 報告寫適配 7 個國產晶片平台);美國新玩家把賭注壓在資料、RL 與多模態,選成熟方案風險小。
- ⚠️ **我的判斷**:樣本只有約 9 家,且分類本身有反例;這是**可作談資的假說,不是結論**。影片接著引用 Ipsos 與 Pew 民調(中國 87% 認為 AI 利大於弊、美國 42%;52% 的美國人擔心多於興奮)來暗示文化差異,**與 Attention 架構選擇沒有直接因果**,我也未核對民調原文,建議當背景不當證據。

### 7.2 MoE 已經較收斂([32:10](https://youtu.be/0Gu49i0iL3k?t=1920))

細粒度 routed expert + shared expert 近乎標配。影片列的專家數與我的算術:

| 模型 | 專家數/激活 | 專家個數比 | 參數激活比(查到的) |
|---|---|---|---|
| 千問 3.5 | 512 選 10 | 1.95% | 397B 中 17B ≈ 4.3% |
| DeepSeek V4 Pro | 384 選 6 | 1.56% | 1.6T 中 49B ≈ 3.1% |
| DeepSeek V4 Flash | — | — | 284B 中 13B ≈ 4.6% |
| GLM-5 | 256 選 8 | 3.1% | (影片字幕寫「74B」,疑為 744B 之誤,未核) |
| Kimi K3 | 896 選 16 | 1.79% | 2.8T 中約 104B ≈ 3.7% |
| Inkling 2 Mini | 128 選 8 | 6.25% | 26.4B 中 3.4B ≈ 12.9% |

⚠️ **影片說「這些激活比例基本落在 3%〜6%」口徑混用**:專家**個數**比是 1.6%〜3.1%,**參數**激活比旗艦才約 3%〜4.6%。兩者不是同一個數,引用時要說清楚(影片畫面標的是「3–6% 的稀疏 MoE」)。

**新變化**:
1. **Latent MoE**:K3 先把 token 投影到一半的模型維度(latent space)再送進專家,省通訊也省顯存(Raschka 稱約 +4% 訓練成本、+2% 推理成本)。
2. **查表式記憶參數**:DeepSeek V4.1 Flash 在 552B 主幹外另有 196B 的 Ngram 參數;千問 3.8 Flash Next 有 51B Ngram Embedding,按查表使用、不參與每個 token 的主計算(⚠️數字只有影片說法)。
3. **為稀疏 MoE 加保險**:DeepSeek V4 把 SwiGLU 截斷在 [−10, 10](畫面核實,**影片說作者自己也說背後原理沒有完全理解**);K3 換成自己設計的激活與平衡方法;Beam 的 routing 用全精度 FP32,因為微小捨入誤差就會改變選哪個專家。
4. **殘差連接被重新設計**:DeepSeek V4 有 mHC、K3 有 [[attention-residuals]]、Beam 按 1/√k 縮放殘差、Ergo 給殘差加逐維 gate。
5. 另外 MTP、Muon 優化器、原生 1M 上下文基本人人都有。

## 八、深度方向:Looped Transformer([34:28](https://youtu.be/0Gu49i0iL3k?t=2058))

前面省的是「寬度」(每層看哪些 token),11 月出現「深度」這條路:**同一組層反覆跑幾遍**,不增加參數,用更多計算換看起來更深的網路。

- **Inkling 2 Mini**(Thinking Machines,11/20 開源):24 層分 4 個 6 層塊,**首尾塊各跑一遍、中間 12 層共享跑三遍**=每 token 實際 48 層運算,儲存的只有 24 層(✅ 已核實)。他們發現**循環中間層比循環首尾更有益**(✅,28 項評測中 27 項)。影片說上一遍的結果經過一道初始為關閉的 gate 傳給下一遍,使訓練能從不循環的模型平滑起步(⚠️未核實)。
- **GLM 5.4**(三天後):智譜第一個 Loop Transformer 旗艦;共享權重、迭代多次,但哪些層、跑幾次官方頁面未寫,說安全加固後開源權重(⚠️影片說法)。
- 背景見 [[looped-transformers-universal-transformer-latent-reasoning-caleb]]。

## 九、總結與兩個提問([35:48](https://youtu.be/0Gu49i0iL3k?t=2138))

1. 2026 的開源旗艦**沒有任何一家每層都用 Full Attention**;主流是少量 Full(**約 1/4〜1/6**)混大量便宜 Attention;另一派是**每層都用 Sparse**。
2. 便宜 Attention 該選哪種**還沒收斂**:SWA 簡單好部署、Linear 常數大小狀態、Sparse/Compressed 看全局;三者未來可能並存。
3. 看新模型的架構可以問兩題:**Full 與其他層的比例是多少?**那個便宜的 Attention 省的是**計算、存儲,還是兩者**?

---

## 十、本文延伸與判斷

1. **「Full 保險」的真實含義**:MiniMax 與 Kimi 的經驗合起來說明,**Full 層不是為了平均分,而是為了精確檢索(Softmax 的尖銳選擇)**。Linear 的矩陣 S 是有損字典,128 維裡塞不下無限個近似正交的 key;只要任務需要「一字不差地找回某個 token」,就需要 Full 或 Sparse 層撐住。
2. **「省 KV」與「省頻寬」是兩件事**:decode 受限於顯存頻寬,所以**少讀**比**少算**更重要;Sparse 只省計算,在長上下文 decode 時未必贏;Linear/SWA/Compressed 才直接降低每步讀量。
3. **選型要把 Infra 算進成本**:一個架構的「理論省 X%」到真實服務,還要付 prefix cache、推測解碼、kernel 與數值精度的工程成本。這也是 MiniMax 退回的核心原因,影片把這點講得很清楚,是本集最實用的部分。
4. **對影片的保留**:許多數字(GLM-5 消融、Step 3.5 補救、K3 的 prefix cache 與 replay 細節、V4.1 Flash、民調)我無法查到一手來源;文中已逐項標示。

---

## 十一、應用案例

1. **自己算 KV cache(挑硬體、估併發)**:公式 `層數 × 2 × KV 頭數 × 頭維度 × 每元素 bytes × 序列長度`。Beam 用 BF16、52 層全 Full 時每 token 208 KiB,1M 上下文就是約 208 GiB,單卡放不下;實際混搭只要 36 GiB,**同一張 80 GB 卡就能放下一條 1M 序列的 KV**(還要扣權重)。看模型卡時先數「有幾層是 Global」。
2. **自架選推理框架**:想快速上線 → 偏好以 SWA 為主的模型(vLLM / SGLang 較容易跑);想用 Kimi K3 或千問的 Linear 混搭,要確認框架已有對應 kernel、狀態快取與 prefix cache 支援,否則多輪對話的 prefix 命中率會是問題(KDA 快照只能存在邊界)。
3. **Agent 長對話的成本**:多輪工具呼叫靠 prefix cache 省 prefill。Linear 混搭必須在**對話輪次邊界**存快照,這與 agent 的對話結構吻合;但**在任意中間位置重用**就做不到,設計 prompt 時把固定前綴放前面、變動內容放後面。
4. **評估模型時加一道「複雜推理」關卡**:MiniMax 說混搭的短板在常規 benchmark 看不出來。若你要用混搭架構做複雜 agent 任務,**自己準備長鏈推理與精確檢索的測試集**,不能只看公開榜。
5. **讀新模型技術報告的三步**:①找「Full : 其他」比例 ②看便宜 Attention 屬哪格(2×2 表) ③查 Infra 配套(框架支援、prefix cache、推測解碼)。比起追每個月的新名字,這樣才看得懂趨勢。

---

## 十二、字幕還原與資料品質

- 該片 YouTube 字幕被 429 擋住,**逐字稿以 CPU 版 Whisper(faster-whisper large-v3-turbo)轉錄**,為簡體中文,非官方字幕。影片畫面有燒錄簡體字幕,用截圖校正了關鍵詞(Step 3.5 Flash、Gemma 4、Inkling、Beam、SwiGLU 截斷 [−10, 10]、FlashAttention)。
- 主要聽寫還原(依上下文與畫面,已套用於全文):

| Whisper 原字 | 還原 | 依據 |
|---|---|---|
| B元模型 / Cloud Opus / Cloud Code 4.7 | 閉源模型 / Claude Opus / Claude(版本以影片為準) | 上下文 |
| 质朴 / 智朴 / 制服 / JLM / GIM | 智譜 / GLM | 上下文 |
| 接约 / 签问 / 千万 | 階躍(Step)/ 千問(Qwen)/ 千問 | 上下文、畫面 Step 3.5 Flash |
| KMI K3 / KimiK3 / KBK3 / KVK3 | Kimi K3 | 上下文 |
| Flexion / Reflection | Reflection(Beam 的開發方) | 上下文 |
| Virtual Beat | VentureBeat | 上下文 |
| Spotny | Sputnik | 上下文(推定) |
| KVCash / KVTES / kvcast / Vcache | KV cache | 上下文 |
| Tension / Forward Tension / For Attention / Fall Tension | Attention / Full Attention | 上下文 |
| RNA / RN | RNN | 上下文 |
| 变迁 | 便箋 | 上下文(比喻) |
| Auter Product / Alter Product | outer product(外積) | 上下文 |
| Inclean / Inkling | Inkling | 畫面 |
| 3JLU / SITUJLU | SwiGLU / 自家 SwiGLU 變體(推定) | 畫面 SwiGLU |
| 吹道 / slash attention 的作者 | FlashAttention 的作者(畫面);人名未列,不寫人名 | 畫面 |
| Dspark / DSpark | DSpark(draft head) | 上下文 |
| MAMO2 | Mamba2 | 上下文 |
| KDA 的 DK | KDA 的衰減(decay)(推定) | 上下文 |
| 英文詞「Lenly Rate」 | learning rate | 上下文 |

- 以下仍為**推定**:Spotny=Sputnik、SITUJLU 的確切名稱、「KDA 的 DK」=衰減、影片多處模型代號(Ergo 的開發方 Amazon)僅取自字幕,未另查。

---

## 相關筆記

- [[china-compute-crunch-six-flagship-architectures-2026-q4-baibai]] — 算力受限下六大旗艦的架構取捨與查證
- [[kv-cache]] — KV cache 基礎與顯存/頻寬瓶頸
- [[long-context-attention-mha-to-csa-xuanyuan]] — 從 MHA 到 CSA 的長上下文注意力演進
- [[deepseek-v4-engineering]] — DeepSeek V4 的工程細節(CSA/HCA、MoE)
- [[moe-mixture-of-experts-from-ffn]] — MoE 從 FFN 的拆解與路由
- [[looped-transformers-universal-transformer-latent-reasoning-caleb]] — 循環層共享權重的來龍去脈
- [[attention-residuals]] — K3 的殘差連接改造
- [[vllm-pagedattention-engine-parameters-xiaobai-debug]] — 推理引擎層的 KV cache 管理
- [[parallel-reconsideration-looped-drafter-speculative-decoding-gdymind]] — 同主題:Parallel Reconsideration:把 Looping 用在 speculative decoding 的 drafter
- [[qwen4-ngram-table-editable-memory-write-delete-mubit]] — Qwen4 的 N-Gram 查表與可編輯記憶


## 來源

- [年终盘点:半小时总结26年大模型演化 — gdymind](https://www.youtube.com/watch?v=0Gu49i0iL3k)(2026-12-03,約 37 分鐘;說明欄僅有標籤,無參考連結)
- 核實用資料:
  - [Kimi Linear: An Expressive, Efficient Attention Architecture(arXiv:2510.26692)](https://arxiv.org/abs/2510.26692)(KDA、3:1、KV 省 75%、6× 解碼)
  - [Gated Delta Networks: Improving Mamba2 with Delta Rule(arXiv:2412.06464)](https://arxiv.org/abs/2412.06464)(純量遺忘門與 delta rule)
  - [Why Did MiniMax M2 End Up as a Full Attention Model? — MiniMax(Hugging Face)](https://huggingface.co/blog/MiniMax-AI/why-did-m2-end-up-as-a-full-attention-model)
  - [DeepSeek-V4: Towards Highly Efficient Million-Token Context Intelligence(arXiv:2606.19348)](https://arxiv.org/pdf/2606.19348)、[HF 部落格](https://huggingface.co/blog/deepseekv4)、[NYU RITS 轉述](https://rits.shanghai.nyu.edu/ai/deepseek-releases-v4-open-source-1-6t-moe-with-1m-context)
  - [Serving Reflection Beam on vLLM from Day 0 — vLLM](https://vllm.ai/blog/2026-10-16-reflection-beam)、[Beam Model Technical Report](https://arxiv.org/pdf/2611.26358)
  - [Kimi K3 Architecture Notes — Sebastian Raschka](https://sebastianraschka.com/blog/2026/kimi-k3-architecture-notes.html)
  - [Introducing Inkling 2 Mini — Thinking Machines](https://thinkingmachines.ai/news/inkling-2-mini/)
  - [MiniMax M2 and Kimi-Linear: Why Full Attention Still Wins — Kaitchup](https://kaitchup.substack.com/p/minimax-m2-and-kimi-linear-why-full)(對 Kimi Linear 缺少調好基線的評論)

> 該片 YouTube 字幕被 429 擋住,逐字稿以 CPU 版 Whisper(faster-whisper large-v3-turbo)轉錄取得,**非官方字幕**,時間點依 Whisper 輸出的時間戳。
