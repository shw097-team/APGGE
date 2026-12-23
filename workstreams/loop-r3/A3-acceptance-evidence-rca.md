# Lane A3 — APGGE × AES 驗收／證據／Manifest／交叉對抗審查 RCA

- **Lane**：A3（驗收／證據／Manifest／交叉對抗審查）
- **工作區**：`C:\Projects\Agent_Workspace\APGGE_Workspace`（單一工作區、唯讀調查；唯一寫入本檔）
- **基線**：branch `main`、HEAD `4256dabc2a58c6f54822b5685194576017d6b330`；tag `v0.1.1` → `a8e9d66a5d93d67010e3dcc06700b3a24e74218e`；前一個 tag `v0.1.0` → `6d70f45`
- **對照輸入**：`source/AUDIO/APGGE × AES 全域工程落地鑑定報告.md`（下稱 R1）、`source/AUDIO/APGGE × AES 全量施工審查與正式驗收報告.md`（下稱 R2）、`source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md`（1,849 行，SHA-256 `12b36b20704e65eb7b1e1871e5c1a75c6723cd92fc8fed42c84ef85af4774e00`）
- **宣稱上限**：本檔為唯讀本地調查；無網路查詢、無憑證讀取、無 commit/push、無正式驗收權威。所有「head/工作樹」觀察以 HEAD commit 為主；工作樹併發變動另標時間。
- **審查時間戳**：2026-12-23 14:00–14:10（+08）。審查期間同一工作區有其他 lane 正在執行 r3 suite（`evidence/loop/r3/` 於 14:02–14:04 生成），並覆寫了 canonical `evidence/implementation/qa-report.json` 與截圖；本報告已把「HEAD 已提交證據」與「工作樹即時狀態」分開。

---

## 0. 給 Main 的裁決摘要

1. **35 REQ / 15 HG / 60 PG 的統計本身複算正確**：35 = 6 `PASS_LOCAL` + 19 `PARTIAL` + 10 `FAIL`；15 = 9 `PARTIAL` + 4 `FAIL` + 2 `NOT_VERIFIED`、正式 PASS 0；60 = 全部 `NOT_CONSUMED_NUMERIC_CALCULATOR_ONLY`。兩份報告抄錄無誤。
2. **但這三個投影不是執行結果的機器推導**：`scripts/build_r2_status.py` 以硬編碼 dict（L17 `REQ_STATUS`、L55 `HG_STATUS`）與固定模板（L109-118）寫出 TSV；`AMBP/acceptance/{requirements,cases,pg-capabilities}.tsv` 全部維持 `NOT_RUN`（122/122 cases、35/35 req、60/60 PG）；`verify_ambp.py` 只驗列數／欄位／狀態字彙／不出現裸 `PASS`。故「6/35 PASS_LOCAL」是 Main 的人工審計投影，不是任何已執行 raw case 的產物。
3. **抽樣到的本地執行證據大致真實且彼此一致**：HEAD 版 `qa-report.json` 68/68 assertions、9 截圖、3 款 `won`、0 console/page errors；`unit-final.txt` 5 檔 26 tests；`product-mutations.json` 5/5；`destructive-gap-tests.json` 49/49（屬驗證器結構變異，多數不移產品 runtime）；`verify-raw.json` 1,252/1,252（acceptance 730、bundle 129、loopr2 98…）；`deliverables/apgge-0.1.1-*.zip` 與 release readback 雜湊一致且 zip 完整。
4. **55% 的 E2E assertions 是截圖代理指標**（36/68 = 9 張截圖 × 4 項：存在/色板/亮度變異/邊緣）；Breakwater 有 9 次、Windforge 迴圈有 3 處 `debug.teleport`（共 12 行呼叫），並有 2 次直接 `__APGGE__.restart()` API；Holdout 勝局才是全鍵盤（箭頭/E/Enter）旅程。R2 有揭露且結論正確，但「場景定位」措辭偏輕；R1 完全未揭 teleport。
5. **FPS 交叉比對**：HEAD `qa-report.json` 為 3.0 / 2.8 / 4.5（SwiftShader），R1、R2 引用正確且未當成目標 GPU；但 repo 自身 `AMBP/r2/REGRESSION-REPORT.md` L69 仍寫 **4.1 / 4.3 / 1.5**，無任何證據檔支持，屬 stale／不可重算，兩份報告都漏抓此內部矛盾。FPS 本身跨次執行不穩定（併發 r3 E2E 得到 3.6 / 1.9 / 3.0），只能當觀察值。
6. **CI protected 與最新 CI run**：`R1` 宣稱 GitHub API 顯示 `main` `protected=false`、最新 run `51217826499` success；**本地 repo 沒有任何檔存此 run 或 branch protection/ruleset readback**（全 repo 只在兩份報告中出現該 run ID 與 protected）。本地機器可讀紀錄是 `H-R2-14 PARTIAL`：CI 修正 run 與 release 期 run 有記錄，但 ruleset/branch protection **still not verified**。結論「未證明受保護」成立；但「protected=false 可證明無 ruleset」不精確（GitHub branch `protected` 欄位不涵蓋 ruleset）。
7. **60 PG 定義**：藍圖附錄 A L902-967 明言每列是「需求覆蓋 ID／候選工具，非 60 個新套件或已通過的功能；按遊戲 GDD 標 required 或獨立批准 not-applicable」。R2 的「原藍圖要求的 60 項正式能力／0/60」與 R1 的「原藍圖要求的 60 項」把 coverage ID 過度具體化為 60 項必要能力；`pg-status.tsv` 也未做 required/N-A triage，只是把 repo 自建 60 個 numeric calculator 一律標未消費。事實「numeric calculator 存在、僅 main-menu 消費、game runtime 未消費、所有 PG 契約 NOT_RUN」成立。
8. **最重的證據鏈缺陷**（不改總裁決，但使 R2 不能當正式驗收憑證）：
   - **D1（高）** 硬編碼狀態投影（非 raw-derived）；
   - **D2（高）** `r2-remote-readback.json` 只驗到舊 commit `b033261`（280 blobs），卻被 `H-R2-16` 與 SELF-CHECK 用來背書 `a8e9d66` release 與後續 main；readback 無 `a8e9d66`/`4256dab`；
   - **D3（高）** 最新 CI run／`protected=false` 只存在於報告文字，未落盤 raw readback；
   - **D4（高）** `DELIVERY-MANIFEST.json` 以 Windows CRLF 工作樹位元組計算雜湊：289 檔中 **91 個文字條目在 LF checkout（Linux/CI）必然 DRIFT**；CI 只對 `/tmp` 新 manifest 自驗，從不驗 committed manifest；
   - **D5（中高）** 核心 receipts（verify-raw、mutations、secret-scan、qa-report 等）缺 commit SHA／run ID／runner／輸入 digest，不能獨立綁定 `4256dab`；
   - **D6（中）** REGRESSION-REPORT FPS stale（4.1/4.3/1.5 vs 3.0/2.8/4.5）；
   - **D7（中）** E2E 混合 teleport／直接 API 的範圍未在 R1／reconciliation 如實計數；
   - **D8（中）** 60 PG 模板化且缺 GDD required/N-A disposition；
   - **D9（中）** AES doctor receipt 的 `ambp_bundle.bundle_digest=532f425b…` 與 repo `AMBP/bundle/bundle.json` 的 `dbaaca94…` 不同，且未記錄 command/root，不能證明 repo bundle 被 AES 讀回；
   - **D10（中）** canonical evidence 就地可變：併發 r3 E2E 已覆寫 `qa-report.json` 與 8/9 截圖，工作樹 manifest 失效；untracked `evidence/loop/r3/*`、`source/AUDIO/*` 未入 manifest/source-inventory。
