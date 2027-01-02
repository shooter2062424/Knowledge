# 第 143 期:GNM、Rattle、Cinetic、Anarlog 與 Argus

> **主題分類:**科技 / GitHub 週報(3D 數字人模型、可驗證程式語言、程式做動畫的 skill、本機會議筆記、任務管理器)
> **來源:**IT咖啡馆〈「Github一周热点143期」谷歌开源 3D 数字人模型、Anthropic 自己做了一门编程语言、用代码做动画的 Skill〉,2026-12-26 首播,片長 8 分 7 秒(`sc-jtlUkm-8`)。
> **字幕類型:**抓取時沒有字幕,逐字稿以 CPU 版 faster-whisper `large-v3-turbo` 轉錄,非官方字幕。時間點取自帶時間逐字稿,部分畫面另行截圖核對。專名以說明欄和 GitHub 為準。
> **整理日期:**2026-12-26
> **立場:**說明欄只有五個專案清單,沒有業配字樣。作者提到自己另有一套在用的動畫 skill。影片沒提但要知道:Argus 的 README 有付費贊助商橫幅(ZhenAPI,賣大模型 API),Anarlog 有付費的 Pro 雲端服務,Cinetic 作者掛 GitHub Sponsors。

## 重點整理

- **GNM**:Google 開源的參數化 3D 人體模型(Apache-2.0),目前有頭部模型、單鏡頭擬合工具,以及全身模型預覽版。
- **Rattle**:Anthropic 的研究預覽程式語言,契約要附機器可檢查的證明。官方明說不維護、未經安全稽核。
- **Cinetic**:讓 coding agent 用程式做動畫短片的 skill(MIT)。
- **Anarlog**:本機優先的 AI 會議筆記,不派機器人進會議(社群版 MIT,`enterprise/` 另有商業授權)。
- **Argus**:Rust 寫的 Windows 任務管理器(AGPL-3.0),附唯讀 MCP。
- 片尾兩份資料:Amplifying 的《Coding Agents in 2026》(110 頁)和《电影与剧集 AI 制作白皮书》。兩份都沒附連結,本次查不到原始出處。

```mermaid
flowchart TD
    W["第 143 期"] --> A["GNM<br/>3D 人體模型"]
    W --> B["Rattle<br/>可驗證語言"]
    W --> C["Cinetic<br/>程式做動畫"]
    W --> D["Anarlog<br/>本機會議筆記"]
    W --> E["Argus<br/>任務管理器"]
```

---

## 1. GNM:參數化 3D 數字人模型([0:20](https://www.youtube.com/watch?v=sc-jtlUkm-8&t=10s))

