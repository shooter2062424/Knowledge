# 給草稿模型「再猜一次」的機會:Parallel Reconsideration——把 Looping 用在 speculative decoding 的 drafter(gdymind × Google 論文)

> 整理自 gdymind〈Google新作:接着loop接着舞〉(2026-11-24,15:44)[影片](https://youtu.be/RXaEtSieZU0),並對照論文 [arXiv:2611.05724〈Give the Drafter a Second Chance to Guess: Parallel Reconsideration for Speculative Decoding〉](https://arxiv.org/abs/2611.05724)(2026-11-03,cs.LG,CC BY 4.0;我讀了 HTML 與 PDF 全文)。
>
> ⚠️ 該片無字幕,逐字稿以 Whisper 轉錄(簡體中文、英文術語常被聽錯),已對論文與影片畫面校正,見 §7。講者自述在 Google 做 Gemini 推理優化、論文是「我和同事們」發的;論文作者含 Google Research、Google DeepMind 與 Rice University,**我沒辦法把講者對應到某位作者**。
>
> ⚠️ 片頭談 OpenAI Astra 的傳聞我**沒有找到一手來源**,見 §0。

---

## 一句話總結

> Speculative decoding 的小模型(drafter)對每個 token 都只跑**一次**前向。論文觀察到:被大模型拒絕的 token,大多是 drafter 自己本來就沒把握的。解法是 **Parallel Reconsideration**:只在沒把握的位置,**原地再過一遍同一層**(looping)重猜,而且把這次重想**和往前走一步塞進同一個 batch**,多花的時間只有約 1.5–2.2%。結果:接受長度 +5.3–10.2%、實際加速 +3.5–9.2%,輸出仍然**無損**。

```mermaid
flowchart TD
    A["drafter 對某位置的特徵 f0"] --> B["一般 draft 步<br/>取樣 token、往前走一步"]
    A --> C{"gate:再想一遍有好處嗎?"}
    C -->|"有把握或無望救回"| D["不重想"]
    C -->|"值得重想"| E["原地再過同一層 M<br/>用 self-query 取代 token embedding"]
    E --> F["重新取樣此位置 token<br/>掛成額外子節點"]
    B --> G["同一個 batch 一起算<br/>co-forwarding"]
    E --> G
    G --> H["draft tree 排序、剪枝"]
    H --> I["目標模型一次驗證<br/>規則不變 所以無損"]
```

---

## 0. 核實總表

| 說法 | 判定 | 依據 |
|---|---|---|
| 論文:接受長度 +5.3–10.2%、加速 +3.5–9.2%(對 EAGLE-3.1) | ✅ | 論文摘要;三個模型(Llama-3.1-8B、Qwen3-8B、Gemma-3-12B)、七個基準、單張 H200、SGLang |
| drafter 信心 >0.9 時接受率 95.6%,最低一檔只有 7.3% | ✅ | 論文 Figure 1(a) |
| 被拒絕的 token 中 43.6% 是 drafter 沒把握、但目標模型有明確傾向 | ✅(口徑略簡化) | 論文:drafter 沒把握佔 62.1%,其中目標信心 ≥0.5 者佔 43.6%;另有 17.0% 落在目標 ≥0.9 |
| 重想救回被拒 token 的 **28.5%** | ✅ | 論文附錄表「all 28.5%」;**影片畫面也寫 28.5%,Whisper 聽成 25.8%** |
| 救回率最高一檔近 40% | ✅ | 論文附錄表 39.9%(drafter 高信心欄)與 39.7%、42.0% 等格 |
| Sequential 重想 3 次、8 步 draft 會慢 37.5%;co-forward 只多 1.5–2.2% | ✅ | 論文附錄 H |
| EAGLE-3.1 加到兩層:接受長度 +2%、速度 −7% | ✅ | 論文 Table 3 平均:4.95→5.05、2.11×→1.96× |
| 同樣多塞 3 個節點改畫更寬的樹:接受長度 4.79→4.87 | ✅ | 論文附錄 D.2 |
| 輸出分布與目標模型完全一致(無損) | ✅ | 論文附錄 C.4:驗證規則不變 |
| 只在 EAGLE 類驗證過;DFlash 類需重新設計 | ✅ | 論文附錄 G,並說明 DFlash 訓練配方未公開、無法重現 |
| Google 2022 年提出 speculative decoding 且證明無損 | ⚠️ 大致 | 論文引用 Leviathan 等人(Google)2023 發表版;無損性在該文證明 |
| 字節 Seed 的 Ouro(1.4B/2.6B 對標 12B)與 Exit Gate | ⚠️ 部分 | 論文相關工作確認有 **Ouro**(Zhu 等 2025),是在預訓練把遞迴用在目標模型;**字節 Seed 歸屬與 1.4B/2.6B 對標 12B 本次未核實** |
| 9/1 The Information 獨家報導 OpenAI Astra 用 Recurrent Depth、限制使用範圍 | ❓ 未能核實 | 我只搜到 Raschka 的評論文,**找不到原報導與官方說明**;Raschka 也質疑「循環層會隱藏思維鏈」的推論 |
| Astra System Card 寫思維鏈可監控性明顯下降 | ❓ 未能核實 | 本次未讀 System Card;庫內[[gpt-6-astra-token-efficiency-and-harness|Astra 筆記]]可交叉查 |
| Thinking Machines 11/20 的 Inkling 2 Mini 是 Loop Transformer、中間層每 token 跑三遍 | ⚠️ 庫內說法不一 | [[open-model-attention-evolution-2026-swa-linear-sparse-compressed-gdymind|attention 演化筆記]]記為 6-12-6、中段 ×3;[[looped-transformers-universal-transformer-latent-reasoning-caleb|Caleb 筆記]]標「仍未能核實」。**本次未重新核實** |
| 「最近剛被證明的黎曼猜想」 | ❓ 未能核實 | 用作比喻的一句話,我沒有查證,筆記不採信 |

---

## 1. 背景:Looping 是什麼

- **普通 Transformer**:N 層各不相同,token 由下走到上一遍。**Looped Transformer**:把一個 block(或整段 forward)的輸出再餵回自己,重複 R 遍——**參數不變,有效深度變 R 倍**([1:31](https://youtu.be/RXaEtSieZU0?t=81) 到 [1:54](https://youtu.be/RXaEtSieZU0?t=104))。
- 代表作 Ouro 有 **Exit Gate**:每算一遍就問「現在可以停了嗎」,簡單 token 走一兩遍、難的多走幾遍,**算力按難度分配**([2:13](https://youtu.be/RXaEtSieZU0?t=123))。後面的方法會再用到這個 gate。
- 片頭背景:傳聞 OpenAI Astra 用 Recurrent Depth;Thinking Machines 開放權重的 Inkling 2 Mini 官方寫明是 Loop Transformer([0:47](https://youtu.be/RXaEtSieZU0?t=37))——這兩點見 §0,前者未核實。

> 庫內[[looped-transformers-universal-transformer-latent-reasoning-caleb|Looped Transformers 筆記]]講的是「把循環用在目標模型本身」;本篇的不同是**只循環 drafter**。論文相關工作也明說:目的不是讓自回歸模型推理更好,而是修補「drafter 必須在看夠之前就提交 token」這個缺陷。

---

## 2. 背景:Speculative decoding 與成本公式

- 解碼是自回歸的,小 batch 時 forward 時間主要花在**把權重從顯存搬出來**,算力其實有空閒([2:45](https://youtu.be/RXaEtSieZU0?t=155))。
- 做法:便宜的 drafter 連猜 γ 個 token,目標模型**一次 forward 全部驗證**,收下猜對的前綴,第一個猜錯處由目標補上正確 token;證明輸出分布與目標模型自己生成完全相同,所以**無損**([2:56](https://youtu.be/RXaEtSieZU0?t=166) 到 [3:34](https://youtu.be/RXaEtSieZU0?t=204))。
- 論文 baseline 是 **EAGLE-3.1**:輸入是目標模型最後一層的隱藏狀態加上剛取樣 token 的 embedding,經過**一層**小 Transformer block M 得到下一位置的特徵([3:50](https://youtu.be/RXaEtSieZU0?t=220))。
- **每個 token 的平均成本** = (γ·t_step + T_verify) / τ,τ 是平均接受長度([5:11](https://youtu.be/RXaEtSieZU0?t=301))。想更快:提高 τ,或壓低分子。本論文的取捨是**分子不動、提高 τ**([5:28](https://youtu.be/RXaEtSieZU0?t=318))。
- 隱含假設:**M 每步恰好跑一次**,不論 token 難易,沒有改主意的機會([5:37](https://youtu.be/RXaEtSieZU0?t=327))。

---

## 3. 兩個觀察:drafter 在哪裡丟分

在 Llama-3.1-8B 上分析訓練好的 EAGLE-3.1(論文 §2.2):

1. **drafter 很少「自信地猜錯」**:信心 >0.9 的 token 接受率 95.6%,最沒把握那一檔只有 7.3%([6:36](https://youtu.be/RXaEtSieZU0?t=386))。丟分幾乎都在它自己本來就猶豫的地方。
2. **被拒絕的 token 有相當一部分「救得回來」**:drafter 沒把握、目標卻有明確傾向(43.6%)([6:56](https://youtu.be/RXaEtSieZU0?t=406))。答案明明在那,drafter 只跑一層一遍就提交了。
3. **但 drafter 分不出哪些救得回**:它的信心在「目標很確定」與「目標也含糊」時一樣低,所以不能只靠信心([7:15](https://youtu.be/RXaEtSieZU0?t=425))。

**直覺的解法是加層數,但划不來**:EAGLE-3.1 加到兩層,接受長度只 +2%,整體速度反而 **−7%**,因為簡單 token 也被迫多算([7:51](https://youtu.be/RXaEtSieZU0?t=461))。於是設計三個要求:**selective**(只在沒把握處多算)、**almost free**(drafting 與 verification 時間都不能漲)、**lossless**([8:10](https://youtu.be/RXaEtSieZU0?t=480))。

---

## 4. 方法:Parallel Reconsideration

### 4.1 重想步驟與 self-query
- 對一個沒把握的特徵,**原地再過一遍同一個 M**,再重新取樣該位置的 token([8:52](https://youtu.be/RXaEtSieZU0?t=522))。
- 一般 draft 步用 token embedding 告訴 M「沿哪個分支往前走」;重想時要**停在原地**,所以把它換成**可學習的 self-query**,意思是「我不是往前,是要再看一眼當前位置」([9:26](https://youtu.be/RXaEtSieZU0?t=556))。論文消融:換回 token embedding 會損失平均接受長度與速度(Table 3:5.14/2.16× 對 5.36/2.26×)。

### 4.2 兩道關卡:哪些 token 值得重想
1. **學出來的 gate**:判斷「再想一遍有沒有機會猜得更好」,結構與 Ouro 的 exit gate 相同。
2. **bid**:用 drafter 自己的機率算分,在「救得回」的節點裡先救**最可能讓 draft 斷掉**的那個([9:42](https://youtu.be/RXaEtSieZU0?t=572))。

> 兩者互補:gate 回答「有沒有救」(信心答不了),bid 回答「這一步先救誰」(信心答得了)。

### 4.3 Co-forwarding:為什麼幾乎免費
- 若 sequential 重想,8 步 draft 重想 3 次,drafting time 會漲 **37.5%**([10:16](https://youtu.be/RXaEtSieZU0?t=606))。
- 但「往前走」與「原地重想」**輸入同一個特徵、輸出互不依賴**,可以放進**同一個 batch、一次 forward 算完**([10:35](https://youtu.be/RXaEtSieZU0?t=625))。
- 小 batch 的 decode 是 memory-bound,多幾列計算被「藏」在權重搬運時間裡;實測整輪只多 **1.5–2.2%**([11:05](https://youtu.be/RXaEtSieZU0?t=655))。

### 4.4 在 draft tree 上
- EAGLE 畫的是 draft tree:節點分數是從根到該點的 draft 機率連乘,每步取最高分的幾個節點,最後剪枝到固定預算,目標模型一次驗證整棵樹([11:16](https://youtu.be/RXaEtSieZU0?t=666))。
- PR 保留整套流程,只是在同一個 batch 裡**順手對 bid 最高的幾個節點重想**,重想出的 token 作為**額外子節點**掛在原節點旁,原本的子節點不動;之後一起排序、剪枝、驗證,**驗證規則不變,所以仍無損**([12:03](https://youtu.be/RXaEtSieZU0?t=713))。

### 4.5 訓練的難點
同一層 M 要服務兩個頭:**一般頭**(大多數位置靠它)與**重想頭**(修正沒把握處)([12:35](https://youtu.be/RXaEtSieZU0?t=745))。
- 只訓練重想頭 → 一般頭變差,連簡單 token 都得重想。
- 兩頭等權 → 模型偷懶,第二遍直接複讀第一遍。
- 解法:一般頭用無條件 loss **保底**;各深度的 loss 按 gate 分到的機率加權;再加一個熵項,避免 gate 把某一層完全放棄([13:06](https://youtu.be/RXaEtSieZU0?t=776))。

---

## 5. 實驗與解讀

| 項目 | 結果 |
|---|---|
| 設定 | Llama-3.1-8B、Qwen3-8B、Gemma-3-12B;數學、程式、對話共 7 個基準;單張 H200;SGLang 端到端([13:23](https://youtu.be/RXaEtSieZU0?t=793)) |
| 對 EAGLE-3.1 | 接受長度 +5.3–10.2%,加速 +3.5–9.2%([13:40](https://youtu.be/RXaEtSieZU0?t=810)) |
| 救回比例 | 被普通 drafter 拒絕的 token,重想救回 **28.5%**;目標越確定救回越多,最高一檔近 40%([13:52](https://youtu.be/RXaEtSieZU0?t=822)) |
| 對照:更寬的樹 | 同樣多塞 3 個節點,接受長度只 4.79→4.87,遠小於 PR([14:18](https://youtu.be/RXaEtSieZU0?t=848)) |

### 我的判斷

| 觀點 | 說明 |
|---|---|
| 增益是「穩健的小幅」,不是革命 | 速度只多幾個百分點;論文自己也說,在已高度優化的 SGLang 上,加速比 EAGLE-3 原論文低 |
| 範圍有限 | 目標模型最大 12B,單卡 H200,溫度與預算組合固定;更大模型、多卡與真實流量未測 |
| 「免費」有前提 | 靠 decode 是 memory-bound。論文 Table 2:Llama GSM8K 加速由 n=1 的 2.26× 降到 n=16 的 1.22×(EAGLE-3.1 為 1.12×),**batch 變大時加速本身就縮水**,PR 的優勢也要重驗 |
| 與「Looping 是未來」的關係 | 本文是**借用循環與 exit gate 的思想**,用在小模型的推理加速上;不能拿它佐證「OpenAI 用循環」或「循環模型更好」 |
| 作者自己列的限制 | 只在 EAGLE 類驗證;DFlash 這類區塊並行 drafter 沒有 token embedding 可替換,需重新設計 |

---

## 6. 應用案例

### 案例 1|判斷你的服務該不該上 speculative decoding
- 情境:自架 8B 模型做低延遲對話,單請求或小 batch。
- 套用:此時 decode 是 memory-bound,drafter 的額外算力便宜;PR 這類「多算但藏在同一 batch」的設計才有利。
- 反向:高併發、batch 大到 compute-bound,加速會縮水(§5 Table 2 的趨勢),先實測再決定。

### 案例 2|讀「加速」論文時的檢查表
- 看三件事:**基準有多強**(是否同引擎、同預算)、**加速隨 batch 怎麼變**、**有沒有對照「把同樣算力花在別處」**(例如更寬的樹、更深的 drafter)。
- 本論文都有給,所以可信度高於只報一個加速倍數的文章。

### 案例 3|把「按需分配算力」的想法搬到別處
- 看到「簡單 token 少算、難的多算」(exit gate、adaptive compute),先問:額外算力能不能**與既有計算重疊**?本篇的答案是放進同一個 batch。能重疊才接近免費,不能就要算淨效益(見兩層 drafter 反而 −7%)。

---

## 7. 字幕還原(Whisper 簡體轉錄)

| Whisper 原寫 | 還原 | 依據 |
|---|---|---|
| Astro | Astra | 庫內 Astra 筆記 |
| Aura / Exit Gate | **Ouro** / exit gate | 論文相關工作 |
| EGO / Eagle | EAGLE | 論文 |
| Lama 3.1 8B / 千問38B / Zamina 312B | Llama-3.1-8B / Qwen3-8B / Gemma-3-12B | 論文 §6.1 |
| LinkedIn2Mini | Inkling 2 Mini | 庫內 attention 筆記 |
| **25.8%** | **28.5%** | 論文附錄表與影片畫面 |
| Yakob | Jakub(推定,OpenAI 首席科學家) | 讀音;發文內容未核實 |
| Forture | Fortune | 讀音 |
| D-Flash、D-Spark | DFlash(及一個我無法確認的同類 drafter) | 論文附錄 G 只提 DFlash |
| TargetMoto / 摸停 | target model / 模型 | 語境 |
| Bash Size | batch size | 語境 |

---

## 8. 相關筆記

- [[looped-transformers-universal-transformer-latent-reasoning-caleb]] — Looped Transformer 的原理與疑點
- [[open-model-attention-evolution-2026-swa-linear-sparse-compressed-gdymind]] — 同一講者,含 Inkling 2 Mini 與 speculative decoding 的成本
- [[kv-cache]] — decode 為什麼是 memory-bound
- [[jalapeno-inference-benchmark-boundaries]] — 推論基準的邊界與解讀
- [[gpt-6-astra-token-efficiency-and-harness]] — Astra 與 token 效率
- [[ai-engineering-twenty-concepts-serving-rag-ops]] — 模型推論與服務的概念速查

---

## 來源

- [gdymind〈Google新作:接着loop接着舞〉](https://youtu.be/RXaEtSieZU0)(2026-11-24;無字幕,Whisper 轉錄,經論文與畫面校正)
- [arXiv:2611.05724 Give the Drafter a Second Chance to Guess: Parallel Reconsideration for Speculative Decoding](https://arxiv.org/abs/2611.05724)([PDF](https://arxiv.org/pdf/2611.05724);已讀全文;無公開程式碼連結)
- [Sebastian Raschka:OpenAI Astra 與 looped transformers 評論](https://sebastianraschka.com/blog/2026/openai-astra-looped-transformers.html)(搜尋結果摘要,**僅用於說明傳聞背景,未讀全文**;The Information 原報導未找到)
