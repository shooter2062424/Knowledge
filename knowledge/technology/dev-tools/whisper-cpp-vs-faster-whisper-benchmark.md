# whisper.cpp vs faster-whisper:本機 CPU 轉錄 Benchmark(中英文速度與準確度)

> 自製 benchmark:兩個都宣稱「比原版 OpenAI Whisper 快」的推論實作——**whisper.cpp**(C/C++,經 `pywhispercpp` 綁定)與 **faster-whisper**(CTranslate2 後端,我們原本在用的)——在**本機 CPU** 上對同一批中/英文音訊做轉錄,比較**速度**與**準確度**,決定未來用哪個當預設 transcribe 引擎。

---

## 一句話結論

**同樣 small 模型下,兩者準確度幾乎相同(都受 small 模型限制、錯誤模式一致),但 whisper.cpp 明顯更快——中文 1.9×、英文 1.4×。** 即使 whisper.cpp 需要先把音訊轉成 16kHz wav(本機無系統 ffmpeg,用已裝的 **PyAV** 轉,開銷僅 **0.5 秒**可忽略),端到端仍大幅勝出。

> ⚠️ **但有一個會毀掉整份逐字稿的致命前提(實戰踩雷後補充,見下方「重大踩雷」):whisper.cpp 沒有內建 VAD,遇到背景音樂/長靜音/純配樂段會陷入「幻覺迴圈」——同一句話重複幾百行,整篇報廢。** 所以**不是無腦換 whisper.cpp**,而是:**乾淨人聲(演講/單人解說)→ whisper.cpp(快);有背景音樂/旁白配樂/雜訊的影片 → faster-whisper(`vad_filter=True`,穩)。**

---

## 🔄 2026-07 更新:三方比較 + whisper.cpp 已加 VAD(但綁定沒跟上)

> 這份 benchmark 原本只比 whisper.cpp vs faster-whisper。使用者問「**現在(2026-07)三個引擎——原版 OpenAI Whisper、faster-whisper、新版 whisper.cpp——哪個最穩且快?我現在用哪個?**」補充如下。

### ① 我們現在用的是 faster-whisper
本 Knowledge 的 YouTube 轉錄流程(CLAUDE.md 第 6 步)用的是 **faster-whisper**:`WhisperModel('small', device='cpu', compute_type='int8', cpu_threads=6).transcribe(path, language='zh', vad_filter=True, beam_size=5, condition_on_previous_text=False, no_repeat_ngram_size=3)`。

### ② 三個引擎的定位

| 引擎 | 本質 | 速度(CPU) | 內建 VAD | Python API |
|---|---|---|---|---|
| **原版 OpenAI Whisper**(`openai-whisper`) | PyTorch 參考實作 | **最慢**(基準 1×)、最吃記憶體 | ❌ 無(靠 30s 窗口,靜音段易幻覺) | 有,但慢 |
| **faster-whisper**(CTranslate2) | 重寫的推論後端 | 比原版快約 **4×**、省記憶體 | ✅ **內建 Silero VAD(`vad_filter=True`,一行搞定)** | **turnkey** |
| **whisper.cpp**(GGML,C/C++) | 純 C/C++、GGML | CPU 最快之一,**Apple Silicon(Metal/Core ML)壓倒性** | ⚠️ **CLI 已加(見③),但 Python 綁定沒跟上** | `pywhispercpp`,但不透傳 VAD |

> **準確度三者相同**:都用同一套 OpenAI Whisper 權重,WER 由**模型大小**決定(small ≈ 3.4% EN WER、medium ≈ 2.9%),**不是引擎差異**。要更準只能升 model,不是換引擎。

### ③ 最重要的更新:whisper.cpp 現在有 VAD 了——但只在 CLI

