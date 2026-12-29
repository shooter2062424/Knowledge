# Claude Opus 5.6 與 Sonnet 5.6:單價不變、帳單會變,遷移有坑,部分研究會改派舊模型

> 整理自兩支 2026-12-22 影片:**Why QQ**〈[Claude Opus 5.6 vs Sonnet 5.6:多花一倍单价买 Opus 值吗?](https://www.youtube.com/watch?v=hvof8sOmj1E)〉(7 分 58 秒,官方 zh-Hans 字幕)與 **Agent 煉金術士**〈[最新模型大戰!Claude vs ChatGPT 該選誰?](https://www.youtube.com/watch?v=xOHkyxlJcn0)〉(10 分 2 秒,字幕軌)。
> 官方來源:[公告](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)、[system card](https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card)、遷移指南。整理日期 2026-12-23。
> 立場揭露:本筆記由 Claude 模型整理,評的是自家公司的模型;跑分多為廠商或單一評測機構數字,選型請用自己的工作實測。

## 重點整理

1. **12/21 發布,API 單價與 5.5 相同**:Sonnet 每百萬 token 輸入 2 / 輸出 10 美元,Opus 4 / 20 美元。
2. ⭐ **單價沒變,帳單會變**:Sonnet 5.6 在 Claude Code 預設值下約貴 10%;API 預設 effort 從 high 改 medium。
3. ⭐⭐ **遷移會踩**:關閉 thinking 的舊寫法回 400;結構化輸出可能 HTTP 200 卻不合 schema。
4. ⭐ **密碼學等研究、LLM 預訓練研究會改派舊模型**;API 要自行 opt in,否則直接 `refusal`。
5. 開更高 effort,FrontierCode 分數幾乎不動,成本差約 10 倍。
6. Artificial Analysis 總分 Opus 5.6(max)65、GPT-6.3 Astra 61;但 Astra 每任務較便宜也較快,且有子項勝出。

## 一、發布與價格(已核實)

| | Sonnet 5.6 | Opus 5.6 |
|---|---|---|
| 輸入 / 輸出(美元,每百萬 token) | 2 / 10 | 4 / 20 |
| Claude App | 付費方案可用;免費版預設可用 | 付費方案可用 |

兩支影片沒講:Enterprise 預設關閉,要 owner 開啟;Opus 5.6 API 要求 30 天資料保留(符合 ZDR 資格者除外);fast mode 8 / 40 美元。

## 二、成本:看「每張完成的工單」

```mermaid
flowchart TD
    A["單價相同"] --> B["Claude Code 預設:Sonnet 5.6<br/>拉更多工具進 context,約貴 10%"]
    A --> C["effort 越高,思考與工具呼叫越多"]
    B --> D["每任務成本改變"]
    C --> D
    D --> E["加上失敗重試與人工審查<br/>除以真正交付數"]
```

FrontierCode 2.0(132 題各跑 5 次取平均,system card 第 223 頁):

| 模型 | 分數(各自最佳 effort) |
|---|---|
| Opus 5.6(Xhigh) | 57.6% |
| Sonnet 5.6(Xhigh) | 52.1% |
| Opus 5.5(Max) | 47.3% |
| Sonnet 5.5(Max) | 42.2% |

- Opus 5.6 五個檔位分數 55.7%–57.6%,平均每任務成本 **1.28 美元(Low)到 12.68 美元(Max)**。官方明說各分數來自單次執行,小差距可能沒意義;Max 有 31 次未評分,成本可能低估。
- Sonnet 5.6:Low 42.1% 到 Xhigh 52.1%,成本 0.48 到 3.79 美元。
- [4:34](https://www.youtube.com/watch?v=hvof8sOmj1E&t=264s) Terminal-Bench 68.8% 對 67.9%(Sonnet 5.5 對 5.6),小於一個標準誤(±1.8),不能說退步。
- 設計錯誤「多修 34%」與影片案例「11 處修 10 處」是廠商自測,公告未附方法;後者只是影片挑入的子樣本。

## 三、遷移清單(官方遷移指南,已核實)

| 會壞的地方 | 說明 |
|---|---|
| `thinking: {"type": "disabled"}` 或 `"between_tools"` | 回 400;改 `adaptive` 加 `output_config.effort: "low"` |
| `thinking: {"type": "enabled", "budget_tokens": N}` | 400 |
| `stop_reason: "schema_enforcement_failed"` | 結構化輸出或 strict tool use,**HTTP 200** 但內容缺漏或沒寫完(Bedrock 回 400) |
| 讀 `content[0].text` | 回應可能以 `thinking` 區塊開頭 |
| 修改先前回合 | 預設回 400 |
| `tool_choice` 為 `any` / `tool`、`temperature` / `top_p` / `top_k`、prefill | 400 |
| thinking 摘要 | 該段推理結束才到,不能拿來驅動進度條 |

另有 computer use、text editor 工具版本限制等,見遷移指南全文。

## 四、安全分類器改派(影片說法需修正)

| 範圍 | Opus 5.6 | Sonnet 5.6 |
|---|---|---|
| 多數密碼學、數論、複雜度理論、量子演算法研究 | 改派 Opus 5.5 | 改派 Sonnet 5.5 |
| 預訓練資料、tokenizer、架構、optimizer、scaling | 改派 Opus 5.5 | **沒有這個分類器** |

- [7:24](https://www.youtube.com/watch?v=xOHkyxlJcn0&t=434s)「不到千分之一」**只指預訓練分類器**(單位是 session),不含密碼學;密碼學比例官方沒給。⚠️ 需修正。
- fine-tuning 官方寫的是「不打算擋」,不是保證不受影響。
- **API**:阻擋照樣生效,改派要帶 `fallbacks: "default"` 與 beta header `server-side-fallback-2026-07-01`,否則拿到 `stop_reason: "refusal"`。
- 背景見 [[anthropic-pretraining-research-block-compute-multiplier-pulling-up-ladder-agent-alchemist]]。

## 五、對 GPT-6.3 Astra

Artificial Analysis(即時頁面,雙方 max 檔,Opus 分數含改派舊模型作答):

| 項目 | Opus 5.6 | Astra |
|---|---|---|
| Intelligence Index v5.1 | 65(xhigh 62) | 61 |
| AA-Omniscience(指數分,非正確率) | 69 | 43 |
| AutomationBench-AA | 91.8% | 82.4% |
| GDP.pdf(專業長文件) | 42.0% | 47.6% |
| Terminal-Bench 4.1 | 73.2% | 66.2% |
| FrontierCode-AA 2.0 | 50.9% | 48.4% |
| 每任務成本 / 時間 | 11.56 美元 / 25.7 分 | 8.06 美元 / 16.4 分 |

Astra 另在 Terminal-Bench-Science 與 FrontierPhysics 勝出。Opus 開 high 就有 61 分,每任務只要 2.20 美元。

影片自己引的創作者意見並不一致:3D 場景多偏 Astra;Matt Shumer 表示只能訂一個會選 Codex([4:40](https://www.youtube.com/watch?v=xOHkyxlJcn0&t=270s)),影片結論卻是先選 Claude。

同日 OpenAI 發表 Voyager 計畫與 GPT-Ada,只給少數企業與研究機構(已核實)。

## 六、官方示範數字

| 說法 | 判定 |
|---|---|
| 答案外洩題「用了卻不說」:Opus 17.3% 降到 3.3%(Sonnet 是 11.7% 到 3.3%) | ✅;題組與評分器改過,不能比舊 system card |
| BenchCAD 65.3% 到 91.4%(有工具) | ✅ |
| 144 片拼圖 5/5 對 0/5 | ✅;僅 5 次 |
| 貨櫃港 360 對 89 | ❓ 公告、產品頁、system card 文字都找不到 |

## 七、Mia 三題「藏答案」實測

影片:Mia 码上 AI〈[Claude Opus 5.6 實測:搭千與千尋小鎮、登月、拼圖](https://www.youtube.com/watch?v=2XuCgGrO1pk)〉(2026-12-23,13 分 28 秒)。無字幕,Whisper 轉錄,非官方字幕;沒有看畫面。下表數字來自她的[公開提示詞與結果頁](https://miaainow.com/claude-opus-5-6/),是個人單次測試,本篇沒有重跑。說明欄有頻道會員與自家網站連結;片中稱推薦民宿沒拿推廣費。

| 題目 | 時間 | Opus 5.6 | 其他 |
|---|---|---|---|
| 63 片《星空》拼圖 | [2:38](https://www.youtube.com/watch?v=2XuCgGrO1pk&t=148s) | 2 分 03 秒,63 拖 63 對(先看 75 秒) | Astra 2 分 35 秒全對;Skydive 3 分 14 秒、拖 230 次;Opus 5.5 12 分 45 秒、拖 123 次 |
| 銀山溫泉 3D(15 張照片給模型,4 張藏起) | [4:16](https://www.youtube.com/watch?v=2XuCgGrO1pk&t=246s) | 9 點平均偏 6 像素(圖寬 1920),81 分鐘、17.91 美元 | Astra 偏 27,80 分鐘、約 23 美元 |
| 阿波羅 11 落月外部視角,對 22 個高度 | [7:57](https://www.youtube.com/watch?v=2XuCgGrO1pk&t=467s) | 21/22,11.78 美元(加五條修改意見的第二版共 16.29) | Sonnet 5.6 22/22、8.84 美元;Opus 5.5 21/22;Astra 19/22、約 39 美元 |

- [9:31](https://www.youtube.com/watch?v=2XuCgGrO1pk&t=561s) 影片沒特別講:舊版 Opus 5.5 也是 21/22,和 5.6 同分。
- 拼圖各家操作條件不同(只有 Skydive 自己握滑鼠),秒差不必當真。
- 官方素材部分已核實:糖漿廣告是模型寫流體模擬與渲染器算出來的;RoboDojo 模擬機器人 82.2% 對 5.5 的 39.4%;辦公流程 AutomationBench 63.0% 輸 Gemini 4 Neon 的 71.0%。
- ⏰ 時效(官方說明,已核實):banked 用量重置 **12/24 晚上 11:59 PT** 到期,要到 Settings > Usage 手動按;用量加倍優惠到 **2027-01-03 下午 4 點 PT**;Claude Duet 每週 500 美元額度到 **1/8**。

**概念補充:留出(holdout)驗證。** 把一部分答案藏起來不給受測者,交卷後才對,量到的才是推斷能力而不是照抄。銀山溫泉那 4 張照片、登月題的 22 個高度都是同一招。限制:4 張照片、9 個點、每題一次,不足以下模型排名;登月題模型自己查了月面照片,考的是查資料加推算,不是憑空想像。

**應用案例:請 AI 對帳時埋一筆。** 自己先手算其中一筆不告訴它,交回來先看這筆;對不上就整份退回。重要工作抽三到五筆、含一筆最難的,不要只抽簡單的。

## 應用案例

**案例 1:API 服務升級 5.6**

先搜程式碼裡的 `thinking`、`temperature`、`tool_choice`、`content[0]`。回應處理先看 `stop_reason`,`schema_enforcement_failed` 與 `refusal` 都不可寫進資料庫。原文沒有的欄位在 schema 裡允許空值,落庫前再查訂單號是否屬於該使用者。

**案例 2:決定團隊預設模型**

拿十張做完的真實工單,Sonnet 與 Opus 各跑一遍,同一檔位。把重試成本加進去,除以能交付的張數,旁邊記人工審查分鐘。這是 [7:41](https://www.youtube.com/watch?v=hvof8sOmj1E&t=451s) 的做法,比看榜單可靠。

**案例 3:研究型工作**

做密碼學或預訓練研究的人,先用幾個代表性請求測會不會被改派;API 端要決定是開 fallback 還是顯式處理 `refusal`,並在紀錄裡存實際回答的模型。

## 附錄:查證紀錄

- 公告、changelog、system card(PDF)、兩份遷移指南、Artificial Analysis 比較頁、OpenAI Voyager 頁,由查證代理下載讀取,本文引用其摘錄。
- 未能核實:貨櫃港數字;Linen 還原度(93.7% / 98.3%)與花費、Simon Willison SVG 測試、Devanshu Goyal 29 題、Reddit 水晶球實測(未追原文);「OpenAI 安全文件沒有限制密碼學與預訓練」。
- system card 節標題在第 222 頁,上述數字在第 223 頁。

## 相關筆記

- [[santa-one-night-fermi-tsp-claude-assumption-audit-mia]] — 同一位主播讓 Claude 排路線,人查假設
- [[claude-sonnet-5-5-release-effort-migration]] — 上一代的 effort 與遷移
- [[architect-replaced-opus-5-6-japan-word-ai-mia-20261227]] — Opus 5.6 的成本案例(建築師測繪 300 歐元 vs 收費 2 萬歐元,未能核實)
- [[claude-opus-5-6-cpu-design-5x-vs-gpt-6-3-astra-mia-20261228]] — 影片稱 Opus 5.6 設計的 CPU 速度是 Astra 的 5 倍,條件未能核實
- [[claude-model-vs-effort-diagonal-fable-low-sonnet-max-agent-alchemist]] — 換模型還是換檔位
- [[anthropic-pretraining-research-block-compute-multiplier-pulling-up-ladder-agent-alchemist]] — 預訓練研究封鎖的脈絡
- [[gemini-4-neon-harness-swe-sweep-12-8-vs-39-why-qq]] — 同一跑分換 harness 差很多
- [[four-ai-buzzer-race-first-two-characters-mia-20261227]] — 同題型的搶答測試,用的是較舊的 Opus 5.5 而非 5.6

## 來源

- [Mia 码上 AI:Claude Opus 5.6 實測(YouTube)](https://www.youtube.com/watch?v=2XuCgGrO1pk)
- [Mia 實測提示詞與結果](https://miaainow.com/claude-opus-5-6/)、[用量重置說明](https://support.claude.com/en/articles/19096155)、[Duet 額度說明](https://support.claude.com/en/articles/18709048)
- [Why QQ:Claude Opus 5.6 vs Sonnet 5.6(YouTube)](https://www.youtube.com/watch?v=hvof8sOmj1E)
- [Agent 煉金術士:最新模型大戰!Claude vs ChatGPT 該選誰?(YouTube)](https://www.youtube.com/watch?v=xOHkyxlJcn0)
- [Anthropic 公告](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)、[System card](https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card)
- [Sonnet 5.6 遷移指南](https://platform.claude.com/docs/en/models/sonnet-5-6/migration-guide)、[Opus 5.6 遷移指南](https://platform.claude.com/docs/en/models/opus-5-6/migration-guide)
- [Artificial Analysis 比較頁](https://artificialanalysis.ai/models/comparisons/claude-opus-5-6-vs-gpt-6-3-astra)、[OpenAI Voyager](https://openai.com/index/voyager)
