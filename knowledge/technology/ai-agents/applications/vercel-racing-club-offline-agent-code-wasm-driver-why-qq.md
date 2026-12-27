# Vercel Racing Club:讓大模型在離線車庫寫程式,比賽時一次都不呼叫模型(Why QQ)

> **來源影片:** Why QQ(為什麼叫 QQ)〈[8个AI同场狂飙却没调用大模型?拆解Vercel赛车底层架构](https://www.youtube.com/watch?v=wbwP6f7IOys)〉,7:52,2026-12-25。
> **取得方式:** YouTube 簡中字幕(帶時間),沒有看畫面。
> **立場:** 說明欄未見業配或聯盟連結。Vercel 官方文章同時展示自家多項產品。
> **查證做法:** 讀 Vercel 官方文章(2026-12-23)與 `vracing.vercel.app/docs` 的契約、沙箱、驗收、對戰頁。官方文章沒有附 repo;影片自己的本地實驗沒有公開程式,**無法重現**。

## 重點整理

- 模型的工作是**寫出一支 Rust 駕駛程式**,編成 WebAssembly;比賽時跑的是程式,不是模型。
- 好處:每秒 60 次決策沒有 API 延遲與費用,同樣輸入得到同樣結果,可重播、可驗收。
- 驗收只看能否穩定且確定性地跑完,**不看快不快**;失敗就沿用前一版。
- 影片的本地實驗中,5 個參數的隨機搜索比 LLM agent 快(61.91 秒對 73.27 秒);這是作者自報、未能重現。

## 1. 架構([0:24](https://www.youtube.com/watch?v=wbwP6f7IOys&t=14s))

官方文章列八個模型(Claude Fable 5.2、GPT-6.2 Astra、Grok 4.7、Kimi K3.1 Pro、Muse Wonder 1.0、Gemini 4 Carbon、Qwen4 Max、GLM 5.4)輪流改進各自的 driver。每回合上限 10 分鐘,回合內可反覆編譯試跑;每個模型有自己的 Vercel Drive,用 `METHOD.md`(實驗紀錄)與 `NEXT.md`(交接)接續。

```mermaid
flowchart TD
    A["訓練沙箱<br/>網路全擋"] -->|"請求寫成檔案"| B["主機端 Workflow"]
    B -->|"帶憑證呼叫"| C["AI Gateway"]
    C --> B
    B -->|"回覆寫回檔案"| A
    A --> D["Rust 編成 WASM"]
    D --> E["驗收:四條賽道與重跑比對"]
    E -->|"通過"| F["公開比賽與瀏覽器對戰<br/>不呼叫模型"]
    E -->|"失敗"| G["沿用前一版"]
```

## 2. 駕駛程式契約([1:39](https://www.youtube.com/watch?v=wbwP6f7IOys&t=89s))

| 項目 | 官方文件 |
|---|---|
| 版本 | `bot_abi()` 回傳 3 |
| 匯出 | `bot_abi`、`bot_alloc`、`bot_init`、`bot_step` 四個函式,加一塊記憶體 |
| 輸入 | 2,048 個浮點數(自己與最多 8 台其他車、9 條距離射線、前方 16 個距離的路況) |
| 輸出 | 48 bytes = 12 個浮點數;前 4 個是油門、煞車、轉向、boost,後 8 個是診斷值 |
| 頻率與延遲 | 每模擬秒 60 次;決定晚 1 tick 生效 |
| 範圍 | 轉向 -1 到 1,其餘 0 到 1;超出或非有限值直接拒絕,不裁切 |

每次呼叫前,四個控制值先填成 NaN([2:18](https://www.youtube.com/watch?v=wbwP6f7IOys&t=128s))。漏寫任何一條路徑(包含提早 return)就過不了檢查。

![畫面:WASM 駕駛程式的四個匯出函式與 60Hz 節奏](assets/vercel-racing-club-offline-agent-code-wasm-driver-why-qq/abi.jpg)

*畫面:WASM 駕駛程式的四個匯出函式與 60Hz 節奏(1:46)。*

## 3. 斷網沙箱與檔案信箱([2:44](https://www.youtube.com/watch?v=wbwP6f7IOys&t=154s))

- 沙箱 deny-all;服務憑證留在主機。主機轉送模型請求前會固定模型、移除供應商端執行的工具、拒絕遠端資源。
- 雙方用檔案交換,先寫暫存名再改名,避免讀到寫一半的檔案。
- 主機工具呼叫最多等 40 秒,沒完成就回 job ID,之後查狀態,不因逾時取消工作。
- 官方文章:Workflow 每兩秒檢查待辦工作,步驟間存狀態,中斷可續跑。
- 試跑在主機上跑,模型看不到其他模型的原始碼。

![畫面:斷網沙箱用檔案信箱,每 2 秒輪詢](assets/vercel-racing-club-offline-agent-code-wasm-driver-why-qq/mailbox.jpg)

*畫面:斷網沙箱用檔案信箱,每 2 秒輪詢(3:20)。*

## 4. 驗收與瀏覽器防護([3:56](https://www.youtube.com/watch?v=wbwP6f7IOys&t=226s))

驗收(文件 proof 頁):

1. **覆蓋:** 每條賽道跑兩次(各自 seed),每次一圈、上限 7,200 tick(60 Hz 下 120 秒)。
2. **重跑比對:** 第一場在新的 worker 重跑,抽樣的狀態、控制與除錯值須完全相同。
3. **啟動檢查:** 每條賽道各啟動一次,限 120 tick,須為 ABI 3。
4. 另有實際時間上限:啟動 3,000 ms、單次決策 1,000 ms、重跑加啟動合計 15,000 ms。

影片講「三層」,文件另把時間限制單列。影片說第一層是「單車跑 120 秒、任何賽道不崩潰」,方向相符。

瀏覽器對戰([4:30](https://www.youtube.com/watch?v=wbwP6f7IOys&t=260s)):駕駛程式碰不到 DOM、儲存與網路;下載後比對大小與 SHA-256;載入前檢查指令並注入運算量計量;物理跑在背景 worker,watchdog 等 5,000 ms 沒回應就終止。文件提醒:雜湊相符只證明是那個檔案,不代表它可以安全執行。

## 5. 影片的本地實驗([4:58](https://www.youtube.com/watch?v=wbwP6f7IOys&t=288s),作者自報)

| 組別 | 隱藏賽道完賽率 | 平均時間 |
|---|---|---|
| 固定規則 | 50% | 143.86 秒 |
| 5 參數隨機搜索 | 100% | 61.91 秒 |
| LLM agent(重寫 Rust 27 次,編譯失敗 0) | 100% | 73.27 秒 |

作者讀日誌的解釋([6:44](https://www.youtube.com/watch?v=wbwP6f7IOys&t=394s)):agent 把側向加速度保守限制在 4.65 附近,隨機搜索直接衝到 15.5;後者有離軌、變異大。建議混合:模型設計結構,常數交給數值搜索。

⚠️ 讀這組數字要保留:沒有公開程式;沒交代兩邊試驗次數與算力是否相同;自製模擬器不是官方賽事;只有一個低維任務。它能當「值得自己測」的假設,不能當 LLM 與搜索的一般結論。

![畫面:三組實驗的圈速(作者自報)](assets/vercel-racing-club-offline-agent-code-wasm-driver-why-qq/lap-times.jpg)

*畫面:三組實驗的圈速(作者自報)(6:29)。*

## 應用案例

**案例一:高頻決策系統。** 不要讓模型逐筆判斷;讓它離線產生規則程式,上線前過驗收,例如庫存補貨規則、告警分級、遊戲 NPC。

**案例二:替 AI 寫的程式設驗收閘門。** 參考本文的「先填毒值」與「重跑比對」:

```python
import math

def check(step, state):
    """呼叫兩次並確認輸出齊全、有限且一致。"""
    runs = []
    for _ in range(2):
        out = [math.nan] * 4
        step(list(state), out)
        if not all(math.isfinite(v) for v in out):
            raise ValueError("missing or non-finite output")
        runs.append(out)
    if runs[0] != runs[1]:
        raise ValueError("nondeterministic output")
```

這只示範檢查邏輯;不可信程式仍要放進沙箱與時間上限內執行。

**案例三:讓 agent 與參數搜索分工。** 請模型寫出程式並把魔術數字抽成參數清單與範圍,再用隨機搜索調參,同樣預算下兩種做法都跑幾次比較。

## 附錄:查證紀錄

| 主張 | 影片時間 | 來源 | 結果 |
|---|---|---|---|
| 正式比賽不呼叫模型 | [0:32](https://www.youtube.com/watch?v=wbwP6f7IOys&t=22s) | 官方文章:公開賽在斷網、無憑證的沙箱跑 driver | ✅ |
| 四個匯出、60 Hz、2,048、48 bytes、NaN、1 tick | [1:44](https://www.youtube.com/watch?v=wbwP6f7IOys&t=94s) | driver-contract 文件 | ✅ |
| 檔案信箱、兩秒輪詢 | [3:10](https://www.youtube.com/watch?v=wbwP6f7IOys&t=180s) | 文章與 sandbox 文件 | ✅ 兩秒是 Workflow 的檢查間隔 |
| 十分鐘回合、Drive 保存筆記 | [2:49](https://www.youtube.com/watch?v=wbwP6f7IOys&t=159s) | 官方文章 | ✅ |
| 雙 seed 確定性驗收 | [4:09](https://www.youtube.com/watch?v=wbwP6f7IOys&t=239s) | proof 文件 | ⚠️ 需修正:各賽道兩次用不同 seed,確定性是把第一場以相同輸入重跑 |
| 零權限、watchdog 5 秒、指令計量 | [4:33](https://www.youtube.com/watch?v=wbwP6f7IOys&t=263s) | 文章與 racing-a-rival 文件 | ✅ |
| 本地實驗數字、Rust 1.85.1 | [5:07](https://www.youtube.com/watch?v=wbwP6f7IOys&t=297s) | 只有影片與說明欄 | ❓ 未能核實 |

## 相關筆記

- [[vercel-vgpu-agent-shader-verification-golden-image]] — 這個賽車用的繪圖庫 vgpu,以及它給 agent 的驗證回路
- [[rust-rattle-zero-ai-coding-languages-72-rounds-hidden-tests-why-qq]] — 同一頻道,用隱藏測試量 AI 寫程式
- [[agent-verification-before-scale-lauren-tan-reaction]] — 先有驗證再放大規模
- [[all-code-is-slop-lauren-tan-deterministic-checks-agent-alchemist]] — 用確定性檢查管住模型產出
- [[vercel-ui-sdk-behaviors-agent-bridge-why-qq]] — 同一頻道拆解另一個 Vercel 專案
- [[multivac-rsi-layered-self-improvement-racing-replication-why-qq]] — 同一頻道:用賽車沙盒測多層自我改進

## 來源

- https://www.youtube.com/watch?v=wbwP6f7IOys
- https://vercel.com/blog/how-we-built-vercel-racing-club
- https://vracing.vercel.app/docs
- https://vracing.vercel.app/docs/building-a-driver/driver-contract
- https://vracing.vercel.app/docs/building-a-driver/sandbox
- https://vracing.vercel.app/docs/submitting-a-racer/proof
- https://vracing.vercel.app/docs/racing-a-rival