- **whisper.cpp 本體**(v1.7.6 起、至 **v1.8.x / v1.9.1**,2026)**已內建 Silero VAD**:`whisper-cli --vad --vad-model ggml-silero-v*.bin`,還可調 `--vad-threshold`、`--vad-min-silence-duration-ms` 等。**原本「無 VAD → 幻覺迴圈」的致命缺陷,在 CLI 端已被補上。**
- **但我們是用 `pywhispercpp`(Python 綁定,最新 v1.5.0,2026-05)** ——**它目前不透傳 VAD 參數**(README 說「可傳任意 whisper.cpp 參數」,但社群實測 pywhispercpp **沒有 turnkey 的 Silero VAD**)。也就是說:**若走 Python 綁定,那個「背景音樂→同句重複數百行」的雷仍在**;要吃到 whisper.cpp 的 VAD,得改成 **shell out 呼叫 `whisper-cli --vad`**(另需下載 `ggml-silero` VAD 模型)。

### ④ 速度:看硬體,不是誰恆快

外部 2026 benchmark(promptquorum)與本機實測合看:
- **Apple Silicon(Metal / Core ML)**:**whisper.cpp 壓倒性勝**(faster-whisper 無法用 Metal),可比 faster-whisper CPU 快約 3×。
- **NVIDIA GPU**:**faster-whisper 勝**(CTranslate2 int8,~12× 即時 vs whisper.cpp CUDA ~8×)。
- **x86 CPU(我們的環境,Windows、無 GPU)**:**兩者接近、互有勝負**。本機自測(small)whisper.cpp 快 1.4–1.9×;但 promptquorum 的 base 模型測試反而是 faster-whisper int8(~20× 即時)略勝 whisper.cpp(~15×)。**差距取決於 model/量化/機器,不是一面倒。**
- **原版 OpenAI Whisper**:三者最慢,除非要「最標準參考輸出」否則不推 CPU 上用。

### ⑤ 結論(2026-07):本 pipeline 續用 faster-whisper

**在「Windows x86、無 GPU、Python 程式化、任意 YouTube 音訊(幾乎都有片頭/配樂)」這個組合下,faster-whisper 仍是最穩且夠快的預設**,原因:
1. **turnkey Silero VAD(`vad_filter=True`)**——這是對付任意音訊幻覺迴圈的剛需,而 pywhispercpp 至今拿不到;
2. x86 CPU 上速度與 whisper.cpp 同級(甚至某些配置更快);
3. 直接吃 mp4/m4a/webm(PyAV),不必轉 wav。

**什麼時候才值得換 whisper.cpp**:① 你在 **Apple Silicon** 上(Metal/Core ML 巨大加速);② **嵌入式 / 無 Python** 環境(純 C 二進位);③ 素材是**乾淨單人人聲**且想在 x86 上多榨 1.4–1.9× 速度(此時無 VAD 也沒差)。**這三種都不是本機情況,故維持 faster-whisper。** 若未來 `pywhispercpp` 開放 VAD 透傳,再重評。



---

## 測試設置(力求公平)

| 項目 | 設定 |
|---|---|
| 機器 | Windows 11、16 核 CPU、**無 GPU**、**無系統 ffmpeg** |
| 模型 | **small**(兩邊對等);faster-whisper=`int8` 量化、whisper.cpp=`ggml-small.bin`(fp16) |
| 執行緒 | 兩邊都 **8 threads** |
| 解碼 | 都 beam(faster `beam_size=5`);關閉 VAD 以單純比引擎 |
| 素材 | **中文 5 分鐘**(科技解說,含中英混雜術語)+ **英文 5 分鐘**(蘇姿丰 MIT 演講),各截前 300 秒、轉 16kHz mono wav |
| 計時 | 只計 `transcribe()` wall time;模型載入/下載不計;**單一引擎獨佔 CPU**(等其他背景任務跑完才計時) |

> 註:faster-whisper 是 `int8`、whisper.cpp 是 `fp16`,不是完全對等的量化——理論上 whisper.cpp(fp16)精度應**略高**、速度應**略慢**,但實測 whisper.cpp **又快又不輸準確度**,優勢更明確。

---

## 結果一:速度(whisper.cpp 完勝)

