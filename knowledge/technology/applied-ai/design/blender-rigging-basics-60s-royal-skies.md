# Blender 60 秒綁骨入門:先決定目標骨架,再建骨、對稱、自動權重(Royal Skies)

> 來源:[Blender: Rigging In 60 SECONDS!!](https://youtube.com/shorts/af2En_6j2NY)|頻道:Royal Skies|2025-06-04|58 秒|直式 Shorts
>
> 無官方字幕,逐字稿以 Whisper `large-v3-turbo` 轉錄(英文)。按鍵、選單、骨骼名稱等資訊取自**影片畫面**,旁白沒講的另外標示。

## 重點整理

- **第一條規則**:用「目的地」會用的骨架。動畫要進 Unreal 就用 Unreal 骨架;動畫全來自 Mixamo 就用 Mixamo 骨架;想用 Rigify 也可以。
- **真的要自己做**:`Shift+A` 加一根骨頭,進 Edit Mode,用 `E` 擠出、`Shift+D` 複製,長出整副骨架。
- **只做半邊**:骨頭名稱用 `_l` / `_r` 結尾,全選後右鍵 **Symmetrize** 鏡像到另一側。
- **綁定**:Object Mode 先點 mesh,再 Shift 點 armature,`Ctrl+P` 選 **With Automatic Weights**。
- **還沒完**:影片自己說,接下來仍要修 weight painting。

```mermaid
flowchart LR
  A["決定目標引擎或動作庫"] --> B{"有現成骨架嗎"}
  B -->|"有"| C["Unreal / Mixamo / Rigify 骨架"]
  B -->|"要自製"| D["Shift+A 加 Single Bone"]
  D --> E["Edit Mode: E 擠出, Shift+D 複製"]
  E --> F["半邊命名 _l, 右鍵 Symmetrize"]
  F --> G["先點 mesh, Shift 點 armature"]
  C --> G
  G --> H["Ctrl+P: With Automatic Weights"]
  H --> I["Pose Mode 轉骨頭測試, 修 weight painting"]
```

## 逐步截圖

### 1. 先決定用哪一副骨架(0:00–0:18)

![片頭。線框模型與體內的黃色骨架,標題 Rigging Basics|360](assets/blender-rigging-basics-60s-royal-skies/01-intro.jpg)

*0:00 片頭:線框模型裡已經有一副完成的骨架。*

![搜尋 Unreal 骨架的圖片結果|360](assets/blender-rigging-basics-60s-royal-skies/03-unreal-skeleton.jpg)

*0:09 動畫要在 Unreal 跑,就用 Unreal 的骨架。*

![搜尋 Rigify 的圖片結果|360](assets/blender-rigging-basics-60s-royal-skies/04-rigify-search.jpg)

*0:15 Rigify(Blender 內建的綁定外掛)也可以。*

### 2. 建第一根骨頭(0:18–0:24)

![Shift+A 的 Add 選單,Armature 下有 Single Bone|360](assets/blender-rigging-basics-60s-royal-skies/05-add-armature.jpg)

*0:19.8 `Shift+A` → Armature → **Single Bone**。畫面上子選單另有 Rigify 的 Meta-Rig 項目,旁白沒提。*

![第一根 root 骨頭,位於兩腿之間|360](assets/blender-rigging-basics-60s-royal-skies/06-first-bone.jpg)

*0:22 進 Edit Mode,得到第一根骨頭(影片稱為 root joint)。*

### 3. 長出整副骨架(0:24–0:38)

![複製骨頭往上移動|360](assets/blender-rigging-basics-60s-royal-skies/07-duplicate.jpg)

*0:24 `Shift+D` 複製。*

![用 E 擠出脊椎|360](assets/blender-rigging-basics-60s-royal-skies/08-extrude.jpg)

*0:26 `E` 擠出(extrude),一節一節往上長脊椎。*

![手臂與手指的骨鏈|360](assets/blender-rigging-basics-60s-royal-skies/09-arm-chain.jpg)

*0:30 手臂、手指同樣用擠出完成。不要的骨頭可以刪除或 dissolve。*

![Subdivide 之後一根腿骨分成兩段|360](assets/blender-rigging-basics-60s-royal-skies/10-subdivide.jpg)

*0:32 **Subdivide** 把一根骨頭切成多段。*

![右鍵 Armature 選單,含 Subdivide、Duplicate、Extrude、Symmetrize、Dissolve|360](assets/blender-rigging-basics-60s-royal-skies/11-context-menu.jpg)

*0:34 右鍵選單。旁白說 subdivide 在做手指時好用,可得到排成一直線的指節。*

### 4. 只做半邊,再鏡像(0:38–0:48)

![只完成左半邊的骨架|360](assets/blender-rigging-basics-60s-royal-skies/12-half-body.jpg)

*0:38 只做一側。左上角可看到目前骨頭名稱是 `clavicle_l`(另一格是 `thigh_l`),即 `_l` 結尾的命名。*

![選取左側骨頭後開右鍵選單選 Symmetrize|360](assets/blender-rigging-basics-60s-royal-skies/13-symmetrize-menu.jpg)

*0:44 把要鏡像的骨頭全選 → 右鍵 → **Symmetrize**。*

![鏡像完成,左右兩側都有骨架|360](assets/blender-rigging-basics-60s-royal-skies/14-symmetrized.jpg)

*0:46 另一側自動生成,名稱換成 `_r`(左上角 `clavicle_r`)。*

### 5. 把 mesh 綁到骨架(0:46–0:55)

![Object Mode 同時選取 mesh 與 armature|360](assets/blender-rigging-basics-60s-royal-skies/15-select-mesh-armature.jpg)

*0:50 回 Object Mode:**先點 mesh,再 Shift 點 armature**。順序不能反,最後點的(armature)是 parent。*

![Ctrl+P 的 Set Parent To 選單,Armature Deform 下有 With Automatic Weights|360](assets/blender-rigging-basics-60s-royal-skies/16-parent-menu.jpg)

*0:52 `Ctrl+P` → Armature Deform → **With Automatic Weights**。同一選單還有 With Empty Groups、With Envelope Weights。*

### 6. 測試(0:54–0:58)

![進入 Pose Mode 選取上臂骨|360](assets/blender-rigging-basics-60s-royal-skies/17-pose-mode.jpg)

*0:54 畫面切到 **Pose Mode**(旁白沒講)。*

![用 R 旋轉大腿骨,mesh 跟著變形|360](assets/blender-rigging-basics-60s-royal-skies/18-rotate-test.jpg)

*0:56 按 `R` 轉大腿骨,mesh 跟著動,表示綁定成功。這一步只出現在畫面上。*

## 延伸與查證

- **`_l` / `_r` 命名為什麼能鏡像**(已核實):Blender 原始碼 `source/blender/blenlib/intern/string_utils.cc` 的左右翻轉函式,接受分隔字元 `.`、空白、`-`、`_`,後接 `l/r/L/R` 的字尾,也接受放在開頭(如 `l_arm`);也認 `left` / `right`。名稱總長少於 3 個字元不處理。所以 `_l`、`.L` 都可以。
- **自動權重可能失敗**(已核實錯誤訊息):`meshlaplacian.cc` 用的是 bone heat weighting,解不出來時會回報 `Bone Heat Weighting: failed to find solution for one or more bones`。遇到時常見的檢查方向(經驗做法,本筆記未逐一實測):mesh 有重疊頂點或非流形、骨頭在 mesh 外面、物件縮放沒有 Apply。
- **「用目的地的骨架」**:好處是重定向(retargeting)工作少很多;各引擎的骨架命名與根骨規範不同,本筆記沒有逐一查官方規格。

## 應用案例

**案例一:網頁遊戲角色要套 Mixamo 動作。** 不自製骨架,直接用 Mixamo 骨架綁定,匯出 GLB 後動作可直接掛上。自己多加的裙擺、頭髮骨另外接在對應骨頭下。

**案例二:非人形生物(沒有現成骨架)。** 照第 2–4 步做半邊:`spine_01` 往上擠出,四肢命名 `_l`,Symmetrize 後 `Ctrl+P` 自動權重。驗收:Pose Mode 逐根轉 90 度,看哪裡塌陷,再修權重。

**案例三:交給 AI agent 做。** 把上面的順序寫成驗收清單:命名有 `_l`/`_r`、左右骨數相等、parent 方式為 Armature Deform、每根主要骨頭旋轉截圖一張。蒙皮拉伸的量化檢查見 [[conceptual-smooth-rigging-skin-stretch-scan-blender-agent-skill]]。

## 相關筆記

- [[conceptual-smooth-rigging-skin-stretch-scan-blender-agent-skill]](自動權重之後怎麼掃描蒙皮拉伸)
- [[anime-vrm-blender-claude-code-eight-angle-reference-mirei-20270101]](用 Claude Code 做 VRM 角色)
- [[codex-claude-gemini-3d-game-asset-pipeline-oceanads-20261130]](角色綁骨在整條遊戲資產管線的位置)
- [[gait-motion-bvh-walk-run-generator-python]](綁好之後的走跑動作來源)
- [[blender-plugin-scenario-labs-ai-generation-mcp-security]](Blender 的 AI 生成外掛與安全性)

## 來源

- 影片:<https://youtube.com/shorts/af2En_6j2NY>(截圖取自影片畫面;逐字稿為 Whisper 轉錄,非官方字幕)
- Blender 原始碼 `string_utils.cc`:<https://github.com/blender/blender/blob/main/source/blender/blenlib/intern/string_utils.cc>
- Blender 原始碼 `meshlaplacian.cc`:<https://github.com/blender/blender/blob/main/source/blender/editors/armature/meshlaplacian.cc>
