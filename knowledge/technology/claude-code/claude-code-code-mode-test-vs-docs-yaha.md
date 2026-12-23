# Claude Code 的 Code Mode:讓 Claude 寫 JavaScript 呼叫工具,省了什麼、少了什麼(YAHA學堂)

> 整理自 YouTube 頻道 **YAHA學堂**〈[Claude Code 全新 Code Mode 深度实测：15 次对比测试，真正变了什么？](https://www.youtube.com/watch?v=nIR0tgu7SJY)〉(2026-12-05,11 分 26 秒)。
> 逐字稿:該片沒有字幕,以 CPU 版 Whisper 轉錄,非官方字幕。
> 揭露:說明欄沒有贊助或聯盟連結。
> 核實:讀官方 [Code Mode 文件](https://code.claude.com/docs/en/code-mode) 與 [CHANGELOG](https://code.claude.com/docs/en/changelog)(2026-12-23 抓取)。文件與功能仍在變動,影片用的是 2.1.334。

## 重點整理

1. 一般模式一次要求一個工具呼叫;Code Mode 是 Claude 寫一小段 JavaScript,一步內發起多個呼叫([0:26](https://www.youtube.com/watch?v=nIR0tgu7SJY&t=16s))。
2. 影片實測:準確率相同、速度沒變快,每次任務輸入 token 少約 31%([4:50](https://www.youtube.com/watch?v=nIR0tgu7SJY&t=280s))。
3. **省下的多是便宜的快取 token**,帳單不會等比例少 31%([6:13](https://www.youtube.com/watch?v=nIR0tgu7SJY&t=363s))。
4. 並行要在提示詞裡開口要求,否則它可能照樣排隊([7:00](https://www.youtube.com/watch?v=nIR0tgu7SJY&t=410s))。
5. auto 模式下分類器只審那段程式碼,看不到執行時才算出來的值;沙箱只管 shell 指令([8:30](https://www.youtube.com/watch?v=nIR0tgu7SJY&t=500s))。

## 一、怎麼開

```bash
CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1 claude
```

```powershell
$env:CLAUDE_CODE_EXPERIMENTAL_CODE_MODE = "1"; claude
```

- 常駐:寫進**使用者層** `~/.claude/settings.json` 的 `env`。寫在專案設定裡會被忽略,clone 來的 repo 不能替你打開。
- 條件:v2.1.323 以上的原生安裝版、互動式終端機、Opus 5.5 / Sonnet 5.5 / Haiku 5.5 / Fable 5.2 或更新模型;VS Code 面板、Desktop、雲端 session 不支援。Windows 要有 Git for Windows。雲端供應商需 v2.1.331 以上,經閘道不行。
- 按 `Ctrl+O` 展開 **Code** 列,看實際寫出的程式([3:39](https://www.youtube.com/watch?v=nIR0tgu7SJY&t=209s))。

## 二、兩個實測

**實測一:20 個服務檔,只改 timeout 大於 2000 的**([2:55](https://www.youtube.com/watch?v=nIR0tgu7SJY&t=165s))。兩種模式各跑三次都全對,剛好等於 2000 的陷阱也沒踩。差別在做法:普通模式用一條帶 `sed` 的 shell 迴圈直接覆寫,看不到逐檔 diff;Code Mode 呼叫的是編輯工具,每個檔都有 diff 卡。這是該次觀察,不是保證。

| 指標(影片數字) | 一般 | Code Mode |
|---|---|---|
| 平均耗時 | 8.1 秒 | 8.5 秒 |
| 每次任務輸入 token | 約 117,000 | 約 81,000 |
| 新 session 的 `/context` | 43.9k | 25.8k |
| 系統工具描述 | 24.1k | 12.4k |

`/context` 的差距跟裝了多少 MCP 工具有關(作者的機器有 213 個)。

**實測二:三個各固定 10 秒的檢查腳本**([6:48](https://www.youtube.com/watch?v=nIR0tgu7SJY&t=398s))。沒提並行時 Code Mode 寫成迴圈,35 秒;明講「同時並行」後改用 `Promise.all`,16 秒,而且每條指令的退出碼與錯誤都收得回來。一般模式同樣提示詞的表現不穩:有一次串行 41 秒,有一次自己拼 shell 背景加 `wait`,卻把錯誤丟進 `/dev/null`。樣本很少。

## 三、權限與限制

```mermaid
flowchart TD
    A["Claude 寫出一段 JavaScript"] --> B{"權限模式"}
    B -->|"auto / bypass"| C["分類器只審程式碼本身<br/>看不到執行時的值"]
    B -->|"Manual 等詢問模式"| D["每個該問的呼叫照樣問"]
    C --> E["deny / ask 規則與 PreToolUse hook<br/>仍以原工具名稱生效"]
    D --> E
    E --> F["沙箱只套用到 shell 指令<br/>JS 本身、檔案、網路、MCP 在沙箱外"]
```

- 絕對不能發生的事,寫成 **deny 規則或 hook**([9:22](https://www.youtube.com/watch?v=nIR0tgu7SJY&t=552s))。官方另提醒:Bash 規則比對的是指令文字,換個寫法就可能不命中,這與有沒有 Code Mode 無關;要不依賴文字的限制就用沙箱,要連 JS 與檔案操作一起隔離就用容器或 VM。
- 官方也寫:`PreToolUse` hook **沒跑完**時預期該呼叫被拒;hook 以其他方式失敗時,呼叫仍可能執行。
- 開著時不能用 Remote Control、Claude in Chrome、computer use、MCP events,也不能傳檔給 connector、搬到 Desktop 或轉背景 session([9:32](https://www.youtube.com/watch?v=nIR0tgu7SJY&t=562s))。

## 四、文件現況與影片的差異

| 影片說法 | 目前官方文件 / 日誌 |
|---|---|
| 要等結果的程式跑滿 10 分鐘強制終止([10:11](https://www.youtube.com/watch?v=nIR0tgu7SJY&t=601s)) | 需補充:只限「等待」的情況;在 auto 或 bypass 模式可讓它在背景跑,最長 2 小時 |
| 開著時 Remote Control 不能用 | 需注意:日誌較新的版本寫「Added Remote Control, `/background` and `/fork` to Code Mode」,文件的限制清單仍列不能用,兩邊對不上,以你機器上的行為為準 |
| Code Mode 開的 session 關掉後打不開 | 部分:文件仍寫拒絕恢復;日誌較新版本改成「通常永久退回一般工具」 |
| 官方沒承諾任何節省比例 | 已核實:文件沒有百分比 |

## 應用案例

1. **跨檔案的批次修改**:`CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1 claude`,提示詞寫「把 `retry` 上限改 5,只改 timeout 大於 2000 的,改完跑測試」,改完用 `Ctrl+O` 看它寫的過濾條件,邊界值(等於 2000)要自己核對。
2. **三個互不依賴的檢查**:提示詞明講「lint、typecheck、build **同時並行**,分別回報退出碼」。
3. **先算你自己的帳**:開、關各開一個新 session 打 `/context`,差距不到幾千 token 就不必為它放棄 Remote Control。

相關省 token 思路見 [[claude-model-vs-effort-diagonal-fable-low-sonnet-max-agent-alchemist]]。

## 附錄:查證紀錄

| 說法 | 判定 |
|---|---|
| 11-12 的 2.1.323 首次推出 | 已核實(CHANGELOG) |
| 版本、模型、終端機限定;專案設定無效 | 已核實(文件) |
| auto 模式只審程式碼;沙箱只蓋 shell 指令 | 已核實(文件) |
| 31%、8.5 對 8.1 秒、35 對 16 秒 | 未能核實(作者小樣本實測) |
| 外面流傳的「省 37%」非官方 | 文件查無此數字;出處未追 |

## 相關筆記

- [[claude-code-2-1-335-seven-features-pitfalls-yaha]] — 同頻道:2.1.333–339 更新與避坑
- [[claude-code-hooks-complete-guide]] — 用 hook 擋住不能發生的事
- [[claude-model-vs-effort-diagonal-fable-low-sonnet-max-agent-alchemist]] — 另一個省用量的旋鈕
- [[agent-swarm-four-layers-loop-swarm-memory-hillclimbing-gdymind]] — 用程式編排工具呼叫的脈絡
- [[claude-code-advanced-configs-context-and-interruptions-yaha]] — context 與中斷設定

## 來源

- YAHA學堂〈Claude Code 全新 Code Mode 深度实测〉:https://www.youtube.com/watch?v=nIR0tgu7SJY
- Claude Code Docs,Code Mode:https://code.claude.com/docs/en/code-mode
- Claude Code Docs,Changelog:https://code.claude.com/docs/en/changelog
