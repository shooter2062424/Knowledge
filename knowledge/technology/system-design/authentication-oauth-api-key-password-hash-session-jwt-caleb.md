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

- [[cloud-engineering-fifteen-concepts]] — 雲端系統的基本概念,身分與權限是其中一環
- [[vibe-coding-security-threat-modeling]] — AI 寫出的應用要先做威脅建模
- [[mcp-2026-07-28-stateless-rewrite]] — 無狀態協定下授權怎麼處理
- [[claude-code-dont-ask-again-secrets-leak-checklist-why-qq]] — 金鑰與機密外洩的檢查清單
- [[scaling-web-architecture-bubble-tea]] — Session 放在哪裡影響水平擴充

## 來源

- 影片:https://www.youtube.com/watch?v=ihOMQ3LY3-Y
- [RFC 6749 OAuth 2.0](https://datatracker.ietf.org/doc/html/rfc6749)、[RFC 7519 JWT](https://datatracker.ietf.org/doc/html/rfc7519)、[How OpenID Connect Works](https://openid.net/developers/how-connect-works/)
- [OWASP Password Storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)、[OWASP Session Management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
