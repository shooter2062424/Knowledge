# Kling 4.5 二創動畫怎麼做:挑對那一場、一張首幀加一段長提示詞(Agent 煉金術士)

> **來源影片:** Agent 煉金術士〈[「用 Kling 4.5 修好一拳超人第三季」：粉絲的二創動畫怎麼做？](https://www.youtube.com/watch?v=30KGy9zVDRg)〉,8:59,2026-12-18。繁中字幕(帶時間),未看畫面;時間點連結提前 10 秒。
> ⚠️ **利益揭露:** 說明欄的 Higgsfield 連結帶推薦碼(`?fpr=aiagentalchemist`,聯盟連結),片尾推薦「3 小時內訂閱最多 5 折」;**工具與優惠段落當廣告看**。
> **查證做法:** 讀 [Kling 4.5 Preview 官方部落格](https://kling.ai/blog/kling45preview-is-now-live-subscribers-get-early-access)與 [fal.ai 的 image-to-video 模型頁](https://fal.ai/models/kling/v4.5-preview/image-to-video/llms.txt)。影片引用的 X 貼文與官方教學推文**無法自動讀取**,作者自述的做法、讚數、花費一律**未能核實**。

## 重點整理

- 四支受注意的二創挑的是同一種戲:**原作沒給、或給得不好,而粉絲最想看的那一場**([2:16](https://www.youtube.com/watch?v=30KGy9zVDRg&t=126s))。
- 做法:**一張首幀(或首尾幀)+ 一段很長的提示詞**,不是把漫畫整頁丟進去([2:46](https://www.youtube.com/watch?v=30KGy9zVDRg&t=156s))。
- 提示詞寫三樣:**畫風、每一段的動作與演出、角色個性**([5:16](https://www.youtube.com/watch?v=30KGy9zVDRg&t=306s))。
- 成本是幾美元一個版本([8:03](https://www.youtube.com/watch?v=30KGy9zVDRg&t=473s)),但仍會崩壞變形,作者自認比不上頂尖動畫師。

```mermaid
flowchart LR
    A["挑戲<br/>粉絲遺憾的那一場"] --> B["首幀<br/>上好色的起始畫面"]
    B --> C["提示詞<br/>畫風、分段動作、個性"]
    C --> D["480p 草稿試方向"]
    D -->|"不滿意"| C
    D -->|"定案"| E["轉 1080p"]
```

## 1. 題材先行([0:35](https://www.youtube.com/watch?v=30KGy9zVDRg&t=25s))

《一拳超人》第三季打鬥被嫌像投影片,有人專挑餓狼那段重做([0:58](https://www.youtube.com/watch?v=30KGy9zVDRg&t=48s));《獵人》西索對庫洛洛、托爾金筆下芬國昐對魔苟斯、《航海王》漫畫話數的自製動畫都屬同類。影片只拆了十幾支熱門作品,看不到**挑了好題材卻沒人看**的樣本,所以「題材決定紅不紅」是觀察,不是驗證過的規律。

## 2. 漫畫分格不是輸入([2:22](https://www.youtube.com/watch?v=30KGy9zVDRg&t=132s))

「兵長砍猴」下方的漫畫分格是事後剪進去對照的;模型拿到的只有首幀和提示詞([2:57](https://www.youtube.com/watch?v=30KGy9zVDRg&t=167s))。fal.ai 模型頁與此一致:image-to-video 端點收 `start_image_url`、`end_image_url` 與 `prompt`。官方教學則示範把角色與場景排成一張參考表當首幀,鏡頭推進去開始([3:16](https://www.youtube.com/watch?v=30KGy9zVDRg&t=186s))。

## 3. 提示詞裡寫什麼([3:40](https://www.youtube.com/watch?v=30KGy9zVDRg&t=210s))

- 第一句定畫風(例:「純 2D 手繪日本動畫」),再照分鏡逐段寫動作,那份約八千字元。
- 個性寫進去:浩克要爆發,埼玉要完全不在乎、開場手上還提著購物袋([3:55](https://www.youtube.com/watch?v=30KGy9zVDRg&t=225s))。
- 同一頓早餐,寫成熱血少年版或安靜日常版,就是兩部片([4:17](https://www.youtube.com/watch?v=30KGy9zVDRg&t=247s))。
- 換畫風也只是改這段:黏土版《快打旋風》保留血條與 K.O.、梵谷厚塗的伊卡洛斯、《星際牛仔》風片頭([5:26](https://www.youtube.com/watch?v=30KGy9zVDRg&t=316s))。

## 4. 規格與花費

| 項目 | 官方或模型頁(已讀) |
|---|---|
| 版本 | Kling 4.5 **Preview**(2026-12-14 公布,限訂閱者;部分企業與開發者有 API) |
| 單次長度 | 最長 45 秒(fal:3–45 秒) |
| 提示詞 | 官方寫可到 16,000 tokens |
| 草稿 | 480p Draft Mode,定案再轉 1080p;有過期時間 |
| fal.ai 價格 | 480p 每秒 0.066 美元、1080p 每秒 0.246 美元 |

換算:一支 15 秒 1080p 在 fal 約 3.7 美元,45 秒約 11 美元(本筆記試算)。影片引述的「一支 0.825 美元」([7:17](https://www.youtube.com/watch?v=30KGy9zVDRg&t=427s))、「整支 10 美元」([7:37](https://www.youtube.com/watch?v=30KGy9zVDRg&t=447s))出自作者自述,平台、解析度、重抽次數不明,**不能直接比較**。影片提到的上市折扣期限(台灣時間 12/22)在本筆記整理時已過。

## 應用案例

1. **產品說明短片:** 先排一張「產品 + 場景 + 角色」參考表當首幀;提示詞依序寫畫風、0–5 秒動作、5–10 秒鏡位、角色態度。先跑 480p 草稿比三種演法,只把定案轉 1080p。
2. **小說或桌遊場景視覺化:** 挑「文字寫了、從沒被畫出來」的那一場,用首尾幀固定開場與收尾,中間交給模型。
3. **預算估計:** 抓「草稿次數 × 秒數 × 0.066 + 定稿秒數 × 0.246」。例:6 次 15 秒草稿加 1 支定稿約 9.6 美元(fal 價格,僅估算)。

⚠️ **權利風險(影片沒談):** 用既有動漫角色、漫畫話數或電影人物做二創,可能涉及著作權與肖像權;公開發布或營利前先確認權利人的二創規範與平台政策。

## 附錄:查證紀錄

| 影片說法 | 結果 |
|---|---|
| Kling 4.5 為預覽版、有 480p 草稿轉 1080p | **已核實** |
| 只吃首幀或首尾幀,吃不進漫畫 | **部分核實**:fal 的 image-to-video 端點只列首尾圖與提示詞;漫畫整頁當首幀的效果未測 |
| 各支作品的讚數、觀看數、作者做法與花費 | **未能核實**(X 貼文讀不到) |
| Kling 官方 12/16 教學影片、訂閱折扣 | **未能核實** |
| 芬國昐決鬥一次生成含 39 個鏡頭 | **未能核實**(作者自述) |

## 相關筆記

- [[blender-previz-mcp-ai-video]] — 需要精確控鏡時,先做 3D 預演再交給影片模型
- [[google-flow-omni-1-2-flash-360p-draft-upscale-credits-yaha]] — 同樣「低解析打樣、定案再放大」的另一套工具
- [[yaha-video-ai-tools-filmora-topview-flova]] — 其他影片生成工具與業配辨識
- [[ai-frame-interpolation-anime-60fps-rife-timing-mia]] — 日本動畫的節奏(一拍二)與補幀
- [[minimax-h3-local-video-mac-mini-vpipe-ai-strategy-room]] — 本機跑影片模型的成本對照

## 來源

- 影片:https://www.youtube.com/watch?v=30KGy9zVDRg
- https://kling.ai/blog/kling45preview-is-now-live-subscribers-get-early-access
- https://fal.ai/models/kling/v4.5-preview/image-to-video/llms.txt
