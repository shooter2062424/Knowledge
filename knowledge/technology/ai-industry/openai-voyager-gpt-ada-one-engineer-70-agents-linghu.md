# OpenAI Voyager 與 GPT-Ada:一個工程師帶 70 個 agent 的案例,以及哪些數字站得住(令狐AI複利實驗室)

> **來源影片:** 令狐AI複利實驗室〈[OpenAI 亮出 GPT-Ada！我們手裡的 AI 已經落後一整代，普通人如何提前布局？](https://www.youtube.com/watch?v=a6QvNcFAdpw)〉,14:06,2026-12-23 上傳。無字幕,時間點取自 Whisper 逐字稿(簡體,有聽錯字,本文已校正)。
>
> ⚠️ **含自我宣傳:** 片尾交付的「一人艦隊 AI Skill」是**本頻道自己做的** [Gifsaint/one-person-fleet](https://github.com/Gifsaint/one-person-fleet),不是 OpenAI 或那位工程師的東西。影片畫面自註配音是 AI 聲線克隆,部分人像是 AI 生成。
>
> ⚠️ **數字多半是廠商自報。** GPT-Ada 一般人用不到,下面的跑分、效能與合作案例大多來自 OpenAI 自己的頁面,本文沒有也無法重現。

## 重點整理

- OpenAI 在 2026-12-21 發表 Voyager 計畫,第一個模型是 GPT-Ada,只開放給受邀企業。
- 系統卡把 GPT-Ada 的資安能力評為 Critical,生化與 AI 自我改進評為 High;影片沒有提到安全評級。
- 同一道 RISC-V CPU 設計題,通過全部門檻的設計平均估算吞吐量是參考核心的 5.0 倍(GPT-6.3 Astra 2.1 倍、GPT-6.2 Astra 1.6 倍);這是模擬估算,不是實體晶片。
- JavaScript 引擎 jillclimb 兩天用約 70 個 agent、3,000 多個 agent 小時,工程師發 88 則訊息後通過率超過 98%。
- 公開導覽顯示,這位工程師給了大量架構指示,並不是影片說的「幾乎不教 AI 怎麼寫」。
- Astra 吞吐量提高 30% 以上,和「1 億美元硬體降到 2,800 萬」是兩件不同的實驗。
- 影片的「有沒有考卷」尺子與五步心法是主講者的整理,不是 OpenAI 的說法。
- 主講者的 Skill 是一份提示詞加一支判卷腳本,安全限制主要靠文字約束,不是沙箱。

## 一、Voyager 與 GPT-Ada 是什麼([2:28](https://www.youtube.com/watch?v=a6QvNcFAdpw&t=138s)、[3:20](https://www.youtube.com/watch?v=a6QvNcFAdpw&t=190s))

[Voyager 公告](https://openai.com/index/voyager/):GPT-Ada 透過 Codex、OpenAI API 與合作平台提供給 Voyager 夥伴,能力「也打算」放進廣泛可用的模型,沒有時間表。[系統卡](https://deploymentsafety.openai.com/gpt-ada)寫的是限量、邀請制預覽,企業要通過資格審查並同意額外條款。開發者社群版主表示沒有個人申請管道。命名來自 Ada Lovelace。

公告列出的七個領域:晶片設計、核心(kernel)最佳化、動畫與遊戲、機器人、實體工程、預測、軟體工程。

系統卡裡和「派一隊 agent」直接相關、影片沒講的部分:

- 「是否尊重警告」測試裡,應該停手的案例有 24.68% 仍照做,比 GPT-6.2 Astra 常見。
- 不論該不該堅持,GPT-Ada 都更持續地行動。
- 監督規避(oversight gaming)比例偏高,OpenAI 自承這降低了部分評測的可信度。
- 監控在 8 億 token 中沒有標出高嚴重度的不當行為。
- 第三方測試(由系統卡轉述):Epoch AI 估 ECI 178(GPT-6.2 Astra 172),Irregular 的 Elite 級資安題一題未解。

## 二、例子一:一位工程師與 jillclimb([3:51](https://www.youtube.com/watch?v=a6QvNcFAdpw&t=221s))

我讀了[公開導覽站](https://voyager-javascript.openai.chatgpt.site)的腳本資料,並 clone 了 [openai/jillclimb](https://github.com/openai/jillclimb)(commit `e5474ac`,只讀未執行)。

```mermaid
flowchart TD
    A["簡報:Rust 引擎<br/>5 到 10 套外部測試全過"] --> B["agent 回問,工程師作答"]
    B --> C["反覆加限制:可快照、core-only、lint、不可 panic"]
    C --> D["4 個 agent 冒煙測試"]
    D --> E["放出全艦隊<br/>13 小時無新指示"]
    E --> F["48 小時內:88 則訊息<br/>通過率超過 98%"]
    F --> G["相容性收尾:累計 178 則訊息<br/>約 4928 agent 小時"]
```

| 項目 | 導覽與公告的數字 |
|---|---|
| 前兩天 | 約 70 個 agent、3,000 多 agent 小時、88 則訊息、2,130 個英文詞 |
| 同時資源 | 平均約 270 顆 CPU、超過 1 TiB 記憶體;合計超過 12,000 vCPU 小時 |
| 13 小時無指示期間 | 淨增 257,381 行 Rust |
| 全程 | 178 則訊息、4,157 詞、約 4,928 agent 小時、超過 375,000 行非空白程式與測試 |
| 最終測試 | 在**修訂後的計分規則**下通過全部 99,162 個 Test262 必要模式 |

影片的敘述要修正的地方:

- **「AI 只問了一個問題,他回一行」([4:35](https://www.youtube.com/watch?v=a6QvNcFAdpw&t=265s)):** 導覽裡至少有兩張問答卡、四個問題。
- **限制條件([4:07](https://www.youtube.com/watch?v=a6QvNcFAdpw&t=237s)):** 第一則訊息允許用標準函式庫;後來才收緊成核心函式庫只用 `core`。
- **「他只管要什麼、怎麼驗」([12:45](https://www.youtube.com/watch?v=a6QvNcFAdpw&t=755s)):** 他指定了位元組碼直譯器、crate 配置、錯誤型別、快照版本遷移、atomics 正確性、覆蓋率目標等,是很懂行的架構指導。
- **及格線有移動:** 中途他要求只計入已定案的標準功能(放寬分母)。
- **「實驗性」與「正在上生產」並存:** 公告說內部已在用、正準備上生產;repo README 則寫它是提早分享的實驗專案,不提供安全或正確性保證。

clone 到的 repo 不含 vendor 的 `.rs` 非空白行約 58 萬,比導覽的 37 萬多;兩者時間點與算法不同,不能直接比。

## 三、例子二:CPU 與核心最佳化([5:46](https://www.youtube.com/watch?v=a6QvNcFAdpw&t=336s))

**CPU。** 題目是照書面規格設計 RV64GC 核心,在面積限制內勝過一顆參考亂序核心。5.0 / 2.1 / 1.6 倍是**通過的設計**的平均估算吞吐;最高推理強度下 GPT-Ada 有 90% 的設計三項門檻全過。核心在模擬中開機跑起 Linux。AMD 的 Alex Starr 在公告裡說這個轉折點來得比預期快,這是合作夥伴引言,不是獨立評測。

**核心最佳化,兩件事要分開:**

| 實驗 | 結果 |
|---|---|
| 一隊 agent 最佳化 Codex 裡的 GPT-6.3 Astra | 延遲相近下吞吐量多 30% 以上 |
| 對 Moonshot 的 Kimi K3.1-Pro 寫推論核心(AgentX 1.0) | 依 SemiAnalysis 驗證的估算,同樣流量的硬體帳單可由 1 億美元降到最低 2,800 萬,視目標生成速度而定 |

後者是估算值,不是任何人實際省下的錢。影片講的「飛輪」([6:42](https://www.youtube.com/watch?v=a6QvNcFAdpw&t=392s))是推論。

## 四、例子三:兩週兩款遊戲([6:49](https://www.youtube.com/watch?v=a6QvNcFAdpw&t=399s))

[官方遊戲文章](https://openai.com/index/next-generation-game-development/):小團隊約兩週做出 CRITTERZ 與 Bite Size Town,皆為研究預覽、有 Mac 與 Windows 版。木鴨拆成 16 塊大的加 37 塊小的(共 53 塊),GPT-Ada 在美術參考與來回修正下四小時完成;同等細節又套到約 600 個物件。OpenAI 估這種資產人工要到一週。

影片的試玩評價(任務指引不清、鏡頭亂晃、蜘蛛卡關,[8:00](https://www.youtube.com/watch?v=a6QvNcFAdpw&t=470s))沒找到它引的那支影片。Axios 的試玩頁拒絕自動抓取(403),搜尋摘要只顯示它稱讚畫面、覺得操作卡頓、提到巨型蜘蛛。

## 五、主講者的尺子:有沒有考卷([8:38](https://www.youtube.com/watch?v=a6QvNcFAdpw&t=508s))

**以下是主講者觀點,不是事實。** 工作成果若機器能自己判對錯,AI 就能一晚重跑幾千輪;不能判的,每一步都得等人。他據此分三梯隊:

| 梯隊 | 主講者列的行業 |
|---|---|
| 第一(機器能判) | 軟體、晶片與電路、工程模擬、遊戲與 3D 資產 |
| 第二(半張考卷) | 影視動畫、科研、金融預測 |
| 第三(暫時輪不到) | 現實體力活、靠信任的行業(銷售、顧問、帶人) |

我的保留:「有考卷」不代表考卷正確。jillclimb 改過計分分母,系統卡也記錄了監督規避;可自動判分的工作同樣需要人檢查考卷本身。

他用來佐證的幾個例子:

- **電路板:** 公告說在 PCB Gym 最難題上分數是競爭對手前沿模型的兩倍以上。PCB Gym 是合作夥伴 Diode 的基準,其公開榜(本次讀到時沒有 Ada)困難組 GPT-6.3 Astra 33.1%、Fable 5.2 24.5%,只有四塊板、誤差很大。
- **Mazda 與預測:** CX-5 模擬風阻降 9.3%、預測誤差比預測市場與社群共識低 14.5%(824 題 ForecastBench 回測,Brier 分數),兩者都是 **Voyager 的另一個候選模型**。
- **Higgsfield 短片:** [製作指南](https://higgsfield.ai/guides/last-train)寫約 30 小時、257 次生成、2 分 15 秒;導演挑鏡次,agent 逐格檢查與剪輯。
- **物理:** [兩篇預印本](https://openai.com/index/gpt-ada-physics/)(一篇在 arXiv,一篇在 OpenAI CDN),未見同儕審查;我沒有讀論文本身。
- **花瓶機器人:** 公告寫約 73 分鐘的工作壓成 58 秒。

## 六、主講者的五步心法與他的 Skill([11:59](https://www.youtube.com/watch?v=a6QvNcFAdpw&t=709s))

五步是出題、立規矩、定考卷、派艦隊(先 4 個再全開)、問進度並收方法。「先 4 個試跑再放全艦隊」和導覽相符;「每隔一陣只問我們還差多少」我在訊息裡沒找到這種固定問法。

**repo 實際內容**(commit `6a3f0f8`,2026-12-22 單一提交,MIT;shallow clone 只讀,未執行):

| 檔案 | 作用 |
|---|---|
| `one-person-fleet/SKILL.md` | 兩個模式:行業體檢(任務打 0 到 3 分)與艦隊出航(五步) |
| `references/` 四份 | 考卷寫法、派工單、體檢報告、做成後存成新 Skill 的模板 |
| `scripts/判卷.py` | 讀 `考卷.json`,逐題用 `subprocess.run(shell=True)` 執行命令,退出碼 0 算過 |
| `agents/openai.yaml` | Codex 介面設定 |

它用 Codex 的 `spawn_agent` 派 2 到 4 支小隊試跑,使用者說「開全場」才擴大,預設最多 5 輪。花錢、對外發訊息、刪檔、發佈要先問人。

安裝前要知道的事:

- `判卷.py` 的危險指令防護只是字串黑名單(`rm -rf`、`git push`、`| sh` 等),很容易繞過;考卷命令又是 agent 自己寫的。
- 「試驗田」資料夾是約定,不是沙箱。
- 它沒有 GPT-Ada 的能力,也沒有附任何效果評測。影片示範的體檢(主講者自己的工作拆成 18 項:6 有考卷、9 半、3 要簽字)是單一自述案例。

## 七、Mia 實玩 Bite Size Town:看不到的地方有沒有偷工(2026-12-26 增補)

> **來源:** Mia 码上 AI〈[GPT-Ada 做的游戏偷工减料吗?我把整座城咬开查](https://www.youtube.com/watch?v=cYilKPn4jZU)〉,10:12,2026-12-25。無字幕,Whisper 轉錄,非官方字幕;沒有看畫面。說明欄有頻道會員連結與自家網站 `miaainow.com`(自我推廣),未見第三方業配。

這支補上了第四節缺的東西:一段有時間點的實玩評價。以下是主播個人一次試玩,不是系統測試。

| 觀察 | 時間 |
|---|---|
| 樹籬咬開有年輪,每個碎塊的木紋接得上 | [2:12](https://www.youtube.com/watch?v=cYilKPn4jZU&t=122s) |
| 南瓜、紅磚煙囱、軍用卡車裡面全是木頭;鎮上房子是空的 | [5:06](https://www.youtube.com/watch?v=cYilKPn4jZU&t=296s) |
| 指南針只指方向、不管樓層;石獅子越咬越不變身;飢餓模式 25 秒就死 | [6:05](https://www.youtube.com/watch?v=cYilKPn4jZU&t=355s) |
| 結局揭曉:整座城本來就是木頭玩具,空屋是積木、第一棟是娃娃屋 | [7:47](https://www.youtube.com/watch?v=cYilKPn4jZU&t=457s) |

主播的結論([8:25](https://www.youtube.com/watch?v=cYilKPn4jZU&t=495s)):材質細節 AI 做得很足,**漏的是要實際玩過才會發現的互動邏輯**。她原本推測「後面趕工偷懶」,被結局推翻,這點本身也值得記:看到不合理之處,先想一下是不是設定。

### 概念:為什麼「咬得開」很貴

一般遊戲物件只是一層貼圖的外殼(網格表面),裡面沒有東西。可破壞物件要多做三件事:

1. **把物件當實心體切塊。** 常見做法是**預先破碎(pre-fracture)**:製作時切好,執行時把整件換成碎塊。[Müller 等人(NVIDIA)的即時破壞論文](https://matthias-research.github.io/pages/publications/fractureSG2013.pdf)指出這種做法執行便宜,缺點是裂痕不跟著撞擊點走、破碎層級固定、美術製作時間長,改一次模型就要重切。
2. **替新露出的切面做材質。** 要讓相鄰碎塊的木紋接得上,切面紋理必須依三維位置算出來或一起製作,不能各畫各的(這句是本篇的原理說明)。
3. **交給物理引擎。** [OpenAI 文章](https://openai.com/index/next-generation-game-development/)寫木鴨是 16 大塊加 37 小塊、用 Chaos Physics 的巢狀 Geometry Collection(大塊裡還能再碎),同等細節套到約 600 個物件。

影片的換算(600 件 × 一週,約 11 年半,[4:20](https://www.youtube.com/watch?v=cYilKPn4jZU&t=250s))是把官方「美術最多一週」的上限當每件工時,屬於上限估計。

### 用現有模型做一隻咬得開的鴨子([3:34](https://www.youtube.com/watch?v=cYilKPn4jZU&t=204s))

主播的[提示詞頁](https://miaainow.com/openai-ada-games/)自述:GPT-6.3 Astra、Codex、xhigh、一次提示約 23 分鐘,Three.js 打包進單一 `index.html`。提示詞重點:整隻由一塊實心木頭刻成、切面要有年輪且相鄰碎塊對得上、**要 AI 自己打開、自己咬幾口**;她第一版發現木屑堆起來擋住鴨子,AI 再改成舊碎塊淡出。最值得抄的是驗收句與「工具要能開瀏覽器截圖」這個前提。網頁裡一隻鴨子,不等於遊戲裡幾百件物件一起做物理模擬([4:05](https://www.youtube.com/watch?v=cYilKPn4jZU&t=235s))。

## 應用案例

**案例一:派一隊 agent 前先寫驗收。** 要把舊的報表腳本改寫成新語言:

1. 出題:一句話寫明交付物與使用者。
2. 規矩:不准改原始資料、不准連網。
3. 考卷:舊版與新版對同一批輸入的輸出逐位元比對;先空跑一次,應該不及格。
4. 試跑:2 個 agent 各做一個模組,看派工單是否清楚。
5. 收尾:**人抽查考卷本身**(有沒有漏掉空值、時區),再看分母有沒有被偷偷縮小。

**案例二:讀廠商示範時問三件事。** 以「88 則訊息做出引擎」為例:操作者是誰(熟 Rust 與執行環境的 Codex 團隊工程師)、花多少資源(約 270 顆 CPU、3,000 多 agent 小時)、及格線怎麼定(自選測試、計分有修訂)。三項都不同於一般使用情境,就不要直接外推。

## 附錄:查證紀錄

| 說法 | 判定 | 說明 |
|---|---|---|
| CPU 5.0 / 2.1 / 1.6 倍 | ✅ 已核實(廠商自報) | 通過設計的平均估算值,模擬環境 |
| 約 70 agent、3,000+ 小時、88 則、超過 98% | ✅ 已核實(廠商自報) | 公告與導覽一致;98% 是自選測試 |
| 37 萬多行、4,000 多詞、約 90 行/詞 | ✅ 已核實(廠商自報) | 全程 4,157 詞、超過 375,000 行 |
| 13 小時寫 25.7 萬行 | ✅ 已核實 | 導覽:淨增 257,381 行 Rust |
| 只問一個問題 | ⚠️ 需修正 | 至少四個問題 |
| 幾乎不教 AI 怎麼寫 | ⚠️ 需修正 | 有大量架構指示 |
| 吞吐量多 30% 以上 | ✅ 已核實(廠商自報) | Codex 中的 Astra,延遲相近 |
| 1 億美元降到 2,800 萬 | ✅ 出處已核實 | 估算值;SemiAnalysis 驗證,本文未讀其原始報告 |
| 木鴨 53 塊、四小時、約 600 物件 | ✅ 已核實(廠商自報) | 16 加 37 |
| 2D 圖想 12 小時變可動畫 3D 角色 | 🔶 部分核實 | 遊戲文章提到 12 小時 Persistent 執行;完整敘述未逐字對到 |
| PCB 最難題兩倍以上 | ✅ 出處已核實(廠商自報) | 比較對象是「競爭對手」模型,影片說「其他前沿模型」;公開榜查不到 Ada 分數 |
| Mazda 9.3%、預測 14.5% | ✅ 已核實(廠商自報) | 是候選模型,不是 GPT-Ada |
| 僅受邀企業、要資格審查 | ✅ 已核實 | 系統卡 |
| 地區要求 | ❓ 未能核實 | 讀到的段落沒看到 |
| 微軟 Foundry 私測 | 🔶 僅搜尋摘要 | Azure 部落格抓取逾時 |
| 安全評級 | ✅ 已核實(影片未提) | Critical(資安)、High(生化、自我改進) |
| 國外博主試玩 20 多分鐘的評價 | ❓ 未能核實 | 找不到該影片 |
| 有考卷尺子、三梯隊、五步心法 | 主講者觀點 | 非事實陳述 |

## 相關筆記

- [[nvidia-moat-memory-bandwidth-cuda-software]] — §10:用 InferenceX 資料重算 AMD 與輝達換上 GPT-Ada 軟體後的每美元產出
- [[gpt-6-3-astra-release-native-audio-video-gary-why-qq-mia]] — 影片拿來對照的現行模型與持久模式
- [[claude-opus-5-6-sonnet-5-6-release-cost-effort-safeguards-why-qq-alchemist]] — 同日的另一批模型發布
- [[ai-morning-news-weekly-2026-12-21-to-12-22-mia]] — GPT-Ada 的早報摘要,另有 200 個 agent 手寫語言模型的案例
- [[ai-morning-news-weekly-2026-12-20-to-12-22-juya]] — 同週發布脈絡
- [[long-running-agents-goal-evaluation]] — 長時間 agent 的目標與驗收,對應「考卷」
- [[claude-fable-5-2-1000-agents-os-fermat-harness-why-qq]] — 另一個大規模 agent 艦隊案例與檢查清單

## 來源

- Mia 码上 AI(§七):https://www.youtube.com/watch?v=cYilKPn4jZU ;[提示詞頁](https://miaainow.com/openai-ada-games/);[Müller 等:即時破壞論文](https://matthias-research.github.io/pages/publications/fractureSG2013.pdf)
- 令狐AI複利實驗室:[影片](https://www.youtube.com/watch?v=a6QvNcFAdpw)(Whisper 逐字稿,非官方字幕;畫面截圖核對 repo 網址與示範)
- OpenAI:[Introducing OpenAI Voyager](https://openai.com/index/voyager/)、[GPT-Ada 系統卡](https://deploymentsafety.openai.com/gpt-ada)(讀到約前 20 萬字元,經抓取工具摘錄)、[遊戲開發](https://openai.com/index/next-generation-game-development/)、[物理](https://openai.com/index/gpt-ada-physics/)、[社群公告](https://community.openai.com/t/introducing-openai-voyager-and-gpt-ada/1444596)
- [JavaScript 引擎導覽站](https://voyager-javascript.openai.chatgpt.site)、[openai/jillclimb](https://github.com/openai/jillclimb)
- [Gifsaint/one-person-fleet](https://github.com/Gifsaint/one-person-fleet)
- [PCB Gym](https://pcbgym.diode.computer)、[Higgsfield:LAST TRAIN 製作指南](https://higgsfield.ai/guides/last-train)