9. **整體裁決維持**：兩份報告的「v0.1.1 是真實可玩的 Three.js 參考切片；完整藍圖／正式驗收 FAIL-CLOSED」有充分證據，應保留；但它們引用的 35/15/60 統計只能當「R2 overlay 影像」，不能當「已執行驗收的 machine-derived truth」。建議對兩份報告做最小 errata（見 §7）。

---

## 1. 統計再核算與抽樣證據真偽／完整性

### 1.1 三個投影（以 HEAD commit 檔案實測）

| 投影 | 列數／ID | 狀態分布 | 與兩報告一致？ | 產生方式 |
|---|---|---|---|---|
| `AMBP/r2/requirements-status.tsv` | 35；REQ-APGGE-001..035 唯一 | `PASS_LOCAL` 6（003,004,027,028,030,032）／`PARTIAL` 19／`FAIL` 10 | 是 | `scripts/build_r2_status.py` L17-53 硬編碼 dict，L94-99 寫出 |
| `AMBP/r2/hard-gates-status.tsv` | 15；HG01..HG15 唯一 | `PARTIAL` 9／`FAIL` 4（HG07,08,12,15）／`NOT_VERIFIED` 2（HG09,10）；正式 PASS 0 | 是 | 同檔 L55-83 硬編碼 dict，L103-108 寫出 |
| `AMBP/r2/pg-status.tsv` | 60；PG01..PG60 唯一 | 全部 `NOT_CONSUMED_NUMERIC_CALCULATOR_ONLY` | 是 | 同檔 L109-118 固定模板（無 per-PG 判斷） |

**上游凍結驗收宇宙**（`AMBP/acceptance/`）：
- `requirements.tsv`：35 列，`state` 全部 `NOT_RUN`。
- `cases.tsv`：122 列，`state` 全部 `NOT_RUN`（含 35 REQ、15 HG、6 PG group、24 WP、T01–T24、BENCH、EDL、TOOL、GOV 等）；`raw_requirement` 為 `raw/<case>.json`，repo 內無對應已執行 raw 結果。
- `pg-capabilities.tsv`：60 列，`state` 全部 `NOT_RUN`；有 `candidate` 與 `source_locator`（N0 L6404…，blueprint_line 908…967）。
- `verify_ambp.py` L228 明定 `acceptance.cases.not_run_baseline`：construction baseline 必須維持 NOT_RUN；r2 檢查（約 L479-520）只驗 existence/count/fields/statuses 字彙/`no_bare_pass`；L546 `loopr2.tools.count >= 60` 等亦為結構檢查。
- `verify_claims.py` L42-58 只驗三個 TSV 列數、無裸 `PASS`、PG 必須全為該字串、掃描文件禁用詞。

**判定**：統計複算 **FACT**；「統計來自現行 AMBP R2 對帳」**FACT**；但這三者是 **Main 手寫 overlay（FACT，依原始碼）**，不是 raw-case 執行推導（FACT：all `NOT_RUN`）。因此 `6/35`、`0/15`、`0/60` 只能作「誠實意圖的人工分類」，不能作 acceptance evidence。

### 1.2 抽樣證據真偽／完整性（HEAD 版本，除另註明）

