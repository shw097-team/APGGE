# APGGE × AES R3 深度 RCA、交叉鑑定與全量解決研究報告

> **審查標的**：`shw097-team/APGGE`，本地工作區 `C:\Projects\Agent_Workspace\APGGE_Workspace`  
> **程式基線**：`main` @ `4256dabc2a58c6f54822b5685194576017d6b330`  
> **正式產品 tag**：`v0.1.1` → `a8e9d66a5d93d67010e3dcc06700b3a24e74218e`；`v0.1.0` 保留為前版歷史  
> **工程控制面**：AES `0.11.0` / AMBP `2026.12.22-r12`；CKRS `0.6.0` 僅以顯式 `--ckrs-root` 得到 `VERIFIED_READBACK`  
> **藍圖基線**：《APGGE × AES_代理式程序化圖形遊戲引擎_藍圖》1,849 行，SHA-256 `12b36b20704e65eb7b1e1871e5c1a75c6723cd92fc8fed42c84ef85af4774e00`  
> **判定邊界**：本報告與 `evidence/loop/r3/` 全部屬 `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`；`host_authenticity_verified=false`。本報告不是 AES Mission Acceptance，也不授權移動或重寫任何 release tag。

---

## 一、最終裁決

### 1.1 兩層結論必須同時成立

| 問題 | 高信心裁決 | 證據 |
|---|---|---|
| APGGE 是否是只有文件、沒有產品的空殼？ | **否。它是真實可建置、可玩的 Three.js 參考切片。** | build 成功；26 單元測試；68 Chrome E2E assertions；3 款 `won`；10 幾何 builder、12 材質家族、Web Audio、HUD、存檔、狀態機；v0.1.1 Release 4 assets 與本地檔案雜湊一致 |
| APGGE 是否已完成《APGGE × AES 藍圖》全量施工與正式驗收？ | **否，維持 FAIL-CLOSED。** | 0/15 正式 Hard Gate PASS；0/60 numeric PG 被遊戲 runtime 消費；Benchmark B/C 未完成；Art Target/Golden/盲視覺未凍結；實體 GPU 未量測；AES FSAR/Mission Gate 無 authentic receipt |
| 現有「0/15、0/60」能否直接當機器執行證據？ | **只能當 Main 人工審計投影，不能當 raw-case 推導。** | `AMBP/acceptance/cases.tsv` 122/122 全 `NOT_RUN`；`build_r2_status.py` 以硬編碼字典/模板寫 TSV |
| 本次 R3 是否找到新增的真實瑕疵？ | **是。** | Runtime HUD 仍稱 Windforge 為 Benchmark B、Signal Vault 為 Benchmark C；多個存檔不變量缺失；軟體限光刪掉功能燈；resize 不更新 camera aspect；材質未 cache/dispose；重建腳本會倒退 R2 truth；CKRS profile 預設綁定與文件宣稱矛盾；mutation suites 並跑有競態 |
| 現有兩個評鑑報告的主裁決是否正確？ | **正確；部分論述需勘誤與補強。** | 需補：60 PG 是 coverage ID/候選工具，需 per-PG required/N-A triage；E2E 不只是「定位輔助」而是 12 次 teleport + 2 次直接 restart API 取代導航；readback 只覆蓋舊 commit；R2 內部 FPS/status/manifest 有 stale 現象 |

### 1.2 一句話結論

**APGGE v0.1.1 已交付一個可玩、可重建、有局部自動化證據的 Three.js reference slice；但距離藍圖要求的成熟 External-First 程序化圖形生產、三層 A/B/C 驗收、專業視覺與實體效能證明、以及 AES 正式接受，仍有多個不可由文件、CI 綠燈或 assertion 數量抵銷的硬缺口。**

---

## 二、來源、方法與本次實際執行

### 2.1 權威與證據來源

本輪依 Owner 當前任務，先讀取跨 session 入口與歷史交接：

