# A8 — APGGE LOOP R2 工具鏈／治理審查（Toolchain / Governance Audit）

> Lane：A8（R2）｜角色：Toolchain/governance reviewer｜唯一寫入：`workstreams/loop-r2/A8-toolchain-governance-audit.md`
> 審查對象：APGGE 0.1.0 @ `main` `c756473`（release tag `v0.1.0` → `6d70f45`）＋工作樹中未提交的 r2 mount 產物（`evidence/loop/r2/`、`orchestration/loop-r2/`）
> Snapshot：2026-12-23T07:58+08:00。審查期間 Main 正在 L3 修補（`src/games/{breakwater,windforge}/state.ts`、`tests/unit/*`、`dist/*`、`evidence/implementation/*` 有未提交變更）；本報告以 HEAD 的已提交 v0.1.0 內容為基準，並標示工作樹即時狀態。
> 證據邊界：`TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`；`host_authenticity_verified=false`。本檔為非 canonical reviewer 產出，不簽終態、不改 canonical。

## 1. 範圍、方法與讀過檔案

### 1.1 範圍

- 工具、技術、選型、工作流、開源項目之覆蓋度／具名／狀態／fallback／anti-degradation。
- TRC truth：`Named`/`Selected` 是否被誤當 `Installed`/`Qualified`/`Consumed`；反向：實際 consumed 的工具是否仍停在候選狀態。
- 單一 Owner／Main canonical writer；是否引入第二 scheduler／daemon／task store／第四 runtime。
- AES 0.11.0／r12 與 CKRS 0.6.0／0.7.0、Blueprint Compiler 0.5.0／0.4.0、FDE Stack 0.4.0／0.2.0 的實際掛載與漂移。
- CI、manifest、secret scan、LKG/rollback、遠端 readback 與公開 repo 證據。
- 全部殘留候選／PLANNED／未實作能力／runtime 缺口／HOLD／阻斷／鏈路問題。

### 1.2 方法（全部只讀；唯一寫入為本檔）

1. 讀 canonical：`HANDOFF.md`、`CLOSEOUT.md`、`README.md`、`AGENTS.md`、`GOAL.md`、`PLAN.md`、`RELEASE-v0.1.0.md`、`docs/IMPLEMENTATION-REPORT.md`、`docs/reproduction.md`、`docs/releases/v0.1.0.md`、`LICENSE-PENDING.md`、`package.json`、`package-lock.json`、`.github/workflows/validate.yml`、`.gitignore`。
2. 讀 AMBP：`AMBP/MASTER-BLUEPRINT.md`（工具／控制面段落）、`AMBP/acceptance/toolchain-coverage.tsv`（50 列）、`workflow-capabilities.tsv`（18 列）、`risk-register.tsv`（20 列）、`owners-raci.tsv`（8 列）、`historical-tool-index.tsv`（305 列，抽樣＋計數）、`hard-gates.tsv`、`oracles.tsv`、`contracts.tsv`、`traceability-matrix.tsv`、`requirements.tsv`（選列）、`cases.tsv`（狀態計數＋TOOL/GOV/T 列）、`work-packages.tsv`（選列）、`AMBP/blueprint/04-implementation-verification.md`、`AMBP/r1/*` 全部 8 檔、`AMBP/contracts/*.schema.json`（存在性檢查）。
3. 讀 orchestration：`orchestration/*.json`（`aes-r12-plan.json`、`goal-card.json`、`harness-contract.json`、`jit-routing.json`、`lane-matrix.json`、`plan-revision*.json`）、`orchestration/README.md`、`orchestration/loop-r2/*`（`GOAL-CARD.json`、`PLAN.md`、`task-list.tsv`、`DAG.tsv`、`harness-contract.json`、`jit-routing.json`、`README.md`）。
4. 讀 evidence：`evidence/toolchain/*`（全部）、`evidence/github/*`（全部）、`evidence/release/v0.1.0/*`（全部）、`evidence/loop/*` 與 `evidence/loop/r2/*`（含 `before/*`）、`evidence/secret-scan.json`、`evidence/source/source-inventory.json`、`evidence/implementation/{unit,build,e2e}-final.txt`、`qa-report.json`、`package-receipt.json`、`review/reviewer-report.md`、`red/*`、`history/*`（抽樣）。
5. 讀 scripts：`verify_ambp.py`、`test_mutations.py`、`secret_scan.py`、`build_manifest.py`、`package_apgge.py`、`github_readback.py`（並讀 `build_ambp_artifacts.py` 之工具表生成源以確認 canonical 表不是手改）。
6. 讀 product 取證（僅工具鏈相關）：`tests/qa/e2e.mjs`、`src/engine/runtime.ts`、`src/engine/audio.ts`、`src/engine/materials.ts`（grep）、`src/engine/recipes.ts`（grep 抽樣）、`DELIVERY-MANIFEST.json`（計數／欄位）。
7. 實際只讀命令：`git status --short --branch`、`git log`、`git tag -l`、`git ls-remote origin`（DNS 失敗，見 §5）、`python -B scripts/build_manifest.py --root . --verify`（只驗證，不寫）、`python -B scripts/secret_scan.py --root .`（無 `--out`、無 `--deny-file`，只印 JSON）、Python 行數／TSV／JSON 計數、PowerShell `Select-String` 全 repo 掃描（排除 `.git`／`node_modules`／`dist`）、plugin cache 目錄唯讀清點。
8. 全 repo 掃描 `TODO|TBD|PLANNED|placeholder|未實作|HOLD|runtime gap|NOT_RUN|CANDIDATE|候選`，分類真假（見 §1.3）。

### 1.3 全 repo 殘留標記掃描分類（真／假）

| 類別 | 位置示例 | 判定 |
|---|---|---|
| Canonical placeholder markers（`TODO:`/`TBD:`/`FIXME:`/`{{TODO}}`/`lorem ipsum`/`[insert here]`） | `verify_ambp.py` 只掃 README/AGENTS/GOAL/PLAN/MASTER/AMBP README/GOAL/blueprint/openspec；`evidence/loop/verify-raw.json` 1,154/1,154 pass | **無命中**（verifier 只認這 6 個 token） |
| `NOT_RUN` baseline | `AMBP/acceptance/cases.tsv` 122/122、`pg-capabilities.tsv` 60/60、`blueprint/04` T01–T24 全 `NOT_RUN`；`verify_ambp.py:228,278` 強制維持 `NOT_RUN` | **真殘留**：AMBP 仍是施工前基線；與已發佈 v0.1.0 形成雙重真相（F-A8-01） |
| `CANDIDATE_NEEDS_TRC` / `DEFER_UNTIL_TRIGGER` / `TRC_SMOKE_NOT_RUN` / `QUALIFICATION_NOT_RUN` | `toolchain-coverage.tsv` 50 列中 0 列是 consumed/qualified 狀態；15 列 `CANDIDATE_NEEDS_TRC`、12 列 `DEFER_UNTIL_TRIGGER` | **真殘留**（部分已實際 consumed 卻仍標候選，F-A8-01/02） |
| `HOLD`／`BINDING_MISMATCH`／`FAIL_CLOSED` | `AMBP/r1/CONFLICTS-AND-BLOCKERS.md` H-01..H-11；`evidence/toolchain/aes-r12-doctor-ckrs.json` `ok:false`；`evidence/toolchain/aes-r12-loop-status.txt` `FAIL_CLOSED` | **真殘留**（外部／Owner／host 依賴，見 §4.3） |
| `PLANNED`／`未實作`／`runtime gap` | canonical blueprint／requirements 內作為未來 WP 施工義務；`AMBP/openspec/.../spec.md`、`workstreams/A*` 研究稿 | 多為**真施工義務**（非 placeholder 造假）；但 repo 沒有任何 r2 投影把「已做／未做」對齊 |
| `placeholder`（負向測試語意） | `tests/qa/e2e.mjs`、`workstreams/A5`、`source/` 原文 | 屬測試語意或來源原文，非 canonical placeholder |
| `evidence/loop/verify-raw.json` 內 137 次命中 | 多為 check 名稱／detail（`no_placeholder.*`、`state == NOT_RUN`） | 非實際 placeholder |

### 1.4 關鍵計數（本次實測）

- `toolchain-coverage.tsv`：50 列（ADOPT 30、CANDIDATE 16、CONDITIONAL 1、DEFER 3）；state 分佈：`CANDIDATE_NEEDS_TRC` 15、`DEFER_UNTIL_TRIGGER` 12、`SPEC_AUTHORITATIVE` 3、`ACTIVE_PROBED` 2，其餘 18 個單一狀態各 1；**0 列為 `QUALIFIED_ACTIVE`／`CONSUMED` 等已消費狀態**。
- `workflow-capabilities.tsv`：18 列（WF-01..WF-18）。`historical-tool-index.tsv`：305 列。`risk-register.tsv`：20 列（CR01..CR20，多數 P0）。`owners-raci.tsv`：8 列。
- `evidence/implementation/unit-final.txt`：5 files / 24 tests passed（Vitest v5.1.2）。`e2e-final.txt`：62 assertions、9 screenshots、三遊戲 `won`；FPS 4.2 / 1.4 / 3.0（SwiftShader）。`build-final.txt`：vite v8.4.5 build 成功（有 chunk >500 kB 警告）。
- `evidence/loop/verify-raw.json`：1,154/1,154、`STRUCTURAL_PASS_ONLY`、`can_accept_mission=false`。`AMBP/r1/DESTRUCTIVE-GAP-TESTS.json`：42/42 rejected、0 unexpected pass。
- `DELIVERY-MANIFEST.json`：`file_count=205`、`total_bytes=17,866,195`。`docs/releases/v0.1.0.md` 卻寫「196-file manifest」。
- `evidence/secret-scan.json`：`scanned_text_files=149`、CLEAN（當時）。本次重跑（無 `--out`）`scanned_text_files=169`、CLEAN；但掃描器副檔名清單不含 `.ts/.tsx/.html/.css`（31 個文字檔未掃）。
- `source/` 三檔實際行數（Python `splitlines()`）：1,849／7,771／10,433；`evidence/loop/r2/source-hashes.json` 卻寫 1,680／5,209／6,890（sha256、bytes 正確）。

---

## 2. Findings（F-A8-xx）

### F-A8-01 — BLOCKER — Canonical AMBP 的 TRC 狀態與已交付 v0.1.0 的實際消費完全脫節

- **Evidence locator**：
  - `AMBP/acceptance/toolchain-coverage.tsv:13-16`（WEB-01 Three.js、WEB-02 TypeScript、WEB-03 Vite、WEB-04 WebGL2 = `ADOPT`／`CANDIDATE_NEEDS_TRC`）
  - `AMBP/acceptance/toolchain-coverage.tsv:33`（AUDIO-01 = `CANDIDATE_NEEDS_TRC`）、`:34`（UI-01 = `CANDIDATE_NEEDS_TRC`）、`:36`（QA-01 Vitest = `CANDIDATE_NEEDS_TRC`）、`:37`（QA-02 Playwright = `CANDIDATE_NEEDS_TRC`）
  - 實際消費：`package.json`（three 0.188.0、typescript 7.1.2、vite 8.4.5、vitest 5.1.2、playwright-core 1.66.1）；`package-lock.json` 鎖定同版本；`node_modules/three/package.json` 版本 0.188.0 存在；`evidence/implementation/build-final.txt`（vite v8.4.5 build）、`unit-final.txt`（Vitest v5.1.2，24 tests）、`e2e-final.txt`（62 assertions）、`evidence/implementation/qa-report.json`（verdict PASS）
  - 反向鎖死：`scripts/verify_ambp.py:228`（`all(c["state"] == "NOT_RUN")`）、`:278`（PG state 必須 `NOT_RUN`）
  - 狀態字串只有「不選/未證」方向：`scripts/verify_ambp.py:299-300` 僅檢查 `"SELECTED" in state and ("QUALIFIED" in state or "INSTALLED" in state)`；無 consumed 欄位
