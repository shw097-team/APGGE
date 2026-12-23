# A2 — APGGE × AES 工具鏈／治理／權利／CI／控制面 RCA（LOOP R3）

> 範圍：單一工作區 `C:\Projects\Agent_Workspace\APGGE_Workspace`，唯讀調查；本檔為唯一寫入。
> 快照：追蹤基準 `HEAD=4256dabc2a58c6f54822b5685194576017d6b330`；調查時工作樹已有其他 lane 的未追蹤 `evidence/loop/r3/`、`source/AUDIO/` 與 modified screenshots，故下列檔況區分 HEAD 與目前工作樹。
> 證據等級：`FACT`＝可由本工作區檔案直接重算／定位；`HYPOTHESIS`＝有結構證據但未做破壞性實驗；`UNVERIFIED`＝本輪未取得可重放 raw readback。
> 邊界：不讀取或輸出任何憑證；不修改產品／治理檔；不 commit/push。所有本地收據仍僅 `TEST_ENV_ONLY / STRUCTURAL_PASS_ONLY`。

## 0. 收斂結論

- **未發現 APGGE 內有第二套可執行 scheduler、daemon、任務資料庫或第四 runtime**；現存 `orchestration/` 是可審查的靜態 Goal/Plan/DAG/JIT/HARNESS 投影。`AGENTS.md:27-38`、`orchestration/README.md:9-20`、`orchestration/loop-r2/harness-contract.json:4-32` 均宣示單一 Owner／Main。**但 canonical-source 與可重現性有實質風險**（A2-01、A2-08）。
- **最嚴重問題不是產品程式，而是工具鏈／治理真相分裂**：文件重建腳本仍會輸出舊的 CKRS 0.7.0 與舊的 50 列工具狀態，覆蓋目前 60 列 R2 真相（A2-01）；同時 AES profile 仍宣告 CKRS `0.7.0` 綁定，與「0.7.0 未綁定」文字直接矛盾（A2-02）。
- **Rights／OSV／REUSE、TRC、CI ruleset、release immutable 均未達正式治理門檻**；文件多處已正確承認 HOLD／STRUCTURAL，不能把 CI 綠燈、1,252 項結構檢查或 GitHub Release 解讀為 HG07／HG15 或 AES Mission Gate 通過。

## 1. 具名工具、版本、Consume 狀態與證據

| 工具／能力 | 版本或識別 | 實測狀態（本地） | 證據 locator |
|---|---|---|---|
| Native Codex Goal/Plan/subagent/worktree/resume | 無可用 version readback | `ACTIVE_MOUNTED`（主機能力；無 raw receipt） | `AMBP/acceptance/toolchain-coverage.tsv:2`（CTL-01）；`orchestration/harness-contract.json:4-12` |
| AES | `0.11.0`, AMBP `2026.12.22-r12`, profile `aes-joint` | 本地 CLI/profile/doctor 可讀回；AES 整合 loop FSOC audit `FAIL_CLOSED` | `evidence/toolchain/aes-r12-version.json:2-7`；`aes-r12-profile.json:4-12`；`aes-r12-doctor.json:2-29`；`aes-r12-loop-status.txt:2-17` |
| AES-CKRS（選定 pin） | `0.6.0`, tree `6ec12a4d…` | 以顯式 `--ckrs-root` 驗證通過；profile 預設仍綁 `0.7.0`（見 §2） | `evidence/loop/r2/ckrs-version.json:5-24`；`evidence/loop/r2/aes-doctor-ckrs.json:2-24` |
| AES-CKRS（另一版本） | `0.7.0`, tree `5419ce27…` | 存在、profile `plugin_bindings.ckrs=0.7.0`；預設 doctor `BINDING_MISMATCH` | `evidence/toolchain/ckrs-version.json:5-13`；`code` 見 `aes-r12-profile.json:16,215`；`aes-r12-doctor-ckrs.json:15-24` |
| PA-ASES Blueprint Compiler | `0.5.0` skill contract | 無 0.5.0 executable runtime 證據；plugin displayName 仍寫 0.4.0 | `evidence/toolchain/pa-compiler-plugin.json:3-5,12`；`plugin-mount-manifest.json:24-28`；`AMBP/r2/TOOLCHAIN-DELTA.md:10-12` |
| pa-ases compiler runtime | `0.1.0` | 用於編譯現有 bundle；版本證據僅一行文字，compile raw 無 compiler version | `evidence/toolchain/pa-ases-runtime-version.txt:1`；`evidence/loop/compile-raw.txt:1-86`；`AMBP/r2/TOOLCHAIN-DELTA.md:10-12` |
| PA-ASES FDE Stack | `0.4.0` | 宣告 mounted skill／execution deferred；無 FDE tree hash 或執行 receipt | `aes-r12-profile.json:14-16`；`plugin-mount-manifest.json:30-34`；`toolchain-coverage.tsv:5`；`plugin-file-hashes.json` 無 FDE 條目 |
| Three.js／TypeScript／Vite | `0.188.0`／`7.1.2`／`8.4.5` | 本地 build/runtime 實際消費（非正式 qualified） | `package.json` deps/devDeps；`package-lock.json`；`trc-ledger.json:21-35`；`evidence/loop/r2/build-after-code-fixes.txt` |
| Vitest／playwright-core | `5.1.2`／`1.66.1`（system Chrome `159.0.8154.113`） | 本地 unit/E2E 消費；A／B 定位仍用 QA teleport；Trace Viewer 未消費 | `package.json`；`evidence/toolchain/environment.json:6-9`；`trc-ledger.json:37-49`；`toolchain-coverage.tsv:36-37` |
| Web Audio API（native）／WebGL2 SwiftShader | API／software renderer | 局部消費；無實體 GPU／p50-p99／正式 trace | `src/engine/audio.ts`；`trc-ledger.json:47-54`；`docs/reproduction.md:19-23`；`AMBP/r2/hard-gates-status.tsv:13,15` |
| Python／Git／Node／npm／Chrome | `3.11.9`／`2.53.0`／`24.19.0`／`11.17.0`／`159.0.8154.113` | Python/Git ACTIVE_PROBED；Node 對 AES r12 pin `24.24.0` 被記錄為 drift；npm/Chrome 僅環境摘要 | `evidence/toolchain/environment.json:5-9`；`toolchain-coverage.tsv:8-10`；`TOOLCHAIN-DELTA.md:14-15`；`.github/workflows/validate.yml:25-28` |
| OpenSpec | `2.4.1` | `QUALIFIED_IN_AES_R12_NOT_REPROBED`；APGGE 無獨立版本 raw | `toolchain-coverage.tsv:7`；`AMBP/r2/TOOLCHAIN-DELTA.md` 未列其獨立消費；標 `UNVERIFIED`（APGGE 端） |
| GitHub Actions | workflow 有 SHA-pinned actions | workflow 存在且可重放；ruleset／required check／expected App 未證 | `.github/workflows/validate.yml:1-86`；`toolchain-coverage.tsv:12`；`workflow-execution-status.tsv:19` |
| External-First 主候選（Greenware/Blender/Material Maker/LYGIA/DeepSeek/Godot） | Greenware `0.1.5`、其餘候選 | 均未消費或未資格化；不能視為已完成 External-First | `toolchain-coverage.tsv:17-45`；`trc-ledger.json:56-60`；`requirements-status.tsv:7-12,24`；`RESIDUAL-HOLDS.md:11,16` |
| SPDX/CycloneDX/Syft/OSV/REUSE | 本地自製 SBOM 投影 | `PARTIAL_LOCAL_SBOM_GENERATED_NO_OSV`；無 OSV／REUSE／法律審查 | `toolchain-coverage.tsv:48`；`sbom.json:3,773-776`；`THIRD_PARTY_NOTICES.md:1-5` |

