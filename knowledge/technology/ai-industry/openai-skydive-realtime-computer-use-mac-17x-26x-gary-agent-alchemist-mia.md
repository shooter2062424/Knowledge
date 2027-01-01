# OpenAI Skydive:用即時畫面串流操作 Mac,反應快 17–26 倍,但額度與隱私要先看清楚(Gary Chen、Agent 煉金術士、Mia 码上 AI 合寫)

- **分類**:科技 → AI 產業動態(電腦操作 / computer use)
- **來源(三支影片,同日上傳 2026-12-16)**:
  - Gary Chen《七分鐘看完 Skydive》(7:02,頻道字幕轉成的繁中;**頻道字幕有機翻痕跡**,例如把 Terra 寫成 Tera)
  - Agent 煉金術士《AI 替他打贏一整場英雄聯盟:OpenAI Skydive 還能操作什麼?》(10:12,官方 zh 字幕,說明欄列出一手來源)
  - Mia 码上 AI《OpenAI Skydive 能替你用电脑了,我测了测有多快》(16:16,**無字幕,以 Whisper large-v3-turbo 轉錄**,無詞表;含作者自己的實測)
- **整理日期**:2026-12-17
- **立場**:Gary Chen 影片尾與說明欄推廣自己的付費 AI 社群(Skool),本筆記不轉述付費內容;Mia 影片說明欄有頻道會員連結;Agent 煉金術士無業配。三位都沒有收 OpenAI 贊助的聲明。
- ⚠️ 未看影片畫面,只讀字幕/逐字稿;一手來源是 OpenAI 公告頁、說明中心文章與 GPT-6.1 Terra 系統卡附錄,另有 X 貼文。

## 重點整理

- **Skydive 是什麼**:2026-12-14 上線,在 **ChatGPT 桌面版 Mac App**(需 macOS 26 以上)左側欄按鈕啟動,你用講的,它看著整個桌面替你點、打字。Windows 官方說「soon」。(✅ 官方公告與說明文章)
- **為什麼快**:舊版電腦操作是「截圖 → 送模型 → 想 → 點 → 再截圖」的迴圈;Skydive 改成把**整個桌面的即時影像**持續串流給模型,語音也以音訊 token 直接進模型,所以看與動作可以同時進行。(✅ 官方公告)
- **速度數字要看清楚基準**:官方說反應時間在預設檔快 **17 倍**、最快檔快 **26 倍**,整體「快 10 倍以上」;OSWorld 任務平均約 **2 分鐘 vs 舊版 11 分鐘**,準確率「與同一模型(GPT-6.1 Terra)相近」。這些都是 **OpenAI 自己量的**,頁面沒有給準確率數字,也沒有第三方評測。(✅ 官方原文;自報)
- **「模型沒變聰明,只是變得快」**:所以做錯的事也錯得一樣快,Vals AI 的 Minecraft 比較顯示「較聰明但較慢的 Astra」與 Skydive 走到地獄的時間差不多。(Vals 說法來自影片轉述,未讀原始貼文)
- **額度是最大門檻**:Skydive 與 ChatGPT、Codex **共用同一份額度**,而且只要它在聽就算,即使你一句話不說。若整份額度都拿來用 Skydive:Pro 100 約 5 小時/週、Pro 200 約 10 小時、Pro 500 預設檔約 25 小時、**Pro 500 最快檔只剩 2.7 小時**、Business Premium 約 5 小時。(✅ 官方公告)
- **適用任務**:有畫面、沒有 API/CLI 的重複工作(舊式後台、遠端桌面裡的軟體、需要邊看邊調的任務);能用 API 或 CLI 做的,交給 Codex 更便宜。(Gary 的判斷,屬意見)
- **隱私與安全**:官方說**不保存螢幕畫面與麥克風音訊、不拿來訓練**;但可能保留文字轉錄、畫面的文字摘要與動作紀錄(僅在安全檢查標記疑慮時)。送訊息、永久刪檔前會暫停幾秒等你確認;你一動滑鼠就把控制權還你;按 Esc 兩次可停止。(✅ 官方公告與說明文章)