| 證據 | HEAD 實測 | 判定 |
|---|---|---|
| `evidence/implementation/qa-report.json` | verdict `PASS`；68 assertions 全部 `ok=true`；console_errors 0；page_errors 0；9 截圖；3 款遊戲 `status=won`；FPS `breakwater 3`、`windforge 2.8`、`holdout 4.5`；截圖 bytes `[501686,568274,247147,397238,1002093,948900,539372,570964,461577]` 與 9 PNG HEAD blob 及 manifest 一致 | **FACT**，但僅限本地 Windows Chrome 159 SwiftShader；無 commit SHA/run ID |
| `evidence/loop/r2/e2e-final.txt`、`evidence/implementation/e2e-final.txt` | 兩者同 SHA-256 `CDB161…`；68 assertions、9 screenshots、三款 `won`，FPS 同上 | **FACT** |
| `evidence/loop/r2/unit-final.txt` | 5 files／26 tests passed（breakwater 6、windforge 6、holdout 6、core 4、recipes 4） | **FACT** |
| `evidence/loop/r2/build-final.txt` | `tsc --noEmit && vite build` 成功，dist chunks 與目前 dist 對應 | **FACT**（HEAD 重建記錄；檔案本身無 commit） |
| `evidence/loop/r2/product-mutations.json` | `PRODUCT_MUTATIONS_REJECTED_LOCAL`；5/5 rejected、unexpected_pass []、reason_mismatch []；P01–P05 分別打 Breakwater state、Windforge state、recipes PG59/60、Breakwater gate、Holdout adjacent guard | **FACT**，產品層負向 oracle 有效；但只覆 5 個點 |
| `evidence/loop/r2/destructive-gap-tests.json` | `STRUCTURAL_PASS_ONLY`；49/49 rejected；目標分布 AMBP 39、orchestration 4、evidence 2、.github 1、DAG.tsv 1、sbom.json 1、src 1（僅 M49 遊戲 world 注入 Math.random）；before 為 42/42 | **FACT**，屬 **verifier/結構** 變異，非 49 個產品行為 oracle |
| `evidence/loop/r2/verify-raw.json` | verdict `STRUCTURAL_PASS_ONLY`；`checks_total=1252, checks_passed=1252, errors=[]`；`can_accept_mission=false`, `host_authenticity_verified=false`, `evidence_environment=TEST_ENV_ONLY`；分組：acceptance 730、bundle 129、loopr2 98、no_placeholder 90、master 86、taskdag 52、contract 15、source 14、evidence 9、r1 8、governance 7、root 6、openspec 5、orchestration 2、ci 1 | **FACT**（結構）；非產品／正式驗收 |
| `evidence/loop/r2/verify-claims.txt` / `verify-rights.txt` / `secret-scan.json` | `PASS_LOCAL` errors []；rights `LOCAL_STRUCTURAL_PASS_WITH_LICENSE_HOLD`；secret `CLEAN`、263 text files、findings [] | **FACT**，皆自限本地 lint；非法律/OSV/安全審計 |
| `evidence/loop/r2/source-hashes.json`、`evidence/source/source-inventory.json` | 3 個 Owner source hash 與 live `source/` 檔一致；藍圖 163,711 bytes／1,849 行／`12b36b…` | **FACT** |
| `source/AUDIO/` 兩份報告 | untracked；sha256 R1 `319383d7…`（25,602 bytes）、R2 `59e1d1ef…`（19,515 bytes）；不在 source-inventory（只登 3 個 Owner sources）／manifest | **FACT（存在）**；canonical 地位未定 |
| `evidence/loop/r2/aes-doctor-ckrs.json`、`ckrs-version.json`、`evidence/toolchain/*` | doctor `ok=true`、profile `aes-joint`、version `0.11.0`、CKRS 0.6.0 tree `6ec12a4d…`；**但** `ambp_bundle.bundle_digest=532f425b…`、revision `2026.12.22-r12`，repo `AMBP/bundle/bundle.json` 為 `dbaaca94…`、revision `2026.12.23-r1-apgge-ambp` | **FACT（兩 digest 不同）**；receipt 未記錄 command/root/inputs，不能證明檢查的是 repo bundle（D9） |
| `AMBP/bundle/discovery.json` | 10 個 items，`refs` 全部 `[]` | **FACT**（SOURCE-REVERSE 已登 HOLD） |
| `evidence/github/r2-remote-readback.json` | `verdict REMOTE_MATCH`、`verified_commit_sha b0332615…`、`remote_blob_count 280`、local manifest 279；`local_manifest_sha256 689e58…` ≠ `remote_manifest_sha256 421719…` 但 `manifest_byte_match true`（因程式做 LF normalize） | **FACT（只到 b033261）**；stale／呈現易誤讀（D2） |
| `evidence/release/v0.1.1/{github-release.json,readback.json}` | Release ID 493839990、tag `v0.1.1`、`draft=false`、`prerelease=false`、published_at `2026-12-23T01:12:36Z`；4 assets 的 GitHub `digest: sha256:…` 與 local `deliverables/` 檔案及 readback 期望值一致；CI 記錄 main run 51215958178 success、tag run 51215997687 attempt 2 success（初始失敗註記為 SwiftShader W 鍵時序 flake） | **FACT（本地 JSON 與本地 deliverables 一致）**；GitHub 線上狀態本身本 lane 未重抓 → UNVERIFIED |
| `deliverables/apgge-0.1.1-*.zip` | web 20 entries、source 94、evidence 106；`testzip()` 無壞檔；SHA-256 與 readback/github-release digest 一致 | **FACT** |
| `AMBP/r2/REGRESSION-REPORT.md` L69 | 寫 `Breakwater 4.1, Windforge 4.3, Signal Vault 1.5`；repo 無任何 qa/json/log 支持此三數；與 qa-report HEAD 3/2.8/4.5 矛盾 | **STALE／不可重算（D6）** |

### 1.3 60 PG 與 Blueprint 定義（L902-967）

- Blueprint L904 原文：「每列是需求覆蓋 ID/候選工具，非 60 個新套件或已通過的功能；按遊戲 GDD 標 required 或獨立批准 not-applicable，綁實際 recipe/runtime evidence + HG；各行均 NOT_RUN。」
- `src/engine/recipes.ts`：`defineRecipe("PG01"…)` 共 **60 個唯一 id**，每個有 `(seed) =>` finite numeric vector；`src/main-menu.ts` 只 import 顯示（L2、L46、L92-93），`git grep recipes HEAD -- src/games src/engine` 無遊戲消費；各遊戲 scene 用 `geometry.ts` 10 個 builder 與 `materials.ts` 12 家族（實測 10/12 正確）。
- `AMBP/r2/pg-status.tsv` 60 列 evidence 全部只寫 `src/engine/recipes.ts; src/main-menu.ts`，無 per-PG recipe 行號、seed output digest、required/N-A；是模板，不是逐項鑑定。
- 結論：**FACT**「60 個 numeric calculator 存在且未被 runtime 消費」；**非 FACT 而是過度具體化**：「原藍圖要求 60 項都必須被消費／60 項必要能力 0/60」（藍圖容許依 GDD required 或核准 N/A，但 repo 也未做這個 triage）。

---

## 2. QA/E2E、digest、manifest、release/CI readback 可證範圍與缺口