| 引擎 | 中文 5 分(300s) | 英文 5 分(300s) |
|---|---|---|
| **faster-whisper**(small int8) | 136.7s(2.2× 即時) | 89.4s(3.4× 即時) |
| **whisper.cpp**(pywhispercpp, ggml-small) | **72.5s(4.1×)** | **62.3s(4.8×)** |
| **whisper.cpp 加速倍率** | **1.89×** | **1.43×** |

- **PyAV 把 mp4 轉 16kHz wav 的開銷:0.5 秒 / 5 分鐘音訊** → 對 whisper.cpp 的端到端時間幾乎無影響(中文 73.0s vs faster 136.7s,仍快近一倍)。
- 中文加速幅度比英文大(中文解碼較吃力,whisper.cpp 的 C++ 實作優勢更明顯)。
- **對長影片放大優勢**:一支 32 分鐘音訊,faster-whisper 約需十幾分鐘,whisper.cpp 可省下接近一半時間。

## 結果二:準確度(幾乎相同,各有微小勝負)

兩者都是 small 模型,**主要錯誤是 small 模型本身的限制,兩引擎一致**(非引擎差異)。

**中文**(同音/術語):
- 兩者共有的 small 模型錯誤(同樣出現):賦能→「負能」、井然有序→「謹然/僅然」、對講機→「破對獎勢」、毫秒級→「豪妙期」、引以為傲→「擬有惟傲」。
- 差異點打平:`電焊`(whisper.cpp ✅ / faster ❌「電汗」);`零星火花`(faster ✅ / whisper.cpp ❌「靈星」);**英文術語 `issue`**(faster ✅ 保留英文 / whisper.cpp ❌「一宿」)。
- → 中文兩者品質相當;faster 在「中英混雜時保留英文詞」略好,whisper.cpp 在部分中文詞略好。

**英文**([[lisa-su-mit-commencement|蘇姿丰]]演講,本就好轉):
- 兩者幾乎逐字相同、都很準。
- 人名:`Anantha`(faster ✅ 接近正確 / whisper.cpp「Ananda」);`Gorenberg`/`Gorinberg`(難分);兩者都把 MIT 的 `UROP` 聽錯(faster「Europe」/ whisper.cpp「year up」)。
- whisper.cpp **會標 `[APPLAUSE]`** 等非語音事件(視需求是優點或雜訊)。
- → 英文兩者準確度無實質差異。

**小結**:**準確度打平**;要更準的唯一辦法是兩者都換 `medium` 模型(代價是更慢),而非換引擎。

---

## 重大踩雷:whisper.cpp 無 VAD → 背景音樂/靜音段「幻覺迴圈」

benchmark 用的是**乾淨人聲**素材,所以沒暴露這個問題;但在一支**帶背景配樂的財經敘事影片**([[social-arbitrage-chris-camillo|社交套利]],~39 分鐘)實測時踩了大雷:

- **現象**:whisper.cpp 從某個轉場配樂段開始,**把同一句話「我剛剛在中國爆發的那個時候…」連續重複了數百行**(line 280 一路壞到結尾),整份逐字稿從中段全毀、無法使用。
- **根因**:**whisper.cpp(pywhispercpp)沒有內建 VAD(語音活動偵測)**。當某段沒有語音(純配樂、長靜音、雜訊)時,Whisper 模型仍被迫「解碼出文字」,就會吐出上一段的殘留並陷入自我重複的**幻覺迴圈(hallucination loop)**。
- **faster-whisper 為何沒事**:它的 `vad_filter=True` 會**先用 Silero VAD 把非語音段切掉**,根本不丟給模型解碼,從源頭杜絕了這種迴圈。用 faster-whisper 重轉同一支影片即乾淨正常。
- **教訓**:速度數字漂亮 ≠ 可直接上線。**「會不會在無語音段崩掉」對真實 YouTube 影片(幾乎都有片頭/轉場配樂)比「快 1.9×」更關鍵。**

> 結論不是推翻 whisper.cpp,而是**按素材分流**:單人乾淨講話用 whisper.cpp 賺速度;只要影片有配樂/旁白/雜訊就走 faster-whisper 的 VAD。不確定時,**預設走 faster-whisper(穩),確定是乾淨人聲再切 whisper.cpp(快)**。

