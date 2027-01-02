# 一個人做 3D 遊戲的資產管線:Codex + Claude Code + Gemini 串起建模、場景、動作與 2D 像素(愛文芒果 / oceanads_dev)

> 來源:[一個人也能做 3D 遊戲！我用 Codex + Claude Code + Gemini 打通角色建模、場景量產、動作與 2D 像素全流程](https://youtu.be/47WjVPZklmU)|頻道:oceanads_dev(主持人「愛文芒果」,UCKt07TedCn8mTd1YDVEvhgw)|2026-11-30|10:48|官方/自動字幕,含時間
>
> ⚠️ **作者自家產品**:影片以作者的 3D 網頁麻將《這局不對勁R》的角色「雪乃」當範例,說明欄也附了遊戲試玩網址。本筆記**沒有開啟試玩頁**;影片中所有遊戲相關的成績與數字都是作者自述。

## 重點整理

- **一句話結論**:作者的主張是,一個人做遊戲的關鍵不是工具越多越好,而是把「建模、精修、場景、動畫、2D 素材」串成一條可以反覆使用的 AI 管線;判斷是否合格的標準是 AI Agent 能穩定做出你腦中畫面約 **80%** 的還原度。([0:00 開場](https://youtu.be/47WjVPZklmU?t=0), [10:22 結論](https://youtu.be/47WjVPZklmU?t=612))
- **三個可複用的觀念**:①數位資產會一路累積(角色、骨架、材質、工作流都能拿去下一款遊戲);②角色要做動作就必須用標準骨架綁定(Rigging);③以 80% 還原度作為驗收門檻。([7:42 起](https://youtu.be/47WjVPZklmU?t=452))
- **工具分工**(影片的實際用法):
  - **Tripo Studio MCP**:從圖片生 3D 模型,可在 Codex / Claude Code 等 agent 內直接呼叫,不必另外開網頁、也不必另外申請 API key(影片說法,見附錄查證)。
  - **Claude Code + Blender MCP Bridge**:讓 agent 用 98 個 MCP 工具操作 Blender,完成減面、拓撲、綁骨、材質、算圖等流程。
  - **Unity + lilToon**、**Godot**、**Three.js**:分別對應二次元角色、場景量產與網頁即時場景。
  - **NVIDIA MotionBricks**:即時動作生成,影片用來說明「角色自動適應姿態、即時切換動作」的概念。
  - **pixel-art-fixer**:把 AI 產的「假像素」圖洗成 1x 的真像素圖。
- **角色打磨的四層提示詞**(雪乃案例,影片 8:42 起):A 直接指出部位問題 → B 鎖定原稿不能動的地方 → C 加上技術美術規格(身高、面數上限、原點 Z=0、命名) → D 強制每次修改都輸出正面/側面/背面/線框四張截圖,沒過 Done Criteria 不准停。
- **三個建模小技巧**(作者自述):生成人物時雙手要張開(大字型),避免袖子與身體在後續微調時黏在一起;特殊服裝、頭髮、配件分開生成;定稿設定圖時正面、側面、左右 45 度與背面要出齊再交給 Tripo。([2:17 起](https://youtu.be/47WjVPZklmU?t=127))

## 影片架構

| 時間 | 段落 | 重點 |
|---|---|---|
| [0:00](https://youtu.be/47WjVPZklmU?t=0) | 開場 | 一個人做遊戲的四大關卡:3D 建模、場景與動畫量產、2D 像素素材;以雪乃示範 A/B/C/D 提示詞。 |
| [1:03](https://youtu.be/47WjVPZklmU?t=53) | Tripo Studio MCP | 官方 MCP 可讓 agent 直接生模型;作者稱與 API 版做的盲測品質幾乎一樣。 |
| [2:00](https://youtu.be/47WjVPZklmU?t=110) | 重拓撲前後 | 粗方塊臉無法做表情 → 眼周與嘴部出現環狀布線、全身為四邊形。 |
| [2:17](https://youtu.be/47WjVPZklmU?t=127) | 三個 Tripo 小技巧 | 張開雙手、服裝分開生成、設定圖出齊四個角度。 |
| [2:57](https://youtu.be/47WjVPZklmU?t=167) | 二次元精修管線 | 頭身分開生成再縫合、用 AI agent 寫 11 支腳本(Blender Python 7 支、Unity C# 4 支)、lilToon 材質。 |
| [3:59](https://youtu.be/47WjVPZklmU?t=229) | Blender MCP Bridge | 98 個 MCP 工具;三步設定(Blender 外掛 → `uvx` 啟動 → `claude mcp add`)。 |
| [4:31](https://youtu.be/47WjVPZklmU?t=261) | 11 個免費 Blender 外掛 | 作者說原貼文寫 13 個、實際點名 11 個;分為骨架、動畫、UV/上色、打光與匯出四類。 |
| [5:09](https://youtu.be/47WjVPZklmU?t=299) | Hollow Warden | Claude Code 寫 bpy 腳本跑完 8 步:降面、法線貼圖轉換、綁骨、布料骨、浮空與下擺波動。 |
| [5:46](https://youtu.be/47WjVPZklmU?t=336) | 暗黑小騎士 ASH | 另一位海外開發者以 Claude Code 綁骨,做待機、轉身、走路三套動作。 |
| [6:12](https://youtu.be/47WjVPZklmU?t=362) | 場景量產與即時動畫 | Godot × Tripo 的沙漠場景;Three.js 無盡草原範例;MotionBricks。 |
| [7:33](https://youtu.be/47WjVPZklmU?t=443) | 三個核心觀念 | 資產可累積、必須有標準骨架、80% 還原度的驗收門檻。 |
| [8:17](https://youtu.be/47WjVPZklmU?t=487) | 雪乃實戰 A/B/C/D | 初稿(混元與 Tripo 生成)的側鼻太尖、後腦勺髮絲黏一團 → 清理後的遊戲版本。 |
| [9:40](https://youtu.be/47WjVPZklmU?t=570) | 彩蛋:2D 像素 | pixel-art-fixer:不到一秒偵測網格,輸出 1x 原生像素圖。 |
| [10:05](https://youtu.be/47WjVPZklmU?t=595) | 資源整理 | 說明欄整理所有工具與連結(作者濾掉了廣告)。 |

## 流程

```mermaid
flowchart LR
  A["設定圖(正/側/45度/背)"] --> B["Tripo Studio MCP 生成 3D 灰模"]
  B --> C["重拓撲: 四邊形與環狀布線"]
  C --> D{"角色路線"}
  D -->|"二次元"| E["Blender Python 接頭身、驗比例"]
  E --> F["Unity C# 套 lilToon 材質"]
  D -->|"自動化綁骨"| G["Claude Code + Blender MCP Bridge"]
  G --> H["bpy 腳本: 降面、貼圖、綁骨、布料骨"]
  H --> I["每頂點骨骼數 上限 4"]
  B --> J["場景道具批次生成"]
  J --> K["Godot 擺放 / Three.js 網頁場景"]
  M["MotionBricks 即時動作"] --> K
  F --> N["引擎內驗收"]
  I --> N
  K --> N
  N --> O["Look 步驟: 正/側/背/線框截圖比對"]
  O -->|"未達 80% 還原"| A
```

## 實際案例與截圖

![重拓撲前後對照,影片約 2:05(字幕段 2:00 起)。左為粗方塊臉、右為環狀布線的臉與四邊形身體。](assets/codex-claude-gemini-3d-game-asset-pipeline-oceanads-20261130/retopo-before-after-0205.jpg)

*圖 1:[2:00 重拓撲前後](https://youtu.be/47WjVPZklmU?t=110)。影片的說法是重拓撲後眼周與嘴部才有可以做表情的布線。截圖取自影片畫面,未另外核實模型面數。*

![Blender MCP 的 bpy 八步流程示意,影片約 5:15(字幕 5:13 起)。畫面左側為 Hollow Warden 的模型。](assets/codex-claude-gemini-3d-game-asset-pipeline-oceanads-20261130/hollow-warden-bpy-pipeline-0515.jpg)

*圖 2:[5:13 Claude Code 寫 bpy 腳本跑 8 步](https://youtu.be/47WjVPZklmU?t=303)。畫面只顯示流程標題與成品縮圖,逐步的面數與骨頭數都是作者自述(見附錄)。*

![雪乃對照,影片約 8:29(字幕 8:29 起)。左為初稿,右為清理與打磨後的遊戲版本。](assets/codex-claude-gemini-3d-game-asset-pipeline-oceanads-20261130/xuenai-prompt-comparison-0829.jpg)

*圖 3:[8:29 雪乃實戰對照](https://youtu.be/47WjVPZklmU?t=499)。這是作者自家遊戲的角色,畫面中的「初稿 vs 成品」差異是作者自己的對照,我沒有開啟遊戲實測。*

![Godot 沙漠場景實作,影片約 6:21(字幕 6:16 起)。紅色岩壁、黃色沙地與道具散落其間。](assets/codex-claude-gemini-3d-game-asset-pipeline-oceanads-20261130/godot-desert-scene-0621.jpg)

*圖 4:[6:21 Godot × Tripo 沙漠區域](https://youtu.be/47WjVPZklmU?t=371)。影片說明為「一個下午做出整片沙漠區域的四步循環」。這是一位前微軟獨立開發者的作品(作者引用);道具來自 Tripo 批次生成。*

## 45 秒精華版畫面導覽(Shorts)

> 2026-12-05 同頻道發布 [一個人也能做 3D 遊戲！45 秒看完 AI 做遊戲全管線](https://youtube.com/shorts/HbjyjH5Im38),是本篇長片的濃縮版,沒有新增主張;畫面上補了各案例的原作者帳號。時間為 Shorts 內時間,字幕為官方 zh-TW。數字皆為作者自述,查證見附錄。

![第一站建模|420](assets/codex-claude-gemini-3d-game-asset-pipeline-oceanads-20261130/s01-tripo-mcp.jpg)

*0:11 第一站建模:Tripo Studio MCP 接 Claude Code / Codex。畫面標示範例角色。*

![官方頁畫面 studio.tripo3d.ai/mcp,標語是在對話中使用 Studio 的 3D 工具、使用自己的 Studio 點數|420](assets/codex-claude-gemini-3d-game-asset-pipeline-oceanads-20261130/s02-tripo-page.jpg)

*0:12 官方頁畫面 `studio.tripo3d.ai/mcp`,標語是在對話中使用 Studio 的 3D 工具、使用自己的 Studio 點數。*

![頭髮網格左右對照|420](assets/codex-claude-gemini-3d-game-asset-pipeline-oceanads-20261130/s03-hair-topology.jpg)

*0:14 頭髮網格左右對照:左標 API / CLI,右標 Studio MCP → Blender(來源標記 @baku_lab)。*

![11 支 AI 寫的腳本清單,畫面可見 Unity C# 的 ShoulderLilToonImport.cs、AnimeGirlLilToonCapture.cs 等(@Goguma_93)|420](assets/codex-claude-gemini-3d-game-asset-pipeline-oceanads-20261130/s04-scripts.jpg)

*0:15 11 支 AI 寫的腳本清單,畫面可見 Unity C# 的 `ShoulderLilToonImport.cs`、`AnimeGirlLilToonCapture.cs` 等(@Goguma_93)。*

![起點|420](assets/codex-claude-gemini-3d-game-asset-pipeline-oceanads-20261130/s05-gray-model.jpg)

*0:17 起點:Tripo 原始灰模。*

![終點|420](assets/codex-claude-gemini-3d-game-asset-pipeline-oceanads-20261130/s06-unity-liltoon.jpg)

*0:19 終點:Unity + lilToon 的二次元角色。*

![Claude Code 操作 Blender|420](assets/codex-claude-gemini-3d-game-asset-pipeline-oceanads-20261130/s07-remesh.jpg)

*0:23 Claude Code 操作 Blender:395,358 面降到 80,014 面(@0xKense1,作者自述)。*

![自動綁 129 根骨頭,下擺一排布料骨清楚可見|420](assets/codex-claude-gemini-3d-game-asset-pipeline-oceanads-20261130/s08-bones.jpg)

*0:24 自動綁 129 根骨頭,下擺一排布料骨清楚可見。*

![綁好後的成品在 Blender 內的畫面|420](assets/codex-claude-gemini-3d-game-asset-pipeline-oceanads-20261130/s09-boss.jpg)

*0:26 綁好後的成品在 Blender 內的畫面。*

![Godot × Tripo 的沙漠區域(@zer0point_eth)|420](assets/codex-claude-gemini-3d-game-asset-pipeline-oceanads-20261130/s10-desert.jpg)

*0:29 Godot × Tripo 的沙漠區域(@zer0point_eth)。*

![NVIDIA MotionBricks 動作示範|420](assets/codex-claude-gemini-3d-game-asset-pipeline-oceanads-20261130/s11-motionbricks.jpg)

*0:30 NVIDIA MotionBricks 動作示範。*

![MotionBricks|420](assets/codex-claude-gemini-3d-game-asset-pipeline-oceanads-20261130/s12-parkour.jpg)

*0:32 MotionBricks:翻越、閃避等動作銜接。*

![pixel-art-fixer 偵測假像素的網格(@aiiii498,MIT)|420](assets/codex-claude-gemini-3d-game-asset-pipeline-oceanads-20261130/s13-pixel-grid.jpg)

*0:34 pixel-art-fixer 偵測假像素的網格(@aiiii498,MIT)。*

![清理後的原生像素圖|420](assets/codex-claude-gemini-3d-game-asset-pipeline-oceanads-20261130/s14-pixel-frog.jpg)

*0:36 清理後的原生像素圖。*

![驗收標準|420](assets/codex-claude-gemini-3d-game-asset-pipeline-oceanads-20261130/s15-eighty.jpg)

*0:39 驗收標準:左「腦中的畫面」(設定圖)、右「AI 做出來」(3D 模型),八成還原才算合格。*

## 延伸：影片提到但沒細講的概念

### Tripo Studio MCP 與 MCP 本身

- **MCP(Model Context Protocol)**:一個開放標準,讓 AI 應用(Claude、ChatGPT、Cursor 等)用統一介面連到外部工具與資料來源。把 3D 生成服務做成 MCP 伺服器,等於讓 agent 可以像呼叫函式一樣生模型。
  - 一手來源:[MCP 官方介紹](https://modelcontextprotocol.io/docs/getting-started/intro)(已讀摘要):「MCP (Model Context Protocol) is an open-source standard for connecting AI applications to external systems.」
  - 查證判定:**已核實**(概念與定義)。
- **Tripo Studio MCP**:影片主張支援 Codex、Claude Code、Cursor、Manus,安裝只要兩行指令加登入授權、免 API key、直接扣 Studio 點數。
  - 官方頁面 `studio.tripo3d.ai/mcp` 與 `tripo3d.ai` 產品文件皆回 **403**,依規定未重試、未繞過。搜尋摘要提到官方文件列出的客戶端與指令形式,但摘要不能當作已讀原文。
  - 查證判定:**未能核實**(支援清單、安裝指令、點數計費)。

### 重拓撲(Retopology)

- 把 AI 生成或掃描的高面數、雜亂三角面網格,重新畫成乾淨的四邊形網格,讓變形(表情、骨架)時不會破面。影片的重點是眼周與嘴部要有環狀布線。
- 一般做法可以用 Blender 的手動重拓撲或 Quad Remesher 之類的工具;本筆記沒有查證影片裡使用的具體工具設定。
- 查證判定:**概念成立**(業界通用說法),影片中「前後對比」屬作者作品展示,**未能核實**其數據。

### Blendshapes(變形目標 / Shape Keys)

- 同一個網格存多組變形形狀,用權重混合出表情或體型。影片說植入「24 種表情體型變形」與「51 個關節」。
- 本筆記未能讀取 Blender 手冊頁面(回 403),所以無法引用原文;概念本身是 Blender 與 Unity 的標準功能。
- 查證判定:**概念成立**;影片的 24 種、51 關節數字 **未能核實**。

### NVIDIA MotionBricks

- 來源:[NVIDIA 官方專案頁](https://nvlabs.github.io/motionbricks/)、[arXiv 2604.24833 摘要](https://arxiv.org/abs/2604.24833)、[程式碼倉庫 nvlabs/motionbricks](https://github.com/NVlabs/motionbricks)(皆為摘要讀取)。
- 「350,000 段動作」:專案頁寫「effectively modeling a dataset of over 350,000 motion clips with a single model」。**已核實**。
- 「TensorRT 本機即時跑」:專案頁寫 runtime 含 Warp、Newton、TensorRT 後端;倉庫說明寫 TensorRT 需要 NVIDIA GPU。**已核實**(後端與 GPU 需求)。摘要中的 15,000 FPS / 2 ms 是作者論文自報數字。
- 「Smart Primitive Editor 設目標姿勢」:專案頁與倉庫都提到 Smart Primitive Editor,用來設計「不必重新訓練」的互動。**已核實**。
- 授權:程式碼 Apache 2.0、模型為 NVIDIA Open Model Agreement、範例動作為 NVIDIA Sample Data Evaluation License、文件 CC-BY-4.0(倉庫說明)。
- 注意:影片把它說成「即時動作」工具;論文自報的效能是在作者的設定下得到的,未在本機執行。

### pixel-art-fixer(Retro Diffusion)

- [倉庫](https://github.com/Retro-Diffusion/pixel-art-fixer):README 寫「Convert fake 'pixel art' into real, grid-aligned pixel art. Image processing only, no model required.」輸出為 1x 原生像素圖,需以最近鄰縮放顯示。
- 授權:**MIT**(已核實)。免費網頁版:README 連到 `retrodiffusion.ai/pixel-art-fixer`,網頁版為神經網路版本(README 說法,未開啟網頁)。
- 查證判定:**已核實**(授權與功能);網頁版的存在 **已核實**(README 連結),但未實際開啟使用。

### MengTo/Skills(Three.js 的 Codex 技能)

- [倉庫](https://github.com/MengTo/Skills):授權 **MIT**(已核實)。摘要讀取到的三個效果是:
  1. **3D Sky Background**:相機正確的天空、地平線霧與陽光,光照可從白天延續到夜晚。
  2. **Animated Pixel Backgrounds**:在靜態像素場景加上雨、倒影、搖晃的常春藤與閃電。
  3. **Rain on Controls**:雨絲撞擊曲面 UI、聚集後沿表面流下。
- 查證判定:**已核實**(授權與三個效果的摘要;未逐檔讀取技能內容)。影片說「日出、黃昏、雨天、夜晚無縫切換」是對應其中一個作品的展示,**未能核實**。

### lilToon(Unity 二次元 shader)

- [倉庫 lilxyzw/lilToon](https://github.com/lilxyzw/lilToon):授權 **MIT**,描述為「Feature-rich shaders for avatars」(已核實)。
- 查證判定:**已核實**(授權與用途);影片中韓國開發者的實際用法 **未能核實**。

### 「每頂點最多 4 根骨頭」的標準做法

- 影片說法:「嚴格限制每頂點 ≤ 4 根骨頭」。
- 一手來源:[Unity 手冊 Skinned Mesh Renderer(Quality 設定)](https://docs.unity.com/en-us/engine/current/manual/assets-and-media/asset-types/mesh/components-reference/class-skinned-mesh-renderer)(原網址會 302 轉址,我依轉址後的官方網址讀取):「Sets a runtime cap for the maximum number of bones that can affect a vertex.」選項 `4 Bones` 為「Use up to four bones per vertex」;要超過四根骨頭必須選 `Auto` 並把 Skin Weights 設成 Unlimited。
- 查證判定:**已核實**。這是遊戲引擎中常見的每頂點骨骼上限,影片的「≤4」與之一致。

## 應用案例

**案例一:獨立開發者做一個角色的最短路徑(以雪乃為例)**

1. 用 Codex 或 Claude Code 叫 Tripo 生成 3D 灰模,先用 A 層提示詞指出「側面鼻尖太突兀、後腦勺髮絲黏成一塊」。
2. 用 B 層提示詞鎖定不能動的部分:「保留紅色髮帶、齊瀏海與袴裙雪花圖案,只調整下巴線條與後腦勺層次」。
3. 用 C 層加上規格:「身高 1.62 公尺、面數壓在 2 萬面內、原點放雙腳底中心 Z=0、所有物件命名乾淨」。
4. 用 D 層要求每次修改後輸出正面、側面、背面、線框四張截圖,沒過 Done Criteria 不准停。
5. 通過後把 FBX/GLB 交給 Unity + lilToon 套材質。

這套流程的價值在於「可驗收」:每一輪的截圖都能拿來和設定圖比對,而不是靠感覺說「差不多」。

**案例二:批次生成遊戲場景道具(Godot)**

把 20 多張道具概念圖(影片說法是先在 Godot 實機畫面上疊圖發想)丟進 Tripo Agentic Canvas 批次生成,影片說每個道具輸出為 5,000 quad 與 2K 無光照貼圖的 GLB(此數字未能核實),最後匯回 Godot 依概念圖擺放。風格由你自己的概念圖決定,而不是由生成器決定。

**案例三:用 Blender MCP 把一個重複的綁骨工作自動化**

若你每個角色都要做「降面到 8 萬面、轉換法線貼圖為 2048px OpenGL、綁骨並限制每頂點 4 根骨頭」,可以把這些步驟寫成 bpy 腳本,讓 Claude Code 透過 Blender MCP Bridge 逐步執行,最後用截圖驗收。注意:這些步驟需要你自己確認骨架與權重是否合理,不是按下去就完成。

**案例四:2D 像素角色的素材清理**

AI 生成的角色圖常是「假像素」(放大後的模糊、格子不齊)。用 pixel-art-fixer 先偵測網格,再把圖洗成 1x 的真像素,之後用最近鄰縮放匯入遊戲引擎,避免後續縮放時邊緣發糊。

## 附錄:查證紀錄

| 主張 | 判定 | 依據 |
|---|---|---|
| Blender MCP Bridge 有 98 個 MCP 工具 | 部分核實 / 存疑 | 倉庫 README 寫 98 tools;靜態計數 `types.Tool(` 定義為 105 個(未執行程式碼,原因未確認) |
| 安裝:`uvx blender-mcp-bridge serve` | 已核實 | README 原文 |
| 接上 Claude Code:`claude mcp add --transport http blender http://127.0.0.1:8008/mcp/` | 已核實 | README 原文 |
| Blender 側「Start MCP Server」在 N 側欄 | 已核實 | README:`N` → Blender MCP → Start MCP Server |
| Blender MCP Bridge 授權 MIT | 已核實 | 倉庫 LICENSE 檔(shallow clone 後讀取,已刪除) |
| Tripo Studio MCP 支援 Codex / Claude Code / Cursor / Manus | 未能核實 | 官方頁 403;僅搜尋摘要提及,不作為已讀依據 |
| Tripo MCP 免 API key、扣 Studio 點數 | 未能核實 | 官方頁 403 |
| Tripo MCP 與 API 版盲測品質幾乎相同 | 未能核實 | 作者自述,無來源 |
| 原貼文寫 13 個外掛、實際點名 11 個 | 未能核實 | 原貼文 x.com 回 402,未能讀取;另外說明欄列出的名稱是 10 個項目(若把 PSK 與 PSA 分開計算則為 11) |
| Spring Bones | 已核實(存在) / 授權未標示 | 倉庫 `artellblender/springbones` 讀取;README 寫 Blender 2.8;無授權聲明 |
| ActionPoser | 已核實 | 倉庫 `Arminando/ActionPoser` 授權 GPL-2.0 |
| AnimAide | 未能核實 | 搜尋只找到列表描述,未找到倉庫或授權 |
| UVgami | 已核實 | 倉庫 `DanielBoxer/UVgami` 授權 GPL-3.0 |
| Ucupaint | 已核實 | 倉庫 `ucupumar/ucupaint` 授權 GPL-3.0 |
| Material Combiner | 已核實(倉庫) | 倉庫 `Grim-es/material-combiner-addon` 授權 GPL-3.0;影片未指明是哪一個倉庫,此為最相符的結果 |
| LightStudio | 部分核實 | 倉庫 `leomoon-studios/leomoon-lightstudio` 存在;授權名稱頁面未顯示,未能核實 |
| Camera Shakify | 已核實 | 倉庫 `EatTheFuture/camera_shakify` 程式碼 GPL-3.0、震動資料 CC0;0.5 以上需 Blender 4.4 |
| PSK/PSA 直出 Unreal | 已核實 | 倉庫 `DarklightGames/io_scene_psk_psa` 授權 GPL-3.0,描述為 Unreal PSK/PSA 的匯入與匯出 |
| Hollow Warden:395,358 面 → 80,000 面 | 未能核實 | 作者自家案例,無外部來源 |
| Hollow Warden:129 根骨頭、51 人體骨含五指、78 根布料骨 | 未能核實 | 同上 |
| 每頂點 ≤ 4 根骨頭是標準做法 | 已核實 | Unity 手冊 Skinned Mesh Renderer:`4 Bones` 為「up to four bones per vertex」 |
| MotionBricks 35 萬段動作 | 已核實 | NVIDIA 專案頁與 arXiv 摘要:over 350,000 motion clips |
| MotionBricks 用 TensorRT 本機即時跑 | 已核實(後端與 GPU 需求);「即時」為作者論文自報 | 專案頁:Warp、Newton、TensorRT 後端;倉庫:TensorRT 需 NVIDIA GPU;論文:15,000 FPS / 2 ms(自報) |
| MotionBricks 的 Smart Primitive Editor | 已核實 | 專案頁與倉庫原文 |
| MotionBricks 授權 | 已核實 | 倉庫:程式碼 Apache 2.0,模型 NVIDIA Open Model Agreement |
| MengTo/Skills 為 MIT、三個效果 | 已核實 | 倉庫 MIT;三個技能摘要(3D 天空、動態像素背景、控制項雨滴) |
| pixel-art-fixer 為 MIT、有免費網頁版 | 已核實 | 倉庫 README:MIT;網頁版連結 |
| lilToon 為 Unity 二次元 shader | 已核實 | 倉庫 lilxyzw/lilToon:MIT,描述為 avatar 用 shader |
| Tripo「Agentic Canvas」與「一行指令批量生成 5,000 quad」 | 未能核實 | 官方文件 403;無其他一手來源 |
| Godot × Fable 5.2 × Tripo 的沙漠場景 | 未能核實 | 作者引用的作品;字幕與畫面可見,但無一手來源 |
| 模型名 Fable 5.2 | 已核實(存在於 knowledge) | 既有筆記 [[blender-threejs-three-ways-glb-mcp-code-only-oceanads]] 寫明其為 Claude 系列模型名;本筆記未另行核實其官方發布 |
| 模型名 混元(Hunyuan) | 未能核實 | 影片稱雪乃初稿由「混元與 Tripo」生成;knowledge 內其他筆記也提到混元,但本筆記未查其版本 |
| Gemini / Codex / Claude Code | 已知 | 既有 knowledge 筆記與常識,無需另外查證 |

查證備註:WebFetch 的回傳是摘要模型整理後的內容,不是原始 HTML 全文;上表標「已核實」的項目依的是摘要中可引用的原句或倉庫 LICENSE 檔。Tripo 官方頁、x.com 貼文、Blender 手冊頁分別回 403、402、403,依規定未重試也未繞過。

## 相關筆記

- [[blender-rigging-basics-60s-royal-skies]](60 秒綁骨步驟截圖版)
- [[blender-threejs-three-ways-glb-mcp-code-only-oceanads]](同一頻道 oceanads_dev 的 11-27 影片;Blender + Three.js 三條路線,本篇不合併,僅相互參照)
- [[blender-previz-mcp-ai-video]](Blender MCP 用於前期分鏡與影片的做法)
- [[conceptual-smooth-rigging-skin-stretch-scan-blender-agent-skill]](角色綁骨與蒙皮拉伸的檢查流程)
- [[codex-blender-white-model-cheap-ai-video-shot-control-xuetawuyun-20261009]](Codex + Blender 白膜與方塊白膜的 AI 影片流程)
- [[code-driven-ai-illustrations-svg-blender-vs-image-models-why-qq]](程式生成圖與 Blender 相關的插畫工作流對照)
- [[no-coding-wuxia-pixel-game-with-ai-alchemist-20261228]](AI 做像素風遊戲的實戰案例)

## 來源

- 影片:<https://youtu.be/47WjVPZklmU>(字幕檔與說明欄經 yt-dlp 取得)
- seehiong/blender-mcp-bridge:<https://github.com/seehiong/blender-mcp-bridge>(shallow clone 讀取 README、LICENSE 與工具定義,已刪除)
- Tripo Studio MCP:<https://studio.tripo3d.ai/mcp>(403)、<https://www.tripo3d.ai/product-doc/studio/mcp/mcp-guide>(403)、<https://www.tripo3d.ai/help/mcp/getting-started-with-tripo-studio-mcp>(403)
- MCP 官方介紹:<https://modelcontextprotocol.io/docs/getting-started/intro>
- NVIDIA MotionBricks:<https://nvlabs.github.io/motionbricks/>、<https://github.com/NVlabs/motionbricks>、<https://arxiv.org/abs/2604.24833>
- pixel-art-fixer:<https://github.com/Retro-Diffusion/pixel-art-fixer>
- MengTo/Skills:<https://github.com/MengTo/Skills>
- lilToon:<https://github.com/lilxyzw/lilToon>
- Unity 手冊 Skinned Mesh Renderer:<https://docs.unity.com/en-us/engine/current/manual/assets-and-media/asset-types/mesh/components-reference/class-skinned-mesh-renderer>
- Blender 外掛倉庫:<https://github.com/artellblender/springbones>、<https://github.com/Arminando/ActionPoser>、<https://github.com/ucupumar/ucupaint>、<https://github.com/DanielBoxer/UVgami>、<https://github.com/Grim-es/material-combiner-addon>、<https://github.com/leomoon-studios/leomoon-lightstudio>、<https://github.com/EatTheFuture/camera_shakify>、<https://github.com/DarklightGames/io_scene_psk_psa>
- 未能讀取:原貼文 <https://x.com/ClaudeCode_love/status/2126456284241420707>(402)
