# NVIDIA Kyber Galaxy:把 72 顆 GPU 的機櫃送上太空,重量、輻射、散熱三題各解到哪(Agent 煉金術士)

> 影片:[輝達副總裁親自解釋:太空很冷,GPU 為什麼還會熱死?](https://youtu.be/5oRyRPP49EE)|頻道:Agent 煉金術士|2026-12-07|11:56(官方繁中字幕,帶時間;說明欄附 NVIDIA 新聞稿)
>
> ⚠️ 核實:我讀了 **NVIDIA 官方新聞稿(2026-12-01)**、**SpacePolicyOnline 對 FCC 核准的報導**與搜尋到的 Kyber 機櫃背景報導。**GTC 台上 Ian Buck 的口述內容(4,000 磅、5,200 條線、九百倍 H100、Planet 野火數字等)我沒有看到講稿或錄影,新聞稿裡也沒有**,下表標「未能核實」。⚠️ 非投資建議;與 NVIDIA、SpaceX 無利益關係,無業配。

## 一句話

> NVIDIA 與 SpaceX 把 Vera Rubin NVL72 改成能上軌道的 **Kyber Galaxy**:**重量**靠拿掉銅線纜匣換成電路板、**輻射**靠耐輻射零件加硬體看門狗、**散熱**靠液冷迴路接到太空散熱板;前兩題有具體設計,**第三題(散熱板到底夠不夠)要等 2027 年實機上去才知道**([11:19 起](https://youtu.be/5oRyRPP49EE?t=669)–[11:29 起](https://youtu.be/5oRyRPP49EE?t=679))。

```mermaid
flowchart TD
    A["Kyber Galaxy<br/>72 顆 Rubin GPU 加 36 顆 Vera CPU"] --> B["第一題 重量"]
    A --> C["第二題 輻射"]
    A --> D["第三題 散熱"]
    B --> B1["拿掉銅線纜匣<br/>改印在中背板上"]
    C --> C1["耐輻射零件<br/>硬體看門狗 軟體容錯"]
    D --> D1["冷板與液冷迴路<br/>熱交給散熱板 以紅外線放進太空"]
    D1 --> D2["面積約數座網球場<br/>是否足夠 待實機驗證"]
```

## 0. 核實總表

| 影片說法 | 判定 | 依據 |
|---|---|---|
| 12 月 1 日 NVIDIA 在華盛頓 GTC 發表 Kyber Galaxy;一櫃 72 顆 Rubin GPU 加 36 顆 Vera CPU | ✅ | 新聞稿(GTC Washington, D.C.,2026-12-01):「connects 72 NVIDIA Rubin GPUs and 36 NVIDIA Vera CPUs」;發言人 Ian Buck 為 hyperscale 與 HPC 副總裁 |
| 與 SpaceX 共同設計,用於 SpaceX 的 Starmind 衛星 | ✅(衛星型號 AI1 ⚠️) | 新聞稿:與 SpaceX 共同設計、將整合進 100% 太陽能、部署於低軌道的 SpaceX 衛星;**「AI1」這個衛星型號新聞稿沒出現,我沒核到** |
| 重量與體積縮到地面機櫃的三分之一(設計目標,實際重量未公布) | ⚠️ 部分 | 新聞稿:「same compute density … in **one-third the size**」,只說**尺寸**;**重量**三分之一我沒找到出處。影片自己也說這是目標、實重未公布([3:04 起](https://youtu.be/5oRyRPP49EE?t=174)–[3:11 起](https://youtu.be/5oRyRPP49EE?t=181)) |
| 地面機櫃 4,000 磅、八英尺高、背後四個線纜匣共 5,200 條線 | ❓ 未能核實 | 新聞稿無此數字。我另外搜到的背景報導只說 Kyber 用 PCB 中背板取代線纜匣、稱可省去「約兩英里銅線」;**5,200 條與 4,000 磅沒對到** |
| 全部換成中背板、插 18 片運算板與 9 片交換板 | ⚠️ 方向屬實 | 新聞稿稱「cableless design」;背景報導確認 Kyber 以 PCB 中背板取代線纜匣。**18 加 9 的板數我沒核到** |
| 耐輻射、單粒子翻轉恢復、低釋氣材料 | ✅ | 新聞稿:「radiation tolerance, single-event upset recovery and low outgas materials」 |
| 硬體看門狗偵測電壓跳高就復原;焊料重選防金屬鬚 | ❓ 未能核實 | 新聞稿只列上述三項;看門狗與焊料細節為台上口述 |
| 液冷迴路加可展開散熱板,熱以紅外線放進真空 | ✅ | 新聞稿:「Liquid-cooling loops and deployable radiators release heat into the vacuum of space」 |
| 一座散熱板接近網球場大小、太陽能板約三座、合計近四座(以 200 kW 地面機櫃估算) | ⚠️ **影片自己的估算** | 影片說明用了「地面機櫃約 200 kW」與 SpaceX 官網「每平方公尺約 250 瓦」自行換算([5:55 起](https://youtu.be/5oRyRPP49EE?t=345)–[6:31 起](https://youtu.be/5oRyRPP49EE?t=381));**Kyber Galaxy 本身功耗 NVIDIA 沒公布**。我未讀到 SpaceX 官網該頁(抓取回空頁) |
| 散熱用電約剩十分之一(SpaceX 官網) | ❓ 未能核實 | 同上 |
| 衛星翼展 75 公尺、運算電力平均 175 kW、最高 250 kW | ❓ 未能核實 | 同上,SpaceX 官網未讀到 |
| 推論效能最高為一顆 H100 的九百倍;Vast 首顆衛星預計 2027 年底發射;Kyber 預計 2027 年發射 | ❓ 未能核實 | 新聞稿未見;台上口述 |
| 過去 Jetson 上過太空站、去年 H100 在軌道做過訓練與推論 | ❓ 未能核實 | 本次未查 |
| 11 月 25 日 FCC 核准 Starmind;一百萬是上限;里程碑為 2033 年一顆、2035 年 10%、2038 年 50%、2040 年全部 | ✅ | SpacePolicyOnline:「one satellite by November 25, 2033; the first 10 percent … by November 25, 2035; 50 percent by … 2038; and the remainder by … 2040」;共六個軌道殼層 |
| FCC 管電波,核准的只是「備援無線電」 | ⚠️ 未能核實說法 | 我讀到的 FCC 公告摘要(受理公告 DA-26-113)提到衛星以光學星間鏈路為主、含 TT&C(遙測遙控),並請求特定頻段;**「僅備援無線電」這個描述我沒在文件裡對到**,不要照字面引用 |
| 三個單位要求駁回:Amazon 衛星部門、Viasat、美國天文學會(擔心紅外線) | ⚠️ 部分 | **美國天文學會**:✅ 報導指其對決定表示失望,並強調要保護「光學與紅外線天文」;**Amazon 與 Viasat 的駁回請求我沒核到** |
| FCC 回應「這與電波無關」「政府不替企業判斷生意做不做得成」(文件第 18 段) | ❓ 未能核實 | 我沒讀到核准書本文;報導確認 FCC **未判斷軌道資料中心在技術或經濟上是否可行**(與影片說法方向一致) |
| 森林火災三十分鐘內發現有 98% 機會撲滅,一小時降到 10% | ❓ 未能核實 | 影片引用 Buck 口述的數字,**這種數字常來自特定情境,先不要當通則** |
| AI token 用量今年成長超過三十五倍 | ❓ 未能核實 | 新聞稿只說 agents 用更多 token,沒有倍數 |

## 1. 三題怎麼解([0:20 起](https://youtu.be/5oRyRPP49EE?t=10))

### 重量([1:59 起](https://youtu.be/5oRyRPP49EE?t=109)–[3:14 起](https://youtu.be/5oRyRPP49EE?t=184))
- 影片:地面 Vera Rubin 機櫃約 1.8 公噸,線纜匣最重;Kyber Galaxy 把四個線纜匣換成一片**中背板**,GPU 連線改印在電路板上,運算板也重新排佈與電源分配([2:23 起](https://youtu.be/5oRyRPP49EE?t=133)–[3:00 起](https://youtu.be/5oRyRPP49EE?t=170))。
- 新聞稿佐證「cableless」與「三分之一尺寸」,**具體重量與零件數(130 萬個零件,[1:00 起](https://youtu.be/5oRyRPP49EE?t=50))是台上口述**。

### 輻射([3:21 起](https://youtu.be/5oRyRPP49EE?t=191)–[4:42 起](https://youtu.be/5oRyRPP49EE?t=272))
- 影片的比喻:高能粒子把帳本上的 0 改成 1,即**單粒子翻轉**;還可能讓電壓跳高、系統卡住。
- 兩層做法:零件挑耐輻射並通過太空驗證;再加硬體看門狗與軟體容錯([3:46 起](https://youtu.be/5oRyRPP49EE?t=216)–[4:13 起](https://youtu.be/5oRyRPP49EE?t=243))。**「打錯的資料怎麼抓」NVIDIA 沒公布細節**([4:13 起](https://youtu.be/5oRyRPP49EE?t=243))。
- 另外處理真空釋氣與焊料金屬鬚([4:17 起](https://youtu.be/5oRyRPP49EE?t=247)–[4:42 起](https://youtu.be/5oRyRPP49EE?t=272));新聞稿僅列「低釋氣材料」。

### 散熱([4:42 起](https://youtu.be/5oRyRPP49EE?t=272)–[7:47 起](https://youtu.be/5oRyRPP49EE?t=457))
- 常見誤會:「太空很冷所以好散熱」。實際上地面靠空氣或水把熱帶走,**真空沒有東西接手**,只剩輻射散熱([4:56 起](https://youtu.be/5oRyRPP49EE?t=286)–[5:12 起](https://youtu.be/5oRyRPP49EE?t=302))。
- 熱走法:GPU → 冷板與液冷迴路 → 衛星散熱板 → 紅外線進太空([6:53 起](https://youtu.be/5oRyRPP49EE?t=403)–[7:10 起](https://youtu.be/5oRyRPP49EE?t=420));Buck 的一句話:「軌道電腦就是用太陽能板收光子、再用散熱板送出光子」([6:35 起](https://youtu.be/5oRyRPP49EE?t=385)–[6:45 起](https://youtu.be/5oRyRPP49EE?t=395))。
- 代價是**面積**。⚠️ 影片以 200 kW 與 250 W/m² 估算,太陽能板約 800 平方公尺;這是**粗算**,實際取決於衛星廠商的設計,**NVIDIA 說它只提供運算系統,散熱板與電力由衛星廠負責**([6:45 起](https://youtu.be/5oRyRPP49EE?t=395)–[6:53 起](https://youtu.be/5oRyRPP49EE?t=403))。
- 散熱板要避開太陽,客戶常讓側面朝太陽,並考慮晨昏太陽同步軌道([7:14 起](https://youtu.be/5oRyRPP49EE?t=424)–[7:58 起](https://youtu.be/5oRyRPP49EE?t=468))。

## 2. FCC 與外界反對([8:23 起](https://youtu.be/5oRyRPP49EE?t=493))

| 項目 | 影片 | 核實 |
|---|---|---|
| 一百萬顆 | 是「上限」([8:39 起](https://youtu.be/5oRyRPP49EE?t=509)) | ✅ |
| 期限 | 2033 / 2035 10% / 2038 50% / 2040 全部([8:56 起](https://youtu.be/5oRyRPP49EE?t=526)–[9:07 起](https://youtu.be/5oRyRPP49EE?t=537)) | ✅ |
| 反對者 | Amazon、Viasat、天文學會([9:09 起](https://youtu.be/5oRyRPP49EE?t=539)–[9:17 起](https://youtu.be/5oRyRPP49EE?t=547)) | 天文學會 ✅,其他兩家未能核實 |
| 天文疑慮 | 散熱板紅外線可能抬高天空背景([9:17 起](https://youtu.be/5oRyRPP49EE?t=547)–[9:30 起](https://youtu.be/5oRyRPP49EE?t=560)) | ✅ 學會聲明確實提紅外線 |
| 經濟可行性 | FCC 不替企業判斷([9:38 起](https://youtu.be/5oRyRPP49EE?t=568)–[9:47 起](https://youtu.be/5oRyRPP49EE?t=577)) | ✅ 方向(報導指 FCC 未判斷可行性) |

## 3. 為什麼要搬上去([9:50 起](https://youtu.be/5oRyRPP49EE?t=580))

1. **電**:AI 用電越來越難在地面找([9:54 起](https://youtu.be/5oRyRPP49EE?t=584)–[10:06 起](https://youtu.be/5oRyRPP49EE?t=596));SpaceX 官方帳號的說法是「放運算最划算的地方會是太空」。**這是公司立場,不是已證實的經濟性**。
2. **資料本來就在太空**:衛星影像與雷達資料就地處理([10:12 起](https://youtu.be/5oRyRPP49EE?t=602)–[10:40 起](https://youtu.be/5oRyRPP49EE?t=630));Planet 例子見核實表(數字未核實)。分工構想:Jetson 衛星先挑重點畫面,再交給 Kyber Galaxy 衛星用大模型分析([10:50 起](https://youtu.be/5oRyRPP49EE?t=640)–[10:58 起](https://youtu.be/5oRyRPP49EE?t=648))。
3. 黃仁勳 12 月 2 日座談稱「可以把工廠與資料中心都放到太空」([10:58 起](https://youtu.be/5oRyRPP49EE?t=648)–[11:07 起](https://youtu.be/5oRyRPP49EE?t=657));**成本 NVIDIA 與 SpaceX 都還沒公布**([11:07 起](https://youtu.be/5oRyRPP49EE?t=657)–[11:17 起](https://youtu.be/5oRyRPP49EE?t=667))。

## 4. 我的判斷

| 觀點 | 說明 |
|---|---|
| 先分「已公布」與「口述」 | 新聞稿只確認架構特性;大多數數字(重量、線數、倍數)是台上口述,**引用時要註明** |
| 散熱是真問題,影片這點講得好 | 把「太空冷」的直覺換成「只剩輻射散熱、要大面積」,這是正確的物理框架 |
| 估算要當估算 | 網球場換算只是用 200 kW 地面機櫃代入;實機功耗未公布前不要當規格 |
| 維修與壽命沒答案 | 影片也指出:軌道上沒人能換板子,維修方式與使用年限兩家都沒公布([8:03 起](https://youtu.be/5oRyRPP49EE?t=473)–[8:14 起](https://youtu.be/5oRyRPP49EE?t=484)) |
| 與投資面的連結 | 太空資料中心仍在規劃與監管階段,最早 2027 年才有實機;不構成買賣建議 |

## 應用案例

### 案例 1|看到「太空資料中心」新聞時的檢查表
- 先問三件事:這個數字是新聞稿、技術部落格,還是台上口述?功耗與重量有沒有公布?壽命與維修怎麼處理?三個都答不出來,就當概念階段。

### 案例 2|估算一個軌道運算節點的散熱面積
- 用影片的算法自己驗算:所需面積約等於「功耗 ÷ 單位面積可放熱量」;太陽能板同理用「功耗 ÷ 每平方公尺發電量」。把 200 kW 換成你關心的功耗,就能看出面積量級,但**要代入廠商的實際板效率**。

### 案例 3|讀監管新聞不要被標題帶走
- 「FCC 核准一百萬顆衛星」的實質是**上限加里程碑期限**,不是已經能蓋出來。看分期(2033 一顆、2035 10%)比標題有用。

### 案例 4|太空運算的第一個實際用途
- 影片的合理場景:衛星先在軌道上篩選重要畫面再回傳,而不是把全部原始影像拉回地面;這個想法與是否蓋大型軌道資料中心是兩件事。

## 相關筆記

- [[spacex-ipo-musk-jpmorgan]]:SpaceX 上市與太空 AI 資料中心的成長故事
- [[tpu-vs-gpu-systolic-array-cuda-anthropic-four-chips-agent-alchemist]]:同頻道的晶片分工整理
- [[us-stocks-five-risks-2026q4-hike-treasury-midterm]]:資料中心相關風險的總覽
- [[nvidia-n1x-vs-x86]]:NVIDIA 另一條產品線的競爭分析

## 來源

- 影片:[https://youtu.be/5oRyRPP49EE](https://youtu.be/5oRyRPP49EE)(Agent 煉金術士,2026-12-07,官方繁中字幕;說明欄附 NVIDIA 新聞稿連結)
- [NVIDIA 新聞稿:NVIDIA Launches Vera Rubin NVL72 Space Computing Platform in Partnership With SpaceX(2026-12-01)](https://nvidianews.nvidia.com/news/nvidia-launches-vera-rubin-nvl72-space-computing-platform-in-partnership-with-spacex)(讀全文)
- [SpacePolicyOnline:FCC Approves Elon Musk's One Million Orbital Data Centers](https://spacepolicyonline.com/?p=92136)(讀全文:里程碑日期、天文學會聲明)
- [FCC 受理公告 DA-26-113](https://docs.fcc.gov/public/attachments/DA-26-113A1.txt)(讀全文:光學星間鏈路、TT&C、頻段請求;**非核准書本文**)
- Kyber 機櫃背景:[ServeTheHome:Kyber midplane](https://www.servethehome.com/the-nvidia-rubin-nvl576-kyber-midplane-is-huge/)(僅讀搜尋摘要,用於「PCB 中背板取代線纜」的旁證)
