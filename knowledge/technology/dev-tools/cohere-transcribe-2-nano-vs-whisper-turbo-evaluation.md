# Cohere Transcribe 2 Nano 能取代 faster-whisper large-v3-turbo 嗎?官方數字核實與中英夾雜實測

> 起因:使用者問「目前用哪個 Faster Whisper 模型」、「新出的 Transcribe 2 Nano 詞錯率據說很低,能不能改用」。
> ⚠️ 實測規模小:**5 段、共約 15 分鐘**(3 段中文夾英文、2 段英文),**單次執行、單一機器(i7-1260P,CPU)**;結果只能當「這個情境的參考」,不是統計結論。
> ⚠️ 官方數字是 Cohere **自己測、自己發布**;我讀了 Hugging Face 模型卡、Cohere 部落格與文件頁,沒有獨立第三方複現。

## 一句話

> **目前用的是 faster-whisper `large-v3-turbo`(CPU、int8、beam 5、`vad_filter`、不帶 prompt),寫死在 `scripts/media/whisper_transcribe.py`。** Nano(450M,Apache 2.0)在我們的中英夾雜測試裡**準確度與 turbo 打平**(CER 5.2% 對 6.4%,差距主要來自 turbo 在一段影片尾端的幻覺迴圈),**CPU 速度約快 5 倍**;但它**官方自己的中文與夾雜語言數字都不如 turbo / 2B 版**,且需要另一套環境,**我的建議是「先當實驗、不要直接換掉預設」**。

```mermaid
flowchart TD
    A["要不要把預設換成 Nano"] --> B{"評估項目"}
    B --> C["準確度 打平<br/>夾雜術語兩者都會錯"]
    B --> D["速度 CPU 約快 5 倍"]
    B --> E["整合成本<br/>需 torch 與 transformers 主幹版"]
    B --> F["未驗證<br/>長片 分段時間戳 繁體輸出"]
    C --> G["結論 先並行試用<br/>不取代預設"]
    D --> G
    E --> G
    F --> G
```

## 0. 核實總表(官方說法)

| 說法 | 判定 | 依據 |
|---|---|---|
| Nano 是 Cohere Transcribe 2 的小型版,450M 參數、Apache 2.0、14 種語言 | ✅ | 模型卡;含中文(普通話)`zh`,**未說明輸出繁體或簡體**,也沒提粵語 |
| 「詞錯率非常低」 | ⚠️ 要看語言 | 模型卡 FLEURS 平均 **4.51%**(turbo 4.58%、large-v3 5.31%);**英文 3.95%(turbo 4.05%)**;但**中文 CER 8.83%,比 turbo 的 7.96% 與 large-v3 的 7.61% 都差**,也差於自家 2B 版的 6.84% |
| Open ASR Leaderboard 英文 | ⚠️ | Nano 5.77%;**turbo 5.65%**,在英文榜上 turbo 還略好 |
| 夾雜語言(code-switching) | ❌ 官方弱項 | 模型卡:SwitchLingua WER **14.91%**,**錯誤是 2B 版的兩倍以上**,建議「頻繁切換語言就用 2B」;可用自動偵測語言輔助 |
| 長音檔 | ⚠️ | 超過 35 秒自動在安靜處切段並接回;沒寫總長度上限;**本測試最長 3 分鐘,沒測長片** |
| 時間戳 | ✅(我測了可用性) | 支援 10 毫秒字詞時間戳,中文是**逐字**;官方只在英、法、荷文驗證過時間戳準確度 |
| CPU 可用性 | ✅(實測) | 官方沒給 CPU 數字;**我實測 RTF 約 0.10(turbo 約 0.54)** |
| 不支援 | 補充 | 無自訂詞表或 prompt、無說話者分離、無串流 |

## 1. 目前的設定

- `scripts/media/whisper_transcribe.py`:`MODEL = "large-v3-turbo"`,`WhisperModel(device="cpu", compute_type="int8")`,`beam_size=5`、`vad_filter=True`,預設不帶 `--prompt`(2026-11-08 的基準決定)。
- 對照過往基準:見 [[whisper-cpp-vs-faster-whisper-benchmark]]、[[moss-transcribe-diarize-evaluation]]。

## 2. 實測設計

| 項目 | 內容 |
|---|---|
| 參考答案 | 上傳者**人工字幕**(`--write-subs`,不用自動字幕):Why QQ 三支(中文夾英文技術詞)、TED 一支英文兩段 |
| 片段 | Z1、Z2、Z3 各約 3 分鐘(中文夾英文),E1、E2 各約 3 分鐘(英文) |
| 對照 | turbo(本專案設定)、Nano(指定語言)、Nano(自動偵測)、Nano(`clean` 模式) |
| 評分 | 簡繁統一、去標點空白、**中文數字統一成阿拉伯數字**(否則「四零九零」與「4090」會被算錯);字元錯誤率;英文另算詞錯率 |

⚠️ **字幕不是完美答案**:人工字幕可能與口說有出入,兩個模型都吃同一份,所以適合比較、不適合當絕對值。

## 3. 結果

