# 「猜下一個字」怎麼變成 AI 的智力量尺:OpenAI 的對數困惑度圖、問號那一格與停止線提議(Mia 码上 AI + 原文核實)

> **來源:** YouTube「Mia 码上 AI」〈只会猜下一个字的 AI,凭什么解开百万美元难题?〉(2026-12-09,15 分 02 秒,影片 ID `azm7gzGek5s`)。
> **讀了什麼 / 沒讀什麼:** 該片無字幕,逐字稿以 CPU 版 Whisper(faster-whisper `large-v3-turbo`)轉錄取得,非官方字幕;**沒有看畫面**。
> **核實方式:** 讀了 OpenAI 原文〈Perplexity and Intelligence〉(圖表資料內嵌在網頁裡,可直接讀到三位小數)、Suleyman 與 Altman 的貼文、micjm 部落格、兩篇 arXiv 論文、Hacker News 討論串,以及作者自己的實驗結果頁與 `results.json`。MIT Technology Review 的訪談只透過摘要工具讀到片段。
> **立場:** 說明欄只有頻道會員連結,沒有業配。作者的實驗是自己做的,結果頁公開。

> **2026-12-12 增補第 7 節:** Agent 煉金術士〈OpenAI 執行長:為什麼要限制 AI 多聰明?〉(`m25Ovc0LZuE`),Altman 的「智力上限」與四種煞車方案,讀 a16z 訪談全文與十餘份原文核實。說明欄自揭 a16z 是 OpenAI 投資人。

## TL;DR

1. **那張圖量的是什麼:** 基座模型(只做過預訓練)在 OpenAI 內部程式碼庫的一份固定保留資料上,猜下一個 token 的平均「驚訝值」,學名對數困惑度,也就是訓練時盯的 loss。GPT-3.5 是 0.986,GPT-6.2 Astra 是 0.761,未發布的內部模型 0.732;0.68–0.70 那一格標的是問號。
2. **影片的核心觀察站得住,但有一個前提:** 0.69 ≈ ln 2,換算回來是「每個 token 在兩個選項之間猶豫」,即每 token 一個位元。OpenAI 原文完全沒提這件事(已核實)。**前提是圖上的單位是自然對數,而原文從頭到尾沒寫對數的底**;這是合理推定,不是原文寫明的。
3. **三處要修正:**
   - **問號那一格不是 OpenAI 提議的停止線。** 原文沒有給任何數字門檻;問號只是 Pachocki 預期會冒出新能力、但不知道是什麼的區間。
   - 影片說「Anthropic 和 Google 都還沒出聲」。Anthropic 首席科學官已在 12 月初發文回應,見 [[ai-morning-news-weekly-2026-12-01-to-12-08-juya]]。
   - Suleyman 說的「特例」是指**微軟拿得到 OpenAI 的評測資料**,不是指兩家切字方法相同。
4. **作者自己的實驗數字與她公開的結果檔一致**:模型越大驚訝值越低;背過的詩會假裝很聰明;隨機數字的地板是 ln 10 ≈ 2.30。
5. **這把尺的最大弱點,OpenAI 與 Anthropic 都承認:** 它只量預訓練的底子。讓模型先打草稿、或做大規模強化學習,能力會漲,這個數幾乎不動。

## 1. 先把三個名詞講清楚

```mermaid
flowchart LR
    A["模型給正確答案的機率 p"] --> B["驚訝值 = 負的 ln p"]
    B --> C["對一大段沒看過的文字<br/>逐 token 取平均"]
    C --> D["對數困惑度<br/>也就是 loss"]
    D --> E["取 e 的次方"]
    E --> F["困惑度<br/>等效於在幾個選項間猶豫"]
    D --> G["除以 ln 2"]
    G --> H["每 token 幾個位元拿不準"]
```

| 模型對正確答案的把握 | 驚訝值(−ln p) | 相當於幾選一 |
|---|---|---|
| 100% | 0 | 1 |
| 50% | 0.693 | 2 |
| 10% | 2.303 | 10 |
| 1% | 4.605 | 100 |

