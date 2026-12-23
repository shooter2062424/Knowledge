# OpenDesign + Claude Code:用本機的 coding agent 當設計工作台(YAHA學堂)

**頻道:** YAHA学堂
**影片:** [OpenDesign+Claude Code 實測教學|從安裝到做出兩套可互動的落地頁](https://www.youtube.com/watch?v=z_FOC_GvBVg)(2026-11-23,6 分 57 秒)
**逐字稿:** 該片無字幕,以 CPU 版 Whisper 轉錄,非官方字幕。
**立場:** 說明欄與轉錄稿未見業配或聯盟連結;片尾請觀眾訂閱與按 Hype。
**查證:** 2026-12-23 clone `nexu-io/open-design`(只讀,不執行;HEAD 版本 0.27.4,影片用 0.27.2)與讀 Claude Code 權限文件。

## 重點整理

- OpenDesign 是開源設計工作台,本身不帶模型,驅動你電腦上已登入的 coding agent;產出照樣消耗原方案額度。
- 「設計系統」是一組字型、配色、元件規範,同一句需求換一套就換整體風格。
- 三個坑:首頁大按鈕是它的付費雲端(改點 Local AI);它啟動 Claude Code 時**略過權限確認**;MCP 安裝是**全域(user scope)**。

## 流程

```mermaid
flowchart LR
  A["選 Prototype 與設計系統"] --> B["Claude Code 讀規範"]
  B --> C["寫出 index.html"]
  C --> D["預覽 / 改尺寸 / 對話修改"]
  D --> E["Versions 回復"]
  D --> F["匯出獨立 HTML、PDF、圖片、ZIP"]
```

原始碼啟動方式(影片示範,需要 Git、已登入的 Claude Code、Node 24;`package.json` 寫 `"node": "~24"`、pnpm 10.33.2):

```bash
git clone --depth 1 https://github.com/nexu-io/open-design
cd open-design
corepack enable
pnpm install
pnpm tools-dev run web
```

Mac 與 Windows 另有桌面版可下載;首次開啟要等建置([1:51](https://www.youtube.com/watch?v=z_FOC_GvBVg&t=101s) 起),埠號每次啟動會變。

示範提示詞是一個虛構喝水提醒 App 的單頁落地頁(手機樣機、三張功能卡、Free 與 Plus 定價、註冊鈕)。Neobrutalism 用時 3 分 6 秒([3:31](https://www.youtube.com/watch?v=z_FOC_GvBVg&t=201s)),Editorial 2 分 45 秒([4:09](https://www.youtube.com/watch?v=z_FOC_GvBVg&t=239s));加深色模式 1 分 23 秒([4:42](https://www.youtube.com/watch?v=z_FOC_GvBVg&t=272s))。模型會列出自己補的假設(價格、文案、示範資料),這份清單要逐項改掉。回復版本是**另存新版本**,原本那版還在([5:03](https://www.youtube.com/watch?v=z_FOC_GvBVg&t=293s) 起)。

## 權限與安裝範圍(最該看的一段)

`apps/daemon/src/runtimes/defs/claude.ts` 組 Claude Code 參數時固定加上:

```ts
args.push('--permission-mode', 'bypassPermissions');
```

官方權限文件:這個模式下多數工具呼叫**不經審查就執行**,提示注入與非預期動作不會被攔;建議只在沒有網路的容器或虛擬機使用。deny 規則仍有效。以 root 或 sudo 啟動會被拒(影片的「Test 報錯」即此,[2:39](https://www.youtube.com/watch?v=z_FOC_GvBVg&t=149s)),改用一般使用者,不要想辦法繞過。

`od mcp install claude` 實際呼叫的是 `claude mcp add --scope user …`(`mcp-agent-install.ts`),所有專案都會看到;先用 `--print` 只看不寫,且要在 OpenDesign 執行中下指令([6:01](https://www.youtube.com/watch?v=z_FOC_GvBVg&t=351s) 起)。

## 應用案例

1. **提案前的兩版視覺**:同一份需求跑兩套設計系統給客戶挑方向,再把選中的獨立 HTML 交給 Claude Code 接正式專案;先把模型自填的價格與文案換掉。
2. **安全的試用方式**:用獨立的一般使用者帳號或虛擬機,工作目錄不放 `.env`、金鑰或正式 repo;餵給它的外部網頁與素材視為不可信輸入。
3. **已經會用終端的人**:只要單頁雛形,直接叫 Claude Code 寫即可;需要大量設計系統、尺寸預覽、版本回復與匯出時,才值得多裝一層。

## 附錄:查證紀錄

| 說法 | 判定 |
|---|---|
| 七個月累積 10.8 萬星 | ✅ repo 建立於 2026-04-28;查證時 113k 星 |
| 開源、軟體免費 | ✅ Apache-2.0(內附 skill 與範本各有授權);雲端服務另計費 |
| 152 套設計系統 | ✅ HEAD 的 `design-systems/` 扣掉 README 與 `_schema` 為 152 個 |
| 啟動 Claude Code 時關閉權限確認 | ✅ 原始碼 |
| MCP 安裝是全域 | ✅ 原始碼 `--scope user` |
| 生成時間、Test 3267 毫秒、介面操作 | ❓ 影片畫面自述,未執行重現 |

## 相關筆記

- [[claude-design-review]] — 官方 Claude Design 的同類定位與實測
- [[impeccable-frontend-design-skill-ai-slop]] — 用 skill 而非獨立工作台改善前端設計
- [[diagram-design-skill-rules-not-model-yaha]] — 同頻道:用規則約束 AI 的視覺產出
- [[issue-117]] — GitHub Weekly 收錄 OpenDesign 的一期
- [[ai-website-building-claude-code]] — 直接用 Claude Code 做網站

## 來源

- YAHA学堂〈OpenDesign+Claude Code 實測教學〉:https://www.youtube.com/watch?v=z_FOC_GvBVg
- OpenDesign repo:https://github.com/nexu-io/open-design
- Claude Code 權限模式:https://code.claude.com/docs/en/permission-modes
