# 第 140 期:MAGI-2 Preview、Claude-BugHunter、ffmpeg-skill、Ghost Downloader 3 與 PaperOrchestra

> GitHub 一週熱點第 140 期(2026/11/28 發布,約 7:50)。影片標題「视频模型的 deepseek 时刻,是吹的吗?」。本期五個專案:
>
> - **MAGI-2 Preview**(Sand AI):統一音視頻生成模型,Apache-2.0。
> - **Claude-BugHunter**:給 Claude Code 的安全研究技能包。
> - **ffmpeg-skill**:把 FFmpeg 包成 agent 工具與 MCP 的剪片技能。
> - **Ghost Downloader 3**:跨平台下載器,GPL-3.0,README 有贊助商廣告。
> - **PaperOrchestra**(Google Cloud AI Research):多 agent 論文寫作框架,Apache-2.0。
>
> 逐字稿:該片無字幕,以 CPU 版 faster-whisper `large-v3-turbo` 轉錄(222 段),非官方字幕;時間點取自帶時間逐字稿。**Whisper 把片頭期數聽成「147」(標題為 140 期)**,另有「Magic 2 / Major 2」=MAGI-2、「Cloud Code」=Claude Code、「Cdance 2.5」=Seedance 2.5、「FMPEG」=FFmpeg,專案名一律依說明欄與 repo。
> ⚠️ 立場:說明欄無業配。片尾兩份報告(GEO 市場、AI 出海)是頻道的資料包,**無連結,未讀**。

---

## 本期速覽

```mermaid
flowchart TD
    W["第 140 期"] --> A["MAGI-2 Preview<br/>便宜的視頻模型"]
    W --> B["Claude-BugHunter<br/>85 個安全技能"]
    W --> C["ffmpeg-skill<br/>agent 剪片加審查頁"]
    W --> D["Ghost Downloader 3<br/>多協定下載器"]
    W --> E["PaperOrchestra<br/>多 agent 寫論文"]
```

## 1. MAGI-2 Preview:「視頻模型的 DeepSeek 時刻」?([0:18 起](https://youtu.be/JZcIzxi3zwk?t=8))