- 作者的例子:「床前明月光,疑是地上」後面接「霜」,9B 模型給 99.5%,幾乎不驚訝([1:39](https://www.youtube.com/watch?v=azm7gzGek5s&t=89s));「今天晚上我想吃」後面接「火鍋」排第一,但只有 4.8%([1:53](https://www.youtube.com/watch?v=azm7gzGek5s&t=103s))。
- 驚訝值與困惑度是同一件事的兩種寫法([2:50](https://www.youtube.com/watch?v=azm7gzGek5s&t=160s));OpenAI 圖上畫的是平均驚訝值,不是選項數([3:10](https://www.youtube.com/watch?v=azm7gzGek5s&t=180s))。原文註腳 2:「we generally track the log of perplexity, also called cross-entropy loss」。

## 2. OpenAI 那張圖(原文資料)

原文:2026-11-22,Jakub Pachocki(OpenAI 首席科學家)。圖名「Base model log-perplexity」,副標「Internal OpenAI codebase」。註腳 3:自 GPT-3.5 以來主要用的保留資料集來自內部程式碼庫,圖上是固定快照的數字。

下表的值讀自網頁內嵌的圖表資料;「幾選一」與「位元」兩欄是**我以自然對數為前提算的**(e 的次方、除以 ln 2):

| 模型 | 時間 | 對數困惑度 | 約幾選一 | 每 token 位元 | 圖上的里程碑標籤 |
|---|---|---|---|---|---|
| GPT-3.5 | 2022-03 | 0.986 | 2.68 | 1.42 | 流暢對話 |
| GPT-4 | 2023-03 | 0.913 | 2.49 | 1.32 | 先想再答有幫助 |
| GPT-4 Turbo | 2023-11 | 0.909 | 2.48 | 1.31 |  |
| GPT-4o / o1 | 2024-05 | 0.904 | 2.47 | 1.30 |  |
| GPT-4.5 | 2025-02 | 0.876 | 2.40 | 1.26 |  |
| GPT-4.1 / o3 | 2025-04 | 0.902 | 2.46 | 1.30 |  |
| GPT-5 / 5.1 | 2025-08 | 0.893 | 2.44 | 1.29 |  |
| GPT-5.2 | 2025-12 | 0.888 | 2.43 | 1.28 |  |
| GPT-5.3-Codex / 5.4 | 2026-02 | 0.871 | 2.39 | 1.26 | 好用的寫程式者 |
| GPT-5.5 | 2026-04 | 0.848 | 2.33 | 1.22 |  |
| GPT-5.6 Sol | 2026-07 | 0.828 | 2.29 | 1.19 | 資安專家 |
| GPT-6 Astra | 2026-09 | 0.783 | 2.19 | 1.13 |  |
| GPT-6.2 Astra | 2026-11 | 0.761 | 2.14 | 1.10 | 解開一道千禧年大獎難題 |
| 內部模型 | 2026-11 | 0.732 | 2.08 | 1.06 |  |
| 問號區間 | 未來 | 0.68–0.70 | 1.97–2.01 | 0.98–1.01 | ? |

對照影片:

| 影片說法 | 時間點 | 核實 | 判定 |
|---|---|---|---|
| 0.99 流暢聊天、0.87 好用的程式員、0.83 資安專家、0.76 千禧年難題、內部模型 0.73 | [0:00](https://www.youtube.com/watch?v=azm7gzGek5s&t=0s)、[0:33](https://www.youtube.com/watch?v=azm7gzGek5s&t=23s) | 與圖表資料吻合 | ✅ |
| GPT-3.5 約 2.7 個選項、GPT-4 2.5、GPT-6.2 Astra 2.14、內部模型 2.08 | [8:40](https://www.youtube.com/watch?v=azm7gzGek5s&t=510s) | 與我的換算一致 | ✅(自然對數前提) |
| 問號那一格換回來是 2 | [9:07](https://www.youtube.com/watch?v=azm7gzGek5s&t=537s) | 0.693 = ln 2 | ✅(同上前提) |
| 原文一個字都沒提這件事 | [9:33](https://www.youtube.com/watch?v=azm7gzGek5s&t=563s) | 原文沒有 ln 2、0.69、bit、兩個選項等字樣 | ✅ |
| 2023 到 2025 年底在 0.88–0.91 打轉 | [9:48](https://www.youtube.com/watch?v=azm7gzGek5s&t=578s) | 實際範圍約 0.876–0.913(GPT-4.5 曾到 0.876,下一個模型又回到 0.902) | ✅ 大致 |
| 之後不到一年從 0.89 掉到 0.76 | [9:48](https://www.youtube.com/watch?v=azm7gzGek5s&t=578s) | 0.888(2025-12)到 0.761(2026-11),11 個月 | ✅ |
| 主要靠長期研究與算力,AI 自己幫的忙還不多,但最新模型已有 AI 出的設計 | [10:04](https://www.youtube.com/watch?v=azm7gzGek5s&t=594s) | 註腳 5:「mostly to the outcomes of long term research and compute investments, and only in a smaller part to automation」;最新模型「meaningful design contributions coming from AI」 | ✅ |
| 數學難題的答案一個接一個冒在同一個 Slack 討論串 | [10:14](https://www.youtube.com/watch?v=azm7gzGek5s&t=604s) | 「coming out of the model one after another in a single Slack thread felt deeply surreal」 | ✅ |
| 事先看不出哪種能力在哪個數上出現 | [8:24](https://www.youtube.com/watch?v=azm7gzGek5s&t=494s) | 「it was not at all clear a priori…」 | ✅ |
| 同樣的雪崩可能出現在預訓練研究上,最快 2027 | [10:38](https://www.youtube.com/watch?v=azm7gzGek5s&t=628s) | 「as soon as 2027 we could conceivably see a similar avalanche of fundamental pretraining advancements」 | ✅ |
| 他對 MIT 科技評論說「AI 造更強的 AI 可能幾個月內就來」 | [0:51](https://www.youtube.com/watch?v=azm7gzGek5s&t=41s) | 讀到的片段是「over the next months we will see breakthroughs, especially on pretraining」;同篇他也說模型「still not doing top-level ideation or driving an actual research program」 | ⚠️ 說得比原話強 |
| 提議各家按困惑度和別的指標定一條都不越過的線,等到監控能力過關 | [10:46](https://www.youtube.com/watch?v=azm7gzGek5s&t=636s) | 「common limits, based on perplexity and other measurements, that developers are committed to not crossing until our ability to understand and monitor AI behavior achieves a certain concrete milestone (such as the development of a successor to CoT monitors)」 | ✅ |
| 「OpenAI 想在那裡(問號那格)先畫一條線」 | [14:20](https://www.youtube.com/watch?v=azm7gzGek5s&t=850s) | **原文沒有提出任何數字門檻**;「思維鏈監控的後繼者」也只是舉例 | ⚠️ 需修正 |
| Altman:這是 OpenAI 最近發的最重要的東西 | [11:49](https://www.youtube.com/watch?v=azm7gzGek5s&t=699s) | 「This is the most important thing OpenAI has published in awhile.」 | ✅ |

## 3. 作者的實驗(與她公開的結果檔對過)

設定:Qwen3.5 Base 四個尺寸,用 transformers 以 bf16 跑(沒有量化),RTX 5070 Ti 16 GB,9B 部分放到主記憶體;自然對數;沒有 BOS,N 個 token 得 N−1 個分數。

| 考卷 | 0.8B | 2B | 4B | 9B | 說明 | 時間點 |
|---|---|---|---|---|---|---|
| Pachocki 的文章(模型訓練時還不存在) | 3.15 | 2.93 | 2.75 | 2.67 | 1,636 個 token;越大越不驚訝 | [4:21](https://www.youtube.com/watch?v=azm7gzGek5s&t=251s) |
| 三首唐詩(背過的) | 0.52 | 0.43 | 0.31 | 0.36 | 只有 56 個 token;影片只唸了 9B 的 0.36,**其實 4B 更低** | [4:41](https://www.youtube.com/watch?v=azm7gzGek5s&t=271s) |
| 400 個隨機數字 | 2.34 | 2.33 | 2.34 | 2.34 | 地板是 ln 10 ≈ 2.30,模型大小沒差 | [4:53](https://www.youtube.com/watch?v=azm7gzGek5s&t=283s) |
| 一段 11/27 才寫的程式碼 | 1.35 | 1.22 | 1.06 | 1.00 | 程式碼比文章好猜得多 | [5:31](https://www.youtube.com/watch?v=azm7gzGek5s&t=321s) |

三個教訓,每個都對應 OpenAI 原文自己列的限制:

- **考卷必須沒看過**,否則是在考背書。
- **有地板**:純隨機的部分誰也猜不到。原文:「we do not know what the inherent entropy of the data is.」程式設計師隨手取的變數名就是這種東西([5:13](https://www.youtube.com/watch?v=azm7gzGek5s&t=303s))。
- **不同考卷不能比**:同一個 9B,文章 2.67、程式碼 1.00。作者明說她的數不能跟 OpenAI 的圖放在一起。

**偵探小案子**([6:10](https://www.youtube.com/watch?v=azm7gzGek5s&t=360s)):11 個自編案子,每個把三個角色的身分輪換三次,共 33 次,看模型把多少機率壓在正確的名字上。隨機是 33%。

| 模型 | 壓在正確答案的平均機率 | 33 次中壓對 |
|---|---|---|
| 0.8B | 31% | 9 |
| 2B | 35% | 12 |
| 4B | 49% | 19 |
| 9B | 59% | 21 |

- 2B 在「狗沒叫」那題看似答對(55% 壓阿珍),換了身分還是壓阿珍 75%:它只是偏好那個名字([6:50](https://www.youtube.com/watch?v=azm7gzGek5s&t=400s))。
- 9B 把 67% 壓在第一次來送外賣的人身上:拿刻板印象當推理([7:05](https://www.youtube.com/watch?v=azm7gzGek5s&t=415s))。結果檔顯示「狗」與「說謊者」兩題在所有尺寸都是 0/3。
- 作者的論點([7:34](https://www.youtube.com/watch?v=azm7gzGek5s&t=444s)):要在「偷車的人最可能是」後面那個字上少驚訝一點,偏好名字不行、偏見也不行,只能真的把案子推出來。**猜字猜得準和會推理,在這種題上是同一件事。**

> 我的保留:11 題、33 次是很小的樣本,而且是作者自編的題,只能當示意,不是基準。它說明的是機制,不是哪個模型多強。

背景研究([3:21](https://www.youtube.com/watch?v=azm7gzGek5s&t=191s)):Shlegeris 等人 2022 年的論文讓人和模型比賽猜下一個 token,人的最高單選正確率平均 29%,GPT-3 是 56%,連 GPT-Neo-125M 都高於所有受試者。作者群自己提醒:人的困惑度偏高,部分是因為人不擅長給出校準的機率。

## 4. 這把尺的毛病

| 毛病 | 影片 | 核實與補充 | 判定 |
|---|---|---|---|
| 只量底子:先打草稿再答,困惑度不變,能力卻大漲 | [12:20](https://www.youtube.com/watch?v=azm7gzGek5s&t=730s) | 原文:「chain-of-thought reasoning does not reduce perplexity achieved by the model」。圖上 o3 的基座 0.902,比兩個月前的 GPT-4.5(0.876)還差,但 o3 做題強得多 | ✅ |
| 考卷是程式碼:訓練資料裡程式碼占比越高,程式碼上的分數越好看 | [12:53](https://www.youtube.com/watch?v=azm7gzGek5s&t=763s) | micjm 部落格重畫了〈Data Mixing Laws〉論文的結果:1.6 億參數模型,GitHub 占比從 25% 到 75%,程式碼的對數困惑度由 1.213 降到 1.041(數字只在圖的說明文字裡),網頁文字的困惑度大幅上升。⚠️ 那是**同一架構從頭訓練五次**,不是「同一個模型什麼都沒改」;部落格作者沒有自己做實驗,結論也很克制(「重點不是說 OpenAI 的圖什麼都沒量到」) | ✅ 方向;⚠️ 措辭 |
| 各家考卷與切字方法不同 | [13:16](https://www.youtube.com/watch?v=azm7gzGek5s&t=786s) | 原文:「Different developers use different evaluation datasets and train on different data mixtures.」**原文沒提 tokenizer**,那是 Suleyman 補的 | ✅ |
| 微軟跟進:MAI 基座 0.819,與 GPT-5.6 Sol 同檔 | [11:55](https://www.youtube.com/watch?v=azm7gzGek5s&t=705s) | 模型是 **MAI-2 Base**,0.819;「Our model uses the same tokenizer as OpenAI, so the numbers are directly comparable.」他建議以後各家改報每位元組的位元數 | ✅ |
| 他說這是特例 | [12:10](https://www.youtube.com/watch?v=azm7gzGek5s&t=720s) | 「the fact we have access to OpenAI's evaluation dataset is a special case」:特例是**拿得到評測資料** | ⚠️ 需修正 |
| Anthropic 和 Google 都還沒出聲 | [13:20](https://www.youtube.com/watch?v=azm7gzGek5s&t=790s) | Anthropic 的 Jared Kaplan 已發文回應,主張 loss 看不到強化學習的增益、只限預訓練會把實驗室推向強化學習 | ⚠️ 已過時 |
| Hacker News 有人算出小模型比 GPT-6.2 強,結果用錯對數 | [13:32](https://www.youtube.com/watch?v=azm7gzGek5s&t=802s) | 屬實:困惑度 5.7,用 log10 得 0.756;自然對數是 1.74,比 GPT-3.5 還差。另一則回覆指出資料集不同,本來就不能比 | ✅ |

原文還有影片沒列的第四個限制:這個數與可操作的評測脫節(「Detachment from actionable evaluations」)。

## 5. 延伸閱讀與深度補充

**5.1 為什麼「一個位元」是個自然的參考點,但不是物理極限**

- 以位元計,2 選 1 剛好是 1 位元。Shannon 1951 年用人猜字母的實驗估英文的熵約每字母 0.6–1.3 位元(這是我憑既有知識補充的背景,本次沒有重讀該論文)。
- 但 OpenAI 圖上的單位是「每 token」,而一個 token 平均好幾個字元,所以每 token 1 位元遠低於每字元 1 位元。**兩者不能直接對照**。Suleyman 建議改報每位元組位元數,正是為了去掉 tokenizer 的影響。
- 沒人知道那份程式碼資料的固有熵是多少。若地板在 0.6,0.69 還有空間;若地板在 0.68,曲線會自己停下來。原文承認不知道。

**5.2 對數底的問題**

原文沒有寫 nats、bits 或對數的底。以自然對數解讀的依據:深度學習框架的 cross-entropy loss 預設用自然對數,Hacker News 上的更正也這樣假設。若其實是以 2 為底,0.69 位元換回來是約 1.61 個選項,「剛好二選一」的巧合就不存在。**影片最吸引人的那個結論,建立在一個原文沒寫明的假設上。**

**5.3 兩家對同一把尺的分歧**

| | OpenAI(Pachocki,11/22) | Anthropic(Kaplan,12 月初) |
|---|---|---|
| 量什麼 | 基座模型的對數困惑度,加上其他量測 | 多個能力基準合成的指標,加上其他 |
| 自己承認的缺點 | 跨實驗室難比、不對應實際任務、思維鏈的增益看不到、地板未知 | 合成指標比 loss 更吵、會飽和、可被刷分 |
| 對方的批評 | — | loss 幾乎不反映大規模強化學習;只限預訓練,實驗室會改堆強化學習 |

細節見 [[ai-morning-news-weekly-2026-12-01-to-12-08-juya]] 的 1.1 節。圖上那道千禧年難題指 OpenAI 9 月宣布的納維–斯托克斯結果,是否算真正解開仍有爭議,見 [[openai-navier-stokes-agent-swarm-and-attribution]]。

## 6. 應用案例

**案例一:自己量一段文字的平均驚訝值**

用任何 Hugging Face 上的因果語言模型都可以。下面是最小可用的寫法(與作者的設定同:不加特殊 token、自然對數):

```python
import math
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

name = "Qwen/Qwen3.5-9B-Base"  # 換成你機器裝得下的基座模型
tok = AutoTokenizer.from_pretrained(name)
model = AutoModelForCausalLM.from_pretrained(name, torch_dtype="auto", device_map="auto")

text = open("held_out.txt", encoding="utf-8").read()
ids = tok(text, return_tensors="pt", add_special_tokens=False).input_ids.to(model.device)

with torch.no_grad():
    loss = model(ids, labels=ids).loss.item()  # 平均交叉熵,自然對數,N-1 個位置

print(f"對數困惑度 {loss:.3f} nats/token")
print(f"困惑度 {math.exp(loss):.2f}(等效幾選一)")
print(f"{loss / math.log(2):.3f} bits/token")
```

長文字超過模型視窗時要分段或用滑動視窗;分段的切法會影響數字。

**案例二:看到別人報 loss 或困惑度時的五個檢查**

1. 對數的底是什麼(自然對數、2、10)。Hacker News 那位就錯在這裡。
2. 是對數困惑度還是困惑度本身(差一個指數)。
3. 單位是每 token、每字元還是每位元組;tokenizer 是否相同。
4. 考卷是什麼領域、模型訓練時有沒有看過。
5. 是基座模型還是做過後訓練的模型。

**案例三:替內部模型選型時怎麼用這個概念**

想比較兩個開源基座模型誰更懂你公司的程式碼:拿一批**模型發布日之後才寫的**內部程式碼當考卷,兩個模型若 tokenizer 不同,就換算成每位元組位元數(總 nats ÷ ln 2 ÷ 總位元組數)再比。這比公開榜單更貼近你的資料,但只反映「底子」,不代表 agent 任務表現。

## 7. 後續:Altman 主張「智力上限」,四種煞車方案怎麼比(Agent 煉金術士 12/11 + 原文核實)

> **來源:** YouTube「Agent 煉金術士」〈OpenAI 執行長:為什麼要限制 AI 多聰明?〉(2026-12-11,10 分 1 秒,影片 ID `m25Ovc0LZuE`,**官方 zh-Hant 字幕**,帶時間)。影片整理 a16z 訪談〈OpenAI CEO on Where AI Takes Us Next〉(`oXqDllZfe5g`,Altman、Ben Horowitz、主持人 Erik Torenberg)與 OpenAI 11/30 文章。
> **核實方式:** 派人讀 a16z 訪談英文字幕全文(1,489 段,字幕不標說話者,歸屬依對話輪替推定)、OpenAI 11/30 文章與 12/5 聯合聲明、CISA 三方聲明、NSA 新聞稿(nsa.gov 回 403,讀 web.archive.org 存檔)、Goldwasser 的 Fortune 投書、Amodei〈We Must Pace the Frontier, Part 2〉、Kaplan 回應、Dwarkesh 文章、NIST IR 8547 定稿 PDF、OpenAI 3/31 募資公告。
> **立場:** 說明欄自己揭露「a16z 是 OpenAI 2026 年 3 月那一輪的共同領投方之一」(已核實:與軟銀等共同領投,募資 1,220 億美元)。Goldwasser 是 Duality Technologies 共同創辦人,投書裡提到該公司。

**7.1 影片重點與核實**

| 影片說法 | 判定 | 原文 |
|---|---|---|
| Altman 在訪談說社會需要一個上限,規定模型最多比人聰明多少([0:28](https://www.youtube.com/watch?v=m25Ovc0LZuE&t=18)) | ✅ | 訪談 6:49「we will want a limit for society about how smart models can be relative to people … so that we can still understand what's happening」。他自稱天生加速派,說設上限是「a regretful conclusion for me」 |
| OpenAI 11/30 把主張寫成官方文章,**Altman 署名**([1:00](https://www.youtube.com/watch?v=m25Ovc0LZuE&t=50)) | ⚠️ 不完整 | 署名是「Sam Altman, Greg Brockman, and OpenAI」 |
| 上限可隨時間調整,因為人也會變聰明,例如 AI 解釋得更清楚、生物學新發現、腦機介面 | ⚠️ 出處錯置 | 文章只寫「as human capabilities grow」;解釋、生物學、腦機介面三個例子出自訪談 7:11,不在文章裡 |
| 寧可永遠不做遠比人聰明的 AI,如果代價是失去控制([1:31](https://www.youtube.com/watch?v=m25Ovc0LZuE&t=81)) | ✅ | 「We would rather never build superintelligence than build it in a way that surrenders humanity's control over its own future.」 |
| 「就算 AI 完全照人的意思做事」問題也還在 | ⚠️ 用字 | 原文是 aligned:「Even if we succeed in building perfectly aligned AI, something vastly beyond our understanding may also be beyond our control.」 |
| 機器用機器的時間、人用人的時間,落差很棘手([2:13](https://www.youtube.com/watch?v=m25Ovc0LZuE&t=123)) | ✅ | 訪談 12:18「time compression … the mismatch there feels tricky」 |
| 數學強的模型會在現行加密找到嚴重弱點,但不知道有立即危機([3:23](https://www.youtube.com/watch?v=m25Ovc0LZuE&t=193)) | ✅ | 訪談 1:41、1:49 |
| Horowitz:現行加密沒被證明安全,只是還沒人想出怎麼破;加密是礦坑裡的金絲雀 | ✅ | 訪談 11:32、11:48 |
| 訪談上架前一天(12/5)兩家發了聯合聲明([4:03](https://www.youtube.com/watch?v=m25Ovc0LZuE&t=233)) | ⚠️ 脈絡錯 | 上架日 12/6 正確,但訪談**錄於約 12/3**:主持人說 Dwarkesh 提案是「昨天」發的(該文 12/2),開場問的「OpenAI 剛和另外七家公司呼籲加速換後量子加密」是 **12/2 的多公司聲明**,不是 12/5 的 OpenAI 與 Anthropic 聲明。所以 Altman 訪談時說的加密話題早於 12/5 聲明 |
| 12/5 聲明:測試未發布模型時找到部分現行加密的弱點、沒點名、後量子不受影響、先報政府、自家遷移提前到 2027 上半年 | ✅ | 細節見 [[ai-cryptography-lattice-papers-vs-joint-statement-why-qq]];聲明也引用了 Goldwasser |
| 美國原定 2030 年後逐步停用舊加密、2035 年後禁用([4:38](https://www.youtube.com/watch?v=m25Ovc0LZuE&t=268)) | ✅ 但不完整 | NIST IR 8547 定稿(2026 年 10 月)確有此句。**影片沒講**:聯邦高價值與高衝擊系統的期限更早,金鑰建立 2030-12-31、數位簽章 2031-12-31 前就得換(依據 EO 14412 與 OMB M-26-15) |
| 12/2 NSA 等機關聲明要大家加快換 | ✅ | NSA:「immediately accelerate the transition」,並稱這與量子威脅並列構成「significant threat」;ONCD、NSA、CISA 三方聲明則說「not … an immediate and widespread threat」。兩份都把前沿模型稱為「SI」(超級智慧) |
| perplexity 是「最接近模型 IQ 的指標」;GPT-3.5 約 0.99、GPT-4 約 0.91、現在低於 0.8,低於 0.8 後資安與數學出現新能力,預期 0.68–0.70 還會出現新能力([5:12](https://www.youtube.com/watch?v=m25Ovc0LZuE&t=302)) | ✅ | 數字見第 2 節。「model IQ」一詞出自 11/30 文章,不在 Pachocki 那篇 |
| 分好幾道門檻,第一道要證明看得住模型;門檻還沒有數字 | ✅ | 「the criteria for proceeding beyond the first threshold should focus on monitorability」 |
| Anthropic 回應:強化學習讓模型變強很多,困惑度幾乎不動([6:09](https://www.youtube.com/watch?v=m25Ovc0LZuE&t=359)) | ✅ | Kaplan 12/4 文,見 5.3 節 |
| OpenAI 今年 9 月暫停最強模型的訓練與評估,付出真實競爭代價([6:35](https://www.youtube.com/watch?v=m25Ovc0LZuE&t=385)) | ✅(年份推定) | 原文只寫「in September」,沒寫年份 |
| Anthropic 建議立法訂 60–90 天等待期,自己先試 14 天([6:44](https://www.youtube.com/watch?v=m25Ovc0LZuE&t=394)) | ✅;⚠️ 脈絡 | 出自 Amodei〈We Must Pace the Frontier, Part 2〉,是他的立法提案,**不是對 OpenAI 的回應**;回應是 Kaplan 那篇。原文還寫由「qualified agency」決定是否大幅延長 |
| Dwarkesh 12/2:新模型先公開給大眾用滿 90 天才能拿來做下一代([6:57](https://www.youtube.com/watch?v=m25Ovc0LZuE&t=407)) | ✅ | 「No model can be used to build its successor until it has been publicly deployed to users for at least 90 days.」 |
| Altman 不確定這方法,但同意目標 | ✅ | 訪談 9:18。**影片沒講**:他接著說各家共同限制「比讓大家先用再拿去做自動研究更重要」,等於不支持這個方案 |
| Hassabis 12/4 演講說不要走向沒人審核的 RSI([7:14](https://www.youtube.com/watch?v=m25Ovc0LZuE&t=424)) | ❓ 未能核實 | 找不到這場演講。訪談裡唯一相關的是 Horowitz 轉述他和 Demis 的私下對話(12:57),影片可能把轉述當成演講 |
| Horowitz:你沒辦法自己停,得是你、Anthropic 和全世界所有 AI 公司一起;Altman 相當樂觀能達成協議 | ✅ | 訪談 14:03、15:13 |
| Goldwasser 12/4 Fortune:放慢合法研究擋不住對手,該謹慎的是公開方式([8:04](https://www.youtube.com/watch?v=m25Ovc0LZuE&t=474)) | ✅ | 標題〈In the age of AI and quantum computing, we need more cryptography, not less〉 |
| Altman 不要權力集中在單一模型、公司或個人;誰在什麼時候知道什麼弱點該由政府決定 | ✅ | 訪談 8:07、3:37 |
| 「我們按下全面 RSI 的按鈕而且人都不會出事,這件事我把握沒有很高」([9:10](https://www.youtube.com/watch?v=m25Ovc0LZuE&t=540)) | ✅ | 訪談 10:14「my confidence interval on we pushed the button on full RSI and nothing goes wrong for people is not super high」 |

**7.2 四種煞車方案並排**

| 方案 | 提出者 | 煞的是什麼 | 怎麼量 | 狀態 |
|---|---|---|---|---|
| 智力上限(evolving limits) | OpenAI 11/30 | AI 比人聰明的差距 | 困惑度加其他評測;第一道門檻看可監控性 | 沒有數字;Altman 說正在擬更具體的提案 |
| 等待期 | Amodei | 新前沿模型多久後才能拿來改進下一代 | 時間:立法 60–90 天,合格機構可延長 | Anthropic 自行試 14 天;另把下一代預訓練從 11 月延到 1 月,至少六週,且說明「不是因為任何安全事件」 |
| 先公開 90 天 | Dwarkesh | 內部模型與公開模型的落差 | 時間:公開部署滿 90 天 | 只是提案;Altman 不支持方法 |
| 先徹底測試再用於下一版 | (影片歸給 Hassabis) | 無人審核的 RSI | — | ❓ 出處未能核實 |

四者共同點正如影片所說:在 AI 做出下一代之前,先留給人檢查的時間。差別在「用能力量還是用時間量」:用能力量(困惑度)會被 Kaplan 的批評打到,用時間量則不管模型多強都一樣長。

**7.3 Kaplan 用 OpenAI 自己的數字說明困惑度的盲點(影片只講結論)**

Kaplan 文中:GPT-4o 與 o1 的 loss 都約 0.904,o3 只略低到 0.902;但 Epoch 的能力指數從 GPT-4o 的 127、o1 的 142.5 升到 o3 的 149。他的結論是「以 loss 為準的上限,會先擋住 GPT-4.5,而不是 o3」。他也引 METR 估計:OpenAI 的 loss 自 2026 年初下降速度快了約 4 到 10 倍,能力指數卻沒有同等加速。

**7.4 應用案例:讀「AI 安全政策」新聞時的三步檢查**

1. **分清楚是誰的文件:** 這支影片把 Amodei 的立法提案說成 Anthropic「回應」OpenAI,把訪談裡的例子說成文章內容。看到「某公司回應」時,先找原文署名與日期。
2. **對時間線:** 訪談上架日不等於錄製日。這次訪談錄於 12/3 左右,Altman 談加密時 12/5 聲明還沒發,影片卻排成「聲明後一天」。用文中提到的「昨天」「本週」反推錄製日。
3. **把方案放進同一張表:** 像 7.2 那樣列出「煞的是什麼、怎麼量、誰執行、現在到哪」,就能看出哪些只是提案、哪些已經在做(OpenAI 9 月暫停、Anthropic 延後預訓練與 14 天試行)。

**7.5 字幕與未能核實**

- 官方字幕品質良好,沒有聽錯的專有名詞。
- ❓ Hassabis 12/4 演講未找到。
- ⚠️ a16z 訪談 14:46 Altman 說困惑度上限「we are not talking about that with other labs」,自動字幕可能把 now 聽成 not,未聽原音確認。
- ⚠️ 12/2 多公司聲明的家數:訪談說 OpenAI 加入另外七家(共 8 家),Anthropic 頁面列 9 家(含 Meta)。

## 字幕還原

| Whisper 寫法 | 推定 | 依據 |
|---|---|---|
| Yakub Pahotsky、Pachowski、Pohotsky、Poholsky、Pohosky | Jakub Pachocki | OpenAI 原文署名 |
| 仪式地上霜 | 疑是地上霜 | 詩句 |
| 灯灌雀楼 | 登鸛雀樓 | 詩名 |
| 这条线册的 | 這條線測的 | 上下文 |
| 纯运纪念前 | 推定「純運氣面前」 | 上下文(低把握) |
| MAIR 基座 | MAI-2 Base | Suleyman 貼文 |
| 内部的树 | 內部的數 | 上下文 |
| 限速止查发动机排量 | 限速只查發動機排量 | 上下文 |
| 代码越位越多 | 程式碼越餵越多 | 上下文 |
| 本是照样往上涨 | 本事照樣往上漲 | 上下文 |

## 相關筆記

- [[ai-morning-news-weekly-2026-12-01-to-12-08-juya]] — 同一場爭論的三篇原文對照(Anthropic 延後預訓練、OpenAI 動態上限、Kaplan 回應)
- [[openai-navier-stokes-agent-swarm-and-attribution]] — 圖上「千禧年難題」那一格指的事件與爭議
- [[rsi-recursive-self-improvement-anthropic]] — AI 參與訓練下一代 AI 的脈絡
- [[llm-quantization-q4-q8-gguf-qat-explained-mia]] — 同頻道:量化會讓困惑度變差多少
- [[openai-integer-multiplication-below-n-log-n-karatsuba-fft-mia]] — 同頻道:OpenAI 數學結果的另一篇深度整理
- [[riemann-hypothesis-alpoge-claude-lean-proof-agent-alchemist-why-qq]] — AI 數學突破主線
- [[ai-cryptography-lattice-papers-vs-joint-statement-why-qq]] — 第 7 節加密例子的 12/5 聯合聲明與格密碼論文細節
- [[neuralink-first-patient-thread-retraction-prima-device-lifetime-rayz]]:腦機介面實況與植入物壽命

## 來源

- Mia 码上 AI 影片:https://www.youtube.com/watch?v=azm7gzGek5s (無字幕;逐字稿以 CPU 版 faster-whisper 轉錄,非官方字幕;未看畫面)
- OpenAI〈Perplexity and Intelligence〉(Jakub Pachocki,2026-11-22):https://openai.com/index/perplexity-and-intelligence/
- MIT Technology Review 訪談(2026-12-07,只讀到片段):https://www.technologyreview.com/2026/12/07/1151253/openais-chief-scientist-we-must-establish-a-stopping-point/
- Mustafa Suleyman 貼文:https://x.com/mustafasuleyman/status/2124663594449318173
- Sam Altman 貼文:https://x.com/sama/status/2124551594691932405
- micjm〈Lowering perplexity without scaling〉:https://micjm.com/blog/lowering-perplexity-without-scaling/
- 〈Data Mixing Laws〉:https://arxiv.org/abs/2403.16952
- 〈Language models are better than humans at next-token prediction〉:https://arxiv.org/abs/2212.11281
- Hacker News 討論:https://news.ycombinator.com/item?id=50601525
- 作者的實驗結果頁:https://miaainow.com/openai-perplexity/ ;猜字遊戲:https://miaainow.com/lab/guess-next-token/
- 未讀:Shannon 1951 年原論文(5.1 的背景數字出自既有知識)
- 第 7 節:Agent 煉金術士〈OpenAI 執行長:為什麼要限制 AI 多聰明?〉:https://www.youtube.com/watch?v=m25Ovc0LZuE (官方 zh-Hant 字幕)
- a16z〈OpenAI CEO on Where AI Takes Us Next〉:https://www.youtube.com/watch?v=oXqDllZfe5g
- OpenAI〈People must remain in control of the future〉(2026-11-30):https://openai.com/index/people-must-remain-in-control-of-the-future/
- OpenAI 與 Anthropic 加密聯合聲明(2026-12-05):https://openai.com/index/joint-statement-recent-advances-cryptography/
- 多公司後量子遷移聲明(2026-12-02,Anthropic 版):https://www.anthropic.com/news/joint-statement-post-quantum-cryptography
- CISA、NSA、ONCD 三方聲明:https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities
- NSA 新聞稿(nsa.gov 回 403,讀存檔):https://web.archive.org/web/2026/https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/
- Goldwasser,Fortune(2026-12-04):https://fortune.com/2026/12/04/ai-quantum-computing-cryptography-goldwasser-anthropic-lattice/
- Dario Amodei〈We Must Pace the Frontier, Part 2〉:https://darioamodei.com/post/we-must-pace-the-frontier-part-2
- Jared Kaplan〈Measuring capabilities〉(2026-12-04):https://www.anthropic.com/research/measuring-capabilities-pacing-frontier
- Dwarkesh〈No internal-external gap〉(2026-12-02):https://www.dwarkesh.com/no-internal-external-gap
- NIST IR 8547 定稿:https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf
- OpenAI 募資公告(2026-03-31):https://openai.com/index/accelerating-the-next-phase-ai/
