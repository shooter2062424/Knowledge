# 每日自動排程備份(session-only cron 的永久記錄)

> ⚠️ **為什麼需要這個檔案:** Claude Code 的 `CronCreate` 排程是 **session-only** 的——Claude 一關閉就消失,而且**每個排程 7 天後會自動到期**(靜默消失,不會通知)。過期期間累積的內容**不會自動補**。
> 本檔保存四個每日排程的**完整 prompt 原文**,新 session 或發現排程消失時,**直接複製下面的 prompt 給 `CronCreate` 即可重建**。

---

## 快速重建流程

1. **先確認現況:** 用 `CronList` 看四個排程還在不在(job id 每個 session 都會變,只能靠時間與內容辨識)。
2. **重建缺的:** 把下方對應章節的 prompt **原文複製**,用 `CronCreate` 建立(`recurring: true` + 對應的 cron 時間)。
3. **⚠️ 重建後立刻跑一次補檢**(不要等隔天),因為過期期間的新內容不會自動補上。
4. 建議**四個一起重建**讓到期日同步,之後好管理。
5. **⚠️ 重建完把新 job id 與到期日寫進下方「最近一次重建」與「變更歷程」,並立刻 commit + `git push origin main`**(使用者 2026-10-24 要求:排程紀錄一律推上 GitHub,換電腦也能恢復)。

### 在另一台電腦恢復排程

本檔是排程**唯一的跨機器紀錄**(cron 本身只活在 session 記憶體裡;`.claude/scheduled_tasks.lock` 只是本機 session 鎖,不含排程內容)。新電腦上:

1. `git clone git@github.com:shooter2062424/Knowledge.git`。⚠️ prompt 內寫死路徑 `C:\Users\shoot\project\Knowledge`,clone 到別處要先把各節 prompt 的路徑改掉。
2. 確認工具:`yt-dlp`(加 `--js-runtimes node`,需 node)、`faster-whisper` + `av`(PyAV)、git SSH 金鑰可推 GitHub。
3. 在該 repo 開 Claude Code,照上面 1–5 步用本檔 prompt 原文 `CronCreate` 重建,並立刻跑一次補檢。

**規則:凡是改到排程(新增/停用/改 prompt/重建),本檔要在同一輪 commit 並 push,不留在本機。**

| # | 排程 | cron | 說明 |
|---|---|---|---|
| A | ⭐ **YouTube 來源總巡檢**(2026-11-07 合併) | `3 7 * * *`(每日 07:03) | 一個排程查 14 個來源:IT咖啡馆 GitHub Weekly、Gary Chen、美投君(核心三,細則在第 1/2/4 節)+ 九個巡檢頻道(第 5 節) |
| B | ⭐ `new/` 收件匣 | `37 8 * * *`(每日 08:37) | **一個子資料夾 = 一批 = 一個 task**,整批處理完改名 `done-`,並登記於 `INBOX-LOG.md` |
| — | ~~gooaye 記憶更新~~ | ⛔ 2026-10-20 停用 | 重建時跳過,不要再建 |

> 第 1、2、4 節原為獨立排程,2026-11-07 起**併入 A**:不再單獨建 cron,但各節 prompt 仍是 A 的作業細則(A 的 prompt 開跑前會先讀)。

**2026-11-07 合併重建(使用者要求):原 1/2/4/5 四個排程併為 A「YouTube 來源總巡檢」`de94b8cd`(07:03);`new/` 收件匣改規則重建為 B `bf0936ec`(08:37);舊巡檢 `c830c233` 已刪。約 11-14 到期。**
**2026-11-03 局部重建:巡檢排程(⑤)因使用者要求加入「轩辕的编程宇宙」改為八個頻道,舊 `d7df861d` 刪除,新 job id `c830c233`(08:12;其餘四個不變,約 11-04 到期,屆時整批重建)。**
**最近一次重建:2026-12-22(使用者要求「請幫我重建排程」;A、B 全刪重建,30 天到期,約 2027-01-21)。** job id:A 排程(YouTube 總巡檢 07:03)`a8038a64`、B 排程(`new/` 收件匣 08:37)`5dee461d`;舊 `a11806ae`、`81f38f25` 已刪。prompt 原文照第 5、6 節。
**前一次重建:2026-12-21(使用者要求「重建排程」;A、B 全刪重建,30 天到期,約 2027-01-20)。** job id:A 排程(YouTube 總巡檢 07:03)`a11806ae`、B 排程(`new/` 收件匣 08:37)`81f38f25`;舊 `d497b341`、`d826b006` 已刪。prompt 原文照第 5、6 節。
**前一次重建:2026-12-19(使用者要求「重建 CronList」;A、B 全刪重建,30 天到期,約 2027-01-18)。** job id:A 排程(YouTube 總巡檢 07:03)`d497b341`、B 排程(`new/` 收件匣 08:37)`d826b006`;舊 `409557e0`、`ec110053` 已刪。prompt 原文照第 5、6 節。
**前一次重建:2026-12-13(使用者要求「rebuild cronlist」;A、B 兩個全刪重建,CronCreate 現為 30 天到期,約 2027-01-12)。** job id:A 排程(YouTube 總巡檢 07:03)`409557e0`、B 排程(`new/` 收件匣 08:37)`ec110053`;上一輪 `9f590117`、`3c0706b3` 已刪。prompt 原文照第 5、6 節。
舊紀錄:2026-10-28 重建(當時五個排程,已於 2026-11-07 合併為 A、B 兩個)。
本 session job id:①`933e4954`(GitHub Weekly 06:33) ②`fc522f3e`(Gary Chen 07:10) ④`327cd9c9`(美投君 07:50) ⑤`0834d5c8`(巡檢 08:12) ⑥`8835b076`(`new/` 收件匣 08:37)。③ gooaye 已停用。

上一輪(2026-10-18):①`bef164f2` ②`36b385a0` ③`38a9bdca` ④`7680d510` ⑤`45fba139` ⑥`321c3c57`(已全刪)。
本輪同步更新 prompt 內的過期數字:GitHub Weekly 空轉 60 天、gooaye 上游停更 27 天;Gary Chen 會員限定清單已含 `JctGH-SOYBA`。**各節 prompt 原文即為本輪實際使用的版本。**

**前一次重建:2026-09-28(使用者要求「續排」,五個全刪重建、到期日對齊至約 10-05;`new/` 收件匣 09-29 另建,約 10-06 到期)。**
本 session job id:①`ce8e9c59`(GitHub Weekly 06:33) ②`a4206b99`(Gary Chen 07:10) ③`59bd5619`(gooaye 07:33) ④`c8f16d37`(美投君 07:50) ⑤`f8529c0d`(巡檢 08:12)。
⚠️ **本輪發現各節 prompt 備份落後於實際運作版本**(部分停在 08-26 版),已用對話中實際觸發的 prompt 全文覆蓋第 1–4 節,並在第 5 節補上巡檢 prompt 原文;同時更新 GitHub Weekly 空轉天數(56 天)、gooaye 上游停更天數(23 天)、Gary Chen 會員限定 `roUfF8nUYNo`。

**前一次重建:2026-09-24(使用者要求「延伸一下排程」,五個全刪重建、到期日對齊至約 10-01)。**
本 session job id:①`96b0538a`(GitHub Weekly 06:33) ②`4324537b`(Gary Chen 07:10) ③`9f269651`(gooaye 07:33) ④`d2e99ecd`(美投君 07:50) ⑤`3437e688`(巡檢 08:12)。
本輪寫進 prompt 的新經驗:**① 巡檢只評估存量清單外新冒出的 id**(已知存量不必每天重查 metadata);**② 頭條數字要檢查兩邊條件是否相同**(09-23 Dream-RSI「差 162 倍」實為換模型 + 換策略混算、同模型約 1.7 倍;09-24 各家都挑對自己有利的基準);**③ 說明欄常附指令與官方文件連結,Whisper 聽錯的指令直接取說明欄原文**;**④ RSI / Pace the Frontier 後續一律併入 RSI 筆記(已到 §11)**;**⑤「智能體群攻擊 HF」說法 09-19/20/24 三度出現,遇到直接引用 §8.6 補正**。

**前一次重建:2026-09-23**(`07daefe0` / `d4266504` / `98575f73` / `7ec086d3` / `b69c9365`)。

**更早一次重建:2026-09-23(使用者要求「請展延 schedule task」,五個全刪重建、到期日對齊至約 09-30)。**
本 session job id:①`07daefe0`(GitHub Weekly 06:33) ②`d4266504`(Gary Chen 07:10) ③`98575f73`(gooaye 07:33) ④`7ec086d3`(美投君 07:50) ⑤`b69c9365`(巡檢 08:12)。
⚠️ **本輪同時修正 commit 署名**:模型已更新,prompt 內的 trailer 由 `Claude Opus 5` 改為 **`Claude Opus 5.5 (1M context)`**。
本輪新寫進 prompt 的經驗:**① 巡檢動筆前先 `grep` 主題關鍵字確認撞題**(09-22 一支 localhost 教學轉錄完才發現與既有部署筆記高度重疊,白花一支 Whisper);**② 技術架構類影片要確認版本時效性**(09-21 Milvus 那支講的是 2.5 舊架構);**③ 本庫自己也會寫錯,寫「更正」前先對官方來源核實**(09-21 Jev 的 `noul` 事件);**④ 美投君個股類要同時查法說會與分析師報導**(09-21 Viking 枯水規模不在新聞稿);**⑤ Gary Chen 常與 Why QQ / YAHA學堂 撞題**。

**前一次重建:2026-09-20**(`f9c7b0cd` / `84be8194` / `fd79e25f` / `c4679a67` / `bd1da4d6`)。

**更早一次重建:2026-09-20(使用者要求「延長排程」,五個全刪重建、到期日對齊至約 09-27)。**
本 session job id:①`f9c7b0cd`(GitHub Weekly 06:33) ②`84be8194`(Gary Chen 07:10) ③`fd79e25f`(gooaye 07:33) ④`c4679a67`(美投君 07:50) ⑤`bd1da4d6`(巡檢 08:12)。
本輪新寫進 prompt 的經驗:**① Whisper 前景跑時 stderr 仍會印 `Failed to initialize NumPy: _ARRAY_API not found` 的 UserWarning,那只是警告、轉錄會正常完成**(別誤判為失敗,看有沒有印出 segment 行數為準);**② Gary Chen `BbofEyeE2Ek` 為會員限定影片,永久跳過**;**③ 影片若在講開源 repo,務必 clone 讀原始碼再整理**(09-19/20 兩次實測各抓到 3–4 處補正);**④「700 個 agent 協同攻破 Hugging Face」與官方技術時間軸不符,遇到直接引用 RSI 筆記 §8.6 補正,不要照抄**;**⑤ 寫 `[[wikilink]]` 前先 `find` 確認目標存在**;**⑥ 新增 `applied-ai/language-learning` 中類**;**⑦ 已知業配/聯盟連結清單寫進巡檢 prompt**。

**前一次重建:2026-09-16**(五個全刪重建:`2b9ad1dd` / `0cd78bf8` / `a4b03c19` / `51de569e` / `f99874c1`)。

**更早一次重建:2026-09-08(使用者要求「續排」,五個全刪重建、到期日對齊至約 09-15)。**
本 session job id:①`090d60c6`(GitHub Weekly 06:33) ②`29732111`(Gary Chen 07:10) ③`97c35683`(gooaye 07:33) ④`e9197bcb`(美投君 07:50) ⑤`6fe38538`(巡檢 08:12)。
本輪同時把三條經驗寫進 prompt:**長影片 Whisper 要用背景進程 + 輪詢**(前景會逾時)、**影片提到開源專案或官方文件時盡量直接讀一手素材**(如 SKILL.md、部落格原文)、**社群討論串要標明性質**(自述而非研究、無樣本代表性)。

**Gary Chen 排程於 2026-09-06 因 handle 改名單獨重建為 `121696df`(改用 channel ID),已於本輪併入統一重建。**

**最近一次重建:2026-09-04**(使用者要求「恢復 cron task」時順手做的全刪重建)。本 session job id:①`f9a9b1f3` ②`5cb4b8b4` ③`cc2882c1` ④`de16b6ea` ⑤`4446ffdd`(巡檢,約 **09-11** 到期)。
**本輪重點:把 2026-09-03 發現的「去重範圍必須限定 `knowledge/`」修正寫進全部五個 prompt**(先前只有巡檢排程修掉,四個固定排程仍留著 `.` 的潛在誤報),並在全部 prompt 加上 commit 訊息的 Co-Authored-By / Claude-Session trailer 要求。
(歷輪 job id:2026-07-26 建立的 `a2860f8e` / `c4193a54` / `0c987c21` / `803bb28d` → 08-02 重建為 `5d1c5a23` / `2a785098` / `cae3ee4f` / `ed2ef6c8` → 08-08 重建為 `c5b7e3de` / `bc3e9033` / `ee2f5bc3` / `912caf5c` → 08-12 重建為 `527ace5c` / `33f00fe0` / `695ccbb1` / `b82f9725` → 同日再重建為 `7bedd63f` / `0b7c8c41` / `932d52c3` / `3c3670ba` → 08-15 重建為 `7200afbe` / `32e17b91` / `d1ff4626` / `bff7377f`(**該輪把 CRLF、403 重試、pipe 遮蔽退出碼三個踩坑,以及重建來源索引的步驟寫進 prompt**)→ 08-21 重建為 `80eb1cba` / `200075b5` / `6de64cf1` / `7682556f`(**該輪把 yt_dlp js_runtimes 需為 dict、gooaye pack 改根路徑兩個踩坑寫進 prompt,並補上 lint_mermaid 與「比對官方文件核實」的步驟**)→ 08-26 重建為現行的四組(**本輪把 yt-dlp 版本落後的持續性 403、`grep | head` 遮蔽退出碼、來源只寫標題會漏收索引三個新踩坑,以及「同主題優先增補既有筆記而非新開」的慣例寫進 prompt**)。每次都是**全刪後統一重建**,讓四個到期日同步。)

---

## 共通踩坑備忘(所有排程適用)

### 🔀 雙模型比對(選用;2026-12-09 新增)

轉錄**重要影片**(數字多、英文專名多、台灣腔、字幕品質可疑)時,不取代預設,而是用第二個引擎找「可疑處」:

```bash
python scripts/media/dual_transcribe.py <影片ID或檔案> --language zh --outdir <輸出資料夾>     --nano-python <Cohere venv 的 python.exe>
```

- 同時跑預設的 turbo 與 Cohere Transcribe 2(預設 Nano、`--model 2b` 較準但慢約 3 倍),輸出 `diff.md`:**兩個模型不一致的位置**(時間 `[m:ss]` 連結已提前 10 秒、兩邊寫法)。**一致的文字不列出**,錯誤機率低很多。
- 處理 `diff.md`:每一列用截圖、說明欄、官方文件核對;核對不出來的依 CLAUDE.md 流程問使用者或記 `TRANSCRIPT-PENDING.md`。逐字稿仍以 turbo 為準(長片實測 turbo 對台灣腔中文最準)。
- Cohere 模型需要獨立 venv(torch 與 transformers 主幹版),安裝見 `research/asr-nano-eval/requirements.txt`;主環境要有 `opencc-python-reimplemented`、`cn2an`(簡繁與數字格式正規化,否則比對雜訊很多)。
- 評估依據與實測數字見 `knowledge/technology/dev-tools/cohere-transcribe-2-nano-vs-whisper-turbo-evaluation.md`。

### ⚠️ 去重指令(最重要,踩過兩次)

> ⚠️⚠️⚠️ **2026-09-03 新增、而且是最陰險的一次:去重範圍必須限定 `knowledge/`。**
>
> ```bash
> grep -rlF --include=*.md -- "<id>" knowledge/     # ✅ 正確
> grep -rlF --include=*.md -- "<id>" .              # ❌ 會誤報
> ```
>
> 原因:本檔(`SCHEDULES.md`)第 5 節存了**巡檢排程的存量清單,裡面就是一堆待處理的 video id**。
> 對整個 repo 搜尋會匹配到那份清單,使**每一支存量都誤報 SEEN**。
>
> **這個 bug 最糟的地方是它不報錯** —— 巡檢會回報「全部 SEEN、無新片」,
> 看起來像順利完成,實際上從此永遠跳過所有存量。實測當天 18 支全數誤報。


用 video id 去重時**一律用**:

```bash
grep -rlF --include=*.md -- "<id>" knowledge/
```

- `-F` fixed-string、`--` 終止選項解析(**video id 可能以連字號開頭**,如 `-ih9NBMHiU8`,否則被當參數)。
- **`--include=*.md` 必須放在 `--` 之前!** 若寫成 `grep -rF -- "<id>" . --include=*.md`,`--include` 會被當成**檔名** → grep 回 **exit 2**(No such file)→ `if grep …` 走 else → **每支影片都誤報 NEW**,會白跑整批 Whisper。(2026-07-11 踩到,10 支全誤判。)
- 判斷用 exit code:**0=SEEN、非 0=NEW**。
- ⚠️⚠️⚠️ **若把 id 先寫進暫存檔再迴圈讀,寫檔務必指定 `newline='\n'`。** Python 在 Windows 文字模式預設寫 **CRLF**,行尾多出的 `\r` 會讓 `grep -F` 完全找不到 → **22 支全部誤報 NEW**。(2026-08-15 踩到。)正確寫法:
  ```python
  open(path, 'w', newline='\n').write('\n'.join(ids) + '\n')
  ```
  最穩的做法還是**逐支直接 grep**,不要繞暫存檔。

### ⚠️⚠️ 頻道 handle 會改,列表一律用 channel ID(2026-09-06 踩到)

**症狀:**`yt-dlp … "https://www.youtube.com/@garytalksstuff/videos"` 突然全數 404:

```
WARNING: [youtube:tab] YouTube said: ERROR - Requested entity was not found.
ERROR: [youtube:tab] @garytalksstuff/videos: Unable to download API page: HTTP Error 404
```

**根因:作者把 handle 從 `@garytalksstuff` 改成了 `@garychenai`。** 頻道本身沒消失,channel ID 也沒變。

**怎麼查出新 handle:**拿任何一支既有筆記裡的 video id 反查 —— 

```python
i = y.extract_info('https://www.youtube.com/watch?v=<既有影片id>', download=False)
print(i['uploader'], i['uploader_id'], i['channel_id'], i['channel_url'])
```

⭐ **修法(治本):列表一律改用 channel ID,不要用 handle** ——
`https://www.youtube.com/channel/<UC…>/videos`。**channel ID 不會因改名而變。**

**全部排程頻道的 channel ID(2026-09-06 逐一實際解析驗證):**

| 頻道(中文名) | channel ID | 當時 handle | 用在哪個排程 |
|---|---|---|---|
| **Gary Chen** | `UC9C3t-3ocL0LiwGRD0gBJ8A` | @garychenai(原 @garytalksstuff) | 排程 2 |
| **美投君 / 美投讲美股** | `UCBUH38E0ngqvmTqdchWunwQ` | @MeiTouJun | 排程 4 |
| **Why QQ** | `UClkMmnf9yOKbYRMfOv1HvwA` | @whycallqq | 排程 5(巡檢) |
| **Caleb Writes Code** | `UCuU9jE4MHHEIyYMbDfUPSew` | @CalebWritesCode | 排程 5 |
| **YAHA學堂** | `UC7ynDhvkWzAxctvxKrkwtsg` | @YAHAClass | 排程 5 |
| **白白说大模型** | `UCHrUrG5wJR1rjKkINFxm8yQ` | @白白说大模型 | 排程 5 |
| **小Lin说** | `UCilwQlk62k1z7aUEZPOB6yw` | @xiao_lin_shuo | 排程 5 |
| **Redknot-乔红** | `UCAf2Y9FGJlE_ByXYF7BXv5g` | @redknot-miaomiao | 排程 5 |
| **Nick 美股咖啡館** | `UCjrP2TtSTifuRJ76hW2IW1A` | @nick_stockcafe | 排程 5(2026-10-17 加入) |

> ⭐ **handle 欄只是給人看的備忘,排程一律用 channel ID。**
> ⭐ **回報時請寫頻道中文名稱,不要只寫 channel ID。**

> ⚠️ 這個坑的嚴重性在於:**404 會讓排程當天直接失敗,而如果沒人看回報,之後每天都失敗** ——
> 與 09-03 那個「靜默誤報 SEEN」不同,這個至少會報錯,但一樣會讓該頻道永遠停更。

---

### ⚠️ git commit / push

- **用精準 `git add <檔案>`,不要用 `git add -A`** —— 曾誤把 `grep.exe.stackdump`(grep crash 的 core dump)commit 進 repo。
- commit 訊息用**無 BOM UTF-8 暫存檔**:`printf '%s' '訊息' > .git/COMMIT_MSG_TMP && git commit -q -F .git/COMMIT_MSG_TMP && rm -f .git/COMMIT_MSG_TMP`
- push 若遇 **git-lfs locksverify 錯誤**,改用:
  `git -c lfs.https://github.com/shooter2062424/Knowledge.git/info/lfs.locksverify=false push -q origin main`

### ⚠️ 新增筆記後要重建來源索引

```bash
python scripts/knowledge/build_source_index.py
```

會覆寫根目錄的 `INDEX-SOURCES.md`(video id / arXiv 編號 → 筆記對照表)。之後查「這支整理過沒」可直接 `grep -F -- "<id>" INDEX-SOURCES.md`,比全庫掃快。**該檔為自動產生,不要手動編輯。**

### ⚠️ 中文亂碼

- `yt-dlp --print` 標題在終端機會 cp950 亂碼 → 改用 `yt_dlp` Python API 取 info,以 `encoding='utf-8'` 寫檔再 Read。
- 逐字稿一律**寫暫存 `.txt` 再用 Read 讀**。

### ⚠️ yt_dlp Python API 的 js_runtimes 要用 dict(2026-08-20 踩過)

命令列是 `--js-runtimes node`,但 **Python API 要傳 dict**:

```python
o = {'quiet': True, 'skip_download': True, 'js_runtimes': {'node': {}}}   # ✅
# o = {..., 'js_runtimes': ['node']}   # ❌ ValueError: Invalid js_runtimes format
```

> 只在需要拿標題/說明欄等 metadata(終端機會 cp950 亂碼)時才會用到 Python API;純列 id 用命令列即可。

---

### ⚠️ gooaye 的 pack 網址在根路徑(2026-08-20 踩過)

- ✅ `https://whatmkreallysaid.com/pack_manifest.json`
- ✅ `https://whatmkreallysaid.com/transcripts.json.br`(**要帶 `User-Agent` header**)
- ❌ `https://whatmkreallysaid.com/data/transcripts.json.br` —— 舊網址,現在 **404**

> `build_memory.py` 裡的 `PACK_URL` / `MANIFEST_URL` 常數是對的,**遇到 404 先去讀那兩個常數**,不要自己猜路徑。

---

### ⚠️⚠️ 連續 403 = 先檢查 yt-dlp 版本(2026-08-22 踩過)

**症狀**:`--remote-components ejs:github` 有加,但**每一支影片、每一次嘗試都 403**(當天 6 次全掛)。
log 的最後一段會露餡:

```
WARNING: [youtube] [jsc] Error solving n challenge ... found 0 n function possibilities
WARNING: n challenge solving failed: Some formats may be missing
ERROR: unable to download video data: HTTP Error 403: Forbidden
```

**根因**:yt-dlp 的 **n-challenge solver 跟不上當前的 YouTube player** ⇒ 拿到的下載網址沒簽名 ⇒ 403。
當時本機是 **2026.02.04(約半年前)**。

**修法**:

```bash
python -m pip install -U yt-dlp
```

更新到 2026.08.19 後,**第 1 次嘗試就下載成功**。

> ⭐ **判斷準則:**
> - **偶發 403、重試會過** ⇒ 是 SABR 實驗,照原本的「同參數重試 3 次」處理即可
> - ⚠️ **連續 3 次全 403、而且 log 有 `n challenge solving failed`** ⇒ **不是重試能解決的,是版本落後** ⇒ 先 `pip install -U yt-dlp` 再說
>
> ⚠️ 排程 prompt 裡的 `--no-update` 是避免執行中途自動更新,**不代表不該定期手動更新**。

---

### ⚠️ Whisper 轉錄配方

```python
from faster_whisper import WhisperModel
m = WhisperModel('large-v3-turbo', device='cpu', compute_type='int8', cpu_threads=6)
segs, info = m.transcribe(path, language='zh', vad_filter=True,
                          condition_on_previous_text=False,   # 防幻覺迴圈
                          no_repeat_ngram_size=3,             # 防幻覺迴圈
                          beam_size=5)
```

- 下載音訊:`yt-dlp --no-update --js-runtimes node --remote-components ejs:github -f "bestaudio/best"`(**`--remote-components` 解 403**)。
- **轉完務必掃結尾**有無「同句重複數十行」(幻覺迴圈)。
- 多支影片時**用單一背景進程串跑**,避免多進程 CPU 競爭。
- ⚠️ **遇 `HTTP Error 403: Forbidden` 就用「同參數重試」(最多 3 次)**,通常第 2~3 次會成功。**不要改 `--extractor-args player_client`** —— 改了會產生假的 `This video is DRM protected` 錯誤,更難查。
- ⚠️ **不要寫 `yt-dlp … | tail -1`** —— pipe 的退出碼是 `tail` 的,**yt-dlp 的失敗會被吞掉**,導致下一步拿不到檔案才報一個看不懂的錯。要看退出碼就用 `${PIPESTATUS[0]}`,或乾脆不接 pipe。

---

## 1. GitHub Weekly 週報整理(細則;2026-11-07 起併入排程 A)

> ⭐⭐ **語音轉文字一律呼叫 `python scripts/media/whisper_transcribe.py <影片ID、網址或檔案> -o <輸出.txt> [--clip 起-迄 --prompt "詞表"(僅「定點重轉不通順處」時用)]`**(2026-11-08 使用者決定):引擎固定 faster-whisper `large-v3-turbo` int8、參數與 `[m:ss]` 輸出格式都在腳本裡,YouTube ID 會自動下載音訊並清暫存。**不要自己 inline 寫 `WhisperModel(...)`、不要換 `small`**;成敗看最後一行 `segments N`,一律前景執行。下文各處殘留的 inline 轉錄參數僅是歷史說明,以本腳本為準。 ⚠️ **不要預設帶 `--prompt` 詞表**(2026-11-08 十支影片基準:帶詞表 CER 6.9% 比不帶 5.8% 更差、術語召回沒提升;SenseVoice 整體 7.3% 也沒有比 turbo 好,中英夾雜尤其差,故固定 turbo)。流程:先不帶詞表轉錄 → 讀逐字稿 → **只有語句不通順、疑似專有名詞聽錯處**,才用 `--clip 起-迄 --prompt "正確詞表"` 定點重轉並取代;不通順靠讀稿與影片畫面判斷,不能靠 `avg_logprob`(分佈太窄抓不到)。

```text
每日 GitHub Weekly 週報整理任務。⚠️ Knowledge repo 已於 2026-08-30 重整:筆記在 knowledge/、腳本在 scripts/。步驟:
1. ⚠️⚠️ **來源已改為 YouTube 頻道「IT咖啡馆」(channel ID `UCXLV-KfDQAFUJ_as9H1Lfbw`,handle @it-coffee)** —— 原本的 GitHub repo itcoffee66/githubweekly 自 2026-07-31 推完第 123–124 期後就**停止同步**(最後一個 commit 是「Remove Feishu sync script from repo」),但 YouTube 照常每週更新(2026-10-09 已到 133 期)。舊排程只看 repo,curl 一直 404 卻被當成「上游停更」,**白白漏了 126–133 共 8 期**。
   列最新 6 部:yt-dlp --no-update --js-runtimes node --flat-playlist --playlist-end 15 --print "%(id)s|%(title)s" "https://www.youtube.com/channel/UCXLV-KfDQAFUJ_as9H1Lfbw/videos"
   標題格式「「Github一周热点NNN期」…」,用正規表示式取 NNN。(⭐ YouTube 上沒有 123、125 期;123 期只在 repo 有,125 期兩邊都沒有。)
2. 去重:若 C:\Users\shoot\project\Knowledge\knowledge\technology\github-weekly\issue-NNN.md 已存在就跳過、只回報、不 commit。
   取內容:⭐ **說明欄就有完整專案清單(項目名稱 + GitHub 連結)**,用 yt_dlp Python API 取 description 寫 UTF-8 檔再 Read。影片**無字幕也無自動字幕**,講解內容要下載音訊跑 Whisper(--remote-components ejs:github + faster-whisper large-v3-turbo/int8(+initial_prompt 放標題、說明欄、專有名詞詞表;2026-11-08 起改用,small 僅當備援;純中文口播可改 SenseVoice-Small,見 CLAUDE.md),vad_filter=True、condition_on_previous_text=False、no_repeat_ngram_size=3、beam_size=5,**前景跑**;每期約 7–8 分鐘)。專案名稱/指令以說明欄與 GitHub repo 為準(Whisper 常聽錯英文專名),⭐ 每個專案用 GitHub API(https://api.github.com/repos/<owner>/<repo>)核對描述、star、授權。
   ⭐ 順手用 curl 看一下 https://raw.githubusercontent.com/itcoffee66/githubweekly/main/_weekly/NNN.md:若 repo 哪天恢復同步(200),可以拿它的文字稿對照 Whisper。
3. 未整理的:依 CLAUDE.md 規範(繁中、必要時 Mermaid、結尾附完整網址來源)整理成 knowledge/technology/github-weekly/issue-NNN.md,逐一列出收錄專案的名稱/用途/亮點/連結。產出 Mermaid 後跑 python scripts/knowledge/lint_mermaid.py <檔案>。
4. 更新 README.md 的 github-weekly 索引與筆記數 badge,並跑 python scripts/knowledge/build_source_index.py 重建來源索引。
5. 用無 BOM UTF-8 暫存檔(.git/COMMIT_MSG_TMP,printf '%s')git commit -q -F 提交(繁中訊息、[type] 前綴)並 git push -q origin main。清暫存。
⚠️ 用精準 git add <檔案> 而非 git add -A(避免誤入 grep.exe.stackdump 等垃圾檔)。
⚠️ push 遇 git-lfs locksverify 錯誤,改用 git -c lfs.https://github.com/shooter2062424/Knowledge.git/info/lfs.locksverify=false push -q origin main 重試。
⚠️ 不要用 `git push … | grep …; echo $?` 判斷成敗(拿到的是 grep 的退出碼),改用 git rev-parse HEAD 與 origin/main 比對。
⚠️ commit 訊息:標題用 [feat] 或 [fix] 前綴,寫入 $TEMP/msg.txt 後 git commit -F;⛔ 不加 Co-Authored-By / Claude-Session 署名(使用者 2026-11-09 規則)。
沒有新一期就只回報、不空 commit。完成後回報期數與結果。
⚠️ 每週約一期(週末上傳),平日空轉屬正常。⚠️ 但若**連續 14 天以上沒新期**,要主動到 YouTube 頻道頁確認,不要假設上游停更(2026-08 到 10 月就是這樣漏掉 8 期)。
(此為 session-only 每日排程,7 天後會自動到期,若仍需要請在到期前用 CronCreate 續排;完整 prompt 備份在 Knowledge repo 的 SCHEDULES.md。)
```

---

## 2. Gary Chen 頻道(細則;2026-11-07 起併入排程 A)

> ⭐⭐ **語音轉文字一律呼叫 `python scripts/media/whisper_transcribe.py <影片ID、網址或檔案> -o <輸出.txt> [--clip 起-迄 --prompt "詞表"(僅「定點重轉不通順處」時用)]`**(2026-11-08 使用者決定):引擎固定 faster-whisper `large-v3-turbo` int8、參數與 `[m:ss]` 輸出格式都在腳本裡,YouTube ID 會自動下載音訊並清暫存。**不要自己 inline 寫 `WhisperModel(...)`、不要換 `small`**;成敗看最後一行 `segments N`,一律前景執行。下文各處殘留的 inline 轉錄參數僅是歷史說明,以本腳本為準。 ⚠️ **不要預設帶 `--prompt` 詞表**(2026-11-08 十支影片基準:帶詞表 CER 6.9% 比不帶 5.8% 更差、術語召回沒提升;SenseVoice 整體 7.3% 也沒有比 turbo 好,中英夾雜尤其差,故固定 turbo)。流程:先不帶詞表轉錄 → 讀逐字稿 → **只有語句不通順、疑似專有名詞聽錯處**,才用 `--clip 起-迄 --prompt "正確詞表"` 定點重轉並取代;不通順靠讀稿與影片畫面判斷,不能靠 `avg_logprob`(分佈太窄抓不到)。

> ⚠️⚠️ **2026-09-06:handle 從 `@garytalksstuff` 改成 `@garychenai`,舊 handle 直接 404。**
> **本排程已改用 channel ID `UC9C3t-3ocL0LiwGRD0gBJ8A`**,不受日後再改名影響。詳見共通踩坑。

```text
每日整理 Gary Chen YouTube 頻道新影片到 Knowledge。⚠️ Knowledge repo 已於 2026-08-30 重整:筆記在 knowledge/、腳本在 scripts/。步驟:
1. 列最新 12 部:
   yt-dlp --no-update --js-runtimes node --flat-playlist --playlist-end 12 --print "%(id)s" "https://www.youtube.com/channel/UC9C3t-3ocL0LiwGRD0gBJ8A/videos"
   ⚠️⚠️ **一定要用 channel ID,不要用 handle** —— 2026-09-06 該頻道把 handle 從 `@garytalksstuff` 改成 `@garychenai`,舊 handle 直接回 404 讓排程整個失敗。**channel ID `UC9C3t-3ocL0LiwGRD0gBJ8A` 不會因改名而變。**
   ⚠️ 若哪天 channel ID 也拉不到,用既有筆記裡任一 video id 反查:extract_info 後看 `uploader`/`uploader_id`/`channel_id`。
   ⚠️ 標題在終端機會 cp950 亂碼,改用 yt_dlp Python API 取 info 再以 utf-8 寫檔;js_runtimes 要用 **dict** {'node': {}},list 會 ValueError。
   ⚠️ Python 印中文/emoji 前先 sys.stdout.reconfigure(encoding='utf-8', errors='replace')。
2. 去重:一律用
   grep -rlF --include=*.md -- "<id>" knowledge/
   ⚠️⚠️⚠️ **範圍必須是 knowledge/,不可用 `.`** —— SCHEDULES.md 存有待處理 video id 清單,對整個 repo 搜尋會讓每一支都誤報 SEEN 且完全不報錯(2026-09-03 踩過,18 支全誤報)。
   ⚠️ -F fixed-string、-- 終止選項解析;--include 必須放在 -- 之前。判斷用 exit code:0=SEEN、非0=NEW。不要用 `grep … | head -1`。逐支直接 grep,不要繞暫存檔。
   ⚠️⚠️ **`BbofEyeE2Ek` 是頻道會員限定影片**(level: Gary AI 實戰營),`extract_info` 直接報 members-only、拿不到 metadata 或字幕,**永久跳過不要重試**。⚠️ `roUfF8nUYNo`(2026-09-27)、`JctGH-SOYBA`(2026-09-29)、`OtxkHfjWeaU`(2026-10-21)、`ftEBJkNNsRk`(2026-10-30)、`4LUtbEsNA3Y`(2026-12-11)、`Sq1i5HPW3VQ`(2026-12-12)同為會員限定,永久跳過;該頻道新片常搭配一支會員專屬片。日後若再遇到 members-only 就同樣跳過並記錄。
3. 未整理的:優先抓官方字幕(yt-dlp --write-subs --sub-langs zh-Hant/zh-TW/zh/zh-Hans/en),無官方字幕再抓自動字幕,都無則走 Whisper(下載音訊 --remote-components ejs:github + faster-whisper large-v3-turbo/int8(+initial_prompt 放標題、說明欄、專有名詞詞表;2026-11-08 起改用,small 僅當備援;純中文口播可改 SenseVoice-Small,見 CLAUDE.md) zh,vad_filter=True、condition_on_previous_text=False、no_repeat_ngram_size=3、beam_size=5)。⚠️ 遇 HTTP 403 用同參數重試(最多 3 次),不要改 player_client;連續 3 次全 403 且 log 有 `n challenge solving failed` ⇒ 先 python -m pip install -U yt-dlp。⚠️ 字幕下載遇 HTTP 429 就重試(通常第 2–3 次會過)。⚠️ 不要用 `yt-dlp … | tail -1`。逐字稿寫暫存 .txt 再 Read;轉完掃結尾有無同句重複數十行(幻覺迴圈)。
   ⚠️⚠️ **Whisper 一律用「前景」跑,不要用 `nohup ... &` 背景跑** —— 2026-09-13/14 連續兩天踩到:背景 shell 環境變數不完整,torch/numpy import 會失敗(`_ARRAY_API not found` 後直接 Traceback)。前景執行若超過 600s 會自動轉背景,再用 TaskOutput 等它完成即可。
   ⭐ **前景跑時 stderr 仍會印 `Failed to initialize NumPy: _ARRAY_API not found` 的 UserWarning,那只是警告、轉錄會正常完成**(2026-09-19 確認)。看到它不要以為失敗,看最後有沒有印出 segment 行數為準。
4. 依 CLAUDE.md 寫作規範整理繁中筆記(含應用案例、Mermaid、結尾**完整網址**來源),歸三層結構最貼切中類(ai-agents/{foundations,autonomy,memory-retrieval,applications,resources}、claude-code、ai-productivity;LLM 架構→llm-internals;軟體工程→software-engineering;系統設計→system-design;設計工具→applied-ai/design;AI 安全→ai-safety;產業動態→ai-industry;職涯心態→knowledge/career/*)。
   ⭐ 影片若提到可查證的官方規格/價格/機制,務必比對官方來源核實並在筆記標出補正處。⭐ 實測很有效:2026-09-20 查 OpenAI 官方文件補出該片沒提的三個門檻;2026-09-21 查官方 API 文件發現影片把 `score` 的級距上限講錯。
   ⭐⭐ **同主題已有既有筆記時,優先「增補既有筆記」而非新開**;檔名不動,檔頭與來源區塊同時列出兩支影片。⭐ 此頻道與 Why QQ、YAHA學堂 常撞題(Jev 已累積五個來源全部併入同一篇;部署教學 YAHA 也出了一支高度重疊的),**動筆前先 `grep -rl "<關鍵字>" knowledge/` 確認**。
   ⭐ **作者常推廣自家 Patreon / Skool 社群與付費內容,務必在檔頭標明立場,且不要轉述付費素材。**
   ⭐ 產出 Mermaid 後跑 python scripts/knowledge/lint_mermaid.py <檔案>。⚠️ Mermaid 節點避免用圓形語法 `(("文字"))`,lint 會報 UNQUOTED-SPECIAL;一律用方括號 `["文字"]`。
   ⭐ 寫 `[[wikilink]]` 前先 `find knowledge -name "<slug>.md"` 確認目標存在。
5. 更新 README 主題表格、筆記數 badge、Gary Chen 作者索引篇數(兩處都要;⚠️ 索引標題已於 09-06 改為 `@garychenai`),跑 python scripts/knowledge/build_source_index.py。無 BOM UTF-8 檔 commit([feat] 前綴)、git push -q origin main。⚠️ 精準 git add <檔案>,不要 git add -A;遇 git-lfs locksverify 錯誤改用 git -c lfs.https://github.com/shooter2062424/Knowledge.git/info/lfs.locksverify=false push 重試;不要用 pipe 判斷 push 成敗,改用 git rev-parse 比對。清暫存。
⚠️ commit 訊息:標題用 [feat] 或 [fix] 前綴,寫入 $TEMP/msg.txt 後 git commit -F;⛔ 不加 Co-Authored-By / Claude-Session 署名(使用者 2026-11-09 規則)。
無新片只回報、不空 commit。回報新增/略過哪些影片。(session-only 每日排程,7 天後自動到期,到期前若仍需要請用 CronCreate 續排;完整 prompt 備份在 Knowledge repo 的 SCHEDULES.md。)
```