### 2.1 E2E 可證範圍（`tests/qa/e2e.mjs` HEAD）
- **36/68** assertions 只是 9 張截圖 × 4 項代理指標（bytes non-empty、12-bit color variety、luma std、edge energy）；其餘 32 條為選單/launch/mute/按鍵/存檔 fail-closed/HUD 點擊/won/geometry/PLAY AGAIN/零錯誤。兩報告只引「68 assertions」未列組成（D7）。
- **Breakwater**：`debug.teleport` L214,224,248,263,266,269,277,280,283（9 處）送到 hazard、每個 cell、breaker、extraction；真按鍵只有 `w` 小位移斷言（L192-203）、`e` 互動、HUD save/restart/load、`[data-end="restart"]` 點擊；L256 直接 `window.__APGGE__.restart()`。導航/碰撞/步行/危險路徑被 teleport 取代，非只「場景定位」。
- **Windforge**：L340/348/357 勝局迴圈 teleport 到敵人/礦石再按 `f`/`e`；L329 直接 `__APGGE__.restart()`；僅一次 `d` 位移斷言（L309-320）。
- **Holdout**：L423-483 以真箭頭/`e`/`Enter` 打到 `won`；L414 `debug.move(far)` 僅測非相鄰拒絕。→ Holdout 旅程最強；A/B O2/HG03 僅 `PARTIAL`（HG03 明拒 direct state injection/scenario skip）。
- **Receipt 缺口**：`qa-report.json` 只有 started/finished、base_url、chrome_path；e2e-final/unit/build/verify-raw/mutations 無 commit SHA、run ID、command、輸入 digest。截圖非決定性：併發 r3 run 後 FPS 3.6/1.9/3.0、9 PNG 中 8 張 bytes 全變（01-menu 不變）。
- **工作樹併發觀察（14:02–14:08）**：r3 E2E 改寫 tracked `evidence/implementation/qa-report.json` 與 8/9 PNG；untracked `evidence/loop/r3/*`（build/e2e/unit/product-mutations/secret-scan/verify-claims/verify-raw/verify-rights）與 `source/AUDIO/` 2 報告。manifest 289 檔 vs live 約 299+；首次查 6 PNG drift + 9 unlisted，後續 9 tracked 變更 + unlisted。canonical evidence 可變（D10）。

### 2.2 FPS 可證範圍
- 可證：HEAD `qa-report.json` 在 local Chrome 159/SwiftShader 記錄 3 / 2.8 / 4.5（45–99 frames、4.1–8.5 s）。不可證：目標 GPU、p50/p95/p99、memory、cold/hot load、FPS 穩定；receipt 無 renderer 字串/`chrome://gpu`。
- `REGRESSION-REPORT.md` L69 的 4.1/4.3/1.5 無 receipt 支持（D6）；兩報告未引用它，故 R1/R2 數字正確，但 R2 內部摘要 stale。

### 2.3 Evidence digest 與 receipts
- 強項：HEAD `DELIVERY-MANIFEST.json`：289 files（= HEAD tracked 290 扣 manifest 自身）、25,472,577 bytes、`manifest_digest fb309800…` 重算一致；含 3 source、9 workstreams r1/r2、7 deliverables、91 evidence 檔。
- 弱點：receipt 無 commit/timestamp/command/env/input digest（D5）；`qa-report` 有時間但無 commit/run id；`before/history/red` 無 digest，難重建時序。唯一 commit 綁定是 manifest 本身。

### 2.4 Manifest 跨平台缺陷（D4）
- `core.autocrlf=true`、無 `.gitattributes`。manifest 對 **91 個文字檔**用 CRLF 工作樹 bytes 算 sha256（例 `AMBP/acceptance/build-summary.json`：manifest 252 B `ec5b0336…` vs `git show HEAD:` 241 B `d39fb7d3…`）。其餘 198 檔 LF/二進位不受影響。Linux checkout（autocrlf=false）必 91 `DRIFT`。
- CI `validate.yml` 跑 `build_r2_status.py`、`generate_sbom.py`、claims/rights/secret、verify_ambp、test_mutations、`npm ci`、test_product_mutations、build、unit、e2e、package；manifest 只寫 `/tmp/delivery-manifest-ci.json` 並驗該 `/tmp` 檔，**從不驗 committed manifest**。CI 綠≠shipped manifest 可重現（HG14 缺口）。
- 工作樹即時 manifest drift 見 §2.1（r3 併發未經 Main 重建）。

### 2.5 Release／CI readback 可證範圍
- **Release assets（強）**：`github-release.json` 4 assets `digest: sha256:…`+size 與 local deliverables 一致；本地 zip `testzip` 乾淨（entries 20/94/106）；local tag `v0.1.1` → `a8e9d66`；readback 記 ID 493839990、CI run IDs。
- **遠端 commit/tree 綁定（弱，D2）**：`r2-remote-readback.json` 只覆 `b0332615…`（blob 280、manifest 279、required paths 仍含 0.1.0 deliverables）；不含 `20e266a`（CI 順序修正+script）、`a8e9d66`（v0.1.1 release）、`114a6d2`、`4256dab`。`SELF-CHECK-REPORT.md` L23-27 卻以 b033261 readback 並稱「later evidence-only commit may advance main」；`RESIDUAL-HOLDS.md` L22 H-R2-16 `CLOSED_REMOTE_MATCH` 引它與 release readback 背書 `a8e9d66` → 證據錯配。local `origin/main` tracking ref = 4256dab（未 fetch 驗新鮮度）。
- **CI（弱）**：workflow 定義 verify job + aggregate gate（needs verify、result 必須 success；actions 以 SHA pin）只證步驟內容，不證 run 成功。本地 README/CLOSEOUT/readback 記 release 期 main run 51215958178、tag run 51215997687 attempt2；**run 51217826499 與 `protected=false` 全 repo 僅出現在兩報告**（grep 命中）；`H-R2-14` 本地為 `PARTIAL`、ruleset/branch protection not verified。branch API `protected` 不涵蓋 repository rulesets，required checks/merge queue 亦未 readback。

---

## 3. 兩份報告交叉對比（充分證據／過度／不足／矛盾／定位不精確）

