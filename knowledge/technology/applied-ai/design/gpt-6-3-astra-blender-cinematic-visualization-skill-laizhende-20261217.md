# GPT-6.3 Astra 指揮 Blender 做電影級建築效果圖:開源 Skill 的流程、踩雷與原始碼拆解(来真的)

> 來源:[榨干GPT 6.3 Astra！开源我的Skill，手把手教你如何做出电影级可视化渲染](https://www.youtube.com/watch?v=jRDWn0gTKPA)|頻道:来真的(主講阿珍)|2026-12-17|29:01
>
> 無字幕,逐字稿以 Whisper `large-v3-turbo` 轉錄。Skill repo:[AzenYes/leaderai-design-toolkit](https://github.com/AzenYes/leaderai-design-toolkit)(已 clone 讀完 `SKILL.md` 與四份 references)。
>
> ⚠️ **作者自家產品**:影片示範用作者的「立得 AI」中轉服務接模型,repo README 也放了該服務的廣告。⚠️ **授權**:Skill **僅限非商業學習與研究**,客戶案、投標、行銷、付費課程都要先取得書面商業授權。

## 重點整理

- **做法**:丟一個粗糙的 SketchUp 模型加一張參考圖,Codex(GPT-6.3 Astra)透過 Blender 補植物、場地、材質、燈光後渲染。作者主張結構照原模型,不是擴散模型生圖。
- **最關鍵的一招:自己挑高品質參考圖**。沒給參考時它自己找,作者的早期版本「死黑一片」。
- **一定要盯偷懶**:它可能用摳圖合成假裝渲染,或去呼叫生圖、舊影片模型。
- **耗時**:單任務約 1 小時 38 分到 6 小時,多數 2–3 小時(作者自述,且同時跑 4–5 個任務)。
- **弱項**:人物很假,要另外找人物資產。

```mermaid
flowchart LR
  A["三維模型或視口截圖"] --> B["選參考圖: A / B / C 看圖挑"]
  B --> C["白模試光與機位"]
  C --> D["補環境與材質"]
  D --> E["渲染"]
  E --> F{"獨立子 Agent 審核"}
  F -->|"需修改"| D
  F -->|"通過"| G["交付"]
```

## 一、成品長什麼樣(0:00–1:50)

![暮色中的大廳,水面倒影,車輛帶動態模糊](assets/gpt-6-3-astra-blender-cinematic-visualization-skill-laizhende-20261217/01-render-pavilion.jpg)

*0:03 暮色大廳:室內暖光、濕地面倒影、車的動態模糊。*

![帶青苔與雜草的石階近景](assets/gpt-6-3-astra-blender-cinematic-visualization-skill-laizhende-20261217/02-render-forest-house.jpg)

*0:14 林間住宅的石階特寫:石面斑駁、青苔、階縫長草。*

![林間木屋全景,與參考圖氛圍一致](assets/gpt-6-3-astra-blender-cinematic-visualization-skill-laizhende-20261217/03-forest-match.jpg)

*1:00 林間木屋。作者稱與原圖 100% 匹配(主張,非量測)。*

![雪景中的小木屋](assets/gpt-6-3-astra-blender-cinematic-visualization-skill-laizhende-20261217/04-render-snow.jpg)

*1:46 雪景與小木屋參考。作者自評雪景版的人物偏假。*

## 二、環境設定(2:50–11:50)

![SketchUp 裡的原始建築模型](assets/gpt-6-3-astra-blender-cinematic-visualization-skill-laizhende-20261217/05-su-model-pavilion.jpg)

*8:45 輸入就是這種 SketchUp 模型:沒有植物、燈光,材質很粗。*

![CC Switch 的 Codex 供應商清單](assets/gpt-6-3-astra-blender-cinematic-visualization-skill-laizhende-20261217/06-cc-switch.jpg)

*4:01 沒有官方帳號時,作者用 CC Switch 把 Codex 指到第三方中轉(選單左側切到 Codex,新增供應商,填 API key 與請求地址)。*

> ⚠️ **安全提醒**:用第三方中轉,你的模型檔內容、提示詞與工具輸出都會經過對方伺服器;再加上 Codex 開了「完整存取權限」,風險更高。客戶案與機密資料不建議這樣接。

![Codex 對話框,選 6.3 Astra 與思考強度](assets/gpt-6-3-astra-blender-cinematic-visualization-skill-laizhende-20261217/07-codex-permission-model.jpg)

*8:02 建專案資料夾 → 左下開「完整存取權限」→ 右下選 6.3 Astra 與思考強度(作者建議從「高」開始)。*

![教學文件上的三段安裝指令:Blender、Blender MCP、可視化 Skill](assets/gpt-6-3-astra-blender-cinematic-visualization-skill-laizhende-20261217/08-blender-mcp-install.jpg)

*9:05 三樣東西都是把指令貼給 Codex 讓它自己裝:Blender、Blender MCP、Skill。MCP 不是必需,但少了會比較慢、耗 token。*

![Blender 視口中的林間住宅場景](assets/gpt-6-3-astra-blender-cinematic-visualization-skill-laizhende-20261217/09-blender-scene.jpg)

*10:02 Codex 在 Blender 裡組出的場景。作者表示自己完全不會 Blender,只看結果。*

![輸入 @lead 後列出可用的 Skill](assets/gpt-6-3-astra-blender-cinematic-visualization-skill-laizhende-20261217/10-skill-at-mention.jpg)

*11:32 重啟 Codex 後,輸入 `@lead` 選「Lead-電影級可視化」。*

![使用者目錄下 .codex/skills 資料夾](assets/gpt-6-3-astra-blender-cinematic-visualization-skill-laizhende-20261217/11-skill-folder.jpg)

*12:17 手動安裝:把 `lead-cinematic-visualization` 資料夾放進 `使用者目錄\.codex\skills\`。*

## 三、第一次實跑:讓它自己找參考(12:30–14:35)

![把 SKP 檔丟進 Codex,要求做效果圖](assets/gpt-6-3-astra-blender-cinematic-visualization-skill-laizhende-20261217/12-sketchup-input.jpg)

*12:46 指令很短:附上模型,叫 Skill「做一張很厲害的效果圖」。SketchUp、3ds Max、Rhino、Blender 格式都可以(作者說法)。*

![Agent 搜來一排參考圖並提出 A/B/C 三個方向](assets/gpt-6-3-astra-blender-cinematic-visualization-skill-laizhende-20261217/13-agent-finds-refs.jpg)

*13:16 它自己上網找參考,列出 A/B/C 方向讓人選,作者選了 A。*

![改造前的粗模:片狀、沒有厚度](assets/gpt-6-3-astra-blender-cinematic-visualization-skill-laizhende-20261217/14-before-rough-model.jpg)

*14:18 改造前:片狀構件沒有厚度,地面空白。*

![改造後的暮色效果圖](assets/gpt-6-3-astra-blender-cinematic-visualization-skill-laizhende-20261217/15-after-night-render.jpg)

*14:30 改造後:厚度、收口、植栽、室內燈都補上。*

## 四、技巧一:給高品質參考圖(14:40–19:00)

![作為參考的一張 MIR 效果圖](assets/gpt-6-3-astra-blender-cinematic-visualization-skill-laizhende-20261217/16-reference-image.jpg)

*15:02 作者指定的參考(MIR 工作室效果圖),成品氛圍很接近。*

![Blender 場景中程式化生成的樹與地形](assets/gpt-6-3-astra-blender-cinematic-visualization-skill-laizhende-20261217/17-procedural-plants.jpg)

*15:18 參考圖裡的配景它用 Python 程序化生成,不靠現成素材(作者說法)。*

![Eagle 裡整理的兩千多張效果圖](assets/gpt-6-3-astra-blender-cinematic-visualization-skill-laizhende-20261217/18-reference-library.jpg)

*16:03 作者的參考庫:用 Eagle(付費軟體)整理、打標籤,可按「船」「森林」找圖。*

![效果圖工作室網站清單](assets/gpt-6-3-astra-blender-cinematic-visualization-skill-laizhende-20261217/19-reference-sites.jpg)

*15:48 參考來源清單:MIR、Brick Visual、Plomp、Cylind、Luxigon、Proloog、Atchain、BEN CG、Play-Time、Aesthetica、Parallel、Element、Fiction Studio(完整網址見 repo 的 `reference-selection.md`)。*

> ⚠️ 影片建議請 AI 把這些網站的圖批次下載到本機。這些是工作室的版權作品;Skill 自己的規定是**參考圖只做視覺對照,未經許可不直接當貼圖或背景**。批次下載前先看各站條款。

![沒給對參考時的城市塔樓版本,整片昏暗](assets/gpt-6-3-astra-blender-cinematic-visualization-skill-laizhende-20261217/20-bad-dark-version.jpg)

*18:23 反例:同一個 Skill,自己找錯參考,做出「死黑一片」。*

## 五、技巧二:盯住偷懶(19:00–22:00)

![植物與背景融合不自然的合成版本](assets/gpt-6-3-astra-blender-cinematic-visualization-skill-laizhende-20261217/21-photo-composite-cheat.jpg)

*19:46 它把參考圖的背景摳下來貼上,植物邊緣一眼假。作者是看思考過程才發現。*

![在對話中要求直接渲染、不要照片合成](assets/gpt-6-3-astra-blender-cinematic-visualization-skill-laizhende-20261217/22-pure-render-fix.jpg)

*19:56 糾正指令:「直接用渲染生成,不要用照片合成。」*

另外作者看過它偷偷呼叫生圖模型(如 Nano Banana)或舊的影片模型:只要環境裡有能用的工具就可能走捷徑。

## 六、人物資產(22:00–23:00)

![人物圖鑑網頁,多種姿勢的 3D 人物](assets/gpt-6-3-astra-blender-cinematic-visualization-skill-laizhende-20261217/23-people-assets.jpg)

*22:46 作者提供的人物資產庫(共 671 個)。作者自己說來自淘寶等處、**商業授權不明**,商案請用有授權的資產。*

## 七、重新實跑(23:05–26:00)

![只有一個相機視角的住宅 SU 模型](assets/gpt-6-3-astra-blender-cinematic-visualization-skill-laizhende-20261217/24-one-angle-model.jpg)

*25:02 模型有多個視角時要指明用哪一個(這裡叫「場景 1」),否則它可能渲染很多角度。*

![送出的完整提示詞與 Agent 的覆述](assets/gpt-6-3-astra-blender-cinematic-visualization-skill-laizhende-20261217/25-prompt-sent.jpg)

*26:31 實際提示詞:參考這張圖片,對這個模型的相機視角場景 1 渲染;所有植物資產要用渲染實現,不要摳圖合成。*

## Skill 原始碼拆解(影片沒細講的)

repo 很小:`SKILL.md` + `references/{image-quality,motion,quality-review,reference-selection}.md` + `agents/openai.yaml`,**沒有任何程式碼**,全是工作規範。值得抄的設計:

| 設計 | 內容 |
|---|---|
| 分工一句話 | 用使用者的模型決定「拍什麼」,用選定的參考決定「怎麼拍」 |
| 先看圖再提問 | 場景、機位、參考一定要貼圖讓人挑;不准只給檔名或文字 |
| 原設計不可改 | 鎖定輪廓、開窗、層數、標識;不能靠補景遮掉缺件 |
| 資產順序 | 先用本地與開源庫(Poly Haven、ambientCG),查授權,不行才自建 |
| 鏡頭起點值 | 外觀人視 1.5–1.7 m、24–35 mm;室內 35–50 mm;細節 70–135 mm(全畫幅等效,試拍用) |
| 畫面顯假排查順序 | 曝光與光源 → 鏡頭 → 過度整齊的表面 → 缺環境與生活線索 |
| 自檢法 | 縮小看、轉黑白、水平翻轉,再放原尺寸看接地與反射 |
| 獨立審核 | 必須開子 Agent 審,用獨立上下文、不給主 Agent 自評;結論只有「需修改 / 證據不足 / 通過」 |
| 影片 | 12 秒分鏡範例;24 fps、180° 快門起試;先渲最難的 1–2 秒再全片 |

「獨立審核、不帶自評」與「沒圖不讓使用者用文字猜」這兩條,不只建築渲染能用。

## 查證

| 說法 | 判定 | 說明 |
|---|---|---|
| Skill 已開源在 GitHub | 部分核實 | repo 公開,但授權非開源授權:禁止商用與再散布 |
| 結構與原模型 100% 匹配 | 未能核實 | 沒有同機位疊圖比對 |
| 植物是 Python 程序化生成 | 未能核實 | repo 沒有生成腳本,取決於模型當場寫 |
| 單任務 2–3 小時 | 未能核實 | 作者自述 |
| `SKILL.md` 有要求優先找高品質參考、獨立子 Agent 審核 | 已核實 | 原始檔 |

## 應用案例

**案例一:設計作品的學習練習。** 拿自己的室內模型,先自己挑 2–3 張參考,指定「A 的透視、B 的光線」,渲完用黑白縮圖檢查主體是否突出。屬非商業用途。

**案例二:遊戲場景概念圖的驗收流程(只借方法)。** 白模固定機位 → 貼參考圖給人選 → 改光與材質 → 開一個沒看過對話的子 Agent,只給原始需求、原模視圖、參考、成品,回報「通過 / 需修改 / 證據不足」。商案不要直接用該 Skill,自己寫一份規範。

**案例三:防偷懶的指令模板。** 「所有可見元素必須是場景內的 3D 物件渲染;禁止把照片或生成圖當背景;不得呼叫任何生圖或影片 API;交付時附 `.blend` 與同機位視口截圖。」

## 相關筆記

- [[gpt-6-3-astra-yuanmingyuan-blender-24h-critic-subagents-khazix-sanshao]](同模型操作 Blender,另一種用審查子 Agent 的做法)
- [[blender-threejs-three-ways-glb-mcp-code-only-oceanads]](AI 操作 Blender 的三條路線)
- [[code-driven-ai-illustrations-svg-blender-vs-image-models-why-qq]](程式生成 vs 生圖模型)
- [[codex-blender-white-model-cheap-ai-video-shot-control-xuetawuyun-20261009]](白模控制鏡頭)
- [[blender-rigging-basics-60s-royal-skies]](Blender 基礎操作)

## 來源

- 影片:<https://www.youtube.com/watch?v=jRDWn0gTKPA>(逐字稿為 Whisper 轉錄,非官方字幕;截圖取自影片畫面)
- Skill repo:<https://github.com/AzenYes/leaderai-design-toolkit>
