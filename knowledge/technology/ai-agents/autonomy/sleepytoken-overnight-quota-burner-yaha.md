# 睡覺時燒掉快過期的額度:sleepytoken 實測與原始碼核實(YAHA學堂)

> 整理自 YouTube 頻道 **YAHA學堂**〈[睡覺時讓 AI 上班！sleepytoken 用掉快過期的 Claude 額度](https://www.youtube.com/watch?v=-WVNwcl1wRM)〉(2026-12-19,6 分 49 秒)。
> 逐字稿:該片沒有字幕,以 CPU 版 Whisper 轉錄,非官方字幕,可能有聽寫誤差。
> 揭露:說明欄**沒有贊助或聯盟連結**;介紹的是第三方開源工具(MIT)。
> 核實:另 `git clone` 了 [erkamyaman/sleepytoken](https://github.com/erkamyaman/sleepytoken)(`main` 為 2026-12-21 的 `1633f1a`,並比對 `v1.1.0` 標籤),只讀未執行,讀完已刪除。

## 重點整理

1. 它做的事:掃你的筆記、TODO 與各家 Agent 的舊對話,挑出沒做的想法,在你睡覺時叫本機已登入的 Claude Code、Codex 等去做,早上給 `REPORT.md`([0:00](https://www.youtube.com/watch?v=-WVNwcl1wRM&t=0s))。
2. 先看**猜測清單**,再看程式碼:沒有人回答 Agent 的提問,找不到依據的決定都標成猜測([3:56](https://www.youtube.com/watch?v=-WVNwcl1wRM&t=226s))。
3. 影片實測一輪:14 分 17 秒做完兩個小工具、73 條測試通過、28 處猜測([3:49](https://www.youtube.com/watch?v=-WVNwcl1wRM&t=219s))。這是作者單次自述。
4. **權限要當成幾乎沒有防護**:`git push` 的封鎖只比對指令開頭,`git -C . push` 就繞過([5:28](https://www.youtube.com/watch?v=-WVNwcl1wRM&t=318s))。
5. 重置前沒用完的額度本來會清零,拿來消化業餘點子划算;正式專案不要這樣跑([6:22](https://www.youtube.com/watch?v=-WVNwcl1wRM&t=372s))。

## 一、流程

```mermaid
flowchart LR
    A["Mine<br/>讀筆記與舊對話"] --> B["Pick<br/>Agent 選今晚任務"]
    B --> C["Grill<br/>自問自答寫 SPEC.md"]
    C --> D["Build<br/>寫程式並定期 commit"]
    D --> E["REPORT.md<br/>猜測清單排最前"]
```

- 一個 Agent 撞到額度上限時,別的 Agent 接手,窗口重置後再回來([1:08](https://www.youtube.com/watch?v=-WVNwcl1wRM&t=58s))。
- 能回報剩餘百分比的是 Codex(與 Antigravity CLI);Claude Code 只能跑到它喊停([1:43](https://www.youtube.com/watch?v=-WVNwcl1wRM&t=93s))。README 的對照表寫 Claude 讀的是 session log 裡的限制訊息與重置時間。
- 預設讀最近 21 天的對話、筆記與 TODO 註解,還有 GitHub issues 等([1:58](https://www.youtube.com/watch?v=-WVNwcl1wRM&t=108s))。
- grill 步驟沿用 [[matt-pocock-skills-teardown|Matt Pocock]] 的 `grill-me` 做法,差別是沒人醒著,由 Agent 自己回答。

## 二、第一晚怎麼設(影片做法)

```bash
npm install -g sleepytoken     # 或 brew install sleepytoken
sleepytoken status             # 找到哪些 agent
sleepytoken init               # 產生設定,限定只讀一個測試筆記目錄
sleepytoken config             # 確認設定生效
sleepytoken ideas              # 預覽挑選 agent 會收到什麼(尚未送給 AI)
sleepytoken run --dry-run
sleepytoken run --agents claude --for 25m --max-tasks 2
sleepytoken report
sleepytoken replay
```

- 測試目錄放兩個未完成想法、一個已打勾、一條帶**假**金鑰與假信箱的待辦;`ideas` 會把金鑰信箱遮掉、打勾的濾掉([2:08](https://www.youtube.com/watch?v=-WVNwcl1wRM&t=118s))。
- 作者看到的小坑:同一想法措辭略不同會列兩次;`pin` 改一個字母大小寫會排進佇列兩次;1.1.0 的 `--dry-run` 沒列出置頂任務([2:45](https://www.youtube.com/watch?v=-WVNwcl1wRM&t=155s)、[2:57](https://www.youtube.com/watch?v=-WVNwcl1wRM&t=167s)、[3:07](https://www.youtube.com/watch?v=-WVNwcl1wRM&t=177s))。未重現。
- 沒工作可做就提早收工,不會硬撐到起床時間([3:52](https://www.youtube.com/watch?v=-WVNwcl1wRM&t=222s))。

## 三、安全邊界(這節最重要)

| Agent | 工具層實際封鎖(`main` 版 README) |
|---|---|
| Claude Code | `Bash` 全開,只擋 `git push`、`gh`、`npm publish`、`cargo publish` 開頭的指令 |
| Antigravity CLI | 終端沙箱,擋同四類 |
| Codex | `workspace-write` 沙箱但**開著網路**,送出的請求不擋 |
| Copilot | 工具全開,擋同四類 |
| Gemini、Qwen、Cursor、Amp、Aider 等 | **完全沒有封鎖**,只靠提示詞 |

- `pnpm publish`、`yarn publish`、`curl` POST 都不在清單上。
- **選題 Agent 的權限,版本之間有落差**:影片說「README 寫唯讀,1.1.0 實際給完整權限」([5:52](https://www.youtube.com/watch?v=-WVNwcl1wRM&t=342s))。查證結果:
  - `v1.1.0` 的 `night.rs` 中 `pick()` 直接用該 Agent 的工作指令,也就是**完整權限**。影片說法成立。
  - 「The picker only reads」那段在 `main` 的 README,修正列在 `CHANGELOG` 的 **Unreleased**。`v1.1.0` 的 README 沒有這句。也就是說 2026-12-21 時修好了但**還沒發版**,裝套件的人拿到的仍是舊行為。
- 風險情境:選題者會讀 GitHub issues,issue 是陌生人能寫的文字,等於把提示注入的入口接到一個有 shell 的 Agent。

**三條底線**([6:08](https://www.youtube.com/watch?v=-WVNwcl1wRM&t=358s)):關掉按量付費的超額用量(Extra Usage);前幾晚只給一個筆記目錄、一個 Agent;只在沒有敏感機密、壞掉也丟得起的環境跑。

我的補充:要真正的隔離,放容器或 VM,不要靠指令字串黑名單。理由見 [[claude-code-code-mode-test-vs-docs-yaha]] 裡官方對 Bash 規則的說明。

## 應用案例

1. **消化週末沒做的小工具**:筆記裡有「番茄鐘 CLI」「帳單 CSV 統計」兩條,週重置前一晚,在專用目錄、乾淨帳號的 VM 裡跑 `--max-tasks 2`;早上只看猜測清單,不合意整個資料夾刪掉,想續做就 `sleepytoken pin "continue <資料夾>"`。
2. **只借方法不裝工具**:自己寫一條排程 prompt,要求「每個沒有依據的決定標 `guess`,報告把猜測排最前」。這對任何無人值守任務都適用,延伸見 [[pstack-poteto-mode-cursor-plugin]] 與 [[orca-bots-how-many-bots-to-build-ai-suifeng]] 的夜班實測。

## 附錄:查證紀錄

| 說法 | 判定 |
|---|---|
| MIT、不需額外 API key,用本機已登入的 Agent | 已核實(`LICENSE`、README) |
| `git -C . push` 繞過封鎖 | 已核實:`main` README 明寫;影片另在臨時 repo 連測 5 次(未重現) |
| 明確擋下的只有四條指令 | 已核實(`src/agents.rs` 的 `--disallowedTools`) |
| Gemini、Cursor、Amp 等沒有任何封鎖 | 已核實(README、`src/agents.rs`) |
| 1.1.0 選題 Agent 權限完整 | 已核實;需補充:`main` 已修、未發版 |
| 建立 9 天 2,050 stars(12-17) | 倉庫建立日 2026-12-08 已核實;當時星數未能核實(2026-12-23 查得 2,546) |
| 14 分 17 秒、73 條測試、28 處猜測 | 未能核實(作者單次實測) |
| 字幕還原:Cloud / Code X / 拼置頂 / Saxons.txt | 推定為 Claude / Codex / `pin` 置頂 / `sessions.txt` |

## 相關筆記

- [[pstack-poteto-mode-cursor-plugin]] — 長時間自主執行的驗證與回報紀律
- [[orca-bots-how-many-bots-to-build-ai-suifeng]] — 另一套無人值守夜班的實測與踩坑
- [[matt-pocock-skills-teardown]] — `grill-me` 的出處
- [[claude-code-hooks-complete-guide]] — 想真正擋住指令要靠 hook 與 deny 規則
- [[claude-code-code-mode-test-vs-docs-yaha]] — 同頻道:權限規則與沙箱的邊界

## 來源

- YAHA學堂〈睡覺時讓 AI 上班！sleepytoken 用掉快過期的 Claude 額度〉:https://www.youtube.com/watch?v=-WVNwcl1wRM
- erkamyaman/sleepytoken(`README.md`、`CHANGELOG.md`、`src/agents.rs`、`src/night.rs`、`v1.1.0` 標籤):https://github.com/erkamyaman/sleepytoken
