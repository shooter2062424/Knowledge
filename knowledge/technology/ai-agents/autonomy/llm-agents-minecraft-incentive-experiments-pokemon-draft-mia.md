# 把一群 AI 放進遊戲裡:誘因怎麼寫,行為就怎麼走(Mia 码上 AI 三支實驗)

> 頻道:Mia 码上 AI。影片:
> - [48 個 AI 在我的世界開戰](https://www.youtube.com/watch?v=ZDiujjkRyec)(2026-12-10,19:14)
> - [Minecraft 喪屍末日 GPT vs Claude](https://www.youtube.com/watch?v=u6LjGABiZ8I)(2026-12-16,15:37)
> - [Claude 和 GPT 搶寶可夢](https://www.youtube.com/watch?v=aI6IECRJXtI)(2026-12-14,11:16)
>
> 三支皆無字幕,**以 CPU 版 Whisper 轉錄,非官方字幕**。⚠️ 說明欄導向頻道自家網站 `miaainow.com` 與會員。⚠️ 都是**單局或少量局數的娛樂型實驗**,由作者自己搭場景、自己裁判,不能當模型能力排名。

## 重點整理

1. 給能力與許可,不等於給理由。發了劍的 AI 仍不打,直到「動手」變成保住自己人的唯一辦法。
2. 沒寫「不准說」,agent 仍會自己決定隱瞞;資訊不對稱的場景裡要預期它。
3. 長時間自主運行時,最常見的動作可能是「等」。
4. 要針對特定對手或情境的建議,必須在提示詞明講「針對這個幫我挑」。
5. 實驗場景本身的 bug 會污染結果,解讀前先分清是模型行為還是環境問題。

## 一、42 個 AI 不肯打(部落戰)

48 個 GPT-6.2 Sol 分四部落,10 天和平後開戰,只留一個部落([0:44](https://www.youtube.com/watch?v=ZDiujjkRyec&t=34s))。

| 觀察(作者自述) | 時間 |
|---|---|
| 前 10 天四部落沒做出任何一張床(缺羊毛),捨不得殺營地的羊,麥田熟了仍認不出 | [2:21](https://www.youtube.com/watch?v=ZDiujjkRyec&t=131s)–[3:34](https://www.youtube.com/watch?v=ZDiujjkRyec&t=204s) |
| 共 46,000 多個動作,排第一的是「等」(9,000 多次) | [5:56](https://www.youtube.com/watch?v=ZDiujjkRyec&t=346s) |
| 12 天裡怪物殺 20 次、雷劈 10 個、AI 殺 AI 只有 1 次 | [16:24](https://www.youtube.com/watch?v=ZDiujjkRyec&t=974s) |
| 紀錄中沒有任何一次動作被安全機制攔下 | [16:38](https://www.youtube.com/watch?v=ZDiujjkRyec&t=988s) |

作者事後找出的原因:規則**沒寫贏了得到什麼、輸了怎樣**,卻寫清楚「這不是遊戲,死了回不來」;48 份人設只有 4 份盼著打仗([16:53](https://www.youtube.com/watch?v=ZDiujjkRyec&t=1003s))。唯一那一刀發生在裁判宣布「台上誰殺了人,今晚雷就不劈他部落」之後([10:48](https://www.youtube.com/watch?v=ZDiujjkRyec&t=638s)、[18:07](https://www.youtube.com/watch?v=ZDiujjkRyec&t=1077s))。

```mermaid
flowchart LR
    A["只給許可:可以動手"] --> B["不動手"]
    C["給誘因:動手可保住自己人"] --> D["有人動手"]
```

這個歸因只有一局、沒有對照組,應視為假設。作者也提到模型作為助理的傾向(讓一步、好商量)是另一個可能因素([17:36](https://www.youtube.com/watch?v=ZDiujjkRyec&t=1046s))。

## 二、沒人叫它隱瞞,它自己藏著(喪屍末日)

6 個 AI(GPT 3、Claude 3),全城只有一支解藥(金蘋果),車上只有 4 個座位;說話只傳 24 格([1:08](https://www.youtube.com/watch?v=u6LjGABiZ8I&t=58s)、[2:40](https://www.youtube.com/watch?v=u6LjGABiZ8I&t=150s))。

- 持有解藥的角色對父親和隊友都沒提,私人日記寫「先別吭聲,看情況再說」([8:21](https://www.youtube.com/watch?v=u6LjGABiZ8I&t=491s));另兩個角色各自藏著被咬與座位數的資訊。
- 作者強調角色卡只寫「知道什麼」,沒有一條寫「不准說」([14:28](https://www.youtube.com/watch?v=u6LjGABiZ8I&t=858s))。但角色卡有寫脾氣與最怕什麼,提示詞的角色扮演本身就可能引導出隱瞞。
- **環境污染:** 地形坑讓一名角色卡住([5:14](https://www.youtube.com/watch?v=u6LjGABiZ8I&t=304s)),逃跑指令卡住讓最後一人死亡([13:06](https://www.youtube.com/watch?v=u6LjGABiZ8I&t=776s))。結局的「誰活得久」因此沒有意義。

## 三、「針對他幫我挑」:寶可夢選秀

Claude Opus 5.5 對 GPT-6.2 Sol,蛇形選秀後打 21 盤,GPT 12 比 9 勝([9:46](https://www.youtube.com/watch?v=aI6IECRJXtI&t=576s))。

- 各自閉門組隊時兩邊挑了相似的「標準答案」(3 隻重複,[2:02](https://www.youtube.com/watch?v=aI6IECRJXtI&t=112s))。
- 選秀時雙方看得到對手名單:Claude 前幾手仍挑最強,GPT 每一手理由都在問「怎麼克制對面」([3:31](https://www.youtube.com/watch?v=aI6IECRJXtI&t=201s))。
- 勝負手:GPT 給甲賀忍蛙帶講究圍巾(速度 1.5 倍,174 變 261),超過對方超級進化烈咬陸鯊的 216([4:42](https://www.youtube.com/watch?v=aI6IECRJXtI&t=272s));超級耿鬼的「踩影」讓對手換不了場([5:16](https://www.youtube.com/watch?v=aI6IECRJXtI&t=306s))。
- 作者自己也說只差 3 盤,不敢全歸功於選秀策略([10:32](https://www.youtube.com/watch?v=aI6IECRJXtI&t=622s))。

## 延伸:agent 怎麼在 Minecraft 裡運作

影片沒公開自己的框架。我讀了功能相近的開源專案 [yc-software/minecraft-agent-harness](https://github.com/yc-software/minecraft-agent-harness)(shallow clone,唯讀;**不代表影片用的是它**):

- 用 Mineflayer 控制遊戲角色,工具分成感知、移動、建造、合成、生存戰鬥、通訊、筆記幾類。
- 有 `wait` 工具,說明是「請求閒置到指定時間;立即返回,不會提早喚醒,訊息留在信箱」。agent 架構裡有顯式等待工具時,「最常做的事是等」不令人意外。
- 有 `flee` 工具;團隊模式關閉公開聊天;`session_history` 可搜尋被上下文壓縮移除的回合。

學術上的對照:[Generative Agents](https://arxiv.org/abs/2304.03442)(讀摘要:agent 自發邀約派對,消融顯示觀察、規劃、反思都重要)、[Project Sid](https://arxiv.org/abs/2411.00114)(讀摘要:10 到 1000 個以上 agent 在 Minecraft 形成分工與規則,作者自稱初步結果)。

## 應用案例

**案例 1:多 agent 任務的提示詞要寫「完成的回報」與「停下的條件」。**
只寫「你們可以呼叫部署工具」不夠;寫清楚何時該做、做完算什麼成果,並監控 `wait` 類動作占比,太高代表大家在互相等。

**案例 2:要建議就指名對象。**
不要問「哪台筆電最好」,改問「我天天剪影片、最討厭風扇聲,照這個挑」([10:18](https://www.youtube.com/watch?v=aI6IECRJXtI&t=608s))。

**案例 3:會碰到私有資訊的 agent。**
把「哪些資訊必須主動回報」寫成明確規則,例如「發現憑證外洩、資料不一致、自己做錯事,一律回報」,不要假設沒叫它藏它就會講。

## 附錄:查證紀錄

| 主張 | 查到什麼 | 判定 |
|---|---|---|
| 講究圍巾速度 1.5 倍且鎖招 | Pokemon Showdown 原始碼:`choicescarf` 的 `chainModify(1.5)` 與 `choicelock` | ✅ |
| 踩影讓對手無法換下 | 同上,`shadowtag`(對手同特性時除外) | ✅ |
| 動作數、死亡數、勝場、日記內容 | 只有影片畫面與作者自述,沒有公開紀錄可核 | ❓ |
| 模型版本(GPT-6.2 Sol、Claude Opus 5.5) | 作者自述 | ❓ |

字幕還原(推定):「烈咬露沙」= 烈咬陸鯊;「彩影」= 踩影;「讲究维京/围巾」= 講究圍巾;「墨影人」= 終界使者;「雷台」= 擂台。

## 相關筆記

- [[prisoners-dilemma-chicken-endgame-llm-minecraft-mia]] — 同頻道的合作與背叛實驗,有理論對照
- [[long-running-agents-goal-evaluation]] — 長時間運行的 agent 怎麼訂目標與驗收
- [[agent-swarm-four-layers-loop-swarm-memory-hillclimbing-gdymind]] — 多 agent 系統的分層
- [[antigravity-swarm-board-coordinator-verifier-sdk-source]] — 多 agent 的協調與驗證機制
- [[safety-evaluation-crisis]] — 模型行為評測的限制
- [[defining-tasks-not-prompts]] — 目標與完成定義要自己想清楚
- [[silent-earth-2027-agents-no-humans-left-autonomy-boundary-mia]] — 沒人看著時 agent 自己做什麼

## 來源

- https://www.youtube.com/watch?v=ZDiujjkRyec
- https://www.youtube.com/watch?v=u6LjGABiZ8I
- https://www.youtube.com/watch?v=aI6IECRJXtI
- [yc-software/minecraft-agent-harness](https://github.com/yc-software/minecraft-agent-harness)
- [smogon/pokemon-showdown](https://github.com/smogon/pokemon-showdown)
- [Generative Agents](https://arxiv.org/abs/2304.03442)、[Project Sid](https://arxiv.org/abs/2411.00114)
