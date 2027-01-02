# Alpöge 與 Claude 的黎曼猜想 Lean 證明:短文、1,737 萬行、驗證到哪一步(Agent 煉金術士 + Why QQ)

> 兩支影片講同一件事,併成一篇:Agent 煉金術士〈菲爾茲獎得主估2050年,黎曼猜想提早24年〉([`q6SFeJqgkaQ`](https://www.youtube.com/watch?v=q6SFeJqgkaQ),2026-11-23,官方 zh-Hant 字幕)與 Why QQ〈Claude 帮数学家挑战黎曼猜想,陶哲轩也下场了〉([`o2U-s57RZso`](https://www.youtube.com/watch?v=o2U-s57RZso),2026-11-23,**無字幕,Whisper large-v3-turbo 轉錄 327 段**)。
> **本篇做了什麼:** 讀了 Alpöge 本人的 4 頁短文(PDF 全文)、Lean FRO 與 Mathlib 的聯合聲明、MIT Sutherland 的檢查彙整頁、Aaronson 部落格、Scientific American 報導、Clay 頁面,逐項核對兩支影片。**沒讀到**:陶哲軒 11/20 部落格原文、Rubinstein 164 頁工作稿、Radziwiłł 與「數學家團體聲明」出處、Numberphile 原片(都標在表裡)。
> 2026-12-10 併入第三支:Gary Chen〈AI Has Cracked the Riemann Hypothesis: Where Should You Focus〉([`lAeB3KZljss`](https://www.youtube.com/watch?v=lAeB3KZljss)),見第八節;該片推廣自家付費「AI 實戰營」。
> 作者利益:前兩支片都沒有業配;Agent 煉金術士片尾有頻道自我介紹,Why QQ 片尾要三連,無商品。

---

## 一、先講結論

1. **事件本身有一手來源,不是謠言**:Alpöge 的短文(2026-11-20)開頭就寫「我相信我和 Claude 一起發現了黎曼猜想的證明」,並公開 14 個分卷的 Lean 壓縮檔。Lean FRO 與 Mathlib Initiative 在 11/21 發聯合聲明,確認**陳述與 Mathlib 的 `RiemannHypothesis` 完全一致**、證明通過多個獨立檢查器。
2. **「已被機器檢查」不等於「已被人類接受」**:Clay 獎金規則是正式發表後再等兩年(Aaronson 留言引述);短文作者自己也說還沒掌握證明周圍的數學。兩支影片都講到這點,是對的。
3. 兩支影片的主要數字多數對得上一手來源;**影片沒提、但我認為重要的保留**列在第五節(例如 Lean 內核本身的漏洞風險、MIT 頁自己揭露的檢查限制)。
4. 影片裡幾個**說得很具體但我找不到出處**的說法(Radziwiłł 引言、數學家團體聲明、Rubinstein 164 頁、陶哲軒的「五十年最大進展」)一律標「未能核實」,不要當事實轉述。

```mermaid
flowchart LR
    A["Alpöge<br/>提方向:兩個玩具版想法接起來"] --> B["Claude<br/>在真實問題找對應、<br/>建議 theta lift 鏈長 √X"]
    B --> C["Lean 形式化<br/>約 1,700 萬行、175,187 模組"]
    C --> D["多個獨立檢查器<br/>Lean 內核、nanoda、con-leche 等"]
    D --> E["Lean 社群聯合聲明<br/>2026-11-21:陳述與證明正確"]
    E --> F["人類理解與簡化<br/>仍在路上"]
    E --> G["Clay 獎金<br/>發表後再等兩年"]
```

---

## 二、時間線(以一手來源為準)

| 日期 | 事件 | 來源 |
|---|---|---|
| 2026-10-06 | Claude 整理的 20 步時間線第一步:Stepanov determinant | Alpöge 短文 p3 |
| 2026-11-15 | 20 步中有 **8 步**標在這天(含 m 次 theta lift 鏈、取 m 約 √X) | 短文 p3–4,我逐項數過 ✅ |
| 2026-11-16 | 第 20 步:**GRH** | 短文 p4 |
| 2026-11-20 | 短文與 Lean 檔公開 | Lean 聲明、MIT 頁 |
| 2026-11-21 | Lean FRO × Mathlib Initiative 聯合聲明 | Lean 聲明 |
| 2026-11-23 | MIT 檢查彙整頁最後更新 14:35 UTC,**部分檢查仍在跑** | MIT 頁 |

---

## 三、逐項核對:Agent 煉金術士那支

> 連結的 `&t=` 一律是逐字稿 `[m:ss]` 減 10 秒。

| 影片說法([時間點](https://www.youtube.com/watch?v=q6SFeJqgkaQ&t=80s)) | 一手來源怎麼說 | 判定 |
|---|---|---|
| Alpöge 是 Anthropic 數學家,貼出 4 頁短文,第一句「我相信,我和 Claude 一起,找到了黎曼猜想的證明」([0:20–0:36](https://www.youtube.com/watch?v=q6SFeJqgkaQ&t=10s)) | 短文第 1 頁:「I believe I have, working with Claude, discovered a proof of the Riemann Hypothesis.」 | ✅ 已核實 |
| 短文同時說方法延伸到**廣義黎曼猜想**([6:38](https://www.youtube.com/watch?v=q6SFeJqgkaQ&t=388s)) | 短文:method extends to GRH,「I expect, with more time, the Extended Riemann Hypothesis too」 | ✅ 已核實;⚠️ 影片沒提「預期擴展 ERH」只是預期 |
| **1,737 萬行** Lean([1:30](https://www.youtube.com/watch?v=q6SFeJqgkaQ&t=80s))、約整個數學庫七倍 | Lean 聲明只寫約 "17 million lines";MIT 頁寫 175,187 個模組、1,472,825 個宣告 | 約數 ✅;**精確的 1,737 萬與「七倍」未能核實** |
| AI 寫成文字超過 **25 萬頁**,貼出來也只是 slop([1:40](https://www.youtube.com/watch?v=q6SFeJqgkaQ&t=90s)) | 短文註 2:「hit 250,000+ pages」;正文用 "slop" 一詞 | ✅ 已核實 |
| 10/6 第一步、11/16 全證完,約六週([1:57](https://www.youtube.com/watch?v=q6SFeJqgkaQ&t=107s)) | 短文時間線 10/6 與 11/16,共 41 天 | ✅ 已核實 |
| 「陶哲軒說 2050」時這條路已走九天([2:06](https://www.youtube.com/watch?v=q6SFeJqgkaQ&t=116s)) | 需要 Numberphile 原片日期;我沒讀 | 未能核實 |
| 質數定理、78,498 個質數([3:02–3:31](https://www.youtube.com/watch?v=q6SFeJqgkaQ&t=172s)) | 一般數學常識:π(10⁶)=78,498 | ✅ 常識(未另查來源);⚠️ 影片說「高斯約十五歲猜到、1896 年證出」未讀一手 |
| 電腦已檢查前 **10 兆**個例子([5:28](https://www.youtube.com/watch?v=q6SFeJqgkaQ&t=318s)) | Clay 頁:「checked for the first 10,000,000,000,000 solutions」 | ✅ 已核實 |
| 2018 年 Atiyah 發表證明、數學界不接受([5:41](https://www.youtube.com/watch?v=q6SFeJqgkaQ&t=331s)) | 我沒讀一手 | 未能核實(廣為人知,但本次未查) |
| 十月 OpenAI 證出「準黎曼猜想」,陶哲軒稱五十年最大進展([5:58](https://www.youtube.com/watch?v=q6SFeJqgkaQ&t=348s)) | Scientific American 只說十月出現「第一道裂縫」,**沒提「準黎曼猜想」,也沒提陶哲軒評語** | 未能核實 |
| 「重數」「鏈」「√X」:Claude 建議鏈長 √X([8:02–8:25](https://www.youtube.com/watch?v=q6SFeJqgkaQ&t=472s)) | 短文:chaining theta lifts,對長度 X 的 von Mangoldt 和,**Claude 建議的 theta lift 鏈長度是 √X**,「And yet, what else could it be?」 | ✅ 已核實;📝 影片只說「鏈」,原文精確是 **theta lifts 的鏈**,每一環模仿「重數」 |
| 二十步裡八步標在 11/15,隔天 GRH 證完([8:52](https://www.youtube.com/watch?v=q6SFeJqgkaQ&t=522s)) | 我逐項數:第 8、9、10、12、14、15、17、18 步 = 8 步;第 20 步 11/16 | ✅ 已核實 |
| Lean 社群確認題目沒偷換、數十人各自跑、有人用別的語言重寫檢查器([10:04](https://www.youtube.com/watch?v=q6SFeJqgkaQ&t=594s)) | Lean 聲明:陳述經 `comparator` 與 `con-leche --compare` 比對;「數十人」編譯得到相同匯出;檢查器以不同語言實作 | ✅ 已核實 |
| 11/21 聯合聲明:「我們在此認證,黎曼猜想的命題和證明都是正確的」([10:26](https://www.youtube.com/watch?v=q6SFeJqgkaQ&t=616s)) | 聲明日期與意旨相符,聲明表示 "full confidence";**逐字引句我未在讀到的版本逐字比對** | 意旨 ✅;逐字未能核實 |
| Aaronson:比一般期刊審論文更嚴格([10:34](https://www.youtube.com/watch?v=q6SFeJqgkaQ&t=624s)) | Aaronson 原文:「a much higher degree of verification than a typical human paper accepted to a math journal」 | ✅ 已核實(是他的主張) |
| 獎金還沒發:發表後再等兩年([10:44](https://www.youtube.com/watch?v=q6SFeJqgkaQ&t=634s));克雷官網標「未解決」 | Aaronson 留言引述「期刊發表兩年後才評估」;**Clay 頁面我讀到狀態是 "Active"、未見 "Unsolved" 字樣**,規則細節要看另一頁 | 兩年 ⚠️ 二手;「Unsolved」字樣未能核實 |
| Radziwiłł:「這份證明完全沒有回答為什麼」([11:10](https://www.youtube.com/watch?v=q6SFeJqgkaQ&t=660s));數學家團體聲明 | Scientific American 與搜尋都**沒找到** | **未能核實** |
| Aaronson 估計數學家拆解要好幾年([11:29](https://www.youtube.com/watch?v=q6SFeJqgkaQ&t=679s)) | Aaronson:"that will probably take years" | ✅ 已核實 |
| MIT Sutherland 把證明接上別人的 Lean 證明,證完 Robin 不等式:n>5040 時 σ(n) 小於固定上限([12:08](https://www.youtube.com/watch?v=q6SFeJqgkaQ&t=718s)) | MIT 頁:`robin_inequality`,對所有 n>5040,σ(n) < e^γ·n·log log n,結合獨立形式化的 `kimihiro64/Robin1984`,不含假設、不提 zeta 函數 | ✅ 已核實(影片的「固定公式」就是 e^γ·n·log log n) |
| 提早 24 年(2050−2026) | 算術;但 2050 的出處是 Numberphile 陶哲軒,未讀 | 算術 ✅,出處未能核實 |

---

## 四、逐項核對:Why QQ 那支(Whisper 逐字稿)

| 影片說法 | 一手來源 | 判定 |
|---|---|---|
| 175,187 個模組、約 1,700 萬行([0:38](https://www.youtube.com/watch?v=o2U-s57RZso&t=28s)、[4:46](https://www.youtube.com/watch?v=o2U-s57RZso&t=276s)) | MIT 頁:175,187 個模組編譯通過;Lean 聲明約 17 million lines | ✅ 已核實 |
| 最終五個主要定理只依賴三個標準公理([7:50](https://www.youtube.com/watch?v=o2U-s57RZso&t=460s)) | MIT 頁:`#print axioms` 只顯示 `propext`、`Classical.choice`、`Quot.sound`;**頁內寫「全部五個定理與挑戰檔相符」** | ✅ 已核實 |
| 獨立檢查器含 Rust 的 Nanoda、Conleach、LinsLin([8:05](https://www.youtube.com/watch?v=o2U-s57RZso&t=475s)) | MIT 頁列 nanoda(接受,27 分 42 秒,80 執行緒)、con-leche、con-ron、lean4lean。Whisper 的「Conleach」=**con-leche**,「LinsLin」疑為 **con-ron**(推定) | ✅(名稱已校正) |
| 檢查 Mathlib 既有黎曼猜想定義是否與定理一致([8:10](https://www.youtube.com/watch?v=o2U-s57RZso&t=480s)) | Lean 聲明:另建只匯入 Mathlib 的檔案,以 `comparator` 與 `con-leche --compare` 比對 | ✅ 已核實 |
| MIT Sutherland 公開驗證日誌([8:24](https://www.youtube.com/watch?v=o2U-s57RZso&t=494s)) | MIT 頁即是 Sutherland 的檢查彙整頁 | ✅ 已核實 |
| Waterloo 的 Michael Rubinstein 公布獨立檢查結果與 **164 頁**工作稿,主部等式 M 部分直接引用 Lean([8:28、9:01](https://www.youtube.com/watch?v=o2U-s57RZso&t=531s)) | 搜尋與已讀來源**都沒找到** | **未能核實** |
| 陶哲軒 **11/20** 部落格討論三項 AI 數學突破(三維 Euler 有限時間爆破、Navier–Stokes、GRH),且「沒有替他背書」([6:09](https://www.youtube.com/watch?v=o2U-s57RZso&t=359s)) | 搜尋沒取回該文;我另查到 9 月 Navier–Stokes 風波中陶哲軒的態度(憂心驗證跟不上),但不是這篇 | **未能核實**;「沒有背書」的立場與九月態度一致,僅屬推測 |
| Alpöge 說最後 Claude「飛了起來,跳起舞,閃閃發亮」([3:16](https://www.youtube.com/watch?v=o2U-s57RZso&t=186s)) | 短文:「Claude flew, and danced, and sparkled near that finish line」 | ✅ 已核實 |
| 關鍵思路:函數域的 Stepanov 方法連到 theta lifts([3:38](https://www.youtube.com/watch?v=o2U-s57RZso&t=208s)) | 短文:descendant of Stepanov's argument(函數域上解黎曼),multiplicity 對應整數上「微分」,以 theta lift 鏈模仿 | ✅ 已核實 |
| 「先把黎曼猜想轉成素數加權和估計,再構造 φ 核、格結構」([4:09](https://www.youtube.com/watch?v=o2U-s57RZso&t=239s)) | 短文第 20 步前有 Λ(von Mangoldt)和 `∑Λ(n)(X/n−1)+…` 的步驟(第 5 步);「φ 核、格」我沒在短文找到明確對應 | 部分 ✅;「φ 核」未能核實 |
| 克雷規則:發表後至少兩年且被普遍接受,才進入評審([10:53](https://www.youtube.com/watch?v=o2U-s57RZso&t=643s)) | 同上,Aaronson 留言引述 | ⚠️ 二手,未讀 Clay 規則頁 |

### Whisper 校正表(Why QQ 逐字稿)

| 逐字稿寫法 | 應為 | 依據 |
|---|---|---|
| Ling / Lin / Lin-Only | **Lean** | MIT 頁、Lean 聲明 |
| Levent Elpage / Alpergi / L-Page | **Levent Alpöge** | 短文、聲明 |
| Cloud | **Claude** | 全篇語境 |
| 零界线 | **臨界線** | 黎曼猜想術語 |
| 实步 / 1分之2 | **實部 / 二分之一** | 黎曼猜想術語 |
| Zetas等于1加1除以2加… | ζ(s)=1+1/2^s+1/3^s+…(複數 s,Whisper 的「负数」疑為「複數」) | 推定 |
| step-off 方法 | **Stepanov** 方法 | 短文 |
| Conleach / LinsLin | **con-leche / con-ron**(後者推定) | MIT 頁 |
| 三维吾外力 / Auler | **三維歐拉(Euler)方程** | 語境(推定) |
| 素数加全核 | **素數加權和**(von Mangoldt Λ 加權)(推定) | 短文第 5 步 |

---

## 五、影片沒提、但一手來源裡有的重要保留

1. **Lean 內核不是不會錯**:Aaronson 寫明 Lean 有過「讓 0=1 被證出」的內核漏洞,底層型別理論的健全性也有不確定,他認為應立刻修;並擔心被強力訓練的 AI 可能 reward-hack 這類漏洞。影片只轉述「比期刊嚴格」,沒講這條保留。
2. **MIT 檢查頁自己揭露的限制**(最後更新 2026-11-23 14:35 UTC):
   - 「GRH」在此**只指 Dirichlet L 函數**(所有模數與特徵),**不含** Dedekind、Hecke 或一般自守 L 函數。
   - Comparator v4.33.0 的 `lake build` 步驟是用 stub 滿足的,比對的 Challenge 模組是作者自己編的版本,頁面自行揭露。
   - Lean 預設內核檢查花 **48 小時 3 分**(調整分配器後 9 小時 8 分);`lake comparator`(v4.36.0)與 paranoid 內核預設設定版**當時仍在跑**。
   - 175,187 個檔案中有 1 個 `LocModel.olean` 編譯結果不具確定性(頁面認為不影響 export)。
   - 隨 v4.36.0 附帶的舊版 con-leche / con-ron 因不支援證明中的自反歸納型別而 exit 2(**不是證明被拒**)。
   - 結論仰賴各內核與 Mathlib 定義的正確性。
3. **短文裡的坦白**:作者說這是「在尚未掌握周邊大片數學之前就交出完整論證」;時間線是 Claude 整理、他自己「paraphrasing a slop summary」,可能有誤;他預期證明會**被大幅簡化**。他也提到發佈時機「horrible」,並在週日深夜先傳訊息給 Dario 詢問能否公布。
4. 聲明驗證的是**形式正確性**;聲明自己寫期待數學界「explain the new ideas in this proof」,即思想層面尚待解釋。
5. Scientific American 的三位評論者影片都沒引:Pasten(完成不同數學分支之間的「字典」)、Pagano(新想法可能開啟數論新方向)、Sutherland(「建造一台會思考的機器」是關鍵一步)。

---

## 六、判讀

1. **這是「驗證成本」故事,不只是「AI 強」故事**:找到證明約六週、機器檢查約一天到數日,最慢的是人類理解。這與 [[agent-verification-before-scale-lauren-tan-reaction]] 的主軸一致:能被機器判定的驗收器,才是讓 agent 大規模跑下去的前提。
2. **Lean 是這次最重要的「可判定驗收器」**:同一個思路也出現在 [[claude-fable-5-2-1000-agents-os-fermat-harness-why-qq]] 的費馬大定理形式化。但這次的教訓是:驗收器本身(內核、陳述翻譯、Mathlib 定義)才是新的信任錨點,要持續被審。
3. **人機分工**:短文描述的是「人指方向、AI 在不熟的領域當專家並做最後衝刺」,與九月 [[openai-navier-stokes-agent-swarm-and-attribution]] 那種「給 prompt 讓 agent 群跑出結果」的路線不同,也牽涉署名與貢獻歸屬的爭論(Alpöge 與 Buckmaster 同為前一波事件的當事人)。
4. 影片裡「某某人說了某句話」類的引述,凡我找不到一手出處的,日後引用前要先去查。

## 七、應用案例

- **讀 AI 數學/科學新聞時的檢查清單**:①作者是否公開一手檔案(這次有:短文、Lean 檔、聲明);②驗收器是誰、版本與限制(MIT 頁逐項列);③陳述是否與標準定義對齊(Lean 聲明做了 `comparator`);④誰說「已被接受」(獎項規則、期刊發表)。
- **自己的 agent 專案**:把「驗收器」設計成機器可判定(型別檢查、Lean、確定性測試),再放大平行度;同時保留一條人類可讀的理解路徑(像 Rubinstein 式的解釋稿,若屬實)。
- **評估他人報導**:兩支影片重疊度高,但只有逐項對照短文與 MIT 頁才發現「GRH 只限 Dirichlet L 函數」「Comparator 用了 stub」這類細節——面對「已驗證」的標題,去讀驗證頁的限制欄。
- **形式化小練習**:想體會 Lean 的嚴格,可在 Lean 4 + Mathlib 試寫「n>5040 的 Robin 不等式」的陳述(只寫陳述、不證),再對照 MIT 頁的 `robin_inequality`,看陳述如何一字不差地被比對。

## 八、第三支影片:Gary Chen〈AI Has Cracked the Riemann Hypothesis: Where Should You Focus〉(2026-12-10 併入)

> 影片 [`lAeB3KZljss`](https://www.youtube.com/watch?v=lAeB3KZljss),約 20 分鐘,中文字幕(`transcript_tools.py fetch` 取得,時間來自字幕)。⚠️ **作者立場:片尾推廣自己的付費「AI 實戰營」社群與深度文章([19:58](https://www.youtube.com/watch?v=lAeB3KZljss&t=1188s)、[16:20](https://www.youtube.com/watch?v=lAeB3KZljss&t=970s)),本篇不轉述付費內容。** 這支只有前 7 分鐘在講黎曼猜想事件,後 13 分鐘是職涯建議(Steerability),性質是個人觀點。

### 8.1 事件部分:對照上面已核實的一手來源

| 影片說法 | 時間 | 核對 |
|---|---|---|
| Alexandr Wang 稱「與黎曼猜想相比,原子彈只是回家作業」 | [0:02](https://www.youtube.com/watch?v=lAeB3KZljss&t=0s) | ✅ 有出處:Wang 在 X 發表的文章〈Superintelligence is Arriving〉;影片說「文章裡這樣寫」。我只讀到評論站的轉述(explainx.ai 等),沒讀到原文,措辭與「很多物理學家會同意」的細節標 ❓ |
| 九月 OpenAI 宣稱解開 Navier–Stokes、三個月上百題被攻破 | [0:46](https://www.youtube.com/watch?v=lAeB3KZljss&t=36s) | 九月事件見 [[openai-navier-stokes-agent-swarm-and-attribution]];「上百題」是講者概述,❓ 未能核實數量 |
| Nate Soares:三個月成果相當人類數學界五十年 | [0:54](https://www.youtube.com/watch?v=lAeB3KZljss&t=44s) | ❓ 未能核實:我搜尋找不到出處 |
| 困擾人類 167 年 | [1:03](https://www.youtube.com/watch?v=lAeB3KZljss&t=53s) | ✅ 黎曼 1859 年提出,2026−1859=167 |
| 11/20 Alpöge 發文說與 Claude 一起解開 | [1:07](https://www.youtube.com/watch?v=lAeB3KZljss&t=57s) | ✅ 與第二節一致(Quanta 也寫 11/20 上午) |
| 電腦已驗證前十兆個零點 | [2:46](https://www.youtube.com/watch?v=lAeB3KZljss&t=156s) | ✅ Wikipedia 的零點驗證表:Gourdon 2004 驗證前 10¹³ 個;Platt & Trudgian(2021)則是高度 3×10¹² 內全驗 |
| 一千多條定理以黎曼猜想為前提 | [3:12](https://www.youtube.com/watch?v=lAeB3KZljss&t=182s) | ❓ 未能核實「一千多」這個數字;「許多定理依賴黎曼猜想或 GRH」本身是通說(例:Hooley 證明 GRH ⟹ Artin 原根猜想) |
| 跑了六個星期、產出 1,700 萬行 | [5:01](https://www.youtube.com/watch?v=lAeB3KZljss&t=291s)、[5:03](https://www.youtube.com/watch?v=lAeB3KZljss&t=293s) | ✅ 時間線 10/06 → 11/20 約 6.4 週;Quanta 與 MIT 頁都寫 17 million lines(精確 1,737 萬行見第二節) |
| Lean 官方隔天驗證、MIT 數學家重跑結果一樣 | [5:10](https://www.youtube.com/watch?v=lAeB3KZljss&t=300s)、[5:14](https://www.youtube.com/watch?v=lAeB3KZljss&t=304s) | 部分 ✅:Lean FRO 聲明在 11/21(隔天);**MIT 頁當時仍有檢查在跑**,「結果一樣」說得比實況樂觀,見第五節第 2 點 |
| Clay 主辦方要再等兩年 | [5:26](https://www.youtube.com/watch?v=lAeB3KZljss&t=316s) | ✅ 發表後等兩年的規則,見第一節 |
| 陶哲軒 10/15 預測 2050 年,36 天後被粉碎 | [5:48](https://www.youtube.com/watch?v=lAeB3KZljss&t=338s) | 日期算術 ✅(10/15 + 36 天 = 11/20,與第三節「已走九天」互相吻合);**預測出處仍是 Numberphile 原片,我沒讀,❓** |
| Stanford 博士後的 940 頁「廣義黎曼猜想」純人類證明,幾小時後發表 | [6:03](https://www.youtube.com/watch?v=lAeB3KZljss&t=353s) | ✅ **Quanta 與 IEEE Spectrum 內文都有**:Ravi Vakil(AMS 會長)上傳 Alessandro Masullo(Stanford 博士後)的 940 頁手稿,稱 "all human, with no AI";原計畫請他到 Stanford 一年潤稿後再發表,現在決定「先放出草稿」。**Brian Conrad 已看了數月**(影片沒提) |
| 研究了約 12 年、致謝獻給「被氛圍弄得心灰意冷的數學家」 | [6:12](https://www.youtube.com/watch?v=lAeB3KZljss&t=362s)、[6:19](https://www.youtube.com/watch?v=lAeB3KZljss&t=369s) | ❓ 未能核實:Quanta 沒寫 12 年與致謝文字;影片這段可能來自 Vakil 貼文以外的來源 |
| 幾小時後多位數學家用不同 AI 挑出草稿錯誤 | [6:30](https://www.youtube.com/watch?v=lAeB3KZljss&t=380s) | 部分:IEEE 寫「很快社群就回報問題」;「用不同 AI 模型挑錯」❓ 未能核實。⚠️ Quanta 另提 Masullo 幾年前的另一次證明嘗試最後**沒撐住**,所以許多數論學家保留判斷 |

⭐ **補上第一節與第四節標 ❓ 的一項**:Quanta 內文引了 NYU 的 Maksym Radziwiłł:用 Lean 程式碼證明是「操作符號」,不回答「為什麼」(why),並說 Alpöge 的四頁短文有「nonsensical statements」。所以「Radziwiłł 批評」這條有出處,不是影片憑空說的;但完整引言以 Quanta 原文為準。

### 8.2 職涯部分:Steerability 三支柱(講者個人觀點,不是研究結論)

| 論點 | 時間 | 評註 |
|---|---|---|
| AI 先攻破「規則明確 + 低成本快速回饋」的領域(圍棋、數學+Lean、電競) | [7:00](https://www.youtube.com/watch?v=lAeB3KZljss&t=410s) | 這與本篇第六節「驗收器」的判讀一致,是同一個框架 |
| 短期:往「定方向、扛責任」與「過程本身有價值」兩個位置移動 | [9:42](https://www.youtube.com/watch?v=lAeB3KZljss&t=572s) | 觀點;可證偽性低 |
| 中期核心能力 = Steerability = 底層學科 + 思考框架 + 高密度詞彙 | [11:07](https://www.youtube.com/watch?v=lAeB3KZljss&t=657s) | 講者自創名詞 |
| 舉例:Alpöge 有深厚數論底子才定得出方向 | [11:52](https://www.youtube.com/watch?v=lAeB3KZljss&t=702s) | ✅ 合理推論;短文本身也說他在尚未掌握周邊數學前就交出論證,所以「完全不懂也能做」不成立,「做得多深」仍待釐清 |
| 框架例一:Amazon 逆向工作法(先寫上市新聞稿、再列質疑、再倒推功能) | [13:25](https://www.youtube.com/watch?v=lAeB3KZljss&t=795s) | ✅ 是 Amazon 公開的 Working Backwards / PR-FAQ 做法(通說,未另讀原文) |
| 框架例二:Gary Klein 的事前驗屍(Pre-mortem) | [14:06](https://www.youtube.com/watch?v=lAeB3KZljss&t=836s) | ✅ Klein 提出的方法(通說,未另讀原文) |
| 指引詞:Matt Pocock 的 Data Clumps 與 ZPD(近側發展區) | [15:17](https://www.youtube.com/watch?v=lAeB3KZljss&t=907s)、[15:29](https://www.youtube.com/watch?v=lAeB3KZljss&t=919s) | ✅ Data Clumps 見 [[matt-pocock-skills-teardown]];ZPD 是 Vygotsky 的教育心理學概念 |
| Anthropic 工程師用 "blindspot pass" 與 "unknown unknowns" 叫 AI 先掃盲點 | [15:42](https://www.youtube.com/watch?v=lAeB3KZljss&t=932s) | ❓ 未能核實:找不到公開出處 |
| 長期:健康、真人信任、線下體驗會變貴(糖與油脂的類比) | [16:35](https://www.youtube.com/watch?v=lAeB3KZljss&t=985s) | 預測與比喻,無法核實;屬於講者觀點 |

**我的判讀**:事件段落大致站得住(主要數字對得上),但有三個要小心:①「MIT 重跑結果一樣」與「Lean 官方確認」會讓人以為檢查已結案,其實限制見第五節;②Wang 的「原子彈」是修辭,不是數學評估;③職涯建議是合理的觀點整理,但「三支柱」沒有證據支持它比別的框架更有效,屬個人經驗。

### 8.3 應用案例

- **看到「AI 解決了某問題」類影片時**:拆成「事件(可核實)」與「建議(觀點)」兩半分別處理,本片 7 分鐘事件 + 13 分鐘建議就是典型。
- **練習 Pre-mortem**:把一個你正在做的計畫丟給 AI,指令寫「假設一年後徹底失敗,寫驗屍報告:三個主因、一個目前看不見的盲點、第一個月的警訊」,再對照 AI 預設的「好評式」回答,感受差異。
- **逆向工作法**:規劃新功能前先叫 AI 寫「一年後上市新聞稿」與「最尖銳客戶質疑」,再倒推功能,不要先列功能。

---

## 九、補數學背景:從歐拉乘積到臨界線(Caleb,2026-12 併入)

> **來源:** Caleb Writes Code〈[Riemann Hypothesis solved, but what is it..?](https://www.youtube.com/watch?v=NOids3JEzGc)〉(2026-12-01,英文;無字幕,CPU 版 Whisper 轉錄,非官方字幕)。⚠️ 本片有 Wispr Flow 業配。

前八節講「證明事件」,這一節補「猜想本身在問什麼」。

- [0:52](https://www.youtube.com/watch?v=NOids3JEzGc&t=42s) 先分兩件事:**找出或數出質數的演算法**(篩法西元前就有)與**說明質數為何這樣分布的數學**。
- [2:34](https://www.youtube.com/watch?v=NOids3JEzGc&t=144s) 2 的次方、完全平方數的倒數和會收斂;[4:54](https://www.youtube.com/watch?v=NOids3JEzGc&t=284s) 質數倒數和卻發散,所以質數比平方數「密」得多。
- [4:08](https://www.youtube.com/watch?v=NOids3JEzGc&t=238s) 歐拉在 1730 年代把對所有自然數的和寫成只含質數的乘積,開啟解析數論:ζ(s) = Σ 1/n^s = Π 1/(1 - p^(-s)),在 s 實部大於 1 時成立。
- [7:23](https://www.youtube.com/watch?v=NOids3JEzGc&t=433s) 高斯少年時注意到質數密度約為 1/ln x,積分後得到計數近似。
- [8:54](https://www.youtube.com/watch?v=NOids3JEzGc&t=524s) 黎曼把 s 換成複數 σ + it,用解析延拓到原級數不收斂的區域;[10:37](https://www.youtube.com/watch?v=NOids3JEzGc&t=627s) 猜想所有**非平凡零點**的實部都是 1/2。
- [10:51](https://www.youtube.com/watch?v=NOids3JEzGc&t=641s) 零點對高斯的平滑曲線提供振盪修正,計入越多越貼近真實的質數階梯;猜想成立等於給誤差成長一個很緊的上界([11:59](https://www.youtube.com/watch?v=NOids3JEzGc&t=709s))。

```mermaid
flowchart LR
    E["歐拉乘積<br/>自然數和等於質數乘積"] --> G["高斯近似<br/>密度約 1 除以 ln x"]
    G --> R["黎曼 1859<br/>複數 zeta 函數"]
    R --> Z["非平凡零點<br/>決定誤差振盪"]
    Z --> H["猜想:實部全是 1/2"]
```

我用數值積分(從 2 起算的 Li)核算影片的例子:

| x | 近似值 | 實際質數個數 | 相對誤差 |
|---|---|---|---|
| 10 | 5.12 | 4 | 約 28% |
| 100 | 29.08 | 25 | 約 16% |
| 1,000,000 | 約 78,627 | 78,498 | 約 0.16% |

**需修正:** 影片 [8:17](https://www.youtube.com/watch?v=NOids3JEzGc&t=487s) 說百萬時「誤差 0.16」、10 時「28.1」,單位是**百分比**,百萬時的絕對誤差約 129 個。

**應用案例:** 教學時可用幾行 Python 畫 π(x)、x/ln x、Li(x) 三條線,自己看「平滑近似加振盪誤差」;黎曼猜想談的正是那個振盪有多大。聽到「AI 證明了」時,回到前八節看驗收狀態(影片 [13:18](https://www.youtube.com/watch?v=NOids3JEzGc&t=788s) 也說人類可讀的完整證明尚未出現)。

## 相關筆記

- [[issue-143]]:GitHub 週報第 143 期介紹 Rattle repo 的三個部分
- [[p-vs-np-turing-machine-reduction-np-complete-caleb]] — 同系列:另一個千禧年難題 P vs NP
- [[claude-fable-5-2-1000-agents-os-fermat-harness-why-qq]] — Claude 用 Lean 當驗收器做費馬大定理形式化
- [[ai-era-sleep-first-start-later-agent-alchemist-20261229]] — Anthropic 費馬定理 Lean 形式化(11 天)在影片中作為「先準備的工作不會白費」的例子
- [[openai-navier-stokes-agent-swarm-and-attribution]] — 九月 Navier–Stokes 風波與 Alpöge、Buckmaster 的貢獻歸屬爭議
- [[agent-verification-before-scale-lauren-tan-reaction]] — 先有確定性驗證再擴大 agent 規模
- [[karpathy-ai-capability-funnel-perception-gap]] — AI 能力與外界認知落差的另一個視角
- [[mia-ai-awards-2026-ballot-controversy-20261231]] — Mia 跨年頒獎節目把「年度科學突破」寫成黎曼猜想證明;逐條查證後判為需修正(僅廣義 L 函數、尚待審查)
- [[matt-pocock-skills-teardown]] — 影片提到的 Data Clumps 指引詞出處
- [[openai-integer-multiplication-below-n-log-n-karatsuba-fft-mia]] — 另一個 AI 數學成果:整數乘法低於 n log n 與「人類讀不懂、問 Claude」的 Harvey 案例
- [[mia-ai-daily-2026-12-13-openai-riemann-claude-verify-astra-keystroke-tax]] — 後續:Alpöge 12/7 宣布 abc 與 ERH、OpenAI 12/12 的 Dedekind ERH 證明與 Sutherland 用 Claude Code 檢查
- [[ai-morning-news-daily-2026-12-29-mia]] — 12/29 日報:匿名 GitHub repo `constantterm/gln` 宣稱黎曼猜想證明;README 只寫「可見於 Challenge.lean」,與本篇的 Alpöge 證明是不同事件
- [[mia-2027-predictions-claude-gpt-gemini-20270101]] — Mia 用這件事做對照:不讓查資料時三家仍押黎曼 2027 年前被證明只有 1% 到 2%

## 來源

- 影片:[AI Has Cracked the Riemann Hypothesis: Where Should You Focus(Gary Chen,2026-12)](https://www.youtube.com/watch?v=lAeB3KZljss)(字幕,時間連結見第八節)
- 第八節補充來源:[Quanta:Riemann hypothesis 即時更新頁](https://www.quantamagazine.org/update/169564/)(讀內文:Masullo 940 頁、Vakil 貼文、Radziwiłł 批評)、[IEEE Spectrum:riemann-ai-proof](https://spectrum.ieee.org/riemann-ai-proof)(讀內文)、[Wikipedia:Riemann hypothesis](https://en.wikipedia.org/wiki/Riemann_hypothesis)(零點驗證表)、[explainx.ai 對 Wang 文章的轉述](https://explainx.ai/blog/alexandr-wang-superintelligence-arriving-riemann-hypothesis-essay-november-2026)(二手,未讀 Wang 原文)。TechCrunch 頁面抓取被擋,僅見搜尋摘要,未採為核實依據。
- 影片:[菲爾茲獎得主估2050年,黎曼猜想提早24年(Agent 煉金術士,2026-11-23)](https://www.youtube.com/watch?v=q6SFeJqgkaQ);說明欄列出的資料來源即下列 Lean 聲明與短文。官方 zh-Hant 字幕。
- 影片:[Claude 帮数学家挑战黎曼猜想,陶哲轩也下场了(为什么叫QQ,2026-11-23)](https://www.youtube.com/watch?v=o2U-s57RZso)。⚠️ 該片無官方字幕(僅有燒錄在畫面的少量字幕),逐字稿以 CPU 版 faster-whisper large-v3-turbo 轉錄取得,**非官方字幕**,專有名詞已依校正表處理。
- 一手:[Alpöge 短文(PDF,4 頁)](https://alpo.ge/remark.pdf)、[Lean FRO 與 Mathlib 聯合聲明](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/)、[MIT Sutherland 的 Lean 檢查彙整頁](https://math.mit.edu/~drew/grh/)、[Clay 黎曼猜想頁](https://www.claymath.org/millennium/riemann-hypothesis/)
- 二手:[Aaronson:The stochastic parrots have apparently proved the Riemann Hypothesis](https://scottaaronson.blog/?p=10344)、[Scientific American 報導](https://www.scientificamerican.com/article/anthropic-mathematician-claims-to-prove-riemann-hypothesis-most-famous-problem-in-all-of-math/)
- 未讀:Numberphile〈No More Heroes - Terence Tao Talks to Numberphile About AI〉(https://www.youtube.com/watch?v=bAnwMdfcMVw)、陶哲軒 11/20 部落格、Rubinstein 164 頁工作稿。
- 附註:搜尋另見 Anthropic 研究頁〈riemann zeta〉(https://anthropic.com/research/riemann-zeta),搜尋摘要稱較早有一項「零點落在臨界線比例的下界改進」結果,與本次完整證明是不同事件;我只看到摘要、**未讀內文**,不採信其數字。
- 第九節影片:https://www.youtube.com/watch?v=NOids3JEzGc(Caleb Writes Code;無字幕,Whisper 轉錄)
- 第九節查證:[Wikipedia:Prime number theorem](https://en.wikipedia.org/wiki/Prime_number_theorem)(高斯與 li(x) 史實);表格數值為自行核算