- **影響**：TRC 的唯一工具狀態權威（`REQ-APGGE-007`、`WF-05`、`AGENTS.md`「TRC truth」）在 canonical 上沒有反映任何 0.1.0 實際消費；50 列工具表 0 列進入 consumed/qualified。專案同時存在兩套真相：AMBP（全部 NOT_RUN／候選）vs README/CLOSEOUT/RELEASE（v0.1.0 已 released）。任何「AMBP gates 已隨 v0.1.0 更新」或「TRC 已閉環」的宣稱都不成立；亦使 HG07/HG14 無法被任何正式 Mission 接受。
- **RCA**：AMBP r1 在施工前編譯，之後的 implementation loop 只用 `IMPLEMENTATION-*` 檔與 `docs/IMPLEMENTATION-REPORT.md` 追蹤，沒有建立把實作消費回寫 AMBP 狀態的 CR/revision；`verify_ambp.py` 又把 `NOT_RUN` 寫成硬性斷言，形成「一改狀態就 fail」的路徑依賴，導致沒有人回寫。
- **修補建議**：由 Main 在 `AMBP/r2/` 建 TRC 回寫投影（不直接改 r1 基線檔）：逐工具列出 pin（lockfile integrity）→ probe（環境版本）→ consume（build/unit/e2e 的檔案行與 digest）→ rollback（可重跑方法／測試 receipt）；狀態用可審計詞彙（例如 `CONSUMED_LOCAL_TEST_ENV`，不得寫成 `QUALIFIED` 或 `HOST_ATTESTED`）；同步調整 verifier 允許 r2 投影存在而不破壞 r1 baseline；為 `consumed` 新增 mutation（見 F-A8-12）。

### F-A8-02 — HIGH — 多個工具列把「Named/ADOPT」與「實際使用」混寫，宣稱大於實作

- **Evidence locator**：
  - `AMBP/acceptance/toolchain-coverage.tsv:33` `AUDIO-01 = Web Audio API + ZzFX + Tone.js`；`package.json` 無 `zzfx`／`tone`；`src/engine/audio.ts` 只有 `AudioContext`／`createOscillator`／`createBufferSource`（無 ZzFX/Tone import）
  - `toolchain-coverage.tsv:37` `QA-02 = Playwright + Trace Viewer`／`qualification_evidence=pinned browser + trace/video/screenshot`；實際 `tests/qa/e2e.mjs:5` 只 `import { chromium } from "playwright-core"`；`:29-45` `findChrome()` 任選系統 Chrome/Edge/Chromium；`:133-142` `chromium.launch({ headless:true, args:[--use-angle=swiftshader,...] })`；全檔無 `trace`／`video` 啟用；`qa-report.json` 只記 `chrome_path`，無 Chrome 版本
  - `toolchain-coverage.tsv:39` `QA-04 = Chrome DevTools Protocol / Spector.js`（ADOPT／CANDIDATE_NEEDS_TRC）；repo 無 CDP/Spector 使用（只 `renderer.info.render` 計數，`src/engine/runtime.ts:75-88`）
  - `toolchain-coverage.tsv:40` `QA-05 = FFmpeg`（ADOPT／CANDIDATE_NEEDS_TRC）；repo 無 ffmpeg 呼叫、無影音證據
  - `toolchain-coverage.tsv:45` `STD-01 = glTF 2.0 / GLB + Metallic-Roughness PBR`（`SPEC_AUTHORITATIVE`）；repo 無 `.glb` 資產／validator 呼叫；`README.md` 自稱「PBR-ish material factory」；`src/engine/materials.ts:157-167` 用 `MeshStandardMaterial` + `CanvasTexture`，無 roughnessMap/metalnessMap/normalMap（grep 無命中）
  - `toolchain-coverage.tsv:20-22,27`（ASSET-02 Blender、ASSET-03 Material Maker、ASSET-04 LYGIA、ASSET-09 Khronos glTF Validator）皆 `ADOPT` 但 0.1.0 無任何使用（`README.md`「no imported art assets」；`CLOSEOUT.md` §5.3 列為 optional follow-up）
  - `toolchain-coverage.tsv:29` `GAME-01 Godot = CONDITIONAL / AUTHORIZED_B_ONLY`；`README.md`「The legacy Godot profile from the AMBP is not used by these three web-reference games」；`docs/IMPLEMENTATION-REPORT.md` REQ-009 以 Three.js「Windforge」替代 B profile
  - `toolchain-coverage.tsv:48` `STD-04 = SPDX / CycloneDX / Syft / OSV / REUSE`（ADOPT／CANDIDATE_NEEDS_TRC）；repo 無 SBOM、無 LICENSE、無 NOTICE、無 OSV/REUSE 收據
- **影響**：`toolchain-coverage.tsv` 是 canonical 的「具名＋防降級」權威；目前把「已選但未觸發」與「已實際使用」混在同一 ADOPT 列，讀者會誤以為 0.1.0 已使用 Blender/Material Maker/LYGIA/ZzFX/Tone/Trace Viewer/FFmpeg/CDP/glTF Validator/Godot。這正是 A5 的 M29（工具降級／未資格化 Active）要防的型態；即使欄位是 `CANDIDATE_NEEDS_TRC`，列名與 disposition 仍造成誤導。另 `STD-01` 的 `SPEC_AUTHORITATIVE` 搭配「PBR-ish」屬過度宣稱。
- **RCA**：工具表是從藍圖一次性抽取的 50 列名單（`scripts/build_ambp_artifacts.py:287+` 內嵌），沒有針對 0.1.0 實作範圍做 disposition 分流；實作採「最小原生 Three.js 套件」以離線完成，未回頭把未觸發列改為 `NOT_TRIGGERED`。
- **修補建議**：在 `AMBP/r2` 為每列增加 `r2_disposition`（`CONSUMED_LOCAL`／`NOT_TRIGGERED_IN_0_1_0`／`HOLD_EXTERNAL`／`DEFERRED`）與證據 locator；把複合列拆開（AUDIO-01 → Web Audio API 已用 + ZzFX/Tone.js 未用；QA-02 → playwright-core 已用 + Trace Viewer/pinned browser 未用；STD-01 → Three.js MeshStandardMaterial 已用 + GLB/PBR map validator 未用）；不要把 `SPEC_AUTHORITATIVE` 讀成已驗證。

### F-A8-03 — HIGH — Secret scan 覆蓋缺口（跳過全部 `.ts`／`.html`／`.css`）＋文件復現命令未帶 `--deny-file`＋CI 沒有 secret scan step

- **Evidence locator**：
  - `scripts/secret_scan.py:17-18`：`TEXT_SUFFIXES = {".md", ".txt", ".json", ".tsv", ".py", ".yml", ".yaml", ".ps1", ".js", ".mjs", ".toml", ".cfg", ".gitignore", ".gitattributes"}` — **無 `.ts`、`.tsx`、`.html`、`.css`、`.svg`**
  - 檔案計數（排除 `.git`/`node_modules`/`dist`）：`.ts` 26、`.html` 4、`.css` 1 = **31 個文字檔從未進掃描器**（含 `src/**/*.ts` 全部產品源碼、`tests/unit/*.ts`、`*.html` 入口頁）
  - `scripts/secret_scan.py:41-42`：`--deny-file` 才啟用 `exact_local_credential_match`；`HANDOFF.md` 復現段（`python -B scripts\secret_scan.py --root . --out evidence\secret-scan.json`）與 `docs/reproduction.md` §6 都**未帶** `--deny-file`；`README.md` 也只說「secret scan clean」
  - `evidence/secret-scan.json`：`scanned_text_files=149`、`verdict=CLEAN`（當時）；本次只讀重跑（無 `--out`）`scanned_text_files=169`、CLEAN — 數量變化只因 r2 json 檔加入，仍不含 `.ts/.html/.css`
  - `.github/workflows/validate.yml` 全部 6 個 verify step＋aggregate：**無 secret scan、無 manifest verify、無 package step**
- **影響**：「secret scan CLEAN」的實際覆蓋只有 149/169 個文字檔，核心產品源碼（TypeScript）與 HTML 完全未掃；本地憑證精確比對規則在文件化流程中從未啟用。屬 `HG07`／`REQ-APGGE-023`／`M35` 的證據強度缺口，不是「已洩漏」的證明，但「CLEAN」不可被當成全覆蓋保證。
- **RCA**：掃描器白名單式副檔名枚舉漏掉前端源碼類型；`--deny-file` 是選用參數，復現文件未同步；CI workflow 只覆蓋 AMBP 結構與產品 build/test，未接 secret/manifest 閘。
- **修補建議（本輪可做）**：`secret_scan.py` 加入 `.ts/.tsx/.html/.css/.svg/.mjs` 等；文件復現命令補 `--deny-file <憑證檔路徑>`（路徑非秘密，內容只在記憶體比對、不輸出）；CI verify job 增 secret scan（不帶 deny-file，因 CI 無本機憑證）與 manifest verify step；`evidence/secret-scan.json` 重跑並記 `scanned_suffixes` 清單；加一個 mutation（把 token 樣式放進 `.ts` 檔，要求掃描器必須命中）。

### F-A8-04 — HIGH — 公開 v0.1.0 在「LICENSE 未決、無 SBOM/第三方聲明、AMBP acceptance 全 NOT_RUN」狀態下發佈，且 CLOSEOUT 寫「no pending product gate」

- **Evidence locator**：
  - `LICENSE-PENDING.md`：「No open-source license has been assumed…」「**Before implementing or distributing a game, resolve the license decision in WP00/WP03/WP23**…」
  - repo 內無 `LICENSE`、無 `NOTICE`、無 `SBOM`/`THIRD_PARTY` 檔（`Get-ChildItem -Recurse` 只找到 `LICENSE-PENDING.md`）；`package.json` 無 `license` 欄位
  - `CLOSEOUT.md` §2 表列 License `LICENSE-PENDING.md`「Owner decision still open; not a code/test failure」；§5 第 1 項「Choose the repository/game license and replace `LICENSE-PENDING.md`」列為 future follow-up；§5 開頭「The shipped product has no known failing build, unit, E2E, manifest, secret or AMBP-structural gate.」
  - `RELEASE-v0.1.0.md`：`MAIN_PRIMARY_RELEASED_V0_1_0`；`https://github.com/shw097-team/APGGE/releases/tag/v0.1.0`；同時寫「not an external J5/host attestation」
  - `AMBP/r1/ACCEPTANCE-REPORT.md`：「Game product acceptance: NOT_RUN」「Public game release: not authorized by this AMBP task」；`AMBP/acceptance/cases.tsv` 122/122 `NOT_RUN`
  - `AMBP/acceptance/hard-gates.tsv` HG07（每 used dep/asset 需 verified permission/attribution/distribution + SBOM exact-set）；`AMBP/acceptance/requirements.tsv` REQ-APGGE-023；`toolchain-coverage.tsv:48` STD-04 `CANDIDATE_NEEDS_TRC`
