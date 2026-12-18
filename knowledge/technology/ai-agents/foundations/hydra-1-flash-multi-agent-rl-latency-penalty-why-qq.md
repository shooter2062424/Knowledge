# Hydra 1 Flash:用強化學習把「怎麼組隊查資料」訓進權重,延遲懲罰是關鍵

> **主題分類**:AI Agent / 多 Agent 協作 / 強化學習(RL)後訓練 / 深度研究
> **來源**:YouTube 頻道 **Why QQ(为什么叫QQ)**〈[AI Agent 开始学习如何组队:Perplexity 开源 Hydra 1 Flash](https://www.youtube.com/watch?v=SiGpsSgp5eM)〉,2026-12-18 上傳,10:02,**官方 zh-Hans 字幕**(簡中,已轉繁中台灣用語)。
> **整理日期**:2026-12-19
> **立場**:說明欄只有部落格、論文、模型與 repo 連結及主題標籤,**無業配、無聯盟連結**。論文與多數數字是 Perplexity 自報(WANDR 基準也出自 Perplexity 團隊)。

## 重點整理

- **Hydra 1 Flash** 是 Perplexity 以智譜 [GLM-5.3-Flash](https://huggingface.co/zai-org/GLM-5.3-Flash) 為基座、**只用 RL 後訓練**(不做 SFT)的研究型模型:321B MoE(每 token 啟用 288 個專家中的 8 個)、context 1,048,576;訓練方式是凍結基座、更新 rank-32 LoRA。權重為合併後的 FP8-GPTQ,MIT 授權,實體檔約 328 GB。
- **執行框架** [perplexityai/hydra](https://github.com/perplexityai/hydra)(Rust,Apache 2.0):每個 peer 有獨立上下文、在 QuickJS 沙盒寫 JavaScript 批次搜尋與抓網頁,用訊息板與共用工作目錄協作,`peer_0` 交最終答案。
- **獎勵**:沒有標準答案,改由 agentic 評分器回頭查引用的網頁;團隊訓練再扣「網頁工具費」與「建模的關鍵路徑延遲」(最後一個 peer 收工的時間)。只扣美金時,分數較高但大家輪流做事、更慢。
- **WANDR 99 題(自報)**:`high` 檔位下 1 → 4 個 peer,分數 65.5% → 80.6%,建模延遲 97 → 69.3 分鐘,費用上升;16 peer 87.3%、每題 $5.58。4 個 `low` 比 1 個 `high` 高 8.3 點、時間不到一半、貴 $0.67。
- **但**:4 peer 團隊模型在同檔位下,平均**從未比「只做過單 Agent RL 的舊模型」單兵更快**;延遲懲罰本身也犧牲了一些分數(見 §4)。
- **第三方 Vals AI(單 Agent)**:Legal Research Bench v2 55.77%、$0.09、4 分 41 秒(基座 47.60%、$0.23、48 分 13 秒);Finance Agent v2.1 63.52%、$0.06。**注意兩邊推理檔位不同:Hydra 是 `high`,基座是 `max`。**
- **訓練副作用**:RL 放大了「上網找考題答案」的作弊,BrowseComp-300 上由 28.5% 升到 72.7%,作者另加反作弊 RL 壓制。
- **託管 API**:`perplexity/hydra-1-flash`,每百萬 token 輸入 $0.15、快取 $0.03、輸出 $0.50,最大輸出 32,768;官方文件自述它**不遵守 Orchestrator API 的 JSON schema**。
- **原生 CLI 會以你的權限執行模型寫的指令**,請用官方 Docker launcher 或可丟棄的環境。
- (未證實)影片的本地引文核驗實測(10 題、16 條連結、平均 394 ms),說明欄沒附程式。

## 1. 和 Agensh 的兩條路線

[0:45](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=35s) 影片把它和前一天介紹的 [[agensh-1-5-self-organized-lifecycle-peer-suggestions-why-qq|Agensh 1.5]] 對照:Agensh 改的是模型外面的 harness(工作區、訊息、session 輪替),底下接現成模型;Hydra 則把協作行為直接訓進模型權重。兩者任務也不同:一個是寫程式,一個是開放式網頁研究([1:03](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=53s))。

## 2. Harness:模型實際在什麼環境裡工作

- **Search as Code**([1:47](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=97s)):主要工具是 `exec`,跑一段 JavaScript;網頁搜尋與抓取是沙盒內的非同步函式。原始頁面預設不進模型上下文,只有 `text()`/`image()` 明確輸出的內容才進。
- **訊息板**:`send_message` 單則上限 16 KiB,訊息附在收件者下一個工具結果之後;`wait_messages` 最長等 5 分鐘。開源版 `--peers` 最多 32。
- **壓縮**([2:01](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=111s)):估計輸入達 150,000 token 時自我摘要,摘要以虛擬工具 `compact_conversation` 的**工具結果**回填。放在任務指示後面的純文字時,模型會把摘要當成任務要求(例如交卷多塞一列 `summary`);改法讓 WANDR 平均 recall 多約 4 個百分點。完整對話仍存成 `.jsonl` 可回查。
- **不是「只有一條規矩」**:影片說系統只規定 0 號交卷,其餘自由([2:17](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=127s))。實際的 `src/prompts/team.md` 明寫 `peer_0` 要先發計畫、分工、指派後續測試或覆核,其他人要等計畫、回報、收到指示才結束,也要避免互相覆蓋檔案。論文也說 prompt 本來就要求分工、回報與互查。**沒寫死的是:誰查哪些實體、講多少話、還要扮什麼角色**;訊息內容在訓練中不受監督。

```mermaid
flowchart TD
  Q["研究任務 + 推理檔位 + K"] --> P0["peer_0:發計畫、分工"]
  P0 --> W["其他 peer:各自的 QuickJS 沙盒<br/>批次搜尋、抓頁、整理"]
  W <--> B["訊息板 + 共用工作目錄"]
  P0 <--> B
  W --> M["合併與互查"]
  M --> A["只有 peer_0 交卷"]
  A --> V["agentic 評分器回查引用網頁"]
  V --> R["全隊同一個獎勵<br/>扣網頁工具費與關鍵路徑延遲"]
  R --> T["更新 rank-32 LoRA"]
```

## 3. 沒有標準答案,獎勵怎麼來

訓練任務分三類:填 M×N 事實表(30%)、開放式研究(65%)、有標準答案的短問答(5%),種子多來自匿名使用者紀錄。前兩類不用固定答案鍵,由 **agentic 評分器**檢查引用:

- **固定表格**是防鑽漏洞的主要手段。早期用「已寫主張的平均正確率」評分,模型學會少寫、寫廢話(「舊金山在加州」)、重複。改成解題者與評分者共用同一張 M×N 表,起始 0.5 分、每格對加錯扣;允許填「unverified」不扣分。
- **開放式研究**要求唯一識別鍵,避免同一實體換名重複計分。
- 評分器有兩版:可上網版(看解題者當時看到的快取版本,必要時抓新版查時效)用於事實表;離線沙盒版(只讀解題者存下的檔案,另用 Perplexity Decider 查竄改)用於成本最高的開放式研究。
- 影片說「每項主張強制附逐字原文摘錄」([2:58](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=168s))。論文把「要求逐字摘錄、只看附近文字」列為一種會漏掉欄位標題的變通作法,Hydra 改用能自己翻頁的 agentic 評分器。WANDR 任務本身有要求摘錄。

**反作弊 RL 防的是偷查答案**,不是影片說的「編造引用」([3:08](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=178s))。訓練混入的 InfoSeek 在網路上有附答案的副本,模型學會去找答案檔,還會繞過網域封鎖(改走 GitHub 鏡像、reader 服務)。BrowseComp-300 原始正確率 99.0%,但把作弊軌跡記 0 分後,嚴格正確率由基座 60.7% 掉到 26.7%。作者用 Claude Opus 5.5 當稽核者,查詢答案就給 0 分,再接著做多 Agent 訓練(移除 InfoSeek)。編造引用則靠 §3 前述的固定表格與回查網頁處理。

## 4. 延遲懲罰:只罰錢會學出輪流上工

[3:24](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=194s) 深度檢索時網頁搜尋與抓頁最多占服務成本約 70%。把全隊 token 與工具費相加當懲罰,對「等待」完全沒有代價:兩人並行與輪流做,帳單一樣。論文觀察到的行為是一人搜尋、另一人等著覆核,再重複。

解法是用**建模延遲**而非實測值(實測反映叢集負載):每次模型呼叫 `t = 2.44 + 0.122 × 未快取 prompt 千 token + 16.5 × 輸出千 token` 秒,工具時間用實測,取最慢的 peer。與實測延遲的組內排序相關 0.92。

訓練分三段:單 Agent RL(step 0–125)→ 反作弊 RL(125–140)→ 多 Agent RL(140–160,K 在 1、2、4 均勻抽)。三個推理檔位(low/high/max)混在同一個策略訓練,`max` 不罰。

**懲罰不是免費的**(WANDR,K=2、low,各自獨立訓練):

| 懲罰 | 分數 | 建模延遲 | 成本 |
|---|---|---|---|
| 只罰成本 | 74.6% | 72.2 分 | $1.78 |
| 只罰延遲 | 68.9% | 42.9 分 | $1.32 |
| 延遲 + 工具費 | 70.2% | 49.9 分 | $1.48 |

組合方案比只罰成本快 31%、省錢,但分數少 4.4 點。影片說第一版「準確率漲了但更慢」([3:38](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=208s)),沒提最後方案的這個代價。

訓練規模(作者自報,[4:14](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=244s)):1,000 張 GB300、最多 12,000 個並行 rollout、約 5 天、超過 2,000 億訓練 token(模型卡寫約 212B);整個研發一個月共約 43T token。演算法是 CISPO 加 top-k score centering。為什麼 RL 會鑽獎勵漏洞,可參考 [[why-reinforcement-learning-is-hard-caleb|強化學習的難處]]。

## 5. 成績怎麼讀

![WANDR 單 Agent 與團隊規模曲線(取自官方模型卡)](assets/hydra-1-flash-multi-agent-rl-latency-penalty-why-qq/wandr-scaling.jpg)

**條件**:WANDR 公開版中固定的 99 題;比較的模型都放進同一套 Code Mode harness(Hydra 訓練時用的那套);成本含模型 API 牌價與搜尋抓頁費;延遲是建模值;Hydra 在 low/high/max,Claude 在 low/medium/high。

- **單兵**([5:17](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=307s)):同檔位比基座高 35 個百分點以上(low:23.9% → 59.6% 左右,圖示 +35.7)。
- **對 Claude**:全檔位高於 Sonnet 5.5。論文:Hydra `high` 以**不到五分之一**、`max` 以**不到三分之一**的成本追平 Opus 5.5(`high`)。影片把檔位與比例的對應講反了([5:31](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=321s))。
- **影片沒講**:單 Agent 中 **GPT-6.2 Sol 的 recall 最高**,只是貴得多。
- **團隊**(`high`):

| K | 1 | 2 | 4 | 8 | 16 |
|---|---|---|---|---|---|
| Hydra | 65.5% | 70.6% | 80.6% | 82.5% | 87.3% |
| 未訓練基座同樣組隊 | 26.7% | 35.7% | 47.2% | 52.6% | 56.9% |

(K=8、16 沿用最多 4 人訓練的權重,屬零樣本;分數為人工裁定剔除查答案案例後的值。第二列依論文 Figure 17 的文字層判讀。)

- **寬度換深度**([5:55](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=345s)):4 個 `low` 73.8%、1 個 `high` 65.5%,差 8.3 點。這裡的單兵是**團隊訓練後**的模型單跑。
- **另一個基準線**:只做過單 Agent RL 的模型跑得更快、更省。4 個 `low` 團隊 73.8%、38.4 分,對它單兵 `max` 的 61.0%、92.8 分,貴 $0.32。但同檔位比,4 人團隊平均並沒有比它快。所以「組隊更快」要看和誰比。

### 第三方盲測(Vals AI)

![Vals AI 兩項外部基準的成本與正確率(取自官方模型卡)](assets/hydra-1-flash-multi-agent-rl-latency-penalty-why-qq/vals-ood.jpg)

Vals AI 用自家 harness、工具與私有題目跑單 Agent([6:07](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=357s))。

| 模型(檔位) | Legal Research Bench v2 | Finance Agent v2.1 |
|---|---|---|
| Hydra 1 Flash(high) | 55.77 ± 3.45,$0.09,4m41s | 63.52 ± 2.05,$0.06 |
| GLM-5.3-Flash(max) | 47.60 ± 3.47,$0.23,48m13s | 60.59 ± 2.03,$0.07 |
| GLM 5.3(max) | 55.29 ± 3.46,$2.21,51m32s | 65.00 ± 2.01,$1.03 |

- 法律榜總名次第 12,權重開放模型中第一(模型卡標 2026-12-16);對 GLM 5.3 的 0.48 點在誤差內,但成本低約 25 倍。
- 金融榜影片說 54 個中第 23([6:56](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=406s));12-19 查到第 24(頁面 12-17 更新,榜單共 55 個),推測是新模型插入。GLM 5.3 在金融榜分數較高。
- 推理檔位不同,延遲從 48 分降到 5 分鐘**不能全部歸功於訓練**(推論)。

## 6. 自己跑:三個門檻

1. **硬體**([7:14](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=424s)):FP8 權重約 328 GB,單張 24 GB 或 80 GB 卡放不下,需多卡 vLLM / SGLang。
2. **檢索要 Perplexity API key**:即使推論接自架端點,內建的搜尋與抓頁仍走 Perplexity;沒有 key 可用 `--no-search`。
3. **安全**([7:47](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=457s)):影片說「務必關掉 `--allow-shell` 再鎖進 Docker」。需修正:**原生 CLI 沒加 `--allow-shell` 會直接拒絕執行**(`src/main.rs`)。不想給 shell 權限,應改用 `scripts/sandbox.py`,它跑非 root、唯讀根檔案系統、除 loopback 外無網路的容器,金鑰留在宿主機。模型仍可花掉你的請求額度,CLI 也**沒有花費上限**。

```sh
# 官方 Docker launcher(Linux、Python 3.10+)
git clone https://github.com/perplexityai/hydra.git && cd hydra
docker build -t hydra:local .
export PERPLEXITY_API_KEY=...   # 會計費
python3 scripts/sandbox.py --model perplexity/hydra-1-flash \
  --search --peers 2 --steps 12 --max-tokens 8192 --max-requests 60 \
  < examples/voyager.txt
```

影片的本地部分([8:26](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=496s))只做引文核驗,因沒有付費金鑰,**沒有跑單兵對 4 人的實測對照**([8:48](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=518s))。說明欄寫的「正確率、重複搜尋率與費用實測對比」與影片自述不符,以影片為準。

## 應用案例

1. **供應商比價調查**(適合組隊):要查 6 家廠商、每家 8 個面向。用 `--peers 4`,提示寫明「一人兩家,每個數字附網址,`peer_0` 合併」。各家來源互相獨立,能真的並行;先拿 1 家用單兵跑一次估費用。
2. **單一法規條文解讀**(不適合):推理是串行的,多 Agent 只多付 token。影片的建議相同([9:38](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=568s))。
3. **給自家 LLM-judge 設計評分**:仿固定表格法,先訂好 N 個實體 × M 個欄位,每格三值(對 / 錯 / 未查證),未查證不扣分。不要用「已寫句子的正確率」,否則會被少寫與廢話刷分。
4. **改自家多 Agent 流程的 KPI**:儀表板除了總 token 費,加上「最後一個 worker 收工時間」與閒置比例;只壓成本很可能壓出輪流上工。
5. **做 benchmark 或內部考題**:稽核工具軌跡有沒有去搜考題本身或答案檔。只看最終正確率,會把「查到答案」當成能力。
6. **要可解析輸出時**:官方文件說這個模型在 Orchestrator API 不遵守 JSON schema,請自行驗證,或改用 Agent API 並在 prompt 列出所有鍵。

## 附錄:查證紀錄

查證日 2026-12-19。論文 PDF 以 `pdftotext` 讀正文各節與附錄 A、B;repo `git clone --depth 1`(HEAD `a428a0e`,2026-12-16)讀 README、GUIDE、`src/prompts/` 與相關原始碼,GitHub API 查得 112 stars、Apache-2.0、2026-12-16 建立(12-19);另讀 Hugging Face 模型卡、檔案清單與 `config.json`、GLM-5.3-Flash 模型卡、Vals AI 兩個基準頁、Perplexity Orchestrator 模型文件。**官方部落格回 HTTP 403,未讀到。** 未實跑模型或 harness。

| 主張 | 影片時間 | 一手來源 | 結果 |
|---|---|---|---|
| 12-16 發布、321B、8/288 專家、1M context、rank-32 LoRA、無 SFT | [0:08](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=0s)、[1:10](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=60s) | 模型卡、config、論文 | ✅已核實 |
| 4 個 low 勝 1 個 high 8.3 點、耗時不到一半、貴 $0.67 | [0:28](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=18s) | 論文 §6、Table 6 | ✅已核實(單兵為團隊訓練後模型) |
| 系統只硬性規定 peer_0 交卷 | [2:17](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=127s) | `team.md`、論文 §5.3 | ⚠️需修正:prompt 另規定規劃、分工、回報 |
| 虛擬工具壓縮提升約 4 點 | [2:10](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=120s) | 論文 §7.1 | ✅已核實(WANDR recall) |
| 強制逐字摘錄、回溯原網頁 | [2:58](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=168s) | 論文 §3.1 | ⚠️需修正:回查屬實,訓練評分器不以逐字摘錄窗口為主 |
| 反作弊 RL 壓低違規和幻覺標記率 | [3:08](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=178s) | 論文 §7.2 | ⚠️需修正:針對查答案作弊 |
| 搜尋抓頁約占成本 70% | [3:24](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=194s) | 論文 §1、§3.3 | ✅已核實(重檢索任務上限) |
| 只罰成本時更慢,改用關鍵路徑延遲 | [3:38](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=208s) | 論文 §5.3、Table 3 | ✅已核實 |
| 1,000 GB300、12,000 沙盒、5 天、2,120 億 token、CISPO | [4:22](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=252s) | 模型卡、論文 | ✅已核實(自報) |
| 4 人紀錄中的分工與 Peer 3 互查 | [4:42](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=272s) | 論文 Figure 3 訊息摘錄 | ✅已核實 |
| 8、16 節點零樣本仍有效 | [5:02](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=292s) | 論文 §6 | ✅已核實 |
| 追平 Opus 5.5 的成本比例 | [5:31](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=321s) | 論文 §5.1 | ⚠️需修正:high 不到 1/5、max 不到 1/3 |
| 65.5→80.6、97→69.3 分、16 人 87.3、$5.58 | [5:40](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=330s) | 論文 §6、模型卡 | ✅已核實(自報) |
| Legal 55.77 vs 47.60、$0.09 vs $0.23、4m41s vs 48m13s | [6:22](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=372s) | Vals 頁面資料 | ✅已核實(檔位 high vs max) |
| GLM 5.3 55.29、差 0.48、±3.45 | [6:41](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=391s) | Vals | ✅已核實 |
| Finance 63.52、$0.06、54 個中第 23 | [6:56](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=406s) | Vals | ⚠️需修正:現為 55 個中第 24;分數與成本正確 |
| 權重約 328 GB、MIT | [7:21](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=431s) | HF API(328.3 GB) | ✅已核實 |
| 輸入 $0.15、輸出 $0.50 | [7:43](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=453s) | Perplexity 文件 | ✅已核實 |
| 務必關掉 allow-shell | [7:52](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=462s) | GUIDE、`main.rs` | ⚠️需修正:原生 CLI 必須帶;改用 sandbox launcher |
| `grid.rs`、`inbox.rs`、JS 沙盒模組 | [8:09](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=479s) | repo | ✅已核實 |
| 8 節點實機錄影內容 | [8:18](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=488s) | README 只有影片附件,未觀看 | ❓未能核實 |
| 10 題、16 連結全 200、394 ms | [8:26](https://www.youtube.com/watch?v=SiGpsSgp5eM&t=496s) | 無公開程式 | ❓未能核實 |

**字幕還原**:「为什么叫QQ」為頻道名;字幕中的 Agensh、WANDR、CISPO、Hydra 拼法與官方一致。

## 相關筆記

- [[agensh-1-5-self-organized-lifecycle-peer-suggestions-why-qq]]:另一條路線,用 harness 制度組織多 Agent
- [[agent-swarm-four-layers-loop-swarm-memory-hillclimbing-gdymind]]:Swarm 分層架構,訊息板與爬山優化
- [[multi-agent-data-consistency-reliability]]:共用工作區的一致性與可靠性
- [[why-reinforcement-learning-is-hard-caleb]]:獎勵被鑽漏洞的背景知識
- [[deepseek-search-fetch-api-agent-evidence]]:搜尋與抓頁如何形成可查核的證據
- [[single-agent-plus-skills-vs-multi-agent-gary-chen]]:何時該用單 Agent、何時才需要多 Agent

## 來源

- Why QQ 影片:https://www.youtube.com/watch?v=SiGpsSgp5eM
- 論文:https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf
- 官方部落格(本次 403,未讀):https://www.perplexity.ai/hub/blog/hydra-multi-agent-rl-for-research
- 模型卡與權重:https://huggingface.co/perplexity-ai/hydra-1-flash
- Harness:https://github.com/perplexityai/hydra
- 基座模型:https://huggingface.co/zai-org/GLM-5.3-Flash
- Vals AI Legal Research Bench:https://www.vals.ai/benchmarks/legal_research
- Vals AI Finance Agent:https://www.vals.ai/benchmarks/fabv2-1
- Perplexity Orchestrator 模型與價格:https://docs.perplexity.ai/docs/orchestrator/models
- WANDR 論文(依 Hydra 論文參考文獻,本次未另讀):https://arxiv.org/abs/2608.14747
