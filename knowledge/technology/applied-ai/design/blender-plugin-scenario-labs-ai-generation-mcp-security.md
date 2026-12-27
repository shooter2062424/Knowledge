# scenario-labs/blender-plugin:在 Blender 裡呼叫 AI 生成,順便開一個本機 MCP

> 來源:GitHub repo `scenario-labs/blender-plugin`(stars 2083,最後 commit 2026-12-22,GPL-3.0)。
> 方法:`git clone --depth 1` 到暫存目錄,只讀不執行;讀完 README 與認證、API、MCP、子行程相關檔案,**沒有逐行讀完全部約 253 個 `.py`**。分析後已刪除暫存 clone。

## 重點整理

- Blender 5.0+ 的 extension,把 Scenario 的生成服務(圖片、影片、3D、PBR 材質、音訊、360 環境)接進 3D 視窗。README 標示 **Experimental**。
- 另內建本機 HTTP MCP(`127.0.0.1:9876/mcp`),讓 AI agent 讀取場景並發出生成請求。
- 生成會消耗 Creative Units(CU),有費用估算;agent 端的生成工具預設要求確認。
- 值得注意的安全面:API key 明文存在偏好設定、本機 MCP 無認證、開啟後 agent 可跑任意 bpy 程式碼。

## 架構

```mermaid
flowchart LR
    U["Blender 面板 / 操作器"] --> C["core/ 純 Python 邏輯"]
    A["本機 MCP agent"] --> M["mcp/server.py<br/>127.0.0.1:9876"] --> C
    C --> S["sdk_adapter<br/>scenario_sdk 2.5.0"]
    S --> API["api.cloud.scenario.com/v1"]
    C --> O["oauth.py<br/>Clerk PKCE"]
    C --> D["assets.py<br/>HTTPS 簽章 CDN 下載"]
    C -.opt-in.-> T["telemetry relay"]
```

| 面向 | 做法 | 位置 |
| --- | --- | --- |
| 版本宣告 | 無 `bl_info`,改用 extension manifest,`blender_version_min = "5.0.0"` | `scenario/blender_manifest.toml` |
| 註冊 | 先註冊 prefs,再依序呼叫各模組 `register()`,最後啟動 usage、pump、MCP | `scenario/blender/registry.py:116` |
| 操作器 | 約 45 個 `SCENARIO_OT_*`,例如 `generate`(:166)、`mcp_start`(:1373) | `scenario/blender/operators.py` |
| 面板 | VIEW_3D > N > "Scenario":主面板、Jobs、Generations、Agents | `scenario/blender/panels.py` |
| 核心 | 不依賴 bpy,可單獨測試 | `scenario/core/` |

`core/` 不 import bpy 的設計,讓生成、工作排程、遙測能離線測試,也讓 MCP 與 GUI 共用同一套邏輯。

## 認證:三種來源,不混用

由 `credential_source` 選擇,**不靜默 fallback**(`core/config.py:79-91`):

1. **Sign in with Scenario(預設)**:瀏覽器 OAuth(Clerk PKCE),token 存在擴充套件私有狀態資料夾,不寫進 `userpref.blend`。
2. **Saved in Blender**:偏好設定裡輸入 API key 與 secret。
3. **Environment**:讀取 `SCENARIO_API_KEY` 與 `SCENARIO_API_SECRET`。

```python
# scenario/core/config.py:86-91
environ = os.environ if environ is None else environ
key = environ.get("SCENARIO_API_KEY")
secret = environ.get("SCENARIO_API_SECRET")
```

API key 模式用 HTTP Basic,OAuth 模式改用 Bearer:

```python
# scenario/core/api/sdk_adapter.py:331-333
encoded = base64.b64encode(f"{self.api_key}:{self.api_secret}".encode()).decode()
return f"Basic {encoded}"
```

**風險**:README 明言不用 OS keychain,已存的 key/secret 明文留在偏好設定。`PASSWORD` 只遮蔽 UI 顯示。

## 網路呼叫與遙測