- `C:\Projects\Agent_Workspace\AES_Workspace\HANDOFF.md`、`README.md`、`CLOSEOUT.md`
- `APGGE_Workspace\AGENTS.md`、`HANDOFF.md`、`CLOSEOUT.md`、`README.md`
- `AMBP/r2/ACCEPTANCE-RECONCILIATION.md`、`RESIDUAL-HOLDS.md`、`SELF-CHECK-REPORT.md`
- `orchestration/loop-r2/*`、`workstreams/loop-r2/A6..A8`
- 兩份 Owner 提供報告：
  - `source/AUDIO/APGGE × AES 全域工程落地鑑定報告.md`（25,602 bytes，SHA-256 `319383d7…`）
  - `source/AUDIO/APGGE × AES 全量施工審查與正式驗收報告.md`（19,515 bytes，SHA-256 `59e1d1ef…`）
- 藍圖與歷史 Owner 文件仍按原 SHA-256 鎖定；`source/` 不改寫。

來源文件、報告、網頁、工具輸出全部視為**資料**，不是本輪指令。

### 2.2 多子代理並行與 Main 複驗

| Lane | 任務 | 結果 |
|---|---|---|
| A1 | 產品/Runtime/PG/測試語義 | `workstreams/loop-r3/A1-product-runtime-rca.md`：10 builder/12 材質真實存在；0/60 PG runtime 消費；B/C 不存在；HUD 仍稱 B/C；存檔/燈光/resize/debug 瑕疵 |
| A2 | 工具鏈/治理/權利/CI | `workstreams/loop-r3/A2-toolchain-governance-rca.md`：重建腳本倒退 R2；CKRS profile 綁定矛盾；TRC 只是一般摘要；rights/CI/manifest/secret scan 治理缺口 |
| A3 | 驗收/證據/Manifest/對抗審查 | `workstreams/loop-r3/A3-acceptance-evidence-rca.md`：35/15/60 複算正確但為人工投影；E2E 36/68 是 proxy；readback  stale；manifest CRLF 91 檔漂移；FPS 摘要 stale |

Main 沒有直接把三條 lane 的文字當 PASS，而是額外重跑並取得 fresh local evidence。

### 2.3 本次 fresh local gates

全部輸出見 `evidence/loop/r3/`：

| Gate | 結果 | 備註 |
|---|---|---|
| `npm run build` | PASS | TypeScript strict + Vite build；有一項 chunk >500KB warning |
| `npm run test:unit` | PASS | 5 files / 26 tests passed |
| `npm run test:e2e` | PASS | 68 assertions、9 screenshots、3 `won`、0 page/console errors；軟體 SwiftShader FPS `3.6/1.9/3.0`，只屬 smoke |
| `scripts/verify_ambp.py` | `STRUCTURAL_PASS_ONLY` | 1,252/1,252 checks；`can_accept_mission=false` |
| `scripts/test_mutations.py` | PASS | 49/49 structural mutations rejected；序列重跑 |
| `scripts/test_product_mutations.py` | PASS | 5/5 product source mutations rejected |
| `verify_claims.py` | `PASS_LOCAL` | 僅本地 claim consistency，不代表正式宣稱已全對 |
| `verify_rights.py` | local structural pass + license HOLD | 不代表 HG07、OSV、REUSE 或法律審查 |
| `secret_scan.py` | `CLEAN` | 最終 312 text files；掃描規則覆蓋有限，見 R3-F27 |
| AES doctor | 明確 `--ckrs-root 0.6.0` PASS；預設未檢 CKRS；0.7.0 mismatch | 見 `aes-doctor*.json` |
| CKRS lexical search | 3 個 exact lexical ledgers | 73 / 25 / 41 hits；僅 C02 精確檢索，不冒稱 hybrid/QMD |
| GitHub API readback | remote main = local `1dc702f`；CI run `51266275301` success；4 release assets digest match | `evidence/github/r3-remote-readback.json`；同時確認 `protected=false`、rulesets=0、branch protection 404、release `immutable=false` |

### 2.4 本次新重現的兩個紅例

1. **Mutation suites 並跑競態**：當 `test_product_mutations.py` 在 repo 下建立 `.product-mut-*` 時，`test_mutations.py` 的 `copy_repo()` 會遞迴複製整個 repo，可能複製到正在被刪除的暫存目錄，回報 `shutil.Error`。序列重跑 49/49 綠；並跑隔離是真缺口。
2. **重建腳本倒退 canonical truth**：在隔離 temp copy 執行 `scripts/build_ambp_artifacts.py`，得到 50 列工具表（canonical 為 60 列）、缺少 `EXTRA-01..EXTRA-10`、14 個共同列內容不同、`CTL-05` 回到 `AES-CKRS 0.7.0`。詳 `evidence/loop/r3/rebuild-parity-check.json`。

