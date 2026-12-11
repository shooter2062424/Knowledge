# Nano Banana 3:圖層拆分、透明背景、可編輯 SVG——對照 Google 官方部落格與模型卡(橘鸦 Juya 早報 12/9)

> 整理自橘鸦 Juya〈Google 发布 Nano Banana 3:支持图层拆分与透明背景【AI 早报 2026-12-09】〉([`j550N9Qug6I`](https://www.youtube.com/watch?v=j550N9Qug6I),6:39,**官方 zh-Hans 字幕**,帶時間)的第一條新聞。該片其餘條目(OpenAI dotmail、MiniMax Code、Meta Muse Ember 1.1、蚂蚁 Ling-3.2-flash 等)本篇**沒有核實、不收**,記入巡檢存量。
> 我讀了 Google 官方部落格全文(12/8 發布、12/9 更新)與 **Nano Banana 3 模型卡 PDF 全文**(8 頁,含評測表),逐項對照早報。⚠️ **評測表是 Google 自己跑的內部評測**,不是第三方結果,見第 3 節。
> 作者利益:早報無業配;模型卡與部落格是 Google 自己的產品宣傳。
> **2026-12-12 增補第 5 節:** Agent 煉金術士〈Nano Banana 3 做的 Live2D,能直接開台嗎?〉(`YWUq-yBD_3s`),拆件流程、實作案例與工具授權核實。

---

## 一句話總結

**Nano Banana 3 把「生成一張圖」改成「可以局部編輯的圖」:點選或描述一個物體就能單獨改、把平面圖拆成背景/物體/文字三層並補全被擋住的部分、輸出透明背景與可編輯 SVG。** 早報的重點整理與官方一致;但模型卡自己的表顯示它**不是全面領先**:在顏色控制與字型控制上輸給對手 GPT-Image-2.5 Sunburst,在「風格化」上還比上一代 Nano Banana 2.1 退步。

## 1. 早報逐項核對

| 早報說法 | 時間 | 判定 | 官方出處 |
|---|---|---|---|
| Google 正式發布 Nano Banana 3 | [0:08](https://www.youtube.com/watch?v=j550N9Qug6I&t=0s) | ✅ | 部落格日期 2026-12-08,「our best and most precise image model yet」 |
| 像素級對象隔離 | [0:11](https://www.youtube.com/watch?v=j550N9Qug6I&t=1s) | ✅ | 「use spatial understanding to identify and isolate the pixel boundaries of objects from a simple tap, doodle, or prompt description」 |
| 平面圖拆成背景、物體、文字獨立圖層並補全遮擋 | [0:13](https://www.youtube.com/watch?v=j550N9Qug6I&t=3s) | ✅ | 「prompt a flat image into separate layers: the background, the objects, and the text… fills in what was hidden behind each piece」 |
| 支援透明背景、指定色值 | [0:18](https://www.youtube.com/watch?v=j550N9Qug6I&t=8s) | ✅ | 「recolor an object with a specific hex code」「make any background transparent」 |
| API 與 Flow 輸出可編輯 SVG | [0:20](https://www.youtube.com/watch?v=j550N9Qug6I&t=10s) | ✅ | 「Request SVG outputs in the API or Google Flow… live editable text and scene-aware effects」 |
| 原生輸出 1K、2K,最高放大到 8K | [0:22](https://www.youtube.com/watch?v=j550N9Qug6I&t=12s) | ✅ | 「native 1K and 2K outputs, with options to upscale up to 4K and 8K」 |
| 現已在 Gemini、Antigravity、Search、Flow、Pics 推出 | [0:26](https://www.youtube.com/watch?v=j550N9Qug6I&t=16s) | ✅ ⚠️ 有條件 | 部落格列出更多管道(Gemini API、Google Workspace、Adobe、Figma Weave、Comfy、Unreal Engine 等),但註明「Availability and specific features will vary by product」,**付費方案才有部分功能**(AI Studio 需付費金鑰或 Pro/Ultra;Pics 與 Workspace 限 Pro/Ultra 與部分企業方案) |

## 2. 影片沒講、但官方文件有的重點

1. **模型身份**(模型卡):Nano Banana 3 是 Gemini 3 系列,「**adapted from Gemini 3.6 Flash**」;「某些新延伸能力由其他 Gemini 模型啟用,例如 **Gemini 4 Hydrogen**」。也就是它是由文字模型改造而來,圖層等進階功能可能還倚賴另一個模型。**哪些功能具體由 Hydrogen 啟用,卡上沒說**。
2. **輸入輸出**(模型卡):文字輸入 64K token,圖片輸入脈絡最高 1M;輸出圖片 4K token(原文就是這樣寫,未解釋單位)、文字輸出 64K。
3. **內容溯源**:每張經 Nano Banana 3 生成或編輯的圖都帶不可見 **SynthID 浮水印與 C2PA Content Credentials**,可在 Gemini app、Google Search、Gemini in Chrome 或 SynthID Detector 檢查。
4. **SVG 的具體好處**(部落格):文字可直接在向量檔裡改寫、重排;陰影會隨背景移動、標籤貼合曲面、倒影隨水面反應——但是「Adaptive scene effects」的實際效果**只有官方描述,我沒有實測**。
5. **同時提升項目**:多回合一致性、角色與產品一致、多語文字繪製與翻譯、多張參考圖保持風格、與網路搜尋結合的世界知識、多種長寬比。
6. **已知限制**(模型卡自己列):小字與長段落文字繪製差(1K 輸出常模糊)、角色一致性不總是完美、遮罩/塗鴉編輯的指令遵循與筆跡殘留、偶有「姿態殘留」、左右空間定位偶爾搞混、世界知識/3D 推理/事實性仍有限。知識截止為 2026 年 3 月(部分領域可能只到 2025 年 1 月)。

## 3. 模型卡評測表:不是全面領先

以下全部是**模型卡內表**(Google 自家評測,Elo 型數值為人類並排比較,帶 ± 誤差;0–1 的值為自動評審的比例)。對手 **GPT-Image-2.5 Sunburst**,前代 **Nano Banana 2.1**。

| 項目(文字轉圖) | Nano Banana 3 | Nano Banana 2.1 | GPT-Image-2.5 |
|---|---|---|---|
| 視覺設計 | 1015 ± 19.5 | 993 ± 13.0 | 1012 ± 13.0 |
| **顏色控制** | 1033 ± 20.5 | 879 ± 14.5 | **1146 ± 17.0** |
| **字型控制** | 1034 ± 19.5 | 926 ± 15.0 | **1045 ± 14.0** |
| 世界知識 | **0.776** | 0.600 | 0.738 |
| 文字繪製 | **0.716** | 0.592 | 0.652 |
| 透明背景 | **0.93** | 0.429 | 0.922 |
| 代理式思考 | **0.601** | 0.201 | 0.450 |
| 分層 SVG | **1093 ± 14** | — | 994 ± 18 |

| 項目(編輯) | Nano Banana 3 | Nano Banana 2.1 | GPT-Image-2.5 |
|---|---|---|---|
| 角色一致性 | **1053 ± 14** | 960 ± 20 | 1016 ± 9 |
| 遮罩/塗鴉編輯 | 1072 ± 16 | 972 ± 14 | 1065 ± 16 |
| 圖層拆解 | **1109 ± 24** | — | 997 ± 17 |
| 產品一致性 | **1053 ± 15** | 979 ± 12 | 1003 ± 11 |
| **風格化** | 1040 ± 17.5 | **1098 ± 13.0** | 970 ± 11.5 |
| 精準編輯 | **0.824** | 0.701 | 0.794 |

**我的判讀:**
- ✅ 官方最強調的「圖層、SVG、透明背景、角色/產品一致」確實是領先項,且與對手差距大(圖層拆解 1109 vs 997、分層 SVG 1093 vs 994)。**但這些項目 GPT-Image-2.5 沒有專門設計,對比可能偏向 Google 自己定義的測項。**
- ⚠️ **顏色控制輸給 GPT-Image-2.5 約 113 分、字型控制略輸**——而部落格卻強調「hex 色碼、指定字型」,這兩項是它的賣點,卻不是最強。
- ⚠️ **風格化比 Nano Banana 2.1 退步**(1040 vs 1098),部落格沒提;需要藝術風格轉換的人別直接升級。
- ⚠️ **「透明背景 0.93 vs 0.922」其實幾乎打平**;相對前代 0.429 是大進步,但對 GPT-Image 的優勢不顯著。
- ⚠️ 誤差區間:視覺設計 1015 ± 19.5 vs 1012 ± 13,**統計上沒有差異**。
- ❓ 評測集、樣本數、評審是誰、對手是否使用同等設定,模型卡沒細說;「Thinking」是否同等開啟也未說明。獨立第三方評測我**沒找到**。

```mermaid
flowchart LR
    A["平面圖或提示詞"] --> B["空間理解<br/>辨識物體像素邊界"]
    B --> C["圖層拆解<br/>背景 / 物體 / 文字"]
    C --> D["補全被遮擋區域"]
    D --> E["輸出:圖層、透明背景、<br/>可編輯 SVG"]
    E --> F["SynthID + C2PA<br/>標記來源與編輯歷史"]
```

## 4. 應用案例

- **改海報標題不動版面**:官方示範「Swap a poster headline without breaking the layout」。實務上先用圖層拆解把文字層獨立出來,再改字或字型;注意模型卡自己承認長段落與小字繪製較差,海報大標題比內文可靠。
- **產品圖換場景**:官方示範「move a product while the lighting adjusts automatically」。電商可保持產品一致性(評測 1053 vs 對手 1003)再換背景,但要抽查細節是否漂移。
- **做貼紙、圖示、Logo 的透明底**:透明背景指標 0.93,可取代以往「生成後再去背」的步驟;出圖後仍應放在深淺不同底色上檢查邊緣。
- **挑模型時**:需要「精準色碼」或「風格轉換」的任務,**先小量比較 GPT-Image-2.5 與上一代 Nano Banana 2.1**,別只看新模型的宣傳項目。
- **工作流整合**:Adobe、Figma Weave、Comfy、Unreal Engine 是官方列的第一批整合;已有這些工具的團隊,先測圖層匯入是否符合自己的檔案規格。

## 5. 延伸:拿圖層拆分做 Live2D,能直接開台嗎(Agent 煉金術士 12/11 + 原文核實)

> **來源:** YouTube「Agent 煉金術士」〈Nano Banana 3 做的 Live2D,能直接開台嗎?〉(2026-12-11,10 分 9 秒,影片 ID `YWUq-yBD_3s`,**官方 zh-Hant 字幕**,帶時間)。
> **核實方式:** 派人讀 Gemini API 圖像生成文件全文與價格頁、Live2D 官方教學與 FREE/PRO 比較頁、VTube Studio 的 Steam 頁與 wiki、ずんだもんのAI教室影片(`1g9xwnGZ9iE`)日文字幕全文與配套文章,clone 五個 repo 讀 README 與授權,X 貼文透過 fxtwitter 讀到兩則。
> **立場:** 影片無業配。**結論先講:** 影片的主線「AI 讓拆件變便宜,但離開台還差建模與細修兩步」站得住;拆件一晚、一兩美元是作者自述,不是官方數字。

**5.1 一張圖變 VTuber 的四段路**

```mermaid
flowchart LR
    D["① 設計<br/>任何生圖模型"] --> P["② 拆件與補畫<br/>Nano Banana 3 讓這段變便宜"]
    P --> R["③ 建模<br/>Cubism 或 PSD2Live 自動做<br/>輸出 .moc3"]
    R --> F["細修<br/>建模師逐角度調"]
    F --> S["④ 直播<br/>VTube Studio 只吃 Live2D Cubism 模型"]
```

影片([1:04](https://www.youtube.com/watch?v=YWUq-yBD_3s&t=54))把流程分成設計、拆件、建模、直播四段,說 AI 補上的是第二段。Live2D 官方教學([Illustration Processing](https://docs.live2d.com/en/cubism-editor-tutorials/psd/))確實要求頭髮分前髮、側髮、後髮,眼睛分睫毛、眼珠、眼白,嘴分上下唇與口腔,並說明眼白要獨立「因為眼珠移動時,被遮住的部分會露出來」✅。⚠️ 說明欄連的手冊頁沒有這些細節,在教學頁。

**5.2 官方功能:數字都在 API 文件,不在部落格**

| 影片說法 | 判定 | 原文(Gemini API 圖像生成文件) |
|---|---|---|
| 圖層分解一次回 3–6 張同尺寸 PNG,背景一張、各物件一張、原位,被擋住的背景補畫([0:29](https://www.youtube.com/watch?v=YWUq-yBD_3s&t=19)) | ✅ | 「splits an input image into 3 to 6 full-canvas raster PNG layers in a single request」;第 0 層是補好的背景 |
| Google 示範:京都海報 4 張、咖啡杯照片 3 張 | ✅(馬克杯) | 出自 API 文件,不是部落格 |
| 官方文件完全沒提 Live2D | ✅ | 文件全文與部落格都沒有 Live2D、VTuber、rigging |
| 要透明背景別寫「白色背景」,否則留白邊或黑邊([4:10](https://www.youtube.com/watch?v=YWUq-yBD_3s&t=240)) | ✅ | 「Mixed instructions can leave light or dark fringes along the silhouette」 |
| API 一張 1K 約 0.03 美元,沒有免費額度([5:18](https://www.youtube.com/watch?v=YWUq-yBD_3s&t=308)) | ✅ | 精確值 1K 0.0336、2K 0.0504、4K 0.113、8K 0.3402 美元;免費層「Not available」 |
| 模型偶爾搞混左右、3D 推理有限([8:03](https://www.youtube.com/watch?v=YWUq-yBD_3s&t=473)) | ✅ | 見第 2 節模型卡 |

⚠️ **影片沒講的反例:** Live2D-like 專案作者實測,Nano Banana 3 拆出的 5 個部件都是 756×1344,原圖卻是 1086×1448,尺寸與長寬比都不同,疊回去對不上原位,每個部件要另外縮放 0.53 到 1.08 倍,只好自己寫 `tools/fit_parts.py` 用 FFT 估位置。ずんだもん那支用網頁版,19 張裡也有 2 張沒對齊。**文件寫的「同尺寸、原位」不一定會發生**,可能取決於用網頁 Gemini 還是 API 的拆解任務。網頁版還會拒絕「一次拆成 12 層」的請求,圖層拆解只有 API 與 Flow 有。

**5.3 社群怎麼從 3–6 張拆出幾十個部件**

影片([3:06](https://www.youtube.com/watch?v=YWUq-yBD_3s&t=176))整理出四步:先轉成正面、對稱、雙手放下的立繪;一次拆不夠就一個部件呼叫一次;每次 prompt 都寫「和原圖同座標、同大小、被擋處補畫」;背景塗成亮綠或洋紅再用程式去背。

| 實作案例 | 影片 | 核實 |
|---|---|---|
| ずんだもんのAI教室:呼叫 19 次、22 個部件、疊回去差 2.32%、約 50 分鐘、四個分頁、網頁版加 Google AI Pro([3:49](https://www.youtube.com/watch?v=YWUq-yBD_3s&t=219)) | ✅ 全部吻合 | 19 張中 17 張對齊;差異八成在手臂與袖子;加上閉眼後共 24 層 |
| momotomo1:沒用官方圖層分解,一個部件呼叫一次,共 14 次;v1 18 個部件([3:27](https://www.youtube.com/watch?v=YWUq-yBD_3s&t=197)) | ✅;⚠️ 補充 | 作者原文還說「Live2D Cubism 也沒用」,是叫 Muse 經 API 逐張生成、洋紅背景去背、最後用 Python 與 OpenCV 讓角色動,**不是 Live2D 模型**。和 GPT Image 2.6 的比較只是一句「體感」 |
| momotomo1 v2 32 個部件、髮束 14 條 | ❓ 未能核實 | 找不到貼文 |
| LangCore:一張設定圖拆 47 個部件,一隻眼 7 個,母音口型 5 個([2:55](https://www.youtube.com/watch?v=YWUq-yBD_3s&t=165)) | ✅;⚠️ 小修 | README:47 層、每眼 7 層;嘴是 **6 層**(5 個母音加 1 層 VBridger) |
| 12/9 一天 GitHub 多了 6 個相關專案([0:55](https://www.youtube.com/watch?v=YWUq-yBD_3s&t=45)) | ⚠️ 偏低 | `gh search repos live2d --created 2026-12-09` 約 30 個,明確寫到 Nano Banana 3 或 Live2D 風的至少 15 個 |
| 日本創作者 13 次、36 張、約 1.8 美元;中文作者一個角色約 1 美元([5:04](https://www.youtube.com/watch?v=YWUq-yBD_3s&t=294)) | ❓ 未能核實 | 找不到出處。36 張 × 2K 單價 0.0504 = 1.81 美元,吻合;用 1K 則只要 1.21 美元。**推定**是 2K 出圖 |
| 糸瀬あまね:Flow 一次只拆 4 張,再呼叫 14 次湊到 44 個部件 | ❓ 未能核實 | 找不到貼文 |
| Coconala 拆件插圖最便宜方案中位數約 3 萬日圓,交期 3 週到近 2 個月([2:16](https://www.youtube.com/watch?v=YWUq-yBD_3s&t=126)) | ❓ 未能核實 | 搜尋「立ち絵 パーツ分け」第一頁 60 筆起價中位數約 22,500 日圓,頁面沒有交期;影片抽樣方式不明 |

**5.4 會動不等於能開台**

| 影片說法 | 判定 | 原文 |
|---|---|---|
| 爆紅示範多是「Live2D 風」,自己寫網頁或 Python 讓部件變形,沒有輸出 Live2D 模型;Live2D-like 的 README 直接寫不相容([5:46](https://www.youtube.com/watch?v=YWUq-yBD_3s&t=336)) | ✅ | 「Live2D Cubism SDK は使っていません。…Cubism のモデルファイル(`.moc3` など)とは互換性がありません。」 |
| VTube Studio 只支援 Live2D Cubism 模型 | ✅ | Steam 頁:「VTube Studio ONLY supports Live2D Cubism models」 |
| AiDeNier 隔天說那只是試做 | ✅ 部分 | 原貼文自稱「Live2D風のアバター」 |
| ずんだもん把 PSD 丟進 PSD2Live,約 6 秒、82 個參數、輸出 .moc3 與 VTube Studio 設定,但沒在 VTube Studio 實測([6:29](https://www.youtube.com/watch?v=YWUq-yBD_3s&t=379)) | ✅ | PSD2Live repo 建於 2026-09-03;臉部追蹤是用 MediaPipe 讀 Pexels 影片,不是真人鏡頭 |
| Cubism 免費版最多 30 個參數,82 個要用 PRO([9:15](https://www.youtube.com/watch?v=YWUq-yBD_3s&t=545)) | ✅ | FREE 上限 30(含 Blend Shape),**超過就無法存檔** |

**5.5 想自己試:工具、授權與價格(影片沒講的部分)**

| 工具 | 是什麼 | 授權 | 要注意 |
|---|---|---|---|
| [LangCore](https://github.com/Misakago/langcore-live2d-studio) | 網頁版拆件與動態展示 | 程式碼 AGPL-3.0;**角色美術 CC BY-NC-ND 4.0** | 示範角色不可商用、不可改作,不能拿去營利開台 |
| [KomaRig](https://github.com/haskaomni/koma-rig) | 填自己的 Gemini key 拆件並讓角色動 | MIT | `.env.example` 預設 `API_PROVIDER=relay`,走第三方中轉站 VibeShell;要直連 Google 得改成 `google`。輸出是自訂的 `rig.model.json`,**不是 .moc3** |
| [See-through](https://github.com/shitagaki-lab/see-through) | 開源的動漫角色拆件模型(SIGGRAPH 2026 論文) | Apache-2.0 | ⚠️ 影片說 30 多個部件,README 寫「up to 23 layers」;免費管道是 Hugging Face Space(每天 1–2 次)與 ModelScope,**repo 沒提 Colab**;1280 解析度要 12–16 GB VRAM,8 GB 卡用量化版。作者自己說這還不算「圖片轉 Live2D」 |
| [PSD2Live](https://github.com/tsunehimatoi/psd2live) | PSD 自動建模,輸出 `.moc3`、`.cmo3` 與 `.vtube.json` | 主程式 GPL-3.0 | Windows、Linux、macOS 都有安裝包;不含 Cubism SDK 專有元件,與 Live2D 公司無關;附 MCP 介面 |
| Cubism Editor PRO | 官方建模軟體 | 商業 | Indie 月繳 12.89 美元,年繳首年 88.48 美元;可試用 42 天。FREE 版商用只限一般使用者與年營收低於 1,000 萬日圓的小規模事業 |
| VTube Studio | 直播軟體 | 免費 | 去浮水印 DLC 在台灣 Steam 售價 NT$268 |

**5.6 應用案例:替自己的原創角色估一次「到能開台」的成本**

1. **拆件:** 先請模型轉出正面對稱立繪,再用 API 一個部件一次地生成,背景塗洋紅 `#FF00FF` 再去背。以 25 個部件、每個平均重試 1.5 次、2K 出圖估算:25 × 1.5 × 0.0504 ≈ 1.9 美元。之後一定要把部件疊回原圖比對差異,依 5.2 的反例,尺寸與位置可能跑掉。
2. **建模:** PSD 丟進 PSD2Live 自動產生 `.moc3`,參數若超過 30 個,在 Cubism 裡細修就得用 PRO(先用 42 天試用)。
3. **細修與直播:** 眨眼、閉眼、轉頭露出的空白要補畫或手調,這段仍是建模師的工時,也是影片說「還差兩步」的地方。真要營利開台,素材別用 LangCore 的示範角色(不可商用)。

## 相關筆記

- [[code-driven-ai-illustrations-svg-blender-vs-image-models-why-qq]]:讓模型寫 SVG 或 Blender 腳本 vs 圖像模型,可對照 Nano Banana 3 的「可編輯 SVG」路線
- [[claude-design-review]]:另一條「AI 做設計」路線的評測
- [[diagram-design-skill-rules-not-model-yaha]]:設計靠規則還是靠模型
- [[ai-morning-news-weekly-2026-11-12-to-11-17-juya]]:同系列 Juya 早報週報;其中也提到 Gemini 4 Hydrogen
- [[google-flow-omni-1-2-flash-360p-draft-upscale-credits-yaha]]:Flow 裡用 Nano Banana 出參考圖再交給 Omni 1.2 Flash 做影片,含官方點數表
- [[meta-muse-beginner-guide-instagram-threads-gary-chen]]:第 5 節 momotomo1 用 Muse 經 API 逐張生成部件

## 來源

- 影片:[Google 发布 Nano Banana 3:支持图层拆分与透明背景【AI 早报 2026-12-09】(橘鸦 Juya)](https://www.youtube.com/watch?v=j550N9Qug6I)(官方 zh-Hans 字幕;說明欄列出下列官方連結)
- 官方:[Nano Banana 3 brings precise creative control to your images(Google 部落格,2026-12-08,12-09 更新)](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/)(讀全文)
- 官方:[Nano Banana 3 Model Card(PDF,2026-12)](https://storage.googleapis.com/deepmind-media/Model-Cards/Nano-Banana-3-Model-Card.pdf)(讀全文 8 頁,含評測表)
- 說明欄另列未讀:[DeepMind 模型頁](http://deepmind.google/models/nano-banana/nano-banana-3)、[Gemini app 頁](https://blog.google/innovation-and-ai/products/gemini-app/nano-banana-3-gemini-app/)、[Search 頁](https://blog.google/products-and-platforms/products/search/nano-banana-3-search/)、[Flow 頁](https://blog.google/innovation-and-ai/models-and-research/google-labs/google-flow-nano-banana-3/)、[Google Pics 頁](https://blog.google/products-and-platforms/products/workspace/nano-banana-google-pics/)
- 第 5 節影片:[Nano Banana 3 做的 Live2D,能直接開台嗎?(Agent 煉金術士)](https://www.youtube.com/watch?v=YWUq-yBD_3s)(官方 zh-Hant 字幕)
- 官方:[Gemini API 圖像生成文件](https://aistudio.google.com/docs/image-generation)(讀全文)、[價格頁](https://aistudio.google.com/docs/pricing)
- 官方:[Live2D 教學 Illustration Processing](https://docs.live2d.com/en/cubism-editor-tutorials/psd/)、[Cubism FREE/PRO 比較](https://www.live2d.com/en/cubism/comparison/)、[Live2D 商店價格](https://store.live2d.com/en/)
- [VTube Studio Steam 頁](https://store.steampowered.com/app/1325860/VTube_Studio/)、[VTube Studio wiki:載入自己的模型](https://github.com/DenchiSoft/VTubeStudio/wiki/Loading-your-own-Models)
- [ずんだもんのAI教室 實作影片](https://www.youtube.com/watch?v=1g9xwnGZ9iE)(日文字幕全文)與[配套文章](https://media.proplyd-ai.com/articles/nb3-live2d/)
- Repo(讀 README 與授權):[LangCore](https://github.com/Misakago/langcore-live2d-studio)、[KomaRig](https://github.com/haskaomni/koma-rig)、[See-through](https://github.com/shitagaki-lab/see-through)、[PSD2Live](https://github.com/tsunehimatoi/psd2live)、[Live2D-like](https://github.com/kumi0708/Live2D-like)
- X 貼文(經 fxtwitter 讀取):[AiDeNier](https://x.com/de_nier_ai/status/2130450398960091426)、[momotomo1](https://x.com/momotomo1/status/2130579862339584113);其餘 X 貼文未找到
