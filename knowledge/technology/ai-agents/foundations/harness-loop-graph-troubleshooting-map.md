# Harness / Loop / Graph 三層排障地圖:把「Agent 又抽風了」翻譯成可執行的排查工單

> 整理自 YouTube 頻道 **Why QQ(為什麼叫 QQ)**〈58 萬瀏覽 6.5 萬人收藏的 Agent 排障表,我抄了〉(2026-07-31,約 12 分鐘,官方簡中字幕)。影片拆解 X 上作者 **beamnxw** 的長文〈Agent Harness Engineering vs Loop Engineering vs [[codex-multi-agent-v2-graph-engineering|Graph Engineering]]〉(58 萬瀏覽、6.5 萬收藏),並從一線工程師視角評估**哪幾條能直接抄、哪幾條要繞坑走**。
>
> 核心價值一句話:**這篇文章沒有發明任何新東西,它給的是一張「症狀 → 分層」的排障地圖。**
>
> 2026-12-12 增補 §8:X 作者 **Relivs(@Rel1vs337)** 長文〈Harness, Loops and Graphs: How To Setup AI Agents That Really Cooking (full guide)〉(2026-12-11,約 44 萬瀏覽、471 書籤)。用**一個 CSV 匯出 bug** 把三層從頭走到尾,補上本文原本缺的「驗收契約、狀態檔、轉移表、外部副作用恢復」四塊可抄範本。作者自介為「Researching Frontier / Building Agentic Setups」,文末只導流追蹤自己,未見業配。

---

## 一句話總結

```mermaid
flowchart TD
    P["痛點：Demo 很乖，上生產變玄學<br/>但你不知道該從哪查起<br/>（改 Prompt？換模型？加記憶？加編排？）"] --> M["三層排障地圖"]
    M --> H["🏗️ Harness：管『環境』<br/>模型周圍的機器"]
    M --> L["🔁 Loop：管『反饋』<br/>重複的工作反饋循環"]
    M --> G["🕸️ Graph：管『流程』<br/>把工作流拓撲顯式化"]
    H --> R["每一層都有清楚的<br/>驗收標準與第一責任人"]
    L --> R
    G --> R
    style M fill:#4c8bf5,color:#fff
    style R fill:#2ecc71,color:#fff
```

**嵌套關係**:圖跑在 Harness 裡 → 循環活在圖裡 → 而 **Harness 為循環提供狀態、工具與評估器**。

---

## 一、先講痛點:為什麼需要這張地圖

上過生產的人都熟悉這些症狀:

- Agent 跑了一大圈說「我做完了」,結果**產出物全是壞的**;
- 重試二十次,**Token 帳單翻三倍**,bug 還在原地;
- 跨會話再打開,**昨天的進度忘得一乾二淨**;
- 多給它五個工具,它**反而開始亂調用**。

真正令人絕望的不是故障本身,而是**你不知道該從哪查起**——改 Prompt?換模型?加記憶?加流程編排?每個方向都有人推薦框架,每個框架都說自己是終極答案。

> 這篇文章的價值就精準卡在這裡:**它把「Agent 不可靠」這團說不清的技術焦慮,切成三塊能各自定責的工程切面。**

---

## 二、三層是什麼(以及一個粗暴但好用的判斷法)

| 層 | 管什麼 | 具體包含 |
|---|---|---|
| **Harness Engineering** | **環境** —— 造模型周圍的機器 | System Prompt、工具定義、記憶、沙箱、權限、日誌、上下文壓縮、路由 |
| **Loop Engineering** | **反饋** —— 設計重複的工作反饋循環 | 外部評分器、確定性測試、有界重試、停止規則 |
| **Graph Engineering** | **流程** —— 把工作流拓撲顯式化 | 節點、分支、匯合、路由邏輯 |

### 判斷法:把「基座模型」拿掉,剩下的基本全是 Harness

這是原文最好用的一個心法。影片作者深有同感的一個觀察:

> **兩個團隊用同一個基座模型,產出卻天差地別。** 一邊提供了乾淨的工具、穩定的工作區、嚴格受限的權限、完全可觀測的狀態;另一邊只有模糊的 Prompt 和極不可靠的 API 封裝。
>
> **智能水平差不多,但「打工條件」完全不同。硬換更強的大模型,救不了爛透的工程環境。**

---

## 三、最硬核的部分:症狀 → 分層決策表

這是整篇文章對一線工程師最實在的用法。**它把老闆或業務方那句模糊的「你們的 Agent 怎麼又抽風了」,直接翻譯成工程師可執行的排查工單。**