## 2. 指定工具鏈綁定真偽與落差

| 綁定主張 | 鑑定 | 證據與落差 |
|---|---|---|
| AES `0.11.0` / AMBP `2026.12.22-r12` | **真（本地識別）／非 formal accept** | `aes-r12-version.json:2-7`、`aes-r12-doctor.json:2-29` 顯示 product/profile/version 一致且 doctor `ok:true`；但 `aes-r12-loop-status.txt:2-17` 為 `ok:false / FAIL_CLOSED`，FSOC 有三項 anchor/raw-set/tree mismatch。`aes-r12-doctor.json:15-20` 亦明示未提供 CKRS binding。 |
| CKRS `0.6.0` pinned live binding | **條件為真（only with explicit `--ckrs-root`）** | `evidence/loop/r2/aes-doctor-ckrs.json:15-24` 及 `ckrs-version.json:5-24` 支持 0.6.0 readback；但同一 profile `plugin_bindings.ckrs=0.7.0`、`ckrs_mounted_plugin_tree_sha256=5419…`（0.7.0 tree），product pin 卻是 0.6.0/6ec…（`aes-r12-profile.json:16,211-215`）。`evidence/loop/r2/aes-profile.json` 與 `evidence/toolchain/aes-r12-profile.json` SHA-256 同為 `3f9f2ef8…`，不是已修正 profile。 |
| CKRS `0.7.0`「not selected / not bound」 | **假（FACT）** | `plugin-mount-manifest.json:17-21`、`TOOLCHAIN-DELTA.md:19-20`、`HANDOFF.md:88-89`、`AGENTS.md:33-34` 稱 0.7.0 未選未綁；但 profile 的 `/profile/plugin_bindings/ckrs` 即為 `0.7.0`，且 `aes-r12-doctor-ckrs.json:15-24` 的預設檢查回 `BINDING_MISMATCH`。`ckrs-plugin.json:3-12` 另有 version 0.7.0、displayName「CKRS-0.6.0」的中繼資料漂移。 |
| Blueprint Compiler `0.5.0` skill | **Skill contract 存在；executable 0.5.0 不存在證據** | `pa-compiler-plugin.json:3-5` 版本 0.5.0（displayName 仍 0.4.0，`:12`）；`plugin-mount-manifest.json:24-28` 自承 skill-only；`pa-ases-runtime-version.txt:1` 為 0.1.0。`AMBP/bundle/discovery.json:10-95` 內 `refs` 全空，與 `RESIDUAL-HOLDS.md:21` 的 compiler drift 一致。 |
| pa-ases `0.1.0` runtime | **有使用證據，但 provenance 薄弱** | 僅 15-byte 文字 `pa-ases 0.1.0`；`compile-raw.txt` 無 compiler version／argv／exit code，只有 bundle 輸出 digest `dbaaca…`（`:86`）。不能把此 runtime 寫成 0.5.0 compiler executable。 |
| FDE Stack `0.4.0` mounted | **UNVERIFIED（僅 profile/manifest 宣告）** | `aes-r12-profile.json:14-16` 與 `plugin-mount-manifest.json:30-34` 宣告 0.4.0；`plugin-file-hashes.json` 僅列 AES、CKRS 0.7.0、compiler，不含 FDE 0.4.0；workspace 無 FDE 0.4.0 的 plugin tree／manifest hash 或執行 receipt。`toolchain-coverage.tsv:5` 亦只寫 `MOUNTED_DEFERRED_EXECUTION`。 |

