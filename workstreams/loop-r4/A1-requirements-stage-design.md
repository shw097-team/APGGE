# APGGE AMBP R4 Lane A1 — 需求、Accepted Scope 與 Stage Convergence 設計

> **Lane**：R4 全量升級 / A1（需求、Accepted Scope、施工階段收斂）  
> **唯一寫入**：`workstreams/loop-r4/A1-requirements-stage-design.md`  
> **唯讀基線**：`AMBP/acceptance/*.tsv`、`AMBP/r3/FINDINGS.tsv`、`AMBP/r3/REMEDIATION-PLAN.tsv`、`AMBP/r3/HARD-GATES-CLOSURE.tsv`、`AMBP/r3/RESIDUAL-HOLDS.md`、`docs/R3-RCA-FULL-SCOPE-SOLUTION-REPORT.md`、`source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md`  
> **邊界**：本 Lane 未修改 canonical AMBP、未 commit／push、未讀寫憑證；以下 FACT 與 DESIGN 明確分開。  
> **裁決**：R3 的 `FAIL-CLOSED` 不因本文件而改變；本文件只提供 R4 canonical 修補的 exact 規格。

---

## 0. 方法與判讀邊界

- **FACT**：直接從現行 repo 檔案讀出的列數、欄位、finding 狀態、工具鏈列與現有 drift；不含推測。
- **DESIGN**：建議加入 R4 canonical AMBP 的 REQ、case、machine-readable tables、row updates、驗證器 invariant、破壞性測試與自動化邊界。
- **不冒充**：本文件不是 AES FSAR、不是 Mission Gate receipt、不是產品驗收、不是新版本 tag；所有新 case 初始狀態均為 `NOT_RUN`。
- **既有成果保留**：不重寫 Three.js 參考切片；R4 是補全 exact scope、stage convergence、證據責任與缺口，不是縮小或重做遊戲。

---

## 1. FACT 基線（唯讀檢查結果）

| 事實 | 現況 | 來源／意義 |
|---|---|---|
| 需求數 | `REQ-APGGE-001..035`：35 列 | `AMBP/acceptance/requirements.tsv`；尚無 R3 專屬需求 036–043 |
| 驗收案例數 | `AMBP/acceptance/cases.tsv`：122 列資料；全部 `NOT_RUN` | 不含 `AC-R3-F*`、`AC-STAGE-*`、`AC-REQ-036..043` |
| Hard Gates | 15 列，`HG01..HG15` | `AMBP/acceptance/hard-gates.tsv` |
| Work Packages | 26 列：24 個邏輯 WP 編號 + `WP08a`、`WP13a` 拆分 | `work-packages.tsv` 與 `bundle/dag.tsv` 均為 26 列；所有 scope 計算必須用 26 個 row IDs，不可只寫「24 WP」而漏掉拆分 |
| PG | 60 列 `PG01..PG60`；全部 `NOT_RUN` | `pg-capabilities.tsv`；尚無 per-PG `required / APPROVED_NA` triage table |
| Toolchain | 60 列資料（`CTL-*`、`WEB-*`、`ASSET-*`、`GAME-*`、`AUDIO-*`、`UI-*`、`FX-*`、`QA-*`、`AI-*`、`STD-*`、`WORK-*`、`EXTRA-*`） | `toolchain-coverage.tsv`；`MASTER-BLUEPRINT.md` 仍寫「50 列」，屬 F28 類型文件漂移 |
| Risk | `CR01..CR20`：20 列 | `risk-register.tsv`；尚無 stage inflation／治理過重／unattended 自動化邊界列 |
| R3 findings | 28 列全部 `OPEN`：9 BLOCKER、12 HIGH、6 MEDIUM、1 LOW-MEDIUM | `AMBP/r3/FINDINGS.tsv` |
| R3 HG closure | 9 `PARTIAL`、4 `FAIL`、2 `NOT_VERIFIED`；正式 PASS 0/15 | `AMBP/r3/HARD-GATES-CLOSURE.tsv` |
| 目前文件矛盾 | `AMBP/MASTER-BLUEPRINT.md` 寫 50 列工具、122 案例、24 WP；canonical 實際為 60 工具列、122 案例、26 WP row；`CTL-05` 亦仍稱 0.6.0 verified，而 R3 已證 default profile 與 0.7.0 衝突 | 這是 R3-F15/F18/F19/F20/F28 的 canonical truth 缺口，應在 R4 一次校正 |
| 現有 stage 概念 | blueprint M0–M5 存在於文件，但沒有 machine-readable stage exit cases／stage convergence table／final acceptance 分離表 | 現行 M0–M5 只是文字施工順序，不足以防止「局部 stage DONE 冒充完整」 |
| 現有 `build_r2_status.py` 類投影 | R2 35/15/60 統計是人工硬編碼／模板投影；不是 raw-case 推導 | 見 R3-F20 與 `docs/R3-RCA-FULL-SCOPE-SOLUTION-REPORT.md` |

### 1.1 FACT：本次必須覆蓋的 28 個 R3 findings

`R3-F01..R3-F28` 全部仍是 `OPEN`。本 Lane 的設計必須讓每一個 finding 至少有一個 primary requirement 與一個 exact case，且不得用「已列於文件」代替 raw evidence closure。

---

## 2. DESIGN — 建議新增 `REQ-APGGE-036..043`

> **設計原則**：REQ-036 是「全量／stage／final」憲章；REQ-037–043 把 R3-F01–F28 分群為可驗收的施工義務。新 REQ 不取代既有 REQ-001–035；它們補上 R3 後發現的 exact scope、stage separation、asset pipeline、B/C、visual calibration、provider provenance、canonical truth、runtime semantics、rights/CI/AES authority。

### REQ-APGGE-036 — Full-Scope Non-Shrinking and Stage/Final Separation

- **text（canonical）**：`Full-scope final obligation is invariant across all construction stages: every WP row WP00-WP23 including WP08a and WP13a, all 60 PG dispositions, all 15 Hard Gates, A/B/C benchmarks, cross-game reuse (>=2 real consumers), rights, target-GPU and authentic AES acceptance remain mandatory in the final acceptance universe. M0-M5 staging may order work but MUST NOT remove, defer to N/A, slice, or relabel any obligation; stage exit is scoped local evidence only and MUST NOT create final acceptance, scope closure, product release, or a claim of full completion. Final acceptance requires all final obligations PASS at one immutable candidate digest with authentic AES FSAR, trusted-runner registration, same-digest acceptance binding and Mission Gate receipt.`
- **intents**：`I01,I05,I10,I12,I14,I16`
- **hard_gates**：`HG01,HG03,HG05,HG08,HG09,HG10,HG12,HG13,HG14,HG15`
- **work_packages**：全部 26 個 row IDs：`WP00,WP01,WP02,WP03,WP08a,WP04,WP13a,WP05,WP06,WP07,WP08,WP09,WP10,WP11,WP12,WP13,WP14,WP15,WP16,WP17,WP18,WP19,WP20,WP21,WP22,WP23`
- **pg_ids**：`PG01..PG60`（TSV 展開為 60 個 ID）
- **oracle**：`governance`
- **主案例**：`AC-REQ-036`、`AC-STAGE-M0..M5`、`AC-STAGE-FINAL`
- **防降級**：任何 `FAIL-CLOSED`、`HOLD`、`NOT_RUN`、`PARTIAL`、未核准 `N/A` 或單一 stage `DONE` 都不得被寫成 `FINAL_ACCEPTED`。

### REQ-APGGE-037 — PG Disposition and Real Runtime Asset Consumption

- **text（canonical）**：`Before oracle freeze every PG01-PG60 row MUST receive an approved GDD disposition of REQUIRED or APPROVED_NA; DEFERRED_PENDING may exist only before freeze and MUST NOT survive final acceptance. Each REQUIRED PG MUST have a real recipe/seed/tool-lock -> validated GLB/material/asset bundle -> runtime consumer -> functional/semantic/visual evidence chain, with at least two actual runtime consumers for each reused capability. Numeric calculators, catalog entries, existence checks, primitive approximations or unreferenced assets MUST NOT count as consumption.`
- **intents**：`I02,I03,I07,I10,I16`
- **hard_gates**：`HG05,HG06,HG08,HG09,HG10,HG14`
- **work_packages**：`WP03,WP05,WP06,WP07,WP08a,WP13a,WP17,WP19,WP21`
- **pg_ids**：`PG01..PG60`（TSV 展開）
- **oracle**：`structural`
- **主案例**：`AC-REQ-037`、`AC-R3-F02`、`AC-R3-F10`
- **防降級**：任何「60 個 calculator 存在」、「60 個 NOT_CONSUMED 模板」、「有檔案但 runtime 無 consumer」均不得 PASS。

### REQ-APGGE-038 — Authorized Benchmark B, Externally Sealed Benchmark C and Cross-Game Reuse

- **text（canonical）**：`Benchmark B MUST be an Owner-authorized Godot preservation/remake of the specified legacy Windforge gameplay, save and active behavior with old/new style evidence; the existing Web Windforge is not Benchmark B. Benchmark C MUST be an unseen original brief/package closed by an independent custodian before reveal with frozen tools, recipes, thresholds and harness, evaluated without retuning or leakage; the in-repo Signal Vault is not Benchmark C. A/B/C and cross-game reuse with at least two actual runtime consumers are mandatory final obligations; missing authorization or custodian evidence yields HOLD, not approved N/A.`
- **intents**：`I01,I06,I09,I10,I16`
- **hard_gates**：`HG01,HG03,HG05,HG08,HG09,HG10,HG12,HG13,HG14`
- **work_packages**：`WP17,WP18,WP19,WP20,WP21`
- **pg_ids**：空白（跨遊戲 reuse 由 `OBL-REUSE-TWO` 與 `PG57` 另行追蹤）
- **oracle**：`functional`
- **主案例**：`AC-REQ-038`、`AC-R3-F03`、`AC-R3-F04`
- **防降級**：Web Windforge、in-repo Signal Vault、Saltline 拷貝、無權限素材均不得冒充 B/C。

### REQ-APGGE-039 — Frozen Reference/Target/Golden Art and Calibrated Independent Visual Judge

- **text（canonical）**：`Reference Art, Target Art and Golden Art MUST be distinct and frozen before candidate implementation. Owner-approved Art Contract, dimensions, camera/seed/environment, rubric, preference threshold, a 240-case six-domain calibration set with A/A, AB/BA swap, severe-defect recall and negative fixtures, and an independent blind judge/reviewer MUST be evidenced. Uncalibrated, self-scored, self-generated Golden, proxy screenshot or rubric-free comparisons MUST NOT pass visual or semantic gates.`
- **intents**：`I01,I03,I04,I08,I16`
- **hard_gates**：`HG01,HG05,HG08,HG09,HG10,HG11,HG14`
- **work_packages**：`WP08a,WP13,WP13a,WP14,WP15,WP16,WP21`
- **pg_ids**：`PG57,PG58,PG59`
- **oracle**：`visual`
- **主案例**：`AC-REQ-039`、`AC-R3-F05`
- **防降級**：候選自己生成 Golden、同一 context 自評、未校準模型、無 negative fixture 的視覺 PASS 均無效。