| # | 症狀 | 該查哪一層 | 具體排查方向 |
|---|---|---|---|
| 1 | Agent 沒法安全存取資料或工具 | **Harness** | 工具契約、權限控制、沙箱隔離、上下文注入 |
| 2 | 跨會話就忘進度 | **Harness** | 持久化狀態、檢查點、進度產物、壓縮策略 |
| 3 | 第一次跑得差不多,但結果極不穩定 | **Loop** | 立刻加外部評分器、確定性測試、有界重試 |
| 4 | 成功了也不停手,或毫無證據就宣布收工 | **Loop** | 基於證據的終止狀態設計、對 Token 預算有感知的停止規則 |
| 5 | 多個專家 Agent 需要按嚴格順序協同 | **Graph** | 顯式定義節點、邊、路由與匯合邏輯 |
| 6 | 多步流程出錯,死活定位不到壞在哪一步 | **Graph + Harness** | 上「跟圖節點對齊的、帶狀態的 Trace」 |
| 7 | 業務流還在快速迭代,需求三天兩頭變 | **往回退!** | 用最簡單的 Harness、保持純模型驅動、**推遲圖的形式化** |

> 第 7 條特別反直覺——**別急著畫圖,要往回退**。下面「坑一」會展開。

---

## 四、可以直接抄的七條實踐(按落地優先級排序)

### ① 證據驅動的停止規則(全篇金句)

> **Agent 拍著胸脯說「我做完了」,這話一文不值。**

只有**測試通過、URL 可解析、Schema 校驗通過、或有人工評審批准**——這些硬性指標才叫真正的停止條件。影片作者實測:落地之後「假裝完成」的事故肉眼可見地變少。

### ② 有界重試

「失敗了繼續試」絕對不能當成循環的規格。**每一個循環必須寫清楚四件事:**

1. 可測量的目標
2. 每輪必須拿到的**新證據**
3. 最大重試次數
4. **具名的兜底路徑**

> 無界重試最大的惡果只有一個:**成本黑洞。Token 帳單才是最誠實的警報器。**

### ③ 最小權限

在 Harness 層面,權限、網路隔離、白名單、API 金鑰處理、人工授權,**一樣都別省**。權限給太寬,被注入攻擊或搞崩系統只是時間問題。

### ④ 進度檔案 + Git 歷史做持久化

這條經驗主要來自 **Anthropic 在多會話程式碼生成上的踩坑紀錄**:**光靠上下文壓縮根本不夠。**

你還需要:初始化器 + 結構化的進度檔案 + Git 提交歷史 + 嚴格的增量工作紀律。目標是——**讓每一個新啟動的上下文,都能一眼讀懂之前到底發生了什麼。**

### ⑤ 確定性檢查永遠優先於模型自評

讓同一個模型**既當選手又當裁判、沒有任何外部防護**,是原文列出的「五個最昂貴錯誤」之一。

> **自審存在嚴重的共同盲區:它寫程式碼時在哪裡瞎了,評審時往往還在同一個地方瞎。**

能用自動化測試、Schema 校驗、程式碼 diff 解決的,就別用另一個 LLM 去評審。影片作者拿 TDD 類比:**必須按「紅燈報錯 → 綠燈通過 → 重構」的單向閉環推進,不能本末倒置。**

真的必須用大模型評審時,**一定要做上下文分離**;高危動作**必須上人工審批**。

### ⑥ 先跑 Trace,再去畫 Graph

**「業務都還沒跑通就急著搞複雜的圖編排」,高居原文「昂貴錯誤清單」的榜首。**

正確姿勢:先用**最簡單的 Harness** 跑跑看 → 收集**真實運行的 Trace** → 看清系統真正穩定的執行路徑長什麼樣 → **然後才用圖把這套流程固化下來。**

### ⑦ 工具寧窄勿寬

> 原文說得很狠:**別把 Harness 當垃圾場!**

塞進去的工具一多,選擇的錯誤率直線上升、上下文變得極其嘈雜,**模型反而更困惑**。

**更多的工具和記憶,絕不會自動等價於更好的結果。**

> 🔑 這七條的共同點:**沒有任何一條需要你去買新框架,全是扎扎實實的工程紀律。**

---

## 五、潑冷水時間:三個要警惕的坑

### 坑 ①|Graph 的「過早儀式化」

**原文作者自己都提醒了**:如果你的任務只是給一個 Agent 三個工具讓它幹活,**強行上圖只會過早凍結假設,讓整個系統變得無比脆弱。**