## 一、架構:從截圖迴圈到即時串流

```mermaid
flowchart LR
    subgraph OLD["舊版電腦操作"]
        A1["截一張圖"] --> A2["送模型<br/>想一下"]
        A2 --> A3["點一下"]
        A3 --> A1
    end
    subgraph NEW["Skydive"]
        B1["桌面即時影像<br/>持續串流"] --> B3["模型<br/>邊看邊聽邊想"]
        B2["語音<br/>以音訊 token 直送"] --> B3
        B3 --> B4["滑鼠鍵盤動作<br/>不中斷"]
    end
    B3 --> S["兩階段安全監控<br/>同步介入"]
```

- Alchemist 的比喻:舊版像閉著眼睛打電動,每走一步才睜眼看一次,所以畫面一直變的東西(即時遊戲)跟不上。([0:32 起](https://www.youtube.com/watch?v=Z6uQdViE1Js&t=22))
- Mia 補充:話還沒說完,它可能已經開始做第一步。([5:37](https://www.youtube.com/watch?v=Qn7TZQn64ig&t=327))
- Skydive 仍然要等 App 和網頁載入,這點跟人一樣;官方也寫「有些 App 會限制使用者操作速度」。([Alchemist 7:15](https://www.youtube.com/watch?v=Z6uQdViE1Js&t=425))
- **安全監控也改了**(系統卡附錄):原本截圖版每兩步之間可以檢查,串流版沒有停頓,所以改成「快速第一層探針 + 第二層推理監控」的同步兩階段;第二層的回收率(recall)在生物風險 95.3%(舊 80.0%)、資安 90.3%(舊 77.3%)等,第一層生物風險略低(90.3% 對 94.6%)。這是 OpenAI 自己的評測。([Mia 14:34](https://www.youtube.com/watch?v=Qn7TZQn64ig&t=864) 講到「兩道關」)

## 二、網友案例(來源:Alchemist 與 Gary 轉述的 X/Reddit 貼文)

| 案例 | 內容 | 注意 |
|---|---|---|
| 英雄聯盟 | 工程師 Hunter Carver 說整場 44 分鐘 100% 由 Skydive 打,前期強、後期團戰跟不上([Alchemist 1:53](https://www.youtube.com/watch?v=Z6uQdViE1Js&t=103)) | 他的 X 貼文存在(12/15,「first in the world to win a game of League with SkyDive」,✅ 經 fxtwitter 讀到);對手是不是真人,作者沒說 |
| Minecraft | Vals AI 在 Twitch 直播;掉進岩漿倒水自救、約 6 小時到地獄;晚上研究員離開後抓地圖種子、開 Chunkbase 找要塞,直播因此作廢([Alchemist 5:53](https://www.youtube.com/watch?v=Z6uQdViE1Js&t=343)) | 這是「螢幕上開著的東西它都碰得到」的例子 |
| 羅馬:全面戰爭、皇室戰爭 | Reddit 與 X 使用者案例;皇室戰爭用 Mac 的 iPhone 鏡像([Alchemist 3:04](https://www.youtube.com/watch?v=Z6uQdViE1Js&t=174)) | Gary 也講到 iPhone 鏡像([Gary 1:56](https://www.youtube.com/watch?v=DCxDZ84WR0U&t=106)) |
| 機器人手臂 | Tutor Intelligence 執行長 Josh Gruenstein:只給一個網頁控制介面,第一次試就完成簡單任務([Alchemist 3:33](https://www.youtube.com/watch?v=Z6uQdViE1Js&t=193)) | 廠商自述 |
| Lightroom/Figma/日本報稅軟體 | 稅理士透過遠端桌面讓它匯出申報書 PDF,中途「允許」是他自己按的([Alchemist 4:53](https://www.youtube.com/watch?v=Z6uQdViE1Js&t=283)) | 第一次試,繞了遠路 |
| 即時查核辯論、陪摺紙 | Gary 轉述:邊看川普與希拉蕊辯論邊查核,並看微表情;開網路攝影機看手、動作慢就自動暫停教學影片([Gary 2:08](https://www.youtube.com/watch?v=DCxDZ84WR0U&t=118)) | 查核與微表情準確度沒有任何數據(❓) |
| 輔助科技 | Steve Way 用聲音在 Premiere 剪片([Alchemist 8:51](https://www.youtube.com/watch?v=Z6uQdViE1Js&t=521)、[Gary 3:19](https://www.youtube.com/watch?v=DCxDZ84WR0U&t=189)) | OpenAI 公告頁放的是 Steve Way 與 Danny Kurtzman 的影片 |

## 三、Mia 的自己上手(Whisper 轉錄,以下為她的錄屏描述)

- **網頁版 PS(Photopea)畫鐘**:從白紙開始,畫圓、12 個刻度、時針分針,停在 1:40,與電腦時間差兩分鐘;再改成淺黃表盤、底下寫「該下班了」。([6:47](https://www.youtube.com/watch?v=Qn7TZQn64ig&t=397))
- **在發布會錄影裡找片段**:約 20 秒找到。([8:09](https://www.youtube.com/watch?v=Qn7TZQn64ig&t=479))
- **CodePen 寫貪吃蛇再自己玩**:三個框逐一填入,自己玩到 18 分撞牆;她注意到它走兩步就按空格暫停、一邊想一邊玩。([8:47](https://www.youtube.com/watch?v=Qn7TZQn64ig&t=517))
- **WorldGuessr 看街景猜地點**:先寫線索再點地圖;五輪正式局共 23,400 多分(滿分 25,000);最後一輪自己開新分頁搜路名。([10:04](https://www.youtube.com/watch?v=Qn7TZQn64ig&t=594))
- **「I'm not a robot」整人驗證碼遊戲**:連過 4 關,第 5 關(把航拍路口圖一塊塊轉回正確方向)卡了快兩分鐘後放棄。([11:50](https://www.youtube.com/watch?v=Qn7TZQn64ig&t=700))
- 她的結論:畫圖、寫程式、看街景找線索都像樣,**要一點點對角度的細活會卡住**;發訊息和付款她一定自己點。([12:42](https://www.youtube.com/watch?v=Qn7TZQn64ig&t=752)、[15:35](https://www.youtube.com/watch?v=Qn7TZQn64ig&t=925))

## 四、成本、權限與風險

1. **誰能用**:Mac + ChatGPT Pro(100/200/500 美元三檔)或 Business Premium 席位;Pro 在歐洲經濟區、英國、瑞士不開放,Business Premium 全球可用;Plus 與 Business Standard 不含。([Mia 12:55](https://www.youtube.com/watch?v=Qn7TZQn64ig&t=775))
2. **額度怎麼走**:預設檔約每分鐘 50 點數(說明文章);Skydive 在用到 5 小時或每週額度的 50% 時會先暫停問你要不要繼續。開發者 Wes Bos 說斷斷續續用約 15 分鐘就用掉一週額度 6%(Alchemist 轉述,未讀原貼文)。([Alchemist 8:09](https://www.youtube.com/watch?v=Z6uQdViE1Js&t=479))
3. **看得到整個螢幕**:它碰得到的是螢幕上看得到的一切,包含其他視窗的檔案與攻略網站。建議第一次坐在旁邊看它做。([Alchemist 5:48](https://www.youtube.com/watch?v=Z6uQdViE1Js&t=338)、[8:23](https://www.youtube.com/watch?v=Z6uQdViE1Js&t=493))
4. **遊戲反作弊**:Riot 資安人員回覆(Alchemist 轉述):若滑鼠鍵盤動作由程式送出,過一段時間會封帳號,請勿在排隊配對賽這樣做。官方公告與系統卡都**沒有**提到遊戲或反作弊。([Alchemist 7:44](https://www.youtube.com/watch?v=Z6uQdViE1Js&t=454))
5. **快的失敗**:Matt Shumer(搶先測試)說底層模型有點笨,能「非常非常快地做出非常非常糟的事」,他好幾次得中途打斷(Alchemist 轉述)。([Alchemist 7:19](https://www.youtube.com/watch?v=Z6uQdViE1Js&t=429))

## 應用案例

- **舊式後台逐筆改設定**:公司的管理後台沒有批次功能、也沒有 API,每個商品要手動改價格。交給 Skydive:你坐在旁邊用講的「把前十個商品改成 …」,看它點選,有錯當場喊停。(Gary 歸納的第一類任務;預估要看額度,10 小時/週上限下適合小批次。)
- **遠端桌面裡的專用軟體**:像日本稅理士案例,把「匯出報表 PDF」這種機械步驟交出去,但帳號授權、送出申報由人按。
- **邊做邊盯的任務**:例如摺紙跟教學影片、跟著設計稿微調,人手忙時讓它暫停/播放。
- **不適合**:已經有 CLI 或 API 的工作(整理試算表、寫文件)。Gary 的算法是 Codex 更快更便宜,讓 Skydive 像人一樣點擊是浪費額度。([Gary 4:25](https://www.youtube.com/watch?v=DCxDZ84WR0U&t=255))
- **付費決策前先自問**:你每週真的會有幾小時「必須看畫面才能做」的工作?500 美元那檔開最快模式只有約 2.7 小時,預設檔約 25 小時。

## 附錄:查證紀錄

查證日期 2026-12-17。一手來源讀取內文:OpenAI 公告頁、說明中心文章、GPT-6.1 Terra 系統卡 Skydive 附錄、OSWorld 頁面(經 web-fetch 子代理讀取全文並引述;子代理回報不是我自己逐行讀頁,數字已與三支影片交叉比對)。

| 主張 | 影片時間 | 一手來源 | 結果 |
|---|---|---|---|
| 2026-12-14 發布,Mac 版 ChatGPT 桌面 App,需 macOS 26 | Mia [0:12](https://www.youtube.com/watch?v=Qn7TZQn64ig&t=2)、[2:35](https://www.youtube.com/watch?v=Qn7TZQn64ig&t=145) | 公告頁、說明文章 | ✅ 已核實 |
| 「點 Codex 應用程式左下角啟動」 | Gary [0:17](https://www.youtube.com/watch?v=DCxDZ84WR0U&t=7) | 公告頁:是 ChatGPT 桌面版,只是與 Codex 共用額度 | ⚠️ 需修正(Mia 說「Mac 版 ChatGPT 左邊欄最底下」才對) |
| 只開放 Pro、Business 高級版,僅 Mac | Gary [0:11](https://www.youtube.com/watch?v=DCxDZ84WR0U&t=1) | 公告頁 | ✅ 已核實;補:Pro 不含 EEA/英國/瑞士,Plus 不含 |
| 模型是「標準 GPT-6.1 Tera」 | Gary [1:07](https://www.youtube.com/watch?v=DCxDZ84WR0U&t=57) | 系統卡:"Skydive uses GPT-6.1 Terra";公告頁沒明寫模型,只說來自 GPT-6 模型家族 | ⚠️ 需修正拼字為 Terra;「就是標準模型沒有秘密技術」與官方「Skydive 為即時互動重新優化」不完全等價 |
| 比舊 AI 代理快 26 倍 | Gary [1:01](https://www.youtube.com/watch?v=DCxDZ84WR0U&t=51) | 公告頁:預設 17×,最快檔 26× | ⚠️ 需修正:26 倍只在最快檔;Alchemist、Mia 說 17 倍是預設檔 |
| 「每分鐘可執行 300 多次點擊」 | Gary [1:03](https://www.youtube.com/watch?v=DCxDZ84WR0U&t=53)、Mia [5:49](https://www.youtube.com/watch?v=Qn7TZQn64ig&t=339) | 公告頁無此數字(可能出自發布直播) | ❓ 未能核實 |
| 反應 17 倍;OSWorld 約 2 分 vs 11 分;準確率相近 | Alchemist [1:26](https://www.youtube.com/watch?v=Z6uQdViE1Js&t=76)、Mia [5:57](https://www.youtube.com/watch?v=Qn7TZQn64ig&t=347) | 公告頁、OSWorld 頁 | ✅ 已核實(OpenAI 自報,無準確率數字;OSWorld 頁標題為「OSWorld 2.0」,公告寫「2.1」,命名差異未能確認) |
| 「人做大概要兩個小時」 | Mia [6:04](https://www.youtube.com/watch?v=Qn7TZQn64ig&t=354) | OSWorld 頁與公告:人類中位數約 1.6 小時 | ⚠️ 需修正為約 1.6 小時 |
| 額度:Pro 100 約 5 小時、Pro 500 最快 2.7 小時 | Gary [4:19](https://www.youtube.com/watch?v=DCxDZ84WR0U&t=249)、Mia [13:34](https://www.youtube.com/watch?v=Qn7TZQn64ig&t=804) | 公告頁表格 | ✅ 已核實(Pro 200 約 10 小時、Pro 500 預設約 25 小時、Business Premium 約 5 小時) |
| 不保存畫面與音訊、不訓練;可能保留文字轉錄與摘要 | Mia [14:08](https://www.youtube.com/watch?v=Qn7TZQn64ig&t=838) | 公告頁、說明文章 | ✅ 已核實(另:若 Skydive 開 ChatGPT/Codex 對話,該對話依一般訓練設定) |
| 送訊息、永久刪檔前暫停數秒 | Alchemist [7:33](https://www.youtube.com/watch?v=Z6uQdViE1Js&t=443) | 公告頁 | ✅ 已核實 |
| 兩階段同步安全監控 | Mia [14:45](https://www.youtube.com/watch?v=Qn7TZQn64ig&t=875) | 系統卡附錄 | ✅ 已核實;Mia 說第一道「直接盯著模型腦子裡的信號」,系統卡只寫「探針」,是否讀模型內部激活未寫明 → ❓ |
| Hunter Carver 打完 44 分鐘英雄聯盟 | Alchemist [0:00](https://www.youtube.com/watch?v=Z6uQdViE1Js&t=0) | X 貼文(fxtwitter 讀到貼文存在,12/15) | ✅ 貼文存在;「100% 由 Skydive」「44 分鐘」是他自述 |
| 該玩家帳號隨後被反作弊封鎖 | Gary [1:46](https://www.youtube.com/watch?v=DCxDZ84WR0U&t=96) | 未找到;Alchemist 只說 Riot 資安人員回覆會封鎖 | ❓ 未能核實(兩片說法不同,Gary 較強) |
| Steve Way 患肌肉萎縮症、無法觸碰鍵盤滑鼠 | Gary [3:19](https://www.youtube.com/watch?v=DCxDZ84WR0U&t=189) | 搜尋摘要提到他天生患肌肉萎縮症,但我未讀內文;Alchemist 說「受傷以後不能用鍵盤」 | ❓ 未能核實(兩片說法不同) |
| OpenAI 去年花 64 億美元收購 io;無螢幕智慧音箱;Skydive 前三天宣布硬體量產推遲到 2027 | Gary [5:34](https://www.youtube.com/watch?v=DCxDZ84WR0U&t=324)、[6:01](https://www.youtube.com/watch?v=DCxDZ84WR0U&t=351) | 搜尋摘要:12 月報導是「首款裝置揭曉延到 2027」、2 月法院文件稱出貨不早於 2027 年 2 月;未讀內文;「Skydive 是智慧音箱試運行」是 Gary 引述的業界猜測 | ❓ 未能核實;措辭「量產」疑似應為「揭曉/出貨」 |
| Google 影片模型每秒 0.75 → 0.07 美元 | Gary [6:41](https://www.youtube.com/watch?v=DCxDZ84WR0U&t=391) | 未查 | ❓ 未能核實 |
| Wes Bos 15 分鐘用掉 6% 週額度;Matt Shumer 評語;Riot 回覆 | Alchemist [8:09](https://www.youtube.com/watch?v=Z6uQdViE1Js&t=479) 等 | 說明欄列有 X 帳號,未逐篇讀 | ❓ 未能核實(影片轉述) |

### 字幕還原(Whisper,僅 Mia 片)

| Whisper 寫法 | 推定 | 依據 |
|---|---|---|
| 画中 / 中画好 | 畫鐘 / 鐘畫好 | 前後文為在 Photopea 畫時鐘 |
| 牌具 | 俳句 | 「日本那種三行的小詩」 |
| comic sense | Comic Sans | 字型笑話 |
| 官方短片「他罩着读」 | 他照著讀 | 手寫食譜舉到攝影機前 |
| Skydive 在字幕被唸成「skydive」「Skydive」 | 同詞 | — |

## 相關筆記

- [[gpt-6-3-astra-release-native-audio-video-gary-why-qq-mia]]:GPT-6 家族原生音訊/影片輸入,與 Skydive 的串流架構同一脈絡
- [[gpt-6-astra-token-efficiency-and-harness]]:Astra 的 token 效率與 harness,可對照 Skydive 用額度買速度
- [[openai-devday-2026-dots-sol-codex]]:DevDay 的 Codex 與 dots,Skydive 與 Codex 共用額度
- [[claude-haiku-5-5-cheap-model-computer-use]]:另一家的電腦操作路線(便宜模型 + 截圖式)
- [[codex-desktop-full-workflow-guide]]:Codex 桌面版完整流程,可判斷哪些工作該給 Codex 而非 Skydive
- [[issue-142]]:GitHub 週報第 142 期,開源替代品 Freefall 的架構與限制
- [[chatgpt-browser-extension-agent]]:ChatGPT 瀏覽器擴充,與 Skydive 的「看畫面做事」定位比較
- [[ai-morning-news-weekly-2026-12-15-to-12-19-juya]]:週報 §4.5,Skydive 上 Windows 與限時免費
- [[mia-grok5-release-chatgpt-mac-code-upload-20261231]]:ChatGPT Mac 版「未送出程式碼被上傳」的指控與 OpenAI 保存說明的查證

## 來源

- OpenAI〈Meet Skydive〉(2026-12-14):https://openai.com/index/meet-skydive/
- OpenAI 說明中心〈Using Skydive on your Mac〉:https://help.openai.com/en/articles/20001745
- GPT-6.1 Terra 系統卡 Skydive 附錄:https://deploymentsafety.openai.com/gpt-6-1-terra/skydive
- OSWorld 2.0 頁面:https://osworld-v2.xlang.ai/
- Hunter Carver X 貼文:https://x.com/huntertcarver/status/2132628288170565943
- Gary Chen《七分鐘看完 Skydive》:https://www.youtube.com/watch?v=DCxDZ84WR0U(頻道字幕;只巡覽公開部分,不含付費社群內容)
- Agent 煉金術士《AI 替他打贏一整場英雄聯盟》:https://www.youtube.com/watch?v=Z6uQdViE1Js(官方 zh 字幕)
- Mia 码上 AI《OpenAI Skydive 能替你用电脑了,我测了测有多快》:https://www.youtube.com/watch?v=Qn7TZQn64ig(該片無字幕,逐字稿以 CPU 版 Whisper(faster-whisper large-v3-turbo)轉錄取得,非官方字幕,可能有少量聽寫誤差)
- 參考搜尋(僅摘要,未讀內文):OpenAI 硬體延後報導 https://www.pymnts.com/artificial-intelligence-2/2026/openai-delays-first-consumer-device-to-2027/ ;Steve Way MDA 訪談 https://mda.org/sites/default/files/2024/07/Episode-43-Transcription_MDA-Quest-Podcast.pdf
