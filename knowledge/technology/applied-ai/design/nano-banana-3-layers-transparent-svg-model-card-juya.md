# Nano Banana 3:圖層拆分、透明背景、可編輯 SVG——對照 Google 官方部落格與模型卡(橘鸦 Juya 早報 12/9)

> 整理自橘鸦 Juya〈Google 发布 Nano Banana 3:支持图层拆分与透明背景【AI 早报 2026-12-09】〉([`j550N9Qug6I`](https://www.youtube.com/watch?v=j550N9Qug6I),6:39,**官方 zh-Hans 字幕**,帶時間)的第一條新聞。該片其餘條目(OpenAI dotmail、MiniMax Code、Meta Muse Ember 1.1、蚂蚁 Ling-3.2-flash 等)本篇**沒有核實、不收**,記入巡檢存量。
> 我讀了 Google 官方部落格全文(12/8 發布、12/9 更新)與 **Nano Banana 3 模型卡 PDF 全文**(8 頁,含評測表),逐項對照早報。⚠️ **評測表是 Google 自己跑的內部評測**,不是第三方結果,見第 3 節。
> 作者利益:早報無業配;模型卡與部落格是 Google 自己的產品宣傳。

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

## 相關筆記

- [[code-driven-ai-illustrations-svg-blender-vs-image-models-why-qq]]:讓模型寫 SVG 或 Blender 腳本 vs 圖像模型,可對照 Nano Banana 3 的「可編輯 SVG」路線
- [[claude-design-review]]:另一條「AI 做設計」路線的評測
- [[diagram-design-skill-rules-not-model-yaha]]:設計靠規則還是靠模型
- [[ai-morning-news-weekly-2026-11-12-to-11-17-juya]]:同系列 Juya 早報週報;其中也提到 Gemini 4 Hydrogen
- [[google-flow-omni-1-2-flash-360p-draft-upscale-credits-yaha]]:Flow 裡用 Nano Banana 出參考圖再交給 Omni 1.2 Flash 做影片,含官方點數表

## 來源

- 影片:[Google 发布 Nano Banana 3:支持图层拆分与透明背景【AI 早报 2026-12-09】(橘鸦 Juya)](https://www.youtube.com/watch?v=j550N9Qug6I)(官方 zh-Hans 字幕;說明欄列出下列官方連結)
- 官方:[Nano Banana 3 brings precise creative control to your images(Google 部落格,2026-12-08,12-09 更新)](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/)(讀全文)
- 官方:[Nano Banana 3 Model Card(PDF,2026-12)](https://storage.googleapis.com/deepmind-media/Model-Cards/Nano-Banana-3-Model-Card.pdf)(讀全文 8 頁,含評測表)
- 說明欄另列未讀:[DeepMind 模型頁](http://deepmind.google/models/nano-banana/nano-banana-3)、[Gemini app 頁](https://blog.google/innovation-and-ai/products/gemini-app/nano-banana-3-gemini-app/)、[Search 頁](https://blog.google/products-and-platforms/products/search/nano-banana-3-search/)、[Flow 頁](https://blog.google/innovation-and-ai/models-and-research/google-labs/google-flow-nano-banana-3/)、[Google Pics 頁](https://blog.google/products-and-platforms/products/workspace/nano-banana-google-pics/)
