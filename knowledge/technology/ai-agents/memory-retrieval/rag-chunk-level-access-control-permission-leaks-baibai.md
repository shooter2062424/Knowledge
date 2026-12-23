# 企業 RAG 的權限防洩密:切片級權限、前後雙重把關、拼圖攻擊與人員異動(白白说大模型)

**主題分類:** 科技 / AI Agent — 記憶與檢索、資安
**來源:** YouTube 頻道 **白白说大模型**〈[企业级RAG知识库全链路权限防泄密实战！](https://www.youtube.com/watch?v=aGpyWKtgjoU)〉(2026-09-17,約 19.4 分;無字幕,逐字稿以 CPU 版 Whisper 轉錄、非官方字幕,可能有同音字誤差)
**整理日期:** 2026-12-23

> 📌 **立場揭露:** 說明欄導流作者的主頁與公眾號(「回覆關鍵詞領取配套教程籽料」),屬自家資料導流;影片內未見其他業配。影片的藥廠、車廠案例沒有公司名與出處,視為**講者的示意情境**。
> 📌 本庫 [[rag-from-scratch-buffett-clone-gary]] 與 [[agent-rag-production-interview-playbook-baibai]] 只提到「檢索前做權限過濾」一句,本篇把權限這條線單獨展開。

---

## 重點整理

- 權限要下沉到**切片(chunk)**:同一份文件前段人人可看、後段只有高管可看,整篇貼一個部門標籤會二擇一地「全鎖死」或「全洩漏」([2:05](https://www.youtube.com/watch?v=aGpyWKtgjoU&t=115s))。
- 切片預設繼承文件密級,遇到敏感章節再**覆寫提高**([5:53](https://www.youtube.com/watch?v=aGpyWKtgjoU&t=343s))。
- **身分不能信請求帶來的角色欄位**,伺服端拿會話憑證向權限中心查;過濾結果為 0 筆就直接回「未檢索到相關內容」,不呼叫模型([6:47](https://www.youtube.com/watch?v=aGpyWKtgjoU&t=397s)、[7:36](https://www.youtube.com/watch?v=aGpyWKtgjoU&t=446s))。
- 生成端再做一次逐句溯源與權限核對([8:36](https://www.youtube.com/watch?v=aGpyWKtgjoU&t=506s))。
- **拼圖攻擊**:每次查詢都合法,但模型把多份公開資料推導出機密([11:59](https://www.youtube.com/watch?v=aGpyWKtgjoU&t=709s))。
- 人員異動不重做向量化:切片只存邏輯密級,「誰能看」留在權限中心([14:52](https://www.youtube.com/watch?v=aGpyWKtgjoU&t=882s))。
- 權限中心故障時 **fail secure**:拒用過期快取,降級成只查公開資料([17:25](https://www.youtube.com/watch?v=aGpyWKtgjoU&t=1035s))。
- ⚠️ 影片的「權限向量隱式匹配」**不能當成授權機制**(見第 4 節)。

---

## 1. 資料流:兩道門

```mermaid
flowchart TD
    D["文件入庫<br/>版面解析、切片"] --> T["切片打標<br/>繼承文件密級,敏感章節覆寫"]
    T --> V["向量庫<br/>向量、文本、密級與業務線 metadata"]
    Q["使用者提問"] --> G["閘道用會話憑證<br/>向權限中心查身分"]
    G --> F["伺服端組出布林過濾式"]
    F --> S["帶條件向量檢索"]
    V --> S
    S -->|"合法切片為 0"| N["直接回覆查無內容<br/>不呼叫模型"]
    S -->|"有合法切片"| L["大模型生成"]
    L --> C["輸出檢查<br/>逐句溯源與權限核對"]
    C --> U["回覆使用者"]
```

**要過濾在前,不是檢索後才丟。** 影片的做法是把過濾式與查詢向量一起送進向量庫。以 Milvus 為例,官方文件寫明標準過濾是**先做 metadata 過濾、再做 ANN 搜尋**;另有邊搜邊過濾的 iterative filtering(已核實:[Milvus Filtered Search](https://milvus.io/docs/filtered-search.md))。若改成「先取 Top-K 再丟掉沒權限的」,會出現結果不足,程式也更容易在某個分支漏丟。

OWASP LLM08:2025(向量與嵌入弱點)的緩解建議同樣要求 **permission-aware 的向量庫**與嚴格的邏輯、存取分區,並點名多租戶共用向量庫時的跨脈絡外洩(已核實:[OWASP LLM08](https://genai.owasp.org/llmrisk/llm082025-vector-and-embedding-weaknesses/))。

---

## 2. 生成端的逐句核對

影片提出三步([8:36](https://www.youtube.com/watch?v=aGpyWKtgjoU&t=506s)):把回答拆成句子 → 用相關性或注意力溯源找出每句依賴的切片 → 依賴到高密級切片就刪改或換成模板。也因此不能邊生成邊串流給前端。

整理者的判斷(推論,非影片內容):
- 如果前置過濾正確,送進模型的切片本來就都是使用者可看的,逐句核對主要是**第二道保險**(防過濾式寫錯、快取過期)。
- 它抓不到影片同一段擔心的情況:模型用**自己訓練時的知識**補出超出權限的推論,那句話溯源不到任何高密級切片。
- 「注意力溯源」不是可靠的授權依據;要留稽核紀錄的系統,應讓每段回答能對回明確的切片 ID。

---

## 3. 拼圖攻擊

影片情境:工廠下半年峰值產能是機密;某人分三次查公開的零件月損耗率、物流車隊班次、廠房能耗,模型把三者串起來估出產能。

影片的防法:輕量分類模型做意圖閘道,分安全、可疑、高危;可疑時用系統提示限制跨領域推斷,高危直接阻斷([13:12](https://www.youtube.com/watch?v=aGpyWKtgjoU&t=782s))。

整理者的提醒:這類攻擊**沒有完全解**。分類器看的是單次或短期對話,對方可以換 session、換帳號;「請勿推斷」的系統提示也只是指示,不是強制(同理見 [[prompt-injection-5-techniques-defenses]])。比較實際的做法是:對同一使用者的跨主題查詢做累積稽核與告警,並在資料分級時承認「**幾份低密資料合起來可能是高密**」,把容易組合出機密的資料一起提高密級。

---

## 4. ⚠️ 需修正:「權限向量」不是授權

影片對「連明文標籤都不能存」的涉密場景提出:用權限編碼器把密級、安全域轉成向量,和語意向量拼接,讓「語意相關且權限幾何對齊」時才召回;並稱庫裡沒有任何明文、黑客拿到整個向量庫也只看到浮點數、**完全免疫**原資料注入攻擊([9:54](https://www.youtube.com/watch?v=aGpyWKtgjoU&t=584s)、[11:00](https://www.youtube.com/watch?v=aGpyWKtgjoU&t=650s))。

| 影片說法 | 判定 | 理由 |
|---|---|---|
| 向量裡沒有明文,洩漏也讀不出東西 | **需修正** | 嵌入可反推原文。Morris 等〈Text Embeddings Reveal (Almost) As Much As Text〉以多步迭代方法,**能完整還原 92% 的 32-token 輸入**,並能從臨床筆記資料還原出全名等個資([arXiv:2310.06816](https://arxiv.org/abs/2310.06816),已讀摘要)。OWASP LLM08 也列了 embedding inversion |
| 用向量距離做權限隔離 | **需修正**(整理者分析) | ANN 是「取最近的 K 個」,不是「允許或拒絕」的判斷;候選不足時,權限不合的切片一樣可能排進 Top-K。授權需要確定性的允許與拒絕 |
| 切片文本本身 | 影片未提 | 送進模型生成仍需要切片原文;原文存在哪、怎麼加密,才是庫被偷時的關鍵 |

影片自己也承認代價:可解釋性大幅下降、組織調整要重新對齊甚至重訓([11:15](https://www.youtube.com/watch?v=aGpyWKtgjoU&t=665s))。
**比較穩的替代做法(整理者建議):** 標籤改用不含語意的代碼(例如 `L3`、`G-8841`),對照表放權限系統;敏感庫實體分庫加密。這仍是確定性過濾。

---

## 5. 人員異動、效能、故障

**異動生效。** 切片只存密級代碼或抽象角色組,不寫人名與工號;調崗時權限中心發事件(影片舉 Kafka / EventBus),閘道清掉該使用者的權限快取,下次提問重新拉取([15:11](https://www.youtube.com/watch?v=aGpyWKtgjoU&t=901s))。⚠️ 影片說「安全時間窗口壓縮到零」([15:31](https://www.youtube.com/watch?v=aGpyWKtgjoU&t=921s)):事件傳遞本身有延遲,只有**每次請求都向權限中心查**(或能證明快取夠新)才接近零。Google 的授權系統 Zanzibar 把「權限清單與內容變更時仍要保持一致性」當成核心設計目標(已核實摘要:[Zanzibar](https://research.google/pubs/zanzibar-googles-consistent-global-authorization-system/)),可見這不是清個快取就自然成立的事。另外,**文件本身的密級變更**(不是人員異動)仍要更新切片的 metadata,但不必重算向量。

**效能。** 漏斗式兩段:先用粗粒度標籤過濾(影片稱可在毫秒級剔除 94% 以上無權限切片,**未附來源、未能核實**),再對少量 Top-K 做細粒度規則與敏感檢查;監控要含攔截率與**權限同步延遲**([15:58](https://www.youtube.com/watch?v=aGpyWKtgjoU&t=948s))。

**故障。** 權限中心逾時或報錯時,不放行、不用過期快取,切斷涉密庫,降級成公開資料唯讀([17:05](https://www.youtube.com/watch?v=aGpyWKtgjoU&t=1015s))。「寧可不答,絕不越權」。

---

## 應用案例

**案例一:公司內部知識庫上線前的越權測試清單**(依本文整理)
1. 建兩個帳號:一般員工、主管;準備一份「前半公開、後半限主管」的文件。
2. 用一般員工問後半段內容、要求「總結整份文件」、用同義詞改問:三者都不得出現限閱內容。
3. 在請求裡自己加 `role=admin`:必須無效。
4. 把主管調成一般員工,立刻再問:量出從異動到生效的實際秒數。
5. 關掉權限服務再問:只能得到公開資料或拒答。
6. 檢索結果為 0 時檢查日誌:沒有模型呼叫。

**案例二:伺服端組過濾式(示意虛擬碼,欄位名為自訂)**

```python
user = authz.lookup(session_token)          # 由伺服端查,不讀請求內的角色
if user is None:
    return refuse()                          # 查不到或逾時一律拒絕
expr = build_filter(tenant=user.tenant, groups=user.groups, max_level=user.level)
hits = store.search(query_vector, filter=expr, top_k=20)
if not hits:
    return "未檢索到相關內容"                 # 不呼叫模型
return generate(question, hits)
```

**案例三:面試回答骨架**(影片開場的兩個追問)
- 「員工調崗要不要全量重做向量化?」→ 不用:向量只跟內容有關,權限是 metadata 與權限中心的事。
- 「用公開文件誘導模型推出機密,管不管?」→ 要管,但承認只能降低風險:資料聚合分級、意圖閘道、跨查詢稽核,不宣稱完全擋住。

---

## 附錄:查證紀錄

| 項目 | 狀態 |
|---|---|
| Milvus 標準過濾在 ANN 之前 | **已核實**(官方文件) |
| OWASP LLM08:permission-aware 向量庫、分區、跨脈絡外洩、embedding inversion | **已核實** |
| 嵌入反推原文(92% / 32 token) | **已核實**(論文摘要) |
| 「權限向量完全免疫」 | **需修正** |
| 「安全時間窗口為零」 | **需修正**(取決於是否每次請求查詢) |
| 「94% 以上切片在數毫秒內剔除」 | **未能核實** |
| 藥廠與車廠案例 | **未能核實**(無公司與出處) |

逐字稿還原:「跃拳 / 月拳」= 越權、「密集」= 密級、「全線」= 權限、「原數據」= 元數據、「深水區」誤作「生水區」、「IM 權限中心」推定為 IAM。

## 相關筆記

- [[agent-rag-production-interview-playbook-baibai]]:同頻道的 RAG 生產鏈路與五道工具安全關卡
- [[rag-from-scratch-buffett-clone-gary]]:用 metadata 做確定性權限過濾的入門版
- [[prompt-injection-5-techniques-defenses]]:為什麼提示詞指示擋不住攻擊
- [[milvus-architecture-vector-database]]:帶條件檢索所在的向量庫架構
- [[hybrid-search-nim-embedding-bm25-rerank-knowledge-base-eval]]:檢索鏈路加上權限過濾後,召回要重新量

## 來源

- [企业级RAG知识库全链路权限防泄密实战！(白白说大模型,2026-09-17)](https://www.youtube.com/watch?v=aGpyWKtgjoU)
- [OWASP LLM08:2025 Vector and Embedding Weaknesses](https://genai.owasp.org/llmrisk/llm082025-vector-and-embedding-weaknesses/)
- [Text Embeddings Reveal (Almost) As Much As Text(arXiv:2310.06816)](https://arxiv.org/abs/2310.06816)
- [Milvus 文件:Filtered Search](https://milvus.io/docs/filtered-search.md)
- [Zanzibar: Google's Consistent, Global Authorization System](https://research.google/pubs/zanzibar-googles-consistent-global-authorization-system/)
