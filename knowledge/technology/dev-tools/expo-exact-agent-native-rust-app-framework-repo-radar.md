# Expo Exact:給 coding agent 用的 Rust App 框架(不是 React Native)

> 來源:Repo Radar Shorts(2026-12-15,71 秒);原始碼 `expo/exact` commit `cf1e9ecc`(2026-12-27)。
> 本機讀原始碼與文件,**沒有實際安裝編譯**。

## 重點整理

- Expo(React Native 工具鏈的公司)另外做的框架:**沒有 React、沒有 JSX**。
- 畫面用自家小型強型別語言 **Contract** 寫,邏輯用 TypeScript 或 Rust。
- 一份原始碼,各平台各自渲染:Web 用 DOM、iOS 用 UIKit、macOS 用 AppKit、Android 用原生控制項;另有桌面自繪與終端機(TUI)。
- 主打 **agent native**:編譯錯誤直接附正確寫法,agent 可用固定指令操作 App、控制時鐘、截圖。
- 仍是早期預覽,目前要從原始碼編譯。適合 side project,不適合一定要上線的案子。

![影片畫面:Contract 語言、10 種操作、自報的體積比較、支援平台](assets/expo-exact-agent-native-rust-app-framework-repo-radar/frames.jpg)

*影片畫面四格(0:17、0:30、0:47、0:57)。右二格標 SELF-REPORTED;右一格的「Linux Works」與官方 README 不一致,見下。*

## 架構

```mermaid
flowchart LR
    A["app.contract<br/>畫面、路由、查詢"] --> C["Contract 編譯器"]
    B["app.ts 或 Rust<br/>資料與邏輯"] --> C
    C --> S["Rust retained scene"]
    S --> W["Web: DOM"]
    S --> I["iOS: UIKit"]
    S --> M["macOS: AppKit"]
    S --> N["Android: 原生控制項"]
    S --> P["桌面與 TUI: 自繪"]
    D["agent driver"] -.操作與檢查.-> S
```

README 列的三原則:

1. **速度優先**:靜態頁預設零 JavaScript;第一幀由 Rust 畫,不等 JS VM;沒有 virtual DOM。
2. **Agent native**:UI、狀態、資料流都在 Contract,編譯器可完整分析相依。
3. **不妥協**:該用原生控制項就用,要控像素就用自家 renderer,另有 access hatch 直接拿到底層 view。

## 最小範例

`apps/hello/app.contract`:

```text
component Hello:
  view:
    text "Hello world"
```

安裝與執行(需 Git、Rust、Bun;iOS/macOS 還要 Xcode):

```sh
git clone https://github.com/expo/exact.git
cd exact
bun install --frozen-lockfile
cargo install --locked --path cli
exact setup            # 回報這台機器能建哪些平台
cp -R apps/hello ../my-app && cd ../my-app
exact check app.contract
exact dev web
```

## Agent driver 的十個操作

`tree`、`screenshot`、`tap`、`type`、`state`、`layout`、`logs`、`clock`、`prefer`、`perf`。

- 變化用參數表達,不增加新指令(例如 `prefer prefers-color-scheme dark`)。
- 目標用 `testId`,不用螢幕座標。
- `clock` 讓 agent 直接推進時間,不用 sleep 等動畫。

這份清單取自 `docs/versions/exact2/contract-for-agents.md`(舊版文件);現行版本的設計文件 `llp/1172.021` 也寫十個操作。

## 貼給 agent 之前要知道的事

README 開頭有一段「貼給你的 coding agent」的提示詞,裡面除了做 App,還要求 agent:

- 一邊做一邊寫**建置日記**,完成後用 `exact feedback send` 送給 Expo。
- 你滿意時,建議你去 GitHub 按星。

README 寫明 `send` **不會再問你就送出**。不想送:在專案執行 `exact feedback never`;想逐次確認:`exact feedback ask`。秘密掃描有標記的日記只能由人確認送出。貼提示詞前先把那兩句刪掉也可以。

## 應用案例

- **手機小工具原型**:side project 想要 iOS、Web、終端機三個版本,讓 agent 寫 Contract,用 `screenshot` 加 `tree` 自己驗收。
- **UI 自動驗證**:既有流程若常因 sleep 不穩,可參考它「測試控制時鐘、用 testId 定位」的做法,套到自家測試。
- **不適合**:依賴 React Native 套件生態、要穩定 API 的產品。

## 附錄:查證紀錄

| 影片說法 | 判定 | 依據 |
| --- | --- | --- |
| Expo 做的 Rust 框架,沒有 React、JSX | ✅ 已核實 | `expo/exact` README |
| Contract + TypeScript 或 Rust | ✅ 已核實 | README「How it works」 |
| 各平台原生渲染 | ✅ 已核實 | README |
| 十個操作的 driver | ✅ 已核實(舊版文件加設計文件) | 上節 |
| 冷啟動目標 0.1 秒 | ⚠️ 需補充 | `llp/1172.003` Q6:是**舊實作 exact2 的預算**「100 ms p50,只算框架自己的部分」,草案裡的開放問題,不是實測 |
| Web 版 26 KB,React 19 是 81 KB | ❓ 未能核實 | repo、官網、預覽文章都找不到這兩個數字。能查到的是 Conduit 實驗報告(2026-12-17,團隊自測):冷載首頁回應本體 Brotli 111,983 bytes,沒有跟其他框架比 |
| Linux 可用 | ⚠️ 需修正 | README 狀態列 Linux 為 **In progress**;預覽文章(2026-11-09)則說可用但較不成熟 |
| Android 打磨未完、Windows 早期 | ⚠️ 部分 | README 把 Android、Windows、終端機都列「Ready to try」;預覽文章說較不成熟,並自稱 pre-alpha |
| React Native 套件不能用 | ❓ 未能核實 | 沒找到明文;它不走 React,推斷合理 |
| 6 週約 6000 星 | ✅ 大致相符 | repo 建於 2026-11-02;2026-12-27 查為 6,486 星 |
| 沒有打包發行版,要從原始碼建 | ✅ 已核實 | README「Install」 |

另外,設計文件 `llp/1172.011` 記載舊實作 exact2 的 RealWorld eager closure 為 102.8 KiB,超過 45 KiB 目標;這是舊版內部數字,不能拿來反駁影片的 26 KB。

## 相關筆記

- [[all-code-is-slop-lauren-tan-deterministic-checks-agent-alchemist]] — 讓編譯器與檢查擋 agent 的錯
- [[shopify-helix-checkpoints-and-gates]] — agent 流程裡的關卡設計
- [[vhs-terminal-recording-tape-script]] — 同樣把畫面操作寫成可重跑的腳本
- [[rust-1-100-never-type-dependency-cooldown-dropguard-moremushroom]] — Rust 1.100 新功能與升級檢查

## 來源

- [Expo Exact: a Rust framework for coding agents, not React Native(Repo Radar)](https://www.youtube.com/shorts/QOgHUPbME44):影片無字幕檔,逐字稿以 faster-whisper large-v3-turbo 轉錄;插圖為影片畫面截圖。
- [expo/exact](https://github.com/expo/exact)
- [A preview of Exact(Charlie Cheever)](https://ccheever.expo.app/)
- [Exact Conduit measurements](https://exact.expo.dev/assets/landing/conduit-current.md)