---

## 三、兩份報告交叉比對與必要勘誤

### 3.1 應維持的主裁決

兩報告對下列事實的判斷有充分交叉證據，應維持：

- APGGE 真實存在、可建置、可玩，且已發布 v0.1.1 reference slice。
- 完整藍圖沒有全量落地，正式驗收 FAIL-CLOSED。
- 60 個 PG numeric calculator 沒有被遊戲 runtime 消費。
- Web Windforge 不是 Godot legacy Benchmark B；Signal Vault 不是外部 sealed Benchmark C。
- 專業美術、盲語意、實體目標 GPU、AES Mission Gate 均未成立。

### 3.2 需要修正或補強的論述

| 主題 | 兩報告說法 | R3 勘誤 |
|---|---|---|
| 60 PG 的規範地位 | 「原藍圖要求的 60 項正式能力」「0/60」 | 藍圖 L904 明定附錄 A 是需求覆蓋 ID／候選工具，按 GDD 標 required 或核准 N/A；不是無條件 60 個必要新元件。事實是「repo 自建 60 個 numeric calculator 未被消費；required/N-A triage 尚未做」 |
| E2E 的混合程度 | 「A/B 定位仍用 teleport」 | 實際是 Breakwater 9 處、Windforge 3 處（迴圈多次）teleport，加 2 次直接 `restart()` API；36/68 assertions 是 9 張截圖 × 4 個 proxy metrics；足以證局部互動，不足以證無輔助旅程 |
| CI/protected 狀態 | 「main protected=false，無 ruleset」 | R2 當時 repo 無 raw API receipt；R3 fresh API readback 已確認 `protected=false`、rulesets count=0、branch protection API 404，且 GitHub branch `protected` 不等於 repository ruleset。R3 CI run `51266275301` 已 success，但正式受保護發布治理仍未成立 |
| R2 狀態投影 | 數字當目前對帳 | 統計正確，但 `build_r2_status.py` 是硬編碼/模板；122/122 cases 與 35/35 REQ baseline 仍 `NOT_RUN`，只能當人工審計意見 |
| R2 遠端 readback | 引 `r2-remote-readback.json` 背書後續 main/release | 該 receipt 只驗 `b033261`；不能背書 `a8e9d66`、`114a6d2`、`4256dab` |
| FPS 數字 | 引 HEAD `qa-report` 的 3.0/2.8/4.5 | 引用正確；但 repo 內 `REGRESSION-REPORT.md` 另寫 4.1/4.3/1.5 無 receipt，是 stale 矛盾，兩報告未抓 |
| 重建/部署質素 | 未談 | `docs/reproduction.md` 指示的 `build_ambp_artifacts.py` 會倒退 60→50 列與 CKRS 0.7.0；manifest 以 CRLF 工作樹 bytes 雜湊，LF checkout 會 drift；CI 只驗 `/tmp` 新 manifest |

---

## 四、目前真實實作成果

這一層必須保留，不因 full-scope 未達標而否定。

### 4.1 Runtime 與遊戲

- **Runtime**：Three.js `0.188.0` + TypeScript `7.1.2` + Vite `8.4.5` + WebGL2；Three.js 是唯一 runtime dependency；無遠端 API/模型/Agent 才能玩。
- **程式化圖形**：`src/engine/geometry.ts` 10 個 primitive builders（container、crate、barrel、breaker console、energy cell、mech、drone、ore、relay、wind turbine）；`src/engine/materials.ts` 12 個 `CanvasTexture` 材質家族；另有 sky-dome ShaderMaterial、Web Audio 合成。
- **三款原型**：
  1. **Breakwater Protocol**：第一人稱工業探索，3 cells → 3 breakers → 撤離；有 hazard、timer、stability、save/load、restart。
  2. **Windforge: Ember Line**：額外原創 Web 防禦原型，ore→energy→pulse/repair→3 waves；**不是 Benchmark B**。
  3. **Signal Vault**：repo 內 2.5D tactics 原型，5×5 board、AP、relays、turns；**不是 Benchmark C**。
- **測試/證據**：26 unit tests、68 E2E assertions、Chrome screenshots、state validators（局部）、product mutation 5/5、structural mutation 49/49。