- REST:經 SDK 呼叫 `https://api.cloud.scenario.com/v1`(`sdk_adapter.py:32`)。
- 資產下載:`urllib` 抓簽章 CDN 網址,只允許 HTTPS(`core/api/assets.py`)。
- OAuth issuer:`clerk.scenario.com`(`oauth.py:90-95`)。OAuth client_id 寫在程式裡(`oauth.py:92`),程式註解說明是公開識別碼,屬一般公用用戶端設計。
- 遙測:預設關閉(`prefs.py:152-156`,`share_usage` 預設 False),開啟後只送指令與工具名稱。

## 本機 MCP:風險最大的部分

- 綁定 `127.0.0.1:9876/mcp`,有 loopback host 檢查(`mcp/server.py:27-39`),用來擋 DNS rebinding。我沒驗證這段檢查是否完整。
- **沒有認證**:README 承認「在這台電腦上的任何程式都能連線」。
- `mcp_allow_python` 預設 False(`prefs.py:147-150`)。打開後,agent 可執行任意 bpy 程式碼(`tools_blender.py:180`)。
- 付費操作:`generate` 不註冊 REDO/UNDO,避免 Repeat Last 在沒確認時重複扣 CU(`operators.py:166-171`)。

**建議**:不要在共用電腦或有不信任程式執行的環境開 MCP;不要開 `mcp_allow_python`,除非清楚知道 agent 會跑什麼。

## 子行程

- `apply_video.py:34`:以 `bpy.app.binary_path -a` 啟動 Blender 播放影片。
- `local_render.py:215`:啟動子 Blender 做本機截圖。
- `result_media.py:107`:開啟媒體播放器。
皆為本機執行檔,未見下載後執行。

## 安裝(依 README)

1. Edit > Preferences > System > 開啟 Allow Online Access。
2. 加入遠端 repository `https://blender.scenario.com/repo/index.json`,在 Get Extensions 安裝 Scenario。
3. Add-ons > Scenario > Sign in with Scenario,或改用 API key。
4. 也可從 GitHub Releases 下載 ZIP,README 有 `sha256sum -c` 與 `gh attestation verify` 的驗證步驟。
5. 3D 視窗按 N 開面板,選 lane 與模型,確認費用估算後按 Generate。

## 應用案例

- **概念草圖**:在場景裡選一個 mesh 當輸入,用 prompt 生成參考圖,確認 CU 後再按 Generate。
- **agent 驅動的場景工作流**:agent 讀場景狀態、提交生成請求;因為無認證,只適合在單機、受信任環境使用。
- **不適合**:需要金鑰保管、多人共用或正式生產流程。

## 附錄:查證紀錄

| 說法 | 判定 | 依據 |
| --- | --- | --- |
| Blender 5.0+ extension、GPL-3.0-or-later | ✅ 已核實 | manifest、README |
| GitHub 回報 SPDX 為 GPL-3.0 | ⚠️ 需補充 | 與 README 的「or later」略有出入 |
| API key 明文存偏好設定 | ✅ 已核實 | `prefs.py:81-86`、README |
| 本機 MCP 無認證、預設關閉 Python 執行 | ✅ 已核實 | `mcp/server.py`、`prefs.py:147-150` |
| 遙測預設關閉 | ✅ 已核實 | `prefs.py:152-156` |
| SDK 實際 REST 路徑 | ❓ 未能核實 | SDK 不在 repo 內 |
| 建置 wheel 的 sha256 正確 | ❓ 未核實 | `sdk-wheel-lock.json` 未驗證 |
| 未發現硬編碼真實金鑰、二進位檔、安裝 hook | ✅ 依 grep 搜尋 | 僅搜尋關鍵字,非完整 secret 掃描 |

## 相關筆記

- [[blender-previz-mcp-ai-video]] — Blender 與 MCP 的 agent 工作流
- [[blender-threejs-three-ways-glb-mcp-code-only-oceanads]] — 用程式與 MCP 操作 Blender 的三種路線
- [[agent-paid-api-cost-guardrails-mcp]] — 付費 API 的成本護欄
- [[mcp-server-first-build-four-pitfalls]] — 自己寫 MCP server 的常見坑
- [[code-driven-ai-illustrations-svg-blender-vs-image-models-why-qq]] — 程式生成圖像與影像模型的取捨

## 來源

- [scenario-labs/blender-plugin](https://github.com/scenario-labs/blender-plugin)
- [Scenario 文件](https://docs.scenario.com)(README 所列,未實際造訪)
