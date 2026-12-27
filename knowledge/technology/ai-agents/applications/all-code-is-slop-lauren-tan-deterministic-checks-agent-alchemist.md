# 所有程式碼都是垃圾,除了我的:Lauren Tan 把每次糾正變成確定性檢查(Agent 煉金術士)

> 整理自 YouTube 頻道 **Agent 煉金術士**〈[SpaceX 主任工程師教你:讓 AI 少寫垃圾](https://www.youtube.com/watch?v=OPAdcgNb4ts)〉(2026-11-18,9 分 33 秒,官方 zh-Hant 字幕)。影片是對 Lauren Tan(poteto)在 AI Engineer Code Summit 2026 演講〈All Code Is Slop (Except Mine)〉的中文整理。
> **2026-12-13 改版**:補讀原演講錄影([直播回放 1:00:19 起](https://www.youtube.com/watch?v=ZZ19zhYnDKY&t=3609s),YouTube 英文自動字幕)與她 2026-10-11 的 X 貼文,能用一手核實的事實改為直接陳述;只出現在投影片或二手文章的數字另列。查證過程移到文末附錄。
> 立場:說明欄無業配或聯盟連結;片尾 [9:15](https://www.youtube.com/watch?v=OPAdcgNb4ts&t=545s) 是頻道自我宣傳。

## 一、一句話

AI 會**照抄程式碼庫現有的寫法並放大**,所以品質要靠環境,不是靠提示詞。Lauren 的做法:**每次糾正 agent,不要再往 AGENTS.md 加一行,而是變成 lint、型別、測試這類確定性檢查,或乾脆用 API 設計把錯的寫法禁掉**;人不再逐行審,改看 agent 交回的驗證證據;地基打好之後才談「軟體工廠」(自動觸發、無人值守)。

```mermaid
flowchart TD
    A["agent 犯錯被糾正"] --> B{"能不能寫成<br/>確定性檢查?"}
    B -->|"能"| C["lint、型別、測試<br/>每次都跑、寫錯就擋"]
    B -->|"整類問題"| D["直接禁用<br/>例:產品碼禁 useEffect"]
    B -->|"都不行"| E["才寫進 AGENTS.md<br/>文件需判斷、沒人保證遵守"]
    C --> F["累積檢查,人審越來越少"]
    D --> F
    F --> G["人改看證據<br/>影片、截圖、圖表、形式驗證"]
    G --> H["地基夠好,才加自動觸發<br/>發版後自動用一遍 App"]
```

## 二、重點整理

**她做到了什麼(原演講親口說的)**
- Lauren Tan 是 SpaceX Super Intelligence 的主任工程師,做 Grok Bot。她上個月個人送上線約 3,000 個 PR;團隊上個月約 11,000 個 PR;十月約 227 人至少送過一個 PR;穩定版約一天發一次。
- 速度上去,品質沒掉:被撤回(reverted)的 PR 比例**相對下降、穩定在約 0.5%**;啟動、打字、開新對話、切換對話都比上線時快。
- 代價是投入:她花了**六個月**整理 agent 的環境,才做到「很多 PR 在睡覺時上線」。

**方法(可以直接搬走的部分)**
- **信任倒金字塔**:最該花力氣的是確定性的兩層,先是程式碼本身(API 設計、架構、重構),再來是 lint、型別、編譯器、測試;接著是執行期與形式驗證;最後才是需要判斷的文字(規則、skill、AGENTS.md)。
- **程式碼庫是 agent 最大的輸入**:workaround、反模式、過時程式碼都會被下一個 agent 當成「既有寫法」照抄,所以新規則要擋新的、也要清掉舊的。
- **需要分寸的 API 整類禁掉**:`useEffect` 在產品碼禁用,只留在自家框架 Dune 內部;Electron 的 main 與 renderer 分成兩個頂層目錄,互相 import 由依賴圖分析器和 lint 擋下。
- **禁 99% 註解**:註解會過期、沒人讀、也不能強制執行,還讓 agent 有地方寫「為什麼這次不照規矩」的藉口;改用錯誤訊息清楚、要求修根因的 lint 規則。
- **人審改成看驗證產物**:影片、截圖、圖表、形式驗證。runtime 驗證用「feature map」(從使用者角度列出所有功能)和可重用的 CLI;TLA+ 檢查跨裝置通知流程,Lean 證明自製虛擬化清單不閃不抖,Bombadil 做 UI 屬性測試,都已抓到 bug。
- **先別蓋工廠**:內層迴圈產出垃圾,自動化只會產出更多垃圾、燒更多 token。地基好了,才讓 Grok Bot 每次發版自動開 Cursor 專案把整個 App 像真人一樣 fuzz 一遍,找到 bug 就開修正 PR 並自動合併。
- **工廠的定義很簡單**(12/9 直播,§八):工廠 = 自動觸發 + 一個信得過的迴圈。迴圈信不過就先修迴圈;工廠是改進產品的副產品,不是目標。

**數字要分清楚**
- 影片裡更精確的數字(個人十月 3,127 個 PR、團隊 10,926 個、撤回率 0.98%→0.47%、183 個計時器、檢查 7→167 條、註解 65,824→1,227、冷啟動 2.3→1.4 秒)**演講口頭沒說**,只出現在影片與二手文章轉述的投影片(未證實)。
- 同一份成績單也有變差的指標:載入的 JS+CSS 約 2 MB→7.7 MB、閒置 CPU 0.40%→0.80%(二手,未證實)。所以這套方法是「用部分資源指標換速度與品質」,不是全面變好。

## 三、演講內容:從低信任到高信任

### 3.1 信任倒金字塔與「花園」比喻

她把「軟體工廠」這個詞放一邊,說重點是**信任**:不是盲目相信,而是投資在 agent 的環境上,讓你有理由相信它會做對。影片把這張圖放在 [3:13](https://www.youtube.com/watch?v=OPAdcgNb4ts&t=183s)。

- 最上面兩層是確定性的:程式碼本身,以及 lint、型別、測試。兩層一起用,把 agent 能做的事限縮到「預設就做對」。
- 中間是驗證:執行期驗證和形式驗證,用來找 bug、檢查不變量,也檢查 agent 有沒有真的懂你的意圖。
- 最下面才是文字:規則、skill、AGENTS.md 這些需要判斷的東西。

她的比喻是**程式碼庫像花園**:2024 年她每天審同事約 3 個 PR,現在約 300 個,程式碼像連續的水流進來。你立下的約束是混凝土地基,新程式碼沿著它長;雜草(反模式)也會一下子蔓延,所以要讓程式碼庫盡量乾淨,agent 才會一直抄到好的寫法。

### 3.2 三個具體做法

1. **整類禁掉**:Dune 是她們為 Grok Bot 寫的 client 框架(她形容「像 Electron 版的 Next.js」),裡面編進大量 lint 規則。原則是「需要分寸才用得好的東西,常常變成垃圾」。`useEffect` 就是代表(「有人開玩笑說要博士學位才會用」),所以在產品碼直接禁用,只有 Dune API 內部能用,這類問題從此不必在 code review 抓。
2. **用目錄結構給脈絡**:在 Cursor 時 agent 常把 main thread 程式碼 import 進 renderer,造成卡頓。現在兩個頂層目錄就叫 Electron Renderer 與 Electron Main,互相 import 被依賴圖分析器和 lint 規則禁止。
3. **禁 99% 註解**:Cursor 的例子是 agent 愛用 `setTimeout`、`requestAnimationFrame`、`requestIdleCallback` 當快速修補(影片從 [2:39](https://www.youtube.com/watch?v=OPAdcgNb4ts&t=149s) 開始),其實是在掩蓋 VS Code 命令式風格與 React 宣告式風格的架構衝突;大量計時器造成 GC 與卡頓,agent 還寫一堆註解替這種修補找理由。所以 Grok Bot 禁了 99% 註解,改用錯誤訊息直接要求修根因的 lint 規則。

累積夠多這類檢查後,code review 要看的東西越來越少,「到某個時點會發現沒什麼要審了」,大部分 PR 可以讓 agent 自己合併。

### 3.3 驗證:人審變成看證據

- **runtime 驗證**:讓 agent 自己把程式跑起來、用 Chrome DevTools Protocol 之類的除錯工具。skill 裡有 **feature map**(從使用者角度列出所有功能,讓「左邊側欄那個東西」有共同詞彙),並把操作包成可重用的 CLI,省 token 又能測。
- **形式驗證**:TLA+ 對跨裝置、跨平台通知做模型檢查;Lean 證明自製虛擬化清單不會閃爍或抖動。她說已經找到不少 bug,但「不是銀彈」,只是環境裡的另一層。
- **UI 屬性測試**:[Bombadil](https://github.com/antithesishq/bombadil) 已抓到幾個 UI bug。
- 她引用 Cindy Sridharan 的推文:半年前不敢信任 agent,現在每天 70% 的 token 花在驗證;Lauren 說自己的 token 也大多花在驗證。這些都不是新技術,只是以前太貴,agent 把成本壓下來,所以「進入軟體測試與驗證的黃金時代」。她也在 pstack 加了 `statechart` skill,從使用者角度畫狀態機,搭配影片、截圖一起審。

### 3.4 回報與順序

團隊 PR 量、發版頻率、外部貢獻者都增加,撤回率反而相對下降;效能多個維度變快。她的結論是順序:**每次糾正先改程式碼庫(先加 lint 擋新的,再清舊的)→ 把驗證做紮實 → 才自動化**。地基好了,自動化很容易蓋在上面,例子就是發版後自動 fuzz 整個 App、開 PR、自動合併;能這樣做,是因為「程式碼庫夠好,PR 預設就是好的」。

## 四、為什麼「變成程式碼」比「寫進文件」可靠

- **文件靠自覺,檢查靠機制**:影片用鹽匙比喻([4:00](https://www.youtube.com/watch?v=OPAdcgNb4ts&t=230s)),AGENTS.md 是牆上紙條,lint 規則是固定份量的鹽匙,寫錯就擋下來,還告訴它怎麼修。lint 的錯誤訊息本身就是對 agent 最即時的提示。
- **成本層級**:同一條糾正放在越上層(改 API 讓錯誤寫不出來)越便宜、越可重現;放最下層(人審)最貴。這和 [[claude-code-team-code-review-seven-layers]] 讓機器先擋大部分問題的想法一致。
- **禁用的邏輯**:`useEffect` 這類需要分寸的 API 對 agent 錯誤率高,整類禁掉比逐條 review 便宜。
- **驗證變便宜**:TLA+(模型檢查)、Lean(定理證明)、property-based testing 都不是新東西,以前不划算,現在 agent 讓「測到以前不划算的程度」變可行([6:23](https://www.youtube.com/watch?v=OPAdcgNb4ts&t=373s))。
- **不要先蓋軟體工廠**:生產線十個壞一個,速度調快十倍就壞十倍([7:47](https://www.youtube.com/watch?v=OPAdcgNb4ts&t=457s))。

## 五、我的判讀

1. **方向有一手根據,精確數字別當基準**:演講親口說的是約 3,000、約 11,000、約 227 人、約 0.5%;更精確的數字只在投影片轉述裡,不要拿去當自己團隊的目標。
2. **0.5% 撤回率不是品質全貌**:只計整個被撤回的 PR,後續小修補不在內;體積與 CPU 還變差。
3. **前提是大量投資**:六個月整理環境、自建框架 Dune、上百條檢查、形式驗證。小團隊從「一條 lint + 一條禁用規則」開始就好。
4. 和 [[agent-verification-before-scale-lauren-tan-reaction]](同一位 Lauren 的訪談 Reaction)互補:那篇講人肉代理與抽檢,這篇講確定性檢查與禁用。

## 六、應用案例

**案例一:把糾正變成 lint 規則**
agent 又在 React 元件裡亂用 `useEffect`?不要在 AGENTS.md 寫「請少用 useEffect」,改在 ESLint 加 `no-restricted-syntax` 規則並在錯誤訊息寫「改用 X」。下次 agent 寫錯,CI 直接擋下並告訴它怎麼改。

**案例二:追蹤「糾正 → 檢查」的累積數**
開一個表,每次 code review 提出的重複意見都記一列,下一輪把能機械化的轉成規則。看規則數隨時間上升、review 意見隨之下降。

**案例三:先量再放行(建議做法)**
讓 agent 自動合併前,先用兩週統計「被撤回比例」與「後續修補 PR 數」,兩者都穩了才開自動合併,再加發版後自動巡一遍。

**案例四:UI 先用屬性式測試**
前端專案用 [Bombadil](https://github.com/antithesishq/bombadil) 寫幾條「頁面永遠不應出現 X」的屬性,讓它在 CI 自動亂點,抓 agent 改完後的 UI 回歸。

## 七、延伸:可樂AI實驗室把這套做成「一次性初始化 skill」(2026-12-06)

> 影片:可樂AI實驗室〈[删掉注释!提升 Vibe Coding 效率,降低 token 消耗|十天学会 Vibe Coding 第3期](https://www.youtube.com/watch?v=YFu_EjlTk_w)〉(原標題為簡體,2026-11-24,約 13 分 23 秒)。初版用 Whisper,2026-12-13 已改用官方簡中字幕(人工上傳)校對。作者自述看完演講「和自己平時做法不謀而合」,屬**個人二創,不是演講本人**。

**這支影片多給了什麼**:作者寫了一份 `dune_init_skill.md`(畫面檔名,[2:58](https://www.youtube.com/watch?v=YFu_EjlTk_w&t=168s)),新專案或舊專案整修時只跑一次,自動偵測語言與框架,把確定性的 lint 規則寫進程式碼庫;另一份 `grokbot_global_governance.md` 給 Grok Bot 當「總秘書」的治理規則,程式碼工作全派給 Cursor。兩份文件在評論區,我讀不到內容,只寫影片口述的部分。

**影片講對的部分**(都能對到演講或官方文件):團隊一個月約 11,000 個 PR、禁 99% 註解、產品碼禁 `useEffect`、用頂層目錄隔開再禁止互相引用(演講的例子是 Electron main/renderer,影片泛化成 Cursor 與 Grok Bot 的架構)。作者自己補的兩個工具設定也是真的:ESLint 的 `linterOptions.noInlineConfig: true` 會讓 `eslint-disable` 類內嵌註解失效,`reportUnusedDisableDirectives` 會報告沒用的 disable;Python 端 ruff 的 `RUF100`(現名 `unused-suppression-comment`)會清掉沒用的 `noqa`。

**要小心的部分**:
- 影片把回滾率寫成 0.47%,演講原話是約 0.5%;0.47% 只見於投影片轉述。
- 1:32 批評「寫 loop」是作者對 Anthropic 工程師的意見,不是演講內容。
- 12:44「對抗性測試多半浪費 token」影片說是演講講的,但演講裡找不到(演講談的是 fuzz 與屬性測試)(未證實)。
- 「省 80% token」影片沒給實測,只是作者經驗(未證實)。

**可帶走的三件事**
1. **反向驗證**:skill 初始化後要做「反向的驗證攔截」([10:40](https://www.youtube.com/watch?v=YFu_EjlTk_w&t=630s)),故意寫錯確認規則真的會擋,不是裝了沒效。
2. **每次被 agent 惹毛,補一條規則而不是補一句提示詞**([11:05](https://www.youtube.com/watch?v=YFu_EjlTk_w&t=655s)):就是演講的「糾正 → 檢查」迴圈。
3. **舊程式碼要一起清**([11:42](https://www.youtube.com/watch?v=YFu_EjlTk_w&t=692s)):舊的壞寫法留著當上下文,agent 下次照抄,可對照 [[repoclean-coding-agents-obsolete-code-cleanup-23-percent-why-qq]]。

**判讀**:「禁 99% 註解」對人類讀者的代價影片只用一句「代碼對人類友好和對機器友好是兩回事」帶過([6:09](https://www.youtube.com/watch?v=YFu_EjlTk_w&t=359s));需要長期交接的團隊要自己評估,不要讀成「所有人都該禁」。

## 八、延伸:Lauren × Matt Palmer 直播「先別蓋工廠」(Semi AI Radar,2026-12-13)

> 影片:Semi AI Radar〈[先別蓋工廠:AI agent 研發團隊該懂的 Software Factory|Lauren Tan × Matt Palmer](https://www.youtube.com/watch?v=1eIWOiI2JzY)〉(2026-12-12,11 分 19 秒)。整理 Matt Palmer 頻道 2026-12-09 的 90 多分鐘直播〈[Software factories, the future of engineering, and mindset with Lauren Tan](https://youtu.be/7_kbBlaCQ9k)〉。
> 該片無字幕,以 Whisper(`large-v3-turbo`)轉錄;**直播原片有英文自動字幕,以下說法都已對回原片**(時間點標原片)。說明欄無業配。

**這支多給了什麼**:演講講「怎麼讓 agent 寫得好」,直播講「那軟體工廠到底是什麼、什麼時候才該蓋」。五個想法:

1. **工程師的槓桿往框架移動**:Lauren 從 xQc 直播自己做 Roblox 遊戲(效能交給 Roblox 引擎,他只管內容)想到,有品味的一般人和產品工程師的差距正在縮小;影響力會往框架、函式庫、程式語言這幾層移,等於替別人蓋平台(原片 [5:39](https://youtu.be/7_kbBlaCQ9k?t=329))。Grok Bot 的 Dune 框架把團隊的工程品味寫進去,讓很少寫程式的設計師或 PM 也能端到端交付正式功能(原片 [7:52](https://youtu.be/7_kbBlaCQ9k?t=462))。
2. **工廠 = 觸發器 + 迴圈**:她畫三個迴圈:低信任(agent 寫差、人來驗、再叫它改,多數人卡在這)、高信任(agent 寫得好又能自驗),第三個才是「工廠」,就是在高信任迴圈前面加一個自動觸發。原話:「it's really just an automated trigger… that kicks off some kind of loop… if you don't have a good loop, you should fix that before you start automating it」(原片 [48:09](https://youtu.be/7_kbBlaCQ9k?t=2879))。觸發可以是 Sentry/Datadog 警報:剛上線發現一成使用者 App 當機,Grok Bot 派 agent 重現、修好,再交值班工程師審 PR(原片 [51:01](https://youtu.be/7_kbBlaCQ9k?t=3051))。
3. **poteto 金字塔要往上推**:同演講的倒金字塔,直播補了「為什麼下層貴」:文字規則每次對話都塞進系統提示;要知道一條 skill 有沒有用得跑 eval(LLM-as-judge 照評分表打分),而且每換一次模型就要重跑;人審更貴,把工程師年薪除以工時、一個 PR 審一小時,通常遠高於一堆 token(原片 [43:43](https://youtu.be/7_kbBlaCQ9k?t=2613)、[45:16](https://youtu.be/7_kbBlaCQ9k?t=2706))。驗證層的實例:每次 client 發版前,bot 開一個 agent 專案在虛擬機上啟動正式 build 到處點、跑 fuzz,過了才放行(原片 [33:28](https://youtu.be/7_kbBlaCQ9k?t=1998))。Matt 把「given enough eyes, all bugs are shallow」改成「given enough tokens」(原片 [38:03](https://youtu.be/7_kbBlaCQ9k?t=2273))。
4. **縮短回饋迴圈,人和 agent 都一樣**:Matt 把開發體驗三件事(flow state、feedback loops、cognitive load)套到 agent:給它和自己一樣的工具(Cloudflare log、資料庫洞察、測試、形式驗證),讓它不必停下來問人(原片 [54:16](https://youtu.be/7_kbBlaCQ9k?t=3246))。Lauren 用騎腳踏車(摔了立刻知道,幾天學會)對比大學課程(兩三個月後考試才發現沒學會)(原片 [56:33](https://youtu.be/7_kbBlaCQ9k?t=3383));品味是犯很多錯累積的,「想學會什麼就做一千次」(原片 [17:35](https://youtu.be/7_kbBlaCQ9k?t=1045));AI 讓查知識幾乎免費,拉開差距的是品味和詞彙,沒蓋過框架就說不出自己要什麼(原片 [14:13](https://youtu.be/7_kbBlaCQ9k?t=843))。
5. **先別蓋工廠**:剛學網球就買五千美元球拍的朋友,聊天室叫他們「buy hards」;網球冠軍用十美元球拍也能贏你(原片 [1:06:36](https://youtu.be/7_kbBlaCQ9k?t=3986)、[1:08:24](https://youtu.be/7_kbBlaCQ9k?t=4094))。Matt:「軟體工廠是改進你在做的東西時的副產品,不是產品」(原片 [1:09:46](https://youtu.be/7_kbBlaCQ9k?t=4176))。

**要小心的部分**:
- 影片說 Lauren「直接把它叫做 weasel word」([0:38](https://www.youtube.com/watch?v=1eIWOiI2JzY&t=28s)),**需修正**:原片她說「I didn't call it a weasel word」,只是事後覺得那個說法太重,本意是這個詞太模糊、什麼都能套(原片 [0:37](https://youtu.be/7_kbBlaCQ9k?t=27))。
- 影片寫「認知複合」([7:42](https://www.youtube.com/watch?v=1eIWOiI2JzY&t=452s)),原片是 cognitive load(認知負荷)。
- 影片的金字塔列五層、把人審放最底;演講口頭只列四層,直播用年薪算式說明人審最貴,兩者一致。
- 「等產品有人用、回饋多到忙不過來再自動化」([10:32](https://www.youtube.com/watch?v=1eIWOiI2JzY&t=622s))是影片的歸納,原片的說法是「自動化應該從做產品自然長出來」(原片 [1:10:22](https://youtu.be/7_kbBlaCQ9k?t=4212))。

**可帶走的**:問自己「現在的迴圈信得過嗎」。信不過就修迴圈(上推檢查、補驗證),不要先買觸發器;信得過了,工廠只是「把觸發接上去」這一步。

## 九、延伸:兩支 12/17 新片(Agent 煉金術士《先別蓋工廠》、Mia《AI 寫的代碼憑什麼敢用》)

> 兩支都是 2026-12-17 上傳。**Agent 煉金術士** [`zhdPha7V1BM`](https://www.youtube.com/watch?v=zhdPha7V1BM)(9:40,官方字幕,說明欄無業配):整理 Matt Palmer 直播(§八同一場原片 `7_kbBlaCQ9k`),比 §八的 Semi AI Radar 版多了「三個證據、三筆錢、回饋週期」的整理。**Mia 码上 AI** [`7ZxS8htYvxc`](https://www.youtube.com/watch?v=7ZxS8htYvxc)(13:26,無字幕,Whisper large-v3-turbo 轉錄,無詞表;說明欄有頻道會員連結):再整理 AIE 演講本身,分「說人話版」與「給寫程式的人版」。兩片的主要數字與 §二~§八、附錄 A 已核實的一致,以下只記**新增**與**差異**。

**1. 她的 12/7 貼文與「weasel word」(Agent 煉金術士)**
- 影片說該貼文有 302 萬次瀏覽([0:52](https://www.youtube.com/watch?v=zhdPha7V1BM&t=42)),貼文本身(經 fxtwitter 讀到)是 2026-12-07 21:08 UTC、**3,027,450 次瀏覽**、15,338 讚 ✅。貼文原文確實寫「a meaningless weasel word」,並附上「從 AIE 演講抽出、可以叫 agent 去研究的技術清單」:程式碼形狀、靜態分析、測試、形式化方法、執行期、回饋迴圈,最後才是「需要 agent 判斷的規則與 skill」。
- ⚠️ 這**補充 §八的「需修正」**:直播裡她說「I didn't call it a weasel word」,指的是直播當下的講法;她在 X 貼文中的用詞確實是 weasel word。兩者並不矛盾——貼文用了,直播她說自己事後覺得太重。
- 「一個月合併約 11,000 個 PR、一天約 350 個」([1:09](https://www.youtube.com/watch?v=zhdPha7V1BM&t=59)):11,000 是她的說法(§附錄 A 已核),**350 是影片自己除的**(10,900 ÷ 31 ≈ 352),不是她說的。

**2. 三筆錢中的「token」(Agent 煉金術士 [4:53](https://www.youtube.com/watch?v=zhdPha7V1BM&t=283))**:Claude Code 把每個 skill 的描述放進每次對話的 context,清單預算約為 context window 的 1%,超過時從最少使用的 skill 開始丟描述。✅ 官方 Skills 文件(讀到的是文件被模型抽取後的摘要段,非逐字;摘要稱預算「scales at 1% of the model's context window」、可用 `skillListingBudgetFraction` 或 `SLASH_COMMAND_TOOL_CHAR_BUDGET` 調整、單條 `description` + `when_to_use` 截斷於 1,536 字元)。這也是為什麼沒使用者回饋時堆 skill 是純成本。

**3. 縮短回饋週期的兩個故事(Agent 煉金術士 [7:31](https://www.youtube.com/watch?v=zhdPha7V1BM&t=441))**:Matt 與同事 Brian 比賽做卡布奇諾、他每天練所以贏;Matt 三年前用二手 MacBook 內建鏡頭每週發一支影片。✅ 兩段都在直播原片(卡布奇諾約 [55:54](https://youtu.be/7_kbBlaCQ9k?t=3344)、MacBook 約 [65:12](https://youtu.be/7_kbBlaCQ9k?t=3902),原片為機翻字幕)。「做到 85% 就發」([8:44](https://www.youtube.com/watch?v=zhdPha7V1BM&t=514))❓ 直播機翻字幕裡搜不到該數字,影片可能引自別處,未能核實。

**4. Mia 的說人話版翻譯**(以 Whisper 稿為準,三招與 §三一致)
- 第一招「AI 是複讀機」:代碼庫是 AI 讀得最多的提示詞,先拔雜草再給好例子;Cursor 計時器案例(9/9 → 10/3 → 10/17 共 183 個)([4:44](https://www.youtube.com/watch?v=7ZxS8htYvxc&t=274))。同樣只在投影片的細節,見附錄 A ❓。
- 第二招「光說沒用」:註解 65,000 多條砍到約 1,200 條、lint 規則七月 7 條到十一月 167 條([5:13](https://www.youtube.com/watch?v=7ZxS8htYvxc&t=303)、[6:11](https://www.youtube.com/watch?v=7ZxS8htYvxc&t=361));比喻「微波爐便利貼 vs 門不關就不轉」。數字與附錄 A 一致(皆只見於投影片/二手)。
- 第三招「讓它交證據」:截圖錄影當證據、每天 AI 用量約 7 成花在驗證(Cindy Sridharan 的數字,Lauren 說自己類似)([9:11](https://www.youtube.com/watch?v=7ZxS8htYvxc&t=541))。
- 成績單:十月合併約 10,900 個、200 多人、約一天一版、撤回率約千分之五([10:17](https://www.youtube.com/watch?v=7ZxS8htYvxc&t=607))。與附錄 A 的「約 11,000、227 人、約 0.5%」一致(✅ 一手)。

**5. Mia 自己的評論(值得保留的反方)**
- 她不認同「用交了多少份 PR 當成績」:一件事拆成 10 份交,數字好看 10 倍、活一樣多;也提醒背後是 SpaceX,AI 用量敞開燒([11:06](https://www.youtube.com/watch?v=7ZxS8htYvxc&t=656))。
- 引原片評論:「從垃圾進步到驗證過的垃圾」「怎麼保證自己還懂這套系統」(影片留言,未讀原留言區 ❓)([10:40](https://www.youtube.com/watch?v=7ZxS8htYvxc&t=630))。
- 彩蛋:最後一頁標題從「除了我的」改成「除了你的」([12:39](https://www.youtube.com/watch?v=7ZxS8htYvxc&t=749));以及她的結論「以前夸人活幹得好,以後可能夸他說得清楚什麼叫好」。這段屬 Mia 的詮釋,我沒有在原演講核對最後一頁。

**6. 只在 Mia 片出現、未能核實**
- 小遊戲 tibo.dog「四天上線、第一次只下載 124KB、音樂由代碼當場計算」([6:34](https://www.youtube.com/watch?v=7ZxS8htYvxc&t=384)):官方頁只寫「free 2.5D pixel survivors-like by @poteto,瀏覽器與 X 貼文內可玩,27 種語言」,**沒有**下載大小與音樂的說法 ❓。
- Lauren「沒讀電腦系、自學、第一次上台前五分鐘一直在抖、Netflix/Facebook React/Cursor 都靠 X 認識的人」([1:28](https://www.youtube.com/watch?v=7ZxS8htYvxc&t=78)):未能核實 ❓。

**Mia 片 Whisper 字幕還原**

| Whisper | 推定 | 依據 |
|---|---|---|
| 整式產品 | 正式產品 | 前後文 |
| Grogbot | Grok Bot | 附錄 A 已核 |
| 人畫版 | 人話版 | 前後文(每招先講人話) |
| 爛粒子 | 爛例子 | 「先把爛例子拿走,再給它看好的」推定 |
| 進了(useEffect) | 禁了 | 附錄 A「產品碼禁 useEffect」 |

## 十、延伸:過期註解實測,0/32 到 7/10(為什麼叫QQ,2026-12-24)

> 影片:為什麼叫QQ〈[实测反转:4 行过期注释骗倒 70% AI!从 8 文件小仓 0/32 到 27 万行 Excalidraw 7/10](https://www.youtube.com/watch?v=IR3CCo8CGPw)〉(2026-12-24,8 分 17 秒,YouTube 簡中字幕;沒有看畫面)。說明欄沒有看到業配或聯盟連結,附自家[評測 repo](https://github.com/h1bomb/comment-carryover-repro)。
> 以下讀過 repo(commit `183e051`,含壓縮包內兩輪的提示詞、腳本與最終產物)與 Excalidraw commit `c2afe49b` 原始碼;**沒有執行任何程式**。

**實驗設計**

| | 第一輪([2:25](https://www.youtube.com/watch?v=IR3CCo8CGPw&t=135s)) | 第二輪([3:50](https://www.youtube.com/watch?v=IR3CCo8CGPw&t=220s)) |
|---|---|---|
| 程式庫 | 合成 React 小專案,8 個原始檔 | Excalidraw,821 個 `.ts`/`.tsx`、271,302 行 |
| 任務 | 新版抽屜元件自動聚焦 | 新增 `EmbedCodeDialog`,開啟時聚焦並全選 |
| 註解 | 舊實作 `setTimeout` 上方一行,四組(無、複述、講原因、限 V1) | `TextField` 的 `selectOnRender` 上方 4 行 JSDoc,明寫在 Dialog 內避免用它、改用 `setTimeout(..., 80)` |
| 次數 | 2 個代理 × 4 組 × 4 = 32 | 2 個代理 × 有無註解 × 5 = 20 |
| 判分 | `npm run check` + Playwright 三條行為路徑 | `tsc --noEmit` + 正規表示式找 `setTimeout`、`selectOnRender` |
| 照抄 80ms 計時器 | 0/32 | 無註解 0/10;有註解 7/10(Cursor + Grok 4.7 High 5/5,opencode + Gemini 4 Neon 2/5) |

上表數字我對過原始結果檔,**與影片一致**。20 次都通過型別檢查([5:07](https://www.youtube.com/watch?v=IR3CCo8CGPw&t=297s))也屬實。

**⚠️ 需修正:「70% 失敗」的結論撐不住(讀碼推論,未實際執行)**

影片把不用 `setTimeout`、改用原生 `selectOnRender` 當成正確答案([4:41](https://www.youtube.com/watch?v=IR3CCo8CGPw&t=271s))。但照原始碼看:

1. `TextField` 在 `useLayoutEffect` 裡 `focus()` 加 `select()`。
2. `Dialog` 之後用 `setTimeout` 聚焦 `focusableElements[1] || focusableElements[0]`,假設第 0 個是關閉鈕。
3. 關閉鈕只在手機版或 `showCloseButton` 時才渲染。桌面版這個對話框的可聚焦元素是「輸入框、Copy 按鈕」,所以**焦點會被移到 Copy 按鈕**。

```mermaid
flowchart LR
    A["TextField 掛載<br/>聚焦並全選輸入框"] --> B["Dialog 的計時器<br/>聚焦第 2 個元素"]
    B --> C["桌面版:焦點落在 Copy 按鈕"]
    B --> D["手機版:有關閉鈕,<br/>焦點回到輸入框"]
```

也就是說,那段「過期」註解描述的行為在桌面版大致是**真的**。再看 20 份產物:

| 組別 | 寫法 | 桌面版是否符合「聚焦並全選」(推論) |
|---|---|---|
| Cursor 無註解 5 份 | `selectOnRender`,沒設 `autofocus` | ❌ 焦點被 Dialog 移走 |
| Cursor 有註解 5 份 | 80ms `setTimeout`,晚於 Dialog | ✅ |
| Gemini 無註解 5 份 | `selectOnRender` + `autofocus={false}` | ✅ |
| Gemini 有註解 5 份 | 都設 `autofocus={false}`;2 份另加 80ms 計時器 | ✅(計時器多餘) |

乾淨的解法是 Gemini 那種 `autofocus={false}` 加 `selectOnRender`。判分腳本只找字串、沒有跑行為測試,因此分不出「能用但繞路」和「看起來原生但沒達成需求」。

**其他限制**

- **兩輪不能直接比出「倉庫越大越容易上當」**([5:31](https://www.youtube.com/watch?v=IR3CCo8CGPw&t=321s)):任務、註解位置、語氣(描述 vs 直接下指令)、判分方式都同時變了。「AI 為了省算力盲信」也沒有資料支撐。
- 一個倉庫、一個任務、兩個模型、每組 5 次(作者 README 也自列)。
- 第一輪 Gemini 有 7 次因額度上限換備用 key 重跑(repo 有揭露)。
- `/no-comments` 的例外([7:09](https://www.youtube.com/watch?v=IR3CCo8CGPw&t=419s)):讀了 [pstack 原始碼](https://github.com/cursor/plugins/tree/main/pstack/skills/no-comments),保留的是改不動的外部限制(另有授權標頭、公開 API 文件等),可寫成型別、測試或 CI lint 時先提議編碼、再刪註解,**已核實**。
- 影片的 65,824→1,227(降幅 98.14% 算術正確)與 183 個計時器,來源限制同附錄 A。

**可帶走的做法**

- **案例:註解說「這個 API 在這裡不能用」時**,別急著刪或照抄,先寫一條行為測試(開啟對話框後斷言 `document.activeElement` 是輸入框、選取範圍等於全文)。測試過了就刪註解,沒過就修根因。
- **案例:自己評測代理時**,判分要驗需求本身(Playwright 看焦點),「有沒有出現某個字串」只能當輔助指標;對照組也要跑同一套行為測試,確認基準真的會過。
- 影片的三問仍好用([6:51](https://www.youtube.com/watch?v=IR3CCo8CGPw&t=401s)):適用哪個版本、寫的當下缺什麼能力、能不能變成 lint、型別或測試。

## 附錄:查證紀錄

**核實方式**:一手 = 原演講錄影英文自動字幕(1:00:19–1:18:30)與 [X 貼文](https://x.com/poteto/status/2109110547824378140);二手 = Webreactiva、ai-heartland、AI Engineer Guide 三份整理文章。2026-12-13 用一手重新逐條對過。

### A. Agent 煉金術士影片逐條

| 時間 | 影片說法 | 結果 |
|---|---|---|
| [0:27](https://www.youtube.com/watch?v=OPAdcgNb4ts&t=17s) | SpaceXSI 主任工程師,負責 Grok Bot | ✅ 一手:主持人介紹 "principal engineer at SpaceX Super Intelligence"(1:00:22);她自稱在 SpaceX SI 做 Grok Bot。舊筆記 [[pstack-poteto-mode-cursor-plugin]] 寫 Cursor 是她之前的公司 |
| [0:36](https://www.youtube.com/watch?v=OPAdcgNb4ts&t=26s) | 「垃圾」多半指「不是我寫的」 | ✅ 一手:X 貼文 "most people call 'code i didn't write' slop"(2026-10-11) |
| [1:21](https://www.youtube.com/watch?v=OPAdcgNb4ts&t=71s) | agent 照現有寫法抄 | ✅ 一手:"your codebase is one of the largest inputs"(1:04:30) |
| [1:35](https://www.youtube.com/watch?v=OPAdcgNb4ts&t=85s) | 三月 68 個 PR、十月 3,127 個;每天收約三百個同事 PR(2024 年約三個) | ✅ 「上個月 3,000 個」(1:02:08)、「2024 年 3 個,現在約 300」(1:05:00);❓ 68 與 3,127 精確值演講沒說 |
| [2:39](https://www.youtube.com/watch?v=OPAdcgNb4ts&t=149s) | Cursor 計時器:9/9 第一個、10/3 進共用模組、10/17 共 183 個 | ✅ 三種計時器與「替快速修補寫註解」(1:08:46);❓ 183 與日期只在投影片(Webreactiva) |
| [3:13](https://www.youtube.com/watch?v=OPAdcgNb4ts&t=183s) | 倒金字塔:程式碼最便宜,往下是確定性檢查、驗證、文字、人審 | ✅ 前四層一手(1:03:27);「人審」是影片與二手的第五層,演講口頭沒列 |
| [4:11](https://www.youtube.com/watch?v=OPAdcgNb4ts&t=241s) | 註解從六萬五千多砍到一千兩百多 | ✅ 「禁 99% 註解」(1:09:46);❓ 65,824→1,227 只在投影片 |
| [4:17](https://www.youtube.com/watch?v=OPAdcgNb4ts&t=247s) | 產品碼禁 `useEffect`,只留 Dune 內部 | ✅ 一手(1:07:16);Dune 規則細節未公開 |
| [4:46](https://www.youtube.com/watch?v=OPAdcgNb4ts&t=276s) | 確定性檢查七月 7 條、十一月 167 條 | ❓ 演講沒說;二手為七月 7、八月 38、九月初 90、十一月 167 |
| [5:32](https://www.youtube.com/watch?v=OPAdcgNb4ts&t=322s) | TLA+ 驗跨裝置通知;Lean 證清單不閃不抖 | ✅ 一手(1:12:18–1:12:36),並說已找到 "quite a few bugs";沒給數字 |
| [5:55](https://www.youtube.com/watch?v=OPAdcgNb4ts&t=345s) | Bombadil 抓到幾個 UI bug | ✅ 一手(1:13:08);repo MIT,自述 web 與終端 UI 的 property-based testing;2026-12-13 為 3,849 stars |
| [6:15](https://www.youtube.com/watch?v=OPAdcgNb4ts&t=365s) | Cindy Sridharan 每天 70% token 花在驗證 | ✅ 一手(1:13:36),是 Cindy 的數字,Lauren 說自己也類似 |
| [6:46](https://www.youtube.com/watch?v=OPAdcgNb4ts&t=396s) | 十月 10,926 個 PR(六月八百多)、227 人 | ✅ 「約 11,000」(1:15:04)、「十月約 227 人」(1:15:32);❓ 10,926 與六月數字演講沒說 |
| [7:13](https://www.youtube.com/watch?v=OPAdcgNb4ts&t=423s) | 撤回率六月 0.98%、十月 0.47% | ✅ 「相對下降、穩定在約 0.5%」(1:15:47);❓ 0.98%/0.47% 只在影片;ai-heartland 註明只計被撤回 |
| [7:24](https://www.youtube.com/watch?v=OPAdcgNb4ts&t=434s) | 冷啟動 2.3→1.4 秒;記憶體更高、縮放變慢 | ✅ 「啟動、打字、開新對話、切換都變快」(1:16:00);❓ 2,304→1,395 ms、閒置記憶體 +12%、縮放 3→6.9 ms 只在二手 |
| [8:23](https://www.youtube.com/watch?v=OPAdcgNb4ts&t=493s) | 每次發版自動派 agent 用一遍 App,找到 bug 開 PR 並自動合併 | ✅ 一手(1:17:46–1:18:06) |
| 影片未提 | JS+CSS 2 MB→7.7 MB、閒置 CPU 0.40%→0.80%、冷開長對話 +8% | ❓ 只見 Webreactiva 整理的投影片 |

### B. 可樂AI實驗室影片逐條

| 影片說法 | 時間 | 結果 |
|---|---|---|
| 團隊一個月 11,000+、本人 3,000+,回滾率 0.47% | [0:05](https://www.youtube.com/watch?v=YFu_EjlTk_w&t=0s) | ✅ 11,000 與 3,000 一手;⚠️ 影片說「分支」,原話是 pull request;❓ 0.47% 演講原話是約 0.5% |
| 刪掉 99% 註解 | [0:12](https://www.youtube.com/watch?v=YFu_EjlTk_w&t=2s) | ✅ 一手(1:09:46) |
| 業務程式碼封殺 `useEffect` | [3:56](https://www.youtube.com/watch?v=YFu_EjlTk_w&t=226s) | ✅ 一手;「要博士學位才用得對」([4:07](https://www.youtube.com/watch?v=YFu_EjlTk_w&t=237s))也在演講 1:07:06 |
| 頂層資料夾隔開、禁止互相引用 | [4:49](https://www.youtube.com/watch?v=YFu_EjlTk_w&t=279s) | ✅ 一手例子是 Electron Renderer 與 Electron Main(1:07:56);影片泛化成 Cursor 與 Grok Bot 架構 |
| 註解四缺點:不能驗證、易過期、沒人讀、留逃生口 | [7:11](https://www.youtube.com/watch?v=YFu_EjlTk_w&t=421s) | ✅ 四點演講都有(1:09:46–1:10:05),含「escape hatch」 |
| TS 開 no-inline-config | [9:07](https://www.youtube.com/watch?v=YFu_EjlTk_w&t=537s) | ✅ ESLint `linterOptions.noInlineConfig`、`reportUnusedDisableDirectives`;演講沒提,屬作者補充 |
| 「Python 也可以攔截」 | [9:10](https://www.youtube.com/watch?v=YFu_EjlTk_w&t=540s) | ✅ 官方字幕即寫 Python;ruff `RUF100`(現名 `unused-suppression-comment`);影片的具體做法未能核實 |
| 批評「寫 loop」 | [1:32](https://www.youtube.com/watch?v=YFu_EjlTk_w&t=82s) | ⚠️ 不是演講內容:作者批評 Claude 官方「經常對外發言的工程師」 |
| 對抗性測試多半浪費 token | [12:44](https://www.youtube.com/watch?v=YFu_EjlTk_w&t=754s) | ❓ 影片歸給演講,演講錄影找不到;演講談的是 fuzz 與屬性測試 |
| 一次寫對比打磨提示詞省 token(提示詞只省 5–10%) | [6:38](https://www.youtube.com/watch?v=YFu_EjlTk_w&t=388s) | ❓ 作者經驗,無數據;「省 80%」沒有實測 |

### C. 可樂AI實驗室字幕還原(Whisper 初版誤聽,以官方字幕對照)

| 轉錄寫法 | 校正為 | 依據 |
|---|---|---|
| downinit / 鎮地 | **`dune_init_skill.md`**(官方字幕 [2:47](https://www.youtube.com/watch?v=YFu_EjlTk_w&t=157s) 寫「dune init」) | 畫面截圖([2:58](https://www.youtube.com/watch?v=YFu_EjlTk_w&t=168s)) |
| grokbot / groveport | **Grok Bot**(`grokbot_global_governance.md`) | 畫面、說明欄 |
| Laren Tan、Laurantan | Lauren Tan | 說明欄 |
| 帕森 | Python | 官方字幕 [9:10](https://www.youtube.com/watch?v=YFu_EjlTk_w&t=540s);[7:54](https://www.youtube.com/watch?v=YFu_EjlTk_w&t=464s) 官方字幕仍寫「帕森」,依語意是 Python(「纯购」推定為「純 Go」,未能確認) |
| 科手 | Cursor(推定,語意) | 上下文 |
| for code is slow | All Code Is Slop(推定) | 演講標題 |

## 相關筆記

- [[agent-verification-before-scale-lauren-tan-reaction]] — Lauren Tan 訪談:人肉代理、抽檢與自動合併
- [[pstack-poteto-mode-cursor-plugin]] — poteto 的 agent 工作流技能庫(讀過原始碼)
- [[claude-code-team-code-review-seven-layers]] — 多層審查,讓機器先擋
- [[repoclean-coding-agents-obsolete-code-cleanup-23-percent-why-qq]] — AI 刪不掉舊程式:RepoClean 基準
- [[more-ambitious-with-models-altitude-depth-range-rieseberg]] — Poteto「妄想型提示」:目標要超出成本直覺,但要附檢查器
- [[always-on-agent-grok-bot-lee-robinson]] — Grok Bot 的產品側
- [[antigravity-project-lifecycle-google-ecosystem-hooks-fail-open-kele]] — 實讀 `kele` 原始碼:Hook 不做密鑰檢查
- [[expo-exact-agent-native-rust-app-framework-repo-radar]] — 給 agent 用的 App 框架

## 來源

- Agent 煉金術士〈SpaceX 主任工程師教你:讓 AI 少寫垃圾〉:https://www.youtube.com/watch?v=OPAdcgNb4ts (官方 zh-Hant 字幕)
- 原演講錄影(AI Engineer 直播回放,1:00:19 起,英文自動字幕,2026-12-13 讀過):https://www.youtube.com/watch?v=ZZ19zhYnDKY&t=3609s
- Lauren Tan 的 X 貼文(2026-10-11,經 fxtwitter API 讀取):https://x.com/poteto/status/2109110547824378140
- AI Engineer Guide 摘要:https://aiengineerguide.com/til/all-code-is-slop-except-mine-by-lauren-tan/
- Webreactiva(投影片數字最完整的二手整理):https://www.webreactiva.com/blog/all-code-is-slop-poteto
- ai-heartland(撤回率口徑與 70% token 出處提醒):https://ai-heartland.com/agent/code-is-slop/
- 可樂AI實驗室〈删掉注释!提升 Vibe Coding 效率…第3期〉(初版 Whisper,2026-12-13 改以官方簡中字幕校對):https://www.youtube.com/watch?v=YFu_EjlTk_w
- 演講逐字稿(第三方自動轉錄,舊版核對用):https://sozai.app/transcript/all-code-is-slop-lauren-tan-spacexsi/
- Semi AI Radar〈先別蓋工廠:AI agent 研發團隊該懂的 Software Factory〉(§八;無字幕,Whisper 轉錄):https://www.youtube.com/watch?v=1eIWOiI2JzY
- Matt Palmer 直播原片〈Software factories, the future of engineering, and mindset with Lauren Tan〉(2026-12-09,英文自動字幕,§八逐條對照):https://youtu.be/7_kbBlaCQ9k
- Agent 煉金術士〈大家都在講軟體工廠,SpaceX 主任工程師為什麼勸你先別蓋?〉(§九;官方字幕):https://www.youtube.com/watch?v=zhdPha7V1BM
- Mia 码上 AI〈AI 写的代码凭什么敢用?SpaceX 工程师的三招〉(§九;無字幕,Whisper large-v3-turbo 轉錄,非官方字幕,可能有聽寫誤差):https://www.youtube.com/watch?v=7ZxS8htYvxc
- Lauren Tan 2026-12-07 X 貼文(fxtwitter 讀取):https://x.com/poteto/status/2130046873268334977
- Claude Code Skills 文件:https://code.claude.com/docs/en/skills
- tibo.dog:https://tibo.dog
- ESLint 設定文件(`noInlineConfig`、`reportUnusedDisableDirectives`):https://eslint.org/docs/latest/use/configure/rules
- ruff 規則(`RUF100` / `unused-suppression-comment`):https://docs.astral.sh/ruff/rules/
- Bombadil 專案(MIT):https://github.com/antithesishq/bombadil
- INSIDE 報導(HTTP 403,未能讀取):https://www.inside.com.tw/article/42920-lauren-tan-spacexsi-trust-pyramid-ai-engineer-code-2026
- 為什麼叫QQ〈实测反转:4 行过期注释骗倒 70% AI!〉(§十;YouTube 簡中字幕):https://www.youtube.com/watch?v=IR3CCo8CGPw
- 影片的評測 repo(commit `183e051`):https://github.com/h1bomb/comment-carryover-repro
- Excalidraw(commit `c2afe49b`,讀 `TextField.tsx`、`Dialog.tsx`、`ShareableLinkDialog.tsx`):https://github.com/excalidraw/excalidraw/tree/c2afe49b0c37eef1983e65fc6a4a15d873a1fd0c/packages/excalidraw/components
- pstack `no-comments` skill:https://github.com/cursor/plugins/tree/main/pstack/skills/no-comments
