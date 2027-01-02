# Blender + Three.js 三種玩法:GLB 管線、AI + Blender MCP、AI 直接寫 Three.js(愛文芒果 / oceanads_dev)

> 影片:[最近爆火的 Blender + Three.js 是什麼?互動網站、3D 遊戲、3D 影片全都能做!三大玩法一次講透](https://youtu.be/LTSHPjxuwlw)|頻道:oceanads_dev(主持人「愛文芒果」)|2026-11-27|6:28(官方字幕,帶時間)。**2026-12-07 補入三少科技同主題影片,見〈補充〉一節;2026-12-26 補入亚里的 3D 技術分類與對比,見〈補充三〉**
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
| 星數 | 約三萬六千 | ✅ 整理當時 36,189 星(2026-12-07 已 37,567);⚠️ 授權原為 MIT,**2026-11-29 起改 GPL-3.0**(見補充) |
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

## 補充:三少科技 — 用「畫面在哪算」切成三種(2026-12-06)

> 影片:[AI + Blender、Three.js 爆火,各种玩法一期看懂](https://youtu.be/EDYSEqb5YeE)|頻道:三少科技|2026-12-06|10:31。官方只有機器翻成繁中的自動字幕,**改用 Whisper(`large-v3-turbo`)轉錄**,關鍵畫面截圖核對。說明欄含置入式廣告連結(AI 訂閱、API 轉售等),影片本身無業配聲明。
> ⚠️ 內容幾乎全是轉述 X 上的貼文與數字(觀看數、耗時、個數),**我沒有逐一開啟貼文**,這類數字一律標「作者轉述」。

### 核心主張:AI 不畫圖,它寫程式([0:39 起](https://youtu.be/EDYSEqb5YeE?t=29))

與上面愛文芒果那支講「三條路」不同,這支的切法是**算圖發生在誰的機器上**:

```mermaid
flowchart TD
    Q["做的東西是給人看,還是給人玩?"] --> V["只給人看:廣告、短片"]
    Q --> P["給人玩:小遊戲、互動頁"]
    Q --> B["既要好看又要能玩"]
    V --> A["①算在你這邊<br/>AI 寫 Python 操縱 Blender"]
    P --> C["②算在觀眾那邊<br/>AI 直接寫 Three.js 網頁"]
    B --> D["③兩邊分工<br/>你這邊做模型 GLB 觀眾端跑互動"]
```

| 路線 | 畫面在哪算 | 優點 | 代價 | 影片時間 |
|---|---|---|---|---|
| ①Blender(本機渲染) | 你的電腦,逐幀 | 每幀由程式碼決定,角色不走樣、可改任一行 | 要等、要好顯卡 | [1:25 起](https://youtu.be/EDYSEqb5YeE?t=75)、[5:00 起](https://youtu.be/EDYSEqb5YeE?t=290) |
| ②Three.js(觀眾端渲染) | 觀眾手機,約 60 幀/秒 | 只送連結,免渲染免等待 | 越精細手機越吃力;軟形體弱 | [1:35 起](https://youtu.be/EDYSEqb5YeE?t=85)、[5:41 起](https://youtu.be/EDYSEqb5YeE?t=331) |
| ③分工 | 模型在你這做,互動在觀眾端 | 效果最完整 | 要多一道**減面**工序 | [6:20 起](https://youtu.be/EDYSEqb5YeE?t=370)、[7:28 起](https://youtu.be/EDYSEqb5YeE?t=438) |

### ①本機渲染:MCP 與官方/社群版([2:20 起](https://youtu.be/EDYSEqb5YeE?t=130))

- **兩種 Blender MCP**([2:30 起](https://youtu.be/EDYSEqb5YeE?t=140)):官方連接器是 Anthropic 2026-04-28 推出的創意軟體連接器之一([2:34 起](https://youtu.be/EDYSEqb5YeE?t=144)),社群版叫 MCP for Blender([2:51 起](https://youtu.be/EDYSEqb5YeE?t=161)),說明寫與 Blender 基金會無關。
- **社群版 2.4.0 起 MIT→GPL、加付費 Premium**([3:11 起](https://youtu.be/EDYSEqb5YeE?t=181)):✅ 我查 GitHub:該專案 `LICENSE` 檔最近一次更動是 2026-11-29,現為 GPL-3.0,README 有 Premium 區塊(免自備金鑰生成模型/圖/影片);⚠️ 「2.4.0」這個版號我沒對到 tag,**未能核實**;另我先前整理的上一節寫「MIT」,那是舊狀態,**已過時**。
- ❗**官方版本需求:影片說 Blender 5.1 以上**([2:47 起](https://youtu.be/EDYSEqb5YeE?t=157),畫面也寫 5.1,引 lab.blender.org/mcp-server),但 **Anthropic 官方教學頁寫「Blender 4.2 或更新」**。兩者衝突,lab.blender.org 我被擋(Cloudflare)讀不到,**未能裁定**;安裝前以 Blender Lab 頁面為準。(自動字幕寫 4.1,是第三個版本,明顯是錯譯。)
- ✅ 官方連接器存在且為 Blender 開發者所做:Anthropic〈Claude for Creative Work〉與官方教學頁都寫「The connector was built by the Blender developers」。
- ❓「Anthropic 官方教學教的是社群版」這個傳言影片說不對([3:00 起](https://youtu.be/EDYSEqb5YeE?t=170)):官方教學頁教的是 Blender Lab 的版本與 `lab` 擴充庫,**與影片一致**。
- **安全警告**([3:24 起](https://youtu.be/EDYSEqb5YeE?t=194)):「會直接執行 AI 寫的程式碼、沒有任何防護,建議裝虛擬機或沒重要資料的電腦」——畫面標為 lab.blender.org 頁面原話,但我讀不到該頁,**未能核實原文**;邏輯上成立(連接器經 Blender Python API 執行程式),與上節對 `execute_blender_code` 的警告一致。
- **案例(作者轉述,未核實)**:汽車廣告,RTX 4070 渲 600 幀約 1 小時 7 分、平均每幀 6–7 秒([3:38 起](https://youtu.be/EDYSEqb5YeE?t=208)、[3:50 起](https://youtu.be/EDYSEqb5YeE?t=220));13 階段分段建、每段從參考角度渲圖自我比對、自寫檢查抓出 45 處穿模([4:06 起](https://youtu.be/EDYSEqb5YeE?t=236)、[4:22 起](https://youtu.be/EDYSEqb5YeE?t=252));**不接 MCP 讓 Blender 後台跑也行**:1 小時 22 分(接 MCP)對 1 小時 34 分(後台),都只用掉約 2% 套餐額度,差別是 MCP 一次只占一個 Blender 視窗、後台可多開([4:27 起](https://youtu.be/EDYSEqb5YeE?t=257)、[4:40 起](https://youtu.be/EDYSEqb5YeE?t=270))。
  - 影片說「開頭那只小鸡」,Whisper 與字幕不一致;自動字幕與開場內容是「小機器人」,**推定 Whisper 誤聽**,未改動結論。

### ②觀眾端渲染:純程式碼世界([5:02 起](https://youtu.be/EDYSEqb5YeE?t=292))

純 JavaScript 寫燈光與動畫,觀眾點連結由瀏覽器現場算([5:08 起](https://youtu.be/EDYSEqb5YeE?t=298))。案例(作者轉述):除聲音外零素材的小城市([5:15 起](https://youtu.be/EDYSEqb5YeE?t=305));不用現成引擎、讓 Claude 先在 Three.js 上寫一個網頁 3D 引擎再做 40 分鐘沉浸體驗([5:21 起](https://youtu.be/EDYSEqb5YeE?t=311));12/1–24 每天開一個新工坊的 1–4 人合作聖誕遊戲([5:32 起](https://youtu.be/EDYSEqb5YeE?t=322))。

**短板數據**([5:47 起](https://youtu.be/EDYSEqb5YeE?t=337)):同樣 25 個遊戲道具,Claude 寫程式 vs Tripo(圖生 3D),**程式贏 8、Tripo 贏 12**;程式贏在方盒、圓柱、球,輸在臉、刀刃、花紋。轉發者補一句「城市大多是盒子」([6:07 起](https://youtu.be/EDYSEqb5YeE?t=357)),解釋為何純程式爆款多是城市、機器、建築,人與動物少。(作者轉述,未核實原貼文。)

### ③分工:GLB 與「減面」才是關鍵([6:20 起](https://youtu.be/EDYSEqb5YeE?t=370))

- 中間傳 GLB 檔([6:28 起](https://youtu.be/EDYSEqb5YeE?t=378));有人用法拉利發布照 → Tripo 生模型 → Claude Code 寫腳本在 Blender 處理 → 當天進網頁遊戲,整車 3 萬多面、檔案 3.5 MB([6:37 起](https://youtu.be/EDYSEqb5YeE?t=387))。
- 獨立開發者兩個月做出 3v3 修仙 MOBA、電腦手機同場([6:53 起](https://youtu.be/EDYSEqb5YeE?t=403));設計工作室網站,3D 頭像下落、可玩 404 頁,**與 Claude Code 來回 1,284 則訊息**([7:11 起](https://youtu.be/EDYSEqb5YeE?t=421))。
- ✅ 邏輯重點:電腦上漂亮不等於手機跑得動。該車原始 **478 萬面、115 MB**,靠 Claude 寫 **369 行 Python** 在 Blender 減到 3.5 MB([7:34 起](https://youtu.be/EDYSEqb5YeE?t=444))。這與上節「面數壓 5–10 萬、Meshopt/Draco 壓縮」的建議互相印證,但**兩處數字都是作者轉述**。
- 「混元」:Whisper 寫「火源」,依上下文(騰訊、3D 生成)**推定為騰訊混元 3D**,與上一節 README 的 Hunyuan3D 一致。

### 共同天花板:硬東西行,軟東西不行([7:49 起](https://youtu.be/EDYSEqb5YeE?t=459))

| 說法(作者轉述) | 時間 |
|---|---|
| 程式擅長規矩的東西:牆直、輪圓、樓層對齊;臉、手、動物難用程式寫 | [7:53 起](https://youtu.be/EDYSEqb5YeE?t=463) |
| 7 分鐘做的自由女神像,網格亂、細節糊,不會放進正式鏡頭 | [8:09 起](https://youtu.be/EDYSEqb5YeE?t=479) |
| 「光靠 AI + Blender 做不出能綁骨骼的角色」;宣稱做到的多半先用 Meshy、Tripo 這類付費工具生成再修 | [8:18 起](https://youtu.be/EDYSEqb5YeE?t=488) |
| AI 生成角色碎成 211 塊,AI 寫 1,959 行程式 36 分鐘拼好、綁骨架、配劍盾、做兩段動作——起點仍是別的工具生成的模型 | [8:33 起](https://youtu.be/EDYSEqb5YeE?t=503) |
| 13 個開源工具清單涵蓋生成到重拓撲、綁定、蒙皮、貼圖,但轉發者承認還串不成全自動流水線,複雜角色仍需人工檢查 | [8:48 起](https://youtu.be/EDYSEqb5YeE?t=518) |
| 部分爆款只是腳本排好的演示,作者自己有寫 | [9:06 起](https://youtu.be/EDYSEqb5YeE?t=536) |
| 五小時做完一個場景,初階 3D 美術約三天;但前提是你本來就懂 | [9:25 起](https://youtu.be/EDYSEqb5YeE?t=555) |

- Whisper 把 Meshy 聽成「Mesh Triple」、Tripo 聽成「Triple」、Blender 聽成「Brander」、Three.js 聽成「3JS」、Claude 聽成「Claw / Cloud」、Anthropic 聽成「Anthopic」。人名產品名依上下文**推定**,不影響論點。

### 這支影片的選擇口訣([9:36 起](https://youtu.be/EDYSEqb5YeE?t=566))

只給人看 → ①(認準官方連接器、裝在沒重要資料的電腦);給人玩 → ②;又要美又要玩 → ③([10:03 起](https://youtu.be/EDYSEqb5YeE?t=593))。**我的判斷**:口訣好記,但「②最適合規矩的硬東西」與「③最完整但最費工」都沒有失敗率與成本的統計,仍是轉述案例的歸納;與上一支一樣屬展示型內容。

## 補充二:軒轅的編程宇宙 — 什麼時候用生影片模型、Blender、Three.js(2026-12-23)

> 影片:[这居然是Fable5.2用代码做出来的视频？怎么实现的？](https://www.youtube.com/watch?v=ATwBqOV5CyY)(2026-11-19,9:44;無字幕,**Whisper 轉錄、非官方字幕**)。
> ⚠️ **贊助與推廣**:[2:26](https://www.youtube.com/watch?v=ATwBqOV5CyY&t=136s)–[3:21](https://www.youtube.com/watch?v=ATwBqOV5CyY&t=191s) 與片尾 [9:23](https://www.youtube.com/watch?v=ATwBqOV5CyY&t=553s) 起推遠端桌面軟體 StarDesk,說明欄附下載連結(**推定為置入廣告**)。
> 片中的成品是作者展示,我沒有重做;畫面效果未能核實。

### 兩種接法([3:22 起](https://www.youtube.com/watch?v=ATwBqOV5CyY&t=192s))

| 接法 | 做法 | 適合 |
|---|---|---|
| 命令列 | 讓 Claude Code、Codex 等寫 Python 腳本,後台呼叫 Blender 直接渲染 | 批次、可多開 |
| MCP | 裝 Blender MCP(現名 MCP for Blender),agent 即時看到場景;作者較推薦([3:53](https://www.youtube.com/watch?v=ATwBqOV5CyY&t=223s)) | 邊看邊改 |

Blender 適合 AI 操作的理由:介面上的操作幾乎都有對應的 Python API([1:39](https://www.youtube.com/watch?v=ATwBqOV5CyY&t=89s))。

### 選哪條路([6:34 起](https://www.youtube.com/watch?v=ATwBqOV5CyY&t=384s))

```mermaid
flowchart TD
    Q["要做 3D 影片"] --> A{"文字、結構、位置<br/>必須準確?"}
    A -->|"否:要氣氛、人物動作、特效"| V["AI 生影片模型"]
    A -->|"是"| B{"要精細建模、材質與實拍質感?"}
    B -->|"否:粒子、資料視覺化、要快"| T["Three.js"]
    B -->|"是"| BL["Blender"]
```

作者舉的四類成品:科技產品拆解(他用 Codex 加 Blender 做 GPU 原理動畫,[4:19](https://www.youtube.com/watch?v=ATwBqOV5CyY&t=249s))、3D 卡通、電影式 CG、建築工程科普([5:18](https://www.youtube.com/watch?v=ATwBqOV5CyY&t=308s))。他猜央視某支標示 AI 生成的動畫出自 Claude 系模型,他自己說是「不負責任的猜測」([5:46](https://www.youtube.com/watch?v=ATwBqOV5CyY&t=336s)),**不可引用為事實**。

### 四個實務經驗([8:07 起](https://www.youtube.com/watch?v=ATwBqOV5CyY&t=477s))

1. **先生圖定風格,再讓 agent 照圖建模**:生圖便宜、好改;agent 操作 Blender 很耗 token([8:09](https://www.youtube.com/watch?v=ATwBqOV5CyY&t=479s)–[8:38](https://www.youtube.com/watch?v=ATwBqOV5CyY&t=508s))。
2. **先別渲染**:提示詞加「先別渲染 MP4,讓我在 Blender 裡預覽」,確認後再匯出([8:53](https://www.youtube.com/watch?v=ATwBqOV5CyY&t=523s))。
3. **模型選擇**(作者個人體感,無對照):首推 Claude(Fable 5.2、Opus 5.5),其次 Codex;國產 agent 簡單任務可測試,複雜的不行([9:00](https://www.youtube.com/watch?v=ATwBqOV5CyY&t=530s))。
4. 渲染很慢,掛著讓它跑,人離開電腦。

⚠️ 照上面第一節的風險:MCP 的 `execute_blender_code` 等於讓 agent 在你電腦跑任意 Python。搭配遠端遙控軟體與「離開電腦讓它跑」時,**權限放行要更保守**,不要為了方便全部自動同意。repo 2026-12-23 查詢約 40,800 星。

**Whisper 校正**:「Facebook 5.2 / Fibo 5.2」→ Fable 5.2;「OPS 5.5」→ Opus 5.5;「Astrung」→ Astra、「Sore」→ Sol(**推定**);「Cdance」→ Seedance;「3.js / 碎点GS」→ Three.js;「薛元」→ 軒轅;「A镜头」→ agent。

## 補充三:亚里 — 3D 技術七大類、AI 為什麼偏愛 Three.js 與 Blender、同一只玻璃杯兩邊各做一遍(2026-12-20)

> 影片:[刷屏的 AI 3D 画面是怎么做的?three.js 和 Blender 一次讲清](https://youtu.be/FRj0sKsF8QQ)|頻道:亚里-科技 AI 分享|2026-12-20|10:52。無字幕,**Whisper(`large-v3-turbo`)轉錄,非官方字幕**;表格與專有名詞以畫面截圖核對。未見業配;片中稱調研報告與兩張表放在部落格與簡介,但抓到的 YouTube 說明欄沒有連結。
> 作者稱拆了 37 個 GPT-6.3 生成的 3D 作品、讀各自的製作說明([0:32](https://youtu.be/FRj0sKsF8QQ?t=22));**清單未公開,我沒有逐一核對**。

### 七大類:存什麼、怎麼畫、交出什麼([2:07](https://youtu.be/FRj0sKsF8QQ?t=117)–[3:23](https://youtu.be/FRj0sKsF8QQ?t=193))

下表照片中畫面轉寫([4:36](https://youtu.be/FRj0sKsF8QQ?t=266)):

| 類別(代表) | 存什麼 | 怎麼畫 | 交出什麼 |
|---|---|---|---|
| 網頁即時 3D(Three.js) | 網格 | 即時 | 網頁連結 |
| 3D 創作軟體(Blender、Maya、C4D) | 網格 | 即時+慢慢算 | 圖片、影片、模型 |
| 遊戲引擎(UE5、Unity、Godot) | 網格 | 即時 | 能安裝的程式 |
| 工程 CAD(SolidWorks、Creo、Fusion) | 實體 | 求準不求美 | 工廠圖紙 |
| 自寫渲染器(C++) | 程式現算 | 看寫法 | 程式或影片 |
| AI 生成模型(Tripo、混元 3D) | 網格+貼圖 | — | 模型檔 |
| 掃描、高斯潑濺 | 點 | 即時 | 場景檔 |

Seedance、Veo 這類 AI 生影片**不在表內**:它們產出的是一張張畫面,背後沒有三維場景,不能換機位重拍([3:14](https://youtu.be/FRj0sKsF8QQ?t=184))。

⚠️ **需修正**:影片以「CAD 存實體」解釋改壁厚整只杯子跟著變、網格做不到([3:45](https://youtu.be/FRj0sKsF8QQ?t=215))。整體自動更新來自**參數化建模與特徵歷史**,不只是實體表示法;Blender 的修改器(影片後面也提到,[7:03](https://youtu.be/FRj0sKsF8QQ?t=413))同樣能做參數化壁厚。這是我依通用 3D 知識的判斷,沒有另查文件。

### 一條路適不適合交給 AI:四個條件([4:43](https://youtu.be/FRj0sKsF8QQ?t=273)–[5:34](https://youtu.be/FRj0sKsF8QQ?t=324))

1. **能不能全部用程式控制**:Three.js 本身就是程式;Blender 的操作多半對應 Python。
2. **能不能不開介面自己跑、自己看結果再改**:Three.js 開網頁截圖;Blender 一條指令在背景算圖。
3. **公開資料多不多**:兩者免費開源、用的人多(「AI 寫得最準」是作者推論,沒有數據)。
4. **檔案能不能互通**:兩者都支援 glTF(Khronos 自稱「3D 界的 JPEG」)。

作者說四項全中的只有這兩個。畫面上的對照表其實把遊戲引擎、CAD 等標為「部分」,代表是程度差,不是完全不能。

圓明園作者的分級算圖做法([5:13](https://youtu.be/FRj0sKsF8QQ?t=303),畫面引卡茲克工作流文章):Workbench 960×540 只看形狀 → EEVEE 或低取樣 Cycles 試光 → 1080p 試片 → 4K 定稿。原案例見 [[gpt-6-3-astra-yuanmingyuan-blender-24h-critic-subagents-khazix-sanshao]]。

### 同一只玻璃杯,兩邊各做一遍([7:36](https://youtu.be/FRj0sKsF8QQ?t=446)–[8:00](https://youtu.be/FRj0sKsF8QQ?t=470))

![左:Three.js 即時畫面;右:Blender Cycles 算圖(單張 24 秒)](assets/blender-threejs-three-ways-glb-mcp-code-only-oceanads/yali-glass-threejs-vs-cycles.jpg)

- 右邊(Cycles)折射是逐條光線算出來的、影子邊緣較軟、桌面映出杯子顏色;左邊(Three.js)是近似。
- 公平起見:Blender 有即時引擎 EEVEE;Three.js 也在用 WebGPU 追畫質([7:50](https://youtu.be/FRj0sKsF8QQ?t=460))。
- 這是作者自己做的示範,沒有公開程式與算圖參數,差距大小依設定而定。

### 選型表([8:52](https://youtu.be/FRj0sKsF8QQ?t=522)起)

| 比較 | Three.js | Blender |
|---|---|---|
| 是什麼 | JavaScript 函式庫 | 完整 3D 軟體 |
| 在哪跑 | 瀏覽器,手機也行 | 安裝在電腦 |
| 畫質 | 即時,影子與玻璃靠近似 | EEVEE 即時+Cycles 照片級 |
| 互動 | 可拖曳 | 只能看算好的片 |
| 建模 | 不擅長,多半從外部載入 | 強 |
| 動畫、物理 | 寫程式 | 有關鍵影格與物理模擬 |
| 硬體 | 有瀏覽器即可 | 照片級需要好顯示卡 |
| AI 改一輪 | 幾十秒 | 幾分鐘 |

- 要互動、放網頁 → Three.js;要電影感、要 3D 列印 → Blender;兩者都要 → Blender 建模匯出 GLB、Three.js 上網頁;造零件 → CAD;完整大型遊戲 → 遊戲引擎([9:03](https://youtu.be/FRj0sKsF8QQ?t=533))。
- 新手建議先從 Three.js 開始;給 AI 下指令要講清**用哪個、什麼版本、做完自己截圖檢查**([9:29](https://youtu.be/FRj0sKsF8QQ?t=559))。
- **GLB 帶不過去的東西**([8:45](https://youtu.be/FRj0sKsF8QQ?t=515)):面光源、整個環境光、複雜節點材質,要先烘焙成貼圖。
- **算圖時間帳**([8:31](https://youtu.be/FRj0sKsF8QQ?t=501)):4 分鐘×24 fps=5,760 幀,每幀 1 分鐘要 96 小時。這是**假設算法**;卡茲克實際交付的圓明園片是 92.5 秒、2,220 幀。

### 查證

| 影片說法 | 結果 | 依據 |
|---|---|---|
| Three.js 約 12 萬星、版本 r187 | ✅ 已核實 | 本篇第一節查過 GitHub |
| Blender 目前 5.3 版 | ✅ 已核實 | 2026-11-10 釋出([發行說明](https://developer.blender.org/docs/release_notes/5.3/core/),經搜尋摘要) |
| 《Flow(貓貓的奇幻漂流)》奧斯卡最佳動畫長片,用 Blender EEVEE 製作 | ✅ 已核實 | 第 97 屆奧斯卡;[80.lv 報導](https://80.lv/articles/blender-made-movie-flow-wins-an-oscar-at-the-97th-academy-awards-ceremony) |
| 4 月 Claude 上線 Blender 官方連接器 | ✅ 已核實 | 見本篇〈補充〉節 |
| 11 月 OpenAI 給 Codex 出 3D 外掛(畫面寫 SVG & 3D Design,11-24) | ⚠️ 部分核實 | 多篇第三方報導([StartupHub](https://www.startuphub.ai/ai-news/artificial-intelligence/2026/openai-puts-blender-and-svg-inside-codex));我沒找到 OpenAI 原始公告,日期未核實 |
| glTF 匯出帶不走面光源 | ✅ 已核實 | [Blender 手冊](https://docs.blender.org/manual/en/5.3/addons/scene_gltf2.html)只列點光、聚光、平行光(經搜尋摘要);環境光帶不走**未能核實** |
| 圓明園 24 小時、30 億 token | ⚠️ 作者自述 | 見相關筆記 |
| 視頻號近 1,000 萬播放、愛丁堡 821 萬面、雨巷 2,700 多萬面、死星影片 220 萬次、各作品耗時 | ❓ 未能核實 | 影片轉述社群作品,我沒開原貼文 |

**Whisper 校正(依畫面)**:「3JF / 3GS」→ Three.js;「CCD」→ C4D;「Triple」→ Tripo;「Crayol」→ Creo;「死心」→ 死星;「高斯波剑」→ 高斯潑濺;「那条羽像」→ 那條雨巷;「最象征」→ 最像真的。

## 應用案例

- **給 AI 的 3D 指令範本**:「用 Three.js r187(或 Blender 5.3)做一只可旋轉的玻璃杯;完成後自己截圖檢查影子、反光與穿模,再回報。」先講工具、版本、驗收方式。
- **產品展示頁**:Blender 建產品、烘焙光影、Meshopt 壓縮成 GLB,Three.js 做可旋轉頁面;先量手機載入時間再上線。
- **3D 動畫短片**:用 Blender MCP 讓 AI 擺鏡頭與燈光並算圖,鏡頭完全可控,和 AI 生影片不同,可改參數重算。
- **互動說明頁**:讓 AI 用純 Three.js 寫「爆炸圖」示意零件,無模型檔,首次載入小。
- **選路口訣**:先問「給人看還是給人玩」;給人玩的互動頁,模型先在 Blender 減面成 GLB 再上網,實測手機載入時間。
- **預防事故**:對 MCP 先存檔,不確定的 prompt 不要讓 `execute_blender_code` 直接跑;不想上傳使用統計就設 `DISABLE_TELEMETRY=true`。

## 相關筆記

- [[gpt-6-3-astra-blender-cinematic-visualization-skill-laizhende-20261217]](建築渲染 Skill 的流程與偷懶踩雷)
- [[unreal-engine-mcp-claude-game-dev-reality-check]]:同類「用 MCP 讓 Claude 直接操作 3D 引擎」的真實水位
- [[claude-fable-5-2-one-prompt-games-saltline-gears-snes-why-qq]]:一句提示做網頁遊戲的成本與限制
- [[ai-orchestrators-32-tools-seven-dimensions]]:Claude Code 與周邊工具的選型
- [[claude-code-mods-explained]]:Claude Code 擴充機制
- [[code-driven-ai-illustrations-svg-blender-vs-image-models-why-qq]] — 為什麼用程式畫圖:SVG、Blender 腳本與圖像模型的分工(Why QQ × Simon Willison)
- [[codex-claude-gemini-3d-game-asset-pipeline-oceanads-20261130]]:同頻道另一支影片(11-30),Codex + Claude Code + Gemini 的遊戲 3D/2D 資產管線(含 Tripo MCP、Blender MCP Bridge 與 MotionBricks)
- [[gpt-6-3-astra-yuanmingyuan-blender-24h-critic-subagents-khazix-sanshao]]:純寫程式建模的大型案例,靠子 agent 當評審提升寫實度

## 來源

- 影片:[https://youtu.be/LTSHPjxuwlw](https://youtu.be/LTSHPjxuwlw)(oceanads_dev,2026-11-27,官方 zh-Hans/zh-TW 字幕,帶時間;說明欄含章節與資源清單)
- [ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender)(clone 讀 README、`src/blender_mcp/server.py`;官網 https://www.mcp-for-blender.com)
- Blender 官方發行說明:https://developer.blender.org/docs/release_notes/5.2/pipeline_io/ 、 https://developer.blender.org/docs/release_notes/5.3/pipeline_io/
- Three.js:https://github.com/mrdoob/three.js 、官方範例 https://threejs.org/examples/
- 說明欄另列(未讀):Codrops〈Blender to Three.js and Back: 10 Tips〉https://tympanus.net/codrops/2026/08/24/blender-to-three-js-and-back-10-tips-for-a-better-workflow ;X 貼文清單 @DDJCXX、@0xKense1、@DVLPLONDON、@scottstts 等
- 無業配聲明;作者推廣自家免費遊戲。
- 補充三影片:[https://youtu.be/FRj0sKsF8QQ](https://youtu.be/FRj0sKsF8QQ)(亚里-科技 AI 分享,2026-12-20,Whisper `large-v3-turbo` 轉錄+畫面截圖)
- 補充二影片:[这居然是Fable5.2用代码做出来的视频？怎么实现的？](https://www.youtube.com/watch?v=ATwBqOV5CyY)(轩辕的编程宇宙,2026-11-19,Whisper 轉錄;含遠端桌面軟體置入)
- 補充段影片:[https://youtu.be/EDYSEqb5YeE](https://youtu.be/EDYSEqb5YeE)(三少科技,2026-12-06,Whisper `large-v3-turbo` 轉錄+畫面截圖;說明欄有置入廣告連結)
- Anthropic:[Claude for Creative Work](https://www.anthropic.com/news/claude-for-creative-work)、[Claude 更新日誌 2026-04-28](https://claude.com/changelog/creative-tool-connectors)、[官方教學:Using the Blender Connector in Claude](https://claude.com/resources/tutorials/using-the-blender-connector-in-claude)(Blender 4.2 或更新)
- GitHub API 查 ahujasid/mcp-for-blender:LICENSE 2026-11-29 更動、現為 GPL-3.0、37,567 星(2026-12-07);README Premium 區塊
