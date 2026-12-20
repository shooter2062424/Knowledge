# 在家用 PPO 練跑跑卡丁車 AI:19 小時、Claude 當教練(Agent 煉金術士)

> 整理自 YouTube 頻道 **Agent 煉金術士**〈[在家重頭只花 19 小時練 AI 跑跑卡丁車,最後只差爆哥 1.14 秒](https://www.youtube.com/watch?v=EqxlWJijXio)〉(2026-12-13,約 10 分鐘)。
> 該片有官方 zh 字幕;時間點取自帶時間字幕,連結已提前 10 秒。
> 立場:說明欄無業配;片尾為頻道自我介紹。⚠️ 影片使用的 KartSim 資源包來自原遊戲發行版,版權歸原權利人,見下文提醒。
> 查證:讀 KartSim repo(commit `6c631c8`:README、PPO 訓練器、教練模組、環境與獎勵、安裝腳本)、B 站原影片頁(標題與簡介)、PPO 原論文摘要與 OpenAI Spinning Up 的 PPO 頁。爆哥影片只取得標題,看不到內容。

## 重點整理

- **這不是大型語言模型**:練出來的是一個小型神經網路(actor 與 critic 各兩層 256 單元 MLP),輸入 82 個遊戲數字,每秒決定約 31 次按鍵,模型檔約 2 MB。Claude 只當「教練」,每輪訓練間看統計、建議改哪些設定,從不開車。
- **三個晚上的成績**(作者自述,模擬器內):1:36.53 → 1:35.79 → 1:35.44,共約 19 小時,與爆哥在官方伺服器的 1:34.3 差 1.14 秒(約 1.21%)。
- **關鍵發現**:Claude 教練從統計看出「最快那場過終點時還剩兩瓶氮氣」,於是第二晚打開「禁止終點前漂移」並把學習率從 3e-4 降到 1e-4。第三晚只多練不改設定。
- **這個「差 1.14 秒」不是嚴格比較**:一邊是官方伺服器的人類紀錄,一邊是網友重建的模擬器成績。影片只在 [1:07](https://www.youtube.com/watch?v=EqxlWJijXio&t=57s) 提過一次「兩邊只能大概比」,標題與結語都把它當成確切差距。
- **影片兩處說法需修正**:「學習率就是 PPO 的『小幅』有多小」,以及把 AI 的「每秒 31 次決策」當成和 TAS 限制版同類的按鍵限制。

```mermaid
flowchart TD
    A["KartSim 模擬器<br/>192 場並行"] --> B["PPO 訓練器<br/>82 維觀測、約 31 次每秒決策"]
    B --> C["小型 MLP<br/>約 2 MB"]
    B --> D["每輪訓練統計"]
    D --> E["Claude 教練<br/>只給設定建議"]
    E --> F["調整設定<br/>禁止終點前漂移、降低學習率"]
    F --> B
```

## 一、起點與來源([0:35](https://www.youtube.com/watch?v=EqxlWJijXio&t=25s))

- B 站上傳者「浅度学习_」用 PPO 訓練約 20 小時,疾影訊跑城鎮高速公路,兩圈 1:32.336。✅ 簡介原文:「标准速度,疾影讯原版无改 · gpt-6.2-astra PPO算法训练 20 小时 · 只做最佳路线实验,无法用于客户端 · 感谢开源项目 KartSim」。影片轉述為「不能拿到官方伺服器用」,原文是「客戶端」。
- 這場比賽在 KartSim 模擬器,不在官方伺服器,所以影片作者想在家重練一次,看能否逼近爆哥的 1:34.3。
- ❓ 爆哥影片只取得標題〈看AI玩跑跑卡丁車!超越人類極限整整兩秒!〉,1:34.3 與按鍵原聲未能核實。

## 二、KartSim 是什麼,以及一個版權提醒([0:48](https://www.youtube.com/watch?v=EqxlWJijXio&t=38s))

✅ README:「KartSim is a browser kart racing game. It is a rebuild of a web kart racing release」(前端 v39.11、資源版本 p3553)。程式(`client/` TypeScript、`server-go/`)公開,可訓練地圖約 195 張。

⚠️ **影片只說「重做」,沒提資源來源**:資源包 `mirror/p3553`(約 3.49 GiB,Git LFS)是原發行版檔案,README 自述版權歸原權利人;訓練工具的版權段寫「只供自己研究和離線運行,不要公開傳播」。想自己玩請先讀 repo 的授權說明,不要散布資源包。

## 三、PPO 與 KartSim 的實作([1:22](https://www.youtube.com/watch?v=EqxlWJijXio&t=72s))

### PPO 一句話
PPO(Proximal Policy Optimization,[論文](https://arxiv.org/abs/1707.06347))在「和環境互動收集資料」與「用隨機梯度上升優化代理目標」之間交替,同一批資料可做多個 epoch 的小批次更新。Spinning Up 的 PPO-Clip 目標:

`min( r·A, clip(r, 1−ε, 1+ε)·A )`,其中 r 是新舊策略機率比,A 是優勢。clipping 的作用是「移除讓策略大幅改變的誘因」,ε 決定新策略可離舊策略多遠。它是 on-policy 演算法。

### KartSim 的訓練器(✅ 與影片一致,數字來自 repo)

| 項目 | repo 內容 | 影片 |
|---|---|---|
| 觀測 | 82 維(維度不符的 checkpoint 拒載) | 82 個遊戲數字 ✅ |
| 決策頻率 | tick = 0.016 秒(62.5 Hz),`--repeat 2` 預設 → 31.25 Hz | 每秒約 31 次;遊戲 62.5 次 ✅ |
| 並行 | `--workers 6` × `--envs 32` = 192 | 192 場 ✅ |
| 兩段訓練 | 面板:「打基礎:從零學會跑完全程和漂移攢氣;提成績:在這個基礎上專心壓時間」(新手模式實為三段:打基礎、提速補弱、衝成績) | 兩段 ✅ |
| PPO 超參 | GAE、`--clip 0.2`、`--epochs 4`、minibatch 4096、梯度裁切 0.5、近似 KL 超過 0.03 提前停止,連續退步回滾 best.pt | — |
| 動作 | steer 4 選 × 加速 3 × 漂移 2 × 氮氣 2 × 超越 2,共 96 個動作 | — |

### 獎勵:不是直接獎勵完賽時間
讀 `bench/kartrl.ts` 與 `newmap.py`:每步獎勵 = 0.05 × 進度勢能差(公尺);撞牆每步扣 0.4 公尺等價、掉出賽道扣 100 公尺等價(`FALL_PENALTY = 5`)、卡住扣 60 公尺等價。「打基礎」階段另有集滿一管氮氣槽記 100 公尺的獎勵,用氮氣不扣分;「提速補弱」「衝成績」取消集氣獎勵,並加撞牆減速懲罰。所以影片說的「做對加分、做錯扣分」大致正確,補充是**時間靠更快前進間接壓低**,並非直接獎勵時間。

### 影片需修正([5:07](https://www.youtube.com/watch?v=EqxlWJijXio&t=297s))

影片說「PPO 每次只小幅修改開法;學習率,就是這個『小幅』有多小」。⚠️ PPO 的「小幅」主要由 clip ε(這裡 0.2)與 KL 上限控制;學習率是梯度步長。降低學習率確實讓每次更新更小,但不等於 PPO 的信賴區間。

## 四、三個夜晚與教練([2:14](https://www.youtube.com/watch?v=EqxlWJijXio&t=124s))

> 以下成績、時長與設定調整都是**作者自述**,repo 沒有對應紀錄(❓ 未能核實),只確認算術一致。

| 晚 | 做法 | 最佳完賽時間 | 離 1:34.3 |
|---|---|---|---|
| 第一晚 | 疾影訊從頭學 8 小時(起點 2:06.86,卡在 1:55.73 約一小時,凌晨三點進入提成績後 20 分鐘快 6 秒,再一小時到 1:37.47) | 1:36.53 | 2.23 秒 |
| 第二晚 | Claude 教練讀第一晚 720 場測試統計,三輪各兩小時:練習從正式起點出發的比例由 1/4 提高到 1/2,打開「禁止終點前漂移」,學習率由 3e-4 降到 1e-4 | 1:35.79 | 1.49 秒 |
| 第三晚 | 設定不改,再練約 5 小時 | 1:35.44 | 1.14 秒 |

教練機制 ✅ 與 repo 一致:`coach.py` 寫明「任何講 OpenAI chat-completions 格式的服務都可以」(DeepSeek、OpenAI、中轉站),送出的是地圖與車名、訓練設定、成績與曲線統計,回傳起點模型、時長與要改的設定,數值需通過允許範圍檢查,「never touches a training by itself」。作者在 Mac 上寫了小轉接程式把請求轉給 Claude,是作者自述。「練習從正式起點出發」預設就是 0.25(`--official`),「禁止終點前漂移」開關預設關閉(✅ 說明:最後一圈接近終點時禁止再用漂移積攢氮氣)。影片說「逼 AI 早一點用掉氮氣」是影片的解讀,repo 只寫禁止漂移集氣。

### 為什麼 GPU 只用 11–15%([1:54](https://www.youtube.com/watch?v=EqxlWJijXio&t=104s))
作者量到 5090 使用率 11–15%、CPU 每秒約 35,000 步(❓ 作者自述)。合理:192 場模擬的物理在 CPU 上跑,小型 MLP 對 GPU 負載輕。repo 另稱 C++ 引擎單核約快 3.8 倍,僅在 Apple 晶片 Mac 驗證。

### 安裝的小坑([1:44](https://www.youtube.com/watch?v=EqxlWJijXio&t=94s))
✅ `farm/worker.py` 的 PyTorch 下載只允許兩個中國鏡像(上海交大、南京大學),對 `pytorch.org` 直接拋錯、重定向也拒絕;GPU 版失敗不回退。影片「改從官網下載,兩分鐘裝好」是作者自己的繞法。

## 五、結語兩個限制([8:26](https://www.youtube.com/watch?v=EqxlWJijXio&t=496s))

1. **模擬器與官服不可直接比**:repo 自述模擬器物理是重建,與真遊戲只有 `world_R06` 一張圖做過網頁成績對照(68.496 秒對 68.480 秒)。所以「差 1.14 秒」是不同環境的粗略比較。
2. **「按鍵限制」不是同一件事**:AI 每秒 31 次決策只是決策頻率;Black·Lotus 的限制版是「不准左右同時按、不准按了馬上放」模仿人手(1:33.104,比 TAS 的 1:31.536 慢 1.57 秒,❓ 說明欄無連結、未能核實)。KartSim 的動作空間反而允許左右同按。

## 重算(全部 ✅)

- 差距 95.44 − 94.30 = 1.14 秒,1.14 / 94.30 = 1.209%;第一晚差 2.23 秒、第二晚 1.49 秒;第一晚與第三晚差 1.09 秒。
- 最後 500 公尺 6.6 秒 → 75.76 公尺/秒;1.09 秒 → 約 82.6 公尺(遊戲內公尺)。
- 訓練時數 8 + 6 + 約 5 ≈ 19 小時。
- 模型約 2 MB:actor 與 critic 共約 17.8 萬參數(float32 約 0.71 MB),存檔含 Adam 狀態約 2.1 MB,吻合(推算,repo 不含練好的模型)。

## 應用案例

- **自己玩 RL 的入門路線**:不用 LLM 就能做的有趣 RL 專案。先確認環境有 headless 版本與並行環境,再調獎勵與兩階段課程;CPU 核心數往往比 GPU 重要。
- **用 LLM 當「超參教練」而不是「操作員」**:每輪訓練後把統計摘要交給 LLM,只允許它在驗證過範圍內改設定。這種「LLM 給建議、程式驗證範圍」的分工,比讓 LLM 直接改訓練程式安全,和[[tinkerbench-agents-fine-tune-small-models-pareto-lift-why-qq|TinkerBench 復現中的單次超參 JSON]]類似。
- **看到「AI 超越人類紀錄」的影片時**:先問兩邊是否同一環境、同一規則、同一輸入限制;影片作者自己講過一次,但標題沒帶。

## 附錄:查證紀錄

| 項目 | 判定 |
|---|---|
| KartSim 為公開的瀏覽器遊戲重建、使用 PPO、82 維、31.25/62.5 Hz、192 並行 | ✅ 已核實(repo) |
| 兩階段訓練、禁止終點前漂移、教練限 OpenAI 格式、教練不開車 | ✅ 已核實(repo) |
| PyTorch 只從中國鏡像下載 | ✅ 已核實(GPU 路徑) |
| B 站作者練 20 小時、用 PPO | ✅ 已核實(簡介);原文是「客戶端」 |
| 學習率就是 PPO「小幅」的大小 | ⚠️ 需修正(clip ε 與 KL 才是) |
| 學習率 3e-4 預設 | ✅;降到 1e-4 為教練當次建議,未能核實 |
| 模型約 2 MB | ✅ 推算吻合 |
| 35,000 步/秒、GPU 11–15%、三晚成績與調整過程 | ❓ 作者自述 |
| 爆哥 1:34.3 與按鍵原聲、Black·Lotus 兩個成績 | ❓ 未能核實(取不到內容/無連結) |
| 全部算術重算 | ✅ |

## 相關筆記

- [[why-reinforcement-learning-is-hard-caleb]] — RL 為什麼難訓練,獎勵與穩定性
- [[harnessed-agentic-rl-agent-lightning]] — Agent 與 RL 訓練迴路的結合
- [[xiaomi-mimo-v26-rl-live-dashboard-scaling]] — 另一個把 RL 訓練過程攤開的案例
- [[rl-trading-bot-forex]] — 同樣用 PPO,但在金融環境
- [[tinkerbench-agents-fine-tune-small-models-pareto-lift-why-qq]] — LLM 當調參者的另一個實驗,含對照組與誤差的檢視

## 來源

- Agent 煉金術士影片:https://www.youtube.com/watch?v=EqxlWJijXio(官方 zh 字幕)
- KartSim:https://github.com/kbl13350/KartSim
- B 站〈【跑跑卡丁车】城镇高速-疾影无改-1:32:336〉:https://www.bilibili.com/video/BV1wdyzz5Eo6
- 爆哥Neal〈看AI玩跑跑卡丁車!…〉:https://www.youtube.com/watch?v=KaOfvz3tlcg(只取得標題)
- PPO 論文:https://arxiv.org/abs/1707.06347
- OpenAI Spinning Up PPO:https://spinningup.openai.com/en/latest/algorithms/ppo.html
