# Cohere Transcribe 2 Nano 能取代 faster-whisper large-v3-turbo 嗎?官方數字核實與中英夾雜實測

> 起因:使用者問「目前用哪個 Faster Whisper 模型」、「新出的 Transcribe 2 Nano 詞錯率據說很低,能不能改用」。
> ⚠️ 實測規模:短片 5 段共約 15 分鐘 + 長片 5 段共 100 分鐘(4 段台灣腔中文、1 段英文),**單次執行、單一機器(i7-1260P,CPU)**;英文長片只有 1 支,只能當參考,不是統計結論。
> ✅ **決策(2026-12-09,使用者):維持 faster-whisper `large-v3-turbo` 為預設,不換成 Nano 或 2B。**Cohere 僅在需要時用 `dual_transcribe.py` 當選用的第二意見;不納入排程流程。
>
> ⚠️ 官方數字是 Cohere **自己測、自己發布**;我讀了 Hugging Face 模型卡、Cohere 部落格與文件頁,沒有獨立第三方複現。

## 一句話

> **目前用的是 faster-whisper `large-v3-turbo`(CPU、int8、beam 5、`vad_filter`、不帶 prompt),寫死在 `scripts/media/whisper_transcribe.py`。** 5 段 20 分鐘長片(4 段台灣腔中文夾英文、1 段英文)實測:**中文(台灣腔)turbo 最準**(CER 6.8%,Cohere 2B 8.4%、Nano 10.1%);**英文長片 Cohere 較準**(8.8–9.1% 對 turbo 10.7%,僅 1 支)。速度:Nano 約 0.09、2B 約 0.31、turbo 約 0.5(處理時間 ÷ 音訊長度)。**結論:不取代預設;把 Cohere 當「第二意見」,用雙模型比對標出可疑處**(已做成 `scripts/media/dual_transcribe.py`)。

```mermaid
flowchart TD
    A["影片音訊"] --> B["turbo 轉錄 預設引擎"]
    A --> C["Cohere 轉錄 Nano 或 2B"]
    B --> D["對齊並找出不一致處"]
    C --> D
    D --> E["diff.md 可疑清單 含時間連結"]
    E --> F{"能用截圖 說明欄 官方文件確認"}
    F -->|"能"| G["更正筆記 逐字稿以 turbo 為準"]
    F -->|"不能"| H["問使用者 或記 TRANSCRIPT-PENDING.md"]
```

## 0. 核實總表(官方說法)

| 說法 | 判定 | 依據 |
|---|---|---|
| Nano 是 Cohere Transcribe 2 的小型版,450M 參數、Apache 2.0、14 種語言 | ✅ | 模型卡;含中文(普通話)`zh`,**未說明輸出繁體或簡體**,也沒提粵語 |
| 「詞錯率非常低」 | ⚠️ 要看語言 | 模型卡 FLEURS 平均 **4.51%**(turbo 4.58%、large-v3 5.31%);**英文 3.95%(turbo 4.05%)**;但**中文 CER 8.83%,比 turbo 的 7.96% 與 large-v3 的 7.61% 都差**,也差於自家 2B 版的 6.84% |
| Open ASR Leaderboard 英文 | ⚠️ | Nano 5.77%;**turbo 5.65%**,在英文榜上 turbo 還略好 |
| 夾雜語言(code-switching) | ❌ 官方弱項 | 模型卡:SwitchLingua WER **14.91%**,**錯誤是 2B 版的兩倍以上**,建議「頻繁切換語言就用 2B」;可用自動偵測語言輔助 |
| 長音檔 | ✅(實測) | 超過 35 秒自動切段並接回;**20 分鐘片段 5 支都正常完成** |
| 時間戳 | ✅(我測了可用性) | 支援 10 毫秒字詞時間戳,中文是**逐字**;官方只在英、法、荷文驗證過時間戳準確度 |
| CPU 可用性 | ✅(實測) | 官方沒給 CPU 數字;**我實測 RTF 約 0.10(turbo 約 0.54)** |
| 不支援 | 補充 | 無自訂詞表或 prompt、無說話者分離、無串流 |

## 1. 目前的設定

- `scripts/media/whisper_transcribe.py`:`MODEL = "large-v3-turbo"`,`WhisperModel(device="cpu", compute_type="int8")`,`beam_size=5`、`vad_filter=True`,預設不帶 `--prompt`(2026-11-08 的基準決定)。
- 對照過往基準:見 [[whisper-cpp-vs-faster-whisper-benchmark]]、[[moss-transcribe-diarize-evaluation]]。

## 2. 實測設計

