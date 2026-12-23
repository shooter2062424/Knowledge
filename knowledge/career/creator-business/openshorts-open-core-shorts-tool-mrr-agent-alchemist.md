# 免費開源的 OpenShorts，付錢的人在買什麼？拆解 AI 剪短片與 open-core 生意(Agent 煉金術士)

**主題分類:** 職涯 / 創作者事業 — 開源工具變現、AI 剪片管線
**來源:** YouTube〈[免費開源的 OpenShorts，付錢的人在買什麼？](https://www.youtube.com/watch?v=rYmfyqqzU8w)〉(Agent 煉金術士,2026-12-08,8 分 54 秒,官方 zh-Hant 字幕,帶時間)
**整理日期:** 2026-12-23
**業配 / 利益:** 本片說明欄與字幕**沒有付費業配或聯盟連結**。片中引用的數字多來自 OpenShorts 作者本人(自家產品)。

## 重點整理

- OpenShorts 是 OpusClip 的開源版:貼 YouTube 連結,自動切出直式短片、上字幕、打「病毒分數」([0:29](https://youtu.be/rYmfyqqzU8w?t=19))。
- **挑亮點是最便宜的一步**:只把逐字稿交給 Gemini Flash-Lite,每 10 分鐘影片不到 0.01 美元([1:32](https://youtu.be/rYmfyqqzU8w?t=82))。費工的是構圖、字幕與轉檔速度([2:52](https://youtu.be/rYmfyqqzU8w?t=162))。
- 病毒分數是模型猜的,而且主要看講了什麼,「畫面好笑但沒人講話」容易漏掉([1:50](https://youtu.be/rYmfyqqzU8w?t=100))。
- 自架免費;付雲端版的人買的是「不用自己架」([4:41](https://youtu.be/rYmfyqqzU8w?t=271))。
- 生意模式是 **open-core**:核心 MIT,`cloud/` 資料夾另用商業授權。
- 影片的最新 MRR 是 10,660 美元;**我在 2026-12-23 讀 TrustMRR 只有 6,043 美元**,GTA 6 熱潮帶來的高峰沒有維持在那個水位(單一時點,不代表趨勢)。

## 1. 管線拆解

```mermaid
flowchart LR
    A["YouTube 連結或上傳檔"] --> B["逐字稿<br/>faster-whisper 逐字時間"]
    B --> C["Gemini Flash-Lite<br/>只讀文字:挑 3 到 15 段"]
    C --> D["病毒分數排序"]
    D --> E["9:16 構圖<br/>追臉 / 上下疊 / 模糊底 / 螢幕錄影"]
    E --> F["字幕燒錄"]
    F --> G["人工挑選後發布"]
```

repo(clone 閱讀,2026-12-23 提交)核實:

- README:「Google Gemini 3.1 Flash-Lite」依逐字稿與場景邊界挑 **3–15 段、每段 15–60 秒**;程式 `main.py` 預設模型 `gemini-3.1-flash-lite`(可用 `GEMINI_MODEL` 改),`clip_selection.py` 預設長度下限 15、上限 60 秒。
- 也能把 `LLM_BASE_URL` 指到 Ollama、LM Studio、vLLM,挑段落完全在本機跑。
- 構圖四種:TRACK(MediaPipe + YOLOv8 追臉)、GENERAL(模糊背景)、SPLIT(兩人上下疊、字幕放接縫)、SCREENCAST(螢幕在上)。
- 授權:根目錄 MIT;`cloud/LICENSE` 是「OpenShorts Commercial License」,可看、可改、可個人或公司內部自架,**不可拿去對第三方提供代管或付費服務**。

## 2. 自架 vs 雲端

| 項目 | 自架 | 雲端版 |
|---|---|---|
| 價格 | 免費(自備 Gemini 等 key) | 免費方案;付費 12 美元/月起 |
| 速度(8 分鐘影片) | CPU 5–8 分鐘 | GPU 約 50 秒 |
| 限制 | 無浮水印、無分鐘上限 | 免費:首支最長 60 分鐘整支,之後每月 20 分鐘、有浮水印 |
| 排程發文 | 要自己接 Upload-Post | 付費方案內建,另有 Autopilot |
| 需求 | Docker、8GB 以上 RAM | 貼連結即可 |

比價([3:59](https://youtu.be/rYmfyqqzU8w?t=229)):OpenShorts 12 美元 100 分鐘;OpusClip Starter 15 美元 150 分鐘,**每分鐘 OpenShorts 雲端反而略貴**(12/100 = 0.12 美元,15/150 = 0.10 美元)。

## 3. 付費轉換怎麼改出來

影片整理作者的動作([5:39](https://youtu.be/rYmfyqqzU8w?t=329) 起,屬作者自述):

1. 8 月底:3 個月 33,000 訪客,MRR 只有一百多美元;作者認為是「開源的觀眾,不是付錢的觀眾」。
2. 9 月:加「自架很麻煩」的功能,例如 Autopilot(綁頻道、每支新片自動剪、每天排程發一支)、讓 AI agent 直接呼叫(MCP)。
3. 10 月中:流量差不多,MRR 翻倍到 1,201 美元,改的是「讓已經來的人願意付錢」:首支影片整支免費;一付費,舊影片浮水印一起拿掉。
4. GTA 6 上市前後:他人教學影片帶來流量,單日註冊約 1,000 → 28,000;GPU 吃緊,付費者優先,自動發文改付費,並用 Claude Code 把四台機器串成管線(每小時 100 → 250 支)。

> ⭐ 可複用的觀察:開源星星換來流量與信任,**收費點放在「自己做很麻煩」的那一層**(常駐伺服器、排程、身分授權),不是放在演算法。

## 應用案例

- **一人 Podcast**:每週一集一小時。有 NVIDIA GPU 且會 Docker → 自架(影片估 GPU 約 1 分鐘可完成 8 分鐘素材);沒有 → 先用免費方案試首支 60 分鐘,再決定是否付 12 美元。挑出的段落**一定人工看過**,病毒分數只用來排序。
- **自己做開源工具**:先列出「使用者自架最痛的 3 件事」(常駐、金鑰管理、排程),那就是付費層;核心放寬鬆授權,代管層用限制性授權,避免別人直接拿去開同款服務。
- **評估同類 MRR 貼文**:看 TrustMRR 這類直接讀 Stripe 的頁面,並記下日期;爆量期的 MRR 不能當常態。

## 附錄:查證紀錄

| 影片說法 | 結果 |
|---|---|
| 開源、MIT、Carlos Gracia 團隊、2025-12 上 GitHub | ✅ GitHub API:repo 建立 2025-12-19,MIT;版權署名「OpenShorts」。作者姓名/國籍**未能核實** |
| 約 9,500 顆星 | ✅(現在 10,782,隨時間成長) |
| Flash-Lite 挑 3–15 段、15–60 秒;每 10 分鐘不到 0.01 美元 | ✅ README 與程式 |
| 四種構圖、cloud 資料夾另行授權 | ✅ repo |
| 自架 CPU 5–8 分鐘、雲端約 50 秒、12 美元起 | ✅ README(作者自述,**我沒有實測**) |
| OpusClip 入門 15 美元 | ✅ opus.pro/pricing;150 分鐘見 OpenShorts README,官方價目頁未列分鐘數 |
| 一小時 Podcast:CPU 40–60 分鐘、雲端約 6 分鐘 | 依 README 速度比例推算,未實測 |
| MRR 一百多 → 1,201 → 10,660 美元 | ⚠️ 作者貼文未讀;**TrustMRR(2026-12-22 更新)顯示 MRR 6,043 美元、402 個訂閱、累計營收 20,784 美元** |
| GTA 6 前後註冊、TrustMRR 10,660 快照、四台機器管線 | **未能核實**(作者貼文) |
| 影片「真正付錢的百人不到一個」 | 影片自己的粗算,屬推估 |

## 相關筆記

- [[marc-lou-shipfast-revenue-collapse-portfolio-ai-proof-agent-alchemist]] — 獨立開發者的產品收入與「AI 抄不走」的押注
- [[pamela-reif-creator-to-entrepreneur-business-model]] — 把流量轉成產品收入的另一條路
- [[youtube-ai-slop-crackdown-shorts-pool-agent-alchemist]] — 短片量產之後的平台規則:別只追量
- [[commanding-heights-ai-moat-distribution-payment-rails-agent-alchemist]] — 模型越來越便宜,錢留在哪一層
- [[mark-tilbury-claude-boss-7-days-ai-ad-agency-agent-alchemist]] — 用 AI 接案:做內容便宜,讓人付錢才難

## 來源

- [免費開源的 OpenShorts，付錢的人在買什麼？(Agent 煉金術士)](https://www.youtube.com/watch?v=rYmfyqqzU8w)
- [mutonby/openshorts(GitHub,clone 讀 README、LICENSE、cloud/LICENSE、clip_selection.py、main.py)](https://github.com/mutonby/openshorts)
- [TrustMRR:OpenShorts](https://trustmrr.com/startup/openshorts)
- [OpusClip Pricing](https://opus.pro/pricing)
- 影片說明欄另列作者 MRR 貼文 https://x.com/fotoexamen/status/2110398046349496831 (未讀)