## 3. 治理面向缺漏

### 3.1 TRC／External-First

- `FACT`：`AMBP/r2/trc-ledger.json` 只有 11 個 tool object（`:5-61`），相對於 `AMBP/acceptance/toolchain-coverage.tsv` 的 60 列；FDE、Node、Python、Git、npm、Chrome、OpenSpec、GitHub Actions 等無獨立列，且 `:56-60` 把 ZzFX／Tone.js／Trace Viewer／Godot／Greenware／Blender／Material Maker／DeepSeek 合併成單一 `NOT_CONSUMED` 物件。
- `FACT`：每列只有 `name/state/evidence`，沒有 AES TRC 所需的 probe argv、exit、raw stdout/stderr、version/tree hash、consumption artifact、rollback receipt、qualification state；狀態字串（如 `ACTIVE_LOCAL_CONTROL_PLANE`）也不是 AES profile `tool_realization.states`（`aes-r12-profile.json:154-161`）的原生 enum。
- `FACT`：External-First 主候選（Greenware、Blender、Material Maker、LYGIA、DeepSeek、Godot）多為 `CANDIDATE_NEEDS_TRC`／`DEFER_UNTIL_TRIGGER`／未消費；`workflow-execution-status.tsv:4-6` 的 WF-03／04／05 均為 `PARTIAL_LOCAL`。這證明 APGGE 是本地 Three.js reference slice，不是完整 External-First 生產鏈。
- `HYPOTHESIS`：以彙總 JSON 取代 per-tool TRC，會讓後續 session 無法判斷「Not Named／Selected／Consumed／Rolled back」差異；需以 AES 原生 TRC schema／receipt 對帳。

### 3.2 Rights／OSV／REUSE

- `FACT`：`LICENSE-PENDING.md:3-15` 明示 Owner 尚未選 license、未假定 OSS license；`ASSET-MANIFEST.json:4,25-29` 亦為 `OWNER_LICENSE_PENDING`。Root 無正式 `LICENSE`。
- `FACT`：`sbom.json` 是自製格式 `APGGE-LOCAL-SBOM-NOT-CERTIFIED`（`:3`），目前 95 packages 與 `package-lock.json` package names 一致、均有 license metadata（MIT/Apache-2.0/BSD-3-Clause/ISC/MPL-2.0）；但 `:773-776` 自承「No OSV vulnerability scan or REUSE compliance run」「No external legal review」。`THIRD_PARTY_NOTICES.md:1-5` 僅 metadata 投影，非完整 license 全文／法律審查。
- `FACT`：`scripts/verify_rights.py:20-48` 僅檢查 SBOM 存在、direct deps 名出現在 SBOM、asset manifest 的 imported list 為空且 license_status 為 pending；不檢查 lock 的完整 exact-set／版本／integrity、不拒絕 `UNKNOWN` license、不核對 notices 同步、不檢查實際產品二進位媒體與 asset manifest exact-set。`ASSET-MANIFEST.json` 亦未列 shipped `public/favicon.svg`。
- `FACT`：在上述 license pending 與無 OSV/REUSE 狀態下，`verify_rights.py` 仍回 exit 0、`LOCAL_STRUCTURAL_PASS_WITH_LICENSE_HOLD`，CI 亦把它當通過 step（`.github/workflows/validate.yml:33-37`）。這可作本地結構 lint，但不可當 HG07／release rights gate。
- `UNVERIFIED`：任何正式 OSV 弱點結果、REUSE 合規、SPDX/CycloneDX 驗證與外部法律意見均不存在。

### 3.3 CI／ruleset／release 保護