---

## 實用性對比(決定預設的關鍵)

| 面向 | faster-whisper | whisper.cpp(pywhispercpp) |
|---|---|---|
| 速度 | 基準 | **快 1.4–1.9×** |
| 準確度(同模型) | 基準 | **相當** |
| 輸入格式 | **直接吃 mp4/m4a/webm(PyAV 內建)** | 需 16kHz wav → 用 PyAV 轉(僅 0.5s) |
| 系統 ffmpeg | 不需要 | 不需要(PyAV 轉 wav 繞過) |
| 內建 VAD | **有(`vad_filter`,防幻覺迴圈)** | **無 → 背景音樂/靜音段會幻覺迴圈報廢** |
| 安裝 | 已裝 | `pip install pywhispercpp`(有預編譯 wheel,免 cmake) |
| 適用素材 | **任何影片(含配樂/雜訊)都穩** | **僅限乾淨人聲** |

> faster-whisper 的 VAD **不是可有可無的便利,而是真實 YouTube 影片的剛需**——大多數影片都有片頭/轉場配樂,whisper.cpp 無 VAD 會在那些段落幻覺迴圈。VAD 只對「全程乾淨人聲」的素材才可省略。

---

## 結論與決策

- **按素材分流,不要無腦二選一**:
  - **乾淨人聲(單人演講/解說、無配樂)→ whisper.cpp(`pywhispercpp` + `ggml-small`)+ PyAV 轉 16kHz wav**,賺 1.4–1.9× 速度。
  - **有背景音樂/旁白配樂/雜訊的影片(多數 YouTube 影片)→ faster-whisper + `vad_filter=True`**,避免無 VAD 的幻覺迴圈。
  - **拿不準時預設走 faster-whisper(穩),確定乾淨人聲再切 whisper.cpp(快)。**
- **要更高準確度** → 兩者都升 `medium` 模型(換引擎救不了 small 的同音錯字)。
- 已同步更新 Knowledge `CLAUDE.md` 的 YouTube 轉錄流程與記憶 [[youtube-whisper-fallback]]。

---

## 增補:2026-11-08 large-v3-turbo vs SenseVoice-Small 的中文全片基準,與 `no_repeat_ngram_size` 陷阱

**測試對象:** YouTube 頻道「码农高天」〈你损失63亿美金,是因为员工去别的公司面试?〉https://www.youtube.com/watch?v=fA7gNVUkkc8 (6 分 5 秒,中文口播,夾英文術語)。機器 i7-1260P CPU、64GB,faster-whisper `large-v3-turbo` int8(`scripts/media/whisper_transcribe.py`)與 FunASR `iic/SenseVoiceSmall`(+ fsmn-vad)。

**⚠️ 參考答案的限制(務必先看):** 該片**沒有人工字幕**,YouTube 只有自動字幕;而且其「原文」軌(`en-orig`)是**英文**、`zh-Hans` 是機器翻譯,**不是逐字的中文辨識**,不能直接當參考算 CER(`zh-Hans` 也因 HTTP 429 沒抓到)。所以本基準用**人工裁定的參考答案**:以 turbo 輸出為底、逐處與 SenseVoice 輸出與英文翻譯軌對照,由我依上下文裁定;約 15 處兩者皆合理的歧義(語助詞與近義詞)已盡量中性處理,並把「啊、儿、哎」等語助詞從所有輸出與參考中剔除再算。**因為參考以 turbo 為底,對 turbo 可能略有偏袒,結果的不確定度約 ±1.5 個百分點**——差距小於這個數字的比較不能下結論。

