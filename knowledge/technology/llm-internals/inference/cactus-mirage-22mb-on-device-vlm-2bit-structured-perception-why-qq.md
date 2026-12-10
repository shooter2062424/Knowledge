# Cactus Mirage:21.6 MB 的端側視覺模型,一次輸出場景、框、遮罩、文字與關係的 JSON(Why QQ,讀官方文與 repo 核實)

**主題分類:** 科技 / LLM 內部 — 推論與端側部署(小型視覺語言模型、低位元量化、WebAssembly)
**來源:** YouTube〈22MB 的 AI,竟然能在浏览器里离线看图?〉(Why QQ,2026-12-10,10 分 49 秒;依官方 zh-Hans 字幕整理)
**整理日期:** 2026-12-11

> ⚠️ **性質說明:** 影片是產品介紹加作者自己的小規模實測。延遲與問答分數**全是 Cactus 廠商自測**;官方沒有公布 COCO mAP,也沒有和專用 OCR 引擎的對照表。
> ⚠️ **查證範圍:** 讀了官方部落格五篇、Hugging Face 模型卡與 `config.json`、PyPI 資料、GitHub repo(commit `f16bf49`,clone 後已刪)、issue #188/#189/#190/#201、Hacker News 討論串、兩篇同名 arXiv。**我沒有自己安裝執行,也沒看影片畫面。**
> 📎 量化基礎見 [[llm-quantization-q4-q8-gguf-qat-explained-mia]];影像怎麼進 Transformer 見 [[vit-vision-transformer-how-llm-sees-images]]。

---

## 1. 一句話

Mirage 是 Cactus Compute 在 2026-11-06 開源的小型視覺語言模型:5,130 萬參數、檔案 21.6 MB、Apache 2.0。它不聊天,而是把一張圖轉成一份結構化 JSON(場景、物體框、遮罩、文字、空間關係),給下游程式或純文字模型用。強項是小與快,弱項是文字辨識(只認拉丁字母,重音常錯)與泛化。

```mermaid
flowchart LR
    A["圖片<br/>縮進 512 像素方框"] --> B["影像編碼器<br/>約 780 萬參數"]
    B --> C["語言解碼器 8 層<br/>約 4,080 萬參數"]
    B --> D["讀字頭與空間頭<br/>約 260 萬參數"]
    C --> E["JSON:scene、objects、relations"]
    D --> F["JSON:bbox、mask、text"]
    E --> G["下游程式<br/>或純文字模型"]
    F --> G
```

## 2. 影片重點