| # | 主題 | R1（全域鑑定） | R2（全量審查） | Repo 實證 | A3 判定 |
|---|---|---|---|---|---|
| 1 | 總裁決「未完成／FAIL-CLOSED」 | 是 | 是 | 0/15 formal；cases 全 NOT_RUN；RESIDUAL holds；無 B/C、PG runtime、target GPU、FSAR | **充分證據，維持** |
| 2 | v0.1.1 可玩 Three.js 切片、3 原型、10 builder、12 材質、Release | 是 | 是 | 源碼+qa-report+release readback+deliverables 一致 | **充分證據** |
| 3 | 35/15/60 統計 | 6/19/10；0/15；0/60 | 同 | TSV 一致；但 generator 硬編碼、cases 全 NOT_RUN | **數字正確；來源等級高估（未披露人工投影）** |
| 4 | E2E teleport | **未提** | §4 正確指出 A/B 用 teleport 定位、真按鍵存在、非純玩家旅程 | 12 行 teleport、2 直接 restart、36/68 截圖代理 | **R2 有揭露且結論正確，但「場景定位」偏輕（實際取代導航）；R1 論述不足** |
| 5 | FPS | 3.0/2.8/4.5 SwiftShader、非 GPU | 同 | HEAD qa-report 相符；REGRESSION L69 為 4.1/4.3/1.5 | **兩報告引用正確、邊界正確；都漏抓 repo 內 stale** |
| 6 | CI existence/success | 引 run 51217826499、protected=false | 同 | 無本地 receipt；H-R2-14 PARTIAL/not verified | **「未證明受保護」成立；run success 與 protected=false 本地 UNVERIFIED；protected=false 不排除 ruleset** |
| 7 | 60 PG 定義 | 稱「原藍圖要求的 60 項正式能力」 | 稱「原藍圖 60 項 PG 能力」／「必要 PG 項目」 | Blueprint L904：coverage ID/candidate tool，required 或 approved N/A per GDD，非 60 mandatory | **否決結論成立；「60 項皆必要」定位不精確；都未指出 required/N-A triage 缺失** |
| 8 | Release v0.1.1/tag/commit | a8e9d66；其後 2 commits 含時序修正 | HEAD 4256dab、message 相符 | git log/tag 相符 | **充分證據**；未揭 readback stale |
| 9 | AES/CKRS 本地 readback | doctor ok、CKRS 0.6.0 tree、無 host attestation | 同＋compiler 0.5.0 契約 vs pa-ases 0.1.0、7-file drift | 本地檔相符；doctor bundle digest ≠ repo bundle | **論述有據且保守**；未提 D9 binding 缺口 |
| 10 | 24 WP／Oracles 表 | 明示是分析判定非官方統計 | 未明示同 caveat；按 work-packages.tsv 自判 | repo 無 WP/Oracle 狀態投影；work-packages 26 列（24+08a/13a）全 NOT_RUN | **分析判斷非機器可核**；R1 揭露較佳；WP15 標 FAIL 與 HG 9/4/2 粒度不精確 |
| 11 | 外部讀取過程（CNPGP v0.2.2、AES repo、CKRS skills、GitHub Connector） | 自述 | 自述 | 本地無收據；僅 AES 0.11.0/CKRS 0.6.0 readback | **UNVERIFIED（程序自述）**，不計入本地證據鏈 |
| 12 | 圖片/法務免責 | 有明示示意非 repo 截圖 | 無圖 | — | 無害 |

**小結**
- **充分**：完整藍圖未完成、v0.1.1 切片真實、PG numeric unconsumed、B/C 未做、O4/GPU/FSAR 未驗、release assets 一致、AES 本地 readback 非正式接受。
- **過度**：兩報告「原藍圖要求 60 項能力」（忽略 L904 required/N-A）；R1 把 CI run 細節與 `protected=false` 當已查事實但 repo 無 readback。
- **不足**：兩者都未提 6/35 是硬編碼人工投影+122 cases 全 NOT_RUN；未提 REGRESSION FPS stale；未提 manifest CRLF/CI 不驗 committed manifest；未提 H-R2-16 readback 只覆 b033261；未提 doctor bundle digest 不綁 repo bundle；R1 未提 teleport。
- **矛盾（皆在 repo 內部而非兩報告主裁決）**：REGRESSION FPS vs qa-report；H-R2-16 引用 vs readback 覆蓋；manifest hash vs LF blob；SELF-CHECK「evidence-only」vs 20e266a/a8e9d66 非 evidence-only。

---

## 4. 證據鏈具體缺陷與嚴重度

| ID | 缺陷（FACT） | 定位 | 嚴重度 | 影響 |
|---|---|---|---|---|
| D1 | 35/15/60 由 `build_r2_status.py` 硬編碼/模板產生；上游 122 cases、35 req、60 PG 全 NOT_RUN；verifier 只驗形狀 | `build_r2_status.py` L17-118；`verify_ambp.py` L228、~482-518；`verify_claims.py` L42-58 | **高** | 6/35 PASS_LOCAL 不能當執行證據；R2 百分比是審計意見 |
| D2 | `r2-remote-readback.json` 只覆 `b033261`（280 blobs/279 manifest），被 H-R2-16/SELF-CHECK 用來背書 `a8e9d66`/後續 main；後續 20e266a、a8e9d66 非 evidence-only | `evidence/github/r2-remote-readback.json`；`RESIDUAL-HOLDS.md` L22；`SELF-CHECK-REPORT.md` L23-31 | **高** | v0.1.1 release commit 與 HEAD 無同 digest 遠端綁定；H-R2-16 closure 不成立 |
| D3 | run `51217826499`、`protected=false`、job success 未落盤 raw GitHub API readback；本地 H-R2-14 為 PARTIAL/not verified | 兩報告；`RESIDUAL-HOLDS.md` L20 | **高** | 現行 CI 綠/無保護無法由 repo 重驗；protected 欄位亦不涵蓋 ruleset |
| D4 | Manifest 以 CRLF 工作樹 bytes 雜湊 91 個文字檔；HEAD blob 為 LF；LF checkout 必 91 DRIFT；CI 只驗 `/tmp` 新 manifest 不驗 committed | `DELIVERY-MANIFEST.json`；`build_manifest.py` L19-28/47-64；`validate.yml` | **高** | 跨平台 digest 綁定/HG14 不成立；外部 clone 驗 manifest 白失敗 |
| D5 | 核心 receipts 無 commit SHA/run ID/command/runner/input digest（多數連 timestamp 也無）；僅 manifest 間接綁定 | `evidence/loop/r2/*.json`、`qa-report.json` | **中高** | 無法證明 receipt 對應 4256dab；重跑無 run id（併發 r3 已證同路徑會變） |
| D6 | REGRESSION-REPORT FPS 4.1/4.3/1.5 與 qa-report 3/2.8/4.5、e2e-final 不符，且無其他證據檔支持 | `REGRESSION-REPORT.md` L69 | **中** | R2 人工摘要不可重算；外部引用會得錯數字 |
| D7 | 36/68 assertions 是截圖代理；Breakwater 9 處、Windforge 3 處（迴圈）teleport；2 直接 `restart()` API；R1 未提、R2/reconciliation 措辭輕描 | `tests/qa/e2e.mjs` L214-284,329,340-363,414；`ACCEPTANCE-RECONCILIATION.md` §4 item 6 | **中** | O2/HG03 只能 PARTIAL；「完整旅程/movement」字句過度 |
| D8 | 60 PG 全列同一模板、僅 main-menu 顯示 numeric calculator；無 per-PG 行號/digest、無 required/N-A triage；報告稱 60 必要能力 | `build_r2_status.py` L109-118；`pg-status.tsv`；`recipes.ts`；blueprint L904 | **中** | 「0/60」不能當 GDD 需求完成度；需重述 |
| D9 | AES doctor `ambp_bundle.bundle_digest=532f425b…`（rev 2026.12.22-r12）≠ repo `dbaaca94…`（rev 2026.12.23-r1-apgge-ambp）；無 command/root/inputs | `evidence/loop/r2/aes-doctor-ckrs.json`；`AMBP/bundle/bundle.json` | **中** | 不能證明 repo bundle 被 AES 讀回/綁定；REQ-006/003 證據弱 |
| D10 | Canonical evidence 就地可變；併發 r3 E2E 覆寫 tracked qa-report/8 PNG；untracked `evidence/loop/r3/*`、`source/AUDIO/*` 未列 manifest/source-inventory；工作樹 manifest 失效 | 14:02–14:08 現場；`git status` | **中** | 證據不可變性（HG14）與單一 writer 紀律受挑戰 |
| D11 | 狀態表 evidence 混 glob/shorthand（REQ 15/67 tokens、HG 8/29，如 `tests/unit/*`、`workstreams/loop-r2/A6..A8`、`evidence/loop/r2/*`），無行號/sha；discovery.json 10/10 refs 空 | 三個 status TSV；`SOURCE-REVERSE-SUPPLEMENT.md` | **低中** | 可追溯性不足；外部 AI 難抽樣（已列 H-R2-15） |
| D12 | r2-remote-readback JSON `local_manifest_sha256`≠`remote_manifest_sha256` 卻 `manifest_byte_match:true`，未註 LF normalize | `evidence/github/r2-remote-readback.json` | **低** | 呈現易誤讀為矛盾 |
| D13 | Secret/rights/claims 皆結構 lint；secret 僅 263 text files；無 OSV/REUSE/法務（R2 已明示） | `evidence/loop/r2/*`；H-R2-01/02 | **低（已揭露）** | 不得當正式安全/權利證據；裁決已 FAIL/HOLD |
| D14 | SELF-CHECK L21 只列 local commits 到 a8e9d66「plus post-release evidence commit」，漏 4256dab 為 code/test 時序變更 | `SELF-CHECK-REPORT.md` L21-27 | **低** | 敘述不一致；小修 |

