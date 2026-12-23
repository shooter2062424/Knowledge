# Mistral 5 Nano / Flash:Nemotron 聯盟的第一批模型、授權收緊與「每參數比較」的侷限(Caleb Writes Code)

> **來源影片:** Caleb Writes Code〈[Mistral 5 Nano/Flash explained..](https://www.youtube.com/watch?v=PD7CSTQSFI0)〉(2026-12-18,8 分 1 秒,英文)。
> **逐字稿:** 該片無字幕,以 CPU 版 Whisper 轉錄取得,非官方字幕(Langtrain 校為 LangChain、DeepSig 為 DeepSeek、NGRM 為 N-gram)。
> ⚠️ **業配:** 本片由開源協作工具 **Switch** 贊助。

## 重點整理

- Mistral 5 是 NVIDIA Nemotron 聯盟的第一批成果:Mistral 與 NVIDIA 共同預訓練,Mistral 自行後訓練。
- Nano 95B 總參數、約 7B 啟用;Flash 422B 總參數、約 24B 啟用。
- 授權是自訂的 Ecosystem Open-Weight 5(改自 MIT):大公司(年營收逾 10 億美元)要另簽合約,比 Apache 2.0 緊。
- 架構分歧越大(looped transformer、N-gram 查表),用「每參數智力」比較越沒意義;影片建議改看固定算力或記憶體預算下能得到多少。

```mermaid
flowchart LR
    C["Nemotron 聯盟<br/>2026-03-16"] --> P["Mistral 與 NVIDIA<br/>共同預訓練基座"]
    P --> M["Mistral 自行後訓練<br/>Mistral 5 Nano 與 Flash"]
    P -. "影片推測" .-> O["其他成員各自後訓練"]
```

## 一、聯盟與訓練

- [0:06](https://www.youtube.com/watch?v=PD7CSTQSFI0&t=0s) 影片列 NVIDIA、Thinking Machines Lab、Mistral、LangChain 等。NVIDIA 3/16 公告的八個創始成員是 Black Forest Labs、Cursor、LangChain、Mistral AI、Perplexity、Reflection AI、Sarvam、Thinking Machines Lab,首個專案是 Mistral 與 NVIDIA 共同開發的基座模型。
- [2:25](https://www.youtube.com/watch?v=PD7CSTQSFI0&t=135s) 影片**推測**其他成員可能拿同一基座各自後訓練(Cursor 做寫程式、Perplexity 做搜尋),形成意外的消融實驗。這是猜想,不是公告。

## 二、授權

- [1:05](https://www.youtube.com/watch?v=PD7CSTQSFI0&t=55s) Mistral 從早期的 Apache 2.0 轉向「ecosystem open weight」;[1:37](https://www.youtube.com/watch?v=PD7CSTQSFI0&t=87s) 影片認為它是 Kimi K3.1、DeepSeek V4.1 Flash 與 Mistral 5 三者中限制最多的。
- InfoWorld:模型卡要求年營收逾 10 億美元的組織另簽合約,**自家內部自架也算**;營收、關係企業、衍生作品沒有定義清楚。導入前請法務看原文。

## 三、架構、推論與價格

- [4:42](https://www.youtube.com/watch?v=PD7CSTQSFI0&t=272s) MoE 越來越稀疏:影片稱從 8、128 個專家到 512 個路由專家、每 token 啟用 10 個(未能核實)。
- [5:02](https://www.youtube.com/watch?v=PD7CSTQSFI0&t=292s) 影片稱約比 DeepSeek V4.1 小 23%、比 Kimi K3.1 小 85%。以 552B 主幹(DeepSeek V4.1 Flash,不含 N-gram)與 2.8T(Kimi K3 系列,假設 K3.1 同級)核算相符。
- [5:31](https://www.youtube.com/watch?v=PD7CSTQSFI0&t=321s) Nano 權重以 MXFP4 發布,可放進一張 H100(週報筆記另記模型卡稱 H100 或 H200)。
- [5:43](https://www.youtube.com/watch?v=PD7CSTQSFI0&t=333s) 每百萬 token:

| 型號 | 輸入 | 快取輸入 | 輸出 |
|---|---|---|---|
| Nano | $0.105 | $0.0125 | $0.30 |
| Flash | $0.21 | $0.025 | $0.60 |

- [0:22](https://www.youtube.com/watch?v=PD7CSTQSFI0&t=12s) 影片稱在開源模型中排第三,落後 Kimi K3.1 與 DeepSeek V4.1;[0:34](https://www.youtube.com/watch?v=PD7CSTQSFI0&t=24s) 開源與閉源差距約 3 到 6 個月(影片判斷)。
- [6:41](https://www.youtube.com/watch?v=PD7CSTQSFI0&t=391s) 比較困難的例子:Inkling2 mini 用 [[looped-transformers-universal-transformer-latent-reasoning-caleb|looped transformer]],DeepSeek 與 Qwen 有不計入主幹的 N-gram 記憶。

## 應用案例

1. **選本地模型:** 先固定硬體(例如一張 80 GB 卡),列出各模型能放得下的版本,跑自己的 30 題任務集,比成功率與每題成本,不比參數量。
2. **公司導入前:** 授權檢查表加一欄「營收門檻是否含內部使用」。超過門檻就把洽談時間算進專案時程,或改選 Apache/MIT 模型。
3. **估 API 帳單:** 每月 1 億輸入(其中 8 成命中快取)加 2,000 萬輸出,用 Flash:0.2 億 x 0.21 + 0.8 億 x 0.025 + 0.2 億 x 0.60,即 4.2 + 2 + 12 = 18.2 美元。

## 附錄:查證紀錄

| 項目 | 判定 | 依據 |
|---|---|---|
| 規格、價格、公開預覽(12/17) | 已核實 | Mistral 文件 release note |
| 與 NVIDIA 共同預訓練 | 已核實 | Mistral 公告頁 |
| 聯盟日期、成員、首個專案 | 已核實 | NVIDIA 新聞稿 |
| 年營收 10 億美元門檻 | 已核實(二手) | InfoWorld 引模型卡;HF 模型卡本身需登入,未讀 |
| 512 專家、每 token 10 個 | 未能核實 | 公告頁沒寫 |
| 排名與差距月數 | 未能核實 | 影片判斷,未讀排行榜 |

## 相關筆記

- [[ai-morning-news-weekly-2026-12-15-to-12-19-juya]] — 同週的發布摘要(3.3 節)
- [[qwen38-27b-local-economics-and-august-checkpoint-wave]] — Nemotron 聯盟與本地模型經濟學
- [[moe-mixture-of-experts-from-ffn]] — 稀疏專家的基本原理
- [[qwen4-ngram-table-editable-memory-write-delete-mubit]] — 不計入主幹的 N-gram 記憶
- [[china-frontier-model-gap-compute-distillation-post-training-why-qq]] — 開源與閉源、中美模型差距

## 來源

- 影片:https://www.youtube.com/watch?v=PD7CSTQSFI0
- [Mistral 文件:Mistral 5 公開預覽](https://docs.mistral.ai/resources/release-notes/2026-12-17-mistral-5-nano-and-flash-public-preview)、[Mistral 公告](https://mistral.ai/news/mistral-5/)、[NVIDIA:Nemotron Coalition](https://nvidianews.nvidia.com/news/nvidia-launches-nemotron-coalition-of-leading-global-ai-labs-to-advance-open-frontier-models)、[InfoWorld:授權門檻](https://www.infoworld.com/article/4263203/mistral-5-open-weight-models-put-a-1b-revenue-gate-on-enterprise-use.html)