- 正面 `FACT`：`.github/workflows/validate.yml:9-14` 使用 `permissions: contents: read`；actions 以完整 SHA pin（`:22,25,62`）；觸發含 `merge_group`（`:6`）；aggregate 以 `always()` 檢查 `verify.result == success`（`:75-86`）；CI 已加入 secret scan、manifest build/verify、packaging（`:29-59`）。
- 缺口 `FACT`：workflow 只是 repo 內 YAML；`evidence/github/*` 無任何 ruleset、branch protection、required check、expected source App 或 bypass actor 的 raw readback。`AMBP/r2/RESIDUAL-HOLDS.md:20`、`workflow-execution-status.tsv:19`、`toolchain-coverage.tsv:12` 均保留 ruleset／remote protection 未證；AUDIO 報告所述 `main protected=false`（`全量施工審查與正式驗收報告.md:156`、`全域工程落地鑑定報告.md:165`）是本工作區外的觀察，本地無 raw API JSON，故標 `UNVERIFIED (local receipt)`。
- 缺口 `FACT`：`evidence/release/v0.1.1/github-release.json:33` 明載 `"immutable": false`，與 `AMBP/r2/RELEASE-PROMOTION-0.1.1.md:14,36-38` 及 `evidence/release/v0.1.1/readback.json:40` 的「immutable」宣稱不一致。GitHub Release API 的 immutable 欄位為 false，且無 tag protection/ruleset readback；release 不可宣稱技術上不可變。
- 缺口 `FACT`：只有一個 validate workflow，沒有受保護 release workflow/environment；釋出流程未由 repository policy 自動 gate。`validate.yml:25-28` pin Node `24.19.0`，但 AES r12 pin 被記錄為 `24.24.0`（`TOOLCHAIN-DELTA.md:14-15`）；CI `runs-on: ubuntu-latest`（`:19`）與 system `python3` 未 pin；`npm ci --no-audit --no-fund`（`:45`）未做 audit、未限制 install scripts；無 zizmor/actionlint/Scorecard/SLSA/attestation。
- 缺口 `FACT`：目前 `evidence/github/r2-remote-readback.json:7` 只綁 `b033261…`，`evidence/github/implementation-readback.json` 綁 `8c139cf…`；沒有 `4256dab…`（current HEAD）或 release commit `a8e9d66…` 的 raw remote blob readback（release `readback.json` 只有摘要）。`51215958178`／`51215997687` CI success 也僅見摘要，無 raw Actions API payload，標 `UNVERIFIED`。

### 3.4 Secret scan

- 正面 `FACT`：`scripts/secret_scan.py:20-24` 已含 `.ts/.tsx/.html/.css/.mjs/.cjs/.json/.yml/.py` 等；CI step 存在（`.github/workflows/validate.yml:37`）；掃描結果 `evidence/loop/r2/secret-scan.json:2-6` 與目前 `evidence/loop/r3/secret-scan.json` 皆 `CLEAN`、0 findings。本輪未讀取任何憑證值。
- 缺口 `FACT`：僅 5 個 regex（`:13-19`：GitHub PAT、classic PAT、AWS access key、private key block、Slack-like），無 high-entropy、其他 API key/雲端 token/JWT 規則；`.env` 與無副檔名檔因 `is_text_candidate`（`:27-28`）不在 suffix/name 白名單而跳過；>5MB 檔跳過（`:49-50`）；讀取 OSError 也 `continue`（`:53-54`）；不掃 git history。
- 缺口 `FACT`：`--deny-file` 為 optional；若指定路徑不存在只會把 `deny` 保持空字串並繼續回報 `CLEAN`（`:35-40`），沒有 fail-closed。CI 不帶 deny-file，正確但本地 reproduction／HANDOFF 命令也未帶；輸出 JSON（`:61-66`）不記錄是否啟用 deny-file、suffix 清單或 skipped 數。`REGRESSION-REPORT.md:65` 寫有 `--deny-file` 但同日誌的 `secret-scan.json` 無可重放 command metadata，故實際是否使用為 `UNVERIFIED`。
- 缺口 `FACT`：`scripts/test_mutations.py` 未見 secret-scan mutation；`scripts/verify_ambp.py` 亦未驗證 `evidence/*/secret-scan.json` 的 verdict。

### 3.5 SBOM／manifest／控制面

- `FACT`：HEAD 的 `DELIVERY-MANIFEST.json` 與 HEAD tree 相符（file_count 289；HEAD 非 manifest 追蹤檔 289；path diff 0）。但目前工作樹 `python -B scripts/build_manifest.py --root . --out DELIVERY-MANIFEST.json --verify` 回 `ok:false`，前 20 筆為 `UNLISTED:evidence/loop/r3/...`、`UNLISTED:source/AUDIO/...`；`build_manifest.py:74` 只印前 20 筆。這是 r3 並行產物尚未重建 manifest 的當前狀態，不是 HEAD release 的已提交漂移。
- 缺口 `FACT`：`build_manifest.py:39-59` 只有本地 SHA-256 自哈希（`manifest_digest`），未绑定 commit SHA、簽章、SLSA provenance、excluded-path 政策或外部 trusted readback；任何改檔者重算 manifest 即可產生新 digest。`verify` 也不核對 manifest 的 `file_count`／`total_bytes` 欄位與實際列表是否一致。這是可用的本地一致性 manifest，但不能單獨支撐 immutable／formal delivery 宣稱。
- 缺口 `FACT`：`scripts/package_apgge.py:50-102` 的 v0.1.1 source/evidence zips 不含 `DELIVERY-MANIFEST.json`、`AMBP/MASTER-BLUEPRINT.md`、`AMBP/bundle/bundle.json`、`AMBP/acceptance/cases.tsv`；source zip 有 `sbom.json`/`ASSET-MANIFEST.json`，evidence zip 無。實測 zip listing 106/94/20 entries 確認上述缺項。交付封裝與 repo 治理快照不是 exact-set。
- 控制面 `FACT`：`orchestration/loop-r2/task-list.tsv:2-10` 9 項全部 `DONE`，root `task-list.tsv:2-20` 19 項全部 `DONE`；但 `workflow-execution-status.tsv` 仍為 9 `PARTIAL_LOCAL`、4 `INVOKED_LOCAL`、2 `HOLD`、2 `NOT_RUN`、1 `NOT_TRIGGERED`，且 `WF-12 LKG NOT_RUN`、`WF-13 Mission Gate HOLD`、`WF-17 NOT_RUN`。這些 `DONE` 只能解讀為本地工作完成，不代表 AES acceptance。
- 控制面風險 `FACT`：`docs/reproduction.md:59-67` 指示重跑 `build_ambp_artifacts.py` 與 `build_openspec_spec.py`，但前者仍產生 50 列 tool table、CTL-05 為 `AES-CKRS 0.7.0 / ACTIVE_MOUNTED_VERSION_DRIFT_RECORDED`（`:291`），與目前 canonical TSV 的 60 列及 14 個 shared-row 差異不一致；重建會把既有 truth overlay 倒退（詳 A2-01）。

