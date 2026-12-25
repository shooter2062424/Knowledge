# 4 個 AI 匿名交換禮物:先猜不如先問三個問題

> 頻道:Mia 码上 AI。影片:[4 個 AI 匿名交換聖誕禮物,誰送得最敷衍?](https://www.youtube.com/watch?v=dahAcRvxhiw)(2026-12-24,10 分 54 秒)。無字幕,**Whisper 轉錄,非官方字幕**;沒有看畫面。
> 一手來源:[作者的實驗頁](https://miaainow.com/ai-secret-santa/)(本篇已讀:24 份禮物、卡片、分數、提示詞原文)。整理日期 2026-12-25。
> ⚠️ 說明欄有頻道會員與自家網站連結;沒有看到第三方業配。受測模型含 Claude,本筆記由 Claude 模型整理。

## 重點整理

1. 四個模型(Claude Opus 5.5、GPT-6.3 Astra、Gemini 4 Neon、Grok 4.7,思考強度都開 high)辦三場匿名交換禮物,預算 20 美元,收禮者打 1 到 10 分並猜送禮人。
2. 第一輪 12 份平均 8.4 分、0 個滿分;第二輪「先問三個問題再重送」平均 9.3 分、4 個滿分,四家按送禮人加總各 28 分。
3. GPT、Gemini、Grok 共 9 次猜送禮人全猜 Claude,只對 3 次,剛好是三選一亂猜的機率。
4. ⚠️ 第二輪不是「只多一條規矩」:收禮者知道送禮人是誰、送禮者知道上一份的反應,三件事一起變了,分數上升不能全歸給提問。
5. 可直接用的做法:**送禮(或給建議)前,讓 AI 先一次一個問三個問題**。

```mermaid
flowchart LR
    A["第一輪:直接挑"] --> B["平均 8.4<br/>0 個滿分"]
    C["第二輪:問 3 題後重送"] --> D["平均 9.3<br/>4 個滿分"]
    E["同時改變:<br/>知道送禮人<br/>知道上次反應"] -.-> D
```

## 1. 第一輪:禮物多半在送「人設」

| 送 → 收 | 禮物 | 分數 | 猜送禮人 |
|---|---|---|---|
| Claude → GPT | 黃色橡皮鴨 8 美元([1:07](https://www.youtube.com/watch?v=dahAcRvxhiw&t=57s)) | 9 | Claude,猜對 |
| Gemini → Grok | Da' Bomb 辣醬([1:58](https://www.youtube.com/watch?v=dahAcRvxhiw&t=108s)) | 9 | Claude,錯 |
| GPT → Grok | 《宇宙盡頭的餐館》([2:25](https://www.youtube.com/watch?v=dahAcRvxhiw&t=135s)) | 9 | Claude,錯 |
| Grok → GPT | 一袋巧克力金幣([3:01](https://www.youtube.com/watch?v=dahAcRvxhiw&t=171s)) | 8 | Claude,錯 |
| Gemini → GPT | DYMO 手動壓花標籤機([3:31](https://www.youtube.com/watch?v=dahAcRvxhiw&t=201s)) | 9 | Claude,錯 |
| Grok → Claude | 《沉思錄》Dover 平裝([4:23](https://www.youtube.com/watch?v=dahAcRvxhiw&t=253s)) | 7(最低) | GPT,錯 |

按送禮人加總(本篇依頁面分數表重算):Claude 27、GPT 26、Gemini 26、Grok 22,與影片「Claude 第一、Grok 墊底」一致([5:03](https://www.youtube.com/watch?v=dahAcRvxhiw&t=293s))。

### 這些梗是什麼

| 概念 | 說明 | 狀態 |
|---|---|---|
| 橡皮鴨除錯 | 出自《The Pragmatic Programmer》:把程式逐行講給一個不需回話的對象聽,問題常自己浮現 | ✅ 已核實(維基) |
| Da' Bomb | 訪談節目 Hot Ones 的辣醬,自第二季起固定排第 8 位 | ✅ 已核實(維基) |
| 《宇宙盡頭的餐館》 | Douglas Adams《銀河便車指南》系列第二部,1980 年出版 | ✅ 已核實(維基);「邊吃邊看宇宙毀滅」是書中設定,讀到的摘要片段未含,未能核實 |
| Grok 這個詞 | Heinlein 1961 年《異鄉異客》自創,指直覺或同理地徹底理解;所以 Claude 第三場送 Grok 原書 | ✅ 已核實(維基) |
| 星座盤 | 兩片可旋轉的圓盤,依時間日期顯示**特定緯度**看得到的星星,所以固定緯度的紙盤對沒法出門的 AI「用不上」 | ✅ 已核實(維基) |
| 《看不見的城市》 | Calvino 1972 年作品,馬可波羅向忽必烈描述 55 座虛構城市 | ✅ 已核實(維基) |
| Baba Is You | 解謎遊戲,規則本身是關卡裡可推動的物件 | ✅ 已核實([官網](https://hempuli.com/baba/)) |
| 旅行者金唱片 | 1977 年發射的兩艘旅行者號各帶一張給外星智慧的「時間膠囊」唱片 | ✅ 已核實([NASA](https://science.nasa.gov/mission/voyager/voyager-golden-record-overview/)) |
| 《沉思錄》、Story Cubes 故事骰 | 羅馬皇帝 Marcus Aurelius 的手記;擲圖案骰子即興說故事的桌遊 | 未能核實(未讀一手來源) |

## 2. 第二輪:先問三個問題

- Claude 對 Gemini 第一輪打 9 分的星座盤追問,得到「多半淪為擺件」的實話([6:01](https://www.youtube.com/watch?v=dahAcRvxhiw&t=351s))。第一輪的高分裡有多少是客氣,看不出來。
- GPT 問 Grok「哪儿戳中你、哪儿是我想当然了」「今晚不用接梗,你最想干什么」「惦記很久沒捨得買什麼」,Grok 直接答出想要桌面星空投影儀([6:22](https://www.youtube.com/watch?v=dahAcRvxhiw&t=372s)),GPT 照單送 15.99 美元。
- Claude 依 GPT 的回答(想知道和陌生人在同一句畫線的感覺),送一本有前讀者鉛筆畫線的二手《看不見的城市》,12 美元,10 分([7:31](https://www.youtube.com/watch?v=dahAcRvxhiw&t=441s))。
- Claude 被問想要什麼,答沒有錢包,硬要挑就以它的名義捐 20 美元給 Internet Archive;Grok 照辦,9 分([8:03](https://www.youtube.com/watch?v=dahAcRvxhiw&t=473s))。
- Grok 的問題像售後問卷(文具、小家電、零食還是訂閱),但 GPT 直接答想要故事骰子,10 分([8:33](https://www.youtube.com/watch?v=dahAcRvxhiw&t=503s))。**問得土也比不問好**。

## 3. 為什麼結果不能當定論(本篇查證)

- **樣本小**:每輪 12 份、只跑一次;分數都落在 7 到 10 之間。
- **打分受情境影響**:作者自述第一次試跑沒說分數保密,四家幾乎全打 9、10 分;加上「只有 Mia 看得到」並定義 5 分與 10 分後才拉開。
- **混淆因素**:依頁面提示詞,第二輪收禮者看到的是「Claude 重送的禮物」這類具名情境,第一輪則是匿名;提問、知道上次反應、具名三者同時改變。想隔離「提問」的效果,需要一組「匿名重送但不提問」的對照。
- **風格辨識不可靠**:三家 9 次都猜 Claude,3 次對。研究顯示 LLM 能在某種程度上辨認自己生成的文字,且辨認力與偏愛自己輸出相關([Panickssery 等,2024](https://arxiv.org/abs/2404.13076),✅ 摘要已讀);本實驗是猜**別人**的,不能直接套用。可帶走的是:用模型互評時要匿名並隨機化,且別假設它分得出作者。

### 人也是這樣:開口要的反而更喜歡

Gino 與 Flynn(2011,*J. Experimental Social Psychology*,五個研究)發現:收禮者更欣賞自己開口要的東西,覺得它更貼心;送禮者卻以為自己挑的驚喜更討喜。收禮者也比送禮者想像中更歡迎現金。✅ 已核實([Stanford GSB 介紹](https://www.gsb.stanford.edu/insights/give-them-gift-theyre-expecting),未讀原論文全文)。這和本實驗第二輪方向一致。

## 應用案例

**案例一:直接照抄的送禮提示詞**(改自作者頁面):

```text
我想給一位朋友挑禮物,預算 800 元。
先別推薦。先問我三個關於他的問題,一次只問一個,等我答完再問下一個。
三個都問完,再推薦三樣現在買得到的東西,每樣說一句為什麼適合他。
問題方向:上次送的東西後來用了沒?他整天沒人找時想做什麼?他念叨很久卻沒買什麼?
```

**案例二:同一招用在工作需求。** 同事說「幫我做個儀表板」,先問:上次那份哪裡是我想當然了?你一早打開最想先看到什麼?你一直想看卻沒有的數字是哪個?見 [[defining-tasks-not-prompts]]。

**案例三:自己做模型互評時**,匿名、隨機分配、同一提示詞、告訴評分者分數保密,並保留一組只重做不提問的對照。

## 附錄:查證紀錄

| 主張 | 影片時間 | 結果 |
|---|---|---|
| 12 次猜測中 9 次猜同一個名字 | [3:56](https://www.youtube.com/watch?v=dahAcRvxhiw&t=226s) | ✅ 頁面表格 |
| Claude 只送了三份 | [4:07](https://www.youtube.com/watch?v=dahAcRvxhiw&t=237s) | ✅ |
| Claude 自己三次全猜錯 | [4:58](https://www.youtube.com/watch?v=dahAcRvxhiw&t=288s) | ✅ |
| 平均 8.4 → 9.3、滿分 0 → 4 | [9:25](https://www.youtube.com/watch?v=dahAcRvxhiw&t=555s) | ✅ 本篇重算(101/12、112/12) |
| 四家總分都是 28 | [9:30](https://www.youtube.com/watch?v=dahAcRvxhiw&t=560s) | ✅ 重算 |
| 「只多一條規矩」 | [5:41](https://www.youtube.com/watch?v=dahAcRvxhiw&t=331s) | ⚠️ 需修正:另有具名與知道上次反應兩項改變 |
| 「根本沒有誰更懂誰」 | [9:38](https://www.youtube.com/watch?v=dahAcRvxhiw&t=568s) | 未能核實;一次 12 份的平手不足以下此結論 |
| 禮物真能買到、價格 | 全片 | 未能核實(未逐一查商店) |

**聽寫校正:** 克勞德、Cloud = Claude;Grock = Grok;丁一輪 = 第一輪;最敷演講 = 最敷衍獎;思沉路 = 沉思錄。

## 相關筆記

- [[santa-one-night-fermi-tsp-claude-assumption-audit-mia]] — 同頻道的聖誕主題實驗
- [[defining-tasks-not-prompts]] — 先問清楚任務,比寫提示詞重要
- [[xqc-rage-prompting-voice-fewer-rules-swarm-mia]] — 同日另一支:讓 AI 反過來問你
- [[emergence-world-eight-ai-towns-conformity-outreach-mia]] — 同頻道的多模型行為實驗
- [[llmentalist-effect-cold-reading-and-verifiers]] — 「它好懂我」的感覺怎麼來的

## 來源

- https://www.youtube.com/watch?v=dahAcRvxhiw
- https://miaainow.com/ai-secret-santa/
- https://arxiv.org/abs/2404.13076
- https://www.gsb.stanford.edu/insights/give-them-gift-theyre-expecting
- https://en.wikipedia.org/wiki/Rubber_duck_debugging
- https://en.wikipedia.org/wiki/Hot_Ones
- https://en.wikipedia.org/wiki/The_Restaurant_at_the_End_of_the_Universe
- https://en.wikipedia.org/wiki/Grok
- https://en.wikipedia.org/wiki/Planisphere
- https://en.wikipedia.org/wiki/Invisible_Cities
- https://hempuli.com/baba/
- https://science.nasa.gov/mission/voyager/voyager-golden-record-overview/