影片說:Sand AI 約百人公司,在 Artificial Analysis 圖生視頻與無聲圖生視頻兩榜第一、超過 Seedance 2.5;480B 參數、可精準控制時間點、1080p 每秒 0.5 元(號稱 Seedance 2.5 的十分之一,首發特價每秒五分);但 repo 是 8 月預覽版,114B、啟用 6B,228 GB,官方要 8 張 Hopper;作者對「DeepSeek 時刻」保持謹慎([2:22 起](https://youtu.be/JZcIzxi3zwk?t=142))。

| 項目 | 核實 |
|---|---|
| repo 為 114B 總參數、每 token 啟用 6B | ✅ README:「114B-parameter unified audio-video generation model that activates just 6B parameters per token」 |
| 228 GB、8 張 Hopper | ✅ README 權重表 `preview` 228 GB;需求列「NVIDIA Hopper GPUs, 8 of them」(另有文字編碼器 56 GB、refiner 14 GB 等) |
| Apache-2.0 | ✅ LICENSE 與 README 徽章 |
| 預覽版、蒸餾版「Coming soon」 | ✅ README 權重表列 distilled「Coming soon」 |
| 480B / 28B 激活的正式版 | **未能核實**。官方部落格(sand.ai/blog/magi-2-preview)只寫約 114B / 6B,沒提 480B |
| Artificial Analysis 兩榜第一、勝 Seedance 2.5 | **未能核實**。部落格未提,我沒查到榜單頁 |
| 每秒 0.5 元、特價五分、30 秒長影片精準時間控制、10 圖 5 影音參考 | **未能核實**。部落格沒有定價與這些規格 |
| 「只有高階會員才有五分價」 | 作者自己看平台的觀察,**無法核實** |

> 我的判斷:repo 能下載的是 114B 預覽版而非影片討論的 480B 正式版,「便宜好用」的結論主要來自平台 API,而不是你能自己跑的權重。作者提醒「權重會不會縮水」是合理的。

## 2. Claude-BugHunter:安全研究技能包([2:44 起](https://youtu.be/JZcIzxi3zwk?t=154))

影片:85 技能、16 條命令、681 種公開漏洞報告模式、24 個核心類別、6 階段、4 個能力層。

- ✅ README 首段:**85 skills、16 slash commands、681 disclosed-report patterns(其中 433 已逐一標註引用)、24 core vulnerability classes**。
- ✅ 「四層」:README 的 Four layers(Think、Hunt webapps 58 個 `hunt-*` 技能、外部紅隊、Ship it)。
- ⚠️ 影片說「6 階段」(偵查到報告);README 寫的是「5-phase non-linear workflow」與「7-Question Gate」,**階段數與 README 不同,需修正/未能核實**。
- 安裝:`/plugin marketplace add elementalsouls/Claude-BugHunter` 再 `/plugin install claude-bughunter@elementalsouls`(✅ README)。安裝時會問 HackerOne API 帳密,可留空。
- ⚠️ 安全用途:僅限已授權範圍;README 的案例包含外部紅隊與 SSL VPN、Entra ID 等,**請只在授權目標上用**。作者為個人(README 署名 Sachin Sharma),我沒獨立驗證其「實戰」說法。

## 3. ffmpeg-skill:agent 剪片加審查頁([3:45 起](https://youtu.be/JZcIzxi3zwk?t=215))

- 影片:42 種功能、機器可讀合約、MCP 伺服器、固定流程(探測 → 盡量無損編輯 → 檢查驗證),完成後可產生本地 HTML 審查頁(來源、每步結果、手機框安全區、時間線)。
- ✅ README:固定流程「probe → edit losslessly where possible → check → verify」;審查頁是本地單一 HTML,含來源、每步檢查、手機框安全區與時間線,**不上傳**;MCP 預設只列核心 12 個。
- ⚠️ **工具數 README 自己不一致**:橫幅圖說寫 42 local FFmpeg tools(12 stable),內文寫 41 tools。影片的 42 對應橫幅,**以 41 或 42 皆有出處,需修正為「約 41–42」**。
- 例:把中段改成直式、去頭幾秒空白、加字幕,自然語言描述,底層用本機 ffmpeg 與 Python。

## 4. Ghost Downloader 3:一個下載器包多種協定([5:05 起](https://youtu.be/JZcIzxi3zwk?t=295))

- ✅ README:HTTP、Magnet/BT、FTP、M3U8、MPEG-DASH、eD2k;YouTube 與 Bilibili(含選畫質與字幕、播放清單);GitHub 與 HuggingFace 有鏡像加速;分塊下載且不用合併檔案;Android 9.0+ 可錄 M3U8 直播;瀏覽器擴充可接手下載。
- ✅ 授權 GPL-3.0。
- ⚠️ **README 頂部有 Swiftproxy、IPStar 等住宅代理贊助廣告**,影片沒提。
- **未能核實**:「下載到一半連結過期可在原任務換新位址」(README 沒寫;app 內有「403 連結可能已過期」的錯誤訊息,但看不出換址功能);「優酷、騰訊視頻無法嗅探」(README 沒列)。

## 5. PaperOrchestra:Google 的多 agent 論文框架([6:18 起](https://youtu.be/JZcIzxi3zwk?t=368))

- ✅ README:Google Cloud AI Research;從想法與實驗紀錄生成可投稿的 LaTeX,agent 分工為 Outline、Literature Review、Section Writing、Content Refinement、Plotting;CLI `paper_writing_cli.py`,`--use_plotting true` 開繪圖;Streamlit 示範;Apache-2.0;配套論文 arXiv:2604.05018。
- ⚠️ 影片把分工講成「文獻、寫作、評審」三種 agent;README 列五個階段,**描述較簡化**。
- ⚠️ README 註明**資料集不在 repo,之後另行釋出**。
- 論文「文獻綜述優勢明顯」的結論:**我沒讀論文,未能核實**。

## 6. 片尾兩份資料

2026 中國 GEO(生成式引擎優化)市場分析,稱國內規模接近 50 億;《AI 原生出海》涵蓋 6 個行業、5 個海外市場。兩者皆為頻道資料包,**未能核實**。

## 應用案例

- **想便宜試視頻生成**:先看平台 API 價格與試用,不要預期能用 repo 跑——預覽版要 8 張 Hopper。
- **剪短影音**:ffmpeg-skill 先 `probe`,讓 agent 描述改動,再開審查頁逐條下指令修正。
- **下載大模型權重**:Ghost Downloader 的 HuggingFace 鏡像與分塊適合;安裝前注意它是 GPL-3.0 且 README 內有贊助商廣告。

## 相關筆記

- [[issue-139]]:上一期
- [[issue-138]]:前兩期(含 Composio 與技能、授權細節)
- [[cross-model-review-claude-codex-harness]]:agent 審稿與多模型審查
- [[all-code-is-slop-lauren-tan-deterministic-checks-agent-alchemist]]:agent 輸出要有可檢查的產物

## 來源

- 影片:[Github 一周热点 140 期](https://youtu.be/JZcIzxi3zwk)(IT咖啡马,2026-11-28)。逐字稿:CPU 版 faster-whisper `large-v3-turbo` 轉錄(222 段),非官方字幕。
- 淺 clone 讀 README 與關鍵檔:[MAGI-2-preview](https://github.com/SandAI-org/MAGI-2-preview)、[Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter)、[ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill)、[Ghost-Downloader-3](https://github.com/XiaoYouChR/Ghost-Downloader-3)、[paper-orchestra](https://github.com/google-research/paper-orchestra)
- [MAGI-2 Preview 官方部落格](https://sand.ai/blog/magi-2-preview)