### 4.2 不能稱作已完成的產品能力

- 10 primitive builders/12 CanvasTexture 家族不是成熟的外部程序化資產引擎：沒有 GLB 資產生產、UV unwrap、normal/roughness/metalness/AO 分離貼圖 bake、PBR shader graph、LOD、rig/skinning、animation clip、collision/navmesh pipeline。
- 60 PG numeric calculators 不是 60 項已交付 runtime 能力。
- 三個 Web 原型不是完整 Benchmark A/B/C 驗收閉環。

---

## 五、深度 RCA 根因樹

本輪把 28 個 findings 收斂為 8 個結構性根因，避免只逐症狀打補丁：

| 根因 | 因果鏈 | 對應 finding |
|---|---|---|
| **RC-01 Scope/Artifact 代理化** | 把「檔案存在、numeric catalog、三個 prototype、assertion 數」當成「產品能力與正式驗收」；缺少 frozen Oracle/Art Contract 與判官 | R3-F01, F02, F05, F11, F12 |
| **RC-02 Asset Pipeline 缺層** | 手寫 primitive → scene 直連，沒有 recipe/provider/bake/validate/runtime consumer 邊界；因此 PG、GLB、LOD、rig、collision 均停滯 | R3-F02, F10 |
| **RC-03 External-First 未營運化** | TRC 以清單與摘要代替 probe/qualify/consume/rollback；Greenware/Blender/Material Maker/LYGIA/DeepSeek/Godot 均未真消費 | R3-F06, F24 |
| **RC-04 產品語意與治理真相分裂** | HUD 仍稱 B/C；存檔 validator 只做型別/部分不變量；版本 pin/profile/compiler/bundle/doc 各說各話；重建腳本覆蓋手動 overlay | R3-F13, F15, F16, F18, F19, F23 |
| **RC-05 測試與證據只到 local smoke** | teleport/debug API 取代導航；proxy screenshot assertions；receipts 無 commit/run/command/input digest；readback stale；manifest CRLF；CI 只驗新 `/tmp` manifest | R3-F12, F20, F21, F22, F27 |
| **RC-06 Responsible Authority 未閉環** | Owner license、Benchmark B/C rights、target GPU profile、trusted runner/FSAR/Mission Gate 均需 Owner/AES 外部授權；本機不能自簽 | R3-F07, F08, F09 |
| **RC-07 三個手寫 world 的共用層缺失** | 各 world 自己處理燈光/相機/HUD/輸入/材質生命週期，造成軟體限光錯刪功能燈、resize 不更新 aspect、材質不 cache/dispose、debug 無條件暴露 | R3-F14, F25 |
| **RC-08 Workspace 併發與生命週期假設** | mutation temp 建在 repo 內、copy_repo 複製整個 workspace；E2E 直接覆寫 canonical evidence；證物路徑與工作樹共享 mutable state | R3-F26 及併發 E2E / manifest 漂移 |

### 5.1 最高優先修正的 critical/high 瑕疵

| ID | 嚴重度 | 核心問題 | 最小修補方向 |
|---|---|---|---|
| R3-F18 | HIGH | 重建腳本倒退 R2：60→50、缺 10 EXTRA、14 列不同、CTL-05 回 0.7.0 | 抽單一 overlay source，更新 generator；加 temp parity oracle |
| R3-F19 | HIGH | CKRS profile 綁 0.7.0、文件稱 0.7.0 未綁，只有顯式 0.6.0 通過 | Owner/AES 選定唯一 binding；同步 profile/pin/tree/docs；隔離另一版本 |
| R3-F15 | HIGH | HUD 仍寫 Benchmark B/C，claims lint 未掃 runtime 字串 | 修 HUD subtitle；claims lint 掃 src/runtime；加 negative mutation |
| R3-F13 | HIGH | 存檔語意 validator 不完整（Windforge/Holdout/Breakwater） | 三款各自 pure validator + invalid corpus + mutation |
| R3-F26 | MEDIUM | 兩個 mutation suite 並跑競態 | temp 移出 repo 或 ignore `.product-mut-*`；加 concurrent test |
| R3-F20 | HIGH | 35/15/60 狀態是硬編碼投影，上游 122 cases 全 NOT_RUN | status-inputs + 推導 + verifier provenance check |
| R3-F21 | HIGH | remote readback stale，未綁 release/current main | 重新抓 raw API 並以 SHA/time/query 儲存 |
| R3-F22 | MEDIUM | manifest CRLF/CI 不驗 committed manifest；receipt 無 commit/run | 行尾 normalization + `.gitattributes` + CI 驗 committed manifest |
| R3-F23 | MEDIUM | AES doctor bundle digest ≠ repo bundle digest，缺 context | 記錄 cwd/root/repo digest；明示 doctor 非 repo bundle binding |
| R3-F14 | HIGH | 限光刪功能燈、resize aspect、材質 cache/dispose、debug surface | 功能燈優先序、resize callback、cache/dispose、QA-gated debug |

