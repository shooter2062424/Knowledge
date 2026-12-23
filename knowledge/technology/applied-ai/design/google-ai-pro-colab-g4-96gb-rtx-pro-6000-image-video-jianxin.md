# Google AI Pro 送的 96GB 大顯卡怎麼用:Colab G4(RTX PRO 6000)出圖出影片全流程與成本核實(見新科技)

> 影片:[Google AI Pro 送的 96GB 大显卡:我跑通了出图出视频,照着做就能用](https://youtu.be/wVjCUuNQBuU)|頻道:見新科技|2026-12-06|4:49(無字幕,**逐字稿以 Whisper `large-v3-turbo` 轉錄,非官方字幕**;說明欄有完整文字稿與參考來源)
>
> ⚠️ 核實:我讀了 **Colab CLI 的 GitHub README、Google AI 方案頁、Colab FAQ、LTX-2.5 與 Qwen-Image-2512 的 Hugging Face 頁、RunPod 價格頁、Sulat 報導**。**抽卡、下載、出圖、扣單元的數字是作者 2026-12-05/06 的自測,我沒有複現。**
> ⚠️ 作者在說明欄附有 **Buy Me a Coffee 打賞連結與 Notion 步驟筆記**(無商品業配);我沒有讀 Notion 筆記。

## 一句話

> 訂了 Google AI Pro,每月附 **200 個 Colab 運算單元**,可選 **G4(約 96GB、實測是 NVIDIA RTX PRO 6000)** 或 A100 80GB;作者實測 G4 每小時扣約 **12.35** 個單元,**200 單元約能開 16 小時**。流程:先在 HF 網頁同意閘門模型 → 抓卡 → 用 `hf_xet` 高速下載 → 出圖(Qwen-Image-2512)與影片(LTX-2.5)→ **用完立刻停機**。

```mermaid
flowchart TD
    A["訂 Google AI Pro<br/>每月 200 個 Colab 單元"] --> B["先在 Hugging Face 網頁<br/>同意閘門模型"]
    B --> C{"要抓哪張卡"}
    C -->|"網頁 更改運行時類型"| D["G4 或 A100"]
    C -->|"網頁連不上"| E["colab new --gpu 命令列<br/>G4 與 A100 輪流請求"]
    D --> F["hf_xet 高速下載模型"]
    E --> F
    F --> G["Qwen-Image-2512 出圖<br/>LTX-2.5 出影片"]
    G --> H["用完 colab stop<br/>費率回到每小時 0"]
```

## 重點整理

- AI Pro 方案每月附 200 個 Colab 單元(Google AI 方案頁:Plus 50、Pro 200、Ultra 20x 2,000);可選 G4(約 96GB、作者實機查得是 NVIDIA RTX PRO 6000)或 A100 80GB。
- Colab 命令列 `colab new --gpu G4` 只支援 Linux 與 macOS,Windows 只能走網頁(官方 README)。
- 費率官方不公布:作者實測 G4 約 12.35 單元/小時,他人(Sulat 轉引)實測約 8.90;依 12.35 推算 200 單元約 16 小時。預算規劃別只信單一數字,以 `colab usage` 當下顯示為準。
- 單元從 `colab new` 計到 `colab stop`,忘了停機就一直扣;用完立刻 `colab stop` 或刪除執行階段,費率回 0。
- 下載模型最耗單元:作者實測 71GB 單線程約 20 分鐘,改用 `hf_xet` 約省 15 分鐘(作者自測,未證實)。
- 模型:Qwen-Image-2512(Apache-2.0,橫圖 1664×928)出圖;LTX-2.5 為閘門模型,需先在 HF 網頁同意,可音畫同出。LTX-2.x 授權年營收低於 1,000 萬美元可免費商用,超過需另簽。
- 作者自測數字(未證實):單段 1664×928 出圖 43–45 秒、A100 5 秒 1080p 影片約 103 秒、單元 90 天效期(官方 FAQ 未寫)。
- 方法:先小任務量一次實際扣費,再自己算每小時費率;已含在訂閱內的單元,重點是不浪費而非比租賃便宜。

## 1. 影片重點(時間為事件時間,連結已提前 10 秒)

1. **算力來源**:AI Pro 每月 200 單元、可選 G4 約 96GB 或 A100 80GB,H100 灰色([0:14](https://youtu.be/wVjCUuNQBuU?t=4),[0:41](https://youtu.be/wVjCUuNQBuU?t=31))。
2. **抓卡**:網頁點選後約一分多鐘連上 G4([0:56](https://youtu.be/wVjCUuNQBuU?t=46));網頁連不上就用官方命令列,G4 與 A100 輪流請求,A100 一次 4 秒就分到([1:14](https://youtu.be/wVjCUuNQBuU?t=64)、[1:31](https://youtu.be/wVjCUuNQBuU?t=81));網友建議挑北京時間 6–11 點、14–20 點(美國低峰)([1:35](https://youtu.be/wVjCUuNQBuU?t=85))。
3. **五步流程**:HF 同意 → 連卡 → 高速下載 → 出圖出片 → 用完就停([1:43](https://youtu.be/wVjCUuNQBuU?t=93))。
4. **下載最耗錢**:71GB 單線程約 20 分鐘、約 4.4 單元;用 `hf_xet` 並設環境變數 `HF_XET_HIGH_PERFORMANCE=1`,少約 15 分鐘、約 3 單元([2:06](https://youtu.be/wVjCUuNQBuU?t=116));G4 下 57.7GB 出圖模型 173 秒([2:22](https://youtu.be/wVjCUuNQBuU?t=132))。
5. **出圖**:Qwen-Image-2512 在 G4 上一張 1664×928 約 43–45 秒([2:27](https://youtu.be/wVjCUuNQBuU?t=137))。
6. **出片**:LTX-2.5 在 A100 上 5 秒 1080p 音畫同出約 103 秒;可用圖當第一幀,也可只寫提示詞([2:43](https://youtu.be/wVjCUuNQBuU?t=153));一早出 12 段、連線到停機共約 5.8 單元([3:06](https://youtu.be/wVjCUuNQBuU?t=176))。
7. **對照 Flow**:同訂閱的 Flow 出 10 秒 720p,滿額約 33 條;Colab 跑 LTX-2.5 一個月約 500 段,適合反覆改提示詞([3:13](https://youtu.be/wVjCUuNQBuU?t=183))。
8. **單元規則與成本**:單元 90 天內有效、可攢;G4 每小時約 12.35;200 單元約 16 小時([3:33](https://youtu.be/wVjCUuNQBuU?t=203),[3:49](https://youtu.be/wVjCUuNQBuU?t=219));對照 RunPod 2.69 美元、單買約 1.23 美元([3:58](https://youtu.be/wVjCUuNQBuU?t=228))。
9. **最省的一招**:用完斷開並刪除執行階段,或 `colab stop`,費率立刻回 0;開機前用 `colab usage` 看費率與餘額([4:12](https://youtu.be/wVjCUuNQBuU?t=242))。

## 2. 影片沒提或要小心的地方

- **Windows 不能用 Colab 命令列**:只有網頁路線可走;這點對本機是 Windows 的人很關鍵。
- **費率非官方公布**:作者 12.35、他人 8.90,差 39%;別用單一數字規劃預算。
- **「每月約 500 段」是推算**:12.35 單元/小時下 200 單元約 16 小時,若 A100 一段約 103 秒(含載入),約 566 段(200 單元 ≈ 16.2 小時 ≈ 58,300 秒,除以 103 秒),口徑勉強吻合,但**未含下載與閒置耗單元**(影片自己測到一次下載就花 3–4 單元)。
- **抽卡有時段與方案差異**:Sulat 轉述的 Colab PM 說法是 H100 與 G4 為 Pro+ 專屬;影片所用方案與該說法如何對應,**我沒有查證**,以你帳號的選單為準。
- **LTX-2.x 授權**:營收門檻 1,000 萬美元以下可免費商用,超過要另簽;商用前先讀授權。
- **閒置也會扣**:單元從 `colab new` 算到 `colab stop`,忘了關就一直扣。

## 應用案例

### 案例 1|沒有顯卡的人試做 AI 影片
- 先在 HF 網頁同意 LTX-2.5,再開 A100,用 Qwen-Image 出一張圖當第一幀,產出 5 秒片段。**預估單次成本約 4–6 單元(含下載)**,先用小任務量一次實際扣費。

### 案例 2|用完就停的預算控管
- 開機前跑 `colab usage` 記餘額;下載、出圖、出片串成一次腳本;跑完立刻 `colab stop`。把「連線到停機的單元數」記下,自己算每小時費率。

### 案例 3|抓不到卡的備案
- Linux/macOS 用命令列 `colab new --gpu G4` 失敗(503)就改 `A100`,兩張輪流請求;**Windows 用戶只能走網頁**,可挑美國低峰時段多試幾次。

### 案例 4|和租 GPU 比價
- 附錄核實表的 1.23 美元是**單買單元折算**;若你已經訂 AI Pro,200 單元已含在訂閱內。對照 RunPod Community Cloud 的 1.69 美元,不一定比租賃便宜多少,**重點在「已含在訂閱裡」**。

## 附錄:查證紀錄

### 核實總表

| 影片說法 | 判定 | 依據 |
|---|---|---|
| AI Pro 每月 200 個 Colab 單元,Plus 50、Ultra 2,000 | ✅ | Google AI 方案頁:Plus 50 個、Pro 200 點、Ultra 5x 1,000 點、**Ultra 20x 2,000 個**(影片只講 2,000 那一檔) |
| Colab 命令列支援 Linux 與 macOS、`colab new --gpu G4` | ✅(⚠️ 不支援 Windows) | 官方 README:「currently supports **Linux and macOS** only. Windows is not supported」;指令含 `colab new [--gpu]`、`colab stop`、`colab usage`;GPU 清單含 T4、L4、**G4**、H100、A100 |
| 沒分到卡約 73 秒後回 503、不扣單元 | ❓ 未能核實 | README 沒寫 503 行為;Sulat 報導說單元「從 `colab new` 算到 `colab stop`」,與「沒分到不扣」不矛盾,但沒直接證實 |
| G4 實為 NVIDIA RTX PRO 6000、96GB | ✅(⚠️ 關係) | 影片在機器上實查;Sulat 引用 Aaron Ring 的說法也稱 G4 即 RTX6000 Pro。**官方 FAQ 沒公布各卡型號與費率** |
| NVIDIA 商城標價 16,000 美元 | ❓ 未能核實 | 影片引 Thunder Compute 文章;我沒讀原文 |
| H100 灰色、需升級 AI Ultra | ⚠️ 部分 | 影片所見屬實;Sulat 引 Colab PM 說 H100 與 G4 只給 Pro+ 訂閱,**隨方案可能變動** |
| G4 每小時約扣 **12.35** 單元 | ⚠️ 與他人實測不同 | Sulat 引 Cody Collier(2026-07-27)實測 G4 約 **8.90**、H100 約 18.05;**官方不公布費率**,可能隨時間調整,以 `colab usage` 當下顯示為準 |
| 200 單元約 16 小時、600 單元約 48 小時 | ✅ 算術 | 200÷12.35≈16.2、600÷12.35≈48.6 |
| 按單買價折算 G4 每小時約 1.23 美元 | ✅ 算術(⚠️ 前提) | 9.99 美元買 100 單元(Sulat 轉引第三方)×12.35÷100≈1.23;**說明欄自述,我沒查 Colab 官方價** |
| RunPod 租 RTX PRO 6000 每小時 2.69 美元 | ✅(⚠️ 口徑) | RunPod 價格頁:**Secure Cloud 2.69**;**Community Cloud 是 1.69**,影片只取較貴的 |
| 單元 90 天有效 | ❓ 未能核實 | FAQ 未寫;影片說已攢 3 個月、首日測完剩 589 個 |
| Qwen-Image-2512:1664×928 橫圖 | ✅ | HF 頁 Quick Start:16:9 為 **1664×928**;授權 **Apache-2.0**、20B 參數 |
| LTX-2.5 需先在網頁同意、可音畫同出 | ✅ | HF 頁:閘門模型;「synchronized, high-fidelity video and audio」;授權 **LTX-2.x Community License**(年營收低於 1,000 萬美元可免費商用,超過需另簽) |
| 單線程下 71GB 約 20 分鐘、`hf_xet` 省約 15 分鐘 | 作者實測,未核實 | 我沒下載;HF 頁沒給總檔案大小 |
| 免費試用不含、僅限 Colab 有付費方案的國家 | 未查 | 說明欄寫明;我沒查國家清單 |
| A100 一段 5 秒 1080p 約 103 秒、Colab 每月約 500 段、Flow 約 33 條 10 秒 720p | 作者實測/推算 | Flow 點數:Pro 1,000 點(方案頁),**每條所需點數我沒查** |

### 字幕還原(推定)

| Whisper 寫法 | 推定 |
|---|---|
| 币源工具 | 開源工具 |
| Quint Image 2512 | **Qwen-Image-2512** |
| Rumpod | **RunPod** |
| 居室上 | G4 上 |
| 門口模型 | **閘門模型(gated model)** |
| 寒窄入 | 疑為「含載入」(含載入約 103 秒);說明欄文字為準 |
| 第一針 | 第一幀 |

## 增補:同一批單元拿來架私有 LLM 介面(YAHA學堂,2026-12-06)

> 影片:[別讓 Google AI 會員白送的顯卡過期!官方 Colab CLI 零本地跑 Gemma 4 26B 大模型實測](https://www.youtube.com/watch?v=5TZtmpzfixU)(YAHA學堂,10 分 2 秒;**YouTube 自動字幕**,有機器翻譯痕跡;說明欄未見贊助或聯盟連結)。
> 我另讀了 Colab CLI 原始碼(commit `8ba63ff`)、Colab FAQ、Ollama 模型頁與 FAQ、Gemma 4 26B 模型卡。**速度與扣點數字是作者實測,我沒有複現。**

### 流程

```mermaid
flowchart LR
    A["colab new --gpu L4"] --> B["colab exec 送腳本<br/>加 --timeout 0"]
    B --> C["雲端裝 Ollama<br/>下載 gemma4:26b"]
    C --> D["cloudflared 臨時隧道<br/>OpenAI 相容網址"]
    D --> E["colab log 匯出<br/>colab stop"]
```

- 影片的卡表([2:41](https://www.youtube.com/watch?v=5TZtmpzfixU&t=151s)):T4 約 15GB、每小時 1.32 單元;L4 22.5GB、每小時 2.73 單元。
- 安裝 Ollama 31 秒、下載模型約 2 分鐘,模型與推理都在雲端,本機不存任何檔案([3:39](https://www.youtube.com/watch?v=5TZtmpzfixU&t=209s))。
- 熱啟動約每秒 74 token,峰值 87.9([5:28](https://www.youtube.com/watch?v=5TZtmpzfixU&t=318s))。
- 26B 在 L4 上比 12B 在 T4 上快 2.18 倍,每 1k token 0.0103 對 0.0108 單元([6:36](https://www.youtube.com/watch?v=5TZtmpzfixU&t=386s))。整輪示範扣不到 1 單元(997.79 → 996.88,[7:33](https://www.youtube.com/watch?v=5TZtmpzfixU&t=443s))。

### 四個坑

1. 作者在 L4 與 T4 上 `colab ssh` 都回 403,改用 `colab exec`([7:55](https://www.youtube.com/watch?v=5TZtmpzfixU&t=465s))。CHANGELOG 顯示 `colab ssh` 近期改動很多,這可能是一時的狀況。
2. 經 Cloudflare Tunnel 轉 Ollama 要加 `--http-host-header="localhost:11434"`,否則 403([8:28](https://www.youtube.com/watch?v=5TZtmpzfixU&t=498s));Ollama 官方 FAQ 就是這樣寫。
3. CLI 不支援原生 Windows,要用 WSL2([9:07](https://www.youtube.com/watch?v=5TZtmpzfixU&t=537s))。
4. `colab exec` 預設 30 秒沒有輸出就失敗,長任務加 `--timeout 0`;閒置照樣扣單元,跑完 `colab stop`([9:12](https://www.youtube.com/watch?v=5TZtmpzfixU&t=542s))。

搶卡指令(說明欄,環境變數名稱已在原始碼確認):`COLAB_CLI_ASSIGN_RETRIES=0 COLAB_CLI_REQUEST_TIMEOUT=90 colab new -s llm --gpu L4`(預設重試 3 次)。

### 影片沒講的兩個風險

- ⚠️ **使用條款**:Colab FAQ 列出所有受管執行階段都禁止「與互動運算無關的檔案代管、媒體服務或其他網頁服務」與「connecting to remote proxies」。把 Colab 當對外的模型 API 伺服器有被判違規或中斷的可能,別當正式服務用。
- ⚠️ **網址沒有驗證**:臨時隧道網址任何人拿到都能呼叫,燒的是你的單元。不要貼出去,不要送敏感資料,用完就停。

### 核實

| 說法 | 判定 |
|---|---|
| Gemma 4 26B 是 MoE,每次只啟用約 4B | ✅ 模型卡:26B A4B,啟用 3.8B,Apache 2.0。自動字幕把它寫成「Mixtral 8x7B」,是字幕錯誤 |
| 26B 約 18GB、22.5GB 卡放得下,15GB 的 T4 放不下 | ✅ Ollama 標示 `gemma4:26b` 16–19GB |
| Plus 50、Pro 200、Ultra 5x 1,000、Ultra 20x 2,000 單元 | ✅ 與上文方案頁一致 |
| 每批約 90 天過期、家庭成員與試用不含 | ❓ 未能核實(FAQ 未寫效期) |
| `colab skill` 輸出給 AI 助理的手冊、`--env` 傳參數 | ✅ 原始碼 |

### 應用案例:臨時跑一批不敏感的批次

有 200 單元快過期、要替幾百段公開文字做摘要:開 L4,腳本直接在虛擬機內讀檔呼叫本機 Ollama,結果寫回檔案下載,**不開對外隧道**,也就避開上面兩個風險;跑完 `colab log` 匯出紀錄、`colab stop`。

## 相關筆記

- [[minimax-h3-local-video-mac-mini-vpipe-ai-strategy-room]]:另一條本地跑影片生成的路線(Mac mini)
- [[local-ai-every-hardware-size]]:各尺寸硬體能跑什麼本地 AI
- [[llmfit-local-model-hardware-fit]]:下載前先算你的機器跑不跑得動
- [[macbook-pro-proled-m5-max-agent-laptop-local-ai-luv-letter]]:本地 128GB 機器跑影片生成的另一個選項
- [[yaha-video-ai-tools-filmora-topview-flova]]:AI 影片生成與剪輯工具流程

## 來源

- YAHA學堂〈別讓 Google AI 會員白送的顯卡過期!〉2026-12-06:https://www.youtube.com/watch?v=5TZtmpzfixU(YouTube 自動字幕)
- [Gemma 4 26B A4B 模型卡](https://huggingface.co/google/gemma-4-26B-A4B-it)、[Ollama gemma4](https://ollama.com/library/gemma4/tags)、[Ollama FAQ](https://docs.ollama.com/faq)
- 影片:[https://youtu.be/wVjCUuNQBuU](https://youtu.be/wVjCUuNQBuU)(見新科技,2026-12-06;無字幕,逐字稿以 CPU 版 Whisper 轉錄,非官方字幕;說明欄含完整文字稿)
- [googlecolab/google-colab-cli(GitHub)](https://github.com/googlecolab/google-colab-cli)(讀 README:Linux/macOS、指令、GPU 清單)
- [Google AI 方案頁](https://one.google.com/about/google-ai-plans/)(各方案 Colab 單元與 Flow 點數)
- [Colab FAQ](https://research.google.com/colaboratory/faq.html)(未公布 GPU 費率與單元效期)
- [Lightricks/LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5)、[Qwen/Qwen-Image-2512](https://huggingface.co/Qwen/Qwen-Image-2512)
- [RunPod 價格頁](https://www.runpod.io/pricing)
- [Sulat:Google AI Ultra's 1,000 Colab units(2026-11-22)](https://news.sulat.com/2026/11/22/google-ai-ultra-colab-credits/)(二手;G4 費率 8.90 與 Pay As You Go 價格為轉引)