```mermaid
flowchart LR
    Q{"該不該上 Graph？"} --> Y["✅ 該上：<br/>實質性條件分支<br/>並發執行<br/>多級審批<br/>錯誤恢復路徑<br/>多專家 Agent 協同"]
    Q --> N["❌ 別上：<br/>需求三天一改的早期階段<br/>只有一個 Agent + 幾個工具"]
    N --> N2["過早畫圖 = 作繭自縛<br/>→ 回到決策表第 7 條「往回退」"]
    style Y fill:#2ecc71,color:#fff
    style N2 fill:#e74c3c,color:#fff
```

**AutoGen 的官方文件其實也說得很直白**:只有在需要精確控制執行順序、不同結果要走向不同分支、或帶複雜循環的時候,才需要用圖。

### 坑 ②|術語包裝的嚴重通膨

[[harness-engineering-evolution|Prompt → Context → Harness]] → Loop → Graph,這些詞近兩年接連走紅。它們**確實指向不同的工程抽象層次**,談不上誰搶誰的風頭;但不可否認,**這個圈子造新詞的速度越來越快了**。

> 工程師要清醒:**盲目追逐新名詞,並不能讓你的系統變得更穩。**

### 坑 ③|當心「廠商敘事」

原文大量引用 LangChain、OpenAI Agents SDK、LangGraph、AutoGen 這些框架的說法。這些來源確實有乾貨,但**多出自框架或平台的維護方,難免夾帶推廣自己生態的私貨**。

> 影片作者的底線原則值得抄下來:
>
> **他們總結的「具體工程避坑指南」可以抄,但他們推銷的「複雜架構結論」必須經過自己的驗證——拿你生產環境真實的 Trace 去驗證,別拿他們發布會上的 PPT 去驗證。**

所以當你看到「你需要上更複雜的顯式圖編排」這種結論時,**一定要打個折扣聽**。

---

## 六、一個更隱蔽的收穫:老工程紀律換了身時髦衣服

仔細回味這幾個詞——**證據驅動停止、有界重試、最小權限、確定性檢查優先**——是不是特別眼熟?

**在傳統分散式系統裡、在 SRE 的維運手冊裡、在網路安全規範裡,它們無處不在。**

> Agent 工程發展到 2026 年,真正沉澱下來的好東西,**一大半其實都是過去的老工程紀律換了身時髦的衣服**。
>
> 這對開發者是天大的好消息:**你過去十年敲程式碼、排雷攢下的工程直覺一點都沒作廢,它正在轉化為你在 AI 時代最堅固的護城河。**

---

## 七、影片作者的三個趨勢判斷

| 層 | 判斷 |
|---|---|
| **Harness** | **標準化會繼續加速**。工具協定、權限模型、Trace 格式正在迅速變成公共基礎設施,**自己造輪子的差異化空間會越來越小** |
| **Loop** | **核心競爭點將集中在「證據系統」**:誰的自動化評分器做得更便宜、更準、更快,誰的循環就敢多跑幾輪。**測試工程的含金量會重新飆升** |
| **Graph** | **必將經歷一輪「去泡沫化」**。現在跟風一股腦全上圖架構的項目,有一部分注定會退回簡單的 Harness;最終留下的只有真正存在複雜分支、並行、審批、恢復剛需的重型系統 |

至於新名詞,大概率還會繼續換,包裝通膨一時半會停不下來——**但「症狀 → 分層」的排障邏輯,絕對比那些轉瞬即逝的術語更長壽。**

### 最後一句實在的提醒

> **循環(Loop)只應該加在「失敗成本遠高於驗證成本」的地方。在其餘任何位置,最簡單的架構就是最正確的架構。**

---

## 八、增補:Relivs〈Harness, Loops and Graphs〉用一個 CSV bug 走完三層(2026-12-12)

beamnxw 那篇給的是「症狀 → 分層」的**診斷表**;Relivs 這篇給的是**施工圖**。全文只用一個例子:**資料為零筆時,匯出的 CSV 連表頭都不見了**。開場一句點出痛點:Agent 修好 bug、忘了為什麼修得好,下一輪又要你花一整段對話幫它重找一次。你一直在默默補上下文、抓「假完成」、告訴它哪個檔案才重要、卡住時幫它重開。作者的主張是:**把你手動做的這些事,建成系統。**

![模型只是一層:Harness 包 Graph、Graph 包 Loop、Loop 包模型](assets/harness-loop-graph-troubleshooting-map/relivs-01-three-layers.jpg)

