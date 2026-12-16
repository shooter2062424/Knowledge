# T3 Code 多機工作流:把 agent 丟給 Mac mini 與雲端,手機只負責批准(Agent 煉金術士)

> 影片:[家裡 Mac mini、雲端伺服器、手機:T3 Code 的多機工作流](https://youtu.be/f4gCe5wY-d0)|頻道:Agent 煉金術士|2026-11-28|9:04(官方 zh 字幕,帶時間)
> 核實:clone `pingdotgg/t3code`(2026-11-28 提交)讀 `docs/user/` 的 FAQ、遠端存取、遙測、權限模式、子代理、worktree 文件。影片說明欄只列兩個來源(GitHub 與 Theo 發表影片),**Theo 影片未讀**。

## TL;DR

- T3 Code 是 **agent 控制台,不是 agent**:接 Claude Code、Codex、Cursor 等,免費、MIT([0:50 起](https://youtu.be/f4gCe5wY-d0?t=40))。已核實,README 與 FAQ 列出 Claude Code、Codex、Cursor、Grok Build、OpenCode、Antigravity、Kiro、Pi、Muse Code、fx 加任何 ACP agent。
- 核心想法:**做事的機器**(Mac mini、雲端、舊筆電)與**下指令的裝置**(手機、筆電)分開。
- 三個功能:**負載平衡**(自動挑較空的機器)、**跨機器委派**(Linux 伺服器借 Mac 的 iOS 模擬器)、**手機遙控**。
- 代價:機器要開著、各 agent 自付訂閱、委派仍是 beta、有預設開啟的使用資料回傳。

## 1. 架構:App 與伺服器分兩半

```mermaid
flowchart LR
    P["手機 App<br/>批准 / 看進度 / 合併 PR"] --> C["T3 Connect<br/>Cloudflare 通道"]
    L["筆電 App<br/>下指令"] --> C
    C --> M["Mac mini<br/>iOS 模擬器"]
    C --> S["雲端伺服器<br/>24 小時開著"]
    S -- "delegate_task" --> M
```

- 伺服器裝在哪台,agent 就在哪台跑([2:56 起](https://youtu.be/f4gCe5wY-d0?t=166))。官方 FAQ 同意:「Run `t3 up` on any box and drive it from anywhere」。
- 影片說 Theo 的 prompt「不到 5% 在筆電上跑」([0:20 起](https://youtu.be/f4gCe5wY-d0?t=10)),影片稱出自官方 FAQ。**我讀現行 FAQ 找不到這句,未能核實**。
- 影片說 FAQ 提到一位使用者清出 500 GB worktree([1:58 起](https://youtu.be/f4gCe5wY-d0?t=108))。現行 FAQ 只有「Worktrees are eating my disk」與清理步驟,**未見 500 GB,未能核實**。

## 2. 三個功能(對照文件)

| 功能 | 影片說法 | 文件核實 |
|---|---|---|
| 負載平衡 [3:30 起](https://youtu.be/f4gCe5wY-d0?t=200) | 看 CPU 與記憶體餘力,預設關,每台可設偏好,只管新任務 | ✅ 設定位置 Settings → Environments → Load balancing(per client),四檔 Prefer / Normal / Less often / Manual only,作用於「新 thread」。**「看 CPU 與記憶體」文件未寫判斷依據,未能核實** |
| 跨機器委派 [4:11 起](https://youtu.be/f4gCe5wY-d0?t=241) | beta,兩台都要開實驗功能 | ✅ Settings → Labs → Linked environments 兩台都開;連結預設單向、30 天無活動過期;`delegate_task` 可指定連結機器,跑完喚醒父 thread;被委派 agent 權限不超過連結權限 |
| 手機遙控 [4:54 起](https://youtu.be/f4gCe5wY-d0?t=284) | 手機是遙控器,iOS/iPad/Android/網頁 | ✅ FAQ:手機是遙控器,主機要保持開機;可批准、看 PR、轉向 thread |
| T3 Connect [5:42 起](https://youtu.be/f4gCe5wY-d0?t=332) | 程式碼直送 AI 公司,不經 T3;連線走 Cloudflare;免費三台 | ✅ FAQ 同;免費 3 台,綁 T3 Chat Pro 升 10 台、Premier 100 台(影片沒提) |

## 3. 一天的流程(影片情境,非實測)

早上筆電開五個任務,負載平衡分三個給 Mac mini、兩個給雲端;通勤手機批准一個指令;中午雲端任務把「iOS 截圖」委派給 Mac mini;下午手機看 diff 後合併 PR([6:02–6:59](https://youtu.be/f4gCe5wY-d0?t=352))。這是示範情境,不是 Theo 實測數據。

## 4. 代價與風險

- 機器常開、電費與雲端月費、各 agent 訂閱自付、不支援本地模型([7:02 起](https://youtu.be/f4gCe5wY-d0?t=412))。FAQ 已核實:「Does T3 Code support local models? No.」
- **使用資料回傳**([7:32 起](https://youtu.be/f4gCe5wY-d0?t=442)):`telemetry.md` 說傳 provider、模型、推理強度、權限模式、結果、時長、token 數,不含 prompt、回覆、檔案或憑證;關閉用 `DO_NOT_TRACK=1` 或 `T3CODE_TELEMETRY_ENABLED=false`,且 `DO_NOT_TRACK=1` 優先。✅ 與影片一致。文件另寫 CI 環境預設關閉(影片沒提)。
- **影片說「官網六月刪掉『除非自己打開不會回傳』」「十一月底有人發現讀 Claude Code 與 Codex 登入檔、轉成帳號代碼送出,隔天版本移除」**:我只 clone 到最新一個提交,看不到歷史;網址也沒給 issue。**兩項皆未能核實**。現行文件寫的是「hashed random install ID(登入 T3 Connect 時加雜湊帳號 ID)」,沒有提到 agent 登入檔。
- **Auto 模式 `git push` 可能被直接放行的未修 issue**([8:14 起](https://youtu.be/f4gCe5wY-d0?t=484)):我用 `gh search` 搜兩組關鍵字都沒找到,**未能核實**。文件的 `permission-modes.md` 寫 Auto 是「用 provider 的自動審查批准例行動作、風險動作才問」,所以是否放行取決於各 provider 的審查。建議照影片做法:權限先收緊。

## 應用案例

- **一人同時跑多個長任務**:在筆電下指令,iOS 專案交給 Mac mini,其餘丟雲端;筆電蓋上也不中斷。
- **Linux 開發機要驗證 iOS 畫面**:用 `delegate_task` 把「在模擬器截圖」交給 Mac mini,不必自己遠端登入。
- **成本控管**:先關負載平衡、手動指定機器,看用量穩定再打開。

## 相關筆記

- [[chenxing-github-top5-2026-11-14-graphify-hallmark-anthropic-skills-pocock-t3code]]:同工具週報版,有星數與 README 核對
- [[ai-orchestrators-32-tools-seven-dimensions]]:控制台類工具的比較
- [[cross-model-review-claude-codex-harness]]:多 agent、多 worktree 的審查流程
- [[all-code-is-slop-lauren-tan-deterministic-checks-agent-alchemist]]:agent 越多越需要確定性檢查
- [[ambitious-prompt-then-measuring-ruler-tobi-lutke-10x-agent-alchemist]]:Theo 用 T3 Code 跑 10 倍速度 prompt 的實際 PR 與數字核實

## 來源

- 影片:[https://youtu.be/f4gCe5wY-d0](https://youtu.be/f4gCe5wY-d0)(Agent 煉金術士,2026-11-28,官方 zh 字幕,帶時間)
- [T3 Code GitHub](https://github.com/pingdotgg/t3code)(clone 讀 `docs/user/faq.md`、`remote-access.md`、`telemetry.md`、`permission-modes.md`、`subagents.md`、`project-settings.md`)
- 說明欄另列 Theo〈T3 Code〉發表影片 https://www.youtube.com/watch?v=hDn8-fK3XaU(**未讀**)
- 本片結尾為頻道自我介紹,無業配。
