# UE4 到 UE5 渲染深度研究:Nanite、Lumen、VSM 與優化

> 「遊戲真實畫面開發」子知識庫入口。完整報告是多頁 HTML:[線上版(private artifact)](https://claude.ai/artifact/3WLKHkDFjibvM9dZVGYZbp) · [本機版 index.html](./index.html)
> 起點:阿氢HYDROGEN〈我终于搞清楚虚幻5是怎么“降维打击”虚幻4的了〉(2026-12-19,4:31–5:28 為 MSI 筆電業配)。版本基準 UE 5.9,查證日 2026-12-20。

## 重點整理

- UE5 把三件原本靠事前製作的事搬到執行期:幾何細節(Nanite)、間接光(Lumen)、陰影解析度(Virtual Shadow Maps)。代價是每幀 GPU 時間,由 TSR、DLSS、FSR 等超解析補回。
- Nanite 以約 128 三角形的 cluster 為單位做 LOD 與剔除,overdraw、植被、WPO/masked、材質 bin 仍是成本來源。
- Lumen 靠 Surface Cache、Screen Probe、World Radiance Cache 三個快取加時間累積,所以會有收斂延遲與 ghosting。
- VSM 效能看快取命中率。
- 第 6–8 章讀了 UE 5.9.0-release 原始碼(只讀,未編譯);摘錄受 [Unreal Engine EULA](./UE-EULA.txt) 約束。
- 第 9、10 章的第三方對比圖版權屬原作者,僅供研究引用,出處見各圖下方連結。

```mermaid
flowchart LR
    A["UE4:事前製作"] --> B["LOD / Lightmass / 分級陰影"]
    C["UE5:執行期決定"] --> D["Nanite / Lumen / VSM"]
    B -->|"改為"| D
    D --> E["超解析放大到輸出解析度"]
```

## 章節

| 章 | 內容 |
|---|---|
| [渲染管線](./01-rendering-pipeline.html) | RDG、GBuffer、shading bins、VSM、TSR、Substrate |
| [幾何複雜度控制](./02-geometry.html) | 傳統 LOD、Nanite 全流程、Foliage、World Partition |
| [全局光照與反射](./03-lighting-gi.html) | Lightmass、Lumen、MegaLights、Path Tracer |
| [效能與優化](./04-optimization.html) | 瓶頸判斷、stutter、cvar、checklist |
| [版本演進、案例與影片查證](./05-history-practice.html) | 時間線、遊戲案例、學習路線 |
| [原始碼:Nanite](./06-source-nanite.html) | 建置、資料格式、執行期 pass |
| [原始碼:Lumen](./07-source-lumen.html) | Surface Cache、probe、MegaLights |
| [原始碼:Renderer、VSM、TSR](./08-source-renderer.html) | pass 順序、Scalability 實際數值 |
| [實拍對比:幾何與陰影](./09-compare-geometry-shadows.html) | 開關前後圖與條件 |
| [實拍對比:光照與畫面](./10-compare-lighting-image.html) | Lumen、MegaLights、超解析 |
| [開案前評估](./11-preproduction.html) | 版本、授權、硬體、風險、PoC |

## 應用案例

- 畫面掉幀:先用 `stat unit` 分 Game、Draw、GPU,再決定要查 Nanite、Lumen 或 VSM(第 4 章決策樹)。
- 主機 60 fps 專案:Scalability 的 Epic 級對應 30 fps,High 級才是 60 fps,預算要從 High 起算。
- 看到「UE4 對 UE5」比較影片:先確認比的是不是同引擎關掉新功能的模式,起點影片就有這個情況。

## 附錄:查證紀錄

逐條紀錄在各章末尾。章節由多個研究代理分寫,總覽與本頁依各章重點整理,未逐條重讀一手來源;各章實驗都沒有實機執行。

## 相關筆記

- [[unreal-engine-mcp-claude-game-dev-reality-check]] — 用 AI agent 操作 Unreal 的實測
- [[blender-previz-mcp-ai-video]] — 3D 場景與鏡頭的 agent 工作流
- [[code-driven-ai-illustrations-svg-blender-vs-image-models-why-qq]] — 程式生成畫面與影像模型的取捨
- [[gta-v-frame-rendering-graphics-study-deferred-gbuffer-devidxu]] — GTA V 延遲渲染流程拆解

## 來源

- 起點影片:https://www.youtube.com/watch?v=63KFrstqZf4 (無字幕,以 faster-whisper large-v3-turbo 轉錄,非官方字幕)
- 一手來源清單見各章「來源」節。
