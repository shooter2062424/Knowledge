# AI 辦公室除了好看有什麼用?PA Cafe:讓多個 Personal Agent 共用行政後勤與交接(人蔘 Try Catch)

> 來源:[別再把 AI 辦公室當玩具：從接單到驗收，AI 團隊怎麼真的分工？](https://www.youtube.com/watch?v=6HoaFQ8wFJc)|頻道:人蔘 Try Catch|2026-12-31|24:32|官方 zh-TW 字幕
>
> ⚠️ **作者自家產品**:PA Cafe 是作者自己做的。影片說明:操作畫面用示範資料,審片中的讀者帳號與留言經過重製,台南的事依親身經歷重演。本筆記沒有實際使用 PA Cafe。

## 重點整理

- **只有表現層就只是好看**。虛擬辦公室要有用,得提供共用行政後勤:收件、派工、進度、權限、交接。
- **共用資料夾不夠**:它解決「看同一份檔」,沒解決「信誰看、交給誰、做不做得完」。
- **PA(Personal Agent)有相性**:Grok Bot 配 X、Muse 配 Meta、Duet 寫長片,需要同一張看板。
- **驗收時多問一句「你怎麼知道還要看那邊?」**,把答案寫成書櫃筆記,下一個 Agent 才接得住。
- **驗證交接有沒有成功**:換一個沒做過的 Agent、故意不提示,看它用不用得上那條筆記。

```mermaid
flowchart LR
  A["詢價或來信"] --> B["接待桌 / 收件總機"]
  B --> C["工單與看板"]
  C --> D["各 PA 分工"]
  D --> E["審片與驗收"]
  E --> F["書櫃筆記: 做法與過關標準"]
  F -->|"下一案換 Agent"| D
```

## 一、為什麼要一間辦公室(0:00–3:20)

![PA Cafe 的虛擬辦公室畫面](assets/pa-cafe-virtual-office-personal-agent-team-handoff-ginseng-20261231/01-office.jpg)

*0:40 PA Cafe:Muse 與其他 AI 以「住民」身分待在小屋裡。*

![雲端與我的電腦各自做事,共用收件、派工、進度](assets/pa-cafe-virtual-office-personal-agent-team-handoff-ginseng-20261231/02-shared-backoffice.jpg)

*1:58 核心想法:AI 留在原本的地方(雲端、自己電腦),只把後勤共用。*

![小屋設定裡的外部來源:合作邀約信箱](assets/pa-cafe-virtual-office-personal-agent-team-handoff-ginseng-20261231/03-drive-not-enough.jpg)

*2:50「信寄進來,誰看?」畫面是外部來源設定:專用合作信箱與轉寄地址。*

## 二、從名片到報價(3:24–7:10)

![洽詢表單:服務類型、姓名、Email、預算、需求](assets/pa-cafe-virtual-office-personal-agent-team-handoff-ginseng-20261231/04-inquiry-form.jpg)

*4:08 公開頁當名片,客戶在服務旁點「洽詢」;表單只有本人看得到。*

![客戶 AI 接待桌的開關與風險提示](assets/pa-cafe-virtual-office-personal-agent-team-handoff-ginseng-20261231/05-reception-desk.jpg)

*5:00「讓你的 AI 來跟我談」:客戶的 PA 和作者的 PA 先對需求。畫面上的開啟前須知提到兩邊對話會用到模型額度,以及外部訊息可能夾帶 prompt injection。價格與檔期仍由本人決定。*

![把報價單交給 dots 起草](assets/pa-cafe-virtual-office-personal-agent-team-handoff-ginseng-20261231/06-quote-draft.jpg)

*5:52 選一位住民起草、補上「業務部二十人」;畫面註明只放進手機草稿,還沒送出。*

![報價單 NT$36,000,可請住民追蹤](assets/pa-cafe-virtual-office-personal-agent-team-handoff-ginseng-20261231/07-quote-sent.jpg)

*6:05 追蹤指令帶條件:「三天後仍未接受才擬跟進信,先給我看」。送擬稿前系統再查一次狀態,已接受就不追。*

![收件規則:貼佈告欄、送指定住民、開工單](assets/pa-cafe-virtual-office-personal-agent-team-handoff-ginseng-20261231/08-inbox-rules.jpg)

*6:44 總機規則:哪些貼佈告欄、哪些給指定住民;可附固定交代,例如「整理合作內容、預算、時間,沒寫的列出來」。*

## 三、多管道分工與排程(7:10–10:25)

![同一題目在 X、Instagram、YouTube 的三種產出](assets/pa-cafe-virtual-office-personal-agent-team-handoff-ginseng-20261231/09-three-channels.jpg)

*8:28 一個題目 = X 貼文(Grok Bot)、兩張限動(Muse)、長片(Duet)。*

![看板上分開的工單與「在等你」區](assets/pa-cafe-virtual-office-personal-agent-team-handoff-ginseng-20261231/10-kanban.jpg)

*8:54 看板分欄;上方橘色區是等本人回覆的事。*

![行事曆從發布日往回排研究、製作、交稿、審片](assets/pa-cafe-virtual-office-personal-agent-team-handoff-ginseng-20261231/11-back-scheduling.jpg)

*9:20 從週五上片往回排:週四審片、週二交腳本,才看出和另外兩支片撞期。*

![Duet 問開場要先講哪一段,附選項](assets/pa-cafe-virtual-office-personal-agent-team-handoff-ginseng-20261231/12-pa-question.jpg)

*10:00 PA 用選擇題提問,答案留在原問題上,也回到該 PA。作者:「整間公司最慢的那個人,是我。」*

## 四、審片與交接(10:25–15:40)

![審片桌上標記要遮蔽的位置](assets/pa-cafe-virtual-office-personal-agent-team-handoff-ginseng-20261231/13-review-desk.jpg)

*11:29 口頭「這個遮一下」別人聽不懂;審片桌把修改意見連同段落與畫面位置退回給負責的 PA。*

![Muse 指出另外兩處也要遮](assets/pa-cafe-virtual-office-personal-agent-team-handoff-ginseng-20261231/14-muse-catches-more.jpg)

*12:21 只指了第一張,Muse 連下一張頭像與引用列的帳號都抓出來。作者回「OK,辛苦了」之後決定追問理由。*

![把檢查方法寫成書櫃筆記](assets/pa-cafe-virtual-office-personal-agent-team-handoff-ginseng-20261231/15-bookshelf-note.jpg)

*13:01 筆記內容:引用讀者留言,問題要看得懂;沒同意具名就不能認出是誰;交片前從頭看一遍;附上次漏掉的例子。*

交接分兩關:①**同一案接手**:給權限,讓 dots 找回已交上去的檔案與退回原因(沒交出來的原始檔還是得自己拿);看片、接手製作、動電腦檔案三種權限分開給。②**全新一案**:請完全沒做過的 Duet 審,不提醒書櫃有什麼。

![畫面遮好了,旁白卻念出帳號](assets/pa-cafe-virtual-office-personal-agent-team-handoff-ginseng-20261231/16-voice-leak.jpg)

*14:32 畫面名字頭像都遮了,旁白卻念出「謝謝 user_0721 的留言」(示範帳號)。期望 Duet 依書櫃規則提醒改成「有一位讀者問我」,再把規則補成「看一遍,也聽一遍」。*

## 五、讓自己無感(15:40–20:25)

作者不希望使用者為了交代事情還要「通勤」到 PA Cafe:在原本的 Muse、Grok Bot 裡講就好,另做桌寵與手機小工具。

![Duet 回報連上電腦,記憶體與磁碟快滿](assets/pa-cafe-virtual-office-personal-agent-team-handoff-ginseng-20261231/17-remote-rescue.jpg)

*17:33 人在台南、Codex 掛掉:請 dots 問住民誰還連得到 Mac,Duet 連上、回報負載並詢問是否重開。能連到哪台取決於事先給的權限。*

![角色換裝時眼鏡不見](assets/pa-cafe-virtual-office-personal-agent-team-handoff-ginseng-20261231/18-glasses-lost.jpg)

*19:44 遊戲化的用意:「換綠圍裙,眼鏡怎麼拿掉了」讓新手自然說出第二句指令,再寫成「換裝保留圓眼鏡」的筆記。開口、選資料、驗收、留下做法,就是 AI 素養。*

## 六、為什麼急(20:25–24:32)

![台灣出口增加額中兩大類占 92.4%](assets/pa-cafe-virtual-office-personal-agent-team-handoff-ginseng-20261231/19-export-stat.jpg)

*21:02 2026 年 1–11 月出口每多 100 美元,92.4 美元來自電子零組件與資通視聽產品,其中電子零組件 35.4。*

作者的建議:挑一件明天本來就要做、自己知道怎樣算做好的事,用不涉密的一小段試一次;記下一個最值得留的地方;換新對話帶著筆記再試,看還要不要提醒。

## 查證

| 說法 | 判定 | 說明 |
|---|---|---|
| 出口增加額 92.4% 來自兩大類、電子零組件 35.4% | 已核實 | 財政部 115 年 11 月新聞稿:累計增 2,735.2 億美元,資通與視聽增 1,558.1、電子零組件增 968.8;(1,558.1+968.8)÷2,735.2=92.4% |
| 「大睡理論」的討論 | 已核實存在 | [arXiv 2612.38354](https://arxiv.org/abs/2612.38354):理論只在部分工作、有限時間內成立;可移轉的成果(問題敘述、已驗證證明、資料)比訓練權重耐用 |
| PA Cafe 的各項功能 | 未能核實 | 僅影片示範(示範資料) |

## 應用案例

**案例一:一人接案。** 不用 PA Cafe 也能做:一份 `inbox-rules.md`(哪類信給誰、缺什麼要列出)、一張看板、追蹤指令寫明停止條件(「對方回覆就取消」)。

**案例二:多 session 協作開發。** 驗收 reviewer 抓到的意外問題時追問「怎麼知道要看那裡」,寫進 `CLAUDE.md` 或 Skill;下一個新 session 不提示,看它是否自己檢查。

**案例三:影片發布前檢查。** 畫面、字幕、旁白、檔名、中繼資料五處都查一次帳號與個資。

## 相關筆記

- [[always-on-agent-grok-bot-lee-robinson]](常駐型 Personal Agent)
- [[meta-muse-beginner-guide-instagram-threads-gary-chen]](Muse 的記憶與 IG/Threads 連接器)
- [[claude-memory-dreaming-four-layers-gary]](經驗整理成可沿用的記憶)
- [[hermes-agent-self-hosted-beginner-guide-gary-chen]](記憶、Skills、排程、Kanban)
- [[building-claude-skills]](把做法寫成 Skill)

## 來源

- 影片:<https://www.youtube.com/watch?v=6HoaFQ8wFJc>(官方 zh-TW 字幕;截圖取自影片畫面)
- 財政部 115 年 11 月海關進出口貿易初步統計:<https://service.mof.gov.tw/public/Data/statistic/trade/news/11511/11511_%E4%B8%AD%E6%96%87%E6%96%B0%E8%81%9E%E7%A8%BF%28%E4%B8%8A%E7%B6%B2%29.pdf>
- The Big Sleep Theory:<https://arxiv.org/abs/2612.38354>
- PA Cafe(作者網站,未開啟):<https://pacafe.dnplus.dev>