---

## 5. FACT / HYPOTHESIS

### FACT（本地可直接重驗）
- F1：HEAD `4256dab`、v0.1.1 tag `a8e9d66`；其後 114a6d2（readback/closeout）、4256dab（E2E timing）。
- F2：35/15/60 列數與分布如 §1.1；122 cases、35 req、60 PG 全 `NOT_RUN`。
- F3：`build_r2_status.py` 硬編碼 REQ/HG dict、固定 PG 模板；`verify_ambp`/`verify_claims` 只驗結構。
- F4：HEAD `qa-report.json` 68/68、9 截圖、3 won、0 errors、FPS 3/2.8/4.5；36/68 截圖代理；e2e.mjs 12 行 teleport、2 直接 restart。
- F5：REGRESSION L69 FPS 4.1/4.3/1.5 無支持。
- F6：manifest 289 檔、digest `fb309800…` 自洽，但 91 文字條目以 CRLF 雜湊；CI 只生成/驗 `/tmp` manifest。
- F7：r2-remote-readback 只驗 `b033261`；release readback 4 assets 與 local 0.1.1 deliverables 一致；H-R2-16 引用錯配。
- F8：recipes.ts 60 個唯一 PG defineRecipe/compute；僅 main-menu import；game runtime 未消費。
- F9：blueprint L904 明定 60 列為 coverage ID/候選工具、依 GDD required 或核准 N/A、全 NOT_RUN。
- F10：兩報告 untracked、未入 source-inventory/manifest；併發 r3 已改寫 canonical qa-report/8 PNG。

### HYPOTHESIS（合理，無單一直接證據）
- H1：R2 人工狀態原意是忠實摘要 A6/A7/A8 findings，無偽造故意；但硬編碼無法防漂移（D1 根因）。
- H2：REGRESSION 的 4.1/4.3/1.5 可能來自較早、未保存/被覆蓋的 E2E run；非惡意但為 stale 複製（D6）。
- H3：報告 `protected=false` 可能來自 GitHub branch API 當前回應；該欄位只看 classic protection，不能證明無 repository ruleset（D3）。
- H4：doctor `ambp_bundle_digest 532f425b…` 可能是 AES runtime 內建 AMBP 2026.12.22-r12 bundle，非 repo bundle；若真，REQ-006 只證 AES 自身 doctor ok（D9）。
- H5：併發 r3 E2E 是 Main/其他 lane 的驗證回合，非攻擊；但把 canonical `evidence/implementation/` 當可重複覆寫輸出，會在每次重跑破壞 manifest 與外部引用（D10）。

---

## 6. RCA 根因

| 根因 | 機制 | 對應缺陷 |
|---|---|---|
| RC-A **自我證言投影** | 單一 Main 為求不偽造 PASS 而人工填三張狀態表，但把授權/來源寫進 generator 常數而非由 raw-case/外部 receipt 推導；verifier 只驗列數與禁裸 PASS → 誠實靠作者不是靠計算。 | D1, D8, D11 |
| RC-B **收據與可變路徑耦合** | canonical evidence 固定路徑被反覆覆寫；receipt schema 無 commit/run id/input digest；manifest 以當下 bytes 雜湊且未正規化行尾；CI 只驗新 `/tmp` manifest。 | D4, D5, D10, D12 |
| RC-C **Readback 時序漂移＋closure 超賣** | GitHub readback 在 b033261 做一次即當長期證據；之後 20e266a/a8e9d66/114a6d2/4256dab 改變 tree；H-R2-16 仍以 b033261 readback 涵蓋 a8e9d66；現行 run/protection 只在報告端即時查、未落盤。 | D2, D3, D14 |
| RC-D **敘事摘要未再生成** | REGRESSION FPS 手寫於舊 run 後未隨 qa-report 重生；claim lint 不檢查 R2 摘要與 receipt 數值一致。 | D6 |
| RC-E **驗證手段與宣稱邊界混寫** | E2E 為 SwiftShader 穩定性用 teleport/直接 API，assertion 數膨脹（36/68 proxy）；R2 稱「定位邊界」、R1 未提；HG03 明禁 direct skip，只能 PARTIAL。 | D7 |
| RC-F **藍圖語意壓縮** | 把 60 列 coverage ID 直接等同 60 項必要能力，忽略 GDD required/N-A 分支；因無 triage 只能模板 0/60。 | D8 |
| RC-G **Canonical evidence 併發覆寫** | r3 併發 E2E 直接覆寫 tracked `evidence/implementation/*`，manifest 未同步。 | D10 |