## 4. Finding、RCA、最小修補與回歸 Oracle

### F-A2-01 — CRITICAL — FACT：文件化重建會覆蓋 R2 canonical truth
- **Observed**：`scripts/build_ambp_artifacts.py:285-337` 的 `TOOLS` 只有 50 列；`:500-502` 寫回 `AMBP/acceptance/toolchain-coverage.tsv`。現行 TSV 有 60 列（含 `EXTRA-01..10`），且 CTL-05、WEB-01、AUDIO-01、QA-01/02、STD-04、WORK-01 等 14 列與 generator 不同（例如 generator CTL-05 仍為 0.7.0）。`docs/reproduction.md:59-67` 仍要求執行該 generator；`scripts/verify_ambp.py:546-549` 要求 >=60 列與 EXTRA 全部存在。
- **Expected**：重建 AMBP acceptance projections 後，canonical TSV 仍保有 60 列、R2 狀態與 verify 綠燈。
- **RCA（FACT）**：R2 直接手動 overlay/修補 generated canonical TSV，沒有同步 generator 或抽出 overlay 來源；缺少 generator-vs-canonical parity gate。另有 `build_r2_status.py:42` 仍寫「merge_group/ruleset readback not configured」，但 workflow `:6` 已有 `merge_group`，顯示同一硬編碼狀態漂移。
- **最小修補**：把 R2 tool overlay 抽成單一來源（更新 `TOOLS` 為 60 列或由 `build_r2_status.py` 產生 overlay），更新 stale REQ-025 文案；在 temp sandbox 增加 `build_ambp_artifacts.py` 產物與 canonical TSV 的 parity check（不得直接寫 canonical）。
- **回歸 Oracle**：在無 `.git` 影響的 temp 複本重跑 generator → `verify_ambp.py` 仍 PASS、tool count=60、EXTRA 齊全、CTL-05 不回到 0.7.0；刪除 EXTRA row 或改回舊 CTL-05 的 mutation 必須 FAIL。

### F-A2-02 — CRITICAL — FACT：CKRS 0.7.0「未綁定」宣稱與 AES profile 相反
- **Observed**：`aes-r12-profile.json:16` `/profile/plugin_bindings/ckrs` = `0.7.0`；`:215` `/profile/ckrs_mounted_plugin_tree_sha256` = `5419…`（0.7.0 tree）；同一 profile `:211-214` 的 product pin 是 `0.6.0`/`6ec…`。預設 doctor `aes-r12-doctor-ckrs.json:15-24` 回 `BINDING_MISMATCH`；只有顯式指定 0.6.0 的 `evidence/loop/r2/aes-doctor-ckrs.json` 回 `VERIFIED_READBACK`。`plugin-mount-manifest.json:17-21`、`TOOLCHAIN-DELTA.md:19-20`、`HANDOFF.md:88-89`、`AGENTS.md:33-34` 卻寫 0.7.0 未選／未綁。
- **Expected**：mission selected pin、profile default binding、doctor default readback、doctor explicit pin、plugin-mount-manifest 與所有文件必須一致；任何 override 必須明示為 override，不得寫成未綁。
- **RCA（FACT）**：雙版本 cache（0.7.0 與 0.6.0）存在時，R2 以 `--ckrs-root` 驗證 0.6.0，但沒有修改／更換 AES profile 的 plugin_bindings；後續文字手動把「選定」寫成「未綁」。`verify_ambp.py:473-482` 只檢查 `plugin-mount-manifest.json` 存在，不解析其內容，故無法阻止此矛盾。
- **最小修補**：由 Owner/AES authority 選定其一並修正 profile／profile pin（或把 0.7.0 明確標為 default bound 而 0.6.0 為 explicit override），重跑 default doctor、重算 tree hash；同步更新 manifest、HANDOFF、AGENTS、TOOLCHAIN-DELTA 與 trc ledger；保留另一版本為 quarantine/not selected 且記錄原因。
- **回歸 Oracle**：解析 profile JSON 斷言 `plugin_bindings.ckrs == expected` 且 `ckrs_mounted_plugin_tree_sha256 == ckrs_product_pin.tree_sha256`；default doctor `ok:true`；故意把 pin 改成未掛載版本時 doctor 與 manifest parity test 必須 FAIL。

