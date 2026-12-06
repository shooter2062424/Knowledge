# 按下電源後,電腦做了什麼?韌體、開機載入程式、核心、第一個程式的四棒接力(實測 27 秒花在哪)

> 一隻羊聊AI〈作業系統 EP05〉(「從零理解作業系統」系列第五集,約 10 分鐘,2026-12-02)。作者用**自己那台 Windows 電腦的開機紀錄**,把「按下電源到登入畫面 27 秒」拆成四棒接力,結論反直覺:**前 12.6 秒 Windows 的核心根本還沒開始跑**。歸系統設計/底層基礎,與 [[dominating-programming-concepts]]、[[ssd-nand-flash-floating-gate-engineering]] 互補。
>
> ⚠️ 本集為系列中的一集,本庫目前只整理 EP05,前後集(行程、驅動、斷電後檔案系統、簽章與加密)未收。

---

## TL;DR

- **為什麼開機麻煩**:記憶體(RAM)斷電就忘光,作業系統平常住在硬碟;要從硬碟讀東西得有懂硬碟的程式,而那就是作業系統自己——「開箱子的鑰匙鎖在箱子裡」。[[#一、為什麼開機這麼麻煩|→ 一]]
- **解法是接力**:每一棒只負責把下一棒叫起來,**一棒比一棒大、一棒比一棒聰明**:韌體(主機板晶片)→ 開機載入程式 → 核心 → 第一個程式 → 其他所有程式。
- **實測 27 秒**:韌體 12.6 秒 + 載入程式 1.3 秒 + 核心準備 4.7 秒 + 服務與登入 8.4 秒。**一半時間是主機板的程式,不是 Windows。**
- **生活啟示**:「電腦怪怪的」要按**重新啟動**,不是**關機再開**(Windows 預設關機是快速啟動,會把核心狀態存回硬碟)。

```mermaid
flowchart LR
    A["按下電源"] --> B["韌體 UEFI<br/>檢查硬體 POST<br/>找到可開機的碟"]
    B --> C["開機載入程式<br/>Windows Boot Manager<br/>搬核心進記憶體"]
    C --> D["核心準備<br/>裝好陷阱入口、開計時器<br/>載入驅動程式"]
    D --> E["第一個程式<br/>Windows: smss<br/>Linux: init"]
    E --> F["其他程式<br/>服務、登入畫面"]
```

```mermaid
pie showData
    title "作者這台電腦上一次開機的 27 秒(秒)"
    "韌體(12.6)" : 12.6
    "開機管理員與載入程式(1.3)" : 1.3
    "核心準備至第一個程式(4.7)" : 4.7
    "服務與登入畫面(8.4)" : 8.4
```

---

## 零、核實結果一覽

| 影片說法 | 結果 | 說明 |
|---|---|---|
| 記憶體斷電就忘、硬碟不會;作業系統平常住硬碟 | ✅ 已核實(教科書常識) | 與《Operating System Concepts》第 1 章「Startup / Storage Structure」一致(作者所列來源,本文未逐頁核對)。 |
| 一通電 CPU 去固定位置拿第一條指令,該處在主機板晶片、斷電不消失 | ✅ 一般知識 | 作者所列 OS Concepts 第 2 章 System Boot 同此說。本文未取得原頁。 |
| BIOS 讀硬碟固定位置一小塊,UEFI 讀指定檔案 | ✅ 一般知識 | 即 BIOS 讀 MBR 第一個磁區、UEFI 讀 EFI 系統分割區內的 `.efi` 檔(本文補充名詞,影片未講)。 |
| Windows 由開機管理員 → 載入程式 → 核心 | ✅ 一般知識 + 部分核實 | 微軟文件確認 UEFI 啟動的是 **Windows Boot Manager** 並由它決定開哪個 OS(該頁偏手機/SoC 版本);載入程式與核心的實際檔名(本文補:`winload.efi`、`ntoskrnl.exe`)取自一般知識。 |
| 「開機管理員 1.6 MB、載入程式 1.9 MB、核心 11.5 MB」「161 個驅動」「51 個服務程式」「78 個仍在跑」 | ⚠️ 未能核實 | 這些是作者在**自己電腦**量到的數字,屬單一樣本,無從對照。 |
| smss 先開兩個程式:一個管服務、一個管登入 | ⚠️ 簡化 | 一般知識:smss 實際會再啟動 csrss、wininit、winlogon;wininit 帶出服務管理員(services.exe),winlogon 帶出登入畫面。影片為了教學只講兩條線。 |
| Linux 第一個程式通常叫 init | ✅ 一般知識 | 現代發行版常見為 systemd(行程編號 1)。影片說「通常叫 init」,可視為廣義。 |
| 前 12.6 + 1.3 + 4.7 + 8.4 ≈ 27 秒 | ✅ 算術核實 | 12.6+1.3+4.7+8.4=**27.0**;核心起跑 13.8 秒與 12.6+1.3=13.9 差 0.1 為四捨五入;「核心後第 13.2 秒」與 4.7+8.4=13.1 同理。 |
| 韌體最近 6 次最快 9.9 秒、最慢 20.3 秒 | ⚠️ 未能核實 | 作者自己的紀錄,但說明「韌體時間每次不同」成立。 |
| iPhone 開機先跑晶片裡改不了的程式,檢查下一棒的 Apple 簽名才交棒 | ✅ 已核實 | Apple《Platform Security》:開機鏈始於不可變的 **Boot ROM**,用內建的 Apple Root CA 公鑰驗證 iBoot 簽章,每一階段再驗證下一階段。A9 及更早還多一層 LLB。 |
| 「Android 的手機也這樣做」 | ⚠️ 未查 | 一般知識是 Android Verified Boot,本文未取一手資料。 |
| Windows 預設關機會把核心狀態存硬碟,下次直接讀回(快速啟動);重新啟動則完整開機 | ✅ 已核實 | 微軟文件:快速啟動是關機的預設路徑,將核心工作階段與已載入驅動寫入 `hiberfil.sys`;**重新啟動不走快速啟動,執行完整開機**,因為重啟通常是想要乾淨狀態(例如剛裝了驅動)。 |
| 微波爐、洗衣機的晶片程式就是全部,不用找作業系統 | ✅ 合理 | 即「裸機韌體(bare-metal firmware)」,與 OS Concepts 的 Real-Time Embedded Systems 章節一致;嚴格說有些電器也跑精簡 RTOS,影片講的是最簡情況。 |

---

## 一、為什麼開機這麼麻煩

1. **記憶體斷電即失憶**:作者電腦 32 GB RAM,一關機一個程式都留不住 ([1:19](https://youtu.be/ILcymvyOPBw?t=69))。
2. **作業系統住在硬碟**(斷電也記得住)。
3. **死結**:要從硬碟讀資料需要「懂硬碟的程式」= 作業系統,但它還在硬碟裡 → 「**打開箱子的鑰匙被鎖在箱子裡面**」([1:45](https://youtu.be/ILcymvyOPBw?t=95))。
4. **歷史解法**:1975 年 Altair 8800 通電時記憶體是亂碼,使用者要用面板上一排開關**一格一位元地撥入開機小程式**,錯一個就重來([1:53](https://youtu.be/ILcymvyOPBw?t=103))。後來把這段小程式燒進**斷電不消失的晶片**。
5. **boot 一詞**來自 bootstrap——「拉著自己的鞋帶把自己提起來」([2:14](https://youtu.be/ILcymvyOPBw?t=124))。

> 💡 這個死結是理解整集的關鍵:**第一棒必須不靠作業系統就能存在**,所以只能是燒在晶片裡的程式。

---

## 二、四棒接力

### 第一棒:韌體(Firmware:BIOS / UEFI)

- CPU 一通電會到**固定位置**拿第一條指令,該位置在主機板的小晶片,出廠就寫好、斷電不消失([2:27](https://youtu.be/ILcymvyOPBw?t=137))。
- 舊稱 **BIOS**,現多為 **UEFI**。
- 第一件事:**開機自我檢查 POST**,CPU、記憶體、硬碟、螢幕逐一點名([2:59](https://youtu.be/ILcymvyOPBw?t=169))。
- 然後依設定順序找出可開機的碟,**只做一件事:找到下一棒、搬進記憶體、交棒**。BIOS 讀硬碟固定位置的一小塊;UEFI 讀指定檔案([3:13](https://youtu.be/ILcymvyOPBw?t=183))。

### 第二棒:開機載入程式(Boot Loader)

- Windows 上是**兩個小程式接力**:開機管理員(1.6 MB)→ 載入程式(1.9 MB)→ 把**核心(11.5 MB)**與一開始就要用的驅動搬進記憶體 → 交棒([3:36](https://youtu.be/ILcymvyOPBw?t=206))。
- **餐廳比喻**([3:56](https://youtu.be/ILcymvyOPBw?t=226)):早上料理台空無一物(昨晚全收進冰箱);門上紙條「去冰箱拿那本小冊子」= 韌體;小冊子寫店長手冊在哪 = 開機載入程式;店長照手冊把廚房準備好 = 核心。
- **額外工作:選作業系統**。一台機器可雙系統(Windows + Linux),Linux 常用 **GRUB** 開機跳選單;作者這台只有一個選項,直接交棒([4:23](https://youtu.be/ILcymvyOPBw?t=253))。

### 第三棒:核心準備(Kernel Initialization)

- 剛開機 CPU 在**核心模式**,核心可做只有作業系統能做的事([4:48](https://youtu.be/ILcymvyOPBw?t=278))。
- 先「**把牆上每一扇門裝好**」(告訴 CPU 有事時從哪進來,即陷阱表/中斷向量),再**打開計時器**(每隔一小段時間 CPU 回到作業系統手上)。這兩件事是系列第 3 集的內容,現在才知道是開機時裝的。
- 再**認硬體**:螢幕、網路、硬碟各需驅動;作者電腦有 **161 個驅動**在跑。
- 從核心起跑到開出第一個程式:**4.7 秒**([5:25](https://youtu.be/ILcymvyOPBw?t=315))。

### 第四棒:第一個程式(First Process)

- Windows 叫 **smss**,Linux 通常叫 **init**,在**使用者模式**跑 → 核心**退到門後面,等人敲門**([5:44](https://youtu.be/ILcymvyOPBw?t=334))。
- 之後「一個開一個」:smss 開兩個(一管服務、一管登入),管服務的一口氣開 **51 個服務程式**,另一支叫出登入畫面;此時是核心起跑後第 13.2 秒,當時開的程式現在仍有 78 個在跑([6:17](https://youtu.be/ILcymvyOPBw?t=367))。

---

## 三、小實驗:27 秒花到哪

先猜:Windows 核心是 ①一按電源就跑,還是 ②過了一半才跑?答案是 ②([6:55](https://youtu.be/ILcymvyOPBw?t=405)):

| 階段 | 秒數 | 備註 |
|---|---|---|
| 韌體 | 12.6 | 主機板的程式,不是 Windows |
| 開機管理員 + 載入程式 | 1.3 | |
| 核心起跑 | 第 13.8 秒 | 此後 4.7 秒開出第一個程式 |
| 第一個程式 → 登入畫面 | 8.4 | |

> **一半時間 Windows 核心還沒開始。** 韌體慢是因為要把每個硬體找出來、叫醒、逐一檢查,且**每次不同**:最近 6 次最快 9.9 秒、最慢 20.3 秒([7:32](https://youtu.be/ILcymvyOPBw?t=442))。

---

## 四、生活裡的開機

1. **手機也是接力**:iPhone 先跑晶片裡**改不了**的程式,檢查下一棒有沒有 Apple 簽名才交棒——簽名像蓋章,看得出誰做的、有沒有被改過;**每一棒都檢查下一棒**。電腦上對應的叫**安全開機(Secure Boot)**([7:50](https://youtu.be/ILcymvyOPBw?t=460))。
2. **「關機再開」≠「重新啟動」**:Windows 預設關機把核心狀態存硬碟、下次直接讀回(**快速啟動**,作者這台也開著);按**重新啟動**才會完整開機,把軟體帶回乾淨狀態([8:17](https://youtu.be/ILcymvyOPBw?t=487))。
3. **不是每台機器都接力**:微波爐、洗衣機的晶片程式就是全部,通電後韌體自己做完([8:45](https://youtu.be/ILcymvyOPBw?t=515))。

---

## 五、本文延伸與判斷(影片未講)

### 1. 兩個選項的取捨:快 vs 每棒都檢查

結尾留言題:你設計電腦,選「快一點少檢查」還是「慢一點每棒都檢查」([10:01](https://youtu.be/ILcymvyOPBw?t=591))。我的判斷:**這不是二選一,而是把成本放在哪**。

- 檢查的成本其實很小:簽章驗證是對**幾 MB** 的載入程式與核心做雜湊/簽章,相對韌體找硬體的十幾秒是零頭。
- 真正拖慢的是**韌體逐項喚醒硬體**(影片實測 9.9–20.3 秒)與**服務程式一次開 51 個**。所以「想要快」該優先看這兩處(例如快速啟動、延遲啟動服務),而不是砍掉簽章驗證。
- 代價不對稱:少檢查省下的是毫秒級,出事時是整個開機鏈被偷換(Bootkit)。**信任鏈只要斷一環就等於全斷**,這正是 iPhone「每棒驗下一棒」的設計理由。

### 2. 跟本庫其他主題的呼應

- **快照 = 快速啟動的同類想法**:快速啟動把核心狀態存硬碟、下次讀回;[[agent-sandbox-microvm-snapshot-iaa|AI 沙箱的 microVM 快照]]也是把「已開好機的狀態」存下來,下次秒開,省掉重新接力。
- **「環境就是程式碼」**:[[dawo-nixos-laptop-as-code-dutch-government|荷蘭政府 NixOS 筆電]]把整套系統(含開機組態)宣告化,重開機就回到已知乾淨狀態,與「重新啟動帶回乾淨狀態」同一思路。

---

## 六、應用案例

1. **電腦卡卡的,先做哪個?** 按**重新啟動**而非「關機→開機」。關機有快速啟動,把可能已經怪掉的核心狀態存回硬碟再讀回來;重新啟動才是完整重跑四棒。
2. **開機變慢怎麼查?** 先判斷慢在哪一棒。Windows 工作管理員「啟動」頁籤有「**上次 BIOS/UEFI 時間**」(本文補充,一般知識,與影片的「韌體 12.6 秒」同概念);若這個數字就占一半,問題在主機板設定(例如開啟過多自我檢查、外接裝置多),**清服務也救不了**。
3. **雙系統安裝後 Windows 不見了?** 因為 Linux 的 GRUB 取代了第二棒。理解接力後就知道要修的是**開機載入程式**(重寫開機項目),不是重灌作業系統。
4. **做嵌入式/IoT**:若裝置只做一件事(感測、控制),**不需要作業系統**,韌體即全部,啟動毫秒級;只有需要同時管很多程式、多種硬體時才需要核心與第一個程式那兩棒。
5. **資安**:怎麼防「開機前就被植入」的惡意程式?開啟 **Secure Boot**,讓每一棒驗下一棒的簽章,等於在接力的每個交棒點加一道門檢。

---

## 七、字幕還原與資料品質

- 本集使用 YouTube 提供的帶時間字幕(`transcript_tools.py fetch`,過程中遇 429 但已取回檔案),不是 Whisper。逐段檢查未發現不合理詞。
- 專有名詞:smss(Session Manager Subsystem)、UEFI、POST、GRUB、Secure Boot 皆與字幕一致,無須校正。
- 影片說明欄的章節與三份主要來源(OS Concepts 投影片、OSTEP 第 6 章、xv6 2.6 節)**本文未取得原頁逐字核對**,只在上表標明可核實程度。

---

## 相關筆記

- [[dominating-programming-concepts]] — 程式設計基礎概念地圖,本集的「行程 / 核心模式」可對照
- [[ssd-nand-flash-floating-gate-engineering]] — 「斷電也記得住」的儲存原理(硬碟 vs 記憶體)
- [[agent-sandbox-microvm-snapshot-iaa]] — 快照與快速啟動的同類思路
- [[dawo-nixos-laptop-as-code-dutch-government]] — 宣告式系統與「重開回乾淨狀態」
- [[cloud-engineering-fifteen-concepts]] — 雲端中的虛擬機與容器啟動

## 來源

- [作業系統EP05 按下電源後,電腦做了什麼? — 一隻羊聊AI](https://www.youtube.com/watch?v=ILcymvyOPBw)(2026-12-02,約 10 分鐘;影片說明欄列出三份主要來源:Silberschatz 等《Operating System Concepts》第 10 版第 1、2 章投影片 https://www.os-book.com/OS10/slide-dir/index.html;Arpaci-Dusseau《Operating Systems: Three Easy Pieces》第 6 章 https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-mechanisms.pdf;Cox 等《xv6》RISC-V 版 2.6 節 https://pdos.csail.mit.edu/6.1810/2025/xv6/book-riscv-rev5.pdf)
- 核實用:
  - [Boot and UEFI — Microsoft Learn](https://learn.microsoft.com/en-us/windows-hardware/drivers/bringup/boot-and-uefi)(UEFI 啟動 Windows Boot Manager;該頁偏手機/SoC 流程)
  - [Delivering a great startup and shutdown experience — Microsoft Learn](https://learn.microsoft.com/en-us/windows-hardware/test/weg/delivering-a-great-startup-and-shutdown-experience)(快速啟動:關機寫入 `hiberfil.sys`、重新啟動為完整開機)
  - [Apple Platform Security](https://support.apple.com/guide/security/secb3000f149/web)(Boot ROM → iBoot → 核心的簽章驗證鏈)