- **影響**：公開 repo 在無 LICENSE（默認 all-rights-reserved，外部無再散布授權）與無 SBOM/attribution 下已發布 release；與 `LICENSE-PENDING.md` 自身「distribute 前先解」及 HG07 衝突。CLOSEOUT 把 license 稱 non-blocking，易被讀成「AMBP 所有 gate 已清」；實際上 HG07/HG15 及全部 acceptance 未通過。這不是「假造 host PASS」（文件有免責），但屬 claim boundary 不一致與供應鏈/法務 gate 未關。
- **RCA**：Owner 在本輪授權 promotion 至 main primary 與 release；執行者把 Owner 的產品版本發布決策等同於 AMBP 驗收通過，未同步更新 AMBP 狀態或補 SBOM/license。
- **修補建議**：Owner 決定 LICENSE 並補 `LICENSE`；由 `package-lock.json` 生成 SBOM/third-party notice（`npm sbom` 或等價工具，若離線可先做靜態清單）並跑 OSV/REUSE；把 `CLOSEOUT.md`／`README.md`／`RELEASE-v0.1.0.md` 的狀態用語改成「Owner-authorized product/version release；AMBP HG07/HG15/acceptance 仍 NOT_RUN；license/SBOM 為 public release 未關 gate」；在 `AMBP/r2` 建 release-claim 對照表（哪些 claim 是 Owner 產品決策、哪些是 AMBP gate）。

### F-A8-05 — HIGH — Plugin 雙版本同時掛載／快取：CKRS 0.6.0＋0.7.0、Blueprint Compiler 0.5.0＋0.4.0、FDE Stack 0.4.0＋0.2.0；r2 doctor ok 與 canonical CTL-05/H-01 未對齊

- **Evidence locator**：
  - 本機 plugin cache（唯讀清點）同時存在：`…\plugins\cache\ckrs-local\ckrs\0.6.0`、`…\created-by-me-remote\ckrs\0.7.0`、`…\created-by-me-remote\pa-ases-blueprint-compiler\0.5.0`、`…\pa-ases-aes-local\pa-ases-blueprint-compiler\0.4.0`、`…\created-by-me-remote\pa-ases-fde-stack\0.4.0`、`…\pa-ases-aes-local\pa-ases-fde-stack\0.2.0`、`…\aes-local\aes\0.11.0`（`plugin.json` 的 name/version 已逐一讀回）
  - 本 session 的 skill catalog 同時列出兩套同名 skill 根目錄：`ckrs:knowledge-search`（r3 = ckrs-local 0.6.0；r4 = created-by-me-remote 0.7.0）、`pa-ases-blueprint-compiler:blueprint-compile`（r5 = 0.5.0；r16 = 0.4.0）、`pa-ases-fde-stack:fde-*`（r6 = 0.4.0；r17 = 0.2.0）
  - `evidence/toolchain/plugin-file-hashes.json` 只列 6 個檔（AES `__init__.py`、AES bundle.json、AES.lock.json、ckrs 0.7.0 plugin.json、blueprint-compiler 0.5.0 plugin.json＋manifest.json）；**沒有** ckrs 0.6.0、FDE 0.4.0、舊 0.4.0/0.2.0、AES 0.11.0 plugin.json 的 hash
  - `evidence/toolchain/aes-r12-doctor-ckrs.json`：`ok:false`、`status: BINDING_MISMATCH`、`obs_version: 0.7.0`、`expected_version: 0.6.0`
  - `evidence/loop/r2/aes-doctor-ckrs.json`：`ok:true`、`status: VERIFIED_READBACK`、`obs_version: 0.6.0`、tree `6ec12a…`；`evidence/loop/r2/ckrs-version.json` 0.6.0（`plugin_root` 指 `ckrs-local\ckrs\0.6.0`）
  - 但 `evidence/loop/r2/aes-profile.json` 與 `evidence/toolchain/aes-r12-profile.json` **完全相同**：`plugin_bindings.ckrs = "0.7.0"` 而 `ckrs_plugin_tree_sha256 = "6ec12a…"`（0.6.0 的 tree）→ AES profile 本身綁定欄位與 tree pin 不一致
  - `AMBP/acceptance/toolchain-coverage.tsv:6` CTL-05 仍寫 `AES-CKRS 0.7.0 … ACTIVE_MOUNTED_VERSION_DRIFT_RECORDED … BINDING_MISMATCH vs product pin 0.6.0`；`AMBP/r1/CONFLICTS-AND-BLOCKERS.md` H-01 仍 open；`docs/reproduction.md` §1 仍寫「CKRS mounted 0.7.0 … Doctor mismatch is recorded; WP00 owns resolution」
- **影響**：TRC 無法回答「現在 active/consumed 的是哪一個 CKRS／compiler／FDE」；同一 namespace 下兩版 skill 並存可能造成工具契約漂移；r2 只對 `ckrs-local\0.6.0` 跑 doctor 得 ok，就寫成 `VERIFIED_READBACK`，沒有揭露 0.7.0 仍在 cache 且本 session 仍被列出；與 canonical CTL-05／H-01 互相矛盾，也與 `GOAL.md`「AES 0.11.0/r12 與 CKRS 0.6.0/0.7.0 的掛載與漂移」審查要求衝突。
- **RCA**：主機 plugin cache 同時保留舊 `pa-ases-aes-local`／`ckrs-local` 套件與新 `created-by-me-remote` 套件；r1 用 0.7.0，r2 為迎合 AES profile 的 0.6.0 pin 改指 0.6.0 根目錄跑 doctor，但沒有卸載／停用舊版，也沒有建「單一掛載清單」receipt。
- **修補建議**：在 `AMBP/r2` 建 `plugin-mount-manifest.json`：逐一記錄實際 enabled plugin 的 root、version、tree sha256、啟用/停用狀態與來源；若 0.6.0 是 canonical，需停用／隔離 0.7.0 與 0.4.0/0.2.0 舊版並重讀 host 狀態（Owner/WP00 決策，屬 HOLD）；同步更新 CTL-05、H-01、`docs/reproduction.md`、`GOAL.md` 引用的 evidence；不可只保留 0.6.0 的 doctor 成功輸出。

### F-A8-06 — MEDIUM — Node／Chrome／runner pin 漂移；QA-02 的「pinned browser」未達成

- **Evidence locator**：
  - `AMBP/acceptance/toolchain-coverage.tsv:10` CTL-09 `Node.js 24.19.0 (observed)`、`OBSERVED_DRIFT_FROM_AES_R12_PIN`（`AMBP/r1/DRIFT-AND-COVERAGE-AUDIT.md` §2 寫 AES r12 pin 24.24.0）
  - `.github/workflows/validate.yml:20-24`：`actions/setup-node` `node-version: "24"`（浮動 major，非 24.24.0 或 24.19.0）
  - `package.json` `engines.node: ">=22.12.0"`（無 exact pin；無 `packageManager` 欄位）
  - `tests/qa/e2e.mjs:29-45` `findChrome()` 依序挑系統 Chrome/Edge/Chromium；`:133-142` 用 `playwright-core` 啟動該系統 Chrome（無 Playwright 下載之 pinned browser）；`evidence/implementation/qa-report.json` 只記 `chrome_path`，**無 Chrome 版本**；CI 用 `runs-on: ubuntu-latest`（浮動映像）＋系統 Chrome
- **影響**：build/E2E 的可重現性依賴主機/runner 映像的 Node 與 Chrome；不同 Chrome 版本或 Node 24.x 小版可能改變行為；`QA-02` 列宣稱 `pinned browser + trace/video` 實際無 pin、無 trace、無 video。與 `HG14`（immutable build/run/runner env digest）有落差。
- **RCA**：`playwright-core` 刻意不下載瀏覽器以省空間，改抓系統 Chrome；workflow 用 setup-node 的 `24` 浮動；未在 qa-report 記瀏覽器版本。
- **修補建議（本輪可做）**：CI 改 `node-version: "24.24.0"`（或 Owner 批准的 pin）並加 `packageManager` 欄位；`e2e.mjs` 啟動時把 `browser.version()`、Chrome executable 路徑、OS/arch、Node 版本寫進 `qa-report.json`；`validate.yml` 固定 `runs-on: ubuntu-24.04`；在 r2 TRC 投影把 QA-02 拆成「playwright-core（已消費）＋ Trace Viewer（未觸發）＋ pinned browser（未做）」；若無法 pin Chrome，於 `AMBP/r2` 明記 `SOFTWARE_SMOKE_ONLY` 不得升格為 HG12。

### F-A8-07 — MEDIUM — CI 治理未達 REQ-025／WF-18：無 `merge_group`、無 ruleset/branch protection readback、無 secret scan/manifest step

- **Evidence locator**：
  - `.github/workflows/validate.yml:3-7` 觸發只有 `push`、`pull_request`、`workflow_dispatch`（無 `merge_group`）
  - `.github/workflows/validate.yml:8-10` `permissions: contents: read`（良好）；`:22`、`:26`、`:48` actions 皆以 40-hex commit SHA pin（良好）；無 `pull_request_target`（良好）；`:59-67` aggregate job `if: ${{ always() }}` + `test "$VERIFY_RESULT" = "success"`（良好，防 skip/neutral）
  - 但 verify job steps 只有 verify_ambp、test_mutations、npm ci、npm run build、npm run test:unit、npm run test:e2e、upload-artifact — **無 secret_scan、無 build_manifest --verify、無 package_apgge**
  - `AMBP/acceptance/toolchain-coverage.tsv:12` CTL-11 `PIN_AND_RULESET_NOT_VERIFIED`；`AMBP/r1/CONFLICTS-AND-BLOCKERS.md` H-09 `NOT_CONFIGURED/NOT_VERIFIED`；`evidence/github/` 無任何 ruleset／branch protection／required checks／environment protection readback 檔
  - `AMBP/acceptance/requirements.tsv` REQ-APGGE-025 要求「same-SHA merge_group coverage and protected required checks」；`workflow-capabilities.tsv:19` WF-18 fail-closed「ruleset unset = HOLD」
- **影響**：CI 的「綠色」只覆蓋本地結構＋產品測試；受保護 check／merge queue／required reviewer 未被證；secret/manifest 不在 CI 閘；REQ-025 不能宣稱滿足，H-09 仍 HOLD。CI 的成功 summary 不能被讀成「protected merge/release gate 已驗」。
- **RCA**：workflow 是 r1 的最小回歸設計（只接 AMBP 結構與產品測試）；GitHub ruleset 設定屬 Owner/遠端 repo 設定，需要憑證與網路才能 readback。
- **修補建議（可做部分）**：workflow 加 secret scan（無 deny-file）、`build_manifest.py --verify`（L4 重建 manifest 後）、`merge_group` trigger（若啟用 merge queue）；保留 job-level `permissions: contents: read`。HOLD 部分：用 Owner 憑證經 GitHub API 取 ruleset／branch protection／required status checks 原始 JSON 存入 `evidence/github/` 並在 `AMBP/r2` 更新 CTL-11。

### F-A8-08 — MEDIUM — 目前 `DELIVERY-MANIFEST.json --verify` 實測 FAIL（UNLISTED r2 檔）；文件計數與 r2 source-hashes 行數不一致

- **Evidence locator**：
  - 本次只讀執行 `python -B scripts/build_manifest.py --root . --verify` → `{"ok": false, "errors": ["UNLISTED:evidence/loop/r2/aes-doctor-ckrs.json", … "UNLISTED:orchestration/loop-r2/harness-contract.json", …], "file_count": 205}`，exit=1（因 r2 產物尚未 commit、manifest 仍停在 HEAD）
  - `DELIVERY-MANIFEST.json`：`file_count=205`、`total_bytes=17,866,195`；`docs/releases/v0.1.0.md` 寫「196-file manifest」
  - `evidence/loop/r2/source-hashes.json`：`lines: 1680 / 5209 / 6890`；實際 `source/*.md` 行數 1,849 / 7,771 / 10,433；canonical `evidence/source/source-inventory.json` 為 1,849 / 7,771 / 10,433；sha256 與 bytes 三處一致
  - `evidence/loop/r2/` 目前只有 mount 檔（`aes-*`、`ckrs-*`、`git-*`、`source-hashes.json`、`before/*`）；尚無 r2 secret-scan、r2 manifest、r2 readback（PLAN L4 尚未到）