### REQ-APGGE-040 — Per-Tool External-First TRC, Compiler Provenance and Binding Reconciliation

- **text（canonical）**：`Every required or selected external provider, compiler, model and production tool including Greenware, Blender, Material Maker, LYGIA, DeepSeek, Godot, the Blueprint Compiler skill/runtime and CKRS MUST have a per-tool TRC record with owner, pinned version/tree digest, isolated install/probe argv/exit, license, actual consumption artifact/input digest, qualification status, fallback, rollback and quarantine. A skill contract, selected/named status, bundled summary ledger or non-runtime compiler assumption MUST NOT be recorded as executable qualification or consumption. The AES profile, CKRS binding, product pin, mounted tree and manifests MUST reconcile to one Owner/AES-approved binding with alternatives quarantined.`
- **intents**：`I02,I08,I12,I14,I15,I16`
- **hard_gates**：`HG03,HG05,HG06,HG07,HG08,HG10,HG12,HG13,HG14`
- **work_packages**：`WP00,WP02,WP03,WP05,WP06,WP11,WP14,WP18,WP21`
- **pg_ids**：空白（由 TRC ledger 連結 PG 的 provider/consumer refs）
- **oracle**：`toolchain`
- **主案例**：`AC-REQ-040`、`AC-R3-F06`、`AC-R3-F16`、`AC-R3-F24`
- **防降級**：`Named / Selected / Mounted / Skill contract` 永遠不同於 `Installed / Qualified / Consumed / Rollback verified`。

### REQ-APGGE-041 — Canonical Truth, Rebuild Parity, Status Provenance and Receipt Binding

- **text（canonical）**：`Canonical claims, runtime UI, docs, generated matrices, manifests, compiler bundles and bindings MUST derive from one current source per field and reconcile without drift. The rebuild generator MUST reproduce the exact current 60-row tool matrix and canonical overlays; status projections MUST derive from per-row raw receipt provenance or be labeled MANUAL_OPINION and never PASS; manifests MUST normalize text line endings and be verified in CI; receipts and API readbacks MUST bind exact commit, tree, run/query, command/argv, cwd/root, timestamp and input/artifact digest; stale or superseded summaries MUST be marked and MUST NOT back later SHAs.`
- **intents**：`I02,I06,I12,I13,I14,I15,I16`
- **hard_gates**：`HG01,HG02,HG06,HG07,HG14,HG15`
- **work_packages**：`WP00,WP01,WP02,WP03,WP21,WP22,WP23`
- **pg_ids**：`PG55,PG56,PG59`
- **oracle**：`reproducibility`
- **主案例**：`AC-REQ-041`、`AC-R3-F15`、`AC-R3-F18`、`AC-R3-F19`、`AC-R3-F20`、`AC-R3-F21`、`AC-R3-F22`、`AC-R3-F23`、`AC-R3-F28`
- **防降級**：手寫狀態投影、CRLF-only manifest、舊 SHA readback、摘要式 TRC、文件與 runtime 字串不一致均不得作為證據。

### REQ-APGGE-042 — Unassisted Journey, Save/Runtime Semantics, Deterministic Controls and Target-GPU Performance

- **text（canonical）**：`Acceptance journeys MUST use unassisted real user input with zero debug.teleport, direct state injection or direct restart API in strict cases, and MUST cover the full documented control matrix, focus/blur/resize, pause/settings/mute/accessibility, deterministic replay and fail-closed per-game save/state invariants with malformed-corpus negative tests that preserve state. Runtime lifecycle MUST preserve essential functional lights, update camera projection on resize, deterministically dispose textures/materials/geometries and gate mutating debug APIs out of production. Performance MUST be measured on the Owner-approved target physical GPU/browser profile with p50/p95/p99, cold/hot load, memory and crash evidence; Benchmark A MUST meet its full 10-20 minute content and progression scope. Software rendering and proxy assertions are smoke-only and MUST NOT close performance or journey acceptance.`
- **intents**：`I01,I03,I04,I09,I13,I16`
- **hard_gates**：`HG02,HG03,HG04,HG05,HG08,HG09,HG11,HG12,HG13`
- **work_packages**：`WP04,WP05,WP06,WP07,WP09,WP10,WP11,WP12,WP13,WP13a,WP14,WP15,WP16,WP17,WP18,WP19,WP20,WP21`
- **pg_ids**：`PG30,PG40,PG44,PG50,PG51,PG52,PG53,PG55,PG56,PG58,PG60`
- **oracle**：`performance`
- **主案例**：`AC-REQ-042`、`AC-R3-F08`、`AC-R3-F11`、`AC-R3-F12`、`AC-R3-F13`、`AC-R3-F14`、`AC-R3-F25`
- **防降級**：SwiftShader FPS、debug teleport、直接 `restart()`、截圖 proxy、缺 save negative corpus、未量目標 GPU 均不得冒充正式驗收。

### REQ-APGGE-043 — Rights, CI/Security Governance and Authentic AES Acceptance Authority

- **text（canonical）**：`Rights, CI and formal acceptance authority MUST be independently evidenced and fail-closed: Owner-selected license and terms, complete SBOM/notices/asset exact-set, OSV/REUSE/legal disposition and quarantine of unknown rights; fresh raw readback of repository rulesets, branch protection, required checks, expected reporter app, merge group and release immutability on the exact SHA; secret scanning that fails closed on missing deny-file and covers .env, extensionless, large, unreadable files and git history with mutation tests; mutation suites isolated so concurrent runs are deterministic and leave no residue; and final acceptance/release ONLY from authentic AES FSAR, trusted runner, same-digest binding, Mission Gate receipt and tested LKG rollback. Local green CI, structural verifier, unprotected default state or author self-signature MUST NOT substitute.`
- **intents**：`I06,I12,I14,I15,I16`
- **hard_gates**：`HG06,HG07,HG13,HG14,HG15`
- **work_packages**：`WP00,WP02,WP03,WP15,WP16,WP21,WP22,WP23`
- **pg_ids**：空白
- **oracle**：`governance`
- **主案例**：`AC-REQ-043`、`AC-R3-F07`、`AC-R3-F09`、`AC-R3-F17`、`AC-R3-F21`、`AC-R3-F26`、`AC-R3-F27`
- **防降級**：未授權 license、無 raw ruleset readback、掃描器靜默跳過、mutation race、無 authentic AES receipt 均不得關閉。

---

## 3. DESIGN — 新增 43 個 exact cases（總計 165 案例）

### 3.1 共同欄位與 state

沿用現行 `cases.tsv` 欄位：

`case_id	gate	requirement_ids	task_id	capability_ids	oracle	expected	raw_requirement	state`

新 case 的固定規則：

- `state` 初始一律 `NOT_RUN`；不得先寫 `PASS`。
- `raw_requirement` 一律 `raw/r4/<case_id>.json`，保持 raw prefix、相對路徑、唯一。
- `task_id` 必須是既有 26 個 WP row ID 之一。
- `requirement_ids` 可以是逗號清單；`traceability-matrix.tsv` 必須改為 many-to-many（每個 `(requirement_id, case_id)` 一列），不可只記第一個 REQ。
- `oracle` 建議 canonical vocabulary：`structural, functional, semantic, visual, temporal, performance, governance, rights, toolchain, security, reproducibility, negative/adversarial, ci, edl`。
- `expected` 是單行 micro-contract，不可換行或 tab。

### 3.2 `AC-R3-F01..F28` 精確案例與映射

