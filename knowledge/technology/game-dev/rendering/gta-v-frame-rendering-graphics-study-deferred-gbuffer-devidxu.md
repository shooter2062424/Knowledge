# GTA V 一幀畫面怎麼渲染:環境貼圖、延遲渲染 G-Buffer、陰影與 SSAO

> 來源:知乎 DevidXu〈GTA5:一帧精美的画面是如何渲染的?〉(2018-06-04),內容主要取自 Adrian Courrèges 2015 年的逆向分析(PC 版、DirectX 11)。
> 這是他人用抓幀工具反推的結果,**不是 Rockstar 官方文件**。

## 重點整理

- 一幀的前段:低解析環境貼圖 → Compute Shader 做剔除與 LOD → G-Buffer → 陰影、SSAO → 合併打光。
- 延遲渲染:先把每個像素的顏色、法線、材質寫進多張緩衝,最後才算光照,光源多也撐得住。
- 省成本的手法很一致:**低解析先做**(cubemap 128×128、SSAO 半解析、陰影 1/8 預判)、**通道塞滿**(alpha 通道拿來放遮罩與陰影)。
- 知乎版有兩處要修正:cubemap 的 30 個 draw call 是**每一面**;深度緩衝除了對數之外還**反轉 Z**。

![合併後的畫面](assets/gta-v-frame-rendering-graphics-study-deferred-gbuffer-devidxu/combined.jpg)

*G-Buffer 合併打光後的結果(圖出自 Adrian Courrèges,轉引自知乎)。*

## 流程

```mermaid
flowchart TB
    A["環境 cubemap<br/>每面 128x128"] --> B["轉雙拋物面貼圖"]
    B --> C["Compute Shader<br/>剔除與 LOD"]
    C --> D["G-Buffer<br/>約 1900 draw calls"]
    D --> E["級聯陰影<br/>約 1000 draw calls"]
    D --> F["SSAO 半解析"]
    E --> G["合併打光, HDR"]
    F --> G
    B -.反射用.-> G
```

## 1. 環境貼圖

每幀先從攝影機位置朝 6 個方向畫出環境 cubemap,給水面等反射用。只畫地形、天空、大樓的低精度模型,所以水裡看不到行人、車、圍欄。

![水面倒影沒有人物](assets/gta-v-frame-rendering-graphics-study-deferred-gbuffer-devidxu/reflection-no-people.jpg)

接著把 6 面轉成 2 面的**雙拋物面貼圖**。反射面多半朝上,查表大多落在上半球。

![雙拋物面貼圖](assets/gta-v-frame-rendering-graphics-study-deferred-gbuffer-devidxu/dual-paraboloid.jpg)

## 2. 剔除與 LOD

Compute Shader 逐物件決定畫不畫、用哪一級模型;超過距離的草和花直接不畫。(PS3 沒有 compute shader,原作者推測同樣的工作由 Cell SPU 做。)

## 3. G-Buffer

一個 draw call 同時寫多張渲染目標(MRT),約 1900 個 draw call 產生下列緩衝:

| 緩衝(RGBA8) | RGB | Alpha |
| --- | --- | --- |
| Diffuse | 物體本色,**已先算太陽方向光** | 抖動/混合遮罩 |
| Normal | 世界空間法線 | 可能是近處植物遮罩(原作者不確定) |
| Specular | R 強度、G 光澤度、B 菲涅耳 | 之後存陰影 |
| Irradiance | R 太陽輻照、G 可能是第二光源、B 自發光 | 標記皮膚與植被 |
| Depth / Stencil | 深度與物件類別 | — |

![各緩衝總覽](assets/gta-v-frame-rendering-graphics-study-deferred-gbuffer-devidxu/buffers.jpg)

Stencil 值:`0x89` 玩家角色、`0x82` 玩家載具、`0x01` NPC、`0x02` 其他車輛、`0x03` 植被、`0x07` 天空。

### 前向與延遲的差別

- **前向渲染**:畫每個物體時就算光照。物體重疊和光源很多時,大量像素的光照計算會白做。
- **延遲渲染**:每個像素最後只留最前面的資料,光照只算那一次。夜景數百盞燈因此可行。

### 由前往後畫

不透明物體由近到遠畫,被擋住的像素在進像素著色器前就被深度測試丟掉。

### 抖動 (alpha stippling)

