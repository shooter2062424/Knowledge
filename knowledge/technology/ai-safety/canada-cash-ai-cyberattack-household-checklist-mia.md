# 加拿大叫全民備現金防 AI 網攻:政府清單與威脅評估到底寫了什麼(Mia + 一手來源核實)

> **頻道:** Mia 码上 AI。**影片:** 〈[加拿大叫全民备现金防 AI 攻击，政府到底知道什么](https://www.youtube.com/watch?v=oSbMNPbNR70)〉,2026-12-26,15 分 22 秒。
> **逐字稿:** 無字幕,CPU 版 Whisper 轉錄,非官方字幕;沒有看畫面。**整理日期:** 2026-12-27。
> ⚠️ 說明欄有頻道會員連結(自家收費)與自家網站 `miaainow.com`(可列印的家庭卡與清單中譯)。

## 重點整理

1. 12/15 加拿大網路安全中心發布兩份東西:兩頁的「數位中斷清單」與《國家網路威脅評估 2027-2028》。
2. 清單大多是一般防災,只有一處點名 AI:**AI 會讓詐騙與假訊息更像真的**。AI 網攻的分析在那份長評估裡。
3. 清單發出後,部分分行的小鈔被領光。沒有駭客,是大家同時做同一件事。
4. 評估自己警告:**搶著修補漏洞,本身就可能造成服務中斷**。
5. 存款保險只管銀行倒閉(含因網攻倒閉);單一帳戶被盜要找銀行。
6. 零成本的三件事:抄下電話、約好碰頭地點、約一句家庭暗號。

```mermaid
flowchart TD
    A["數位中斷的來源"] --> B["AI 加速的網攻"]
    A --> C["自己改壞設定<br/>或搶修補漏洞"]
    A --> D["停電、天災"]
    B --> E["付不了款、打不通電話"]
    C --> E
    D --> E
    E --> F["小額現金、紙本電話<br/>集合點、家庭暗號"]
```

## 1. 清單寫了什麼([1:00](https://www.youtube.com/watch?v=oSbMNPbNR70&t=50s))

✅ 讀了官方 [Digital disruption checklist](https://www.cyber.gc.ca/en/guidance/digital-disruption-checklist)(頁面日期 2026-12-15):

| 類別 | 代表項目 |
|---|---|
| 技術 | 強密碼、密碼管理器、MFA、自動更新、離線加密備份並測試還原 |
| 財務 | 不只一種付款方式、少量小面額現金、紙本帳戶與保單資訊 |
| 家庭 | 外地聯絡人、手寫重要電話、約定集合點與回報時間、醫療器材與冷藏藥備案 |
| 紀錄 | 紙本緊急聯絡、病歷、地圖 |
| 防詐 | 家庭暗號、向官方來源查證、不因突來要求給密碼或 MFA 碼 |
| 物資 | 至少 72 小時 |

一條容易漏掉但很實用的:**付款看起來失敗時不要馬上重付**,先記下細節,走官方管道確認。

主播稱這套防災建議已有十多年([4:00](https://www.youtube.com/watch?v=oSbMNPbNR70&t=230s))是引總理卡尼的說法,未能核實。

![畫面:加拿大政府兩頁的數位中斷清單](assets/canada-cash-ai-cyberattack-household-checklist-mia/checklist.jpg)

*畫面:加拿大政府兩頁的數位中斷清單(1:09)。*

## 2. 小鈔為什麼沒了([2:06](https://www.youtube.com/watch?v=oSbMNPbNR70&t=116s))

✅ [Global News](https://globalnews.ca/news/12205141/canada-bank-withdrawal-advice/):部分分行領光或限制提領,特別是 5 元與 10 元;消息人士稱銀行事前只得到有限的通知。✅ [BNN Bloomberg(CP24)](https://www.cp24.com/news/money/2026/12/23/warnings-of-cyber-disruptions-spur-demand-for-small-bills-at-canadian-atms/):央行稱庫存足以應付;流通鈔券到 12/16 比 11 月初增 1.5%,聖誕節前本來也會增加。

概念補充:**現金短缺不等於擠兌失敗**。分行只放著按平常需求預估的鈔量,補貨要時間;存款仍在,刷卡照常。小鈔特別快用完,因為大家照建議只要小面額。

影片開頭「20 元只剩 7 張」的大叔,以及「六大銀行都沒回答記者」未能核實。央行行長 Macklem 12/15 呼籲留些現金:官方講稿 PDF 回 403,只有媒體轉述(搜尋摘要層級)。

## 3. 那份長報告([4:39](https://www.youtube.com/watch?v=oSbMNPbNR70&t=269s))

✅ 讀了 [National Cyber Threat Assessment 2027-2028](https://www.cyber.gc.ca/en/guidance/national-cyber-threat-assessment-2027-2028) 相關段落。

### 3.1 台灣案例

- 評估寫:2026 年 7 月,疑似與中國有關的攻擊者用多個自主 agent 攻擊台灣政府系統(含核安與能源單位),至少 85 個帳號、2,500 多筆人事資料據報遭入侵。
- 細節出自資安公司 Dream 的研究,[The Register](https://www.theregister.com/a/5287055) 轉述:7/1 到 7/4、最多 8 個子 agent、驗證碼 100% 解開、用員工編號推測常見密碼。[Taipei Times](https://www.taipeitimes.com/News/front/archives/2026/08/14/2003862463) 載數位部確認有 AI 輔助的入侵,來自境外。歸屬中國是研究者依文件語言的推斷。

概念補充:**密碼噴灑(password spraying)**是拿少數幾個常見或可推測的密碼去試很多帳號,每個帳號嘗試次數少,不易觸發鎖定。對策是 MFA、禁用可由個資推出的密碼、偵測跨帳號的失敗登入。CAPTCHA 已不能當作擋自動化的防線。

### 3.2 漏洞數量與修補風險([5:44](https://www.youtube.com/watch?v=oSbMNPbNR70&t=334s))

- ✅ 評估的圖表:CVE 2025 年 36,580 個,2026 年 92,450 個。
- ✅ 網路安全中心主管的序言寫明:為了防 AI 利用而急著修補,本身可能造成停機或重要服務中斷;同時強調防釣魚的 MFA、及時修補、安全設定、測試過的備份與日誌仍然有效。
- ✅ 加拿大至今沒有發生高衝擊的工控(ICS/OT)事件,但威脅上升。

![畫面:評估報告裡的漏洞統計圖](assets/canada-cash-ai-cyberattack-household-checklist-mia/vuln-chart.jpg)

*畫面:評估報告裡的漏洞統計圖(5:45)。*

## 4. 沒有駭客的大斷網:Rogers 2022([6:46](https://www.youtube.com/watch?v=oSbMNPbNR70&t=396s))

✅ 依 CRTC 委託的 Xona Partners 報告摘要的[媒體整理](https://www.iphoneincanada.ca/2024/07/05/2022-rogers-outage-14-hours-find-root-cause-crtc/)(CRTC 原頁回 403):

- 2022-07-08 起超過 26 小時,影響 1,200 多萬用戶,部分簽帳與信用卡網路跟著停。
- 原因:分階段升級的第六階段,員工為清理設定**移除了分發路由器的存取控制清單過濾器**,大量路由資訊灌進核心路由器使其當機。
- 這項變更原本評為高風險,因前面階段順利而**降為低風險**,檢查因此放鬆。
- 員工自己也用 Rogers,得送其他業者的 SIM 卡才能互相聯絡;14 小時才找到根因。

概念補充:**路由過濾器**限制一台路由器接收或轉發哪些網段;拿掉後,下游可能收到遠超過容量的路由表。教訓有二:變更風險不因前幾步成功而下降;**管理與應變通道要獨立於被修改的系統**。

## 5. 被盜了誰賠([9:50](https://www.youtube.com/watch?v=oSbMNPbNR70&t=580s))

- ✅ CDIC 12/17 貼文:不承保詐欺、竊盜(含網攻)造成的存款損失;12/20 執行長道歉並說明,若會員機構因網攻無法履行義務,合格存款仍受保障([iPhoneInCanada 整理](https://www.iphoneincanada.ca/2026/12/21/cdic-cyberattack-deposit-apology/))。
- ✅ [CDIC](https://www.cdic.ca/depositors/whats-covered/):每家會員機構、每一承保類別上限 10 萬加幣。
- 銀行還在、只有你的帳戶被盜:依銀行政策與相關法規向銀行主張。台灣是另一套制度,不能套用。

## 6. 家裡怎麼備([10:19](https://www.youtube.com/watch?v=oSbMNPbNR70&t=609s))

- **收音機。** ✅ 2025-04-28 西班牙大停電,[加泰隆尼亞通訊社](https://www.catalannews.com/society-science/item/power-outage-in-pyreneean-town-analogue-radios-sold-out-candles-and-solar-powered-batteries-sales-up)記載庇里牛斯山城一家店不到一小時收音機全部售完。影片「一天賣 70 多台」未能核實。
- **現金多少。** ✅ 荷蘭支付系統全國論壇建議成人 70 歐元、兒童 30 歐元,撐 72 小時,含硬幣與小鈔,可用找零慢慢存([NL Times](https://nltimes.nl/2025/05/20/residents-advised-least-eu70-cash-case-digital-payment-system-failures))。四口之家 2 大 2 小是 200 歐元,影片換算約台幣 7,000(匯率未核)。
- **電話。** 抄三個放錢包([11:55](https://www.youtube.com/watch?v=oSbMNPbNR70&t=705s))。

## 7. 假聲音詐騙與家庭暗號([12:22](https://www.youtube.com/watch?v=oSbMNPbNR70&t=732s))

✅ [ABC7](https://abc7news.com/post/bay-area-mom-thousands-scammers-use-ai-mimic-daughters-voice-fake-kidnapping-part-growing-trend/19154381/):加州 Martinez 一位母親 2026 年 5 月接到仿女兒哭聲的假綁架電話,五小時內匯出 5,400 美元;女兒當時在上班。

暗號的道理:聲音可以仿,**只在面對面約過的詞**仿不到。約法:當面說、不發群組、不寫下來、不用生日或寵物名、越無厘頭越好([13:19](https://www.youtube.com/watch?v=oSbMNPbNR70&t=789s))。平常先掛掉、用自己存的號碼回撥;斷網時回撥不通,暗號才是備援。

主播的整體解讀是「AI 不必打進來,只要大家急了就會自己把東西弄壞」。這是評論,不是評估報告的結論;報告同時記載了實際的 AI 攻擊。

![畫面:家庭暗號不要用群組裡講過的詞、生日、寵物名](assets/canada-cash-ai-cyberattack-household-checklist-mia/code-word.jpg)

*畫面:家庭暗號不要用群組裡講過的詞、生日、寵物名(14:13)。*

## 應用案例

**案例一:一張錢包卡。** 卡片寫:三個電話、外地聯絡人、集合點 A(家附近)與 B(區外)、現金放哪。**暗號不寫。**

**案例二:斷網時接到借手機打來的求助。** 問暗號;答不出來就不匯款,改找第二位家人確認。

**案例三:停電或支付系統異常時刷卡失敗。** 記下時間、金額、商家,不立刻重刷;恢復後先查帳再決定,避免重複扣款。

**案例四:自己家或小公司改路由器、NAS 設定。** 先匯出設定檔;確認網路掛掉時還能從哪裡登入(實體接線、手機熱點);前面幾步順利也照原本的檢查清單做完。

**案例五:讀政府或公司公告。** 問三件事:叫我做什麼、哪些是新的、有沒有要緊但新聞沒提的一句;每項要求附原文與頁碼再自己對照。

## 附錄:查證紀錄

| 主張 | 影片時間 | 來源 | 結果 |
|---|---|---|---|
| 12/15 清單、兩頁、72 小時、暗號 | [0:59](https://www.youtube.com/watch?v=oSbMNPbNR70&t=49s) | cyber.gc.ca | ✅ |
| 清單只有一格提到 AI | [3:45](https://www.youtube.com/watch?v=oSbMNPbNR70&t=215s) | 同上 | ✅;「共 40 格」未逐格計數 |
| 評估正文 AI 出現 168 次 | [4:30](https://www.youtube.com/watch?v=oSbMNPbNR70&t=260s) | 主播計數 | ❓ 未重算 |
| 台灣案例 | [4:45](https://www.youtube.com/watch?v=oSbMNPbNR70&t=275s) | 評估、The Register、Taipei Times | ✅ 歸屬為推斷 |
| CVE 3.6 萬到 9.2 萬 | [5:53](https://www.youtube.com/watch?v=oSbMNPbNR70&t=343s) | 評估圖表 | ✅ |
| Rogers 中斷 | [6:55](https://www.youtube.com/watch?v=oSbMNPbNR70&t=405s) | Xona 摘要的媒體整理 | ✅ 二手 |
| The Weeknd 演唱會取消 | [7:08](https://www.youtube.com/watch?v=oSbMNPbNR70&t=418s) | CBC 等(搜尋摘要) | 🔶 |
| 分行小鈔領光 | [8:52](https://www.youtube.com/watch?v=oSbMNPbNR70&t=522s) | Global News | ✅ |
| 存保範圍與道歉 | [10:16](https://www.youtube.com/watch?v=oSbMNPbNR70&t=606s) | CDIC、媒體 | ✅ |
| 荷蘭 70 / 30 歐元 | [11:22](https://www.youtube.com/watch?v=oSbMNPbNR70&t=672s) | NL Times | ✅ 二手;DNB 頁回 403 |
| 西班牙收音機 | [10:56](https://www.youtube.com/watch?v=oSbMNPbNR70&t=646s) | Catalan News | ✅;70 台 ❓ |
| 假綁架電話 5,400 美元 | [12:27](https://www.youtube.com/watch?v=oSbMNPbNR70&t=737s) | ABC7 | ✅ |

**字幕還原:** 公鸡 = 攻擊;丁丸炉 = 丁烷爐;煤断电 = 沒斷電(推定);收银机(指廣播那幾處)= 收音機;超三个 = 抄三個;慢慢拍 = 慢半拍(推定)。

## 相關筆記

- [[ai-insiders-doomsday-prep-blackout-coordination-mia]] — 同頻道:做 AI 的人囤什麼,暗號與回撥
- [[anthropic-threat-intelligence-2026-09]] — AI 用於網攻與詐騙的實例
- [[opencode-console-breach-guardrail-asymmetry]] — 攻防不對稱
- [[vibe-coding-security-threat-modeling]] — 把威脅列清楚再決定防什麼
- [[ai-morning-news-weekly-2026-12-21-to-12-22-mia]] — 同週日報:攻擊者的 agent、各州因網攻宣布緊急狀態

## 來源

- 影片:https://www.youtube.com/watch?v=oSbMNPbNR70
- https://www.cyber.gc.ca/en/guidance/digital-disruption-checklist
- https://www.cyber.gc.ca/en/guidance/national-cyber-threat-assessment-2027-2028
- https://globalnews.ca/news/12205141/canada-bank-withdrawal-advice/
- https://www.cp24.com/news/money/2026/12/23/warnings-of-cyber-disruptions-spur-demand-for-small-bills-at-canadian-atms/
- https://www.theregister.com/a/5287055
- https://www.taipeitimes.com/News/front/archives/2026/08/14/2003862463
- https://www.iphoneincanada.ca/2024/07/05/2022-rogers-outage-14-hours-find-root-cause-crtc/
- https://www.iphoneincanada.ca/2026/12/21/cdic-cyberattack-deposit-apology/
- https://www.cdic.ca/depositors/whats-covered/
- https://www.catalannews.com/society-science/item/power-outage-in-pyreneean-town-analogue-radios-sold-out-candles-and-solar-powered-batteries-sales-up
- https://nltimes.nl/2025/05/20/residents-advised-least-eu70-cash-case-digital-payment-system-failures
- https://abc7news.com/post/bay-area-mom-thousands-scammers-use-ai-mimic-daughters-voice-fake-kidnapping-part-growing-trend/19154381/
