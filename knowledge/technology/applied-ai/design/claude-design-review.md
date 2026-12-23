# Claude Design 使用評測:AI 設計工具,以及設計師的核心競爭力往哪移動

**主題分類:** AI / 應用 — AI 設計工具
**來源:** YouTube〈Claude Design 使用評測,又一批新創公司遭殃?〉(Gary Chen,2026-04-21,約 14 分;依繁中逐字稿整理)
**整理日期:** 2026-05-30

---

## 1. Claude Design 是什麼

Anthropic 推出的 AI 設計工具(目前 research preview、只能在瀏覽器操作),能生成 **影片、簡報、網頁、產品 prototype**,並可建立 **design system**。解的痛點:用 AI 從零做 app 最卡的不是後端,是 **UI/UX**——你只能一直說「再漂亮一點、再有設計感一點」卻講不清哪裡怪。

---

## 2. 五個功能實測(作者把自己的 Personal Brain 小工具原始碼丟進去,提示詞極簡)

| 功能 | 評分 | 心得 |
|---|---|---|
| **簡報** | ~60 | 視覺 OK 但要調。**技巧:先讓它做動畫影片、再轉成可翻頁 deck,層次感更好**;pitch deck 可讓它自己研究市場/競品/財務 |
| **Landing page** | ~80 | 最適合個人創業者(產品要行銷頁);精修約 1 小時可上線 |
| **Prototype** | ~85(最愛) | 會 **先問一連串問題**(目標裝置/族群/核心功能/無障礙/視覺風格)再生成 |
| **影片** | 出乎意料 | 不是 Canva 簡報式,而是 **motion graphics** 風格;複雜工作流仍偏好 Remotion |
| **Design system** | — | 從 Figma UI kit 或程式碼建立(顏色/字體比例/間距/圖示),逐項審核;約 10 分鐘、**吃大量 token,但 token pool 在 Opus/Sonnet 之外分開計算,不影響日常開發** |

> **重要心得:** ①**先思考再生成 > 生成再修改**——prototype 問的那些問題是在「強迫你把模糊的東西說清楚」;②目前所有 AI 設計工具的 **共同天花板 ≈ 幫你做 90%,最後 10% 仍得手動**;③體驗還不穩、常要重試(preview 階段)。

---

## 3. 商業佈局:程式碼成為知識工作者的通用媒介

> 以前做動畫要 After Effects、做網頁要 Figma + 工程師、做 app 要設計 + 工程團隊;**現在底層全是程式碼,而程式碼生成成本趨近於零** → 用自然語言就能做完。

Anthropic 的拼圖:**Claude Code(工程師)+ [[claude-cowork-vs-chat-four-questions|Claude Cowork]](非技術上班族)+ Claude Design(設計)** = 把知識工作者從頭到尾的工作都包了。Claude Design 不是獨立產品,是大局裡的一步棋。

**誰會受衝擊:**
- **Gamma**(簡報/提案):與 deck 功能重疊最高;且 Claude Design 做完可再用 Claude Code 轉成互動網頁,同一工具完成。
- **Lovable**(app UI 生成):Anthropic 同時有 Design + Code,護城河薄;但其客群更專一、有先行者黏性。
- **Figma**(設計師↔工程師共用設計檔):當程式碼成通用輸出格式,**這個「中間層/翻譯層」的必要性大幅降低**(工程師可直接用 HTML/CSS)。遷移成本大故有緩衝,但方向清楚——問題是「何時」而非「會不會」。

---

## 4. 應用案例:設計師怎麼辦?品味 = 「什麼該存在」的判斷

執行層被 AI 接管是必然,人的角色往 **決策層** 移動(同工程師:不再每行自己寫,而是設計架構/harness、審核;對照 [[karpathy-software-3-0]])。

> **onboarding 範例:** Claude Design 生成 6 步(姓名/年齡/用途/通知/語言/付費),視覺漂亮。**但有品味的人第一反應是「6 步太多,用戶第三步就流失」**——刪到只留姓名+用途,把付費方案移到用戶體驗到 aha moment 後再跳。AI 知道「漂亮的 onboarding 長什麼樣」(看過幾百萬個 app),但 **不知道你的用戶在哪步開始覺得煩、你的核心價值主張是什麼**。

**品味不是審美偏好,是「什麼該存在、什麼不該存在」的判斷能力**:你的 app 是解決真實問題還是滿足技術好奇?目標用戶已有痛點還是要你創造需求?這些 AI 答不了(它沒有你的人生經驗與市場觀察)。

> **當打造產品的成本趨近於零,「選擇打造什麼」的決策變得極其珍貴。** AI 把「怎麼做」的成本壓到近零,但 **沒辦法幫你縮短累積判斷力的時間**;它把執行門檻拉平,讓「做對的事」更重要。設計師的新門檻:**判斷 AI 輸出哪 80% 能用、哪 20% 要改、最重要的是往哪個方向改**——更難但更值錢。**工具的天花板,由你的品味決定。**

---

## 相關筆記

- [[opendesign-claude-code-design-workbench-yaha]] — 用本機 Claude Code 當引擎的開源設計工作台,含權限與安裝範圍提醒
- [[diagram-design-skill-rules-not-model-yaha]] — 同主題:diagram-design:Claude Code 畫圖 Skill 為什麼沒
- [[nano-banana-3-layers-transparent-svg-model-card-juya]]:Nano Banana 3 的圖層拆分與可編輯 SVG,對照寫 SVG 路線

## 來源

- [YouTube:Claude Design 使用評測,又一批新創公司遭殃?(Gary Chen)](https://youtu.be/Z613KdxJpKg)