| case_id | req | gate | task_id | oracle | capability_ids / 備註 | expected（canonical single-line contract） |
|---|---|---|---|---|---|---|
| AC-R3-F01 | REQ-APGGE-036 | HG01 | WP22 | governance | — | Full-scope obligation registry contains every WP row, 15 HGs, 60 PG dispositions, A/B/C, reuse and AES acceptance; no stage exit closes scope; final acceptance only from all PASS at one digest with authentic AES receipt. |
| AC-R3-F02 | REQ-APGGE-037 | HG05 | WP05 | structural | PG01..PG60（TSV 展開） | Every PG01-PG60 has an approved pre-freeze REQUIRED or APPROVED_NA disposition; every REQUIRED PG has recipe/seed/lock -> validated asset -> real runtime consumer evidence, with >=2 consumers for reused capability; numeric-only calculators rejected. |
| AC-R3-F03 | REQ-APGGE-038 | HG13 | WP18 | functional | — | Owner-authorized Godot Windforge remake preserves legacy gameplay/save/active behavior, has two distinguishable style profiles and old/new art review; Web Windforge is not Benchmark B; missing authorization is HOLD. |
| AC-R3-F04 | REQ-APGGE-038 | HG14 | WP20 | governance | — | Independent custodian freeze digest predates reveal for Benchmark C; external evaluator uses frozen tools/recipes/thresholds/harness with no leak or retune; Signal Vault is not Benchmark C. |
| AC-R3-F05 | REQ-APGGE-039 | HG10 | WP08a | visual | PG57,PG58,PG59 | Owner Art Contract, distinct Reference/Target/Golden freeze, dimensions/camera/seed/env, 240-case six-domain calibrated set with A/A, AB/BA swap, severe recall and negative fixtures, and independent blind judge evidence exist. |
| AC-R3-F06 | REQ-APGGE-040 | HG06 | WP03 | toolchain | — | Every required external provider has per-tool TRC with pin/tree, probe argv/exit, generation smoke and negative test, consumed in-game artifact, fallback and rollback; unqualified provider quarantined. |
| AC-R3-F07 | REQ-APGGE-043 | HG07 | WP03 | rights | — | Owner license/terms decision, complete dependency and asset exact-set SBOM/notices, OSV and REUSE/SPDX outputs, legal disposition and unknown-rights quarantine exist; local SBOM cannot pass HG07. |
| AC-R3-F08 | REQ-APGGE-042 | HG12 | WP13a | performance | PG60 | Owner-approved target physical GPU/browser profile report includes p50/p95/p99, cold/hot load, memory and crash-free run; SwiftShader/software metrics are labeled smoke-only and rejected for HG12. |
| AC-R3-F09 | REQ-APGGE-043 | HG15 | WP22 | governance | — | Authentic AES FSAR on immutable full-scope candidate digest, trusted-runner registration, same-digest acceptance binding, Mission Gate receipt and tested LKG rollback exist; local structural receipts cannot set can_accept_mission. |
| AC-R3-F10 | REQ-APGGE-037 | HG05 | WP05 | structural | PG01,PG09,PG10,PG11,PG14,PG15,PG30,PG42,PG44,PG52 | Recipe/provider pipeline emits validated GLB/material bundle with UV/normal/PBR/LOD/rig/collision metadata as required, reproducible rebuild, runtime consumption and visual evidence; 10 primitive builders and 12 CanvasTexture families alone are rejected. |
| AC-R3-F11 | REQ-APGGE-036,REQ-APGGE-037,REQ-APGGE-042 | HG03 | WP17 | functional | — | Benchmark A is an unassisted 10-20 minute industrial journey with required level graph, content, progression, equipment tasks/challenges, save/retry/failure, trace/video and calibrated visual gate; quick prototype is rejected. |
| AC-R3-F12 | REQ-APGGE-042 | HG03 | WP12 | functional | — | Strict journey suite passes with zero debug.teleport, zero direct state injection and zero direct restart API; documented controls, mouse/keyboard/pointerlock, pause/resize/focus/blur are covered; proxy and debug-bound tests are counted separately and excluded. |
| AC-R3-F13 | REQ-APGGE-042 | HG13 | WP09 | negative/adversarial | — | Per-game pure fail-closed save/state validators enforce terminal/status, wave/turn/AP/time, resource bounds and conservation; malformed corpus yields load=false with unchanged state/visuals; deleting any invariant makes tests red. |
| AC-R3-F14 | REQ-APGGE-042 | HG09 | WP04 | visual | PG31,PG40,PG53,PG55 | Runtime preserves priority-tagged essential lights under software limits, updates camera aspect on resize, caches/disposes textures/materials/geometries with bounded counts, and removes mutating debug APIs from production builds. |
| AC-R3-F15 | REQ-APGGE-041 | HG01 | WP01 | structural | — | Runtime HUD and docs truthfully label prototypes; no Windforge=Benchmark B or Signal Vault=Benchmark C string remains; claims lint scans runtime UI strings and rejects an injected forbidden-label mutation. |
| AC-R3-F16 | REQ-APGGE-040 | HG14 | WP02 | toolchain | — | Blueprint Compiler 0.5.0 executable runtime/tree/command provenance is verified or Owner pin decision is recorded; discovery refs resolve; AC-T01..T24 are source-specific and same compiler/runtime/tree/command digest reproduces. |
| AC-R3-F17 | REQ-APGGE-043 | HG14 | WP21 | ci | — | Fresh raw GitHub API readbacks prove ruleset, branch protection, required checks, bypass list, expected reporter app, merge_group and release immutability on exact SHA; unprotected state is HOLD/UNVERIFIED and false immutable claims are removed. |
| AC-R3-F18 | REQ-APGGE-041 | HG06 | WP02 | reproducibility | — | Isolated canonical rebuild reproduces exact 60-row tool matrix, EXTRA-01..10 rows, all corrected shared rows and CKRS binding; temp parity passes; mutation deleting an EXTRA row fails. |
| AC-R3-F19 | REQ-APGGE-041 | HG14 | WP00 | governance | — | Default AES doctor, profile, product pin, mounted tree, docs and manifests agree on one Owner/AES-approved CKRS binding; alternate version is quarantined and mismatch is rejected by default doctor. |
| AC-R3-F20 | REQ-APGGE-041 | HG14 | WP02 | reproducibility | — | Status projections derive from per-row raw evidence inputs with commit/run/reviewer/time/input digest; evidence change changes derived status; MANUAL_OPINION never becomes PASS; hardcoded count-only overlays fail. |
| AC-R3-F21 | REQ-APGGE-041,REQ-APGGE-043 | HG14 | WP21 | ci | — | Fresh remote readback for current main, tags, release assets, Actions and rulesets binds exact SHA/time/query and all four release asset digests; stale readback for older SHA is rejected as closure evidence. |
| AC-R3-F22 | REQ-APGGE-041 | HG14 | WP21 | reproducibility | — | Manifest declares and applies text line-ending normalization, passes LF and CRLF checkout verification, CI verifies the committed manifest, receipts bind commit/run/argv/runner/input digest, and unlisted or missing files fail. |
| AC-R3-F23 | REQ-APGGE-041 | HG14 | WP00 | governance | — | AES doctor/repo-binding receipt records command, cwd, root, expected and actual repo AMBP bundle digest; receipt either binds the repo bundle digest or explicitly states non-binding control-plane scope; misleading claim fails. |
| AC-R3-F24 | REQ-APGGE-040 | HG14 | WP03 | toolchain | — | Per-tool TRC ledger has individual records for all used and candidate providers with state enum, version/tree hash, probe argv/exit, consumption artifact, qualification, rollback and quarantine; no bundled summary row substitutes. |
| AC-R3-F25 | REQ-APGGE-042 | HG04 | WP04 | functional | PG44,PG47,PG50 | Unified input/UI contract covers M mute, pause/settings/controller/accessibility as scoped, toast cancellation, blur clearing queued actions, focus and resize; fixed-step deterministic replay gives identical state hash across frame rates. |
| AC-R3-F26 | REQ-APGGE-043 | HG13 | WP21 | reproducibility | — | Structural and product mutation suites run concurrently from isolated temp directories outside repo; both return 49/49 and 5/5 rejected, no shutil race, and no leftover temp directories. |
| AC-R3-F27 | REQ-APGGE-043 | HG07 | WP21 | security | — | Secret scan fails closed on missing --deny-file and covers .env, extensionless, high-entropy, large and unreadable files plus git history with mutation tests; adapter/UI/engine/malformed-corpus test depth expands beyond pure state logic. |
| AC-R3-F28 | REQ-APGGE-041 | HG14 | WP23 | governance | — | Historical summaries are marked superseded and current-state pointer is unambiguous; stale CKRS/FPS/CI numbers fail lint; package and manifest include declared governance exact-set and chunk-size budget is tracked. |

### 3.3 `AC-REQ-036..043`（每條新需求至少一個 exact case）

| case_id | req | gate | task_id | oracle | capability_ids | expected |
|---|---|---|---|---|---|---|
| AC-REQ-036 | REQ-APGGE-036 | HG15 | WP22 | governance | PG01..PG60（展開） | `expected` = REQ-APGGE-036 canonical text（不得改寫縮義） |
| AC-REQ-037 | REQ-APGGE-037 | HG05 | WP05 | structural | PG01..PG60（展開） | `expected` = REQ-APGGE-037 canonical text |
| AC-REQ-038 | REQ-APGGE-038 | HG13 | WP20 | functional | — | `expected` = REQ-APGGE-038 canonical text |
| AC-REQ-039 | REQ-APGGE-039 | HG10 | WP14 | visual | PG57,PG58,PG59 | `expected` = REQ-APGGE-039 canonical text |
| AC-REQ-040 | REQ-APGGE-040 | HG06 | WP03 | toolchain | — | `expected` = REQ-APGGE-040 canonical text |
| AC-REQ-041 | REQ-APGGE-041 | HG14 | WP02 | reproducibility | PG55,PG56,PG59 | `expected` = REQ-APGGE-041 canonical text |
| AC-REQ-042 | REQ-APGGE-042 | HG12 | WP12 | performance | PG30,PG40,PG44,PG50,PG51,PG52,PG53,PG55,PG56,PG58,PG60 | `expected` = REQ-APGGE-042 canonical text |
| AC-REQ-043 | REQ-APGGE-043 | HG15 | WP21 | governance | — | `expected` = REQ-APGGE-043 canonical text |

> 注意：`AC-REQ-036..043` 的 `expected` 可直接由 requirements.tsv 的 `text` 生成，避免兩份文字漂移；若人工改寫，必須由單一 canonical source 生成而非並行維護。

### 3.4 `AC-STAGE-M0..M5` 與 `AC-STAGE-FINAL`

| case_id | req | gate | task_id | oracle | capability_ids | expected（stage exit / final 分離） |
|---|---|---|---|---|---|---|
| AC-STAGE-M0 | REQ-APGGE-036,REQ-APGGE-040,REQ-APGGE-041,REQ-APGGE-043 | HG01 | WP02 | governance | — | M0 exit only: WP00-03/08a baseline complete; OIRP->REQ->case exact map, compiled bundle digest, binding decision, initial GDD/Art Contract, provider TRC candidates and pg-disposition baseline exist; all final obligations remain active; final_acceptance_allowed=false. |
| AC-STAGE-M1 | REQ-APGGE-036,REQ-APGGE-037,REQ-APGGE-039,REQ-APGGE-040,REQ-APGGE-042 | HG08 | WP07 | visual | PG01,PG05,PG11,PG57,PG58 | M1 exit only: stock Web starter, qualified provider pilot, at least one real recipe->validated asset->runtime scene, frozen target/golden plan and calibration set; pilot passes negative/placeholder rejection; not full mission. |
| AC-STAGE-M2 | REQ-APGGE-036,REQ-APGGE-042 | HG03 | WP11 | functional | PG44,PG50 | M2 exit only: WP08-11 complete; final GDD/Art Contract, full core loop/level/state/save, rig/animation/physics, UI/audio and complete playable vertical slice; strict journey has zero teleport/direct state injection. |
| AC-STAGE-M3 | REQ-APGGE-036,REQ-APGGE-039,REQ-APGGE-041,REQ-APGGE-043 | HG13 | WP15 | negative/adversarial | — | M3 exit only: WP12-16 complete; real-input trace/video harness, multi-view capture, independent calibrated reviewer, 15-HG exact harness, same-Oracle red->green and rollback/UNKNOWN reconciliation receipts; final A/B/C still pending. |
| AC-STAGE-M4 | REQ-APGGE-036,REQ-APGGE-038,REQ-APGGE-042 | HG10 | WP20 | visual | — | M4 exit only: WP17-20 complete; full unassisted Benchmark A, authorized Godot Benchmark B, independently sealed Benchmark C and >=2 real reused consumers; all WPs still remain in final obligation set. |
| AC-STAGE-M5 | REQ-APGGE-036,REQ-APGGE-041,REQ-APGGE-042,REQ-APGGE-043 | HG07 | WP23 | rights | — | M5 exit only: WP21-23 hardening, full regression, rights/OSV/REUSE, target GPU, CI/security, clean install/LKG package and submission evidence exist; authentic AES Mission Gate is not substituted; final acceptance remains HOLD until AC-STAGE-FINAL. |
| AC-STAGE-FINAL | REQ-APGGE-036,REQ-APGGE-043 | HG15 | WP22 | governance | — | Final acceptance only: all 106 scope obligations PASS at one immutable candidate digest with no NOT_RUN/PARTIAL/FAIL/unapproved N/A; authentic AES FSAR, trusted-runner registration, same-digest acceptance binding, Mission Gate receipt and tested LKG rollback exist; only AES authority may set final acceptance. |