### F-A2-03 — MAJOR — FACT：TRC ledger 不是 per-tool TRC，External-First 尚未落地
- **Observed**：11 個 ledger entries vs 60 列 coverage；多個工具合併為一個 `NOT_CONSUMED`（`trc-ledger.json:56-60`）；缺 FDE/Node/Python/Git/npm/Chrome/OpenSpec/Actions；無 argv/exit/raw/rollback/qualification artifact；`trc-ledger.json:1-5` 只有 `schema_version:1` 與 claim ceiling。External providers 仍 CANDIDATE/DEFER／未消費（`toolchain-coverage.tsv:17-45`；`workflow-execution-status.tsv:4-6`）。
- **Expected**：Blueprint `§4.3` 與 `REQ-APGGE-007`：每個 used/candidate tool 具名、pin、probe、consume、evidence、rollback，Selected ≠ Qualified/Consumed；External-First 需真消費或正式 N/A。
- **RCA（FACT）**：以人類摘要 JSON 取代 AES TRC registry／schema，把「本地用了幾個 npm test 工具」當成完整工具鏈；驗證器只做存在性檢查（`verify_ambp.py:473-482`）。
- **最小修補**：把 ledger 擴成 per-tool 結構（至少 id、version、tree/sha、owner、trigger、state、command/exit/raw、consume artifact、rollback、anti-degrade），未消費 external provider 明確保留 `DEFER/NOT_RUN`；若無法產出 AES schema，則將檔名改稱 summary 並在 claim boundary 明示非 TRC，直到取得 AES TRC receipt。不要把摘要升格為 qualified。
- **回歸 Oracle**：coverage 每個 used id 必有唯一 ledger id；schema 驗證欄位非空；狀態只能取核准 enum；`CONSUMED/ACTIVE` 必須有 raw receipt 與 rollback；缺 receipt 或把 `DEFER` 改 `CONSUMED` 必須 FAIL。

### F-A2-04 — MAJOR — FACT：Compiler／pa-ases／FDE 的 provenance 與 AES loop FSOC 狀態未被如實納入
- **Observed**：Compiler 0.5.0 只有 skill/plugin metadata（displayName 還寫 0.4.0，`pa-compiler-plugin.json:12`）；bundle 由 pa-ases 0.1.0 產生（`pa-ases-runtime-version.txt:1`），但 `compile-raw.txt` 無 runtime version；`AMBP/bundle/discovery.json:10-95` 的 `refs` 空；FDE 0.4.0 無 tree hash／execution receipt（`plugin-file-hashes.json` 無 FDE）；AES loop audit `aes-r12-loop-status.txt:2-17` 為 `FAIL_CLOSED`（FSOC 三項 mismatch），但 `TOOLCHAIN-DELTA.md` 未提，`workflow-execution-status.tsv:9` 只寫 `PARTIAL_LOCAL` + oracle not frozen，`RESIDUAL-HOLDS.md` 無 FSOC row。
- **Expected**：每個被宣稱掛載的 skill/runtime 有 raw identity/tree digest；AES loop FAIL_CLOSED 必須在當前 status projection 與 residual holds 明示；Compiler runtime drift 不能略過。
- **RCA（HYPOTHESIS，有結構證據）**：以 R2 手寫 reconciliation 覆蓋原始 readback，未把所有負向 readback 匯入單一 status source；`verify_ambp` 只驗 `toolchain` 檔案存在與 doc tokens，不檢查 loop status。
- **最小修補**：保存 raw version/argv/tree hash 的 plugin readback；補 FDE 0.4.0 hash 或標 UNVERIFIED；把 `aes-r12-loop-status.txt` 的 FSOC mismatch 加入 `RESIDUAL-HOLDS` 與 `workflow-execution-status.tsv`（WF-08 改 `FAIL_CLOSED_LOCAL` 或等價 truthful state）；不要把 FSOC fail 當成 PASS。
- **回歸 Oracle**：provenance schema 要求 runtime version raw receipt 與 tree hash；對 `aes-r12-loop-status.txt` 做 `ok != true → status 不得為 PASS/ACTIVE_QUALIFIED` 的 assertion；negative fixture 把 FAIL_CLOSED 寫成 PASS 時 verifier FAIL。

### F-A2-05 — MAJOR — FACT：Rights/OSV/REUSE 與 SBOM/asset exact-set gate 過弱
- **Observed**：Owner license pending、無正式 LICENSE；SBOM 是自製格式且自承未跑 OSV/REUSE；`verify_rights.py:20-48` 只驗 direct deps 名存在、pending status 與空 imported list，對 pending license 回 exit 0；不驗 complete lock exact-set/integrity、UNKNOWN license、notices 同步、asset manifest 與 shipped files；`ASSET-MANIFEST.json` 未列 `public/favicon.svg`。CI 把這個 exit 0 step 視為成功（`validate.yml:33-37`）。
- **Expected**：HG07 要求 used dependency/asset 權利、attribution、distribution terms 與 SBOM/asset manifest exact-set；unknown rights quarantine；無正式權利不通過 HG07。
- **RCA（FACT）**：把 local metadata lint 當 rights gate，未把「pending/HOLD」與「release/formal PASS」分離；驗證器只檢查 happy-path 欄位存在。
- **最小修補**：保持 HG07 HOLD；在 CI/文件把 `verify_rights` 輸出明確標為 non-acceptance；補 lock↔SBOM exact-set/version/integrity 與 unknown-license reject；把 asset manifest 改成由源碼／shipped asset inventory 產生並收錄 favicon；把 OSV/REUSE/SPDX or CycloneDX 與法律審查列為外部 qualification（Owner）；release gate 不得以 exit 0 視為 rights pass。
- **回歸 Oracle**：lock 新增未列 package、license 改 `UNKNOWN`、asset manifest 漏列 shipped asset 或 notices 不同步時，rights check 必須 HOLD/FAIL；pending license 不得產生 HG07 PASS token；以本地 fixture 驗證 four-way exact-set。