- **影響**：在此 snapshot，「manifest verified」不成立；「196-file manifest」與實際 205 不一致；r2 mount 的來源行數 receipt 若被下游引用會產生行號 locator 漂移（A6 依賴行號）。這些屬流程中狀態（Main 尚未到 L4），但必須在 L4 前修正，不能沿用舊 manifest 宣稱通過。
- **RCA**：r2 控制包在 L0/L1 新增但 manifest 只在 release 時重建；release notes 手寫舊計數；r2 行數可能用了不同計數法（1680 = 藍圖 non-empty 行數，但 5209/6890 與 non-empty 5201/6883 也不符，疑為估算或不同 reader）。
- **修補建議（可做）**：L4 在 r2 全部合併後重建 `DELIVERY-MANIFEST.json` 並 `--verify`；修正 `docs/releases/v0.1.0.md` 計數或改為指向 manifest digest；修正 `evidence/loop/r2/source-hashes.json` 行數為 1849/7771/10433（或改名 `nonempty_lines` 並重算）；把 r2 `secret-scan`、`manifest verify`、`readback` 放入 `evidence/loop/r2/`。

### F-A8-09 — MEDIUM — 遠端／CI／release 證據全為本機摘要、覆蓋舊 commit、無產生腳本、本輪離線無法獨立驗證

- **Evidence locator**：
  - 本次 `git ls-remote origin` → `fatal: unable to access 'https://github.com/shw097-team/APGGE.git/': Could not resolve host: github.com`（exit 128）；無法驗證遠端
  - `evidence/github/implementation-readback.json`：`verified_commit_sha = 8c139cf…`（舊於 HEAD `c756473`）；`evidence/github/remote-readback.json`：`verified_commit_sha = be25a8a…`（更舊）
  - `evidence/github/implementation-ci.json`：`run_id 51124806660`、`head_sha 8c139cf…`、steps 為手寫摘要字串（非 GitHub API raw JSON）
  - `evidence/release/v0.1.0/readback.json`：`tag_target_commit_sha = 6d70f45…`、`ci.main_run_id 51199463889 success`、`ci.tag_run_id 51199876597 success`；`github-release.json`：`release_id 493736568`、assets digest、`owner_authorization` 字串
  - `scripts/` 內**沒有**產生 `evidence/release/v0.1.0/*.json` 的腳本（`grep -i release scripts/*.py` 只找到 `package_apgge.py` 打包與 `github_readback.py` 的 repo/commit/bundle 比對；`github_readback.py` 不查 tag/release/assets/ruleset/CI runs）
  - HEAD `c756473`（"Record v0.1.0 release readback and publication evidence"）本身無對應 CI/readback 檔；`evidence/github/` 最後一筆仍是 `8c139cf`
- **影響**：release tag／GitHub Release assets／CI run IDs／ruleset 的證據目前是「本機手寫 JSON 摘要」，無原始 API 回應、無時間戳、無腳本可重現；本輪離線無法確認 remote 是否仍匹配。任何「遠端 readback 已驗證」只能指舊 commit `8c139cf`／`be25a8a`，不能指 HEAD 或 r2。
- **RCA**：`github_readback.py` 只覆蓋 repo default branch 的 bundle/master/key blobs；release/CI/tag/ruleset 的 JSON 由手動或 session 內臨時腳本填寫，未沉澱成 repo 腳本；`c756473` 是 release 之後的證據 commit，未再跑 readback。
- **修補建議**：新增 `scripts/release_readback.py`（或擴充 `github_readback.py`）抓取 tag ref、release by tag、assets digest、CI runs、ruleset 並保存 raw response + timestamp + commit SHA 到 `evidence/release/`／`evidence/github/`；L4 對最終 commit 重跑；本輪在報告與 r2 狀態標 `REMOTE_UNVERIFIED_OFFLINE`，不得沿用舊 readback 當 r2 PASS。

### F-A8-10 — MEDIUM — `workflow-capabilities.tsv` 18 條工作流有多條只有「宣稱的 evidence 欄位」而無實際 receipt；REQ-017 的「isolated reviewer independent」與 reviewer 自述矛盾

- **Evidence locator**：
  - `AMBP/acceptance/workflow-capabilities.tsv:10` WF-09 Oracle Lock（evidence: `signed/frozen digest`）；repo 無任何 oracle-lock／frozen digest 檔
  - `workflow-capabilities.tsv:12` WF-11 FSAR（owner: Independent Reviewer；fail_closed: reviewer cannot self-sign）；`evidence/implementation/review/reviewer-report.md:3-6`：「Reviewer: Main-compiled internal review after a QA1 lane was interrupted before producing output. **This is not an external independent reviewer** and does not claim host/J5 attestation.」；`docs/IMPLEMENTATION-REPORT.md` §3 REQ-017 卻寫「isolated reviewer … independent of author state」
  - `workflow-capabilities.tsv:13` WF-12 LKG/rollback（evidence: `tested restore + digest match`）；repo 無 LKG artifact、無 restore 測試 receipt；`HANDOFF.md` 只給「revert to tag v0.1.0」文字程序
  - `workflow-capabilities.tsv:14` WF-13 Mission Gate（evidence: `authentic Mission receipt`）；`evidence/toolchain/aes-r12-loop-status.txt` 為 `FAIL_CLOSED`（FSOC anchor mismatch）；`AMBP/r1/ACCEPTANCE-REPORT.md`「AES formal Mission acceptance: NOT_RUN」
  - `workflow-capabilities.tsv:15` WF-14 CEE（evidence: `descriptive comparison log`）；repo 無 CEE log
  - `workflow-capabilities.tsv:18` WF-17 E0–E12 transaction（evidence: `same-oracle test and rollback receipts`）；repo 無 E0–E12 transaction receipt
  - `workflow-capabilities.tsv:19` WF-18 CI / protected check：只部分有 workflow，無 ruleset readback（見 F-A8-07）
  - `workflow-capabilities.tsv:6` WF-05 TRC：只有 `toolchain-coverage.tsv` 表，無 per-tool ledger（見 F-A8-11）
  - `workflow-capabilities.tsv:3` WF-02 AIKD、`:5` WF-04 SBB-LI：只有 `AMBP/acceptance/contracts.tsv` 的 `SBB_DECISION:DEF-001..006` 與 workstreams 文字，無 SBB-LI 驗證 receipt
- **影響**：18 條工作流被列為 `ADOPT`／`REUSE_MANDATORY` 且每列都有 evidence 欄位，但真正有 repo 內 receipt 的只有 WF-01/03/06/07/08/15/16 等部分；WF-09/11/12/13/14/17/18 未執行或未產出。這會被下游 AI／工程團隊讀成「AES 全棧工作流已全數消費」。尤其 WF-11 的 FSAR 獨立性與 `docs/IMPLEMENTATION-REPORT.md` REQ-017 的「independent reviewer」映射直接矛盾。
- **RCA**：`workflow-capabilities.tsv` 是能力清單（purpose/evidence 欄位描述應有證據），不是狀態表；r1/r2 沒有另建 workflow 執行狀態投影；implementation loop 的 reviewer 由 Main 自己整理（QA1 lane 中斷），未取得 fresh read-only context 簽發 FSAR。
- **修補建議**：在 `AMBP/r2` 建 `workflow-execution-status.tsv`（wf_id、status ∈ RECEIPT_PRESENT / PARTIAL / NOT_RUN / HOLD、receipt locator、缺口）；把 `docs/IMPLEMENTATION-REPORT.md` REQ-017 改為「local QA script + Main-compiled internal review；非 independent FSAR；FSAR=NOT_RUN/HOLD」；補 Oracle Lock digest、LKG 還原測試、CEE log、E0–E12 收據或明記 NOT_RUN；WF-11 由 fresh read-only reviewer 重做（或標 HOLD）。

### F-A8-11 — MEDIUM — `toolchain-coverage.tsv` 有 dangling evidence 參照（`evidence/environment.txt` 不存在）；consumed 工具無 per-tool TRC ledger／rollback receipt

- **Evidence locator**：
  - `AMBP/acceptance/toolchain-coverage.tsv:8-11` CTL-07 Python 3.11.9（`ACTIVE_PROBED`）、CTL-08 Git 2.53.0（`ACTIVE_PROBED`）、CTL-09 Node 24.19.0（`OBSERVED_DRIFT_FROM_AES_R12_PIN`）、CTL-10 GitHub CLI（`NOT_AVAILABLE`）的 `source_refs` 全部指 `evidence/environment.txt`
  - `Test-Path evidence\environment.txt` → **False**；`evidence/` 頂層只有 `secret-scan.json`（無環境版本 receipt 檔）
  - 版本數字只出現在敘事文件：`workstreams/A4-aes-toolchain.md` §2、`AMBP/r1/DRIFT-AND-COVERAGE-AUDIT.md` §2、`GOAL.md`、`AMBP/MASTER-BLUEPRINT.md:161` — 非 raw probe 輸出
  - 無 `evidence/toolchain/trc-*.json` 或等價 per-tool ledger；`toolchain-coverage.tsv` 每列只有單一 `qualification_evidence` 字串；consumed 工具的證據只散落在 `evidence/implementation/{build,unit,e2e}-final.txt` 與 `package-lock.json`
  - `AGENTS.md`「TRC truth」要求 used tool `pinned, probed, actually consumed, evidenced and rollback-tested`；repo 無任何 rollback 測試 receipt（`evidence/implementation/history/` 只有 build/e2e/unit 重跑紀錄）
- **影響**：`ACTIVE_PROBED`（Python、Git）與 Node observed drift 的證據 locator 斷鏈；TRC 的 `probe`/`rollback` 環節對所有 consumed 工具皆缺 receipt；「TRC 已閉環」不可宣稱。
- **RCA**：r1 文件寫了 `evidence/environment.txt` 參照，但環境探測輸出未落盤成 repo 檔；TRC ledger 只在表格欄位以文字描述，沒有結構化 receipt 檔與 rollback 測試。
- **修補建議（本輪可做）**：新增 `evidence/toolchain/environment.json`（或 `.txt`）保存實際 `python --version`、`git --version`、`node --version`、`npm --version`、Chrome 版本／路徑、OS 版本的原始輸出與時間；新增 `evidence/toolchain/trc-ledger.json` 逐工具記錄 pin（lockfile integrity／version）、probe ref、consume ref（log 檔＋行／digest）、rollback 方法與是否已測；至少為 Three.js／TS／Vite／Vitest／playwright-core 補一次可重現的 rollback 測試（例如 pin 回舊版 lock 後 `npm ci` 或 `git checkout` 後重跑 unit，記錄 exit）。

### F-A8-12 — LOW/MEDIUM — Verifier／mutation 對 TRC、證據引用與 r2 控制包存在盲點

- **Evidence locator**：
  - `scripts/verify_ambp.py:292-300`：工具表只驗證欄位非空、required 名稱出現、`SELECTED`+`QUALIFIED/INSTALLED` 不共存；不驗證 qualification_evidence 的檔案是否存在、不驗證 state 與實際 consume 是否一致、不驗證 `source_refs` 是否存在（故 F-A8-11 的 dangling 沒被抓到）
  - `scripts/verify_ambp.py:388-398`：contract 只驗 `$schema`、`required`、`properties` 存在；未對任何實例做 JSON Schema validation（見 F-A8-13）
  - `scripts/verify_ambp.py:415-419`：只檢查 `evidence/toolchain/*` 特定檔存在且 >0 bytes，不驗內容／digest／版本
  - `scripts/verify_ambp.py:328-350`：governance 只讀 r1 的 `orchestration/goal-card.json` 與 `lane-matrix.json`；`lane_count == 6` 硬編碼；不檢查 `orchestration/loop-r2/*` 或 `harness-contract.json` 的 A6/A7/A8 lanes
  - `scripts/test_mutations.py:287` M39 只測「把 SELECTED 改成 QUALIFIED」字串共存；無 mutation 測「consumed 但 state 仍 CANDIDATE」、「qualification evidence 檔不存在」、「secret scan 漏 .ts」、「缺 SBOM/LICENSE」、「remote readback 過期」、「引入第二 runtime/scheduler」
  - `scripts/verify_ambp.py:228,278` 強制 cases/PG 全部 `NOT_RUN`（與 F-A8-01 衝突）