### 3.5 Traceability 與 verifier exact-set 更新

- `REQ_IDS`：由 `001..035` 擴為 `001..043`（43 條）。
- `cases.tsv`：由 122 列擴為 **165 列**（122 + 28 + 8 + 7）；必須明確檢查 `AC-R3-F01..F28`、`AC-STAGE-M0..M5`、`AC-STAGE-FINAL`、`AC-REQ-036..043` 的 exact ID 集合，且無重複、無多餘。
- `traceability-matrix.tsv`：改為 many-to-many；以 `cases.tsv` 的 `requirement_ids` 展開，每個 `(requirement_id, case_id)` 唯一一列；本設計展開後應為 **185 列**（既有 122 列 + 新 63 對）。驗證器以 cases.tsv 推導 expected set，不能只手寫 165。
- 新 case 均須通過：
  - `requirement_id` 存在且屬於 43 條；
  - `task_id` 屬於 26 個 WP row IDs；
  - `gate` 屬於 HG01..15；
  - `raw_requirement` 唯一且位於 `raw/`；
  - `state=NOT_RUN`（construction baseline）；
  - 每個 REQ 至少被一個 case 覆蓋；
  - 每個 HG/WP/PG 仍被既有或新 case 覆蓋。

---

## 4. DESIGN — 機器可讀的 Scope / Stage / Acceptance Tables

### 4.1 建議新增 `AMBP/acceptance/scope-lock.json`

用途：單一 scope 指紋與不可縮小規則；由 canonical tables 生成，不可手改 digest。

必要欄位：

```json
{
  "schema_version": 1,
  "mission_id": "APGGE",
  "scope_revision": "2026.12.23-r4-apgge-ambp",
  "scope_state": "OPEN",
  "obligation_digest": "<sha256 of canonical scope-obligations.tsv>",
  "counts": {
    "logical_wps": 24,
    "wp_rows": 26,
    "hard_gates": 15,
    "pg_total": 60,
    "pg_required": 0,
    "pg_approved_na": 0,
    "pg_unset": 60,
    "benchmarks": 3,
    "oracles": 6,
    "requirements": 43,
    "cases": 165
  },
  "authority": {
    "single_owner": "user",
    "canonical_writer": "Main",
    "stage_exit_authority": "Main deterministic verifier (local)",
    "formal_acceptance_authority": "AES trusted runner + independent FSAR"
  },
  "non_shrink_invariants": [
    "all 26 WP rows present",
    "all 15 HG rows present",
    "all 60 PG rows have disposition",
    "A, B and C present",
    "cross_reuse_min_consumers >= 2",
    "no stage exit may set final_acceptance=true",
    "DEFERRED_PENDING and UNSET cannot survive final acceptance"
  ]
}
```

驗證器必須拒絕：手改 `obligation_digest`、把 `scope_state` 由 stage 設為 `CLOSED`、把 `pg_unset` 在 freeze 後保持 60、把 counts 當作 evidence PASS。

### 4.2 `AMBP/acceptance/scope-obligations.tsv` — 最終義務宇宙

精確 header：

`obligation_id	obligation_kind	ref_id	final_obligation	disposition_ref	stage_refs	exit_case_ids	final_evidence_rule	change_authority	state`

列舉與 cardinality：

- `WORK_PACKAGE`：26 列，`ref_id=WP00..WP23` + `WP08a` + `WP13a`（`obligation_id=OBL-WP-WP00` 等）。
- `HARD_GATE`：15 列，`OBL-HG-HG01..HG15`。
- `PG_CAPABILITY`：60 列，`OBL-PG-PG01..PG60`，`final_obligation=CONDITIONAL_DISPOSITION`，`disposition_ref=pg-dispositions.tsv#PGxx`。
- `BENCHMARK`：3 列，`OBL-BENCH-A`、`OBL-BENCH-B`、`OBL-BENCH-C`。
- `CROSS_GAME_REUSE`：1 列，`OBL-REUSE-TWO`，規則 `actual_consumers>=2`。
- `FORMAL_ACCEPTANCE`：1 列，`OBL-ACCEPT-AES`，`final_obligation=REQUIRED_AUTHORITY_RECEIPT`。

總數 106 列；任何 stage 只能引用，不得刪除或重排。必要 enum：

- `final_obligation`：`REQUIRED_EVIDENCE`、`CONDITIONAL_DISPOSITION`、`REQUIRED_AUTHORITY_RECEIPT`
- `state`：`NOT_RUN`、`HOLD`、`PARTIAL_LOCAL`、`FINAL_EVIDENCE_READY`、`FINAL_ACCEPTED_BY_AES`
- `change_authority`：`OWNER_CR_AND_NEW_REVISION`（目前 mission 無任何默認 waiver）

最小 row 範例：

```tsv
OBL-PG-PG01	PG_CAPABILITY	PG01	CONDITIONAL_DISPOSITION	pg-dispositions.tsv#PG01	M1	AC-PG-GEOMETRY,AC-R3-F02	REQUIRED=>runtime consumer+asset provenance; APPROVED_NA=>approved disposition record	OWNER_CR_AND_NEW_REVISION	NOT_RUN
OBL-ACCEPT-AES	FORMAL_ACCEPTANCE	MISSION	REQUIRED_AUTHORITY_RECEIPT	-	M5,FINAL	AC-STAGE-FINAL	authentic AES FSAR+trusted runner+same-digest binding+Mission Gate receipt+tested LKG rollback	OWNER_CR_AND_NEW_REVISION	NOT_RUN
```

### 4.3 `AMBP/acceptance/construction-stages.tsv` — 允許施工階段，禁止 scope shrink

精確 header：

`stage_id	sequence	name	wp_refs	entry_depends_on	exit_case_id	exit_gate	allowed_scope_state	final_acceptance_allowed	scope_delta_policy	stop_loss_action	state`

六列設計：

| stage_id | seq | name | wp_refs | entry_depends_on | exit_case_id | exit_gate | final_acceptance_allowed | state |
|---|---:|---|---|---|---|---|---|---|
| M0 | 0 | Foundation | WP00,WP01,WP02,WP03,WP08a | — | AC-STAGE-M0 | HG01 | false | NOT_RUN |
| M1 | 1 | Pilot/Freeze | WP04,WP13a,WP05,WP06,WP07 | M0 | AC-STAGE-M1 | HG08 | false | NOT_RUN |
| M2 | 2 | Full Slice | WP08,WP09,WP10,WP11 | M1 | AC-STAGE-M2 | HG03 | false | NOT_RUN |
| M3 | 3 | Assurance Harness | WP12,WP13,WP14,WP15,WP16 | M2 | AC-STAGE-M3 | HG13 | false | NOT_RUN |
| M4 | 4 | A/B/C Benchmarks | WP17,WP18,WP19,WP20 | M3 | AC-STAGE-M4 | HG10 | false | NOT_RUN |
| M5 | 5 | Hardening/Delivery Preparation | WP21,WP22,WP23 | M4 | AC-STAGE-M5 | HG07 | false | NOT_RUN |

規則：

- `scope_delta_policy` 固定 `NO_REMOVAL_NO_UNAPPROVED_NA_NO_SLICE; CHANGE_ONLY_OWNER_CR_AND_RECOMPILE`。
- `allowed_scope_state` 只能是 `OPEN` 或 `CONSTRUCTION`，不得 `CLOSED`。
- `stop_loss_action`：M1 fail -> 不准 blanket build M2–M5；任何 stage fail -> `HOLD` 或 rollback，不可跳過 exit case。
- `M5` 的 raw evidence 只代表「候選／提交包已備妥」；`WP22` 的 authentic Mission receipt 只能由 `AC-STAGE-FINAL` 判定。

### 4.4 `AMBP/acceptance/stage-convergence.tsv` — 每階段對最終義務的貢獻與殘餘

精確 header：

`stage_id	obligation_id	contribution	required_exit_case_ids	post_exit_state	final_acceptance_eligible	state`

設計規則：

- 精確覆蓋：`6 stages × 106 obligations = 636` 列（由 `scope-obligations.tsv` 與 `construction-stages.tsv` 自動生成，不手打）。
- `contribution` enum：`PRIMARY_EXIT`、`PARTIAL_EVIDENCE`、`UNCHANGED_STILL_REQUIRED`。
- `post_exit_state` enum：`EVIDENCE_LOCAL_READY`、`EVIDENCE_PARTIAL`、`STILL_OPEN`、`HOLD`。
- **所有 636 列** 的 `final_acceptance_eligible` 必須是 `false`；唯一可成為 `true` 的是 `AC-STAGE-FINAL` 通過後的 FINAL ledger（不在本表內用 stage 欄位改寫）。
- `required_exit_case_ids` 只能引用 `AC-STAGE-Mx` 或既有 exact cases；不得引用不存在的 `DONE`。
- `stage-convergence.tsv` 不得有 `state=DONE`；只接受 `NOT_RUN/IN_PROGRESS/EXIT_CANDIDATE/EXIT_VERIFIED_LOCAL/EXIT_FAILED/HOLD`。

範例列（正式表由 6×106 自動展開）：

```tsv
M0	OBL-HG-HG01	PRIMARY_EXIT	AC-STAGE-M0	EVIDENCE_LOCAL_READY	false	NOT_RUN
M4	OBL-BENCH-B	PRIMARY_EXIT	AC-STAGE-M4	STILL_OPEN	false	NOT_RUN
M5	OBL-ACCEPT-AES	PARTIAL_EVIDENCE	AC-STAGE-M5	STILL_OPEN	false	NOT_RUN
```

### 4.5 `AMBP/acceptance/acceptance-authority.tsv` — stage exit / local gate / final acceptance 分離

精確 header：

`record_type	allowed_writer	allowed_result	requires_independent_review	requires_authentic_aes	requires_candidate_digest	can_close_scope	can_claim_final_acceptance	can_authorize_release	evidence_rule`

必要列：

| record_type | allowed_writer | allowed_result | independent | AES | digest | close_scope | final | release | evidence_rule |
|---|---|---|---|---|---|---|---|---|---|
| STAGE_EXIT | Main deterministic verifier | STAGE_EXIT_PASS, STAGE_EXIT_FAIL, HOLD | only semantic/visual as defined | false | true | false | false | false | `AC-STAGE-Mx` + output/manifest digest + local receipt |
| LOCAL_GATE | Main verifier / local CI | STRUCTURAL_PASS_ONLY, TEST_ENV_ONLY, FAIL, HOLD | semantic/visual required | false | true | false | false | false | raw stdout/exit + artifact digest; no Mission claim |
| FINAL_ACCEPTANCE | AES trusted runner + independent FSAR | MISSION_ACCEPTED, REJECTED, HOLD | true | true | true | true only if all obligations PASS | true | false | authentic FSAR + runner registration + same-digest acceptance binding + Mission receipt + LKG |
| RELEASE_AUTHORIZATION | Owner / authorized Publisher | RELEASED, HOLD | true | true (accepted Mission prerequisite) | true | false | false | true | Owner release grant + accepted Mission + verified rights + clean install/rollback |

