# GPT-6.3 Astra 24 小時用 Blender 重建圓明園:「請子 agent 當評審」到底怎麼評(三少科技解讀 × 卡茲克原文)

**主題分類:** AI Agent 應用,長時間自主任務與驗收設計
**來源:**
1. YouTube〈卡兹克最新神作,gpt-6.3-astra + 圆明园,一期看懂〉(三少科技,2026-12-14,14 分 20 秒,**該片沒有中文字幕,逐字稿以 CPU 版 faster-whisper `large-v3-turbo` 轉錄,非官方字幕**)
2. 作者原始長文與貼文:數字生命卡茲克(`@Khazix0918`),X,2026-12-13 至 12-14(本篇已讀,含完整提示詞)
3. 三少科技同名文字版(X 長文)

**整理日期:** 2026-12-14
**立場揭露:**
- 三少科技說明欄附自家「账号星球」網站連結,屬推廣;影片內容沒有看到業配口播。
- 卡茲克是案例作者本人,token 用量、時數、硬體、播放量都是**自述**,沒有公開帳單、工程檔或對話紀錄可覆核(我讀到的貼文裡沒有附)。

---

## 重點整理

- **做了什麼:** 卡茲克用 GPT-6.3 Astra 的持續模式,讓它寫程式在 Blender 裡搭出 1860 年被毀前的圓明園,輸出 92.5 秒、2,220 幀、原生 4K 短片。作者自述跑了近 24 小時、約 30 億 token、參考 300 多份歷史資料。交付物是一整套 Blender 工程,影片只是其中一個輸出。
- **關鍵做法:** 提示詞要求啟動多個獨立子 agent,把渲染片段分給它們判斷「真實攝影還是電腦渲染」並說明理由,依回饋修改重渲,**沒通過之前不准結束任務**。把做事的和驗收的分開,驗收問題問得具體。
- **為什麼有效:** 程式寫錯會報錯,agent 能自己修;畫面醜不會報錯,沒人指出來就當作完成。評審子 agent 補上這個回饋來源。
- **評審實際怎麼評(長文配圖的工作紀錄):** 按鏡頭分派、每輪換新的審片員,給「像實拍還是像渲染」的判斷加上具體露餡點(袖口黑縫、手指懸空、鋪地橫縫消失);另有一組對照學術研究查史實。主 agent 回頭拿照片和文獻複核評審意見,誤判也留紀錄。
- **限制:** 提示詞只寫了寫實度的通過條件,史實那組審查是 agent 自己安排的,通過標準、審片員提示詞、人數和輪數都沒公開。截圖是作者挑選的片段。
- **喷泉問題未定案:** 作者長文寫 1860 年噴泉已停噴,宣傳貼文卻寫「看大水法重新喷涌」。紀錄裡出現「停喷前后相邻两帧」,可能片中本來就演了停噴轉換,我沒看成片,不能確定。
- **成本是另一回事:** 24 小時 30 億 token 等於每秒約 3.5 萬,主要是反覆讀入上下文與截圖,不是輸出。照 API 公開價估算約 1,200 到 24,000 美元(單次輸入超過 27.2 萬 token 時單價加倍),作者實際用訂閱會員,沒有公布真實花費。
- **硬體不便宜:** 為此買了 128GB 記憶體的 M5 Max 與 4TB 外接固態硬碟,加上家中 5080、雲端兩張 5090、Colab 的 Pro 6000 與 L4,組成「六卡渲染矩陣」,三個專案並行。這些花費不在 token 帳裡。
- **未證實:** 評論區的爭議與其他人的版本(更早的 12 支、40 小時 40 億 token、43 分鐘考據版)、微博熱搜第一,我沒有讀到原始貼文。

---

## 一、成品裡拍了什麼

片頭從今天的斷壁殘垣倒流回 1860 年([1:49](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=99s)),再依序走過:

| 鏡頭 | 內容 | 影片時間 |
|---|---|---|
| 大水法 | 水池中央銅鹿、兩旁十隻銅狗噴水,俗稱「獵狗逐鹿」,鹿角噴出八道水柱 | [1:53](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=103s) |
| 海晏堂 | 十二生肖獸首(銅首、石雕身、穿袍),按時辰輪流噴水,正午齊噴,俗稱水力鐘 | [2:19](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=129s) |
| 出入賢良門、正大光明殿 | 匾額文字與前後順序正確 | [2:54](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=164s) |
| 皇帝書房 | 光影接近實拍,但冊頁上的字多半不可辨認 | [3:14](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=184s) |
| 萬方安和 | 水上「卍」字形建築,三十三間,圓明園四十景之一 | [3:41](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=211s) |
| 福海、蓬島瑤台 | 片尾飛越湖面 | [3:50](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=220s) |

背景:圓明園 1707 年始建,歷經康熙到咸豐六代皇帝、一百五十多年,1860 年被英法聯軍劫掠焚毀([4:04](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=234s))。

## 二、提示詞與協作結構

卡茲克長文公開的提示詞(轉繁體,分段方便閱讀):

> 使用 Blender,以照片級真實的質量,完整重建 1860 年被毀前的圓明園。盡可能搜集相關歷史文獻、建築圖紙、地圖、繪畫和學術復原資料,尊重史實,不能有任何的史實錯誤,精確還原當時的建築、園林、水系、室內陳設及自然環境。最終目標製作一段 1 分半的 4K 電影級漫遊影片……開頭有一個現狀和往回穿越的時間回溯感。
>
> 極致追求建模、材質、光影和環境的真實感,徹底消除電子遊戲感和廉價 CG 感。研究如何讓場景更加真實,並付諸實踐,重新渲染。**啟動多個獨立的子 Agent,將影片的不同片段交給它們,讓它們判斷畫面是真實攝影還是計算機渲染,並解釋原因。根據回饋不斷修改、渲染、審查和迭代,直到子 Agent 已經很難區分這些畫面與真實攝影。在通過子 Agent 的測試之前,不要主動結束任務**,充分利用持續模式所提供的時間和計算資源。最終交付完整的 Blender 工程和渲染影片。

```mermaid
flowchart TD
    A["蒐集文獻、圖紙、繪畫"] --> B["主 agent 寫程式建模<br/>Blender"]
    B --> C["渲染片段"]
    C --> D["獨立審片員,按鏡頭分派<br/>實拍還是渲染?哪裡露餡?"]
    C --> H["另一組審片員<br/>對照學術研究與圖檔查史實"]
    H --> M["主 agent 拿照片、文獻複核意見"]
    D --> M
    M -->|"未通過"| B
    D -->|"很難分辨"| E["交付工程與影片"]
```

三少科技的對照經驗([0:50](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=40s)、[6:36](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=386s)):他用同一模型在 Blender 做古羅馬老街,用 X-High 推理檔(非持續模式)跑 1 小時 7 分就交差,天空發暗、牆面像黏土。他的結論是模型「能發現哪裡錯了,卻看不出哪裡醜」。
⚠️ 這個對照同時改了兩個變數(提示詞有沒有評審迴圈、推理模式與時長),還換了題目,不能單憑它斷定差距全來自評審子 agent。

### 2.1 評審實際怎麼評:工作紀錄裡看得到的做法

以下取自卡茲克長文的兩張 Codex 工作紀錄截圖(影片沒有講到這些)。

![審片紀錄:誤判更正、近拍露餡、對照郭黛姮研究](assets/gpt-6-3-astra-yuanmingyuan-blender-24h-critic-subagents-khazix-sanshao/review-log-shots.jpg)

![審片紀錄:多輪審片與史料複核](assets/gpt-6-3-astra-yuanmingyuan-blender-24h-critic-subagents-khazix-sanshao/review-log-rounds.jpg)