- **連結:**<https://github.com/google/GNM>(專案頁 <https://google.github.io/GNM/>,Head 技術報告 <https://arxiv.org/abs/2607.23687>)
- **名字:**README 說唸法同 genome。
- **用途:**一套 3D 人體模型加表情捕捉工具。影片示範同一段表演套到四個不同虛擬角色,眼神和嘴角保持一致([0:46](https://www.youtube.com/watch?v=sc-jtlUkm-8&t=36s))。
- **亮點:**長相、表情、頭部轉動拆成獨立參數,牙齒、舌頭、瞳孔也能單獨調([1:11](https://www.youtube.com/watch?v=sc-jtlUkm-8&t=61s))。

![GNM 線上示範的 Identity 參數滑桿,影片畫面](assets/issue-143/gnm-identity-sliders.jpg)

*IT咖啡馆第 143 期影片畫面。長相是一組可拉的線性係數:頭部、牙齒、眼球各有自己的主成分。*

- **從影片反推參數**([1:19](https://www.youtube.com/watch?v=sc-jtlUkm-8&t=69s)):`GNM Head Prediction`(2026-12-17 發布)先用同一組身分參數鎖住「這是誰」,再逐幀算表情和姿勢,最後可轉成 68 個 OpenXR 表情參數去驅動別的角色。
- **全身預覽版**([1:53](https://www.youtube.com/watch?v=sc-jtlUkm-8&t=103s),2026-12-21 發布):64 個控制關節加 24 個四肢扭轉輔助關節,共 88 關節;單一網格 37,105 頂點,身分 352 維、表情 383 維、姿勢 195 自由度(README_BODY)。

```mermaid
flowchart LR
    V["單鏡頭影片"] --> I["身分參數<br/>全片共用一組"]
    V --> E["逐幀表情與姿勢"]
    I --> M["GNM Head 網格"]
    E --> M
    E --> X["68 個 OpenXR 表情參數"]
    X --> C["驅動其他虛擬角色"]
```

- **試用:**官方有 Colab notebook。本機安裝需 Python 3.12 以上,渲染用 Mitsuba(CPU 後端要 LLVM),影片輸出要 ffmpeg。
- **提醒:**全身模型標示為 preview。表情捕捉涉及真人臉部資料,拿別人的影片去擬合前要取得同意。

## 2. Rattle:Anthropic 的可驗證程式語言([2:19](https://www.youtube.com/watch?v=sc-jtlUkm-8&t=129s))

- **連結:**<https://github.com/anthropics/rattle>
- **三個部分**([2:28](https://www.youtube.com/watch?v=sc-jtlUkm-8&t=138s)):`rattle/`(語言、編譯器、標準庫)、`antt/`(AnTT,寫契約和證明的依賴型別理論與證明助手)、`x86-model/`(x86 處理器與 Linux process 的形式化模型)。
- **想解的問題**([2:35](https://www.youtube.com/watch?v=sc-jtlUkm-8&t=145s)):程式多半由 AI 寫之後,怎麼證明它是對的。人審簡短的 `requires`/`ensures` 契約,實作和最佳化交給 AI,AnTT 檢查證明。
- **示範**([2:57](https://www.youtube.com/watch?v=sc-jtlUkm-8&t=167s)):經驗證的 zlib 解壓,三套實作符合同一份 500 行規格,最快那套含手寫 AVX-512 組語。README 另說整檔解壓約比 libdeflate 快 1.5 倍(官方自稱的初步 benchmark)。
- **限制**([3:17](https://www.youtube.com/watch?v=sc-jtlUkm-8&t=187s)):研究預覽、不維護、不收貢獻;未經安全稽核,不該用來部署或驗證不受信任的程式碼。Source 語法本身沒有形式語意,前端把原始碼轉成 MIR 這步是「信任」而非證明。
- **作者看法**([3:23](https://www.youtube.com/watch?v=sc-jtlUkm-8&t=193s)):早期科研方向,思考價值大於工程意義。
- 本庫 [[rust-rattle-zero-ai-coding-languages-72-rounds-hidden-tests-why-qq|Rust / Rattle / Zero 72 回合實測]]有更細的拆解。注意那個實驗用 `--unproved` 跳過證明,沒測到 Rattle 的核心賣點。

## 3. Cinetic:用程式做動畫短片的 skill([3:32](https://www.youtube.com/watch?v=sc-jtlUkm-8&t=202s))

- **連結:**<https://github.com/Leonxlnx/cinetic>
- **用途:**給 coding agent 一份 brief,寫腳本、做畫面、對音樂、檢查匯出,交付影片和可改的原始碼。
- **v3 的改變**([3:53](https://www.youtube.com/watch?v=sc-jtlUkm-8&t=223s)):舊版和 Remotion 綁得緊;v3 的 Cinetic Studio 可繼續用 Remotion,也可用內附 Python 工具加 FFmpeg 本機渲染。
- **流程**([4:07](https://www.youtube.com/watch?v=sc-jtlUkm-8&t=237s)):

```mermaid
flowchart TD
    A["分析需求與創意"] --> B["分鏡、運鏡、轉場"]
    B --> C["文案、畫面、聲音排上時間軸"]
    C --> D["寫動畫程式"]
    D --> E["先測最難的鏡頭"]
    E --> F["整片渲染"]
    F --> G["逐幀、節奏、視覺檢查"]
    G -->|"不過就改"| D
```

- **安裝:**

```bash
npx skills add Leonxlnx/cinetic --skill cinetic-studio
# Claude Code plugin:
# /plugin marketplace add Leonxlnx/cinetic
# /plugin install cinetic@cinetic
```

- **作者建議**([5:00](https://www.youtube.com/watch?v=sc-jtlUkm-8&t=290s)):大模型同時扮演導演、設計師、工程師、審片人,換模型效果差很多。入門者直接用強模型,甚至不要用 skill([5:16](https://www.youtube.com/watch?v=sc-jtlUkm-8&t=306s));深度使用者讀 skill 的思路做自己的版本。
- **授權注意:**skill 本身 MIT,但音效目錄連到的錄音各有條款,成片要自己附授權標示。

## 4. Anarlog:本機優先的會議筆記([5:30](https://www.youtube.com/watch?v=sc-jtlUkm-8&t=320s))

- **連結:**<https://github.com/fastrepl/anarlog>(官網 <https://anarlog.so>)
- **做法**([5:41](https://www.youtube.com/watch?v=sc-jtlUkm-8&t=331s)):不派 bot 進會議,直接錄麥克風和系統音訊,所以和用哪套會議軟體無關。
- **本地轉錄**([5:54](https://www.youtube.com/watch?v=sc-jtlUkm-8&t=344s)):有 macOS、Windows、Linux(後兩者 beta)。邊開會邊在本機轉字需要支援的 Apple Silicon Mac;Windows、Linux 的內建 Whisper 是整批轉,不是即時。
- **分工可換**([6:16](https://www.youtube.com/watch?v=sc-jtlUkm-8&t=366s)):語音轉文字和摘要模型分開選,例如本機 Whisper 轉錄、Ollama 做摘要。
- **給 agent 查**([6:26](https://www.youtube.com/watch?v=sc-jtlUkm-8&t=376s)):`anarlog` 指令同時是 CLI 和本機 MCP server(`anarlog mcp`),直接讀本機資料庫。Mac App Store 版沒內建,要自己從原始碼裝。
- **安裝:**

```bash
brew install --cask anarlog            # macOS 15+
winget install --id XPDLN196NKSW10 --source msstore   # Windows,需先裝 VC++ runtime
```

- **影片沒講的:**本機錄音和筆記不用帳號,但 **Pro 方案的 CloudSync 預設開啟**(可在 Settings → Sync 關),官方雲端在美國;官方也明說沒有宣稱 SOC 2、ISO 27001 或 HIPAA。
- ⚠️ 錄會議要遵守當地法律與公司規定。沒有 bot 進場,代表與會者看不出你在錄,更應該先告知。

## 5. Argus:Windows 任務管理器([6:32](https://www.youtube.com/watch?v=sc-jtlUkm-8&t=382s))

- **連結:**<https://github.com/Ray-lea/Argus>(官網 <https://argustask.com/>)
- **賣點是快**([6:49](https://www.youtube.com/watch?v=sc-jtlUkm-8&t=399s)):官方量測冷啟動 739 ms 對系統任務管理器 2,970 ms,換頁排序 28–52 ms 對 127–871 ms(閒置電腦中位數)。這是作者自測。
- **功能:**進程樹、每核心效能與溫度、保留 30 天歷史、查檔案被誰占用、依埠號找行程並斷線、服務與啟動項管理、可取代 `Ctrl+Shift+Esc`。
- **AI 存取**([7:06](https://www.youtube.com/watch?v=sc-jtlUkm-8&t=416s)):本機 MCP,**唯讀、預設關閉**,不提供命令列、帳戶名、網路連線。讀到的資料仍可能被 AI 客戶端送到模型服務。
- **隱私:**README 與 PRIVACY.md 說沒有遙測和自動當機回報;自動更新檢查預設開,下載失敗會走第三方 GitHub 代理(可設成只連 GitHub)。
- **系統需求:**Windows 10 22H2 以上,x64 或 ARM64。有免安裝版([7:13](https://www.youtube.com/watch?v=sc-jtlUkm-8&t=423s))。

## 6. 片尾兩份資料([7:22](https://www.youtube.com/watch?v=sc-jtlUkm-8&t=432s))

- **《Coding Agents in 2026》**:畫面顯示出版者是 Amplifying,標 December 2026,共 110 頁,開頭是「一月開發者把 bug 交給 agent 修,十二月能用白話描述一個簡單 app 讓 agent 做出可跑版本」。沒附連結,搜尋未找到原始頁面。
- **《电影与剧集 AI 制作白皮书》**:畫面顯示 44 頁、頁尾署名「AI未来电影研究院」。畫面那頁把鏡頭分三類:A 類純 AI、B 類混製(沿用真人表演或加工原片)、C 類實拍。同樣沒附連結,未找到原始出處。
- 作者的觀點([7:56](https://www.youtube.com/watch?v=sc-jtlUkm-8&t=466s)):與其期待 AI 取代一切,明年更有價值的是 AI 和人怎麼互補。

## 應用案例

- **虛擬主播原型**:用自己的口播影片跑 GNM Head Prediction,拿到 OpenXR 表情參數驅動卡通角色。先確認授權和肖像同意。
- **只審契約的工作流**:團隊沒打算換語言,也能借 Rattle 的思路:請 AI 交實作前,先由人寫並審輸入假設與後置條件,再要求 AI 附能打臉舊版的測試。
- **產品更新短片**:用 Cinetic 做 20 秒功能介紹,brief 寫清楚長度、比例、要證明的一件事;同一份 brief 另跑一次不掛 skill 的版本比較。
- **不能外傳內容的會議**:Anarlog 用本機轉錄加 Ollama 摘要,關掉 CloudSync,開會前口頭告知錄音。
- **查「剛剛為什麼卡」**:讓 Argus 常駐,事後在歷史頁點卡頓那個時段看誰最忙。

## 附錄:查證紀錄

查證日期 2026-12-26。star 數由 `gh api repos/<owner>/<repo>` 取得;五個 repo 都 `git clone --depth 1` 到暫存讀文件(Rattle 在 Windows 簽出不完整,以 `git show` 讀 README),讀完刪除。未執行任何專案程式。

| 專案 | Star | 授權 | 建立日期 | 主要語言 |
|---|---|---|---|---|
| google/GNM | 9,815 | Apache-2.0 | 2026-03-23 | Python |
| anthropics/rattle | 33,265 | Apache-2.0 | 2026-12-17 | Rust |
| Leonxlnx/cinetic | 12,941 | MIT | 2026-09-28 | TypeScript |
| fastrepl/anarlog | 14,463 | MIT(`enterprise/` 為商業授權) | 2024-12-09 | Rust |
| Ray-lea/Argus | 37,370 | AGPL-3.0 | 2026-10-12 | Rust |

| 主張 | 影片時間 | 一手來源 | 結果 |
|---|---|---|---|
| GNM 長相、表情、牙齒、瞳孔參數分開 | [1:11](https://www.youtube.com/watch?v=sc-jtlUkm-8&t=61s) | README_BODY、影片示範畫面 | ✅已核實 |
| 身分鎖定後逐幀解表情,轉 68 個 OpenXR 參數 | [1:29](https://www.youtube.com/watch?v=sc-jtlUkm-8&t=79s) | `gnm/prediction/README.md` | ✅已核實 |
| 頁面影片由 Gemini Omni 生成 | [1:47](https://www.youtube.com/watch?v=sc-jtlUkm-8&t=97s) | `docs/prediction/index.html` 有此註記 | ✅已核實 |
| 全身版 24 個輔助關節、共 88 個 | [2:03](https://www.youtube.com/watch?v=sc-jtlUkm-8&t=113s) | README_BODY | ✅已核實 |
| Rattle 三部分、契約加 AnTT 證明 | [2:28](https://www.youtube.com/watch?v=sc-jtlUkm-8&t=138s) | README | ✅已核實 |
| zlib 三套實作、約 500 行規格 | [2:59](https://www.youtube.com/watch?v=sc-jtlUkm-8&t=169s) | README | ✅已核實 |
| Cinetic 3.0 不再綁定 Remotion | [3:55](https://www.youtube.com/watch?v=sc-jtlUkm-8&t=225s) | README「Rendering locally」 | ✅已核實 |
| Cinetic 作者推薦 GPT 6.3 或 Opus 5.5 | [5:00](https://www.youtube.com/watch?v=sc-jtlUkm-8&t=290s) | README、`cinetic-studio/SKILL.md`、`docs/` 未找到 | ❓未能核實 |
| Anarlog 不派 bot、可本機轉錄、有 CLI 與 MCP | [5:41](https://www.youtube.com/watch?v=sc-jtlUkm-8&t=331s) | README | ✅已核實 |
| 首次啟動附一場錄好的範例會議 | [6:00](https://www.youtube.com/watch?v=sc-jtlUkm-8&t=350s) | 只在 repo 內粗查,未找到對應文件 | ❓未能核實 |
| Argus 啟動比系統任務管理器快 | [6:55](https://www.youtube.com/watch?v=sc-jtlUkm-8&t=405s) | README 對比表(作者自測) | ✅已核實(限官方量測) |
| Amplifying 報告 110 頁 | [7:26](https://www.youtube.com/watch?v=sc-jtlUkm-8&t=436s) | 只有影片畫面 | ❓未能核實內容 |

### 字幕還原

| 逐字稿寫法 | 時間 | 正確 / 推定 |
|---|---|---|
| Geno、Gino | 0:20 起 | GNM(唸作 genome) |
| head prediction | 1:27 | GNM Head Prediction |
| Rato、Anthoropic、Ant | 2:19 起 | Rattle、Anthropic、AnTT |
| 集行短的約定 | 2:46 | 極簡短的契約(推定) |
| ZLab | 2:59 | zlib |
| Synetik、Synetica、SQL 文件 | 3:32 起 | Cinetic、SKILL 文件(推定) |
| 竹針、審騙人 | 4:22、4:53 | 逐幀、審片人 |
| Analog、撞眼的 Record、Visper、Olama | 5:30 起 | Anarlog、醒目的 Record 鈕(推定)、Whisper、Ollama |
| Argos | 6:32 | Argus |
| 110 年、巨集 | 7:26、7:40 | 110 頁、劇集(依畫面) |

## 相關筆記

- [[issue-142]]:上一期
- [[rust-rattle-zero-ai-coding-languages-72-rounds-hidden-tests-why-qq]]:Rattle 與 Rust、Zero 的隱藏測試實驗
- [[riemann-hypothesis-alpoge-claude-lean-proof-agent-alchemist-why-qq]]:Rattle README 提到的黎曼猜想證明背景
- [[ai-live2d-vtuber-see-through-anime25drig-pipeline-mia]]:另一條做虛擬角色的路線,2D 拆層綁骨
- [[opus-5-5-video-agent-tool-selection-self-check]]:agent 做影片時的工具選擇與自我檢查
- [[voice-input-ai-context-transformation]]:語音轉文字進入 AI 工作流的另一面
- [[annual-2026-it-coffee-20270101|IT咖啡馆 2026 GitHub 年度盤點]]:全年 Agent 主線回顧,本期之後的年度總結

## 來源

- 影片:[「Github一周热点143期」谷歌开源 3D 数字人模型、Anthropic 自己做了一门编程语言、用代码做动画的 Skill](https://www.youtube.com/watch?v=sc-jtlUkm-8)(IT咖啡馆,2026-12-26)。逐字稿以 CPU 版 faster-whisper `large-v3-turbo` 轉錄,非官方字幕。
- GNM:<https://github.com/google/GNM>(讀 `README.md`、`gnm/shape/README_BODY.md`、`gnm/prediction/README.md`)
- Rattle:<https://github.com/anthropics/rattle>(讀 `README.md`)
- Cinetic:<https://github.com/Leonxlnx/cinetic>(讀 `README.md`、`skills/cinetic-studio/SKILL.md`)
- Anarlog:<https://github.com/fastrepl/anarlog>(讀 `README.md`、`LICENSING.md`)
- Argus:<https://github.com/Ray-lea/Argus>(讀 `README.md`、`PRIVACY.md`)
