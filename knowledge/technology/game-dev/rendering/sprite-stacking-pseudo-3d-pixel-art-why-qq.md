# 精靈堆疊(Sprite Stacking):用一疊 2D 像素切片轉出 3D 感(Why QQ)

> **來源影片:** Why QQ(為什麼叫 QQ)〈[一叠2D像素图怎么转出3D感?精灵堆叠完整拆解](https://www.youtube.com/watch?v=fP9G3nnn97U)〉,8:13,2026-11-21。影片沒有字幕,逐字稿以 CPU 版 Whisper(`large-v3-turbo`)轉錄,非官方字幕;時間點連結提前 10 秒。
> **利益揭露:** 說明欄聲明使用 AI 主播(Grok 生成)與 AI 合成配音;示範 repo 是影片自己的專案;無業配聲明。
> **查證做法:** shallow clone `h1bomb/sprite-stacking-demo` 讀 README、`CREDITS.md`、`slice_from_views.py` 開頭與 `demo.html` 繪製段(**未執行**,讀完刪除),並讀 SpriteCook、dev_dwarf 教學與 Rehan 的 moon-stack 頁面。

## 重點整理

- 把物體切成一層層 2D 俯視圖,每層抬高 1 個像素、**全部繞中心轉同一角度**,錯開的邊緣就成了側面與厚度,不需要 3D 渲染器。
- 斜視角時,在抬高之前把轉好的切片縱向壓扁(教學用 0.75)。
- 從四視圖切片做不出空洞與懸挑;要那些形狀就改用體素建模匯出。
- AI(影片用 Grok)能畫四視圖草稿,但要人工修比例與邊緣才能用。

## 1. 原理

```mermaid
flowchart LR
    A["切片表<br/>橫向長圖,左是地面層"] --> B["每層繞中心轉同一角度"]
    B --> C["縱向壓扁 0.75"]
    C --> D["抬高 層號乘間距,取整"]
    D --> E["由下往上依序繪製"]
```

repo README 給的矩陣順序(與 SpriteCook 寫法一致):

```
translate(pos)
  * translate(0, -round(z * spacing * scale))
  * scale(1, squash)
  * rotate(turn)
```

| 重點 | 影片時間 | 細節 |
|---|---|---|
| 切片表 | [1:06](https://www.youtube.com/watch?v=fP9G3nnn97U&t=56s) | 參考跑車 15 層、每層 24×43 像素(SpriteCook 教學一致) |
| 壓扁係數 | [2:42](https://www.youtube.com/watch?v=fP9G3nnn97U&t=152s) | 1 是正上方俯視;教學用 0.75;低於約 0.6 車頂變薄 |
| 畫面大小 | [2:51](https://www.youtube.com/watch?v=fP9G3nnn97U&t=161s) | 係數 1 時 24×52、0.75 時 24×41(43 長加 14 層抬高約為 57,影片的 52 與 41 我無法自行推回,**未能核實**) |
| 採樣 | [2:32](https://www.youtube.com/watch?v=fP9G3nnn97U&t=142s) | 最近鄰、整數像素,否則發糊閃爍([3:18](https://www.youtube.com/watch?v=fP9G3nnn97U&t=188s)) |
| 多物件排序 | [3:25](https://www.youtube.com/watch?v=fP9G3nnn97U&t=195s) | 以每個物件貼地點為單位排整疊,不要拆成單片排 |

## 2. 從四視圖切片

規則([1:35](https://www.youtube.com/watch?v=fP9G3nnn97U&t=85s)):俯視、側視、正視、後視都有像素的位置才保留。側視圖由下往上每一列對應一層切片,頂面顏色取俯視圖,邊緣取對應方向視圖。repo 的 `slice_from_views.py` 依 SpriteCook 的腳本,另加背景去除、像素格量化與除錯輸出,讓沒有 alpha 的 JPEG 或抗鋸齒圖也能用。

限制([4:36](https://www.youtube.com/watch?v=fP9G3nnn97U&t=266s)):皮卡貨斗、拱門、尾翼這類空洞或懸挑會被切成實心,要手動修切片,或改用 MagicaVoxel 匯出各層。

## 3. 引擎與進階

- **Godot([3:38](https://www.youtube.com/watch?v=fP9G3nnn97U&t=208s)):** 在節點的 `_draw()` 裡為每層設定抬高與旋轉變換、從切片表取區域繪製,預設紋理過濾設 Nearest;車的轉角用速度方向角減 90 度。
- **Rehan 的登月場景([3:58](https://www.youtube.com/watch?v=fP9G3nnn97U&t=228s),頁面已核實):** 模型是小體素網格(登月艙 70×70×44),用高度當深度緩衝排序;每個體素存法線,轉動時太陽方向固定,亮暗面、地面投影、輪廓線都能算;約 240×135 解析度繪製再硬邊放大;模型用 Python 以方塊、圓柱、圓錐、橢球組出,法線與環境光遮蔽烘焙進去。
- **起源:** dev_dwarf 的 GameMaker 指南寫該技巧在 GameMaker 由 Deadly Yucca 首先記錄,Moppin 的遊戲 NIUM 讓它流行。影片與說明欄只提到 NIUM 流行,沒提前一句。

## 4. Grok 實測(影片自述,[5:14](https://www.youtube.com/watch?v=fP9G3nnn97U&t=304s))

三次生成版面都正確(沒畫成透視圖),但:色塊交界有抗鋸齒過渡色(像素風插畫,不是真像素格)、四視圖比例不一致(最好的一張高度比約 0.8)、月球車俯視 6 輪側視只有 4 輪,堆出來車身變胖、輪子與後照鏡發糊、車頂有洞。直接讓 Grok 生成旋轉組裝影片([6:25](https://www.youtube.com/watch?v=fP9G3nnn97U&t=375s))也不是真的堆疊,只是透視插畫在變形。樣本只有三次,不能代表所有圖像模型。

## 應用案例

- **俯視角賽車或射擊遊戲:** 一台車只需一張切片表就能 360 度轉向,省掉逐角度手繪;2.5D 小型獨立遊戲最合適([7:46](https://www.youtube.com/watch?v=fP9G3nnn97U&t=456s))。
- **效能優化:** 樹、石頭等不會轉的物件,開場把整疊烘焙成一張精靈,當一般精靈畫([7:28](https://www.youtube.com/watch?v=fP9G3nnn97U&t=438s))。
- **描邊:** 整疊畫到離屏緩衝再描一圈;逐層描邊斜看時車身內部會出現黑點([7:08](https://www.youtube.com/watch?v=fP9G3nnn97U&t=418s))。
- **讓 AI 出素材的流程:** 要求嚴格正交 2×2 四視圖、同比例、1 像素深色描邊、平塗色;生成後放大 8 倍檢查抗鋸齒,並對照各視圖的高度比例再切片。

## 附錄:查證紀錄

- 已核實:原理、矩陣順序、15 層 24×43、0.75 與 0.6、四視圖限制、Godot 要點(SpriteCook 教學)、Rehan 頁面各項、NIUM 流行說法(dev_dwarf)。
- 未能核實:Kimo 與 Rehan 的 X 貼文(未開啟)、24×52 與 24×41 的畫面尺寸、Grok 實測結果、Godot 範例是否能在指定版本執行。

## 相關筆記

- [[pixelfx-code-pixel-effects-agent-render-feedback-loop]] — 用程式生成像素特效並讓 Agent 看結果修正
- [[blender-threejs-three-ways-glb-mcp-code-only-oceanads]] — 真 3D 路線的取捨
- [[unreal-engine-mcp-claude-game-dev-reality-check]] — AI 參與遊戲開發的實際水位
- [[code-driven-ai-illustrations-svg-blender-vs-image-models-why-qq]] — 圖像模型直接出圖與用程式畫圖的差別
- [[ai-frame-interpolation-anime-60fps-rife-timing-mia]] — 2D 美術流程裡 AI 能做與不能做的部分
- [[gta-v-frame-rendering-graphics-study-deferred-gbuffer-devidxu]] — GTA V 延遲渲染流程拆解
- [[no-coding-wuxia-pixel-game-with-ai-alchemist-20261228]] — 用 AI 做武俠像素遊戲:2D 角色與 3D 場景的取捨、截圖並排驗收

## 來源

- 影片:https://www.youtube.com/watch?v=fP9G3nnn97U (Why QQ,2026-11-21;Whisper 轉錄)
- Repo:https://github.com/h1bomb/sprite-stacking-demo
- SpriteCook:https://www.spritecook.ai/blog/sprite-stacking-pixel-art
- dev_dwarf 指南:https://dev-dwarf.github.io/dwarfdev/tutorials/2021/01/24/Stack3D-Guide.html
- Rehan Sheikh moon-stack:https://patch.gg/rehan/moon-stack