---

## 7. 最小修補方案（不重做、不移 tag、保留 FAIL-CLOSED 裁決）

1. **D1 狀態投影誠實化**：新增 `AMBP/r2/status-inputs.json`（每列 id/status/evidence_paths/source_locator/reviewer/date），`build_r2_status.py` 只投影不內嵌常數；`verify_ambp` 加「移除 input 或改一列 status 必失敗」推導檢查。或最小：在 RECONCILIATION＋兩報告加註「狀態為 Main 人工審計投影，非 raw-case；122 cases 全 NOT_RUN」。
2. **D2/D3/D14 readback 補件**：抓並存 raw JSON（含 `captured_at` 與回應 sha256）：`GET /repos/shw097-team/APGGE/commits/main`、`git/trees/<HEAD>?recursive=1`、`branches/main`（protected）、`rulesets`、`actions/runs`（head_sha=HEAD）、`git/ref/tags/v0.1.1`；憑證只入程序記憶體/環境變數，不落盤。`H-R2-16` 拆 `b033261` 與 `a8e9d66` 兩筆 closure；SELF-CHECK 更正「evidence-only」敘述並把 4256dab 列入 local commits；報告 errata 註明 `protected=false` 不涵蓋 ruleset、run 51217826499 必須指向新 readback。
3. **D4 manifest**：`build_manifest.py` 對文字檔先 `data.replace(b"\r\n", b"\n")` 再 hash（記錄 `hash_policy:"text_lf"`，bytes 記正規化後大小），或加 `.gitattributes` `* text=auto eol=lf` 後重建；CI 新增 `build_manifest.py --root . --out DELIVERY-MANIFEST.json --verify` 必驗 committed manifest（需先確認 `build_r2_status`/`generate_sbom` 輸出 byte-deterministic）。
4. **D5 receipt binding**：核心 JSON 加 envelope `commit_sha/generated_at/command/runner/inputs_sha256`；`qa-report.json` 加 `head_sha`、`run_id`、`e2e_script_sha256`、`dist_digest`、`screenshots_sha256`。E2E 每次輸出至新 run dir（`evidence/loop/r<n>/<run-id>/`），不就地覆寫 canonical，Main 選定後随 manifest 一次 commit。
5. **D6 FPS 敘事同步**：把 REGRESSION L69 改成「`evidence/implementation/qa-report.json` 記錄 SwiftShader observed FPS：3.0/2.8/4.5（單次 run、非目標 GPU；跨 run 波動）」，或移除固定數字。加 lint：`AMBP/r2/*.md` 的 FPS 數字必須與 qa-report 一致或標 `NOT_RECEIPT`。
6. **D7 E2E 揭露**：RECONCILIATION §4 item 6 / SELF-CHECK / REGRESSION 明列「Breakwater 9 處、Windforge 3 行（迴圈多次）teleport；2 直接 `restart()`；Holdout 全鍵盤；A/B 導航由 QA teleport 取代；O2/HG03 PARTIAL」。後續可加 env-gated no-teleport journey（`APGGE_E2E_STRICT=1` 禁 `debug.teleport`/直接 restart）逐步縮小缺口，不阻斷本次。
7. **D8 PG 定位**：所有文件把「原藍圖要求 60 項」改為「藍圖附錄 A 60 列 PG coverage ID／候選工具；repo 自建 60 個 numeric calculator 未消費；GDD required/N-A triage 未做（HOLD）」；`pg-status.tsv` 每列補 `blueprint_line`（908…967）與 recipes.ts 對應行號/digest，加 required/N-A 欄位。
8. **D9 AES doctor 綁定**：在 `evidence/loop/r2/` 加 `aes-doctor-context.json`（command/root/cwd/expected_bundle_digest/actual_repo_bundle_digest `dbaaca94…`）並說明 `532f425b…` 是否 AES runtime 內建 AMBP；若 doctor 可帶 repo root 就重跑。文件註明 doctor 只證 AES 0.11.0 runtime + CKRS 0.6.0 binding，不綁 repo bundle、不構成正式接受。
9. **D10 工作區收斂**：決定 `evidence/loop/r3/*` 與 `source/AUDIO/*` 是否 canonicalize；納入則重建 manifest、更新 source-inventory/README（明示兩報告為 untracked review input 非 frozen Owner source）；不納入則移出或加 `.gitignore`。修訂規則：重跑 E2E 絕不就地覆寫 `evidence/implementation/`；canonical 升級只由 Main 單一 commit＋manifest。
10. **報告 errata**：R1 加註「未披露 E2E teleport 範圍」「CI run 51217826499/protected=false 為外部即查未存 receipt」「6/35 為 R2 人工投影」；R2 加註「60 列為 coverage ID、required/N-A triage 未做」「WP/Oracle 表為分析判斷」「6/35 人工投影」「H-R2-16 readback 只覆 b033261」。

---

## 8. 回歸 Oracle（修補後必可重跑、fail-closed）