- **影響**：目前的 1,154 checks / 42 mutations 全綠不能證明 TRC truth、證據引用完整性、r2 控制包合法性或 secret scan 覆蓋；屬「測試覆蓋盲點」而非現有 PASS 造假。
- **RCA**：r1 verifier 的設計目標是 AMBP 編譯期 exact-set/placeholder/防篡改；未把「工具狀態 ↔ 實際 receipt」與 r2 控制包納入。
- **修補建議**：新增 checks：所有 `evidence/...` 字串 ref 必須存在（或標 allowlist）；consumed 狀態需有 ledger 條目與 receipt 路徑；r2 DAG/task-list/harness-contract 的 owner、write_scope、acyclic 驗證；新增 mutations M44+：dangling evidence ref、consumed-but-candidate、secret token 放 `.ts`、移除 LICENSE/SBOM、過期 readback、r2 DAG cycle、第二 scheduler 檔案等。

### F-A8-13 — LOW — STD-03 `JSON Schema 2020-12 = ACTIVE_FOR_APGGE` 只有 schema 檔存在性檢查，無任何實例驗證

- **Evidence locator**：`AMBP/acceptance/toolchain-coverage.tsv:47` STD-03 `ADOPT`／`ACTIVE_FOR_APGGE`／`qualification_evidence=schema tests`；`scripts/verify_ambp.py:388-398` 只驗 5 個 schema 檔的 `$schema`/`required`/`properties`；全 repo 無 `jsonschema` import／無 schema 對產品資料（recipe、game-brief、art-direction、visual-defect、evidence）的驗證呼叫（`Select-String 'jsonschema|schema' scripts tests` 只命中上述存在性檢查與字串）
- **影響**：`ACTIVE_FOR_APGGE` 與「schema tests」被讀成契約已實際驗證；實際上 5 個 domain schema 從未對任何實例執行 validation，產品 `src/engine/recipes.ts` 的 recipe 物件也未對 `recipe.schema.json` 校驗。
- **RCA**：r1 只做契約檔投影；未安裝/使用 JSON Schema validator（屬外部 Python 套件，需 TRC）。
- **修補建議**：本輪可用 Python 標準庫做最小結構驗證或引入已授權 validator 並記 TRC；否則在 `AMBP/r2` 把 STD-03 降級為 `DECLARED_ONLY`，不得寫 `schema tests` 已通過。

### F-A8-14 — LOW — 文件／plugin 中繼資料小漂移與 r2 控制包狀態未同步

- **Evidence locator**：
  - `docs/releases/v0.1.0.md`「196-file manifest」vs `DELIVERY-MANIFEST.json file_count=205`（同 F-A8-08）
  - `evidence/toolchain/pa-compiler-plugin.json`：`version: 0.5.0` 但 `extensions.com.openai.interface.displayName: "PA-ASES Blueprint Compiler-0.4.0"`（顯示名殘留舊版）
  - `orchestration/loop-r2/task-list.tsv`：R2-00 `IN_PROGRESS`、其餘 `PENDING`（A6/A7/A8 正在執行但狀態未更新）；`orchestration/loop-r2/harness-contract.json` 只有 A6/A7/A8 三 lane，未含 MAIN lane 的 write_scope；`orchestration/loop-r2/jit-routing.json` 的 `external-provider-qualification` 狀態 `NOT_TRIGGERED` 但備註提到 `AMBP/r2`（尚不存在）
  - `evidence/loop/r2/` 無 `mount-*` 檔（PLAN L0 寫 `evidence/loop/r2/mount-*`），實際用 `aes-*`/`ckrs-*`/`source-hashes.json`
- **影響**：中繼資料不一致會增加下游誤讀；r2 控制包未經 verifier 驗證（見 F-A8-12）。屬 LOW。
- **RCA**：release 後才加 r2 控制包；plugin manifest 顯示名未同步；task-list 為即時狀態檔未在 snapshot 時更新。
- **修補建議**：同步顯示名／文件計數；在 L4 更新 task-list 與 r2 DAG 狀態；在 `harness-contract.json` 補 MAIN lane；verifier 加入 r2 檢查。

### F-A8-15 — OBSERVATION — AES 整合 loop `FAIL_CLOSED`、無 Mission receipt、local receipts 僅結構性：文件已如實揭露，須維持 HOLD

- **Evidence locator**：`evidence/toolchain/aes-r12-loop-status.txt`（`ok:false`、`FAIL_CLOSED`、FSOC `ANCHOR_CANDIDATE_MISMATCH`/`ANCHOR_RAW_SET_MISMATCH`/`SUBJECT_TREE_DIGEST_MISMATCH`）；`AMBP/r1/DRIFT-AND-COVERAGE-AUDIT.md` §2 已揭露；`evidence/loop/verify-raw.json` `can_accept_mission:false`、`host_authenticity_verified:false`；`AMBP/r1/ACCEPTANCE-REPORT.md`「AES formal Mission acceptance: NOT_RUN」；`workflows/WF-13` 無 receipt。
- **判定**：不是缺陷隱藏，而是**真 HOLD**：`aes version`/`doctor`/`plan validate` ok 只證明結構可讀；不可稱 AES integrated loop PASS 或 Mission accepted。任何 `AMBP/r2` 更新必須保留 `STRUCTURAL_PASS_ONLY`／`TEST_ENV_ONLY` 邊界。

### F-A8-16 — OBSERVATION — 單一 Owner／Main／無第二 scheduler/daemon/task store／第四 runtime：未見違反（結構性通過，附範圍限制）

- **Evidence locator**：`orchestration/goal-card.json`（`owner:"user"`、`canonical_writer:"Main"`、`authority:"AES_ONLY"`）；`orchestration/lane-matrix.json`（唯一 `MAIN`、disjoint write scopes、lane_count 6）；`orchestration/loop-r2/harness-contract.json`（`single_owner:"user"`、`single_canonical_writer:"Main"`、A6/A7/A8 只寫 `workstreams/loop-r2/A*-*`）；`AMBP/acceptance/owners-raci.tsv`（8 roles，maker/reviewer/publisher/controller 分離）；`scripts/verify_ambp.py:318-350` 驗 owner/canonical_writer/authority/evidence_boundary/single_main/disjoint/lane_count；`workstreams/` 只有 A1–A5 研究稿＋本 r2 lane 目錄；`package.json` 只有 `three` 一個 runtime dependency 與 dev 工具；`src/**` grep 無 `WebSocket|XMLHttpRequest|fetch(|express|sqlite|scheduler|daemon|queue`（只有 `setTimeout` 用於 toast）；`tests/qa/e2e.mjs` 只啟 Vite preview（測試用臨時 server，非產品 daemon）。
- **範圍限制**：`orchestration/loop-r2/*` 是 Main 手寫投影，不是 AES state DB／grant／lease／effect ledger 的 authentic receipt；`verify_ambp.py` 尚未檢查 r2 控制包（F-A8-12）；r2 `harness-contract.json` 缺 MAIN lane write_scope 條目（F-A8-14）。結論：無證據顯示引入第二 scheduler/daemon/task store/第四 runtime，但「AES 全棧 grant/lease/effect 已實跑」不可宣稱。

---

## 3. 工具／技術／選型／工作流／開源具名防降級表（文件宣稱 vs 實際 0.1.0）

> 狀態詞彙以 `toolchain-coverage.tsv` 原文為準。`CANDIDATE_NEEDS_TRC` 不等於已消費；下表「實際使用」只以 repo 內可驗證檔案為據。

### 3.1 控制面／供應鏈／CI

| ID | 名稱 | 文件宣稱（state @ locator） | 實際 0.1.0 使用與證據 | 差異／判定 |
|---|---|---|---|---|
| CTL-01 | Native Codex Goal/Plan/subagent/worktree/resume | `ADOPT`／`ACTIVE_MOUNTED`（`toolchain-coverage.tsv:2`） | `orchestration/*.json`、A1–A5 workstreams、r2 lane 檔 | 投影存在；非 AES state DB receipt；未見第二 scheduler（PASS 結構性） |
| CTL-02 | AES 0.11.0 / AMBP 2026.12.22-r12 | `ADOPT`／`ACTIVE_OWNER_SELECTED`（`:3`） | `evidence/toolchain/aes-r12-version.json`、`aes-r12-doctor.json`、`aes-r12-plan-validate.json`；`aes-r12-loop-status.txt` FAIL_CLOSED | 版本/doctor/plan 可讀；**integrated loop／Mission HOLD**（F-A8-15） |
| CTL-03 | Blueprint Compiler 0.5.0 skill + pa-ases 0.1.0 runtime | `ADOPT`／`SKILL_CONTRACT_WITH_RUNTIME_VERSION_DRIFT`（`:4`） | `evidence/toolchain/blueprint-compiler-manifest.json`（0.5.0 skill manifest）、`pa-ases-runtime-version.txt`（0.1.0）、`evidence/loop/compile-raw.txt`、`bundle-info.txt` | 0.5.0 executable 不存在（H-02 HOLD）；另有 0.4.0 plugin 同時掛載（F-A8-05）；plugin displayName 仍寫 0.4.0（F-A8-14） |
| CTL-04 | PA-ASES FDE Stack 0.4.0 | `ADOPT`／`MOUNTED_DEFERRED_EXECUTION`（`:5`） | 無 FDE execute/assure/deliver receipt；另有 0.2.0 plugin 掛載 | **未消費**；應標 NOT_RUN/HOLD；雙版本（F-A8-05） |
| CTL-05 | AES-CKRS 0.7.0 | `ADOPT`／`ACTIVE_MOUNTED_VERSION_DRIFT_RECORDED`（`:6`） | r1：`aes-r12-doctor-ckrs.json` BINDING_MISMATCH（0.7.0 vs 0.6.0）；r2：`evidence/loop/r2/aes-doctor-ckrs.json` ok 0.6.0；r2 `ckrs-version.json` 0.6.0；本 session 仍見 0.6.0+0.7.0 兩根 | **漂移未解**（H-01）；canonical 與 r2 evidence 矛盾（F-A8-05） |
| CTL-06 | OpenSpec 2.4.1 | `ADOPT`／`QUALIFIED_IN_AES_R12_NOT_REPROBED`（`:7`） | `AMBP/openspec/.../spec.md` 存在；無 openspec CLI 消費 receipt | 只投影檔，未 reprobe（文件已自承） |
| CTL-07 | Python 3.11.9 | `ADOPT`／`ACTIVE_PROBED`（`:8`） | `scripts/*.py` 實跑；`source_refs=evidence/environment.txt` **不存在** | 證據斷鏈（F-A8-11） |
| CTL-08 | Git 2.53.0 | `ADOPT`／`ACTIVE_PROBED`（`:9`） | git log/status 可用；`source_refs` 缺檔 | 同上 |
| CTL-09 | Node.js 24.19.0 (observed) | `ADOPT`／`OBSERVED_DRIFT_FROM_AES_R12_PIN`（`:10`） | npm ci/build/test 實跑；CI `node-version:"24"`；`engines >=22.12.0` | AES pin 24.24.0 vs observed 24.19.0 vs CI 浮動 24（F-A8-06） |
| CTL-10 | GitHub CLI | `DEFER`／`NOT_AVAILABLE`（`:11`） | REST 由 `github_readback.py` 用（憑證檔只讀進記憶體、HTTP header 傳遞，未進 argv/log） | 一致；但 `source_refs` 缺檔（F-A8-11） |
| CTL-11 | GitHub Actions | `ADOPT`／`PIN_AND_RULESET_NOT_VERIFIED`（`:12`） | `.github/workflows/validate.yml`；actions SHA pin；`permissions: contents: read`；aggregate no-skip | ruleset/merge_group/secret scan/manifest 缺（F-A8-07） |
| STD-04 | SPDX / CycloneDX / Syft / OSV / REUSE | `ADOPT`／`CANDIDATE_NEEDS_TRC`（`:48`） | 無 SBOM／LICENSE／NOTICE／OSV receipt | **公開 release 未關 gate**（F-A8-04） |
| STD-05 | SLSA provenance + OpenSSF Scorecard + actionlint + zizmor | `CANDIDATE`／`TRIGGER_ON_WP21`（`:49`） | 未執行；無 provenance/scorecard/actionlint/zizmor 收據 | 一致（未觸發） |
| STD-03 | JSON Schema 2020-12 | `ADOPT`／`ACTIVE_FOR_APGGE`（`:47`） | 5 schema 檔存在；`verify_ambp.py:388-398` 只驗檔形狀 | 無實例 validation（F-A8-13） |

