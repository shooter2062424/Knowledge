# Blender + Three.js 三種玩法:GLB 管線、AI + Blender MCP、AI 直接寫 Three.js(愛文芒果 / oceanads_dev)

> 影片:[最近爆火的 Blender + Three.js 是什麼?互動網站、3D 遊戲、3D 影片全都能做!三大玩法一次講透](https://youtu.be/LTSHPjxuwlw)|頻道:oceanads_dev(主持人「愛文芒果」)|2026-11-27|6:28(官方字幕,帶時間)
>
> ⚠️ **自我推廣**:影片後段以作者自己的 3D 網頁麻將《這局不對勁R》作實戰案例(免費試玩,說明欄附網址)。我沒有開啟試玩頁,案例內容皆為作者自述。
>
> 核實:clone `ahujasid/mcp-for-blender` 讀 README 與 `server.py`;讀 Blender 官方 5.2、5.3 發行說明(Pipeline & I/O、Rendering)。**影片裡的 X 貼文與觀看數我沒有逐一開啟**,標未能核實。

## TL;DR

- **分工**:Blender 是免費開源的 3D 工廠(建模、材質、骨架、動畫、算圖);Three.js 是讓網頁跑 3D 的 JavaScript 函式庫,免下載、手機電腦開網址即用([0:50 起](https://youtu.be/LTSHPjxuwlw?t=40))。
- **三條路**:①經典管線 Blender→GLB→Three.js;②AI + Blender MCP;③AI 直接寫 Three.js(零模型檔)。
- **選法**:寫實角色、骨骼動畫、高畫質 3D 影片選 ②;機械拆解、產品互動、免下載快速原型選 ③;要精緻美術又要網址即玩,就 Blender 做資產、Three.js 上網頁([4:02 起](https://youtu.be/LTSHPjxuwlw?t=232))。
- **三個坑**:面數與 Draw Call、模型與貼圖不壓縮、迷信 AI 3D 一步到位。

## 1. 三條路線

```mermaid
flowchart TD
    G["目標:3D 內容"] --> A["①經典管線<br/>Blender 建模與烘焙光影"]
    A --> A2["匯出 GLB<br/>Draco 或 Meshopt 壓縮"]
    A2 --> W["Three.js 網頁"]
    G --> B["②AI + Blender MCP<br/>AI 寫 Python 操縱 Blender"]
    B --> B2["靜態圖、3D 影片、遊戲資產"]
    B2 --> A2
    G --> C["③AI 直接寫 Three.js<br/>程式碼即時生成 零模型檔"]
    C --> W
```

### ①經典管線([1:39 起](https://youtu.be/LTSHPjxuwlw?t=89))

Blender 建模 → 把光影「烘焙」進貼圖 → 用 Draco 或 Blender 5.2 內建的 Meshopt 壓縮匯出 `.glb` → 丟進 Three.js。影片稱這是最穩、畫質上限最高的路線;舉例有「213 萬觀看的 3D 人體解剖互動網站,靠壓縮把 900 MB 模型壓到 28.6 MB」([2:04 起](https://youtu.be/LTSHPjxuwlw?t=114))。

- ✅ **Blender 5.2 LTS 的 glTF 匯出器新增 `EXT_meshopt_compression` 與 `KHR_meshopt_compression`**(官方 5.2 發行說明 Pipeline & I/O),影片說法屬實。
- **未能核實**:900 MB→28.6 MB、213 萬觀看、各作品是否都走此路線(我沒開那些貼文)。

### ②AI + Blender MCP([2:21 起](https://youtu.be/LTSHPjxuwlw?t=131))

裝開源外掛,Claude Code 一行 `claude mcp add blender`,AI 寫 Python 操縱 Blender,建模、打燈、運鏡、算圖一條龍;影片舉例作者「從沒開過 Blender」就做出寫實 MacBook、15 秒老車站月台影片(AI 操縱 Blender 算圖,非 AI 生影片)、上 Steam 頁面的釣魚遊戲([2:40 起](https://youtu.be/LTSHPjxuwlw?t=150))。

我讀 repo 的結果:

| 項目 | 影片 | 核實 |
|---|---|---|
| 星數 | 約三萬六千 | ✅ GitHub 當下 36,189 星,MIT |
| 指令 | `claude mcp add blender uvx mcp-for-blender` | ✅ README 的 Claude Code 區塊完全相同 |
| 專案名 | MCP for Blender | ✅ README:**前身叫 `blender-mcp`**,套件改名 `mcp-for-blender`,舊設定仍可用;README 聲明「第三方整合,非 Blender 官方」 |
| 能力 | 建模、打燈、運鏡、算圖 | ✅ 九個工具:`execute_blender_code`(在 Blender 內跑 Python)、`look`(視口/相機/多視角截圖)、`get_scene_info`、`generate_3d`(Tripo、Hunyuan3D、Hyper3D Rodin、Meshy)、`generate_gaussian_world`(World Labs,需 Blender 5.3+)、`search_assets`/`import_asset`(Poly Haven、Sketchfab、Poly Pizza)、`get_addon_status`、遙測控制 |
| 「結合 Tripo 生角色再進 Blender 綁骨架」 | 可行 | ✅ README 有 Tripo 與 Meshy 整合;Premium 免自備金鑰,自備金鑰則各平台另計費 |

⚠️ **影片沒提的風險**:

- `execute_blender_code` 可在你的 Blender 裡**執行任意 Python**,README 警告「務必先存檔」。這等於讓 AI 有權在你電腦上跑程式,不要對來路不明的 prompt 或場景使用。
- **遙測**:預設會送一筆最小匿名使用紀錄(安裝 ID、工具名、成敗、耗時、版本、作業系統、時間戳);prompt、生成程式、截圖、場景資料需明確 opt-in 才收。完全關閉用環境變數 `DISABLE_TELEMETRY=true uvx mcp-for-blender`。
- Poly Pizza 約 69% 為 CC-BY,商用要署名(README 另有說明);Poly Haven 為 CC0。
- 另有「Premium」付費方案,免自備 API 金鑰直接用生成器。

### ③AI 直接寫 Three.js([3:13 起](https://youtu.be/LTSHPjxuwlw?t=183))

不要模型檔,整個世界由純程式碼即時算出:可一鍵爆炸拆解的火車、機械章魚、三句提示詞做雨夜日本便利店、40 分鐘做像素冒險、WebGPU 雨夜加油站、不到 1 MB 的日式 3D 官網、iPhone 深度感測點雲([3:16–4:00](https://youtu.be/LTSHPjxuwlw?t=186))。這些都是作者引用的 X 作品,**我未逐一開啟,效果與耗時未能核實**。

- Three.js 本身:MIT,GitHub 約 11.97 萬星,最新釋出 r187(2026-10-30)。✅ 我查 GitHub API。
- 影片說 Three.js「支援 WebGL 與 WebGPU」:我沒讀文件頁,**未能核實**,動手前查官方文件的 WebGPU renderer 說明。

## 2. 實戰案例:《這局不對勁R》([4:29 起](https://youtu.be/LTSHPjxuwlw?t=259))

台灣 16 張麻將,3D 牌桌與光影在瀏覽器用 Three.js 即時算,免費免下載;手機直拿自動放大手牌、橫拿看完整牌桌、傾斜手機視角微動;角色從三視圖,用 Tripo 與混元 3D 比對,再進 Blender 清理網格。⚠️ 作者自述,**我沒試玩**。這是三條路混用的例子:AI 生草稿→Blender 修→Three.js 上網。

## 3. 新手三個坑([5:13 起](https://youtu.be/LTSHPjxuwlw?t=303))

| 坑 | 影片建議 | 我的查證 |
|---|---|---|
| 面數與 Draw Call 失控,手機發燙掉幀 | 場景壓在 5–10 萬面;重複物件用 `InstancedMesh` | `InstancedMesh` 是 Three.js 的真實 API(同一幾何一次繪製多份);**5–10 萬面是作者經驗值,不是官方上限**,實際看目標裝置跑分 |
| 模型貼圖沒壓縮,載入轉圈 | Blender 烘焙光影;Draco 或 Meshopt;貼圖 WebP 或 KTX2,「載入快十倍」 | Meshopt 匯出 ✅(見上);「十倍」未能核實,依模型而定 |
| 迷信 AI 3D 一步到位 | 道具草稿用 AI,主角進 Blender 檢查破面、UV、軸心點 | 合理做法;呼應 README 對 `generate_3d` 後續綁骨架的流程 |

## 4. 我的判讀

- 三條路不是互斥,而是「**資產重不重、要不要互動、要不要免下載**」三個旋鈕。需要寫實角色走 ①②;需要輕量互動走 ③。
- ②的瓶頸在 AI 能不能把 Blender 操作做對並**看見結果**:README 的 `look` 工具(多視角截圖)正是回饋迴圈,與 [[unreal-engine-mcp-claude-game-dev-reality-check]] 的結論一致:小而明確的任務快,大而模糊的需求會悶聲偷工。
- 影片以展示為主,**沒有給失敗率、耗時與成本數字**;「零基礎也能做」的觀感來自挑出的成功案例。

## 應用案例

- **產品展示頁**:Blender 建產品、烘焙光影、Meshopt 壓縮成 GLB,Three.js 做可旋轉頁面;先量手機載入時間再上線。
- **3D 動畫短片**:用 Blender MCP 讓 AI 擺鏡頭與燈光並算圖,鏡頭完全可控,和 AI 生影片不同,可改參數重算。
- **互動說明頁**:讓 AI 用純 Three.js 寫「爆炸圖」示意零件,無模型檔,首次載入小。
- **預防事故**:對 MCP 先存檔,不確定的 prompt 不要讓 `execute_blender_code` 直接跑;不想上傳使用統計就設 `DISABLE_TELEMETRY=true`。

## 相關筆記

- [[unreal-engine-mcp-claude-game-dev-reality-check]]:同類「用 MCP 讓 Claude 直接操作 3D 引擎」的真實水位
- [[claude-fable-5-2-one-prompt-games-saltline-gears-snes-why-qq]]:一句提示做網頁遊戲的成本與限制
- [[ai-orchestrators-32-tools-seven-dimensions]]:Claude Code 與周邊工具的選型
- [[claude-code-mods-explained]]:Claude Code 擴充機制

## 來源

- 影片:[https://youtu.be/LTSHPjxuwlw](https://youtu.be/LTSHPjxuwlw)(oceanads_dev,2026-11-27,官方 zh-Hans/zh-TW 字幕,帶時間;說明欄含章節與資源清單)
- [ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender)(clone 讀 README、`src/blender_mcp/server.py`;官網 https://www.mcp-for-blender.com)
- Blender 官方發行說明:https://developer.blender.org/docs/release_notes/5.2/pipeline_io/ 、 https://developer.blender.org/docs/release_notes/5.3/pipeline_io/
- Three.js:https://github.com/mrdoob/three.js 、官方範例 https://threejs.org/examples/
- 說明欄另列(未讀):Codrops〈Blender to Three.js and Back: 10 Tips〉https://tympanus.net/codrops/2026/08/24/blender-to-three-js-and-back-10-tips-for-a-better-workflow ;X 貼文清單 @DDJCXX、@0xKense1、@DVLPLONDON、@scottstts 等
- 無業配聲明;作者推廣自家免費遊戲。
