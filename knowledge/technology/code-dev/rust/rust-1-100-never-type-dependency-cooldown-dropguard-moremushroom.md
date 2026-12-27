# Rust 1.100:never type 穩定、依賴冷卻期、DropGuard,以及升級前要檢查什麼

> 來源:多加蘑菇(2026-12-20,10:10);Rust 官方部落格與發布說明。
> ⚠️ **影片之後 Rust 1.101.0 已在 2026-12-24 發布**,現在升 stable 會拿到 1.101,不是 1.100。

## 重點整理

- never type `!` 終於穩定,任何型別位置都能寫;`Infallible` 變成 `!` 的別名。
- 破壞性改動:2015/2018/2021 edition 的 never type fallback 也從 `()` 改成 `!`(2024 本來就是)。
- 依賴冷卻期 `global-min-publish-age`:**預設關閉**,要自己開。
- `DropGuard` 穩定;Cargo 預設警告沒用到的依賴;build-dir 內部排法改了。
- 升級步驟:`cargo update`,CI 用新版跑過,再 `rustup update stable`。

## 1. never type([0:11](https://www.youtube.com/watch?v=hA2-0_DzYPk&t=1s))

`return`、`break`、`std::process::exit` 這類運算式一執行就跳走,不會算出值,型別就是 `!`。以前只能寫在函式回傳型別,現在可以寫在任何地方。

```rust
fn infallible_unwrap<T>(res: Result<T, !>) -> T {
    let Ok(v) = res;   // Err 不可能有值,不必寫
    v
}
```

![Rust Playground 執行 infallible_unwrap 的畫面](assets/rust-1-100-never-type-dependency-cooldown-dropguard-moremushroom/never-type-playground.jpg)

*影片在 Playground(stable 1.100.1)實跑,印出 42(2:17)。*

- `Infallible` 改為 `!` 的別名,所以用 `Infallible` 的舊 API 直接相容。
- fallback:前後文沒指定型別時,編譯器原本在舊 edition 挑 `()`,現在挑 `!`。少數情況會受影響(例如忽略泛型函式的回傳值),編譯器也可能判定更多程式碼到不了。
- 依賴套件因此編不過:先更新它,官方說修正多半已發布。

## 2. 依賴冷卻期([4:54](https://www.youtube.com/watch?v=hA2-0_DzYPk&t=284s))

惡意版本常在發布後幾小時到幾天內被抓到,所以先不碰太新的版本。

```toml
# .cargo/config.toml
[registry]
global-min-publish-age = "3 days"
```

![cargo update 列出被冷卻期擋下的版本](assets/rust-1-100-never-type-dependency-cooldown-dropguard-moremushroom/cooldown-output.jpg)

*官方範例:clap 4.6.9 發布才 2 天,先用 4.6.7(5:50)。*

只放行這一次:

```sh
CARGO_RESOLVER_INCOMPATIBLE_PUBLISH_AGE=allow cargo update clap --precise 4.6.9
```

影片沒講的限制:

| 限制 | 說明 |
| --- | --- |
| `cargo install` 不受保護 | 本體和依賴都忽略冷卻期;用 `cargo install foo@1.2.3` 鎖版本 |
| 已在 `Cargo.lock` 的版本 | 照用,不會被擋;強制放行的版本寫進 lock 後也會保留到下次重新解析 |
| 索引沒有 `pubtime` 的版本 | 永遠不擋 |
| 不是完整防線 | 依賴更新仍要檢查 |

其他設定鍵:`[registries.<name>] min-publish-age` 可對單一 registry 覆寫;`[resolver] incompatible-publish-age = "deny"`。

## 3. DropGuard([6:27](https://www.youtube.com/watch?v=hA2-0_DzYPk&t=377s))

不用另外定義型別實作 `Drop`,就能寫「離開範圍時收尾」。

```rust
fn parse_all(nums: &mut Vec<u32>, strings: &[&str]) -> Result<(), ParseIntError> {
    let len = nums.len();
    let mut nums = DropGuard::new(nums, move |nums| {
        nums.truncate(len);              // 失敗就切回原長度
    });
    for s in strings {
        nums.push(s.parse()?);
    }
    DropGuard::dismiss(nums);            // 成功:取回值,不跑 closure
    Ok(())
}
```

![parse_all 使用 DropGuard 的官方範例](assets/rust-1-100-never-type-dependency-cooldown-dropguard-moremushroom/dropguard.jpg)

*畫面:官方 `parse_all` 範例(7:22)。*