*圖 1(原文配圖):Harness 提供工具、檔案與上下文、狀態與紀錄;Graph 管階段、依賴與退回路線;Loop 負責行動、觀察、調整;最裡面的模型只負責推理和提出行動。三層是重疊的設計概念,不是三個互相競爭的產品,一個 Graph 節點裡可以跑自己的 Loop。*

### 8.1 先把「完成」定義成可檢查的東西

只說「修好匯出」,Agent 可能抄捷徑:把錯誤訊息拿掉,下載下來的檔案照樣不能用。所以**完成要用使用者拿到的行為來定義**。這個例子的驗收只要幾行:

```python
import csv
import io

COLUMNS = ["email", "plan"]

def check_empty_export(export_csv):
    reader = csv.reader(io.StringIO(export_csv([])))
    assert next(reader, None) == COLUMNS
    assert list(reader) == []
```

作者特別說明這個檢查**只證明一件事**:空匯出仍有表頭。它不證明瀏覽器下載正常、有資料時每列正確、權限有擋。那些要寫進範圍更大的工作契約(job contract):

```text
Deliver a reviewable patch and a sample downloaded CSV.
Preserve column names and order. Check empty and populated data.
Reproduce the original failure before changing the implementation.
Report any part of the actual download path you could not verify.
```

**修的過程中原始需求要一直放在 Agent 看得到的地方。** 把測試改成「接受壞檔」會讓測試變綠,產品卻變差。這就是第四節實踐 ⑤「確定性檢查優先於模型自評」的具體寫法。

### 8.2 Harness:給它「真正的工作」,而不是工具選單

![真正的工作:材料、工具、狀態三塊,匯到「一個負責人、一條終點線」](assets/harness-loop-graph-troubleshooting-map/relivs-02-actual-job.jpg)

*圖 2:工作材料(失敗的客戶輸入、匯出程式碼與格式規則、預期表頭與資料列)、工作工具(啟動應用、跑聚焦檢查、檢查下載的 CSV)、工作狀態(目前階段與 patch、已做過的檢查、剩下的缺陷與下一步)。終點線只有一條:可用的匯出、可審查的 patch,以及原始失敗已修好的證據。*

「工具出現在選單上」不等於應用跑得起來、依賴都裝好了。作者建議的小工作區:

```text
export-fix/
  TASK.md                 goal and acceptance criteria
  WORKSTATE.md            current stage and next action
  evidence/
    failing-input.json    original reproduction data
    empty-export.csv      inspected output
  checks/
    check_export.py       focused acceptance checks
  delivery/
    review-notes.md       patch summary and remaining gaps
```

- **檔名只是慣例,不是魔法記憶**:Agent 必須讀得到這些檔,也要知道什麼時候該讀哪一個。專案地圖要短到真的會被用,並指向權威資料。
- **工作區要有唯一負責人**:兩個 Agent 同時改同一個 formatter,會得到兩個各自合理的修法,合起來卻是一個不連貫的 patch。專家可以各自調查,整合交給一個人。
- **存狀態,不存整段對話**:只記「會改變下一步行動」的事實。「快好了」沒有用,要記哪些通過、哪些還沒驗:

```json
{
  "job": "csv-export-fix",
  "stage": "verify",
  "artifact": "delivery/candidate.patch",
  "passed": ["empty_headers", "populated_rows"],
  "remaining": ["browser_download"],
  "decisions": ["preserve column order"],
  "next_action": "download and inspect the CSV in the app"
}
```

這是**交接格式,不是即時執行 log**。下一個 session 應該從「剩下的那個檢查」接著做,而不是去猜「修好」當初指什麼。這和第四節實踐 ④「進度檔案 + Git 歷史」是同一件事,只是給了欄位範本。

### 8.3 Loop:每一次失敗都要改變下一步

![綠燈測試不等於匯出完成:CHANGE → RUN → INSPECT,缺表頭就回去修根因](assets/harness-loop-graph-troubleshooting-map/relivs-03-green-test-not-done.jpg)

*圖 3:每一輪都要換一個下一步。同樣的指令加同樣的錯誤是停滯,不是進展;回饋來自實際產出,完成以驗收條件為準。*

作者的最小控制結構(虛擬碼,裡面每個具名函式都是你的應用要自己實作的):

```python
state = restore_job()

while budget_remains():
    action = choose_next_action(state)
    observation = execute(action)
    state = record_observation(state, observation)
    save_checkpoint(state)

    verdict = check_acceptance(state)
    if verdict == PASS:
        return deliver(state)
    if verdict == BLOCKED:
        return handoff(state)

    state.next_action = repair_plan(verdict, observation)

return handoff(state)
```