| 紀錄內容 | 學到什麼 |
|---|---|
| 「新审片员对连续四帧给出『难区分,略偏渲染』,对整幅仍偏向渲染。这一项还没通过」 | 判斷分局部與整幅、有程度;偏渲染就算沒過 |
| 「两位新审片员正在分别看后湖和海岳开襟」 | 一人看一段,換新人,不讓同一個評審越看越習慣 |
| 第一輪近拍露出袖口黑縫、手指懸空 | 遠景過關不算,要拉近看 |
| 審片員指出前景鋪地橫縫消失,主 agent 回查故宮刊載的鋪裝研究後改石板 | 評審指出症狀,主 agent 找依據決定怎麼改 |
| 審片員把石柱上成對暗斑當成貼圖重複,放大現場照片後確認是雕飾投影 | 評審會誤判,意見要複核,並保留初判與更正 |
| 另一組審片員對照郭黛姮研究,發現可能漏了蓬島瑤台一座小樓的頂樓 | 史實有另一條審查線 |
| 審片員在大水法鏡頭數出鹿、兩邊各五犬、七級跌水,八道水束重疊待近看 | 可數的東西直接數 |

除了評審,紀錄裡還看得到這些提升寫實與考據的做法:

- **先找實物再建模:** 有現存照片的獸首(鼠牛虎兔馬猴豬)按照片核形,沒有的(龍蛇羊雞狗)按銅版畫推定。
- **單件先驗收:** 每尊頭像單獨轉到正面、側面試拍,過了再裝回坐身,避免遠看像、近看失真。
- **用數字檢查幾何:** 291 棵樹取 9,312 個樹根採樣點,抓出伸進水裡的樹腳。
- **小地方補動態:** 牛、兔唇邊做 57 條水珠滑移軌跡。
- **查圖量大:** 一段紀錄顯示查看了 282 張圖,找到帶比例尺、145 處編號的三園總圖,再用樣式雷圖檔核對不同年代的改建。
- **標明推定:** 有依據的和補景分開記錄,導覽裡註明。
- **轉場:** 片頭安排兩秒同機位重疊,讓遺址與復原沿同一條攝影軌跡銜接。

⚠️ 紀錄沒有顯示:評審子 agent 的提示詞、數量、輪數、通過門檻,也沒有 Blender 的燈光、材質、相機參數。「毒舌評委」是三少科技取的綽號,沒有證據顯示作者要求評審刻薄。

## 三、持續模式、token 與錢

- **持續模式:** 官方文件中 API 端設定為 `reasoning.experimental.persistent.deadline = "24h"`,目前只有這一個值。規格細節與第三方評測(持續模式未必比 max 檔好、成本約 3 倍)見 [[gpt-6-3-astra-release-native-audio-video-gary-why-qq-mia|GPT-6.3 Astra 發布筆記]]。
- **30 億 token 怎麼可能:** 有網友以每秒 33 token 算,寫完要一千多天([8:28](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=498s))。問題在把讀和寫混在一起:agent 每一步都要重讀對話、程式與截圖,多個子 agent 同時看片審稿。
- **換算成 API 費用(估算,不是帳單):**

| 假設 | 單次輸入 27.2 萬以內 | 超過 27.2 萬 |
|---|---|---|
| 30 億全按一般輸入 | 24,000 美元(8 / 百萬) | 48,000 美元(16 / 百萬) |
| 30 億全按快取讀取 | 1,200 美元(0.40 / 百萬) | 2,400 美元(0.80 / 百萬) |

輸出單價是 40 / 百萬(超過門檻 60),實際費用取決於快取命中與輸出占比,兩者都沒公布。影片只列了左欄([9:04](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=534s));右欄是我依官方長上下文定價補上。

- **同時的另外兩個專案:** 《清明上河圖》汴京 15 億 token、《流浪地球 2》太空電梯 14 億 token(皆作者自述)。作者提到人物這類有機建模仍是短板,建築、機械的硬表面建模已經很順。

## 四、好看不等於準確