遠樹的像素以棋盤格丟一半(約等於 `(x + y) % 2 == 0`),用來讓 LOD 切換不突兀,**不是為了省效能**。之後一個後處理 pass 依 diffuse alpha 找出這些像素,和鄰點混合;原作者說仍會殘留棋盤紋。

![抖動處理前後](assets/gta-v-frame-rendering-graphics-study-deferred-gbuffer-devidxu/dither.jpg)

### 深度:對數加反轉

傳統深度值和 `1/z` 成線性,精度集中在近處,地圖很大時遠處容易 Z-fighting。原作者判斷 GTA V 用**對數 Z-buffer 並反轉 Z**,讓浮點數在 0 附近的精度用在遠處。

知乎文給的公式是常見的對數深度寫法,**原分析沒有給公式**,不能當成 GTA V 的實作:

$$z=\frac{\log(C w+1)}{\log(C\,far+1)}\cdot w$$


## 4. 陰影

- 4 級級聯陰影貼圖,排在一張 1024×4096 紋理,約 1000 個 draw call。越近的範圍解析度越高。

![四級陰影貼圖](assets/gta-v-frame-rendering-graphics-study-deferred-gbuffer-devidxu/shadow-cascades.jpg)

- 太陽陰影與雲影合併、做考慮深度的模糊後,存進 **Specular 的 alpha**。
- 省算力:先縮到 1/8 做輕量模糊,判定「完全照亮」的像素,原尺寸模糊直接輸出 1。

## 5. SSAO

從線性深度在**半解析度**計算,雜訊很重,再做水平、垂直兩次考慮深度的模糊。

![SSAO](assets/gta-v-frame-rendering-graphics-study-deferred-gbuffer-devidxu/ssao.jpg)

## 6. 知乎文沒寫到的後段(取自原分析第 2、3 篇)

| 階段 | 做法 |
| --- | --- |
| 燈光 | 每盞燈用網格在合併後逐像素打光;遠處車頭燈只是兩個 quad |
| 皮膚 | 依遮罩做次表面散射 |
| 水面與鏡子 | 平面反射 240×120,折射圖半解析;看不到或太遠就跳過 |
| 大氣 | 半解析光束、霧、天空穹頂(1 個 draw call)、環狀網格上的雲 |
| Tone mapping | HDR 16-bit float;自動曝光(亮度取 1×1);**Uncharted 2 (Hable) 算子**;bloom 縮到 1/16 再放大 |
| 鏡頭效果 | 抗鋸齒、色差、光暈、景深 (CoC)、動態模糊 |
| 遠景 LOD | Vinewood 山丘一個 draw call、2500 三角形 |

**HDR 別搞混**:知乎附錄那套 Reinhard 公式是原作者**把截圖轉成可看的圖**用的;遊戲本身用 Uncharted 2 算子。

## 原分析第 2、3 篇的實際數字

第 2 篇(LOD 與反射)與第 3 篇(後處理)補上前面沒寫到的細節,皆為 Courrèges 原文:

- **夜景燈光**:每一個小光點是 32×32 貼圖的 quad,批次成 instanced geometry,仍有「數萬個多邊形」的量。
- **遠處車頭燈**:兩個 quad 就足以營造效果。
- **遠山 LOD**:Vinewood Hills 整片是一個 draw call、2500 三角形。
- **串流**:切換角色後約需 5 秒整理資產;飛行時的高細節串流是 PC 選項。
- **平面水面反射**:240×120,場景上下翻轉渲染再取樣對稱位置。
- **折射圖**:由水面部分產生,大小為原緩衝的一半,並加入水的不透明度與焦散。
- **鏡子**:與水面同一技術,只做反射;畫面外或距離太遠就跳過,顯示為黑色 quad。
- **太陽光暈**:12 個旋轉 quad 組成光芒,沿「太陽到畫面中心」的軸放 70 個 sprite;光暈大小與光圈成比例。
- **景深**:由深度算 CoC,存為 [-1, 1] 的有號值;前景失焦像素以 compute shader 做兩 pass 模糊,全解析度。
- **動態模糊**:只由攝影機旋轉產生方向模糊,玩家以 stencil 遮罩排除。
- **結尾的「Wasted」畫面**:模糊 → 灰階 → 暗角與膠片顆粒 → 文字。

第 1 篇中的 4 張 RGBA8 緩衝、1900/1000 draw call、1024×4096 陰影圖集、Uncharted 2 算子、PS3 256MB 等數字,第 2、3 篇**沒有出現**,因此仍以第 1 篇為準。

