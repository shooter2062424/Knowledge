# 別盡力而為，做出取捨:一位 Google Tech Lead 的三句話(取捨、Context、影響力)

**主題分類:** 職涯 / 職場：工作優先順序、決策品質、影響力判斷
**來源:** 使用者貼上的社群貼文(作者自述在 Google 工作期間，其 Tech Lead 說過的話;作者與原連結未提供)
**整理日期:** 2026-12-13

> 📌 性質：個人經驗分享，不是研究。作者身分、任職經歷與話語原文都無法核實，以下把三句話當成「工作原則」整理，並對照可查的一手管理文獻(Netflix 文化手冊、Will Larson、艾森豪)。

---

## 重點整理

- **取捨:** 事情多到做不完時，不要說「我會盡力做完」。不重要的事就 push back,把時間留給真正重要的事。這是在講機會成本：答應一件事，就等於默默放掉另一件。
- **Context:** 好的決策者不一定邏輯特別強，差別常在掌握了多少 context(全貌)。Netflix 文化手冊的「context not control」也是同一個方向：主管給團隊足夠的 context 和清晰度，讓他們自己做好決定，而不是事事親自把關(已核實，見附錄)。
- **影響力:** 「如果你做的 UI 改動，使用者不會特地寫信謝謝你，那它可能沒那麼重要。」這是一個很便宜的影響力測試。Will Larson 把「容易做、影響小」的工作叫 snacking,把「影響小但很顯眼」的叫 preening(已核實)。
- **三句話其實是同一件事:** 先掌握 context,才知道什麼重要;知道什麼重要，才敢取捨;用「使用者會不會在乎」檢查自己有沒有取捨錯。
- **限制:** 「寫信感謝」是經驗法則，不是指標。無障礙、穩定性、安全這類工作，使用者通常感受不到，但做壞了才會被注意到(見 §三)。

```mermaid
flowchart LR
    A["掌握 context<br/>(全貌、目標、限制)"] --> B["判斷什麼重要"]
    B --> C["取捨<br/>重要的投入、不重要的 push back"]
    C --> D["影響力檢查<br/>使用者會在乎嗎?"]
    D -- "不會在乎" --> E["降級、延後或不做"]
    D -- "會在乎 / 做壞會出事" --> F["優先投入"]
    E --> A
    F --> A
```

---

## 一、「別盡力而為，做出取捨」

「我會盡力」聽起來負責，實際上有兩個問題:

1. **把排序的責任丟回給未來的自己。** 每件事都說好，等於沒做決定。等到期限前一起爆掉，才被迫用最差的方式取捨。
2. **對方拿不到真實資訊。** 對方以為你會做完，就不會去找別人或調整計畫。

做法是把「盡力」換成明確的取捨句型:

| 不要說 | 改成說 |
|---|---|
| 我盡量這週做完 | 這週我只能做 A 和 B。C 要等下週，或你覺得 C 比 B 重要，我們就換 |
| 好，我來看看 | 這件事目前排在 X 後面，預計 Y 日才會開始。如果比 X 急，請告訴我 |
| (默默加班) | 這三件都要的話，品質或時程要放掉一項，你希望放哪個? |

艾森豪的「重要 vs 緊急」也常被拿來支撐這種排序。Wikipedia 引用他 1954 年在世界基督教協進會第二屆大會的演講:「I have two kinds of problems, the urgent and the important. The urgent are not important, and the important are never urgent.」他自己說這句話是轉述一位未具名的「前大學校長」,不是他原創(已核實 Wikipedia 引文與註腳;演講原文未讀)。

## 二、「先了解 context」

Tech Lead 的論點是：很會做決策的人，差別常在 context,而不是邏輯。這和一般直覺相反，但在工程團隊裡很常見:

- 同一個「要不要重構這個模組」的問題，知道「下一季這個模組要被整個換掉」的人，一秒就能回答。
- 不知道的人，再嚴謹的分析也只是在錯的前提上推理。

Netflix 文化手冊把這件事寫成管理原則:

> 「We expect managers to practice context not control — giving their teams the context and clarity needed to make good decisions instead of trying to control everything themselves.」

手冊還說，他們以「資深主管做的決定越少越好」為傲，並強調 context not control 不等於放手不管(已核實，讀 jobs.netflix.com/culture 原文)。

**怎麼補 context:**
- 讀上游文件：產品需求、季度目標(OKR)、事故報告、設計審查紀錄。
- 問「為什麼」到第二層：這個需求是誰要的?他想解決什麼?不做會怎樣?
- 參加不屬於自己的會議(旁聽就好)，看決策是怎麼被做出來的。
- 主動問 Tech Lead:「如果是你，會怎麼排這三件事?為什麼?」理由比答案更值錢。