| 設定 | 字錯率(CER,剔除語助詞) | 替換 / 漏 / 多 | 耗時(365 秒音訊) |
|---|---|---|---|
| turbo + 詞表,**現行腳本原本的 `no_repeat_ngram_size=3`** | **7.9%** | 98 / 24 / 14 | 約 222 秒(含載入) |
| turbo 無詞表,`no_repeat_ngram_size=3` | 8.0% | 97 / 27 / 14 | 約 200 秒 |
| turbo + 詞表,**關閉 no_repeat** | **3.9%** | 54 / 9 / 5 | 195 秒 |
| turbo 無詞表,關閉 no_repeat | 4.2% | 53 / 15 / 5 | 196 秒 |
| SenseVoice-Small(含標點、含語助詞) | **4.2%**(含語助詞時 7.0%,多出的 71 個「多」幾乎全是「啊、儿」) | 34 / 16 / 23 | **約 39 秒(載入 7.3 + 推論 31.6),約 9 倍即時** |

**最大的發現:`no_repeat_ngram_size=3` 讓 turbo 的中文錯誤率翻倍。** 原因:中文的 token 很細,這個參數禁止同一個三 token 序列重複出現,於是**第二次以後出現的詞被迫換字**——第一次寫對「調查報告」,之後變成「調察報告」「談查報報」「諒查報道」;「員工」變成「員功、員公、呜工」;「授權」變「授全、掊權」,還出現亂碼字元。關掉之後 turbo 的 CER 由約 8% 降到約 4%。**這個參數過去被當成防幻覺迴圈的標配**(舊配方寫「`condition_on_previous_text=False` 加 `no_repeat_ngram_size=3` 合力壓制迴圈」),對中文是**有害的**;現已從 `whisper_transcribe.py` 移除,改靠 VAD、`condition_on_previous_text=False` 與結尾迴圈偵測。⚠️ 關掉後本片 3 次轉錄都沒有出現幻覺迴圈,但**樣本只有一支**,遇到長靜音或配樂的影片仍要看結尾警告。

**詞表提示(`initial_prompt`)的效果:** 有詞表 3.9% vs 無詞表 4.2%,差距在不確定度之內,**不能說有顯著幫助**;而且詞表裡放了「63亿美元」,turbo 就跟著寫「美元」而原音較可能是「美金」(SenseVoice 與無詞表的 turbo 都寫「美金」)——**詞表會偏誤輸出,只放專有名詞,不要放可能與原音不同的措辭**。

**兩個引擎的錯誤型態不同(互補):**

| | turbo(關閉 no_repeat、有詞表) | SenseVoice-Small |
|---|---|---|
| 專有名詞 | 「幣安」大多正確(受詞表影響),另有「弊安」「BN」各一 | **「幣安」錯 6 次**(毕安、必安、BM、B案、毕M);「web3」錯成「外3」、「信徒」錯成「幸谱」 |
| 常用詞 | 「攻擊」**系統性錯成「公鸡」**(4 次)、「前戏」→「前系」、「提现」→「提线」、「陌生程序」→「莫生程序」、「单纯」→「单狠」 | 這些全對;另錯:但是→当是、玩命→玩没 |
| 結尾與雜訊 | 結尾口頭禪被聽成「点赞观众 上次见 三零」 | 結尾「一键三连」→「一见三连」、「这解家」 |
| 兩者都錯 | `pip install`(turbo「pyinv」、SenseVoice「pi in」)、「嚷嚷」(turbo「招招」、SenseVoice「12」) | |
| 格式 | 無標點、斷句短 | 自帶標點與「啊」等語助詞,輸出會夾 emoji 標記(😊😡,需濾掉) |

**結論(此單支影片的證據,非定論):**
1. **先修 turbo 的參數**:關掉 `no_repeat_ngram_size` 是最大的單一改善(8% → 4%),已落實到腳本。
2. 修正後 **turbo 與 SenseVoice-Small 的中文準確度在不確定度內相當**,但 **SenseVoice 約快 5 倍**(39 秒對 195 秒)、自帶標點。早先 70 秒短片的小樣本測試曾顯示 turbo 較準,但那次 turbo 還帶著 `no_repeat_ngram_size=3`;本次全片則是兩者打平。
3. **互補而非取代**:SenseVoice 在常用詞(攻擊、提現、陌生)穩,在專有名詞(幣安、web3)弱;turbo 反之。若要更高準確度,理論上可用 SenseVoice 出初稿、對專有名詞用 turbo 或畫面校正,或做兩個輸出的逐段融合(ROVER 類),但**本次沒測融合**。
4. 使用者決定腳本固定用 turbo(2026-11-08);**SenseVoice 保留為快速初稿的備選實驗**,未納入腳本。專有名詞與同音字仍須用影片畫面與一手來源校正。

