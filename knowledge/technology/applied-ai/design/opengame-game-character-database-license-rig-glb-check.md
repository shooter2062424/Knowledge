# OpenGame 角色資料庫:怎麼用、內容有什麼、有沒有材質與骨骼、能不能商用

> 來源:GitHub `opengamehq/game-character-database`(最後 commit 2026-12-26,授權 `LICENSE.md` 於 2026-12-26 生效)。
> 方法:`git clone --depth 1` 到暫存目錄,讀完 README、LICENSE、AGENTS.md、`data/*.json`、`docs/catalogue.md`;另下載一個角色的 GLB(Abena Boateng)到暫存目錄,只讀其 JSON 與貼圖尺寸。**沒有把模型或角色圖片放進本 repo**(見授權一節)。分析後已刪除暫存 clone 與下載檔。
> ⚠️ 這是 OpenGame 自己的專案,說明與授權文字由其發布;本筆記的商用判斷是依 LICENSE 條文的解讀,**不是法律意見**。

## 重點整理

- 2,375 個原創 3D 遊戲角色,每個都有綁骨(rigged)模型,附 GLB 與 FBX,以及四面 T-pose/A-pose 圖。另有 168 個動畫。
- 怎麼用:給 coding agent 接 MCP(`https://characters.opengame.io/mcp`,免 key);或用 CLI `npx @opengamehq/cli`;或直接打 HTTP API。
- **材質有**:GLB 內是完整 PBR 貼圖組(baseColor 4096²、normal 2048²、ORM 2048²)。**骨骼有**:52 根 Mixamo 命名骨骼。
- **能商用**:可用於自己的遊戲,包括販售,不需署名;但**不可再散布**,也**不可放進 asset pack、模板、函式庫、資料集或其他角色資料庫**。
- 目錄說明 vs 授權:目錄裡的「PBR」是美術風格標籤,不代表每個檔都有同樣的貼圖組;本筆記只實測了一個角色。

## 怎麼用

```mermaid
flowchart LR
    A["需求:風格、角色定位、體型"] --> B["搜尋<br/>MCP / CLI / API"]
    B --> C["挑 2–3 個,看 page 上的動作"]
    C --> D{"用哪個引擎?"}
    D -->|"three.js / Babylon / Blender / Godot"| E["model_with_animations(GLB)"]
    D -->|"Unity / Unreal"| F["fbx(zip,含 FBX 與圖)"]
    D -->|"公開網頁、要小檔"| G["small(需 Draco/WebP)"]
```

| 方式 | 指令或位址 |
| --- | --- |
| MCP | `claude mcp add --transport http opengame-game-character-database https://characters.opengame.io/mcp` |
| CLI | `npx @opengamehq/cli characters search knight --style anime` |
| API | `https://characters.opengame.io/v1/characters?q=knight&style=anime&limit=12` |

MCP 工具有 `search_characters`、`get_character`、`list_animations`、`get_animation`、`list_types`、`get_my_library`。篩選值包括 style(`stylized-3d`、`photoreal`、`anime` 等)、genre、role、body。

## 內容統計(來自 `data/catalogue.json`,2,375 筆)

![美術風格前 12 名](assets/opengame-game-character-database-license-rig-glb-check/art-styles-top12.png)

*自行由目錄資料統計繪製(非角色圖片)。一個角色可有多個風格,所以總和超過 2,375。*

![168 個動畫依群組](assets/opengame-game-character-database-license-rig-glb-check/animation-groups.png)

*動畫以群組分:表情與社交、舞蹈、移動、待機、武術、近戰等。168 個中 69 個可循環,99 個單次播放。*

![三角面數與骨骼數分布](assets/opengame-game-character-database-license-rig-glb-check/triangles-and-bones.png)

*三角面數中位數約 18.9 萬,範圍 4.5 萬到 22.3 萬;骨骼數 22 到 56,中位數 52。*

目錄每筆欄位:`artStyles`、`genres`、`roles`、`bodyTypes`、`themes`、`triangles`、`bones`、`page`、`model`、`fbx`、`picture`。目錄的 `page`、`model` 等網址指向 OpenGame 的 CDN,不在本 repo 內。

## 材質與骨骼:實測一個 GLB

以目錄中的 Abena Boateng(風格 Stylized AAA PBR,202,127 三角面,52 骨)下載 `model`(約 11.4 MB)檢查 JSON 與貼圖:

| 項目 | 實測結果 |
| --- | --- |
| 網格 | 1 個 mesh、1 個 material |
| 貼圖 | baseColor 4096×4096、normal 2048×2048、ORM 2048×2048(metallicRoughness 合併於 ORM) |
| 頂點屬性 | POSITION、NORMAL、TEXCOORD_0、JOINTS_0、WEIGHTS_0(有蒙皮) |
| 骨架 | 1 組 skin、52 joints,命名為 Mixamo(如 `mixamorig:LeftUpLeg`) |
| 動畫 | 此檔 0 個;動畫在 `model_with_animations` 或另一個 `a/…glb` 內 |
| 格式 | glTF 2.0 GLB;`asset.extras.opengame` 記錄 `rig: 3`、`fidelity: 1` |

**判讀**:這是一個可直接給 three.js、Blender、Godot 使用的完整 PBR 角色;Mixamo 骨骼名稱讓多數動畫可以共用。沒有實測 FBX 內容與其他角色,因此不對每個角色的貼圖做結論。

## 授權與商用

依 `LICENSE.md`(摘要並引用原條文意思):

| 問題 | 答案 |
| --- | --- |
| 能用在自己的遊戲嗎? | 可以,個人或團隊都可以 |
| 能在賣的遊戲裡用嗎? | 可以;遊戲有販售、遊戲在瀏覽器下載也算 |
| 要署名嗎? | 不需要 |
| 能改嗎? | 可以(顏色、衣服、部件、名字、尺寸、動畫) |
| 能再散布嗎? | **不行**,包括免費散布 |
| 能放進 asset pack、模板、函式庫、外掛、資料集嗎? | **不行**,包括自己或他人公司的 |
| 能用 OpenGame 名稱背書嗎? | 不行;可以說遊戲使用了該資料庫 |
| 保證與責任 | 「as is」,不保證適用性,OpenGame 不負責 |
| 違反後 | 30 天內改正可恢復授權 |

**對本 repo 的處理**:角色的圖片與模型也屬於授權範圍("the pictures")。我們的知識庫是公開倉庫,因此沒有把角色圖片或模型複製進來,只放上面自己統計的圖表;要看角色請連到 `page` 網址。

## 應用案例

- **原型與美術替身**:遊戲前期用資料庫角色做戰鬥與動畫原型;正式角色再換成自己的美術。注意:原型若發佈出去,仍受授權約束。
- **agent 幫忙挑角色**:依 AGENTS.md 的流程,先定風格,再搜尋,給使用者 2–3 個附 `page` 的選項。
- **不適合**:把角色當成素材包賣給別人、做成模板、或放進公開的 asset 集合。

## 附錄:查證紀錄

| 說法 | 判定 | 依據 |
| --- | --- | --- |
| 2,375 個角色、168 個動畫 | ✅ 已核實 | `data/catalogue.json` 的 `total` 與筆數、`data/animations.json` 的長度 |
| 每個角色都有 GLB 與 FBX 與四面圖 | ✅ 已核實(欄位) | 目錄欄位;FBX 與圖的內容未逐一下載 |
| 有完整 PBR 貼圖 | ✅ 已核實(單一角色) | Abena Boateng GLB 實測;其他角色未查 |
| 52 根 Mixamo 骨骼 | ✅ 已核實(單一角色) | 同上 |
| 能商用、不需署名 | ✅ 依條文 | `LICENSE.md` |
| 不得再散布、不得進 asset pack | ✅ 依條文 | `LICENSE.md` |
| 目錄標籤的「PBR」代表每角色都有完整貼圖 | ❓ 未能核實 | 只檢查一個角色 |
| MCP、CLI、API 可用 | ❓ 未實際執行 | 依 README 與 AGENTS.md;未連線測試 |

## 相關筆記

- [[blender-threejs-three-ways-glb-mcp-code-only-oceanads]] — Blender 與 Three.js 的 GLB 管線
- [[codex-claude-gemini-3d-game-asset-pipeline-oceanads-20261130]] — 一人 3D 遊戲的資產管線
- [[tapnow-cinemap-ai-film-set-whitebox-to-video-taiyang-gege-20261121]] — 用 AI 搭片場與角色

## 來源

- [opengamehq/game-character-database](https://github.com/opengamehq/game-character-database)(README、LICENSE、AGENTS.md、data/*.json、docs/catalogue.md)
- [OpenGame 角色資料庫網站](https://opengame.io/gcd)
- [Abena Boateng 模型(CDN,僅下載分析,未收錄)](https://characters.opengame.io/p/abena-boateng.712290de00672f7c.glb)
