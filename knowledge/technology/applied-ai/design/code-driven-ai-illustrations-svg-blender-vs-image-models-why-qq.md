# 代碼驅動的 AI 繪圖:讓模型直接寫 SVG、HTML、Blender 腳本,與圖像模型怎麼分工(Why QQ × Simon Willison)

> 影片:[AI 绘图开始变天了:以后 AI 可能直接给你写 SVG 和 Blender](https://youtu.be/amRPTgPhkaM)|頻道:Why QQ|2026-12-06|8:00(官方 zh-Hans 字幕,帶時間)
>
> ⚠️ 核實:讀 Simon Willison 原文〈Code-driven AI illustrations are more useful than images from dedicated image models〉(2026-11-28)與 Hacker News 討論串(item 50724017,約 472 分、201 則留言)。**影片的對照實驗(同一提示詞跑圖像模型 vs SVG vs HTML+CSS)與倉庫畫面我沒看到成品,也沒複現**;各 Reddit / X 案例只有影片轉述,標未能核實。

## 一句話

> 圖像模型給你**一張位圖**;寫程式的模型給你**一份能繼續生產與修改畫面的程式**([2:20 起](https://youtu.be/amRPTgPhkaM?t=130)–[2:26 起](https://youtu.be/amRPTgPhkaM?t=136))。Simon 的立場:對解釋圖、可編輯海報、UI 元件、視覺化、遊戲素材,「code-driven 圖像比較好」;**但 HN 上有前 Figma 員工反駁:能繼續改,不等於好看**([5:43 起](https://youtu.be/amRPTgPhkaM?t=333)–[5:54 起](https://youtu.be/amRPTgPhkaM?t=344))。

```mermaid
flowchart TD
    A["要做視覺內容"] --> B{"需要什麼"}
    B -->|"可編輯 可批量 可動畫"| C["代碼驅動<br/>SVG HTML CSS Canvas Blender"]
    B -->|"照片感 人物 複雜自然材質"| D["圖像模型<br/>藝術方向與材質"]
    C --> E["渲染 截圖給模型 再修正"]
    D --> F["參考圖交給多模態模型轉成結構"]
    F --> C
    E --> G["輸出 PNG 影片 遊戲資產並保留原始檔"]
```

## 0. 核實總表

| 說法 | 判定 | 依據 |
|---|---|---|
| Simon 用 Gemini 4 Neon 做 1970 年代風格 SVG 海報,提示詞是「Create an SVG poster promoting the Kakapo recovery project, research details first…1970s graphic design」 | ✅ | Simon 原文引用相同提示詞 |
| 模型先搜尋資料,整理鴞鸚鵡外形、保護現況與種群數據 | ✅ | 原文:AI Studio 跑 Google 搜尋,Simon 說**「我查過,數字都正確」**(影片沒提他有核對) |
| 有膠囊形狀裡的文字放不下,Simon 截圖請模型修 | ✅ | 原文:「The text here doesn't fit the pill, fix it」並附截圖 |
| AI Studio 本身無法渲染 SVG,需截圖回饋 | ✅ | 原文:「AI Studio doesn't render SVGs, so the models there can't spot visual mistakes without assistance」 |
| 成品可直接改字、也可丟 Illustrator、Inkscape、Boxy SVG | ✅ | 原文同 |
| 「Simon 後來在討論裡也談到把向量結果交給圖像模型補細節、先在 Blender 做粗略場景給影片模型當空間參考」 | ❓ 未能核實 | 我在 HN 討論前 25 則留言沒找到這段,可能在更後面或別處 |
| 前 Figma 員工:模型能畫出來,不等於能做藝術指導 | ✅ | HN 留言 jjcm:曾在 Figma、現在做以圖像模型為基礎的 UI 設計工具,「承認自己有偏見」,主張結果可編輯但「你想把那隻鸚鵡印在 T 恤上嗎?」,LLM 擅長實作、但沒有「可驗證的目標」就容易平庸 |
| Reddit 手繪風 SVG、黑暗奇幻 SVG 封面加晝夜動畫(176 KB)、Fable/Opus 寫 Blender 腳本做低面數模型、混元 3D + Blender + Meshy 的飛彈車(三角形數 2,552→791) | ❓ 未能核實 | 影片轉述社群貼文;我沒開原貼文 |
| 某開發者的低面數模型站,12/3 搜尋框顯示 7,788 個模型 | ❓ 未能核實 | 影片自述查過,我沒查;數字會變動 |
| 傳統圖像模型文字排版容易出現字形、間距、對齊問題 | ✅ | Simon 原文:模型直接輸出文字形狀,沒有真實字型排版系統的一致性保證;並補註:**Ideogram 4.0 宣稱已有「bounding-box layout control」(結構化 JSON 提示)**,影片沒提 |

## 1. 為什麼要用程式畫圖([0:03 起](https://youtu.be/amRPTgPhkaM?t=0))

- **痛點**([0:03 起](https://youtu.be/amRPTgPhkaM?t=0)–[0:20 起](https://youtu.be/amRPTgPhkaM?t=10)):想把標題往左移一點、換字型、換一張圖,往往要重新描述讓模型再畫一次;改三四輪,原本滿意的部分也跟著變。
- **兩種交付物**([1:47 起](https://youtu.be/amRPTgPhkaM?t=97)–[2:26 起](https://youtu.be/amRPTgPhkaM?t=136)):圖像模型給的是「完成的畫面」,文字、人物、裝飾都已變成像素;寫碼的模型給 SVG(文字節點、路徑、漸層、遮罩)、HTML+CSS、Canvas、Three.js、**Blender Python**,最終仍可渲染成 PNG,但背後留著結構化原始檔。
- **四個優勢**([2:28 起](https://youtu.be/amRPTgPhkaM?t=138)–[3:22 起](https://youtu.be/amRPTgPhkaM?t=192)):①**精確控制**(標題左移 20 像素、圖示縮小 30%、背景換深藍,都是改具體元素);②**文字與排版**(用真字型、CSS 控制字號行高,文字始終可改);③**批量生產**(同一套模板換中英文版、不同比例);④**可直接動起來**(SVG 動畫、Canvas 粒子、Three.js 旋轉場景、WebGPU 即時特效)。

## 2. 案例與工作流([0:20 起](https://youtu.be/amRPTgPhkaM?t=10)、[4:02 起](https://youtu.be/amRPTgPhkaM?t=232)、[4:37 起](https://youtu.be/amRPTgPhkaM?t=267))

- **Simon 的海報**([0:20 起](https://youtu.be/amRPTgPhkaM?t=10)–[1:42 起](https://youtu.be/amRPTgPhkaM?t=92)):復古奶油色底、深綠橘黃、絲網印刷質感、中央綠色鴞鸚鵡、同心圓背景、下方種群與保護島資訊。
- **同題對照實驗**([3:27 起](https://youtu.be/amRPTgPhkaM?t=197)–[3:58 起](https://youtu.be/amRPTgPhkaM?t=228)):影片說明用同一句提示詞(1980 年代復古科技雜誌封面、CRT 螢幕綠色代碼、紫青黑配色、標題 FUTURE IS CODE)分別走圖像模型與 SVG、HTML+CSS,再改標題、顏色、位置、視角,並稱程式碼放在倉庫。⚠️ 我沒看到那個倉庫。
- **他人案例(轉述)**:要求模型把畫面分成多個 SVG 圖層並控制層級、輸出至少 2000 像素 PNG([4:02 起](https://youtu.be/amRPTgPhkaM?t=232)–[4:14 起](https://youtu.be/amRPTgPhkaM?t=244));Claude Code 做手繪風插畫與加晝夜動畫的 SVG([4:16 起](https://youtu.be/amRPTgPhkaM?t=246)–[4:34 起](https://youtu.be/amRPTgPhkaM?t=264));Fable 或 Opus 寫 Blender Python 做低多邊形模型進 Three.js 遊戲([4:37 起](https://youtu.be/amRPTgPhkaM?t=267)–[4:47 起](https://youtu.be/amRPTgPhkaM?t=277));混合流程:圖像模型一次生四種概念 → 混元 3D 生網格 → Blender 與 Agent 清理 → Meshy 做紋理([4:51 起](https://youtu.be/amRPTgPhkaM?t=281)–[5:08 起](https://youtu.be/amRPTgPhkaM?t=298))。

## 3. 限制與提醒([5:37 起](https://youtu.be/amRPTgPhkaM?t=327))

- **能改 ≠ 好看**([5:43 起](https://youtu.be/amRPTgPhkaM?t=333)–[5:54 起](https://youtu.be/amRPTgPhkaM?t=344)):HN 前 Figma 員工的核心論點;SVG 要大量路徑與細節控制,人物、動物、複雜自然環境,模型可能做出「結構合理但視覺平庸」的插圖([5:55 起](https://youtu.be/amRPTgPhkaM?t=345)–[6:06 起](https://youtu.be/amRPTgPhkaM?t=356))。HN 另一位留言甚至說成品「看起來就像餐廳菜單上那種 LLM 圖」。
- **要有視覺回饋**([6:06 起](https://youtu.be/amRPTgPhkaM?t=356)–[6:21 起](https://youtu.be/amRPTgPhkaM?t=371)):模型要看到最終渲染,Simon 的實驗必須人工截圖;沒有回饋就無法獨立發現排版問題([6:13 起](https://youtu.be/amRPTgPhkaM?t=363))。
- **何時仍需圖像模型**([6:23 起](https://youtu.be/amRPTgPhkaM?t=373)–[6:30 起](https://youtu.be/amRPTgPhkaM?t=380)):複雜自然紋理、電影級概念藝術、攝影與人像。
- **審美疲勞**:HN 另有留言抱怨 YouTube 與遊戲開發圈被同一模型(Opus 5.5)做出的「Claude-SVG 風格」淹沒;**這是主觀看法,不是數據**。

## 4. 結合兩條路的流程([6:30 起](https://youtu.be/amRPTgPhkaM?t=380))

影片建議([6:30 起](https://youtu.be/amRPTgPhkaM?t=380)–[7:02 起](https://youtu.be/amRPTgPhkaM?t=412)):①用圖像模型生成視覺概念,解決藝術方向與複雜材質;②多模態模型理解參考圖並轉成 SVG/HTML/CSS/Blender 場景;③經瀏覽器或 3D 軟體渲染,模型檢查截圖再改具體元素;④真實質感處再用圖像模型補紋理或局部細節;⑤保留可編輯原始檔,同時輸出圖片、影片或遊戲資產。

## 5. 我的判斷

| 觀點 | 說明 |
|---|---|
| 兩者分工比二選一合理 | Simon 自己的結論也限定在「解釋圖、可編輯海報、UI、遊戲素材」;攝影級寫實不在此列 |
| 價值在「可驗證的目標」 | 有參考圖或明確規格時,代碼路線最強;沒有時,可編輯只是把平庸的結果變得好改 |
| 關鍵是回饋迴圈 | 渲染後讓模型看到結果(截圖、`look` 類工具)才能收斂,這與 Blender MCP 的設計一致 |
| 與 Blender 影片互補 | 三少科技那支講「畫面在誰的機器上算」,這支講「為什麼要用程式畫」;兩者都得出「硬東西行、軟東西弱」 |

## 應用案例

### 案例 1|活動海報多語版本
- 讓模型產出 SVG 或 HTML+CSS 海報,標題、日期、地點抽成變數;中文、英文、直式、橫式只換內容與比例,批次渲染 PNG。

### 案例 2|技術文件的解釋圖
- 用 SVG 畫流程圖與架構圖(可版控、可 diff、文字可改),比貼位圖好維護;每次改版只改節點與文字。

### 案例 3|小型遊戲的道具草稿
- 用 Blender Python 讓 Agent 生低面數模型,**先看渲染截圖再修**;主角與需要美術質感的資產仍交給人或圖像模型。

### 案例 4|判斷這次該不該用代碼
- 問三題:要不要日後改?要不要批量?要不要動?三個都是「要」就走代碼;要的是照片感或人物情緒,就先走圖像模型。

## 相關筆記

- [[blender-threejs-three-ways-glb-mcp-code-only-oceanads]]:Blender 與 Three.js 三種玩法,含三少科技補充
- [[anthropic-html-work-pages]]:用 HTML 取代 Markdown 的另一種「代碼即版面」思路
- [[claude-fable-5-2-one-prompt-games-saltline-gears-snes-why-qq]]:一句提示做網頁遊戲的成本與限制
- [[unreal-engine-mcp-claude-game-dev-reality-check]]:讓 Claude 操作 3D 引擎的實測水位
- [[nano-banana-3-layers-transparent-svg-model-card-juya]]:Nano Banana 3 的圖層拆分與可編輯 SVG,對照寫 SVG 路線

## 來源

- 影片:[https://youtu.be/amRPTgPhkaM](https://youtu.be/amRPTgPhkaM)(Why QQ,2026-12-06,官方 zh-Hans 字幕;說明欄附 Simon Willison 與 HN 連結)
- [Simon Willison:Code-driven AI illustrations are more useful than images from dedicated image models(2026-11-28)](https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations/)
- [Hacker News 討論串(item 50724017)](https://news.ycombinator.com/item?id=50724017)(經官方 API 讀前 25 則留言)
