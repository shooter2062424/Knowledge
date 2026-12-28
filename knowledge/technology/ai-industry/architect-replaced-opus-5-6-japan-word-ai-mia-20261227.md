# 建築師用 Opus 5.6 把自己換掉了、日本新詞「ギュられる」與 AirDrop 漏洞(Mia 码上 AI 日報 2026-12-27)

**主題分類:** AI 產業日報,模型成本與能力、資安、消費者 AI 功能
**影片:** [建築師用 Opus 5.6 把自己換掉了｜日本年度新詞 被 AI 比下去｜iPhone AirDrop 漏洞｜上 AI 日報](https://www.youtube.com/watch?v=lbvwfvTAbsc)
**核實方式:** 影片說了六件事,其中只有「Opus 5.6 / Haiku 5.5 型號存在」「ギュられる 是三省堂大賞」「Suno 每首歌可開關混音」「Apple 的 AirDrop 接收選項名稱」四項讀到一手來源;其餘多數以未能核實標示,見附錄。

> **來源**
> - 影片:<https://www.youtube.com/watch?v=lbvwfvTAbsc>
> - 頻道:Mia 码上 AI(《马上AI日报》)
> - 上傳日期:2026-12-27;片長 10 分 34 秒(634 秒)
> - 逐字稿:**無官方字幕**,逐字稿以 faster-whisper large-v3-turbo 轉錄(非官方字幕,可能有聽寫誤差;同音錯字已對照畫面與一手來源處理,無法確認者標「未能確認」)。
> - 畫面截圖:**本篇未能嵌入**。yt-dlp 下載影片串流回 HTTP 403,`transcript_tools.py frames` 無法取得畫面,依規則不繞過。

## 重點整理

- **成本數字**:影片說一位建築師用 Claude Opus 5.6 完成一單 2–3 萬歐元的歷史建物測繪,API 成本「不到 300 歐元」。這約是收費的 1.5%。影片說的是 Reddit 上的一則說法,未核實原帖。
- **模型名稱正確**:Anthropic 官方模型表列出 Claude Opus 5.6(API ID `claude-opus-5-6`,輸入 4 美元 / 輸出 20 美元每百萬 token)與 Claude Haiku 5.5(`claude-haiku-5-5`)。影片字幕寫成「Cloud」,是 Whisper 聽錯。
- **日本年度新詞是「ギュられる」**:三省堂「今年の新語2026」大賞。詞源是 singularity(シンギュラリティ)的「ギュ」加上被動的「られる」,意思是被 AI 比下去、被 AI 取代。影片中文寫成「起点」「我被起点了」是 Mia 的譯法,不是原文。
- **Suno Spin 與混音**:Suno 說明頁確認,每首歌可在「Visibility and Permissions」開關混音;2025-05-21 以後的新歌預設開啟、但仍是「僅連結」。影片說「Spin 可以把別人的歌改成另一首,除非拿掉否則要退出」,其中 Spin 與此開關的關係,官方 Spin 發布說明未提及,未能核實。
- **AirDrop 漏洞**:影片引用安全公司 Calif 的 zero-click 展示,其餘細節(CVE 編號、iOS 27.3.1 修補範圍)只見二手報導,Calif 一手文章未能取得。
- **OpenAI 數學聲稱**:影片說 OpenAI 證明了 Birch and Swinnerton-Dyer(BSD)猜想的一部分並寫完後半題。二手報導提到約 896 頁論文與 Lean 檢查,但一手來源未能取得,全部未能核實。
- **16 個月與 11 個月**:Epoch AI 在 2026-12-22 發佈的一篇 data insight 標題為「Frontier AI performance arrives in laptop-sized open models approximately 11 months later」(在 Epoch 索引頁讀到標題),但內文連結 404,無法核實 11.2 個月、信賴區間、16 個月趨勢與 48GB 條件。

## 影片架構

| 時間標籤 | 段落 | 重點 |
|---|---|---|
| 0:00–1:20 | 建築師案例 | Reddit 帖「我把自己換掉了」,測繪成本 300 歐元 vs 收費 2 萬歐元 |
| 1:21–2:20 | 日本新詞 | 「ギュられる」大賞,詞源來自 singularity,投稿與票數的細節未核實 |
| 2:20–3:20 | 2+2 與隨機數 | 有人讓 Haiku 5.5 答 100 萬次 2+2 全部答 4;隨機選 1–100 的分布 |
| 3:20–5:20 | 數學與香水對話 | OpenAI 的 BSD 聲稱;ChatGPT 語音聊香水後「嘆氣」的 Reddit 事件 |
| 5:20–6:00 | 機車遊戲 | Opus 5.6 製作的瀏覽器遊戲,用開放地圖路線 |
| 6:00–7:00 | Suno Spin | 用戶抗議 Spin 可把歌改成另一首,官方預設混音開啟 |
| 7:00–8:00 | 深偽視訊 | FBI 查扣的視訊會議詐騙影片、北韓駭客案 |
| 8:00–9:00 | AirDrop 漏洞 | Calif 展示 zero-click,iOS 27.3.1 修補,建議關閉接收 |
| 9:00–10:34 | 模型差距 | Epoch 追蹤開源模型落後前沿的月數,結尾回到建築師 |

## 畫面

![影片段落目錄:輪到你了(7:00 附近,高亮第 08 段)](assets/architect-replaced-opus-5-6-japan-word-ai-mia-20261227/section-menu.jpg)

*7:00 附近的段落目錄,高亮第 08 段。*

![第 02 段:日本年度新詞被 AI 奇點了(1:30 附近)](assets/architect-replaced-opus-5-6-japan-word-ai-mia-20261227/section-japan-word.jpg)

*1:30 附近,第 02 段開場畫面。*

## 延伸：影片提到但沒細講的概念

### 1. Epoch 的「前沿落後」指標(開源模型追上前沿要多久)

影片說「平均過 11 個月,就會有一個跟最強模型一樣厲害、能裝進筆記本的模型」,又說差距從過去的約 16 個月持續拉大。這裡的關鍵是 Epoch 怎麼定義「落後」。

- **一手來源(已讀):** Epoch AI 的 [Consumer GPU model gap](https://epoch.ai/data-insights/consumer-gpu-model-gap) 頁面(2025-08-15 發表,CSV 2025-11-18 更新)。方法是對前沿模型與開源模型在各基準上的分數,各自以發布日期做迴歸趨勢,再取兩條趨勢線的平均距離作為落後時間。
- 同頁數字:單張消費級 GPU 可跑的開源模型,平均落後 **6–12 個月**;依指標分別為 GPQA-Diamond 7.4、MMLU-Pro 7.3、LM Arena Elo 12.4、Artificial Analysis Intelligence Index 6.3 個月。這是 2025 年的舊資料,與影片的 2026 年數字不同。
- 影片數字(11 個月、16 個月、48GB MacBook Pro):來自 2026-12-22 的 Epoch 文章。**內文未能取得**,故未能核實。Epoch 索引頁可看到標題 `approximately 11 months later`。
- **可自己查的方法:** 到 [Epoch 數據頁](https://epoch.ai/data-insights) 找到該篇,直接讀 CSV 與方法說明,不要只看二手摘要。
- **應用案例:** 假設你要決定 2027 年要不要買大記憶體筆電跑本地模型,先問「我要的能力在前沿落後幾個月」。若落後 6 個月,現在買的機器可能還要一年才跑得動,預算就要用這個數字倒推。

### 2. ギュられる(日本三省堂「今年の新語 2026」)

影片說「日本人造的新詞 ... 還選成年度新詞」,並以「我被起點了」作例句。

- **一手來源(已讀):** [nippon.com 報導](https://www.nippon.com/ja/articles/-/58243)(新聞媒體,引述三省堂選考結果)。大賞是「ギュられる」;語釈:全人類的知能超過 AI 的「シンギュラリティ」的「ギュ」,加上被害的受身「られる」。
- 三省堂的選考標準是「辞書に収録するにふさわしい後世まで残る言葉」,不以流行度為準。
- 影片的「2500 多份投稿、只有 14 份投他」與「老編輯寫的例句」,未能核實。三省堂官網沒能讀取。
- **應用案例:** 讀日文新聞時,遇到「〇〇られる」型的造語,可以先拆成「字根 + 受身」,再查詞源。「ギュられる」就是用這種方式組成的。

### 3. Suno 的混音權限與 Spin

影片說官方寫著「新作的歌默認都允許別人混音,每首都可以自己關掉」。

- **一手來源(已讀):** [Suno 幫助中心:Remix 開關](https://help.suno.com/en/articles/5675265)。確認可在每首歌的 More Actions → Visibility and Permissions 開關 Remix;2025-05-21 以前的歌預設關閉;新歌預設開啟,但仍是 link-only。Remix 包含 Cover、Extend、Reuse Prompt、Adjust Speed 四項。
- **Spin 發布說明(已讀):** [suno.com/release-notes/spin](https://suno.com/release-notes/spin)(2026-12-17)。說明 Spin 用滑桿調整曲風、樂器、人聲、歌詞、語言、氛圍、速度。**沒有提到混音權限或退出機制**。
- 影片說的「用戶說要退出、除非拿掉這個功能」,未能核實。
- **應用案例:** 如果你是創作者,想避免自己的歌被拿去 Spin 改寫,先到歌曲的 Visibility and Permissions 把 Remix 關掉。因為官方文件沒有寫 Spin 是否受同一開關控制,關閉後仍建議實測一次。

### 4. AirDrop 的「只限聯絡人」與「關閉接收」

影片建議把 AirDrop 改成「關閉接收」。Calif 的 zero-click 展示是用「只限聯絡人」的 iPhone 做示範。

- **一手來源(已讀):** [Apple AirDrop 使用說明](https://support.apple.com/en-us/119857)。頁面只確認「Everyone for 10 Minutes」會在 10 分鐘後恢復;「Contacts Only」與「Receiving Off」只以回退選項出現,沒有解釋它們各自的運作範圍。**這一頁沒有說明只限聯絡人是否足以擋住 zero-click**。
- Calif 的一手文章(blog.calif.io、calif.io)沒有找到相關文章;CVE-2026-114015、iOS 27.3.1 修補內容皆只見二手報導,**未能核實**。
- **應用案例:** 家裡有人用 iPhone,先確認系統版本。若無法立即更新,就把 AirDrop 設為關閉接收,用完再打開,這是影片與二手報導都建議的權宜做法。

## 應用案例

1. **報價與成本**:建築師案例中,API 成本約是收費的 1.5%。若你接的是量測、繪圖之類的重複性工作,可以把「模型成本 + 人工覆核時間」換算成單位報價,而不是只看模型價格。
2. **選模型**:要做高量、低延遲的分類或抽取,用 Haiku 5.5(官方定位為 high-volume、latency-sensitive 任務);要做長程代理工作,官方建議先看 Opus 5.6。
3. **本地跑模型**:先查 Epoch 的落後指標,再決定是否要為本地 AI 買硬體(見上面第 1 點)。

## 附錄：查證紀錄

判定標準:**已核實** = 一手來源內文可對應;**需修正** = 一手來源與影片不符;**未能核實** = 找不到一手內文或只見二手報導。

| 影片說法 | 判定 | 依據 |
|---|---|---|
| 建築師用 Opus 5.6 做完 2–3 萬歐元的案子,成本不到 300 歐元 | 未能核實 | Reddit 原帖未抓取;只有影片轉述 |
| Claude Opus 5.6 是存在的模型 | 已核實 | [Anthropic 模型總覽](https://platform.claude.com/docs/en/models/overview):`claude-opus-5-6`,$4 / $20 每百萬 token |
| Claude Haiku 5.5 是存在的模型,用於高量低延遲任務 | 已核實 | 同上,`claude-haiku-5-5`,官方定位 classification / extraction / routing |
| 「Cloud Opus 5.6」 | 需修正 | 逐字稿聽錯;正確名稱為 Claude,見上表 |
| 日本今年年度新詞是「起点」 | 需修正 | [nippon.com](https://www.nippon.com/ja/articles/-/58243):大賞為「ギュられる」;「起点」是中文譯法 |
| 「ギュられる」由 singularity 的「ギュ」加被動「られる」組成 | 已核實 | 同上,語釈原文 |
| 2500 多份投稿、只有 14 份投他、老編輯例句 | 未能核實 | 三省堂官網未能讀取;只有 nippon.com 轉述 |
| AI 2+2 問 100 萬次全部答 4 | 未能核實 | 無一手資料;未在本篇重做實驗 |
| 1–100 隨機選數,73 出現 52 次、37 出現 29 次 | 未能核實 | 無一手資料;未重做實驗 |
| OpenAI 證明了 BSD 猜想的(一部分)並寫完後半題 | 未能核實 | Clay 官方頁面只讀到簡化描述,無 rank 定理全文;OpenAI 論文與 Lean 檢查只見二手報導 |
| BSD 猜想是 Clay 100 萬美元的千禧年難題 | 未能核實 | Clay 獎項規則頁未能讀取,獎金數字未確認 |
| Suno 每首歌可在設定裡關掉混音、新歌預設開啟 | 已核實 | [Suno Remix 說明](https://help.suno.com/en/articles/5675265) |
| Suno Spin 讓用戶把歌改成另一首,其可否退出由同一開關管 | 未能核實 | [Spin 發布說明](https://suno.com/release-notes/spin) 未提混音權限 |
| 用戶說要退出 Suno、除非拿掉 Spin | 未能核實 | 無一手來源 |
| Calif 用「只限聯絡人」的 iPhone 做 zero-click AirDrop 攻擊,收到 Christmas card PDF 自動開啟 | 未能核實 | Calif 一手文章未能找到([blog.calif.io](https://blog.calif.io) 無相關文章;calif.io 無相關頁面) |
| CVE-2026-114015、iOS 27.3.1 已修補 | 未能核實 | 只有二手報導;Apple 安全公告未讀取 |
| AirDrop 有「只限聯絡人」與「關閉接收」兩種設定 | 已核實 | [Apple AirDrop 說明](https://support.apple.com/en-us/119857):兩者為回退選項 |
| FBI 查扣 900 多段深偽視訊、北韓駭客偷 4 億美元加密貨幣 | 未能核實 | FBI 官方 PSA 未讀取 |
| 華爾街日報:FBI 一年裡有 121 天用 Gemini | 未能核實 | 無一手來源;WSJ 未讀取 |
| Epoch:最強模型與筆電開源模型的落後約 11 個月、差距從 6.3 月拉大到 16.2 月 | 未能核實 | Epoch 2026-12-22 文章內文連結 404;索引頁只見標題 |
| Epoch 2025 研究:單張消費級 GPU 可跑的開源模型落後 6–12 個月 | 已核實 | [Epoch 消費級 GPU 研究頁](https://epoch.ai/data-insights/consumer-gpu-model-gap) |
| 「Muse Glimmer 1.5」分數超過去年 11 月的 Gemini 3 Pro | 未能核實 | 無一手來源 |
| 48GB MacBook Pro 可跑該開源模型 | 未能核實 | 僅二手報導提到,Epoch 內文未讀取 |
| 機車遊戲用 Opus 5.6 製作,用開放地圖,台北 101 到青馬大橋等 211 公里 | 未能核實 | 未開啟遊戲或說明頁 |
| ChatGPT 語音聊香水後「嘆氣」,網友打回去問 | 未能核實 | Reddit 未抓取 |

## 相關筆記

- [[ai-morning-news-weekly-2026-12-21-to-12-22-mia]]:同頻道 12/21–22 週報,包含 Epoch 與 AirDrop 的前一批報導
- [[ai-morning-news-weekly-2026-12-14-to-12-18-mia]]:同頻道 12/14–18 週報,Vending-Bench 與決策模型
- [[claude-opus-5-6-sonnet-5-6-release-cost-effort-safeguards-why-qq-alchemist]]:Opus 5.6 與 Sonnet 5.6 發布與價格
- [[claude-haiku-5-5-cheap-model-computer-use]]:Haiku 5.5 的定位與用法
- [[macbook-pro-proled-m5-max-agent-laptop-local-ai-luv-letter]]:筆電本地跑 AI agent 的硬體面
- [[openai-navier-stokes-agent-swarm-and-attribution]]:OpenAI 數學聲稱的查證方式

## 來源

- 影片:<https://www.youtube.com/watch?v=lbvwfvTAbsc>
- Anthropic 模型總覽:<https://platform.claude.com/docs/en/models/overview>(由 docs.claude.com 重新導向)
- Epoch AI 消費級 GPU 研究:<https://epoch.ai/data-insights/consumer-gpu-model-gap>
- Epoch AI 數據索引:<https://epoch.ai/data-insights>
- Clay Mathematics Institute BSD 頁面(只讀到簡化描述):<https://www.claymath.org/millennium/birch-and-swinnerton-dyer-conjecture/>
- Clay 千禧年難題講座頁(無定理全文):<https://www.claymath.org/millennium-problems/birch-and-swinnerton-dyer-conjecture>
- Suno Remix 說明:<https://help.suno.com/en/articles/5675265>
- Suno Spin 發布說明:<https://suno.com/release-notes/spin>
- nippon.com 三省堂今年新語報導:<https://www.nippon.com/ja/articles/-/58243>
- Apple AirDrop 說明:<https://support.apple.com/en-us/119857>

**未能取得的來源(依規則不重試、不繞過):** Epoch 2026-12-22 文章內文(連結 404);Calif 一手文章(blog.calif.io、calif.io 無相關內容);YouTube 影片串流(HTTP 403,畫面截圖無法取得)。