| 項目 | 內容 |
|---|---|
| 參考答案 | 上傳者**人工字幕**(`--write-subs`,不用自動字幕) |
| 短片組(先做) | Why QQ 三支(中文夾英文技術詞)、TED 英文兩段,各約 3 分鐘,共約 15 分鐘 |
| **長片組** | **L1** 李宏毅〈生成式AI導論〉第 1 講、**L2** 哈佛商業評論 × 簡立峰訪談、**L3** 思想實驗室(TPU 與 Gemini)、**L4** 台大人工智慧導論(陳縕儂)、**L5** Stanford CS229(英文);各取 20 分鐘(自 2 分鐘起),共 100 分鐘。L1–L4 都是**台灣腔中文夾英文術語** |
| 模型 | turbo(本專案設定);Cohere Nano(450M);Cohere Transcribe 2(2B,`CohereLabs/cohere-transcribe-2.0`);Cohere 各有「逐字」與「clean(刪贅詞)」兩種模式 |
| 評分 | 簡繁統一、去標點空白、**中文數字統一成阿拉伯數字**;字元錯誤率(CER);另算參考答案中英文單字的召回率 |

⚠️ **字幕不是完美答案**:人工字幕會刪贅詞、英文專名有時寫成中文(例如參考寫「哈佛」,模型寫 `Hubbard`),**所有模型共用同一份,適合比較、不適合當絕對值**。

## 3. 結果

### 3.1 短片(約 15 分鐘,3 段中文夾英文 + 2 段英文)

| 類型 | turbo | Nano | 備註 |
|---|---|---|---|
| 中文夾英文合計 CER | 6.43% | 5.19% | turbo 在一段影片尾端出現幻覺迴圈,拉高其錯誤;Nano 沒有 |
| 英文 CER | 3.83% | 4.08% | 打平 |
| CPU 速度 | 約 0.54 | 約 0.10 | |

### 3.2 長片(5 段 × 20 分鐘)

| 片段 | 類型 | turbo | Nano 逐字 | Nano clean | 2B 逐字 | 2B clean |
|---|---|---|---|---|---|---|
| L1 李宏毅 | 台灣腔中文夾英文 | 4.36 | 4.86 | 4.79 | 3.87 | **3.80** |
| L2 簡立峰訪談 | 台灣腔,商業與 AI | **5.50** | 12.14 | 10.99 | 9.55 | 8.79 |
| L3 思想實驗室 | 台灣腔,英文專名多 | **10.97** | 14.25 | 13.98 | 12.89 | 12.61 |
| L4 台大 AI 導論 | 台灣腔,CS 術語多 | **6.35** | 10.62 | 10.42 | 8.30 | 8.18 |
| 中文合計 | | **6.80** | 10.52 | 10.11 | 8.68 | 8.38 |
| L5 CS229 | 英文 | 10.71 | 19.01 | 9.07 | 18.79 | **8.80** |
| 速度(處理時間 ÷ 音訊長度) | | 約 0.5 | 約 0.09 | 約 0.09 | 約 0.31 | 約 0.31 |

重點讀法:
1. **台灣腔中文夾英文:turbo 最準**,2B 其次,Nano 最差。除 L1 外 turbo 都領先;L2 turbo 的 5.5% 對 Nano 的 11%,差距明顯。與官方 FLEURS 中文數字(Nano 8.83、turbo 7.96)方向一致。
2. **英文長片:Cohere 稍準**,但**必須用 `clean` 模式**:逐字模式會把「um、you know、呃」都寫進去,對人工字幕就多出約 10% 的錯誤。只有 1 支英文,**樣本太少不能下定論**。
3. **參考英文單字召回**:L1 turbo 63%、Nano 84%、2B 93%;L3 turbo 74%、2B 84%。**Cohere 在英文專名(`Claude`、`founder`、`research`)召回較高**,但把整體 CER 拉回來的是中文部分,turbo 的中文誤差更低。
4. **兩邊都會錯的專名**:`Claude→cloud`、`Podcast→Parkets`、`哈佛→Hubbard`、`CUDA→cooter`、`ChatGPT→確具/確據`、`OpenCode→歐彭 code`。專名一定要截圖校正,與模型選擇無關。
5. **短片與長片結論相反**:短片 Nano 看似持平甚至領先,原因是 turbo 那段幻覺;換成 20 分鐘台灣腔長片後,Nano 明顯落後。**短樣本不可靠**。
6. 2B 比 Nano 在中文準 1.7 個百分點(CER 8.4 對 10.1),但速度慢三倍,仍沒追上 turbo。

### 3.3 三模型對照總表(clean 模式;CER %,越低越準)

