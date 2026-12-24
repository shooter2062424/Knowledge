# 把課程做成遊戲:即時回饋、提取練習,和不要亂發獎勵(Mia 码上 AI)

> 頻道:Mia 码上 AI。影片:[學 AI 做成遊戲](https://www.youtube.com/watch?v=bp5VQw9FAGw)(2026-12-11,14:50)。無字幕,**CPU 版 Whisper 轉錄,非官方字幕**。⚠️ **整支是作者介紹自己的網站** `miaainow.com/learn/`,屬自我推廣。

## 重點整理

1. 長課程沒人學完,長遊戲有人玩幾百小時;差別之一是做一步馬上有回應。
2. 合上資料回想一次,比再讀一遍記得久,但當下的自信感相反。
3. 本來就愛做的事,事先約定獎勵可能削弱興趣。
4. 不必照固定順序學;短單元加小測驗,讓人自選入口與難度。
5. 用 AI 做東西,最花時間的是想清楚要什麼,以及親手驗收。

## 一、三個學習機制

```mermaid
flowchart LR
    A["看幾分鐘"] --> B["立刻回想並作答"]
    B --> C["馬上回饋"]
    C --> D["自選下一關"]
    D --> A
```

| 機制 | 影片的做法與說法 | 時間 | 查核 |
|---|---|---|---|
| 即時回饋 | 一關只有幾分鐘,看完就答題拿星;引 Duolingo:連續 7 天的人完課機會是 3.6 倍 | [6:05](https://www.youtube.com/watch?v=bp5VQw9FAGw&t=355s)–[6:54](https://www.youtube.com/watch?v=bp5VQw9FAGw&t=404s) | ✅ [Duolingo 部落格](https://blog.duolingo.com/how-duolingo-streak-builds-habit)(2022-01-31)原句屬實;是**相關性**,本來就有動力的人也較容易連續打卡 |
| 提取練習 | 2006 年實驗:五分鐘後反覆讀的組較好,一週後默寫組較好(約記得六成),反覆讀的組當時最有信心 | [7:25](https://www.youtube.com/watch?v=bp5VQw9FAGw&t=435s)–[7:58](https://www.youtube.com/watch?v=bp5VQw9FAGw&t=468s) | ❓ 一般認為指 Roediger 與 Karpicke(2006);原文沒讀到,數字未核 |
| 過度辯證效應 | 1973 年幼兒園實驗:事先約定畫畫有獎狀的孩子,一兩週後畫畫時間只剩一半 | [9:07](https://www.youtube.com/watch?v=bp5VQw9FAGw&t=537s) | ❓ 一般認為指 Lepper 等人(1973);只看到搜尋摘要,「一半」未核 |

影片另稱哈佛與 MIT 免費網課點開的人只有 3% 學完([0:46](https://www.youtube.com/watch?v=bp5VQw9FAGw&t=36s))。[Reich 與 Ruipérez-Valiente〈The MOOC Pivot〉](https://webs.um.es/jruiperez/papers/journals/2019_Science_MOOCPivot_postprint.pdf)(Science 363,讀後印本)表 S3:2017-18 年看過課程的學員完課 **3.13%**,各年 3.13% 到 5.91%。✅ 但要加上影片沒講的另外兩組:

| 學員群(2017-18) | 完課率 |
|---|---|
| 所有看過課程的人 | 3.13% |
| 問卷表示打算學完的人 | 15.42% |
| 付費認證的人 | 46.02% |

許多人註冊只是看看,「3%」不能直接解讀成「想學的人 97% 失敗」。

## 二、刻意不做的事

作者不做抽卡、每日打卡、最終魔王([8:55](https://www.youtube.com/watch?v=bp5VQw9FAGw&t=525s)):不想讓人因為怕失去紀錄而來。遊戲化的分寸是「太濃就只顧攢星星,太淡就是影片目錄」([9:24](https://www.youtube.com/watch?v=bp5VQw9FAGw&t=554s))。

## 三、用 AI 做出這個網站的三個做法

20 小時上線目前版本(前後近一個月、推翻多版),圖 800 多張與 20 首主題曲皆 AI 生成,程式用 Claude Fable 5.2([9:57](https://www.youtube.com/watch?v=bp5VQw9FAGw&t=587s),作者自述)。

1. 各做擅長的:好看的交給生圖模型,程式只管拖地圖與點房子([10:46](https://www.youtube.com/watch?v=bp5VQw9FAGw&t=636s))。
2. 內容與遊戲分離:一支影片是表格一列,加一列地圖就多一棟房子。
3. AI 說完成別信,自己從頭點一遍;他遇過回報全部完成、實際一百多棟全進不去([10:58](https://www.youtube.com/watch?v=bp5VQw9FAGw&t=648s))。

## 應用案例

1. **自己學新技術:** 看完一段先關掉,寫三句自己的解釋,再回頭對;隔幾天再寫一次。
2. **做公司內訓:** 切成幾分鐘的單元,每單元 2 到 3 題,答錯不扣分;不要用打卡排行逼人。
3. **給孩子或同事獎勵前:** 對方本來就喜歡的事,改給具體回饋,少用「做了就給」的交換。
4. **學 AI 卡住:** 把看不懂的那一句丟給 AI,請它換白話再講,並核對一手資料([11:36](https://www.youtube.com/watch?v=bp5VQw9FAGw&t=686s))。

## 相關筆記

- [[notebooklm-rapid-learning]] — 用 AI 工具快速學習
- [[defining-tasks-not-prompts]] — 先想清楚要什麼
- [[three-valuable-ai-skills]] — 值得投資的 AI 能力
- [[llmentalist-effect-cold-reading-and-verifiers]] — 信心感不等於正確
- [[duolingo-luis-von-ahn-growth-over-monetization-xiaolin]] — 遊戲化學習的公司執行長怎麼談動機

## 來源

- https://www.youtube.com/watch?v=bp5VQw9FAGw
- [Duolingo:How Duolingo streak builds habit](https://blog.duolingo.com/how-duolingo-streak-builds-habit)
- [Reich & Ruipérez-Valiente, The MOOC Pivot(後印本)](https://webs.um.es/jruiperez/papers/journals/2019_Science_MOOCPivot_postprint.pdf)