---

## 3. gooaye(股癌)agent 記憶更新(⛔ 2026-10-20 停用)

> ⛔ **已停用,重建排程時跳過。** 使用者 2026-10-20 決定不再更新(上游 whatmkreallysaid.com 自 10-06 停止重建,且使用者已不再使用)。記憶層停在 EP702(EP703 為 Whisper 暫補)。以下 prompt 只保留作紀錄,日後若要恢復再用。

> ⚠️ 這個排程動的是 **ai-grocery** repo(不是 Knowledge)。教育用途、非投資建議。

```text
每日更新 ai-grocery 的 gooaye(股癌模擬)agent 記憶層。⚠️ 這個排程動的是 ai-grocery repo(不是 Knowledge)。教育用途、非投資建議。位置:C:\Users\shoot\project\ai-grocery\plugins\investing-like-pro\gooaye\(build_memory.py 在 gooaye/scripts/、記憶檔在 gooaye/references/)。步驟:
1. cd C:\Users\shoot\project\ai-grocery 先 git pull。
2. 記憶來源 whatmkreallysaid.com 的 transcripts.json.br(brotli,需 pip install brotli);用 pack_manifest.json 的 episode_count 比對 references/mention-timeline.json 的 meta.built_at_ep,沒新集就只回報、不 commit。
   ⭐ 順手看一下 manifest 的 `built_at` 欄位:若它也停在舊日期,代表**上游抓取站本身停止重建**(而非股癌沒更新)——2026-09-04 至 2026-10-06 曾停更 32 天(episode_count 卡在 693、`version` 雜湊不變);**2026-10-06 21:32Z 上游恢復重建**,一次補到 EP702。若再出現長期停更,回報時一併說明。
   ⭐ **只抓上游,不另外用 YouTube + Whisper 補集**(使用者 2026-10-09 決定):上游重建可能落後股癌上傳數天,manifest 沒新集就照常回報「無新集」,等上游追上再處理。
   ⚠️ **一次性註記**:EP703 已於 2026-10-09 手動以 Whisper 暫補進 recent-stance.md(檔頭有暫補註記)。manifest 到 EP703 時照常跑 build_memory.py 重算機器檔,recent-stance.md **不要重複插入 EP703**,改以上游逐字稿校對該段內容並拿掉檔頭的暫補註記。
   ⚠️ 讀 mention-timeline.json 要用 io.open(..., encoding='utf-8'),直接 open 會 cp950 UnicodeDecodeError。
   ⚠️ manifest 網址是**根路徑** https://whatmkreallysaid.com/pack_manifest.json,不是 /data/ 底下。
   ⚠️⚠️ pack 本身也在**根路徑**:https://whatmkreallysaid.com/transcripts.json.br —— /data/ 底下的舊網址已 404(2026-08-20 踩過)。下載要帶 User-Agent header(參考 build_memory.py 的 PACK_URL 常數,那裡是對的)。
3. 有新集:跑 gooaye/scripts/build_memory.py(會自動下載最新 pack)重算機器檔(mention-timeline.json、ranking.json、recency-ranking.md)→ 由 AI 依最近約 60 集逐字稿重寫 references/recent-stance.md(質化摘要,標非投資建議、集數越大越新)。取最新集逐字稿:urllib 下載 transcripts.json.br → brotli.decompress → json.loads 得到 list,每筆有 n/t/d/dt/desc/tx 欄位;把 tx 寫暫存 .txt 再用 Read 讀(避免終端機中文亂碼;檔案大時先切半)。
   ⚠️ Python 印中文/emoji 前先 sys.stdout.reconfigure(encoding='utf-8', errors='replace'),否則 cp950 UnicodeEncodeError 會殺掉腳本。
   ⭐ recent-stance.md 的維護方式:把舊的「🟢 最新進展」降級為「🟡 上一期進展」、再往前降為「⚪ 更早」,新集數插在最前面;並同步更新第 1–6 節(近期熱度、族群傾向表、退燒項、操作心態、生活、一句話總結)與檔頭的涵蓋範圍與基準集數。
   ⭐ 實作建議:用 Python 腳本做「精準字串替換 + 插入」(每次 replace 都 assert count==1),比整檔重寫安全;寫檔一律 encoding='utf-8', newline=''。
4. 無 BOM UTF-8 暫存檔 commit(繁中訊息)、git push(SSH origin main)。清暫存下載的 pack。⚠️ 不要用 pipe 判斷 push 成敗,改用 git rev-parse 比對。
⚠️ commit 訊息:標題用 [feat] 或 [fix] 前綴,寫入 $TEMP/msg.txt 後 git commit -F;⛔ 不加 Co-Authored-By / Claude-Session 署名(使用者 2026-11-09 規則)。
回報更新到第幾集。沒新集不空 commit。⚠️ 教育用途、非投資建議。(session-only 每日排程,7 天後自動到期,到期前若仍需要請用 CronCreate 續排;完整 prompt 備份在 Knowledge repo 的 SCHEDULES.md。)
```

---

## 4. 美投君 / 美投讲美股 頻道(細則;2026-11-07 起併入排程 A)

> ⭐⭐ **語音轉文字一律呼叫 `python scripts/media/whisper_transcribe.py <影片ID、網址或檔案> -o <輸出.txt> [--clip 起-迄 --prompt "詞表"(僅「定點重轉不通順處」時用)]`**(2026-11-08 使用者決定):引擎固定 faster-whisper `large-v3-turbo` int8、參數與 `[m:ss]` 輸出格式都在腳本裡,YouTube ID 會自動下載音訊並清暫存。**不要自己 inline 寫 `WhisperModel(...)`、不要換 `small`**;成敗看最後一行 `segments N`,一律前景執行。下文各處殘留的 inline 轉錄參數僅是歷史說明,以本腳本為準。 ⚠️ **不要預設帶 `--prompt` 詞表**(2026-11-08 十支影片基準:帶詞表 CER 6.9% 比不帶 5.8% 更差、術語召回沒提升;SenseVoice 整體 7.3% 也沒有比 turbo 好,中英夾雜尤其差,故固定 turbo)。流程:先不帶詞表轉錄 → 讀逐字稿 → **只有語句不通順、疑似專有名詞聽錯處**,才用 `--clip 起-迄 --prompt "正確詞表"` 定點重轉並取代;不通順靠讀稿與影片畫面判斷,不能靠 `avg_logprob`(分佈太窄抓不到)。

> ⚠️ 該頻道影片**幾乎都無字幕**、多為 20+ 分鐘,基本上每支都要走 Whisper。

```text
每日整理**美投君 / 美投讲美股**(頻道中文名,回報時請用它)YouTube 新影片到 Knowledge。⚠️ 此頻道影片幾乎都無字幕、多為 20+ 分鐘,基本上每支都要走 Whisper。⚠️ Knowledge repo 已於 2026-08-30 重整:筆記在 knowledge/、腳本在 scripts/。步驟:
1. 列最新 10 部:
   yt-dlp --no-update --js-runtimes node --flat-playlist --playlist-end 10 --print "%(id)s" "https://www.youtube.com/channel/UCBUH38E0ngqvmTqdchWunwQ/videos"
   ⚠️⚠️ **一定要用 channel ID `UCBUH38E0ngqvmTqdchWunwQ`(頻道:美投讲美股,當時 handle 為 @MeiTouJun),不要用 handle** —— 2026-09-06 Gary Chen 把 handle 改掉導致排程整個 404 失敗,**channel ID 不會因改名而變**。
   ⚠️ 若哪天連 channel ID 也拉不到,用既有筆記裡任一該頻道的 video id 反查:extract_info 後看 `uploader`/`uploader_id`/`channel_id`。
   ⚠️ yt_dlp Python API 的 js_runtimes 要用 **dict** {'node': {}},list 會 ValueError。
   ⚠️ Python 印中文/emoji 前先 sys.stdout.reconfigure(encoding='utf-8', errors='replace')。
2. 去重:一律用
   grep -rlF --include=*.md -- "<id>" knowledge/
   ⚠️⚠️⚠️ **範圍必須是 knowledge/,不可用 `.`** —— SCHEDULES.md 存有待處理 video id 清單,對整個 repo 搜尋會讓每一支都誤報 SEEN 且完全不報錯(2026-09-03 踩過,18 支全誤報)。
   ⚠️ -F fixed-string、-- 終止選項解析(id 可能以連字號開頭如 -ih9NBMHiU8);--include 必須放在 -- 之前。判斷用 exit code:0=SEEN、非0=NEW。不要用 `grep … | head -1`。逐支直接 grep,不要繞暫存檔。
3. 未整理的:先試官方/自動字幕;無則走 Whisper——下載音訊 yt-dlp --no-update --js-runtimes node --remote-components ejs:github -f "bestaudio/best"(--remote-components 解 403),再用 faster-whisper(WhisperModel large-v3-turbo(2026-11-08 起;small 僅備援), device=cpu, compute_type=int8, cpu_threads=6, transcribe language=zh, vad_filter=True, condition_on_previous_text=False, no_repeat_ngram_size=3, beam_size=5)。⚠️ 遇 HTTP 403 用同參數重試(最多 3 次,間隔 20 秒),不要改 player_client(會誤報 DRM protected);連續 3 次全 403 且 log 有 `n challenge solving failed` ⇒ 先 python -m pip install -U yt-dlp。⚠️ 字幕下載遇 HTTP 429 就重試。⚠️ 不要用 `yt-dlp … | tail -1`;要判斷成敗用 ${PIPESTATUS[0]} 或不接 pipe。
   ⚠️⚠️ **Whisper 一律用「前景」跑,不要用 `nohup ... &` 背景跑** —— 2026-09-13/14 連續兩天踩到:背景 shell 環境變數不完整,torch/numpy import 會失敗(`_ARRAY_API not found` 後直接 Traceback)。20+ 分鐘的影片約需 8–12 分鐘,前景超過 600s 會自動轉背景,再用 TaskOutput 等它完成即可。segment 寫暫存 .txt 再 Read(大檔先切半)。轉完掃有無同句重複數十行(幻覺迴圈)。多支影片串著跑,避免 CPU 競爭。
   ⭐ **前景跑時 stderr 仍會印 `Failed to initialize NumPy: _ARRAY_API not found` 的 UserWarning,那只是警告、轉錄會正常完成**(2026-09-19 確認)。看到它不要以為失敗,看最後有沒有印出 segment 行數為準。
4. 依 CLAUDE.md 整理繁中筆記(含應用案例、Mermaid、來源註明「該片無字幕,逐字稿以 CPU faster-whisper 轉錄、非官方字幕」、⚠️非投資建議)。歸 knowledge/investing/ 中類:個股/產業→equity-research、心法/ETF/被動/宏觀市場研判→strategy、AI 輔助→ai-assisted、選擇權→derivatives、技術分析→technical-analysis、房貸稅務繼承→personal-finance。
   ⭐ Whisper 對人名與數字容易出錯,在來源區塊列出已還原的專有名詞對照(如「卧石」→沃什)。此頻道常見誤轉:「美肤/美肱/美肯」→美股、「美戛/美倔/美借」→美債、「美職儲/美聀儲」→聯準會、「風陷/風陰」→風險、「導火鎖」→導火線。
   ⭐ **數字務必逐項核實**:財報類比對 SEC/官方 IR、股價與漲跌幅比對公開資料,並在筆記中列出「已核實 / 需修正 / 未能核實」三類。未獨立查證的要明講。文末重申非投資建議。
   ⭐⭐ **新聞稿不會寫的風險細節通常在法說會 Q&A 裡**(2026-09-21 Viking 那篇實測:枯水規模完全不在財報新聞稿,是查法說會與分析師報導才挖到的,而影片把它講小了)。個股類務必同時查法說會與分析師報導。
   ⭐⭐ **核心 CPI 與核心 PCE 不可混用**(2026-09-14 踩過):核心 CPI 與聯準會偏好的核心 PCE 是兩個指標、數字差距明顯,引用時要講清楚是哪一個。
   ⭐ 此頻道常為「美投 Pro」付費訂閱做推廣,**務必在檔頭標明立場,不轉述付費素材**。
   ⭐ 產出 Mermaid 後跑 python scripts/knowledge/lint_mermaid.py <檔案>。⚠️ Mermaid 節點避免用圓形語法 `(("文字"))`,lint 會報 UNQUOTED-SPECIAL;一律用方括號 `["文字"]`。
5. 更新 README 表格、筆記數 badge、美投君作者索引篇數,跑 python scripts/knowledge/build_source_index.py(⚠️ 來源要放**完整網址**,只寫標題會漏收)。無 BOM UTF-8 commit([feat] 前綴)、git push -q origin main。⚠️ 精準 git add <檔案>,不要 git add -A;遇 git-lfs locksverify 錯誤改用 git -c lfs.https://github.com/shooter2062424/Knowledge.git/info/lfs.locksverify=false push 重試;不要用 pipe 判斷 push 成敗,改用 git rev-parse 比對。清暫存(音訊數十 MB)。
⚠️ commit 訊息:標題用 [feat] 或 [fix] 前綴,寫入 $TEMP/msg.txt 後 git commit -F;⛔ 不加 Co-Authored-By / Claude-Session 署名(使用者 2026-11-09 規則)。
無新片只回報、不空 commit。**回報時用頻道中文名稱「美投君 / 美投讲美股」**,列出新增/略過哪些影片。(session-only 每日排程,7 天後自動到期,到期前若仍需要請用 CronCreate 續排;完整 prompt 備份在 Knowledge repo 的 SCHEDULES.md。)
```

---

## 5. YouTube 來源總巡檢(排程 A,每日 07:03 / `3 7 * * *`;含八個巡檢頻道細則)

> ⭐⭐ **語音轉文字一律呼叫 `python scripts/media/whisper_transcribe.py <影片ID、網址或檔案> -o <輸出.txt> [--clip 起-迄 --prompt "詞表"(僅「定點重轉不通順處」時用)]`**(2026-11-08 使用者決定):引擎固定 faster-whisper `large-v3-turbo` int8、參數與 `[m:ss]` 輸出格式都在腳本裡,YouTube ID 會自動下載音訊並清暫存。**不要自己 inline 寫 `WhisperModel(...)`、不要換 `small`**;成敗看最後一行 `segments N`,一律前景執行。下文各處殘留的 inline 轉錄參數僅是歷史說明,以本腳本為準。 ⚠️ **不要預設帶 `--prompt` 詞表**(2026-11-08 十支影片基準:帶詞表 CER 6.9% 比不帶 5.8% 更差、術語召回沒提升;SenseVoice 整體 7.3% 也沒有比 turbo 好,中英夾雜尤其差,故固定 turbo)。流程:先不帶詞表轉錄 → 讀逐字稿 → **只有語句不通順、疑似專有名詞聽錯處**,才用 `--clip 起-迄 --prompt "正確詞表"` 定點重轉並取代;不通順靠讀稿與影片畫面判斷,不能靠 `avg_logprob`(分佈太窄抓不到)。

> 2026-09-01 新增,同日首次執行後依實測結果修訂。緣由:盤點發現 README 作者索引共 **49 位,
> 先前僅 3 位有排程涵蓋**,pi agent / MCP / Codex / CS336 等內容都得靠手動丟連結補。

### 排程 A 實際 prompt(2026-11-07 合併版;細則見第 1、2、4 節與下方八頻道版)

```text
每日巡檢 Knowledge repo 的 14 個 YouTube 來源,把新影片整理成繁中筆記。⚠️ Knowledge repo 筆記在 knowledge/、腳本在 scripts/。
⭐ 完整規則的唯一來源是 C:\Users\shoot\project\Knowledge\SCHEDULES.md:開跑前先 Read 第 5 節(含頻道清單與共通規則),再依來源讀第 1(IT咖啡馆 GitHub Weekly)、2(Gary Chen)、4(美投君)節的細則;各節 code block 內的步驟就是本任務的作業流程,照做。⭐⭐ 語音轉文字一律呼叫 `python scripts/media/whisper_transcribe.py <影片ID或檔案> -o <輸出.txt>`(固定 large-v3-turbo;**預設不帶 --prompt 詞表**,實測帶了更差;讀稿遇到語句不通順、疑似專有名詞聽錯處,才用 `--clip 起-迄 --prompt "正確詞表"` 定點重轉並取代),不要自己 inline 寫 WhisperModel、不要換 small、不要自己加 no_repeat_ngram_size;官方字幕優先,其次自動字幕(`scripts/youtube/transcript_tools.py fetch` 兩者都會抓),都沒有才轉錄。
來源分兩組(一律用 channel ID,不用 handle;回報時用頻道中文名):
A 核心三來源,有新的就全部處理:① IT咖啡馆 GitHub Weekly(UCXLV-KfDQAFUJ_as9H1Lfbw,第 1 節)② Gary Chen(UC9C3t-3ocL0LiwGRD0gBJ8A,第 2 節)③ 美投君/美投讲美股(UCBUH38E0ngqvmTqdchWunwQ,第 4 節,幾乎每支都要 Whisper)。
B 其餘十一頻道:Why QQ、Caleb Writes Code、YAHA學堂、白白说大模型、小Lin说、Redknot-乔红、Nick 美股咖啡館、轩辕的编程宇宙、橘鸦Juya(UCIDll3SRcbHwwcXbrwvBZNw,每日 AI 早報短影片,見第 5 節說明:同週早報併成週報式筆記並對官方來源核實,不逐日一篇)、Agent 煉金術士(UCvaNNUtaDbZbHJy3jtK5yhg,AI 產業新聞與 agent 工程整理短影片,有官方 zh 字幕,說明欄附一手來源連結;2026-11-22 加入,只巡 2026-11-18 之後的新片,更早不補;核實時優先讀說明欄所列原演講/原文)、Mia 码上 AI(UCEEj0DKPRQ3FS2AuccxRQJQ,AI 入門科普、無字幕要 Whisper;只巡 2026-11-05 之後的新片,更早的存量不補;⭐⭐ 使用者 2026-11-08 要求:科普頻道每篇都要把影片「提到但沒細講」的概念延伸到一手來源——官方部落格、論文、原始碼、模型卡逐項讀內文,標已核實/需修正/未能核實,延伸要完整到日後能靠這篇查到有用資料,可附小實驗,不是只複述影片;範例見 knowledge/technology/llm-internals/inference/llm-quantization-q4-q8-gguf-qat-explained-mia.md)(清單與 ID 見第 5 節;規則照第 5 節,含「當天新片全部處理、同題合併、先增補既有筆記」)。
⭐ 不設篇數與 Whisper 支數上限(使用者 2026-12-23 要求):當天新片當天做完,同一事件或主題合併成一篇;每個頻道列最新 15 部去重。只有會員限定、私人、下載失敗或非知識內容才略過,並記入第 5 節與原因。
共通鐵則:
- 去重:grep -rlF --include=*.md -- "<id>" knowledge/ (範圍必須是 knowledge/,不可用 .)。
- 同主題先 grep 既有筆記,能增補就增補(檔名不動,編號章節)。
- 數字、規格、論文、repo 一律讀一手來源內文再標「已核實/需修正/未能核實」;有 repo 就 git clone --depth 1 讀完刪除。只看搜尋摘要不算核實。
- 影片時間點只能來自帶時間逐字稿(scripts/youtube/transcript_tools.py find),不寫「約 X:XX」;專有名詞可疑處截圖核對(流程見 CLAUDE.md「影片筆記的時間、畫面、延伸校正流程」)。
- 若派 subagent 幫忙審稿或查證:指示裡必須要求它先讀完一手來源內文才可寫「已核實」,讀不到就寫「未能核實」並說明原因。
- 投資類標⚠️非投資建議;作者業配/聯盟/自家產品要在檔頭標明;Mermaid 節點用 ["..."] 並跑 python scripts/knowledge/lint_mermaid.py;[[wikilink]] 先確認目標存在。
- 每個來源各自 commit(訊息標頻道名),更新 README 表格與 badge、作者索引、python scripts/knowledge/build_source_index.py;精準 git add 不用 -A;push 遇 LFS locksverify 錯誤改用 git -c lfs.https://github.com/shooter2062424/Knowledge.git/info/lfs.locksverify=false push;用 git rev-parse HEAD origin/main 判斷成敗。.claude/scheduled_tasks.lock 絕不 commit。
- 完成後更新 SCHEDULES.md 第 5 節存量清單與「變更歷程」最上方一列,與筆記同 commit。
⚠️ commit 訊息:標題用 [feat] 或 [fix] 前綴,寫入 $TEMP/msg.txt 後 git commit -F;⛔ 不加 Co-Authored-By / Claude-Session 署名(使用者 2026-11-09 規則)。
無新片只回報、不空 commit。回報列出各頻道(中文名)新增/略過/順延哪些影片,以及各頻道剩餘存量。(session-only 每日排程,30 天後自動到期,到期前請依 SCHEDULES.md 重建;完整規則備份在 SCHEDULES.md。)
```

### 八頻道細則(排程 A 的 B 組作業流程;2026-09-28 版,持續更新)

```text
每日巡檢八個「有累積但沒有專屬排程」的頻道,把新影片整理進 Knowledge。⚠️ Knowledge repo 已於 2026-08-30 重整:筆記在 knowledge/、腳本在 scripts/。

⚠️⚠️ **頻道一律用 channel ID,不要用 handle** —— 2026-09-06 Gary Chen 把 handle 從 `@garytalksstuff` 改成 `@garychenai`,舊 handle 直接 404 讓當天排程整個失敗。**channel ID 不會因改名而變。**
若哪天連 channel ID 也拉不到,用既有筆記裡任一該頻道的 video id 反查:extract_info 後看 `uploader`/`uploader_id`/`channel_id`。

頻道清單(channel ID 均已於 2026-09-06 實際解析驗證):

| 頻道 | channel ID | 當時 handle | 字幕 |
|---|---|---|---|
| Why QQ | `UClkMmnf9yOKbYRMfOv1HvwA` | @whycallqq | 官方 zh-Hans |
| Caleb Writes Code | `UCuU9jE4MHHEIyYMbDfUPSew` | @CalebWritesCode | 自動(英文) |
| YAHA學堂 | `UC7ynDhvkWzAxctvxKrkwtsg` | @YAHAClass | 時有時無 |
| 白白说大模型 | `UCHrUrG5wJR1rjKkINFxm8yQ` | @白白说大模型 | 無(需 Whisper) |
| 小Lin说 | `UCilwQlk62k1z7aUEZPOB6yw` | @xiao_lin_shuo | 官方中文 |
| Redknot-乔红 | `UCAf2Y9FGJlE_ByXYF7BXv5g` | @redknot-miaomiao | 多數無(⚠️ `rQR_0WZzjV4` 實測無官方字幕,只有自動英文 ASR) |
| Nick 美股咖啡館 | `UCjrP2TtSTifuRJ76hW2IW1A` | @nick_stockcafe | 官方 zh-TW(2026-10-17 加入) |
| 轩辕的编程宇宙 | `UCLkwRNY9Ck9-d1ulZYHsl-Q` | @xuanyuancoding | 無(需 Whisper;2026-11-03 加入) |
| 橘鸦Juya | `UCIDll3SRcbHwwcXbrwvBZNw` | @imjuya | 每日「AI Morning News」短影片(1.5–8 分鐘);⭐ **有自動字幕 zh-Hans(不必 Whisper)**,說明欄有逐條新聞章節與一手來源連結(2026-11-08 加入;`transcript_tools.py fetch` 已改為官方字幕優先、無則自動字幕) |

步驟:
1. 逐個頻道列最新 15 部:
   yt-dlp --no-update --js-runtimes node --flat-playlist --playlist-end 15 --print "%(id)s" "https://www.youtube.com/channel/<channel ID>/videos"
   ⚠️ 回報時請寫出**頻道中文名稱**(如「Why QQ」「小Lin说」),不要只寫 channel ID,方便使用者閱讀。
2. 去重:一律用
   grep -rlF --include=*.md -- "<id>" knowledge/
   ⚠️⚠️⚠️ **範圍必須是 knowledge/,不可用 `.`** —— SCHEDULES.md 第 5 節存有本排程的存量清單(裡面就是一堆待處理 video id),對整個 repo 搜尋會讓**每一支存量都誤報 SEEN**,而且**完全不報錯**(2026-09-03 踩過,18 支全誤報)。
   ⚠️ -F fixed-string、-- 終止選項解析;--include 放在 -- 之前。exit code:0=SEEN、非0=NEW。不要用 `grep … | head -1`。逐支直接 grep,不要繞暫存檔。
   ⭐ **區分「真正的新片」與「已知存量」**:SCHEDULES.md 第 5 節已列的存量不必每天重新評估,只看清單外新冒出的 id(2026-09-23/24 實測可省下大量 metadata 查詢)。
3. ⭐⭐ **不設產出上限**(使用者 2026-12-23 要求,取代原「每次 2–3 篇」):當天新片全部處理,同題合併;每篇仍要比對一手來源核實,量大時分批派 subagent、分批 commit。
   ⭐ 挑選優先序:① **能增補既有筆記的優先**(同一工具/同一論文/同一事件的後續)→ ② 有官方或自動字幕的(成本低)→ ③ 其餘依新到舊。
   ⭐⭐ **動筆前先用 `grep -rl "<主題關鍵字>" knowledge/` 確認有無同主題筆記** —— 2026-09-22 實測:YAHA學堂一支 localhost 教學轉錄完才發現與既有部署筆記內容高度重疊,白花一支 Whisper。**能先看標題判斷撞題就先查**。
4. 取逐字稿:優先官方字幕(--write-subs --sub-langs zh-Hant/zh-TW/zh/zh-Hans/en),次之自動字幕(--write-auto-subs),都無才走 Whisper(下載音訊 --remote-components ejs:github + faster-whisper large-v3-turbo/int8(+initial_prompt 放標題、說明欄、專有名詞詞表;2026-11-08 起改用,small 僅當備援;純中文口播可改 SenseVoice-Small,見 CLAUDE.md),vad_filter=True、condition_on_previous_text=False、no_repeat_ngram_size=3、beam_size=5)。⚠️ 403 用同參數重試最多 3 次,不要改 player_client;連續 3 次全 403 且 log 有 `n challenge solving failed` ⇒ 先 python -m pip install -U yt-dlp。⚠️ 字幕下載遇 **HTTP 429 Too Many Requests** 就重試(通常第 2–3 次會過;⚠️ 但 `--write-auto-subs` 被限流較兇,曾連續 7 次全 429,遇到就順延別死磕)。⚠️ 不要用 `yt-dlp … | tail -1`。
   ⚠️⚠️ **Whisper 一律用「前景」跑,不要用 `nohup ... &` 背景跑** —— 2026-09-13/14 連續兩天踩到:背景 shell 環境變數不完整,torch/numpy import 會失敗(`_ARRAY_API not found` 後直接 Traceback)。前景超過 600s 會自動轉背景,再用 TaskOutput 等它完成即可。逐字稿寫暫存 .txt 再 Read。轉完掃結尾有無同句重複數十行(幻覺迴圈)。
   ⭐ **前景跑時 stderr 仍會印 `Failed to initialize NumPy: _ARRAY_API not found` 的 UserWarning,那只是警告、轉錄會正常完成**(2026-09-19 確認)。看到它不要以為失敗,看最後有沒有印出 segment 行數為準。
   ⭐ **影片說明欄常附指令與官方文件連結**(2026-09-23 YAHA 那支 Windows 安裝教學就是),Whisper 容易聽錯的指令直接從說明欄取原文。
   ⚠️ 遇影片被設為私人/會員限定就跳過並記錄,不要重試到底。
   ⚠️ Python 印中文/emoji 前先 sys.stdout.reconfigure(encoding='utf-8', errors='replace')。
5. 依 CLAUDE.md 寫作規範整理繁中筆記(含應用案例、Mermaid、結尾**完整網址**來源),歸三層結構最貼切中類(AI agent→knowledge/technology/ai-agents/*;LLM 架構/推論→knowledge/technology/llm-internals/*;Claude Code→knowledge/technology/claude-code;產業動態→knowledge/technology/ai-industry;AI 安全→knowledge/technology/ai-safety;軟體工程→knowledge/technology/software-engineering;系統設計/密碼學/資料庫→knowledge/technology/system-design;影像/設計工具→knowledge/technology/applied-ai/design;語言學習工具→knowledge/technology/applied-ai/language-learning;職涯與心態→knowledge/career/*;財經/個股→knowledge/investing/* 並標⚠️非投資建議)。
   ⭐⭐ **可查證的官方規格/價格/機制務必比對官方來源核實並標出補正處。影片若提到某個開源專案、官方報告或部落格原文,盡量直接讀那份一手素材** —— 實測這一步經常挖到影片沒講、但更重要的內容(例:讀 Anthropic 威脅情報報告原文才發現有預載台灣 12 個軍事目標的案例;讀 arXiv 2609.11873 才發現影片把 HCI 的高低方向講反了;讀 Milvus 2.6 官方說明才發現影片講的是舊架構,IndexNode 已移除;讀 Dream-RSI 論文才發現「差 162 倍」混了換模型與換策略兩個效果,同模型下約 1.7 倍)。
   ⭐⭐ **頭條數字要檢查「兩邊條件是否相同」** —— 2026-09-23 Dream-RSI 與 09-24 Opus 5.5 vs Sol 兩次實測,影片的對比常把不同模型、不同基準、不同廠商自報的數字放在一起比。
   ⭐⭐ **技術架構類影片要特別確認「版本時效性」** —— 2026-09-21 Milvus 那支講的是 2.5 及更早的元件拆法,照做會白架一套已不需要的 Kafka。
   ⭐⭐⭐ **影片若在講某個開源 repo,務必依 CLAUDE.md 先 `git clone --depth 1` 到暫存讀原始碼再整理,整理完刪除 clone(別 commit 進 repo)** —— 2026-09-19/20/22/23 四次實測,讀 repo 各抓到 2–4 處影片講錯或漏掉的關鍵資訊(09-23 Dream-RSI 影片說「直接給出代碼」,clone 後發現程式碼都還是「準備中」)。
   ⭐ **本庫自己也會寫錯**:2026-09-21 發現 Jev 筆記 §12.7 的「勘誤」本身是錯的(型態名稱確實是 `noul`)。**寫「更正」之前先對官方來源核實,別只憑直覺。**
   ⚠️⚠️ **「約 700 個 agent 協同攻破 Hugging Face」的說法有兩種正式出處互相矛盾**:Hugging Face 技術時間軸稱「單一自主 agent 編排,作為整合系統而非協同蜂群」;但 **METR 獨立調查(2026-08-26)與劍橋 CASP 論文(2026-09-28)都描述為約 700 個 agent 透過留言板協同入侵**。本庫 `rsi-recursive-self-improvement-anthropic.md` §8.6 已並陳兩方(2026-10-07 補正),**遇到就引用該節、註明出處,不要只採一方**。
   ⭐ 同主題已有筆記優先增補、檔名不動,檔頭與來源區塊同時列出兩支影片。⭐ RSI / Pace the Frontier 相關的後續一律併入 `rsi-recursive-self-improvement-anthropic.md`(已到 §12)。
   ⭐ **作者若推廣自家產品、業配或聯盟連結,務必在檔頭標明立場。**(⚠️ YAHA學堂 `CV7HX6qFglc` 說明欄含 `?via=yahaclass` 聯盟連結;Redknot `EsJKkDbHsec` 片中明示「與 ASML 合作出品」= 業配;Caleb 近期影片常夾 JetBrains 等業配段落;小Lin说 常夾 eSIM 等業配;Nick 美股咖啡館 說明欄固定附 IB 盈透證券與 Seeking Alpha 推薦連結,並販售 Excel 估值模型 / nickvischool 課程。)
   ⭐ **轩辕的编程宇宙 是動畫講解頻道(LLM / Agent 原理,無字幕需 Whisper)**:影片若在講某公司的設計文章或開源 repo,務必 clone 讀原始碼並核對影片用語與 repo 是否一致(2026-11-03 Super Agent 那支:Router/Walker/Watchdog 與 repo 的 orchestrator/worker 不同,repo 也沒實作 Watchdog);說明欄附自家圖文教程與動畫工具屬自我宣傳,標示即可。
   ⭐ **Nick 美股咖啡館 是個股/選股頻道**:一律歸 knowledge/investing/*、標⚠️非投資建議;片中股價、財報、內部人買賣、機構持股等數字務必對照 SEC(10-K/10-Q/Form 4/13F)或財報新聞稿核實;作者自述持倉要標明「作者持有、有利益關係」。澳洲生活、出國現金流等生活/理財雜談片優先度低,只在有可轉移的知識時才收。
   ⭐ **社群討論串、論壇熱帖這類材料要標明性質**(是自述不是研究、無樣本代表性)。
   ⭐ **涉及對特定公司/個人的指控時,務必標明是誰的單方陳述、對方是否回應,並並陳質疑動機的聲音,不做真偽判斷。**(⭐ 兩支影片內容高度重疊時也一樣:只記錄可觀察的重疊事實,不對成因做判斷。)
   ⭐ 產出 Mermaid 後跑 python scripts/knowledge/lint_mermaid.py <檔案>。⚠️ Mermaid 節點避免用圓形語法 `(("文字"))`,lint 會報 UNQUOTED-SPECIAL;一律用方括號 `["文字"]`。
   ⭐ 寫 `[[wikilink]]` 前先 `find knowledge -name "<slug>.md"` 確認目標存在,避免留下死連結。
6. 更新 README 主題表格、筆記數 badge、對應作者索引篇數(兩處都要),跑 python scripts/knowledge/build_source_index.py。無 BOM UTF-8 commit([feat] 前綴,訊息標作者名)、git push -q origin main。⚠️ 精準 git add <檔案>,不要 git add -A;遇 git-lfs locksverify 錯誤改用 git -c lfs.https://github.com/shooter2062424/Knowledge.git/info/lfs.locksverify=false push 重試;不要用 pipe 判斷 push 成敗,改用 git rev-parse 比對。清暫存(含 clone 與音訊)。
7. 完成後把 SCHEDULES.md 第 5 節的存量清單更新(移除已完成者、加入新片),並在「變更歷程」表最上方插入當日一列。
⚠️ commit 訊息:標題用 [feat] 或 [fix] 前綴,寫入 $TEMP/msg.txt 後 git commit -F;⛔ 不加 Co-Authored-By / Claude-Session 署名(使用者 2026-11-09 規則)。
無新片只回報、不空 commit。**回報時請用頻道中文名稱**,並列出本次新增哪幾篇、各頻道剩餘存量。(session-only 每日排程,7 天後自動到期,到期前若仍需要請用 CronCreate 續排;完整 prompt 備份在 Knowledge repo 的 SCHEDULES.md。)
```

### 頻道清單(⚠️ 2026-09-06 起一律用 channel ID,handle 只是給人看的備忘)

| 頻道(中文名) | channel ID | 當時 handle | 字幕 | 片長 |
|---|---|---|---|---|
| **Why QQ** | `UClkMmnf9yOKbYRMfOv1HvwA` | @whycallqq | 官方 zh-Hans | 10–18 分 |
| **Caleb Writes Code** | `UCuU9jE4MHHEIyYMbDfUPSew` | @CalebWritesCode | 自動(英文) | 8–11 分 |
| **YAHA學堂** | `UC7ynDhvkWzAxctvxKrkwtsg` | @YAHAClass | 時有時無 | 8–14 分 |
| **白白说大模型** | `UCHrUrG5wJR1rjKkINFxm8yQ` | @白白说大模型 | **無** | 8–19 分 |
| **小Lin说** | `UCilwQlk62k1z7aUEZPOB6yw` | @xiao_lin_shuo | **官方中文** | 15–29 分 |
| **Redknot-乔红** | `UCAf2Y9FGJlE_ByXYF7BXv5g` | @redknot-miaomiao | 多數**無** | 14–19 分 |
| **Nick 美股咖啡館** | `UCjrP2TtSTifuRJ76hW2IW1A` | @nick_stockcafe | **官方 zh-TW** | 11–32 分 |
| **轩辕的编程宇宙** | `UCLkwRNY9Ck9-d1ulZYHsl-Q` | @xuanyuancoding | **無**(需 Whisper) | 10–15 分 |
| **Agent 煉金術士** | `UCvaNNUtaDbZbHJy3jtK5yhg` | @AIAgentAlchemist(2026-11-22 加入) | **官方 zh**(抓取偶遇 429,重試) | 9–11 分;**只巡 2026-11-18 之後**;說明欄有章節與一手來源連結 |
| **Mia 码上 AI** | `UCEEj0DKPRQ3FS2AuccxRQJQ` | (2026-11-08 加入) | **無**(需 Whisper) | 約 10 分;**只巡 2026-11-05 之後**(起點影片 `GvlftOu2uNA`),更早存量不補;⭐ 科普頻道,筆記須深度延伸(見 prompt) |

> ⭐ 列表網址一律寫成 `https://www.youtube.com/channel/<channel ID>/videos`。

**已移除:`@TheStormMedia`(風傳媒 下班經濟學)** —— 首次巡檢實測六支裡**三支會員限定抓不到**,
免費部分偏健康與政論(還有一支 56 分鐘政論),與本倉庫主題距離遠、成本效益不佳。

### 產出上限:已取消(2026-12-23)

使用者要求當天做完,不再累積存量。品質靠「同題合併、逐篇核實」維持,不靠限量。原限量是 2026-09-01 為避免一次灌水而設。

挑選優先序:①**能增補既有筆記的優先**(不製造重複主題,價值最高)→ ②有字幕的(成本低)→ ③新到舊。

### 存量清單(2026-09-01 首次巡檢盤點,已完成 1 支)
- ⭐ **2026-12-28 巡檢(排程 A,手動)**:新片 19 部,處理 7 篇,略過 12 部(理由見變更歷程);存量 0。

