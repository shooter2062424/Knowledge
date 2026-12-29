# 「零引擎」4K60 遊戲與本地 Qwen 4 移植 Mac OS X:Why QQ 影片查證

**主題分類:** 軟體工程 / AI 協作開發 —— 「手寫程式碼」是否走到終點,以及 AI 代理直接用底層 API 做遊戲與移植的實際成色
**分類理由:** 影片的核心論點是「寫程式的方式變了」(IDE、遊戲引擎、UI 框架是否還有必要),主軸在軟體開發流程,而非單一模型的評測,故歸入 `software-engineering/`。同類的 AI 寫程式與程式碼品質討論也在此中類。

> **來源:** YouTube〈手写代码时代结束了？苹果20年老牌独立开发者实测：零引擎手搓4K60游戏、本地Qwen 4移植Mac OS X〉
> 頻道:Why QQ(為什麼叫QQ)· 上傳:2026-12-28 · 長度:8:45 · 字幕:**官方 zh-Hans 字幕,含時間**(本文時間一律取自字幕 `[m:ss]`)
> 影片網址:https://www.youtube.com/watch?v=AwyS5cH1HIw
> 整理日期:2026-12-29

## 重點整理

1. **影片的敘事主線:** 影片說 2026-12 底 Hacker News 上一篇標題為「End of an Era」的文章引爆討論(該文未能核實)。作者 Steve Troughton-Smith(影片稱「苹果生态里写了二十多年原生应用的独立开发者」)表示 2026 年三月起他新專案的手寫程式碼為零。影片接著用三個「實測」支撐「AI 代理已可取代引擎與 IDE」的論點。
2. **三個實測,查證結果差異很大:**
   - **GPT-6.1 Sol 逆向 iPhone 5 模擬器與 SimCity 2000**:影片只有投影片與口述,**未能核實**。
   - **GPT-6.3 Astra 在 RTX 3080 Ti 上以 4K60 跑「零第三方引擎」遊戲**:「零引擎」的實質是**作者自己寫渲染器、直接呼叫 Direct3D 12**,不是沒有程式碼。4K60 與「每款不到一小時」的數字**未能核實**;投影片上的示範畫面是像素風俯視角小遊戲與一段 Mastodon 錄影,與「4K 大型遊戲」的印象不同。
   - **本地 Qwen 4 在家用 RTX 5080 上完整復刻開發、並把 Mac OS X 10.0 移植到 Intel**:**Qwen 4 這個模型系列存在**(Qwen4-35B-A3B,Apache-2.0,2026-12-04 上架 Hugging Face);但影片沒說明用的是哪個 checkpoint,且 RTX 5080 上的實際運行與 Mac OS X 移植**未能核實**。投影片畫面顯示的是 **QEMU 模擬器內跑 Mac OS X 10.0 的 Intel 版**,不是原生硬體上的移植。
3. **名稱用法:** 影片寫的「Mac OS X 10.0」是該版本當時的正式名稱(1.0 於 2001-03-24 發布),不是錯字;現行名稱「macOS」自 2016 年起才使用。
4. **影片的「七條斷言」與「護城河」段落屬於觀點**(IDE 會死、開源會被「令人崩溃」地複製、以後只拼品味),無法以事實查證,本文只記錄其論點結構。

## 影片架構