| 重點 | 影片說法 | 時間 |
|---|---|---|
| 規格 | 5,130 萬參數、Apache 2.0、2 位元量化、單檔 `mirage.cact` 21.6 MB | [0:57](https://www.youtube.com/watch?v=xy1nrCxgeaU&t=47s) |
| 輸出 | 一次前向直接產出機器可讀 JSON,不必用正則清洗文字 | [1:21](https://www.youtube.com/watch?v=xy1nrCxgeaU&t=71s) |
| 要解的痛點 | 以前要串 YOLO、SAM、OCR 再加一個數 GB 的視覺大模型;多套執行環境吃光端側記憶體 | [2:40](https://www.youtube.com/watch?v=xy1nrCxgeaU&t=150s) |
| 上雲的三道門檻 | 弱網延遲、持續呼叫的帳單、隱私 | [3:19](https://www.youtube.com/watch?v=xy1nrCxgeaU&t=189s) |
| 三段式架構 | 780 萬編碼器、4,080 萬解碼器、260 萬讀字頭與分割頭 | [4:02](https://www.youtube.com/watch?v=xy1nrCxgeaU&t=232s) |
| 開放詞彙 | 物體名稱由解碼器產生,附顏色、形狀、材質;同類多個實例共用編號;附簡短推理軌跡 | [4:58](https://www.youtube.com/watch?v=xy1nrCxgeaU&t=288s) |
| 用法一 | 給純文字模型當免訓練的視覺前端(Qwen3 0.6B) | [5:31](https://www.youtube.com/watch?v=xy1nrCxgeaU&t=321s) |
| 用法二 | `cactus.wasm` 在瀏覽器分頁內跑,像素不離開裝置 | [6:13](https://www.youtube.com/watch?v=xy1nrCxgeaU&t=363s) |
| 用法三 | 穿戴、巡檢、機器人;Galaxy S26 NPU 74 毫秒、CPU 107 毫秒 | [7:04](https://www.youtube.com/watch?v=xy1nrCxgeaU&t=414s) |
| 上手 | `pip install cactus-compute`,`describe` 與 `extract` | [7:44](https://www.youtube.com/watch?v=xy1nrCxgeaU&t=454s) |
| 作者實測 | 停止路牌信心 0.644、立柱 0.502;表單選「停止」機率約 0.9;合成小票的單據類型判錯;商店類型棄答機率約 0.73 | [8:08](https://www.youtube.com/watch?v=xy1nrCxgeaU&t=478s) |
| 短板 | 只認 306 個拉丁字元;ARRÊT 的重音讀錯 | [9:27](https://www.youtube.com/watch?v=xy1nrCxgeaU&t=557s) |

## 3. 延伸閱讀與深度補充(一手來源核實)

### 3.1 核實表

| 影片說法 | 結果 | 一手來源怎麼寫 |
|---|---|---|
| 2026-11-06 發布、21.6 MB、`mirage.cact` | 已核實 | 部落格署名 "November 6, 2026";Hugging Face API 顯示檔案 21,611,043 bytes |
| 5,130 萬參數、Apache 2.0 | 已核實 | "Mirage has 51.3 million parameters and fits in about 22 MB using our 2-bit Cactus Quants." 模型卡 `license: apache-2.0` |
| 「2 位元量化」 | **需修正(不是全部 2 位元)** | "Most quantised matrices use 2 bits. The token embedding and mHC routing matrices stay at 4 bits. HConvGLU bands stay at 16-bit floating point." `config.json`:`"cact_bits_map": {"embedding": 4, "mhc": 4, "default": 2}` |
| 六種能力一次前向 | 已核實,細節需修正 | 描述、偵測、讀字、遮罩、關係是同一次;**「決策」(表單)是另一種請求模式**:"The form path is a separate request mode on the same model",而且 "the form path does not run the reader" |
| 780 萬 / 4,080 萬 / 260 萬 | 未能核實(官方文字沒有);數字與權重檔吻合 | 查證 agent 依 `mirage.safetensors` 的張量名分組自算:7,816,493 / 40,845,288 / 2,595,165,合計 51,256,946。分組方式是推定 |
| Hadamard MLP、Engram、4 路 mHC、視覺交叉注意力 | 已核實 | "The eight-layer decoder ... with Hadamard MLPs, engram lookups and four mHC residual lanes." `config.json`:`dec_layers: 8`、`lanes: 4` |
| 座標 0–1000、多邊形輪廓 | 已核實 | "Boxes use a 0 to 1000 coordinate scale relative to the image." |
| 共用實體編號、場景圖、推理軌跡 | 已核實 | 官方對軌跡自己加了警語:"is not a verified account of the internal computation" |
| 搭 Qwen3 0.6B 免訓練看圖 | 已核實 | "Neither model needs a new adapter or a change to its weights." |
| 搭 Cactus 的 Needle 3 文字智能體 | 未能核實 | 官方只測 Qwen3-0.6B,追加 Qwen3-4B、Qwen3-1.7B、Nemotron 3 Nano 4B;沒有把 Needle 3 當文字後端的說法 |
| `cactus.wasm`、瀏覽器內執行 | 已核實 | 平台表列 `cactus.js`、`cactus.wasm`;另有 WASI 版 |
| 權重只下載一次並快取 | 已核實(出自 Needle 部署文) | 反例:HN 有一位使用者回報每換一張圖就重新下載權重(單一說法,未重現) |
| S26 NPU 74 毫秒、CPU 107 毫秒 | 數字已核實;**測試條件未能核實** | 全文只有一句 "taking 74 ms end to end on a Samsung Galaxy S26 NPU or 107 ms on its CPU",沒有解析度、輸出區段、執行緒數。影片說「官方與第三方基準」,實際只有官方 |
| `pip install cactus-compute`、不拉 PyTorch | 已核實 | PyPI 基本依賴只有 `huggingface_hub`、`Pillow>=10`、`pydantic>=2.11`;首次使用會下載預編譯引擎與權重 |
| `extract` 回傳各選項機率、可棄答 | 已核實 | "The candidate set includes abstention." 官方提醒:"a value of 0.8 is not an established 80% real-world correctness rate" |
| 讀字只認 306 個拉丁字元 | 已核實 | "It reads Latin script only. Its 306 characters are ..." |
| 不支援中、日、阿拉伯文 | 已核實(阿拉伯文由「只認拉丁」推得) | 貢獻者在 issue #190:"Cyrillic, Greek, CJK and Hebrew are not supported." |
| ARRÊT 讀成 ARRÉT | 已核實 | 官方示例自己就寫 "including the OCR's incorrect accent in ARRÉT" |
| 「早期社群 8 個重音詞全錯」 | 未能核實(「8」這個數) | 最接近的一手資料是 issue #190:18 個帶變音符號的片語,完全吻合 0 個或 1 個;忽略重音則 15 個或 9 個。作者自稱只是小型探測 |
| 官方沒公布與專用 OCR 的對照 | 已核實,但官方有給數字 | issue #190:"The 2-bit reader reads 81.8% of words exactly on IIIT5K and 80.2% on IC13." |
| 配套閱讀模型 Oasis 是「社區」的 | 已核實(影片說社區,沒說錯) | Oasis 是第三方帳號 `phanerozoic` 的衍生作,不是 Cactus 官方。它是整個 Mirage 換讀字頭與引擎,不是獨立的閱讀模型 |
| LLMTest 評測站、OpenCV 團隊回饋 | 未能核實 | 搜尋不到對應頁面 |
| 兩個同名 MIRAGE 學術專案 | 已核實 | arXiv 2506.08900(視網膜 OCT,2025-06-10)、arXiv 2508.13223(AI 生成圖偵測,2025-08-17) |
| 生態:語音約 16.9 MB、工具呼叫 2,900 萬到 1.21 億參數 | 已核實 | Whistle 模型卡 "A 16.9 MB speech model";Needle 3 "29-121M parameter" |

### 3.2 「2 位元」到底多小

- 格式文寫明每個權重的成本是 `b + 1/8`:2 位元檔實際 2.125 bit,4 位元檔 4.125 bit。做法是 128 個權重一組,先做 Walsh-Hadamard 旋轉,再用 Lloyd-Max 碼本,每組另存一個 16 位元浮點的範數。
- 全檔平均約 3.37 bit/參數(21,611,043 × 8 ÷ 5,126 萬,查證 agent 自算),因為嵌入層與部分張量保留較高精度。
- 官方沒公布浮點版對 2 位元版的精度對照。唯一相關說法在 issue #190:重音錯誤不是量化造成的,全精度模型也一樣。

### 3.3 輸出 JSON 長什麼樣

官方沒有正式 schema,欄位來自官方文章的完整範例:

| 區段 | 欄位 |
|---|---|
| `scene` | `setting`、`surface`、`lighting`、`atmosphere` |
| `objects[]` | `id`、`name`、`bbox`(四個 0–1000 整數)、`score`、`position`、`description` |
| `regions[]` | `id`、`name`、`position`、`description`(沒有框) |
| `text[]` | `string`、`bbox`、`score` |
| `relations[]` | `subject`、`predicate`(如 `on`、`attached_to`)、`object` |
| `form` | 表單結果在 `result["form"][欄位名]` |

Python 介面(讀自 repo `cactus/agent/mirage.py`):

```python
import cactus

model = cactus.Mirage()                      # 首次會下載引擎與權重
scene = model.describe("stop_sign.jpg")      # 回傳 dict
form = {"sign": {"enum": ["stop", "yield", "speed_limit"]}}
result = model.extract("stop_sign.jpg", form)  # 內部就是 describe(image, form=form)
```

⚠️ 上面是依原始碼簽名寫的示意,我沒有實際執行;表單寫法以 repo 的 `llms.txt` 為準(欄位支援 `enum`、有界 `integer`、`string`、`x-source`)。

### 3.4 「免訓練視覺前端」的實際分數

Cactus 自己在 Apple M5 Max 上跑 256 題 VQAv2(128 張 COCO 圖),文字模型是 Qwen3-0.6B,滿分 100:

| 給文字模型的內容 | 分數 |
|---|---|
| 只給問題 | 9.3 |
| 只給 `scene` | 28.1 |
| 結構化記錄,不含推理軌跡 | 33.1 |
| 結構化記錄,含推理軌跡 | 31.3 |
| 別張圖的記錄(對照) | 22.2 |

- 影片說「解鎖高質量的視覺問答」。官方自己的用語保守得多:"These are sample scores, not a submission on the full benchmark"、"this table is not a comparison against a native VLM"。
- 分項:是非題 61.3、數字題 21.4、其他 13.2。
- 換更大的文字模型沒有穩定變好:"Follow-up runs with larger text-only readers did not establish consistent gains"。

### 3.5 影片沒提、但會影響採用的事

1. **引擎不開源。** repo 只有 Python 包裝,C++ 引擎是下載的二進位檔。官方回覆(issue #189):"The 4.1.0 engine source is private, we ship only the binaries under Apache-2.0."
2. **輸入縮到 512 像素。** "Mirage fits the image into a 512-pixel square canvas while preserving its aspect ratio." 小字與遠處物件因此吃虧。
3. **提案有上限。** 最多 64 個物體提案、32 個文字提案;沒被提案的東西後面救不回來。
4. **`score` 不是整體信心。** "a score for the region proposal, not a joint confidence in the name, mask and attributes."
5. **讀到的字不回饋給解碼器。** OCR 字串和描述、推理軌跡可能互相矛盾。
6. **描述語言只有七種**(英、德、法、西、義、荷、波蘭),沒有中文。
7. **訓練資料未公開。** `config.json` 只有 `"training_step": 1100000`。
8. **預設開啟匿名遙測**,用 `CACTUS_TELEMETRY=0` 關閉。
9. **已修的 bug:** 輸出 `"score": -nan(ind)` 讓 JSON 解析失敗(issue #201,4.2.6 修);執行緒池問題讓 6 核 Cortex-A55 攝影機跑 56–72 秒(issue #188,4.1.0 修到 4.5–6.4 秒)。
10. **其他裝置的延遲:** 官方 M5 Max CPU 暖機中位數 77.5 毫秒;issue #190 回報 M3 Pro 約 100–150 毫秒;第三方 Oasis 卡量到 x86 描述一張圖 912 毫秒。
11. **社群評價偏負面(Hacker News,2026-12-06):** "The OCR capabilities on this are, frankly, awful. RapidOCR and other dedicated OCR models are much more capable in less than 20 MB."、"Generalization performance on this model is quite poor TBH." 這些是個別使用者意見,沒有樣本代表性。
12. **第三方 Oasis 卡自跑的 Mirage 數字(未獨立驗證):** COCO F1 0.273(IoU 0.5)、遮罩 IoU 0.670、300 張 COCO 有 58 筆不是合法 JSON。卡片沒註明受測版本,NaN 問題官方已回報修復。

## 4. 判讀

- **適合的位置:** 高頻、低風險、可二次校驗的第一線感知(有沒有人、東西大概在哪、拉丁字母的短字串)。
- **不適合:** 中文任何文字辨識、發票金額這類錯一個字就出事的欄位、需要可重現基準數字的採購決策。
- 影片結論「機器視覺徹底擺脫昂貴基礎設施」說得太滿。官方連標準偵測基準都沒公布,第三方數字也不好看。

## 5. 應用案例

1. **倉庫 PDA 離線點貨:** 手機本地跑 `describe`,只取 `objects` 的 `name` 與 `bbox` 做「這格有沒有箱子」。箱上條碼仍交給專用掃碼元件,不要靠它的 OCR。
2. **靜態網頁的私密相簿搜尋:** 用 `cactus.wasm` 在分頁裡為每張照片產生 `scene` 與物體名稱,存進 IndexedDB 做關鍵字搜尋。上線前先用開發者工具確認權重真的只下載一次。
3. **台灣情境的限制測試:** 拿一張中文招牌照片跑一次,`text[]` 會是空的或亂碼。這個結果就是決定要不要另接中文 OCR(例如 [[ddddocr-captcha-ocr]] 這類專用模型)的依據。
4. **表單棄答接業務規則:** `extract` 給 `enum` 欄位;機率低或棄答時直接轉人工,不要把 0.9 當成九成正確率。
5. **小文字模型加視覺:** 把 JSON 貼給本機 Qwen3 做是非題(61.3 分),不要拿來數數(21.4 分)。

## 相關筆記

- [[llm-quantization-q4-q8-gguf-qat-explained-mia]] — 量化位元數與精度的基本關係
- [[vit-vision-transformer-how-llm-sees-images]] — 影像切塊進 Transformer 的原理
- [[llm-slm-lrm-vlm-model-routing-guide]] — 小模型、視覺模型與推理模型的分工
- [[local-ai-every-hardware-size]] — 各種硬體大小能跑什麼
- [[system-one-models-jev-calibrated-decisions]] — 另一種「輸出校準機率而非文字」的小決策模型
- [[tinyml-efficient-ai-mit-6-5940-course-map]] — 模型壓縮與端側部署的課程地圖

## 來源

- Why QQ:〈22MB 的 AI,竟然能在浏览器里离线看图?〉 https://www.youtube.com/watch?v=xy1nrCxgeaU (2026-12-10,官方 zh-Hans 字幕)
- Cactus Compute 部落格:Mirage 發布文 https://cactuscompute.com/blog/mirage
- Cactus Compute 部落格:Structured perception(VQA 實驗與表單模式) https://cactuscompute.com/blog/structured-perception
- Cactus Compute 部落格:.cact 格式與量化 https://cactuscompute.com/blog/cact-format
- Cactus Compute 部落格:OCR 解碼 https://cactuscompute.com/blog/ocr-decoding
- Hugging Face 模型卡與 config https://huggingface.co/Cactus-Compute/mirage
- GitHub repo(Python 包裝,commit f16bf49) https://github.com/cactus-compute/cactus
- Issue #190(重音與 OCR 數字) https://github.com/cactus-compute/cactus/issues/190
- PyPI https://pypi.org/project/cactus-compute/
- 第三方衍生模型 Oasis(含對 Mirage 的自跑數字) https://huggingface.co/phanerozoic/oasis
- Hacker News 討論串 https://news.ycombinator.com/item?id=50785139
- 同名專案:arXiv 2506.08900 https://arxiv.org/abs/2506.08900 、arXiv 2508.13223 https://arxiv.org/abs/2508.13223