- ⭐⭐ **2026-12-23 存量全部清完**:先前順延的 133 支已全部處理,**目前存量為 0**;本列以下各日期寫的「順延/存量」僅為歷史紀錄,不需再評估。略過:會員限定 `aP-Wp_t4NNA`(Mia)、`onOT4mmJ17M` `0PmaZM2d1Qg`(轩辕);非知識或無新增內容 `gPh5T2eUFgU`(YAHA)、`q__tH7crJzA` `joyqqbQC45Y`(Mia)、`5hneifDv_z0`(白白)。
- ⭐ **2026-12-23 巡檢(排程 A)**:IT咖啡馆、美投君無新片;Gary Chen 僅 `Sq1i5HPW3VQ`(會員限定,永久跳過)。Why QQ `hvof8sOmj1E` + Agent 煉金術士 `xOHkyxlJcn0` 合寫 ai-industry/claude-opus-5-6-sonnet-5-6 新篇(貨櫃港數字與第三方實測未能核實);YAHA `CtKztpfAR_g`(Claude Code 2.1.339,Whisper 1 支)併入 2.1.333–335 筆記 §六。**順延**:橘鴉 `56iDxMY0ZxU` `xmCICFdeaKY` `RSDF8r9eUB4`(等週報);Mia `8z0pnZi1BqI` `UMNJtdF0Tco` `15_NzdsGTs4` `q02-hxUdFnI` `joyqqbQC45Y` `GU9dkt2r1AA`(需 Whisper);Nick `DswVRUWu2hc` `EEOixIbThpg` `TJrhnFCPUvk` `2ObiEHiaR8g` `oWm5MD7NSzs`;YAHA `-WVNwcl1wRM`(SleepyToken,先判定是否推廣)`DvIrxlswkxc` `YzRgr-pETBk` `27h5cTnSNi0`;Caleb `ihOMQ3LY3-Y` `PD7CSTQSFI0` `qkvfKK3NP8A`;白白 6、轩辕 4(含 `jlzn0KLOFik` MiniMax KV Cache)、Redknot 2、小Lin 2;Agent 煉金術士 `30KGy9zVDRg`。
- ⭐ **2026-12-22 巡檢(排程 A)**:IT咖啡馆無新片;Gary Chen 僅 `Sq1i5HPW3VQ`(會員限定,永久跳過);美投君無新片。Agent 煉金術士 `tkZrk54QXZ4`(Anthropic 封鎖預訓練研究)✅ 新篇 ai-safety/anthropic-pretraining-research-block-compute-multiplier-pulling-up-ladder-agent-alchemist(讀 12/18 公告與 10/12 蒸餾文章、HN;API 非預設封鎖需修正;Alpöge、Atlas 300i、Reddit 884 分、Clem 2.8 萬讚、NVIDIA/Musk 貼文未能核實,X 402 與 Reddit 被擋未繞過)。Why QQ `goriyhI3cKc`(Rust×Rattle×Zero 72 回合)✅ 新篇 ai-agents/applications/rust-rattle-zero-ai-coding-languages-72-rounds-hidden-tests-why-qq(讀作者 repo 與兩家官方 README;Rattle 全程 --unproved、8,838 應為 8,827、42 檔非結果一致、預實驗未能核實)。Whisper 0 支。**新存量(順延)**:Nick `DswVRUWu2hc`(SOFI 一年腰斬,官方字幕已抓、未整理)、Mia `8z0pnZi1BqI`(Opus 5.6 日報,無字幕需 Whisper)、橘鴉 `xmCICFdeaKY`(12/21 早報,等本週併週報)及 `56iDxMY0ZxU`;其餘(Alchemist `30KGy9zVDRg`、Why QQ `L39IZQ99KxE` 略過、Caleb 3 支、YAHA、Mia 其餘、Nick、小Lin、轩辕、白白、Redknot)同 12/21。
- ⭐ **2026-12-21 巡檢(排程 A)**:IT咖啡馆(143 期尚未上架)無新片;Gary Chen 僅 `Sq1i5HPW3VQ`(會員限定,永久跳過)。美投君 `U05l0SFTgWw`(AI 變現,Whisper 713 段)✅ 新篇 investing/strategy/ai-monetization-reality-enterprise-agents-cloud-analogy-meitoujun-20261220(讀 Anthropic 424B4、JPM Outlook 2027、Menlo、Ramp、Census、Fivetran;⚠️ JPM 1.5 兆是 2029 年、招股書無 80% 企業、9 倍疑為 NRR 900%;3,700 億、MS 29%、PwC 未能核實;標美投Pro 業配)。Why QQ `_AoPxjRtPh8`(TinkerBench)✅ 新篇 ai-agents/autonomy/tinkerbench-agents-fine-tune-small-models-pareto-lift-why-qq(讀官方頁與兩個 repo;榜單 AA 對官方分數不同、「40% 低於基座」「247MB」未能核實、復現 Agent 只是單次超參 JSON)。Agent 煉金術士 `EqxlWJijXio`(跑跑卡丁車 PPO)✅ 新篇 machine-learning/kartsim-ppo-racing-ai-claude-coach-home-5090-19-hours-agent-alchemist(讀 KartSim repo;學習率不等於 PPO 小幅、模擬器與官服不可直接比、資源包有版權)。Whisper 1 支(美投君)。**新存量(順延)**:Alchemist `30KGy9zVDRg`(Kling 4.5 一拳超人二創);Why QQ `L39IZQ99KxE`(Brick Siege 遊戲預告,非知識類略過);Caleb `PD7CSTQSFI0` `qkvfKK3NP8A` `NOids3JEzGc`;橘鴉 `56iDxMY0ZxU`(12/20 早報,等本週累積併週報);YAHA `27h5cTnSNi0`(Orca 教學,字幕 429、可併 Orca 筆記)等舊存量;Mia 8 支新片需 Whisper;Nick 5 支、小Lin `p5bC9gIP3hQ` `BHQEtI_JZhg`、轩辕 4 支、白白 6 支、Redknot 2 支同前。
- ⭐ **2026-12-20 巡檢(排程 A)**:IT咖啡馆(143 期尚未上架)、美投君無新片。Gary Chen `OBgKYId_YdY` 併入 Rieseberg「對模型更有野心」筆記 §十;Why QQ `nYMURfBExRo`(MolmoWeb2)✅ 新篇;橘鴉 `9VNdmL7jG1o` `WFoPTz93SWM` `exjG3dQY5o0` `a-mt_WCZwZ4` `oZ_E4cnmTyg` ✅ 併成 12/15–12/19 週報(僅 12/18 讀到字幕;橘鴉存量清空)。Whisper 0 支。**順延**:YAHA `-WVNwcl1wRM`(SleepyToken,新,⚠️ 先判定是否推廣);Mia `9SVUhkzNlPc` `930Is-102Qk`(新,需 Whisper)+ `nnULn3qGHd0` `EW5U_NEHi24` `GKZVZJlLKNg` 與更早存量;其餘舊存量同 12-19 條。
- ⭐ **2026-12-19 巡檢(排程 A)**:IT咖啡馆 142 期 `xmRKlzMYS_w`(首播後 Whisper/字幕)✅;美投君無新片;Gary Chen 無新片(`Sq1i5HPW3VQ` 會員限定永久跳過)。B 組:Why QQ `SiGpsSgp5eM`(Hydra 1 Flash)✅ 新篇;Caleb `dPesXIRFC2U`(RSI)併入 Anthropic RSI 筆記 §十四;Mia `xgAcdLYwk1c`(Pickle,Whisper)✅ 新篇。另併使用者丟的連結:老王 `TWQ6m6lnH64` + arXiv 2612.02442 併入 Freehand 筆記、Semi AI Radar `XYnyLkFlX50`(Whisper)Sim-to-Real 新篇。**順延**:橘鴉 `a-mt_WCZwZ4` 等併週報;白白 `I9h42ul4dTI`;Alchemist `30KGy9zVDRg`;YAHA `DvIrxlswkxc`;Caleb `PD7CSTQSFI0`;Mia `nnULn3qGHd0` `EW5U_NEHi24` 與更早存量;其餘舊存量。
- ⭐ **2026-12-18 巡檢(排程 A)**:IT咖啡馆、美投君無新片;Gary Chen `Sq1i5HPW3VQ` 會員限定永久跳過。處理三項、Whisper 1 支(Mia)。Gary `n_dhqjyCb-U`(多 Agent vs 單 Agent + Skills,頻道字幕)✅ 新篇;Why QQ `oto5zgSshbc`(微軟 Agensh 1.5)✅ 新篇;Agent 煉金術士 `zhdPha7V1BM` + Mia `7ZxS8htYvxc`(Whisper)併入 Lauren Tan「所有程式碼都是垃圾」筆記 §九。**順延**:橘鴉 `exjG3dQY5o0` `WFoPTz93SWM` `9VNdmL7jG1o`(等同週併週報);Mia `GKZVZJlLKNg` `cVf25CieHsM`(新)+ `DjCY4jcGNA8` `u6LjGABiZ8I` `uneLaGsn0L8` 與更早存量(皆需 Whisper);Why QQ `L39IZQ99KxE`(Brick Siege 遊戲預告,非知識類,略過);YAHA `hxA197QEd1U`(Anthropic 官方 Rust SDK)`YzRgr-pETBk` 等;Nick `EEOixIbThpg` 等;Redknot `blIeGYtV8JQ` `IBC2sW6FP9I`;白白、轩辕、Caleb、小Lin说舊存量;Agent 煉金術士 `EqxlWJijXio`。
- ⭐ **2026-12-17 巡檢(排程 A)**:IT咖啡馆(週日才出)、美投君無新片;Gary Chen `Sq1i5HPW3VQ` 會員限定永久跳過。處理三篇、Whisper 1 支(Mia)。Gary `DCxDZ84WR0U` + Agent 煉金術士 `Z6uQdViE1Js` + Mia `Qn7TZQn64ig`(Whisper)合寫 OpenAI Skydive 新篇;Agent 煉金術士 `nMt2mTEnDWE`(Shopify 10 倍 prompt)新篇;Why QQ `Bqg1Udg0zwA`(JEPA 宣言)新篇。**順延**:橘鴉 `WFoPTz93SWM`(12/16 dotmail)與 `9VNdmL7jG1o` 等同週併週報;Mia `DjCY4jcGNA8` `u6LjGABiZ8I` `uneLaGsn0L8`(新,需 Whisper)+ 前日 `-nnlexYJmYw` `j9H7rGOSGkM` `JgJ1QNksUVc` 與舊存量;YAHA `YzRgr-pETBk`(新)等;Nick、白白、轩辕、Caleb、小Lin说、Redknot 舊存量;Agent 煉金術士 `EqxlWJijXio`。
- ⭐ **2026-12-16 巡檢(排程 A)**:IT咖啡馆、美投君無新片;Gary Chen `Sq1i5HPW3VQ` 會員限定,永久跳過。B 組處理三篇、Whisper 0 支。Why QQ `Efzph92EDnQ`(DeepSeek V4.1 Flash 1214,官方字幕)✅ 新篇;Agent 煉金術士 `aHKYWEEB84g`(Marc Lou ShipFast 營收,官方字幕)✅ 新篇;Caleb `_kpG-y6DGWY`(vLLM,自動英文字幕)✅ 新篇。**順延**:橘鴉 `9VNdmL7jG1o`(12/15 早報,等同週併週報);Mia `-nnlexYJmYw` `j9H7rGOSGkM` `JgJ1QNksUVc`(新)+ 舊存量 `KfwF6gvJBFM` `aI6IECRJXtI` `HICIzKFRXKM` `aP-Wp_t4NNA` `xEzurzWvqCY` `q__tH7crJzA` `D4A1JBNQ6lg` `mWnUjxO7PcI`(皆需 Whisper);YAHA `27h5cTnSNi0` `CtKztpfAR_g` `PeLkvtzsC9I` `5TZtmpzfixU` `nIR0tgu7SJY` 等;Nick `TJrhnFCPUvk` 等;Agent 煉金術士 `EqxlWJijXio` `rYmfyqqzU8w`;白白 `MLQIiI_p_rM` 等;轩辕、Caleb、小Lin说、Redknot 舊存量。
- ⭐ **2026-12-15 巡檢(排程 A)**:IT咖啡馆、美投君無新片;Gary Chen `Sq1i5HPW3VQ` 為會員限定,永久跳過。B 組處理三篇、Whisper 0 支。Why QQ `G1yaY4u-vZM`(ErrorBook-RSI,官方字幕)✅ 新篇;小Lin说 `6YIsxfqqMiU`(政府國債五條出路,官方字幕,moomoo 業配)✅ 新篇;橘鴉 Juya `YTimoVbvA4E` `SDJAmOW2f_c` `8KsYlRUkAI8` `dK7djtWhWH0` `sdPCdzkPy9Q` ✅ 併成 12/10–12/14 週報(橘鴉存量清空)。**順延**:YAHA `27h5cTnSNi0`(Orca 多 agent 教學,自動字幕)、`MgUhzpaUREo`、`D1_rt7ACE4w`、`CwZAb89jgxs`;Nick `TJrhnFCPUvk`(官方 zh-TW,⚠️投資);Mia `KfwF6gvJBFM` `aI6IECRJXtI` `HICIzKFRXKM` `aP-Wp_t4NNA` `xEzurzWvqCY` `q__tH7crJzA` `D4A1JBNQ6lg` `mWnUjxO7PcI`(皆需 Whisper);Agent 煉金術士 `EqxlWJijXio` `rYmfyqqzU8w`(官方字幕);白白 `MLQIiI_p_rM`(需 Whisper)。⚠️ 今日字幕下載多次 HTTP 429。
- ⭐ **2026-12-14 巡檢(排程 A)**:IT咖啡馆、Gary Chen 無新片。美投君 `TUlOR1KxQ-k`(Whisper)✅ 新篇 investing/strategy/fed-proactive-tightening-no-look-through-meitoujun-20261213(讀 FOMC 聲明、點陣圖、沃什記者會逐字稿、BLS CPI;⚠️ 汽車保養 +0.6% 非 +1%、布蘭特未破 80;標 moomoo 業配)。B 組新片九支,處理三支、Whisper 1 支。 Why QQ `Yq3Z-LydX0E`(Nano Banana 3 分圖層,官方字幕)✅ 併入 applied-ai/design/nano-banana-3-layers-transparent-svg-model-card-juya §6(⚠️ 硬遮罩規格、`svg_layering` 小寫限 v1beta)。 Agent 煉金術士 `fKEzvjY3sDE`(Housel 人人有 AI,官方字幕)✅ 新篇 investing/strategy/morgan-housel-ai-everyone-has-ai-edge-behavior-agent-alchemist(⚠️ 世代倍數重算 1.28/9.98)。 Mia `i0gUlZosWJ0`(12/13 日報,Whisper)✅ 新篇 ai-industry/mia-ai-daily-2026-12-13-openai-riemann-claude-verify-astra-keystroke-tax(查清 OpenAI 12/12 手稿與 Alpöge 兩次宣布關係;⚠️ abc 檢查 4 組過 3 組)。**順延新片**:Juya `dK7djtWhWH0`(12/13 早報 OpenAI 12 篇數學手稿,官方字幕)併入 12/10 起週報(連同 `8KsYlRUkAI8`、`SDJAmOW2f_c`、`YTimoVbvA4E`);Agent 煉金術士 `EqxlWJijXio`(19 小時練 AI 跑跑卡丁車,官方字幕);YAHA `MgUhzpaUREo`(Claude Sheets 實測,自動字幕);白白 `MLQIiI_p_rM`(27 年 AI Agent 工程師能力,無字幕);Mia `aP-Wp_t4NNA`(Claude MV)、`xEzurzWvqCY`(DeepSeek 會救 Claude 嗎)、`q__tH7crJzA`(本地部署搞笑教學),皆需 Whisper 待查。其餘存量同 12-13 條。
- ⭐ **2026-12-13 巡檢(排程 A)**:美投君無新片(最新 12 支皆已收)。IT咖啡馆 `_NIE5FS_tF8`(141 期,Whisper)✅ 新篇 github-weekly/issue-141(五個專案 gh api 核對、clone 讀 Freehand `agent.py`;⚠️ 影片 OpenCode 花費 43.09 應為論文 13.09 美元;raw 141.md 仍 404)。Gary Chen 新片四支:`XUHZnUieOqA`(Astra 6.3 想回 Codex,官方字幕)✅ 與 Why QQ `iURy280LsuU`(官方字幕)、Mia `XjGJHa7URPQ`(Whisper)合寫新篇 ai-industry/gpt-6-3-astra-release-native-audio-video-gary-why-qq-mia(讀官方模型頁、四份 API 文件、System Card、AA 專文;⚠️ Mia「與 Fable 標價一模一樣」只限輸入輸出、Simon Willison 偏好 xhigh 原文未明說、KernelGen 兩組數字口徑不同;❓ X 貼文 402 讀不到);`E13hO2u29wA`(3 隻 Grok Bot,官方字幕)✅ 併入 ai-agents/foundations/always-on-agent-grok-bot-lee-robinson §九(核實 Routines 11 種觸發、最短 5 分、50 個上限、Pages 留言;⚠️「背景排程讀不到別隻 bot 對話」較像設計非 bug);`Sq1i5HPW3VQ`、`4LUtbEsNA3Y` 會員限定永久跳過。B 組處理 Why QQ、Mia 各 1(併入上述 Astra 篇),Whisper 共 2 支(IT咖啡馆 + Mia)。**順延新片**:Juya `8KsYlRUkAI8`(12/12 早報 GPT-6.3 Astra,官方 zh-Hans)、連同存量 `SDJAmOW2f_c`(12/11,自動字幕)、`YTimoVbvA4E`(12/10,官方 zh-Hans)等湊滿一週併週報,可連 Astra 篇;YAHA `D1_rt7ACE4w`(Mac 零顯卡跑 ComfyUI 用 Google AI 雲端 A100,自動字幕)、`CwZAb89jgxs`(Claude Code 電子寵物,自動字幕);Mia `D4A1JBNQ6lg`(12/12 日報,Astra 智能指數第二,需 Whisper,可併 Astra 篇)、`mWnUjxO7PcI`(虛幻引擎 6 刪藍圖,⭐ 有自動字幕不必 Whisper)。其餘存量同 12-12 條。
- ⭐ **2026-12-12 巡檢(排程 A)**:IT咖啡马、Gary Chen、美投君無新片。B 組新片九支,處理三支、Whisper 0 支。 Why QQ `oUyv-K09vhw`(Sakana AutoSim,官方字幕)✅ 新篇 ai-agents/autonomy/sakana-autosim-programmatic-regression-agent-writes-physics-simulator-why-qq(派人讀 arXiv 2612.11280 v2 全文、互動部落格與示範卡、clone repo;⚠️ 基線 7 個非 8 個、6.6 秒只是 DISCO、代碼審查混了附錄 D 與部落格示範卡、ISAE-Supaero 只是第一作者所屬、評估隔離論文自承漏洞)。 Agent 煉金術士 `m25Ovc0LZuE`(Altman 智力上限,官方字幕)✅ 併入 ai-safety/openai-perplexity-intelligence-ruler-stop-line-mia §7(派人讀 a16z 訪談全文與十餘份原文;⚠️ 訪談約錄於 12/3、署名含 Brockman、等待期是 Amodei 提案非回應;❓ Hassabis 12/4 演講未找到)。 Agent 煉金術士 `YWUq-yBD_3s`(Nano Banana 3 做 Live2D,官方字幕)✅ 併入 applied-ai/design/nano-banana-3-layers-transparent-svg-model-card-juya §5(派人讀 Gemini API 文件、Live2D 教學與價格、ずんだもん原片 `1g9xwnGZ9iE` 與五個 repo;⚠️ See-through 23 層、12/9 新 repo 約 30 個、momotomo1 沒用 Live2D;❓ 三則 X 貼文與 Coconala 中位數未能核實)。 **順延新片**:Juya `SDJAmOW2f_c`(12/11 早報 Qwen-SVG,無字幕?待查,併 12/9 起週報與存量 `YTimoVbvA4E`);YAHA `Qzq2llsgMzc`(Claude Explore 複製 Artifacts 教學)、`VnluzsbvKL4`(Nano Banana 3 加 Claude Code 做 3D 滾動網站,可併 Nano Banana 3 筆記);Mia `T0oWmeiv-v8`(12/11 日報:GPT-6.3 Astra、Claude Duet、Model 7)、`bp5VQw9FAGw`(讓 Claude 把學 AI 做成遊戲)、`Jb3uG8JWjyo`(AI 為何只剩中美兩家),皆需 Whisper。其餘存量同 12-11 條。
- ⭐ **2026-12-11 巡檢(排程 A)**:IT咖啡馆、Gary Chen、美投君無新片(Gary `4LUtbEsNA3Y` 為既有存量)。B 組新片九支,處理三支。 Why QQ `xy1nrCxgeaU`(Cactus Mirage,官方字幕)✅ 新篇 llm-internals/inference/cactus-mirage-22mb-on-device-vlm-2bit-structured-perception-why-qq(派人讀官方部落格五篇、模型卡與 config、PyPI、repo commit f16bf49、issue #188/#189/#190/#201、HN、兩篇同名 arXiv;⚠️「2 位元」不含嵌入層與 mHC、表單決策為另一次請求、引擎不開源、延遲無測試條件;❓ 三段參數拆分官方無文字、8 個重音詞、LLMTest、OpenCV、Needle 3 當後端未能核實)。 Agent 煉金術士 `x1k0jfhkzkQ`(Muse 台灣上線,官方字幕)✅ 併入 ai-agents/applications/meta-muse-beginner-guide-instagram-threads-gary-chen §8(派人讀 Meta 新聞稿、說明中心十餘頁、條款與隱私政策、台灣 App Store 頁、Fortune 美聯社稿、中央社/iThome/聯合報;⚠️ 台灣價影片 530/2,700 元,媒體報 650/3,300 元;@muse.ai 信箱台灣是否開放存疑;❓ 祖克柏一億 token 原貼文、邀請碼官方條款未找到;作者附邀請碼有利益)。 Mia `zfScEvQh0hg`(推理比訓練重要 12 倍,Whisper 1 支)✅ 新篇 llm-internals/inference/inference-12x-training-yc-paper-club-decode-batching-kv-cache-provider-gap-mia(派人讀 YC 原片 `mHNKuH-9OxU` 逐字稿全文與六張投影片、作者實驗頁、DeepSeek-V3 摘要、DeepInfer 部署問答三個版本、Anthropic 與 DeepSeek 價格頁、fast mode 文件;⚠️ 38 美元為離峰營收且現行版已改寫、Opus 5.5 快取讀取 5%、14 個 endpoint 且指標不同、1,617 與 131 秒來自兩組測試;❓ 896 GB/s、2% 算力未能核實)。**未處理新片(順延)**:YAHA `hFGyVKahDeY`(Claude Install as app,僅英文自動字幕);白白说 `Fcd_Xvkx8Ww`(8K token 撐 100 輪對話,需 Whisper);轩辕 `jlzn0KLOFik`(MiniMax KV Cache 放硬碟,需 Whisper,可併 kv-cache 或 Juya 週報提到的 MFlashKV);Mia `Y5BGRE7XfHo`(12/10 日報)、`ZDiujjkRyec`(48 個 AI 在 Minecraft 開戰),皆需 Whisper;Juya `YTimoVbvA4E`(12/10 早報,有字幕,等本週累積後併週報)。其餘存量同 12-09 條目。本輪 Whisper 1 支。
- ⭐ **2026-12-11 使用者要求處理 12/10 順延存量(非排程)**:YAHA `IlSsk4KPgT8`(Google Flow × Omni 1.2 Flash,英文字幕)✅ 新篇 applied-ai/design/google-flow-omni-1-2-flash-360p-draft-upscale-credits-yaha(派人讀 Flow 說明中心點數/模型/編輯/圖像頁、blog.google 發布文、API 文件;總帳 305/235 點吻合;⚠️ 降價 30% 是 API 價、15 秒 720p 單支 60 點、參考圖 6 張僅 API;❓ 12/5 停用日、延伸片限 720p 未能核實)。 Juya 12/1–12/8 七支(`D0JL8tR1xhA` `Jg0X7QUwRK8` `upKBNp7ZdE0` `B1moil8tZFs` `W6N8vH14riE` `HuKl6fR2JYM` `lel5yC8ea9s`,簡中字幕)✅ 新篇週報 ai-industry/ai-morning-news-weekly-2026-12-01-to-12-08-juya(派人讀 15 個官方頁面;❓ Kaplan 圖中模型數、Ergo「首款」、M4 價格、SemiAnalysis 25%–44% 未能核實;Claude Code 更新日誌查無「自動壓縮讓並行請求排隊」條目)。 Nick `t0NcE_OSSRc`(Caterpillar,字幕後半為語音辨識)✅ 新篇 investing/equity-research/caterpillar-ai-power-generation-cyclical-valuation-nick(派人讀 Q3 2026 8-K 與法說、FY2025 10-K、投資人日、Q1 法說;⚠️ 36%/75% 為 sales to users,財報營收 +18%/+30%;長期目標 4 月已上調 6–9%;市值約 2,580 億;❓ 晨星護城河來源、P/OCF 35 倍、EPS 共識 18.5% 未能核實;標 Seeking Alpha 與 IB 導流)。 Mia `azm7gzGek5s`(OpenAI 困惑度量尺,Whisper)✅ 新篇 ai-safety/openai-perplexity-intelligence-ruler-stop-line-mia(派人讀 OpenAI 原文與內嵌圖表資料、Suleyman/Altman 貼文、micjm、兩篇 arXiv、HN、作者結果頁;⚠️ 原文未寫對數底、問號格非停止線、「特例」指評測資料、Anthropic 已回應)。 Mia `jiG3V1WuhM8`(12/9 日報,Whisper)✅ 新篇 ai-industry/mia-ai-daily-2026-12-09-claude-cryptanalysis-ban-dwarf-planet-knuth-nemesiis(派人讀 Anthropic、Knuth 網頁、Grubbs 文章、OpenAI 兩篇、MSRC、claude.dev、Sumner 貼文;⚠️ NemesIIS 拼法、Knuth 暫停對象;❓ Knuth 來信數字與三條社群消息未核實)。本輪 Whisper 2 支(皆 Mia)。12/10 條目列出的順延新片至此全數處理完;更早存量仍同 12-09 條目。
- ⭐ **2026-12-10 巡檢(排程 A)**:IT咖啡马、美投君無新片。Gary Chen `lAeB3KZljss`(黎曼猜想被 AI 攻破與 Steerability)✅ 併入 ai-industry/riemann-hypothesis-alpoge-claude-lean-proof-agent-alchemist-why-qq §八(Quanta、IEEE 內文證實 Masullo 940 頁;零點驗證 Wikipedia ✅;❓ Soares 五十年、一千多條定理、Masullo 12 年與致謝、blindspot pass 未能核實;標付費社群推廣)。B 組:Why QQ `xUqhgG2zflE`(Whisper 1 支)+ Caleb `rUmQxcWlpBk` ✅ 併入 ai-safety/ai-cryptography-lattice-papers-vs-joint-statement-why-qq §4(讀 Cloudflare 官方部落格、GTS 公告頁、HelpNetSecurity、CSO Online 內文;更正影片「未來 90 天吊銷 P-256 中間憑證」→ GTS 原文為 on or before 2027-03-15、且 may temporarily stop;實測 cloudflare.com/google.com 憑證鏈中間 CA 為 P-256;❓ CIRG、Musk、Reuters 原文、NSA 公告原文未能核實;Caleb 片含 Micro Center 贊助段)。 橘鴉 Juya `j550N9Qug6I`(12/9 早報,官方字幕)✅ 新篇 applied-ai/design/nano-banana-3-layers-transparent-svg-model-card-juya(讀 Google 部落格全文與模型卡 8 頁;早報七項皆 ✅;⭐ 模型卡:顏色控制 1033 輸 GPT-Image-2.5 的 1146、字型略輸、風格化 1040 比前代 1098 退步;評測為 Google 自跑;該片其餘條目 dotmail/MiniMax Code/Muse Ember 1.1/Ling-3.2-flash 等未核實)。**未處理新片(順延)**:Mia `jiG3V1WuhM8`、`azm7gzGek5s`(後者談 AI 與百萬美元難題,宜併黎曼/Navier 筆記,需 Whisper);YAHA `IlSsk4KPgT8`(Google Flow 2026 指南,可併 Nano Banana 3);Nick `t0NcE_OSSRc`;Juya 12/2–12/8 七支(`lel5yC8ea9s` `HuKl6fR2JYM` `W6N8vH14riE` `B1moil8tZFs` `upKBNp7ZdE0` `Jg0X7QUwRK8` 及 `D0JL8tR1xhA`)宜併成週報;其餘存量同 12-09 條目。
- ⭐ **2026-12-09 巡檢(排程 A)**:核心三來源無新片(Gary Chen `4LUtbEsNA3Y` 為會員限定,永久跳過,已於 11/14 記錄)。B 組處理 2 篇、Whisper 0 支:Why QQ `iYtjUFH8xB0`(黃仁勳參議院聽證會)併 Agent 煉金術士 `aPprnmM1f7g` ✅ 新篇 ai-industry/jensen-huang-senate-hearing-megaspeed-chip-smuggling-four-stations-whyqq-agent-alchemist(派人讀 8-K、DOJ 新聞稿、聽證逐字稿前半;❓ 23 位參議員、商務部 2024 調查、新規 11/19 生效、12/1 與 12/2 行程未能核實;聽證頁 403、聯邦公報 PDF 讀不到);Why QQ `NkmnP1uJDuU`(微軟 Freehand)✅ 新篇 ai-agents/foundations/freehand-microsoft-minimal-bash-harness-bitter-lesson-why-qq(讀 arXiv 2612.02442 全文與 repo;影片「50 行讀取限制」「3 秒超時」論文找不到,實為 30 秒/120 秒;HN 500 贊貼文未找到)。**順延**:Why QQ `ZcCQeUlDCZw` `BXao4E2dhgY` `83aNKCoaBOQ`;Caleb `qkvfKK3NP8A`(可併 Qwen4 筆記) `NOids3JEzGc` `SWj4o8QadPM` `HebScUFYFQA` `cmBD5u7F5zQ` `8ZLhSNvG2aY` `IfiTVZS-dhk`;Redknot `IBC2sW6FP9I`;Juya `lel5yC8ea9s` `HuKl6fR2JYM` `W6N8vH14riE` `B1moil8tZFs` `upKBNp7ZdE0` `Jg0X7QUwRK8` `D0JL8tR1xhA`;Agent 煉金術士 `rYmfyqqzU8w` `4zfis_hK6VA` `CYu_FxAv1eo` `yZV2WU3-jwA` `V8g7KyqIzE4`;白白 `Zek_fAIZdnA` `gPmPOP6kNvM` `y8iRPqEoZ9o` `V-coqrw5gcY` `lX6_4jfB0ec` `MKmT4oMKzxk` `PKMn3quHhZM` `5hneifDv_z0`(皆需 Whisper);轩辕 `ATwBqOV5CyY` `ApTT9Eg2nlY` `Md1jYMKzGRw`;YAHA `CtKztpfAR_g` `DcD77bx12wM` `PeLkvtzsC9I` `5TZtmpzfixU` `nIR0tgu7SJY` `mF18A47sLkg` `a2AqVK4X9dc`;Nick `9tG-8r3jBGY` `SNuUJYtD2L4` `fWykUEfzZso` `PowFk00xIig` `8TdPg5AFx4M` `TPSXYWOLAjY` `2ObiEHiaR8g` `oWm5MD7NSzs`;小Lin `BHQEtI_JZhg` `p5bC9gIP3hQ`;Mia `qKS0h6kYuQM` `N7nSK9psXFA` `_JBb3F4Sj4k` `BMxw6Nkkcx0` `rQsd73p_--c` `6IJZOlhzJ_E` `WO3pSZxADz4`(`pXqHqPdmfs0` 會員限定永久跳過)。
- ⭐ **2026-12-08 巡檢(排程 A)**:核心三來源(IT咖啡马、Gary Chen、美投君)無新片。B 組處理 2 篇、Whisper 0 支:Agent 煉金術士 `5oRyRPP49EE`(NVIDIA Kyber Galaxy 太空 GPU,官方字幕)✅ 新篇 ai-industry/nvidia-kyber-galaxy-space-gpu-rack-radiation-cooling-fcc-starmind-agent-alchemist(讀 NVIDIA 新聞稿、SpacePolicyOnline;FCC 里程碑 2033/2035 10%/2038/2040 ✅,「三分之一」新聞稿只寫尺寸、4,000 磅/5,200 條線/九百倍 H100/Amazon 與 Viasat 駁回未能核實);Why QQ `nWowfXJ_Djw`(4090 跑 DeepSeek 748B,官方字幕)✅ 新篇 llm-internals/inference/axel-labs-deepseek-v4-1-flash-748b-single-rtx-4090-host-ram-why-qq(讀 Axel Labs 原文與 DeepSeek 模型卡;補原文 128K 輸入首字 196.9 秒;HBM 1/4、SSD 1/8 未能核實)。**順延(2026-12-08 盤點)**:Caleb `qkvfKK3NP8A`(Qwen4-35B explained,自動字幕滾動式重複且 429,可併入 Qwen4 N-Gram 筆記)`NOids3JEzGc` `SWj4o8QadPM` `HebScUFYFQA` `cmBD5u7F5zQ`;Redknot `IBC2sW6FP9I`;Juya `HuKl6fR2JYM` 與 12/7 清單;Agent 煉金術士 `4zfis_hK6VA` `CYu_FxAv1eo` `aPprnmM1f7g` `yZV2WU3-jwA` `V8g7KyqIzE4`;白白 `y8iRPqEoZ9o` `V-coqrw5gcY` `lX6_4jfB0ec` `MKmT4oMKzxk`(連同 `PKMn3quHhZM` `5hneifDv_z0`,皆需 Whisper);轩辕 `ATwBqOV5CyY`;YAHA `PeLkvtzsC9I` 與 12/7 清單;Nick `fWykUEfzZso` `PowFk00xIig` `8TdPg5AFx4M` `TPSXYWOLAjY` 與 12/7 清單;Why QQ `83aNKCoaBOQ` `BXao4E2dhgY` `iYtjUFH8xB0`;小Lin `BHQEtI_JZhg`;Mia `BMxw6Nkkcx0` `rQsd73p_--c` 與 12/7 清單。
- ⭐ **2026-12-07 巡檢(排程 A;排程自 11/30 後因 session 中斷而漏跑一週,12/7 重建並補檢)**:本次處理 7 支 → Gary Chen `YoQtlLDjk0I`(Hermes 自架教學)+ `mx2AmV8GmGQ`(11 個 AI 生活案例)、美投君 `ikI8Yx7BYj0`(巴菲特悼念篇,Whisper 1 支)、Why QQ `VCFqlgm5kZQ`(格密碼;併橘鴉 `-Ikh1jXZz-s`)+ `amRPTgPhkaM`(代碼驅動繪圖)、Agent 煉金術士 `PvwqwnDAA0U`(併入 Addy Osmani 筆記 §12)。**待處理存量(2026-12-07 盤點,B 組一律順延)**:Agent 煉金術士 `4zfis_hK6VA` `CYu_FxAv1eo` `aPprnmM1f7g` `yZV2WU3-jwA` `V8g7KyqIzE4`;Caleb `NOids3JEzGc` `qkvfKK3NP8A`;橘鴉 `B1moil8tZFs` `D0JL8tR1xhA` `Jg0X7QUwRK8` `W6N8vH14riE` `upKBNp7ZdE0`(同週早報待併成週報);Mia `6IJZOlhzJ_E` `9bMHgDAl4qs` `WO3pSZxADz4` `iYcQ7xxuyaU` `m0NCe59gYK0`(`pXqHqPdmfs0` 會員限定,永久跳過);Nick `2ObiEHiaR8g` `oWm5MD7NSzs`(巴菲特 10 句話,與美投君悼念篇題材相近);Why QQ `83aNKCoaBOQ` `BXao4E2dhgY` `ZcCQeUlDCZw` `iYtjUFH8xB0`;YAHA `5TZtmpzfixU` `8WQZ3oRUPdk` `bOBgYpQ5BHI` `mF18A47sLkg` `nIR0tgu7SJY`;小Lin说 `p5bC9gIP3hQ`;白白说 `PKMn3quHhZM`(無字幕);轩辕 `ApTT9Eg2nlY` `Md1jYMKzGRw`(無字幕)。IT咖啡马、Gary Chen、美投君(`ikI8Yx7BYj0` 之外)無新片。
- ⭐ **2026-11-30 巡檢(排程 A)**:美投君 `tGHBqLDUxYU`(美股像 2018,無字幕,Whisper 1 支)✅ 新篇 investing/strategy/us-stocks-2018-analog-december-fed-warsh-meitoujun-20261129(yfinance 重算 2018 日收盤:12/4 是 −3.24% 非 3.42%、12/19→12/24 是 −6.2% 非近 10%、高低點 −19.78%;WSJ 專欄為 Druckenmiller 與沃什共同署名;Q2 +47.4%、垃圾債零發行未能核實;含期權課黑五業配);Agent 煉金術士 `7zlarARWtJU`(Leopold 167 頁信,官方字幕)✅ 新篇 investing/equity-research/leopold-situational-awareness-167-page-letter-agent-alchemist(信原文未讀;重算 −65% 需漲 186%、9 GW×240 億 ✅;7 月底處置範圍與 TNW/CNBC 報導不同,86%/42% 毛利、13F 未能核實);Why QQ `wVO1NBnBFqM`(GPT-6.2 降智?官方字幕)✅ **增補**既有 gpt-6-2-astra-sol 筆記(讀 Mayer 部落格全文 p 值、官方定價頁 ✅;「官方承認用量統計 bug」未能核實)。Gary Chen `4LUtbEsNA3Y` 會員限定續跳過;IT咖啡马 無新片。**新存量(順延):** Nick 美股咖啡館 `fWykUEfzZso`(大戶連續買入,32 分,官方 zh-TW)、`PowFk00xIig`、`8TdPg5AFx4M`、`TPSXYWOLAjY`、`9tG-8r3jBGY`、`SNuUJYtD2L4`(皆為近期片);Mia `DZlRVVCwYaQ`(11/29 日報)、`bnPtZ5esrGo`(3 個 AI 員工,皆需 Whisper 與一手延伸);Juya `UfQixSbdmPc`(11/29)、`EUVF-r8IjfY`(11/28)併 11/24–11/29 週報;Caleb `SWj4o8QadPM`、`HebScUFYFQA`、`cmBD5u7F5zQ`、`8ZLhSNvG2aY`、`IfiTVZS-dhk`;Why QQ `IpleYl_j0Ds`、`HNF1Ch35uno`;YAHA `a2AqVK4X9dc`、`kL8b53s3LlQ`、`z_FOC_GvBVg` 與先前存量;白白 `5hneifDv_z0` 等六支(皆需 Whisper);小Lin `BHQEtI_JZhg`;Redknot `IBC2sW6FP9I`;轩辕 `ATwBqOV5CyY`(需 Whisper)。Whisper 本輪 1 支。
- ⭐ **2026-11-29 巡檢(排程 A)**:IT咖啡马 `JZcIzxi3zwk`(第 140 期,已公開,無字幕,Whisper 1 支)✅ 新篇 github-weekly/issue-140(淺 clone 五個 repo 與 Sand AI 部落格:MAGI-2 repo 是 114B/6B 預覽版、Apache-2.0、228 GB、8 張 Hopper ✅;480B、定價、AA 榜單未能核實;BugHunter 85 技能/681 模式 ✅、階段數與 README 的 5 階段不同;ffmpeg-skill 工具數 README 內 41/42 不一;Ghost Downloader GPL-3.0 且有代理贊助廣告;Whisper 把期數聽成 147);Agent 煉金術士 `f4gCe5wY-d0`(T3 Code 多機工作流,官方字幕)✅ 新篇 ai-agents/applications/t3-code-multi-machine-load-balancing-delegation-mobile-agent-alchemist(clone 官方 repo 讀 FAQ、遠端存取、遙測、權限模式;<5% 在筆電、500GB、官網六月刪句、登入檔轉碼、Auto 放行 git push 未能核實);Why QQ `5bs405BZ7J4`(RepoClean 23%,官方字幕)✅ 新篇 software-engineering/repoclean-coding-agents-obsolete-code-cleanup-23-percent-why-qq(讀 arXiv 2611.30350 摘要與全文前 10 萬字元,數字逐項吻合)。Gary Chen、美投君無新片。Whisper 本輪 1 支(A 組)。**新存量(順延):** 橘鸦Juya `EUVF-r8IjfY`(11/28 早報,無自動字幕疑似,併 `CKorgw0NFQ4`、`G_C5UVMu3JY`、`FyrpstpidQI`、`3jf8OWsujPg` 待週報);白白说大模型 `5hneifDv_z0`(什麼是 AI Agent 一個視頻講明白,需 Whisper,先 grep 既有 agent 基礎筆記);YAHA `a2AqVK4X9dc`(Antigravity CLI Hook 與 Claude 外掛,與 `DcD77bx12wM`、`bGK_iIFtqEE`、`gdggHLA8QQ8` 同系列待併);Mia 新增 `Uz76tq313MA`(日報)、`gwOv-R19_VA`(GTA6 截圖騙 AI)、`RQoydEPCxsk`(9 個 AI 狼人殺帶記憶),連同 11-28 存量 `V04kMDKJEXE`、`E1jh8_mkp7Y`、`Y7UTJtKnnwc` 全需 Whisper+一手延伸;其餘存量同 11-28 條。commit 不加署名。
- 📌 **2026-11-28 順延(Whisper 0 支,B 組做 2 篇)**:IT咖啡马 `JZcIzxi3zwk`(Github 一周热点 140 期,**YouTube 顯示「2 小時後首播」尚未公開**,下次巡檢再抓,無字幕需 Whisper);YAHA `DcD77bx12wM`($0.5 做 AI 影片廣告)、`bGK_iIFtqEE`(MAGI-2 單張照片變電影感產品廣告,兩支皆新片、與 `gdggHLA8QQ8` 同系列,宜併成一篇;字幕待查);Juya `CKorgw0NFQ4`(11/27 早報,自動字幕為滾動式重複,宜與 `G_C5UVMu3JY`、`FyrpstpidQI`、`3jf8OWsujPg` 併成週報並核實 DeepSeek 網頁版顯示對話成本、GPT-6.2 額度修復);Mia 新片三支 `V04kMDKJEXE`(日報)、`E1jh8_mkp7Y`(四個 AI 困在我的世界空島)、`Y7UTJtKnnwc`(OpenAI 董事的最壞劇本),皆需 Whisper 加一手來源延伸。其餘存量同 11-27 條。
- ⭐ **2026-11-28 巡檢(排程 A)**:Why QQ `a36Qg9nw8tE`(OpenAI 稱矩陣乘法指數 9/4,官方簡中字幕,新篇 `openai-matrix-multiplication-exponent-nine-fourths-lower-bound-why-qq.md`)、Agent 煉金術士 `ztKRgSAwQfs`(Fable low 與 Sonnet max 的模型×effort 地圖,官方 zh 字幕,新篇 `claude-model-vs-effort-diagonal-fable-low-sonnet-max-agent-alchemist.md`)。另:使用者貼連結 ADAM LIL `JEQmOjb80A8` 已完成。IT咖啡马以外 A 組皆無新片。
- 📌 **2026-11-27 順延(新片,B 組已達 3 篇上限,Whisper 0 支)**:YAHA `gdggHLA8QQ8`(商家花 300 美元廣告、AI 不到 20 美元,無字幕需 Whisper);Juya `G_C5UVMu3JY`(11/26 早報,需 Whisper 併週報);Mia `l6zccrEtsLs`(黎曼猜想 1700 萬行砍到 7.6 萬行日報)、`Gi6PmisZmW8`(GPT/Claude/Gemini 拉進群聊)、`HbqfWA_K5bo`(Anthropic 上市,Dario 猜對了嗎),三支皆需 Whisper 與一手來源延伸;Group A 美投君、IT咖啡马無新片
- ⭐ **2026-11-27 巡檢(排程 A)**:Agent 煉金術士 `MrPEhOvqX-k`(TPU 對 GPU 與 Anthropic 四種晶片,官方字幕,無 Whisper)✅ 新篇 ai-industry/tpu-vs-gpu-systolic-array-cuda-anthropic-four-chips-agent-alchemist;讀 TPU 論文全文與 S-1 原文核實,Google 百萬顆 TPU/NVIDIA 100 億投資在 S-1 搜不到;Why QQ `SSfMy4Is9I8`(GLM-5.4 Loop Transformer,官方字幕,無 Whisper)✅ **增補**既有 llm-internals/architecture/looped-transformers-universal-transformer-latent-reasoning-caleb §五,讀智譜官方中文發文核實(Z.ai 英文頁抓不到);Gary Chen `tE-ahWIDFIs`(Claude Artifact Install as app,自動字幕,無 Whisper)✅ 新篇 ai-productivity/claude-artifact-install-as-app-personal-software-gary-chen;讀 Anthropic 公告與說明中心全文核實
- ⭐ **2026-11-26 巡檢(排程 A,Whisper 0 支)**:Agent 煉金術士 `KZTifxyuX-8`(官方字幕,無 Whisper)✅ 新篇 ai-industry/commanding-heights-ai-moat-distribution-payment-rails-agent-alchemist(讀 Epoch、Stripe 新聞稿;文章僅讀前 10 萬字,多項公司數字未能核實)。A 組(IT咖啡马、Gary Chen、美投君)無新片。清單外新片:Juya `FyrpstpidQI`(11/25 早報,併同週早報)、Why QQ `IpleYl_j0Ds`(七次 CEO 回歸,無字幕,需 Whisper)、YAHA `kL8b53s3LlQ`(Claude Code 無臉短影音)、Mia `Ce77vz_99SU`(日報,矩陣乘法 2.25)、`h_lsRzVH1E8`(Minecraft 250 AI)、`uEYN5uA5D2M`(AI 寫客訴信)、Caleb `Ane0wdhb4wo` ✅ 新篇 llm-internals/architecture/looped-transformers-universal-transformer-latent-reasoning-caleb(讀 Saunshi 等 ICLR 2025 論文與 Universal Transformers 摘要;英文自動字幕有翻譯雜訊)。
- ⭐ **2026-11-26 使用者貼連結(非排程)**:Mia `cgVYAFPk8hU`(乘法、Karatsuba 與 OpenAI 低於 n log n)✅ 新篇 ai-industry/openai-integer-multiplication-below-n-log-n-karatsuba-fft-mia(Whisper 1 支;讀 Harvey 筆記全文、GitHub 預印本頁、CrocSwap 倉庫與 Quanta);自 Mia 存量移出 `cgVYAFPk8hU`,剩 `nn44Z1VS2HA`、`uLFz7KOvPqI`。同日另有 Andy Lin `C9XzsJF-FNY`(Skills 六層級,commit 369e18a,非巡檢頻道)。
- ⭐ **2026-11-25 巡檢(排程 A)**:Gary Chen `UrFrDJ-G6h8`(Meta Muse 新手教學,官方字幕,無 Whisper)✅ 新篇 ai-agents/applications/meta-muse-beginner-guide-instagram-threads-gary-chen(次級來源核對月費需修正;Meta 官方定價頁未能讀到);Agent 煉金術士 `uX5HOd7Xiw4`(官方字幕,無 Whisper)✅ 新篇 ai-industry/palo-alto-applied-compute-own-your-ai-open-weight-rl-agent-alchemist(讀 SEC 8-K 新聞稿、CNBC、Applied Compute 官網與兩個案例頁核實)。清單外新片順延:Why QQ `HNF1Ch35uno`(Vercel 重寫組件庫)、白白说大模型 `V-coqrw5gcY`(RAG 三大範式)、Redknot `IBC2sW6FP9I`(OLED 製程)、Nick `PowFk00xIig`(黃仁勳回歸買哪家)、橘鸦Juya `3jf8OWsujPg`(11/24 早報,GLM-5.4)、Mia `nn44Z1VS2HA`、`cgVYAFPk8hU`、`uLFz7KOvPqI`、Agent 煉金術士 `-nnQ7uzPC_0`、`3O6Ncr3UpWQ`、`V1MQCYjfdJI` 舊存量;IT咖啡马、美投君無新片。
- ⭐ **2026-11-24 巡檢(排程 A+B)**:Agent 煉金術士 `q6SFeJqgkaQ` + Why QQ `o2U-s57RZso`(Whisper 1 支;同題黎曼猜想併成一篇)✅ 新篇 ai-industry/riemann-hypothesis-alpoge-claude-lean-proof-agent-alchemist-why-qq(讀 Alpöge 短文 PDF、Lean 聲明、MIT 檢查頁核實)。A 組(IT咖啡马、Gary Chen、美投君)無新片。清單外新片順延:橘鸦Juya `5O6Uc9eZrPE`(11/23 早報;⚠️ 近期 Juya 影片已**無自動字幕**,`3lQWDMhXPlg`、`qBG86MsdfE8`、`bst5RVlKNFY`、`hKm2nCvSsiQ` 皆 NO_SUBS,要併成週報須 Whisper 5 支,說明欄有章節與一手連結可先取);YAHA學堂 `z_FOC_GvBVg`(OpenDesign + Claude Code 教學);Mia 码上 AI `tiUwYZbG-Rg`(Claude Fable 5.2 對 GPT-6.2 Astra 性格)、`KGScuSUZ4cg`(Claude Opus 5.5 開機械臂收桌子)、`dQqFSjZeLHs`(ChatGPT 念不出重庆时时彩彩),連同舊存量全需 Whisper+一手延伸。
- ⭐ **2026-11-23 巡檢(排程 A)**:美投君 `v_2Q_rdJPf0`(AI 泡沫破裂?,Whisper 1 支)✅ 新篇 investing/strategy/us-stocks-freefall-fed-put-ai-demand-meitoujun-20261122;Agent 煉金術士 `jyCPA0zR68Q`(Anthropic 帳單 vs 成長)✅ 新篇 ai-industry/anthropic-ipo-compute-bill-vs-growth-424b4-agent-alchemist(下載 SEC 424B4 原文逐項核實);其餘存量 `-nnQ7uzPC_0`、`3O6Ncr3UpWQ`(投資類⚠️)、`V1MQCYjfdJI`。清單外新片順延:Juya `hKm2nCvSsiQ`(11/22 早報,併入下一週週報,連同 `3lQWDMhXPlg`、`qBG86MsdfE8`、`bst5RVlKNFY`);YAHA學堂 `ZoexGoFe-HI`(4K 真人感 AI 影片完整流程);Caleb `SWj4o8QadPM`(why is P vs NP so hard);Mia 码上 AI `1BglECvDTuM`(日報)、`KX5eCh4bFYY`(AI 詐騙電話七招)、`__3_CxYpRxw`(Claude 接管 Godot 做 3D 遊戲)、`b4ZUw62UvMk`(Claude Whiteboard),全需 Whisper+一手延伸。
- ⭐ **2026-11-22 新增 Agent 煉金術士(使用者提供 `OPAdcgNb4ts`)**:✅ 已整理 `OPAdcgNb4ts`(Lauren Tan〈All Code Is Slop〉)→ 新篇 ai-agents/applications/all-code-is-slop-lauren-tan-deterministic-checks-agent-alchemist(原演講與 X 貼文讀不到,數字以三份二手文章交叉,標明未能核實處);順延存量(只巡 11-18 之後):`-nnQ7uzPC_0`(AWS 154 場高管訪談:AI 省下的時間去哪了)、`3O6Ncr3UpWQ`(索羅斯前操盤手:AI 不賣 token 改賣任務,投資類⚠️)、`jyCPA0zR68Q`(Anthropic 長 86 倍跑得贏帳單嗎)、`V1MQCYjfdJI`(AI 晶片支出少 2,960 億為何多半是輝達);11-18 以前的 `xpvIVU7eCOs`、`jA48wHhIjxM`、`yX_kdGYLpR4` 不補。
- ⭐ **2026-11-22 巡檢(排程 A)**:IT咖啡馆 `LvyC-FTblTM`(Github一周热点 139 期,Whisper 1 支)✅ 新篇 github-weekly/issue-139(淺 clone 讀 Sure、AG-UI、EGM、Auto Ontology;Auto Ontology 五動作為 Discover/Ground/Validate/Expose/Learn,影片「對齊」需修正;AG-UI 發起日期、Sure 同步範圍、Gartner 與 Token 白皮書未能核實)。Gary、美投君無新片。**新存量(順延):** Why QQ `fP9G3nnn97U`(精靈堆疊 Sprite Stacking 2D 轉 3D,無字幕需 Whisper);橘鸦Juya `3lQWDMhXPlg`(11/22 早報)併 `qBG86MsdfE8`、`bst5RVlKNFY`、`yFGyelcqMr4` 待週報(字幕 429 疑無);Mia 新增 `6t41fhC5Vdc`、`vbImKUrxrGo`、`HqPE0WJe_8A`、`TCRcXt6dd80`(皆需 Whisper+延伸);其餘存量同 11-21。
- ⭐ **2026-11-21 巡檢(排程 A)**:Why QQ `enLak0cYRKk`〈Gemini 4 Neon〉(無字幕,Whisper 1 支)✅ 新篇 ai-industry/gemini-4-neon-harness-swe-sweep-12-8-vs-39-why-qq(讀模型卡、Google 發布文、Antigravity 部落格、AA 文章:12.8/39.0、65.2 對 65.8、Orchestrator 已核實;Opus 同表 3.6→10.1 影片未提;Opus 59 分、58.6、Plotly 數字、CLI 1.5.9 未能核實)。A 組三來源無新片。**新存量(順延):** Why QQ `VKD4v_a03Vk`(中國大模型被卡住了嗎,無字幕需 Whisper);YAHA `0fJNblNJgcs`(TokenEconomizer 實測,字幕 429、疑無字幕),其餘同 11-20;Nick `8TdPg5AFx4M`(熊市買四檔股票,先 grep);Juya `qBG86MsdfE8`(11/20 早報)併 `bst5RVlKNFY`、`yFGyelcqMr4` 待週報;Mia 新增 `VWG5YLUYNBA`、`EJijJBr2RQQ`、`r6AfQa0-iFE`、`k0lgRk8lL3M`(皆需 Whisper+延伸);其餘存量同 11-20。
- ⭐ **2026-11-20 巡檢(排程 A)**:Why QQ `qdGMtU6Qpz8`〈GPT-6.2 翻車〉(自動字幕)✅ 新篇 ai-industry/gpt-6-2-astra-sol-reliability-regression-theo-system-card-why-qq(OpenAI 發布頁 403、System Card 404、Theo X 原文未抓,改以 Implicator 等二手交叉:價格 8/40 與 2/10、AA-3D 1,318、Coding Agent Index 持平與 Sol −3、Blocker Deception 11.09→22.28%、Broken Search Tool 7.58→23% 二手一致;Astra 62 分、VentureBeat 出處、HN 成本、Codex 回放數字未能核實)。A 組三來源無新片(Gary `4LUtbEsNA3Y` 會員限定)。Whisper 本輪 0 支。**新存量(順延):** Why QQ `S5Id5q2dz8k`(Windows 11 與 AI 編程工具,11/19)、`dKvC0nGW8dw`、`ZVUxINYDzT8`(GPT-6.2 vs Fable 5.2 動畫遊戲 8 美元對 81 美元,無字幕需 Whisper,可併入本篇 GPT-6.2 筆記);YAHA `gPh5T2eUFgU`(Astra 6.2 做遊戲)、`AqUpkztK9yg`(Higgsfield MCP AI 短劇)加 `1tsoTS8qqoM`、`2D6UZSlIXr0`、`-Rp2jh1gJsw`、`y-Kv0ZZeBGk`;小Lin说 `BHQEtI_JZhg`(GTA 千億豪賭);轩辕 `ATwBqOV5CyY`(Fable 5.2 用程式碼做影片,需 Whisper);橘鸦Juya `bst5RVlKNFY`(11/19 Gemini 4 Neon)與 `yFGyelcqMr4`(11/18),待併下一週週報;Mia 新增 `bmI2RHwALSY`、`KhqzZGrNERg`、`Ggkj6DYaZm0`、`4ReVUagRhxI`、`xQgvewK5U0E` 等(皆需 Whisper+延伸);Caleb、白白、Nick 存量同 11-19 項。頻道 ID 改用 `grep -m1 "^| 頻道名" SCHEDULES.md | grep -o UC...` 取,本輪零錯誤。commit 不加署名。
- ⭐ **2026-11-19 巡檢(排程 A)**:Gary Chen `aCvEYczBVSY`〈用 AI 寫程式你得懂的 CI/CD〉(自動字幕)✅ 新篇 ai-productivity/ci-cd-for-ai-coding-gary(讀 GitHub Docs 與 Render 官方文件:Actions 每次全新 VM ✅;⚠️ 補正 Render 預設 On Commit,CI 紅燈仍會上線,需選 After CI Checks Pass;pull_request 預設 types、fork PR 不傳 secrets;LLM-as-a-judge 論文 80% 一致率與三種偏誤;Vercel/Netlify 預設未能核實);Gary `4LUtbEsNA3Y` 會員限定永久跳過。YAHA學堂 `vLTHW_MHWFM`(Modern Web Guidance 13 次實測)✅ 併入 applied-ai/design/modern-web-guidance-chrome-agent-skill-why-qq 新增增補節(clone 官方 repo:Node 22+ ✅、遙測會收搜尋字串、DISABLE_TELEMETRY=1、上下文 repo 寫約 205 token 對影片 700 需補充、Baseline widely=30 個月 ✅;20% 規則涵蓋、Anthropic 市集 0.0.194、2.3 倍成本未能核實)。IT咖啡馆、美投君、Why QQ、小Lin说、Redknot、轩辕無新片。Whisper 本輪 0 支。**新存量(順延):** 橘鸦Juya `yFGyelcqMr4`(11/18 早報,GPT-6.2 Astra 與 Sol,待併下一週週報);Nick `dZ4skQnxewo`(11/06,先 grep);Caleb `HebScUFYFQA`/`cmBD5u7F5zQ`/`8ZLhSNvG2aY`/`IfiTVZS-dhk`;Mia 新增 `xQgvewK5U0E`、`0wuC9d-zrBE`、`A0Sba0mKK-c`、`gsMnvwpJv20`(標題未查,皆需 Whisper+延伸)加既有 `pjwot_IKg44` 等;YAHA `1tsoTS8qqoM`、`2D6UZSlIXr0`、`-Rp2jh1gJsw`、`y-Kv0ZZeBGk`;白白 `lX6_4jfB0ec`、`MKmT4oMKzxk`、`gPmPOP6kNvM`、`BqaEPMolUS8`、`PQ2v8BKQfsQ`;Nick `TPSXYWOLAjY`、`9tG-8r3jBGY`、`SNuUJYtD2L4`。⚠️ 頻道 ID 手打又錯(Redknot、轩辕、Juya、Mia),下次直接 `grep -m1 "^| 頻道名" SCHEDULES.md | grep -o UC...` 取。commit 不加署名。
- ⭐ **2026-11-18 巡檢(排程 A)**:Why QQ `xJ6mPg_hfaE`(黃仁勳離任後的英偉達,官方 zh-Hans)✅ 新篇 investing/equity-research/nvidia-ceo-exit-ecosystem-commitments-three-scenarios-why-qq(讀 SEC 的 Q2 與 Q3 新聞稿、CFO 評論、Q2 10-Q:營收 962 億、990 億股權投資、1,050 億 SB Energy 擔保上限〔租約生效才計、首期 FY2029〕與 3,660 億承諾表分項吻合;補影片後 11/17 Q3 營收 1,158 億、Q4 指引 1,300 億但毛利降至 71–72%、承諾總額 3,660→5,180 億;360 億與 290 億雲服務口徑差、200 億第三方租賃、FY26 營收、GTC 1 萬億可見度、Hunterbrook 原文未能核實);橘鸦Juya 6 支(11/12–11/17,只讀說明欄)✅ 併成週報 ai-industry/ai-morning-news-weekly-2026-11-12-to-11-17-juya(七條官方原文核實:Gemini Decision 1 的三題型與 Jev 同型、Hydrogen 定價、DeepSeek 語音與 OCR 價、llama.cpp v1.0.0、Kitesurf、Cursor/Fireworks 事件鏈、Anthropic 安全評測;Qwen4-Max 58%、ChatGPT Wallet 403、黃仁勳重返傳聞未能核實)。IT咖啡馆(138 期已整理)、Gary、美投君無新片。Whisper 本輪 0 支。**新存量(順延):** Caleb 新增 `HebScUFYFQA`(NVIDIA Scandal,與今日兩篇 NVIDIA 筆記撞題先 grep)、`77hHgDkbtLI` 已整理過;Mia 新增 `pjwot_IKg44`(11/17 日報,GPT-6.2 Astra 與 Qwen4-Max)、`3eGe5vm0VeA`(MIT 13 個 Claude 荒島 30 小時)、`mgW-63Xep-g`(9 個 AI 太空狼人殺)、`DzihE6QOJn8`(Anthropic 上市四道題),另 `YUFDFrzeOWQ`、`VoAJcg3lP5M`、`tteVsN8eFxY` 等舊存量,全部需 Whisper 且須延伸一手來源;YAHA、白白、Nick 存量同 11-17 項(Nick `TPSXYWOLAjY`、`9tG-8r3jBGY`、`SNuUJYtD2L4` 與今日 NVIDIA 兩篇撞題先 grep);橘鸦Juya `eyxGH3TCUuY` 等六支已併入週報、存量清空(11/11 一期與 11/12 前舊存量仍未處理)。⚠️ 抓頻道 ID 容易打錯(本輪 Nick、Juya、Mia 皆一次打錯),一律用 `grep -o` 從本檔取。commit 不加署名。
- ⭐ **2026-11-18 使用者貼連結**:Mia `ktWEwBHjfVo`(AI 補幀動畫 60 幀,Whisper 271 段)✅ 新篇 `ai-frame-interpolation-anime-60fps-rife-timing-mia.md`;Mia 存量 `ktWEwBHjfVo` 移除。
- ⭐ **2026-11-17 巡檢(排程 A)**:Why QQ `l5EBH6Y9AsE`(AI 開始研發下一代 AI,官方字幕)✅ 增補為 `rsi-recursive-self-improvement-anthropic.md` §十三。順延:YAHA學堂 `1tsoTS8qqoM`(Claude Code 不可靠/Google EGM,字幕 429/無,需 Whisper)、Mia `YUFDFrzeOWQ` `VoAJcg3lP5M` `tteVsN8eFxY`(Whisper)、Juya `eyxGH3TCUuY`、白白说大模型 `lX6_4jfB0ec`;其餘存量同 11-16 條目。Gary Chen `4LUtbEsNA3Y`、Nick `SNuUJYtD2L4` 等仍在舊存量。
- ⭐ **2026-11-16 巡檢(排程 A)**:美投君 `wcx2A_31VcU`(沒有黃仁勳的英偉達還能投資嗎,無字幕,Whisper large-v3-turbo 694 段)✅ 新篇 investing/equity-research/nvidia-without-jensen-huang-investment-view-meitoujun(對 SEC 8-K 與 PBS 核實 11-12 即時辭職、Kress 臨時 CEO、Harvey Jones 首任董事長;大股東要求回任、馬斯克握手交易推文、Kress 反對 2500 億兜底三項查不到,標未能核實;含富途牛牛業配與美投 Pro 推廣);Why QQ `sI_hz1p423M`(AI 寫代碼越快系統越脆,官方 zh-Hans)✅ 新篇 software-engineering/ai-coding-fragile-codebase-merz-needle-in-repo-dora-why-qq(核實 Needle in the Repo 64/483=13.3%、Debt Behind the AI Boom 6,299 倉庫 302.6k 提交,影片的 24.2% 摘要為 22.7%、「六百多評論」查到約 73 則,標未能核實;Echoes of AI 30.7% 與 DORA 2025)。IT咖啡馆(138 期已整理)、Gary(`nnTqbMhKr3E` Grok Bot 已被既有筆記涵蓋)無新片。Whisper 本輪 1 支。**新存量(順延):** Nick `TPSXYWOLAjY`(Nvidia 投資者這部給你,與今日美投君筆記撞題先 grep)、`9tG-8r3jBGY`;YAHA `2D6UZSlIXr0`(Higgsfield Cinema Studio 4.0)、`y-Kv0ZZeBGk`、`-Rp2jh1gJsw`;橘鸦Juya `-v0xqIfR8Kw`(11/15)、`5Q89lUEYDWI`(11/14)、`-xCz5oneKZ0`、`n9o9Tv2s0HQ`,可併成 11/11–11/15 週報;Mia 新增 `OgU28kIBUts`、`p0VUihBer9c`(Claude/GPT/DeepSeek 打寶可夢)、`ktWEwBHjfVo`(動畫補幀)、`TsZHgo3uvoo`(付費聊天被訓練?)、`LcxW1onr0Oe8`(日報,id 以頻道頁為準)與舊存量,全部需 Whisper;Caleb、白白、Nick 其餘存量同 11-15 項。commit 不加署名。
- ⭐ **2026-11-15 巡檢(排程 A)**:IT咖啡馆 `aZOuB8kQ_Yw`(第 138 期,無字幕,Whisper large-v3-turbo 182 段)✅ 新篇 github-weekly/issue-138(clone 四個 repo 讀 README:OpenMausBot 的 enterprise/ 授權例外、Composio 500+、Scrapling 反偵測與 Evomi 贊助、Astryx CLI、ziwei-doushu 開源邊界;統計報告為媒體轉述未讀原文;T3 Code 與辰星週報互連);Gary `qtHozNsemsI`(LLM 底層邏輯 = Karpathy 入門演講導讀,官方 zh-TW)✅ 新篇 llm-internals/architecture/karpathy-intro-to-llm-pretrain-sft-rlhf-gary-chen(核實 Hallucinate 與 Reversal Curse 與 R1 論文,佛州律師 46 處「不全是捏造」;Karpathy 原片字幕 429 取不到,10TB/6000 GPU 與 AlphaGo 40 天未能核實);Why QQ `ta5sXjdQ0sA`(Modern Web Guidance 1.0,官方 zh-Hans)✅ 新篇 applied-ai/design/modern-web-guidance-chrome-agent-skill-why-qq(clone 兩個 repo;250 特性、BM25+RRF、評測三個明細與 5,269 項檢查吻合;56→88 彙總值與 4.5 萬倉庫校準未能核實)。美投君無新片。Whisper 本輪 1 支(IT咖啡馆)。**新存量(順延):** YAHA `-Rp2jh1gJsw`(Fable 5.2 vs Opus 5.5 Claude Code 四項實測,只有自動字幕 zh-Hant/zh-Hans,字幕下載連續 429;⚠️ 與既有 Fable 5.2 筆記撞題,應先 grep 增補);橘鸦Juya `5Q89lUEYDWI`(AI 早報 11-14,官方 zh-Hans-ISqeQ4JkeRQ)與 `-xCz5oneKZ0`、`n9o9Tv2s0HQ`;Mia 新增 `ShMEva8FATI`(Fable 5.2 五檔炸彈人)、`-IKFF9UlwCE`(Opus 5.5 找亞馬遜失落之城 Z)、`7DV2E8KjF3s`(谷歌首席科學家 1% 法則),另 `cgsMc2uNO_0`、`ri1LBgNGaEA`、`k4_xl7u8fII`、`nxfc7IxdDpQ` 仍在,Mia 全部需 Whisper;Gary `4LUtbEsNA3Y` 會員限定永久跳過;Caleb、白白、Nick、YAHA 其餘存量同 11-14 項。⚠️ 以 `-` 開頭的 video id 給 transcript_tools 要寫成 `fetch --out DIR -- <id>`(`--out` 放前面)。commit 不加署名。
- ⭐ **2026-11-14 巡檢(排程 A)**:IT咖啡馆(137 期)、美投君、小Lin说、Redknot、轩辕 無新片。Gary Chen 新片 `4LUtbEsNA3Y` 為**會員限定**(yt-dlp 回 Join this channel),永久跳過。Why QQ `3CQsXeGSWTI`(Fable 5.2 提示指南,官方簡體字幕)✅ 新篇 claude-code/prompting-claude-fable-5-2-official-guide-checklist-why-qq(讀官方〈Prompting Claude Fable 5.2〉與〈What's new〉全文;數字全吻合;標出影片把 tests.json/progress.txt、「Claude Code 預設 Medium」、Fable/Sonnet 分工說成官方建議但文件查無;補漏講的擁有者提示壓不住範圍限制、drop_block、進度更新預設為空)。Whisper 本輪 0 支。**新存量(順延):** Caleb 新增 `cmBD5u7F5zQ`(JEPA is hard,14 分,說明欄含 Verda 業配碼;⚠️ 自動字幕只有機器翻成中文的滾動重複稿,不是真語音,要用 yt-dlp `--sub-langs "en-orig,en"` 取英文原稿或 Whisper;與既有 `jepa-lecun-world-models` 撞題,應增補並讀 I-JEPA/V-JEPA/V-JEPA 2/H-JEPA 論文);Caleb `8ZLhSNvG2aY`、`IfiTVZS-dhk` 仍在;橘鸦Juya 新增 `-xCz5oneKZ0`,另 `n9o9Tv2s0HQ` 等;Mia 新增 `cgsMc2uNO_0`、`ri1LBgNGaEA`、`k4_xl7u8fII`、`nxfc7IxdDpQ`,另有 11-13 與更早存量;YAHA、白白、Nick 存量同 11-13 項。⚠️ 巡檢 channel ID 容易打錯,一律從本節表格複製。commit 不加署名。
- ⭐ **2026-11-13 巡檢(排程 A)**:IT咖啡馆(137 期)、Gary Chen、美投君、小Lin说、Redknot、轩辕 無新片。Why QQ `IE6TXR86WjQ`(Fable 5.2 三行提示詞做遊戲,官方簡體字幕)✅ 新篇 ai-industry/claude-fable-5-2-one-prompt-games-saltline-gears-snes-why-qq(對官方 Pricing 文件核實 8/0.2/40 美元,重算 3,668 美元與 165:1 吻合;GDC 36%/52% 對官方文章核實;Saltline、Gears 風格、Ember Wake、Lex 專案與開發者自述成本查不到一手,標未能核實)。Whisper 本輪 0 支。**新存量(順延):** Why QQ 無;橘鸦Juya 新增 `n9o9Tv2s0HQ`(Gemini Decisions 1,有自動字幕,下週週報併入);YAHA 新增 `y-Kv0ZZeBGk`(AI 影片入門);白白 新增 `MKmT4oMKzxk`;Nick 新增 `9tG-8r3jBGY`;Mia 新增 `_YWh4YUJnRc`、`bgHu2rZ9LpI`、`SCpT5rSfmBc`、`k-oqFlO75IY`(皆需 Whisper,動筆前先看標題查撞題);其餘存量同 11-12 項(Mia、Caleb、YAHA、白白、Nick、Juya 舊片)。Gary 會員限定 `ftEBJkNNsRk`、Nick `Uo9m4fkdkFs` 永久跳過。commit 不加署名。
- ⭐ **2026-11-12 巡檢(排程 A)**:IT咖啡馆(137 期)與美投君無新片。Gary Chen `ZJkfmrbmuFg`(Claude 做夢與記憶四層,自動字幕 zh-Hant)✅ 新篇 claude-code/claude-memory-dreaming-four-layers-gary(讀 Anthropic〈The components of agent memory〉全文與 Claude Code memory 文件;修正「四層」非官方命名、做夢用途不只三件、MEMORY.md 另有 25KB 上限;auto dream 24 小時/5 對話只有社群說法,未能核實;提示詞模板在付費社群未讀)。Why QQ `c1ogFTJnAAo`(Claude Code「不要再問」存密碼,官方字幕)✅ 新篇 ai-safety/claude-code-dont-ask-again-secrets-leak-checklist-why-qq(讀 Claude Code 權限與設定文件核實機制;Apiiro 原文 curl 403,報告數字、Boris HN 回應、Issue 5544/13106 未能核實;Auto 模式 13.6%/89% 僅二手)。另使用者提供西索 Celso `FnFynx60R_8`(談判別說幫你爭取,Boice 訪談含 Hahow 業配)已整理為 career/workplace/sales-power-negotiation-eight-scenarios-boice-celso(讀 Grant 2013 原文核實)。Whisper 本輪 0 支。**新存量(順延):** Mia 新增 `mZrtmTeYAqk`(Claude 畫白板做表格)、`vb4mVxpfGxc`(Fable 5.2 蠟筆畫變遊戲)、`HmxnxLWtUrA`(200 年前下棋機器騙局)、`zDmApdxSzmo`(CLAUDE.md/AGENTS.md 該刪嗎,與既有 CLAUDE.md 筆記撞題先 grep)與舊 `ABWIr61GjVc`、`PtfiC_Mj_Sc`、`pnd1fpXNt3s`、`00qc2yMmqzQ`、`RhzNUPDTf8w`、`5hWYYC9cxuk`(皆需 Whisper);Caleb 新增 `8ZLhSNvG2aY`(Fable 5.2 next frontier,自動英文字幕,與 Fable 5.2 筆記撞題可增補)與 `IfiTVZS-dhk`;YAHA 新增 `Q7Cih2-RnnM`(Fable 5.2 實測翻車、API 升級坑)與 `SbP97CbptRY`、`-7Y4E5qihaY`、`LtN0pAsmgjc`;白白 新增 `gPmPOP6kNvM`(微調 DeepSeek R1)與 `BqaEPMolUS8`、`PQ2v8BKQfsQ`、`iHmRszlT_WY`;Nick `SNuUJYtD2L4`、`dZ4skQnxewo`;橘鸦Juya 11/04 `8z3VXP_97Qg` 與更早 `SQfZgN-e2DI`、`Ir7OExbKsuc`、`Gx-P6B1JhdE`、`cwJTwCj6IJc`;Why QQ、小Lin说、Redknot、轩辕 無新片。Gary 會員限定 `ftEBJkNNsRk`、Nick `Uo9m4fkdkFs` 永久跳過。commit 不加署名。
- ⭐ **2026-11-11 巡檢(排程 A)**:核心三源(IT咖啡馆 137 期、Gary、美投君)無新片(Gary 只剩會員限定 `ftEBJkNNsRk` 照舊跳過)。Why QQ `i6ynxFOfkFU`(Fable 5.2 的 1000 個 Agent 作業系統與費馬形式化,官方 zh-Hans)✅ 新篇 ai-industry/claude-fable-5-2-1000-agents-os-fermat-harness-why-qq(官方公告、claude.dev harness 部落格、九月形式化研究文與定價頁核實;System Card 與物理預印本未讀);橘鸦Juya 11/05–11/10 六支 ✅ 併成週報 ai-industry/ai-morning-news-weekly-2026-11-05-to-11-10-juya(八條官方原文核實,其餘僅標題索引,只讀 `aZ4ISFax7z8` 一支的自動字幕)。Whisper 本輪 0 支。**存量(順延):** Why QQ 無;Mia `ABWIr61GjVc`(Fable 5.2 首發測評,需 Whisper,與上篇撞題先 grep)、`PtfiC_Mj_Sc`、`pnd1fpXNt3s`、`00qc2yMmqzQ`、`RhzNUPDTf8w`、`5hWYYC9cxuk`;白白 新增 `BqaEPMolUS8`(FDE 為什麼火)另有 `PQ2v8BKQfsQ`、`iHmRszlT_WY`;橘鸦Juya 11/04 `8z3VXP_97Qg` 與更早 `SQfZgN-e2DI`、`Ir7OExbKsuc`、`Gx-P6B1JhdE`、`cwJTwCj6IJc`;YAHA、Nick、Caleb 存量同 11-10 條。commit 不加署名。
- ⭐ **2026-11-10 巡檢(排程 A)**:核心三源(IT咖啡馆、Gary、美投君)無新片(Gary `ftEBJkNNsRk` 會員限定照舊跳過)。Why QQ `n86Np5hjXg4`(AI 寫代碼太快 Git 扛不住,官方 zh-Hans)✅ 新篇 software-engineering/git-for-ai-agents-rubicon-pando-continuity-scion-why-qq(四家官方文章與 Origin 文件核實;OpenAI 頁面 WebFetch 403 改用 curl 加瀏覽器 UA 取得);Mia `uWiu8e5uWmY`(AI 老板 Luna 開除真人,Whisper 372 段)✅ 新篇 ai-agents/applications/ai-boss-luna-andon-market-fired-human-mia(Andon Labs 五篇部落格核實;2 美元差額、4 萬虧損、Felix 評語、恥辱架、財富大會偽造信、年底 2000 美元利潤未能核實)。另使用者提供 Jerry_AI Shorts `Y9lCL95MdlA` 與 AI 策略室 `VzO6PZeEkT8`(MiniMax H3 Mac mini)已整理。**新存量(順延):** Mia `RhzNUPDTf8w`(Fable 5.2 日報式)、`5hWYYC9cxuk`(Opus 5.5 讀 3400 年前樂譜);YAHA `SbP97CbptRY`(Claude 2.0 桌面版專案/側邊對話/Mods,自動字幕)與舊存量 `-7Y4E5qihaY`、`LtN0pAsmgjc`;Nick `SNuUJYtD2L4`(Nvidia 與 Grab,官方 zh-TW,需核 SEC/行情)、`dZ4skQnxewo`;Caleb `IfiTVZS-dhk`;白白 `PQ2v8BKQfsQ`、`iHmRszlT_WY`;橘鸦Juya 近 6 支早報(11/04–11/09:`bHFlbVUR26E`、`Qire06L93oM`、`r9lFf4d6JJY`、`aZ4ISFax7z8`、`UoLqNKs0_n0`、`8z3VXP_97Qg`,說明欄有逐條新聞與來源連結;自動字幕抓取連續 429 只抓到 `aZ4ISFax7z8` 一支)與更早 `SQfZgN-e2DI`、`Ir7OExbKsuc`、`Gx-P6B1JhdE`、`cwJTwCj6IJc`。本輪 commit 不加署名(使用者 2026-11-09 規則,覆蓋 prompt 內舊的 Co-Authored-By 段)。

- ⭐ **2026-11-09 巡檢(排程 A)**:美投君 `6LiHFqguqcQ`(投資能賺錢還做博主,Whisper)✅ 新篇 investing/strategy/meitoujun-why-blog-and-how-to-pick-finance-bloggers;Why QQ `2PwxSjJV3HI`(Skill 沒效果先跑對照實驗,官方 zh-Hans)✅ 新篇 ai-agents/applications/skill-evaluation-four-layer-checklist-google-qq(Google 兩篇官方文章為抓取摘要,Gemini 4 Argon、第四種 reward hacking、Skill Lift 未能核實);Mia 码上 AI `Uj8nORSksP8`(Claude vs GPT 做 PPT,Whisper)✅ 新篇 ai-productivity/ai-ppt-claude-vs-gpt-four-prompt-steps-mia。另有使用者直接提供的 P & H `GfYDsJvDQoc`(Claude 做網頁該裝哪個 Skill)已整理。IT咖啡馆無新期。**會員限定永久跳過:** Gary `ftEBJkNNsRk`(早已記錄)、Nick `Uo9m4fkdkFs`。**新存量(順延;Whisper 已用滿 2 支):** Mia `SF5iiE7nvzQ`(Opus 5.5 降智/11-03 思考突變,日報式)、`Xhy3cRFOE5o`(Claude Max 20 倍法官,日報式)、`nZqlmDywmjw`(Gemini 逼 Claude 閉嘴)、`E7EIZLsaoSY`(Nano Banana 2.1 vs Images 2.6)、`5wrZx1SQXDA`(AI 原創漫畫,低優先);白白 `PQ2v8BKQfsQ`(REA 逆向教程,與既有 REA 筆記撞題,低優先)、`iHmRszlT_WY`(普通程序員轉 AI);YAHA `-7Y4E5qihaY`、`LtN0pAsmgjc`;Nick `dZ4skQnxewo`(官方字幕,需核 SEC/行情);Caleb `IfiTVZS-dhk`(自動字幕,先 grep 撞題);橘鸦Juya 近 5 支早報(11/03–11/08;`UoLqNKKs_n0` 顯示 unavailable)。**本輪 commit 依使用者 2026-11-09 新規則不加署名 trailer,與下方 prompt 內「commit 結尾要加」的舊文字衝突,以新規則為準,重建排程時請刪掉該段。**

- ⭐ **2026-11-08 第二輪巡檢(排程 A)**:Why QQ `C2EzJjVpHpw` ✅ 新篇(見變更歷程);核心 A 組 IT咖啡馆 137 期、Gary Chen `MzklWMQ87Yw` ✅。**存量(順延):** Caleb `IfiTVZS-dhk`(英文自動字幕,先 grep 撞題:AI 基礎建設與信貸風險);YAHA `-7Y4E5qihaY`、`LtN0pAsmgjc`;白白 `iHmRszlT_WY`;Nick `dZ4skQnxewo`;橘鸦Juya 近 8 支早報(11/01–11/07,尚未整理,見變更歷程)。

- ⭐ **2026-11-08 巡檢**:YAHA學堂 `8tmDJ9ZuFc8`(Grok Bot 極速入門,無字幕,Whisper large-v3-turbo)✅ 併入 ai-agents/foundations/always-on-agent-grok-bot-lee-robinson.md §8(畫面核對 Bot 名稱小禾/小字/阿核/阿算,官方概覽頁核實共用電腦與 skill)。**新存量(Whisper 上限 1 支,順延)**:YAHA學堂 `-7Y4E5qihaY`(ChatGPT Sites 報名網站教學,無字幕,⚠️ 取 id 時需 `--` 前綴)、`LtN0pAsmgjc`(Filmora 16 智慧校對,說明欄含 Filmora 聯盟連結,既有 filmora 筆記可增補);白白说大模型 `iHmRszlT_WY`(普通程序員轉 AI 學什麼,13.5 分鐘,無字幕,可增補 ai-transition 路線筆記);Nick `dZ4skQnxewo`(期中選舉後半導體大跌,10 分鐘,官方字幕,需核 SEC/行情,標非投資建議)。

- ⭐⭐ **2026-11-06 存量清空(使用者指示「各個頻道沒有歸檔的都要完成」,覆蓋 2–3 篇上限)**:八頻道巡檢範圍內所有未歸檔影片已全數整理(新建 30 篇(含使用者提供的 LLM-SLM-LRM-VLM 資訊圖)、追加既有筆記約 20 篇),**下方各頻道「剩 N」與 ⭐ 日期清單皆為歷史紀錄,不再有存量**;先前「判定不整理」的 `9O4IueW_n1k`(YAHA,Hostinger 聯盟/nexos.ai 業配,只整理 Hermes 本體,併入 hermes-main-agent-orchestration 附錄)與 `ITniwzQy9uc`(白白 Jev 入門,併入 Jev 筆記 §十八)也已處理。此後只看清單外新冒出的 id。永久跳過(會員限定):Gary `BbofEyeE2Ek`、`roUfF8nUYNo`、`JctGH-SOYBA`、`OtxkHfjWeaU`、`ftEBJkNNsRk`;Nick `Uo9m4fkdkFs`;轩辕 `0PmaZM2d1Qg`、`onOT4mmJ17M`;私人 `diU-Nbb1P_c`。

- ⭐ **Nick 美股咖啡館(2026-10-17 加入,約每週 2 支,全有官方 zh-TW 字幕)**:2026-10-19 已完成 `sr3y1-iQ1vI`、`tEjPWVEuu_8`、`6Nyqv3XZ-ek`。剩餘存量 `7aWsuekAoqY`(跌幾 % 才加碼,10-03)、`XUQo8M5NnAE`(五家「無視 AI」的公司,09-30)、`9v_-p8Z3nC4`(澳洲第一次買股,生活向、優先度低)。再往前的舊片不追。

- ⭐ **轩辕的编程宇宙(2026-11-03 使用者要求加入,全無字幕需 Whisper)**:已完成 `HzvpACdLsms`(MHA→CSA 長上下文)、`jLeYfSBXG_E`(DeepSeek Super Agent)。剩餘存量 `Hr-82fWJyWE`(Prompt Cache 與 KV Cache,宜先查既有 KV cache 筆記撞題)、`4Ylr5S60YJ4`(DeepSeek Harness 怎麼跑,與既有 Harness 筆記撞題,有新資訊才增補)、`K9kk0e5xgCI`(REA 逆向,先查是否為業配/流量話題)、`aZzWVQXKL0c`(JEV 模型拉黑機器人留言,偏頻道自用,低優先)、`onOT4mmJ17M`/`0PmaZM2d1Qg`(DeepSeek Harness 做影片 Agent 第六/五課,系列課程低優先)。

- ✅ 已完成:Why QQ `j2I2TIvhs0c`(Jalapeño 首測拆解)→ `knowledge/technology/llm-internals/inference/jalapeno-inference-benchmark-boundaries.md`
- ✅ 已完成:Why QQ `bNMBbrplILM`(Fable 5.1)、Why QQ `jgy1A0Mrx7g`(Omarchy 4)、Caleb `yHNp_rT6uEo`(Jalapeño,增補跑分邊界筆記 §10)
- **Why QQ 剩 1**:`nScMXSWz9aE` vgpu(09-05~09-17 已完成 `BkoCVZJcRHY` Dario 降速長文、 `9uq4FRJ0oEE` 陶哲軒聯名聲明、`6Ly6wZUsESA` Anthropic 威脅情報報告、 `Ea1XvVD7GTY` DeepSeek V4.1-Flash、`98Mz0a1wJag` Voice Spec Loop、 GPT-6 Astra、DHH 16 條並行、RSA-260、AI 原生 SDLC、可塑軟體、Skill Doctor、HN 熱帖、`-XBnFO6FweQ` 刪提示詞、`0AvqP_WRVVM` 刪完之後寫什麼、`zFSWbN7VKB8` Coxon 辭職信、`479-FVtko2c` 29 個邏輯閘玩馬里奧、`pEMIF2Cu1mA` Jev/System One 決策模型、09-19 完成 `h9fLB0aS2AM` RSI 75 頁論文、`yOExQX0j19g` 小米 MiMo RL 儀表盤、09-20 完成 `bhfBWHPYC-I` Cloudflare 安全審計 Skill、09-21 完成 `Y31OgSV-S8k` Jev 實操指南、09-22 完成 `SHRkOI0yO4Q` Supermemory、09-23 完成 `t96q8onLu90` Dream-RSI、09-24 完成 `F22wTQzVkI8` 呼籲放緩後三家齊發新模型、09-25 完成 `I3bnBM4vNnY` LLMentalist 效應、09-26 完成 `ou9SC0Z_CtI` 給 Coding Agent 加決策層、09-27 完成 `bLWJmz_uAco` Anthropic ART 酶系統科研 harness、09-28 完成 `hmrXnBvaFaI` 荷蘭政府 DAWO / NixOS、09-29 完成 `zxxAl7Wc2g0` DHH Rails World 2026 → 併入 DHH 筆記 §13、09-30 完成 `s87lkkWk9rQ` Sonnet 5.5、10-01 完成 `KOAKRtBHecs` OpenAI DevDay 2026)
- **Caleb 剩 7**(⚠️ 09-25 新增 `gQmPD4I62rU`〈Opus 5.5 vs GPT-6 is racing to the bottom〉:**自動字幕連續 3 次 HTTP 429 順延**;⚠️ 含 Hyperagent 業配(`hyperagent.com/caleb` 導購);主題與 RSI 筆記 §11 相同,只有新資訊才增補)(09-20 完成 `vj7hysh0mOI` Jev 七分鐘版 → 增補 Jev 筆記 §13)(09-14 完成 `7DncQnIjZmA` Navier-Stokes、09-17 完成 `PTubnGrHdmM` V4.1-Flash 架構深潛):`noPuRPDiY6k` AGI, are we there yet(09-09 新片,⚠️ 含 Micro Center 業配;09-10 三度嘗試抓自動字幕全數 **HTTP 429**,順延)、`3WbXyUolFA0`、`ZxBRtRjMU88` HBF、`Cx-pVoBR7C0`、`8ji5vURIllM` Why harness is SO expensive、`O1JMZvgFxKE`(09-04 完成 `dGHLg9NfvEo` Fable 5.1 質疑;09-05 完成 `XvmixEXPT3Q` GPT-6 Astra,與 Why QQ 版合併為同一篇)
- **白白说大模型 剩 9**(全需 Whisper):`Uz7K757psEU` 高階 RAG 架構(09-07 新片)、`Wf2PZN-Ep2M` AI 應用開發學習路線(09-04 新片)、`4CZiE0Y0FFQ`、`Pio4SrsPHCY`、`acvK103404s` Agent Skills、`x-s1Dbp4BE4` Agent 架構十連問、`whdEwyY9A78` 單體 Loop→分散式 Graph(⭐可增補 graph-engineering-node-edge-state)、`wiQgPk8BnhM`、`XQXMSc0L5DA` 向量庫+RAG
- ⭐ **2026-10-20 巡檢**:Why QQ `-snid-l-rOA`(Claude Code 團隊 code review 七層流水線,官方 zh-Hans 字幕)✅ 新篇 software-engineering/claude-code-team-code-review-seven-layers.md(已逐項對照 claude.dev 原文)。其餘頻道無清單外新片,存量未動。
- ⭐ **2026-10-21 巡檢**:Why QQ `Gg2eGkhspFo`(DeepSeek 開賣 Search / Fetch API,⚠️ **本片無字幕**,Whisper)✅ 新篇 ai-agents/applications/deepseek-search-fetch-api-agent-evidence.md(對照官方 Search 指南:**影片的 5 QPS 與官方 Search 100 / Fetch 25 QPS 不符**;「數千億網頁」與 `web_search` 只給 V4 Pro 未能核實);Nick 美股咖啡館 `UG_IiOPAWng`(sell put 提前買回換約,官方 zh-TW)✅ 新篇 derivatives/sell-put-early-close-roll-delta-nick.md。其餘頻道無清單外新片;Nick 存量 `XUQo8M5NnAE` 已掉出最新 6 部,仍保留於清單。
- ⭐ **2026-10-22 巡檢**:Why QQ `EVHyF_dhWDo`(Google Harness²,官方 zh-Hans)✅ 新篇 ai-agents/foundations/harness2-recursive-agent-harnessing-google.md(clone google-research/harness2 + 讀 arXiv 2610.14224;補:Meta-Harness 在 Gemini+Codex LAB 一格領先、經驗庫按 domain 分且每次 sweep 從空開始)。⭐ **新存量**:YAHA學堂 `qZOtyc6gWWI`(Claude Code 14 個進階配置,10-21,約 14.6 分;只有自動字幕,**連 3 次 HTTP 429 順延**;說明欄註明內容參考 `i6Q7bXnWGlM`;與 claude-code-30-hidden-shortcuts / claude-md-* 可能部分重疊,動筆前先比對)、白白说大模型 `ydxlle8MNu4`(長期 Agent 記憶:記住事實、模糊召回、動態更新,10-21,約 14.3 分,無字幕需 Whisper;動筆前先查 memory-retrieval/ 撞題)。
- ⭐ **2026-10-23 巡檢**:Why QQ `b3aYWkBf7jg`(OpenCode Console 被攻破、護欄不對稱,官方 zh-Hans)✅ 新篇 ai-safety/opencode-console-breach-guardrail-asymmetry.md(對照 TechCrunch / BleepingComputer;補:GPT-5.6-Cyber 95% 是回答率非成功率;AISI 32 步靶場圖未能核實;Hugging Face 事件引用 RSI §8.6 並陳兩方);Caleb Writes Code `0SVpmARc90o`(RL is hard,英文自動字幕 `en-orig` 一次成功,含 FireCrawl 業配)✅ 新篇 llm-internals/training/why-reinforcement-learning-is-hard-caleb.md。⭐ **新存量**:白白说大模型 `W-gdYr3Vj8s`(履歷上 Agent 專案的 5 個坑,10-22,約 13.8 分,無字幕需 Whisper)。
- ⭐ **2026-10-24 巡檢**:Why QQ `LlQgkvNRS9s`(OpenAI 公開 ChatGPT 廣告栈,官方 zh-Hans)✅ 新篇 system-design/chatgpt-ads-stack-llm-orchestrator.md(curl 讀到 OpenAI 工程文原文逐項對照;補:模型生成的 preamble 與素材分開;89 國、30 天保留、敏感話題、Sponsored Agents 不在工程文中,help.openai.com 403 未能核實);Caleb Writes Code `6VmA4x1lh1M`(PHP2Shell,英文自動字幕 en-orig)✅ 新篇 ai-safety/php2shell-cve-2026-109618-embargo-leak.md(對照 PHP Foundation 事後說明、SentinelOne、Socket;補:回報者是 Calif 非「CLI.io」、Wiz/OpenAI 後續攻擊路徑;影片逐步 exploit 原理無公開佐證;標 Bluehost 業配)。⭐ **新存量**:YAHA學堂 `5gHSazZA2OU`(Filmora 16 調色丟給 ChatGPT,10-23,自動字幕 en-orig;⚠️ 說明欄 Filmora 追蹤短網址,疑似合作推廣,優先度低)。⚠️⚠️ **Nick 美股咖啡館 `Uo9m4fkdkFs` 為頻道會員限定(2026-10-24 發現),永久跳過。**
- ⭐ **2026-10-25 巡檢**:Why QQ `Mx8I6etcyL0`(Kimi K3.1 Pro,官方 zh-Hans)✅ 新篇 ai-industry/kimi-k3-1-pro-open-weight-coding-acceptance.md(curl 讀 Kimi 官方部落格原文;補:Terminal-Bench 對照組取各家自報最大值、BenchCAD 對照組分數、網安開放權重兩原則;跑分表為圖片,TB Science 38.1 與 BenchCAD 無工具 72.8 未能核實);YAHA學堂 `63_Y_8Cw7_U`(Claude Design 25 技巧,英文自動字幕,⚠️ 整理自 RoboNuggets `_SVU3oC4JX8`)✅ 新篇 applied-ai/design/claude-design-25-tricks-design-rules-skill.md(對照官方說明補 `/design-sync` 與方案限制)。⭐ **新存量**:白白说大模型 `iy9-ab999VA`(AI 應用開發四階段,10-24,無字幕需 Whisper;與既有存量 `Wf2PZN-Ep2M` 學習路線同類,優先度低)。
- ⭐ **2026-10-26 巡檢**:Why QQ `IBpVGtty3iU`(UE 5.8 MCP + Claude 做遊戲,官方 zh-Hans,精讀 rewind X 長文)✅ 新篇 ai-agents/applications/unreal-engine-mcp-claude-game-dev-reality-check.md(對照 Epic 插件 README 與 Puget Systems 原文;補 Windows bash、enabledPlugins;`/unreal-mcp` 斜線指令 README 未記載;rewind 原帖與 $2,400 等數字未能核實);YAHA學堂 `QQqUj0ZB2Ro`(VHS 終端錄屏,英文自動字幕)✅ 新篇 dev-tools/vhs-terminal-recording-tape-script.md(clone charmbracelet/vhs 核對 Wait 預設、348 主題、record 不產生 Output)。⚠️ clone 時遇 git-lfs 範本 post-checkout hook 被 git 安全機制擋下,用 `git -c core.hooksPath=NUL restore --source=HEAD :/` 完成 checkout(不關閉保護)。無新存量。
- ⭐ **2026-10-27 巡檢**:Why QQ `b9fvVzHgMbw`(gpu-unlock-ada 解開 4090 Tensor 半速,官方 zh-Hans)✅ 新篇 llm-internals/inference/gpu-unlock-ada-tensor-half-rate-override.md(clone repo 讀 README、暫存器報告與 evidence;補:解鎖後峰值功耗 313→346 W、改裝 48GB 4090 量化 MoE 0.983×、半速本就寫在官方規格;影片「48GB 4090 牆鐘 −30%」與 repo 記錄不一致,並列;3090 上游數字未能核實)。其餘頻道無清單外新片。
- ⭐ **2026-10-28 巡檢**:Why QQ `0hIA9sJg4CA`(Anthropic S-1,官方 zh-Hans)✅ 新篇 ai-industry/anthropic-s1-ipo-claude-code-unit-economics.md(SEC 原文 >10MB 且需宣告聯絡 UA,未能直讀;以報導交叉比對,Google/Microsoft 承諾與客戶集中度和 9 月草稿版報導不一致,已並列);Caleb Writes Code `bi2np7qc3Lw`(Kimi K3.1 Pro,英文自動字幕)✅ **增補** kimi-k3-1-pro-open-weight-coding-acceptance.md §十(算力、推論分發、後訓練、網安兩難、Pro/Flash 定位;補正 HF 事件用 GLM 的是 Hugging Face 鑑識團隊)。⭐ **新存量**:白白说大模型 `wTO77RICB1U`(Agent 零基礎教程第一期,10-27,無字幕需 Whisper,入門類優先度低)。
- ⭐ **2026-10-30 巡檢**:Why QQ `uFaDKby_Wzs`(Tailworm / Tailscale SSH,官方 zh-Hans)✅ 新篇 ai-safety/tailworm-tailscale-ssh-ai-coding-agent-boundary.md(Cybersecurity News 等交叉比對;報告原文與官方回覆未直讀);YAHA學堂 `pWJJRM38TMQ`(AI 幻覺,英文自動字幕)✅ 新篇 ai-safety/why-llms-hallucinate-benchmarks-reward-guessing.md(對照 OpenAI 論文、史丹佛法律幻覺研究、SAPLMA;補正三處);Nick 美股咖啡館 `R1oLllxY7IQ`(巴西大選與 NU、SoFi Q3,官方 zh-TW)✅ 新篇 investing/equity-research/nubank-brazil-election-selloff-and-sofi-q3-2026-nick.md(SEC 8-K 與市場數據核實;字幕多處錯亂,已列 TRANSCRIPT-PENDING.md)。無新存量。
- ⭐ **2026-11-04 巡檢**:Why QQ `038BebtLg1U`(DeepSeek Super-agent 設計文章解讀,官方 zh-Hans)✅ 併入 autonomy/deepseek-super-agent-router-walker-xuanyuan §7(repo 核對 100 詞上限、訂閱直通、observe;消融數字以 IT之家/愛范兒核對)。**新存量(未處理)**:Caleb `77hHgDkbtLI`(Weight-Space Programming explained in 10min,11-04;auto-subs 連續 3 次 429 順延,下次再試,先 grep 撞題)。
- ⭐ **2026-11-02 巡檢**:Why QQ `TbeJwwp-YE4`(Martin Fowler〈LLM Voice〉,官方 zh-Hans,讀 Fowler 原文逐項對照)✅ 新篇 software-engineering/fowler-llm-voice-ai-writing-uncanny-valley.md(補:Fowler 自己只把 AI 當搜尋工具、「AI 審稿四步」是影片作者建議非 Fowler 主張;arXiv 2610.29162「9 個模型」有出入、論文未實測讀者理解;播客 82 萬集與 ACL 反例篇未能核實);Nick 美股咖啡館 `FOmXeN_KQ6s`(Google/Amazon 財報大跌,官方 zh-TW)✅ 新篇 investing/equity-research/google-amazon-q3-2026-selloff-nick.md(二手媒體核實;補:AWS「35% 利潤率 = 淨利」混用營業利益與淨利且未折現)。另更正同日美投君筆記的谷歌跌幅口徑(收盤 12.6%)。**清單外新片但舊、不追**:小Lin说 `fKoWrF49Qo8`(07-23)、Redknot `EsJKkDbHsec`(09-16,ASML 業配)、`N3o8AcflmO4`(05-12)。存量不變(Caleb `s48xeUP_2qI`、YAHA `zmUbbJYtxmM`/`5gHSazZA2OU`/`qZOtyc6gWWI`、白白 4 支、Redknot `eOcyZqtw0Fg`)。
- ⭐ **2026-11-01 巡檢**:Why QQ `bs0IXxThe3o`(AI 訂閱怎麼選,官方 zh-Hans)✅ 併入 ai-subscription-api-equivalent-value-semianalysis §9(Anthropic 價格頁核實;OpenAI Pro 翻倍與 API Credits 未能核實)。**新存量(未處理)**:Caleb `s48xeUP_2qI`(CUDA is hard,自動字幕再次 429,Tripo 業配)、YAHA學堂 `zmUbbJYtxmM`(Gemini 技能同一份 SKILL.md 兩邊跑,10-31,自動字幕 429)、白白说大模型 `wTO77RICB1U`、`iy9-ab999VA`、`W-gdYr3Vj8s`、`ydxlle8MNu4`(皆需 Whisper)、Redknot `eOcyZqtw0Fg`(玄戒 O100 堆疊,無字幕)。Nick `Uo9m4fkdkFs` 為會員限定跳過。
- ⭐ **2026-10-31 巡檢**:Why QQ `Rfd6CzX7HLQ`(ub-mode 質量門禁,官方 zh-Hans,clone 五個 unclebob repo 核實)✅ 新篇 ai-agents/applications/ub-mode-uncle-bob-quality-gate-skill-crapper-dryer-mutator。**Caleb `s48xeUP_2qI`(CUDA is hard,10-30,自動字幕下載失敗疑 429,說明欄含 Tripo 邀請碼/業配)待處理,下次再抓字幕**(既有 nvidia-moat-memory-bandwidth-cuda-software 可增補)。白白剩 4(`wTO77RICB1U`、`iy9-ab999VA`、`W-gdYr3Vj8s`、`ydxlle8MNu4`+舊存量),其餘不變。
- ⭐ **2026-10-30 巡檢(第二輪)**:Why QQ `M6sOWI1QLEc`(Lauren Tan 訪談 Reaction,官方 zh-Hans)✅ 新篇 ai-agents/applications/agent-verification-before-scale-lauren-tan-reaction;白白说大模型 `msrADZcUS60`(Agent 記憶八策略,Whisper)✅ 新篇 ai-agents/memory-retrieval/agent-memory-eight-strategies-window-to-memoryos。白白剩 6(含 `wTO77RICB1U`、`iy9-ab999VA`、`W-gdYr3Vj8s`、`ydxlle8MNu4`、`9qcN-YSezMY`),其餘存量不變。
- ⭐ **2026-10-19 巡檢(08:12 排程)**:Why QQ `Z-Fy1DghUvI`(pstack / poteto-mode,官方 zh-Hans 字幕)✅ 新篇 ai-agents/applications/pstack-poteto-mode-cursor-plugin.md(已 clone cursor/plugins 讀 pstack 0.15.27);YAHA學堂 `6d9s_hmXQX0`(llmfit,僅誤標英文的自動字幕,走 Whisper)✅ 新篇 llm-internals/inference/llmfit-local-model-hardware-fit.md(已 clone AlexsJones/llmfit 讀文件與原始碼)。其餘頻道無清單外新片,存量未動。
- ⭐ **2026-10-18 巡檢**:Why QQ `xqP_4umh55I`(Linus 用 Claude Code 寫內核補丁 vs GCC 15 行紅線,官方 zh-Hans 字幕)✅ 新篇 software-engineering/linus-llm-kernel-patch-vs-gcc-ai-policy.md;Caleb `WvI90l7c5Zs`(MiMo V2.6 非同步 RL,英文自動字幕)✅ 併入 llm-internals/architecture/xiaomi-mimo-v26-rl-live-dashboard-scaling.md §十二(已讀 arXiv 2610.11959);YAHA學堂 `Lx22N9R_0As`(Claude Code 30 個隱藏功能,自動字幕連續 3 次 429 改走 Whisper)✅ 新篇 claude-code/claude-code-30-hidden-shortcuts.md。Nick 美股咖啡館 6 支存量與其餘頻道存量未動,無其他清單外新片。
- ⭐ **2026-10-17 巡檢**:Why QQ `IDGXr9VFyQw`(Rust issue 164250 soundness 洞,官方 zh-Hans 字幕)✅ 新篇 software-engineering/rust-issue-164250-borrow-checker-soundness-hole.md(已用 GitHub API 讀 issue、留言與 PR 164277);Redknot-乔红 `se-dLUtIrIo`(玻璃基板,官方中文字幕)✅ 併入 ai-industry/advanced-packaging-explained.md 第八節。其餘頻道無清單外新片。
- ⭐ **2026-10-16 巡檢**:Why QQ `fuppI9SkKrs`(Anatomy 插圖 skill,官方 zh-Hans 字幕)✅ 新篇 applied-ai/design/anatomy-skill-object-is-the-explanation.md(已 clone repo 讀 SKILL.md/CHANGELOG);白白说大模型 `a4IoNavG8jI`(Anthropic 從 Agents 轉向 Skills,Whisper)✅ 併入 ai-agents/applications/building-claude-skills.md §9(⚠️ 取材自 2025-11 演講)。其餘頻道無清單外新片;白白最新 6 部尚有存量 `9qcN-YSezMY`、`0gtzVKkg3L0`、`ITniwzQy9uc`。
- ⭐ **2026-10-15 巡檢**:Why QQ `ta5HOdr_32E`(Karpathy 能力漏斗,官方 zh-Hans 字幕)✅ 新篇 ai-industry/karpathy-ai-capability-funnel-perception-gap.md;YAHA學堂 `b84VdIprZXA`(Opus 5.5 十三條,自動字幕第 2 次才過 429)✅ 併入 claude-code/opus-5-5-prompting-guide-13-points.md §10。其餘頻道無清單外新片。
- ⭐ **2026-10-14 巡檢**:Why QQ `RhmzLKU9xvY`(Harness Learning,官方 zh-Hans 字幕)✅ 新篇 ai-agents/foundations/harness-learning-proposer-rl.md(已讀 arXiv 2609.35738 HTML 全文);Caleb `Z6AxbfCXeX8`(AI 解數學快過人類驗證,自動英文字幕,⚠️ 含 Verda 業配)✅ 併入 ai-industry/openai-navier-stokes-agent-swarm-and-attribution.md §10。新發現未處理:白白说大模型 `9qcN-YSezMY`(30+ 程式設計師的五條轉型出路,約 13 分鐘,需 Whisper;⚠️ 與 `Ru_YVdveirY`〈四個 AI 方向〉同題,說明欄以公眾號關鍵詞導流,優先度低)。
- ⭐ **2026-10-13 巡檢**:Why QQ `hLIX_1AyL_Q`(五天七萬星 REA,官方 zh-Hans 字幕)✅ 併入 software-engineering/rea-ai-reverse-engineering-claude-code.md §8(再 clone 6.4.0 核對);YAHA學堂 `KyXr6wdgkyE`(GPT-6 三模型與推理檔位,自動字幕 429 改走 Whisper)✅ 併入 ai-industry/gpt-6-astra-token-efficiency-and-harness.md §13。其餘頻道無清單外新片。
- ⭐ **2026-10-12 巡檢**:Why QQ `DWgYcxnvpdQ`(10 分鐘看懂 Claude Mods,官方 zh-Hans 字幕)✅ 併入 claude-code/claude-code-mods-explained.md §10;YAHA學堂 `o8Ca8Y9LG_0`(Claude Code 接 REA 做逆向,自動字幕連續 6 次 429 改走 Whisper)✅ 新篇 software-engineering/rea-ai-reverse-engineering-claude-code.md(已 clone morluto/rea 核實)。其餘頻道無清單外新片。
- ⭐ **2026-10-11 巡檢**:Why QQ `9BvovCrgmnI`(Claude vs OpenAI 訂閱差 5 倍,SemiAnalysis)✅ 新篇 ai-industry/ai-subscription-api-equivalent-value-semianalysis.md;YAHA學堂 `vZHaSwnJmSk`(Paperclip 實操,自動字幕)✅ 併入 ai-agents/applications/zero-person-ai-company.md §5;白白说大模型 `eoDylD3NYXc`(Loop 驗證回路,Whisper)✅ 併入 ai-agents/foundations/claude-code-loop-types-official.md 延伸節。
- ⭐ **2026-10-10 巡檢**:Why QQ `qMYLjyqJzDU`(32 個 AI 編排器七維度)✅ 新篇 ai-agents/resources/ai-orchestrators-32-tools-seven-dimensions.md;小Lin说 `wu0zS1AuI_E`(派拉蒙收購華納)✅ 新篇 investing/equity-research/paramount-warner-bros-ellison-cash-acquisition.md。
- ⭐ **2026-10-09 巡檢(第二輪)**:Caleb `PVe-ibLRLaw`(Haiku 5.5,自動字幕連續 3 次 429 改走 Whisper,含 Micro Center 業配)✅ 新篇 ai-industry/claude-haiku-5-5-cheap-model-computer-use.md。新發現未處理:YAHA學堂 `51z1s4rrkdg`(Filmora 16 AI 剪輯實測,約 7 分,有自動字幕;⚠️ 說明欄 Filmora 連結為追蹤短網址,疑似業配,主題為商業剪輯軟體操作,優先度低)。
- ⭐ **2026-10-09 巡檢**:Why QQ `auolAJmicpg`(OpenAI 722 篇數學手稿)✅ 併入 openai-navier-stokes-agent-swarm-and-attribution.md §9;白白说大模型 `nXs-PMjU7KY`(Agent 意圖識別三層漏斗,Whisper)✅ 新篇 ai-agents/foundations/agent-intent-recognition-three-layer-funnel.md。
- ⭐ **2026-10-08 巡檢**:Why QQ `zN3-5rLblsQ`(LLM 評估方法)✅ 當日完成,新篇 software-engineering/llm-evals-how-to-know-ai-works.md。
- ⭐ **2026-10-07 巡檢**:Why QQ `LdPT6S6fcvQ`(Hinton 推薦的智能爆炸論文)✅ 當日完成,併入 RSI 筆記 §十二。
- ⭐ **2026-10-05 巡檢新發現(順延 4 支)**:~~Why QQ `ejThzPk85K0`~~(✅ 10-06 完成)、Why QQ `nwI-Lg8Lk4w`(DeepSeek 昇騰 950 基建解讀,官方簡中字幕;⚠️ 宜先 clone 相關 repo 核實)、YAHA學堂 `bniFQlzWVbc`(Task budgets 任務預算實測,僅自動字幕;⭐ 可能增補 opus-5-5-prompting-guide-13-points 或 claude-sonnet-5-5 筆記)、YAHA學堂 `OCE-qMzzb_U`(Easy MCP AI 管 WordPress,有官方 zh 字幕)。同日已完成:Why QQ `wxxzXI9bigM`(DSec)、Caleb `1ZbNgx6Gscw`(Gemini 4 Argon)、YAHA學堂 `0RTUj16alAU`(Mod 教學)。
- ⭐ **2026-09-30 巡檢新發現(順延)**:YAHA學堂 `o1EQ5wezMyA`(AI 改崩程式碼用 Git 留退路,約 13.7 分鐘,**僅自動字幕,連續 3 次 HTTP 429 順延**;⚠️ 與 Gary Chen 既有 git-github-for-vibe-coders.md 主題高度重疊,只在有新內容時增補);白白说大模型 `0gtzVKkg3L0`(後端轉 AI 應用開發學習路線,約 17 分鐘,需 Whisper;⚠️ 說明欄以「公眾號回覆關鍵詞領資料」導流,屬通用路線圖,優先度低)。
- ⭐ **2026-09-28 巡檢新發現(順延)**:YAHA學堂 `sX6n9lL_9F8`(Jev 決策模型教程,約 29.7 分鐘,**僅自動字幕,連續 3 次 HTTP 429 順延**)。⚠️ Jev 筆記已有 6 個來源(76 KB),**只在它有新東西時才增補**:說明欄提到官方列出的失敗模式(數數、日期、多跳推理、提示注入、非英語)、64K 上下文與上下文腐爛、技能選擇 16.8%→7.3%(Jev 筆記 §15 目前標為未核實,若此片指出官方出處可一併解決)。
- **YAHA學堂 剩 7**(09-12 完成 `zK2TjT17b8U` Claude Cowork、09-14 完成 `Q4hTr67ECLg` 付費 API 成本護欄、09-16 完成 `Y2yElMkwH_A` Hooks 實戰):`A2i8D66J83U`(09-12 新片,shadcn registry 把 Claude Code 介面搬進網頁,無字幕需 Whisper)、`rq4EHbqaaAk` diagram-design skill(09-03 新片,無字幕)、`9leHSMk-9nY`、`H4zIuJ4G1QY`、`ahb8kfsZmIk`、`yrnGrdPZx_U`(以上無字幕)、`Wq1icAZYr4E` Claude 隱藏設定(官方字幕)。09-07 完成 `X2A6fANij9Q` workload creep。⭐ **09-19 完成 `mAoXktiOhWY` Astra vs Fable 找/修 bug 實測(Whisper)**;⚠️ **仍順延 `huGHec7mpm8`(Cowork vs Chat)、`CV7HX6qFglc`(Topview,說明欄含 `?via=yahaclass` 聯盟連結,收之前要先判定是否業配)**。 ⭐ **09-22 完成 `8unONuKIaPs` localhost/部署 → 併入既有部署筆記 §9**;⭐ **09-23 完成 `iHVpk9IM1Uk` Windows 原生安裝 Claude Code → 新篇 claude-code-windows-native-install-troubleshooting.md**;⭐ **09-26 完成 `9Be7ALZBv0Q` Graft → 併入 codebase-memory-vs-codegraph-two-routes.md §七**(⚠️ 該片內容與 Gary Chen `6bvEcpm72W0` 高度重疊,僅記錄事實不做判斷)。
  ⚠️ **`9O4IueW_n1k`(09-08「60 秒開好 AI agent」)判定為不整理** —— 該片說明欄第一行即 Hostinger 聯盟連結與優惠碼,通篇是特定託管商的 UI 操作導覽,可轉移的知識薄;唯一有價值的「一次任務燒多少額度」也綁定該平台的積分制。**若日後想收,建議只擷取成本量測那一段併入既有 agent 筆記,不要單獨開篇。**
- **小Lin说 剩 5**(⭐ 09-23 完成 `R1-j8TFlqCo` 俄烏戰爭誰在買單 → 新篇 russia-ukraine-war-economy-who-pays.md)(2026-09-02 加入,全有官方字幕;09-10 完成 `T7z71yENz94` 川普關稅、`8BN8p5xDkzw` 日圓 40 年新低、`l38ceFOWOAE` 萬達):`fKoWrF49Qo8` 川普收入、`OcKl98ZQbMQ` AI 巨頭資本混戰(⭐可增補 nvda-fy27q2-guidance-and-circular-financing)、`wpb-DrbhEiY` SpaceX 上市(⭐可增補 spacex-ipo-musk-jpmorgan / spacex-rise-history)、`7oF-JqEtWDU`、`mcTAHffEkIw`、`7qWH7e_AEDs`
- **白白说大模型 剩 12**(09-21 完成 `-hKHbHA0KKI` Milvus 架構解析 → 新篇 milvus-architecture-vector-database.md)(09-16 完成 `MWNuu9m93dk` 多 Agent 資料一致性):`Zez7CMkSZsI`(09-11 新片,職場人專屬選型指南,需 Whisper)、`wt2kiCU6sA0`(09-10 新片,面向普通人的 AI 時代入局指南,需 Whisper)、`dThNVDU64ew`(09-09 新片,需 Whisper)
- ⚠️ **2026-09-23 判定不整理**:白白说 `ITniwzQy9uc`(Jev 3 分鐘入門,需 Whisper)—— **Jev 已累積 5 個來源、筆記 64 KB,3 分鐘入門片不可能有新內容,依「先判斷撞題」規則直接跳過,不花 Whisper**。
- ⭐ **2026-09-22 巡檢新發現(尚未處理)**:白白说 `Ru_YVdveirY`(30+ 程式設計師轉行的四個 AI 方向,約 13.6 分鐘,需 Whisper)。
- ⭐ **2026-09-19 巡檢新發現(尚未處理)**:白白说 `JNVK-fd2pH4`(09-18 新片,從 Token 到 Agent 底層技術全拆解,約 19 分鐘,需 Whisper)、小Lin说 `fKoWrF49Qo8`(⚠️ **2026-07-23 舊片**,川普收入曝光,有官方繁中字幕)、Redknot `N3o8AcflmO4`(⚠️ **2026-05-12 舊片**,磁軸鍵盤原理,無字幕需 Whisper)。
- ⚠️⚠️ **Gary Chen `ftEBJkNNsRk` 同為會員限定(2026-10-30 發現,與 RAG 影片 `YM-6-QhGHgI` 同日上傳),永久跳過。**
- ⚠️⚠️ **Gary Chen `OtxkHfjWeaU` 同為會員限定(2026-10-21 發現),永久跳過。**
- ⚠️⚠️ **Gary Chen `JctGH-SOYBA` 同為會員限定(2026-09-29 發現),永久跳過。**
- ⚠️⚠️ **Gary Chen `roUfF8nUYNo` 同為會員限定(2026-09-27 發現,level: Gary AI 實戰營),永久跳過**;該頻道新片常搭配一支會員專屬片,遇到 members-only 一律跳過。
- ⚠️⚠️ **Gary Chen `BbofEyeE2Ek` 判定為不可處理** —— 該片為**頻道會員限定**(level: Gary AI 實戰營),`extract_info` 直接報 members-only,**無法取得 metadata 或字幕,永久跳過**。
- **Redknot 剩 4**:⚠️ `EsJKkDbHsec`(09-16 新片,ASML 控光藝術/衍射極限,**片中明確標示「本期視頻與 ASML 合作出品」= 業配**,無字幕需 Whisper;技術內容看來紮實,若要收務必於檔頭標明業配立場)
- **Redknot 原有 3**:`eOcyZqtw0Fg` 玄戒 O100 堆疊、`BUHHheaKlDY` 光刻機光源(無字幕)、`rQR_0WZzjV4` SSD 原理(⚠️ 09-10 實測**無官方字幕**,只有自動英文 ASR,先前記錄有誤;要收得走 Whisper)

⚠️ 實測遇過**來源影片後來被設為私人**(白白说大模型的 `diU-Nbb1P_c`,是既有筆記的來源),
取不到就跳過記錄、不要重試到底。

---

## 6. `new/` 收件匣巡檢(排程 B,每日 08:37 / `37 8 * * *`;2026-11-07 改為「資料夾 = 一批」)

> ⭐⭐ **語音轉文字一律呼叫 `python scripts/media/whisper_transcribe.py <影片ID、網址或檔案> -o <輸出.txt> [--clip 起-迄 --prompt "詞表"(僅「定點重轉不通順處」時用)]`**(2026-11-08 使用者決定):引擎固定 faster-whisper `large-v3-turbo` int8、參數與 `[m:ss]` 輸出格式都在腳本裡,YouTube ID 會自動下載音訊並清暫存。**不要自己 inline 寫 `WhisperModel(...)`、不要換 `small`**;成敗看最後一行 `segments N`,一律前景執行。下文各處殘留的 inline 轉錄參數僅是歷史說明,以本腳本為準。 ⚠️ **不要預設帶 `--prompt` 詞表**(2026-11-08 十支影片基準:帶詞表 CER 6.9% 比不帶 5.8% 更差、術語召回沒提升;SenseVoice 整體 7.3% 也沒有比 turbo 好,中英夾雜尤其差,故固定 turbo)。流程:先不帶詞表轉錄 → 讀逐字稿 → **只有語句不通順、疑似專有名詞聽錯處**,才用 `--clip 起-迄 --prompt "正確詞表"` 定點重轉並取代;不通順靠讀稿與影片畫面判斷,不能靠 `avg_logprob`(分佈太窄抓不到)。

> 緣由:使用者要求「建立 `new/` 資料夾,有新東西(例如太大的檔案)就放這裡,定時來搜尋;整理完把資料夾加上 `done-` 前綴,下次就不會再處理」。
> - `new/` 已加入 `.gitignore`,**素材本身永不進版控**,只有整理出的筆記進 repo。
> - 首個素材 `karpathy_8years_conclusion/`(1.1 GB、129 分鐘 mp4)於建立當日手動處理。
> - 本 session job id:`6e7a39b5`。

```text
每日巡檢 Knowledge repo 的 `new/` 收件匣,把使用者丟進來的素材整理成筆記。⚠️ 筆記在 knowledge/、腳本在 scripts/。
核心規則(使用者 2026-11-07 確認):**一個子資料夾 = 一批 = 一個 task**。使用者會把同一批素材集中放進一個資料夾,方便日後回溯「這批是哪來的」。資料夾內可能有多種內容(PDF、zip、影片、圖片、文字…),由你判斷怎麼分門別類,**但整個資料夾一起處理完**,不拆成多天、不只挑幾個檔。處理完的資料夾改名加 `done-` 前綴,下次就不再處理。
步驟:
1. 列出 new/ 底下名稱不以 `done-` 開頭的子資料夾:ls -1 new/ | grep -v '^done-'。沒有就只回報「收件匣無新素材」,不 commit。一次只處理一個資料夾(多個就依資料夾修改時間由舊到新,處理完一個再下一個)。
2. 盤點整個資料夾:每個檔的類型、大小、頁數/長度。影片/音檔用 PyAV 看長度與音軌;PDF 用 Read(pages 參數,每次最多 20 頁);圖片直接 Read;文字/Markdown 直接讀;.zip 解到 %TEMP% 下全新空目錄,讀完刪除(只整理重點,程式碼不放進 repo)。檔名常含作者與標題線索,用 WebSearch 找原始出處網址放進「來源」。**每個檔都要真的讀內文**(PDF 不能只看標題或第一頁);讀不了(損毀、加密、掃描圖檔無文字)就記下檔名與原因。⭐ **PDF 一律先用 python scripts/media/extract_images.py scan / text / figures 盤點**:`text` 取出可複製文字(筆記要寫的是可複製文字內容,不是貼整頁圖);`figures` 列出內嵌圖並標出頭像/logo/裝飾(略過)與候選圖表。**獨立圖檔、候選圖表、以及沒有文字層的輪播式 PDF(每頁就是一張圖)都要用 Read 看**,把圖裡的資訊(數據、架構、流程、文字)讀進筆記;無文字層的頁面由你看圖轉寫成 Markdown 文字。
3. 影片/音檔轉錄:**一律呼叫 python scripts/media/whisper_transcribe.py <檔案或 YouTube ID> -o <逐字稿.txt>**(固定 faster-whisper large-v3-turbo int8,輸出帶 [m:ss],不要自己 inline 寫 WhisperModel、不要換 small;⚠️ **預設不要帶 --prompt 詞表**,實測帶了更差;讀稿發現語句不通順、疑似專有名詞聽錯的段落,才用 --clip 起-迄 --prompt "正確詞表" 定點重轉並取代)。成敗看最後一行 `segments N`;stderr 的 numpy/`_ARRAY_API` 警告可忽略;⚠️ 一律「前景」跑,不要 nohup 背景;轉完看結尾有無同句重複(腳本會警告幻覺迴圈)。逐字稿再 Read(大檔分段讀)。
4. 分門別類與比對既有筆記:把整個資料夾的內容依主題歸類(例如 5 份 ML 演算法 PDF 併成一篇、各職涯路線圖併成一篇)。**每個主題動筆前先 grep -rl "<關鍵字>" knowledge/ 比對既有筆記**:主題相近就增補編號章節到既有筆記(檔名不動,檔頭與來源同時列出),沒有才新建。素材內容重複的檔案在筆記裡合併敘述並註明。
5. 依 CLAUDE.md 寫作規範整理繁中筆記(應用案例、Mermaid 用 ["..."] 並跑 python scripts/knowledge/lint_mermaid.py、結尾**完整網址**來源,歸三層結構最貼切中類)。可查證的規格/數字/論文/repo 讀一手來源內文後標「已核實/需修正/未能核實」;開源 repo 就 git clone --depth 1 讀原始碼(讀完刪除)。**來源區塊必須寫明批次**:「使用者提供的本機素材批次 `new/<資料夾名>/`(<日期>收件),檔案:<檔名清單或數量>」;轉錄註明引擎、非官方字幕。⭐⭐ **筆記要有三樣東西(使用者 2026-11-07 要求)**:①**可複製的文字內容**(PDF 用 text 取出,無文字層的輪播頁由你看圖轉寫)②**你的延伸閱讀與查證**(一手來源、官方文件、論文,標已核實/需修正/未能核實)③**原稿已做好的精美圖表**嵌進 Markdown。⛔ **不要把整頁文字投影片轉成一張大圖貼進筆記**(那對我們沒意義,文字無法複製);只放真正的圖表、架構圖、流程圖、資料圖:有內嵌圖用 extract_images.py embedded 取出;無文字層輪播頁中真有圖表的區塊用 crop 裁出(純文字區塊不放);整頁本身就是一張圖表才用 pages。輸出為壓縮圖(寬 ≤1100px、單檔 ≤220KB),存到筆記同層 `assets/<筆記 slug>/`,在對應段落用 `![說明](assets/<slug>/<檔名>)` 嵌入,圖下一行註明出處(批次與頁碼)並解說重點;每篇建議 3–10 張,挑資訊量高的。原始大檔絕不進版控。投資類加⚠️非投資建議;作者推廣自家產品要在檔頭標明。寫 [[wikilink]] 前先 find knowledge -name "<slug>.md" 確認存在。若派 subagent 協助:指示裡必須要求它先讀完素材內文才可歸納,讀不到要明說,不可只憑檔名或標題寫內容。
6. ⚠️⚠️ new/ 已在 .gitignore,素材原檔(PDF、zip、影片、原圖)絕不進版控;唯一例外是第 5 步經 extract_images.py 壓縮後的筆記配圖(放 assets/<slug>/,精準 git add 那些圖檔)。
7. **在 INBOX-LOG.md 新增一列**(日期、批次資料夾名、檔案數與類型、產出/增補了哪些筆記路徑、未能讀取的檔)。這是使用者回溯批次的帳本,必須與筆記同一個 commit。
8. 更新 README 主題表格、badge、作者索引(兩處),跑 python scripts/knowledge/build_source_index.py。commit 訊息([feat] 前綴)寫明「new/ 收件匣批次 <資料夾名>」,精準 git add 不用 -A;push 遇 LFS locksverify 錯誤改用 git -c lfs.https://github.com/shooter2062424/Knowledge.git/info/lfs.locksverify=false push;用 git rev-parse HEAD origin/main 判斷成敗。
9. commit 並 push 成功後,才 mv "new/<名稱>" "new/done-<名稱>"。若有檔案讀不了:其餘照常整理、INBOX-LOG 註明,資料夾仍改名 done-,但在回報中明確列出讀不了的檔與原因請使用者處理;若整批失敗(例如轉錄全部失敗)就不改名。
10. 清暫存(逐字稿、clone、解壓目錄),並在 SCHEDULES.md「變更歷程」最上方加一列(同一 commit)。
⚠️ commit 訊息:標題用 [feat] 或 [fix] 前綴,寫入 $TEMP/msg.txt 後 git commit -F;⛔ 不加 Co-Authored-By / Claude-Session 署名(使用者 2026-11-09 規則)。
沒有新素材就只回報、不空 commit。回報處理了哪個批次、產出哪些筆記、哪些檔讀不了、改名結果。(session-only 每日排程,30 天後自動到期,到期前請依 SCHEDULES.md 重建;完整 prompt 備份在 SCHEDULES.md 第 6 節。)
```

---

## 變更歷程

| 日期 | 事件 |
|---|---|
| 2027-01-02(排程 A 巡檢;含 01-01 巡檢收尾) | A:01-02 新片 10 部:Agent 煉金術士 2(翁家翌、微軟 AI CEO 15 預測,皆新篇)、橘鸦Juya 1(併入週報 §14)、Why QQ 2(Gemini 4 增補、Grok 5 併入 Mia Grok 5 筆記)、Mia 2(Grok 5 併入、2027 預言新篇)、IT咖啡馆 1(GitHub 2026 年度盤點)、YAHA 1(LLM 入門課新篇)。略過 1:`pIzuhCFCnrg`(Alchemist 軒轅劍3 HD-2D 展示,Whisper 0 段、無人聲旁白)。01-01 巡檢 5 篇(Why QQ 1、YAHA 1、Mia 3)一併補上 README/索引。存量 0。轉錄:無字幕者用 Whisper large-v3-turbo。Gary Chen、美投君、Caleb、小Lin、白白、Redknot、Nick、轩辕 無可處理新片。`new/` 收件匣無新素材。 |
| 2026-12-30(排程 A 巡檢,補跑 + 收件人工觸發) | 新片 6 部(橘鸦 Juya 1、Mia 3、Why QQ 1、YAHA 1)全數整理:Juya 併入週報 §13(8-K 原文核實);Why QQ 新篇(AI 職業衝擊,career/ai-transition);Mia 三篇新篇(Grok 蒸餾/Gemini 4 權重、照片定位隱私、AI 失憶);YAHA 新篇(Antigravity 遷移指南,官方文件核實,標出 `agy plugin import` 只支援 Claude/Gemini)。跳過/未處理:無。存量 0。另:氪學家 `ir0gf7lutg4`(Opus 5.6 + Blender,非 14 清單頻道)為使用者貼連結手動整理。IT咖啡馆、Gary Chen、美投君、Caleb、小Lin、白白、Redknot、Nick、轩辕、Alchemist 無新片。 |
| 2026-12-27(排程 A 巡檢) | 處理 9 支(Gary 1、Why QQ 1、YAHA 1、Nick 1、Redknot 1、橘鴉 1、Mia 3),新篇 5(Gary、Why QQ、YAHA、Mia 2),其餘增補,存量 0;IT咖啡馆、美投君、Caleb、小Lin、白白、轩辕、煉金術士無可處理新片;清單內僅剩先前已記的會員限定與非知識內容 |
| 2026-12-30(排程 A 巡檢,手動執行) | A:14 來源掃描,新片 7 部,全數處理:Nick 美股咖啡館 1(Costco 10000%?實為 PriceSmart,⚠️非投資建議)、Agent 煉金術士 1(AI 時代先大睡還是先開工)、Why QQ 1(Claude Code 自驗收 22 條鐵律)、Mia 码上 AI 3(索尼相機鎖定功能、四 AI 打德州撲克、AI 日報 12-29);橘鸦Juya 增補 1(12-29 段併入週報第 12 節)。略過:無。存量 0。轉錄:Juya 與三部 Mia 用 Whisper。
| 2026-12-29(排程 A 巡檢,手動執行) | A:14 來源掃描,新片 8 部。新處理 7 篇(含 Opus 5.6 那支音訊以 ejs:github 手動下載後轉錄):Why QQ 1(零引擎手寫 4K60 遊戲與本地 Qwen 移植)、Agent 煉金術士 1(不會寫遊戲的武俠像素遊戲)、Mia 3(AI 主播 Neuro 演唱會、AI 漫畫《傘葬》、Opus 5.6 設計 CPU 快 5 倍)、轩辕的编程宇宙 1(為什麼 LLM 連原樣輸出都會失敗)、橘鸦Juya 增補 1(12-28 段併入週報第 11 節)。略過:無。存量 0。注意:橘鸦 12-28 影片的 frames 403,未補截圖。
| 2026-12-28(排程 A 巡檢,手動執行) | A:14 來源掃描,新片 19 部。新處理 7 篇:Why QQ 1(AI 寫的程式與全綠測試)、小Lin说 1(一口氣了解 2026 全球經濟,新分類 investing/macro)、Agent 煉金術士 1(人人用 AI 交出漂亮作品)、美投讲美股 1(2026 年投資複盤)、Mia 3(建築師被 Opus 5.6 換掉、四 AI 搶答、公司強制用 AI 與用量計數器);增補 1(橘鸦Juya 週報 12-27 段)。略過:會員限定 `Sq1i5HPW3VQ` `4LUtbEsNA3Y`(Gary);非知識或既有略過 `L39IZQ99KxE`(Why QQ 遊戲預告)、`5hneifDv_z0`(白白)、`oQC6U8v00EE`(Redknot 開箱)、`onOT4mmJ17M` `0PmaZM2d1Qg` `36p9xfanAB8` `KooNvc6HjP4` `jGCv-sPjVUU`(轩辕);`6uaXCW4s_30`(Alchemist 軒轅劍 AI 重製實機,Whisper 0 段、無人聲旁白)。存量 0。使用者確認:台積電 2330、美光 MU 寫入別名表。
| 2026-12-26(排程 A、B 巡檢) | A:處理 7 支(Why QQ 1、橘鴉 1、Mia 3、YAHA 1、白白 1),新篇 2(Why QQ 1、Mia 1),其餘增補,存量 0;IT咖啡馆第 143 期 `sc-jtlUkm-8` 首播後補做完成(新篇 `github-weekly/issue-143.md`;首播中抓的逐字稿缺前段,播完需重抓);略過:Gary `Sq1i5HPW3VQ` `4LUtbEsNA3Y`、轩辕 `onOT4mmJ17M` `0PmaZM2d1Qg` `36p9xfanAB8` `KooNvc6HjP4` `jGCv-sPjVUU`(會員限定)、Why QQ `L39IZQ99KxE`(遊戲預告)、白白 `5hneifDv_z0`(無新內容)、Redknot `oQC6U8v00EE`(開箱)、Mia `joyqqbQC45Y`(先前已列略過)。B:收件匣無新素材 |
| 2026-12-25(排程 A、B 巡檢) | A:處理 7 支(Why QQ 1、橘鴉 1、Agent 煉金術士 2、Mia 3),新篇 2(皆 Mia),其餘增補,存量 0;略過:Gary `Sq1i5HPW3VQ` `4LUtbEsNA3Y`、轩辕 `onOT4mmJ17M` `0PmaZM2d1Qg` `36p9xfanAB8` `KooNvc6HjP4` `jGCv-sPjVUU`(會員限定)、Why QQ `L39IZQ99KxE`(遊戲預告)、白白 `5hneifDv_z0`(無新內容)、Redknot `oQC6U8v00EE`(開箱)、Mia `joyqqbQC45Y`(先前已列略過)。B:收件匣無新素材 |
| 2026-12-24(排程 A、B 巡檢) | A:處理 17 支(Why QQ 1、Agent 煉金術士 2、YAHA 1、橘鴉 1、小Lin 1、Mia 6、Redknot 5),存量 0;略過:Gary `Sq1i5HPW3VQ` `4LUtbEsNA3Y`、轩辕 `onOT4mmJ17M` `0PmaZM2d1Qg` `36p9xfanAB8` `KooNvc6HjP4` `jGCv-sPjVUU`(會員限定)、Why QQ `L39IZQ99KxE`(遊戲預告)、白白 `5hneifDv_z0`(無新內容)、Redknot `oQC6U8v00EE`(開箱)。B:收件匣無新素材 |
| 2026-12-23(存量清完) | 133 支順延存量全部處理完畢(最後一批白白说大模型 15 支:新篇 2、增補 11),目前存量 0;略過清單見第 5 節 |
| 2026-12-23(改規則) | 使用者要求取消篇數與 Whisper 上限、清空順延存量;排程 A 重建(舊 `a8038a64` 刪除,新 `bc9ec354`);133 支存量開始分批處理 |
| 2026-12-23(排程 A、B 巡檢) | A:Opus 5.6/Sonnet 5.6 新篇 1、Claude Code 2.1.339 增補 1,Whisper 1 支;核心三來源無可處理新片。B:收件匣無新素材 |
| 2026-12-22(重建排程) | 使用者要求「請幫我重建排程」:依第 5、6 節 prompt 重建 A `a8038a64`(07:03)、B `5dee461d`(08:37),刪 `a11806ae`、`81f38f25`;到期約 2027-01-21。A、B 今日皆已跑過,不另補檢 |
| 2026-12-22(排程 A 巡檢) | Agent 煉金術士 1 篇新篇(Anthropic 封鎖預訓練研究)、Why QQ 1 篇新篇(Rust/Rattle/Zero 72 回合);核心三來源無可處理新片;Whisper 0 支;新存量 Nick、Mia、橘鴉 |
| 2026-12-21(排程 A 巡檢) | 美投君 1 篇新篇(AI 變現核實版,Whisper 1 支);Why QQ TinkerBench 1 篇新篇;Agent 煉金術士 KartSim PPO 1 篇新篇;排程 12-21 07:03 前剛重建 |
| 2026-12-21(重建排程) | 使用者要求「重建排程」:A `a11806ae`(07:03)、B `81f38f25`(08:37),刪 `d497b341`、`d826b006`;到期約 2027-01-20。今日兩排程尚未觸發,不另補檢 |
| 2026-12-20(排程 A 巡檢) | 核心三來源:Gary 1 支增補;Why QQ 1 篇新篇;橘鴉 12/15–12/19 週報 1 篇;Whisper 0 支;YAHA 1 支、Mia 2 支新片順延 |
| 2026-12-19(重建排程) | 使用者要求「重建 CronList」:依第 5、6 節 prompt 重建 A `d497b341`(07:03)、B `d826b006`(08:37),刪 `409557e0`、`ec110053`;prompt 內到期天數改為 30 天;到期約 2027-01-18。A、B 今日皆已跑過,不另補檢 |
| 2026-12-19(排程 A 巡檢) | IT咖啡馆 142 期、Why QQ、Mia 各 1 篇新篇;Caleb 併入 RSI 筆記;使用者連結另出 Sim-to-Real 新篇、Freehand 增補 |
| 2026-12-18(排程 A 巡檢) | 核心三來源無獨立新片以外:Gary 1 篇新篇;Why QQ 1 篇新篇;Agent 煉金術士 + Mia 併入 Lauren Tan 既有筆記;Whisper 1 支(Mia);Mia 2 支新片順延 |
| 2026-12-17(排程 A 巡檢) | 核心三來源無獨立新篇(Gary Skydive 與 Agent 煉金術士、Mia 合寫 1 篇);Agent 煉金術士、Why QQ 各 1 篇新篇;Whisper 1 支(Mia);Mia 3 支新片、YAHA 1 支順延 |
| 2026-12-16(排程 A 巡檢) | 核心三來源無新片;Why QQ、Agent 煉金術士、Caleb 各 1 篇新篇;Whisper 0 支;Mia 3 支新片順延 |
| 2026-12-15(排程 A 巡檢) | 核心三來源無可處理新片(Gary 1 支會員限定);Why QQ、小Lin说 各 1 篇新篇;Juya 12/10–12/14 週報 1 篇;Whisper 0 支 |
| 2026-12-14(排程 A 巡檢) | IT咖啡馆、Gary Chen 無新片;美投君 1 篇新篇(Whisper);Why QQ 併入 Nano Banana 3 筆記 §6;Agent 煉金術士 1 篇新篇(Housel);Mia 1 篇新篇(12/13 日報,Whisper);Whisper 2 支;順延 8 支 |
| 2026-12-13(排程 A 巡檢) | 美投君無新片;IT咖啡馆 141 期新篇(Whisper);Gary Chen 2 支入庫(Astra 6.3 與 Why QQ、Mia 合寫新篇;Grok Bot 併入既有筆記 §九),2 支會員限定跳過;Why QQ、Mia 各 1 併入 Astra 篇;Whisper 2 支(IT咖啡馆、Mia);順延 6 支 |
| 2026-12-13(重建排程) | 使用者要求「rebuild cronlist」:刪 `9f590117`、`3c0706b3`,依第 5、6 節 prompt 原文重建 A `409557e0`(07:03)、B `ec110053`(08:37);到期約 2027-01-12(30 天)。A、B 皆於 12/12 跑過,今日照常觸發,不另補檢 |
| 2026-12-12(排程 A 巡檢) | 核心三來源無新片;Why QQ 1 篇新篇(Sakana AutoSim,讀論文全文與 repo);Agent 煉金術士兩支皆增補既有筆記(Altman 智力上限併困惑度量尺 §7、Nano Banana 3 Live2D 併 §5);Whisper 0 支;順延 6 支 |
| 2026-12-11(排程 A 巡檢) | 核心三來源無新片;Why QQ 1 篇新篇(Cactus Mirage,讀官方文、模型卡與 repo);Agent 煉金術士併入 Muse 筆記 §8(台灣上線、設定、定價核實);Mia 1 篇新篇(推理 12 倍,Whisper 1 支,讀 YC 原片與官方價格);順延 6 支 |
| 2026-12-11(使用者要求,非排程) | 處理 12/10 條目的順延新片共 11 支、新篇 5 篇:YAHA Google Flow、Juya 12/1–12/8 週報(七支)、Nick Caterpillar、Mia 困惑度量尺、Mia 12/9 日報;Whisper 2 支(皆 Mia);每篇皆派人讀一手來源核實 |
| 2026-12-10(排程 A 巡檢) | Gary Chen 1 篇(併入黎曼筆記 §八,含 8.1 事件核對、8.2 Steerability 評註);Why QQ + Caleb 併入格密碼筆記 §4(Whisper 1 支);Juya 1 篇新篇(Nano Banana 3,讀官方部落格與模型卡);共 Whisper 1 支 |
| 2026-12-09(排程 A 巡檢) | 核心三來源無新片;B 組 2 篇:Why QQ × Agent 煉金術士合併 1 篇(黃仁勳聽證會:四站、Megaspeed、走私與租算力新規,派人核實 8-K/DOJ/逐字稿,標出辭呈日期與原因出處、基隆人數、新規生效日未能核實)、Why QQ 1 篇(微軟 Freehand,讀論文全文與 repo,更正 11 基準=5 基準×模型、50 行/3 秒機制舉例找不到);Whisper 0 支 |
| 2026-12-08(排程 A 巡檢) | 核心三來源無新片;B 組 2 篇:Agent 煉金術士(NVIDIA Kyber Galaxy 太空 GPU,核實 FCC 里程碑,標出台上口述數字未能核實)、Why QQ(Axel Labs 單機 4090 跑 DeepSeek 748B,補 128K 首字 196.9 秒)。Whisper 0 支,其餘順延。 |
| 2026-12-07(排程 A 巡檢;排程重建後補檢) | Gary Chen 2 篇(Hermes 自架教學:clone 核實記憶 10 輪/字元上限/Skill 封存/`/goal` 評審;11 個 AI 生活案例逐案核實)、美投君 1 篇(巴菲特悼念篇,Whisper 1 支;更正 1964 年書面價 11.375)、Why QQ 2 篇(格密碼論文 vs 聯合聲明,併橘鴉;代碼驅動繪圖)、Agent 煉金術士 1 篇(增補 Addy Osmani §12);共 7 支、Whisper 1 支;排程於 session 重啟後曾消失,已用 CronCreate 重建(⚠️ 實測有效期 30 天,非原文 7 天)。 |
| 2026-11-30(排程 A 巡檢) | 美投君 1 篇(美股像 2018,Whisper 1 支;重算 S&P 日收盤修正三處數字)、Agent 煉金術士 1 篇(Leopold 167 頁信;信原文未讀)、Why QQ 增補 1 篇(GPT-6.2 降智?);各補回連、README、來源索引;新存量見 §5。 |
| 2026-11-29(排程 A 巡檢) | IT咖啡马 第 140 期 1 篇(Whisper 1 支;核實五個 repo)、Agent 煉金術士 1 篇(T3 Code 多機工作流)、Why QQ 1 篇(RepoClean);各補回連、README、來源索引;新存量見 §5。 |
| 2026-11-28(使用者貼連結) | ADAM LIL `JEQmOjb80A8` 1 篇(Anthropic 工程師 Lydia Hallie 談 Claude Code 新做法;新頻道、無字幕、Whisper 1 支;核實 8/7 自動模式公告 1,053 人實驗與 10/13 工程文 2,500→3 萬,對照官方 best practices;標出「反而更差」官方找不到、原演講未讀);回連 3 篇、README、來源索引。 |
| 2026-11-28(排程 A 巡檢) | Why QQ 1 篇(OpenAI 矩陣乘法指數 9/4,讀 openai/math 與 arXiv 核實,Lean 只證無除法電路);Agent 煉金術士 1 篇(Fable low vs Sonnet max,讀 model-config 與兩篇官方文核實,Artificial Analysis 與員工設定未能核實);Whisper 0 支;IT咖啡马 140 期首播未到,順延。 |
| 2026-11-27(排程 A 巡檢) | Agent 煉金術士 1 篇(TPU 對 GPU 與四種晶片,核實 TPU 論文與 S-1);Why QQ 增補 1 篇(GLM-5.4 併入 Looped Transformer 筆記 §五,核實智譜官方文,GLM-5.4 由「未能核實」改為已核實);Gary Chen 1 篇(Claude Artifact Install as app;核實官方公告,補 Team/Enterprise 預設、外站程式碼可變、計入用量;Felix 合集與 PWA 2015 未能核實) |
| 2026-11-26(排程 A 巡檢) | Caleb Writes Code 1 篇(Looped Transformer,更正影片對正則化實驗的轉述);Agent 煉金術士 1 篇(〈The Commanding Heights〉:Epoch 13 倍/年、TCS、Stripe 買 OpenRouter 核實,文章僅讀前 10 萬字);A 組無新片;Juya、Why QQ、YAHA、Mia 3 支順延;Caleb 1 篇(Looped Transformer,讀 ICLR 2025 論文全文) |
| 2026-11-26(使用者貼連結) | Mia `cgVYAFPk8hU` 1 篇(Karatsuba、FFT 與 OpenAI 低於 n log n;Whisper 1 支;核對 Harvey 筆記、GitHub 預印本、CrocSwap 倉庫、Quanta,修正「省 300 多倍」為約 290);另 Andy Lin Skills 六層級 1 篇 |
| 2026-11-25(排程 A 巡檢) | Gary Chen 1 篇(Meta Muse 新手教學,次級來源核對月費 16→20 美元);Agent 煉金術士 1 篇(Palo Alto 買 Applied Compute,讀 SEC 新聞稿與案例頁,補正 Harvey 成本只對 Sonnet 5);Why QQ、白白、Redknot、Nick、Juya、Mia 3 支新片順延 |
| 2026-11-24(排程 A+B 巡檢) | Agent 煉金術士 + Why QQ 併 1 篇(黎曼猜想 Lean 證明,Why QQ 走 Whisper 1 支,核對 Alpöge 短文與 Lean 聲明);A 組無新片;Juya 近期影片已無字幕、Mia 3 支與 YAHA 1 支新片順延 |
| 2026-11-23(排程 A 巡檢) | 美投君 1 篇(Fed Put 與 AI 需求,Whisper 1 支);Agent 煉金術士 1 篇(Anthropic 上市 424B4,下載 SEC 原文核實);清單外新片順延(Juya、YAHA、Caleb、Mia 4 支) |
| 2026-11-22(新增 Agent 煉金術士) | **使用者提供 `OPAdcgNb4ts` 並要求追蹤該頻道**:加入排程 A(13→14 個來源、B 組十一頻道,channel ID `UCvaNNUtaDbZbHJy3jtK5yhg`,只巡 11-18 之後);已整理該片為新篇;排程 A 由 `0fbd4eba` 重建為 `6072f0fc`(07:03,約 11-29 到期);B 仍為 `96e42976` |
| 2026-11-22(重建) | **使用者要求重建**:舊 A `fbfc7f8d`、B `941b3110` 刪除,依本檔 prompt 原文重建為 A `0fbd4eba`(07:03)、B `96e42976`(08:37),**約 11-29 到期**;gooaye 照舊不建。當日 A、B 皆已跑過,不需補檢。 |
| 2026-11-22(排程 A 巡檢) | IT咖啡馆 1 篇(GitHub 週報第 139 期,clone 讀 Sure、AG-UI、EGM、Auto Ontology README 核實);Whisper 1 支;其餘順延 |
| 2026-11-21(排程 A 巡檢) | Why QQ 1 篇(Gemini 4 Neon harness 之爭,讀模型卡補出 Opus 同表數字);Whisper 1 支;其餘順延 |
| 2026-11-20(排程 A 巡檢) | Why QQ 1 篇(GPT-6.2 翻車:Theo 長信、AA 與 System Card,官方頁讀不到僅二手交叉);Whisper 0 支;其餘順延 |
| 2026-11-19(排程 A 巡檢) | Gary Chen 1 篇(CI/CD 新手篇,核實 GitHub Actions 與 Render 預設部署行為、LLM-as-a-judge 論文)、YAHA學堂 1 篇增補(Modern Web Guidance 13 次實測,讀官方 repo 核實);Whisper 0 支;其餘順延 |
| 2026-11-18(排程 A 巡檢) | Why QQ 1 篇(黃仁勳離任後的英偉達,核實 SEC Q2/Q3 申報,補 11/17 第三季財報)、橘鸦Juya 週報 1 篇(11/12–11/17 七條官方原文核實);Whisper 0 支;IT咖啡馆、Gary、美投君無新片,其餘順延 |
| 2026-11-18(使用者貼連結) | Mia 1 篇(AI 補幀動畫,核實 RIFE 論文與 Practical-RIFE repo、動畫補幀 CVPR 2021、東映事件;Whisper 1 支) |
| 2026-11-17(排程 A 巡檢) | Why QQ 1 篇(增補 RSI 筆記 §十三,核實 METR 1.9 倍/CI、Anthropic 26%,Forecasting Research Institute 綜述與 Dwarkesh 情景未能核實);Whisper 0 支;其餘頻道無新增、存量順延 |
| 2026-11-16(排程 A 巡檢) | 美投君(黃仁勳離職後的英偉達)1 篇、Why QQ(AI 寫代碼脆弱代碼庫)1 篇;Whisper 1 支;IT咖啡馆、Gary 無新片;其餘順延記入存量。排程 A/B 已重建為 `fbfc7f8d`/`941b3110`(約 11-23 到期)。 |
| 2026-11-16(排程重建) | 排程 A 重建為 `fbfc7f8d`(07:03)、排程 B 重建為 `941b3110`(08:37),約 11-23 到期;舊 A `08f81044` 已刪、舊 B 已過期。stored prompt 全部移除 Co-Authored-By / Claude-Session 署名段,改為「不加署名、[feat]/[fix] 標題、`git commit -F`」。另:使用者補 Obsidian 兩種知識庫架構(AgentCrew 與 kepano)的筆記與 artifact。 |
| 2026-11-15(排程 A 巡檢) | IT咖啡馆第 138 期 1 篇、Gary Chen(LLM 底層邏輯,Karpathy 導讀)1 篇、Why QQ(Modern Web Guidance)1 篇;美投君無新片;Whisper 1 支;YAHA、Juya、Mia 順延記入存量。⚠️ 排程 A/B 今天到期,須依本檔重建並刪掉 prompt 內的署名段(使用者 11-09 規則:commit 不加署名)。 |
| 2026-11-14(排程 A 巡檢) | Why QQ(Fable 5.2 提示指南)1 篇;Gary 新片為會員限定跳過;Whisper 0;其餘順延記入存量 |
| 2026-11-13(排程 A 巡檢) | Why QQ(Fable 5.2 三行提示詞做遊戲)1 篇;核心三源無新片;Whisper 0;其餘新片順延記入存量 |
| 2026-11-12(排程 A 巡檢) | Gary Chen(Claude 做夢與記憶)1 篇、Why QQ(Claude Code 不要再問存密碼)1 篇新筆記;另使用者提供西索 Celso 談判業務力 1 篇;IT咖啡馆、美投君無新片、Whisper 0 支。B 組其餘(Mia 四支新片、Caleb、YAHA、白白)順延。commit 不加署名。排程 A/B 仍須在約 11-15 前依本檔重建並刪掉 prompt 內的署名段。 |
| 2026-11-11(排程 A 巡檢) | Why QQ(Fable 5.2 的 1000 個 Agent 實驗)1 篇新筆記、橘鸦Juya 11/05–11/10 週報 1 篇(首篇 Juya 筆記);核心三源無新片、Whisper 0 支。commit 不加署名。排程 A/B 仍須在約 11-15 前依本檔重建並刪掉 prompt 內的署名段。 |
| 2026-11-10(排程 A 巡檢) | Why QQ(Git 給 AI Agent 的四條路線)、Mia(AI 老板 Luna)各 1 篇新筆記;使用者提供 Jerry_AI Shorts(併入 grep-vs-vector §7.8)與 AI 策略室 MiniMax H3(新篇)。B 組上限 2–3 篇,橘鸦Juya 週報因自動字幕 429 且需逐條核實順延。commit 不加署名。排程 A/B 仍須在約 11-15 前依本檔重建並刪掉 prompt 內的署名段。 |
| 2026-11-09(排程 A 巡檢) | 美投君、Why QQ、Mia 各 1 篇新筆記(見第 5 節存量清單頂端);另整理使用者提供的 P & H 影片。commit 不加署名 trailer(使用者 2026-11-09 新規則,見 `.claude/rules/python-coding.md`);重建排程時刪除 prompt 內的 Co-Authored-By / Claude-Session 段。 |
| 2026-11-08(新增 Mia 码上 AI) | **使用者提供 `GvlftOu2uNA`(量化 Q4/Q8)並要求把該頻道加入排程 A,且之後科普型內容都要「延伸得完整」以便日後查詢。** 排程 A 由 12 → **13 來源**(B 組十頻道);Mia 無字幕走 Whisper、只巡 2026-11-05 之後新片;prompt 新增「科普頻道延伸規則」。首篇筆記 `llm-quantization-q4-q8-gguf-qat-explained-mia.md`(延伸 Gemma 3/4 QAT 官方部落格、llama.cpp 原始碼、PyTorch QAT、PrismML 模型卡、NVFP4、18 篇論文摘要,附 numpy 玩具實驗 `research/quantization-toy/`)。排程 A 由 `bf3e6578` 刪除重建為 `08f81044`(07:03),到期日重設為約 11-15;B `760910d8` 不動。 |
| 2026-11-08(排程 A 首次執行) | **12 來源總巡檢**:IT咖啡馆 GitHub Weekly 第 137 期 ✅ 新篇 issue-137(Whisper large-v3-turbo 不帶詞表轉錄 292 段;五個專案以 GitHub API、README 與 agent-browser.dev 文件頁核實,標 Super Agent 原型部分設計未實作、Claude SEO 作者 Skool 導流);Gary Chen `MzklWMQ87Yw`(Rieseberg 更有野心用 AI)✅ 併入 ai-productivity/more-ambitious-with-models-altitude-depth-range-rieseberg.md §八(核實:Altman 引文是 Gary 加的、12 萬顆恆星與 500 萬瀏覽未能核實);Why QQ `C2EzJjVpHpw`(OpenAI 948 個 Linux LPE 流水線)✅ 新篇 ai-safety/openai-linux-kernel-948-lpe-agent-pipeline-why-qq.md(OpenAI 原文 403,以兩份二手整理交叉核對,103 技術消融數字未能核實)。美投君無新片;Gary 會員限定 `ftEBJkNNsRk`、`OtxkHfjWeaU`、Nick `Uo9m4fkdkFs` 照舊永久跳過。**順延存量:** Caleb `IfiTVZS-dhk`(AI 基礎設施信用危機?,11-07)、YAHA `-7Y4E5qihaY`、`LtN0pAsmgjc`、白白 `iHmRszlT_WY`、Nick `dZ4skQnxewo`;橘鸦Juya 近 8 支(`r9lFf4d6JJY` 11/07、`aZ4ISFax7z8` 11/06、`UoLqNKs0_n0`、`8z3VXP_97Qg` 11/04、`SQfZgN-e2DI` 11/03、`Ir7OExbKsuc`、`Gx-P6B1JhdE` 11/01、`cwJTwCj6IJc`)尚未整理,計畫以週報式併筆記,B 組每次上限 2–3 篇、依序消化。 |
| 2026-11-08(十支影片基準) | **使用者要求 profile 10 部影片;SenseVoice 比較好就換回去。** 結果(官方字幕為參考,10 支 × 約 260 秒,Why QQ / 小Lin说 / Nick / Gary Chen):整體 CER turbo 不帶詞表 **5.81%** < turbo 帶詞表 6.87% < SenseVoice 7.28%;純普通話 6 支 SenseVoice 3.84% 與 turbo 4.13% 打平且快 8.6 倍,中英夾雜 4 支 turbo 7.94% 明顯優於 SenseVoice 11.65%。**決定:不換回 SenseVoice,維持固定 turbo。詞表(`--prompt`)改為預設不帶**,只在讀稿發現不通順時用新加的 `--clip 起-迄` 定點重轉;`avg_logprob` 分佈太窄(最低 -0.68)無法自動偵測不通順。排程 A/B 的 prompt 同步改寫並重建為 A `bf3e6578`(07:03)、B `760910d8`(08:37),**新到期日約 11-15**(舊 `de94b8cd`、`32307a01` 已刪)。詳見基準筆記「增補二」 |
| 2026-11-08(語音轉文字基準) | **使用者提供有字幕的影片 `fA7gNVUkkc8`(码农高天,6 分鐘)要求比較 large-v3-turbo vs SenseVoice-Small**。重大發現:`whisper_transcribe.py` 原本的 `no_repeat_ngram_size=3` 讓 turbo 中文 CER 由約 4% 變 8%(重複詞被迫換字:調查報告→調察/談查、員工→員功),**已從腳本移除**(所有舊配方中的 `no_repeat_ngram_size=3` 一律作廢)。修正後 turbo 與 SenseVoice 準確度相當(約 4%,參考為人工裁定、不確定度約 ±1.5 點),SenseVoice 約快 5 倍但專有名詞(幣安、web3)弱;詞表提示效果在不確定度內。⚠️ 該片只有 YouTube 自動字幕且其「原文」軌是英文翻譯,不能直接當中文參考。詳見 `knowledge/technology/dev-tools/whisper-cpp-vs-faster-whisper-benchmark.md` 增補節 |
| 2026-11-08(延展) | **使用者要求「cron 幫我延展」**:排程 7 天自動到期無法延長,只能刪除重建以重設到期日。A 總巡檢 `2e61f6b6`→`de94b8cd`(07:03)、B 收件匣 `be0aa192`→`32307a01`(08:37),**新到期日約 11-15**;prompt 沿用最新版(A 補上語音轉錄呼叫腳本與自動字幕說明)。⚠️ session 一關就消失,新 session 要先 `CronList` 檢查並依本檔重建 |
| 2026-11-08(語音轉文字統一入口) | **使用者決定**:語音轉文字做成單一 script,固定 `large-v3-turbo`,我與其他 LLM / subagent / 排程都呼叫它。`scripts/media/whisper_transcribe.py` 重寫:固定模型(移除 `--model`)、`--prompt`/`--prompt-file` 詞表、輸入可直接給 YouTube ID 或網址(自動下載音訊並清暫存)、輸出 `[m:ss]` 與 `transcript_tools.py find` 相容、結尾 `segments N`、幻覺迴圈偵測。第 1/2/4/5/6 節與 CLAUDE.md 加規則「一律呼叫此腳本」;收件匣排程重建(見該節)。以 AlgxsQlXrzg(70 秒)實測通過,35 segments |
| 2026-11-08(新增頻道) | **新增巡檢頻道:橘鸦Juya**(`UCIDll3SRcbHwwcXbrwvBZNw` / @imjuya,使用者要求固定追蹤,先撈近兩周):每日 AI 早報短影片。排程 A 改為 12 個來源並重建(`66762e2b` 刪除,新 job `de94b8cd`,約 11-15 到期)。處理策略:同週早報併成週報式筆記、新聞逐條對官方來源核實,不逐日一篇。近兩周(10/25–11/07)14 支:`AlgxsQlXrzg` `QW388hqEvB4` `S4vWj1RLHpc` `ib0XULK0p90` `u3V7VKX_7dQ` `YgMeqrQgtA0` `cwJTwCj6IJc` `Gx-P6B1JhdE` `Ir7OExbKsuc` `SQfZgN-e2DI` `8z3VXP_97Qg` `UoLqNKs0_n0` `aZ4ISFax7z8` `r9lFf4d6JJY` |
| 2026-11-08(收件匣首批) | **`new/ai-guide/` 整批處理完成**(手動;排程 B 尚未首次觸發):28 PDF + 2 zip → 新建 15 篇、增補 2 篇、嵌入原稿圖表 67 張,資料夾改名 `done-ai-guide`;帳本見 `INBOX-LOG.md`。流程驗證:6 個 Sonnet 子 agent 分群(AI 概念/ML 演算法/ML 專案+雲端/DA+AI 專案含原始碼實跑/職涯路線/DA 路線+資源),主 session 統一驗收(Mermaid lint 0 問題、67 張圖連結全存在)、更新 README 與索引後單一 commit |
| 2026-11-07(圖片規則修正) | **使用者修正**:不要把整頁文字投影片轉成一張大圖(文字不可複製、沒意義)。改為筆記=**可複製文字 + 延伸閱讀 + 原稿已有的精美圖表**。`extract_images.py` 新增 `text`(取可複製文字)、`figures`(列內嵌圖並標頭像/logo/重複)、`crop`(從無文字層輪播頁裁出圖表區塊),`embedded` 自動略過重複/過小圖;`pages` 整頁渲染僅限整頁就是圖表者。盤點 28 個 PDF:約 11 個是無文字層輪播(逐頁一張圖,需看圖轉寫),其餘有文字層(最多 20 萬字)且含 400×400 頭像等需略過的圖。收件匣排程再重建(新 id `32307a01`)。 |
| 2026-11-07(收件匣圖片規則) | **使用者要求**:素材裡的圖片一定要閱讀並給出相關資訊,且**一定要附進 Markdown**。新增 `scripts/media/extract_images.py`(scan/pages/embedded/shrink,輸出寬 ≤1100px、≤220KB 的 JPEG/PNG 到筆記同層 `assets/<slug>/`);收件匣 prompt 加看圖與嵌圖步驟,並把「素材不進版控」改為「原檔不進版控、壓縮後配圖可進」;收件匣排程已重建為 `32307a01`(舊 `66c28dfa`、`1fda5ef7`、`bf0936ec` 已刪)。 |
| 2026-11-07(合併重建) | **使用者要求**:①排程 1/2/4 併入 5,合為 A「YouTube 來源總巡檢」`de94b8cd`(07:03,查 11 個來源;gooaye 仍停用);②`new/` 收件匣重建為 B `bf0936ec`(08:37),規則改為**一個子資料夾=一批=一個 task**,整批處理、依內容分門別類、先比對既有筆記能合併就增補,來源註明批次,並新增 `INBOX-LOG.md` 帳本供回溯;③舊巡檢 `c830c233` 刪除。起因:發現 11-04 到期後只剩巡檢一個排程,`new/ai-guide/`(30 個檔、48 MB)無人處理。 |
| 2026-11-08(巡檢) | 巡檢併入 1 篇(Whisper 1 支):**YAHA學堂** `8tmDJ9ZuFc8` → 增補 Grok Bot 筆記 §8;新存量 YAHA 2、白白 1、Nick 1(見第 5 節)。同日 Haiku 批次審閱 47 篇完成(`deepseek-v4-engineering` 因 Haiku 拒答待處理);`transcript_tools.py` 取代 `約 X:XX` 時間 |
| 2026-11-06(巡檢) | **存量清空**(使用者:「各個頻道沒有歸檔的都要完成」):八頻道 67 支存量 + 新片 Why QQ `CghXuvlAhD0`、白白 `nuEYDFfDnOI` 全部整理,新建 30 篇(含使用者提供的 LLM-SLM-LRM-VLM 資訊圖)、追加既有筆記約 20 篇(含新中類 career/ai-transition、career/creator-business、technology/hardware)。方法:字幕遇 HTTP 429 全面改 Whisper(faster-whisper large-v3-turbo/int8(+initial_prompt 放標題、說明欄、專有名詞詞表;2026-11-08 起改用,small 僅當備援;純中文口播可改 SenseVoice-Small,見 CLAUDE.md)),subagent 分頻道寫筆記、主 session 統一 README/索引/commit。巡檢 cron 的 prompt 本身未變更,**`c830c233` 約 2026-11-10 到期須重建**。 |
| 2026-11-05(巡檢) | 巡檢產出 1 新篇(零 Whisper):**Why QQ** `B7I0HBXbty8` → 新篇 llm-internals/architecture/tokenizer-tax-chinese-vs-english-token-cost.md(CLEAR 數字對照二手整理、tiktoken 實測 13;Token Bench 與蒙古語數字未能核實)。新存量:**白白说大模型** `nuEYDFfDnOI`(MCP / Skill / 本地 Tools 區別,14.5 分,無字幕需 Whisper;動筆前先 grep 既有 MCP/Skill 筆記)。Caleb `77hHgDkbtLI` 本輪未重試(留待下輪)。 |
| 2026-11-04(巡檢) | 巡檢併入 1 篇(零 Whisper):**Why QQ** `038BebtLg1U` → 增補 deepseek-super-agent-router-walker-xuanyuan §7。Caleb `77hHgDkbtLI` auto-subs 429 順延。 |
| 2026-11-03(巡檢) | 巡檢產出 1 新篇(零 Whisper):**Why QQ** `kpvZVBwQGlI` → ai-agents/applications/pixelfx-code-pixel-effects-agent-render-feedback-loop(已 clone patch-gg/pixelfx 核實)。其餘清單外 id 皆為已知存量。 |
| 2026-11-03 | **新增巡檢頻道:轩辕的编程宇宙**(`UCLkwRNY9Ck9-d1ulZYHsl-Q` / @xuanyuancoding,使用者要求固定追蹤;無字幕需 Whisper)。巡檢 prompt 由七個頻道改八個,cron 重建為 `c830c233`(舊 `d7df861d` 刪除)。同日產出首篇:`jLeYfSBXG_E` → ai-agents/autonomy/deepseek-super-agent-router-walker-xuanyuan.md(讀 dsh-superagent-prototype:影片的 Router/Walker/Watchdog 與 repo 的 orchestrator/worker 不一致,Watchdog 與雲端+本機 Daemon 分離 repo 未實作)。存量見第 5 節 |
| 2026-11-02 | 巡檢產出 2 新篇(零 Whisper):**Why QQ** `TbeJwwp-YE4` → Fowler〈LLM Voice〉;**Nick 美股咖啡館** `FOmXeN_KQ6s` → Google/Amazon 財報大跌。另:美投君 `U6DV0MzMBJs`(個人 Agent 大戰,Whisper)→ equity-research/personal-agent-muse-meta-google-race |
| 2026-11-01 | 巡檢產出 1 新篇(增補,零 Whisper):**Why QQ** `bs0IXxThe3o` → 併入 ai-industry/ai-subscription-api-equivalent-value-semianalysis §9(AI 訂閱怎麼選,對照 Anthropic 官方價格頁)|
| 2026-10-31 | 巡檢產出 1 新篇(零 Whisper):**Why QQ** `Rfd6CzX7HLQ` → ub-mode 質量門禁(clone unclebob/ub-mode、crapper、dryer、mutator、uml-viewer 核實) |
| 2026-10-31 | 使用者傳連結(非巡檢):Felix Rieseberg 部落格 → ai-productivity/more-ambitious-with-models-altitude-depth-range-rieseberg |
| 2026-10-30 | 巡檢第二輪產出 2 新篇(1 支 Whisper):**Why QQ** `M6sOWI1QLEc` → Lauren Tan 驗證與抽檢;**白白说大模型** `msrADZcUS60` → Agent 記憶八策略 |
| 2026-10-30 | 巡檢產出 3 新篇(零 Whisper):**Why QQ** `uFaDKby_Wzs` → Tailworm 與 AI 代理網路邊界;**YAHA學堂** `pWJJRM38TMQ` → AI 為什麼會幻覺;**Nick 美股咖啡館** `R1oLllxY7IQ` → 巴西大選暴跌與 SoFi Q3(標明作者持有、IB 推廣)。無新存量。 |
| 2026-10-30 | 使用者傳連結(非巡檢):Agent开发教程 `-5mwnyjP5Jo` → AI Agent 入門課五要素與知識庫(無字幕,Whisper;標註公眾號引流) |
| 2026-10-30 | Gary Chen 新增 1 篇:`YM-6-QhGHgI` → 從零搞懂 RAG(官方 zh-TW 字幕;標明 Skool 與付費實戰營推廣、不轉述付費內容)。`ftEBJkNNsRk` 為會員限定,永久跳過。 |
| 2026-10-28(重建) | **使用者要求「重建一下」**:10-24 建的五個排程(`f7452ef1`/`919a6a5e`/`3006f305`/`ade62da6`/`a412e0d2`)全刪,依本檔 prompt 原文重建為 `f1cb9681`/`44aadf36`/`90610a0e`/`d7df861d`/`ce69a81b`,**約 11-04 到期**;gooaye 照舊不建。當日五個排程皆已跑過,不需補檢。 |
| 2026-10-28 | 巡檢產出 1 新篇 + 1 增補(零 Whisper):**Why QQ** `0hIA9sJg4CA` → Anthropic S-1 三張表與 Agent 單位成本;**Caleb Writes Code** `bi2np7qc3Lw` → 併入 Kimi K3.1 Pro 筆記 §十。新存量:白白说大模型 `wTO77RICB1U`。 |
| 2026-10-27 | 巡檢產出 1 新篇(零 Whisper):**Why QQ** `b9fvVzHgMbw` → gpu-unlock-ada 解開 Tensor 半速鎖(clone repo 核實,補功耗與量化 MoE 無加速)。無新存量。 |
| 2026-10-26 | 巡檢產出 2 新篇(零 Whisper):**Why QQ** `IBpVGtty3iU` → UE 5.8 官方 MCP 用 Claude 做遊戲的真實水位(對照 Epic README 與 Puget 原文);**YAHA學堂** `QQqUj0ZB2Ro` → VHS 終端錄屏腳本(clone repo 核實)。無新存量。 |
| 2026-10-25 | 巡檢產出 2 新篇(零 Whisper):**Why QQ** `Mx8I6etcyL0` → Kimi K3.1 Pro 開放權重與驗收方法(讀官方部落格核實,補跑分條件差異);**YAHA學堂** `63_Y_8Cw7_U` → Claude Design 25 技巧與設計規則 Skill(標明整理自 RoboNuggets,補 `/design-sync`)。新存量:白白说大模型 `iy9-ab999VA`。 |
| 2026-10-24(重建) | **使用者要求「排程要重建」**:10-20 建的五個排程(`933e4954`/`fc522f3e`/`327cd9c9`/`0834d5c8`/`8835b076`)全刪,依本檔 prompt 原文重建為 `f7452ef1`/`919a6a5e`/`3006f305`/`ade62da6`/`a412e0d2`,**約 10-31 到期**;gooaye 照舊不建。當日五個排程皆已跑過,不需補檢。 |
| 2026-10-24 | **使用者要求「排程紀錄要 git push 上去保留,方便在不同電腦恢復」**:快速重建流程加第 5 步(重建後記 job id 並立刻 push),新增「在另一台電腦恢復排程」小節(clone、路徑、工具前置、重建);CLAUDE.md 加同一條規則。⚠️ `.claude/scheduled_tasks.lock` 只是本機 session 鎖,不含排程內容。 |
| 2026-10-24 | 巡檢產出 2 新篇(零 Whisper):**Why QQ** `LlQgkvNRS9s` → ChatGPT 廣告栈拆解(讀 OpenAI 工程文原文核實,未能核實項另列);**Caleb Writes Code** `6VmA4x1lh1M` → PHP2Shell 兩個核心 RCE 與禁令洩漏(對照 PHP Foundation,標 Bluehost 業配)。新存量:YAHA學堂 `5gHSazZA2OU`。Nick 美股咖啡館 `Uo9m4fkdkFs` 會員限定,永久跳過。 |
| 2026-10-23 | 巡檢產出 2 新篇(零 Whisper):**Why QQ** `b3aYWkBf7jg` → OpenCode Console 外洩與護欄不對稱(補正 Daybreak 數字口徑);**Caleb Writes Code** `0SVpmARc90o` → 為什麼 RL 這麼難(標 FireCrawl 業配)。新存量:白白说大模型 `W-gdYr3Vj8s`(需 Whisper) |
| 2026-10-22 | 巡檢產出 1 新篇(零 Whisper):**Why QQ** `EVHyF_dhWDo` → Harness² 遞迴 agent harnessing(clone repo + 論文核實,補正 Meta-Harness 非全面落後、經驗庫範圍)。新存量:YAHA學堂 `qZOtyc6gWWI`(自動字幕 429 順延)、白白说大模型 `ydxlle8MNu4`(需 Whisper) |
| 2026-10-21 | 巡檢產出 2 新篇(1 支 Whisper):**Why QQ** `Gg2eGkhspFo` → DeepSeek Search / Fetch API(⚠️ 限流數字影片與官方文件不符,已標註);**Nick 美股咖啡館** `UG_IiOPAWng` → sell put 提前買回換約(標 IB 推薦連結、損益為作者自述)。同日 Gary Chen 新增會員限定 `OtxkHfjWeaU`(跳過) |
| 2026-10-20(重建) | **使用者要求重建,並決定 gooaye 不再更新**:六個舊 job(`bef164f2` `36b385a0` `38a9bdca` `7680d510` `45fba139` `321c3c57`)全刪,依各節 prompt 原文重建五個:GitHub Weekly `933e4954`、Gary Chen `fc522f3e`、美投君 `327cd9c9`、巡檢 `0834d5c8`、`new/` 收件匣 `8835b076`(約 10-27 到期)。⛔ **gooaye 排程停用**(第 3 節與總覽表已標註,重建時跳過);當日各排程皆已跑過,不需補檢 |
| 2026-10-20 | 巡檢產出 1 新篇(無 Whisper):**Why QQ** `-snid-l-rOA` → Claude Code 團隊 code review 七層流水線(✅ 對照 Anthropic 2026-10-15 原文,數字全部吻合;補:原文無誤報率數字,二手報導的「低於 1%」來自 3 月產品上線)。其餘頻道只有已知存量。 |
| 2026-10-19(排程) | 巡檢產出 2 新篇(1 支 Whisper):**Why QQ** `Z-Fy1DghUvI` → pstack(clone 核實:技能 31 個非影片說的二十多個;Claude Code 已有官方安裝方式,非僅社群移植);**YAHA學堂** `6d9s_hmXQX0` → llmfit(clone 核實 Fit 門檻 60/85/98%、效率係數 0.55;補 Mac GPU 可用量低於統一記憶體)。存量:Nick 3、Redknot 3、白白 3、Caleb 1、YAHA 1、小Lin 1。 |
| 2026-10-19 | 巡檢(手動,使用者要求「繼續工作」)產出 3 篇 Nick 美股咖啡館,皆官方 zh-TW 字幕、無 Whisper:`6Nyqv3XZ-ek` → equity-research/insider-buying-signal-five-companies.md(✅ 五家內部人買入全部以 SEC Form 4 核實,補出 CELH 多位董事同期買、SOFI Q1 另買 $1.5M、UBER/GRAB 其他高管同買);`sr3y1-iQ1vI` → equity-research/coreweave-neocloud-debt-stress.md(✅ 10-Q XBRL 核實流動資產/負債、本金到期表、現金、RPO;Gartner 報告與公司債 80 元未核實);`tEjPWVEuu_8` → strategy/not-maximizing-income-social-assets-nick.md(✅ AMD 現金與商譽 XBRL 核實)。Nick 剩 3 支。 |
| 2026-10-18(重建) | 使用者要求重建排程:六個舊 job(`809e26c5` `bff147f8` `456e3a76` `36c4e252` `416002c3` `edb2e64e`)全刪,依各節 prompt 原文重建為 `bef164f2` `36b385a0` `38a9bdca` `7680d510` `45fba139` `321c3c57`,到期日對齊約 10-25。另:使用者貼的美投君 `xu8g7ZhavUc` 已手動整理(該頻道本就在第 4 排程)。 |
| 2026-10-18 | 巡檢產出 3 篇(2 新篇 + 1 增補,1 支 Whisper):**Why QQ** `xqP_4umh55I` → 新篇 Linus 內核補丁 vs GCC AI 政策,✅ 對 Phoronix、GCC 郵件列表公告核實(15 行門檻、測試案例例外、Assisted-by、2027 初復審;Codeberg 358:144、QGIS QEP428),❓ Threadripper 23 倍、Jeff Law 兩成、OpenJDK 零容忍未能核實;**Caleb Writes Code** `WvI90l7c5Zs` → MiMo 筆記 §十二,⚠️ 補正 Kimi k1.5 為 2025-01 非 06、技術報告只稱數千張 GPU 非 10,000+;**YAHA學堂** `Lx22N9R_0As` → 新篇 Claude Code 30 個快捷鍵,逐鍵對照官方文件(多項需全螢幕渲染、macOS Option 需設 Meta、Ctrl+Z 僅 Unix)。Caleb、YAHA 兩支由 fork 子 agent 並行撰寫 |
| 2026-10-17(加頻道) | **使用者要求把 Nick 美股咖啡館(@nick_stockcafe,channel ID `UCjrP2TtSTifuRJ76hW2IW1A`,約 15.6 萬訂閱)加入第 5 排程**:實測最新 5 支都有官方 zh-TW 字幕、不需 Whisper;說明欄固定附 IB / Seeking Alpha 推薦連結與 Excel 估值模型販售,已寫進立場揭露規則。巡檢頻道由 6 個增為 7 個,第 5 排程依新 prompt 重建為 `416002c3`(取代 `ed178581`,約 10-24 到期,比其他五個晚一天) |
| 2026-10-17 | 巡檢產出 2 篇(1 新篇 + 1 增補,0 支 Whisper):**Why QQ** `IDGXr9VFyQw` → 新篇 Rust #164250,⭐ 讀 issue 原文補正「最先宣布 since 1.4 的是 lcnr」「rustbot 先標 P-critical 再改 P-high」,並查得 146 個 open 的 I-unsound;**Redknot-乔红** `se-dLUtIrIo` → 併入先進封裝第八節,🟡 Rubin Ultra 縮版屬 SemiAnalysis 等媒體報導、NVIDIA 未證實 |
| 2026-10-16(到期重建) | **10-09 建的六個排程 7 天到期,依本檔 prompt 全數重建**:GitHub Weekly `809e26c5`、Gary Chen `bff147f8`、gooaye `456e3a76`、美投君 `36c4e252`、巡檢 `ed178581`、`new/` 收件匣 `edb2e64e`。各排程當日最後一次觸發都已跑完,不需補檢;下次到期約 10-23 |
| 2026-10-16 | 巡檢產出 2 篇(1 新篇 + 1 增補,1 支 Whisper):**Why QQ** `fuppI9SkKrs` → 新篇 Anatomy「物體就是解釋」插圖 skill,⭐ clone repo 補正三處(Figure 已不報時間、「不問不開工」只限 Epic、互動是預設非開關);**白白说大模型** `a4IoNavG8jI` → 併入 Skill 實戰 §9,⚠️ 標明內容取材自 2025-11 Anthropic 演講非新動向。另:GitHub Weekly cron 到期,已重建為 `809e26c5` |
| 2026-10-15 | 巡檢產出 2 篇(1 新篇 + 1 增補,0 支 Whisper):**Why QQ** `ta5HOdr_32E` → 新篇 Karpathy 能力漏斗,⭐ 微軟 18.8% / 阿聯酋 73.3% 已核實;⭐ 讀 METR 2026-02 官方部落格補出選擇偏差細節(30–50% 受試者刻意不提交無 AI 任務、估計值可能是下界);a16z 與 OpenAI 企業報告數字未取得原文;Hugging Face 事件引用 RSI §8.6 並陳。**YAHA學堂** `b84VdIprZXA` → Opus 5.5 十三點筆記 §10,⭐ 對 Claude Code memory 文件核實 AGENTS.md 讀取規則(並補 `CLAUDE.local.md` 也會擋掉 AGENTS.md 的坑),更正本筆記原「未能核實」;📌 「編輯舊訊息不失效快取」與官方 append-only 規則相反,已補正。 |
| 2026-10-14 | 巡檢產出 2 篇(1 新篇 + 1 增補,0 支 Whisper):**Why QQ** `RhmzLKU9xvY` → 新篇 Harness Learning,⭐ 讀 arXiv 原文補出影片沒講的模型名:**「35B 老師」是 Qwen3.6-35B-A3B(MoE,每 token 約 3B 啟用)**,頭條對比兩邊條件不對等;26 族 0.528 對 0.501 已對表格核實;RL Proposer 連續改的結果勝過 oracle best-of-80。**Caleb Writes Code** `Z6AxbfCXeX8` → Navier-Stokes 筆記 §10,⭐ 查得 arXiv 9 月 40,363 篇、10-01 起每人每月 2 篇上限;「權力展示」出處為 AHM 10-07 聲明(陶哲軒角色報導不一);⚠️ 「因上限改走 GitHub」屬影片詮釋。白白说 `9qcN-YSezMY` 順延。 |
| 2026-10-13 | 巡檢產出 2 篇增補(1 支 Whisper):**Why QQ** `hLIX_1AyL_Q` → REA 筆記 §8,⭐ 對 CHANGELOG 發現 4.1.0 是 10/6 發布(影片說 10/7)、HN 主帖查詢時 783 分 329 則;provider「失敗原樣回報、不靜默換引擎」與重建義務帳本已對照 docs;139 工具 / 24 provider 未獨立計數。**YAHA學堂** `KyXr6wdgkyE` → GPT-6 Astra 筆記 §13,⭐ OpenAI 主站指南 403,改用開發者文件核對:`configuration_update` 中途換檔只限單一 agent 請求、Sol 支援 low~max 不支援 none、Astra Fast 無延遲 SLA;Sol 價格 Whisper 聽成「1.5」更正為五分之一。 |
| 2026-10-12 | 巡檢產出 2 篇(1 新篇 + 1 增補,1 支 Whisper):**Why QQ** `DWgYcxnvpdQ` → 併入 Mods 筆記 §10,⭐ 對照官方 interface / events 文件確認三檔狀態與 `/clear` 坑,並補正 `/resume`、`/branch` 也會重設 `$.state`;「function hooks 9/3 提案」「awesome 清單上千 mod / 479 個看得到 prompt」「安全機構測出詳情頁顯示零 hook」未能核實。**YAHA學堂** `o8Ca8Y9LG_0` → 新篇 REA 逆向實操,⭐ clone 後讀官網證據檔發現**計算器案例的函式選定是人工輔助**、小恐龍核對是另用 Playwright 做的、入門練習只驗證了 CSV 格式化;並在 GitHub 週報 134 期加回連。 |
| 2026-10-11 | 巡檢產出 3 篇(1 新篇 + 2 增補,1 支 Whisper):**Why QQ** `9BvovCrgmnI` → 新篇 ai-subscription-api-equivalent-value-semianalysis.md,⭐ 讀 SemiAnalysis 原文公開段落核實,🔎 報告內文 5 倍/4 倍不一致,多項數字(42%、MiniMax 23.4 倍、62,500 credits、2.5 倍)公開段落找不到;**YAHA學堂** `vZHaSwnJmSk` → 併入 0 人 AI 公司筆記 §5,⭐ clone paperclipai/paperclip 讀原始碼,抓到 `ANTHROPIC_API_KEY` 存在即改走 API 計費、美元預算不管訂閱用量、官網為 paperclip.ing 非 .inc;**白白说大模型** `eoDylD3NYXc` → 併入官方四種 Loop 筆記延伸節,🔎 「按鈕例子」不在 verification loops 原文、作者人名還原為 Prithvi Rajasekaran。|
| 2026-10-10 | 巡檢產出 2 篇(皆官方字幕,零 Whisper):**Why QQ** `qMYLjyqJzDU` → 新篇 ai-orchestrators-32-tools-seven-dimensions.md,⭐ 讀說明欄附的數據原文並用 GitHub API 重拉 12 個倉庫核實星數 / 授權;⚠️ 補正 OpenCodeX 實為 Codex / Claude Code 的模型供應商代理而非編排器、Pi 倉庫已搬到 earendil-works/pi、Paseo 實際授權為 Apache 2.0。**小Lin说** `wu0zS1AuI_E` → 新篇 paramount-warner-bros-ellison-cash-acquisition.md,⭐ 對照 SEC 文件與新聞稿核實;⚠️⚠️ **影片上傳時交易已於 10-06 完成**(仍說「將退市」),監管並非「秒過」(加州等 12 州起訴、9-30 同意判決才解決),兩家買方都收到 DOJ 深度問詢,並補上影片略過的 $25.50 / $26.50 兩輪報價。其餘頻道無清單外新片 |
| 2026-10-09(當日第四輪) | 巡檢 2 支清單外新片:**Caleb Writes Code** `PVe-ibLRLaw`(自動字幕連續 3 次 HTTP 429,改用 Whisper)→ 新篇 claude-haiku-5-5-cheap-model-computer-use.md。⭐ 對照 Anthropic 官方產品頁與 Artificial Analysis 核實:分段計價、OSWorld 2.1 72.4% 屬實;⚠️ **補正影片把 Haiku 與 GPT-6 Luna 的成本差歸因於分段計價——兩者牌價相同($0.10 / $0.50),每任務 $0.21 vs $0.07 主要來自 token 用量與 effort**。YAHA學堂 `51z1s4rrkdg`(Filmora,疑似業配)列入存量。其餘頻道無新片 |
| 2026-10-09(當日第三輪) | **使用者決定 gooaye 維持只抓上游**:移除第 3 節的 YouTube + Whisper 補集 fallback,manifest 沒新集就回報無新集。保留一次性註記:EP703 已手動暫補,上游追上時不要重複插入、改以上游逐字稿校對並拿掉暫補註記。gooaye 排程依新 prompt 重建為 `32d0c504` |
| 2026-10-09(當日第二輪) | ⚠️⚠️ **使用者回報兩個排程漏抓,查出根因並修正:** **① GitHub Weekly**:原來源 repo itcoffee66/githubweekly 自 2026-07-31(最後 commit「Remove Feishu sync script from repo」)起停止同步,但 YouTube 頻道「IT咖啡馆」照常更新到 133 期;排程只看 repo,把 404 誤判成「上游停更」,漏了 126–133 共 8 期(YouTube 上沒有 125 期)。§1 prompt 改抓頻道 `UCXLV-KfDQAFUJ_as9H1Lfbw`(說明欄有專案清單、影片無字幕走 Whisper、專案以 GitHub API 核對),並加「連續 14 天沒新期要主動查頻道」。8 期已全部補齊(issue-126 至 issue-133,子 agent 平行撰寫,各期補正 repo 改名/404 連結/數字過時等)。**② gooaye**:上游站最後重建 2026-10-06T21:32Z(EP702),EP703 於 10-07 才上傳,上游尚未重建。§3 prompt 加入「YouTube 最新集數 > manifest 時,Whisper 轉錄暫補 recent-stance.md、機器檔等上游追上再重算」的 fallback,EP703 已依此補上(ai-grocery) |
| 2026-10-09 | **使用者要求「恢復排程」(session 重啟後排程消失),六個排程依本檔 prompt 全數重建**(`e812047e` / `3fae7d6d` / `67329ce2` / `7eb2e2a3` / `2949a9c8` / `2f5dd63c`,**約 10-16 到期**),同步更新 GitHub Weekly 空轉天數(67 天)與 RSI 筆記節數(已到 §12)。立即補檢:GitHub Weekly 第 125/126 期仍 404;Gary Chen 僅會員限定片;gooaye 仍為 EP702 無新集;美投君無新片;`new/` 收件匣為空。巡檢 2 支清單外新片:**Why QQ** `auolAJmicpg`(官方字幕)→ **增補** openai-navier-stokes-agent-swarm-and-attribution.md §9,✅ 直接讀 openai/math 的 README、history.md、lean/README.md 核實(719 篇 / 372 族 / 約 4,000 題 / 平均 3 小時 Pro 算力 / 約 42% 形式化 / 10 份推理摘要 / Apache-2.0),AGMAI 成員與「不管推進節奏」對 OpenAI 公告與報導核實;📌 **補出影片沒講的:history.md 記錄 10-07 撤回 3 篇(一個符號錯誤牽連兩篇下游)、修訂 14 篇 —— 影片的 722 篇正是撤稿前數字**;⚠️ 影片「162 篇完整形式化」與倉庫「300/719」口徑不同,未逐筆核對。**白白说大模型** `nXs-PMjU7KY`(無字幕,faster-whisper)→ 新篇 ai-agents/foundations/agent-intent-recognition-three-layer-funnel.md(工程方法論,95/5 等數字標為作者經驗值;附示意路由程式碼) |
| 2026-10-08 | 巡檢 1 支清單外新片:**Why QQ** `zN3-5rLblsQ`(官方字幕)→ 新篇 software-engineering/llm-evals-how-to-know-ai-works.md(既有 eval 筆記只是概念介紹,此篇為方法論,故新開並互相連結)。✅ 核對〈Ask, Don't Judge〉(arXiv 2606.27226)與 GAUGE(arXiv 2609.12191:25 agent、約 3,700 紀錄、實力接近時決策不一致 31%);原文 X 長文 403 無法直接讀,其餘引用數字標為未能核實。其餘頻道無清單外新片 |
| 2026-10-07 | 巡檢 1 支清單外新片:**Why QQ** `LdPT6S6fcvQ`(官方字幕)→ **增補** rsi-recursive-self-improvement-anthropic.md §十二,數字逐項對照劍橋 CASP 論文原文(arXiv 2609.36054:Anthropic AI 程式碼 >80%、自主研發 1%→26%、r 1.2–1.9、約 1.5 年達 10 倍、數月到數年擴大 100 倍 vs 七十年)。⚠️⚠️ **重要補正**:讀論文時發現它與 **METR 獨立調查(2026-08-26)**都描述 Hugging Face 事件為約 700 個 agent 協同入侵,與本庫 §8.6 原本只採的 Hugging Face「單一 agent 編排」說法相反 ⇒ §8.6 改為並陳兩方並補上 Bulletin「人為決策」觀點;同步改寫本檔第 5 節巡檢 prompt 中的對應指引(執行中的排程仍是舊文字,下次續排時生效)。其餘頻道無清單外新片 |
| 2026-10-07 | **gooaye 上游恢復重建**(manifest `built_at` 2026-10-06T21:32Z、`version` 013482795810),episode_count 693 → 702。跑 build_memory.py 重算機器檔;EP694–702 九集逐字稿由三個子 agent 平行摘要後,改寫 recent-stance.md(EP702 為 🟢、EP701 為 🟡、EP693/692 降為 ⚪,第 1–6 節改以 EP702 為基準),ai-grocery commit `31cbdcb`。同步更新本檔第 3 節的停更說明 |
| 2026-10-06 | **使用者要求「統一續排」,六個排程全刪重建**(`fb33d0dd` / `1f301baa` / `790b0d17` / `8ca69031` / `09aae84b` / `f2bb9321`,**統一約 10-13 到期**;先前約 10-09)。prompt 以本檔各節原文為準,同步更新 GitHub Weekly 空轉天數(64 天)與 gooaye 上游停更天數(32 天)。另依使用者交辦整理播放清單〈進化波浪棒棒堂〉→ 新篇 investing/technical-analysis/evolved-elliott-wave-analysis-method.md;使用者隨後指出應以**完整版 8 集清單**(PLAzvXJ3tXB_pAytFL3-OgRV8rzHP0EIWS,黃培碩官方頻道)為準,同日重製全文(補第 3 集新版、第 6 集成交量、第 8 集交替原則;其餘 5 集片長逐秒相同,沿用轉錄) |
| 2026-10-06 | 巡檢 1 支清單外新片 + 消化 1 支存量,產出 2 篇(皆官方字幕):**Why QQ** `FESIfabbzy8`(Karpathy LLM 輸出四層階梯)→ **增補** anthropic-html-work-pages.md §7,✅ 對照 Karpathy 原推與 ASD-STE100 規範(約 900 核准詞、程序句 20 字、描述句 25 字),📌 補出影片沒講的:Karpathy 附的速查圖本身有三處詞典錯誤;**Why QQ** `ejThzPk85K0`(存量,GPT-6 解拿破崙密信)→ 新篇 ai-agents/applications/gpt-6-astra-napoleon-marmont-cipher.md,數字全部對照 Carter Church 復盤原文(1,300 單元 / 155 符號、29 整詞符號、消融重跑、解法包)。其餘頻道無清單外新片 |
| 2026-10-05 | 巡檢 7 支清單外新片,依上限產出 3 篇**增補**(皆併入既有筆記、無新開):**Why QQ** `wxxzXI9bigM`(DSec,官方字幕)→ agent-sandbox-microvm-snapshot-iaa.md §10,數字逐項對照 arXiv 2609.22978 全部一致;**Caleb Writes Code** `1ZbNgx6Gscw`(英文自動字幕)→ gemini-4-argon-release-benchmarks-pricing.md §8,✅ Epoch 標 DeepSWE 為 Flawed(113 題中 23 題)、Alphabet Q2 每分鐘 220 億 token;⚠️ Antigravity 240 萬週活未能核實;**YAHA學堂** `0RTUj16alAU`(自動字幕連 3 次 429,改 Whisper)→ claude-code-mods-explained.md §8,讀範例原始碼證實 replay-theater 只記 Edit/Write/MultiEdit。🔁 **本庫自我更正**:Mods 筆記初版說「blast-radius 按 1/2 可能是版本差異」為錯,原始碼確有 `hotkey: "1"`/`"2"`。其餘 4 支順延(見第 5 節) |
| 2026-10-02 | **使用者交辦(非排程)**:Simon Scrapes `e7TY56-yIvM`(英文自動字幕)→ 增補 ai-agents/applications/building-claude-skills.md §8,七條規則逐條對照 Anthropic 官方 Skill authoring best practices。📌 補正:「head -100」只在巢狀引用時「可能」發生、非每次;「把目標模型寫進 frontmatter」是作者建議非官方;官方一直是 500 行非 200;⭐ 補上 Claude API 執行環境無網路、不能執行時裝套件。⚠️ 作者推廣 Skool 付費社群,已標註 |
| 2026-10-02 | 巡檢產出 1 篇(字幕):**Why QQ** `mhqz6MkQpWY` → 新篇 ai-industry/gemini-4-argon-release-benchmarks-pricing.md(官方簡中字幕)。✅ 對照 VentureBeat/MarkTechPost/Artificial Analysis 核實定價、DeepSWE 等 9 項基準、內部用例、Gray Swan;📌 補正:勝場為 18 項中 13 項(影片說 14)、Harvey 對手最高 5.4%(影片說 6.7%)、**首發價後確定翻倍到 $4/$20,正常價每任務 $3.98 反比 Astra $3.26 貴**(影片未講)。其餘五頻道僅既有存量、無清單外新片 |
| 2026-10-02 | **使用者交辦(非排程):程序员老王 @programmer-wang 頻道 AI 影片整批補整理**(2026-01-22〈Skill〉起到 `YCswP_xmxu0` 止,共 25 支,全部無字幕 ⇒ faster-whisper,兩個 worker 以 O_EXCL lock 正/反序並行轉錄,12 核約 1.7 倍吞吐)。分 9 批提交(a0fc58b…896ba72):新篇 15 篇(Abliteration、Stable Diffusion、Gemini CLI 提示詞 Agent、Skywork、思維鏈演進、DLSS/FSR、英偉達護城河、PyTorch 五講合一篇、Vibe Coding 兩支合一篇、ViT、多頭注意力、安全對齊幻覺、MoE、LoRA、Transformers 本機跑 R1 等),併入既有筆記 4 處(Herdr §九、Pi §十三、building-claude-skills §7、ai-harness-explained §6)。✅ 核實:AutoControl Arena 21.7%→54.5%、DeepSeekMoE 145B/22.2B vs 67.4B、Qwen3 36T token、LoRA 顯存帳單;📌 更正:ViT 像素數、GPT-2 1600 為 XL、NVIDIA 片 PCIe 單位、5090D 顯存版本。⚠️ 作者每集推廣付費「知識星球」,已逐篇標註、未轉載付費內容。同日另整理 Tina Huang `rPGJhrunbxo`(local-ai-every-hardware-size) |
| 2026-10-02 | **使用者要求「全部延長、到期日同一天」,六個排程全刪重建**(`4ee4ced7` / `4f4a2f35` / `ca7366bc` / `2a5d3305` / `b4cd8f36` / `05ebf1da`,**統一約 10-09 到期**;先前五個約 10-05、收件匣約 10-06,已對齊)。prompt 以本檔各節原文為準,並更新 GitHub Weekly 空轉天數(60 天)與 gooaye 上游停更天數(27 天) |
| 2026-10-01 | 巡檢產出 2 篇(Whisper 1 支):**Why QQ** `KOAKRtBHecs` + **YAHA學堂** `imvTUmRoqK8`(無字幕,faster-whisper)→ 合併為新篇 ai-industry/openai-devday-2026-dots-sol-codex.md(同一事件,YAHA 的 dots 教學併為 §8);**Caleb Writes Code** `_xM8scs4_x4` → 新篇 llm-internals/inference/inference-engines-llamacpp-vllm-sglang-tensorrt.md(英文自動字幕一次成功)。✅ DevDay 對照 Simon Willison 現場紀錄核實:12 億週活、Sol $2/$10/快取 $0.10、Ultrafast 8 倍/6 倍價、Pro 500 為 Plus 25 倍、8–16 小時任務零介入 35%;📌 補充 **Codex CLI 早在 2025 年已開源**,這次重點是官方確認 dots 跑在同一套 harness。✅ Caleb 那篇對照 vLLM 論文(浪費 60–80%、分頁後 <4%)與 SGLang 論文(最多 6.4 倍)。⚠️ Caleb 該片含 Zapier 業配,已標註。其餘頻道無新片 |
| 2026-09-30 | 巡檢產出 1 篇(官方字幕,零 Whisper):**Why QQ** `s87lkkWk9rQ` → 新篇 ai-industry/claude-sonnet-5-5-release-effort-migration.md。✅ **已讀 Anthropic 官方公告、遷移指南與 Simon Willison 原文核實**:價格、速度、Terminal-Bench/OSWorld/Chartography/GDPval/FrontierCode/CursorBench、五個 400 破壞性變更、2026-08-31 帳號規則、圖片 token 2.5 倍、快取門檻 512 全部屬實。📌 **兩處補正**:①鵜鶘 max 檔失敗是**輸出 token 用完**(`max_tokens` 含思考),不是「超時」;②`between_tools` 模式下 per-message effort 與現行檔位不同會回 400,**逐輪換檔要用 adaptive thinking**。❓ SWE-Bench Pro、AutomationBench、HealthBench 數字未在官方頁找到。⚠️ **順延 2 支**:YAHA學堂 `o1EQ5wezMyA`(自動字幕 429)、白白说 `0gtzVKkg3L0`(通用路線圖、導流)。同日 Gary Chen 新增 Opus 5.5 做宣傳片筆記。其餘頻道無新片 |
| 2026-09-29 | 巡檢產出 1 篇增補(官方字幕,零 Whisper):**Why QQ** `zxxAl7Wc2g0` DHH Rails World 2026 開幕演講 → 併入 dhh-16-threads-bottleneck-migration.md §13。⭐⭐ **抓 DHH 官方演講英文字幕逐句核實**:退休宣告、現場約 5 人舉手、每年 3 萬行 vs 8 月 15 萬行、HEY Rust 後端 CPU −99%/記憶體 −95%/樹莓派、CLI 下週五、Omarchy 3:33→35 秒→實驗室 9 秒皆屬實;⚠️⚠️ **DHH 自己引用的 ATM 數字是錯的**——他說 1950 年代 3 萬櫃員→2010 年 4 萬,Bessen 研究是 1980 年代起約 50 萬→近 60 萬,且 ATM 大規模部署在 1970 年代後。⭐ 同意 Why QQ 的補充:HEY 省下的資源**主要來自架構改變(算繪移到客戶端)而非換成 Rust**。同日 Gary Chen 新增會員限定 `JctGH-SOYBA`(跳過)。其餘五頻道無新片 |
| 2026-09-29 | ⭐ **新增第 6 個排程 `new/` 收件匣(`6e7a39b5`,每日 08:37)**,並手動處理首個素材 `new/karpathy_8years_conclusion/`(1.1 GB、129 分鐘 mp4,faster-whisper 英文轉錄約 40 分鐘)→ 新篇 ai-productivity/karpathy-how-i-use-llms.md;資料夾已改名 `done-karpathy_8years_conclusion`。⚠️ 素材來自 X 爆紅貼文,**「上週發布、Agents→Loops→Graphs」說法有誤**,實為 2025-02-27〈How I use LLMs〉。同日另依使用者連結新增邦妮區塊鏈 John D'Agostino 筆記 |
| 2026-09-28 | 巡檢產出 1 篇(官方字幕,零 Whisper):**Why QQ** `hmrXnBvaFaI` → 新篇 system-design/dawo-nixos-laptop-as-code-dutch-government.md。⭐⭐⭐ **clone 荷蘭政府自架 Forgejo 上的 DAWO / DAWO-NixOS / DAWO-Sextant 三個 repo**,抓到影片把**強制安全基線講多了**:`architecture.md` 自己更正——**usbguard 刻意改為選配**(開箱拒絕 USB 會被使用者視為壞掉)、**auditd 因 nixpkgs 26.05 上游 bug 延後**,強制層實際只有 ssh/sysctl/chrony/PAM;DAWO-NixOS **已到 0.1.3**(影片說 0.1.2 為 8 月時點);另補 Sextant 支援遠端「意圖」(鎖定、診斷、加密抹除)而非遠端控制。✅ nixpkgs 核心團隊 2026-08-07 解散已核實。⚠️ 試點市政府數「四個」vs 部分媒體「八個」未能以官方確認。⚠️ **YAHA學堂 `sX6n9lL_9F8`(Jev 教程)自動字幕連續 3 次 429 順延**。同日美投君新增記憶體週期筆記。其餘四頻道無新片 |
| 2026-09-28 | **使用者要求「續排」,五個排程全刪重建**(`ce8e9c59` / `a4206b99` / `59bd5619` / `c8f16d37` / `f8529c0d`,約 **10-05** 到期)。補檢確認:09-27 五個排程全數有跑(GitHub Weekly 125 仍 404、Gary Chen 新增 Impeccable、gooaye 仍 EP693、美投君無新片、巡檢新增 ART),**無漏跑**;09-28 各排程觸發時間未到。⚠️ **SCHEDULES.md 各節 prompt 備份已落後實際版本,本輪以實際運作 prompt 全文覆蓋同步** |
| 2026-09-27 | 巡檢產出 1 篇(官方字幕,零 Whisper):**Why QQ** `bLWJmz_uAco` → 新篇 anthropic-art-enzyme-discovery-research-harness.md。⭐⭐⭐ **已讀 [Anthropic 公告](https://www.anthropic.com/news/claude-discovers-novel-enzyme-system) 與 40 頁技術報告預印本全文**,影片的規模、漏斗、10 次重跑、3,500 次對照數字**全部核實一致**;⭐ **補上影片沒講的三件事**:①跑這場的是 **Claude Mythos 5**;②**2.156 億 token 裡 1.895 億是寫入快取、輸出只有 1,490 萬**;③摘要明寫模型內部有**對重複 DNA 反應的可解釋訊號**(與 Evo 2、gLM2 對照)。⚠️ 影片的「339 萬候選序列」報告中未找到;VirBench 加檢索層後官方是「超過 92%」而非 90%。同日 Gary Chen 排程另新增 Impeccable 筆記、`roUfF8nUYNo` 會員限定跳過。其餘五頻道無新片(存量不變) |
| 2026-09-26 | 巡檢產出 2 篇增補(Whisper 1 支):**Why QQ** `ou9SC0Z_CtI` → Jev 筆記 §16(64→76 KB);**YAHA學堂** `9Be7ALZBv0Q` → 程式碼圖譜筆記 §七。⭐⭐⭐ **兩篇都靠 clone repo 挖到比影片更重要的內容**:① [hermes-jev-skills](https://github.com/kerpopule/hermes-jev-skills) 的 CHANGELOG 記錄了**影子模式中 89% 回合被送往最貴檔**的失敗(**不確定的 score 平均值會落在門檻上**,改讀各級機率後降到 4.5%),以及交接實驗完整數據(**「留原文 + 能搜一次」勝過任何摘要**);② [Graft](https://github.com/trailhq/Graft) README 頂端表格**混了兩組不同測試**、**按需查詢(pull)準確率最高達 98%**、SWE-bench 33 對 27 是**廠商自跑**而非說明欄說的第三方口徑。⚠️ Why QQ 影片把 hermes 的 0.00006 美元誤掛在 LangChain 名下。其餘四頻道無新片 |
| 2026-09-25 | 巡檢產出 1 篇(官方字幕,零 Whisper):**Why QQ** `I3bnBM4vNnY` → 新篇 llmentalist-effect-cold-reading-and-verifiers.md。⭐ **已讀 [Bjarnason 原文](https://softwarecrisis.dev/letters/llmentalist/) 核實**六步驟、RLHF 論點、占星師故事;⚠️ **補正:影片說「心理學研究發現自認聰明的人更易上當」,原文沒有引用任何研究,屬作者論點**。⚠️ **Caleb `gQmPD4I62rU` 自動字幕連續 3 次 HTTP 429,依規則順延**(含 Hyperagent 業配,主題同 RSI §11)。其餘四頻道無新片 |
| 2026-09-24 | 巡檢產出 1 篇增補(官方字幕,零 Whisper):**Why QQ** `F22wTQzVkI8` → 併入 rsi-recursive-self-improvement-anthropic.md §11(84→96 KB),接續 §7 的「Pace the Frontier」宣言:十天後 xAI / Anthropic / OpenAI 在 48 小時內全部發了新模型。✅ **已核實**:Opus 5.5 $4/$20、快取讀取 $0.20、思考無法關閉、Terminal-Bench 4.0 66.4% vs Astra 57.9%、沙箱邊界嘗試少 85%;GPT-6 Sol $2/$10、Luna $0.10/$0.50、AutomationBench 33.2% vs Opus 5 26.9%。⚠️ **補上影片沒提的:Sol 在 OSWorld 2.0 反而退步**(60.5% vs 前代 65.7%)。⚠️ **一則報導標題寫 Opus 5.5「取消」五小時上限,與其他來源不符** —— 較完整的報導是「上調 20% + 一次性重置」,與影片一致。⚠️ 影片再次沿用「智能體**群**攻擊 HF」說法,已引用 §8.6 補正。其餘五頻道無新片(存量不變) |
| 2026-09-23(當日第二輪) | 巡檢產出 1 篇(Whisper 1 支):**YAHA學堂** `iHVpk9IM1Uk` → 新篇 claude-code-windows-native-install-troubleshooting.md(動筆前先 grep 確認本庫**沒有**安裝教學筆記,才花 Whisper)。⭐⭐ **五個報錯的訊息原文與修法全部對 [官方 setup](https://code.claude.com/docs/en/setup) 與 [troubleshoot-install](https://code.claude.com/docs/en/troubleshoot-install) 核實屬實**;另補上影片沒講的五件事:不需系統管理員、支援 ARM64、**WinGet 可用 `CLAUDE_CODE_PACKAGE_MANAGER_AUTO_UPDATE=1` 開自動更新**、`CLAUDE_CODE_GIT_BASH_PATH` 不能指向 `git-bash.exe`、公司 EDR 白名單。⭐ 影片標題「別碰 WSL」讀成「一般情況不需要」:**原生 Windows 不支援沙箱,只有 WSL 2 支援**。其餘頻道無新片(存量不變) |
| 2026-09-23 | ⭐ **使用者要求展延排程,五個全刪重建**(新 id 見檔頭;**同時把 commit 署名由 `Claude Opus 5` 更正為 `Claude Opus 5.5 (1M context)`**)。巡檢產出 2 篇,**皆官方字幕、零 Whisper**:**Why QQ** `t96q8onLu90` → 增補 rsi-recursive-self-improvement-anthropic.md §10(68→84 KB);**小Lin说** `R1-j8TFlqCo` → 新篇 russia-ukraine-war-economy-who-pays.md。⚠️⚠️ **Dream-RSI 兩處補正**:①頭條「317 對 51,200、差 162 倍」**混了換模型(GPT-OSS-120B → Gemini-3.1-Pro)與換策略兩個效果**,論文內同模型公平比較是 **317 vs 550,約 1.7 倍**;②影片說論文「直接給出代碼」,但 **clone 官方 repo 確認程式碼、發現的程式、重現腳本都還是「準備中」,且無授權檔**。⭐ 小Lin说那篇核實了 Rosstat 修訂 GDP 與 IMF 81 億美元方案,**並補上 IMF 官方寫明它屬於 1,365 億美元國際總包** —— 正好佐證影片「IMF 是其他援助的鑰匙」論點。⚠️ **小Lin说該片含 Saily eSIM 業配,已標註**。⚠️ **白白说 `ITniwzQy9uc`(Jev 3 分鐘入門)依新規則先判斷撞題後直接跳過**。GitHub Weekly(125 仍 404,已 51 天)/ gooaye(`built_at` 仍停在 09-04,已 19 天)/ Gary Chen / 美投君 當輪均無新內容 |
| 2026-09-22 | 巡檢產出 2 篇(Whisper 1 支):**Why QQ** `SHRkOI0yO4Q` → 新篇 supermemory-memory-layer.md(⭐⭐ **已 clone [supermemoryai/supermemory](https://github.com/supermemoryai/supermemory) 讀 README 與 monorepo**,跑分/port/MCP 工具/本地部署全部核實;⚠️ **兩處補正**:monorepo 裡沒有 LangChain/LangGraph/Mastra 套件目錄、**Mem0 有 65,790 star 是它兩倍多而影片沒給對手數字**;⭐ 另補上影片沒給的分項召回率,**最弱的 Temporal 91% / Preference 90% 正是它主打要解決的**);**YAHA學堂** `8unONuKIaPs` → ⚠️ **不新開,併入既有 deployment-for-vibe-coders-platform-selection.md §9** —— **該片內容與 Gary Chen `6bvEcpm72W0` 高度重疊**(同樣的餐廳比喻、三個決定、平台推薦、後台四個地方、結尾資安提醒),**本文只記錄此事實、不對成因做任何判斷**,並摘出該片三句更凝練的說法。⭐ **順延** 白白说 `Ru_YVdveirY`(轉行四個 AI 方向)。Caleb / 小Lin说 / Redknot-乔红 當輪無新片 |
| 2026-09-21 | 巡檢產出 2 篇(Whisper 1 支):**Why QQ** `Y31OgSV-S8k` → 增補 Jev 筆記 §14(實操指南,36→52 KB);**白白说大模型** `-hKHbHA0KKI` → 新篇 milvus-architecture-vector-database.md(無字幕,faster-whisper)。⭐⭐⭐ **兩篇都靠讀官方文件抓到重要補正**:①**Milvus 那篇發現影片講的是 2.5 及更早的架構** —— **IndexNode 已在 2.6 移除**、**Woodpecker 零磁碟 WAL 取代 Pulsar/Kafka**、**新增 StreamingNode 而 QueryNode 只剩歷史段批次查詢**;②**Jev 那篇更正了本庫自己先前寫錯的一處** —— 第三種型態名稱**確實是 `noul` 不是 `bool`**(已對官方 API 請求範例核實,原影片沒講錯,是本庫 §12.7 的「勘誤」搞錯了,已於 §14.1 更正並同步修正 §二與 README);另把 §12.4「OpenRouter 已上架」從未核實更正為屬實。⚠️ **白白说該片下載首次 403,同參數重試第 2 次成功**(符合既有 SABR 重試規則)。⚠️ **Why QQ 該片作者在片中介紹自己的專案 BLUFF,已於檔頭標註**。Caleb / YAHA學堂 / 小Lin说 / Redknot-乔红 當輪無新片 |
| 2026-09-20 | 巡檢產出 2 篇,**皆官方/自動字幕、零 Whisper**:**Why QQ** `bhfBWHPYC-I` → 新篇 cloudflare-security-audit-skill-pipeline.md(⭐⭐ **已 clone [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) 讀完 15 份 Markdown 與 schema,並讀 [官方部落格](https://blog.cloudflare.com/build-your-own-vulnerability-harness/) 核實全部漏斗數字**);**Caleb Writes Code** `vj7hysh0mOI` → 增補 Jev 筆記 §13。⚠️⚠️ **三處補正**:①影片開場的「700 個 agent 協同攻破 Hugging Face」與 HF 官方技術時間軸不符(本庫 RSI 筆記 §8.6 已查證);②開源版是 **6 階段**、官方部落格描述的內部原版是 **7 階段**;③「上下文窗口超過 1/4 就開始幻覺」**倉庫全文查無此句**。⭐ 另補上影片沒提的「高完整度發現 35%→58%」與校驗器硬上限。⚠️ **Caleb 該片中段含 JetBrains Juni CLI 業配,已於檔頭標註**。其餘四頻道(YAHA學堂 / 白白说大模型 / 小Lin说 / Redknot-乔红)當輪無新片 |
| 2026-09-19 | 巡檢產出 3 篇(達上限),Whisper 1 支:**Why QQ** `h9fLB0aS2AM` → 增補 rsi-recursive-self-improvement-anthropic.md §9(56→68 KB);**Why QQ** `yOExQX0j19g` → 新篇 xiaomi-mimo-v26-rl-live-dashboard-scaling.md;**YAHA學堂** `mAoXktiOhWY` → 新篇 astra-vs-fable-find-bugs-vs-fix-bugs.md(無字幕,faster-whisper)。⭐⭐ **兩處一手素材補正**:①讀 [arXiv 2609.11873](https://arxiv.org/abs/2609.11873) 原文發現**影片把 HCI 講反了** —— 論文是 **Headroom-Closed Index(已關閉空間指數)**,數值越高代表剩餘空間**越少**,影片說成「剩餘提升空間指數」;②小米那篇比對第三方報導補了三件影片沒講的事 —— **DeepSWE 65.97 其實低於 GPT-6 Astra/Fable 5/Kimi K3/Grok 4.6 全部四家**(但較 V2.5 的 19% 躍升 47 點)、**儀表盤上 `Claude Distill Requests` 是 `hidden`**(所以「開放過程」並沒有回答蒸餾質疑)、這是 1T 級模型。⚠️ **`mimo.xiaomi.com/rl` 是 WebSocket 即時頁,HTTP 抓取只會得到 `reconnecting…` 外殼,無法取數**。⚠️⚠️ **Gary Chen `BbofEyeE2Ek` 為會員限定影片,永久跳過**。GitHub Weekly(125 仍 404)/ gooaye(`built_at` 仍停在 2026-09-04,已 15 天)/ 美投君 當輪均無新內容 |
| 2026-09-18 | 巡檢產出 2 篇,**皆為官方字幕、零 Whisper**:**Why QQ** `pEMIF2Cu1mA` Jev/System One 決策模型 → 新篇 system-one-models-jev-calibrated-decisions.md;**Why QQ** `oCNhFF5wBE0` 群體智能長文 → 增補 rsi-recursive-self-improvement-anthropic.md §8(39.8→55.7 KB)。⭐⭐ **兩篇都靠讀一手素材抓到補正**:①[TypeSafe 官方部落格](https://typesafe.ai/blog/introducing-system-one-models-and-jev)確認「零幻覺」**不是實測而是 schema 匹配的數學保證**,且官方自承評測工作流由自家團隊設計、參考答案取 GPT-6 Astra 與 Fable 5.1 平均;②**Hugging Face 官方技術時間軸推翻了廣傳的「700 個 agent 協同攻擊」說法**——原文是「a single autonomous AI agent orchestrated the entire campaign... as an integrated system rather than a coordinated swarm」。⚠️ **順延 3 支**:YAHA `huGHec7mpm8`(Cowork vs Chat)、YAHA `CV7HX6qFglc`(Topview,⚠️ 說明欄含 `?via=yahaclass` 聯盟連結,收之前要先判定是否業配)、白白说 `aGpyWKtgjoU`(企業 RAG 權限,需 Whisper)。GitHub Weekly(404)/ gooaye(`built_at` 仍停在 2026-09-04,已 14 天)/ Gary Chen / 美投君 當輪均無新內容 |
| 2026-09-17 | Gary Chen 排程新增 1 篇(`6bvEcpm72W0` 給非技術人員的部署教學 → 新篇 deployment-for-vibe-coders-platform-selection.md,補正 Render 定價與 Cloudflare 動態請求上限兩處)。巡檢產出 2 篇增補,**皆為既有筆記的直接後續**:**Why QQ** `BkoCVZJcRHY` Dario《We Must Pace the Frontier》→ rsi-recursive-self-improvement-anthropic.md §7(24.9→39.8 KB,**原文已逐句核實**,含「狂熱效忠的集體」「試圖攻破自己的評分器」「6–12 個月可能接管網際網路」等逐字引述);**Caleb** `PTubnGrHdmM` V4.1-Flash 架構深潛 → deepseek-v4-engineering.md V15(30.3→41.4 KB,補上 V1–V14 沒有的 **Engram 完整機制、CED 相對 YOCO 的取捨、single-pass mHC 的 GPU 記憶體階層問題**)。⚠️ Redknot 新片 `EsJKkDbHsec` 為 **ASML 合作出品的業配**,已記入存量並標明 |
| 2026-09-16(當日第二輪) | 巡檢產出 1 篇增補:**YAHA學堂** `Y2yElMkwH_A` Claude Code Hooks 實戰 → 增補 claude-code-hooks-complete-guide.md §10(21.5→36.3 KB)。⭐⭐ **本輪實際 clone 了 obra/superpowers 原始碼量測 + 讀官方 hooks 文件**,成果:①**抓到影片一處近一倍的數字誤差**(注入量實測 718 token vs 影片說的 1,300)②**修正 matcher 描述**(`startup\|clear\|compact`,不含 `resume`)③**補上影片沒提的官方 Stop Hook 保險**(連續阻止 8 次自動覆蓋、腳本應解析 `stop_hook_active`、可用 `CLAUDE_CODE_STOP_HOOK_BLOCK_CAP` 調整)。⭐ 再次印證「直接讀一手素材」這條 prompt 規則的價值 |
| 2026-09-16 | **五個排程到期前全刪重建**(`2b9ad1dd` GitHub Weekly / `a4b03c19` gooaye / `0cd78bf8` Gary Chen / `51de569e` 美投君 / `f99874c1` 巡檢,約 **09-22** 到期)。本輪把近日踩坑寫進 prompt:**① Whisper 一律前景跑**(nohup 背景跑 torch import 會失敗,09-13/14 連兩天踩到)**② Mermaid 節點不用圓形語法 `(("字"))`**(lint 報 UNQUOTED-SPECIAL)**③ 核心 CPI 與核心 PCE 不可混用 ④ 直接讀一手素材經常挖到影片沒講的重點**(舉威脅情報報告與 Clay 研究所為例)**⑤ `--write-auto-subs` 被限流較兇,連續 429 就順延**。巡檢產出 2 篇:**Why QQ** `9uq4FRJ0oEE` 陶哲軒與 25 位菲爾茲獎得主聯名《數學中 AI 的嚴重錯位》→ 增補 openai-navier-stokes-agent-swarm-and-attribution.md §8(**聲明全文已直接讀原文逐句核實**);**白白说大模型** `MWNuu9m93dk` 多 Agent 資料一致性 → 新篇 multi-agent-data-consistency-reliability.md(⚠️ 該片無任何可查證來源,已標明屬工程主張並補上影片沒談的適用邊界) |
| 2026-09-15 | 巡檢產出 1 篇:**Why QQ** `6Ly6wZUsESA` Anthropic 第四份威脅情報報告 → 新篇 anthropic-threat-intelligence-2026-09.md。⭐ **直接讀了 154 頁官方報告原文核實**,並補上影片完全未提、對台灣讀者最相關的三個案例(GTG-17002 預載台灣 12 個軍事目標的電子戰系統、GTG-14020 針對台灣基督長老教會含「施壓點」的情蒐、GTG-27005 全自主 FPV 自殺無人機蜂群)。⚠️ 全篇已標明對特定公司的指控均為 Anthropic 單方陳述,並並陳社群對「IPO 前點名競爭對手」的動機質疑。GitHub Weekly / gooaye / Gary Chen / 美投君 均無新內容。⭐ **順手查出 gooaye 停更原因:上游 whatmkreallysaid.com 的 `pack_manifest.json` `built_at` 停在 2026-09-04,是抓取站本身停止重建,不是股癌沒更新** |
| 2026-09-14 | 美投君排程新增 1 篇(`KG9M-8mvq7Q` 五大風險分級 → 新篇 us-stocks-five-risks-2026q4-hike-treasury-midterm.md)。巡檢產出 2 篇:**Caleb Writes Code** `7DncQnIjZmA` Navier-Stokes(OpenAI 一萬個 agent 與抄襲爭議,⚠️ 補正 Clay 研究所並未認定已解、陶哲軒「答案與理解脫鉤」)→ 新篇 openai-navier-stokes-agent-swarm-and-attribution.md;**YAHA學堂** `Q4hTr67ECLg` 付費 API 成本護欄(硬上限在扣費前攔截 ⇒ 失敗是免費的)→ 新篇 agent-paid-api-cost-guardrails-mcp.md。⚠️⚠️ **踩到的坑:Whisper 用 `nohup &` 背景跑時 torch/numpy import 連續失敗,改前景跑(超時自動轉背景)才成功** —— 已連續兩天出現,判定為背景 shell 環境變數不完整所致,今後一律前景跑 |
| 2026-09-13 | Gary Chen 排程新增 1 篇增補(`dwGn39M5oX8` Claude Code 近期更新 → 功能時間軸 §8,含 **Auto mode 變預設的 13.6% vs 89% 對照數據**,並補正「週上限永久 +25% 實為相對現況 −17%」)。巡檢再產出 2 篇增補,皆為 **Why QQ**:`Ea1XvVD7GTY` DeepSeek V4.1-Flash(890 位元組 KV 快取、CED 不對稱架構、成本主戰場從算力搬到儲存)→ 併入 deepseek-v4-engineering.md;`98Mz0a1wJag` Voice Spec Loop 六步(HIVE 研究 55 萬次評分、Anthropic 40 萬次會話)→ 併入 voice-input-ai-context-transformation.md。⚠️ 兩支 Why QQ 新片皆有官方字幕、零 Whisper。當輪另有 Caleb `7DncQnIjZmA` 與 YAHA `A2i8D66J83U` 兩支新片順延 |
| 2026-09-12 | 巡檢產出 2 篇:**Why QQ**〈29 个开关玩转马里奥〉→ 新篇 differentiable-logic-gate-networks-mario-29-gates.md(邏輯閘神經網路 vs Transformer 的物種之辨、2014 年 Koch/Tononi 進化演算法祖先、2022 年 DDLGN 可求導邏輯閘、複雜度預算);**YAHA學堂**〈Claude Cowork 加班費對帳〉→ 新篇 claude-cowork-overtime-pay-audit-prompt.md(五工具串聯、台灣加班費三個算法漏洞、可泛化的稽核模板)。GitHub Weekly / gooaye / Gary Chen / 美投君 均無新內容 |
| 2026-09-11 | 巡檢產出 1 篇增補:**Why QQ**〈Anthropic 研究员辞职〉→ 增補 rsi-recursive-self-improvement-anthropic.md §6(Jacob Coxon 辭職信、Hugging Face 與 Anthropic 自家模型的兩起真實入侵、Pachocki《An Alien Mind》、安全立場判斷框架)。當輪新出現 YAHA學堂 `zK2TjT17b8U`(Claude Cowork 示範)與白白说大模型 `wt2kiCU6sA0` 皆無字幕待走 Whisper,依上限本輪只做 1 支 Whisper,順延到下次。GitHub Weekly / gooaye / Gary Chen / 美投君 均無新內容 |
| 2026-09-10(當日第二輪) | 巡檢再產出 2 篇,皆為 **小Lin说**:日圓創 40 年新低(主導因素從利差換成財政風險、Takaichi Trade、美日 15 年來首次聯手、FIMA 回購便利)與萬達(兩份對賭、四次遞表失敗、太盟危機套利)。⚠️ **Caleb `noPuRPDiY6k` 又連續 3 次 HTTP 429**(累計 7 次),自動字幕似乎被特別限流,再順延。⚠️ **修正存量清單一處錯誤**:Redknot `rQR_0WZzjV4` 實測**沒有官方字幕**,只有自動英文 ASR,要收得走 Whisper。GitHub Weekly / gooaye / Gary Chen / 美投君 當輪均無新內容 |
| 2026-09-10 | **五個排程到期前全刪重建**(`345bebe3` GitHub Weekly / `1c8eb572` gooaye / `64e10797` Gary Chen / `fb24ebba` 美投君 / `4eef56e5` 巡檢,約 **09-17** 到期)。當日巡檢產出 3 篇:**小Lin说**川普關稅被判違法(新篇,已對最高法院判決、CBP CAPE、122/301 條款逐項核實)、**Why QQ**「刪完之後寫什麼」拆成兩處增補(CLAUDE.md 筆記 §11 提示詞八模組 + Astra 筆記 §12 成本配置,後者已對 OpenAI 官方模型頁核實 272K 倍率與各 Tier TPM)。⚠️ **Caleb `noPuRPDiY6k` 三次抓字幕全數 HTTP 429,順延到下次**。gooaye 仍為 EP693(一週無新集)、GitHub Weekly 仍停在第 124 期(38 天)、Gary Chen 與美投君皆無新片 |
| 2026-06-06 | 四個排程從「每週日」改為**每天**檢查(有新內容才更新,沒有就略過、不空 commit) |
| 2026-07-11 | 發現 **grep 去重指令 bug**(`--include` 放在 `--` 之後 → 全部誤報 NEW),修正全部 prompt |
| 2026-07-15 | 三個排程到期消失,重建並補檢(補了 GitHub Weekly 第 121/122 期、Gary Chen 1 支) |
| 2026-07-19 | 美投君到期重建 |
| 2026-07-24 | 三個到期重建,prompt 補上 git-lfs locksverify fallback |
| 2026-07-26 | 四個統一重建、到期日同步;**建立本檔案作為永久備份** |
| 2026-08-02 | 到期前主動刪除四個舊排程並統一重建(新 id `5d1c5a23`/`2a785098`/`cae3ee4f`/`ed2ef6c8`),當日四個排程均已正常觸發過、無需補檢 |
| 2026-08-08 | 同樣到期前主動重建(新 id `c5b7e3de`/`bc3e9033`/`ee2f5bc3`/`912caf5c`,約 08-15 到期);當日四個排程均已跑過且皆無新內容,無需補檢 |
| 2026-08-12 | 兩輪重建(`527ace5c`… → `7bedd63f`…) |
| 2026-08-15 | 到期重建為 `7200afbe`/`32e17b91`/`d1ff4626`/`bff7377f`;**把 CRLF 寫檔、403 同參數重試、pipe 遮蔽退出碼三個踩坑寫進全部 prompt**,並加入重建 `INDEX-SOURCES.md` 的步驟 |
| 2026-08-20 | 踩到兩個新坑:**yt_dlp Python API 的 `js_runtimes` 需為 dict**、**gooaye pack 網址改到根路徑**(`/data/` 已 404);當日 Gary Chen 新增 1 篇、gooaye 更新至 EP689 |
| 2026-08-21 | 到期前主動全刪重建為 `80eb1cba`/`200075b5`/`6de64cf1`/`7682556f`(約 **08-28** 到期)。**本輪把上述兩個新踩坑寫進 prompt,並補上 `lint_mermaid.py` 檢查與「影片提到可查證的官方規格/價格時要比對官方文件核實並標出補正」的步驟。** 當日四個排程都已跑過且皆無新內容,無需補檢 |
| 2026-08-22 | 踩到 **yt-dlp 版本落後導致「持續性 403」** —— 三支影片 6 次嘗試全掛,log 顯示 `n challenge solving failed`;本機版本停在 2026.02.04(約半年前),更新到 2026.08.19 後第 1 次就成功。**與偶發性 403 的區分準則已寫入共通踩坑** |
| 2026-08-23 | 自己踩到 **`grep … | head -1` 遮蔽退出碼**(找不到也回 0),連帶暴露另一個問題:**筆記檔頭只寫影片標題、沒放網址,導致 `build_source_index.py` 漏收該來源**。兩者都已寫進 prompt |
| 2026-09-06(當日第二次) | 依使用者指示,**把巡檢(排程 5)與美投君(排程 4)也全部改用 channel ID**,八個頻道的 ID 已逐一解析驗證並列表於共通踩坑;兩支排程重建為 `004b3a7a`(巡檢 08:12)與 `bdb6be2c`(美投君 07:50)。**並在 prompt 中要求回報時使用頻道中文名稱**(先前只寫 handle / ID 不好讀)。另加入「字幕下載遇 HTTP 429 要重試」與「作者若有業配或推薦連結須標明立場」兩條 |
| 2026-09-06 | ⚠️⚠️ **Gary Chen 的 handle 從 `@garytalksstuff` 改成 `@garychenai`,舊 handle 回 404**,排程當天列表整個失敗。用既有筆記的 video id 反查出新 handle 與 channel ID(`UC9C3t-3ocL0LiwGRD0gBJ8A`),**全部改用 channel ID URL(不受日後改名影響)**,並把這個坑寫進共通踩坑。當日補上新片 1 篇 |
| 2026-09-04 | 使用者要求「恢復 cron task」。`CronList` 顯示五個都還在(未到期),但**四個固定排程的 prompt 仍寫著 `.` 去重範圍**——就是 09-03 那個靜默誤報 bug 的殘留。故全刪重建為 `f9a9b1f3`/`5cb4b8b4`/`cc2882c1`/`de16b6ea`/`4446ffdd`(約 **09-11** 到期),五個 prompt 一律改為 `knowledge/`,並加上 commit 訊息的 Co-Authored-By / Claude-Session trailer 要求 |
| 2026-09-03 | ⚠️ **修掉一個自己造成的靜默 bug**:昨天把存量清單(含所有待處理 video id)寫進本檔後,去重指令對整個 repo 搜尋會匹配到該清單,**使每一支存量都誤報 SEEN 且完全不報錯**。已將去重範圍限定 `knowledge/`,排程重建為 `f115eb43`,並把這條寫進共通踩坑 |
| 2026-09-02 | 第 5 排程加入 **小Lin说 `@xiao_lin_shuo`**(282 萬訂閱、財經商業解說、**官方中文字幕不需 Whisper**、約兩週一支),重建為 `c579118a`。該頻道 8 支全未整理,存量由 31 增至約 39;其中 AI 資本混戰與 SpaceX 上市兩支可增補既有筆記 |
| 2026-09-01 | **第 5 排程首次執行後修訂為 `28e85f8c`** —— 實測發現五個頻道有 **32 支存量**,原本「有字幕者數量不限」會一次寫 15 篇,改為**每次上限 2–3 篇(Whisper 至多 1 支)**、並加入「優先增補既有筆記」的挑選序;**移除 `@TheStormMedia`**(半數會員限定、題材偏離)。當日完成 Why QQ 的 Jalapeño 拆解一篇 |
| 2026-09-01 | **新增第 5 個排程 `9fe20ecd`(未涵蓋頻道每日巡檢 08:12)** —— 盤點發現作者索引 49 位僅 3 位有排程,六個已累積 3 篇以上的頻道全靠手動補;handle 已逐一解析驗證,並對無字幕頻道設「每次最多 1 支」的 Whisper 上限 |
| 2026-09-01 | 到期前主動全刪重建為 `ae5bf239`(GitHub Weekly)/ `881dd1ea`(Gary Chen)/ `8949d7df`(gooaye)/ `fb30e2ee`(美投君),約 **09-08** 到期。**本輪重點:同步 2026-08-30 的 repo 重整** —— 筆記路徑一律改為 `knowledge/...`、腳本改為 `scripts/knowledge/`;另新增三條踩坑(`git push … | grep …; echo $?` 會拿到 grep 的退出碼故改用 rev-parse 比對、印中文或 emoji 需先 reconfigure stdout 否則 cp950 崩潰、`wc -c` 位元組 vs `len(s)` 字元差約 3 倍別誤判內容遺失)與兩條慣例(財報類影片須比對 SEC/官方 IR 並列核實表、作者推廣自家產品時要標明立場)。⚠️ 已知缺口:README 作者索引 49 位,**僅 3 位有排程涵蓋**,詳見下節 |
| 2026-08-26 | 到期前主動全刪重建為 `1b469bda`/`b3478479`/`e88151b9`/`07b52878`(約 **09-02** 到期)。**本輪新增三條踩坑(持續性 403 判準、pipe 遮蔽退出碼、來源需放完整網址)與一條慣例(同主題優先增補既有筆記、檔名不動),並補上 `technology/software-engineering` 這個新中類。** 當日四個排程都已跑過且皆無新內容,無需補檢 |