| O-ID | 測項 | 輸入／動作 | 期望 |
|---|---|---|---|
| O-1 | Status derivation | temp copy 移除 `status-inputs.json` 或改一列 status | verifier/build 必 FAIL；未修前應 FAIL 以抓舊硬編碼 |
| O-2 | Evidence locator | evidence token 若 glob/不存在 | FAIL；要求實檔＋行號或 file sha256 |
| O-3 | LF manifest verify | temp copy `autocrlf=false`（LF）不改 manifest 跑 `build_manifest --verify` | 必須 PASS；未修前報 91 DRIFT（負向 fixture 驗 detector） |
| O-4 | Committed-manifest gate | CI `build_manifest --verify`；mutation 改 README 一行不更新 manifest／加 untracked evidence | CI 必紅；不改則綠 |
| O-5 | Receipt binding | schema 檢查必要欄位 `commit_sha/generated_at/command`；把 commit_sha 改錯 | FAIL (mismatch/stale) |
| O-6 | Stale FPS lint | 掃 AMBP/r2/*.md 固定 FPS 對照 qa-report；fixture 放 4.1/4.3/1.5 | FAIL；正確 3.0/2.8/4.5 + SwiftShader 註記或無固定數字 PASS |
| O-7 | E2E disclosure | 數 e2e.mjs teleport/直接 restart 次數對照文件；fixture 寫「完整 real-input journey」 | 不一致 FAIL；修文後 PASS |
| O-8 | PG framing | claims lint 禁「原藍圖要求 60 項／60 項必要能力／60 mandatory」；pg-status 需含 blueprint_line + required/N-A | 命中 FAIL；修正 PASS |
| O-9 | Readback binding | `H-R2-16`/v0.1.1 spec 要求 readback `verified_commit_sha == tag target commit`；mutation 改 b033261 | FAIL (stale readback) |
| O-10 | Remote readback completeness | schema 檢查 `captured_at/verified_commit_sha/protected/rulesets/actions_runs` | 缺欄位 FAIL；有 PASS |
| O-11 | Doctor bundle binding | context 記錄 repo bundle digest 並比對 bundle.json | 缺 context FAIL；一致或明示不同且綁 repo digest PASS |
| O-12 | Canonical immutability | temp copy 改 tracked qa-report 不更新 manifest | manifest verify 必 FAIL；CI pre-commit 攔截 |
| O-13 | Release asset cross-check | local deliverables sha/size vs github-release.json assets digest vs readback | 全一致 PASS；任一差 FAIL |
| O-14 | Full suite baseline | 修後重跑 build/unit/e2e/verify_ambp/test_mutations/test_product_mutations/claims/rights/secret/package/manifest verify | 全 exit 0；verdict 仍 `TEST_ENV_ONLY/STRUCTURAL_PASS_ONLY`、`can_accept_mission=false`、`host_authenticity_verified=false`，不得升級宣稱 |

---

## 9. UNVERIFIED 清單（本地檔案無法證明）

1. GitHub 線上 `main` HEAD 是否仍 4256dab、origin/main 是否新鮮；v0.1.1/v0.1.0 tag 遠端狀態。
2. CI run `51217826499` 存在/head_sha/job success/artifacts；`51215958178`、`51215997687`（attempt2）的 Actions API raw 回應（本地僅 readback 摘要）。
3. `main` 的 repository rulesets／classic branch protection／required checks／merge queue；`protected=false`（報告文字）與 `H-R2-14 not verified` 實況。
4. GitHub Release 493839990 線上現況與重新下載 assets 的 bytes（本地僅比對存檔 API JSON 與 local deliverables）。
5. 密碼學簽章、AES FSAR／Mission Gate／trusted-runner 同 digest binding（HOLD）。
6. `aes-doctor-ckrs.json` 當時 CLI 命令/root/coverage；`532f425b…` 是否確為 AES 內建 AMBP bundle。
7. 報告宣稱的 CKRS 0.6.0 三 skills 讀取、GitHub Connector 對 APGGE/CNPGP/AES 查詢、CNPGP v0.2.2、AES repo 版本。
8. WP/Oracle 逐項工程判定（O3 FAIL、O4 NOT_VERIFIED、WP15 FAIL…）之完整人工判準；repo 無 machine-readable 投影。
9. 目標實體 GPU 60 FPS／p50/p95/p99／memory／cold-hot load；O3-O6 盲語意/藝術評審。
10. 報告稱 51217826499 的 Build/Unit/E2E/變異/封裝全部成功（需 Actions API raw）。
11. 14:10 後工作樹是否再被其他 lane 改寫；live-tree drift 數字有時效性（HEAD 已提交內容不受影響）。
12. destructive-gap-tests 49/49 在 CI 重跑是否逐項一致（本地 receipt 無 commit/run 綁定）。

---

## 10. A3 最終裁決

- **對兩份報告主裁決：CONCUR** — APGGE v0.1.1 是真實、可建置、可玩的 Three.js R2-Hardened Reference Slice；《APGGE × AES 代理式程序化圖形遊戲引擎藍圖》未完整落地，完整產品正式驗收 **FAIL-CLOSED（0 formal PASS）**。即使把 6/35 PASS_LOCAL 全部降級為「未經 raw-case 驗證的人工審計意見」，正式 PASS 仍為 0，裁決不變。
- **對 R2 自身誠實度：PARTIALLY SUPPORTED** — 正確拒絕冒充正式驗收、如實列 holds 與 0 formal PASS；但 6/35、0/60 的「machine-readable 投影」外觀超出實質（人工硬編碼＋模板），且遠端 readback 與 manifest 缺同 digest 綁定。修補 D1–D4、D9、D10 後才適合作為對外 AI/工程團隊的 canonical 驗收輸入。
- **建議 Main 收斂順序**：D1（狀態來源）→ D2/D3（readback 補件＋更正 H-R2-16/SELF-CHECK）→ D4（manifest LF 政策＋CI 驗 committed manifest）→ D5（receipt envelope）→ D6/D7/D8（文字與定位 errata）→ D10（r3/AUDIO 收斂與 manifest 重建）。全程保持 `TEST_ENV_ONLY / STRUCTURAL_PASS_ONLY; host_authenticity_verified=false; can_accept_mission=false`，不移 tag、不改寫 v0.1.0/v0.1.1。

---

### 附錄：關鍵複算摘要（便於重跑）
- REQ 35：`PARTIAL 19, FAIL 10, PASS_LOCAL 6`；HG 15：`PARTIAL 9, FAIL 4, NOT_VERIFIED 2`；PG 60 全部 `NOT_CONSUMED_NUMERIC_CALCULATOR_ONLY`。
- `AMBP/acceptance`：cases 122、requirements 35、pg 60 全 `NOT_RUN`。
- HEAD `qa-report.json`：68 assertions、9 screenshots、3 won、FPS 3/2.8/4.5、console/page 0、visual-proxy assertions 36。
- `tests/qa/e2e.mjs` teleport 行 `[214,224,248,263,266,269,277,280,283,340,348,357]`；直接 `__APGGE__.restart()` L256、L329；Holdout 勝局 L446-483 真按鍵。
- Manifest HEAD：289 files、25,472,577 bytes、digest `fb309800f959761b9409068fa71973fab767a5268b2a6798f8510e19725bf2bb`；91 文字條目 CRLF 綁定。
- Readback：`r2-remote-readback.json` verified `b0332615…`、280 blobs、local manifest 279；release readback 4 assets match local 0.1.1 zips（entries 20/94/106，testzip 無壞檔）。
- 併發 r3 觀察：`evidence/loop/r3/*` 7→8 檔、live qa-report FPS 3.6/1.9/3.0、8/9 PNG bytes 變（01-menu 不變）。
