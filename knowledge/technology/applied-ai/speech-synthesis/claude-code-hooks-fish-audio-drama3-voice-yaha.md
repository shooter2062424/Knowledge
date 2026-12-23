# 讓 Claude Code 用台灣腔講話:Stop / Notification Hook 接 Fish Audio Drama 3(YAHA學堂)

> 整理自 YouTube 頻道 **YAHA學堂**〈[Fish Audio Drama 3：Claude Code 说台湾腔还会叹气！Hooks 情绪语音实战](https://www.youtube.com/watch?v=DvIrxlswkxc)〉(2026-12-18,11 分 33 秒)。
> 逐字稿:該片沒有字幕,以 CPU 版 Whisper 轉錄,非官方字幕。
> ⚠️ **贊助影片**(章節標明「赞助声明」),說明欄的 fish.audio 連結帶聯盟參數(`fpr=`),並附限時折扣。促銷內容不轉述;以下只留可遷移的做法,數字多為作者自測。
> 核實:讀 Fish Audio 官方文件與 Hugging Face model card、Claude Code hooks 文件;clone 了作者的範例庫(只讀未執行,讀完刪除)。

## 重點整理

1. 架構三塊:`CLAUDE.md` 要求每次回覆最後一行寫 `VOICE: [舞台指令] 台詞`;`Stop` 與 `Notification` hook;一支腳本把該行送 TTS 播出([1:14](https://www.youtube.com/watch?v=DvIrxlswkxc&t=64s))。
2. hook 的輸入直接帶最後一則回覆(`last_assistant_message`),不用解析 transcript 檔([2:08](https://www.youtube.com/watch?v=DvIrxlswkxc&t=118s))。
3. 舞台指令會影響它**之後**的所有內容,放句首和放句中效果不同([3:29](https://www.youtube.com/watch?v=DvIrxlswkxc&t=199s))。
4. ⚠️ 作者公開的套件**缺 hook 檔案**:倉庫裡沒有 `.claude/`,照抄跑不起來(見下)。

## 一、架構

```mermaid
flowchart LR
    R["CLAUDE.md<br/>末行寫 VOICE"] --> C["Claude Code 回覆"]
    C -->|"Stop hook"| S["speak.py 取 last_assistant_message"]
    P["權限詢問等"] -->|"Notification hook"| S
    S --> A["POST /v1/tts<br/>header model: drama-3"]
    A --> M["播放 MP3"]
    A -.->|"失敗"| F["系統內建語音"]
```

`CLAUDE.md` 的規則(取自作者倉庫,節錄):半角方括號、中文指令、1–2 句台灣口語、不念程式碼與路徑、約 15–30 字。

## 二、缺檔時怎麼自己補

作者倉庫 `claude-code-drama3-voice-kit/` 在 commit `509e057`(2026-12-22)只有 `CLAUDE.md`、`README.md`、`cart.py`、`test_cart.py`、`tag-lab.sh`。README 列的 `.claude/settings.json`、`speak.py`、`karaoke.py` **不在版本控制裡**(commit 訊息是網頁上傳,推定隱藏資料夾沒傳上去)。

依官方 hooks 文件,最小版大致如下(**本文自寫,未實跑**):

```json
{
  "hooks": {
    "Stop": [{"hooks": [{"type": "command", "command": "python \"$CLAUDE_PROJECT_DIR/.claude/hooks/speak.py\""}]}],
    "Notification": [{"matcher": "permission_prompt", "hooks": [{"type": "command", "command": "python \"$CLAUDE_PROJECT_DIR/.claude/hooks/speak.py\""}]}]
  }
}
```

`speak.py` 要做的事:從 stdin 讀 JSON → 取 `last_assistant_message` 中以 `VOICE:` 開頭的行(Notification 沒有這欄,改唸固定句)→ `POST https://api.fish.audio/v1/tts`,header 帶 `Authorization` 與 `model: drama-3`,body 給 `text`、`reference_id` → 播放 → 任何錯誤都 `exit 0`,別讓語音卡住工作。

## 三、踩坑

| 坑 | 說明 |
|---|---|
| `model` header 拼錯 | 官方文件:缺少或拼錯**不會報錯**,默默退回 `s3-pro`([3:54](https://www.youtube.com/watch?v=DvIrxlswkxc&t=224s)) |
| auto 模式聽不到求救 | 不問權限就沒有 `permission_prompt`;要用 `--permission-mode default`([4:41](https://www.youtube.com/watch?v=DvIrxlswkxc&t=271s)) |
| 權限提醒有延遲 | 官方文件:終端機裡 `permission_prompt` 要約 6 秒沒打字才觸發;要立刻觸發改用 `PermissionRequest` hook(影片沒提) |
| 首次進目錄 | 有 hooks 的目錄會跳信任確認,預設停在不信任([4:28](https://www.youtube.com/watch?v=DvIrxlswkxc&t=258s))。先讀過腳本再同意 |
| 金鑰 | 限權 key:只開 TTS、30 天、每日上限 5 美元,放 `chmod 600` 的檔案,不進 repo([2:25](https://www.youtube.com/watch?v=DvIrxlswkxc&t=135s)) |
| 隱私 | 回覆裡的內容會送到第三方;公司專案先確認能不能送 |

## 四、舞台指令

- 自然語言寫在 `[...]`,指令語言可以跟台詞不同(官方文件已載)([7:16](https://www.youtube.com/watch?v=DvIrxlswkxc&t=426s))。
- 音效與停頓寫在發生的位置,例如 `[sighs]`;只改某幾個字用成對標籤 `<whisper>…</whisper>`(官方文件,影片沒提)。
- 作者實測:`[輕聲耳語]` 放句首,前半句被壓低 5–6 dB,句號後回升;放句中則從標籤處轉耳語([6:15](https://www.youtube.com/watch?v=DvIrxlswkxc&t=365s))。每種寫法各兩次,樣本小。
- 帶時間戳的串流端點回 `audio_base64` 與 `alignment`;同一 `chunk_seq` 的 alignment 是**累積快照,要覆蓋不要附加**(官方文件,做逐字同步時必看)。

## 五、成本

官方定價 50 美元 / 百萬 UTF-8 bytes,一個漢字 3 bytes。作者六輪平均 142 bytes,約 0.0071 美元一句,一天 100 句約 0.7 美元([10:11](https://www.youtube.com/watch?v=DvIrxlswkxc&t=601s))。首包延遲中位數 0.43 秒、hook 端到端 1.3–1.7 秒(19 次呼叫,作者網路環境)。

不想付費或不想外送文字,可改用 [[edge-tts-microsoft-edge-tts]] 或本機模型(見 [[voxcpm-report]]),少掉舞台指令能力。Drama 3 有開放權重,但授權是 Fish Audio Community License,不是一般開源授權;35B 參數(每 token 啟用 3B),一般筆電跑不動。

## 應用案例

1. **長任務離開座位**:只掛 `Notification`,用固定一句提醒,完全不送回覆內容。
2. **測試紅綠燈**:`CLAUDE.md` 規定「測試失敗時指令用嘆氣、通過用鬆一口氣」,耳朵先知道結果,再切回終端看細節。
3. **同一套換 TTS**:把 `speak.py` 的 API 段換成本機引擎,hook 與 `VOICE:` 規約不變。hooks 全貌見 [[claude-code-hooks-complete-guide]]。

## 附錄:查證紀錄

| 說法 | 判定 |
|---|---|
| 方括號中文指令、跨語言導演、`drama-3` header、拼錯退回舊模型、定價 | 已核實(官方文件) |
| `Stop` 輸入含 `last_assistant_message` | 已核實(Claude Code hooks 文件) |
| 83 種以上語言 | 已核實(model card 語言清單 83 項) |
| Artificial Analysis 發音穩健度第一、93.2% | 未能核實(沒讀到原榜單) |
| 延遲、響度、分貝、1.44 秒嘆氣停頓、整期花費不到 10 美分 | 未能核實(作者自測) |
| 完整 hook 套件開源 | 需修正:倉庫缺 `.claude/` 下的檔案(2026-12-23 查) |
| 字幕還原:Face / 全線 / 九折算成-900 | Fish / 權限 / 範例的刻意 bug(推定) |

## 相關筆記

- [[claude-code-hooks-complete-guide]] — hook 事件與退出碼
- [[edge-tts-microsoft-edge-tts]] — 免費的台灣口音 TTS 替代
- [[voxcpm-report]] — 本機可跑的語音合成
- [[claude-code-2-1-335-seven-features-pitfalls-yaha]] — 同頻道:新增的 `Interrupt` hook
- [[tmux-bridge-mcp]] — 另一種讓 Agent 與你或彼此通知的做法

## 來源

- YAHA學堂〈Fish Audio Drama 3：Claude Code 说台湾腔还会叹气！〉:https://www.youtube.com/watch?v=DvIrxlswkxc
- Fish Audio,Drama 3 文件:https://docs.fish.audio/features/text-to-speech/drama-3
- Fish Audio,帶時間戳串流 API:https://docs.fish.audio/api-reference/endpoint/openapi-v1/text-to-speech-stream-with-timestamps
- Hugging Face model card:https://huggingface.co/fishaudio/drama-3
- Claude Code Docs,Hooks:https://code.claude.com/docs/en/hooks
- 作者範例庫:https://github.com/buildinpublichub/YAHAClass-Document/tree/main/claude-code-drama3-voice-kit