**關鍵是 `observation` 和 `repair_plan` 之間的連線。** 少了它,Loop 就退化成「換一段鼓勵的話再生成一次」。這個例子的修法很小:表頭來自宣告好的格式,不依賴收到第一列資料。

```python
def export_csv(rows):
    output = io.StringIO(newline="")
    writer = csv.DictWriter(output, fieldnames=["email", "plan"])
    writer.writeheader()
    writer.writerows(rows)
    return output.getvalue()
```

**停止規則**:

- 網路逾時和邏輯寫錯要分開處理。暫時性連線問題重試可能有用;**壞掉的邏輯要改實作或改假設**。
- 修復預算一開始給小,記下每一輪排除了什麼。
- 呼叫次數、時間、資源的硬上限要寫在 runner 裡。在 prompt 裡要求模型「省一點」只是建議,不是執行上的限制。
- 卡住時保存失敗的驗收條件、目前 patch、觀察結果,以及缺的資訊或能力。**可重現的 blocker 是有用的產出;貼在未完成工作上的自信「完成」訊息,本身就是另一個缺陷。**

這和第四節 ① 證據驅動停止、② 有界重試一致,多了「硬限制要在 runner、不在 prompt」這條。

### 8.4 Graph:讓每種失敗有個回去的地方

Graph 的目的是**讓恢復變便宜**:缺輸入就回「重現」,結果錯就回「實作」,需求本身模糊就回給擁有決策權的人。起步可以只是一張轉移表:

```python
ROUTES = {
    ("reproduce", "confirmed"): "patch",
    ("reproduce", "missing_input"): "intake",
    ("patch", "candidate_ready"): "verify",
    ("verify", "wrong_output"): "patch",
    ("verify", "passed"): "review",
    ("review", "needs_change"): "patch",
    ("review", "approved"): "ready",
}

def next_stage(stage, outcome):
    try:
        return ROUTES[stage, outcome]
    except KeyError:
        raise ValueError(f"Unhandled transition: {stage}/{outcome}")
```

**明確拒絕未知的轉移**,意外的結果才不會變成「不小心批准」。作者也說清楚這只是路由邏輯,還需要各階段的 handler、持久化狀態,以及解讀結果的 runner。

```mermaid
flowchart LR
    C["contract<br/>定義匯出"] --> R["reproduce<br/>保存失敗輸入"]
    R -->|"confirmed"| P["patch<br/>改根因"]
    R -->|"missing_input"| I["intake<br/>補輸入"]
    P -->|"candidate_ready"| V["verify<br/>打開實際檔案"]
    V -->|"wrong_output"| P
    V -->|"passed"| RV["review<br/>對照契約"]
    RV -->|"needs_change"| P
    RV -->|"approved"| OK["ready"]
    X["未列出的 stage/outcome"] -.->|"ValueError"| STOP["停下交人"]
    style OK fill:#2ecc71,color:#fff
    style STOP fill:#e74c3c,color:#fff
```

![拆開調查、合併證據:REPRODUCE → FORMATTER / COMPATIBILITY 並行 → JOIN → PATCH](assets/harness-loop-graph-troubleshooting-map/relivs-04-split-join.jpg)

*圖 4:兩個問題可以並行查:表頭從哪裡產生?哪些既有格式必須繼續相容?兩邊的發現要先在 JOIN 會合、解決衝突,再交給唯一負責人寫 patch。*

- JOIN 要檢查必要分支都做完了,而且輸出彼此不矛盾。例如一個 worker 假設欄位順序固定、另一個提議按字母排序,這個衝突要由負責人**對照契約**來裁決。
- **並行只在縮短「獨立工作」時才有價值**。每個 worker 都在等同一個缺的輸入、或都在改同一個檔案時,並行就只是額外負擔。

![失敗的檢查需要回郵地址:CONTRACT → REPRODUCE → PATCH → VERIFY → REVIEW → READY](assets/harness-loop-graph-troubleshooting-map/relivs-05-failed-check-return.jpg)

*圖 5:VERIFY 發現輸出錯誤只退回 PATCH,不從頭重來。交接時存「目前階段 + 產出物路徑 + 已接受的決策」,以及做過的檢查、剩下的缺陷、下一個有用的動作。保留有效的工作,只修失敗的那個階段。圖下註明「這是示意的匯出流程,描述的是設計,不是實際部署過的執行」。*

### 8.5 三層合起來,加上「不重複副作用」

