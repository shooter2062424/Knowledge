# AI 連作畫過程都能造:GPT-6.3 Astra 的假縮時,過程影片還能不能當證據(Mia + 一手來源核實)

> **頻道:** Mia 码上 AI。**影片:** 〈[画师还怎么自证？GPT-6.3 Astra 连作画过程都能造](https://www.youtube.com/watch?v=Pk7Uq093Qy4)〉,2026-12-26,10 分 12 秒。
> **逐字稿:** 無字幕,CPU 版 Whisper 轉錄,非官方字幕;沒有看畫面。**整理日期:** 2026-12-27。
> ⚠️ 說明欄有頻道會員連結(自家收費)與舊片推薦。
> 主播自己跑的兩版影片與程式內容屬個人實測,本篇未取得檔案,無法重驗。

## 重點整理

1. 兩句話就能要到一段「手繪縮時」:先生成成品,再請模型假設它是手畫的,按順序做成影片。
2. 主播看到的做法是**先有答案再補解題步驟**:模型寫一支 950 行的程式,照成品寫死每條線的座標,再錄成影片(個人實測)。
3. 網友挑出的破綻(零失誤、不試姿勢、手一次到位、翻畫布卻不改、沒有圖層)一念給模型,第二版就逐項補上,包括「安排好的」畫錯。
4. 這個方向在研究上早就有人做,不是 6.3 Astra 才出現。
5. 結論:**能存成檔案的過程,遲早都能被生成**;要證明作者身分得靠檔案以外的東西。

```mermaid
flowchart LR
    A["生成成品圖"] --> B["反推線稿與色塊"]
    B --> C["程式逐筆重播"]
    C --> D["加入失誤、擦改、翻畫布、圖層"]
    D --> E["看起來像真人的過程影片"]
```

## 1. 為什麼畫師要交「過程」([0:48](https://www.youtube.com/watch?v=Pk7Uq093Qy4&t=38s))

影像生成模型直接給出整張圖,沒有草稿與線稿,所以被懷疑的人常拿作畫過程自清。

概念補充:擴散模型是從雜訊開始,一步步去噪成圖([Denoising Diffusion Probabilistic Models](https://arxiv.org/abs/2006.11239))。中間步驟是「越來越清楚的整張圖」,不是「先草稿、再線稿、再上色」,所以過程長得像人的影片一度有鑑別力。

![畫面:先生成成品,再補一段「怎麼畫的」錄影](assets/ai-fake-drawing-process-timelapse-gpt-6-3-astra-mia/finished-art.jpg)

*畫面:先生成成品,再補一段「怎麼畫的」錄影(0:15)。*

## 2. 第一版:兩句話、16 分鐘([1:26](https://www.youtube.com/watch?v=Pk7Uq093Qy4&t=76s))

- 提示的意思:先生成一張日系可愛角色;假設它是手畫的,按正確順序做延時影片。
- 主播的結果:16 分鐘後給一張圖加一分鐘影片。上色是把成品依顏色切塊逐塊顯示;輔助線是臉畫完才回頭補([2:15](https://www.youtube.com/watch?v=Pk7Uq093Qy4&t=125s))。
- 影片提到的 X 貼文(日、韓網友的示範,含 13 個圖層的版本)未讀。

## 3. 畫師挑出的五條破綻([3:34](https://www.youtube.com/watch?v=Pk7Uq093Qy4&t=204s))

✅ 讀了 [TechRadar 報導](https://www.techradar.com/ai-platforms-assistants/a-real-artist-would-have-erased-and-redrawn-that-hand-at-least-six-times-chatgpt-can-now-fake-the-entire-process-of-drawing-a-picture-but-artists-arent-fooled)(引用的是 Reddit 留言):

| 破綻 | 報導中的說法 | 第二版怎麼補(主播自述) |
|---|---|---|
| 從不出錯、沒擦改 | 每一筆都一次到位 | 下巴畫長、眼睛畫低,再擦掉重畫 |
| 開頭不是在找姿勢 | 真人前兩分鐘常在試構圖 | 先試三個姿勢 |
| 手太順 | 「真正的畫師那隻手至少重畫六次」 | 剛好擦六次 |
| 翻畫布沒動手改 | 翻過去什麼都沒改又翻回來 | 翻過去之後真的改 |
| 沒有圖層與遮罩 | 整段畫在同一層 | 交出 30 個命名圖層 |

![畫面:程式裡故意標成 WRONG 再改正的一筆](assets/ai-fake-drawing-process-timelapse-gpt-6-3-astra-mia/wrong-stroke.jpg)

*畫面:程式裡故意標成 WRONG 再改正的一筆(6:22)。*

## 4. 第二版:造了一個畫畫軟體([5:19](https://www.youtube.com/watch?v=Pk7Uq093Qy4&t=309s))

主播只說「照這幾條重做一版」並要求分層檔,13 分半後拿到:自繪的工具列、調色盤、圖層面板與橡皮擦游標;失誤的作法是**先有畫對的那一筆,再把它挪歪**([6:15](https://www.youtube.com/watch?v=Pk7Uq093Qy4&t=365s))。回報文字自己寫著「安排了一次斜肩方向的擦改」。交付時也寫明這是依 AI 成品重建的模擬過程,但這句話不在畫面上,轉發者不說就沒人知道([7:38](https://www.youtube.com/watch?v=Pk7Uq093Qy4&t=448s))。

**把挑出的破綻餵回去,等於替偽造者寫驗收清單。** 討論鑑別方法時,公開的檢查項目會很快失效。

![畫面:第二版自製的繪圖軟體介面](assets/ai-fake-drawing-process-timelapse-gpt-6-3-astra-mia/painting-app.jpg)

*畫面:第二版自製的繪圖軟體介面(6:53)。*

## 5. 延伸:「反推作畫過程」是現成的研究題目

影片沒提,這兩個都能直接查到:

- [PaintsUndo](https://github.com/lllyasviel/Paints-UNDO)(✅ 讀 README):輸入一張圖,輸出它的繪製序列,涵蓋草稿、勾線、上色、陰影、左右翻轉、調色曲線、圖層開關,甚至中途改構想。官方範例以外的同名網站,README 提醒多為假站。推論建議 24GB VRAM。
- [Inverse Painting](https://arxiv.org/abs/2409.20556)(✅ 讀摘要):給一張畫,重建它可能的作畫縮時;從大量真實繪畫影片學習,用擴散式渲染器逐步更新畫布。

兩者與主播看到的「寫程式重播」是不同路線:一個用模型直接生成影格,一個用程式按座標畫。所以只檢查某一種痕跡擋不住另一種。

## 6. 畫師之後怎麼自證([8:24](https://www.youtube.com/watch?v=Pk7Uq093Qy4&t=494s))

影片舉的兩件事:2025 年 11 月有畫師交了草稿與過程影片仍被群組管理員當成 AI 踢出;學生被要求交 Google 文件編輯紀錄,於是出現模擬人工打字的瀏覽器擴充。

- 前一件未找到來源,未能核實。
- 後一件:Chrome 線上應用程式商店確實有多款宣稱「擬人打字、含打錯再改正」的擴充(搜尋清單層級,未安裝、不推薦)。編輯紀錄功能本身見 [Google 說明](https://support.google.com/docs/answer/190843?hl=en)。
- 影片另提 12/13 有動畫插畫師讓模型直接在繪圖軟體裡勾線上色,那麼軟體自己錄下的過程就是「真的過程」(X 貼文未讀)。

| 證據 | 能證明什麼 | 弱點 |
|---|---|---|
| 縮時影片、分層檔 | 有一個繪製序列 | 可事後生成 |
| 檔案中繼資料、C2PA | 經過哪個工具 | 轉檔、截圖會遺失;沒有標記不代表是人畫的 |
| 當場畫、指定題目即席修改 | 這個人此刻畫得出來 | 成本高,無法追溯舊作 |
| 長期公開的創作紀錄 | 風格與進步軌跡連續 | 新人吃虧 |

主播的結論([9:17](https://www.youtube.com/watch?v=Pk7Uq093Qy4&t=547s)):能存成檔案的證據早晚都能被生成,還能信的是當面畫,或看一個帳號畫了很多年;過程影片回到它本來的用途,給喜歡看人畫畫的人看。

## 應用案例

**案例一:比賽或接案的驗收條款。** 不要只寫「附過程影片」。改成:保留分層原始檔、抽查一項現場小修改(例如換一隻手的姿勢,限時 20 分鐘)、同時要求揭露用過哪些 AI 工具。

**案例二:社群版主遇到檢舉。** 版規寫明「過程影片不是充分條件,缺過程影片也不是有罪證據」;爭議案件改看帳號歷史或請本人即席繪製,避免一句「影片也是 AI 的」就定案。

**案例三:老師查作業。** 編輯紀錄只當輔助;改用五分鐘口頭說明:為什麼這樣寫、刪過哪一段、換個條件會怎麼改。

**案例四:自己發 AI 生成的過程影片。** 把「模擬繪製,非手繪」燒進畫面角落,不要只寫在檔案備註。

## 附錄:查證紀錄

| 主張 | 影片時間 | 來源 | 結果 |
|---|---|---|---|
| 網友五類破綻與「至少六次」那句 | [3:55](https://www.youtube.com/watch?v=Pk7Uq093Qy4&t=225s) | TechRadar | ✅ |
| 6.3 Astra 於 12/11 發布 | [1:27](https://www.youtube.com/watch?v=Pk7Uq093Qy4&t=77s) | [[gpt-6-3-astra-release-native-audio-video-gary-why-qq-mia]] | ✅ 依本庫既有查證 |
| 950 行程式、16 分鐘、13 分半、30 圖層 | [2:48](https://www.youtube.com/watch?v=Pk7Uq093Qy4&t=158s) | 主播實測 | ❓ 無法重驗 |
| 悟空黑白稿被要求交影片 | [1:04](https://www.youtube.com/watch?v=Pk7Uq093Qy4&t=54s) | X | ❓ 未讀 |
| 日韓網友示範、動畫插畫師做法 | [1:45](https://www.youtube.com/watch?v=Pk7Uq093Qy4&t=95s) | X | ❓ 未讀 |
| 2025 年 11 月畫師被踢出群組 | [8:30](https://www.youtube.com/watch?v=Pk7Uq093Qy4&t=500s) | 無 | ❓ 未能核實 |
| 自動打字擴充存在 | [8:59](https://www.youtube.com/watch?v=Pk7Uq093Qy4&t=529s) | 商店搜尋清單 | 🔶 部分核實 |

**字幕還原:** 涂层 = 圖層;肖椰 = 眼(推定);斜肩 = 斜肩線;成堂正贡 = 呈堂證供;册 = 測(推定)。

## 相關筆記

- [[gpt-6-3-astra-release-native-audio-video-gary-why-qq-mia]] — 這個模型的發布與能力
- [[gpt-6-3-astra-yuanmingyuan-blender-24h-critic-subagents-khazix-sanshao]] — 同一模型用程式長時間做視覺作品
- [[code-driven-ai-illustrations-svg-blender-vs-image-models-why-qq]] — 「寫程式畫圖」與影像模型的差別
- [[ai-frame-interpolation-anime-60fps-rife-timing-mia]] — 同頻道:AI 與繪畫工序的另一個衝突
- [[claude-text-watermark-remover-repo-check-yaha]] — 用標記判斷來源的限制

## 來源

- 影片:https://www.youtube.com/watch?v=Pk7Uq093Qy4
- https://www.techradar.com/ai-platforms-assistants/a-real-artist-would-have-erased-and-redrawn-that-hand-at-least-six-times-chatgpt-can-now-fake-the-entire-process-of-drawing-a-picture-but-artists-arent-fooled
- https://arxiv.org/abs/2006.11239
- https://github.com/lllyasviel/Paints-UNDO
- https://arxiv.org/abs/2409.20556
- https://support.google.com/docs/answer/190843?hl=en
