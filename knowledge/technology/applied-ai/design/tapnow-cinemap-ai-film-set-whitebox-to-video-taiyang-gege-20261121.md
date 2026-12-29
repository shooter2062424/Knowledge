# TapNow 的 Cinemap:用對話搭片場、白模預演到 AI 成片的完整流程(太阳鸽鸽)

> 來源:太阳鸽鸽〈這和玩遊戲有區別嗎?AI 搭片場、手機拍戲,全流程實測!〉(2026-11-21,22:23)。
> 字幕未提供,以 faster-whisper large-v3-turbo 轉錄(非官方字幕)。**轉錄有聽錯**:「TypeNow / TimeNow / Time Note」應為 **TapNow**;「CNMap」「Cinemap」中的產品名未能從官方來源確認;「Facebook 5.2」應為 **Fable 5.2**;「C-Dance 2.5」應為 **Seedance 2.5**;「Argon」「RK」「PLAND」未能確認。
> ⚠️ 作者以 TapNow 實測,影片的成本(約幾十元)、時間(約 20 分鐘)都是作者自述,未能獨立核實。

## 重點整理

- 作者用 TapNow 的 Cinemap 功能,以自然語言與 agent 對話搭出古代客棧與城鎮,再排戲、設機位、出片。
- 流程有四段:**搭場景**(對話生成,或給參考圖)→ **排戲**(角色動線與時間軸)→ **機位**(AI 排機位,或手動,也可用手機當鏡頭)→ **出片**(白模預演影片再交給影片模型生成)。
- 場景是可保存的資產,同一場景能在後續劇情重複使用。
- 影片生成用 **Seedance 2.5**,先用 480p 樣片模式確認,再輸出 1080p。
- 作者同時測了 Fable 5.2、Opus 5.5 等模型生成 3D 自行車,結論是 Fable 5.2 品質較好(單一示範)。

## 流程

```mermaid
flowchart TB
    A["對話或參考圖<br/>搭建場景"] --> B["排戲:角色動線<br/>時間軸"]
    B --> C["機位:AI 排或手動<br/>手機當手持鏡頭"]
    C --> D["白模預演影片<br/>自動渲染"]
    D --> E["導入 TapNow 無限畫布<br/>生成人物與場景圖"]
    E --> F["Seedance 2.5<br/>480p 樣片 → 1080p"]
    F --> G["成片"]
```

## 場景與白模:作者的操作

![地形編輯:選擇河流筆刷,在場景中加水系](assets/tapnow-cinemap-ai-film-set-whitebox-to-video-taiyang-gege-20261121/terrain-water-brush.jpg)

*地形與水系的筆刷編輯(影片 10:03 附近)。作者說地面、水、植物與塑形都能用筆刷或對話調整;建築內部也能進入與擺放家具。*

## 影片生成的提示詞結構

![Seedance 2.5 節點的提示詞結構:目標時長、鏡頭、參考圖分工、顏色對應](assets/tapnow-cinemap-ai-film-set-whitebox-to-video-taiyang-gege-20261121/seedance-prompt-structure.jpg)

*影片生成節點(影片 19:00 附近)。提示詞分為:目標時長與比例、鏡頭與人物設定、參考圖分工(Video1 為白模、Image 為人物與場景)、顏色對應(紅色小人 = 某角色)。作者說 agent 會全量參考導入的專案素材並自動寫出生圖提示詞。*

## 應用案例

- **低成本預演**:先在 Cinemap 搭場景與白模,確認站位、機位與節奏,再決定要不要花錢生成影片。
- **場景資產重用**:同一場景可以拍系列劇情,不必每一集都重搭。
- **沒有 3D 經驗的創作者**:用對話與手機控制取代建模軟體,適合短片原型。

## 附錄:查證紀錄

| 影片說法 | 判定 | 依據 |
| --- | --- | --- |
| TapNow 是 agentic AI filmmaking 平台 | ✅ 已核實 | PR Newswire 新聞稿(經 TechNode 轉載):TapNow 描述為 agentic AI filmmaking 平台 |
| TapNow 有 agentic canvas(無限畫布) | ✅ 已核實 | 同上;SXSW 官方 panel 中的 CEO 介紹 |
| 「Cinemap」是 TapNow 的 3D 場景功能 | ❓ 未能核實 | 搜尋只找到第三方評測提到 3D World(Beta),沒有 Cinemap 名稱的官方來源 |
| TapNow 支援 Seedance 2.5 等模型 | ✅ 部分核實 | 第三方評測列出可用模型;Seedance 2.5 本身已由 ByteDance 官方部落格核實(最多 30 張圖、10 段影片、10 段音訊參考) |
| 20 分鐘搭出複雜場景、約幾十元 | ❓ 作者自述 | 影片 20:00 |
| 480p 樣片模式 | ❓ 未能核實 | 影片畫面可見 480p 與 Seedance 2.5 標記;樣片模式的規格未查到官方說明 |
| Fable 5.2 在 3D 自行車測試中優於 Opus 5.5 | ❓ 作者單一示範 | 影片 21:10 |

**未能核實的來源**:TapNow 官方產品頁與 Cinemap 說明在搜尋中沒有取得正文,未重試。

## 相關筆記

- [[blender-previz-mcp-ai-video]] — Blender 預覽當 AI 影片參考(MCP 路線)
- [[codex-blender-white-model-cheap-ai-video-shot-control-xuetawuyun-20261009]] — Codex 搭白膜與方塊白膜的 AI 影片流程
- [[codex-claude-gemini-3d-game-asset-pipeline-oceanads-20261130]] — 一人 3D 遊戲的資產管線
- [[minimax-h3-local-video-mac-mini-vpipe-ai-strategy-room]] — 另一條影片模型路線

## 來源

- [太阳鸽鸽:這和玩遊戲有區別嗎?AI 搭片場、手機拍戲,全流程實測!](https://youtu.be/GT-D4n2jaVA)(逐字稿為 Whisper 轉錄,非官方字幕)
- [TapNow agentic filmmaking 新聞稿(PR Newswire)](https://www.prnewswire.com/news-releases/from-sxsw-to-soulscape-tapnow-brings-agentic-ai-filmmaking-into-real-production-302745730.html)
- [ByteDance Seed:Seedance 2.5 官方說明](https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5)