### 3.2 Web runtime／資產／音訊／QA／視覺／標準

| ID | 名稱 | 文件宣稱 | 實際 0.1.0 使用與證據 | 差異／判定 |
|---|---|---|---|---|
| WEB-01 | Three.js | `ADOPT`／`CANDIDATE_NEEDS_TRC`（`:13`） | `package.json` `three 0.188.0`；lockfile 0.188.0；`node_modules/three` 0.188.0；`src/engine/runtime.ts` import THREE；`build-final.txt` 產物 `hud-*.js` 585 kB；`e2e-final.txt` 三遊戲 won | **已 consumed 卻仍標候選**（F-A8-01）；無 rollback receipt；WebGL2 實際走 SwiftShader 軟體渲染（非 GPU） |
| WEB-02 | TypeScript | `ADOPT`／`CANDIDATE_NEEDS_TRC`（`:14`） | `typescript 7.1.2`；`tsc --noEmit` 在 `build-final.txt` exit 0 | 同上（stale TRC） |
| WEB-03 | Vite | `ADOPT`／`CANDIDATE_NEEDS_TRC`（`:15`） | `vite 8.4.5`；build/preview 實跑（`build-final.txt`、`e2e.mjs` preview） | 同上 |
| WEB-04 | WebGL2 | `ADOPT`／`CANDIDATE_NEEDS_TRC`（`:16`） | Chrome SwiftShader WebGL2；`qa-report.json` 無 GPU 名稱；`e2e.mjs:137-141` 強制 `--use-angle=swiftshader` | 軟體 smoke 不可當 HG12 GPU；state stale |
| WEB-05 | WebGPU/TSL | `DEFER`／`CONDITIONAL_NOT_SELECTED`（`:17`） | 未使用 | 一致 |
| WEB-06 | ThreeNative | `CANDIDATE`／`EVALUATE_IN_ISOLATION`（`:18`） | 未使用；無 isolation 比較 receipt | 一致（未觸發） |
| ASSET-01 | Greenware 0.1.5 | `CANDIDATE`／`TRC_SMOKE_NOT_RUN`（`:19`） | 未使用 | 一致（HOLD） |
| ASSET-02 | Blender + Geometry Nodes + Python | `ADOPT`／`CANDIDATE_NEEDS_TRC`（`:20`） | 未使用（README「no imported art assets」；全程序化） | ADOPT 但 **NOT_TRIGGERED**（F-A8-02） |
| ASSET-03 | Material Maker | `ADOPT`／`CANDIDATE_NEEDS_TRC`（`:21`） | 未使用；材質為 `CanvasTexture` + `MeshStandardMaterial`（`materials.ts:33,157-167`） | 同上 |
| ASSET-04 | LYGIA Shader Library | `ADOPT`／`CANDIDATE_NEEDS_TRC`（`:22`） | 未使用；sky 為 engine-native `ShaderMaterial`（`materials.ts:178`） | 同上 |
| ASSET-05..08,10 | FastNoiseLite / Manifold / three-mesh-bvh / glTF Transform / Trimesh | `CANDIDATE`／`DEFER_UNTIL_TRIGGER` | 未使用 | 一致（未觸發） |
| ASSET-09 | Khronos glTF Validator | `ADOPT`／`CANDIDATE_NEEDS_TRC`（`:27`） | 無 GLB 產出、無 validator 呼叫 | ADOPT 但 **NOT_TRIGGERED** |
| GAME-01 | Godot | `CONDITIONAL`／`AUTHORIZED_B_ONLY`（`:29`） | 未使用；Windforge 為 Three.js 實作；`README.md` 明示 legacy Godot profile 未用 | **B legacy profile 未執行**（H-06/CLOSEOUT §5.3）；不得稱 WP18 完成 |
| GAME-02..04 | Rapier / recast-navigation-js / Yuka | `CANDIDATE`／`DEFER_UNTIL_TRIGGER` | 未使用（自寫純 TS 狀態機） | 一致（未觸發） |
| AUDIO-01 | Web Audio API + ZzFX + Tone.js | `ADOPT`／`CANDIDATE_NEEDS_TRC`（`:33`） | 只有原生 Web Audio API（`src/engine/audio.ts` `AudioContext`/oscillator/buffer）；無 zzfx/tone 依賴 | 複合列**誤導**：ZzFX/Tone 未使用（F-A8-02） |
| UI-01 | HTML/CSS + optional React | `ADOPT`／`CANDIDATE_NEEDS_TRC`（`:34`） | vanilla HTML/CSS/TS（`src/ui/hud.ts`、`styles.css`、`*.html`）；無 React | HTML/CSS 已用但 state stale；React 未用（optional 可） |
| FX-01 | AnimationMixer / GSAP / three.quarks | `CANDIDATE`／`DEFER_UNTIL_TRIGGER` | 未使用（手動 update 動畫） | 一致（未觸發） |
| QA-01 | Vitest | `ADOPT`／`CANDIDATE_NEEDS_TRC`（`:36`） | `vitest 5.1.2`；`unit-final.txt` 5 files/24 tests passed | 已 consumed 卻仍候選（F-A8-01） |
| QA-02 | Playwright + Trace Viewer | `ADOPT`／`CANDIDATE_NEEDS_TRC`（`:37`） | `playwright-core 1.66.1`；`e2e.mjs` 系統 Chrome + SwiftShader；62 assertions、9 PNG；無 trace/video；無 pinned browser | **部分**：playwright-core 已用；Trace Viewer/pinned browser 未用（F-A8-02/06） |
| QA-03 | fast-check / Hypothesis | `CANDIDATE`／`DEFER_UNTIL_TRIGGER`（`:38`） | 未使用 | 一致 |
| QA-04 | Chrome DevTools Protocol / Spector.js | `ADOPT`／`CANDIDATE_NEEDS_TRC`（`:39`） | 未使用；只有 `renderer.info.render` 計數 | ADOPT 但 **NOT_TRIGGERED**（F-A8-02） |
| QA-05 | FFmpeg | `ADOPT`／`CANDIDATE_NEEDS_TRC`（`:40`） | 未使用；無 video/audio 證據 | 同上 |
| QA-06 | OpenCV / Pillow / scikit-image | `CANDIDATE`／`DEFER_UNTIL_TRIGGER`（`:41`） | 未使用；視覺指標由 in-page canvas JS 計算（`e2e.mjs:48-110`） | 一致（未觸發） |
| QA-07 | NVlabs FLIP | `CANDIDATE`／`DEFER_UNTIL_TRIGGER`（`:42`） | 未使用 | 一致 |
| AI-01 | DeepSeek V4.1 Flash | `CANDIDATE`／`QUALIFICATION_NOT_RUN`（`:43`） | 未使用；無校準／API receipt | 一致（HOLD） |
| AI-02 | MiMo-Pro | `DEFER`／`NON_ESSENTIAL`（`:44`） | 未使用 | 一致 |
| STD-01 | glTF 2.0 / GLB + Metallic-Roughness PBR | `ADOPT`／`SPEC_AUTHORITATIVE`（`:45`） | 無 GLB；`MeshStandardMaterial`+CanvasTexture（無 PBR maps）；README 自稱「PBR-ish」 | 標準列被讀成已達；**實際未驗證**（F-A8-02） |
| STD-02 | sRGB / Linear + KTX2/Basis + Meshopt | `ADOPT`／`SPEC_AUTHORITATIVE`（`:46`） | `runtime.ts:34` `outputColorSpace = SRGBColorSpace`；無 KTX2/Basis/Meshopt | 部分（sRGB 有、壓縮無）；不得稱全標準已消費 |
| STD-06 | Audio formats WAV/Opus + Web Audio timing | `ADOPT`／`SPEC_AUTHORITATIVE`（`:50`） | 無 WAV/Opus 檔；音效即時合成；無 event/audio sync 量測 receipt | 部分／未證 |
| WORK-01 | AES 全棧 16 能力 | `ADOPT`／`REUSE_MANDATORY`（`:51`） | 見 §3.3 workflow 表 | 多數無 receipt |

### 3.3 工作流（`workflow-capabilities.tsv`，18 列）實際 receipt 狀態

| WF | 工作流 | repo 內可驗 receipt？ | 判定 |
|---|---|---|---|
| WF-01 | OIRP | `AMBP/acceptance/intents.tsv`、`sources.json`；無 OIRP tool receipt | PARTIAL（結構投影） |
| WF-02 | AIKD / knowledge reuse | `workstreams/A1–A5` 文字、`sources.json`；無 AIKD receipt | PARTIAL／NO_RECEIPT |
| WF-03 | AMBP Blueprint Compiler | `evidence/loop/compile-raw.txt`、`bundle-info.txt`、`AMBP/bundle/*` digest | **RECEIPT_PRESENT**（註：runtime 0.1.0 非 0.5.0，已披露） |
| WF-04 | SBB-LI | `AMBP/acceptance/contracts.tsv` `SBB_DECISION:DEF-001..006`；無 SBB-LI 驗證 receipt | PARTIAL |
| WF-05 | TRC | `toolchain-coverage.tsv` 表；無 ledger／rollback receipt | PARTIAL（見 F-A8-11） |
| WF-06 | JIT orchestration | `orchestration/jit-routing.json`、`orchestration/loop-r2/jit-routing.json` | PARTIAL（投影） |
| WF-07 | RCC closure | `verify_ambp.py` exact-set checks（`evidence/loop/verify-raw.json` 1,154/1,154） | **RECEIPT_PRESENT**（結構） |
| WF-08 | FSCL / FSOC | `verify_ambp.py` coverage checks；但 `aes-r12-loop-status.txt` FSOC FAIL_CLOSED | PARTIAL／HOLD（AES 端 FSOC 未過） |
| WF-09 | Oracle Lock | 無 oracle-lock 檔／digest | **NOT_RUN** |
| WF-10 | EDL / dual LOOP | `evidence/implementation/red/unit-before-implementation.txt`、`history/*`、`AMBP/r1/REGRESSION-REPORT.md`；無 LOOP B 能力演化 receipt | PARTIAL |
| WF-11 | FSAR | `evidence/implementation/review/reviewer-report.md` 自述「Main-compiled internal review…not an external independent reviewer」 | **NOT_RUN / 非獨立**（REQ-017 宣稱矛盾，F-A8-10） |
| WF-12 | LKG / rollback | 無 LKG artifact、無 restore 測試 receipt；只有 HANDOFF 文字 | **NOT_RUN** |
| WF-13 | Mission Gate | `aes-r12-loop-status.txt` FAIL_CLOSED；無 Mission receipt | **NOT_RUN / HOLD** |
| WF-14 | CEE | 無 comparison log | **NOT_RUN** |
| WF-15 | HARNESS | `orchestration/harness-contract.json`、`lane-matrix.json`、`orchestration/loop-r2/harness-contract.json`；無 immutable effect ledger | PARTIAL（投影） |
| WF-16 | Dynamic DAG | `DAG.tsv`、`AMBP/bundle/dag.tsv` 經 `verify_ambp.py` 驗證；r2 DAG 未驗 | PARTIAL |
| WF-17 | E0–E12 transaction | 無 E0–E12 transaction receipt | **NOT_RUN** |
| WF-18 | CI / protected check | `.github/workflows/validate.yml`；無 ruleset／required checks readback | PARTIAL／HOLD（H-09） |