**限制:** 單支影片、單次量測、單一講者、普通話口播;參考答案為人工裁定且以 turbo 為底(見上);沒有英文與多人對話的樣本;CPU 計時受背景負載影響(基準期間同時有其他工作)。完整輸出檔與評分腳本在本機暫存,不進版控(內容為第三方影片逐字稿)。

## 增補二:2026-11-08 十支影片基準(官方字幕為參考):SenseVoice 沒有比較好,詞表不該預設帶

**設計:** 從排程頻道挑 10 支**有人工(官方)中文字幕**的影片:Why QQ 3、小Lin说 3、Nick 美股咖啡館 2、Gary Chen 2;每支取字幕邊界對齊的約 260 秒(第 90 秒之後),共 2,596 秒音訊、約 1.6 萬參考字。參考 = 官方字幕全文(繁體轉簡體、去標點與語助詞「啊儿哎嗯呃呀」、去 `[音樂]` 類標記)。比較:faster-whisper `large-v3-turbo`(`whisper_transcribe.py`,已關閉 `no_repeat_ngram_size`)**不帶詞表**、**帶詞表**(標題加說明欄前 160 字,模擬實務)、SenseVoice-Small(+fsmn-vad、`language=zh`、`use_itn`)。

⚠️ **參考的限制:** 官方字幕不一定逐字(編輯過、英文夾雜的寫法與口說不同),CER 絕對值偏高,尤其中英夾雜的 Nick(英文片段官方寫英文原文,模型寫成中文);**同一支影片內不同引擎共用同一份參考**,所以引擎之間的比較仍有意義,但數值不要當作真實錯誤率。

| 設定 | 整體 CER(micro) | 純普通話 6 支(小Lin说、Why QQ) | 中英夾雜 4 支(Gary、Nick) | 英文術語召回 | 耗時(2,596 秒音訊) |
|---|---|---|---|---|---|
| **turbo 不帶詞表** | **5.81%** | 4.13% | **7.94%** | 80%(169/211) | 1,262 秒 |
| turbo 帶詞表(標題+說明欄) | 6.87% | 4.73% | 9.60% | 81%(170/211) | 1,252 秒 |
| SenseVoice-Small | 7.28% | **3.84%** | 11.65% | 73%(153/211) | **146 秒(約 17.7 倍即時)** |
| turbo 不帶詞表 + 低信心才補詞表 | 5.81%(門檻 -0.5 以上)/ 6.47%(門檻 -0.4) | — | — | — | — |

**結論:**
1. **SenseVoice 沒有比較好,不換回去。** 純普通話它與 turbo 打平(3.84% 對 4.13%,差距在不確定度內)且快約 8.6 倍;但**中英夾雜時明顯較差**(11.65% 對 7.94%):它在 `language=zh` 下會吞掉或亂寫英文片段(例:Nick 一支 21.4% 對 19.5%、另一支 14.0% 對 8.3%),英文術語召回 73% 對 80%。若只處理純普通話頻道,SenseVoice 是快 8 倍的合理選項,但這個倉庫的來源常夾英文術語,所以固定 turbo。
2. **詞表不該預設帶。** 帶詞表整體反而更差(6.87% 對 5.81%):10 支中 6 支變差、3 支變好、1 支持平,最慘的一支多錯 139 字(Nick 談資產那支,詞表把 social asset 一帶的輸出帶偏)、另一支多錯 40 字;術語召回幾乎沒有提升(81% 對 80%);Gary Chen 的說明欄開頭是「加入我的 Skool…」推廣文字,放進提示只有雜訊。**詞表只應在「讀逐字稿發現不通順」時定點使用**(`whisper_transcribe.py --clip 起-迄 --prompt "正確詞表"` 重轉那一小段並取代)。
3. **「語句不通順才補詞表」無法用信心分數自動偵測:** faster-whisper 每段 `avg_logprob` 的分佈很窄(最低 -0.68,第 1 百分位 -0.49,第 5 百分位 -0.31),門檻 -0.5 以下 1,357 段中只有 2 段被標記、-0.4 才標 19 段(1%),而且 -0.4 的補詞表**讓 CER 變差**(6.47%)。原因是常見錯誤(例如把「攻擊」寫成「公鸡」)模型**很有把握**,信心分數抓不到。因此「不通順」的判斷要靠讀逐字稿(人或 LLM)與影片畫面,不靠 `avg_logprob`。
4. **本次沒測:** 用語言模型(例如對每段算困惑度)偵測不通順、SenseVoice 與 turbo 的逐段融合、英文與日文影片、不同講者口音的細項。樣本是 10 支、4 個頻道、單次量測;CPU 計時受背景負載影響。