- **合體**:Harness 暴露 repo、失敗輸入、瀏覽器、檢查和工作狀態;Graph 標出目前在重現、實作、驗證或審查哪一段;每一段內部由 Loop 處理。
- **交付物**:patch、實際檢查過的輸出、真的跑過哪些檢查,以及剩下的缺口。formatter 檢查通過是有用的證據,但**不能取代去檢查應用真正的下載路徑**。
- **續跑前**:存一個一致的 checkpoint,包括目前階段、輸入版本、產出物路徑、已接受的決策、檢查與下一步。重啟時先確認檔案還和紀錄對得上。
- **外部動作要特別小心**:建立工單後逾時,你並不知道工單到底建了沒有。盲目重試可能建出重複的。要保存操作識別碼,重試前先查外部狀態:

```text
Operation: create review ticket for export-fix-042
State: response timed out; result unknown
Next: search for that operation's ticket before creating another
```

  這筆紀錄比一律標「failed」有用,因為它把「結果不確定」這件事保留給下一輪去解決。發布、付款、發訊息都適用:重讀一個檔案和重發一則訊息的後果不同,runner 應該分開處理。
- **作者的速查表**(原文本身就只填了前兩列的修正欄):

| 症狀 | 先查 | 有用的修正 |
|---|---|---|
| Agent 改錯模組 | Harness | 修正專案地圖與目前輸入 |
| 同一個錯誤一再出現 | Loop | 用失敗證據改變下一步 |
| 一個缺陷讓全部重來 | Graph | (原文空白;依前文應是補「退回到失敗階段」的路由) |
| 新 session 重做舊工作 | 保存的狀態 | (原文空白;依前文應是補 WORKSTATE 交接檔) |
| 測試通過、交付的檔案壞掉 | 驗證 | (原文空白;依前文應是改成檢查實際下載的檔案) |

  作者提醒這些只是起始診斷,不證明單一原因;要追到結果**最早偏離契約的那一點**。

- **怎樣才算升級**:從真實需求建一小組案例(原始失敗、正常匯出、空匯出、中斷的執行、缺依賴),每次改動都對同一組案例比較。修好空匯出卻弄壞正常匯出的新 prompt 不算升級;加了 Agent、你自己要做的協調反而變多,也不算。追蹤的指標包括:對照原始條件的完成度、重複被糾正的次數、重試中丟失的有效工作、交付時仍需要的人工介入。時間和用量用實際紀錄,**量不到的就寫未知**。
- **換題材也通用**:研究任務的產出物變成有證據支撐的簡報,失敗的檢查變成一條有爭議的主張;內容任務則變成對照事實與已採用範例檢查過的草稿。

### 8.6 查證

| 項目 | 結果 | 說明 |
|---|---|---|
| 修正後的 `export_csv` 通過 `check_empty_export` | ✅ 已核實 | 本機 Python 實跑:空資料輸出 `'email,plan\r\n'`、有資料輸出 `'email,plan\r\na@b,pro\r\n'`,檢查通過。另寫一個「依第一列推欄位、零筆回空字串」的壞版本,同一檢查會失敗,可見這個驗收真的抓得到原 bug |
| `next_stage` 拒絕未知轉移 | ✅ 已核實 | `next_stage("verify","timeout")` 丟出 `ValueError: Unhandled transition: verify/timeout` |
| 轉移表可直接當完整流程用 | ⚠️ 需修正 | 實際檢查 `ROUTES`:`intake` 沒有任何出口(補完輸入後回不到 `reproduce`);`patch` 也沒有 `blocked` 之類的失敗出口。原文說它只是「路由邏輯起點」,照抄時要補這兩條,否則一進 `intake` 就卡死 |
| 「生產匯出還要處理試算表公式」 | ✅ 已核實並補充 | 範例 formatter 不做任何跳脫:`=HYPERLINK(1)` 會原樣寫進 CSV。OWASP〈CSV Injection〉建議儲存格不可以 `=`、`+`、`-`、`@`、Tab、CR、LF(以及全形 `＝＋－＠`)開頭,並警告 Excel 存檔再開可能把跳脫拿掉 |
| `DictWriter` 遇到多出來的欄位 | 補充 | 預設 `extrasaction="raise"`,資料列多一個 key 會丟 `ValueError: dict contains fields not in fieldnames`。「欄位名與順序不變」的契約下這反而是好事,但要寫進驗收 |
| 「保存操作 ID,重試前先查外部狀態」 | ✅ 已核實(業界做法) | Stripe API 文件〈Idempotent requests〉:建立或更新物件時帶 idempotency key,連線錯誤後可安全重試,不會建出第二個物件;建議用 V4 UUID、最長 255 字元、v1 金鑰至少保留 24 小時。作者的寫法是沒有冪等支援時的手動版 |
| 速查表 | ⚠️ 原文不完整 | 五列中只有兩列填了修正欄,上表補的三格是依前文推定,不是作者原話 |
| 引用數據、論文 | — | 全文沒有引用任何數據或研究,屬經驗性的實作指南,沒有可查的外部主張 |

