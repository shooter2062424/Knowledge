# conceptual-smooth-rigging:給 agent 用的 Blender 蒙皮形變檢查與修正技能包

> 來源:GitHub repo `gokayfem/conceptual-smooth-rigging`(stars 216,最後 push 2026-12-25)。
> 方法:`git clone --depth 1` 到暫存目錄,只讀不執行;讀完 README、主技能文件與核心腳本的關鍵段落,其餘腳本只看標頭與 grep。分析後已刪除暫存 clone。

## 重點整理

- 不是獨立應用程式,也不是單一 Blender add-on,而是一組給 AI agent 讀的技能文件加 14 支腳本。
- 核心是 `scan_skin.py`:量測每個三角形在綁定後的面內主拉伸,找出壓縮、過度拉伸、面積塌陷的區域,並依骨骼群組與接縫彙總。
- 修正工具是另外的 Blender add-on(`stride_skin`、`mantle_skin`),可在副本上修改與烘焙。
- **授權要注意**:主技能樹沒有授權檔(GitHub 回報 `null`),但附掛的 add-on 是 GPL-3.0。

## 這個技能的特殊之處

1. **量測是確定性的數學,不是模型判斷**:每個三角形算形變矩陣 J 的最大與最小奇異值,再用面積比推得最小值。同一個網格與同一組幀,結果可重現。
2. **輸出可追溯**:`scan_skin.py` 的 JSON 含 `basis_sha256`(靜止基底)與 `topology_sha256`(拓撲),方便確認報告對應的是哪一版網格。
3. **安全設計做在程式裡**:Stride Skin 的外部 zip 先比對 SHA-256 才解壓;`stride_skin.py` 的 `paint`、`bake` 不覆寫來源檔;`resolve_inputs.py` 只讀本地 JSON 計畫,不開啟或下載任何來源。
4. **先判斷、再量測、最後在副本上修**:技能文件要求 agent 先確認交付目標,而不是一看到問題就自動改網格。修正工具(`stride_skin`、`mantle_skin`)是獨立的 add-on,與量測分開。
5. **門檻可調且有預設**:壓縮、拉伸、塌陷的門檻分別為 `--low .50`、`--high 2.`、`--collapse .10`,可依角色與專案覆寫。
6. **與影片工作流的關係**:雪踏乌云的影片(見 [[codex-blender-white-model-cheap-ai-video-shot-control-xuetawuyun-20261009]])也是用 agent 操作 Blender;差別是本技能偵測綁定問題,影片則是用白膜做 AI 影片的鏡頭控制。

**注意**:以上特殊之處依 2026-12-25 版 repo 的讀取結果整理;本次未重新 clone。授權上,主技能無授權檔,附掛 add-on 為 GPL-3.0,重用前需要釐清。


## 量測做什麼

對每個三角形,用綁定後的邊向量乘上靜止基底的逆矩陣,得到形變矩陣 J,再求最大與最小奇異值。最小值由面積比推得。

```python
# scan_skin.py:130-134(逐字)
x,y=length(u)**2,length(v)**2
z=np.einsum('ij,ij->i',u,v)
hi[k]=np.sqrt(.5*(x+y+np.hypot(x-y,2*z)))
area[k]=length(np.cross(u,v))
lo[k]=area[k]/np.maximum(hi[k],1e-100)
```

門檻(`scan_skin.py:138`):

```python
compress=lo<args.low; extend=hi>args.high; flat=area<args.collapse
```

預設值:`--low .50`、`--high 2.`、`--collapse .10`(第 226–228 行)。

## 流程

```mermaid
flowchart TB
    A["resolve_inputs.py<br/>只讀本地 JSON 計畫"] --> B["Blender 背景模式<br/>scan_skin.py"]
    B --> C["rest:靜止基底"]
    C --> D["strains:形變量"]
    D --> E["summarize:壓縮 / 拉伸 / 塌陷旗標"]
    E --> F["partition:依骨骼群組"]
    E --> G["seams:接縫開口"]
    E --> H{"需要修正?"}
    H -->|是| I["stride_skin / mantle_skin<br/>在副本上修改"]
    H -->|否| J["輸出 JSON 報告"]
```

關鍵檔案與函式:

| 檔案 | 位置 | 作用 |
| --- | --- | --- |
| `scripts/scan_skin.py` | `rest` 106、`strains` 121、`summarize` 137、`scan` 169、`main` 221 | 蒙皮形變主量測 |
| `scripts/sample_blender.py` | `DEFORM` 17–20、`rotation` 48、`pick_surface` 72、`extract` 107 | 取樣蒙皮點與骨鏈,拒絕反射、剪切、非等比縮放 |
| `scripts/stride_skin.py` | `apply` 55、`main` 106 | 包裝 Stride Skin,先驗證 SHA-256 再解壓匯入 |
| `scripts/first_sequence.py` | 62–70 | 以子行程呼叫檢查腳本 |
| `scripts/check_film.py` | 94、243 | 以 `ffprobe`、`ffmpeg` 檢查成片 |
| `tests/check.py` | 整檔 | 離線函式庫檢查(numpy、scipy) |