## 複現方式

```python
# 1) 用 PyAV 把任意音訊轉 16kHz mono wav(免系統 ffmpeg)
import av, numpy as np, wave
cont = av.open('audio.mp4'); st = cont.streams.audio[0]
rs = av.AudioResampler(format='s16', layout='mono', rate=16000)
frames = [rf.to_ndarray().reshape(-1) for f in cont.decode(st) for rf in rs.resample(f)]
data = np.concatenate(frames).astype(np.int16)
with wave.open('audio.wav','wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(16000); w.writeframes(data.tobytes())

# 2) whisper.cpp 轉錄(pywhispercpp,首次會自動下載 ggml-small)
from pywhispercpp.model import Model
m = Model('small', n_threads=8, language='zh', print_realtime=False, print_progress=False)
text = ' '.join(s.text.strip() for s in m.transcribe('audio.wav'))
```

---

## 來源 / 工具

- whisper.cpp(ggerganov):<https://github.com/ggml-org/whisper.cpp>;Python 綁定 `pywhispercpp` 1.5.0(預編譯 wheel)。
- faster-whisper(SYSTRAN,CTranslate2 後端):<https://github.com/SYSTRAN/faster-whisper>。
- 測試音訊:本機既有的兩支 YouTube 影片音訊(中文科技解說 + 蘇姿丰 MIT 演講英文原音)各前 5 分鐘;benchmark 為單機單次量測,數字會隨機器/負載浮動,但兩引擎相對差距穩定。
- **2026-07 更新來源**:whisper.cpp 內建 Silero VAD(`--vad`,v1.7.6+/v1.8.x/v1.9.1)— <https://github.com/ggml-org/whisper.cpp>、VAD 討論 [issue #3003](https://github.com/ggml-org/whisper.cpp/issues/3003);`pywhispercpp` v1.5.0(無 turnkey VAD)— <https://github.com/absadiki/pywhispercpp>;三方 2026 benchmark(CPU/GPU/Apple Silicon 速度、WER、VAD)— [promptquorum 2026 比較](https://www.promptquorum.com/power-local-llm/local-whisper-stt-comparison-2026);原版 OpenAI Whisper — <https://github.com/openai/whisper>。

## 相關筆記

- [[cohere-transcribe-2-nano-vs-whisper-turbo-evaluation]] — 同主題:Cohere Transcribe 2 Nano 對 large-v3-turbo 的中英夾雜實測
- [[moss-transcribe-diarize-evaluation]] — 同為語音轉錄模型的評估與選型
- [[local-ai-every-hardware-size]] — 本機 CPU 與本地推理的硬體條件
- [[llmfit-local-model-hardware-fit]] — 本機跑模型前的硬體估算
- [[five-open-source-english-learning-tools]] — 本庫實際使用的轉錄流程
- [[voxcpm-report]] — 同主題:VoxCPM:無分詞器、可「用文字描述設計聲音」的開源 TTS
- [[issue-130]] — 同主題:第 130 期:可驗證的架構圖 Skill、即時 3D 地球觀測台、多智能體 A
