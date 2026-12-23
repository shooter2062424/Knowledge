# AI 開始破解加密了嗎?Anthropic 格密碼論文與 Anthropic×OpenAI 聯合聲明是兩件事(Why QQ、橘鴉)

> 影片:[AI开始破解加密?Anthropic挑战后量子密码,RSA并未被破解](https://youtu.be/VCFqlgm5kZQ)|頻道:Why QQ|2026-12-02|7:50(官方 zh-Hans 字幕,帶時間)
> 同日新聞對照:橘鴉 Juya〈Anthropic 与 OpenAI 发布联合声明称发现密码学底层数学弱点【AI 早报 2026-12-06】〉(`-Ikh1jXZz-s`,3 分鐘;**該片字幕下載遇 HTTP 429 沒取到,本筆記只用說明欄與一手聲明,不引用其逐字稿**)
>
> 2026-12-10 增補第 4 節:第二波工程動作(Cloudflare 2027、Chrome 2027-03-15、Google CA、NSA),併入 Why QQ `xUqhgG2zflE`(Whisper)與 Caleb Writes Code `rUmQxcWlpBk`(自動字幕;含 Micro Center 贊助段)。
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

## 4. 2026-12-10 增補:第二波「工程動作」——Cloudflare、Chrome、Google CA 與 NSA(Why QQ 第二支 + Caleb Writes Code)

> 兩支新片:Why QQ〈AI还没破解密码,Google和Cloudflare为什么急着换锁?〉([`xUqhgG2zflE`](https://www.youtube.com/watch?v=xUqhgG2zflE),10:39,**無字幕,Whisper large-v3-turbo 轉錄 270 段,非官方字幕**)與 Caleb Writes Code〈AI is coming after RSA, ECC, PQC..?〉([`rUmQxcWlpBk`](https://www.youtube.com/watch?v=rUmQxcWlpBk),約 8:40,YouTube 自動英文字幕)。⚠️ **Caleb 片中 [4:24](https://www.youtube.com/watch?v=rUmQxcWlpBk&t=254s) 起約 1 分鐘是 Micro Center 贊助段(推 DGX Spark、RTX 5000),與主題無關。**
> 這兩支講的是上面「兩件事」之後的**第三層:各家的遷移時間表**。我讀了 Cloudflare 官方部落格、Google Trust Services(GTS)12/3 公告頁、Chrome 計畫的報導內文與 CSO Online 對 NSA 公告的整理。**沒讀到**:NSA/CISA/ONCD 聯合聲明與 NSA 公告「Immediate Actions to Push Toward Post-Quantum」原文、Reuters 原文(只見多家轉述)、Chrome Root Program 原始公告(只讀二手內文)。

### 4.1 時間順序(依我讀到的來源)

| 日期 | 事件 | 依據 |
|---|---|---|
| 12/2 | NSA、CISA、ONCD 聯合聲明:新發現「影響部分現用密碼學」,但「不構成立即且廣泛的威脅」;NSA 另發公告要求加速遷移 | CSO Online 內文與 Cloudflare 引文 ✅(二手轉述,未讀原文) |
| 12/2 之隔日 | Cloudflare〈Project Quantum Leap〉:全面後量子由 2029 提前到 2027 | Cloudflare 官方部落格 ✅ |
| 12/3 | GTS 公告(12/7 更新)、Chrome 宣布 P-256 CA 金鑰 2027-03-15 起不再信任 | Google 開發者頁 ✅、HelpNetSecurity 內文 ✅ |
| 12/5 | Anthropic × OpenAI 聯合聲明(見第 2 節) | 官方 ✅ |
| 12/6 | Reuters:NSA 考慮對 AI 密碼學研究加管制(許可證等) | 多家轉述,**未讀原文** |

### 4.2 逐項核對 Why QQ 第二支

| 影片說法 | 時間 | 判定 | 依據 |
|---|---|---|---|
| 官方文字沒點名是哪種演算法 | [1:16](https://www.youtube.com/watch?v=xUqhgG2zflE&t=66s) | ✅ | CSO Online:NSA 未點名公司與演算法 |
| P-256 是手機、金融閘道與網站憑證大量使用的曲線 | [1:29](https://www.youtube.com/watch?v=xUqhgG2zflE&t=79s) | ✅ 通說 | 本篇未另讀 NIST |
| 兩家聲明「沒有宣布 P-256 已被攻破」 | [2:05](https://www.youtube.com/watch?v=xUqhgG2zflE&t=115s) | ✅ | 聯合聲明也沒點名;⚠️ 但見 4.4 的 Valsorda 推測 |
| 美國聯邦標準機構的抗量子標準不受影響 | [2:35](https://www.youtube.com/watch?v=xUqhgG2zflE&t=145s) | ✅ | 第 0 節:聯合聲明寫與格論文無關、不影響後量子標準 |
| 某大型網路服務商把全面抗量子由 2029 提前到 2027 | [2:42](https://www.youtube.com/watch?v=xUqhgG2zflE&t=152s) | ✅ | 影片沒說名字;**就是 Cloudflare**:部落格寫「earlier this year we announced fully post-quantum by 2029,accelerating to 2027」,並稱瀏覽器產生的連線 73% 已是後量子加密 |
| Google 憑證機構暫停簽發橢圓曲線憑證,**「未來 90 天內」吊銷全部 P-256 中間憑證** | [2:49](https://www.youtube.com/watch?v=xUqhgG2zflE&t=159s) | ⚠️ **需修正** | GTS 公告原文:「may **temporarily** stop ECDSA issuance」(是「可能暫停」,不是已停)、「revoke all P-256 intermediates **on or before March 15, 2027**」。12/3→3/15 共 102 天,**一手來源沒有「90 天」** |
| Chrome 2027-03-15 起不信任 CA 金鑰為 P-256 的憑證鏈 | [2:58](https://www.youtube.com/watch?v=xUqhgG2zflE&t=168s) | ✅ | HelpNetSecurity 內文:3/15 起顯示整頁警告;條件在**鏈上的 CA 金鑰**,網站自己的葉憑證用 P-256 不受影響([3:07](https://www.youtube.com/watch?v=xUqhgG2zflE&t=177s) 影片也講對了) |
| 先囤積、後解密(harvest now, decrypt later) | [4:57](https://www.youtube.com/watch?v=xUqhgG2zflE&t=287s) | ✅ 通說 | 影片用的是概念性說明 |
| Reuters:情報機構考慮對 AI 密碼學研究更嚴限制、可能要安全許可 | [7:09](https://www.youtube.com/watch?v=xUqhgG2zflE&t=419s) | ⚠️ 部分核實 | 多家轉述一致,但**消息來源匿名、NSA 未證實**,且 Reuters 自己說不清怎麼執行 |
| 聯合聲明引 Goldwasser:放慢合法研究擋不住對手 | [7:23](https://www.youtube.com/watch?v=xUqhgG2zflE&t=433s) | ✅ | 第 2 節已核實 |
| 1990 年代密碼戰爭、把加密原始碼印成書 | [7:42](https://www.youtube.com/watch?v=xUqhgG2zflE&t=452s) | ✅ 通說 | 指 PGP 原始碼出版事件,未另讀 |
| 格密碼金鑰與簽章動輒上千位元組,握手變大 | [6:21](https://www.youtube.com/watch?v=xUqhgG2zflE&t=371s) | ✅ 合理 | 方向正確;本篇未量測具體大小 |
| 三件事:加密資產盤點、密碼敏捷性、開混合抗量子金鑰交換 | [9:34](https://www.youtube.com/watch?v=xUqhgG2zflE&t=564s) | ✅ 建議合理 | 見 4.5 |

**Whisper 校正(推定,依上下文與畫面常識):**「PR56」→ P-256([2:05](https://www.youtube.com/watch?v=xUqhgG2zflE&t=115s));「椭圆区线」→ 橢圓曲線;「正折算」疑為「正向計算」([1:38](https://www.youtube.com/watch?v=xUqhgG2zflE&t=88s));「数学股价」→ 數學架構([5:51](https://www.youtube.com/watch?v=xUqhgG2zflE&t=341s));「压策」→ 壓測([10:02](https://www.youtube.com/watch?v=xUqhgG2zflE&t=592s));「教验」→ 校驗([4:33](https://www.youtube.com/watch?v=xUqhgG2zflE&t=263s));「哥德瓦瑟」→ Goldwasser。

### 4.3 Caleb 那支新增的點

| 說法 | 時間 | 判定 |
|---|---|---|
| 安全來自「公開的方法、受限的算力」,不是靠隱藏演算法 | [2:01](https://www.youtube.com/watch?v=rUmQxcWlpBk&t=111s) | ✅ Kerckhoffs 原則的白話 |
| 「RSA 2048 被破解」是謠言,連 Elon Musk 都在放大恐慌 | [3:36](https://www.youtube.com/watch?v=rUmQxcWlpBk&t=206s) | RSA 謠言 ✅ 已在第 0 節駁斥;Musk 是否發言 ❓ 我沒查證 |
| NSA 發公告,稱前沿 AI 公司揭露了影響部分系統的發現 | [5:46](https://www.youtube.com/watch?v=rUmQxcWlpBk&t=336s) | ✅ CSO Online 內文 |
| NSA 據報要求前沿實驗室暫停密碼學研究 | [6:18](https://www.youtube.com/watch?v=rUmQxcWlpBk&t=368s) | ⚠️ 轉述 Reuters;各家對「哪幾家實驗室」說法不一 |
| 兩家回報政府,並因此成立獨立小組 CIRG | [7:56](https://www.youtube.com/watch?v=rUmQxcWlpBk&t=466s) | ❓ 與第 0 節相同,**CIRG 原文未讀到**;我這次搜尋也沒找到獨立來源 |
| 結論:RSA 2048「目前」沒事,但該加速遷移、做敏捷系統 | [8:12](https://www.youtube.com/watch?v=rUmQxcWlpBk&t=482s) | ✅ 與官方措辭一致 |

### 4.4 兩支片都沒講、但值得知道的一個推測(⚠️ 非官方)

CSO Online 內文:NSA 的公告〈Immediate Actions to Push Toward Post-Quantum〉要求清查「**P-384 或 P-521 以外的橢圓曲線**(ECDH、ECDSA、EdDSA)」。密碼學家 **Filippo Valsorda** 在部落格解讀:這等於把 P-256、X25519、Ed25519 這些 256 位元曲線全列進去,並推測 AI 公司揭露的可能是**不需量子電腦、在傳統電腦上就能做的攻擊**。**NSA 沒有證實這個解讀**;我也沒讀到 Valsorda 原文,只是轉述。它與 Chrome 只針對「P-256 CA 金鑰」、GTS 要把中間憑證換成 P-384 以上的動作**方向一致**,但**一致不等於證實**:改動也可能只是保守的風險管理。

### 4.5 應用案例:盤點自己網站的憑證鏈有沒有 P-256 的 CA

Chrome 規則看的是**鏈上的 CA 金鑰**。我用本機 OpenSSL 3.2.1 實測(2026-12-10):

```bash
openssl s_client -connect cloudflare.com:443 -servername cloudflare.com -showcerts </dev/null \
  | awk '/BEGIN CERT/{n++} n{print > "cert" n ".pem"}'
for f in cert*.pem; do
  openssl x509 -in "$f" -noout -subject -text | grep -E "subject=|Public-Key"
done
```

實測結果(兩個站):

| 站台 | 葉憑證 | 中間 CA | 根 |
|---|---|---|---|
| cloudflare.com | EC 256 bit | **Google Trust Services WE1,EC 256 bit** | GTS Root R4,EC 384 bit |
| www.google.com | EC 256 bit | **GTS WE2,EC 256 bit** | GTS Root R4,EC 384 bit |

所以這兩條鏈在 2027-03-15 前都會有「中間 CA 為 P-256」的狀況,**要靠 CA 換發新中間憑證**,站長自己沒有動作空間,但要確保:①不要把中間憑證**釘死**(GTS 公告也建議不要 pin 中間憑證);②用 ACME 自動換證;③老舊客戶端、韌體要能接受 P-384 或 RSA 鏈。⚠️ 這是我的實測與解讀,**不代表兩個網站會出問題**——CA 會在期限前換發。

- **企業資安盤點**:把「憑證鏈 CA 金鑰類型」加入資產清單,而非只看網站葉憑證。
- **看到「X 天內全部作廢」類消息**:去讀 CA 官方公告原文(本例影片的「90 天」在原文是「3/15 以前」),日期差 12 天就可能決定換證排程。
- **對外溝通**:分開說「官方已證實(時間表、日期)」與「社群推測(哪條曲線被打)」,避免把 Valsorda 的推測說成事實。

## 5. 2026-12-23 增補:從凱撒密碼到這次風波的入門版(轩辕的编程宇宙)

> 影片:[密码学到底出什么事儿了？AI真的攻破加密算法了吗？](https://www.youtube.com/watch?v=ApTT9Eg2nlY)(2026-12-06,11:14;無字幕,**Whisper 轉錄、非官方字幕**)。⚠️ 說明欄推作者自家動畫製作網站(svganimate.ai)與「同款風格復刻工具」,屬自我推廣。⚠️ 非投資建議(片中提到比特幣與量子概念股漲跌)。

事件本身前面四節已核實,這支的價值是**給非密碼學背景的人一條完整的理解路徑**:

| 主題 | 白話講法 | 時間 |
|---|---|---|
| 對稱加密 | 凱撒密碼到 AES:加解密同一把鑰匙,難題是鑰匙怎麼交給對方 | [0:26](https://www.youtube.com/watch?v=ApTT9Eg2nlY&t=16s)–[1:12](https://www.youtube.com/watch?v=ApTT9Eg2nlY&t=62s) |
| 非對稱加密 | 公開發掛鎖(公鑰),只有自己有鑰匙(私鑰) | [1:18](https://www.youtube.com/watch?v=ApTT9Eg2nlY&t=68s) |
| RSA | 61 × 53 = 3233 容易,由 3233 拆回去難;實際用的質數各三百多位 | [1:55](https://www.youtube.com/watch?v=ApTT9Eg2nlY&t=105s) |
| 橢圓曲線 | 從起點 G 跳 K 次到 P,知道 G 和 P 難反推 K;256 位元約等於 RSA 3072 位元 | [3:07](https://www.youtube.com/watch?v=ApTT9Eg2nlY&t=177s) |
| Shor 演算法 | 兩種難題都藏著週期規律,量子電腦擅長找週期 | [3:59](https://www.youtube.com/watch?v=ApTT9Eg2nlY&t=229s) |
| 先存後解 | 今天解不開的密文先囤起來,需長期保密的資料有實際風險 | [4:50](https://www.youtube.com/watch?v=ApTT9Eg2nlY&t=280s) |
| 格密碼 | 幾百維、故意扭歪的點陣裡找最近點,再加噪聲 | [5:21](https://www.youtube.com/watch?v=ApTT9Eg2nlY&t=311s) |

```mermaid
flowchart LR
    A["對稱加密 AES"] -->|"鑰匙怎麼傳"| B["非對稱:RSA 與橢圓曲線"]
    B -->|"量子電腦 Shor"| C["後量子密碼:格"]
```

### 逐項核對本支新增的說法

| 說法 | 時間 | 判定 |
|---|---|---|
| 破解用的量子位元最新理論估算是 10 萬量級 | [4:44](https://www.youtube.com/watch?v=ApTT9Eg2nlY&t=274s) | ✅ 但要加條件:Iceberg Quantum〈Pinnacle Architecture〉([arXiv 2602.11457](https://arxiv.org/abs/2602.11457),讀摘要)稱 RSA-2048 可用**不到 10 萬個實體量子位元**,前提是錯誤率 10⁻³、碼週期 1 µs、反應時間 10 µs,並用 QLDPC 碼;是理論架構,硬體還做不到 |
| NSA 要清查的全是橢圓曲線,RSA 只要金鑰夠長仍在過渡方案裡 | [6:50](https://www.youtube.com/watch?v=ApTT9Eg2nlY&t=400s) | ⚠️ 部分核實:二手整理稱清查 P-384 / P-521 以外的橢圓曲線,根憑證以 RSA 3072 或 P-384 為基準(見 4.4);**NSA 原文仍未讀** |
| 12/3 沉睡 17 年的比特幣地址被啟動,市場恐慌 | [8:00](https://www.youtube.com/watch?v=ApTT9Eg2nlY&t=470s) | ⚠️ 事件屬實、解讀要小心(見下) |
| 量子概念股大漲 | [8:16](https://www.youtube.com/watch?v=ApTT9Eg2nlY&t=486s) | ❓ 未查行情 |
| 「AI 公司可能有炒作成分」 | [8:57](https://www.youtube.com/watch?v=ApTT9Eg2nlY&t=527s) | 作者個人判斷;聲明方法不公開,外界無法驗證也無法否定 |

**比特幣地址那件事**:[Cryptonomist 12/8 整理 Galaxy 與 Kairos 的鏈上分析](https://en.cryptonomist.ch/2026/12/08/dormant-bitcoin-movement/):一個早期礦工相關錢包自 12/2 起移出約 15,400 BTC;Kairos 追蹤到 12/3 起 43,079 BTC 的休眠幣移動,只有 9.7% 進交易所,分析者認為是**把舊式 P2PK 地址(公鑰裸露)搬到 SegWit / 多簽**的保管升級,**沒有任何密碼被破解的證據**。影片用「被啟動」帶出「是不是被破解了」的疑問,讀者要知道移動比特幣本來就可能是持有人自己的操作。

### 增補的應用案例:跟家人解釋「我的錢包還安全嗎」

用三句話:①這次聲明沒有說哪個演算法被打穿,也沒有證據有人拿到私鑰;②公鑰已經公開在鏈上的舊地址,在未來量子電腦出現時風險較高,把資產換到新型地址是合理的預防(照官方錢包的流程做,不要點來路不明的「遷移工具」連結);③任何要你輸入助記詞「升級抗量子」的訊息都是詐騙。

**Whisper 校正**:「轩源」= 軒轅(作者);「蘿三位」→ 挪三位;「Peter Shaw」→ Peter Shor;「火源曲線」→ 橢圓曲線;「隔密碼」→ 格密碼;「泥山對樹」→ 離散對數;「後量子」的 PQC 第一批標準 2024 年發布([5:08](https://www.youtube.com/watch?v=ApTT9Eg2nlY&t=298s),即 FIPS 203–205)。

---

## 6. 2026-12-23 增補:AI 這幾個月到底撬開了哪幾把鎖(Mia 码上 AI)

> 影片:[AI 真的破解了加密吗?到底撬开的是哪把锁](https://www.youtube.com/watch?v=uneLaGsn0L8)(Mia 码上 AI,2026-12-16,12:31;無字幕,**CPU 版 Whisper 轉錄、非官方字幕**)。⚠️ 頻道自我推廣(訂閱)。⚠️ 片中提到比特幣行情,非投資建議。

這支的增量是**按時間把各家成果分級**:撬開的多半是「還在比賽的新方案」或「早就淘汰的舊鑰匙」,衝著現行後量子標準的那一下不實用,真正讓人不安的是一把未公開名稱的現役公鑰。

```mermaid
flowchart LR
    A["候選中的新簽章 HAWK"] --> A1["金鑰被實際算出,團隊退賽"]
    B["已淘汰的 RSA-1024"] --> B1["同一招跑得更省"]
    C["舊參賽方案與 ARADI"] --> C1["拆開或推進輪數"]
    D["6 輪 Keccak 挑戰題"] --> D1["找到碰撞"]
    E["ML-KEM 背後的格"] --> E1["漸近結果,參數上不實用"]
    F["現役公鑰密碼"] --> F1["聲明有弱點,未公開是哪個"]
```

### 6.1 逐項核實

| 主張 | 時間 | 查到什麼 | 判定 |
|---|---|---|---|
| Claude 在測試用小參數上算出 HAWK 金鑰,次日團隊退賽 | [4:38](https://www.youtube.com/watch?v=uneLaGsn0L8&t=268s) | [Anthropic 研究文](https://www.anthropic.com/research/discovering-cryptographic-weaknesses)(2026-07-28):HAWK-256 完整金鑰恢復的預期成本 2^64 降到實際展示的 2^38,約 60 小時、約 10 萬美元 API 費;[hawk-sign.info](https://hawk-sign.info/) 記 7/29 自 NIST 額外簽章徵選撤回 | ✅;⚠️ 耗時說法以 60 小時(研究過程)為準,「幾小時」指的應是最後的計算,未能核實 |
| 同一篇另有 AES 成果 | 影片未提 | 7 輪 AES-128 中間相遇攻擊快 200 到 800 倍;**完整 AES 未被破** | ⭐ 影片沒講 |
| DeepMind 兩個 agent 重跑 RSA-1024 因數分解攻擊,算力省七成多,研究員只發約 20 則訊息 | [5:00](https://www.youtube.com/watch?v=uneLaGsn0L8&t=290s) | [PostQuantum 整理](https://postquantum.com/security-pqc/deepmind-rsa-1024-attacks/)(2026-11-06,二手):391 對約 1,380 CPU 核心年,約省 72%;不到 4 天;理論上約 1,600 倍的版本沒有實跑 | ✅(二手) |
| MiniMax 11/20 一口氣公布 8 項成果 | [5:25](https://www.youtube.com/watch?v=uneLaGsn0L8&t=315s) | [MiniMax 官方文](https://www.minimax.io/blog/practical-cryptanalysis-with-minimaxs-latest-internal-model):多個舊 PQC 參賽方案秒級拆解、SBC-VOLE 金鑰恢復、ARADI 由 5 輪推到 8 輪、HAWK 安全位元降 9.3 到 23.8 | ✅(公司自述) |
| NSA 2024 年發布的「RRD」 | [5:38](https://www.youtube.com/watch?v=uneLaGsn0L8&t=328s) | 正確名稱是 **ARADI**(Whisper 誤聽);只推進到 8 輪,未完整破解 | ✅ |
| 王小雲團隊用多家模型、不到 1,000 美元解開 2011 年的挑戰題 | [5:48](https://www.youtube.com/watch?v=uneLaGsn0L8&t=338s) | [鳳凰網科技](https://tech.ifeng.com/c/8yJJ8dItJPJ)(2026-11-24):清華、紐創信安、山東大學的「天問」agent,解的是 Crunchy 競賽的 **6 輪 Keccak[r=640,c=160] 碰撞**;1,000 美元指 LLM 推理費,不含算力叢集 | ⚠️ 需加條件:是減輪版挑戰,SHA-3 沒事 |
| 格攻擊第一步要約 2^840 個量子態 | [6:26](https://www.youtube.com/watch?v=uneLaGsn0L8&t=376s) | 本次沒讀到論文中的這個數字 | ❓ |
| Chrome 2027-03-15 起不認 P-256 的 CA,約四分之一憑證受影響 | [7:33](https://www.youtube.com/watch?v=uneLaGsn0L8&t=443s) | 日期見第 4 節;受影響比例本次未讀原文 | ✅日期 / ❓比例 |
| Cloudflare:73% 瀏覽器連線已是後量子 | [4:11](https://www.youtube.com/watch?v=uneLaGsn0L8&t=241s) | 見第 4 節 | ✅ |
| iOS 26 預設帶混合金鑰交換 | [4:09](https://www.youtube.com/watch?v=uneLaGsn0L8&t=239s) | 只看到 Apple 支援文件的搜尋摘要(X25519MLKEM768) | ❓ |
| 比特幣同日跌 12% | [0:13](https://www.youtube.com/watch?v=uneLaGsn0L8&t=3s) | 搜尋摘要寫最多 14%,未讀原文 | ❓ |

### 6.2 三個值得留下的觀念

- **混合模式:** 現行瀏覽器是傳統橢圓曲線加 ML-KEM 兩把鎖一起上,其中一把被打穿,連線仍有另一把([9:22](https://www.youtube.com/watch?v=uneLaGsn0L8&t=552s))。
- **Mosca 的保密期判斷:** 資料需要保密的年數,加上換鎖要花的年數,若超過可用量子電腦出現的時間,現在就有風險。影片只講了保密年數這一半([9:59](https://www.youtube.com/watch?v=uneLaGsn0L8&t=589s))。
- **不用做的事:** 這次事件與密碼外洩無關,不需要因此改密碼;該做的是更新系統與淘汰收不到更新的舊裝置([9:24](https://www.youtube.com/watch?v=uneLaGsn0L8&t=554s)、[10:30](https://www.youtube.com/watch?v=uneLaGsn0L8&t=620s))。帳號防護見 [[authentication-oauth-api-key-password-hash-session-jwt-caleb]]。

## 應用案例

### 案例 1|盤點自家系統用了哪些公鑰演算法
- 列出 TLS 版本、憑證簽章演算法、SSH 金鑰類型、JWT 簽章演算法、資料庫與備份的加密;標出哪些依賴 RSA 或橢圓曲線,作為遷移清單。

### 案例 2|設計演算法敏捷性
- 把加密呼叫收進單一模組,演算法名稱走設定檔而非寫死;將來換成 ML-KEM 或混合方案時不必重寫業務邏輯。

### 案例 3|遇到「AI 破解了 X」類傳言
- 先問:是哪個演算法?是漸近結果還是真實參數?有沒有一手論文或官方聲明?是否與另一條新聞混在一起?

## 相關筆記

- [[authentication-oauth-api-key-password-hash-session-jwt-caleb]]:同樣是「鎖」,但講日常帳號的登入防護
- [[mia-ai-daily-2026-12-09-claude-cryptanalysis-ban-dwarf-planet-knuth-nemesiis]] — 後續:Anthropic 12/8 起禁止用 Claude 研究破解廣泛使用的密碼,與 Grubbs 的反對文
- [[encrypted-reasoning-traces-portable-key-flaw]]:另一個密碼學與 AI 安全的案例
- [[flashprove-zk-proof-of-model-identity-api-gateway]]:密碼學技術用於驗證模型身分
- [[gpt-6-astra-token-efficiency-and-harness]]:同期前沿模型與其安全取向的背景
- [[ai-morning-news-weekly-2026-12-10-to-12-14-juya]]:後續:密碼學界聯名要求開放受防護的前沿模型存取

## 來源

- 第 4 節影片:[AI还没破解密码,Google和Cloudflare为什么急着换锁?(Why QQ,2026-12,Whisper 轉錄)](https://www.youtube.com/watch?v=xUqhgG2zflE)、[AI is coming after RSA, ECC, PQC..?(Caleb Writes Code,2026-12,自動英文字幕)](https://www.youtube.com/watch?v=rUmQxcWlpBk)
- 第 4 節一手與內文來源:[Cloudflare:Project Quantum Leap](https://blog.cloudflare.com/project-quantum-leap/)(讀內文)、[Google Trust Services:December 2026 Issuing CA Defaults](https://developers.google.com/public-key-infrastructure/updates/december2026-issuing-ca-defaults)(讀內文)、[Help Net Security:Chrome 2027 年 3 月憑證變更](https://helpnetsecurity.com/2026/12/04/google-chrome-ca-trust-changes)(讀內文)、[CSO Online:NSA urges immediate post-quantum shift](https://www.csoonline.com/article/4256210/nsa-urges-immediate-post-quantum-shift-after-ai-labs-report-cryptography-breakthroughs.html)(讀內文,含 Valsorda 解讀)
- 第 4 節未讀原文:NSA/CISA/ONCD 聯合聲明與 NSA 公告、Reuters 12/6 報導(僅見多家轉述,如 [The Next Web](https://thenextweb.com/news/nsa-ai-cryptography-security-clearances-reuters))、Valsorda 部落格、Chrome Root Program 原始公告
- 第 5 節:[密码学到底出什么事儿了？AI真的攻破加密算法了吗？(轩辕的编程宇宙,2026-12-06,Whisper 轉錄)](https://www.youtube.com/watch?v=ApTT9Eg2nlY)、[Pinnacle Architecture(arXiv 2602.11457,讀摘要)](https://arxiv.org/abs/2602.11457)、[Cryptonomist:休眠比特幣移動](https://en.cryptonomist.ch/2026/12/08/dormant-bitcoin-movement/)
- 影片:[https://youtu.be/VCFqlgm5kZQ](https://youtu.be/VCFqlgm5kZQ)(Why QQ,2026-12-02,官方 zh-Hans 字幕;說明欄附 `anthropics/formal-math/tree/main/lattices`)
- 對照新聞:橘鴉 Juya 早報 `-Ikh1jXZz-s`(2026-12-06),說明欄列出該聯合聲明的 Anthropic 與 OpenAI 官方連結
- [Anthropic:Joint statement from Anthropic and OpenAI on recent advances in cryptography(2026-12-05)](https://anthropic.com/news/joint-statement-cryptography)
- [OpenAI:Joint statement from OpenAI and Anthropic on recent advances in cryptography(2026-12-05)](https://openai.com/index/joint-statement-recent-advances-cryptography/)
- [GitHub:anthropics/formal-math(lattices/)](https://github.com/anthropics/formal-math/tree/main/lattices)(讀根 README 與 `lattices/README.md`;Apache-2.0,約 2,122 星;**未讀四篇論文 PDF 與 Lean 原始碼**)
- 二手報導(僅用於 CIRG 結論,未讀全文):[Quantum Computing Report](https://quantumcomputingreport.com/anthropic-publishes-ai-discovered-quasi-polynomial-quantum-algorithm-for-structured-lattices/)、[DataCamp](https://www.datacamp.com/blog/anthropic-post-quantum-cryptography-breakthrough)
- 第 6 節:[AI 真的破解了加密吗?(Mia 码上 AI,2026-12-16,Whisper 轉錄)](https://www.youtube.com/watch?v=uneLaGsn0L8);[Anthropic 研究文](https://www.anthropic.com/research/discovering-cryptographic-weaknesses)、[HAWK](https://hawk-sign.info/)、[MiniMax](https://www.minimax.io/blog/practical-cryptanalysis-with-minimaxs-latest-internal-model)、[PostQuantum(二手)](https://postquantum.com/security-pqc/deepmind-rsa-1024-attacks/)、[鳳凰網科技](https://tech.ifeng.com/c/8yJJ8dItJPJ)
