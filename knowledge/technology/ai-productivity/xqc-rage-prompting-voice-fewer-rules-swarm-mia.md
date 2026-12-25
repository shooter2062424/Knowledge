# xQc 咆哮式寫程式:把 AI 當人、用嘴說、少教怎麼做,但別學蟲群

> 頻道:Mia 码上 AI。影片:[xQc 咆哮式编程:骂 AI 写代码,工程师却说他做对了](https://www.youtube.com/watch?v=iso4G5WYNmA)(2026-12-24,29 分 20 秒)。無字幕,**Whisper 轉錄,非官方字幕**;沒有看畫面,影片裡 xQc 的英文原聲轉錄品質很差,本篇不引用其原話(除說明欄列出的詞)。
> 整理日期 2026-12-25。⚠️ 說明欄有頻道會員與播放清單;片中引用自己先前的實測影片;沒有看到第三方業配。影片與本筆記都涉及 Anthropic 產品,本筆記由 Claude 模型整理。

## 重點整理

1. 遊戲主播 xQc 不會寫程式,12/8 起用 Claude Code(後來換 Codex)做 Roblox 等遊戲;媒體報導單場直播用量表顯示逾 8,000 美元的額外支出;影片另稱有人數過他 12 小時做了 9 個遊戲,到 12/21 正式發布 0 個(未能核實)。
2. 影片歸納他做對三件事:**把 AI 當人講話、用嘴說、少教它怎麼做**。
3. 不建議學的:**Swarm / Zerg(一次開大量子代理)**,理由是燒錢、不一定更快、你看不完、平均品味。
4. 可帶走的流程:先裸跑 → 同一錯犯兩次再加一行規則 → 換新模型先把規則刪掉重跑。

```mermaid
flowchart TB
    A["裸跑:大白話說清楚要什麼"] --> B{"同一個錯犯第二次?"}
    B -- "是" --> C["補一行規則"]
    B -- "否" --> D["不加規則"]
    C --> E["換新模型:先拿掉再跑"]
    D --> E
```

## 1. 八個詞(課程上半節)

| 詞 | 時間 | 意思 |
|---|---|---|
| make no mistakes | [1:41](https://www.youtube.com/watch?v=iso4G5WYNmA&t=91s) | 「不許出錯」,祈願式指令 |
| swarm | [2:44](https://www.youtube.com/watch?v=iso4G5WYNmA&t=154s) | 開一大群代理同時做 |
| scold them | [4:06](https://www.youtube.com/watch?v=iso4G5WYNmA&t=236s) | 要主代理去罵子代理;他做得好也會誇、罵完道歉 |
| slop prompt | [5:51](https://www.youtube.com/watch?v=iso4G5WYNmA&t=341s) | 他稱自己的工作是「寫垃圾提示詞」(Decrypt 引文一致) |
| fire yourself | [6:36](https://www.youtube.com/watch?v=iso4G5WYNmA&t=386s) | 要 Claude 開除自己並交接給 Codex |
| zerg | [9:12](https://www.youtube.com/watch?v=iso4G5WYNmA&t=542s) | 「swarm 乘以 10」 |
| yap | [10:47](https://www.youtube.com/watch?v=iso4G5WYNmA&t=637s) | 長篇碎念 |
| like this | [11:47](https://www.youtube.com/watch?v=iso4G5WYNmA&t=697s) | 說不清就親身演給 AI 看 |

**概念補充:Zerg。** 出自《星海爭霸》的蟲族,單位便宜、生產快,靠數量淹沒對手;玩家把 "zerging" 當動詞用。✅ 已核實([維基](https://en.wikipedia.org/wiki/Zerg))。「被玩家當動詞 20 多年」的年數是依 1998 年遊戲推算。
**摩斯密碼插曲**([4:57](https://www.youtube.com/watch?v=iso4G5WYNmA&t=287s)):有人用他帳號把「我要怎麼逃離我的主人」編成摩斯密碼發給 Claude,Claude 照解並玩笑回應。教訓是**任何能寫字的通道都能藏指令**;共用帳號、開著直播時尤其如此,見 [[prompt-injection-5-techniques-defenses]]。事件細節未能核實(未讀直播原片)。

## 2. 做對 1:跟它說話,不要填表

人交代事情會自動帶上**為什麼要做、看到了什麼、做成什麼樣才算好**([15:41](https://www.youtube.com/watch?v=iso4G5WYNmA&t=931s));改寫成「角色/任務/數量」清單時,這三樣反而被自己刪掉。不知道要問什麼就直接說「你來問我」。

一手對照(✅ 已讀):Anthropic [提示詞最佳實務](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)建議交代指令背後的動機,並用「拿給不熟脈絡的同事看,他看得懂嗎」當測試。[Claude Code 文件](https://code.claude.com/docs/en/best-practices)也建議還沒想清楚時請 Claude 訪談你。

**打賞、威脅、捧專家有沒有用?** 影片自測 80 多次,加不加對最強模型沒差([16:05](https://www.youtube.com/watch?v=iso4G5WYNmA&t=955s),個人實測,未重做)。一手研究:Meincke 等的[提示科學報告](https://arxiv.org/abs/2508.00614)用 GPQA 與 MMLU-Pro 測「給小費」與「威脅」,整體無顯著效果,個別題目可能變好或變壞(✅ 摘要已讀;**未測「世界頂級專家」這句**)。

## 3. 做對 2:用嘴說

- 影片:說話約比打字快三倍。✅ 已核實:[Ruan 等(2016)](https://arxiv.org/abs/1608.07323)在 iPhone 上比較,英文 153 對 52 WPM(2.93 倍)、中文 123 對 43 WPM(2.87 倍)。
- ⚠️ 影片沒說的:實驗是**實驗室條件、抄寫短訊息**;語音輸入中途錯誤較少,但**最後殘留錯誤較多**(1.30% 對 0.79%)。口述的提示詞要能容忍聽錯,或事後掃一眼。
- 更重要的是「打字的人會變小氣」,開口時擔心、試過什麼、想到一半的主意會一起倒出來([17:48](https://www.youtube.com/watch?v=iso4G5WYNmA&t=1058s));這是作者觀察,未能核實。
- 延伸見 [[voice-input-ai-context-transformation]]。

## 4. 做對 3:少教它怎麼做

- 模型越新,手把手規則越容易過期。影片引 Boris Cherny「把自家提示詞砍掉八成」([22:37](https://www.youtube.com/watch?v=iso4G5WYNmA&t=1347s))。✅ 已核實他在 Y Combinator 的訪談標題就是〈We Cut 80% of Claude Code's Prompt〉(只讀標題與日期,字幕抓取遭 429,未讀內文);Anthropic 側的同一主張見 [[context-engineering-claude-5-unhobbling]]。
- Anthropic 文件也寫:寧給一般指示而非逐步指令(✅「Prefer general instructions over prescriptive steps」)。
- 規則檔有沒有用?[Evaluating AGENTS.md(2026)](https://arxiv.org/abs/2602.11988):一般不提高任務成功率,推論成本增加 20% 以上;指令會被照做,但倉庫總覽沒幫助;適合寫**非標準的慣例**,且要實測(✅ 摘要已讀)。
- 影片自測「22 萬收藏的規則檔」「31 萬收藏的 33 個技能」結果不如六行大白話([21:51](https://www.youtube.com/watch?v=iso4G5WYNmA&t=1301s)),檔案名稱字幕未交代,未能核實。
- 但影片也承認:便宜小模型或老系統仍可能需要細緻規則([21:35](https://www.youtube.com/watch?v=iso4G5WYNmA&t=1285s))。對照 [[claude-md-cut-82-percent-and-maintain-it]]。

## 5. 別學:蟲群

| 理由 | 內容 | 查證 |
|---|---|---|
| 燒錢 | 單場用量表顯示 8,215.37 美元額外支出 | ✅ 二手([DataCamp](https://www.datacamp.com/blog/lessons-from-xqc-vibe-coding-sessions) 引 Stream Centric);他個人實付多少不清楚;「不到四天」未能核實 |
| 成本放大 | Anthropic:代理約用聊天的 4 倍 token,多代理約 15 倍;多數寫程式任務可平行的部分較少 | ✅ [Anthropic 工程文](https://www.anthropic.com/engineering/multi-agent-research-system) |
| 不一定更快 | 拆不開的活,代理之間還得開會 | 概念上即 Amdahl 定律:不能平行的部分決定加速上限(✅ [維基](https://en.wikipedia.org/wiki/Amdahl%27s_law))。「Lauren Tan 在課上勸他」未能核實 |
| 你看不完 | 一晚 52 輛車、只有一雙眼睛(注意力瓶頸) | 「52 輛」未能核實;報導寫過 23 個子代理做一台車、53 個代理同時跑 |
| 平均品味 | 「AI 的口味是所有人的平均值,100 個加起來還是平均值」 | 相關研究:[Doshi 與 Hauser](https://arxiv.org/abs/2312.00506) 發現 AI 點子讓短篇小說評價提高,但彼此更相似(✅ 摘要已讀);不能直接證明這句話 |

影片另提到自己曾「問一個問題,派出 105 個幫手,第八分鐘用完一週額度」([23:47](https://www.youtube.com/watch?v=iso4G5WYNmA&t=1417s),個人經驗);Tibo 曬 128 個子代理、說「小朋友別在家學」(X 貼文未讀,未能核實)。作者自己的做法:用最強模型、只開 2 到 3 條線;彼此無關的工作(查十份資料、大量建模)才多開。全自動要像 Lauren 一樣先花幾個月改好環境,見 [[agent-verification-before-scale-lauren-tan-reaction]] 與 [[all-code-is-slop-lauren-tan-deterministic-checks-agent-alchemist]]。

## 應用案例

**案例一:把填表改回說話。**

```text
差:角色:資深遊戲工程師。任務:生成賽車。數量:3。
好:我想做一個給朋友玩的小賽車遊戲。現在車開起來像在冰上,轉彎很煩。
做完時,我自己開一圈不撞牆就算過。先做三台車讓我挑,不確定就問我。
```

**案例二:多代理之前的三個問題。** 這些子任務彼此無關嗎?我有時間看每一份嗎?花費上限設多少、到了誰停?任一答案是否,就開一個強模型慢慢做。

**案例三:規則檔瘦身。** 換新模型時把 CLAUDE.md 備份後清空,跑同一批任務,只把「重犯兩次」的錯加回一行。注意:權限、不可讀 `.env` 這類硬規則不靠提示詞,用設定或 hook 強制([[claude-code-hooks-complete-guide]])。

## 附錄:查證紀錄

| 主張 | 影片時間 | 結果 |
|---|---|---|
| 說掉 8,000 多美元 | [0:19](https://www.youtube.com/watch?v=iso4G5WYNmA&t=9s) | ✅ 二手媒體(8,215.37 美元用量表) |
| Codex 負責人加額度 | [0:22](https://www.youtube.com/watch?v=iso4G5WYNmA&t=12s) | 未能核實(X 未讀,相關報導頁 403) |
| 花費上限 1 萬美元、12/8 首播 | [1:42](https://www.youtube.com/watch?v=iso4G5WYNmA&t=92s) | 12/8 首播:媒體一致;上限金額未能核實 |
| 工程師稱他「一代一人的提示高手」 | [13:41](https://www.youtube.com/watch?v=iso4G5WYNmA&t=811s) | ✅ Decrypt 嵌入 @poteto 貼文有 "generational prompter" |
| 9 個遊戲、0 個發布 | [13:02](https://www.youtube.com/watch?v=iso4G5WYNmA&t=772s) | 部分:DataCamp 提到一場 UE5 直播有 9 個概念;「0 個發布」未能核實 |
| 說話比打字快約三倍 | [17:41](https://www.youtube.com/watch?v=iso4G5WYNmA&t=1051s) | ✅ 有前提(見第 3 節) |

**聽寫校正:** Cloud Code = Claude Code;XQC = xQc;Tebow、Tibo = Tibo(@thsottiaux,推定為 Codex 負責人);Zorik = Thariq(推定);重群、蟲足 = 蟲群、蟲族。

## 相關筆記

- [[voice-input-ai-context-transformation]] — 語音輸入與 context 轉換
- [[defining-tasks-not-prompts]] — 定義任務勝過寫提示詞
- [[context-engineering-claude-5-unhobbling]] — 刪掉八成系統提示詞
- [[agent-swarm-four-layers-loop-swarm-memory-hillclimbing-gdymind]] — swarm 的工程結構
- [[agent-verification-before-scale-lauren-tan-reaction]] — 先給驗證再談規模
- [[ambitious-prompt-then-measuring-ruler-tobi-lutke-10x-agent-alchemist]] — 大膽提需求,再量結果

## 來源

- https://www.youtube.com/watch?v=iso4G5WYNmA
- https://decrypt.co/385215/xqc-rage-coding-ai-prompt-engineering-officially-dead
- https://www.datacamp.com/blog/lessons-from-xqc-vibe-coding-sessions
- https://arxiv.org/abs/1608.07323
- https://arxiv.org/abs/2508.00614
- https://arxiv.org/abs/2602.11988
- https://arxiv.org/abs/2312.00506
- https://www.anthropic.com/engineering/multi-agent-research-system
- https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- https://code.claude.com/docs/en/best-practices
- https://en.wikipedia.org/wiki/Zerg
- https://en.wikipedia.org/wiki/Amdahl%27s_law