### 8.7 應用案例:把本倉庫的排程 A 套上這張施工圖

- **完成定義**:排程 A 現在以「commit 推上去且 `HEAD == origin/main`」當完成,屬於 8.1 說的「可檢查行為」。但它沒檢查「筆記的時間戳連結真的能跳到對的地方」,等於 formatter 通過、下載路徑沒驗。可以補一個 `check_timestamps.py`,抽查筆記內 `t=` 連結與逐字稿 `[m:ss]` 相差是否剛好 10 秒。
- **狀態檔**:`SCHEDULES.md` §5 的順延清單就是 `WORKSTATE.md`,寫的是「哪支片沒做、為什麼(要 Whisper、要併週報)」,而不是「快好了」,符合 8.2。
- **外部副作用**:`git push` 遇到 LFS locksverify 錯誤時,改用 `-c lfs...locksverify=false` 重推,並用 `git rev-parse HEAD origin/main` 確認遠端狀態後才把收件匣資料夾改名 `done-`。這正是 8.5 的「先查外部狀態,再做不可逆的下一步」。
- **轉移表的盲點**:如果把排程 A 寫成 `ROUTES`,「字幕抓不到」要回到 Whisper 階段;「Whisper 名額用完」要走到順延,而不是丟錯。這對應 8.6 抓到的 `intake` 沒出口問題:**每個非成功的結果都要有一條出路,包括「交給人」。**

---

## 應用案例

### 案例 1|把決策表貼在團隊的 on-call 手冊裡

下次業務方回報「Agent 又出問題了」,不要直接開始改 Prompt。先問一句「**具體症狀是什麼**」,然後對照表格定位到層:

- 「它說做完了但東西是壞的」→ **Loop**(缺證據驅動停止規則)。
- 「昨天做到一半今天忘光」→ **Harness**(缺持久化與進度檔案)。
- 「多步流程壞了但不知道壞在哪」→ **Graph + Harness**(缺跟節點對齊的 Trace)。

**光是把模糊抱怨轉成「這是哪一層的問題」,排查時間就會明顯收斂。**

### 案例 2|審視自己的 Agent 有沒有「假裝完成」漏洞

打開你的 agent 定義,找出所有判定「任務結束」的地方,問:**這個結束條件是模型自己說的,還是外部可驗證的?**

把「模型說完成了」全部換成硬指標:測試綠燈 / Schema 通過 / 檔案存在且非空 / URL 回 200 / 人工按下批准。**這是七條實踐裡投報率最高的一條。**

### 案例 3|給每個 retry 迴圈補上「四件事」

翻出程式碼裡所有 `while` / `for` 重試迴圈,逐個補齊:可測量目標、每輪必須拿到的新證據、最大重試次數、具名兜底路徑。

**特別注意「每輪必須有新證據」這條**——沒有它,你的迴圈就只是在燒 token 重複同一個失敗。設一個 token 預算上限當作最後的保險絲。

### 案例 4|正在猶豫要不要導入 LangGraph 之類的圖編排?先跑 Trace

如果你的需求還在三天一改的階段,**這篇文章的建議是明確的:先別畫圖**。用最簡單的 Harness 跑起來、收集真實 Trace、看清楚穩定路徑之後再固化。

判準很清楚:**有沒有實質性的條件分支、並發、多級審批、錯誤恢復、多專家協同?** 五個都沒有,就不需要圖。

### 案例 5|做「工具瘦身」

如果你的 agent 掛了十幾二十個工具(包括 MCP server),依「寧窄勿寬」原則做一次盤點:哪些工具在最近的 trace 裡從來沒被正確調用過?哪些工具的說明含糊到模型分不清該用哪個?

**砍掉或合併它們,通常比再加一個新工具更能提升成功率。**

### 案例 6|本倉庫的實例對照

本專案的四個每日 cron 任務其實就是小型 agent loop,拿決策表檢視:

- **停止規則是證據驅動的**:去重用 `grep` exit code(0=SEEN、非 0=NEW)判定,不是讓模型自己說「應該處理過了」——符合實踐 ①。
- **持久化靠 git 歷史 + `SCHEDULES.md`**:排程 prompt 原文與踩坑紀錄都落成檔案,新 session 一讀就知道之前發生了什麼——正是實踐 ④。
- **曾經踩過的坑正好是 Harness 層**:2026-07-11 那次 `--include` 位置寫錯導致 grep 回 exit 2、每支影片都誤報 NEW,症狀是「工具契約壞了」,**對照決策表症狀 1,歸 Harness**——當時的修法(修正指令 + 寫進三個記憶檔)也確實是在 Harness 層動刀,而不是去改 prompt。

---

## 重點回顧(TL;DR)

- **三層**:Harness 管**環境**、Loop 管**反饋**、Graph 管**流程**;圖跑在 Harness 裡、循環活在圖裡。
- **判斷法**:把基座模型拿掉,剩下的基本全是 Harness。**同樣的模型,「打工條件」不同,產出天差地別。**
- **決策表**是最大價值:七種症狀直接映射到層,把模糊抱怨變成可執行工單。
- **七條可抄實踐**:證據驅動停止 / 有界重試(四要素)/ 最小權限 / 進度檔案+Git 持久化 / 確定性檢查優先於模型自評 / 先 Trace 後 Graph / 工具寧窄勿寬。**全是工程紀律,不需要買新框架。**
- **三個坑**:Graph 過早儀式化(需求還在改就別畫圖,**往回退**)、術語包裝通膨、廠商敘事(避坑指南可抄,架構結論要用自己的 Trace 驗證)。
- **隱藏收穫**:這些原則全來自分散式系統、SRE、資安的老紀律——**你的工程直覺沒作廢,它是你的護城河。**
- **底線**:**Loop 只加在「失敗成本遠高於驗證成本」的地方;其餘位置,最簡單的架構就是最正確的架構。**

---

## 相關筆記

- [[agent-harness-loop-llmops-eval-explained]] — Harness、Loop 名詞入門解釋
- [[ai-harness-explained]] — 釐清 harness 的兩種含義
- [[loop-vs-graph-debate-engineering-view]] — Loop 與 Graph 之爭的工程視角
- [[graph-engineering-node-edge-state]] — Graph 的節點、邊與狀態設計
- [[long-running-agents-goal-evaluation]] — 長時間 Agent 的目標與獨立評估(對應 §8.1 驗收契約)
- [[shopify-helix-checkpoints-and-gates]] — checkpoint 與關卡的實務版(對應 §8.5 續跑)

## 來源

- Why QQ(為什麼叫 QQ,YouTube),〈58 萬瀏覽 6.5 萬人收藏的 Agent 排障表,我抄了〉(2026-07-31,約 12 分鐘):<https://www.youtube.com/watch?v=s3yiXTxueoI>
  - 本文依該片**官方簡體中文字幕**整理並轉寫為繁體中文(非 Whisper 轉錄)。
- 原始長文:X 上作者 **beamnxw**,〈Agent Harness Engineering vs Loop Engineering vs Graph Engineering〉(約 58 萬瀏覽、6.5 萬收藏)。影片中引用的框架文件包括 LangChain、LangGraph、OpenAI Agents SDK、AutoGen;持久化那條經驗源自 Anthropic 在多會話程式碼生成上的公開踩坑紀錄。
- 影片另提及的社群討論:Reddit 的「戴帽子的 cron job」之爭、dailydoseofds 的 context rot 分析、從業者用 pgvector 檢索砍掉 5 倍上下文的實操。
- Relivs(@Rel1vs337,X 長文),〈Harness, Loops and Graphs: How To Setup AI Agents That Really Cooking (full guide)〉(2026-12-11):<https://x.com/Rel1vs337/status/2131402716123406647>(文章 ID 2131333732636262400;全文、程式碼區塊與 5 張配圖經 fxtwitter API 取得,§8 程式碼在本機 Python 實跑)
- OWASP,〈CSV Injection〉:<https://owasp.org/www-community/attacks/CSV_Injection>
- Stripe API Reference,〈Idempotent requests〉:<https://docs.stripe.com/api/idempotent_requests>
- Python 文件,`csv.DictWriter`:<https://docs.python.org/3/library/csv.html#csv.DictWriter>
- 延伸(本庫):[Loop Engineering 實務:怎麼設計、什麼任務值得](./loop-engineering-when-and-how-gary-chen.md) · [Harness 演進史](./harness-engineering-evolution.md) · [Codex Multi-agent V2 與 Graph Engineering](../applications/codex-multi-agent-v2-graph-engineering.md) · [Bitter Lesson:模型變強後砍舊 prompt](./bitter-lesson-cut-old-patterns.md)
