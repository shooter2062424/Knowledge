# AI 把碎紙拼回來:碎紙機的安全假設變了

> 頻道:Mia 码上 AI。影片:[愛潑斯坦島上那袋碎紙,被 AI 拼回來了](https://www.youtube.com/watch?v=GU9dkt2r1AA)(2026-12-21,11 分 31 秒)。無字幕,**CPU 版 Whisper 轉錄,非官方字幕**;沒有看畫面。
> 一手來源(本篇已讀):[做還原的學生 Thijs Simonian 的文章](https://thijs.net/posts/epstein-files-unshredded)、[CBS News 報導](https://www.cbsnews.com/news/ai-chatgpt-reconstructs-shredded-epstein-files/)、[德國聯邦檔案館](https://www.bundesarchiv.de/en/stasi-records-archive/the-reconstruction-of-torn-documents/)。司法部原始檔沒有下載。整理日期 2026-12-23。
> ⚠️ 說明欄有頻道會員與自家網站出題頁 `miaainow.com/ai-unredact/`。涉及刑案文件:本篇只談技術與隱私,不轉述任何個人資料;紙上出現某人名字不代表任何指控。

## 重點整理

1. 原始條件很有利:FBI 早年已把有字的碎條一條條貼在 60 塊板子上、正反面掃描好。AI 做的是切出每一片、再拼圖。
2. 學生用 GPT-6.3 Astra 分給多個 agent 做。作者頁:先是放回 9,772 片中的 8,768 片,三天後更新為 9,774 片中的 9,741 片。
3. ⚠️ **放回去不等於放對**:9,741 片裡有 4,276 片作者自己標為暫定。
4. 抓錯方法:背面的線。兩張寫同樣職稱的紙條正面看起來對,翻面就斷了。
5. 家用碎紙機的安全感來自「沒人願意花時間拼」,這個前提正在消失。

```mermaid
flowchart LR
    A["109 頁碎紙掃描"] --> B["切出每一片<br/>配對正反面"]
    B --> C["依撕口、被切開的字、語意拼合"]
    C --> D["用背面與已知文件交叉檢查"]
    D --> E["標出確定與暫定"]
```

## 1. 經過

- 2019-08-12 FBI 在島上一間辦公室找到一袋碎紙([1:00](https://www.youtube.com/watch?v=GU9dkt2r1AA&t=50s))。
- 2021 年實驗室用 Matchmaker 軟體拼合,軟體回報的估計分數約 22%([1:49](https://www.youtube.com/watch?v=GU9dkt2r1AA&t=99s))。
- 掃描檔 2026 年初隨司法部文件公開。CBS 記者 Graham Kates 在 2、3 月用當時的 Claude、ChatGPT、Gemini 嘗試失敗,手剪紙本也沒拼出多少([2:42](https://www.youtube.com/watch?v=GU9dkt2r1AA&t=152s))。
- 12 月學生先示範拼回自己碎掉的文件,接著處理這 109 頁([3:26](https://www.youtube.com/watch?v=GU9dkt2r1AA&t=196s))。Astra 切出 17,637 個碎片影像。

## 2. 拼出什麼

超市與交通收據、網購訂單、手寫便條、員工名單、幾張照片。CBS 的結論是沒有多少稱得上爆料的內容。影片挑了一張超市小票與一張打印機測試頁([5:56](https://www.youtube.com/watch?v=GU9dkt2r1AA&t=346s))。

影片的查驗做法值得學:把一張 71 片的小票逐片回原始掃描找,確認沒有多出字;另一份帳目和司法部未碎版本兩筆不同,後來判斷那是舊版,且逐項加總與紙上總數相符([8:25](https://www.youtube.com/watch?v=GU9dkt2r1AA&t=495s))。這是主播自己的查驗,本篇沒有重做。

**副作用:** 司法部公開時,多數碎片沒有塗黑,員工姓名電話住址因此外露([7:41](https://www.youtube.com/watch?v=GU9dkt2r1AA&t=451s))。作者頁說明,他只照 FBI 重建版已塗黑處與電話、電郵等規則遮蔽。教訓:**「讀不出來」不能當成去識別化。** 釋出前要假設碎片、馬賽克、殘缺文字都能被還原。

## 3. 那我該怎麼銷毀

DIN 66399 的紙張安全等級(本篇讀的是德文維基的整理,不是標準原文):

| 等級 | 最大顆粒面積 | A4(62,370 mm²)約切成 |
|---|---|---|
| P-1 / P-2 | 2,000 / 800 mm²(或條狀 12 / 6 mm) | 數十到數百片 |
| P-4 | 160 mm² | 約 390 片以上(常見家用等級的量級) |
| P-5 | 30 mm² | 約 2,000 片 |
| P-7 | 5 mm² | 約 12,500 片 |

其他做法:分兩袋隔幾天丟、直接燒透([9:57](https://www.youtube.com/watch?v=GU9dkt2r1AA&t=587s),燒紙要注意當地法規與安全)。

手工拼回的對照組:德國聯邦檔案館有約 16,000 袋東德祕密警察撕毀的檔案,人工從 600 袋拼回 170 萬頁,另有電腦輔助試驗從 23 袋拼回約 9.1 萬頁([10:46](https://www.youtube.com/watch?v=GU9dkt2r1AA&t=636s))。

## 應用案例

**案例一:家裡丟文件。** 帳單、合約、病歷、快遞單分級:只有地址姓名的用 P-4 並分次丟;含身分證號、帳號的用 P-5 以上或撕下該欄單獨銷毀。能改電子帳單就少製造紙本。

**案例二:公司銷毀政策。** 把「碎紙即可」改成指定等級與外包商的顆粒規格,掃描或拍照過的碎條盤視同原件管理。

**案例三:用 AI 修復自家文件。** 撕掉的收據、老信件:平鋪不重疊、正反面都拍,要求模型只能移動與旋轉碎片、不得補字,輸出每片位置與信心,最後自己抽查。

## 附錄:查證紀錄

| 主張 | 影片時間 | 結果 |
|---|---|---|
| FBI 拼了近 100 小時 | [0:05](https://www.youtube.com/watch?v=GU9dkt2r1AA&t=0s) | ❓ 未能核實 |
| 不到 6 小時拼回 86% | [0:13](https://www.youtube.com/watch?v=GU9dkt2r1AA&t=3s) | ⚠️ 作者頁首版寫 89.7%(放回的片數比例),86% 與 6 小時在讀到的兩頁沒看到 |
| 媒合 2,400 多次、1,935 次是人工 | [2:11](https://www.youtube.com/watch?v=GU9dkt2r1AA&t=121s) | ❓ 司法部原報告未讀 |
| 剩 33 片、4,000 多片暫定 | [4:17](https://www.youtube.com/watch?v=GU9dkt2r1AA&t=247s)、[9:04](https://www.youtube.com/watch?v=GU9dkt2r1AA&t=534s) | ✅ 33 與 4,276 |
| 木匠紙條放錯、靠背面抓出 | [5:22](https://www.youtube.com/watch?v=GU9dkt2r1AA&t=312s) | ✅ 對調後正反面誤差由 436 降到約 3 像素,較低那條仍是暫定 |
| 模型只移動碎片、沒有補字 | [4:46](https://www.youtube.com/watch?v=GU9dkt2r1AA&t=276s) | ❓ 方法描述如此;本篇沒有逐片檢查 |
| 16,000 袋拼完 600 袋 | [10:48](https://www.youtube.com/watch?v=GU9dkt2r1AA&t=638s) | ✅ |
| 照這速度還要 700 多年 | [10:58](https://www.youtube.com/watch?v=GU9dkt2r1AA&t=648s) | ❓ 主播的推算,檔案館沒有估時間 |
| P-7 一張 A4 一萬兩千多片 | [9:54](https://www.youtube.com/watch?v=GU9dkt2r1AA&t=584s) | ✅ 依面積換算 |

**字幕還原:** 爱波斯坦 = Epstein;Thais Simonian = Thijs Simonian;Graham Cates = Graham Kates;穗紙 = 碎紙;EB104 = 1B104。

## 相關筆記

- [[ai-morning-news-weekly-2026-12-14-to-12-18-mia]] — 同週日報提過的碎紙消息
- [[claude-code-dont-ask-again-secrets-leak-checklist-why-qq]] — 祕密外洩的日常檢查
- [[os-ai-agents-screen-reading-signal-responsibility-framing-mia]] — AI 讓原本的隱私假設失效的另一例
- [[claude-text-watermark-remover-repo-check-yaha]] — 「看不出來就安全」的另一個反例
- [[claude-reverse-engineering-sony-camera-locked-feature-mia-20261229]] — 同樣是 AI 讓逆向工程變便宜,這次對象是相機韌體
- [[mia-ai-video-six-experiments-fact-check-20261231]]:同為 Mia 影片的事實查核,六個 AI 實驗逐條對照一手來源。
- [[openai-skydive-realtime-computer-use-mac-17x-26x-gary-agent-alchemist-mia]] — 同一代模型的視覺能力

## 來源

- https://www.youtube.com/watch?v=GU9dkt2r1AA
- https://thijs.net/posts/epstein-files-unshredded
- https://www.cbsnews.com/news/ai-chatgpt-reconstructs-shredded-epstein-files/
- https://www.bundesarchiv.de/en/stasi-records-archive/the-reconstruction-of-torn-documents/
- https://de.wikipedia.org/wiki/DIN_66399