### F-A2-06 — MAJOR — FACT：Secret scan 覆蓋與 fail-closed 邊界不足
- **Observed**：5 類 regex；略過 `.env`／無副檔名／>5MB／symlink；讀取例外 silent skip；`--deny-file` 路徑缺失時 silent skip；不掃 git history；report 無 deny-file/coverage metadata；無 secret-scan mutation；CI 有 scan 但無 deny-file；文件 reproduction 也無 deny-file。
- **Expected**：任何 credential 形態或精確本地 token 不得進入工作樹／history；掃描器對參數錯誤、不可讀檔、覆蓋缺口必須 fail-closed 或以可審計欄位揭露。
- **RCA（FACT）**：最小 regex scanner 的設計只覆蓋常見 GitHub/AWS 格式；optional deny-file 為便利性而未強制；輸出格式只記 verdict 與檔數，無 skipped/rule coverage。
- **最小修補**：`--deny-file` 指定但不存在／不可讀時回非零；錯誤 root 不得 CLEAN；加入 `.env`、extensionless、高熵／常見供應商 token pattern；掃描 git history（或另立 stage）；report 記錄 tool version/root/suffixes/scanned/skipped/deny-file-used（不得記錄秘密值）；新增 fake token mutation。
- **回歸 Oracle**：在 temp fixture 放偽造 token 到 `.ts`、`.env`、extensionless 與 >5MB 邊界檔，全部必須 HOLD；missing deny-file path 必須非零；乾淨 fixture 回 CLEAN 且 metadata 完整；若改回舊 suffix 清單 mutation 必須被測試抓到。

### F-A2-07 — MAJOR — FACT：CI/ruleset 與 release immutable 宣稱超過技術保障
- **Observed**：workflow YAML 具低權限、SHA pin、merge_group、no-skip aggregate；但無 ruleset/branch protection/required App/expected source 的 raw readback（`evidence/github/*` 只有 repo/commit/bundle/manifest 摘要）；`github-release.json:33` `immutable:false`；release 文件與 readback 文字稱 immutable（`RELEASE-PROMOTION-0.1.1.md:14,36-38`、`readback.json:40`）；無 release workflow/environment protection；Node 24.19 vs r12 recorded 24.24；CI ubuntu-latest/system python3 未 pin；`npm ci --no-audit` 無 install script allowlist／audit。
- **Expected**：Blueprint `§5.2/§7.4/§8.2`：required check 由實際 ruleset/expected App 綁 exact SHA，skipped/neutral 不可 pass；release 有 protected environment 與 immutable readback；工具鏈 pin 必須一致。
- **RCA（FACT）**：GitHub ruleset／release immutability 是 repository 設定，不在 repo 程式內；R2 完成 workflow 修補後，把「tag 未移動的慣例」寫成 immutable，並未取得 API/settings readback。
- **最小修補**：用獨立 readback script 抓 rules/tag protection/release immutable/required checks 並存 raw response；若無法設定 protection，修正文件為「by convention no move; not technically immutable」；補 release workflow protected environment；將 CI Python/OS/Node 與 install-script policy pin 到核准值（或明確記錄 drift）；加入 `actionlint`/`zizmor`/OSV 等 WP21 gate。
- **回歸 Oracle**：遠端 readback 必須顯示 expected required check、ruleset bypass none、tag/release immutable=true（或文件不得出現 immutable 宣稱）；模擬 skipped/neutral/stale SHA 的 workflow lint/readback negative case 必須 fail；CI shell 檢查 Node/Python 版本與 lock/install policy。

### F-A2-08 — MAJOR — FACT：Manifest 與 release package 的治理 exact-set 不完整
- **Observed**：HEAD manifest 與 HEAD tree 相符（289 檔）；目前 worktree verify `ok:false`（`UNLISTED` r3/source/AUDIO；前 20 筆由 `build_manifest.py:74` 截斷）。manifest 只是本地自哈希，無 commit/signature/attestation/exclusion metadata；`package_apgge.py:50-102` 的 release packages 不含 `DELIVERY-MANIFEST.json`、AMBP master/bundle/acceptance；source zip 有 SBOM/asset manifest，evidence zip 無。
- **Expected**：交付 manifest 應可審計地描述交付集合、來源 commit、tool version、排除規則與外部 digest/簽章；release package 應含或可追溯 complete AMBP governance artifacts。
- **RCA（FACT）**：`build_manifest.py` 是忘記 commit 的本地 file inventory；`package_apgge.py` 的 allowlist 未隨 R2 AMBP overlay 與 manifest 角色更新；目前 r3 工作樹仍在並行寫入，尚未重建 manifest。
- **最小修補**：在所有 r3 產物完成後重跑 package → build_manifest → verify；把 manifest 納入 release source/evidence package（至少 evidence zip）；package allowlist 加入 canonical AMBP master/bundle/acceptance（或明示 package 僅為 reference slice 並在 release notes 給 repo manifest locator）；加入 commit SHA、tool version、excluded patterns、package hashes；有條件時加簽章／外部 readback。
- **回歸 Oracle**：fresh temp workspace 解壓來源後重跑 build/verify，manifest path/hash exact-set PASS；刪除任一 canonical AMBP 或 manifest 時 package/manifest gate FAIL；目前 worktree 必須在 r3 收斂前再次 `--verify` PASS。