---

## 4. 單一 Owner／Writer／runtime 審查結論；阻斷、衝突、殘留狀態與鏈路完整性

### 4.1 單一 Owner／Main canonical writer

- **結論：未見違反（結構性 PASS，範圍見下）**。
- Owner = `user`、canonical_writer = `Main`、authority = `AES_ONLY`：`orchestration/goal-card.json`、`orchestration/loop-r2/GOAL-CARD.json`、`orchestration/loop-r2/harness-contract.json`、`GOAL.md`、`PLAN.md`、`AGENTS.md` 一致。
- RACI 8 roles（Owner、Main、Worker/Maker、Researcher、Reviewer/FSAR、AES Control Plane、FDE Deliver、Publisher）分離 maker/reviewer/publisher/controller（`AMBP/acceptance/owners-raci.tsv`）；`verify_ambp.py:318-350` 檢查 owner/canonical_writer/authority/evidence_boundary/single_main/disjoint scopes/lane_count。
- r2 lane 寫域互斥：`orchestration/loop-r2/harness-contract.json` A6/A7/A8 只寫 `workstreams/loop-r2/A6-*`/`A7-*`/`A8-*`，`must_not_write` 列 `AMBP/ src/ tests/ scripts/ docs/ evidence/ .git/`；`orchestration/loop-r2/DAG.tsv` 9 tasks 依賴鏈 `R2-00 → R2-01/02/03 → R2-04 → R2-05 → R2-06 → R2-07 → R2-08`，無 cycle/dangling，owner 欄位齊全（Main/A6/A7/A8）。
- **限制**：`orchestration/loop-r2/*` 是 Main 手寫投影，不是 AES state DB／grant／lease／effect ledger receipt；r2 控制包未被 `verify_ambp.py` 驗證；`harness-contract.json` 未列 MAIN lane 條目；`task-list.tsv` 狀態在 snapshot 時仍 `R2-00 IN_PROGRESS`／其餘 `PENDING`（live 狀態）。FSAR 獨立性未成立（F-A8-10），不可把 r2 lane 的內部 review 當外部獨立 review。

### 4.2 是否引入第二 scheduler／daemon／task store／第四 runtime

- **結論：未發現引入**。
- 產品 `package.json`：dependencies 只有 `three@0.188.0`；devDependencies 只有 `@types/node`、`@types/three`、`playwright-core`、`typescript`、`vite`、`vitest`；無 server framework、無 DB、無 queue。
- `src/**`／`tests/**`／`scripts/*.py` grep：無 `WebSocket`、`XMLHttpRequest`、`fetch(`、`express`、`sqlite`、`scheduler`、`daemon`、`queue` 實作；`src/ui/hud.ts:78` 只有 `window.setTimeout` 做 toast 自動隱藏；`tests/qa/e2e.mjs` 啟動 Vite `preview` 僅為測試臨時 server，不是常駐 daemon。
- `orchestration/README.md` 明示 orchestration JSON 是「APGGE planning projections…not AES state-database receipts and do not claim AES grant/lease activation」；`GOAL.md`／`AGENTS.md` 明示 AES 為唯一控制面，不建立第二 scheduler/mission state machine。
- **限制**：r2 的 `harness-contract.json`／`DAG.tsv`／`task-list.tsv` 是新增的 planning projection；若未來把它們當作「AES effect ledger」使用即違反 WF-15/WF-13；本次無此證據。

### 4.3 阻斷／衝突／殘留狀態清單（canonical 與 r2 現況）

| 類別 | 項目 | 狀態 | 證據 locator／備註 |
|---|---|---|---|
| 版本漂移 | CKRS 0.6.0 vs 0.7.0（＋0.4.0/0.2.0 舊 plugin 同時在 cache/skill catalog） | **OPEN／HOLD** | H-01；`evidence/toolchain/aes-r12-doctor-ckrs.json`；F-A8-05 |
| 版本漂移 | Blueprint Compiler 0.5.0 executable 不存在（skill 契約 + pa-ases 0.1.0 runtime） | **OPEN／HOLD** | H-02；`evidence/toolchain/pa-ases-runtime-version.txt` |
| 控制面 | AES loop status FSOC anchor/raw-set/tree mismatch `FAIL_CLOSED`；無 Mission receipt | **OPEN／HOLD** | H-03；`evidence/toolchain/aes-r12-loop-status.txt`；F-A8-15 |
| 權利/供應鏈 | LICENSE 未決、無 SBOM/attribution/OSV/REUSE；STD-04 CANDIDATE_NEEDS_TRC | **OPEN／公開 release 已發生** | H-04；`LICENSE-PENDING.md`；F-A8-04 |
| 研究證據 | 外部技術主張 independence／direct challenge 未完成（CR13/16/18） | **OPEN／UNVERIFIED** | H-05；`AMBP/r1/SOURCE-REVERSE-AUDIT.md` §4 |
| 外部工具 | Greenware/ThreeNative/Blender/Material Maker/Playwright(Trace)/DeepSeek 等 TRC NOT_RUN | **OPEN／HOLD** | H-06；`AMBP/r1/CONFLICTS-AND-BLOCKERS.md` |
| 視覺 judge | 無 calibrated judge、無 negative tests、無獨立 review | **OPEN／HOLD** | H-07 |
| 硬體/GPU | 無實體 GPU 60FPS 量測；E2E SwiftShader 1.4–4.2 FPS | **OPEN／HOLD** | H-08；`e2e-final.txt` |
| CI 保護 | ruleset / reporter App / merge queue / required checks 未 readback；無 merge_group | **OPEN／HOLD** | H-09；CTL-11；F-A8-07 |
| 產品驗收 | AMBP cases 122/122、PG 60/60、T01–T24 全 NOT_RUN | **OPEN（canonical baseline）** | `cases.tsv`、`verify_ambp.py:228,278`；F-A8-01 |
| 工作流 | WF-09 Oracle Lock、WF-11 FSAR、WF-12 LKG、WF-13 Mission Gate、WF-14 CEE、WF-17 E0–E12 無 receipt | **OPEN／NOT_RUN** | F-A8-10；`workflow-capabilities.tsv:10-18` |
| 風險 | CR01–CR20（多數 P0）仍列於 risk-register；無 closure evidence | **OPEN** | `AMBP/acceptance/risk-register.tsv` |
| 遠端證據 | readback 只覆蓋 `8c139cf`／`be25a8a`；HEAD `c756473` 與 r2 無 readback；本輪 DNS 不可達 | **OPEN／UNVERIFIED_OFFLINE** | F-A8-09；`evidence/github/*` |
| Manifest | `build_manifest.py --verify` 目前 FAIL（UNLISTED r2 檔）；file_count 205 vs 文件 196 | **OPEN（流程中）** | F-A8-08 |
| 證據引用 | `evidence/environment.txt` 不存在（CTL-07..10）；r2 `source-hashes.json` 行數錯 | **OPEN** | F-A8-11／F-A8-08 |
| r2 控制包 | R2-00 `IN_PROGRESS`、R2-01..08 `PENDING`；r2 檔未 commit、未入 manifest、未驗證 | **OPEN（live）** | `orchestration/loop-r2/task-list.tsv`；git status |
| 殘留標記 | canonical `NOT_RUN`/`CANDIDATE_NEEDS_TRC`/`HOLD` 大量存在（真殘留，非 placeholder） | **真** | §1.3 |

### 4.4 鏈路完整性

- r1 bundle／acceptance／DAG：`verify_ambp.py` 1,154/1,154（結構），DAG acyclic、exact-set；`test_mutations.py` 42/42 rejected。此為本輪未重跑（避免改 repo），以 `evidence/loop/verify-raw.json` 與 `AMBP/r1/DESTRUCTIVE-GAP-TESTS.json` 為據。
- r2 DAG（`orchestration/loop-r2/DAG.tsv`）：9 節點、依賴皆存在、無 cycle、owner/write_scope/expected 非空（人工核對）；**未**被 verifier 驗證。
- 斷鏈：
  1. `toolchain-coverage.tsv` CTL-07..10 `source_refs → evidence/environment.txt` 不存在（F-A8-11）。
  2. `evidence/loop/r2/source-hashes.json` `lines` 與實際檔不符（F-A8-08）。
  3. `evidence/github/*`、`evidence/release/v0.1.0/*` 對應 commit 舊於 HEAD；HEAD 無 readback（F-A8-09）。
  4. `AMBP/r1/CONFLICTS-AND-BLOCKERS.md` H-01 vs r2 `aes-doctor-ckrs.json` ok 0.6.0 無 reconciling 文件（F-A8-05）。
  5. `docs/IMPLEMENTATION-REPORT.md` REQ-017「isolated reviewer independent」vs `reviewer-report.md` 自述 internal（F-A8-10）。
  6. `docs/releases/v0.1.0.md` 196-file vs manifest 205（F-A8-08/14）。
  7. `AMBP/acceptance/toolchain-coverage.tsv` 工具 state 與 `package.json`/logs 的 consumed 事實不一致（F-A8-01）。
- 無斷鏈（已核）：`historical-tool-index.tsv` 305 列 id 唯一；`toolchain-coverage.tsv` 50 列 id 唯一；`workflow-capabilities.tsv` 18 列；`owners-raci.tsv` 8 列；`risk-register.tsv` 20 列；`AMBP/r1` 8 檔存在；5 個 schema 檔存在且 `$schema` 2020-12；`evidence/loop/compile-raw.txt`、`bundle-info.txt`、`verify-raw.json` 存在；`AMBP/bundle/bundle.json` digest 與 `bundle-info.txt` 一致（`dbaaca94…`）；`evidence/release/v0.1.0/github-release.json` 4 個 assets digest 與 `SHA256SUMS.txt` 一致（2059d1…、12c236…、ed2dad…、a8e302…）。

---

## 5. 本地 vs 遠端證據可信度、是否有假 PASS 或過度宣稱

### 5.1 本地證據

