# 用程式碼做動態圖形:Antigravity + HyperFrames 的「風格複刻工廠」七步流程

> 頻道:YAHA學堂|[Google Antigravity 视频剪辑完整教程:零 PR 搭风格克隆工厂,5.6 秒出片](https://www.youtube.com/watch?v=kLTAavmj9U8)|2026-12-26|12:32
> 逐字稿:YouTube 中文字幕(有明顯機器轉換痕跡,指令名稱多處錯字),另抽影片畫面校對指令與型號。說明欄與逐字稿**未見贊助或聯盟連結**;片尾請觀眾訂閱與點 Hype。
> 我 clone 了 [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)(commit `e632441`,CLI 0.10.75,影片用的是 0.10.70)、[claude-video](https://github.com/bradautomates/claude-video)、[rea-video](https://github.com/JuneYaooo/rea-video) 讀原始碼與說明,**沒有執行任何指令**;耗時數字都是作者自己的實測。

## 重點整理

1. 做法是讓 agent 寫 HTML/CSS/GSAP,由開源的 [[issue-116|HyperFrames]](Apache 2.0)用無頭瀏覽器逐幀擷取、FFmpeg 封裝成 MP4。改一個字只要改那幾行再渲染,不必像生成式影片模型整支重抽。
2. 「風格複刻」的關鍵不是把參考影片丟給模型,而是**先在本機量化**(切點、亮度、對比、飽和度、色溫)加一張縮圖拼版,寫成 `STYLE-BIBLE.md`,人工確認後才開始寫程式。
3. 多場景一定要**一個場景一個檔**,根 `index.html` 只放時間槽,才能讓多個 agent 並行而不互踩。
4. `check` 指令會機械式抓出可讀性問題:1080p 下文字小於 28 px、停留不到「0.5 秒 + 每字 0.3 秒」、超過 3 秒畫面沒變化。
5. ⚠️ **「反向重建任意影片」與內建風格範本是 HyperFrames Pro 付費功能**;免費的是渲染引擎、量測指令與元件庫。

---

## 一、整體流程

```mermaid
flowchart TD
    E["1. 環境體檢<br/>hyperframes doctor 與 init"] --> M["2. 本機量測參考影片<br/>measure cuts 與 look、FFmpeg 拼版"]
    M --> B["3. 寫 STYLE-BIBLE.md<br/>暫停等人確認"]
    B --> P["4. /plan 加 /grill-me<br/>鎖定分鏡"]
    P --> S["5. /swarm 一景一檔並行"]
    S --> C["6. check 與 snapshot<br/>只改有問題的場景"]
    C --> R["7. render 出片"]
    R --> L["/learn 存成可重用 skill"]
```

## 二、環境與免費邊界([1:52](https://www.youtube.com/watch?v=kLTAavmj9U8&t=102s))

| 指令 | 用途 |
|---|---|
| `npx --yes hyperframes doctor` | 檢查 Node 22.19 以上、FFmpeg、FFprobe(Kokoro 語音、Docker 等選配可先略過) |
| `npx --yes hyperframes init demo-minimal` | 建專案,並把 6 個核心 skill 裝到**全域**目錄 |
| `npx --yes hyperframes init demo-vox --skip-skills` | 第二個專案起略過裝 skill |
| `npx --yes hyperframes catalog map` | 搜現成元件 |

- 6 個核心 skill(原始碼 `FALLBACK_CORE_SKILLS`):`hyperframes`、`hyperframes-cli`、`hyperframes-registry`、`media-use`、`reverse-any-video`、`style-sampling`。
- 影片建議用 `init` 而不是直接 clone repo([2:13](https://www.youtube.com/watch?v=kLTAavmj9U8&t=123s)):repo 用 Git LFS 存約 240 MB 的回歸測試影片。只是使用工具的人本來就不需要 clone。
- `reverse-any-video` 與 `style-sampling`(內含 Vox 拼貼、財經講解、Kurzgesagt 風等 5 套範本)的 SKILL.md 明寫是 **Pro 功能**,由伺服器檢查方案;`reverse` 還會把片中真人用 HeyGen 重拍。
- ⚠️ 影片沒提:這些 skill 會要求 agent 告知你「將送出使用紀錄(登入時會連到帳號)」,**不回絕就送**;介意的話第一次就說不,或設 `HYPERFRAMES_NO_TELEMETRY=1` / `DO_NOT_TRACK`。

Antigravity 端的額度(對照官方 plans 頁,已核實):Free 與 Google AI Plus 同檔,每週刷新,只有 Gemini Helium 與 Hydrogen;付費 Pro 每 5 小時刷新(另有週上限),才有 Neon、Carbon 與 Orchestrator。影片的月費(Plus 4.99、Pro 19.99、Ultra 99.99 / 199.99 美元)未能核實。指令與額度細節見 [[antigravity-cli-agy-hooks-plugins-headless-yaha]]。

## 三、先量測,再寫風格規格([3:18](https://www.youtube.com/watch?v=kLTAavmj9U8&t=188s))

```bash
npx --yes hyperframes measure cuts references/ref-minimal.mp4   # 切點與影格
npx --yes hyperframes measure look references/ref-minimal.mp4   # 亮度、對比、飽和度、色溫
# 再用 FFmpeg 把同一支參考片拼成 4x2 縮圖(影片沒列完整指令)
```

![作者實測的 measure 輸出:切點 9.8 秒、亮度 223、對比 48.8、飽和度 0.042、色溫 0.6](assets/hyperframes-antigravity-style-clone-video-as-code-yaha/measure-cuts-look.jpg)

作者比較:極簡冷灰風色溫 0.6,Vox 紙紋風 15.6([3:42](https://www.youtube.com/watch?v=kLTAavmj9U8&t=212s))。接著把拼版圖和 `measure.json` 丟給 agent,**提示詞要有停止條件**:先只寫 `STYLE-BIBLE.md`(色碼、網格、最小字級、禁用的漸層與淡入),寫完停下等確認([4:31](https://www.youtube.com/watch?v=kLTAavmj9U8&t=261s))。主色錯了在規格階段改只要幾秒,三幕做完才改要重跑一大段。

想分析實拍或 3D 素材,可另裝 `claude-video` 的 `/watch`(MIT):本機引擎用 yt-dlp 加 FFmpeg 抽帶時間的影格,不需 API key。注意它**若設了 `GEMINI_API_KEY` 會改走 Gemini 引擎**,本機檔案會上傳到 Google。`rea-video`(Apache 2.0)則是逐鏡頭判斷「實拍 / AI 生成 / 程式製作」並產出重製方案。

## 四、一景一檔:三個 ID 要一致([6:28](https://www.youtube.com/watch?v=kLTAavmj9U8&t=378s))

![根 index.html 掛載點、子場景根標籤、時間軸註冊名三處的 ID 必須一致](assets/hyperframes-antigravity-style-clone-video-as-code-yaha/subcomposition-three-ids.jpg)

```html
<!-- index.html:只放時間槽 -->
<div id="scene-1" data-composition-src="compositions/scene-1.html"
     data-start="0" data-duration="4.5"></div>

<!-- compositions/scene-1.html -->
<template>
  <div id="root" data-composition-id="scene-1" data-width="1920" data-height="1080">...</div>
  <script>
    const tl = gsap.timeline({ paused: true });
    window.__timelines["scene-1"] = tl;
  </script>
</template>
```

名稱不符時,渲染會一直等時間軸註冊直到逾時(官方文件寫 45 秒)。`/swarm` 分 4 個 worker:前三個各做一景,第四個等完成後組裝並跑 `check`([6:49](https://www.youtube.com/watch?v=kLTAavmj9U8&t=399s))。中途要問問題用 `/btw`,不打斷主任務。`/swarm` 機制見 [[antigravity-swarm-board-coordinator-verifier-sdk-source]]。

## 五、檢查、局部修改、出片([7:11](https://www.youtube.com/watch?v=kLTAavmj9U8&t=421s))

```bash
npx --yes hyperframes check                     # 字型、版面、對比、節奏
npx --yes hyperframes snapshot --at 1,6,11      # 抽影格並自動拼成 contact sheet
npx --yes hyperframes render -o out.mp4
```

影片第一稿踩到的問題:用了沒有 `@font-face` 的 `SFMono-Regular`(改回 JetBrains Mono 與 Noto Sans SC);遮罩全透明蓋成白紙;26 px 標籤低於 28 px;字幕停留太短;畫面超過 3 秒靜止。第二支片的經緯虛線與地名疊圖屬**刻意設計**,用 `data-layout-ignore` 與 `data-layout-allow-occlusion` 標記後通過([10:40](https://www.youtube.com/watch?v=kLTAavmj9U8&t=630s))。`check` 的警告是提問不是定律,刻意保留的停格用 `data-hold`。

耗時(作者的 M4 Pro):14 秒 420 幀 1080p 渲染 5.6 秒、含啟動瀏覽器約 15 秒([8:51](https://www.youtube.com/watch?v=kLTAavmj9U8&t=521s))。首次執行會另外下載無頭 Chrome。

加音訊的坑:`<audio>` 有 `data-start` 但沒有 `id` 會**整軌無聲**([11:50](https://www.youtube.com/watch?v=kLTAavmj9U8&t=700s);原始碼 lint 規則 `media_missing_id`,已核實)。

省額度三招([12:06](https://www.youtube.com/watch?v=kLTAavmj9U8&t=716s)):量測與拼版在終端機做、不上傳整支 MP4;寫程式前用 `/plan /grill-me` 鎖分鏡;小修改不要開多 agent。

---

## 應用案例

1. **把內部週報做成 15 秒圖卡**:先挑一支喜歡的參考片跑 `measure`,寫一次 `STYLE-BIBLE.md`,之後每週只換數字。因為畫面是 DOM,數字不會像生成模型那樣寫錯字,改一格也不動其他鏡頭。
2. **影片示範題(1TB 硬碟為何只顯示 931GB)**:廠商用十進位 10^12 位元組,Windows 用 1024^3 當一個「GB」,10^12 / 1024^3 = 931.32,所以快速估法是乘 0.931。這類「公式加比例尺」很適合用程式畫。
3. **自己做影片驗收**:把 `check` 加 `snapshot` 當固定關卡,類似 [[pixelfx-code-pixel-effects-agent-render-feedback-loop]] 的「讓 agent 看自己的輸出」。
4. **口播影片加圖卡**:先錄好並取得帶時間逐字稿,再決定圖卡出現時機,做法見 [[claude-design-25-tricks-design-rules-skill]]。
5. **複刻風格時的界線**:學節奏、色彩、版式可以,不要沿用原作者的臉、聲音、素材、logo 或節目名(HyperFrames 的範本 skill 也這樣要求)。

---

## 附錄:查證紀錄

| 主張 | 結果 |
|---|---|
| HyperFrames 開源、Apache 2.0,Node 22.19 以上 | **已核實**(LICENSE、`packages/cli/package.json`) |
| `init` 安裝 6 個核心 skill、`--skip-skills` 可略過 | **已核實**(原始碼) |
| 452 個可編輯元件 | **已核實**:`registry.json` 有 213 blocks 加 239 components;另有 9 個 examples |
| 搜 `map` 有 9 個元件 | **未能核實**:沒執行 `catalog`;名稱含 map 的有 7 個 |
| 風格範本與「反向任意影片」要 Pro | **已核實**(兩個 SKILL.md) |
| 28 px、0.5 秒加每字 0.3 秒、3 秒靜止 | **已核實**(`spec.md`、`review.md`) |
| `/plan`、`/grill-me`、`/swarm`、`/btw`、`/learn` 為內建指令 | **已核實**(Antigravity slash-commands 文件);字幕的 `/growme`、`/grime` 是 `/grill-me` 的聽寫錯誤 |
| 渲染 5.6 秒、安裝 14 秒、量測 1 秒、拼版 0.07 秒 | **未能核實**(作者自測,未重現) |
| 示範片台詞「全球三分之一海上貿易經過馬六甲」 | **需修正或並陳**:EIA 給的是 2025 上半年占**海運石油**約 29%,不是全部海上貿易 |
| 示範片「最窄 2.8 公里」 | **未能核實**(EIA 該頁沒寫寬度) |

## 相關筆記

- [[issue-116]] — HyperFrames 的初次介紹:寫 HTML 出確定性 MP4
- [[claude-design-25-tricks-design-rules-skill]] — 設計規格檔與逐字稿對時的圖卡做法
- [[antigravity-swarm-board-coordinator-verifier-sdk-source]] — `/swarm` 的看板與 verifier
- [[antigravity-cli-agy-hooks-plugins-headless-yaha]] — 同頻道:Antigravity 額度與指令
- [[pixelfx-code-pixel-effects-agent-render-feedback-loop]] — 純程式碼特效與渲染回饋迴圈
- [[codex-desktop-full-workflow-guide]] — 用 Codex 走同一條「HTML 出影片」路線

## 來源

- 影片:<https://www.youtube.com/watch?v=kLTAavmj9U8>
- [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)、[bradautomates/claude-video](https://github.com/bradautomates/claude-video)、[JuneYaooo/rea-video](https://github.com/JuneYaooo/rea-video)
- Antigravity 官方文件:[Plans](https://antigravity.google/docs/plans)、[Slash commands](https://antigravity.google/docs/slash-commands)
- [EIA World Oil Transit Chokepoints](https://www.eia.gov/international/analysis/special-topics/World_Oil_Transit_Chokepoints)