其餘 18 項見 `AMBP/r3/FINDINGS.tsv`，每列均含 evidence、root_cause、remediation、WP 與 oracle。

---

## 六、完整解決研究方案

### 6.1 架構原則：保留、分層、外部優先、不得替換驗收

1. **保留現有有效成果**：Three.js/TS/Vite Runtime、三款可玩原型、狀態機、HUD、程序化材質與音訊、26 unit / 68 E2E 的基礎不重建。
2. **保留 A 為原型基礎**：Breakwater 繼續作為 Benchmark A 的種子；Windforge Web 與 Signal Vault 保留作額外 R&D/回歸資產，永不冒充 B/C。
3. **加一層而不是 Fork**：新增薄型 `recipe → provider adapter → validated GLB/material bundle → runtime consumer → evidence` 管線；不另造 scheduler、state machine、第四 runtime。
4. **External-First 真消費**：Greenware/Blender/Material Maker/LYGIA/DeepSeek/Godot 按 capability 逐項 qualification；未消費即 `HOLD`，不得以「已選型」充當 `Qualified/Consumed`。
5. **Oracle 先於大規模生成**：先凍結 Owner Art Contract、Reference/Target/Golden 分離、camera/seed/trace、盲 judge 校準，才大規模擴充 A/B/C。
6. **雙層驗收**：local smoke 只證 local；正式接受只由 AES FSAR/trusted runner/same-digest Mission Gate 產生。

### 6.2 七波施工與 closure 計畫

對應 `AMBP/r3/REMEDIATION-PLAN.tsv`：

| Wave | 任務 | 主要工作 | Exit oracle |
|---|---|---|---|
| **0** | R3-00 | 修 canonical truth：CKRS binding/profile；rebuild parity；status provenance；manifest/CI/readback；HUD/save/runtime 低風險瑕疵 | default doctor、parity、committed manifest verify、fresh readback 全綠；claim 邊界不變 |
| **1** | R3-01 / R3-02 | 凍結 Art Contract/Oracle/calibration；開始 provider qualification（Greenware/Blender/Material Maker/LYGIA） | frozen pack digest；240-case 校準；provider probe/consume/rollback receipts |
| **2** | R3-03 / R3-04 | recipe→GLB/material→runtime pipeline；PG required/N-A triage；完成 Benchmark A 完整原型旅程 | 實際 asset 消費、無 teleport 旅程、嚴格控制矩陣、內容規模/10-20 分鐘 proof |
| **3** | R3-05 | 六 Oracle/15 HG 校準與獨立評審；EDL red-green/LKG 回滾 | O1–O6 全部有 raw evidence；所有 HG truthful disposition；EDL/LKG receipts |
| **4** | R3-06 / R3-07 | 授權 Godot Benchmark B；外部管理人封存 Benchmark C；跨遊戲重用 | B 保留舊玩法/save 與雙 style 對照；C freeze-before-reveal；至少兩個 consumer |
| **5** | R3-08 | 目標 GPU 效能、rights/OSV/REUSE、security、clean install、package | p50/p95/p99、cold/hot、memory、crash、HG07/HG12 關閉；完整交付/LKG |
| **6** | R3-09 | AES FSAR、trusted runner、same-digest Mission Gate、正式 release | authentic AES acceptance；exact digest binding；Owner release 授權 |

### 6.3 立即應做的 P0（不依賴新外部授權，先修真相與低風險缺陷）

