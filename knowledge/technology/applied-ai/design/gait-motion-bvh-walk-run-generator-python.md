# na-bey/gait-motion:用標準函式庫生成走路與小跑的 BVH 與膝角 CSV

> 來源:GitHub repo `na-bey/gait-motion`(stars 189,MIT,最後 commit 2026-12-23)。
> 方法:`git clone --depth 1` 到暫存目錄,讀完 README 與全部 5 支 `.py`,用 grep 檢查網路、secret、子行程、eval;未執行任何程式。分析後已刪除暫存 clone。

## 重點整理

- 純 Python 教材級範例,只用標準函式庫(Python 3.10+),沒有安裝步驟。
- 用架空的 27 關節骨架,生成走路、小跑、切換三種 BVH 動作檔,並輸出接地與膝角的 CSV。
- README 明言:**不可用於醫療步態分析**,沒有讀取任何真實人體或影片資料。
- README 與註解為日文。

## 架構

```mermaid
flowchart LR
    G["gait.py<br/>幾何與時序"] -->|hip_height / solve_knee / timing| P["generate.py<br/>skeleton / pose / sample"]
    P --> O["export()<br/>BVH + CSV"]
    T["test_*.py<br/>unittest"] -.驗證.-> G
    T -.驗證.-> P
```

- `gait.py`:
  - `hip_height`(:35)用餘弦定理,由支撐腳的膝屈角反算股關節高度。
  - `solve_knee`(:48)是兩圓交點的逆向運動學。
  - `timing`(:86)以 396 幀(30fps 約 13.2 秒)為一個循環,切換走路與小跑。
- `generate.py`:
  - `skeleton()`(:70)定義階層骨架:脊椎 8 節加 neck、head、hips,左右各 8 節,共 27 關節。
  - `pose(frame, mode)`(:92)算每幀根位移、歐拉角與度量值。
  - `sample()`(:29)對手繪關鍵幀做分段三次插值,`WALK`、`RUN` 表在 :18–24。
  - `export()`(:214)寫出 `<mode>.bvh` 與 `<mode>.csv`。
- 測試:IK 往返誤差與時序循環、骨長 40/36 與接地間隙、前傾角等於 `3.0 + 4.5 * upper_run`。

## 程式碼片段(逐字)

```python
# gait.py:41-45
distance2 = upper**2 + lower**2 + 2*upper*lower*cos(radians(flex))
rise2 = distance2 - (hip_front - ankle[0])**2
...
return ankle[1] + sqrt(rise2)
```

```python
# generate.py:176-178
fx,fy=solve_knee((0,down),(z,0),40,36)
thigh=degrees(atan2(fx,down-fy))
knee=thigh-degrees(atan2(z-fx,fy))
```

```python
# generate.py:223、235:不覆寫既有輸出
with (folder/(mode+'.bvh')).open('x',encoding='ascii') as fp:
...
folder.mkdir(parents=True,exist_ok=False)
```

## 執行(依 README,未執行)

```sh
python3 -B -m unittest -v
python3 -B generate.py --out example
```

輸出 `walk.bvh`(1–32 幀)、`run.bvh`(1–20 幀)、`mix.bvh`(1–396 幀)與對應 CSV。Blender 匯入設定:30fps、倍率 0.01、前方 −Z、上 Y、起始幀 1、四元數。

## 應用案例

- **動畫入門**:拿 `mix.bvh` 匯進 Blender,觀察骨架如何隨幀數切換走路與小跑。
- **逆向運動學教學**:`solve_knee` 是兩圓交點的完整推導,適合當課堂練習。
- **不適合**:醫療或復健的步態分析;README 已明確排除。

## 注意的地方

- 單位不一致:`gait.py` 的 `__main__` 範例以 mm 印出(400/365),`generate.py` 與測試用 cm(40/36)。README 要求統一,程式沒有強制。
- `WALK`、`RUN` 與 `SHARE` 是作者手調的參數,README 也說明並非實測資料。
- 骨盆過低會拋出 `Leg cannot reach the floor. Lower the pelvis.`,屬預期的失敗路徑。
- 足部以踵、前足、趾尖三點近似,排除壓力、靴底變形、滑動與肌力。
- 沒有 CI 設定。

## 附錄:查證紀錄

| 說法 | 判定 | 依據 |
| --- | --- | --- |
| MIT、stars 189、最後 commit 2026-12-23 | ✅ 已核實 | `gh api` |
| 只用標準函式庫、無網路與 secret | ✅ 依 grep 搜尋 | 5 支 `.py` |
| 27 關節、三種輸出 | ✅ 已核實 | `generate.py` |
| 輸出的「不覆寫」安全設計 | ✅ 已核實 | `generate.py:223、235` |
| 步態參數為手調、非實測 | ✅ 已核實 | README |

## 相關筆記

- [[conceptual-smooth-rigging-skin-stretch-scan-blender-agent-skill]] — 另一個 Blender 動畫與綁定工具
- [[blender-previz-mcp-ai-video]] — 動畫與 3D 的 agent 工作流

## 來源

- [na-bey/gait-motion](https://github.com/na-bey/gait-motion)
