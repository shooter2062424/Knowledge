# 手把扳機原理:霍爾感測、馬達阻尼閉迴路,與 PC 上缺席的標準

> Redknot(喬紅)〈[用最好的动画为你讲解--手柄扳机的原理](https://www.youtube.com/watch?v=jlnmWvjviBM)〉(2026-03-20,10:44)
>
> ⚠️ **帶業配性質(推定)**:全片以北通「鯤鵬 70」旗艦手把為例,介紹其軟體「北通遊戲廳」與模式切換,並多處稱讚;說明欄沒有明示贊助字樣。「目前唯一」等說法是影片宣稱。
> 逐字稿以 CPU 版 Whisper 轉錄,非官方字幕;型號「昆蓬气零/七零」依產品名校正為鯤鵬 70,「低频线」依上下文校正為《極限競速:地平線》(推定)。

---

## 重點整理

1. 扳機位置用**霍爾感測器 + 磁鐵**量測:無接觸、不磨損、輸出連續值。
2. 只量位置沒有手感;阻尼來自扳機後面的**馬達 + 三個齒輪**,反向頂住扳機。
3. 馬達本身不知道轉到哪,靠齒輪軸上的**碳膜電位器**回授,組成閉迴路。
4. PC 的 XInput 只定義兩顆震動馬達,沒有扳機阻力的介面,所以廠商各自繞路:吃遊戲遙測封包,或用畫面辨識。

---

## 1. 量位置:霍爾感測([0:46](https://youtu.be/jlnmWvjviBM?t=36))

扳機內嵌磁鐵,主板上有霍爾感測器。磁鐵越近、電壓越高,手把再轉成數位值回報([1:04](https://youtu.be/jlnmWvjviBM?t=54))。同一原理用在按鍵上見 [[magnetic-switch-keyboard-hall-effect-principle|磁軸鍵盤]]。

## 2. 造阻力:馬達與齒輪([1:41](https://youtu.be/jlnmWvjviBM?t=91))

| 場景 | 影片描述的控制方式 |
|---|---|
| 狙擊槍 | 行程約 40% 處齒輪介入,形成一道「牆」,模擬兩段式扳機([1:59](https://youtu.be/jlnmWvjviBM?t=109)) |
| 機槍 | 全程低阻力,行程末端給短促回彈([2:16](https://youtu.be/jlnmWvjviBM?t=126)) |
| 不要阻尼 | 擋板縮回,變回一般線性扳機([4:59](https://youtu.be/jlnmWvjviBM?t=289)) |
| 要速度 | 撥桿切到微動模式([5:08](https://youtu.be/jlnmWvjviBM?t=298)) |

## 3. 閉迴路:電位器當眼睛([2:54](https://youtu.be/jlnmWvjviBM?t=164))

普通直流馬達只有兩條電源線,通電就轉、斷電就停。齒輪軸插進碳膜電位器:電刷在兩段圓弧碳膜上滑動,角度決定接入的電阻長度;兩端接電源與地,中間腳的分壓就是角度([3:36](https://youtu.be/jlnmWvjviBM?t=206))。

```mermaid
flowchart LR
    G["遊戲情境<br/>目標位置,例如 40%"] --> MCU["主控晶片<br/>比較目標與實際"]
    MCU --> M["馬達"]
    M --> GEAR["齒輪組"]
    GEAR --> T["扳機阻力"]
    GEAR --> P["電位器<br/>分壓電壓"]
    P -->|"回授"| MCU
```

注意兩個感測器各管一件事:霍爾量**手指扣了多少**,電位器量**阻擋機構轉到哪**。

## 4. 軟體難題:PC 沒有通用標準([5:46](https://youtu.be/jlnmWvjviBM?t=336))

微軟的 **XInput** 讓遊戲和手把只要各接一次,但影片指出它至今不支援扳機阻尼([6:33](https://youtu.be/jlnmWvjviBM?t=383))。對照一手文件:

- [`XINPUT_VIBRATION`](https://learn.microsoft.com/en-us/windows/win32/api/xinput/ns-xinput-xinput_vibration) 只有 `wLeftMotorSpeed`、`wRightMotorSpeed` 兩個欄位。
- 較新的 GameInput [`GameInputRumbleParams`](https://learn.microsoft.com/en-us/gaming/gdk/docs/reference/input/gameinput/structs/gameinputrumbleparams) 多了 `leftTrigger`、`rightTrigger`,但那是**扳機震動馬達強度**,不是可指定位置的阻力。
- PS5 DualSense 的自適應扳機由遊戲支援才生效,PC 上可能需要 USB 連線([PlayStation 官方頁](https://www.playstation.com/en-us/accessories/dualsense-wireless-controller/))。

兩條繞路:

**(a) 遊戲遙測**([7:07](https://youtu.be/jlnmWvjviBM?t=417)):《地平線》可設定 IP 與埠,把轉速、方向、加速度等資料以網路封包送出;手把軟體接收、換算成阻力。同類開源做法 [ForzaDSX](https://github.com/cosmii02/ForzaDSX) 收 `127.0.0.1:5300` 的 UDP 封包,再驅動 DualSense(該 repo 已封存;本筆記只讀 README)。

**(b) 畫面辨識**([8:50](https://youtu.be/jlnmWvjviBM?t=520)):北通遊戲廳擷取遊戲畫面,辨認目前拿機槍或狙擊槍,再切換阻尼。影片主張不侵入遊戲、不必擔心封號,並以《電馭叛客 2077》示範。

```mermaid
flowchart TB
    G["遊戲"] -->|"UDP 遙測(有開放才行)"| A["手把廠軟體"]
    G -->|"畫面擷取與影像辨識"| A
    A --> C["手把扳機模組"]
```

---

## 應用案例

1. **自己做賽車手感或儀表板**:開啟遊戲的 Data Out,用十幾行 Python 的 `socket.recvfrom()` 收封包,依官方格式解出轉速,就能驅動燈條或扳機。封包格式因作品而異,要查該作的文件。
2. **選手把**:先列出常玩的遊戲,再查廠商的阻尼支援清單;沒有原生支援時,功能等於依賴廠商軟體持續更新。
3. **閉迴路的通用教訓**:任何只有「開 / 關」的致動器要停在指定位置,都得加回授元件;3D 印表機、舵機、電動窗簾是同一套路。
4. **線上對戰前先看條款**:「不改遊戲記憶體」不等於反作弊一定放行,影片的說法未經遊戲廠商背書。

---

## 附錄:查證紀錄

| 主張 | 結果 |
|---|---|
| XInput 沒有扳機阻尼介面 | **已核實**(結構只有兩個馬達欄位) |
| 微軟 PC 上完全沒有扳機回饋 | **需限定**:GameInput 有扳機震動欄位,但沒有阻力控制 |
| 「地平線是微軟開發的」([8:18](https://youtu.be/jlnmWvjviBM?t=488)) | **需修正**:一般資料為 Playground Games 開發、Xbox Game Studios 發行(本筆記常識,本次未查一手文件) |
| 地平線在 PS5 支援自適應扳機、Windows 版不支援 | **未能核實** |
| 地平線 Data Out 送 UDP | **部分核實**:第三方工具 README;Forza 官方支援頁拒絕自動抓取,未讀 |
| 鯤鵬 70 的 11 種模式、「唯一」可切換微動、AI 辨識效果 | **未能核實**(廠商/影片宣稱) |
| 霍爾、電位器分壓、閉迴路原理 | 通行電子學知識,未逐項查一手文件 |

## 相關筆記

- [[magnetic-switch-keyboard-hall-effect-principle]]:同樣的霍爾加磁鐵,用在按鍵行程
- [[ssd-nand-flash-floating-gate-engineering]]:同頻道的硬體原理拆解
- [[oled-manufacturing-fmm-vip-photolithography-tandem]]:同頻道,顯示面板製程
- [[cpu-cache-sram-6t-amd-3d-vcache]]:同頻道,從電晶體講 CPU 快取

## 來源

- 影片:<https://www.youtube.com/watch?v=jlnmWvjviBM>
- [Microsoft:XINPUT_VIBRATION](https://learn.microsoft.com/en-us/windows/win32/api/xinput/ns-xinput-xinput_vibration)
- [Microsoft:GameInputRumbleParams](https://learn.microsoft.com/en-us/gaming/gdk/docs/reference/input/gameinput/structs/gameinputrumbleparams)
- [PlayStation:DualSense](https://www.playstation.com/en-us/accessories/dualsense-wireless-controller/)
- [ForzaDSX](https://github.com/cosmii02/ForzaDSX)