### F-A2-09 — MINOR — FACT：多份歷史控制投影與陳舊狀態文案並存
- **Observed**：root `task-list.tsv:2` 的 T00 仍寫 CKRS `0.7.0`；`orchestration/loop-r2/RESULTS.md:58-60` 與 `AMBP/r2/REGRESSION-REPORT.md:50-51,67` 仍寫 remote CI rerun pending，後續 release docs 才說已 success；`orchestration/loop-r2/task-list.tsv:2-10` 全 DONE 但 WF-12/13/17 仍是 NOT_RUN/HOLD；`workflow-execution-status.tsv` 的 `gap` 欄在 WF-15/16 竟填成就文字。這不是第二 scheduler，但會讓新 session 誤讀「哪一份是 current state」。
- **Expected**：歷史計畫可 append-only 保留，但需單一 current-state index、明確 `superseded_by` / `historical` 指標與一致 status 用語。
- **RCA（FACT）**：R2/R3 以新增檔保留歷史，沒有同步更新舊 summary，也無 control-plane consistency lint。
- **最小修補**：在 `orchestration/README.md` 加 current pointer；於 stale files 加 `HISTORICAL / superseded` 標頭或更新內容；將 `DONE` 與 acceptance 分離；修正 gap 欄語意；讓 `verify_ambp` 允許歷史但禁止 stale file 出現在 current pointer。
- **回歸 Oracle**：控制面 lint 檢查 current pack 的 owner/writer/claim boundary；若 task DONE 或 WF status 被改 PASS 但無 receipt，必 FAIL；檢查 stale token（如 CKRS 0.7.0、pending rerun）不出現在 current-state 清單。

## 5. UNVERIFIED 清單（不得升格為 PASS）

- AES 整合 loop 之外的正式 FSAR／Mission Gate／trusted runner registration：`UNVERIFIED`／未取得（`workflow-execution-status.tsv:13-15`；`AMBP/r2/RESIDUAL-HOLDS.md:15`）。
- FDE 0.4.0 實際掛載 tree hash、skills 清單與執行 receipts：`UNVERIFIED`（僅 profile 與 manifest 宣告）。
- `evidence/release/v0.1.1/readback.json:34-40` 所稱 `main run 51215958178`、`tag run 51215997687` 的 raw API 回應／logs：`UNVERIFIED`（本工作區僅摘要）。
- HEAD `4256dab…` 與 release commit `a8e9d66…` 的 final remote readback：`UNVERIFIED`（`evidence/github/*` 無對應 verified commit raw readback）。
- `main protected=false`、branch protection / ruleset / required status checks / expected App：AUDIO 報告有外部觀察，但本工作區無 raw API receipt，標 `UNVERIFIED`。
- Node 24.24.0 是 AES r12 pin、OpenSpec 2.4.1／mise／REA／zizmor 版本：僅見 `TOOLCHAIN-DELTA.md:14-15` 與 acceptance 文字；AES core `r12-toolchain.json` 未在 APGGE workspace，APGGE 端不重算，標 `UNVERIFIED`。
- OSV、REUSE、SPDX/CycloneDX 正式工具輸出、第三方法律意見：`UNVERIFIED`（SBOM 自承未執行）。
- 本地 secret scan 是否曾以 `--deny-file` 執行：`UNVERIFIED`（`REGRESSION-REPORT.md:65` 有文字，無 receipt metadata）。
- 任何 live GitHub ruleset／release asset 現況：本輪離線唯讀，`UNVERIFIED`；不得把 `CLEAN`／CI 摘要當即時平台證明。

## 6. 最小修補順序（僅 A2 治理面）

1. **先鎖 0.7.0/0.6.0 真相**（A2-02）：修 profile 或如實改寫「default bound vs explicit override」；重跑 default doctor、重算 hashes、更新所有宣稱。
2. **修重建源**（A2-01）：同步 `build_ambp_artifacts.py` 與 60 列 canonical TSV／R2 overlay，加入 temp parity oracle，避免重跑覆蓋 truth。
3. **把未證與 FAIL_CLOSED 納入 current status**（A2-04、A2-09）：補 AES FSOC、FDE、Compiler、pa-ases raw receipts；分開 local done 與 AES accepted。
4. **補 rights／TRC／CI／secret 的 fail-closed gates**（A2-03、A2-05、A2-06、A2-07）：先以文件與 verifier 防 overclaim，再補 OSV/REUSE/ruleset/release protection 外部 receipts。
5. **最後重建 manifest/package 並重驗**（A2-08）：在所有 r3 產物落盤後執行 package→manifest→verify；在此之前不得宣稱目前 worktree manifest verified。

**最終裁決（本 lane）**：APGGE v0.1.1 的本地參考實作與 structural CI 有真實成果，但 A2 管轄的綁定、TRC、權利、CI 保護、秘密掃描、SBOM/manifest 與控制面 receipt ceiling **尚未形成可正式接受的治理閉環**；維持 `FAIL-CLOSED / HOLD`，不得以 `STRUCTURAL_PASS_ONLY`、CI 綠燈或 release 存在替代正式 AES Mission／HG07／HG15 證據。
