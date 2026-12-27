# 做 AI 的人在囤什麼:末日備品清單裡,哪些值得抄(Mia + 一手來源核實)

> **頻道:** Mia 码上 AI。**影片:** 〈[前 OpenAI 研究員花 15 萬美元買礦井,只為躲 AI](https://www.youtube.com/watch?v=H7KhJuHSYJs)〉,2026-12-25,12 分 44 秒。
> **逐字稿:** 無字幕,CPU 版 Whisper 轉錄,非官方字幕;沒有看畫面。**整理日期:** 2026-12-26。
> ⚠️ 說明欄有頻道會員連結(自家收費)與自家網站 `miaainow.com`(備貨提示詞頁)。片中提到的充氣罩、求生電腦是商品,本筆記不推薦。
> ⚠️ 立場揭露:本筆記由 Claude 模型整理,多處涉及開發者 Anthropic 與其員工。
> ⚠️ 片名的「15 萬美元礦井」與 Anthropic 員工的地下室、弓箭等情節,出自付費的 The Information 報導,**本篇未讀,全部未能核實**。

## 重點整理

1. 影片的方法是「不聽他們說什麼,只看購物清單」:停電、病毒、離線電腦、槍、礦井五類。
2. 清單裡**沒有一樣能防失控的超級 AI**;真正對得上的風險是停電、網路攻擊、詐騙這些平常事。
3. 值得抄的是政府本來就建議的:水、糧、手電筒、現金、寵物用品,台灣手冊查得到。
4. 多一招不花錢的:**跟家人約一個暗號**,並且掛掉電話、用自己存的號碼打回去。
5. 「大家一起暫停」是協調問題:沒有人願意單方面先停。

```mermaid
flowchart TD
    A["擔心什麼"] --> B["長時間停電或斷網"]
    A --> C["生物風險"]
    A --> D["語音詐騙"]
    A --> E["失控超級 AI"]
    B --> F["水、糧、電、現金:值得做"]
    C --> G["口罩與通風:留意商品宣稱"]
    D --> H["暗號加回撥:零成本"]
    E --> I["個人備品幫不上<br/>屬於政策與協調問題"]
```

## 1. 他們真怕還是在打廣告([1:01](https://www.youtube.com/watch?v=H7KhJuHSYJs&t=51s))

影片引 [Palisade Research《From Inside AI》](https://frominside.ai/)訪談。頁面列四位受訪者:Mary Phuong(Google DeepMind 在職)、Jeffrey Ladish(曾任 Anthropic)、Jeremy Schlatter(曾任 OpenAI)、Tao Lin(Anthropic 在職),影片以 CC BY 4.0 釋出。

- ✅ Phuong:「你就是該懷疑我說的話,因為實驗室付我薪水。」
- ✅ Schlatter:有些同事認為自己的工作可能直接導致所有人死亡。
- 🔶 「你們是該生我的氣……反正我們住在泡泡裡」([9:51](https://www.youtube.com/watch?v=H7KhJuHSYJs&t=581s))影片歸給一位在職 Anthropic 員工,頁面摘錄沒有這句(訪談全片未看),未能核實。

概念補充:**利益衝突下的證詞怎麼讀**。說話者領公司薪水,宣稱「我們的東西很危險」可能同時是警告和行銷。比較有訊號的是付出代價的行為(離職、花錢、放棄收入),但行為只能證明**他相信**,不能證明他**說對了**。Palisade 本身是做 AI 風險倡議的機構,選訪對象也要算進去。

## 2. 第一張訂單:停電([1:54](https://www.youtube.com/watch?v=H7KhJuHSYJs&t=104s))

**Black sky(黑天空)**:影片說是圈內稱呼。[EIS Council](https://eiscouncil.org/black-sky/) 的定義是讓多個地區的關鍵基礎設施長時間嚴重失能的災難事件,起因包括網攻、地磁風暴、大地震、大流行(搜尋摘要)。電一停,水泵、提款機、刷卡、冷藏一起停,這是連鎖失效。

### 2.1 法國超市冷櫃(影片:[2:32](https://www.youtube.com/watch?v=H7KhJuHSYJs&t=142s))

- ✅ [半島電視台 2026-10-13](https://aljazeera.com/news/2026/10/13/unprecedented-cyberattack-hits-french-supermarkets-causing-food-losses):攻擊者遠端觸發強制除霜,冷櫃最高到 50°C;Intermarché / Netto 至少 300 家,加上 Cooperative U 100 多家、Carrefour 80 家;系統是 Danfoss 控制器的舊韌體,且能從網際網路連到。影片的「最多 700 家」與法國財長在國會的說法相符(搜尋摘要)。
- 「密碼是當天日期」:✅ 漏洞確實存在,⚠️ 是否就是這次用的手法未證實。[Claroty Team82](https://blog.claroty.com/team82/research/freeze-the-controller-defrost-the-food-uncovering-vulnerabilities-in-danfoss-refrigeration-controllers) 發現 Danfoss AK-SM 8xxA 有隱藏登入路徑「code of the day」,密碼**只由裝置目前日期推算**(CVE-2025-41450,[CISA 公告](https://www.cisa.gov/news-events/ics-advisories/icsa-25-140-03),4.2 版修復)。精確說法是「可由日期算出的後門式密碼」,不是日期字串本身。

概念補充:這是 **OT(營運技術)** 安全的典型問題:控制冷櫃、水泵的設備壽命長、很少更新,接上網路後,舊的維修捷徑就變成入口。跟 AI 超級智能無關。

### 2.2 「人類只剩 60 天」([2:52](https://www.youtube.com/watch?v=H7KhJuHSYJs&t=162s))

✅ [Fortune 2026-12-10](https://fortune.com/2026/12/10/microsoft-brad-smith-interview-ai-safety-accident-risk/):微軟總裁 Brad Smith 說最可能的近期 AI 事故是關鍵基礎設施(供水、食物鏈、電網)的網路中斷,約兩個月內可能發生。他並主張把注意力放在眼前威脅而非遙遠的滅絕情境。影片的更正正確。

![畫面:冰櫃控制器用預設帳密登入的示意動畫](assets/ai-insiders-doomsday-prep-blackout-coordination-mia/default-password.jpg)

*畫面:冰櫃控制器用預設帳密登入的示意動畫(2:51)。*

## 3. 第二張訂單:病毒([3:19](https://www.youtube.com/watch?v=H7KhJuHSYJs&t=189s))

- **紫外線消毒燈。** 影片沒講危險:傳統 254 nm 燈直接照射會傷皮膚和眼睛,[一篇比較研究](https://pmc.ncbi.nlm.nih.gov/articles/PMC5552051/)寫它有致癌與白內障風險,所以通常不在有人的房間直照。同篇的 222 nm「遠紫外線」在皮膚模型與小鼠上沒有明顯 DNA 損傷,但該研究沒有測眼睛安全、小鼠樣本很小。**把消毒燈當禮物前,先確認波長、安裝方式與是否能在有人時開。**
- **充氣正壓罩。** ✅ [Fønix 官網](https://www.fonixfuture.com/):占地 5×4 公尺,頁面沒列價格,寫明濾網等級不等於整個空間的實測效能、不作防護保證、測試證據尚待提供。影片的「5 萬美元」未能核實。概念:**正壓**是讓內部氣壓略高,空氣只往外漏,進氣都經過濾網;是否成立要看整體氣密實測,不是濾網標籤。
- 影片說怕的是 AI 協助設計病原([3:55](https://www.youtube.com/watch?v=H7KhJuHSYJs&t=225s))。這是各實驗室安全框架列管的風險類別(例:[[openai-voyager-gpt-ada-one-engineer-70-agents-linghu]] 記載 GPT-Ada 系統卡把生化能力評為 High)。

## 4. 第三張訂單:斷網電腦([4:07](https://www.youtube.com/watch?v=H7KhJuHSYJs&t=237s))

✅ [darkbook.ai](https://darkbook.ai/):3,795 美元,實體拔除 Wi-Fi、藍牙與行動網路;含本機模型、2 TB 離線資料(含維基百科)、230 Wh 電源、110 W 太陽能板、法拉第袋;缺貨,需等約六週。

概念補充:

- **Air gap(實體隔離)**:沒有任何網路介面,遠端攻擊沒有路徑;但隨身碟、供應鏈、有人實體接觸仍是路徑。
- **法拉第袋**:導電外層擋住電磁訊號,用途是防訊號進出與部分電磁脈衝。
- 影片的重點成立:離線維基與本機模型都能免費自備([[llm-quantization-q4-q8-gguf-qat-explained-mia]]),付費買到的主要是整合與電源。本機小模型在急救、用藥上的答案不可直接照做。

影片另問 Claude「你造反時我該囤什麼」([4:41](https://www.youtube.com/watch?v=H7KhJuHSYJs&t=271s))。主播[頁面](https://miaainow.com/ai-insiders-doomsday-mine/)附四次回答的整理:離線備份、限制 AI 權限、一點現金、家庭暗號、保留自己判斷。這是模型的一般建議,**不是它對自身行為的保證**(它自己也這麼說)。

![畫面:售價 3795 美元的斷網求生電腦](assets/ai-insiders-doomsday-prep-blackout-coordination-mia/darkbook.jpg)

*畫面:售價 3795 美元的斷網求生電腦(4:08)。*

## 5. 第四、五張訂單:槍與礦井([5:21](https://www.youtube.com/watch?v=H7KhJuHSYJs&t=311s)、[6:35](https://www.youtube.com/watch?v=H7KhJuHSYJs&t=385s))

- 槍要防的不是 AI,而是影片引顧問所說的「失業後憤怒的人」(出自付費報導,未能核實)。
- 「機器挖礦造零件、零件再造機器」是**自我維持的工業循環**假設,一旦成立就不需要人力;這是情境推測,不是現況。
- ✅ 廢礦危險([美國土地管理局](https://www.blm.gov/programs/aml-environmental-cleanup/aml/dangers)):積水溺斃(官方列為首要死因,影片沒提)、墜井、坍塌、遺留炸藥、無味的毒氣與缺氧、迷路。
- ✅ Ilya Sutskever 2023 年夏天「發布 AGI 前我們一定會先蓋地堡,進不進去自願」,出自 Karen Hao《Empire of AI》(The Atlantic 節錄;本篇讀到的是[轉引摘要](https://slashdot.org/story/25/05/17/1925212/is-the-altruistic-openai-gone),原文未讀)。
- ❓ Aaron Scher「失控超級 AI 下躲地堡一樣活不了」:未能核實。

## 6. 零元商品:大家一起停([8:46](https://www.youtube.com/watch?v=H7KhJuHSYJs&t=516s))

🔶 Dario Amodei 的公開立場(多家媒體轉述,搜尋摘要層級):不主張 Anthropic 或美國單方面暫停,但支持**全球性、可查核、包含中國**的暫停,並認為可能性很低。影片說 Altman、Musk 表示同意,只查到標題級報導;「當晚股價掉約 3%」未能核實。

概念補充:**協調問題**。每個參與者都偏好「大家一起停」,但更怕「只有我停」,結果沒人停。要解開通常需要三件事:可查核(看得到別人有沒有停,例如算力與訓練申報)、可執行(違反有代價)、同時生效(條件式承諾,達到門檻才一起啟動)。影片的「團購少一人不發貨」就是條件式承諾,差別是現實裡沒有平台替大家收款與驗貨。

「就算我不做,也會有更粗心的人做」([10:07](https://www.youtube.com/watch?v=H7KhJuHSYJs&t=597s))是同一結構的個人版:單獨成立,人人這樣想就沒有任何人退出。

![畫面:Dario Amodei 談暫停條件的貼文](assets/ai-insiders-doomsday-prep-blackout-coordination-mia/amodei-pause.jpg)

*畫面:Dario Amodei 談暫停條件的貼文(9:14)。*

## 7. 該抄哪一張([11:12](https://www.youtube.com/watch?v=H7KhJuHSYJs&t=662s))

✅ 台灣《[當危機來臨時:全民安全指引](https://prepare.mnd.gov.tw/)》PDF(本篇已下載檢索):居家儲備列每人每日至少 3 公升飲用水、乾糧罐頭、衛生紙、寵物食品與排泄用品、手電筒與電池;緊急避難包列少量現金、收音機、寵物糧食與牽繩。影片「連廁紙和寵物口糧都寫了」正確。

✅ 宣導片:〈[Walt Builds a Family Fallout Shelter](https://archive.org/details/202522_Walt_Builds_a_Family_Fallout_Shelter)〉(1960)的贊助者是 **美國混凝土砌塊協會(National Concrete Masonry Association)** 與民防動員署。影片「水泥磚協會出錢」正確,但漏了政府單位。

✅ 家人暗號:[FTC](https://consumer.ftc.gov/scams/family-emergency-scams) 建議先停一下、掛斷、用**你本來就知道的號碼**打回去;聲音像不代表是本人。暗號是常見的民間與地方機關建議,和回撥搭配使用。

## 應用案例

**案例一:一個晚上做完家庭盤點(四口加一貓)。**

| 項目 | 數量算法 | 今晚做 |
|---|---|---|
| 飲用水 | 4 人 × 3 公升 × 3 天 = 36 公升起 | 清點現有瓶裝水 |
| 貓 | 同樣天數的飼料、貓砂、外出籠 | 寫下到期日 |
| 電 | 手電筒、行動電源、電池 | 充飽、試開 |
| 錢 | 小額紙鈔與硬幣 | 放固定位置 |
| 暗號 | 一個不在社群上出現過的詞 | 晚餐時約好 |

**案例二:接到「媽,我出事了,快匯款」。** 問暗號;不管答不答得出來都掛斷,打通訊錄裡原本的號碼;打不通就找第二個家人確認,期間不匯款。

**案例三:看到末日相關商品頁。** 找三行字:有沒有整機實測、有沒有保證條款、免費替代是什麼。影片的兩個例子,一個寫明不保證防護,一個的主要內容(離線資料、本機模型)可以自備。

**案例四:公司裡有冷藏、空調、門禁控制器。** 查型號的 CISA 公告與韌體版本;管理介面不要直接開在網際網路上;改掉預設帳密。

## 附錄:查證紀錄

| 說法 | 判定 | 說明 |
|---|---|---|
| 前 OpenAI 研究員 15 萬美元買礦井;Anthropic 員工囤貨 | ❓ 未能核實 | The Information 付費牆 |
| 舊金山一棟房可買 15 座礦井 | ❓ 未能核實 | 未查房價與礦井價格 |
| Phuong「該懷疑我」 | ✅ 已核實 | frominside.ai |
| 法國最多 700 家超市冷櫃被改除霜 | ✅ 出處核實 | 各家加總與估計不一 |
| 密碼是當天日期 | ⚠️ 需修正 | 由日期推算的每日碼;與本次攻擊的關聯未證實 |
| Smith 的 60 天 | ✅ 已核實 | 約兩個月、基礎設施中斷 |
| 充氣罩 5 萬美元 | ❓ 未能核實 | 官網未標價;不保證字樣已核實 |
| 求生電腦 3,795 美元、缺貨六週 | ✅ 已核實 | 官網 |
| 廢礦危險 | ✅ 已核實 | BLM |
| 地堡發言 | ✅ 出處核實(轉引) | 原文未讀 |
| Amodei、Altman、Musk 表態 | 🔶 部分核實 | 搜尋摘要;股價 3% 未核實 |
| 台灣手冊含衛生紙、寵物糧食 | ✅ 已核實 | PDF 檢索 |
| 1960 年影片贊助者 | ✅ 已核實 | archive.org 條目 |

**字幕還原:** 「針到了」= 真到了;「愛事的」= 礙事的;「地宝」= 地堡;Aaron Sher = Aaron Scher(推定);「网里重了说」= 往重了說;「貓殺」= 貓砂;「冊紙」= 廁紙。

## 相關筆記

- [[silent-earth-2027-agents-no-humans-left-autonomy-boundary-mia]] — 反過來的情境:人不在了,agent 會做什麼
- [[openai-eim1-agent-wedding-goal-drift-tiny-model-mia]] — 目前實際觀察到的 agent 越界長什麼樣
- [[rsi-recursive-self-improvement-anthropic]] — 暫停與自我改進的討論脈絡
- [[tailworm-tailscale-ssh-ai-coding-agent-boundary]] — 個人層級更實際的網路風險
- [[anthropic-threat-intelligence-2026-09]] — AI 被用於網攻與詐騙的實際案例
- [[ai-morning-news-weekly-2026-12-21-to-12-22-mia]] — 同週日報,含各州因網攻宣布緊急狀態
- [[canada-cash-ai-cyberattack-household-checklist-mia]] — 政府版清單:加拿大的數位中斷準備與威脅評估
- [[neuralink-first-patient-thread-retraction-prima-device-lifetime-rayz]]:腦機介面實況與植入物壽命

## 來源

- 影片:https://www.youtube.com/watch?v=H7KhJuHSYJs
- https://frominside.ai/
- https://eiscouncil.org/black-sky/
- https://aljazeera.com/news/2026/10/13/unprecedented-cyberattack-hits-french-supermarkets-causing-food-losses
- https://blog.claroty.com/team82/research/freeze-the-controller-defrost-the-food-uncovering-vulnerabilities-in-danfoss-refrigeration-controllers
- https://www.cisa.gov/news-events/ics-advisories/icsa-25-140-03
- https://fortune.com/2026/12/10/microsoft-brad-smith-interview-ai-safety-accident-risk/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC5552051/
- https://www.fonixfuture.com/
- https://darkbook.ai/
- https://www.blm.gov/programs/aml-environmental-cleanup/aml/dangers
- https://slashdot.org/story/25/05/17/1925212/is-the-altruistic-openai-gone
- https://prepare.mnd.gov.tw/
- https://archive.org/details/202522_Walt_Builds_a_Family_Fallout_Shelter
- https://consumer.ftc.gov/scams/family-emergency-scams
- https://miaainow.com/ai-insiders-doomsday-mine/
