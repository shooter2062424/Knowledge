# Claude 撬開相機的鎖:AI 逆向工程讓「廠商鎖住的功能」變便宜

> 頻道:Mia 碼上 AI。影片:[Claude 破解索尼相機，廠商鎖住的功能藏不住了](https://www.youtube.com/watch?v=3AtbeOoS5rE)(2026-12-29,12 分 52 秒)。
> **無官方字幕，逐字稿以 faster-whisper large-v3-turbo 轉錄，非官方字幕。** 轉錄有同音錯誤(例如 Claude 被聽成「Cloud」),文中已改正並標註推定。
> 整理日期 2026-12-30。分類理由:核心問題是「買了的硬體，韌體裡的功能誰說了算」與「AI 讓逆向工程變便宜後，安全假設還成不成立」,屬 ai-safety 的安全邊界與信任議題;不是設計工具的使用介紹,所以不放 applied-ai/design。
> ⚠️ **本篇只整理影片的主張,並標示能否核實。** 影片涉及的一手來源(索尼、松下、Buchanan 原文、Magic Lantern、哈蘇聲明)多數回傳 403 或 404,無法讀取,因此大部分判定為「未能核實」。本篇**不提供任何解鎖步驟**,只談現象、責任與風險。

## 重點整理

1. **影片主張**:多家相機(哈蘇、索尼、佳能、尼康、松下)都有韌體裡「存在但沒開放」的功能。2026 年底有人借 AI 讀韌體、比對畫面與數字,把這些功能打開。
2. **改變的是成本,不是技術原理**:影片說以前請高手解鎖「快的幾週、慢的幾年」,現在用 AI「一個月 20 美元」。月費部分已核實:[Claude Pro 官方定價頁](https://claude.com/pricing)寫明月繳 $20、年繳折合 $17/月。「用 AI 就能解鎖」這個結論本篇未能驗證。
3. **風險分三級**(影片的分類):只改存儲卡內容(拔卡即還原)、只改相機暫存(斷電即忘)、直接改寫韌體(改壞就「變磚」)。影片最後一類的風險最高。
4. **最有安全意義的是「拍攝來源印章」**:影片說索尼 2026-12-02 開放一項功能,按快門時在照片上蓋「看不見的章」,用來證明是相機拍的。研究者據影片說法,找到金鑰存放與取出的方式,而且金鑰只靠混淆(obfuscation)保護。**這些細節本篇都未能從索尼或研究者原文核實。**
5. **廠商反應分歧(影片說法)**:影片說松下官方帳號先轉發破解貼文、後又勸大家不要裝未經授權的韌體;畫面中的保固條款截圖來自二手報導,未能讀到原條款。影片也說哈蘇寄了律師函,未能核實。
6. **對產品與安全審查的啟示**:「韌體裡的功能看不見」不是安全邊界;簽章金鑰不能只靠混淆藏在程式裡;漏洞回報計畫若排除需要實體接觸的問題,也不代表風險消失。

### 畫面證據

![Claude 協助分析相機 CPU 的對話畫面,左上角字幕為 Tony & Chelsea Northrup 製作的影片,對應影片 [1:51] 附近](assets/claude-reverse-engineering-sony-camera-locked-feature-mia-20261229/01-claude-cpu-emulation-chat-1-51.jpg)

*圖 1(影片 [1:51] 附近):畫面為對話紀錄,文中提到 Unicorn 作為 CPU 模擬引擎。畫面可見的是影片作者展示的對話,本篇只確認 Unicorn 的一手定義(見附錄),未能確認對話內容的獨立來源。*

![相機螢幕顯示韌體更新中,「不要關閉電源」字樣與進度條,影片 [3:30] 附近「這要兩三分鐘」](assets/claude-reverse-engineering-sony-camera-locked-feature-mia-20261229/02-firmware-update-screen-3-30.jpg)

*圖 2(影片 [3:30] 附近):韌體更新期間的畫面。影片說「中間出差錯就開不了機」,這是韌體更新的一般風險。畫面上的相機型號未能由原廠資料確認。*

![松下官方保固條款的二手報導截圖,條款寫明未經松下核准的韌體修改列為保固例外,影片 [8:57] 附近](assets/claude-reverse-engineering-sony-camera-locked-feature-mia-20261229/03-panasonic-warranty-quote-8-57.jpg)

*圖 3(影片 [8:57] 附近):截圖來自 PhotoRumors 的二手報導,引述松下保固條款。原條款未能讀取,因此只算「畫面所見」,未核實。*

![研究者部落格文字截圖,寫著在可以用 AI 的專案中,自己不必再當人工數 LED 與按電源的人,影片 [10:13] 附近](assets/claude-reverse-engineering-sony-camera-locked-feature-mia-20261229/04-buchanan-blog-quote-10-13.jpg)

*圖 4(影片 [10:13] 附近):截圖為研究者部落格的段落。畫面上的文字是影片作者擷取的內容,原站未能讀取,因此原文只算畫面所見。*

## 影片架構

| 時間 | 段落 | 重點 |
|---|---|---|
| [0:00](https://www.youtube.com/watch?v=3AtbeOoS5rE&t=0s) | 開場 | 一台據稱 8000 美元的哈蘇相機,被人加裝錄影功能;原計畫頁被清空 |
| [0:21](https://www.youtube.com/watch?v=3AtbeOoS5rE&t=11s) | 事件 | 影片說哈蘇要求停止公開,但功能已流傳 |
| [0:30](https://www.youtube.com/watch?v=3AtbeOoS5rE&t=20s) | 範圍 | 索尼、佳能、尼康、松下相機都有被撬開的例子 |
| [1:03](https://www.youtube.com/watch?v=3AtbeOoS5rE&t=53s) | 第一把鑰匙 | 攝影師 Tony Northrup 想把理光相機的對焦距離從「米」改成「英尺」 |
| [1:51](https://www.youtube.com/watch?v=3AtbeOoS5rE&t=101s) | 第一把鑰匙(續) | 改英文字典沒用,實際改的是日文字典;AI 找到顯示距離的字串 |
| [2:37](https://www.youtube.com/watch?v=3AtbeOoS5rE&t=147s) | 前史 | 影片提到 Magic Lantern(2009)與人工逐一猜數字的時代 |
| [2:54](https://www.youtube.com/watch?v=3AtbeOoS5rE&t=164s) | 色彩例子 | 作者用 21 年前的尼康與糖紙拍照,比對出 8000 多個與色彩有關的數字 |
| [3:30](https://www.youtube.com/watch?v=3AtbeOoS5rE&t=200s) | 風險 | 韌體更新約需 2 到 3 分鐘,中斷就可能變磚 |
| [4:14](https://www.youtube.com/watch?v=3AtbeOoS5rE&t=244s) | 其他例子 | 哈蘇錄影鍵、松下 S5 經手機連線解鎖 6K 錄影(未能核實) |
| [4:37](https://www.youtube.com/watch?v=3AtbeOoS5rE&t=267s) | 同機不同價 | 影片說松下 2019 年旗艦(名稱轉錄為「SEH」,推定為 S1H)與較便宜的 S5 硬體相同 |
| [5:08](https://www.youtube.com/watch?v=3AtbeOoS5rE&t=298s) | 歷史 | 影片說 1990 年 IBM 雷射印表機靠韌體刻意放慢,屬於「故意弄壞的商品」 |
| [5:54](https://www.youtube.com/watch?v=3AtbeOoS5rE&t=344s) | 關稅 | 影片說錄影 29 分 59 秒自動停止,是為了符合歐盟舊的稅則(未能核實) |
| [6:46](https://www.youtube.com/watch?v=3AtbeOoS5rE&t=396s) | 成本 | 「請 Claude 當鎖匠,一個月 20 美元」 |
| [7:01](https://www.youtube.com/watch?v=3AtbeOoS5rE&t=411s) | 變磚 | 索尼 A7 IV 的隱藏功能與後續重啟;尼康 Z9 韌體變磚,修機師傅重寫晶片才救回 |
| [7:50](https://www.youtube.com/watch?v=3AtbeOoS5rE&t=460s) | 規則 | 有專案把經驗寫成給 AI 看的規則;依改動層級分三類 |
| [8:39](https://www.youtube.com/watch?v=3AtbeOoS5rE&t=509s) | 廠商態度 | 哈蘇據說寄律師函;松下先轉發後又勸阻 |
| [9:19](https://www.youtube.com/watch?v=3AtbeOoS5rE&t=549s) | 索尼的印章功能 | 影片說 2026-12-02 索尼開放「拍攝來源印章」給所有攝影師 |
| [9:42](https://www.youtube.com/watch?v=3AtbeOoS5rE&t=572s) | 研究 | 安全研究員 David Buchanan 9 天後發表研究;影片說 AI 協助數 LED、按電源 |
| [10:21](https://www.youtube.com/watch?v=3AtbeOoS5rE&t=611s) | 結果 | 相機螢幕出現「相機歸我」的字樣;影片說金鑰藏在相機裡,沒有真正鎖住 |
| [10:53](https://www.youtube.com/watch?v=3AtbeOoS5rE&t=643s) | 限制 | 影片說目前沒有人公開騙過索尼驗證;漏洞燒在晶片裡,韌體更新補不了 |
| [11:04](https://www.youtube.com/watch?v=3AtbeOoS5rE&t=654s) | 回報 | 影片說索尼的漏洞回報頁排除「必須拿到機器才能做」的問題(未能核實) |
| [12:02](https://www.youtube.com/watch?v=3AtbeOoS5rE&t=712s) | 結尾 | 影片建議用 AI 調整自己相機的色彩設定,不碰韌體;此處不轉述操作內容 |

```mermaid
flowchart LR
    A["出廠功能被韌體鎖住"] --> B["AI 讀韌體並比對畫面"]
    B --> C["找出開關與參數"]
    C --> D{"改動層級"}
    D -->|"存儲卡 或 暫存"| E["可還原"]
    D -->|"直接改寫韌體"| F["成功或變磚"]
    F -->|"變磚"| G["送修或換機"]
```

## 延伸:影片提到但沒細講的概念

每項都列出要求的一手來源與查證判定。「未能核實」表示原站 403/404 或未找到一手來源,**未以搜尋摘要替代**。

1. **Claude 與 Claude Pro 月費(AI 工具)**:影片說「一個月 20 美元」。一手來源:[Claude 官方定價頁](https://claude.com/pricing)。判定:**已核實**。頁面寫明月繳 $20、年繳每月 $17(年繳 $200 一次付)。影片數字是月繳價格。
2. **Unicorn(影片畫面中的 CPU 模擬工具)**:一手來源:[Unicorn 官方網站](https://www.unicorn-engine.org/)。官網寫「Unicorn is a lightweight multi-platform, multi-architecture CPU emulator framework」,並說它基於 QEMU、採 GPLv2。判定:**已核實**。影片說它是「QEMU 的 CPU 引擎打包成函式庫」,方向正確;但它是獨立專案,不是 QEMU 本身。
3. **Magic Lantern(2009 年起的佳能第三方韌體)**:一手來源:[magiclantern.fm](https://www.magiclantern.fm/)(403)與 GitHub 專案頁(404)。判定:**未能核實**(年份與功能都未能確認)。
4. **Sony Camera Verify / 拍攝來源印章(C2PA 類內容憑證)**:影片說 2026-12-02 開放。一手來源:[索尼英國新聞稿](https://www.sony.co.uk/presscentre/sony-expands-its-camera-authenticity-solution-to-photographers)(403)。判定:**未能核實**。搜尋摘要提到的上線日期與價格,未讀全文,不採用。
5. **David Buchanan 的研究(金鑰取出、驗證未被騙過)**:影片說他在 A7 IV 上找到金鑰存放與取出方式。一手來源:[研究者網站](https://www.davidbuchanan.co.uk/)(404)。判定:**未能核實**。畫面上的段落([10:13])可見,但原文未能讀取。
6. **索尼漏洞回報政策(排除需實體接觸的問題)**:一手來源:[索尼 CSIRT 頁面](https://www.sony.com/en/SonyInfo/csirt/)(403)。判定:**未能核實**。
7. **松下 S5 解鎖 6K 與 S1H 價格(影片說 2019 年 3999 美元)**:一手來源:[松下 LUMIX S5 規格頁](https://www.panasonic.com/global/consumer/cameras-camcorders/mirrorless/lumix-s5.html)(403)。判定:**未能核實**。「SEH」推定為 S1H,屬於轉錄錯誤的推測。
8. **松下保固條款(未經授權韌體修改屬於保固例外)**:只見於 PhotoRumors 二手報導截圖([8:57] 附近)。判定:**未能核實**。原條款未讀。
9. **哈蘇 X2D 的錄影項目與律師函、價格 8000 美元**:影片說「8000 美元」、「哈蘇要求停止公開」、「收到律師函」。一手來源:哈蘇官方聲明未能取得。判定:**未能核實**。
10. **Tony Northrup 與理光相機的米/英尺設定**:一手來源:作者或理光官方資料未能取得。判定:**未能核實**。
11. **尼康 Z9 韌體變磚與修復**:影片說尼康 Z9 的機主讓 AI 改韌體後黑屏,師傅重寫晶片救回。一手來源:尼康官方資料未能取得。判定:**未能核實**。
12. **A7 IV 的「8K 試驗」**:影片說有網友試 8K。一手來源:[索尼 A7 IV 規格頁](https://www.sony.com/electronics/support/articles/00279870)是猜測的網址,回 403。判定:**未能核實**。提醒:一般所知 A7 IV 的內錄上限為 4K,但這是未經原廠資料確認的印象,不列為已核實。
13. **IBM 1990 雷射印表機靠韌體放慢、歐盟 30 分鐘錄影關稅**:影片的歷史與關稅說法。一手來源未能取得。判定:**未能核實**。

## 應用案例

**案例一:產品經理評估「隱藏功能」的上市風險。** 某相機團隊想把「錄影上限 30 分鐘」當作產品差異。審查時要問:這個限制是韌體常數,還是金流或授權判斷?若只是常數,AI 可以在幾天內找到它。較穩的做法是把差異放在服務端授權,而不是只靠本機韌體。

**案例二:安全審查者檢查簽章金鑰。** 拍攝來源印章的價值取決於金鑰。審查清單:金鑰是否放在安全元件(secure element)?是否只靠程式混淆(obfuscation)?若只是混淆,影片與研究者所述的「幾秒取出」就是可以預期的風險,應列入威脅模型。

**案例三:韌體更新的變磚防護。** 影片的「兩三分鐘不能斷電」是很典型的風險。審查要求:是否有雙分區(A/B)與回滾?是否在更新前驗證簽章與電量?是否有救援模式?缺少這些,「改壞就送修」的成本會轉嫁給使用者。

**案例四:漏洞回報政策的範圍。** 影片說索尼排除了「必須拿到機器」的問題。審查者應讀原文範圍,確認自家產品的政策不會把實際可行的攻擊排除在外,也不要把「需要實體接觸」當成無風險。

## 附錄:查證紀錄

| 主張 | 判定 | 依據 |
|---|---|---|
| Claude Pro 月繳 20 美元 | 已核實 | [claude.com/pricing](https://claude.com/pricing) 讀全文:月繳 $20;年繳 $17/月 |
| Unicorn 是基於 QEMU 的 CPU 模擬框架 | 已核實 | [unicorn-engine.org](https://www.unicorn-engine.org/) 讀全文 |
| Magic Lantern 2009 年起、佳能第三方韌體 | 未能核實 | magiclantern.fm 403;GitHub 專案頁 404 |
| 索尼 2026-12-02 推出拍攝來源印章 | 未能核實 | sony.co.uk 新聞稿 403;僅有搜尋摘要 |
| 研究者在 A7 IV 找到金鑰並可幾秒取出 | 未能核實 | 研究者網站 404;畫面 [10:13] 僅見部分段落 |
| 索尼漏洞回報排除需實體接觸的問題 | 未能核實 | 索尼 CSIRT 頁面 403 |
| 松下 S5 以手機解鎖 6K;S1H 2019 年 3999 美元 | 未能核實 | 松下規格頁 403;「SEH」推定為 S1H |
| 松下保固條款列為未經授權韌體修改 | 未能核實 | 僅見 PhotoRumors 截圖 [8:57];原條款未讀 |
| 哈蘇寄律師函、要求停止公開、售價 8000 美元 | 未能核實 | 無哈蘇官方聲明;影片自述 |
| Tony Northrup 將理光相機米改英尺 | 未能核實 | 無一手來源;畫面 [1:51] 僅見對話 |
| 尼康 Z9 韌體變磚後由師傅修復 | 未能核實 | 無尼康官方資料 |
| A7 IV 有人試 8K | 未能核實 | 原廠規格頁未能讀取(網址為猜測,回 403) |
| IBM 1990 印表機靠韌體放慢;歐盟 30 分鐘錄影關稅 | 未能核實 | 無一手來源 |
| 逐字稿把 Claude 聽成「Cloud」([3:05] 等處) | 需修正(轉錄) | 工具名稱為 Claude;本篇已統一改寫,字幕寫法未逐一核對 |

**未能讀取的網址(均為 403 或 404,未重試、未繞過):** 索尼英國新聞稿、索尼 CSIRT 頁、索尼 A7 IV 規格頁(猜測網址)、松下 S5 規格頁、magiclantern.fm、GitHub magic-lantern 專案頁(404)、davidbuchanan.co.uk(404)、PetaPixel 2026-12-16 報導(403)。

## 相關筆記

- [[ai-reassembles-shredded-documents-shredder-privacy-mia]]:同樣是「讀不出來 ≠ 安全」,AI 讓原本要花幾週的人工還原變便宜。
- [[openai-linux-kernel-948-lpe-agent-pipeline-why-qq]]:AI 找漏洞的效率提升,也會讓「藏起來」的功能被找到。
- [[vibe-coding-security-threat-modeling]]:威脅模型的寫法,可直接套用到簽章金鑰與韌體更新。
- [[claude-code-dont-ask-again-secrets-leak-checklist-why-qq]]:AI 工具接觸敏感資料時的檢查清單。

## 來源

**已完整讀取:**
- [Claude 官方定價頁](https://claude.com/pricing)
- [Unicorn 官方網站](https://www.unicorn-engine.org/)

**影片與畫面(本篇依據):**
- [Mia 碼上 AI 影片](https://www.youtube.com/watch?v=3AtbeOoS5rE)(逐字稿為 faster-whisper large-v3-turbo 轉錄,非官方字幕)

**未能讀取(403/404,見附錄):** 索尼英國新聞稿、索尼 CSIRT 頁、松下 LUMIX S5 規格頁、Magic Lantern 官網、Magic Lantern GitHub 專案頁、David Buchanan 網站、PetaPixel 報導。
