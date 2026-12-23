# Windows 11 會記錄你用過哪些 AI 編程工具:MissionControlAggregator 逆向分析(Why QQ)

> **來源影片:** Why QQ(為什麼叫 QQ)〈[Windows 11 连你用哪个 AI 编程工具都知道?11月19日](https://www.youtube.com/watch?v=S5Id5q2dz8k)〉,10:09,2026-11-19。逐字稿用 YouTube 簡體字幕(帶時間),全程已讀;時間點連結提前 10 秒。
> **立場:** 無業配;片尾求一鍵三連。
> **一手來源:** 研究者 Xusheng Li 的原文〈Windows 11 Is Collecting Data on Which Coding Agents and Developer Tools You Use〉(2026-11-16),已讀。這是單一研究者的逆向結果,**我沒有在自己機器上重現**,也沒找到微軟的回應。

## 重點整理

- `MissionControlAggregator.dll`(由 DiagTrack 服務的子行程 `AggregatorHost.exe` 載入)會依執行檔名稱辨識 coding agent 與開發工具,彙整成 bitmap 上報。
- 送出的是「**哪些類別的工具出現過**」,研究者在報告中沒看到 prompt 或原始碼。講成「微軟在偷你的程式碼」超出證據。
- 該事件標記 `"privacy": {"isRequired": false}`,屬**選用診斷資料**;研究者的乾淨安裝(Windows 11 Home ARM64、美國地區)預設是開啟的。
- 想不送:設定 → 隱私權與安全性 → 診斷與意見反應 → 關閉「傳送選用診斷資料」。

## 1. 資料怎麼走

```mermaid
flowchart TD
    A["ETW 事件<br/>AppStateChangeSummary<br/>AppInteractivitySummary<br/>WSL Lxss Exec"] --> B["MissionControlAggregator.dll<br/>依執行檔名比對"]
    B --> C["位元集合 ReportCohorts 12-4-5<br/>12 類工具、4 種 CLI agent、5 種桌面 agent"]
    C --> D["事件 Segments.SubCohorts<br/>privacy.isRequired 為 false"]
    D --> E{"選用診斷資料開啟?"}
    E -->|"是"| F["DiagTrack 上傳佇列<br/>EventStore.db"]
    E -->|"否"| G["不以選用資料傳送"]
```

圖中 E 到 F 是研究者在美國預設安裝上看到的行為;其他地區未測。

## 2. 被比對的名稱(原文)

| 類別 | 名稱 |
|---|---|
| CLI agent | `copilot.exe`、`claude.exe`、`codex.exe`、`agy.exe`,WSL 路徑另比對無副檔名版本 |
| 桌面 agent | `github.exe`、`claude.exe`、`codex.exe`、`cursor.exe`、`antigravity.exe` |
| 開發工具 | `node.exe`、`python.exe`、`dotnet.exe`、`gcc.exe`、`clang.exe`、`gdb.exe`、`javac.exe`、`devenv.exe`、`code.exe` 等,歸成較大類別 |

- 部分槽位會驗證發行者(Node.js、Python、.NET、Visual Studio);GCC、Clang、除錯器這組在分析的路徑上**不驗發行者**。
- 功能旗標 `CLICodingAgentUsage`(ID 62580080)在研究者的測試機上已由服務端實驗啟用([1:13](https://www.youtube.com/watch?v=S5Id5q2dz8k&t=63s))。
- 測試版本:Windows 11 26200.9974,DLL 10.0.26100.9818。其他版本與版別未必相同。

## 3. 研究者怎麼驗證

1. 靜態分析找到字串與比對邏輯([0:39](https://www.youtube.com/watch?v=S5Id5q2dz8k&t=29s))。
2. 把 `cmd.exe` 改名成 `codex.exe` 執行,只靠檔名就被當成 Codex,CLI 位元被設為 4(1 左移 2 位)([4:34](https://www.youtube.com/watch?v=S5Id5q2dz8k&t=264s))。
3. 暫時改寫已保存的回報時間窗起點,強迫立即產生報告([4:54](https://www.youtube.com/watch?v=S5Id5q2dz8k&t=284s))。
4. 同法把 `cmd.exe` 改名 `gcc.exe`,開發工具位元也被置位([5:35](https://www.youtube.com/watch?v=S5Id5q2dz8k&t=325s))。
5. 查 DiagTrack 的 `EventStore.db` 中 `AsimovEvents` 表,確認事件已排入上傳佇列([6:08](https://www.youtube.com/watch?v=S5Id5q2dz8k&t=358s))。

## 4. 解讀邊界

- 原文指出來源事件裡的執行時間、前景焦點時間、互動次數、資源用量看起來在彙整時被丟掉;報告時間戳是收集窗口,不是各工具使用時長。
- 只驗證「進了上傳佇列」,且只在美國預設值上驗證。
- 研究結論建立在字串、程式碼與測試執行的推論上,不是微軟的文件說明。
- Required(必要)診斷資料仍然存在,關掉選用資料不等於完全不傳([9:02](https://www.youtube.com/watch?v=S5Id5q2dz8k&t=532s))。

## 應用案例

- **個人開發機自查:** 開「設定 → 隱私權與安全性 → 診斷與意見反應」看選用診斷資料開關;想確認送了什麼,可用同頁的「檢視診斷資料」工具。
- **公司裝置政策:** 若對外不能透露使用哪些 AI 工具(合約或客戶要求),由 IT 用群組原則或 MDM 統一把診斷資料層級設為必要,並納入新機映像,不要靠使用者自己關。
- **自己寫遙測時的借鏡:** 只回傳類別位元、標明必要或選用、讓使用者可查可關,比回傳原始程序清單安全;但「類別位元」仍是使用者畫像,隱私聲明要寫出實際粒度。
- **比對名稱的盲點:** 只用檔名比對容易誤判(改名的 `cmd.exe` 就被算進去),做盤點或稽核工具時要加發行者簽章或雜湊。

## 附錄:查證紀錄

| 影片說法 | 判定 |
|---|---|
| DLL 名稱、比對的執行檔、feature ID、事件流、事件名稱、isRequired 為 false、預設值、上傳佇列、改名實驗 | 已核實(研究者原文) |
| 沒看到 prompt 與原始碼 | 已核實為「原文如此陳述」;是否永遠不會,未能核實 |
| 微軟官方文件說明 ETW 與選用診斷資料 | 本次未另讀微軟文件,未能核實 |
| 影響所有 Windows 11 使用者 | 未能核實;原文僅限其測試環境,影片也有提醒([4:16](https://www.youtube.com/watch?v=S5Id5q2dz8k&t=246s)) |

## 相關筆記

- [[claude-code-dont-ask-again-secrets-leak-checklist-why-qq]] — AI 編程工具帶來的另一類資料外流風險與排查清單
- [[tailworm-tailscale-ssh-ai-coding-agent-boundary]] — coding agent 與作業系統邊界的安全問題
- [[opencode-console-breach-guardrail-asymmetry]] — 開發工具服務端資料與護欄案例
- [[claude-text-watermark-remover-repo-check-yaha]] — 同樣用「讀程式確認實際行為」的查證方式

## 來源

- 影片:https://www.youtube.com/watch?v=S5Id5q2dz8k (Why QQ,2026-11-19)
- Xusheng Li 原文:https://xusheng.dev/posts/windows-coding-agent-telemetry/