- `dismiss` 是關聯函式(`DropGuard::dismiss(g)`),避免和 `DerefMut` 解析到的方法撞名。
- 提早 `return`、`?`、預設設定下的 panic 都會跑 closure。
- 1.101.0 加了 lint `let_underscore_drop_guard`,抓用 `let _ =` 丟掉 guard 的寫法。

## 4. 未使用依賴警告與 build-dir([8:43](https://www.youtube.com/watch?v=hA2-0_DzYPk&t=513s))

![Cargo 的 unused dependency 警告](assets/rust-1-100-never-type-dependency-cooldown-dropguard-moremushroom/unused-deps.jpg)

*畫面:官方部落格的警告訊息(8:54)。*

- lint `cargo::unused_dependencies` 預設 `warn`,在 `Cargo.toml` 的 `[lints.cargo]` 控制。
- 只在建置到所有可能用它的 target 時才報,例如 `cargo check --bin foo` 不會;不檢查 `dev-dependencies`。
- build-dir(預設就是 `target`)內部改成依建置步驟分目錄。**自己到 `target` 裡翻檔案的腳本可能壞**;改用 Cargo 的 JSON 訊息取得產物路徑。

## 影片沒挑、升級前值得看的

- `Allocator` trait、`Global`、`System` 穩定,目前只有 `Vec`、`Box` 等能用;部分 `Box` impl 泛化後可能出現新的型別推斷錯誤。
- 設了環境變數 `CI` 時,incremental compilation 預設關閉。
- `cargo install` 預設用套件內的 lockfile,`--locked` 變成沒作用。
- 有裝 `git` 時,Cargo 預設用 git CLI 抓取。
- `if let` 中的 closure 捕捉更精確,可能出現新錯誤。
- **1.100.1(2026-11-27)** 修正一個型別認不出 `Iterator` 實作的回歸。

## 應用案例

- **CI 上的服務專案**:開 `global-min-publish-age = "3 days"`,例行 `cargo update` 自動避開剛發布的版本;緊急安全修補用環境變數單次放行。
- **批次匯入資料**:用 `DropGuard` 保證「全部成功或維持原樣」。
- **plugin 介面**:trait 要求回傳 `Result`,但某實作不會失敗,錯誤型別寫 `!`。
- **打包腳本**:升級前搜尋腳本裡寫死的 `target/debug/build/` 之類路徑。

## 附錄:查證紀錄

| 說法 | 判定 | 依據 |
| --- | --- | --- |
| never type 穩定、舊 edition fallback 改為 `!` | ✅ 已核實 | 部落格、發布說明 |
| `Infallible` 成為別名 | ✅ 已核實 | 發布說明 |
| 冷卻期預設關閉、設定鍵與範例版本號 | ✅ 已核實 | 部落格、Cargo config 文件 |
| 冷卻期就是「升上 1.100 就能用」 | ⚠️ 需補充 | 成立,但 `cargo install` 不適用 |
| `DropGuard`、未使用依賴警告、build-dir 改版 | ✅ 已核實 | 部落格、發布說明 |
| Playground 兩個執行結果 | ❓ 本機未重跑 | 只看到影片畫面;本機沒裝 Rust |
| 1.100 是最新版 | ⚠️ 已過時 | 發布說明:1.101.0(2026-12-24) |

旁白為頻道主聲音模型合成,腳本由 AI 協助撰寫(影片說明欄自述)。

## 相關筆記

- [[rust-rattle-zero-ai-coding-languages-72-rounds-hidden-tests-why-qq]] — Rust 與 AI coding 的語言比較
- [[expo-exact-agent-native-rust-app-framework-repo-radar]] — 用 Rust 寫的 App 框架
- [[dbx-rust-database-client-mcp]] — Rust 寫的資料庫客戶端

## 來源

- [Rust 1.100 發布(多加蘑菇)](https://www.youtube.com/watch?v=hA2-0_DzYPk):逐字稿取自 YouTube 字幕(含時間);插圖為影片畫面截圖,內含官方部落格(MIT / Apache-2.0)與 Rust Playground 畫面。
- [Announcing Rust 1.100.0](https://blog.rust-lang.org/2026/11/12/Rust-1.100.0/)
- [Rust 發布說明](https://doc.rust-lang.org/stable/releases.html)
- [Cargo config:global-min-publish-age](https://doc.rust-lang.org/cargo/reference/config.html#registryglobal-min-publish-age)
- [Cargo build cache](https://doc.rust-lang.org/stable/cargo/reference/build-cache.html)
