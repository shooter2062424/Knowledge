# Sakana AutoSim:讓編程 agent 從觀測資料寫出可讀的物理模擬器(程式化回歸;Why QQ + 論文與原始碼核實)

> **來源:** YouTube「为什么叫QQ」〈别再喂显卡拟合下一帧了,Sakana AI 让智能体直接手写物理引擎〉(2026-12-11,11 分 37 秒,影片 ID `oUyv-K09vhw`,**官方 zh-Hans 字幕**,帶時間)。
> **核實方式:** 讀了論文 *Programmatic Discovery of Physical Dynamics*(arXiv [2612.11280](https://arxiv.org/abs/2612.11280) v2 HTML 全文含附錄)、Sakana 互動部落格 [pub.sakana.ai/autosim](https://pub.sakana.ai/autosim/) 與它的示範卡資料,並 `git clone` [SakanaAI/AutoSim](https://github.com/SakanaAI/AutoSim)(HEAD `9768e5f`)讀 README、安裝與 agent 文件、評估器與沙箱程式碼。論文表 3–5 的逐格數字沒逐一對,只對正文與圖說的彙總。
> **立場:** 影片無業配。論文與部落格是 Sakana 自己的研究宣傳;四位作者都在 Sakana AI,比較對象中的程式搜尋基線 ShinkaEvolve 也是 Sakana 自家系統。

## TL;DR

1. **在做什麼:** 給一段物理系統的觀測軌跡,AutoSim 讓編程 agent(Claude Code、Codex 等)反覆改寫一支「推演函數」,最後交出一份人看得懂、能本機跑、能再修改的數值模擬器原始碼,而不是一個黑箱神經網路。論文叫這個做法「程式化回歸」(programmatic regression)。
2. **為什麼可信一點:** 每版程式都交給**框架裡獨立的評估器**在保留資料上跑分,agent 改不到考卷;所有版本、分數、分析都存在 SQLite 知識庫,可以回頭從舊分支重來。
3. **成績(已核實):** 20 個資料集中有 9 個拿到最低的最終步中位誤差;12 個成熟模擬全部贏過四種神經網路。**但**:在真實觀測資料上表現普通,其中兩個資料集**沒有任何方法贏過「直接重複最後一幀」**,影片沒講。
4. **影片要修正的三處:** 「八種方法同台」其實含 AutoSim 本身,基線只有 7 個;「1.9 秒比 6.6 秒」的 6.6 秒只是最慢的 DISCO,其他神經網路只要 0.14–0.2 秒;影片講的「剪切流一路演進到帶上限的次網格項」出自部落格示範卡,不是論文人工審查的那三支程式。
5. **自己試要注意:** 只支援 macOS 與 Linux;AutoSim 呼叫 agent 時**關掉了核准提示**,macOS 上 agent 擁有你帳號的完整檔案權限。

```mermaid
flowchart LR
    A["觀測軌跡<br/>+ 領域說明"] --> S["① 選版本<br/>(agent 從知識庫挑父程式)"]
    S --> M["② 改程式<br/>(agent 寫 rollout 函數)"]
    M --> E["③ 獨立評估<br/>(框架在保留資料上跑分)"]
    E --> N["④ 歸因分析<br/>(agent 寫誤差報告)"]
    N --> K[("SQLite 知識庫<br/>程式、分數、分析、譜系")]
    K --> S
    K --> O["最佳模擬器原始碼<br/>(Julia 或 Python)"]
```

## 1. 問題:神經網路預測下一幀,科學家為什麼不敢用

影片開頭([0:12](https://www.youtube.com/watch?v=oUyv-K09vhw&t=2))把對照組講得很清楚:常見做法是拿大量歷史資料訓練神經網路(傅立葉神經算子 FNO、U-Net 等),預測下一幀的雲圖或流場。這類模型短步長很準、推論很快,但([1:16](https://www.youtube.com/watch?v=oUyv-K09vhw&t=66)起)長時間推演時小誤差會層層放大,科學家也無法打開權重檢查能量、動量守恆,更沒法把其中一個物理機制拆出來,放進實驗室現有的模擬軟體。

另一條路是符號回歸([1:44](https://www.youtube.com/watch?v=oUyv-K09vhw&t=94)):從資料搜出一行簡潔的偏微分方程。問題是([2:02](https://www.youtube.com/watch?v=oUyv-K09vhw&t=112))光有方程跑不出模擬,網格、離散格式、時間積分器、邊界條件都得人先搭好;骨架和真實物理錯位,方程再像也會發散。

**AutoSim 的做法:** 把搜尋範圍從「一行方程」擴大到「整支可執行的模擬程式」([2:30](https://www.youtube.com/watch?v=oUyv-K09vhw&t=140)),方程和數值方法放在同一份程式碼裡一起搜。

## 2. 介面只有一個函數(已核實)

論文 Eq. 1:候選程式定義一個函數,輸入**初始觀測窗、系統 metadata、時間步長 Δt、要推演的步數 T**,輸出未來的狀態序列;另可選一個 `fit(train)` 做參數擬合。附錄 A.1:「系統不規定候選程式的方程、參數數量、求解器或積分步長。」影片 [2:45](https://www.youtube.com/watch?v=oUyv-K09vhw&t=155) 的描述與原文一致。

repo 附的最小範例 `examples/damped-wave/autosim/tools/reference_damped_wave.py` 就是這個介面(阻尼波的頻譜解):

```python
def rollout(initial_window, scalars, dt, n_steps):
    damping, speed = float(scalars[0]), float(scalars[1])
    last = np.asarray(initial_window[-1], dtype=np.float64)       # [ny, nx, 1]
    nx = last.shape[1]
    spectrum = np.fft.rfft(last, axis=1)
    wavenumber = 2.0 * np.pi * np.fft.rfftfreq(nx, d=1.0 / nx)
    out = np.empty((n_steps, *last.shape))
    for k in range(1, n_steps + 1):
        t = k * dt
        phase = np.exp(-1j * wavenumber * speed * t / (2.0 * np.pi))[None, :, None]
        out[k - 1] = np.exp(-damping * t) * np.fft.irfft(spectrum * phase, n=nx, axis=1)
    return out
```

⚠️ 影片沒講:論文主實驗裡 agent 產生的是 **Julia** 程式(附錄 B.3 有和 Python 的比較),Python 介面主要用於範例。

## 3. 四步迴圈與獨立評估器

| 影片說法 | 判定 | 原文怎麼寫 |
|---|---|---|
| 四步:選版本、改程式、獨立評估、歸因分析([3:22](https://www.youtube.com/watch?v=oUyv-K09vhw&t=192)) | ✅ 已核實 | 部落格:Selection、Modification、Evaluation、Analysis。論文:每輪用**三次獨立的 agent 呼叫**選父程式、改程式、分析結果;評估由框架執行,不經過 agent |
| 在保留的驗證軌跡上跑;短中長三個跨度的正規化 RMSE;空間 Pearson 相關維持在 0.8 以上的時間比例([3:48](https://www.youtube.com/watch?v=oUyv-K09vhw&t=218)) | ✅ 已核實並補細節 | 三個跨度是 t+4、t+16、t+32,另加最終步;vRMSE 用每個場的空間變異數正規化 |
| 這套隔離「彻底堵死」agent 改測試刷分([4:03](https://www.youtube.com/watch?v=oUyv-K09vhw&t=233)) | ⚠️ 需修正 | 論文確實說分離評估是為了防 reward hacking,但也自承:「搜尋 agent 看得到驗證窗」,而且「沙箱讓其他 run 的檔案可讀,不保證跨 run 的測試隔離」。說「徹底」過頭 |

repo 的隔離實作在 `py/autosim_eval/sandbox.py`:Linux 上用 bubblewrap 把整個檔案系統掛成唯讀、斷網,再把資料集目錄換成空的 tmpfs:

```python
"--ro-bind", "/", "/",          # whole fs visible but read-only ...
"--unshare-net",                # no exfiltration / re-download of data
"--die-with-parent",
...
for root in block:                  # replace each dataset dir with empty tmpfs
    argv += ["--tmpfs", root]
```

候選程式由 `py/autosim_eval/runner.py` 的 `_spawn_simulation_child()` 在獨立子程序執行;每輪主流程是 `src/loop/discovery.ts` 的 `runIteration()`。

## 4. 知識庫與人類介入

| 影片說法([4:22](https://www.youtube.com/watch?v=oUyv-K09vhw&t=252)起) | 判定 | 補充 |
|---|---|---|
| 用本地資料庫存每版程式碼、驗證分數、模擬畫面、偏差歸因報告 | ⚠️ 大致對 | SQLite 存程式、親子關係、數值量測和 agent 寫的分析(資料表 `datasets`、`simulations`、`observations`、`analyses`、`calibrations`、`capabilities`、`lineage`)。**模擬畫面不在 SQLite**,在旁邊的 run bundle(`rollouts/`、`views/`) |
| 走進死胡同可回退到早期分支 | ✅ | 選版本那一步就是從知識庫挑父程式 |
| 人類能開圖形介面看演化、手動注入領域知識 | ⚠️ 需修正 | `autosim viz ui` 可看;但介面**不能直接寫入知識庫**。人加的註記只存在瀏覽器,要按「Copy notes for agent」貼給 agent;正式的先驗是事先把論文、假說或既有模擬器放進知識庫,或用 `--previous-kb` 接續上次的搜尋 |

**消融實驗(影片沒講):** 拿掉 agent 的工具,誤差差不多,但每輪生成時間變 2–12 倍;拿掉程式庫存檔、改成簡單搜尋,在 4 個資料集上中位誤差最高。

## 5. 基準測試:哪些數字站得住

20 個資料集分三組([4:57](https://www.youtube.com/watch?v=oUyv-K09vhw&t=287)):

| 組別 | 內容(論文原文) | AutoSim 表現 |
|---|---|---|
| 12 個成熟模擬 | 9 個來自 The Well、3 個來自 **RealPDEBench**(不是 PDEBench) | 12 個的最終步中位誤差**全部低於四種神經網路**,其中 7 個是所有方法最低 ✅ |
| 3 個作者自建、方程不常見的系統 | Fractional dispersion、Regularized transport、Non-Euclidean transport | 第一個最低;另兩個 DISCO 第一、AutoSim 第二 ✅(影片 [6:05](https://www.youtube.com/watch?v=oUyv-K09vhw&t=355)) |
| 5 個真實觀測資料 | 3 個 RealPDEBench 實測、ScalarFlow、Droplets | 整體 DISCO 最貼近測量值;**兩個 RealPDEBench 資料集沒有任何方法贏過「重複最後一幀」** |

- **「八種方法同台」(影片 [5:38](https://www.youtube.com/watch?v=oUyv-K09vhw&t=328))⚠️ 需修正:** 原文「eight methods compared」含 AutoSim 本身。基線是 7 個:4 個神經網路(U-Net、ConvNeXt U-Net、FNO、DISCO)、2 個符號回歸(PySR、SymTorch)、1 個程式搜尋(Sakana 自家的 ShinkaEvolve)。影片說「畫面上這兩種」符號回歸算法是 PySR 與 SymTorch;SINDy 只是部落格提到的靈感來源,沒拿來跑。AlphaEvolve、FunSearch 只在文獻回顧出現。
- **9/20 最低誤差 ✅;長推演奪冠最多 ✅**,但短跨度 t+4 是 ShinkaEvolve 領先(8 次對 AutoSim 6 次)。
- **自建系統抓到方程沒有(影片沒講):** Fractional dispersion 四支程式都抓到增長項與三次項;Regularized transport 四支中兩支抓到相關項但強度偏低;Non-Euclidean transport **沒有任何一支**表示出非歐幾何的傳輸。論文自己的結論是:遇到不常見的方程,搜尋會偏向熟悉的寫法。
- **一個要打折的高分:** Acoustic discontinuous 上 AutoSim 全程 vRMSE 低於 3×10⁻⁶,但那個資料集的知識庫**附了原始產生器的程式碼**。

## 6. 速度與成本

| 影片說法([7:57](https://www.youtube.com/watch?v=oUyv-K09vhw&t=467)、[8:19](https://www.youtube.com/watch?v=oUyv-K09vhw&t=489)) | 判定 | 原文 |
|---|---|---|
| 8 執行緒 CPU 推演 32 步中位 1.9 秒,強力 DL 基線在 GPU 上要 6.6 秒 | ⚠️ 數字對、比較誤導 | 6.6 秒只是 DISCO,它是「每個資料集上最慢的神經網路」。U-Net 0.14 秒、FNO 0.16 秒、ConvNeXt U-Net 0.20 秒、PySR 0.05 秒,都比 AutoSim 快很多;AutoSim 只在 20 個中的 15 個比 DISCO 快 |
| 3 個任務最慢,剪切流最高 588 秒 | ✅ | Active matter 22 秒、Multi-quadrant Euler 214 秒、Shear flow 588 秒 |

**搜尋本身的成本(影片沒講):** 77 次搜尋中位數是 **8 顆 CPU 核心跑 10 小時、約 9,000 萬 token**(其中 1,000 萬未快取)。每次搜尋預算 30 輪、從空的程式庫開始。對照:DISCO 訓練 3.2 GPU 小時,另有共用預訓練 306 GPU 小時;SymTorch 10 H100 小時。論文沒有給美元總額。

**用的是哪個模型(影片沒講):** 主實驗是 Sakana 自家的 Fugu-ultra,透過 Codex 以最高推理強度執行;敏感度分析另比了 GPT-5.6-sol 與 Claude Opus 4.8,四者沒有顯著差異(Friedman p=0.075)。

## 7. 「代碼人工檢查」:影片把兩組來源混在一起

影片 [6:20](https://www.youtube.com/watch?v=oUyv-K09vhw&t=370) 起說作者抽查了三支 solver,並描述剪切流從線性外推一路演進到「帶上限的次網格輸運項」、反應擴散收斂成頻譜求解器、可壓縮 Euler 演進成有限體積激波捕捉。

**⚠️ 需修正:**

- **論文的人工審查(附錄 D)** 看的是 Acoustic discontinuous、Multi-quadrant Euler、Shear flow 三支,來自 **GPT-5.6-sol** 的搜尋。其中 Shear flow 是 WaterLily.jl 加上頻譜擴散與半拉格朗日平流,**沒有次網格上限項**;審查範圍也**不含反應擴散**。附錄 D 自己也寫:審查「不證明與原始資料產生器等價,也不保證在評估範圍外的準確與穩定」。
- **影片描述的演進過程出自部落格示範卡**(Fugu-ultra 的搜尋):Shear flow 的 V1 是「延續趨勢並隨時間衰減」、V2 頻譜 Navier–Stokes、V17 加 Clark 模型次網格通量、V22 給它加上限;Gray-Scott 反應擴散用頻譜法加 ETDRK4;Euler 從一階有限體積 HLLE 到二階 Roe 格式。
- 兩組都是真的,但不是同一批程式,也不是同一個模型產出的。

## 8. 能不能拿來用

**作者自己說的門檻(已核實,影片 [9:40](https://www.youtube.com/watch?v=oUyv-K09vhw&t=570)):** 換到新領域要先準備三樣東西:資料切分與推演介面、貼合領域的評估指標、足夠的領域背景說明。部落格列出正在做的合作:El Niño 預報(與日本海洋研究開發機構 JAMSTEC)、螞蟻導航(土魯斯大學)、機器手指動力學(Sakana 內部實驗室)。

**論文自述的限制:**

1. 最好的成績都在「有描述、有參考程式碼」的既有模擬上;這些基準與求解器都是公開的,很可能在 LLM 訓練資料裡。
2. 觀測資料只有 5 個;各方法的資料存取與算力預算不同;訓練、驗證、測試窗之間有共用軌跡,真正部署要更嚴格的資料獨立性;沒和較新的擴散式或小波神經算子比。
3. 13 位科學家的訪談([0:51](https://www.youtube.com/watch?v=oUyv-K09vhw&t=41))問的是「要什麼證據才能評估、引導或否決一支生成的模擬器」,不是泛問對 ML 的態度;而且訪談在新版介面之前做,論文明說**沒有證明可用性或生產力提升**。

**安裝(已核實,README 與 `docs/install.md`):**

- 需要 macOS 或 Linux、Git、Node.js 22.13 以上、uv 或 Python 3.10–3.14。**不支援 Windows**,在 Windows 上要走 WSL。
- Linux 建議裝 bubblewrap(`bwrap`);沒有它時(macOS 一定沒有)Julia 候選程式會被拒絕,Python 只剩較弱的行程內防護。
- 支援 7 種 agent:Claude Code、Codex、Gemini、OpenCode、Pi、Cursor CLI、Antigravity(影片只說前三種)。
- 每輪最多 3 次 agent 呼叫。每輪 token:Codex 加 gpt-6.2-astra 約 70–90 萬;gpt-6.2-sol 120–180 萬;Claude Opus 5.5(effort high)130–180 萬,大部分是快取輸入。官方建議先用便宜模型、effort low。

```sh
npm install -g @sakana-ai/autosim
autosim setup && autosim doctor
autosim example copy first-run --stage && cd first-run
# 不需模型帳號:先確認評估器能跑,預期 valRmse 約 1.6e-8
autosim evaluate --app autosim --datasets damped_wave --program autosim/tools/reference_damped_wave.py
# 接上 Claude Code 跑 2 輪
autosim doctor --agent claude
autosim run --app autosim --datasets damped_wave --agent claude --iterations 2 --kb ../runs/first/kb.sqlite
autosim viz ui ../runs/first
```

⚠️ **安全提醒:** README 寫明 AutoSim 呼叫 agent 時關閉核准提示;在 macOS 上 agent 擁有你帳號的完整檔案權限。建議在專用帳號、容器或虛擬機裡跑。

## 9. 應用案例

1. **工廠的熱處理爐溫度場:** 手上有爐內熱電偶陣列的多年紀錄,想要一個能預測升溫曲線、又能讓製程工程師檢查的模型。照第 8 節的三個門檻先做好資料切分與 `rollout` 介面,評估指標除了 vRMSE,再加「最高溫誤差」這種領域指標;把傳熱教科書章節和現有的一維熱傳導腳本放進知識庫當先驗。產出的是一支看得到擴散係數、邊界條件的程式,工程師可以直接改邊界假設再跑。
2. **先拿最小範例確認流程:** 在 Linux 或 WSL 照第 8 節的指令跑 `damped_wave`,不用模型帳號就能確認評估器正常;再用 `--iterations 2` 接 Claude Code 跑兩輪看 token 用量,依官方的每輪 70 萬到 180 萬 token 估算一次 30 輪的完整搜尋成本,再決定要不要上真資料。
3. **審稿或內部評估類似論文時的檢查清單:** 本篇第 5–7 節可以直接當模板:基線有幾個、是不是自家的;速度比較的對象是不是最慢的那個;「代碼審查」審的是哪一批程式、哪個模型產出的;真實資料上有沒有贏過「重複最後一幀」這種最笨的基線;評估資料有沒有可能已在模型訓練資料裡。
4. **和自己的 agent 迴圈對照:** 若你在做 [[karpathy-autoresearch|autoresearch]] 式的自動實驗,AutoSim 的設計值得抄兩點:評估器由框架執行、agent 只拿得到分數;每一版的程式、分數和 agent 寫的歸因分析都進資料庫,下一輪先挑父版本再改,而不是只保留目前最佳。

## 字幕還原

官方字幕品質良好,沒有聽錯的專有名詞。字幕末尾有五行時間倒序的補丁([0:34]、[9:16]、[9:18]、[9:27]、[9:34]),是頻道補上的漏句,內容已併入對應段落。

## 相關筆記

- [[karpathy-autoresearch]]:同樣是「agent 改程式、框架跑分、留最好的」,AutoSim 多了分支知識庫與歸因分析
- [[long-running-agents-goal-evaluation]]:長時間 agent 的目標與評估設計
- [[agent-swarm-four-layers-loop-swarm-memory-hillclimbing-gdymind]]:外迴圈加驗證器、防 reward hacking 的整理
- [[freehand-microsoft-minimal-bash-harness-bitter-lesson-why-qq]]:同頻道,另一篇讀論文對影片的核實
- [[rsi-recursive-self-improvement-anthropic]]:AI 自動做研究的更大脈絡
- [[sim-to-real-four-leg-loop-robot-arm-physical-ai]] — 機器人領域的模擬器、世界模型分工與 sim-to-real 落差

## 來源

- 影片:[为什么叫QQ〈别再喂显卡拟合下一帧了,Sakana AI 让智能体直接手写物理引擎〉](https://www.youtube.com/watch?v=oUyv-K09vhw)
- 論文:[Wilson, Lange, Kulanthaivelu, Druga, *Programmatic Discovery of Physical Dynamics*, arXiv 2612.11280](https://arxiv.org/abs/2612.11280)([v2 全文 HTML](https://arxiv.org/html/2612.11280))
- Sakana 互動部落格:[AutoSim](https://pub.sakana.ai/autosim/)
- 原始碼:[SakanaAI/AutoSim](https://github.com/SakanaAI/AutoSim)(Apache-2.0,npm `@sakana-ai/autosim`)