三少科技引評論區的解釋([11:20](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=670s)、[11:47](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=697s)):子 agent 的驗收標準是像不像實拍,不是當年是否如此,所以噴泉照噴。

這個解釋只對了一半。提示詞裡有通過條件的確實只有寫實度,但工作紀錄顯示史實也有在查(見 2.1),而且紀錄提到「停喷前后相邻两帧」。噴泉到底是疏漏、刻意取捨,還是片中有演出停噴,現有材料判斷不了。

另有質疑指復原扎實的主要是西洋樓,室內陳設多靠想像;有游戲美術建議附「依據清單」,標出每棟建築參考哪份史料、哪些是推測([12:11](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=721s))。

對照組是學術復原:清華大學郭黛姮團隊 1999 年起研究,2017 年公布精準復原全園 60% 景區([13:16](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=786s))。24 小時的 agent 產出是視覺版本,不能取代考據。

## 六、台北 101 延時片:任務書、自查與成本(2026-12-23 增補,Mia 码上 AI)

> 影片:[台北101怎么盖的?GPT-6.3 Astra 重盖](https://www.youtube.com/watch?v=cVf25CieHsM)(Mia 码上 AI,2026-12-17,14:01;無字幕,**CPU 版 Whisper 轉錄、非官方字幕**)。⚠️ 說明欄導向頻道自家網站 `miaainow.com`(放任務書全文)。

作者看到一條「Astra 用一段提示詞做出聖家堂 144 年工程延時片」的貼文後,用同一模型在 Blender 做台北 101,跑在一台 Mac mini 上,第一版限 10 小時,挑三處毛病後再改 4 個多小時,總計約 14 小時([2:13](https://www.youtube.com/watch?v=cVf25CieHsM&t=123s)、[12:22](https://www.youtube.com/watch?v=cVf25CieHsM&t=732s))。

### 6.1 任務書裡真正管用的三句([13:19](https://www.youtube.com/watch?v=cVf25CieHsM&t=789s))

1. 去查,帶上出處。
2. 查不到別編,標出來。
3. 有時間就回頭挑自己的毛病。

對照本筆記二、三節圓明園案的「子 agent 當評審」,這裡沒有獨立評審,靠的是自檢拼圖加上人工挑錯一輪。

### 6.2 agent 自己做的查核(皆影片展示,本次未重驗)

| 做法 | 時間 |
|---|---|
| 找到結構設計與施工監造兩本官方報告(共 560 頁);字型編碼壞掉的那本改用影像逐字辨識 | [2:22](https://www.youtube.com/watch?v=cVf25CieHsM&t=132s) |
| 用 1995 年公告糾正任務書:起點不是空地,是公有收費停車場 | [3:08](https://www.youtube.com/watch?v=cVf25CieHsM&t=178s) |
| 用 8,700 多份使用執照抓出兩棟「穿越」的周邊建築 | [4:16](https://www.youtube.com/watch?v=cVf25CieHsM&t=246s) |
| 在老照片標 12 個點反推拍攝位置,把鏡頭架到同一處比對 | [7:54](https://www.youtube.com/watch?v=cVf25CieHsM&t=464s) |
| 報告寫上樑是 2003-07-02,當天新聞寫 07-01,採新聞 | [9:42](https://www.youtube.com/watch?v=cVf25CieHsM&t=572s) |
| 交付「有些日子只能說到月」清單;工人、車流、燈光明說是演出 | [9:19](https://www.youtube.com/watch?v=cVf25CieHsM&t=549s) |
| 24 個鏡頭中 14 個有日期可查、10 個自標拿不準 | [10:19](https://www.youtube.com/watch?v=cVf25CieHsM&t=609s) |

也有偷懶:6 分鐘的跨年煙火壓成 12 秒([10:03](https://www.youtube.com/watch?v=cVf25CieHsM&t=593s))。

### 6.3 聖家堂原作:讀 repo 後的補正

我 shallow clone 讀過作者公開的 [krishnerkar/sagrada-familia](https://github.com/krishnerkar/sagrada-familia)(唯讀,讀後刪除):

| 影片說法 | 查到什麼 | 判定 |
|---|---|---|
| 成片 120 秒、17 個鏡頭、4K([11:04](https://www.youtube.com/watch?v=cVf25CieHsM&t=654s)) | README:17 段、2,880 幀、4K 24fps、Blender 4.5 LTS Cycles | ✅ |
| 有 3,000 多個檔案 | 我讀到的版本 `git ls-files` 是 2,670 個 | ⚠️ 數字對不上(clone 版本或計法可能不同) |
| 自己找了 650 條歷史檔案 | README 提到網站可瀏覽 132 筆歷史與現代參考 | ❓ 650 未能核實 |
| 雕刻面底子是實地掃描、工人動作是動作捕捉 | 2022 年 LiDAR 測量;CREDITS 列 CMU 動作捕捉庫,經重新定時與改編 | ✅ |
| Farm 資料夾是租 RTX 5090 雲端的腳本([11:35](https://www.youtube.com/watch?v=cVf25CieHsM&t=685s)) | `work/farm/pod.py` 查詢 GPU 清單並篩 5090 / 4090 | ✅ |
| 渲染時間共 61 小時、總工時 20 小時 | 本次沒有重算渲染記錄 | ❓ |
| 工人、天氣是演出,完工段落是想像 | README 與 CREDITS 明寫 | ✅ |

「一段提示詞」的實情是**長時間自主作業加上租來的渲染機**,不是一句話生成影片。

### 6.4 成本(作者自述與估算)

| 項目 | 數字 |
|---|---|
| 本案 | 每月 100 美元訂閱,吃掉週額度一半多,作者折算約 12 美元;按用量計約 350 多美元([12:27](https://www.youtube.com/watch?v=cVf25CieHsM&t=737s)) |
| 網友對聖家堂片的外包估價 | 5,000 到 200 萬美元不等,無依據可核([10:32](https://www.youtube.com/watch?v=cVf25CieHsM&t=622s)) |
| 畫質差距 | 原作 4K 光線追蹤,本案 2K 即時渲染,人物像 NPC([12:49](https://www.youtube.com/watch?v=cVf25CieHsM&t=759s)) |

持續模式是否比一般最高推理檔好,見 [[gpt-6-3-astra-release-native-audio-video-gary-why-qq-mia|發布筆記]]的第三方評測。

## 應用案例

**案例 1:任何「好不好」很主觀的產出,換成可判對錯的問句給獨立評審。**
不要問「這頁面好看嗎」,改問「這張截圖是產品官網還是作業範本?指出三個露餡處」。簡報、UI、文案、配圖都適用。評審用乾淨上下文,不讓它看到製作過程。

**案例 2:審片員提示詞範本(依本案紀錄歸納,我寫的,不是作者原文)。**

```text
你是獨立審片員,沒看過製作過程。附件是某個鏡頭的連續幀與局部放大。
1. 整幅判斷:實拍 / 難區分 / 渲染。
2. 局部判斷:逐一看邊緣接縫、接地與懸空、重複貼圖、手與臉、水與植物。
3. 每個露餡點寫:幀號、位置、看到什麼、為什麼像渲染。沒有具體位置的意見不要寫。
4. 不要給修改方案,不要鼓勵,不確定就寫不確定。
```

史實另開一位,只核對文獻,每項標「有依據(附出處)/ 推定 / 矛盾」。兩位意見衝突時(噴水比較好看,但當時可能沒噴),事先講好誰贏。

**案例 3:開長時間任務前先估 token。**
每一輪的讀入量乘上輪數乘上 agent 數,才是主要成本。圖片多、子 agent 多的任務,先用短時限跑一輪量單輪用量,再決定要不要給 24 小時。

**案例 4:做歷史或科普視覺化時,把推測標在畫面上。**
片中提到另一位網友只跑 43 分鐘復原海晏堂水法,畫質差很多,但把銅版畫並排、標出哪些有依據([12:36](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=746s),未能核實原貼文)。給別人當知識看的內容,這種標示比畫質重要。

## 附錄:查證紀錄

| 主張 | 影片時間 | 一手或依據來源 | 結果 |
|---|---|---|---|
| 24 小時、30 億 token、300 多份資料、92 秒 | [0:32](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=22s) | 卡茲克影片貼文 | ✅作者確有此說;數字本身自述 |
| 全靠 Astra 寫程式在 Blender 搭建,沒用 AI 影片模型 | [0:22](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=12s) | 貼文與長文 | ✅作者自述 |
| 發片不到一天 72 萬播放 | [0:40](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=30s) | 我查時該貼文約 129 萬觀看 | ✅量級合理 |
| 微博熱搜第一 | [0:43](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=33s) | 原圓明園熱搜紀錄讀不到 | ❓未能核實 |
| 提示詞要求子 agent 判斷實拍或渲染、沒通過不結束 | [6:12](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=362s) | 卡茲克長文提示詞全文 | ✅已核實 |
| 硬體:M5 Max 128GB、4TB、5080、兩張 5090、Pro 6000、L4 | [4:29](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=259s) | 長文 | ✅作者自述 |
| 不用渲染農場是因為渲染節點太碎 | [4:51](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=281s) | 卡茲克 12-13 貼文 | ✅已核實 |
| 另兩個專案 15 億、14 億 token | [5:12](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=302s) | 卡茲克兩則影片貼文 | ✅作者自述 |
| 持續模式期限只有 24 小時 | [5:33](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=323s) | OpenAI Persistent reasoning 文件(見發布筆記) | ✅已核實 |
| Codex 推理檔位旁有無限符號開關 | [5:24](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=314s) | 官方文件沒讀到 | ❓未能核實 |
| 單價 8 / 0.40 / 40 美元 | [9:05](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=535s) | 模型頁(見發布筆記) | ⚠️需補充:超過 27.2 萬輸入加價 |
| 會員 500 美元、當天案例只用 15% 額度 | [9:31](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=561s) | 作者首篇文章沒讀到 | ❓未能核實 |
| 大水法:銅鹿、十隻銅狗、八道水柱 | [1:59](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=109s) | 澎湃新聞古代藝術專文;MIT Visualizing Cultures(鹿 1、犬 10) | ✅已核實 |
| 十二生肖按時辰噴水、正午齊噴 | [2:29](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=139s) | 澎湃新聞專文 | ✅已核實 |
| 獸首回歸七尊,龍首真偽有爭議,蛇羊雞狗下落不明 | [2:41](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=151s) | 中新網 2022 回顧(搜尋摘要,未讀全文) | ❓未能核實 |
| 二宮門「出入賢良」、正殿「正大光明」 | [2:54](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=164s) | 維基百科〈圓明園〉 | ✅已核實(二手) |
| 萬方安和卍字房三十三間 | [3:47](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=217s) | 維基百科〈圓明園〉 | ✅已核實(二手) |
| 水面占全園四成 | [4:01](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=231s) | 維基寫「一半以上」,旅遊網站寫四成 | ⚠️來源不一,不要引用單一數字 |
| 福海水面 31 萬平方公尺 | [3:56](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=226s) | 沒讀到官網數據 | ❓未能核實 |
| 1707 始建、六代皇帝、150 多年、1860 焚毀 | [4:04](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=234s) | 澎湃新聞專文 | ✅已核實 |
| 評審分鏡頭、換新人、另有史實審查 | 影片未提 | 卡茲克長文配圖(Codex 工作紀錄) | ✅截圖可見;完整紀錄❓ |
| 子 agent 只查像不像實拍、不查史實 | [11:47](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=697s) | 同上 | ⚠️需修正(紀錄有史實審查) |
| 1860 年噴泉已停噴 | [11:25](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=675s) | 長文有此句;史實面只找到科普文與部落格(多指乾隆後期起衰敗) | ✅作者確有此說;史實時間❓ |
| 清華團隊 1999 起、2017 年精準復原 60% | [13:16](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=786s) | 清華大學新聞網轉載中青報 | ✅已核實 |
| 更早至少 12 支、40 小時 40 億版本、43 分鐘考據版、評論區意見 | [9:48](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=578s) | 原貼文與留言未讀 | ❓未能核實 |

**字幕還原(Whisper 誤聽,依三少文字版與卡茲克原文校正):**

| 轉錄 | 正確 |
|---|---|
| Brander | Blender |
| 大水坊 | 大水法 |
| 海燕堂、瘦手、瘦頭 | 海晏堂、獸首、獸頭 |
| Collapse | Colab |
| 承偏 | 成片 |
| 出入閑涼 | 出入賢良 |
| 黃段靠墊、青花池、側頁 | 黃緞靠墊、青花瓷、冊頁 |
| 萬治房、彭島搖台 | 卍字房、蓬島瑤台 |
| Extra(查資料者) | Astra |
| 卡之客、卡執克、卡茨克 | 卡茲克 |
| Happy One | HappyWan(推定) |

## 相關筆記

- [[gpt-6-3-astra-blender-cinematic-visualization-skill-laizhende-20261217]](建築渲染 Skill 的流程與偷懶踩雷)
- [[gpt-6-3-astra-release-native-audio-video-gary-why-qq-mia]]:Astra 規格、定價、持續模式限制
- [[blender-threejs-three-ways-glb-mcp-code-only-oceanads]]:讓 agent 做 3D 的三條路線
- [[agent-swarm-four-layers-loop-swarm-memory-hillclimbing-gdymind]]:驗證器品質決定系統能不能越跑越好
- [[opus-5-5-video-agent-tool-selection-self-check]]:影片 agent 的工具選擇與自我檢查
- [[blender-previz-mcp-ai-video]]:用 Blender 做 AI 影片的預演

## 來源

- [三少科技:卡兹克最新神作,gpt-6.3-astra + 圆明园,一期看懂(YouTube)](https://www.youtube.com/watch?v=4WYPYPrvwgc)
- [三少科技文字版(X)](https://x.com/sanshaokeji/status/2132436711645089859)
- [卡茲克:圓明園影片貼文(X)](https://x.com/Khazix0918/status/2132275712455540912)
- [卡茲克:製作長文與提示詞(X)](https://x.com/Khazix0918/status/2132291944424558742)
- [卡茲克:渲染農場回覆(X)](https://x.com/Khazix0918/status/2132033090902229031)
- [卡茲克:《清明上河圖》貼文(X)](https://x.com/Khazix0918/status/2132283582483996773)
- [卡茲克:太空電梯貼文(X)](https://x.com/Khazix0918/status/2132261867829821913)
- [澎湃新聞:從海晏堂的十二獸首到大水法的殘跡,它們並非圓明園的全部](https://www.thepaper.cn/newsDetail_forward_1750908)
- [清華大學:清華教授精準數字化復原 60% 圓明園景區](https://www.tsinghua.edu.cn/info/1182/45880.htm)
- [MIT Visualizing Cultures:Garden of Perfect Brightness II](https://visualizingcultures.mit.edu/garden_perfect_brightness_02/ymy2_essay_02.pdf)
- [維基百科:圓明園](https://zh.wikipedia.org/wiki/圆明园)
- 影片沒有中文字幕,逐字稿以 CPU 版 faster-whisper `large-v3-turbo` 轉錄,非官方字幕。X 內容經 `api.fxtwitter.com` 鏡像讀取,只讀到貼文與長文本身,沒有讀到留言串。
- 第六節影片:[台北101怎么盖的?(Mia 码上 AI,2026-12-17,Whisper 轉錄)](https://www.youtube.com/watch?v=cVf25CieHsM);[krishnerkar/sagrada-familia](https://github.com/krishnerkar/sagrada-familia)
