# AI 開始破解加密了嗎?Anthropic 格密碼論文與 Anthropic×OpenAI 聯合聲明是兩件事(Why QQ、橘鴉)

> 影片:[AI开始破解加密?Anthropic挑战后量子密码,RSA并未被破解](https://youtu.be/VCFqlgm5kZQ)|頻道:Why QQ|2026-12-02|7:50(官方 zh-Hans 字幕,帶時間)
> 同日新聞對照:橘鴉 Juya〈Anthropic 与 OpenAI 发布联合声明称发现密码学底层数学弱点【AI 早报 2026-12-06】〉(`-Ikh1jXZz-s`,3 分鐘;**該片字幕下載遇 HTTP 429 沒取到,本筆記只用說明欄與一手聲明,不引用其逐字稿**)
>
> ⚠️ **最重要的一點:這是兩件不同的事,新聞與傳言常把它們混在一起。**
> ①**11 月 30 日 Anthropic 的四篇格密碼論文**(Why QQ 這支影片講的)——對**結構化格**(Ring-LWE、Module-LWE)提出量子準多項式時間演算法,**漸近結果、對 NIST 標準參數不實用**。
> ②**12 月 5 日 Anthropic 與 OpenAI 聯合聲明**——兩家**各自**在測試未發布模型時發現「網際網路所用部分密碼學」的**其他**弱點,**聲明明寫:與 Anthropic 近期格密碼論文無關、不影響 NIST 後量子標準、對大眾不構成立即威脅**,方法與時間表都不公開。

## 一句話

> **RSA-2048 沒被破**:格密碼論文碰的是下一代(後量子)標準背後的數學,不是今天 HTTPS 的 RSA/橢圓曲線;但**有第二批、未公開細節的弱點**確實存在,且兩家公司已把自家系統遷移後量子密碼的時程**提前到 2027 上半年**。

```mermaid
flowchart TD
    N["傳言:AI 破了網際網路加密"] --> A["11 月 30 日 格密碼四篇論文"]
    N --> B["12 月 5 日 聯合聲明"]
    A --> A1["結構化格的量子準多項式算法"]
    A1 --> A2["對 ML-KEM 與 ML-DSA 標準參數不實用"]
    B --> B1["兩家各自發現其他密碼學弱點"]
    B1 --> B2["聲明稱:不影響 NIST 後量子標準、與格論文無關"]
    A2 --> C["結論:RSA-2048 未破 但遷移要加速"]
    B2 --> C
```

## 0. 核實總表

| 說法 | 判定 | 依據 |
|---|---|---|
| 11/30 Anthropic 發布四篇格密碼論文,由未公開的 Claude 模型協助發現 | ✅ | `anthropics/formal-math` 的 `lattices/` README:四篇論文、「結果由內部研究用 Claude 模型發現,形式化由 AI 模型撰寫」;論文標題含〈Galactic quasi-polynomial quantum algorithms for integral and module lattices〉 |
| 新算法是量子準多項式時間,針對特定版本的 Ring-LWE 與 Module-LWE | ✅ | README 同上:「one quantum program solves search Module-LWE in quasi-polynomial time, for every fixed rank, all large degrees」(對固定秩、足夠大的次數) |
| 對 ML-KEM、ML-DSA 的標準參數不實用 | ✅ | README 明寫:「The results are asymptotic, and the algorithms are not practical for the parameter sets of ML-KEM and ML-DSA」 |
| NIST 把 n 固定在 256,安全等級靠增加 k | ✅ 與我所知一致(FIPS 203/204 的環維度 256),⚠️ 本次未重讀 NIST 文件 | 影片轉述獨立評估小組 CIRG 的解釋;**CIRG 聲明原文我沒讀到**,僅在二手報導看到其結論 |
| 「給攻擊者 2 的 1000 次方次量子操作也不夠打最小參數集」「差了兩百多個數量級」 | ❓ 未能核實 | CIRG 的估算,二手轉述;此處的比較是「量子操作數 vs 宇宙原子數 10 的 80 次方」,是**說明規模的比喻**,不是嚴格的安全邊界 |
| 另三篇論文研究格問題之間的歸約,反而增強對非結構化格的信心 | ⚠️ 部分核實 | README:論文 2–4 的主題確是歸約與公鑰加密構造(「Approximate search SVP reduces to SIS and SIVP…」「Public-key encryption from GapSVP」);**「增強信心」是 Anthropic 與 CIRG 的判斷**,我沒讀論文本身 |
| 附 Lean 4 形式化證明,可由機器逐行檢查 | ✅ | README:132 個主要陳述、190 個細節陳述、需信任的只有「陳述與定義」與檢查器;`lake build` 約需一小時以上、12 GB 記憶體 |
| 「AI 破解了 RSA-2048」 | ❌ 假 | 聯合聲明與格論文都不涉及 RSA;影片也明說 |
| 聯合聲明(12/5):兩家各自發現密碼學弱點,與格論文無關,不影響 NIST 後量子標準 | ✅ | Anthropic 與 OpenAI 官網同文:「weaknesses in the underlying mathematics and have always existed…unrelated to Anthropic's recent papers on lattice cryptography」 |
| 兩家把自家系統遷移後量子密碼的時程提前到 2027 上半年 | ✅ | 聯合聲明原文:from several years out to the first half of 2027,critical systems finishing earlier |
| 政府已在 12/2 公告提及這些發現 | ⚠️ 聲明自述 | 聯合聲明連到「December 2 announcement」;**我沒打開該政府公告**,另 OpenAI 有 12/2 的〈Joint statement on transition to post-quantum cryptography〉,我嘗試抓取未成功 |

## 1. 影片的白話講解([0:22 起](https://youtu.be/VCFqlgm5kZQ?t=12))

- **開場**([0:03 起](https://youtu.be/VCFqlgm5kZQ?t=0)–[0:19 起](https://youtu.be/VCFqlgm5kZQ?t=9)):傳言說 RSA-2048 失手,結論是假的;銀行 App、聊天紀錄、比特幣錢包今天都好好的。
- **HTTPS 怎麼運作**([0:46 起](https://youtu.be/VCFqlgm5kZQ?t=36)–[1:07 起](https://youtu.be/VCFqlgm5kZQ?t=57)):設備與伺服器先在公開網路商量出共享密鑰,之後網頁與影片資料用 AES 這類對稱加密傳輸。
- **兩項 NIST 後量子標準**([1:07 起](https://youtu.be/VCFqlgm5kZQ?t=57)–[1:42 起](https://youtu.be/VCFqlgm5kZQ?t=92)):ML-KEM(FIPS 203)做**密鑰封裝**;ML-DSA(FIPS 204)做**數位簽章**,確認網站身分與檔案未被竄改。
- **為什麼要換**([1:53 起](https://youtu.be/VCFqlgm5kZQ?t=103)–[2:16 起](https://youtu.be/VCFqlgm5kZQ?t=126)):RSA 與橢圓曲線靠「經典電腦算不動大整數分解」,量子電腦跑 Shor 演算法就能快速解開。
- **後量子密碼不需要量子電腦**([2:19 起](https://youtu.be/VCFqlgm5kZQ?t=129)–[2:32 起](https://youtu.be/VCFqlgm5kZQ?t=142)):它今天就跑在普通手機與 CPU 上,只是換了一類數學難題;最核心的是**格密碼**([2:33 起](https://youtu.be/VCFqlgm5kZQ?t=143))。
- **格與 LWE**([2:37 起](https://youtu.be/VCFqlgm5kZQ?t=147)–[3:34 起](https://youtu.be/VCFqlgm5kZQ?t=204)):二維格是兩條基底向量整數組合鋪出的點陣,找最近點一眼可見,維度拉到幾百維就算不動;ML-KEM 靠 **LWE(帶誤差學習)**:`A·s + e = b`,公開 A 與 b,秘密 s 藏在噪聲 e 裡;ML-KEM 押的是進階版 **Module-LWE**([3:34 起](https://youtu.be/VCFqlgm5kZQ?t=204))。
- **Claude 找到的東西**([3:40 起](https://youtu.be/VCFqlgm5kZQ?t=210)–[4:38 起](https://youtu.be/VCFqlgm5kZQ?t=268)):針對特定版本的 Ring-LWE/Module-LWE 的**量子準多項式時間**算法。準多項式介於多項式(密碼就廢了)與指數(密碼學家最放心)之間,固定秩時約 `n^O(log n)`。
- **為什麼標準暫時安全**([4:43 起](https://youtu.be/VCFqlgm5kZQ?t=273)–[5:37 起](https://youtu.be/VCFqlgm5kZQ?t=327)):Module-LWE 有維度 n 與模塊數 k(秩);新算法的優勢主要靠 **n 變大**才出現,而 NIST 把 **n 固定在 256**、靠增加 k 提高安全等級,兩者方向錯開。
- **影響範圍**([5:45 起](https://youtu.be/VCFqlgm5kZQ?t=335)–[6:13 起](https://youtu.be/VCFqlgm5kZQ?t=363)):RSA-2048、比特幣簽章、現行 HTTPS 底層是另一套數學,與這次研究無直接關係;Anthropic 自己試過往實際攻擊推也沒形成實用威脅。
- **兩個被忽略的細節**([6:23 起](https://youtu.be/VCFqlgm5kZQ?t=373)–[7:03 起](https://youtu.be/VCFqlgm5kZQ?t=413)):一口氣發了**四篇**,只有第一篇敲了結構化格的警鐘,另三篇研究歸約;論文附 **Lean 4 形式化證明**,但 Lean 只檢查數學推導,**管不了硬體成本與現實部署**。
- **建議**([7:03 起](https://youtu.be/VCFqlgm5kZQ?t=413)–[7:35 起](https://youtu.be/VCFqlgm5kZQ?t=445)):後量子遷移照常推進、資源允許選最高安全等級、用不同數學基礎做混合方案、保留**演算法敏捷性**(加密模組解耦),並盤點專案用了哪些公鑰演算法。

## 2. 我補的:聯合聲明講了什麼、沒講什麼

- **講了**:弱點在底層數學、「一直都存在」、已回報美國政府並諮詢該揭露什麼、何時揭露;兩家限制了存取、加強最強模型的安全、**不公布方法與確切發現時間**;兩家也加強商用與內部模型的防護,避免模型協助開發對廣泛使用密碼學的新攻擊。
- **引用 Goldwasser**:聲明引 Turing 獎得主 Shafi Goldwasser 本週文章,主張「放慢合法研究不會阻止對手做出類似發現」。
- **沒講**:受影響的是哪些演算法、嚴重度如何、是否影響 RSA 或橢圓曲線。**所以「RSA-2048 沒被破」只能說「格論文沒破」;對聯合聲明裡的未公開弱點,公開資訊不足以排除或確認**。這是我與影片不同的謹慎處:影片的「結論是假的」是針對格論文那條傳言。
- **橘鴉 Juya 對照**:當日早報說明欄第一條(章節 00:08)就是該聯合聲明,並附 Anthropic 與 OpenAI 兩個官方連結。

## 3. 我的判斷

| 觀點 | 說明 |
|---|---|
| 要把兩條新聞分開看 | 格論文是「已公開、可驗證(Lean)、對標準不實用」;聯合聲明是「未公開、不可驗證、官方稱無立即威脅」,信任基礎不同 |
| 「加速遷移」比「恐慌」重要 | 兩家都把自家系統遷移提前到 2027 上半年,是最具體的行動訊號 |
| 形式化驗證的價值與限制 | Lean 保證「證明對」,不保證「這個攻擊能不能在真實硬體上跑」;反之,「對標準不實用」也不等於永遠安全,因為漸近結果可能被後續研究壓低 |
| 開發者能做的 | 盤點公鑰演算法、設計可替換的加密層、關注混合方案,別等標準被打破才動 |

## 應用案例

### 案例 1|盤點自家系統用了哪些公鑰演算法
- 列出 TLS 版本、憑證簽章演算法、SSH 金鑰類型、JWT 簽章演算法、資料庫與備份的加密;標出哪些依賴 RSA 或橢圓曲線,作為遷移清單。

### 案例 2|設計演算法敏捷性
- 把加密呼叫收進單一模組,演算法名稱走設定檔而非寫死;將來換成 ML-KEM 或混合方案時不必重寫業務邏輯。

### 案例 3|遇到「AI 破解了 X」類傳言
- 先問:是哪個演算法?是漸近結果還是真實參數?有沒有一手論文或官方聲明?是否與另一條新聞混在一起?

## 相關筆記

- [[encrypted-reasoning-traces-portable-key-flaw]]:另一個密碼學與 AI 安全的案例
- [[flashprove-zk-proof-of-model-identity-api-gateway]]:密碼學技術用於驗證模型身分
- [[gpt-6-astra-token-efficiency-and-harness]]:同期前沿模型與其安全取向的背景

## 來源

- 影片:[https://youtu.be/VCFqlgm5kZQ](https://youtu.be/VCFqlgm5kZQ)(Why QQ,2026-12-02,官方 zh-Hans 字幕;說明欄附 `anthropics/formal-math/tree/main/lattices`)
- 對照新聞:橘鴉 Juya 早報 `-Ikh1jXZz-s`(2026-12-06),說明欄列出該聯合聲明的 Anthropic 與 OpenAI 官方連結
- [Anthropic:Joint statement from Anthropic and OpenAI on recent advances in cryptography(2026-12-05)](https://anthropic.com/news/joint-statement-cryptography)
- [OpenAI:Joint statement from OpenAI and Anthropic on recent advances in cryptography(2026-12-05)](https://openai.com/index/joint-statement-recent-advances-cryptography/)
- [GitHub:anthropics/formal-math(lattices/)](https://github.com/anthropics/formal-math/tree/main/lattices)(讀根 README 與 `lattices/README.md`;Apache-2.0,約 2,122 星;**未讀四篇論文 PDF 與 Lean 原始碼**)
- 二手報導(僅用於 CIRG 結論,未讀全文):[Quantum Computing Report](https://quantumcomputingreport.com/anthropic-publishes-ai-discovered-quasi-polynomial-quantum-algorithm-for-structured-lattices/)、[DataCamp](https://www.datacamp.com/blog/anthropic-post-quantum-cryptography-breakthrough)