| 片段 | 類型 | turbo | Nano 指定語言 | Nano 自動偵測 | Nano clean |
|---|---|---|---|---|---|
| Z1 | 中文夾英文 | 6.43 | 6.61 | 6.61 | 6.61 |
| Z2 | 中文夾英文(多英文專名) | **8.05** | 3.48 | 3.48 | 3.48 |
| Z3 | 中文夾英文(Colab、OpenCode 等) | 5.00 | 5.19 | 5.19 | 4.42 |
| 中文類合計 | | 6.43 | 5.19 | 5.19 | 4.93 |
| E1 | 英文(CER) | 1.61 | 2.09 | 2.09 | 1.61 |
| E2 | 英文(CER) | 5.80 | 5.84 | 5.84 | 5.84 |
| 英文詞錯率 E1 / E2 | | 1.94 / 6.52 | 2.38 / 6.70 | 2.38 / 6.70 | 1.94 / 6.70 |
| CPU 速度(處理時間 ÷ 音訊長度) | | 約 0.54 | 約 0.10 | 約 0.10 | 約 0.10 |

重點讀法:
1. **Z2 的差距主因不是辨識更準**:turbo 在該片段尾端出現**幻覺迴圈**(重複「並且有用戶端…」),拉高錯誤;Nano 沒有。這只在 1 個片段出現,但正是 CLAUDE.md 提過的風險類型。
2. **其餘片段兩者幾乎一樣**(Z1、Z3、E1、E2 差距在 0.5 個百分點內);**這樣的樣本量分不出勝負**。
3. **夾雜的英文專名兩者都會錯,且錯法相近**:`Claude→cloud`、`CUDA→cooter/kood`、`OpenCode→歐彭扣的/旅遊棚扣得`、`llama→拉碼`。Nano 沒有展現官方宣稱的英文優勢。
4. 自動偵測語言與指定語言**結果相同**(本批片段都 ≥ 3 分鐘,語言明確)。
5. `clean` 模式略低(Z3、E1),但**會刪除贅詞與重複**,與人工字幕比較時佔便宜;**筆記用途要不要刪贅詞要自己決定**。

## 4. 建議

| 項目 | 結論 |
|---|---|
| 要不要直接取代預設 | **不要** |
| 值得做的 | 把 Nano 當「第二意見」:同一支影片跑兩個模型,兩邊不一致處標出來,正好對應 CLAUDE.md 要求的「檢查不合理字眼」 |
| 優勢 | 速度約 5 倍;本測試沒出現幻覺迴圈;逐字時間戳可用 |
| 風險 | ①夾雜語言是官方公開弱項(本測試片段是技術詞穿插、不是整句切換,沒測到最糟情況);②要另開 Python 環境:`torch`、`transformers` **主幹版**(從 git 安裝,Python 3.11+);③**不支援 prompt 與詞表**,現有「定點重轉專有名詞」的補救手段沒了;④長片(30 分鐘以上)穩定性沒測;⑤輸出繁體或簡體官方未說明;⑥時間戳要自己從逐字時間戳組成 `[m:ss]` 段落 |
| 下一步建議實驗 | 挑 3–5 支**30 分鐘以上**的長片(含我們實際跑過 Whisper 的),比較時間戳與幻覺;再加一組**整句中英切換**(如 Mia、白白說)與純口語粵語/台灣腔國語;若要追求準確度,試官方 2B 版(Transcribe 2) |

## 應用案例

### 案例 1|同片雙模型比對,找出疑似聽錯處
- 同一支影片轉兩份,把差異處(如 `Claude` 對 `cloud`)列成清單,只對這些位置截圖校正,比逐段讀稿省時間。

### 案例 2|Whisper 轉出怪重複時的備援
- 遇到尾端出現同句重複(幻覺迴圈),用 Nano 重轉該段;本測試的 Z2 就是這種情況。

### 案例 3|評估要不要換模型的三步
- 用人工字幕做參考、先統一數字格式再算錯誤率、看夾雜英文專名而不是只看總分。**不要只看廠商平均數**。

### 案例 4|CPU 排程省時
- 每日巡檢若要處理多支無字幕影片,Nano 約 0.1 倍即時,3 支 20 分鐘影片約 6 分鐘;但得先確認長片穩定性。

## 相關筆記

- [[whisper-cpp-vs-faster-whisper-benchmark]]:whisper.cpp 與 faster-whisper 的 CPU 基準與幻覺迴圈
- [[moss-transcribe-diarize-evaluation]]:另一個語音轉文字模型(MOSS-TD)的評估
- [[local-ai-every-hardware-size]]:各尺寸硬體能跑什麼本地 AI

## 來源

- [CohereLabs/cohere-transcribe-2.0-nano(Hugging Face)](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano)、[Cohere:Transcribe 2](https://cohere.com/blog/transcribe-2)、[Cohere 文件:Announcing Transcribe 2 and Transcribe 2 Nano](https://docs.cohere.com/changelog/transcribe-2)(讀模型卡、部落格與更新日誌;部落格後段為摘要讀取)
- 本機實測:腳本在 `research/asr-nano-eval/`(音訊、字幕與輸出為第三方內容,不進版控);測試影片為 Why QQ 三支(YouTube `nWowfXJ_Djw`、`83aNKCoaBOQ`、`BXao4E2dhgY`)與 TED 一支(`qp0HIF3SfI4`),參考答案取上傳者人工字幕