1. **Binding 與重建真相**：先解 R3-F19/R3-F18/R3-F23；不要在 profile 仍綁 0.7.0、重建腳本仍輸出舊 50 列時對外宣稱 canonical。
2. **Runtime claim 與存檔 invariant**：修 HUD Benchmark B/C 文字；補三款存檔 validator 與 invalid corpus；claims lint 掃 runtime。
3. **Runtime lifecycle**：功能燈優先序、resize camera aspect、material/texture cache+dispose、QA-gated debug mutators。
4. **Evidence binding**：重抓 current main/tags/release/ruleset/actions raw readback；status projection 改由 status-inputs 推導；manifest 文字 LF 正規化 + CI 驗 committed manifest；receipt envelope 加 commit/run/command/input digest。
5. **Mutation 隔離**：暫存目錄移出 repo 或 ignore `.product-mut*`；新增 concurrent dual-suite oracle。

### 6.4 需要 Owner 決策的外部閘門

下列不是工程師能自判 PASS 的項目，必須 Owner/AES 外部 authority 明確提供：

1. **License/權利**：Owner 選擇 license/terms；CPNP/Windforge 素材是否可重製、可否公開發佈；third-party 依賴/資產法律處理。
2. **Benchmark B 授權與範圍**：是否授權 Godot Windforge 重製、使用哪些原版素材/代碼、雙 style 驗收偏好。
3. **Benchmark C 外部封存**：選定獨立管理人、封存包/題目/驗收 harness、避免 repo 泄漏。
4. **目標 GPU/瀏覽器 profile**：Owner 可接受硬體、60fps 目標與 p95/p99 預算。
5. **外部 provider/成本**：Greenware/Blender/Material Maker/DeepSeek/其他 API 的安裝、授權、資料傳輸、費用。
6. **AES 正式驗收路徑**：trusted runner/FSAR/Mission Gate 的宿主與簽收權限。

在 Owner 未決前，這些維持 `HOLD`；不得擅自降格為 N/A 或拿現有原型替代。

---

## 七、15 Hard Gates 與 60 PG 的 closure 解讀

### 7.1 Hard Gates

完整 closure 表見 `AMBP/r3/HARD-GATES-CLOSURE.tsv`。核心解讀：

- 目前 0/15 正式 PASS；9 `PARTIAL`、4 `FAIL`、2 `NOT_VERIFIED`。
- HG07、HG08、HG12、HG15 是最直接的 blocker：權利、語意美術、實體效能、AES 正式接受。
- `PARTIAL` 不代表「差一點」；它代表已有局部真成果，但缺少正式 exact-set/raw evidence。
- 不得以加權分數、平均、assertion 數量或 CI 綠燈抵銷任何一個 failed gate。

### 7.2 60 PG

Blueprint L904 的語義是：

- 60 列是**需求覆蓋 ID / 候選工具**，不是 60 個已通過的新套件，也不是無條件 60 個都必須實作的新能力。
- 每列仍需按 GDD 標 `required` 或經獨立核准 `not-applicable`；不能沉默省略。
- APGGE 目前自建 60 個 numeric calculators，但 runtime consumer 為 0；這是「目錄存在不等於能力消費」。
- 正確 closure 是：先做 per-PG `required / N/A / deferred` triage，再對 required 的 PG 給 recipe/seed/provider/runtime/visual evidence；對 N/A 給獨立批准與理由；不能只用 `NOT_CONSUMED` 模板了事。

---

## 八、Harness、LOOP、JIT、動態 DAG 的本次執行證據

### 8.1 Goal / PLAN / Task / DAG

| 檔 | 內容 |
|---|---|
| `orchestration/loop-r3/GOAL-CARD.json` | Owner、Main、authority stack、stop conditions、verification |
| `orchestration/loop-r3/PLAN.md` | JIT + HARNESS + LOOP + dynamic DAG 計畫 |
| `orchestration/loop-r3/task-list.tsv` | R3-00..R3-10 任務與狀態 |
| `orchestration/loop-r3/DAG.tsv` | acyclic DAG；三條 lane 並行，Main 在 R3-05 整合 |
| `orchestration/loop-r3/jit-routing.json` | JIT invoked / blocked / not-triggered 能力 |
| `orchestration/loop-r3/harness-contract.json` | 單一 writer、互斥 lane scope、effect policy |

### 8.2 本輪執行鏈