## 深度精度的背景(NVIDIA)

Depth buffer 的值是 **1/z 的線性重映射**,精度集中在近平面,遠處快速失去精度;把遠平面推到無限遠幫助很有限。NVIDIA 文章建議用**浮點數的 reversed-Z**(近 = 1、遠 = 0),在遠處的精度明顯較好,並說明它「不是萬靈丹」,對極遠距離的開放世界仍需仔細設計。

這和本文「對數深度 + 反轉 Z」是同一類問題的兩種解法:前者靠浮點分布,後者靠改寫深度函數。NVIDIA 文章是**一般性的精度分析**,沒有說 GTA V 的實作。(來源:NVIDIA 開發者網站,以 WebFetch 摘要讀取,非全文。)

## 色調映射的背景(Reinhard 2002)

Reinhard 等人的 *Photographic Tone Reproduction for Digital Images* 定義了兩種算子:

- **全域算子**:`L_d = L(1 + L/L_white²)/(1 + L)`,L_white 是會被映射為純白的最小亮度;L_white 無限大時退回 `L/(1+L)`。
- **局部算子**:用多尺度的中心-周圍差分(Difference of Gaussians)為每個像素選尺度,分母改成局部平均亮度 V1。

作者用 Reinhard 把截圖轉成可看的圖;遊戲本身用 Uncharted 2 算子(第 1 篇)。兩者都屬於 HDR 轉 LDR 的映射,但**不是同一個**。(來源:UUCS-02-001 技術報告;期刊正式版未核對。)

## 應用案例

- **自製引擎/Unity 專案光源很多**:改延遲渲染,先規劃 G-Buffer 通道配置,把遮罩塞進 alpha。
- **開放世界遠景閃爍**:換反轉 Z(或對數深度)再檢查 far plane。
- **後處理太貴**:照抄「低解析預判、高解析只算需要的像素」,用在陰影模糊、AO、bloom。
- **學抓幀分析**:用 RenderDoc 抓自己專案一幀,照本文順序逐 pass 對照。

## 附錄:查證紀錄

| 知乎文說法 | 判定 | 依據(Courrèges 原文) |
| --- | --- | --- |
| cubemap 128×128、只畫大景物、轉雙拋物面 | ✅ 已核實 | 第 1 篇 |
| 「只要約 30 個 draw call」完成 cubemap | ⚠️ 需修正 | 每一面約 30 個 |
| 5 張渲染目標 | ⚠️ 需補充 | MRT 上限 5;原文列出 4 張 RGBA8 加 depth-stencil |
| G-Buffer 約 1900、陰影約 1000 draw calls | ✅ 已核實 | 第 1 篇 |
| 對數深度 | ⚠️ 需補充 | 另有反轉 Z;公式非原文 |
| 陰影 1/8 預判、SSAO 半解析 | ✅ 已核實 | 第 1 篇 |
| Irradiance 城市偏綠是考慮熱島效應 | ❓ 知乎作者猜測 | 原文只說 G 可能是第二光源 |
| 雙拋物面能減輕接縫、節省顯存 | ❓ 部分推論 | 原文主要理由是查表多在上半球 |
| PS3 只有 256MB 顯示記憶體 | ✅ 已核實 | 原文引 256MB RAM 加 256MB VRAM |

## 相關筆記

- [[unreal-engine-4-vs-5-rendering-deep-dive-nanite-lumen-vsm]] — 延遲渲染之後的 Nanite、Lumen、虛擬陰影貼圖
- [[sprite-stacking-pseudo-3d-pixel-art-why-qq]] — 另一種用巧思省 3D 成本的做法
- [[pixelfx-code-pixel-effects-agent-render-feedback-loop]] — 用渲染回饋驗證畫面效果

## 來源

- [GTA5:一帧精美的画面是如何渲染的?(DevidXu,知乎)](https://zhuanlan.zhihu.com/p/37360613):依使用者提供的網頁存檔整理;圖片出自該文,多數原圖為 Adrian Courrèges 的分析截圖,遊戲畫面版權屬 Rockstar Games。
- Adrian Courrèges, GTA V - Graphics Study:[第 1 篇](https://www.adriancourreges.com/blog/2015/11/02/gta-v-graphics-study/)、[第 2 篇](https://www.adriancourreges.com/blog/2015/11/02/gta-v-graphics-study-part-2/)、[第 3 篇](https://www.adriancourreges.com/blog/2015/11/02/gta-v-graphics-study-part-3/)
