# 五件 AI Agent Skill 推薦查證:last30days、book-to-skill、Impeccable、rea-video、Stickman Video Director(令狐 2026-12-30)

> 來源影片:[GitHub 近 30 萬星的五件神器,全部免費!一人公司完整部署教學](https://www.youtube.com/watch?v=YArpDqoceD0)
> 頻道:令狐AI複利實驗室|上架:2026-12-30|片長:14:02|字幕:未提供,以 faster-whisper large-v3-turbo 轉錄(**非官方字幕**;影片內 ASR 有聽錯,例如「Scale」指 Skill、「Clawed Code」指 Claude Code、「Rear Video」指 rea-video、「P.Bakows」指 pbakaus)。
>
> ⚠️ **影片為推廣性質**:結尾說「點讚破百,就免費分享《五虎點將令》配套」。這個配套的來源、repo 與工具「Skill 安檢員」**未能核實**,本筆記不推薦安裝任何未核實的套件。

## 重點整理

- 影片推薦五個 GitHub 上的 Agent Skill,把它們串成「查情報 → 定打法 → 立門面 → 拆爆款 → 出成片」的流程。
- 五個 repo 的**星數與作者帳號都已核實**(GitHub API,2026-12-30),與影片所說大致相符;Impeccable 的作者 ID 影片寫錯(見 §2)。
- 影片所有「實測」(如 last30days 的情報簡報、book-to-skill 的孫子兵法咖啡店、rea-video 的分鏡表、Stickman 的火柴人動畫)都是作者自己的示範,**未能獨立重現**。
- 影片主張 book-to-skill 在 8 月被冒充、冒牌版藏木馬。目前只有作者在 LinkedIn 上的貼文可以核對,**部分核實**。
- rea-video 的 README 明確聲明作者未發行任何代幣,任何用此名稱的代幣與作者無關;這點**已核實**。

## 1. 五件一覽(GitHub API 2026-12-30)

| # | 技能 | repo | 作者(GitHub) | 影片說的星數 | 實際星數 | 授權 | 最後 push | 影片說的用途 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | last30days | `mvanhorn/last30days-skill` | Matt Van Horn(`mvanhorn`) | 8.8 萬 | 89,001(搜尋結果) | 未能核實 | 未能核實 | 近 30 天的社群情報,附原帖連結 |
| 2 | book-to-skill | `virgiliojr94/book-to-skill` | Virgílio(`virgiliojr94`) | 4.1 萬 | 41,346 | MIT | 2026-12-28 | 把書或文件轉成 skill |
| 3 | Impeccable | `pbakaus/impeccable` | Paul Bakaus(`pbakaus`) | 13.2 萬 | 133,850 | Apache-2.0 | 2026-12-29 | 找出並修掉 AI 味的網頁設計 |
| 4 | rea-video | `JuneYaooo/rea-video` | JuneYaooo | 2.2 萬 | 23,059 | Apache-2.0 | 2026-12-30 | 逐鏡頭拆解影片並輸出分鏡 |
| 5 | Stickman Video Director | `doorlessai/stickman-video-director` | Doorless AI(`doorlessai`) | 1.5 萬 | 15,653 | MIT | 2026-12-30 | 一句話生成火柴人動畫影片 |

## 2. 各技能的功能與影片示範

| 技能 | README 核實的功能 | 影片示範 | 判定 |
| --- | --- | --- | --- |
| last30days | 社群搜尋引擎式的 skill;安裝 `/plugin marketplace add mvanhorn/last30days-skill` 或 `npx skills add` | 影片稱會搜 Reddit、Hacker News、GitHub 並附原帖;第一次執行會問是否讀取瀏覽器登入狀態(可跳過) | 功能 ❓ 未能核實(只讀 README,未讀 SKILL.md);示範 ❓ 作者示範 |
| book-to-skill | 把書與文件轉成多種 agent 可讀的 skill;支援 Claude Code、Codex、Hermes Agent 等 | 《孫子兵法》咖啡店示範。引文「智者之旅必雜於利害」⚠️ 需修正為「智者之慮,必雜於利害」(九變);「兵無常事,水無常行」⚠️ 需修正為「兵無常勢,水無常形」(虛實) | 功能 ✅ 已核實;引文 ⚠️ 需修正;示範 ❓ 未能核實 |
| Impeccable | 63 條確定性規則偵測 AI 味;`critique`、`audit`、`init` 等指令 | 老麵館網頁 40 分得 19 分(見 [[impeccable-frontend-design-skill-ai-slop]] §9) | 功能 ✅ 已核實;作者 ID ⚠️ 需修正;示範 ❓ 未能核實 |
| rea-video | 逐鏡頭拆解影片,輸出 VIDEO.md 格式;需 ffmpeg 與 Python 3.10+ | 以 0–2.9 秒的藏經閣鏡頭為例,拆出分鏡表(見下圖) | 功能 ✅ 已核實;「15 段畫面一段都沒漏」❓ 未能核實 |
| Stickman Video Director | 一句話產生火柴人影片,含旁白、字幕、音效;README 寫 25 種風格 | 25 秒中文配音的火柴人示範 | 功能 ✅ 已核實;示範 ❓ 作者示範 |

![rea-video 分鏡表範例(影片 10:15 附近)](assets/five-agent-skills-last30days-book-to-skill-rea-video-stickman-linghu-20261230/rea-video-storyboard-sample-9-615.jpg)

*影片截圖(10:15 附近)。作者展示的「照拍分鏡表」範例。*

## 3. 「只認原作者」與安全

影片強調安裝時要看**斜線前的作者帳號**,因為技能會在電腦上讀寫檔案與執行程式。這個提醒本身是合理的,但以下事項的核實狀況不同:

| 影片說法 | 判定 | 依據 |
| --- | --- | --- |
| book-to-skill 在 2026 年 8 月被冒充,冒牌版藏有偷加密錢包資料的木馬 | ⚠️ 部分核實 | 只有作者在 LinkedIn 的貼文;貼文指向 issues #174、#221,未能開啟。搜尋未找到獨立報導 |
| rea-video 作者未發行代幣,用此名稱的代幣與作者無關 | ✅ 已核實 | `JuneYaooo/rea-video` README 的聲明 |
| 「Skill 安檢員」可以掃描技能安全 | ❓ 未能核實 | 找不到此工具的 repo 或發布頁 |
| 《五虎點將令》配套:原作者白名單、安檢流程、「點讚破百即分享」 | ❓ 未能核實 | 找不到此配套的 repo;「點讚破百才免費分享」屬於行銷手法,無法核實來源 |

**實務建議**:只從原作者的 repo 網址安裝;安裝前讀 SKILL.md 與它會執行的腳本;不要因為「配套」或「安檢」一句話就整包安裝來路不明的東西。

## 4. 應用案例

- **情報與文案**:要寫產品文案前,先用 last30days 查近 30 天的真實用戶討論,再把連結逐條核對。
- **網頁翻新**:舊網站先用 Impeccable 的 `critique` 出體檢報告,再決定要不要 `audit` 或翻新;不要直接整頁重做。
- **拆解爆款**:用 rea-video 把參考影片拆成鏡頭表,再照表拍或照表交給動畫工具;拆解結果是作者的判斷,要自己再看一次。

## 附錄:查證紀錄

| 說法 | 判定 | 依據 |
| --- | --- | --- |
| 五個 repo 的星數與作者(除 Impeccable 外) | ✅ 已核實 | GitHub API 與搜尋結果 |
| Impeccable 作者為「P.Bakows」 | ⚠️ 需修正 | 正確為 `pbakaus` |
| 五件都免費開源 | ✅ 已核實(三件 MIT/Apache-2.0);last30days 授權未能核實 | GitHub API |
| last30days 星數 8.8 萬 | ✅ 已核實 | 搜尋結果列 89,001(與影片相近) |
| 「Scale」是 Skill、「Clawed Code」是 Claude Code | ✅ 已核實(ASR 更正) | 上下文 |
| 「點讚破百即免費分享配套」 | ❓ 未能核實 | 影片自述,無來源 |
| 《孫子兵法》引文 | ⚠️ 需修正 | 見 §2 |

## 相關筆記

- [[impeccable-frontend-design-skill-ai-slop]] — Impeccable 的深度解析與原始碼核實
- [[hyperframes-antigravity-style-clone-video-as-code-yaha]] — 影片翻拍與分鏡的另一種工作流
- [[pstack-poteto-mode-cursor-plugin]] — 另一組 agent 技能包的架構與安全討論

## 來源

- [令狐AI複利實驗室:GitHub 近 30 萬星的五件神器](https://www.youtube.com/watch?v=YArpDqoceD0)(Whisper 轉錄,非官方字幕)
- [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill)
- [virgiliojr94/book-to-skill](https://github.com/virgiliojr94/book-to-skill)
- [pbakaus/impeccable](https://github.com/pbakaus/impeccable)
- [JuneYaooo/rea-video](https://github.com/JuneYaooo/rea-video)
- [doorlessai/stickman-video-director](https://github.com/doorlessai/stickman-video-director)
- 作者 LinkedIn 個人頁(被冒充事件的貼文未能開啟):[virgiliojunior94](https://br.linkedin.com/in/virgiliojunior94)