驗證器規則：任何 `STAGE_EXIT`、`LOCAL_GATE` 或 `stage-convergence` row 出現 `FINAL_ACCEPTED`、`MISSION_ACCEPTED`、`RELEASED`、`CLOSED` 均立即 FAIL-CLOSED。

### 4.6 `AMBP/acceptance/scope-change-ledger.tsv` — 防止靜默縮 scope

精確 header：

`change_id	base_scope_digest	requested_by	change_kind	affected_obligation_ids	owner_decision	rationale	recompiled_bundle_digest	new_scope_digest	final_scope_reduced	effective_revision	state`

規則：

- `change_kind` enum：`BASELINE_REVISION`、`CLARIFICATION_NO_SCOPE_CHANGE`、`STAGE_REORDER`、`ADD_OBLIGATION`、`REMOVE_OR_APPROVE_NA`。
- 本 mission 的 `REMOVE_OR_APPROVE_NA` 只有在 Owner 明確 CR、recompile 新 revision、更新 `scope-lock.json` 後才可能 `APPROVED`；任何未核准列為 `REJECTED/HOLD`。
- `STAGE_REORDER` 不得改動 `scope-obligations.tsv` 的 obligation 集合或 digest；只能改 stage sequencing。
- `final_scope_reduced` 在本 mission 必須為 `NO`；若出現 `YES` 且沒有 Owner CR / recompile digest，verifier FAIL。
- 初始 baseline 列：`CHG-R4-BASE`，`change_kind=BASELINE_REVISION`，`final_scope_reduced=NO`，`state=APPROVED`（此為 R4 canonical baseline，不是新產品 release）。

### 4.7 `AMBP/acceptance/pg-dispositions.tsv` — 每 PG 的 required/N/A triage

精確 header：

`pg_id	capability	source_locator	gdd_need_ref	disposition	final_required	owner	rationale	approver	freeze_state	trigger_if_not_required	requirement_id	exit_case_ids	provider_tool_id	runtime_consumer_refs	evidence_ref	state`

必要值域：

- 60 列精確 `PG01..PG60`，不可少、不可多。
- `disposition`：`UNSET`（初始）→`REQUIRED` / `APPROVED_NA` / `DEFERRED_PENDING`。
- `freeze_state`：`PRE_FREEZE` 或 `FROZEN`；`FROZEN` 時禁止 `UNSET` 與 `DEFERRED_PENDING`。
- `APPROVED_NA` 必須有 `owner`、`approver`、`rationale`、`freeze_state=FROZEN`；不得留空或用「not needed」一句話代替理由。
- `REQUIRED` 必須關聯至少一個 `runtime_consumer_refs`、`exit_case_ids`、`evidence_ref`；且 `provider_tool_id` 必須存在於 toolchain ledger。
- `final_required` 值：`YES`、`NO_APPROVED_NA`、`PENDING`；final acceptance 不接受 `PENDING`。
- 初始 60 列全 `state=NOT_RUN`；本 Lane 不填任何虛假 PASS。

### 4.8 `AMBP/acceptance/status-provenance.tsv` 與 receipt envelope

`status-provenance.tsv` header：

`row_id	row_type	status	derivation_kind	source_receipt_refs	receipt_commit	receipt_run_id	receipt_time_utc	input_digest	verifier_id	reviewer_role	computed_at	state`

規則：

- `row_type`：`REQ`、`HG`、`PG`、`WP`、`CASE`。
- `derivation_kind`：`DERIVED_RAW` 或 `MANUAL_OPINION`。
- 任何非 `NOT_RUN` 的 `PASS_*` 只能來自 `DERIVED_RAW`；`MANUAL_OPINION` 只能是 `PARTIAL` / `HOLD`，不能是 PASS。
- `source_receipt_refs` 不得為空；receipt 必須帶 commit、run/query、time、input digest；缺失即 stale。
- status 可由 `scripts/build_status.py` 類單一工具從 raw receipts 重建；禁止手改 TSV 與手動編造 35/15/60 聚合。

建議新增 `AMBP/contracts/receipt-envelope.schema.json`（JSON Schema 2020-12）最小必要欄位：

`receipt_id`, `kind`, `repository`, `commit_sha`, `git_tree_sha`, `candidate_digest`, `scope_digest`, `run_id`, `attempt`, `runner_id`, `runner_env_digest`, `tool_id`, `tool_version`, `tool_tree_digest`, `command_argv`, `cwd`, `started_at`, `ended_at`, `exit_code`, `result`, `input_digests`, `output_artifacts[{path,sha256}]`, `raw_stdout_ref`, `raw_stderr_ref`, `test_env_only`, `host_authenticity_verified`, `aes_mission_acceptance`, `mission_receipt_ref`, `rollback_ref`, `supersedes`, `signature_ref`。

硬規則：`test_env_only=true` 永不因本地綠燈而變 false；`aes_mission_acceptance=true` 只能由 authenticated trusted runner/FSAR 寫入。

### 4.9 新增 AMBP verifier invariant（最小集合）

1. `scope-obligations.tsv` 的 `(kind, ref_id)` 精確覆蓋 26 WP rows、15 HG、60 PG、A/B/C、REUSE-TWO、ACCEPT-AES；少一列即 FAIL。
2. `scope-lock.json` 的 `obligation_digest` 與 canonical scope table 相符；`scope_state` 不得由 stage 設為 `CLOSED`。
3. `construction-stages.tsv` 與 `stage-convergence.tsv` 的 `final_acceptance_allowed` / `final_acceptance_eligible` 全部 false（FINAL 例外只存在 `acceptance-authority.tsv`）。
4. `pg-dispositions.tsv` 精確 60 列；`FREEZE` 後不得 `UNSET`/`DEFERRED_PENDING`；`APPROVED_NA` 缺 owner/approver/rationale 即 FAIL。
5. `cases.tsv` 精確 165 列，含四個新 case family；所有 43 個 REQ 被覆蓋。
6. `traceability-matrix.tsv` 與 `cases.tsv.requirement_ids` 的 many-to-many 展開完全相等（本設計 185 列）。
7. `status-provenance.tsv` 對每個非 `NOT_RUN` 狀態要求 raw receipt envelope；`MANUAL_OPINION` 不可 PASS。
8. `construction-stages.tsv` 不得有 `DONE` 狀態；`M5` 通過不得讓 `obligation` 或 `scope_state` 自動變成 `FINAL`。
9. `AC-STAGE-FINAL` 缺少 authentic AES FSAR / trusted-runner / same-digest binding / Mission receipt / rollback evidence 時 FAIL-CLOSED。

### 4.10 破壞性缺漏測試（R4 新 mutation suite，建議）

| test_id | mutation | 必須失敗的 validator reason |
|---|---|---|
| MUT-R4-01 | 刪除任一 `OBL-WP-*` 或 `OBL-HG-*` | scope obligation universe incomplete |
| MUT-R4-02 | 刪除任一 `OBL-PG-*` 或把 60 改 59 | PG exact-set mismatch |
| MUT-R4-03 | 刪除 `AC-R3-F01..F28` 任一列 | R3 finding coverage gap |
| MUT-R4-04 | 刪除 `AC-STAGE-M0..M5` 或 `AC-STAGE-FINAL` | stage exit exact-set missing |
| MUT-R4-05 | 把任何 stage 的 `final_acceptance_allowed` 改成 true | stage/final separation violation |
| MUT-R4-06 | 把 `AC-STAGE-M5` 結果寫成 `FINAL_ACCEPTED` | invalid stage authority |
| MUT-R4-07 | 移除 `AC-STAGE-FINAL` 或假造 AES receipt | formal authority missing |
| MUT-R4-08 | 把 PG disposition 改為 `APPROVED_NA` 但缺 owner/approver/rationale | unapproved N/A |
| MUT-R4-09 | 在 `status-provenance` 寫 PASS 但 `derivation_kind=MANUAL_OPINION` 或無 receipt | non-derived status |
| MUT-R4-10 | receipt 移除 commit/run/input digest，或重用舊 readback SHA | stale/unbound evidence |
| MUT-R4-11 | `scope-change-ledger` 出現 `final_scope_reduced=YES` 而無 Owner CR/recompile | scope shrink violation |
| MUT-R4-12 | rebuild generator 產出 50 列、缺 EXTRA row 或 CKRS 0.7.0 | rebuild parity regression |
| MUT-R4-13 | 移除任一 `stage-convergence` 的 obligation 列或改 residual 為空但仍非 final | convergence coverage gap |
| MUT-R4-14 | 在 `toolchain-coverage` 將 Selected/Named 改成 Qualified/Consumed 但無 receipt | false qualification |

全部 mutation 在隔離 temp copy 中執行；不得在 canonical repo 留 `.product-mut-*`、`.structural-mut-*` 或任何暫存目錄。

---

## 5. DESIGN — 需更新的 HG / WP / PG / Toolchain / Risk Rows

### 5.1 `hard-gates.tsv`：15 列的 R4 exact 更新

> 保留 15 個 HG ID 與不可補償語義；只新增／收緊 exact_acceptance_and_raw 與 must_reject，不改 gate 編號。每列同時新增 `final_only=true` 與 `stage_exit_eligible=false` 的 machine mapping（可由 `acceptance-authority.tsv` 導出，不必重複欄位）。
>
> 下表「新增 cases」是該 HG 的關聯 closure cases；每個 case 的 primary `gate` 欄位以 §3 的 exact table 為準，不要求同一 case 只能關聯一個 HG。