| 時間標籤 | 段落 | 重點 |
|---|---|---|
| 0:00–0:31 | 開場 | HN「End of an Era」博文引爆討論,約一千讚、八百多則評論 |
| 0:46–1:11 | 作者身分 | 「二十多年原生應用」的獨立開發者,自認手藝被抹去 |
| 1:20–1:25 | 手寫程式歸零 | 2026 年三月起新專案手寫程式碼為零 |
| 1:35–1:45 | 生態撕裂 | 「九月新模型」後移植、破解、逆向工程滿天飛(影片未給具體事件) |
| 1:57–2:34 | 實測一:GPT-6.1 Sol | 一天內做出 iPhone 5 核心模擬器;逆向 SimCity 2000;「Swift 引擎」跑遊戲 |
| 2:38–3:18 | 實測二:GPT-6.3 Astra | RTX 3080 Ti、4K60、零第三方引擎、直連 DirectX 12;每款人工不到一小時 |
| 3:24–3:56 | 實測三:本地 Qwen 4 | 「不用砸錢買雲端算力」;RTX 5080 離網運行;Mac OS X 10.0 移植 Intel |
| 4:03–5:27 | 七條斷言 | IDE 死、遊戲引擎與 UI 框架不需要、護城河消失、開源「令人崩溃」、GUI 軟體被無頭代理取代、iPadOS 失去未來、只剩品味 |
| 5:35–7:03 | 社群兩極 | 樂觀派(專家效率十倍)vs 焦慮派(手藝貶值、初階工程師斷層、「波將金村」式軟體) |
| 7:12–8:09 | 求生策略 | 敘事與品味驅動的創作(遊戲);Twitch「氛圍編程」;公開開發進度有被抄襲風險 |
| 8:11–8:45 | 結語 | 技術壁壘消失後,品味與受眾情感連結能否成為護城河 |

## 投影片截圖(影片畫面,非作者原圖)

影片每段有 43 頁投影片的畫面。以下四張取自影片本身(時間為影片時間標籤)。

![實測二 4K60 示範畫面:投影片標示 RTX 3080 Ti、4K 60 fps,示範為 Alien Isolation 風格飛船走廊,作者於 Mastodon 發布(影片 2:57)](assets/handmade-engine-4k60-game-and-local-qwen-port-why-qq-20261228/s4k60-live-demo-2-57.jpg)

*圖 1:影片 2:57 的投影片「實機跑出 4K 60fps 實時畫質」。示範錄屏的來源是作者在 Mastodon 的貼文,本文未能讀到該貼文,故無法核實解析度與幀率的量測方式。*

![「零第三方引擎」投影片:流程為自然語言 Prompt → 原生 Swift 程式碼 → DirectX 12 渲染器,標示 RTX 3080 Ti 4K 60 FPS,畫面為像素風俯視角小遊戲(影片 3:12)](assets/handmade-engine-4k60-game-and-local-qwen-port-why-qq-20261228/s-zero-engine-d3d12-3-12.jpg)

*圖 2:影片 3:12 的「零第三方引擎:DirectX 12 直連渲染管線」。投影片把傳統路徑(Unity、Blender、UE)畫成被劃掉的流程。注意示範畫面是 2D 像素風小遊戲,不能直接推論 4K60 在大型 3D 場景下成立。*

![本地 Qwen 4 投影片:RTX 5080、離網運行、「PowerPC → Intel x86」,右側為 QEMU 視窗內的 Mac OS X 10.0 桌面(影片 3:36)](assets/handmade-engine-4k60-game-and-local-qwen-port-why-qq-20261228/s-offline-qwen4-topology-3-36.jpg)

*圖 3:影片 3:36 的「不用砸钱买云端算力:家用 RTX 5080 离网拓扑」。投影片主張離網、零訂閱費,但沒有列出模型的確切 checkpoint 名稱。*

![Mac OS X 10.0 移植頁:畫面左上標示「QEMU 運行」,選單列顯示 qemu-system-i386,終端機顯示 Darwin 1.0 RELEASE_I386(影片 3:47)](assets/handmade-engine-4k60-game-and-local-qwen-port-why-qq-20261228/s-macos-x-10-0-port-3-47.jpg)

*圖 4:影片 3:47 的「本地 Qwen 4 實測:Mac OS X 10.0 移植 Intel」。畫面可見 QEMU 與 i386 字樣,也就是「移植版在模擬器中執行」;至於 Darwin 1.0 x86 版本與作者的移植程式碼,本文未能獨立核實。*