## 三、「使用者會寫信謝謝你嗎?」

這句話的用意是快速過濾「自己覺得很棒、但使用者無感」的工作，例如把按鈕圓角從 4px 改成 6px、重排一個很少人打開的設定頁。

Will Larson〈Work on what matters〉(2020-09-10)把這類陷阱分成幾種(已核實原文):

- **Snacking(吃零食):** 容易做、影響小的工作。Larson 說這個詞來自 Hunter Walk。
- **Preening(梳妝打扮):** 影響小、但很顯眼的工作，是 snacking 裡特別誘人的一種。
- **Chasing ghosts(追鬼):** 新上任的資深主管把自己熟悉的事誤當成最要緊的事。

他建議優先看：公司是否面臨存亡危機、有空間也有人關注的工作、培養團隊成長、小幅「編輯」團隊做法、把事情做完，以及「只有你能做的事」。

**這個測試的盲點:** 有些工作使用者永遠不會寫信感謝，但非常重要:
- 無障礙(螢幕閱讀器支援)、資安修補、效能退化、資料遷移。
- 判斷方式改成反過來問:「如果這件事做壞了，使用者會寫信來罵嗎?」會罵的，就算沒人會謝，也重要。

---

## 應用案例

1. **衝刺計畫(sprint planning)被塞爆:** PM 一次丟來 5 張單。不要回「我盡量」,改成列出估時與排序:「A、B 本週完成;C、D 依你決定二選一;E 建議下季。」把取捨的決定權攤開，讓 PM 用他掌握的 context 來選。
2. **新人接手陌生模組:** 動手改之前，先花半天讀該模組最近三個月的設計文件和事故報告，再問 Tech Lead 這個模組的未來規劃。常常會發現原本想修的問題，下一季就會被整個改寫掉。
3. **UI 細節 vs 載入速度:** 手上有「調整卡片陰影」和「首頁載入從 3.2 秒降到 1.5 秒」兩件事。用「寫信測試」:陰影沒人會注意，載入慢會讓人抱怨。後者優先。
4. **反例：無障礙修正:** 螢幕閱讀器讀不到結帳按鈕。一般使用者不會寫信感謝，但視障使用者完全無法結帳。用「做壞會不會被罵」反向檢查，這件事應該排在前面。

---

## 附錄：查證紀錄

| 主張 | 一手來源 | 結果 |
|---|---|---|
| 作者在 Google 任職、三句話出自其 Tech Lead | 無(貼文未附作者與連結) | ❓未能核實 |
| Netflix「context not control」:主管給 context 與清晰度，讓團隊自己做好決策 | Netflix Culture Memo 原文 | ✅已核實(原文寫法為小寫 context not control) |
| Netflix 以「資深主管做的決定越少越好」為傲;context not control 不等於放手不管 | 同上 | ✅已核實 |
| Will Larson 定義 snacking(容易、低影響)、preening(低影響、高能見度) | lethain.com〈Work on what matters〉,2020-09-10 | ✅已核實;snacking 一詞 Larson 歸功 Hunter Walk |
| 艾森豪「urgent vs important」出自 1954 年演講，並轉述自一位前大學校長 | Wikipedia〈Time management〉引文與註腳 22、23 | ✅已核實引文;演講原文與 Quote Investigator 頁未讀 |
| 常見的「What is important is seldom urgent…」是艾森豪原句 | 同上 | ⚠️需修正:Wikipedia 所引原句是「The urgent are not important, and the important are never urgent」,常見版本是後人改寫 |

---

## 相關筆記

- [[ten-toxic-manager-traits]] — 反面教材：主管不給 context、事事控制
- [[presentation-three-biases-curse-of-knowledge-primacy-spotlight]] — 知識的詛咒：掌握 context 的人容易忘記別人沒有
- [[lisa-su-mit-commencement]] — 另一位資深領導者的職涯建議
- [[ai-skills-no-raise-nash-bargaining]] — 職場上的談判與取捨
- [[more-ambitious-with-models-altitude-depth-range-rieseberg]] — 工作的高度與深度：做「真正重要」的事

## 來源

- 使用者貼上的社群貼文〈在 Google 工作期間，Tech Lead 說過對我影響最深的幾句話〉(作者與原連結未提供，2026-12-13 貼入)
- [Netflix Culture Memo](https://jobs.netflix.com/culture)
- [Will Larson, Work on what matters (2020-09-10)](https://lethain.com/work-on-what-matters/)
- [Wikipedia: Time management — The Eisenhower Method](https://en.wikipedia.org/wiki/Time_management#The_Eisenhower_Method)
- [Eisenhower Matrix(eisenhower.me)](https://www.eisenhower.me/eisenhower-matrix/)