| 片段 | turbo | Nano | 2B |
|---|---|---|---|
| L1 李宏毅 | 4.36 | 4.79 | **3.80** |
| L2 簡立峰 | **5.50** | 10.99 | 8.79 |
| L3 思想實驗室 | **10.97** | 13.98 | 12.61 |
| L4 台大 AI 導論 | **6.35** | 10.42 | 8.18 |
| 中文合計 | **6.80** | 10.11 | 8.38 |
| L5 英文 | 10.71 | 9.07 | **8.80** |
| 處理時間 ÷ 音訊長度 | 約 0.5 | 約 0.09 | 約 0.31 |

## 4. 建議與流程

| 項目 | 結論 |
|---|---|
| 要不要把預設換成 Nano 或 2B | **不要**。台灣腔中文是主要素材,turbo 最準 |
| Nano / 2B 的用途 | **第二意見**:同一支影片跑兩個模型,標出不一致處(實測 3 分鐘中文夾英文片段 923 字元中只標出 21 處,比逐段重讀省很多),再核對 |
| 英文長影片 | 可考慮用 Cohere 2B `clean` 當第二意見,或在更多樣本確認後再議 |
| 風險 | ①需要獨立 Python 環境(torch 與 transformers 主幹版);②**不支援 prompt 與詞表**,現有「定點重轉專有名詞」補救手段用不了;③輸出簡繁官方未說明(本測試輸出簡體);④時間戳為逐字,要自己組成段落;⑤長片 20 分鐘內穩定,沒測 1 小時以上 |
| 沒測 | 粵語與純台語、背景音樂重的影片、1 小時以上長片、說話者重疊 |

### 雙模型比對流程(已實作)

```bash
python scripts/media/dual_transcribe.py <影片ID或檔案> --language zh --outdir out/ \
    --nano-python <Cohere venv 的 python.exe>          # 加 --model 2b 用 2B
```

輸出 `turbo.txt`、`cohere.txt`(帶時間)、`diff.md`(不一致處 + 連到影片提前 10 秒的連結)、`diff.json`。處理方式:每列用截圖、說明欄、官方文件核對;核對不出來依 CLAUDE.md 流程問使用者或記 `TRANSCRIPT-PENDING.md`。**逐字稿仍以 turbo 為準。** 已寫入 `SCHEDULES.md` 共通踩坑(選用流程)。

## 應用案例

### 案例 1|同片雙模型比對,找出疑似聽錯處
- 同一支影片轉兩份,把差異處(如 `Claude` 對 `cloud`)列成清單,只對這些位置截圖校正,比逐段讀稿省時間。

### 案例 2|Whisper 轉出怪重複時的備援
- 遇到尾端出現同句重複(幻覺迴圈),用 Nano 重轉該段;本測試的 Z2 就是這種情況。

### 案例 3|評估要不要換模型的三步
- 用人工字幕做參考、先統一數字格式再算錯誤率、看夾雜英文專名而不是只看總分。**不要只看廠商平均數**。

### 案例 4|台灣腔講座與訪談照舊用 turbo
- 長片實測台灣腔中文 turbo 最準;這類素材(課程、訪談)不要換成 Nano。需要加強時才用雙模型比對找可疑處。

## 相關筆記

- [[whisper-cpp-vs-faster-whisper-benchmark]]:whisper.cpp 與 faster-whisper 的 CPU 基準與幻覺迴圈
- [[moss-transcribe-diarize-evaluation]]:另一個語音轉文字模型(MOSS-TD)的評估
- [[local-ai-every-hardware-size]]:各尺寸硬體能跑什麼本地 AI

## 來源

- [CohereLabs/cohere-transcribe-2.0-nano(Hugging Face)](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano)、[Cohere:Transcribe 2](https://cohere.com/blog/transcribe-2)、[Cohere 文件:Announcing Transcribe 2 and Transcribe 2 Nano](https://docs.cohere.com/changelog/transcribe-2)(讀模型卡、部落格與更新日誌;部落格後段為摘要讀取)
- 本機實測:腳本在 `research/asr-nano-eval/`(音訊、字幕與輸出為第三方內容,不進版控);短片:Why QQ 三支(YouTube `nWowfXJ_Djw`、`83aNKCoaBOQ`、`BXao4E2dhgY`)、TED 一支(`qp0HIF3SfI4`);長片:`JGtqpQXfJis`、`XHTfeCk0GwQ`、`lie9zRW2P6A`、`sH2ZGgShfDQ`、`DATnpGoGhM8`;參考答案取上傳者人工字幕
- 雙模型比對腳本:`scripts/media/dual_transcribe.py`、`scripts/media/nano_worker.py`