## 延伸:影片提到但沒細講的概念

### 1. 「零第三方引擎」與 Direct3D 12 直連
- **影片說法:** 不用 Unity、Unreal、Blender,「直接让 AI 配合最底层的 DirectX 12 接口去手搓渲染器」(3:01–3:12)。
- **一手來源:** Microsoft Learn〈Direct3D 12 graphics〉,頁面定義:「This programming guide contains information about how to use the Direct3D 12 programmable pipeline to create a customized graphics engine.」 https://learn.microsoft.com/en-us/windows/win32/direct3d12/direct3d-12-graphics
- **判定:已核實(定義)。** D3D12 本身是底層圖形 API,用它自寫渲染流程,就是**自己當引擎**。所謂「零引擎」應讀成「零第三方引擎」。影片沒有說明渲染器的功能範圍(光照、材質、物理、音效、輸入、資源載入是否齊全),這些才是手搓遊戲的真正成本。

### 2. Mac OS X 10.0 與 macOS 的命名
- **影片說法:** 移植的是「古老的 Mac OS X 10.0」,投影片寫「Mac OS X 10.0 (4K78) Intel 移植版」。
- **一手來源:** Wikipedia〈macOS〉條目(百科,非一手,但可供歷史日期核對):「The first desktop version, Mac OS X 10.0, was released on March 24, 2001.」,並記錄 2012 年改為 OS X、2016 年改為 macOS。 https://en.wikipedia.org/wiki/MacOS
- **判定:已核實(百科條目)。** 「Mac OS X 10.0」是正確的歷史版本名,影片並未用錯名稱;「macOS」則是 2016 年之後的名稱。移植本身是否成功,見附錄查證紀錄。

### 3. 「Qwen 4」模型名稱
- **影片說法:**「通义千问系列的本地模型 Qwen 4」,在家用 RTX 5080 上運行,可離網、零訂閱費。
- **一手來源 A:** Hugging Face 模型卡 `Qwen/Qwen4-35B-A3B`:架構為「35B with 3B activated」、Apache-2.0、原生 1,048,576 token 上下文;列出 llama.cpp、Ollama、LM Studio 可做本地部署。 https://huggingface.co/Qwen/Qwen4-35B-A3B
- **一手來源 B:** Hugging Face 部落格〈Qwen 4〉,發布日期 2026-12-04,「~3.8B active parameters per token」,並提到 Apple Silicon 上以 oMLX / mlx-lm 運行。 https://huggingface.co/blog/qwen4
- **一手來源 C:** Alibaba Cloud 新聞稿〈Alibaba Unveils Qwen4-Max〉,日期 2026-11-16,表示「Open-weight, smaller-scale models from the Qwen4 series will soon be released」。 https://www.alibabacloud.com/press-room/alibaba-unveils-qwen4-max
- **判定:Qwen 4 系列已核實;影片所用的具體 checkpoint 與 RTX 5080 實測未能核實。** 三個來源對「活躍參數」數字略有出入(模型卡 3B、部落格約 3.8B),模型卡也寫有 57B 檔案大小。**需修正的細節:** 官方卡沒有提到 RTX 5080、消費級 GPU 或 Mac 移植;這些都只來自影片投影片。

### 4. 作者身分:「苹果20年老牌独立开发者」
- **影片說法:**「写了二十多年原生应用的独立开发者老兵」。
- **一手來源:** 作者個人網站(重新導向至 highcaffeinecontent.com)首頁,列出 Pastel、Broadcasts、Coppice、Take One、Scarlet、Grace、Lights Off 等獨立 App。 https://www.highcaffeinecontent.com/
- **判定:獨立 Apple 開發者身分有佐證;「20 年」未能核實。** 網站的部落格頁面(/blog/archive)在抓取時連線中斷(socket hang up),未能讀到年資與「End of an Era」一文。

