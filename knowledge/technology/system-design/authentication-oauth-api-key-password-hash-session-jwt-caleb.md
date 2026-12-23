# 身分驗證入門:OAuth、API Key、密碼雜湊、Session 與 JWT 各解決什麼(Caleb Writes Code)

> **來源影片:** Caleb Writes Code〈[Authentication is hard..](https://www.youtube.com/watch?v=ihOMQ3LY3-Y)〉(2026-12-22,6 分 14 秒,英文)。
> **逐字稿:** 該片無字幕,以 CPU 版 Whisper 轉錄取得,非官方字幕。
> ⚠️ **業配:** 本片由 **Zapier 贊助**(Zapier SDK),片中的 OAuth、API Key、帳密範例都用 Zapier 示範。

## 重點整理

- 「用 Google 登入」把驗密碼的責任交給身分提供者,你的資料庫不必存密碼。
- 一旦你拿權杖代使用者讀寫 Google Calendar、Drive,就多了「保管權杖」的責任。
- API Key 適合系統整合,不適合一般使用者登入。
- 自己做帳密登入,密碼只存慢速的單向雜湊;登入後用 Session 或 JWT 維持狀態。
- 影片沒分清的地方:**OAuth 2.0 本身是授權框架,登入(身分驗證)靠的是疊在上面的 OpenID Connect**。

```mermaid
flowchart TD
    Q["使用者要登入"] --> A{"想自己保管密碼嗎"}
    A -- "不想" --> B["OpenID Connect<br/>(Google、GitHub 登入)"]
    A -- "要" --> C["帳號密碼<br/>Argon2id 加鹽雜湊"]
    B --> S["建立登入狀態"]
    C --> S
    S --> D["伺服器端 Session<br/>可立即撤銷"]
    S --> E["JWT<br/>免查表、撤銷較難"]
```

## 一、第三方登入與代理存取(OAuth 2.0 / OIDC)

- [0:28](https://www.youtube.com/watch?v=ihOMQ3LY3-Y&t=18s) 導去 Google 驗證再導回,你的伺服器不存密碼,被入侵時少一類外洩物。
- [0:56](https://www.youtube.com/watch?v=ihOMQ3LY3-Y&t=46s) 若進一步要存取 Calendar、Drive,就要保存權杖;伺服器被攻破,攻擊者可以讀改使用者連接的服務。
- 補充:RFC 6749 的摘要把 OAuth 2.0 定義為讓第三方取得**有限存取權**的授權框架,驗證資源擁有者的方法明寫在範圍之外;OpenID 基金會把 OIDC 定義為建立在 OAuth 2.0 上的身分驗證協定,用 ID token(含 `sub`)表示驗證結果。

## 二、API Key

- [1:53](https://www.youtube.com/watch?v=ihOMQ3LY3-Y&t=103s) 由服務方產生、使用者貼進你的系統,你一樣不必存密碼。
- [2:29](https://www.youtube.com/watch?v=ihOMQ3LY3-Y&t=139s) 要非技術使用者自己去產生 Key 門檻很高;Key 是整合用途,不是登入用途。
- [2:42](https://www.youtube.com/watch?v=ihOMQ3LY3-Y&t=152s) 外洩時使用者可到原服務刪除或讓它過期。
- 補充:你存別人的 Key 是要拿來呼叫 API 的,只能**可逆加密**保存;你自己發給客戶、只需比對的 Key,則可以只存雜湊。

## 三、帳號密碼與雜湊

- [3:24](https://www.youtube.com/watch?v=ihOMQ3LY3-Y&t=194s) 密碼不存明文,存單向雜湊;傳輸途中靠加密,落庫前一定要雜湊([3:52](https://www.youtube.com/watch?v=ihOMQ3LY3-Y&t=222s))。
- [4:09](https://www.youtube.com/watch?v=ihOMQ3LY3-Y&t=239s) 驗證時有運算成本。影片把雜湊演算法留到以後再講,這裡依 OWASP 補上:

| 演算法 | OWASP 建議 |
|---|---|
| Argon2id(首選) | 至少 19 MiB 記憶體、2 次迭代、平行度 1 |
| scrypt | 沒有 Argon2id 時用;N=2^17、r=8、p=1 |
| bcrypt | 僅舊系統;work factor 至少 10,輸入上限 72 bytes |
| PBKDF2-HMAC-SHA256 | 需要 FIPS-140 時用;600,000 次 |

每組密碼要有獨立的鹽;一般 SHA-256 單次雜湊太快,不適合存密碼。

## 四、Session 與 JWT

- [4:42](https://www.youtube.com/watch?v=ihOMQ3LY3-Y&t=272s) 不要每個請求都重送帳密、重算雜湊;登入後發一個隨機 Session 權杖,之後只查表。
- [5:11](https://www.youtube.com/watch?v=ihOMQ3LY3-Y&t=301s) JWT 把使用者資訊放進權杖並簽章,伺服器可以不必查 Session。
- ⚠️ 補充(影片沒講):
  - RFC 7519:**簽章不等於加密**,只簽章的 JWT 內容只是 base64url 編碼,拿到的人都讀得到,不要放機密。
  - 免查表的代價是**到期前很難撤銷**。用短 `exp`、搭配可撤銷的 refresh token,或乾脆用伺服器端 Session。
  - OWASP Session 指引:ID 至少 64 bits 熵;Cookie 設 `Secure`、`HttpOnly`、`SameSite`;登入或權限提升後換新 ID;登出與逾時要在**伺服器端**作廢。

## 五、多重驗證與 AI 代理攻擊(2026-12-23 增補,Mia 码上 AI)

> 影片:[短信验证码挡得住 AI 黑客吗](https://www.youtube.com/watch?v=HICIzKFRXKM)(Mia 码上 AI,2026-12-14,10:16;無字幕,**CPU 版 Whisper 轉錄、非官方字幕**)。⚠️ 頻道自我推廣(訂閱)。

影片的起點是安全業者 David Kennedy 在 CNN 講的一起入侵:30 多個 AI 代理同時行動,繞過兩步驗證、偷資料、部署勒索軟體,14 分鐘完成,4.5 小時後公司才發現([0:00](https://www.youtube.com/watch?v=HICIzKFRXKM&t=0s))。這是**單一當事人說法**(公司匿名、無技術細節,且他本身販售資安服務),影片自己也提醒不要急著轉發([6:21](https://www.youtube.com/watch?v=HICIzKFRXKM&t=371s))。

可操作的重點是:兩步驗證本身沒被打穿,問題常出在**某個入口沒有裝、或沒限制嘗試次數**([3:30](https://www.youtube.com/watch?v=HICIzKFRXKM&t=200s)),而 AI 讓「一扇一扇推門」變得便宜。

### 驗證方式分級

| 方式 | 影片評分 | 弱點 | NIST SP 800-63B-4 |
|---|---|---|---|
| 簡訊驗證碼 | 不及格([7:59](https://www.youtube.com/watch?v=HICIzKFRXKM&t=469s)) | SIM 轉移、可被假網站轉送 | 電話網路屬唯一的「受限」驗證器,須另提供替代方案 |
| 驗證器 App 六位數 | 及格([8:05](https://www.youtube.com/watch?v=HICIzKFRXKM&t=475s)) | 可能親手輸進假網站 | OTP **不具**抗釣魚性 |
| 手機推播確認 | 良好([8:22](https://www.youtube.com/watch?v=HICIzKFRXKM&t=492s)) | 迷糊按下同意 | 帶外驗證同樣**不具**抗釣魚性 |
| 通行密鑰(passkey) | 滿分([8:29](https://www.youtube.com/watch?v=HICIzKFRXKM&t=499s)) | 要看帳號復原流程有沒有後門 | 抗釣魚需密碼學驗證器(綁定通道或網站名稱) |

通行密鑰是 FIDO2(WebAuthn + CTAP)的公私鑰挑戰回應,私鑰不離開裝置或同步鑰匙圈,沒有可被轉述的碼([FIDO Alliance](https://fidoalliance.org/passkeys/))。

### 核實

| 主張 | 時間 | 查到什麼 | 判定 |
|---|---|---|---|
| 14 分鐘、30 多代理、4.5 小時後發現 | [0:15](https://www.youtube.com/watch?v=HICIzKFRXKM&t=5s) | 只看到二手搜尋摘要,CNN 片段未讀 | ❓ |
| Palo Alto:人類指令間隔二十幾秒,AI 接手後 1.4 秒 | [4:47](https://www.youtube.com/watch?v=HICIzKFRXKM&t=277s) | [Unit 42](https://unit42.paloaltonetworks.com/autonomous-ai-agent-threat-campaigns/)(2026-11-24):中位數 23.9 秒對 1.4 秒(部分攻擊),7 到 9 月逾 10 個行動 | ✅ |
| 9 月一起勒索,人類兩週的活不到 10 小時,留 80 頁報告 | [5:16](https://www.youtube.com/watch?v=HICIzKFRXKM&t=306s) | [Unit 42](https://unit42.paloaltonetworks.com/ai-assisted-cyber-attack-inside-a-unit-42-investigation/):時間與 80 頁屬實;9/3 更新澄清是**入侵,不是勒索軟體** | ⚠️ 需修正 |
| Google 威脅情報:首次看到整套攻擊由 AI 自動跑完 | [5:43](https://www.youtube.com/watch?v=HICIzKFRXKM&t=333s) | 原文沒讀到 | ❓ |
| Instagram 2019 重設碼可分散請求繞過限次,賞金 3 萬美元 | [4:08](https://www.youtube.com/watch?v=HICIzKFRXKM&t=238s) | 只看到搜尋摘要 | ❓ |
| 微軟研究:開 MFA 風險少 99% 以上,密碼已外洩時少 98% 以上 | [7:36](https://www.youtube.com/watch?v=HICIzKFRXKM&t=446s) | [Microsoft Research](https://www.microsoft.com/en-us/research/publication/how-effective-is-multifactor-authentication-at-deterring-cyberattacks/):99.22% 與 98.56%,App 優於簡訊 | ✅ |

### 增補的應用案例:公司自查三問

1. 網頁、手機 API、舊版協定(IMAP 等)、密碼重設流程,**每個入口**都要求第二因素嗎?
2. 驗證碼端點是否依**帳號**限次,而不只依來源 IP?
3. 半夜三點的異常登入,誰會第一個知道([9:15](https://www.youtube.com/watch?v=HICIzKFRXKM&t=545s))?

## 應用案例

1. **週末做的小工具要上線:** 直接接 OIDC 登入(或現成的驗證服務),不要自己寫密碼重設、鎖定、外洩偵測。
2. **做「幫你整理行事曆」的 AI 助理:** 只申請唯讀 scope,refresh token 加密後存放、金鑰不與資料庫放一起,並提供「中斷連結」按鈕撤銷權杖。
3. **AI 生成的程式驗收清單:** 搜尋資料表有沒有 `password` 明文欄位;JWT 有沒有驗簽章與 `exp`;登出後舊權杖還能不能用。

## 附錄:查證紀錄

| 說法 | 判定 | 依據 |
|---|---|---|
| OAuth 用來「登入」 | 需修正 | OAuth 2.0 是授權框架;登入是 OIDC(RFC 6749、OpenID 基金會頁) |
| 第三方登入讓你不必存密碼 | 已核實(推論) | 密碼驗證在授權伺服器端進行 |
| 密碼應存單向雜湊 | 已核實 | OWASP Password Storage Cheat Sheet |
| JWT 簽章可防竄改、免查表 | 部分需修正 | 防竄改屬實(RFC 7519);撤銷與可讀性的代價影片沒講 |

RFC 6749 只讀了前 10 萬字元。

## 相關筆記

- [[ai-cryptography-lattice-papers-vs-joint-statement-why-qq]] — 底層密碼學這一層的近況
- [[cloud-engineering-fifteen-concepts]] — 雲端系統的基本概念,身分與權限是其中一環
- [[vibe-coding-security-threat-modeling]] — AI 寫出的應用要先做威脅建模
- [[mcp-2026-07-28-stateless-rewrite]] — 無狀態協定下授權怎麼處理
- [[claude-code-dont-ask-again-secrets-leak-checklist-why-qq]] — 金鑰與機密外洩的檢查清單
- [[scaling-web-architecture-bubble-tea]] — Session 放在哪裡影響水平擴充

## 來源

- 影片:https://www.youtube.com/watch?v=ihOMQ3LY3-Y
- [RFC 6749 OAuth 2.0](https://datatracker.ietf.org/doc/html/rfc6749)、[RFC 7519 JWT](https://datatracker.ietf.org/doc/html/rfc7519)、[How OpenID Connect Works](https://openid.net/developers/how-connect-works/)
- [OWASP Password Storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)、[OWASP Session Management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
- 第五節影片:[短信验证码挡得住 AI 黑客吗(Mia 码上 AI,2026-12-14,Whisper 轉錄)](https://www.youtube.com/watch?v=HICIzKFRXKM);[NIST SP 800-63B-4 驗證器章節](https://pages.nist.gov/800-63-4/sp800-63b/authenticators/)、[FIDO passkeys](https://fidoalliance.org/passkeys/)、Unit 42 兩篇與 Microsoft Research(連結見上表)
