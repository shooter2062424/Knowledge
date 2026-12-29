# 不會寫遊戲也能做武俠像素遊戲?用 AI 做《霜燈渡》的流程、踩雷點與查證(Agent 煉金術士)

> **來源影片:** [不會寫遊戲，怎麼用 AI 做出一款武俠像素遊戲？](https://www.youtube.com/watch?v=HAKApqkfoBQ) — 頻道 Agent 煉金術士(Alchemist),2026-12-28 上傳,11:10,官方 zh 字幕,含時間([m:ss] 標籤取自字幕檔)。
>
> ⚠️ **性質與立場:** 影片是創作者的**個人示範**(遊戲《霜燈渡》自述「只是示範,不會上架」),不是可玩的正式產品。說明欄有電子書推廣與折扣碼(1/5 截止),屬廣告,本筆記**未核實**其內容與價格。

## 重點整理

- **做法是「分工 + 截圖對照」而不是「一次寫完」**:影片把工作拆成程式(Claude)、人物與貼圖(Codex)、音樂(Lyria 4)、引擎(Godot)四條線,全部放進 Godot 執行。
- **2D 立繪 + 3D 場景是核心取捨**:角色用平面圖(永遠面向鏡頭),但會被鏡頭繞到的攤位、房子必須是 3D,否則「攤位變成紙板」。樹也要用多片葉片做立體感,而非一顆 3D 球。
- **角色要畫多個方向**:八方向只畫五張,左側三張靠翻轉右側圖得到。翻面會讓披風換肩、頭帶消失,作者的解法是改成左右對稱服裝(背上斗笠),並在提示詞裡明寫「每一格都要有頭帶」、腳要踩在同一條線上。
- **光與霧要一項一項開**:先關光看平面狀態,再依序開陽光影子、霧、前後景模糊、顏色;霧太濃會像「鏡頭忘了擦」,燈籠排成直線會變成發光柱子。
- **AI 說「做完了」不等於畫面對**:程式全部通過,畫面仍有白框、數字 101 顯示成 701。作者的驗收法是讓 AI 自己截圖,與參考畫面左右並排,每輪只改差異最大的三處,共四輪。
- **時間線**:AI 連續工作一個多小時,第 26 分鐘第一次跑起來(畫面醜、整片發黃),之後約 40 分鐘做比對與修改(自述,未能外部核實)。

## 影片架構

| 時間標籤 | 段落 | 重點 |
|---|---|---|
| [0:00](https://www.youtube.com/watch?v=HAKApqkfoBQ&t=0) | 開場 | 示範遊戲《霜燈渡》:小鎮與一場戰鬥,風格參考《逸劍風雲決》 |
| [0:15](https://www.youtube.com/watch?v=HAKApqkfoBQ&t=5) | 問題提出 | 大俠「薄得像一張紙」,但客棧是立體的 |
| [0:53](https://www.youtube.com/watch?v=HAKApqkfoBQ&t=43) | 工具分工 | Claude 寫程式與蓋房子、Codex 畫人物與貼圖、Lyria 4 作曲、Godot 執行 |
| [1:14](https://www.youtube.com/watch?v=HAKApqkfoBQ&t=64) | 平面角色 | 立牌式角色;參照 HD-2D 做法(Square Enix,《歧路旅人》) |
| [1:43](https://www.youtube.com/watch?v=HAKApqkfoBQ&t=93) | 八方向 | 只畫五方向,左側靠翻面;披風與頭帶出錯與修正 |
| [2:28](https://www.youtube.com/watch?v=HAKApqkfoBQ&t=138) | 頭帶與腳 | 提示詞要囉嗦、四格腳要對齊,否則會上下跳 |
| [3:02](https://www.youtube.com/watch?v=HAKApqkfoBQ&t=172) | 攤位紙板 | 平面攤位在鏡頭旋轉時變成紙板;判斷準則「鏡頭會繞過去的做 3D」 |
| [4:00](https://www.youtube.com/watch?v=HAKApqkfoBQ&t=230) | 樹與室內 | 樹用多片葉片;人進門時前牆淡掉 |
| [4:27](https://www.youtube.com/watch?v=HAKApqkfoBQ&t=257) | 光與霧 | 陽光影子、霧、前後模糊、顏色依序打開;霧與燈籠的過量問題 |
| [5:44](https://www.youtube.com/watch?v=HAKApqkfoBQ&t=334) | 戰鬥規則 | 黃條決定行動順序;藍色可走、紅色招式範圍、黃色選中方向;側擊與背擊傷害不同 |
| [6:07](https://www.youtube.com/watch?v=HAKApqkfoBQ&t=357) | 運鏡 | 同一招加入推近、繞人轉、命中停頓,要在提示詞寫清楚鏡頭 |
| [6:38](https://www.youtube.com/watch?v=HAKApqkfoBQ&t=388) | 音效 | 閉上眼聽腳步聲;地面換了腳步聲跟著換,腳步與招式聲由程式合成 |
| [7:06](https://www.youtube.com/watch?v=HAKApqkfoBQ&t=416) | 音樂 | 用文字向 Lyria 4 描述小鎮(古箏、笛子)與戰鬥(大鼓、琵琶)配樂,兩首都一次成功 |
| [7:17](https://www.youtube.com/watch?v=HAKApqkfoBQ&t=427) | 對照參考 | 與《逸劍風雲決》官方截圖並排:顏色與鏡頭相近,差在地面雜物、燈籠與水面、每個戰鬥姿勢只有一格 |
| [8:09](https://www.youtube.com/watch?v=HAKApqkfoBQ&t=479) | 驗收 | 「做完了」但畫面壞;AI 自截圖、與參考並排、每輪改三處、共四輪 |
| [9:01](https://www.youtube.com/watch?v=HAKApqkfoBQ&t=531) | 給觀眾的任務 | 換地點、主角、對手;交給 AI 的三件事:找參考截圖、列清單、每輪並排挑三處 |

## 重點深入

### 1. 工具組合與它們各自做什麼

```mermaid
flowchart LR
  A["Claude 寫程式與蓋房子"] --> D["Godot 組裝執行"]
  B["Codex 畫人物與貼圖"] --> D
  C["Lyria 4 生成配樂"] --> D
  D --> E["AI 自截圖"]
  E --> F["與參考畫面並排"]
  F --> G["每輪改差異最大的三處"]
  G --> E
```

影片沒有給出完整提示詞或專案結構,只說明分工。依照查證結果,Claude 指的應是 Claude Code(終端機內的程式代理),Codex 是 OpenAI 的程式代理,Lyria 4 是 Google DeepMind 的音樂模型,Godot 是 MIT 授權的開源引擎。**Codex 負責畫像素人物與貼圖**這一點,官方頁面只描述它是程式代理,沒有證據說明它適合或被用來生成像素美術,因此列為未能核實。

### 2. 2D 角色與 3D 場景的取捨(影片最有價值的一段)

影片的判斷準則很簡單:**鏡頭會繞過去看的東西做成 3D,永遠正對鏡頭的東西用一張平面圖就夠**。作者踩過的坑是「小鎮放了六十多件平面道具,換角度全部露餡」。解法是攤位與房子改為 3D 幾何,外面再貼像素圖;樹則用多片錯開的葉片,而不是一顆球。

這個取捨其實就是 HD-2D 風格的縮小版:角色是 2D 像素,環境是 3D。HD-2D 的描述見下方延伸段落。

### 3. 八方向與一致性

- 八方向只畫五張,左側三張由右側翻面而來。
- 翻面會讓不對稱的細節(披風、頭帶)錯位。作者的修法是把服裝改成左右對稱,而非硬調提示詞。
- 走路圖四格的腳要踩在同一條線上,否則連播時角色會上下跳。

### 4. 驗收迴圈:AI 說完成不等於完成

影片最實用的一招是「把畫面截圖與參考畫面左右並排,每輪只改三處」。這讓 AI 的修改範圍縮小,也讓人容易判斷哪裡真的改好了。程式測試只能抓到報錯,抓不到白框、數字錯位與版面疊字,這些必須由眼睛(或 AI 看截圖)來檢查。

### 5. 誠實標註:這是示範,不是正式產品

作者說明「只是示範,不會上架」,並且把《逸劍風雲決》當成標竿。影片的「第一版很醜、四十分鐘修正」等時間數字,來自作者自己的錄製過程,無法外部核實。

## 應用案例

**情境:你想用同樣流程做「校園小遊戲」而不是武俠。**

1. **挑參考**:找 10 到 15 張你喜歡的遊戲截圖,交給程式代理,讓它整理風格與鏡頭。
2. **列清單**:照影片的「做多大」清單寫:一個場景、一個可進入的建築、一個同伴、一場戰鬥、兩種結局。只換地點、主角、對手。
3. **判斷 2D 或 3D**:列出場景中所有物件,問自己「鏡頭會不會繞過去看它」。會的做成 3D 幾何加像素貼圖;不會的用單張平面圖。
4. **角色方向**:先畫五個方向,檢查翻面後的細節(披風、配件)是否對稱;不對稱的細節改成對稱設計。
5. **驗收**:每輪截圖與參考畫面並排,只挑差異最大的三處要求修改,重複三到四輪。

**對照案例:** 影片裡同一顆「灰灰的白天」與「發光柱子狀的燈籠」,正是靠這種並排截圖才發現的,單看程式報告不會有這兩個問題。

## 延伸:影片提到但沒細講的概念

| 概念 | 一手來源(連結) | 查證判定 |
|---|---|---|
| **HD-2D**(2D 角色 + 3D 環境,Square Enix 的風格名稱) | 維基百科 [HD-2D](https://en.wikipedia.org/wiki/HD-2D)(二手)。Square Enix 官方頁與 Unreal Engine 2019 專題文章皆回 403,未能取得。 | 「2D 像素角色 + 3D 環境」**已核實**(維基描述,二手);「《歧路旅人》開發時 Square Enix 要求人物 2D、環境 3D」**未能核實**(一手 403) |
| **Godot 引擎與授權** | 官方首頁 [godotengine.org](https://godotengine.org/) 與 [授權頁](https://godotengine.org/license/) | **已核實**:「免費、開源」、MIT 授權(可商用)。首頁最新穩定版顯示 4.8(另有 4.9 dev 快照,不是穩定版)。 |
| **Lyria 4**(影片用於配樂) | Google 官方部落格 [Lyria 4 介紹](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/lyria-4/) | **已核實**:Google DeepMind 模型;48kHz;長度約 45 秒到 5 分鐘;可用文字與參考音訊生成,並能分段編輯。影片用文字下指令的做法與此相符。 |
| **Claude Code**(影片中的「Claude」寫程式) | 官方產品頁 [claude.com/product/claude-code](https://claude.com/product/claude-code) | **已核實**:「在終端機中執行」的程式代理。影片未寫產品全名,將「Claude」對應為 Claude Code 屬於推定。 |
| **Codex**(影片中用來畫人物與貼圖) | 官方頁 [openai.com/codex](https://openai.com/codex/) | **已核實** Codex 是跨 ChatGPT、編輯器與終端機的程式代理;**「Codex 畫像素人物與貼圖」未能核實**。 |

延伸閱讀(影片說明欄列出、未讀取,不計入查證):睿奇Re7〈用 AI 做像素遊戲〉、Unreal Engine 的《歧路旅人》訪談、Cayden 的像素角色流程、Return7-T/whisperwood-travelers 的鏡頭寫法參考。

## 附錄:查證紀錄

| claim | 判定 | 依據 |
|---|---|---|
| 程式由 Claude 寫、人物貼圖由 Codex 畫、音樂由 Lyria 4 生成、引擎為 Godot | 已核實(工具存在)/ 未能核實(Codex 畫像素貼圖) | 見延伸表;Codex 用途無一手證據 |
| 「Claude」即 Claude Code | 推定 | 官方產品頁描述與影片用語吻合,影片未寫全名 |
| Godot 是免費遊戲引擎 | 已核實 | godotengine.org 首頁「free, open-source game engine」;[授權頁](https://godotengine.org/license/) MIT |
| Lyria 4 生成音樂、48kHz、最長五分鐘 | 已核實 | [Google 官方部落格](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/lyria-4/) |
| 《逸劍風雲決》由 The Swordman Studio 開發、Spiral Up Games 發行 | 已核實 | [Steam 商店頁](https://store.steampowered.com/app/1876890/Wandering_Sword/)(開發 The Swordman Studio、發行 Spiral Up Games、2023-09-14) |
| 《逸劍風雲決》團隊從 3 人增到 13 人、開發四年 | 已核實 | [開發者訪談(steamdeckhq)](https://steamdeckhq.com/news/wandering-sword-interview/):「just the 3 of us」、「13 passionate members」、「It took us 4 years」 |
| HD-2D 是 2D 角色搭配 3D 環境 | 已核實(二手) | [維基百科 HD-2D](https://en.wikipedia.org/wiki/HD-2D);一手來源 403 未能取得 |
| 《歧路旅人》開發時 Square Enix 要求人物 2D、環境 3D | 未能核實 | Unreal Engine 2019 專題回 403,未能取得原文 |
| 攤位、房子要做 3D,否則鏡頭旋轉會露餡 | 作者經驗(影片自述) | 影片自述;無外部可核實的一手來源,屬創作經驗談 |
| 睿奇Re7 的「60 多件平面道具」與 Min Kim《Slotbound》事件 | 未能核實 | 引用的影片與來源未讀取 |
| 第 26 分鐘第一次跑起來、後續約 40 分鐘修正 | 未能核實 | 作者自述的開發時間,無外部紀錄 |
| 電子書價格、折扣與截止日 | 未能核實(廣告資訊) | 說明欄推廣內容,未查證販售頁 |
| 逸劍風雲決「官方截圖」與影片畫面的比較 | 作者判斷 | 影片的主觀比較,未做圖像層面的客觀比對 |

**視覺核對:** 已擷取 4 張畫面(見下)。畫面中可見的招式名稱「回雪千重」(0:20 附近)、格子戰鬥的顏色規則(5:55 附近)、小鎮攤位場景(3:20 附近)與並排比較頁(7:22)都與字幕敘述一致。傷害數字(101/701)、白框等 8:09 的細節未在擷取畫面中出現,本筆記沒有引用其外觀描述以外的內容。

## 畫面截圖

![0:20 附近的戰鬥畫面:像素立繪、戰場 HUD 與招式名稱「回雪千重」](assets/no-coding-wuxia-pixel-game-with-ai-alchemist-20261228/01-battle-hud-0-20.jpg)

*0:20 附近,《霜燈渡》戰鬥畫面:角色為平面像素立繪,場景有 HUD 與招式名稱。對應影片開場的示範與 0:15 的「薄得像一張紙」段落。*

![3:20 附近的小鎮畫面:攤位與樹為立體結構加像素貼圖](assets/no-coding-wuxia-pixel-game-with-ai-alchemist-20261228/02-town-stall-3-20.jpg)

*3:20 附近,小鎮的攤位、樹與燈籠。字幕正在說明「攤位越來越窄,最後變成一塊立起來的紙板」,也就是 3D 攤位的必要性。*

![5:55 附近的戰鬥格子:藍色可走、紅色招式範圍、黃色選中方向](assets/no-coding-wuxia-pixel-game-with-ai-alchemist-20261228/03-combat-grid-5-55.jpg)

*5:55 附近,格子戰鬥的顏色規則(字幕 5:52:藍色是能走的格子,紅色是招式範圍,黃色是選中的方向)。*

![7:22 並排比較:示範《霜燈渡》與《逸劍風雲決》官方截圖](assets/no-coding-wuxia-pixel-game-with-ai-alchemist-20261228/04-comparison-7-22.jpg)

*7:22,作者把示範畫面與《逸劍風雲決》官方截圖並排。影片的比較結論是:色調與鏡頭接近,差在地面雜物、燈籠與水面細節、以及每個戰鬥姿勢只有一格的動作表現。*

## 相關筆記

- [[unreal-engine-mcp-claude-game-dev-reality-check]] — 不寫引擎也用 Claude 做遊戲的實際成本與接法
- [[sprite-stacking-pseudo-3d-pixel-art-why-qq]] — 用 2D 像素切片轉出 3D 感的另一條路線
- [[pixelfx-code-pixel-effects-agent-render-feedback-loop]] — 讓 Agent 看自己輸出的視覺回饋迴圈
- [[all-code-is-slop-lauren-tan-deterministic-checks-agent-alchemist]] — 把每次糾正變成確定性檢查,與「AI 說完成」的問題相呼應
- [[vercel-vgpu-agent-shader-verification-golden-image]] — 以 Golden Image 讓 Agent 的視覺產出可被機器驗收
- [[code-driven-ai-illustrations-svg-blender-vs-image-models-why-qq]] — 直接出圖與用程式畫圖的差別

## 來源

- 影片:[不會寫遊戲，怎麼用 AI 做出一款武俠像素遊戲？](https://www.youtube.com/watch?v=HAKApqkfoBQ)(說明欄與官方 zh 字幕)
- [Godot Engine 首頁](https://godotengine.org/)
- [Godot 授權頁](https://godotengine.org/license/)
- [Claude Code 官方頁](https://claude.com/product/claude-code)
- [OpenAI Codex 官方頁](https://openai.com/codex/)
- [Google 官方部落格:Lyria 4](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/lyria-4/)
- [《逸劍風雲決》Steam 商店頁](https://store.steampowered.com/app/1876890/Wandering_Sword/)
- [《逸劍風雲決》開發者訪談(steamdeckhq)](https://steamdeckhq.com/news/wandering-sword-interview/)
- [維基百科:HD-2D](https://en.wikipedia.org/wiki/HD-2D)(二手)
- 未能取得:Square Enix 官方與 Unreal Engine 2019 專題(HTTP 403)