### 5. 「End of an Era」Hacker News 博文
- **影片說法:** 2026 年平安夜前後的博文,約一千讚、八百多則留言,X 平台上 Product Hunt 創辦人轉發。
- **查證:** 以標題與作者名搜尋,未找到原文或 HN 討論串;作者部落格的文章頁未能讀到。
- **判定:未能核實。** 文中引用的讚數、留言數、轉發事實都無法確認。

### 6. Apple WWDC26「Game Porting Toolkit 4」(相關線索,未納入結論)
- **線索:** 搜尋摘要提到 WWDC26 Session 357 的遊戲移植工具包含「agentic skills」,並示範把 D3D12 的 MiniEngine 移植到 macOS。 https://developer.apple.com/videos/play/wwdc2026/357/
- **判定:未能核實。** 本次只有搜尋摘要,未讀到影片字幕或頁面正文,不列為結論依據。若要延伸到「D3D12 → macOS 移植與 AI 代理」,應先讀該 session 的字幕。

### 7. 「氛圍編程」(vibe coding)與「波將金村」
- **影片說法:**「氛圍編程」指主播全程用自然語言指揮 AI 寫程式;「波將金村」比喻外表光鮮、內裡一團糟的軟體。
- **查證:** 兩個詞是既有的比喻與社群用語,未另查一手定義,不作為事實主張。站內相關整理見 [[vibe-coding-stack-model-agent-workflow]]。
- **判定:未查證(詞彙用法,非事實主張)。**

## 應用案例

**案例:評估一支「AI 寫的 4K60 遊戲」影片,該問哪些問題。** 假設你的團隊收到一支標題寫著「零引擎、4K60、本地模型」的示範影片,要決定是否採用同一套流程做遊戲原型。依本文的查證方式,可以這樣拆解:

1. **先拆「零引擎」到底是什麼。** 若作者直接呼叫 D3D12,實際上是自己寫了渲染器;你要評估的是渲染器的功能範圍(本影片沒有給出),而不是「沒有程式碼」。
2. **核對幀率的量測條件。** 4K60 要看解析度、GPU 型號、是否有 frame-time 疊加層、場景複雜度。本影片的示範是像素風俯視角小遊戲,與 Alien Isolation 風格走廊的錄屏,兩者的負載差很大,不能互相代替。
3. **核對模型名稱與 checkpoint。** 「Qwen 4」在官方上對應的是 Qwen4 系列與 Qwen4-35B-A3B 等具體檔案;影片沒說用哪一個,你的團隊若要重現,必須先要求作者給出確切的模型檔名、量化格式與授權(Apache-2.0)。
4. **區分「模擬器內跑」與「原生移植」。** 本影片的 Mac OS X 10.0 畫面標示 QEMU。若你的需求是原生 macOS 版本,這個示範無法證明原生移植的可行性。
5. **找原始程式碼或可重現步驟。** 影片與投影片都沒有給 repo。沒有 repo,就只能把結論當作「作者主張」,不能當作可交付的流程。

這個拆解也適用於你手上的其他「AI 一天做完」的影片:先找原始程式碼、確切模型名、量測條件三件事,缺任何一件都先標為「未能核實」。

## 附錄:查證紀錄

