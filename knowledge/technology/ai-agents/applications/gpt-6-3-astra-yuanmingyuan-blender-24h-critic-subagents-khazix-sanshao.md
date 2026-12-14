# GPT-6.3 Astra 24 小時用 Blender 重建圓明園:「請子 agent 當評審」挑得出醜,挑不出錯(三少科技解讀 × 卡茲克原文)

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
- **限制(最重要的一點):** 評審只問「像不像實拍」,沒問「1860 年是不是這樣」。作者自己在長文寫「喷泉当时已因失修停喷,1860 年应该是不喷水的」,成片與宣傳貼文卻是大水法重新噴湧、十二生肖噴水。提示詞裡那句「不能有任何史實錯誤」沒有對應的驗收迴圈。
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
    C --> D["多個獨立子 agent<br/>真實攝影還是渲染?為什麼?"]
    D -->|"看得出是渲染"| B
    D -->|"很難分辨"| E["交付工程與影片"]
    A -.-> F["史實要求<br/>沒有對應的驗收迴圈"]
```

三少科技的對照經驗([0:50](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=40s)、[6:36](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=386s)):他用同一模型在 Blender 做古羅馬老街,用 X-High 推理檔(非持續模式)跑 1 小時 7 分就交差,天空發暗、牆面像黏土。他的結論是模型「能發現哪裡錯了,卻看不出哪裡醜」。
⚠️ 這個對照同時改了兩個變數(提示詞有沒有評審迴圈、推理模式與時長),還換了題目,不能單憑它斷定差距全來自評審子 agent。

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

矛盾出在同一個作者的兩段話:長文寫喷泉「应该是不喷水的」,影片貼文寫「看大水法重新喷涌」。三少引評論區的解釋:子 agent 的驗收標準是像不像實拍,不是當年是否如此,而噴水的大水法視覺上更像實拍([11:20](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=670s)、[11:47](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=697s))。畫面越像照片,錯誤反而越不容易被看出來。

另有質疑指復原扎實的主要是西洋樓,室內陳設多靠想像;有游戲美術建議附「依據清單」,標出每棟建築參考哪份史料、哪些是推測([12:11](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=721s))。

對照組是學術復原:清華大學郭黛姮團隊 1999 年起研究,2017 年公布精準復原全園 60% 景區([13:16](https://www.youtube.com/watch?v=4WYPYPrvwgc&t=786s))。24 小時的 agent 產出是視覺版本,不能取代考據。

## 應用案例

**案例 1:任何「好不好」很主觀的產出,換成可判對錯的問句給獨立評審。**
不要問「這頁面好看嗎」,改問「這張截圖是產品官網還是作業範本?指出三個露餡處」。簡報、UI、文案、配圖都適用。評審用乾淨上下文,不讓它看到製作過程。

**案例 2:有幾個要求,就配幾個驗收迴圈。**
只寫在提示詞裡、沒人檢查的要求,容易在迭代中被犧牲。依本案的缺口,我建議加第二位評審(我的延伸,原作者沒有這樣做):

```text
另啟一個考據子 agent,不看美觀,只核對史實:
- 逐鏡頭列出畫面中的可驗證元素(建築、匾額、陳設、水景、植栽)
- 每項標:有文獻依據(附出處)/ 合理推測 / 與史料矛盾
- 有任何「與史料矛盾」未處理前,不得結束
- 最後輸出依據清單,隨影片交付
當「更像實拍」與「符合史實」衝突時,以史實為準,並回報衝突點。
```

最後一句很重要:兩位評審會打架(噴水比較好看,但當時可能沒噴),要先講好誰贏。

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