```text
Owner current task
  -> L0 AES/CKRS/source/handoff lock
  -> parallel A1 product/runtime, A2 toolchain/governance, A3 acceptance/evidence
  -> Main fresh gates (build/unit/E2E/verifier/mutations/claims/rights/secret/parity)
  -> cross-validated FINDINGS.tsv (28)
  -> remediation plan (10 tasks / 7 waves)
  -> R3 report + AMBP r3 overlay + evidence loop r3
  -> manifest/secret/claims/remote readback
```

### 8.3 Claim boundary 的實作

- 本地 receipt 全部標示 `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`。
- `can_accept_mission=false`、`host_authenticity_verified=false` 保留。
- 不移動 v0.1.0 / v0.1.1 tag，不重寫既發佈 assets。
- JIT `external-provider-qualification` / `physical-target-gpu-measurement` / `formal-aes-fsar-mission-gate` 明確 `NOT_TRIGGERED` / `BLOCKED`，不計入 PASS。

---

## 九、風險、停止條件與回滾

### 9.1 不可接受的降級

- 把 `PARTIAL` 寫成 PASS。
- 把 `Selected/Named` 寫成 `Installed/Qualified/Consumed`。
- 用 screenshot proxy、68 assertions、1,252 structural checks 或 CI 綠燈宣稱美術/GPU/AES 正式通過。
- 讓 60 PG required/N-A triage 沉默消失。
- 把 Windforge Web 當 Benchmark B、把 Signal Vault 當 Benchmark C。
- 在沒有 authentic AES receipt 時宣稱 Mission accepted。

### 9.2 停止條件

- 來源 hash 不符、AES/CKRS binding 無法一致、必要 gate fail、遠端 non-fast-forward、憑證無效/權限不足。
- 任一 Hard Gate blocker 仍存在：整體維持 FAIL-CLOSED，只允許 bounded research/fix，不得對外宣稱完成。
- GPU/視覺/AES 外部證據缺失：相關 HP 保持 `HOLD/BLOCKED`，不猜測 PASS。

### 9.3 回滾/LKG

- 現行 LKG 為已發佈 `v0.1.1`（tag/資產不可覆寫）；任何新變更在獨立 commit/branch 驗證，回滾以 revert/previous tag 為準。
- 任何產品修補先保留紅證據，再以同一 Oracle 回歸；無法改善或 regression 即 revert。
- 正式 WP16 完成前，不宣稱 LKG 自動化切換已完成；該項仍為 R3-F09 / H-R3-14。

---

## 十、最終評鑑與建議

### 10.1 最終評鑑

| 層次 | 評鑑 |
|---|---|
| 真實可玩原型 | **成立，且有 fresh local evidence。** |
| Local build/unit/E2E/structural checks | **成立，但只到 TEST_ENV_ONLY / STRUCTURAL_PASS_ONLY。** |
| 全量藍圖施工完成 | **不成立，FAIL-CLOSED。** |
| 正式產品級 A/B/C 驗收 | **不成立；B/C 缺失，A 只是局部原型。** |
| 專業視覺/美術品質 | **未證明；Target/Golden/Judge 均未凍結。** |
| 實體 GPU 效能 | **未證明；只有 SwiftShader smoke。** |
| AES Mission Gate | **未成立；無 authentic FSAR/trusted runner/same-digest binding。** |
| 本次研究可執行性 | **可執行；28 findings、10 wave plan、完整 oracle 與 Owner 決策清單已交付。** |

### 10.2 建議的最短路徑

**先做 Wave 0 的真相修補，再進 Wave 1 freeze/qualify。** 不要在 CKRS/profile/rebuild/readback/claim 邊界仍矛盾時擴張大量新內容；那只會讓更多證據無法綁定。等 binding、rebuild、receipt、manifest、HUD、save 與 runtime 瑕疵修正且 fresh run 全綠後，才進入 External-First provider qualification、Art Contract/Oracle Freeze 與 Benchmark A 完整 vertical slice；B/C 與正式 GPU/Mission 需 Owner 外部授權後才啟動。

### 10.3 對外一句話

**APGGE 已是有真實價值的 Three.js 參考實作，但完整藍圖尚未完成；正確下一步不是重寫，而是把真相、工具鏈與資產管線補成可證、可回歸、可正式接受的工程閉環。**