| 主張(影片) | 判定 | 依據 |
|---|---|---|
| 作者為「二十多年」原生應用的獨立開發者(0:51) | 未能核實(獨立 App 作者有佐證,年資未核實) | 作者網站首頁列出獨立 App;部落格文章頁抓取失敗 |
| HN 博文「End of an Era」約一千讚、八百多則評論(0:16–0:19) | 未能核實 | 搜尋未找到原文或討論串 |
| 2026 年三月起新專案手寫程式碼為零(1:20–1:25) | 未能核實(作者自述) | 無原文可讀 |
| GPT-6.1 Sol 一天內做出 iPhone 5 模擬器、20 分鐘內逆向 SimCity 2000(2:00–2:19) | 未能核實 | 僅影片投影片與口述 |
| GPT-6.3 Astra 在 RTX 3080 Ti 上 4K60、零第三方引擎(2:54–3:01) | 未能核實 | 投影片與口述一致;示範錄屏來源為 Mastodon 貼文,未能讀取 |
| 「零引擎」= 直接用 DirectX 12 寫渲染器 | **已核實**(定義) | Microsoft Learn: Direct3D 12 是用來「create a customized graphics engine」的可程式化管線 |
| 每款遊戲人工時間不到一小時(3:17) | 未能核實 | 無時間紀錄或原始資料 |
| 「Qwen 4」為通義千問系列的開源本地權重 | **已核實**(系列與授權) | Hugging Face 模型卡 Qwen4-35B-A3B(Apache-2.0,1M 上下文);部落格 2026-12-04 |
| 影片所用的 Qwen 4 checkpoint 與 RTX 5080 上的運行 | 未能核實 | 影片未指明 checkpoint;官方卡未提 RTX 5080 |
| 「Mac OS X 10.0」為當時版本名稱 | **已核實**(百科) | Wikipedia〈macOS〉:10.0 於 2001-03-24 發布;2012 年改 OS X,2016 年改 macOS |
| 本地 Qwen 4 移植 Mac OS X 10.0 到 Intel 平台(3:45) | 未能核實;畫面顯示為模擬器內執行 | 投影片標示 QEMU、qemu-system-i386、PowerPC → Intel x86;移植程式碼未公開 |
| 不需超算、家用 RTX 5080 離網即可完成開發(3:51–3:56) | 未能核實 | 僅投影片與口述 |
| IDE、遊戲引擎、UI 框架會被 AI 取代;開源會被「令人崩溃」地複製(4:03–5:27) | 觀點,非事實主張 | 作者與影片的評論,無法查證 |

## 相關筆記

- [[unreal-engine-mcp-claude-game-dev-reality-check]]:同樣討論 AI 做遊戲時「引擎要不要留」的現實檢查,可對照本文的「零引擎其實是自寫渲染器」。
- [[vibe-coding-stack-model-agent-workflow]]:氛圍編程的工作流與工具堆疊,補足影片「自然語言指揮 AI 寫程式」的背景。
- [[ai-written-code-review-green-tests-codex-three-model-grug-hyperscript-why-qq]]:AI 寫的程式「測試全綠但不可靠」的審查問題,對應影片的「波將金村」焦慮。
- [[programmer-meaning-crisis-hn-thread]]:同樣來自 Why QQ 的 HN 討論整理,談程式設計師的價值重排。
- [[qwen38-27b-local-economics-and-august-checkpoint-wave]]:本地 Qwen 模型的成本與 checkpoint 脈絡,可用來判斷「本地跑」的實際硬體門檻。
- [[macbook-pro-proled-m5-max-agent-laptop-local-ai-luv-letter]]:Mac 上本地 AI 與代理的實際情況,對應影片的 Mac 移植主題。

## 來源

- 影片:https://www.youtube.com/watch?v=AwyS5cH1HIw(官方 zh-Hans 字幕,含時間;投影片畫面取自影片本身)
- Microsoft Learn,Direct3D 12 graphics:https://learn.microsoft.com/en-us/windows/win32/direct3d12/direct3d-12-graphics
- Wikipedia,macOS:https://en.wikipedia.org/wiki/MacOS
- Hugging Face,Qwen4-35B-A3B 模型卡:https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hugging Face 部落格,Qwen 4(2026-12-04):https://huggingface.co/blog/qwen4
- Alibaba Cloud 新聞稿,Alibaba Unveils Qwen4-Max(2026-11-16):https://www.alibabacloud.com/press-room/alibaba-unveils-qwen4-max
- 作者網站首頁:https://www.highcaffeinecontent.com/
- 搜尋摘要(未讀全文,僅作線索):https://developer.apple.com/videos/play/wwdc2026/357/