| HG | R4 exact 更新重點 | findings | 新增 cases |
|---|---|---|---|
| HG01 | 全量 scope registry、stage 不可縮 scope、runtime/文件 claim 一致、HUD 不可稱 B/C | F01,F15 | AC-R3-F01,F15, AC-REQ-036 |
| HG02 | clean host boot/input/no fatal；receipt 綁 target profile 與 exact SHA；software smoke 明示非 performance | F08,F14 | AC-R3-F08,F14 |
| HG03 | 無 teleport／state injection／direct restart 的完整旅程；A 全程 10–20 分鐘；失敗重試 | F11,F12 | AC-R3-F11,F12, AC-STAGE-M2 |
| HG04 | 完整控制矩陣：pointer/keyboard/F/Space/Shift/M、focus/blur/resize、pause/settings/controller/accessibility | F12,F25 | AC-R3-F12,F25 |
| HG05 | 60 PG disposition、GLB/material/PBR/LOD/rig/collision provenance、真 runtime consumer | F02,F10 | AC-R3-F02,F10, AC-REQ-037 |
| HG06 | rebuild generator parity、GLB/material validation、provider/compiler lock provenance | F06,F10,F16,F18 | AC-R3-F06,F10,F18, AC-REQ-040 |
| HG07 | Owner license、SBOM/notices/asset exact-set、OSV/REUSE/legal、secret scan fail-closed | F07,F24,F27 | AC-R3-F07,F24,F27, AC-REQ-043 |
| HG08 | 240-case calibrated blind judge、negative fixtures、真實 runtime 資產覆蓋、禁止 placeholder | F02,F05,F10 | AC-R3-F05, AC-STAGE-M1 |
| HG09 | journey/multi-view/video、功能燈保留、resize aspect、無 severe visual blocker | F05,F11,F14 | AC-R3-F05,F11,F14 |
| HG10 | Reference/Target/Golden 分離與預先 freeze、盲配對、Owner preference/threshold | F05,F11 | AC-R3-F05,F11, AC-REQ-039 |
| HG11 | animation/audio/feedback 同步、M mute、blur 清隊列、事件 log/video/audio | F12,F25 | AC-R3-F12,F25 |
| HG12 | Owner-approved target physical GPU/browser；p50/p95/p99、cold/hot、memory、crash；SwiftShader 不得充數 | F08,F14 | AC-R3-F08,F14, AC-REQ-042 |
| HG13 | per-game pure save validators + invalid corpus、B legacy active regression、mutation concurrency isolation | F03,F12,F13,F26 | AC-R3-F03,F13,F26, AC-STAGE-M3 |
| HG14 | status provenance、receipt envelope、rebuild parity、fresh remote readback、committed manifest、compiler/bundle digest、TRC ledger、doc drift | F16,F17,F18,F19,F20,F21,F22,F23,F24,F26,F28 | AC-R3-F16–F24,F26,F28 |
| HG15 | 106 最終義務全 PASS、stage exit 不能滿足、authentic AES FSAR/trusted runner/same-digest/Mission/LKG | F01,F09,F17,F21 | AC-R3-F01,F09,F17,F21, AC-STAGE-FINAL |

### 5.2 `work-packages.tsv` 與 `bundle/dag.tsv`：26 個 row 更新

> 保持 26 個 WP row 與 DAG 無 cycle/orphan；只有 `WP08a`、`WP13a` 是拆分 row，不得新增並行 authority。以下為必要更新；其餘未列欄位保留。

| WP row | R4 施工義務追加 | 主要 findings | 主要 new cases |
|---|---|---|---|
| WP00 | 鎖定 AES/CKRS/AES profile 單一 binding；寫入 receipt envelope；處理 compiler runtime、repo bundle digest 與 doc drift | F19,F23 | AC-R3-F19,F23 |
| WP01 | 更新 claims boundary 與 runtime/menu 字串；catalog 禁止 B/C 假標籤；建立 current-state pointer | F15,F28 | AC-R3-F15,F28 |
| WP02 | 真 Compiler runtime provenance；60 列 rebuild parity；many-to-many traceability；status 從 raw receipts 推導 | F16,F18,F20,F23 | AC-R3-F16,F18,F20,F23, AC-REQ-041 |
| WP03 | per-tool TRC ledger：Greenware、Blender、Material Maker、LYGIA、DeepSeek、Godot、Compiler、CKRS；OSV/REUSE/rights/quarantine | F06,F07,F24 | AC-R3-F06,F07,F24, AC-REQ-040/043 |
| WP04 | 控制/輸入矩陣、focus/blur/resize、pause/settings/controller/accessibility、功能燈、material cache/dispose、QA-gated debug | F14,F25 | AC-R3-F14,F25 |
| WP05 | 60 PG required/N-A triage；recipe→validated GLB→runtime consumer；≥2 consumer  reused capability | F02,F10 | AC-R3-F02,F10, AC-REQ-037 |
| WP06 | PBR/material families 真生成、UV/normal/rough/metal/AO/atlas、material provenance、runtime consumption | F02,F10 | AC-R3-F02,F10 |
| WP07 | M1 pilot 真場景；功能燈優先序；不得把 local pilot 當 final | F05,F11,F14 | AC-R3-F05,F11,F14, AC-STAGE-M1 |
| WP08a | Reference/Target/Golden freeze；Art Contract、240-case calibration plan；freeze-before-candidate | F05 | AC-R3-F05, AC-REQ-039 |
| WP09 | full loop/level graph/state/save；三款 pure validator + invalid corpus；fixed-step deterministic state | F11,F13,F25 | AC-R3-F11,F13,F25 |
| WP10 | rig/animation/collision/LOD 真資料與 runtime proof；不得 animation 只有截圖 | F10,F11 | AC-R3-F10,F11 |
| WP11 | UI/HUD/audio mute/feedback/controls；完整 playable slice；audio/UI 事件同步 | F11,F12,F25 | AC-R3-F12,F25, AC-STAGE-M2 |
| WP12 | strict unassisted journey（零 teleport/state injection/direct restart）；trace/video；proxy 分離 | F12,F25 | AC-R3-F12,F25 |
| WP13 | multi-view/clay/depth/ID/diagnostic captures；禁止 screenshot proxy 充當 journey | F05,F12 | AC-R3-F05,F12 |
| WP13a | fixed capture/target-GPU profile baseline；resize/lifecycle/light capture digest | F05,F08,F14 | AC-R3-F08,F14, AC-STAGE-M1 |
| WP14 | 240-case calibration、A/A、AB/BA swap、severe recall、negative fixtures、independent blind judge | F05 | AC-R3-F05 |
| WP15 | 15-HG exact harness、R4 43 cases、mutation isolation、destructive suite；不得只驗形狀 | F05,F12,F20 | AC-R3-F05,F12,F20 |
| WP16 | EDL red→green、same-Oracle regression、UNKNOWN reconcile、rollback/LKG、source reverse | F09,F18,F22 | AC-R3-F09,F18,F22 |
| WP17 | Benchmark A 完整 10–20 分鐘內容/進程；嚴格 unassisted journey | F01,F11,F12 | AC-R3-F11,F12, AC-STAGE-M4 |
| WP18 | Owner 授權 Godot B；保留原玩法/save/active behavior；雙 style 與 old/new art review | F03 | AC-R3-F03 |
| WP19 | 跨遊戲 reuse ≥2 真 consumer；recipe/asset provenance；cross-game delta receipt | F02,F04,F10 | AC-R3-F02,F04,F10 |
| WP20 | 外部 custodian sealed C；freeze-before-reveal；不調整 evaluate；Signal Vault 不得冒充 | F04 | AC-R3-F04 |
| WP21 | protected ruleset/branch/required check readback；secret scan fail-closed/history；OSV/REUSE/target GPU；mutation concurrency | F07,F08,F17,F21,F22,F26,F27 | AC-R3-F07,F17,F21,F22,F26,F27 |
| WP22 | AES FSAR/trusted runner/same-digest/Mission receipt；fresh remote readback；不得以 local structural 取代 | F01,F09,F17,F21 | AC-R3-F01,F09,F17,F21, AC-STAGE-FINAL |
| WP23 | delivery exact-set/manifest normalization/current pointer/LKG/clean install；historical superseded 標記 | F22,F28 | AC-R3-F22,F28 |

### 5.3 `pg-capabilities.tsv`：60 列全部要改 schema；聚焦關聯

所有 60 列共同新增／更新欄位：

`disposition`, `final_required`, `gdd_need_ref`, `owner`, `approver`, `rationale`, `freeze_state`, `exit_case_ids`, `provider_tool_id`, `runtime_consumer_refs`, `recipe/artifact_refs`, `evidence_ref`, `state`。

分群更新：

| PG 範圍 | 必要更新 | findings |
|---|---|---|
| PG01–PG10 | geometry/UV/topology/LOD 類：required 必須有 recipe→validated GLB→runtime consumer；不得 numeric calculator | F02,F10 |
| PG11–PG20 | PBR/material families：albedo/normal/rough/metal/AO/atlas/painterly 需真 material bundle 與 runtime scene | F02,F10 |
| PG21–PG30 | terrain/biome/architecture/industrial/vegetation/scatter/path/layout/collision：需 GDD triage 與 scene consumer | F02,F10,F11 |
| PG31–PG40 | lighting/environment/shadow/AO/sky/fog/water/tonemap/bloom/camera：功能燈優先序、resize、visual evidence | F02,F14,F11 |
| PG41–PG50 | character/rig/skin/animation/IK/motion/particles/weather/feedback：rig/animation/audio/feedback trace；不得 static 截圖 | F02,F10,F11,F12,F25 |
| PG51–PG60 | instancing/LOD/culling/texture compression/cache/determinism/multi-view/capture/regression/GPU profiling：對應 60 列全部要有 runtime/evidence；PG57–60 特別對應 F05/F08/F14/F20 | F02,F05,F08,F14,F20 |

所有 `APPROVED_NA` 必須進 `pg-dispositions.tsv`；不得只在 `pg-capabilities.tsv` 寫 `N/A` 而沒有 owner/approver/rationale/freeze digest。

### 5.4 `toolchain-coverage.tsv`：列更新與拆分

精確現況：60 列，不可用 `MASTER-BLUEPRINT.md` 的「50 列」文件數字取代。R4 必要更新：