| 證據 | 本地可驗證性 | 可信度判定 |
|---|---|---|
| `evidence/loop/verify-raw.json` 1,154/1,154 `STRUCTURAL_PASS_ONLY` | 本次只讀核對 `verify_ambp.py` 邏輯與既有 raw；未重跑（避免寫檔） | 可信為結構性 receipt；但只證明 AMBP 編譯期結構，不證明產品／TRC 消費（F-A8-01/12） |
| `AMBP/r1/DESTRUCTIVE-GAP-TESTS.json` 42/42 rejected | 本次未重跑；與 `evidence/loop/r2/before/mutations-before.json` 皆 42/42、0 unexpected pass（內容 hash 不同，屬 run 差異） | 可信為結構性 receipt；mutation 清單有盲點（F-A8-12） |
| `evidence/implementation/{build,unit,e2e}-final.txt`、`qa-report.json`、9 PNG | 本次核對存在、大小、counts（24/62/9、三遊戲 won、FPS 1.4–4.2）；未重跑 | 內部一致、可信為 local Chrome/SwiftShader 產品 smoke；**非** GPU/HG12/視覺驗收 |
| `evidence/secret-scan.json` CLEAN | 本次只讀重跑（無 `--out`）CLEAN、169 檔 | 掃描本身可重現；**覆蓋不完整**（跳過 31 個 `.ts/.html/.css`、未帶 deny-file）→ 不可當全覆蓋（F-A8-03） |
| `DELIVERY-MANIFEST.json` | 本次 `--verify` → **FAIL**（UNLISTED r2 檔） | 目前不可稱「manifest verified」；需 L4 重建（F-A8-08） |
| `evidence/loop/r2/*` mount 檔 | 本次核對存在與內容 | 0.6.0 doctor ok 與 0.7.0 mismatch 並存，未對齊（F-A8-05）；`source-hashes.json` 行數錯（F-A8-08） |
| `evidence/loop/r2/before/*` | 存在（build/e2e/unit/verify/mutations） | 可作 r2 baseline；但 `mutations-before.log` 先前讀取時為 0 bytes、後續 153 bytes（Main 並行寫入），屬 live 變動 |

### 5.2 遠端證據

- 本輪 `git ls-remote origin` DNS 失敗 → **無法獨立驗證 GitHub 遠端**（branch head、tag `v0.1.0`、release assets digest、CI run、ruleset）。
- `evidence/github/implementation-readback.json`（`8c139cf`）、`remote-readback.json`（`be25a8a`）、`implementation-ci.json`（run 51124806660 @ `8c139cf`）皆早於 HEAD `c756473`；`evidence/release/v0.1.0/readback.json` 的 CI run 51199463889／51199876597 與 release ID 493736568 只是本機 JSON 宣稱，無原始 GitHub API 回應、無時間戳、無 repo 內產生腳本。
- **判定**：遠端證據為 `UNVERIFIED_OFFLINE`；「remote readback verified」只可指舊 commit 的歷史 receipt，不可指 HEAD 或 r2。需 L4 重跑並保存 raw API 回應（F-A8-09）。

### 5.3 是否有假 PASS／過度宣稱

- **未發現「偽造 host/J5/formal Mission PASS」**：`verify-raw.json`、`AMBP/r1/ACCEPTANCE-REPORT.md`、`RELEASE-v0.1.0.md`、`CLOSEOUT.md`、`README.md` 都有免責（`can_accept_mission=false`、`host_authenticity_verified=false`、`not an external J5/host attestation`、`TEST_ENV_ONLY`）。
- **發現的過度／模糊宣稱（需修正措辭或補證據）**：
  1. `README.md`「secret scan clean」未附覆蓋限制（F-A8-03）。
  2. `docs/IMPLEMENTATION-REPORT.md` REQ-017「isolated reviewer … independent of author state」與 `reviewer-report.md` 自述「Main-compiled internal review…not an external independent reviewer」矛盾（F-A8-10）。
  3. `CLOSEOUT.md`「no pending product gate」與 AMBP acceptance 122/122 NOT_RUN、HG07 未關（LICENSE/SBOM）矛盾（F-A8-01/04）。
  4. `toolchain-coverage.tsv` 複合列名稱（`Web Audio API + ZzFX + Tone.js`、`Playwright + Trace Viewer`）與 `STD-01 SPEC_AUTHORITATIVE`、`STD-03 ACTIVE_FOR_APGGE` 被讀成已消費（F-A8-02/13）。
  5. `docs/releases/v0.1.0.md`「196-file manifest」與 205 不符（F-A8-08）。
  6. `evidence/loop/r2/aes-doctor-ckrs.json` `VERIFIED_READBACK` 未同時揭露 0.7.0 仍在 cache/skill catalog、canonical CTL-05 仍 mismatch（F-A8-05）。
  7. `orchestration/loop-r2/jit-routing.json` `ckrs-source-audit` 等標 `INVOKED`，但 repo 內無 CKRS query ledger／receipt（僅 workstreams 文字）；不可稱 CKRS 正式 qualification。
- **未發現數值 receipt 造假**：24 unit、62 assertions、9 screenshots、42 mutations、1,154 checks、50 tool rows、18 workflow rows、20 risk rows、8 RACI、305 historical rows、4 release assets digest 皆與檔案內容一致（本地可核部分）。

---

## 6. 本輪真正可修補的最小項目與需 HOLD 的外部項目

### 6.1 本輪可修補（Main 在 L3/L4 可做；無需網路／GPU／Owner 新授權）

| 優先 | 修補 | 對應 Finding | 預期驗收 |
|---|---|---|---|
| P0 | `scripts/secret_scan.py` 副檔名加 `.ts/.tsx/.html/.css/.svg`；重跑 `secret_scan.py --root . --out evidence/secret-scan.json`（本地另用 `--deny-file`，CI 不帶）；`HANDOFF.md`／`docs/reproduction.md` 補 `--deny-file` 用法說明 | F-A8-03 | 掃描檔數覆蓋 26 `.ts`＋4 `.html`＋1 `.css`；CI 有 secret scan step；新增 mutation 驗證 `.ts` 內 token 會被抓 |
| P0 | 建 `evidence/toolchain/environment.json`（python/git/node/npm/chrome 版本、OS、時間）並修 `toolchain-coverage.tsv` CTL-07..10 `source_refs` 指向它 | F-A8-11 | dangling ref 歸零；`verify_ambp.py` 加 evidence ref existence check |
| P0 | 在 `AMBP/r2/` 建 `trc-ledger.json`（consumed 工具 pin/probe/consume/rollback 證據）＋ `workflow-execution-status.tsv`（18 WF 的 RECEIPT_PRESENT/PARTIAL/NOT_RUN/HOLD）＋ `plugin-mount-manifest.json`（實測 6 plugin root/version/tree sha/啟用狀態） | F-A8-01/02/05/10 | 50 工具列有 r2 disposition；18 WF 有狀態；plugin 掛載清單完整；不宣稱 QUALIFIED/HOST_ATTESTED |
| P0 | 修正 `docs/IMPLEMENTATION-REPORT.md` REQ-017（改為 internal review、非 independent FSAR）；修正 `CLOSEOUT.md`／`README.md`／`RELEASE-v0.1.0.md` claim boundary（AMBP HG07/HG15/acceptance NOT_RUN；license/SBOM open gate） | F-A8-04/10 | 文件中不再有「no pending product gate」／「independent reviewer」式過度宣稱 |
| P1 | 修正 `evidence/loop/r2/source-hashes.json` 行數為 1849/7771/10433（或改欄位名並重算）；修正 `docs/releases/v0.1.0.md` 196→與 manifest 一致；`pa-compiler-plugin.json` displayName 0.4.0→0.5.0；r2 `harness-contract.json` 補 MAIN lane | F-A8-08/14 | 文件／證據計數一致 |
| P1 | `validate.yml`：`node-version` pin 24.24.0（或 Owner 批准值）、`runs-on: ubuntu-24.04`、加 secret scan／manifest verify（L4 後）、如啟用 merge queue 加 `merge_group`；`e2e.mjs` 記 `browser.version()`/Chrome 路徑/Node 版本入 `qa-report.json` | F-A8-06/07 | CI 可重現性提升；qa-report 有環境指紋 |
| P1 | `verify_ambp.py`／`test_mutations.py` 擴充：evidence ref 存在性、r2 DAG/task-list/harness-contract、consumed-but-candidate、secret token in `.ts`、missing LICENSE/SBOM、stale readback、r2 DAG cycle 等 M44+ mutations；`STD-03` 要麼做實例驗證要麼降為 `DECLARED_ONLY` | F-A8-12/13 | 新增 checks/mutations 全 fail-closed；正向仍 `STRUCTURAL_PASS_ONLY` |
| P1 | L4 重建 `DELIVERY-MANIFEST.json`（目前 `--verify` FAIL，UNLISTED r2 20+ 檔），納入 r2 產物；`build_manifest.py --verify` exit 0；commit/push 後重跑 readback 並保存 raw GitHub API 回應（可新增 `scripts/release_readback.py`） | F-A8-08/09 | manifest verify ok；readback 對最終 commit；remote 證據含 raw response/timestamp |
| P2 | 補 LKG 還原測試 receipt（例如 checkout tag v0.1.0 → `npm ci` → `npm run test:unit` exit 0）、Oracle Lock digest 檔、CEE 描述性比較 log（或明記 NOT_RUN） | F-A8-10 | WF-09/12/14 有 receipt 或明記 NOT_RUN；不假裝已做 |

### 6.2 需 HOLD 的外部／Owner／硬體項目（不可由本輪假裝完成）

| 項目 | 為何 HOLD | Owner／下一步 |
|---|---|---|
| LICENSE 選擇、SBOM/attribution/OSV/REUSE | 需 Owner 法務/授權決定；STD-04 CANDIDATE_NEEDS_TRC；公開 release 已發生但 gate 未關 | Owner 決定 license；Main 可先生成 SBOM 草案與 third-party 清單，不自簽授權（F-A8-04） |
| CKRS 0.6.0 vs 0.7.0 pin、停用 0.4.0/0.2.0 舊 plugin | 需 Owner/WP00 決定並在 host 實際停用/重讀；本輪只能記錄 | WP00 Owner 決策後，更新 `plugin-mount-manifest.json`、CTL-05、H-01、`docs/reproduction.md`（F-A8-05） |
| Blueprint Compiler 0.5.0 executable runtime | 本機只有 skill 契約＋pa-ases 0.1.0；無 0.5.0 executable | WP00 安裝/證明或維持 `SKILL_CONTRACT_WITH_RUNTIME_VERSION_DRIFT` HOLD（H-02） |
| AES integrated loop FSOC／authentic Mission Gate／independent FSAR | 需 AES trusted runner 與外部獨立 host authority；`aes loop status` FAIL_CLOSED | WP22／Owner；在此之前只能 `STRUCTURAL_PASS_ONLY`（H-03；F-A8-15） |
| 實體 GPU 60FPS／HG12、目標硬體 profile | 本機 Chrome E2E 用 SwiftShader 軟體渲染，FPS 1.4–4.2；無實體 GPU | WP00/WP13a/WP21 Owner 批准 target；不得把軟體 capture 當 GPU（H-08） |
| DeepSeek V4.1 Flash 視覺 judge 校準、Greenware/Blender/Material Maker/ThreeNative/Godot legacy 等外部 provider qualification | 本機未安裝/未執行；需外部授權、API、預算與 TRC | WP03–WP06/WP14/WP18；維持 CANDIDATE/DEFER/HOLD（H-06/H-07） |
| GitHub ruleset／branch protection／required checks／merge queue readback；最終 remote readback | 需網路＋Owner 憑證；本輪 DNS 不可達 | WP21/WP22；用 Owner 憑證取 raw API JSON 存 `evidence/github/`（H-09；F-A8-07/09） |
| 外部獨立 review／J5／host signature、SLSA/Scorecard/actionlint/zizmor | 需外部 authority／WP21 觸發 | WP21/WP22；不得以本地 receipt 冒充（H-05/H-03；STD-05） |

---

## 7. 本檔限制

- 本檔由 A8 reviewer lane 產出，寫入範圍僅 `workstreams/loop-r2/A8-toolchain-governance-audit.md`；未修改任何 canonical 檔、未執行 build/test/package/push。
- 未連網（`git ls-remote` DNS 失敗）；未使用憑證檔；未重跑 `npm ci`/build/unit/E2E/verify/mutations（避免改工作樹；Main 正在並行 L3 修補，工作樹於 snapshot 時有 `src/`、`tests/`、`dist/`、`evidence/implementation/` 未提交變更）。
- 本檔不是 formal acceptance、不是 AES Mission receipt；所有本地判定上限為 `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`。