防護的實際例子:

```python
# stride_skin.py:110-111(逐字)
if hashlib.sha256(ZIP.read_bytes()).hexdigest()!=DIGEST:
    raise ValueError("Unexpected Stride Skin bundle")
```

## 輸入與輸出

- 輸入:目前可見、可編輯、Object Mode 的網格(名稱須完全一致),加上 `--frames` 幀列表。
- `scan_skin.py` 輸出 JSON:`basis_sha256`、`topology_sha256`、每幀的 `flagged` 比例、最差三角形、各群組統計、接縫數據。
- `stride_skin.py` 的 `paint`、`bake` 另存新 `.blend`,路徑不得已存在,不覆寫來源。

## 執行(依 README 與程式推得,未實際執行)

```sh
npx skills add gokayfem/conceptual-smooth-rigging   # 需 Node.js 22.20+ 與 Git
blender -b 檔.blend --factory-startup --python scan_skin.py -- --mesh <名稱> --frames <幀...> --json <輸出.json>
python tests/check.py                                 # 離線測試
```

最後一行的參數格式是由程式碼推得,未對照 `blender-tools.md` 原文。

## 技術背景(repo 文件引用)

- Le & Hodgins,*Real-time Skeletal Skinning with Optimized Centers of Rotation*(Disney Research),二骨骼旋轉中心插值。
- *Robust Skin Weights Transfer via Weight Inpainting*(dgp.toronto)。
- Incremental Potential Contact(IPC)。文件說明其 extension 本身不保證不相交或體積守恆。
- Dyna(SIGGRAPH 2015),延遲組織反應。
- Yu, Park, Lee,*Figure Skating Simulation from Video*(PG 2019),只作方法參考。

## 授權與風險

- 主技能樹沒有授權宣告(GitHub `license: null`,repo 根目錄無 LICENSE)。
- `stride_skin`、`mantle_skin` 的 zip 內附 GPL-3.0 全文。其他 zip 內也有 LICENSE 檔,未逐字核對。
- **會執行 zip 內的 Blender 程式碼**:SHA-256 驗證降低風險,但仍是執行附掛程式碼。我只讀了 `stride_skin` zip 中 `elastic.py` 的開頭,其餘 zip 內的 `.py` 未審查。
- 網路:未見 `urllib`、`requests`、`socket`、`curl`。子行程只呼叫 `ffprobe`、`ffmpeg` 與自身子腳本。
- 大型二進位:4 個 zip、2 支 mp4(約 3.2、3.5 MB)、`.npz`、`.npy`、多張圖,以及兩個約 700 KB 的 CSV,未逐一檢查。
- README 指向 `v3b.fal.media` 的影片,是第三方託管。
- npx 安裝會從 npm 拉套件,未審查。

## 應用案例

- **角色綁定品管**:跑 `scan_skin.py` 找出肩部或膝蓋的過度拉伸,再決定是否用 Stride Skin 修正。
- **agent 修綁定**:技能文件讓 agent 先判斷交付目標、再量測、最後才在副本上修改,避免直接改原檔。

## 附錄:查證紀錄

| 說法 | 判定 | 依據 |
| --- | --- | --- |
| 形變量公式與門檻 | ✅ 已核實 | `scan_skin.py:130-138` |
| 輸出不覆寫來源、SHA-256 驗證 | ✅ 已核實 | `stride_skin.py:110-111` |
| 無網路呼叫 | ✅ 依 grep 搜尋 | 關鍵字搜尋,非完整審查 |
| 主技能無授權 | ✅ 已核實 | GitHub API 與根目錄 |
| 附掛 add-on 為 GPL-3.0 | ✅ 已核實 | zip 內 LICENSE |
| 各論文的實際對應 | ❓ 未核實 | 只來自 repo 文件,未讀論文 |
| CLI 參數格式 | ⚠️ 推得 | 未對照 `blender-tools.md` |

## 相關筆記

- [[blender-rigging-basics-60s-royal-skies]](綁骨與自動權重的入門步驟)
- [[blender-plugin-scenario-labs-ai-generation-mcp-security]] — 同為 Blender 的 agent 外掛,另一種權限模型
- [[blender-previz-mcp-ai-video]] — Blender 與 agent 的工作流
- [[blender-threejs-three-ways-glb-mcp-code-only-oceanads]] — 程式化操作 Blender 的路線
- [[unreal-engine-mcp-claude-game-dev-reality-check]] — AI 參與 3D 遊戲開發的實際水位

## 來源

- [gokayfem/conceptual-smooth-rigging](https://github.com/gokayfem/conceptual-smooth-rigging)
- 論文:見上節(未逐篇讀原文)
