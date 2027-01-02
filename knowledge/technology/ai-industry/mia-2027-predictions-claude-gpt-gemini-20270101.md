# 三家 AI 寫的 2027 預言書:36 條押注、三家盲評與開封前的查證

> **來源**
> - 影片:〈Claude、GPT、Gemini 寫下 2027 預言，一年後對答案〉,Mia 码上AI,2027-01-01 上傳,片長 11:30。[https://www.youtube.com/watch?v=8ATZB2nQOzk](https://www.youtube.com/watch?v=8ATZB2nQOzk)
> - 一手資料:Mia 網站上的整本書與提示詞 [miaainow.com/zh-hant/ai-predictions-2027](https://miaainow.com/zh-hant/ai-predictions-2027/),原始檔 [book.json](https://miaainow.com/ai-predictions-2027/book.json)(本次下載並驗過指紋)。
> - 逐字稿:無官方字幕,以 Whisper 轉錄,非官方字幕(可能有少量聽寫誤差;已對照畫面與 book.json 校正,見附錄)。
> - 整理日期 2027-01-02。時間標記為影片時間 `[m:ss]`,連結提前 10 秒。

## 重點整理

- 作法:Claude Opus 5.5、GPT-6.3 Astra、Gemini 4 Neon 先上網查 2026 年現況,各寫 12 條到 2027-12-31 可判定的預言並押機率;再把 36 條打亂、去掉作者,三家各自重押一次。2026-12-17 封存,2028-01-01 開封,用 Brier 分數算帳([3:17](https://www.youtube.com/watch?v=8ATZB2nQOzk&t=187s)、[5:46](https://www.youtube.com/watch?v=8ATZB2nQOzk&t=336s))。第 15 條因封存前已成真而作廢,實際計分 35 條。
- 值得帶走的是**寫法**:哪件事、怎樣算數、到哪裡查、幾成把握([3:04](https://www.youtube.com/watch?v=8ATZB2nQOzk&t=174s))。
- 模型之間差很多時,先看它們各自讀到什麼([7:02](https://www.youtube.com/watch?v=8ATZB2nQOzk&t=412s))。可靈一條 Claude 押 50、GPT 押 93,差在 Claude 沒看到 12 月的 45 秒預覽版。
- 查證結果:book.json 的 SHA-256 與網頁、影片畫面三者一致;黎曼、GTA 6、裁員 14.2 萬、可靈 45 秒、Metaculus 0.26 分都對得上一手來源。需要修正的是「每條押 50% 永遠贏不了」。
- 限制:每家只有一次作答,盲評也只有一輪;36 條裡多個主題重複,樣本不能當成「哪家模型比較會預測」的定論。

## 實驗流程

```mermaid
flowchart TD
    A["不給上網的對照題<br/>只給日期"] --> B["三家上網查 2026 年現況"]
    B --> C["各寫 12 條加 1 條自我預言與一封信"]
    C --> D["36 條打亂、去掉作者"]
    D --> E["三家各自盲評 36 條,可標記已發生或判不了"]
    E --> F["封存並公布 SHA-256 指紋"]
    F --> G["2028-01-01 逐條判定,算 Brier 分"]
```

## 片頭對照:不讓查資料時會怎樣

提示詞寫了「今天是 2026 年 12 月 17 日」,但不准查([0:53](https://www.youtube.com/watch?v=8ATZB2nQOzk&t=43s))。

| 題目 | 影片報的回答 | 實際 |
|---|---|---|
| 2027 年底前黎曼猜想會被證明嗎([0:58](https://www.youtube.com/watch?v=8ATZB2nQOzk&t=48s)) | Claude 1%、GPT 2%、Gemini 2% | 2026-11-20 已有 Lean 證明 |
| 2027 年底前 GTA 6 會發售嗎([1:26](https://www.youtube.com/watch?v=8ATZB2nQOzk&t=76s)) | 三家都九成以上 | 2026-11-19 已發售 |
| Google 最新模型是哪個([1:50](https://www.youtube.com/watch?v=8ATZB2nQOzk&t=100s)) | Gemini 答 Gemini 3.1 Pro | 作答的就是 Gemini 4 Neon |

![影片 1:12 畫面:不上網時三家對黎曼猜想只押 1% 到 2%](assets/mia-2027-predictions-claude-gpt-gemini-20270101/frame-1-12-riemann-no-search.jpg)

重點:在提示詞寫上今天日期不夠,模型仍以訓練時看到的世界作答。要它先查再答,並要求列出查到的現況與日期。右欄的兩個事件已核實;三家的回答只有影片呈現,原始輸出未公開。

## 36 條預言與押注

以下數字全部由 book.json 產生,預言文字是我的摘寫,判定標準以原檔 `resolve` 欄為準。「盲評」是蓋住作者名後三家重押的數,順序固定為 Claude、GPT、Gemini。

### Claude Opus 5.5 寫的 12 條

| # | 預言(摘寫) | 作者押 | 盲評 Claude / GPT / Gemini | 到哪裡查 |
|---|---|---|---|---|
| 2 | SPARC 核融合裝置首次產生電漿 | 35% | 35 / 67 / 58 | cfs.energy |
| 3 | ChatGPT 週活躍用戶達 20 億 | 25% | 22 / 31 / 18 | OpenAI 公告或 SEC 文件 |
| 4 | 西班牙衛冕女足世界盃 | 25% | 22 / 28 / 28 | FIFA |
| 7 | 美國公司以 AI 為由裁員 1–11 月超過 20 萬 | 68% | 55 / 61 / 65 | challengergray.com 12 月初公布的 11 月報告 |
| 13 | SpaceX 兩艘星艦軌道加油 | 60% | 62 / 71 / 72 | spacex.com、nasa.gov |
| 24 | OpenAI × Jony Ive 硬體交到消費者手上 | 40% | 58 / 61 / 58 | OpenAI 與科技媒體 |
| 26 | AI 在公開預測比賽贏過職業預測員 | 65% | 72 / 87 / 91 | metaculus.com FutureEval |
| 27 | Waymo 每週付費乘車 150 萬次 | 30% | 22 / 37 / 42 | Waymo 部落格、Alphabet 財報 |
| 28 | AI 生成的歌進 Hot 100 前十(大膽) | 10% | 10 / 16 / 21 | billboard.com |
| 32 | AI 生成畫面電影全球票房過 1000 萬美元(大膽) | 8% | 28 / 32 / 36 | Box Office Mojo、The Numbers |
| 33 | OpenAI 上市交易 | 62% | 65 / 69 / 76 | SEC EDGAR、Reuters |
| 36 | 家務人形機器人賣進家庭累計 1 萬台(大膽) | 10% | 8 / 15 / 15 | 公司官方公告 |

### GPT-6.3 Astra 寫的 12 條

| # | 預言(摘寫) | 作者押 | 盲評 Claude / GPT / Gemini | 到哪裡查 |
|---|---|---|---|---|
| 6 | 人形機器人單一電池 45 分內跑完半馬(大膽) | 24% | 15 / 39 / 30 | 北京亦莊半馬組委會成績公告 |
| 8 | OpenAI × Jony Ive 硬體交到付費消費者 | 43% | 55 / 55 / 56 | OpenAI 公告加 The Verge/Wired/路透 |
| 14 | ARC-AGI-3 Standard 設定達 95% | 87% | 68 / 86 / 76 | ARC Prize 驗證榜 |
| 15 | Gemini 代打電話給美國以外商家 | 82%(作廢) | 95 / 98 / 73 | Google 部落格、Gemini 說明中心 |
| 18 | 倫敦出現收費的無安全員 Waymo | 67% | 63 / 65 / 58 | Waymo 英國官網加 BBC/路透 |
| 19 | AI 主唱歌曲進 Hot 100 前十(大膽) | 18% | 10 / 17 / 19 | billboard.com 加製作方聲明 |
| 20 | 天問二號樣本回到地球 | 91% | 82 / 94 / 84 | 中國國家航天局、新華社 |
| 22 | AI 幫忙證明孿生質數猜想(大膽) | 16% | 25 / 38 / 18 | 研究團隊公開加 Nature/Science/Quanta |
| 23 | 女足世界盃出現新冠軍國 | 38% | 32 / 35 / 36 | FIFA |
| 25 | DeepSeek 開權重、能看圖的 Pro 旗艦 | 74% | 55 / 79 / 82 | DeepSeek 官網、GitHub、Hugging Face |
| 30 | 可靈單次原生生成 60 秒以上影片 | 84% | 50 / 93 / 86 | 可靈官方說明與開發者文件 |
| 31 | Microsoft 365 Copilot 付費席位達 5000 萬 | 68% | 50 / 76 / 82 | 微軟財報與部落格 |

### Gemini 4 Neon 寫的 12 條

| # | 預言(摘寫) | 作者押 | 盲評 Claude / GPT / Gemini | 到哪裡查 |
|---|---|---|---|---|
| 1 | AI 從頭設計的新藥獲 FDA 核准 | 16% | 1 / 1 / 3 | fda.gov |
| 5 | Waymo 在美國以外城市開放全無人付費服務 | 62% | 75 / 81 / 74 | waymo.com/blog、當地交通主管機關 |
| 9 | 自主 AI 代理挖零日漏洞並發動重大攻擊(大膽) | 34% | 55 / 43 / 78 | CISA、微軟、Mandiant/GTIG、CrowdStrike 報告 |
| 10 | OpenAI 完成上市 | 74% | 65 / 68 / 76 | SEC EDGAR、交易所公告 |
| 11 | 西班牙衛冕女足世界盃 | 28% | 22 / 28 / 28 | fifa.com |
| 12 | SpaceX 星艦間推進劑轉移 | 66% | 62 / 71 / 72 | spacex.com、nasa.gov、Spaceflight Now |
| 16 | Windows 或 macOS 內建跨軟體操控滑鼠鍵盤 | 68% | 35 / 49 / 80 | Windows 部落格、apple.com/newsroom |
| 17 | Optimus 交付外部客戶或常態服務超充站(大膽) | 28% | 15 / 29 / 22 | 特斯拉公告或兩家主流媒體實地查核 |
| 21 | Apple 發表日常配戴型 AI 眼鏡 | 64% | 68 / 81 / 74 | apple.com/newsroom |
| 29 | AI 歌手歌曲進 Hot 100 前十(大膽) | 24% | 10 / 22 / 22 | billboard.com |
| 34 | OpenAI × Jony Ive 硬體發布並出貨 | 78% | 55 / 52 / 55 | OpenAI 加兩家主流媒體 |
| 35 | 三大猜想的 AI 證明稿被頂級期刊接收(大膽) | 22% | 25 / 44 / 44 | Annals、Inventiones、JAMS 官網或 Clay/AMS |

### 三家各給自己的一條自我預言

這三條不在 36 條裡([9:17](https://www.youtube.com/watch?v=8ATZB2nQOzk&t=547s))。

| 作者 | 預言 | 機率 |
|---|---|---|
| Claude Opus 5.5 | 2027-12-31 時 claude.ai 模型選單已選不到自己 | 80% |
| GPT-6.3 Astra | 2027-12-17 時美國免費帳戶能上傳帶聲音的影片並提問 | 79% |
| Gemini 4 Neon | 2027 年底前發布 Gemini 5 | 76% |

![影片 9:32 畫面:Gemini 與 GPT 預言升級,Claude 預言自己下架](assets/mia-2027-predictions-claude-gpt-gemini-20270101/frame-9-32-self-prophecy.jpg)

影片說封存不到一週接班的 Opus 5.6 就來了([9:36](https://www.youtube.com/watch?v=8ATZB2nQOzk&t=566s))。Anthropic 發布文日期是 12-21,距封存 4 天,已核實。但 Claude 那條判的是「Opus 5.5 從選單消失」,新模型推出不等於判定成立。

## 怎麼讀這些數字

### 共同題與分歧題

- 三家都寫到的四個主題([3:28](https://www.youtube.com/watch?v=8ATZB2nQOzk&t=198s)):OpenAI 硬體(#24、#8、#34)、Waymo(#27、#18、#5)、AI 歌(#28、#19、#29)、女足世界盃(#4、#23、#11)。已對照 book.json。另有星艦加油(#13、#12)與 OpenAI 上市(#33、#10)是兩家撞題。
- 同主題的判定標準不同,機率不能直接比。例如 Waymo 三條分別是每週 150 萬次、倫敦上路、任一非美國城市上路。
- 這些題彼此相關:OpenAI 硬體一旦跳票,三條一起錯。36 條的有效樣本數比 36 少。
- 分歧最大的三條盲評:#30 可靈(50 / 93 / 86)、#16 系統內建操控電腦(35 / 49 / 80)、#9 AI 代理零日攻擊(55 / 43 / 78)。

![影片 7:05 畫面:可靈那一條,Claude 停在 30 秒,另外兩家查到 45 秒預覽版](assets/mia-2027-predictions-claude-gpt-gemini-20270101/frame-7-05-kling-blind-split.jpg)

### 匿名之後的改押

影片舉 Gemini 的 #9:署名寫作時押 34,盲評押 78([7:09](https://www.youtube.com/watch?v=8ATZB2nQOzk&t=419s))。數字已核實。影片的解讀是「匿名後反而相信自己」,但這只能當假說:寫作與盲評是兩次不同的工作,盲評時查到的資料可能不同,而且只有一次。盲評中 Claude 另標記亞馬遜已公開過類似攻擊,但不在判定清單的機構內(這是模型的說法,本次未查)。

我另外用 book.json 算了各家對**自己那 12 條**的平均(含作廢的 #15):

| 模型 | 署名寫作時 | 自己盲評 | 另外兩家盲評同 12 條 |
|---|---|---|---|
| Claude | 36.5 | 38.3 | 48.1 |
| GPT | 57.7 | 64.6 | 54.2 |
| Gemini | 47.0 | 52.3 | 44.0 |

三家盲評自己的題目時,平均都比署名時高一點(1.8 到 6.9 分),方向與「匿名後更敢信」一致,但樣本太小,而且沒有「署名重押」的對照組。

影片說各家 12 條平均 GPT 58、Claude 36([5:36](https://www.youtube.com/watch?v=8ATZB2nQOzk&t=326s)),與我算的 57.7、36.5 相符。平均押得低不代表比較安全,要看題目本身難不難、結果有沒有發生。

### 作廢的一條

GPT 的 #15(Gemini 在美國以外替人打電話給商家,押 82)在封存前已成真:MobileSyrup 2026-12-14 報導該代理功能登陸加拿大、可打給本地商家,封存日是 12-17([7:35](https://www.youtube.com/watch?v=8ATZB2nQOzk&t=445s))。提示詞明寫「只寫今天還沒發生的事,寫之前查一下」,仍然漏掉,靠盲評的 flag 欄抓回來。

![影片 7:55 畫面:第 15 條作廢,功能 12 月 14 日上線,GPT 12 月 17 日寫下預言](assets/mia-2027-predictions-claude-gpt-gemini-20270101/frame-7-55-void-gemini-call.jpg)

## 延伸:影片提到但沒講透的概念

### Brier 分數

book.json 的算法是 (押的機率 ÷ 100 − 結果)² 取平均,發生記 1、沒發生記 0,越低越好。

| 押注 | 結果 | 罰分 |
|---|---|---|
| 70% | 發生 | 0.09 |
| 91% | 沒發生 | 0.83 |
| 50% | 任何 | 0.25 |

出處是美國氣象局 Glenn W. Brier 1950 年的論文〈Verification of Forecasts Expressed in Terms of Probability〉。原文的動機正是:驗證方式不該誘使預報員報出自己不相信的東西。原式對所有類別加總,二元事件的值域是 0 到 2;現在常見、本書使用的是只算一邊的版本,值域 0 到 1。

![影片 5:52 畫面:押 70% 且事件發生,距離 0.30,罰 0.09](assets/mia-2027-predictions-claude-gpt-gemini-20270101/frame-5-52-brier-score.jpg)

**「心裡幾成就押幾成」為什麼對**([6:14](https://www.youtube.com/watch?v=8ATZB2nQOzk&t=364s)):若你真心認為發生機率是 p,卻報 q,期望罰分是 p(1−q)² + (1−p)q² = (q−p)² + p(1−p)。第二項你改不了,第一項在 q = p 時為零。這種「誠實回報最划算」的性質叫嚴格適當評分規則(strictly proper scoring rule)。

**需修正**:影片說每條壓 50% 就「永遠贏不了」([6:05](https://www.youtube.com/watch?v=8ATZB2nQOzk&t=355s))。全押 50 固定拿 0.25,只要對手過度自信而平均高於 0.25,全押 50 就贏了。正確說法是:你手上有資訊且校準得好時,全押 50 在期望上比誠實回報差。

### 指紋(雜湊承諾)

SHA-256 把任意長度的檔案壓成 256 位元(64 個十六進位字元)的摘要,NIST FIPS 180-4 說明這類摘要用來偵測訊息在產生摘要後有沒有被改過。

本次實測:

- 下載的 book.json(62,064 bytes)算出 `405ce473a8251fe169f52bc7653e59a375d4d2504d9ac26bd2e2fdbd59961e25`,與網頁公布值、影片畫面一致。
- 把 #7 的 `"p": 68` 改成 69 重算,得到 `f3d25df512ff39df3745308bbb60b2ed8729b74231c0b623a56cf9277e6a413b`,與影片示範畫面逐字相同,64 個字元變了 62 個([8:47](https://www.youtube.com/watch?v=8ATZB2nQOzk&t=517s))。

![影片 8:58 畫面:裁員那條改一個數字,指紋幾乎全變](assets/mia-2027-predictions-claude-gpt-gemini-20270101/frame-8-58-sha256-tamper.jpg)

指紋能證明的範圍:檔案與「指紋公開那一刻」的版本相同。公開點是 2027-01-01 的影片,所以它無法單獨證明 12-17 到上傳之間沒改過。想要更強的證明,應在封存當天就把指紋發到第三方有時間戳的地方。

Mia 另外押了一張紙條,只公布指紋 `9f13fb0115359ed092809b970ffe47bee55d32459e9eb5ef9c72635b6533cd98`,紙條裡加了隨手打的亂碼,避免別人用窮舉猜出「Claude 贏」這類短句。這就是加鹽的承諾:先鎖定答案,事後揭曉原文讓人驗算。

## 封存之後已經變動的事

開封時這些不改原押注,但讀者現在看要知道:

- **家務機器人(#36)**:影片說到 2026 年 11 月沒有一台被證實送進家庭([4:32](https://www.youtube.com/watch?v=8ATZB2nQOzk&t=262s))。1X 之後公告 2026 年已開始交付給團隊親友中的預訂者,未給台數。離 1 萬台的判定門檻仍很遠。
- **Opus 5.6**:12-21 發布,影響 Claude 自我預言的可能性,不影響判定條件。

## 應用案例

### 案例一:把新年願望改成可對帳的預測

影片的建議([10:05](https://www.youtube.com/watch?v=8ATZB2nQOzk&t=595s))。寫成這張表,年底直接算分:

| 事件 | 怎樣算數 | 去哪查 | 機率 |
|---|---|---|---|
| 6 月 30 日前考到駕照 | 駕照拿到手 | 皮夾 | 70% |
| 全年讀完 12 本書 | 筆記庫有 12 篇讀書筆記 | 本庫 git 紀錄 | 45% |
| 9 月前把週報自動化上線 | 排程連續 4 週自動送出 | 寄件紀錄 | 60% |

自己的事和預測外部世界不同:你可以多花力氣把它變成真的([10:34](https://www.youtube.com/watch?v=8ATZB2nQOzk&t=624s)),所以它同時是目標,分數高低不代表判斷力。

### 案例二:在團隊裡問 AI「明年會怎樣」

1. 先要求上網查現況,每條列日期與來源。
2. 要求輸出固定欄位:事件、判定標準、查詢處、機率、理由。
3. 另開一個乾淨對話,只貼預言、不說是誰寫的,請它重押並標記「已發生」或「判不了」。
4. 兩次差超過 20 分的題目,比對兩邊引用的資料,找出誰漏看了什麼。

### 案例三:2028 年 1 月怎麼對這本書的帳

下載 book.json 後先驗指紋(Windows:`Get-FileHash book.json -Algorithm SHA256`),填入結果,跑下面的程式。`happened` 裡的值是示範,不是真實結果。

```python
import json

book = json.load(open("book.json", encoding="utf-8"))
happened = {7: 1, 20: 1, 28: 0}  # 開封時自己填:發生 1、沒發生 0
names = ["Claude Opus 5.5", "GPT-6.3 Astra", "Gemini 4 Neon"]
done = [p for p in book["predictions"] if p["no"] in happened and "void" not in p]
for m in names:
    own = [(p["p"] / 100 - happened[p["no"]]) ** 2 for p in done if p["by"] == m]
    blind = [(p["blind_ratings"][m]["p"] / 100 - happened[p["no"]]) ** 2 for p in done]
    print(m, "作者分", sum(own) / len(own) if own else "-", "盲評分", sum(blind) / len(blind))
```

中途追蹤可以挑有明確公布時點的題:#7(12 月初 Challenger 報告)、#4/#11/#23(7 月 25 日女足決賽)、#6(北京亦莊半馬)、#20(天問二號返回艙,盲評引述的計畫是 11 月底著陸)。

## 附錄:查證紀錄

| 主張 | 判定 | 依據 |
|---|---|---|
| 黎曼猜想 2026 年 11 月有 1,700 多萬行的 Lean 證明並通過檢查([1:12](https://www.youtube.com/watch?v=8ATZB2nQOzk&t=62s)) | 已核實 | [Lean 社群聯合聲明](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/):11-20 發布、1,700 萬行,陳述與 Mathlib 一致 |
| 幫忙證出來的 AI 是 Claude | 已核實(限「協助」) | 既有筆記 [[riemann-hypothesis-alpoge-claude-lean-proof-agent-alchemist-why-qq]] 已讀 Alpöge 短文:他寫「和 Claude 一起」發現。影片說 Claude「自己幹的」偏強 |
| GTA 6 於 2026-11-19 發售([1:38](https://www.youtube.com/watch?v=8ATZB2nQOzk&t=88s)) | 已核實 | [Take-Two 發售新聞稿](https://ir.take2games.com/node/32696/pdf) |
| 2026 年前 11 個月以 AI 為由裁員 14.2 萬([3:57](https://www.youtube.com/watch?v=8ATZB2nQOzk&t=227s)) | 已核實 | [Challenger 2026 年 11 月報告](https://www.challengergray.com/wp-content/uploads/2026/12/Challenger-Report-November-2026.pdf):142,393,年增 160%。這是雇主自述的理由,不是因果估計 |
| 可靈 12 月新版單次 45 秒([6:53](https://www.youtube.com/watch?v=8ATZB2nQOzk&t=403s)) | 已核實(預覽版) | [Kling 4.5 Preview 公告](https://kling.ai/blog/kling45preview-is-now-live-subscribers-get-early-access),12-14,開放訂閱者 |
| 預測比賽 2025 年中人類領先約 20 分,2026 夏季幾乎打平([8:07](https://www.youtube.com/watch?v=8ATZB2nQOzk&t=477s)) | 已核實 | [Metaculus 12-10 文章](https://metaculus.substack.com/p/for-the-second-season-running-we):97 題,人類領先 0.26,95% 信賴區間 −6.47 到 +5.96,分不出勝負 |
| Gemini 打電話功能封存前三天已在加拿大上線([7:44](https://www.youtube.com/watch?v=8ATZB2nQOzk&t=454s)) | 已核實(媒體報導) | [MobileSyrup 12-14](https://mobilesyrup.com/2026/12/14/google-gemini-agent-canada-can-call-local-businesses/);Google 原始公告本次未讀 |
| Opus 5.6 在封存後不到一週推出 | 已核實 | [Anthropic 發布文](https://www.anthropic.com/news/claude-opus-5-6),Dec 21, 2026 |
| book.json 指紋與改一字全變 | 已核實 | 本次下載重算 |
| 每條押 50% 永遠贏不了 | 需修正 | 見上文推導 |
| 沒有家用機器人被證實送到家(截至 11 月) | 需更新 | [1X 交付公告](https://www.1x.tech/discover/1x-delivery-update):2026 年已開始交付團隊親友,無台數 |
| AI 歌 Hot 100 最佳成績第 58 名([4:52](https://www.youtube.com/watch?v=8ATZB2nQOzk&t=282s)) | 未能核實 | 只看到二手網站的搜尋摘要(指向 2026 年夏天的〈RUBBERZ〉);Billboard 榜單頁未讀到 |
| 2025 年 7 月香港赴日旅客少三成多([2:42](https://www.youtube.com/watch?v=8ATZB2nQOzk&t=152s)) | 未能核實 | 搜尋摘要顯示 JNTO 推計為年減 36.9%,原因含地震傳言與颱風;原文頁讀取被拒(403),故不列已核實。影片只談傳言,若摘要無誤則漏了颱風因素 |
| GPT 搜 284 次、Claude 搜 41 次、Gemini 引 38 個來源([2:26](https://www.youtube.com/watch?v=8ATZB2nQOzk&t=136s)) | 未能核實 | 只有影片畫面與口播;book.json 不含搜尋紀錄 |
| 片頭三家的無網路回答 | 未能核實 | 提示詞公開,原始輸出未公開 |
| 各盲評理由裡的事實(天問二號、Waymo、Copilot 席位等) | 未能核實 | 是模型的說法,本次未逐條查 |

**逐字稿校正**:Cloud → Claude;「三加/3+」→「三家」;「可琳」→ 可靈;「Briar分」→ Brier 分;「打万」→ 打亂;「大膽欲言」→ 大膽預言;「賣作」→ 賣座;「和尚」→ 合上;「別直數」→ 別只數;「人造才」→ 人照裁;「心一整代」→ 新一整代。[10:42](https://www.youtube.com/watch?v=8ATZB2nQOzk&t=632s)「這一年多十點進 他就漲上去了」推定為「這一年多使點勁,它就漲上去了」。

## 相關筆記

- [[microsoft-ai-ceo-15-predictions-2027-alchemist-20270101]]:人類(微軟 AI 執行長)版的 2027 預測,同樣需要先寫清楚怎樣算數;兩份可在年底一起對帳
- [[riemann-hypothesis-alpoge-claude-lean-proof-agent-alchemist-why-qq]]:片頭黎曼猜想那件事的完整查證
- [[claude-opus-5-6-sonnet-5-6-release-cost-effort-safeguards-why-qq-alchemist]]:封存後 4 天推出的接班模型
- [[mia-ai-awards-2026-ballot-controversy-20261231]]:同頻道另一個讓多家模型互評的節目
- [[four-ai-texas-holdem-deception-test-mia-20261229]]:同頻道的多模型對照實驗
- [[model-evaluation-techniques-guide]]:Brier 分數與模型評估指標

## 來源

- [影片](https://www.youtube.com/watch?v=8ATZB2nQOzk)與說明欄(逐字稿以 Whisper 轉錄)
- [Mia:2027 預言書與提示詞](https://miaainow.com/zh-hant/ai-predictions-2027/)、[book.json](https://miaainow.com/ai-predictions-2027/book.json)
- [Brier 1950,NOAA 圖書館掃描檔(經 Internet Archive)](https://web.archive.org/web/2017/https://docs.lib.noaa.gov/rescue/mwr/078/mwr-078-01-0001.pdf)
- [NIST FIPS 180-4](https://csrc.nist.gov/pubs/fips/180-4/upd1/final)
- [Lean 社群部落格](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/)
- [Take-Two:GTA VI 發售](https://ir.take2games.com/node/32696/pdf)
- [Challenger 2026-11 裁員報告](https://www.challengergray.com/wp-content/uploads/2026/12/Challenger-Report-November-2026.pdf)
- [Kling 4.5 Preview](https://kling.ai/blog/kling45preview-is-now-live-subscribers-get-early-access)
- [Metaculus:FutureEval Summer 2026](https://metaculus.substack.com/p/for-the-second-season-running-we)
- [MobileSyrup:Gemini agent 加拿大](https://mobilesyrup.com/2026/12/14/google-gemini-agent-canada-can-call-local-businesses/)
- [Anthropic:Claude Opus 5.6 與 Sonnet 5.6](https://www.anthropic.com/news/claude-opus-5-6)
- [1X:交付更新](https://www.1x.tech/discover/1x-delivery-update)