| 現有列 | R4 更新 |
|---|---|
| CTL-02 | AES 0.11.0/r12 保持 Owner-selected；加 `repo_bundle_digest`、`profile_binding`、正式 trusted-runner 是否可用 |
| CTL-03 | 拆清 `compiler skill contract 0.5.0` 與 `pa-ases executable runtime 0.1.0`；兩者分開 version/tree/argv/probe receipt；不得把 skill 當 executable runtime |
| CTL-04 | FDE 0.4.0 目前只有 mounted/deferred 宣告；加 `tree_digest=UNVERIFIED`、無執行 receipt 即 HOLD |
| CTL-05 | 由 `LIVE_BINDING_VERIFIED_LOCAL_0_6_0` 改為 `BINDING_CONFLICT_HOLD` 或 Owner/AES 核准後 `QUALIFIED_BOUND_*`；分開記錄 0.6.0 selected 與 0.7.0 quarantined |
| CTL-06 | OpenSpec 加實際 readback/command receipt；`QUALIFIED_IN_AES_R12_NOT_REPROBED` 不得當重跑 PASS |
| CTL-09 | Node 24.19.0 observed drift 保持 `OBSERVED_DRIFT`，對齊正式 pin 前不升格 |
| CTL-11 | GitHub Actions 由 `PIN_AND_RULESET_NOT_VERIFIED` 更新為 `RUN_GREEN_BUT_UNPROTECTED_HOLD`（rulesets=0、branch protection 404、release immutable=false） |
| WEB-01..04 | Three.js/TS/Vite/WebGL2 加實際 build/lock/receipt；WebGL2 SwiftShader 只標 `SMOKE_SOFTWARE_ONLY`，不是 HG12 |
| WEB-05/WEB-06 | 保持 conditional/deferred；不得與主 Web 同時常駐 |
| ASSET-01..04 | Greenware/Blender/Material Maker/LYGIA 全部 `TRC_NOT_RUN` / `QUALIFIED=false`；無 per-tool consume/rollback receipt 不得 active |
| ASSET-06..10 | 未觸發的 CSG/BVH/glTF transform/validator 保持 conditionally deferred；實際使用時各自 TRC |
| GAME-01 | Godot `AUTHORIZED_B_ONLY` 加上 `OWNER_RIGHTS_AUTH_PENDING`；無授權即 HOLD，不可當第二主 runtime |
| AUDIO-01 | 保持 partial consumed 但加 audio sync/trace 缺口；不得以檔案存在充當同步 PASS |
| UI-01/FX-01 | UI/AnimationMixer/GSAP/quarks 為 candidate/trigger；未有 runtime consumer receipt 不得算 consumed |
| QA-01..07 | QA-02 改 `PARTIAL_DEBUG_BOUND_NO_STRICT_JOURNEY`；QA-04 CDP/Spector 未跑 target GPU；QA-05 FFmpeg 無 trace/video 不得算用過；QA-06/07 保持 candidate |
| AI-01 | DeepSeek V4.1 Flash 保持 `QUALIFICATION_NOT_RUN`；無 240-case calibration 不得視覺 PASS |
| AI-02 | MiMo-Pro 非必要 deferred；不可升格為必要依賴 |
| STD-04 | 改為 `LOCAL_SBOM_ONLY_NO_OSV_NO_REUSE_NO_LEGAL`；建議拆出 `SUP-01 Syft/SPDX generator`、`SUP-02 OSV-Scanner`、`SUP-03 REUSE tool`，各自 per-tool receipt |
| STD-05 | SLSA/Scorecard/actionlint/zizmor 全為 trigger/未確認；無 raw install/probe receipt 不得稱 qualified |
| STD-06 | WAV/Opus/Web Audio timing 需 decode + timestamp 測試；不得只檢查音檔存在 |
| WORK-01 | AES 全棧能力 partial consumed；加 R4 enrichment：FSCL/FSOC/TRC/EDL/FSAR/Mission Gate 仍 HOLD，不許把 workflow 對應表當 PASS |
| EXTRA-01..10 | 保持 reference/deferred/rights-gated/not-triggered；不得出現在 active consumer 數；EXTRA-09 Poly Haven 仍 rights-gated |

建議新增（若 canonical exact-set 更新）：

- `QA-08 Target GPU Browser/Driver/Hardware Profile`：Owner 尚未定義，`state=OWNER_PROFILE_NOT_DEFINED`。
- `CTL-12 AES Trusted Runner / FSAR / Mission Gate`：`state=NOT_VERIFIED_HOLD`。
- `SUP-01/SUP-02/SUP-03`：SBOM generator、OSV-Scanner、REUSE 各自獨立 receipt，取代 STD-04 混合摘要。

若暫不新增 ID，也必須在既有列的 `qualification_evidence` 分開記錄，不得一列混合多工具冒充 per-tool TRC。

### 5.5 `risk-register.tsv`：CR01–CR20 更新與新增 CR21–CR23

| CR | R4 更新 |
|---|---|
| CR01 | 加 `profile.bindings` 與 default doctor 一致性、0.6.0/0.7.0 quarantine decision、rebuild 後 binding parity；保持 HOLD |
| CR02 | 保持 host/model/provider exact ID + authorized route；模型切換不得靜默 |
| CR03 | DeepSeek 視覺/工具/結構化 output/quota/privacy 全部 not run；加 240-case calibration 與 blind review |
| CR04 | 外部 provider 全列 per-tool TRC；Greenware/Blender/MM/LYGIA/Godot/DeepSeek/Compiler 各自 probe/consume/rollback |
| CR05 | Owner license pending、asset/dependency rights/OSV/REUSE/legal 未清；quarantine unknown |
| CR06 | Art Contract、Reference/Target/Golden、Benchmark B 授權與 Benchmark C custodian 未凍結 |
| CR07 | 更新為「APGGE 已有 local reference slice，但 full-scope A/B/C 與 final acceptance 未完成」；不得用舊版『無產品』描述掩蓋或縮 scope |
| CR08 | target GPU/browser profile 未定；SwiftShader 只 smoke；需 p50/p95/p99/cold-hot/memory/crash |
| CR09 | 240-case judge/校準/negative/fixture/independent review 未完成；未校準不能 visual PASS |
| CR10 | 現有 API 讀回 `protected=false`, `rulesets=0`, branch protection 404, release `immutable=false`；需 exact-SHA fresh readback |
| CR11 | 無 authentic AES FSAR/trusted-runner/same-digest/Mission/LKG rollback；local structural 只 `STRUCTURAL_PASS_ONLY` |
| CR12 | A 尚非完整 10–20 分鐘 unassisted benchmark；B 缺 Owner 授權/Godot remake；C 缺 external sealed custodian；E2E 混合 proxy/teleport |
| CR13 | 來源雙獨立/語義 challenge/STD-04 OSV/REUSE 證據仍不完整 |
| CR14 | 缺失歷史文件仍不得作 direct evidence；以當前 normative source 替代並留 locator |
| CR15 | 歷史 R-A/R-B/R-C/R-D 缺陷不得搬舊 PASS；以 R4 exact cases 重驗 |
| CR16 | 社群熱度/獨立 benchmark 仍 partial；不得宣稱 consensus best |
| CR17 | 預算/授權/秘密/第三方模型傳輸/公開發佈仍待 Owner 決策 |
| CR18 | 全語義來源覆蓋與 exact-case checklist 仍需獨立反向核對；本 Lane 只補 R3 28 findings，不能自稱全來源封閉 |
| CR19 | 命名/商標/公開 license 未定；`LICENSE-PENDING` 不得充當正式 license |
| CR20 | 本地 scripts/code examples 尚未接真 AES runtime；loop audit host authenticity/FSAR/Mission 仍缺 |
| **CR21（新增）** | **Stage inflation / silent scope shrinkage**：任何 stage DONE、partial evidence 或 stale status 被當 final / scope closed；需 scope-lock、stage authority、no-shrink mutation 防護 |
| **CR22（新增）** | **Governance over-weight**：重複 human approval、重複 scheduler/task store、過多手工矩陣、每 asset 都跑完整 FSAR/視覺 judge，造成 drift／延宕；需 single pointer、batching、triggered review、bounded budget |
| **CR23（新增）** | **Unattended autonomy escape**：未授權 provider 安裝、付費 API、秘密外傳、tag/release 改寫、holdout 洩漏、無限重試；需 automation-boundary、grant/lease、checkpoint/rollback、stop-on-budget |

若維持 20 列 exact-set 不新增編號，至少應把 CR21/22/23 內容併入 CR07/CR10/CR17；但推薦新增三列並同步 verifier，因為這三個風險直接對應 Owner 要求的 stage/final、治理過重、無人值守邊界。

### 5.6 相關 canonical 表的連動更新（非新增 authority）

- `workflow-capabilities.tsv`：WF-08 FSCL/FSOC 消費 `scope-obligations.tsv`；WF-09 Oracle Lock 消費 `pg-dispositions.tsv` 與 Art freeze；WF-16 Dynamic DAG 支援 stage nodes 但不得新增 scheduler；WF-13 Mission Gate 只對 `AC-STAGE-FINAL` 寫入；WF-18 CI 驗證 committed manifest、readback、secret scan、mutation isolation。
- `owners-raci.tsv`：不新增 Owner／不新增第四 runtime；保持 `Owner` single、`Main` single writer、`Reviewer/FSAR` read-only、`AES Control Plane` 唯一 Mission authority；stage exit 由 Main deterministic verifier 產生 `STAGE_EXIT_*`，不得自行寫 `MISSION_ACCEPTED`。
- `AMBP/README.md` 與 `AMBP/r4/`：更新 current-state pointer；`r1/r2/r3` 標為 history/superseded；移除「50 列工具／122 cases」等 stale 數字或明確標 historical。bundle 變更只能用 compiler 重編，不可手改 `bundle.json` digest。

---

## 6. DESIGN — 防治理過重與 Unattended 自動化邊界

### 6.1 `AMBP/acceptance/governance-budget.tsv`

精確 header：

`budget_id	control	limit	enforcement	owner	evidence`

| id | 控制 | 上限／規則 | 執行 |
|---|---|---|---|
| GB-01 | 單一 canonical goal/plan/task list | 同一 active revision 只一個；舊版標 `SUPERSEDED` | Main merge gate |
| GB-02 | 不新增第四 runtime／scheduler／task store／DB | 0；只擴充現有 `verify_ambp.py` 與 AES native records | architecture check |
| GB-03 | stage exit 不跑 formal AES Mission Gate | 每 stage 1 次 local deterministic verifier；final 才 1 次 FSAR/Mission | acceptance-authority |
| GB-04 | 視覺模型呼叫 JIT | 首次 style、新 asset family、major patch、代表/final journey 才呼叫；非每 frame | JIT routing ledger |
| GB-05 | LOOP retry 上限 | 同根因最多 2 策略；連續 3 次無可量測改善 plateau；時間/token/budget 上限到即停 | AES grant/lease、checkpoint |
| GB-06 | Owner 決策批次 | 每 stage 一次決策包（license/rights/budget/provider/public release 合併），同一證據不重複簽 | Owner RACI |
| GB-07 | 不重複審查層 | deterministic verifier 管結構；independent reviewer 只做語義/視覺/FSAR；AES 只做 formal acceptance | authority table |
| GB-08 | 矩陣自動生成 | status、traceability、stage-convergence、scope counts 由單一命令生成；手改即 drift | `build_status.py`、verifier |
| GB-09 | 秘密/掃描單一 gate | 缺 deny-file 即 fail-closed；不以多套自製 scanner 疊加 | secret runner/CI |
| GB-10 | Current pointer 唯一 | `AMBP/README.md` + `AMBP/r4` current pointer；歷史資料只讀 | docs lint |

### 6.2 `AMBP/acceptance/automation-boundary.tsv`

精確 header：

`boundary_id	action_class	automation_mode	authority	requires_grant	max_attempts	stop_condition	evidence_ref`

