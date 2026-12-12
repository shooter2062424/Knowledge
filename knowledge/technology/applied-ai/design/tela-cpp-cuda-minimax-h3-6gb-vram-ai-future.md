# Tela:把 MiniMax H3 用 C++/CUDA 重寫,顯存從 23GB 壓到 15GB、最低 6GB?數字逐項核實(AI未來式)

> **來源影片:**〈AI 影片模型換引擎,顯存壓到 6GB｜完整版 AI未來式 20261205〉AI未來式,2026-12-05 上傳,約 7 分 54 秒([_1let7Nm0zQ](https://youtu.be/_1let7Nm0zQ))。
> **整理方式:**使用 YouTube 字幕(zh-Hans-zh-Hant 軌,帶時間);時間標籤為事件時間,連結提前 10 秒。我另外 **clone 了 Tela repo 讀完 README 與 LICENSE**,讀了 MiniMax-H3 模型卡與授權全文,並用 GitHub、Hugging Face 的 API 查數字,逐項標已核實 / 需修正 / 未能核實。
> **利益揭露:**說明欄只列資料來源與推薦影片,無業配字樣;頻道自己說「沒有安裝或執行 Tela」,所有速度與顯存數字都是 **Tela 作者自測**,本頻道與我都沒有複現。
> ⚠️ **時效:**Tela 每天更新(影片說 0.4.11;我今天 2026-12-09 讀到的是 **0.5.17**),README 的基準表已改版,影片引用的幾個數字在現版找不到,見附錄查證紀錄。

## 一句話

> **Tela 是只跑 MiniMax H3 家族的單一 C++/CUDA 執行檔,不用 Python、不拉 ComfyUI 節點。**作者自測在 RTX 4090 上同精度比 ComfyUI 快約兩到四成、開機載入快 3 倍以上、峰值顯存 23GB → 15GB(四位元),再開「串流」可壓到 6GB(甚至 3GB)。**數字方向在 README 都找得到,但全是作者自測、專案才 10 天、授權是 BSL 而非一般開源。**頻道的結論是先觀望,我同意。

```mermaid
flowchart TD
    A["H3 約 540 億參數<br/>33B 影音 DiT 加 32B Qwen3-VL 加 VAE"] --> B["ComfyUI Python 節點圖<br/>峰值顯存約 23GB"]
    A --> C["Tela 單一執行檔<br/>四位元 11.8GB 權重"]
    C --> D["峰值約 15GB<br/>快約兩到四成"]
    C --> E["開串流:權重放主機記憶體<br/>算到哪段才送進顯卡"]
    E --> F["顯存被限制到 6GB<br/>PSNR 21.5 dB 近似"]
    F --> G["代價:慢多少影片表裡沒寫"]
```

## 重點整理

- Tela 是只跑 MiniMax H3 家族的單一 C++20/CUDA 執行檔,不需 Python 與 ComfyUI;支援 RTX 30/40/50 系列;指令為 `doctor / render / serve`,`serve` 為 OpenAI 相容 HTTP(README)。
- H3 整套約 54B(33B 影音 Transformer + 32B Qwen3-VL + VAE);33B 裡約 13B 的 AdaLN 分支輸出可預先算好快取,只做推論時不必載入。
- 作者在 RTX 4090 的基準(README,全是作者自測):ComfyUI INT8 峰值顯存約 23.76GB,Tela W4A8 約 15.0GiB;同精度 dense INT8 約快 1.38–1.60 倍;模型載入 4.41 秒對 1.37 秒(約 3.2 倍)。
- 長影片:15 秒講話影片由 11 分 56 秒降到 7 分 21 秒(Spark + TeaCache,1.62 倍),但快與畫質是交換關係,不是免費午餐。
- 6GB 是在 4090 以 `--vram-budget` 設硬上限的實驗(PSNR 21.5 dB);6GB 時 76.8 秒、24GB 時 75.9 秒。真正 6GB 卡的 PCIe 頻寬較差,不代表實體小卡表現(未證實)。
- 授權兩層:Tela 為 BSL 1.1(營收、累計募資、年度營運預算三者取最高,低於 100 萬美元免費,2030-12-07 轉 Apache-2.0);H3 權重另受 MiniMax 授權的地區排除(美、歐盟、英、韓)。
- 影片的 48.5 / 38.7 秒對照、「快 81%」在現版 README 找不到(未證實);最接近的是 `crush` 3 秒 DiT:ComfyUI 34.6 秒對 Tela 25.4 秒。
- 成熟度:影片錄製時專案約 6 天,我讀時(2026-12-09)約 10 天、版本 0.5.17,README 自稱 beta;頻道結論是先觀望。

## 一、影片重點

### 1. 起點:一張 10GB 的 3080,5 秒要等 12 分鐘([從 0:00 開始](https://youtu.be/_1let7Nm0zQ?t=0))
- 頻道上週用 ComfyUI + H3、開 8 步加速,在 RTX 3080 上做一個 5 秒鏡頭約 12 分鐘([2:05](https://youtu.be/_1let7Nm0zQ?t=115));一集 1 分鐘短劇 12 個鏡頭,光生成要兩小時多([2:15](https://youtu.be/_1let7Nm0zQ?t=125))。
- 慢的原因:10GB 放不下整套,放不下的暫放主機記憶體再搬進顯卡,「一直搬就慢」([2:19](https://youtu.be/_1let7Nm0zQ?t=129));他們的機器 59GB 記憶體,同時跑兩個就快吃光([2:26](https://youtu.be/_1let7Nm0zQ?t=136))。
- **這是頻道自己的實測(2026-12-04),我無法核實**,只能當情境。

### 2. H3 為什麼吃顯卡([1:03](https://youtu.be/_1let7Nm0zQ?t=53)–[1:52](https://youtu.be/_1let7Nm0zQ?t=102))
- 一次要放好幾塊:33B 影音 Transformer、前置 32B 的 Qwen3-VL(讀懂提示詞)、還原影片的 VAE,整套約 54B。
- 模型卡補充的細節(影片沒講):33B 裡**約 13B 在 AdaLN 相關分支**,這些輸出可預先算好快取,**只做推論時不必載入**——也就是 33B 並不是全部要常駐。

### 3. Tela 是什麼([2:49](https://youtu.be/_1let7Nm0zQ?t=159)–[3:36](https://youtu.be/_1let7Nm0zQ?t=206))
- 單一執行檔,下指令或開本機伺服器,AI 代理直接呼叫;附一份 skill 讓代理照著用。
- 用法:`doctor` 檢查顯卡驅動 → `render` 給提示詞輸出影片 → `serve` 開伺服器。頻道說「我們只展示,沒有在自己的電腦裝」([3:36](https://youtu.be/_1let7Nm0zQ?t=206))。

### 4. 快多少([3:41](https://youtu.be/_1let7Nm0zQ?t=211)–[4:37](https://youtu.be/_1let7Nm0zQ?t=267))
- 同精度快兩到三成;載入快 3.2 倍,「AI 代理常一次叫很多個,每次省一點加起來差很多」([4:16](https://youtu.be/_1let7Nm0zQ?t=246))。
- 「快 81%」是再開稀疏注意力與跳步,**畫面與原本差更多**,作者用分數標出([4:37](https://youtu.be/_1let7Nm0zQ?t=267))。
- 我的補充:README 自己的說法是 **Spark 稀疏注意力與 TeaCache 的組合在長影片更有利**(15 秒講話影片 1.62×);**快多少與畫質掉多少是交換,不是免費午餐**。

### 5. 6GB 怎麼來的([4:43](https://youtu.be/_1let7Nm0zQ?t=273)–[5:36](https://youtu.be/_1let7Nm0zQ?t=326))
- 整套模型放在主機記憶體,算到哪段才把那段送進顯卡;4090 每秒可搬 26.9 GB([4:52](https://youtu.be/_1let7Nm0zQ?t=282))。
- 作者測得峰值 6GB、畫面與原版 PSNR 21.5 dB([5:02](https://youtu.be/_1let7Nm0zQ?t=292))。
- 頻道提醒:**這是在 4090 上限制出來的**,不是真拿 6GB 卡去跑,慢多少表裡沒寫([5:08](https://youtu.be/_1let7Nm0zQ?t=298))。**這是整支影片最有價值的一句保留**,我查 README 後的補充是:現版 README 已補時間欄(6GB 76.8 s,對 24GB 的 75.9 s 只慢約 1%),且更進一步宣稱 3GB VRAM + 8GiB 主機記憶體也跑得動(3GB 約 89.5 s)——**仍然是 4090/3090 上的硬上限實驗,不是實體小卡**。
- 長影片同一招:切段生成、接縫混合([5:26](https://youtu.be/_1let7Nm0zQ?t=316)),6 秒與 60 秒顯存都停在 17.4GB([5:31](https://youtu.be/_1let7Nm0zQ?t=321))。

### 6. 誰能用、要不要付錢([5:43](https://youtu.be/_1let7Nm0zQ?t=333)–[6:16](https://youtu.be/_1let7Nm0zQ?t=366))
- RTX 30/40/50 系列,Windows 與 Linux 有現成版本,權重另外下載(四位元 11.8GB)。
- 授權(頻道說:不是一般開源授權):個人非商業與學術免費;公司年營收與募資都低於 100 萬美元也免費;超過要買商用授權。
- ⚠️ **兩層授權別混**:Tela(軟體)是 BSL 1.1;**H3 權重仍照 MiniMax 自家授權,排除美、歐盟、英、韓**,Tela 的 LICENSE 明寫「不授予第三方模型權重任何權利」。

### 7. 頻道結論:先觀望([6:20](https://youtu.be/_1let7Nm0zQ?t=370)–[6:37](https://youtu.be/_1let7Nm0zQ?t=387))
- 好處:少等兩三成、顯存省三到四成;壞處:數字都是作者自測、專案才 6 天(影片錄製時;我讀時已 10 天)、ComfyUI 版當時還「即將推出」(現版 repo 已有 `comfyui/` 目錄)。急著用的可以拿小專案先試。

### 8. 換人功能的風險([6:40](https://youtu.be/_1let7Nm0zQ?t=390)–[7:11](https://youtu.be/_1let7Nm0zQ?t=421))
- 給一張人物圖加一段影片,就能把影片裡的人換成圖中人,動作、光線、聲音一起([6:46](https://youtu.be/_1let7Nm0zQ?t=396));範例用達文西的畫。
- 頻道推論:門檻一路往下掉,換成一般人照片就是詐騙素材,**建議家人先約好暗號**([7:06](https://youtu.be/_1let7Nm0zQ?t=416))。這是**頻道自己的推論**,不是 Tela 作者的聲明。

## 二、我的判斷

| 觀點 | 說明 |
|---|---|
| 方向可信 | 把 Python 節點圖換成單一 C++ 執行檔、量化到四位元、用串流換顯存,都是已知有效的工程手段;載入 3.2 倍、峰值 23→15GB 這兩組在 README 對得上 |
| 速度數字別當保證 | 不同場景(是否開 Spark、是否 dense)差很多;影片的 48.5/38.7 在現版找不到(未證實),**用自己的機器與任務重測** |
| 6GB 不等於 6GB 卡 | 4090 的 PCIe/記憶體頻寬比一般 6GB 卡好太多,實際會慢多少未知 |
| 專案成熟度低 | 10 天、數十個版本、README 自稱「we are in beta」「we will introduce bugs, regression」 |
| 授權要先讀 | BSL 的「Total Finances」含累計募資與營運預算,**不只營收**;還要另外面對 H3 自己的地區排除 |

## 應用案例

### 案例 1|手上是 10–12GB 的 30 系列卡,想做 AI 短劇
- 先把 ComfyUI 的實際峰值顯存與單鏡頭時間記下來(頻道的基準是 3080、5 秒約 12 分鐘),再試 Tela 的 W4A8 + 串流;**記下的是自己的秒數,不要拿影片的百分比當預期**。

### 案例 2|寫 AI 代理自動生影片
- Tela 的 `serve`(OpenAI 相容 HTTP)加 skill,可以讓代理批次呼叫;每次載入省 3 秒左右,**呼叫量大時才有感**;單支影片幾乎無差。

### 案例 3|公司評估能不能商用
- 先算「Total Finances」(營收、累計募資、年度營運預算取最高,含關係企業),再看 **H3 自己的授權地區是否包含你的公司註冊地**;任一不通過就先別導入。

### 案例 4|防範換臉詐騙
- 與家人約一句只有彼此知道的暗號;遇到「影片通話要錢」先掛掉、用另一個管道確認。

## 附錄:查證紀錄

### 核實總表

| 影片說法 | 判定 | 依據 |
|---|---|---|
| H3 是 MiniMax 今年 7 月開放下載、授權是自家社群授權 | ✅(⚠️ 授權有重要排除) | HF 倉庫建立 **2026-07-28**;授權日 2026-08-02,為 MiniMax H3 Community License;**適用地區排除歐盟、英國、韓國、美國**(影片沒提,見 [[minimax-h3-local-video-mac-mini-vpipe-ai-strategy-room]]) |
| 上個月 Hugging Face 下載 551 萬次 | ✅ | HF API 今日 `downloads` = 5,520,256(HF 此欄是近 30 天下載數) |
| 一次 4 至 15 秒、預設短邊 768、24 fps、立體聲、11 種語言台詞穩定 | ✅ | 模型卡規格表:4–15 秒、短邊預設 768、24 FPS、32 kHz stereo、穩定支援 11 語(含 Chinese) |
| 33B 影音模型 + 32B Qwen3-VL + 還原影片模組,Tela 作者算約 540 億 | ✅ | 模型卡:H3-Omni-Transformer 為 33B dense;H3-Encoder 用完整 Qwen3-VL-32B 權重;Tela README 稱「full 54B stack」 |
| Tela 11/29 建立、491 顆星 | ✅(星數已過時) | GitHub API:建立 2026-11-29T20:33Z;今日 **1,330** 顆星 |
| C++/CUDA、沒用 Python、只跑 H3 一家 | ✅(⚠️ 「一家」是整個家族) | README:「zero-Python, single-binary C++20 and CUDA engine for the MiniMax-H3 model family」,含 Ref2VA、FL2VA、H3-Image、FastH3、pi-H3、Viggle Remake |
| 作者第一句:「AI 代理不會拉線,它們跑程式碼」 | ✅ | README About:「Agents do not connect nodes with wires. They run code.」;附 `skills/tela/SKILL.md` |
| 指令 `doctor` / `render` / `serve` | ✅ | README:一個二進位處理 `tela render / refmod / serve / doctor / quantize`;serve 為 OpenAI 相容 HTTP |
| ComfyUI 載入 4.41 秒、Tela 四位元 1.37 秒,快 3.2 倍 | ✅ | README 基準表 ComfyUI 0.45 冷載入 **4.41 s**;下載指令註解「1.37 s load」;4.41 / 1.37 = 3.2 |
| 同精度 3 秒換人 ComfyUI 48.5 秒對 Tela 38.7 秒;文字生影片加聲音 34.5 → 25.4 秒 | ❓ 未能核實 | 現版 README 找不到 48.5 / 38.7 / 34.5;**最接近**的是 `crush` 3 秒 DiT:ComfyUI **34.6 s** 對 Tela(INT8 + Spark)**25.4 s**。README 已改版,場景標籤不同,我不能確認就是影片那組 |
| 整體快兩到三成 | ⚠️ 大致,README 寫法更寬 | README:「1.38× to 1.60× faster dense INT8」,換算約少 28%–38% 時間;W4A8「1.33× to 1.51×」 |
| 「兩邊都沒開稀疏注意力」是同一起跑點 | ⚠️ 需看表 | README 的 Blackwell 表明寫 `--spark off`;但 4090 的「duration scaling」表列的是 **tela + Spark** 對 ComfyUI Dense,**不是同起跑點**,引用時要看是哪張表 |
| 專案說明寫的「快 81%」要再開自己的加速招 | ❓ 未能核實 | 現版 README 沒有「81%」字樣;但確實有 Spark 稀疏注意力、TeaCache 等選項(`Spark`、`TeaCache` 在功能說明中) |
| 15 秒講話影片 11 分 56 秒 → 7 分 21 秒 | ✅ | README 長影片表:基準 Wall **11m 56s**,Spark + TeaCache **7m 21s**(1.62×) |
| ComfyUI 峰值顯存約 23GB;Tela 四位元 15GB | ✅ | README:ComfyUI INT8 峰值 **23.76 GB**(0.50 MP)/ **23.3 GiB**;Tela W4A8 **15.0 GiB**(省 36%) |
| 串流時搬運 4090 一秒 26.9 GB | ✅ | README:「26.9 GB/s on RTX 4090 and 24.0 GB/s on RTX 3090」 |
| 6GB 實測峰值剛好 6 GB、PSNR 21.5 dB,「20 以上算接近」 | ✅ | README 換人表:`6 GB Stream` 第一組 **21.50 dB**、Peak **6.0 GiB**;README 說明「20 dB+ is a close visual match」 |
| 6GB 是在 4090 上限制出來的,不是真的 6GB 卡,慢多少沒寫 | ✅ 且 README 有補 | README 以 `--vram-budget` 在 4090/3090 上設硬上限;**現版有 6 GB 時間欄**:76.8 s(對 24GB 的 75.9 s 只慢 1.2%)。但這是 4090 的 PCIe 頻寬,**真正 6GB 卡(多為較慢的 PCIe)不一定同樣結果** |
| 長影片:20 秒切 5 段、3090、15.5GB;6 秒與 60 秒都停在 17.4GB | ✅ | README:20 s 5 窗 RTX 3090 **15.5 GiB**;MultiDiffusion 表 5.9 s / 60.0 s 皆 **17,423–17,425 MiB**(4090) |
| 顯卡 RTX 30/40/50、CUDA 12.8 以上、要 ffmpeg、四位元權重 11.8GB | ✅(⚠️ 版本需看安裝說明) | README:僅支援 RTX 30/40/50(sm_86/89/120/121);權重 INT4 **11.8 GB**。CUDA 12.8 與 ffmpeg 我沒逐字對到 |
| 授權:個人非商業、學術免費;公司年營收和募資都低於 100 萬美元免費,超過要買商用 | ✅(⚠️ 比影片說的更細) | LICENSE 為 **Business Source License 1.1**:免費條件是「Total Finances」**低於 USD 1,000,000**,取**營收、累計募資、年度營運預算三者最高值**,且含關係企業合併計;超過給 **60 天寬限**;**2030-12-07 轉 Apache-2.0** |
| 接 ComfyUI 的版本「即將推出」 | ⚠️ 已過時 | 現版 repo 有 `comfyui/` 目錄與「thin ComfyUI nodes」說明,基準表也有 `ComfyUI-Tela` W4A8(**我沒安裝、沒實測**) |
| 換人功能:一張圖加一段影片,把影片裡的人換成圖中人,動作光線聲音一起 | ✅ | README 的 Ref2VA 範例:同一張《抱銀鼠的女子》角色表接上動作引導影片;範例影片為 CC BY 4.0 |
| 作者示範用達文西 500 多年前的畫 | ✅ | README:Leonardo《Lady with an Ermine》,c. 1489,公有領域 |

## 相關筆記

- [[minimax-h3-local-video-mac-mini-vpipe-ai-strategy-room]] — 同一模型在 Mac mini 上的跑法、授權陷阱與等待時間
- [[issue-126]] — GitHub Weekly 第 126 期:MiniMax H3 全模態影音模型
- [[local-ai-every-hardware-size]] — 每種尺寸硬體能跑什麼本地 AI
- [[llmfit-local-model-hardware-fit]] — 下載前先算你的機器跑不跑得動
- [[google-ai-pro-colab-g4-96gb-rtx-pro-6000-image-video-jianxin]] — 同主題:租 96GB 顯卡做影片與成本比較

## 來源

- 影片:[https://youtu.be/_1let7Nm0zQ](https://youtu.be/_1let7Nm0zQ)(AI未來式,2026-12-05,YouTube 字幕 zh-Hans-zh-Hant 軌,帶時間)
- [sfumato-ai/tela(GitHub)](https://github.com/sfumato-ai/tela):clone 後讀 README 與 LICENSE(版本 0.5.17,2026-12-08);GitHub API 查建立日與星數
- [Tela 的 BSL 1.1 授權](https://github.com/sfumato-ai/tela/blob/main/LICENSE):讀全文,轉 Apache-2.0 日為 2030-12-07
- [MiniMax-H3 模型卡](https://huggingface.co/MiniMaxAI/MiniMax-H3)與[授權全文](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE):規格、33B、Qwen3-VL-32B、地區排除;HF API 查下載數
- [tela-showcase 資料集(CC BY 4.0)](https://huggingface.co/datasets/sfumato-ai/tela-showcase):只讀 README 連結,未下載影片