`automation_mode` enum：`AUTO_ALLOWED`、`AUTO_WITH_AES_GRANT`、`OWNER_DECISION_REQUIRED`、`AES_AUTHORITY_REQUIRED`、`FORBIDDEN_AUTO`。

必要列：

| id | action_class | mode | 邊界 |
|---|---|---|---|
| AB-01 | local read-only audit/build/unit/smoke/evidence | AUTO_ALLOWED | 不讀秘密、不寫授權外路徑；失敗即 HOLD |
| AB-02 | isolated worktree patch + same-Oracle regression | AUTO_WITH_AES_GRANT | lease/write scope；max 2 strategies/root cause；plateau 3 停 |
| AB-03 | temp rebuild/mutation/cleanup | AUTO_ALLOWED | 一律在 repo 外 temp 或隔離；不得留下 `.product-mut-*` |
| AB-04 | status/traceability/manifest 生成 | AUTO_ALLOWED | 只能從 raw receipts 推導；不可改 final acceptance |
| AB-05 | authorized repo push/PR | AUTO_WITH_AES_GRANT | 只在 Owner/本任務授權 repo/路徑；secret scan 後；記錄 post-push readback |
| AB-06 | 外部 provider 安裝/下載資產 | OWNER_DECISION_REQUIRED | license/rights/成本/隔離 env 先核准；不得默認安裝 |
| AB-07 | 付費 API/第三方模型/資料傳輸 | OWNER_DECISION_REQUIRED | quota/privacy/secret store；不進 repo/log |
| AB-08 | target GPU 實體量測 | AUTO_WITH_AES_GRANT / Owner profile | 需要 Owner 已定 hardware/browser/driver profile；software 不得替代 |
| AB-09 | freeze/修改 Target/Golden/Oracle/Holdout | FORBIDDEN_AUTO | Owner/AES + independent custodian；候選不能自改 Golden |
| AB-10 | tag/release/覆寫既有 artifact | FORBIDDEN_AUTO | Owner + authentic AES Mission + Publisher 專用權限 |
| AB-11 | 寫 `MISSION_ACCEPTED` / formal acceptance | AES_AUTHORITY_REQUIRED | 只有 AES trusted runner/FSAR + same-digest binding；local agent 禁止 |
| AB-12 | 讀取/注入 secrets | AUTO_WITH_AES_GRANT（最小） | secret runner only；不經 argv/log/repo/remote URL |
| AB-13 | 改變 scope / APPROVED_NA / 刪 obligation | OWNER_DECISION_REQUIRED + CR | 需 Owner CR、recompile、new scope digest；自動化不得自行縮 scope |
| AB-14 | destructive delete/force-push/history rewrite | FORBIDDEN_AUTO | 除 Owner 明確授權與已驗 resolved path；不可為清 temp 而刪 repo |

### 6.3 無人值守自動化停止與恢復規則

1. 只在已核准 scope、stage、write-scope、budget 與 provider 白名單內自動執行；未知或超出即停。
2. 所有副作用以 AES effect/lease/checkpoint ID 關聯；`UNKNOWN` 先 reconcile，確定 `NOT_APPLIED` 才可一次重試；不得盲目重送。
3. 同根因最多 2 個策略；連續 3 次沒有可量測改善即 plateau 停止並保留 LKG/checkpoint。
4. 任何 fail-closed 條件（gate FAIL、scope drift、secret scan、stale SHA、mutation race、binding mismatch、無 authentic AES receipt）立即停止升格；只允許修補/回歸/回滾。
5. Stage 通過只寫 `STAGE_EXIT_VERIFIED_LOCAL`；不得寫 `DONE`、`CLOSED`、`FINAL_ACCEPTED`。最終只由 `AC-STAGE-FINAL` + AES authority 寫入。
6. 治理成本有界：不為同一證據重複建立第二套表、第二套 scheduler 或第二套任務狀態機；每次新增欄位都要有 validator/owner/trigger，否則不新增。

---

## 7. 本 Lane 自檢與交接

### 7.1 本 Lane 實際完成

- 唯讀檢查現行 `AMBP/`、`AMBP/r3/*`、`docs/R3-RCA-FULL-SCOPE-SOLUTION-REPORT.md`、Owner 藍圖與相關 schema。
- 提出 8 條 canonical 新需求 `REQ-APGGE-036..043`，完整覆蓋 R3 28 findings（F01–F28 皆有 primary requirement）。
- 提出 43 個新 exact cases：`AC-R3-F01..F28`、`AC-REQ-036..043`、`AC-STAGE-M0..M5`、`AC-STAGE-FINAL`；總案例 165，many-to-many traceability 設計為 185 列。
- 提出 6 個 machine-readable tables/schema：scope-lock、scope-obligations、construction-stages、stage-convergence、acceptance-authority、scope-change-ledger、pg-dispositions、status-provenance（含 receipt envelope）。
- 提出 14 個 R4 破壞性 mutation 測試與 verifier invariants。
- 提出 HG/WP/PG/toolchain/risk 的 exact row 更新清單，以及治理預算與 unattended automation boundary。

### 7.2 不宣稱的事項

- 本 Lane **未**寫入 `AMBP/acceptance/*.tsv`、**未**重編 bundle、**未**執行新模板驗證器、**未**宣稱 165 cases 已 PASS。
- 本 Lane **未**呼叫外部 provider、**未**使用憑證、**未** commit/push、**未**修改任何 release/tag。
- 本 Lane 的 43 cases 與 tables 仍是 **DESIGN**，需 Main/其他 Lane 合併成 canonical R4 後，再由 fresh execution 產生 raw receipts。
- `host_authenticity_verified=false`、`can_accept_mission=false`、`STRUCTURAL_PASS_ONLY` 邊界維持不變。

### 7.3 建議 Main 下一步（依賴順序）

1. 合併本設計至 `AMBP/acceptance/`：新增 requirements/cases/traceability 與新 tables；保持既有 001–035、HG、WP、PG 不改名。
2. 更新 `scripts/verify_ambp.py`：REQ 43、case 165、many-to-many traceability、scope/stage/authority/PG/status invariants、MUT-R4 negative fixtures。
3. 修正 `build_r2_status.py`／`build_ambp_artifacts.py` 類硬編碼來源，讓 status 與 rebuild 真的從 canonical 資料導出。
4. 用 compiler 重編 bundle digest 並更新 manifest/current-state pointer；不得手改 digest。
5. 執行 fresh local gates 與 destructive mutation suite；失敗即 HOLD，不推進 final。
6. 由獨立 Lane 檢查本文件是否遺漏 R3-F01..F28；如通過，再交 Main 進入 R4 全量施工。

---

## 附錄 A：建議 canonical TSV header 總表

```text
AMBP/acceptance/scope-obligations.tsv
obligation_id	obligation_kind	ref_id	final_obligation	disposition_ref	stage_refs	exit_case_ids	final_evidence_rule	change_authority	state

AMBP/acceptance/construction-stages.tsv
stage_id	sequence	name	wp_refs	entry_depends_on	exit_case_id	exit_gate	allowed_scope_state	final_acceptance_allowed	scope_delta_policy	stop_loss_action	state

AMBP/acceptance/stage-convergence.tsv
stage_id	obligation_id	contribution	required_exit_case_ids	post_exit_state	final_acceptance_eligible	state

AMBP/acceptance/acceptance-authority.tsv
record_type	allowed_writer	allowed_result	requires_independent_review	requires_authentic_aes	requires_candidate_digest	can_close_scope	can_claim_final_acceptance	can_authorize_release	evidence_rule

AMBP/acceptance/scope-change-ledger.tsv
change_id	base_scope_digest	requested_by	change_kind	affected_obligation_ids	owner_decision	rationale	recompiled_bundle_digest	new_scope_digest	final_scope_reduced	effective_revision	state

AMBP/acceptance/pg-dispositions.tsv
pg_id	capability	source_locator	gdd_need_ref	disposition	final_required	owner	rationale	approver	freeze_state	trigger_if_not_required	requirement_id	exit_case_ids	provider_tool_id	runtime_consumer_refs	evidence_ref	state

AMBP/acceptance/status-provenance.tsv
row_id	row_type	status	derivation_kind	source_receipt_refs	receipt_commit	receipt_run_id	receipt_time_utc	input_digest	verifier_id	reviewer_role	computed_at	state

AMBP/acceptance/governance-budget.tsv
budget_id	control	limit	enforcement	owner	evidence

AMBP/acceptance/automation-boundary.tsv
boundary_id	action_class	automation_mode	authority	requires_grant	max_attempts	stop_condition	evidence_ref
```

## 附錄 B：R3 findings → primary REQ 對照（28/28）

| R3 finding | primary REQ | primary case |
|---|---|---|
| R3-F01 | REQ-APGGE-036 | AC-R3-F01 |
| R3-F02 | REQ-APGGE-037 | AC-R3-F02 |
| R3-F03 | REQ-APGGE-038 | AC-R3-F03 |
| R3-F04 | REQ-APGGE-038 | AC-R3-F04 |
| R3-F05 | REQ-APGGE-039 | AC-R3-F05 |
| R3-F06 | REQ-APGGE-040 | AC-R3-F06 |
| R3-F07 | REQ-APGGE-043 | AC-R3-F07 |
| R3-F08 | REQ-APGGE-042 | AC-R3-F08 |
| R3-F09 | REQ-APGGE-043 | AC-R3-F09 |
| R3-F10 | REQ-APGGE-037 | AC-R3-F10 |
| R3-F11 | REQ-APGGE-036（兼 037/042） | AC-R3-F11 |
| R3-F12 | REQ-APGGE-042 | AC-R3-F12 |
| R3-F13 | REQ-APGGE-042 | AC-R3-F13 |
| R3-F14 | REQ-APGGE-042 | AC-R3-F14 |
| R3-F15 | REQ-APGGE-041 | AC-R3-F15 |
| R3-F16 | REQ-APGGE-040 | AC-R3-F16 |
| R3-F17 | REQ-APGGE-043 | AC-R3-F17 |
| R3-F18 | REQ-APGGE-041 | AC-R3-F18 |
| R3-F19 | REQ-APGGE-041 | AC-R3-F19 |
| R3-F20 | REQ-APGGE-041 | AC-R3-F20 |
| R3-F21 | REQ-APGGE-041（兼 043） | AC-R3-F21 |
| R3-F22 | REQ-APGGE-041 | AC-R3-F22 |
| R3-F23 | REQ-APGGE-041 | AC-R3-F23 |
| R3-F24 | REQ-APGGE-040 | AC-R3-F24 |
| R3-F25 | REQ-APGGE-042 | AC-R3-F25 |
| R3-F26 | REQ-APGGE-043 | AC-R3-F26 |
| R3-F27 | REQ-APGGE-043 | AC-R3-F27 |
| R3-F28 | REQ-APGGE-041 | AC-R3-F28 |

