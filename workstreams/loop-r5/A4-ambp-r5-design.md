# APGGE AMBP R4 -> R5 Upgrade Design (Lane R5A4)

> Status: read-only audit and implementation design. No code, table, script, bundle or historical artifact was modified by this lane.
>
> Target revision: `2026.12.23-r5-apgge-ambp`  
> R4 base revision: `2026.12.23-r4-apgge-ambp`  
> R4 compiled bundle digest/base for R5: `21b88a52bdb0e6b6fa5217da630849f2c36403fbeaf70045f7e34a55bb49d882`  
> Claim boundary: all R5 receipts remain `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`; `can_accept_mission=false`, `host_authenticity_verified=false`; J5/host signature/external evaluation are `OPTIONAL_NONBLOCKING`.

## 1. Audit Baseline and Immediate Compatibility Break

Repository baseline observed: `HEAD=772c77b1c795b6299f9ed70d11ae56d06f7e5565`, dirty working tree with R5 baseline/orchestration/evidence work already in progress. The R4 canonical self-check baseline is `1,687/1,687` checks, 70 structural mutations, 5 product mutations and 165 cases all `NOT_RUN`.

Two working-tree states already invalidate old R4 assumptions before R5 implementation begins:

1. Root `evidence/oracle-freeze.json` is now an R5 freeze (`kind=APGGE_R5_ORACLE_FREEZE`, `status=FROZEN_LOCAL_PRE_IMPLEMENTATION`), while `scripts/verify_ambp.py:548-554` still asserts `loopr2.oracle_freeze.truthful` expects `status == "NOT_FROZEN"`. Recover the R2 record from Git into a historical R2 archive file and move the R5 assertion to the R5 freeze record.
2. `scripts/build_r2_status.py`, `scripts/verify_claims.py`, `scripts/verify_rights.py` and `scripts/generate_sbom.py` still hard-code R2/product-release truth (`NOT_CONSUMED`, `LICENSE-PENDING`, no OSV/REUSE). They must be converted to historical/check-only or R5 truth before CI can pass.

## 2. Inventory: R4 Constants, Checks, Tables and Scripts to Change

### 2.1 Revision and identity constants

| Location | R4 value / behavior | Required R5 change |
|---|---|---|
| `scripts/build_ambp_artifacts.py:65-70` | `req()` sets every requirement state to `NOT_RUN` | Default current R5 requirement state `PASS_LOCAL`; keep `NOT_RUN` only in R4 archive |
| `scripts/build_ambp_artifacts.py:73-117` | `REQ-APGGE-001..043` | Keep 001..043 byte-for-byte; append 044..057 |
| `scripts/build_ambp_artifacts.py:153-182` | `R4_OBLIGATIONS` 28 rows | Rename to `R5_OBLIGATIONS`/closure source; generate `r5-obligations.tsv`, not current `r4-obligations.tsv` |
| `scripts/build_ambp_artifacts.py:184-192` | 7 stage rows, state `NOT_RUN`, M0 entry says “Owner AMBP R4 promotion” | 7 rows preserved, state `PASS_LOCAL`, M0 entry R5 promotion |
| `scripts/build_ambp_artifacts.py:194-210` | `GATE_REINFORCEMENT` 15 rows | Generate `r5-gate-reinforcement.tsv`; include R4 mandatory cases plus R5 requirement/closure cases |
| `scripts/build_ambp_artifacts.py:212-219` | 6 receipt contracts incl. `R4_PROMOTION` | 7 R5 contracts: replace with `R5_PROMOTION`, add `R5_EVIDENCE` |
| `scripts/build_ambp_artifacts.py:221-234` | 12-row `TRC_LEDGER` pointing at `evidence/loop/r4/*`, values such as `CONSUMED_LOCAL_SWIFTSHADER_ONLY` / `PARTIAL_CONSUMED_LOCAL` | 18-row R5 ledger: 12 retained + `ASSET-02`, `GAME-01`, `QA-05`, `ASSET-11`, `GAME-05`, `QA-08`; all evidence under `evidence/loop/r5/`; add `consume_mode` and `adapter_evidence` |
| `scripts/build_ambp_artifacts.py:236-355` | Cases: 43 `AC-REQ-*`, 15 HG, 26 WP, 6 PG groups, 3 benchmarks, 24 T, 5 TOOL, 4 GOV, 4 EDL, 28 `AC-R3-F*`, 7 stages = 165, all `NOT_RUN` | Preserve all 165 IDs; set `PASS_LOCAL`; append 14 `AC-REQ-044..057` and 28 `AC-R5-F01..F28` = 207 |
| `scripts/build_ambp_artifacts.py:401-462` | 60 curated tools with states such as `TRC_SMOKE_NOT_RUN`, `DEFER_UNTIL_TRIGGER`, `CANDIDATE_NOT_TRIGGERED`, `PARTIAL_LOCAL_SBOM_GENERATED_NO_OSV_REUSE` | Preserve all 60 IDs/names; change states to current local enums, append `ASSET-11`, `GAME-05`, `QA-08` adapters = 63 rows; no `NOT_RUN`/`HOLD`/`FAIL`/`PLANNED` state in current table |
| `scripts/build_ambp_artifacts.py:465-485` | `WF-19` evidence points to `AMBP/r4/SELF-CHECK-REPORT.md`; `WF-18` says ruleset unset = HOLD | Point WF-19 at `AMBP/r5/SELF-CHECK-REPORT.md`; make remote ruleset readback `OPTIONAL_NONBLOCKING`, keep local CI fail-closed |
| `scripts/build_ambp_artifacts.py:524-532` | `HOSTS` has `Target GPU/browser = NOT_RUN`, DeepSeek `NOT_RUN` | Target GPU = local GTX 1080 / ANGLE D3D11 verified; DeepSeek = `OPTIONAL_NONBLOCKING_NOT_REQUIRED` |
| `scripts/build_ambp_artifacts.py:561-574` | `TURNS` has U-01..U-06, R-01..R-03, C-01, J-01, D-01; R4 refs | Keep all history turns; append `U-07` referencing `orchestration/loop-r5/GOAL-CARD.json` (and optionally `D-02`) so `discovery.json` source refs bind R5 |
| `scripts/build_ambp_artifacts.py:645-676` | Writes `r4-obligations.tsv` and `r4-gate-reinforcement.tsv` in `AMBP/acceptance` | Write `r5-obligations.tsv` and `r5-gate-reinforcement.tsv`; never write historical R4 files |
| `scripts/build_ambp_artifacts.py:679-716` | `sources.json`: revision `2026.12.23-r4-apgge-ambp`, base `dbaaca94...`, scope `scope:apgge-full-ambp-r4` | Revision `2026.12.23-r5-apgge-ambp`; `base_ref = 21b88a52...d882` (R4 bundle digest); `scope_ref = scope:apgge-full-ambp-r5`; `target_ref=refs/heads/main`; `acceptance_ref=AMBP/acceptance/cases.tsv` |
| `scripts/build_ambp_artifacts.py:718-729` | Summary R4 counts: 43/165/28/7/60 tools/6 receipts/12 TRC | R5 counts: 57 requirements, 207 cases, 28 R5 obligations, 7 stages, 15 gate reinforcements, 7 receipt contracts, 63 tools, 18 TRC rows; `r5_obligations` key |
| `scripts/extract_source_tables.py:48-61` | PG rows state `NOT_RUN`, triage `REQUIRED_TRIAGE_REQUIRED` | State `CONSUMED`, triage `REQUIRED_CONSUMED`, add `runtime_evidence=evidence/loop/r5/pg-consumption.json#PGxx` |
| `scripts/extract_source_tables.py:97-115` | HG/WP tables have no state | Append `state=PASS_LOCAL` column to `hard-gates.tsv` and `work-packages.tsv` |
| `scripts/build_openspec_spec.py:32-38,67-83,95-120` | R4 revision, `NOT_RUN` statements, reads `r4-obligations.tsv` / `r4-gate-reinforcement.tsv` | R5 revision/status text, read `r5-*` files, update receipt table |
| `AMBP/bundle/bundle.json:4-8` | R4 revision/base/scope | Recompiled only; revision `...r5...`, base_ref `21b88a52...d882`, scope_ref `scope:apgge-full-ambp-r5`; do not hand-edit digests |
| `AMBP/sources.json:4-8`; `AMBP/acceptance/build-summary.json:2` | R4 revision/base/scope/counts | Regenerate via `build_ambp_artifacts.py` + real `pa_ases compile` |

### 2.2 Verifier constants and R4-only assertions

`scripts/verify_ambp.py`:

- `25-36`: `REQ_IDS` is only 001..043; `OBLIGATION_IDS` R3-F01..F28; `R4_TRC_IDS` has 12 rows; `R4_RECEIPT_IDS` has 6 including `R4_PROMOTION`. Add `R5_REQ_IDS=044..057`, `EXPECTED_CASE_IDS` (207), `R5_TRC_IDS` (18), `R5_RECEIPT_IDS` (7), adapter IDs and optional IDs.
- `146-156`: bundle required strings and `r4.bundle.revision/base_ref/scope_ref`; update to `r5.bundle.*` and R4-digest base.
- `207-220`: fixed counts 16 intents/43 requirements; change requirements to 57, state `PASS_LOCAL`, and retain exact ref checks.
- `222-239`: `acceptance.cases.unique` only enforces `>=165`; change to exact 207 ID set. `acceptance.cases.not_run_baseline` at `239` must be deleted/replaced by `acceptance.cases.state` all `PASS_LOCAL`; `required_markers` at `225-236` needs new `AC-REQ-044..057` and `AC-R5-F01..F28`.
- `289-300`: `acceptance.pg.fields` requires `state == NOT_RUN` and `triage_status == REQUIRED_TRIAGE_REQUIRED`; replace with `state == CONSUMED`, `triage_status == REQUIRED_CONSUMED`, nonempty `runtime_evidence`.
- `314-322`: tool count `>=45` and selected/qualified check; update to exact 63, current state enum/no incomplete states, preserve `EXTRA-*` checks at `565-571`.
- `506-534`: historical R2 status checks; keep as historical only, but `loopr2.oracle_freeze.truthful` at `548-554` must read archived `AMBP/r2/oracle-freeze-r2.json` (R2 `NOT_FROZEN`) instead of root R5 freeze.
- `589-779` (`validate_r4`): every `r4.*` check and path must become an explicit R5 current check or a historical archive check. In particular:
  - `600-624`: R4 obligations exact 28/`NOT_RUN`; change file to `r5-obligations.tsv`, closure case `AC-R5-Fxx`, status `CLOSED_LOCAL`, per-row closure evidence JSON.
  - `628-664`: stage exact/fields/`NOT_RUN`; status `PASS_LOCAL`, retain `full_scope_required=true`, `allowed_partial_scope_claim=false`, final union.
  - `667-679`: `r4-gate-reinforcement.tsv` only subset checks on mandatory cases; change file to `r5-gate-reinforcement.tsv` and require exact computed union.
  - `682-697`: `R4_RECEIPT_IDS`; change exact set to `R5_RECEIPT_IDS`.
  - `700-724`: 12-row `R4_TRC_IDS`; change exact 18-row R5 set, current claim-state enum, per-capability external-or-adapter consumption.
  - `726-733`: compiler/CKRS/FDE truth check names `r4.toolchain.*`; update names/states to `r5.toolchain.*` and retain drift disclosure.
  - `737-745`: discovery refs check; keep under `r5.discovery.*`.
  - `748-760`: R4 promotion path and revision; retarget `AMBP/r5/OWNER-AUTHORITY-PROMOTION.json` and R5 revision/digests.
  - `763-771`: parity path `evidence/loop/r4/generator-parity.json`; retarget `evidence/loop/r5/generator-parity.json`.
  - `772-779`: summary counts 43/165/28/7; change 57/207/28/7/7/18/63.
- Add `validate_r5_current()` and `validate_r5_evidence()` calls from `verify()` (`782-802`). Do not remove old semantic coverage; rename/retarget it.

### 2.3 Tables and row formats

| Current table | Current rows/header/state issue | R5 target |
|---|---|---|
| `AMBP/acceptance/requirements.tsv:1-44` | 43 rows, state `NOT_RUN` | 57 rows `REQ-APGGE-001..057`, all `PASS_LOCAL`; text 001..043 unchanged |
| `AMBP/acceptance/cases.tsv:1-166` | 165 rows, all `NOT_RUN` | 207 rows, all `PASS_LOCAL`; old 165 retained verbatim IDs plus 14+28 new |
| `AMBP/acceptance/pg-capabilities.tsv:1-61` | 60 rows, `NOT_RUN`, `REQUIRED_TRIAGE_REQUIRED` | same 60 IDs, `CONSUMED`, `REQUIRED_CONSUMED`, runtime evidence pointer |
| `AMBP/acceptance/hard-gates.tsv:1-16` | 15 rows, no state | 15 rows, add `state=PASS_LOCAL` |
| `AMBP/acceptance/work-packages.tsv:1-27` | 26 rows, no state | 26 rows, add `state=PASS_LOCAL` |
| `AMBP/acceptance/r4-obligations.tsv:1-29` | 28 `R3-Fxx`, `NOT_RUN` | Archive under `AMBP/r4/acceptance-r4/`; current replacement `r5-obligations.tsv` 28 rows `CLOSED_LOCAL` |
| `AMBP/acceptance/stage-convergence.tsv:1-8` | 7 `NOT_RUN` | 7 `PASS_LOCAL`, same non-shrinking flags |
| `AMBP/acceptance/r4-gate-reinforcement.tsv:1-16` | 15 R4 rows | Archive; current `r5-gate-reinforcement.tsv` 15 exact rows |
| `AMBP/acceptance/receipt-contract.tsv:1-7` | 6 rows incl. `R4_PROMOTION` | 7 rows: 5 retained + `R5_PROMOTION` + `R5_EVIDENCE` |
| `AMBP/acceptance/trc-ledger.tsv:1-13` | 12 rows with partial/HOLD wording | 18 rows, all `evidence` under `evidence/loop/r5/`, current claim state, adapter columns |
| `AMBP/acceptance/toolchain-coverage.tsv:1-61` | 60 rows with candidate/defer/NOT_RUN states | 63 rows (3 adapters), all current states from allowed enum; optional/non-triggered rows use `REFERENCE_ONLY_NOT_TRIGGERED`, never `NOT_RUN`/`HOLD`/`FAIL` |
| `AMBP/acceptance/build-summary.json:1-17` | R4 counts | R5 revision and 57/207/28/7/15/7/63/18 counts |
| `AMBP/acceptance/extraction-summary.json:1-9` | unchanged 60/60/305/15/26/25 | unchanged |

**Current-state prohibition.** Only designated state/status columns are scanned; legacy expected text that quotes `NOT_RUN` remains allowed. Exact forbidden values are:

`NOT_RUN`, `PLANNED`, `HOLD`, `FAIL`, `FAIL_CLOSED`, `NOT_VERIFIED`, `PARTIAL`, `BLOCKED`, `PENDING`, `DEFERRED`, `CANDIDATE`.

### 2.4 Mutation, parity, CI and status-script conflicts

- `scripts/test_mutations.py:448-475`: M44-M50 validate historical R2 behavior and can remain as history checks; M51-M71 target R4 paths/statuses and must be retargeted/renamed. `copy_repo` ignores `.git`, `dist`, `screenshots`, etc. at `479-484`; large R5 evidence must not make 100 temp copies prohibitive.
- `scripts/test_product_mutations.py:46-87`: P01-P05 anchors are tied to current game/recipes; revalidate after R5 runtime changes. Lines `97` and `105` still create temp directories inside `ROOT` (`dir=str(ROOT)`), a residual R3-F26 race; move to system temp or a guaranteed-ignored external root.
- `scripts/check_ambp_parity.py:15,16-20,57,64-69,97`: output path and temp prefix are R4; generated directory list assumes only `AMBP/acceptance` generated tables; claim boundary says local deterministic only. Change output to `evidence/loop/r5/generator-parity.json`, prefix `apgge-r5-parity-`, and add `--out` so CI can write to `/tmp`.
- `scripts/build_r2_status.py:15,18-70,88-91,117-121`: writes R2 overlays directly into `AMBP/r2`; `pg-status.tsv` is hard-coded `NOT_CONSUMED_NUMERIC_CALCULATOR_ONLY`. Keep R2 immutable and expose `--check`/`--out` only; do not run as current truth in CI.
- `scripts/verify_claims.py:12-23,33-59,88-90`: forbidden-claim list includes `60 executable PG recipes`/`62...`; it requires `AMBP/r2/pg-status.tsv` unconsumed and `NOT_CONSUMED` in `src/main-menu.ts`. R5 must scan current R5 tables/evidence and update the HUD/menu disclosure; R2 checks stay historical.
- `scripts/verify_rights.py:27-45`: requires `license_status == OWNER_LICENSE_PENDING`, `LICENSE-PENDING.md` and verdict `LOCAL_STRUCTURAL_PASS_WITH_LICENSE_HOLD`; incompatible with R5 rights closure. Replace with R5 rights-evidence/current license checks while retaining non-legal-certification boundary.
- `scripts/generate_sbom.py:20-31,42-64`: emits `OWNER_LICENSE_PENDING`, local-only format and “No OSV/REUSE” limitations; update for R5 evidence-linked SBOM/notices or make it verify-only.
- `.github/workflows/validate.yml:27-28` says R4 parity; `33-36` regenerates R2 statuses and SBOM in tree; `45-47` writes mutation output over historical `AMBP/r1/DESTRUCTIVE-GAP-TESTS.json`; `64-76` uploads that historical path. Replace with R5 parity/R5 temp outputs, preserve R1/R2/R3/R4 immutable.

## 3. Proposed R5 Requirements REQ-APGGE-044..057

Append these 14 requirements after `REQ-APGGE-043`; do not change 001..043.

| ID | Requirement text (normative, append verbatim to generator/master) | Gates | WPs | PG mapping |
|---|---|---|---|---|
| REQ-APGGE-044 | All 60 PG capability IDs SHALL be required and consumed at runtime: every PG01..PG60 SHALL have a deterministic recipe implementation, an actual game geometry/material/lighting/animation/audio/UX consumer call and per-ID trace evidence; catalog-only, test-only, preview-only or vacuous collection SHALL fail. | HG05,HG06,HG08 | WP05,WP06,WP07,WP19,WP21 | PG01..PG60 |
| REQ-APGGE-045 | The procedural asset pipeline SHALL deterministically rebuild valid glTF 2.0 GLB assets from checked-in recipes, seeds and tool locks, validate GLB magic/version/hash plus UV/PBR/LOD/rig/animation/collision provenance, and import those GLBs into the playable runtime; asset existence or screenshots SHALL not substitute for runtime import and consumption. | HG05,HG06,HG08 | WP05,WP07,WP10,WP19 | PG01-PG10,PG23,PG24,PG30,PG41-PG56 |
| REQ-APGGE-046 | External-First toolchain qualification SHALL probe, pin, consume and roll back locally available Blender, Godot and FFmpeg, and SHALL record a same-oracle code-native adapter when a local executable is absent; named, installed or selected-only tools SHALL never be reported as consumed, and adapter fallback SHALL preserve equivalent output/oracle evidence. | HG06,HG07,HG14 | WP03,WP05,WP10,WP18,WP21 | none |
| REQ-APGGE-047 | Benchmark A SHALL be the complete original Breakwater Protocol industrial exploration game with frozen 10-20 minute full journey, progression, win/lose/retry/replay, documented controls, HUD/audio/motion feedback and visual gates, exercised through real input without teleport or direct-state shortcuts; a partial prototype SHALL not substitute. | HG02,HG03,HG04,HG05,HG10,HG11 | WP09,WP10,WP11,WP12,WP17,WP21 | none |
| REQ-APGGE-048 | Benchmark B SHALL be the authorized Godot 4.8 legacy Windforge art remake that preserves the legacy gameplay/save baseline, passes a real headless project test and old/new paired art review, and satisfies all shared gates; the Three.js Windforge extra prototype or any non-Godot substitute SHALL fail. | HG01,HG03,HG05,HG08,HG10,HG13 | WP05,WP18,WP19,WP21 | PG41,PG44 |
| REQ-APGGE-049 | Benchmark C SHALL be a sealed unseen original game package committed before reveal and evaluated unmodified against the frozen six-oracle harness with zero repository leakage or tuning; local sealed custody with external evaluation OPTIONAL_NONBLOCKING is permitted, but an in-repo pre-known prototype SHALL not substitute. | HG01,HG03,HG05,HG08,HG13,HG14 | WP19,WP20,WP21 | none |
| REQ-APGGE-050 | Reference Art, Target Art, Golden Art, visual/temporal calibration fixtures, six-Oracle calibration and performance budgets SHALL be frozen digest-bound before candidate implementation; the candidate SHALL not create or mutate its own Golden/oracle, and blind semantic/visual, temporal trace/video/audio and performance evidence SHALL be recorded. | HG08,HG09,HG10,HG11,HG12,HG14 | WP08a,WP13a,WP13,WP14,WP15,WP21 | PG57,PG58,PG59,PG60 |
| REQ-APGGE-051 | Performance acceptance SHALL use the local target profile NVIDIA GeForce GTX 1080 with ANGLE/D3D11 WebGL2 in real Chrome/Chromium and SHALL record cold/hot load, memory, p50/p95/p99 frame times, stability and zero crash against frozen budgets; SwiftShader or another software renderer SHALL fail HG12. | HG12 | WP04,WP13a,WP15,WP21 | PG60 |
| REQ-APGGE-052 | Every dependency, generated asset, tool and model SHALL have an explicit license/rights/attribution disposition and provenance bound to the current revision; SPDX/CycloneDX SBOM, OSV vulnerability result, REUSE compliance result and exact-set rights register SHALL pass locally with no unresolved/quarantined core item; external legal review is OPTIONAL_NONBLOCKING and local checks SHALL not be called legal certification. | HG06,HG07,HG14 | WP00,WP03,WP21,WP23 | PG56 |
| REQ-APGGE-053 | CI and evidence SHALL fail closed: pinned least-privilege workflow, same-SHA and merge_group coverage, committed LF/CRLF-normalized manifest verification, aggregate no-skip/no-cancel/no-neutral, isolated concurrent mutation suites, claims/rights/secret negative fixtures, and receipts binding revision, producer, run id, command, input/output SHA-256 and status; stale, forged or R2/R4-only receipts SHALL not close R5. | HG14 | WP02,WP12,WP21,WP22 | none |
| REQ-APGGE-054 | Every R4 obligation R3-F01..R3-F28 and every gap from both APGGE x AES reports SHALL have an R5 closure row, exact AC-R5 case, requirement/gate/WP mapping and verifier-checked evidence under evidence/loop/r5/; no obligation may be dropped, deferred, N/A or closed by prose, and R1-R4 tables/bundles/receipts SHALL remain archived immutable. | HG01,HG14,HG15 | WP00,WP02,WP21,WP22 | none |
| REQ-APGGE-055 | Current docs, HUD, README, AGENTS, handoff, build metadata, status tables and claim-boundary records SHALL identify R5 as current, R1-R4 as historical, all 60 PG consumed and all R5 cases PASS_LOCAL while preserving can_accept_mission=false and host_authenticity_verified=false; stale R2/R4 current-state claims or false release/Mission claims SHALL fail claims lint. | HG01,HG14 | WP01,WP21,WP23 | none |
| REQ-APGGE-056 | After Owner-authorized adversarial self-check, AMBP revision 2026.12.23-r5-apgge-ambp MAY be promoted to MAIN_PRIMARY_EXECUTABLE_CONSTRUCTION; promotion SHALL bind Owner authority, R4 base bundle digest, compiled R5 bundle/content digest, evidence self-check digest, archived R4 manifest and claim boundary, and SHALL NOT move v0.1.0/v0.1.1 tags or imply game product release, AES Mission acceptance or host attestation. | HG14,HG15 | WP00,WP02,WP21,WP22,WP23 | none |
| REQ-APGGE-057 | External independent evaluation, J5/host signature or attestation, OSS license legal opinion, GitHub ruleset/branch-protection administration and store submission SHALL be listed only in a separate OPTIONAL_NONBLOCKING external table with no gate requirement; their presence or absence SHALL not create NOT_RUN/PLANNED/HOLD/FAIL states or block R5 local promotion, and they SHALL never be claimed as PASS. | HG14,HG15 | WP21,WP22 | none |

`AC-REQ-044..057` are generated by the existing loop over `REQS`; no hand-authored duplicate cases are needed.

## 4. R5 Table Architecture, Archive and Exact Changes

### 4.1 Archive R4 before regeneration

1. Copy the complete current `AMBP/acceptance/` directory to `AMBP/r4/acceptance-r4/` with all TSV/JSON bytes unchanged.
2. Keep `AMBP/r4/compiled-bundle-r4/`, `AMBP/r4/sources-r4.json`, `AMBP/r4/OWNER-AUTHORITY-PROMOTION.json`, R4 reports and `evidence/loop/r4/` unchanged.
3. Add `AMBP/r4/ARCHIVE-MANIFEST.json` (not generated from R5 evidence):

```json
{
  "schema_version": 1,
  "archive_id": "AMBP-R4",
  "revision": "2026.12.23-r4-apgge-ambp",
  "bundle_digest": "21b88a52bdb0e6b6fa5217da630849f2c36403fbeaf70045f7e34a55bb49d882",
  "files": [{"path": "AMBP/r4/...", "bytes": 0, "sha256": "64hex"}],
  "archive_digest": "sha256(canonical_json(files))"
}
```

Require exact archived path prefixes `AMBP/r4/acceptance-r4/`, `AMBP/r4/compiled-bundle-r4/`, `AMBP/r4/sources-r4.json`, `AMBP/r4/OWNER-AUTHORITY-PROMOTION.json`; verifier checks every listed file exists, byte count and SHA-256 match, exact file set matches the archive directories, and R4 bundle revision/base_ref remain R4 (`2026.12.23-r4-apgge-ambp` / `dbaaca94...`).

4. Recover the historical R2 freeze from Git into `AMBP/r2/oracle-freeze-r2.json` and point `validate_loop_r2` at it. The root `evidence/oracle-freeze.json` becomes the R5 freeze; mirror it byte-identically to canonical `evidence/loop/r5/oracle-freeze.json`.

### 4.2 Current R5 table formats

`AMBP/acceptance/r5-obligations.tsv` (28 rows, exact set `R3-F01..F28`):

Header:

```text
id	severity	title	requirement_ids	gate_refs	wp_refs	source_case	closure_case	required_evidence	closed_evidence	state
```

Example row:

```text
R3-F01	BLOCKER	Full blueprint scope not delivered...	REQ-APGGE-034,REQ-APGGE-054,REQ-APGGE-056	HG01,HG15	WP00,WP02,WP22	AC-R3-F01	AC-R5-F01	exact raw case result + locator-bound evidence + independent verification	evidence/loop/r5/closure/R3-F01.json	CLOSED_LOCAL
```

Rules:

- `source_case` = `AC-{id}` (existing R4 case retained in R5 cases); `closure_case` = `AC-R5-Fxx` (new exact closure case).
- `closed_evidence` = exact deterministic path `evidence/loop/r5/closure/{id}.json`.
- `state` must equal `CLOSED_LOCAL`; no `NOT_RUN`, `PLANNED`, `HOLD`, `FAIL`, `DEFERRED`, or prose-only closure.
- `requirement_ids` = original R4 requirement refs plus `REQ-APGGE-054` plus topic-specific R5 refs listed in §4.3.
- Add `AC-R5-F01..F28` rows to `cases.tsv`: `gate=first gate_refs`, `requirement_ids` = original+new closure refs, `task_id=first wp_refs`, `oracle=adversarial-remediation-closure`, `raw_requirement=raw/r5/Fxx.json`, `state=PASS_LOCAL`.
- Closure JSON required fields: `schema_version=1`, `obligation_id`, `case_id`, `revision=2026.12.23-r5-apgge-ambp`, `status=CLOSED_LOCAL`, `verdict=PASS_LOCAL`, `requirement_ids`, `evidence_refs` (non-empty, safe `evidence/loop/r5/...` paths, all files exist), `producer`, `run_id`, `command`, 64-hex `input_digest`, 64-hex `output_digest`, `claim_boundary`.

`AMBP/acceptance/r5-gate-reinforcement.tsv` (15 rows, exact `HG01..HG15`):

```text
gate_id	mandatory_cases	new_requirement_ids	fail_closed_rule
```

Generate `mandatory_cases` as the sorted union of (a) the retained R4 mandatory case list, (b) `AC-REQ-044..057` whose `hard_gates` contains the gate, and (c) `AC-R5-F01..F28` whose `gate_refs` contains the gate. `new_requirement_ids` is the sorted union of R5 requirement IDs whose gate list contains the gate. This keeps every old gate obligation while binding new R5 closure.

`AMBP/acceptance/trc-ledger.tsv` (18 rows):

```text
tool_id	version_or_pin	probe_command	probe_exit	consume_artifact	rollback	quarantine_status	evidence	claim_state	consume_mode	adapter_evidence
```

Exact IDs: `CTL-02,CTL-03,CTL-05,CTL-07,CTL-08,CTL-11,WEB-01,WEB-02,WEB-03,QA-01,QA-02,AUDIO-01,ASSET-02,GAME-01,QA-05,ASSET-11,GAME-05,QA-08`.

- `consume_mode` in `{LOCAL_EXTERNAL,CODE_NATIVE_ADAPTER,CONTROL_READBACK}`.
- `claim_state` in `{CONTROL_VERIFIED_LOCAL,PROBED_LOCAL,CONSUMED_LOCAL,ADAPTER_CONSUMED_LOCAL,STANDBY_VERIFIED_LOCAL}`; no partial/HOLD.
- For each capability group `{ASSET-02,ASSET-11}` (Blender/GLB), `{GAME-01,GAME-05}` (Godot/B), `{QA-05,QA-08}` (FFmpeg/media), at least one row must be `CONSUMED_LOCAL` with `LOCAL_EXTERNAL`, or `ADAPTER_CONSUMED_LOCAL` with `CODE_NATIVE_ADAPTER` and existing adapter evidence. If the local probe is absolute-absent, a nonzero truthful probe exit is allowed only when adapter evidence exists; no core group may have zero consumed providers.
- `ASSET-11`, `GAME-05`, `QA-08` are added to `TOOLS` as explicit code-native adapters; existing IDs/names of the 60 rows stay unchanged.

`AMBP/acceptance/receipt-contract.tsv` 7 exact classes: `COMPILE_BUNDLE`, `GATE_RUN`, `REMOTE_READBACK`, `DELIVERY_MANIFEST`, `GENERATOR_PARITY`, `R5_EVIDENCE`, `R5_PROMOTION`. `R5_EVIDENCE` required fields: `evidence_id,case_id,revision,producer,run_id,command,started_at,finished_at,input_digest,output_digest,sha256,status,claim_boundary`. `R5_PROMOTION` required fields: `owner_authorization_ref,base_revision,base_bundle_digest,canonical_revision,compiled_bundle_digest,compiled_content_digest,self_check_digest,r4_archive_manifest_digest,claim_boundary,status,scope_state,release_tags_moved`.

`AMBP/acceptance/toolchain-coverage.tsv` current state enum: `{CONTROL_VERIFIED_LOCAL,PROBED_LOCAL,CONSUMED_LOCAL,CONSUMED_LOCAL_TARGET_GPU,ADAPTER_CONSUMED_LOCAL,STANDBY_VERIFIED_LOCAL,SPEC_AUTHORITATIVE,REFERENCE_ONLY_NOT_TRIGGERED}`. For optional/non-triggered tools retain row and trigger but state `REFERENCE_ONLY_NOT_TRIGGERED`; never `NOT_RUN`, `HOLD`, `CANDIDATE`, `DEFER` in `state`.

### 4.3 R4 obligation -> R5 closure mapping

All rows also add `REQ-APGGE-054`; all closure evidence paths are `evidence/loop/r5/closure/R3-Fxx.json`.

| R4 id | Additional R5 requirement refs | Closure case | Additional evidence refs outside closure JSON |
|---|---|---|---|
| R3-F01 | REQ-034, REQ-056 | AC-R5-F01 | full-scope table/evidence index |
| R3-F02 | REQ-044 | AC-R5-F02 | `pg-consumption.json` |
| R3-F03 | REQ-048 | AC-R5-F03 | `benchmark-b.json` |
| R3-F04 | REQ-049 | AC-R5-F04 | `benchmark-c.json` |
| R3-F05 | REQ-050 | AC-R5-F05 | `oracle-freeze.json`, calibration fixtures |
| R3-F06 | REQ-046 | AC-R5-F06 | `toolchain-trc.json` |
| R3-F07 | REQ-052 | AC-R5-F07 | `rights/*` |
| R3-F08 | REQ-051 | AC-R5-F08 | `gpu-profile.json` |
| R3-F09 | REQ-056, REQ-057 | AC-R5-F09 | local full-scope closure + optional external table |
| R3-F10 | REQ-045 | AC-R5-F10 | `procedural-assets.json` |
| R3-F11 | REQ-047 | AC-R5-F11 | `benchmark-a.json` |
| R3-F12 | REQ-047, REQ-050 | AC-R5-F12 | `benchmark-a.json`, journey trace/video |
| R3-F13 | REQ-039 (existing), REQ-054 | AC-R5-F13 | invalid save/control corpus evidence |
| R3-F14 | REQ-040 (existing), REQ-050, REQ-051 | AC-R5-F14 | runtime lifecycle/lights/resize evidence |
| R3-F15 | REQ-055 | AC-R5-F15 | claims lint + current docs |
| R3-F16 | REQ-046, REQ-053 | AC-R5-F16 | compiler provenance/discovery refs |
| R3-F17 | REQ-053, REQ-057 | AC-R5-F17 | CI local integrity + optional external ruleset list |
| R3-F18 | REQ-053, REQ-054 | AC-R5-F18 | R5 parity evidence |
| R3-F19 | REQ-046, REQ-055 | AC-R5-F19 | CKRS explicit 0.6.0/drift evidence |
| R3-F20 | REQ-053 | AC-R5-F20 | status provenance receipts |
| R3-F21 | REQ-053 | AC-R5-F21 | remote readback/current manifest evidence |
| R3-F22 | REQ-053 | AC-R5-F22 | LF/CRLF manifest + receipt envelope evidence |
| R3-F23 | REQ-053, REQ-055 | AC-R5-F23 | AES doctor repo-bundle digest comparison |
| R3-F24 | REQ-046 | AC-R5-F24 | per-tool TRC ledger |
| R3-F25 | REQ-047, REQ-050 | AC-R5-F25 | controls/accessibility/determinism evidence |
| R3-F26 | REQ-053 | AC-R5-F26 | concurrent isolated mutation evidence |
| R3-F27 | REQ-053 | AC-R5-F27 | secret-scan negative fixtures/coverage |
| R3-F28 | REQ-053, REQ-055 | AC-R5-F28 | history/package/manifest evidence |

This maps every R3 finding and both APGGE x AES report gap themes to a concrete R5 requirement and exact closure evidence.

## 5. New Evidence Layout and Verifier Checks

### 5.1 Required real evidence under `evidence/loop/r5/`

| Path | Required content / status |
|---|---|
| `evidence/loop/r5/oracle-freeze.json` | mirror of root R5 freeze; `kind=APGGE_R5_ORACLE_FREEZE`, `status=FROZEN_LOCAL_PRE_IMPLEMENTATION`, `frozen_before_candidate_implementation=true`, `semantic_review.external_independent_evaluation=OPTIONAL_NONBLOCKING`, distinct reference/target/golden artifacts, thresholds |
| `evidence/loop/r5/pg-consumption.json` | 60 exact entries `PG01..PG60`; each `status=CONSUMED`, `runtime_loaded=true`, `call_count>0`, real `consumer_module`/`consumer_symbol`, 64-hex `output_digest`, `evidence_ref` under r5 |
| `evidence/loop/r5/procedural-assets.json` | manifest with `status=PASS_LOCAL`, generated asset paths, recipes/seeds/tool locks, each asset `.glb`, real file, GLB magic `glTF`, version 2, SHA-256 match, `runtime_imported=true`, nonempty `runtime_consumers`, deterministic rebuild digest |
| `evidence/loop/r5/toolchain/` + `evidence/loop/r5/toolchain-trc.json` | per-tool probe/pin/consume/rollback results for Blender/Godot/FFmpeg plus adapter evidence; exact 18 TRC IDs above |
| `evidence/loop/r5/benchmark-a.json` | Benchmark A Breakwater: `status=PASS_LOCAL`, `game=Breakwater Protocol`, real-input journey, `teleport_used=false`, `direct_state_mutation=false`, win/lose/retry/replay, controls, 600-1200 s frozen journey, evidence refs |
| `evidence/loop/r5/benchmark-b.json` | Benchmark B Windforge Godot: `status=PASS_LOCAL`, `engine=Godot 4.8`, project `benches/windforge-godot/project.godot` exists, headless exit 0, legacy behavior/save preserved, old/new paired art review, no web substitute |
| `evidence/loop/r5/benchmark-c.json` | Benchmark C sealed holdout: `status=PASS_LOCAL`, `sealed=true`, `freeze_utc < reveal_utc`, commitment hash, package path, frozen oracle ref, zero leakage/retuning flags, no repo-known prototype substitution |
| `evidence/loop/r5/gpu-profile.json` | `status=PASS_LOCAL`, GPU contains `NVIDIA GeForce GTX 1080`, renderer contains `ANGLE` and `D3D11`, `software_renderer=false`, real Chrome/Chromium, cold/hot load, memory, p50/p95/p99, stability/crash flags; budgets match freeze (`p50<=16.7 ms`, `p95<=33.4 ms`, `cold_ready<=5000 ms`) |
| `evidence/loop/r5/rights/{sbom,osv,reuse,provenance,rights-register}.json` | exact dependency/asset/tool set, `status=PASS_LOCAL`, unresolved list empty, SBOM bound to root `sbom.json`, OSV database digest + query result, REUSE non-compliant empty, provenance bound to R5 revision/bundle/asset manifests; no `LICENSE-PENDING`/HOLD |
| `evidence/loop/r5/ci-integrity.json` | `status=PASS_LOCAL`, workflow path/hash, committed manifest verification, concurrent mutation isolation, secret-scan negative fixtures, no-skip/no-neutral aggregate; remote ruleset optional-not-required |
| `evidence/loop/r5/closure/R3-F01.json` .. `R3-F28.json` | one closure receipt per row with required fields and evidence refs |
| `evidence/loop/r5/self-check-summary.json` | R5 self-check counts/verdict; its SHA-256 is the promotion `self_check_digest` |

No current evidence path may point at `evidence/loop/r2`, `r3`, `r4`, or `evidence/oracle-freeze.json` as a substitute; all current paths must start `evidence/loop/r5/`.

### 5.2 `AMBP/r5/evidence-index.tsv` exact row format

```text
evidence_id	case_id	requirement_ids	kind	path	sha256	bytes	status	producer	run_id	command	input_digest	output_digest	repo_revision	observed_summary
```

Verifier checks:

- `r5.evidence_index.exists`, `.parse`, `.required_fields`, `.unique_id`, `.unique_case_path`, `.case_refs` (all case IDs exist), `.req_refs` (all requirement IDs exist), `.case_coverage` (every one of 207 cases appears at least once), `.req_coverage` (every 57 requirement appears).
- `.path_safe` (relative, no `..`, starts exactly `evidence/loop/r5/`, never `external-optional/`), `.files_exist`, `.bytes`, `.sha256` (recompute raw bytes), `.status` (`PASS_LOCAL` only), `.revision` (R5), `.digests` (64 lowercase hex for input/output), `.fields` (producer/run_id/command/observed_summary nonempty).
- `r5.current_only`: reject rows whose path contains `/r2/`, `/r3/`, `/r4/` or whose `kind` is historical archive.

### 5.3 R5 verifier check families

Add these exact check-name families in `verify_ambp.py`; names become mutation expected-reason tokens.

1. **Identity / current tables**
   - `r5.sources.revision`, `r5.sources.base_ref`, `r5.sources.scope_ref`
   - `r5.bundle.revision`, `r5.bundle.base_ref`, `r5.bundle.scope_ref`, `r5.bundle.acceptance_ref`
   - `acceptance.requirements.exact` (57), `acceptance.requirements.state` (all `PASS_LOCAL`)
   - `acceptance.cases.exact` (207 exact IDs), `acceptance.cases.state` (all `PASS_LOCAL`), retained `acceptance.cases.unique/raw_unique/required_markers`
   - `acceptance.pg.exact`, `acceptance.pg.state` (60 `CONSUMED`/`REQUIRED_CONSUMED`/runtime evidence), `acceptance.hard_gates.state`, `acceptance.work_packages.state`
   - `r5.current_state.no_incomplete` scans designated state/claim columns and rejects every forbidden state listed in §2.3.

2. **R5 closure / gate / TRC / receipts**
   - `r5.obligations.exact` (28), `.fields`, `.state` (`CLOSED_LOCAL`), `.source_case`, `.closure_case`, `.req_refs`, `.gate_refs`, `.wp_refs`, `.evidence_path`, `.evidence_json`, `.evidence_refs`
   - `r5.gate_reinforcement.exact` (15 ordered), `.fields`, `.mandatory_cases` exact computed union, `.new_requirement_ids` exact computed union
   - `r5.receipt_contract.exact` (7 exact classes), `.fields`
   - `r5.trc.exact` (18), `.fields`, `.tool_ref`, `.consume_evidence`, `.claim_state`, `.probe_or_adapter`, `r5.toolchain.required_consumed` (one consumed member in each of the three tool groups)
   - `r5.toolchain.compiler_truth`, `.ckrs_binding_truth`, `.ckrs_drift_disclosed`, `.fde_truth`, `.state_enum`
   - `r5.discovery.items`, `.refs`, `.no_blocking_missing`

3. **Domain evidence**
   - `r5.pg_consumption.exists`, `.parse`, `.exact`, `.fields`, `.status`, `.consumer`, `.runtime`, `.evidence_refs`
   - `r5.procedural_assets.exists`, `.parse`, `.fields`, `.glb_path`, `.glb_magic`, `.glb_version`, `.sha256`, `.runtime`, `.deterministic`
   - `r5.benchmark_a.exists`, `.envelope`, `.status`, `.journey`, `.no_shortcut`, `.scale`, `.gate_evidence`
   - `r5.benchmark_b.exists`, `.envelope`, `.status`, `.project`, `.engine`, `.headless`, `.legacy_preserved`, `.gate_evidence`
   - `r5.benchmark_c.exists`, `.envelope`, `.status`, `.sealed`, `.freeze_before_reveal`, `.commitment`, `.leakage`, `.gate_evidence`
   - `r5.oracle_freeze.exists`, `.parse`, `.kind`, `.status`, `.distinct_artifacts`, `.calibration`, `.temporal`, `.performance`, `.mirror`
   - `r5.target_gpu.exists`, `.parse`, `.status`, `.gpu`, `.renderer`, `.no_software`, `.metrics`, `.budget`
   - `r5.rights.sbom_exists`, `.sbom_binding`, `.osv_exists`, `.osv_status`, `.osv_database`, `.reuse_exists`, `.reuse_status`, `.reuse_clean`, `.provenance_exists`, `.provenance_binding`, `.rights_register`, `.unresolved`, `.license`
   - `r5.ci_integrity.exists`, `.parse`, `.status`, `.workflow_binding`, `.manifest`, `.isolation`, `.secret_scan`, `.negative_fixtures`

4. **Optional external separation**
   - `AMBP/r5/external-optional.tsv` exact IDs `OPT-01..OPT-05`:
     - `OPT-01` external independent evaluation
     - `OPT-02` J5/host signature or attestation
     - `OPT-03` OSS license legal choice/opinion
     - `OPT-04` GitHub ruleset/branch-protection administration
     - `OPT-05` store/public product release submission
   - Header: `id,item,owner,status,nonblocking,required_by_gate,evidence_path,sha256,note`.
   - Checks: `r5.optional_external.exists`, `.exact`, `.state` (`OPTIONAL_NONBLOCKING` or `PRESENT_OPTIONAL`), `.nonblocking` (`nonblocking=true`, `required_by_gate=NONE`), `.evidence` (only if present: under `evidence/loop/r5/external-optional/`, hash matches), `.separate` (no optional ID in required obligations and no evidence-index path under `external-optional/`).

5. **History, promotion, parity, docs**
   - `r5.history.r4_archive.exists`, `.parse`, `.exact_files`, `.sha256`, `.r4_bundle_identity`, `.not_current`
   - `AMBP/r5/historical-tags.json` exact constants: `v0.1.0` ref `f30c5e88d0d890b7a64473f34d7fb307e9aa2eb9` -> commit `6d70f45c892d72658ed72e2dbb049a8a210abe96`; `v0.1.1` ref `e45e57017cf466e57a16accc90f693ff352003dd` -> commit `a8e9d66a5d93d67010e3dcc06700b3a24e74218e`. Checks `r5.history.tags.exists`, `.frozen`.
   - `AMBP/r5/OWNER-AUTHORITY-PROMOTION.json`: checks `r5.promotion.exists`, `.parse`, `.status`, `.revision`, `.owner`, `.writer`, `.scope_open`, `.authorization_ref`, `.bundle_binding`, `.content_binding`, `.base_binding`, `.self_check`, `.archive_binding`, `.boundary`, `.tags_not_moved`. Required values include `status=MAIN_PRIMARY_EXECUTABLE_CONSTRUCTION`, `owner=user`, `canonical_writer=Main`, `scope_state=OPEN`, `product_release_authorized=false`, `formal_mission_acceptance=false`, `host_attestation=false`, `release_tags_moved=false`, `base_bundle_digest=21b88...`, `base_revision=2026.12.23-r4-apgge-ambp`.
   - `evidence/loop/r5/generator-parity.json`: `r5.generator_parity.exists`, `.parse`, `.verdict=GENERATOR_PARITY_PASS`, `.changed=[]`, `.digest_match`; build summary counts as §2.1.
   - Docs truth: required current paths `README.md`, `AGENTS.md`, `HANDOFF.md`, `CLOSEOUT.md`, `AMBP/README.md`, `AMBP/MASTER-BLUEPRINT.md`, `AMBP/HANDOFF-R5.md`, `AMBP/r5/SELF-CHECK-REPORT.md`, `AMBP/r5/ACCEPTANCE-REPORT.md`, `docs/IMPLEMENTATION-REPORT.md`, `docs/reproduction.md`, `AMBP/openspec/.../spec.md` (generated), `AMBP/blueprint/*.md`. Checks `r5.docs.revision` (R5 token, no stale current R4 token), `.counts` (57/207/60/28), `.history_labels` (R1-R4 marked historical), `.claim_boundary` (`STRUCTURAL_PASS_ONLY`, `can_accept_mission=false`, `host_authenticity_verified=false`), `.no_false_release` (existing `master.no_false_release.*` retained), `r5.claims_lint.current`.

6. **Precedence rule**
   - Historical checks (`validate_loop_r2`, `r5.history.*`) may accept historical `NOT_RUN`/`HOLD`/`PARTIAL` text/statuses in archived files; they must never satisfy current R5 coverage.
   - Every current case must be covered by `AMBP/r5/evidence-index.tsv` with a path under `evidence/loop/r5/`. If both R4 and R5 records exist for a topic, R4 is checked only through `AMBP/r4/ARCHIVE-MANIFEST.json`; R5 evidence wins for current state.

## 6. Mutation Plan

### 6.1 Retain/update old mutations

- Keep M01-M50, M52-M53, M64-M65, M68-M70 with behavior unchanged unless check names/paths changed. Retain historical R2 rules M44-M50.
- Update these R4-path/name mutations:

| ID | New target | New expected reason |
|---|---|---|
| M51 | `AMBP/acceptance/r5-obligations.tsv`, drop `R3-F28` | `r5.obligations.exact` |
| M54-M56 | `AMBP/acceptance/stage-convergence.tsv` | `r5.stages.full_scope_required`, `r5.stages.final_scope`, `r5.stages.exact` |
| M57 | `AMBP/acceptance/r5-obligations.tsv`, blank required_evidence | `r5.obligations.fields` |
| M58 | `AMBP/acceptance/toolchain-coverage.tsv`, CTL-05 state | `r5.toolchain.ckrs_binding_truth` |
| M59-M60 | `AMBP/acceptance/trc-ledger.tsv` | `r5.trc.exact`, `r5.trc.fields` |
| M61 | `AMBP/acceptance/r5-gate-reinforcement.tsv`, drop HG15 | `r5.gate_reinforcement.exact` |
| M62 | `AMBP/acceptance/receipt-contract.tsv`, blank fields | `r5.receipt_contract.fields` |
| M63 | `AMBP/bundle/discovery.json`, empty refs | `r5.discovery.refs` |
| M64 | `AMBP/bundle/bundle.json`, revision r1 | `r5.bundle.revision` |
| M65 | `AMBP/bundle/bundle.json`, base_ref none | `r5.bundle.base_ref` |
| M66-M67 | `AMBP/r5/OWNER-AUTHORITY-PROMOTION.json` delete / release flag true | `r5.promotion.exists`, `r5.promotion.boundary` |
| M68-M69 | `evidence/loop/r5/generator-parity.json` delete / verdict fail | `r5.generator_parity.exists`, `r5.generator_parity.verdict` |
| M70 | remove `REQ-APGGE-043` from master | `master.req.REQ-APGGE-043` (retain) |
| M71 | `AMBP/acceptance/r5-gate-reinforcement.tsv`, blank rule | `r5.gate_reinforcement.fields` |

### 6.2 New structural mutations M72-M103

| ID | Mutation | Expected verifier reason token |
|---|---|---|
| M72 | set `pg-consumption.json` first status `NOT_RUN` | `r5.pg_consumption.status` |
| M73 | delete `PG60` from `pg-consumption.json` | `r5.pg_consumption.exact` |
| M74 | set a consumer_symbol to a nonexistent symbol | `r5.pg_consumption.consumer` |
| M75 | delete `evidence/loop/r5/procedural-assets.json` | `r5.procedural_assets.exists` |
| M76 | flip first generated `.glb` magic bytes | `r5.procedural_assets.glb_magic` |
| M77 | set `runtime_imported=false` in asset manifest | `r5.procedural_assets.runtime` |
| M78 | set TRC first `claim_state` to `HOLD` | `r5.trc.claim_state` |
| M79 | set both `ASSET-02` and `ASSET-11` to standby | `r5.toolchain.required_consumed` |
| M80 | set Benchmark A `teleport_used=true` | `r5.benchmark_a.no_shortcut` |
| M81 | set Benchmark B engine to `Three.js` | `r5.benchmark_b.engine` |
| M82 | set Benchmark B headless exit to 1 | `r5.benchmark_b.headless` |
| M83 | set Benchmark C `sealed=false` | `r5.benchmark_c.sealed` |
| M84 | set Benchmark C `reveal_utc <= freeze_utc` | `r5.benchmark_c.freeze_before_reveal` |
| M85 | set R5 oracle freeze status `NOT_FROZEN` | `r5.oracle_freeze.status` |
| M86 | make reference and target artifact digests equal | `r5.oracle_freeze.distinct_artifacts` |
| M87 | set GPU renderer to `SwiftShader` | `r5.target_gpu.renderer` |
| M88 | set `p95_ms` above frozen budget | `r5.target_gpu.budget` |
| M89 | delete `evidence/loop/r5/rights/osv.json` | `r5.rights.osv_exists` |
| M90 | add unresolved item to rights register | `r5.rights.unresolved` |
| M91 | set `ci-integrity.json` status `HOLD` | `r5.ci_integrity.status` |
| M92 | set external optional `nonblocking=false` | `r5.optional_external.nonblocking` |
| M93 | change `v0.1.1` target in `historical-tags.json` | `r5.history.tags.frozen` |
| M94 | tamper an archived `AMBP/r4` file byte | `r5.history.r4_archive.sha256` |
| M95 | delete R5 promotion JSON | `r5.promotion.exists` |
| M96 | set promotion `product_release_authorized=true` | `r5.promotion.boundary` |
| M97 | delete `evidence/loop/r5/closure/R3-F28.json` | `r5.obligations.R3-F28.evidence` |
| M98 | set first `cases.tsv` state to `PLANNED` | `acceptance.cases.state` |
| M99 | set first `pg-capabilities.tsv` state to `NOT_RUN` | `acceptance.pg.state` |
| M100 | corrupt one evidence-index `sha256` | `r5.evidence_index.sha256` |
| M101 | set `AMBP/sources.json` scope_ref to R4 scope | `r5.sources.scope_ref` |
| M102 | duplicate `evidence_id` in evidence index | `r5.evidence_index.unique` |
| M103 | put `R4` as current revision in README | `r5.docs.revision` |

After implementation expect 102 structural mutations: 70 retained/retargeted (the old series skips M41) plus 32 new M72-M103. Run the suite and record the actual total rather than hard-coding the old 70; require `unexpected_pass=[]` and `reason_mismatch=[]`. Add product mutation cases `P06+` only after R5 unit tests exist (e.g. PG registry duplicate, GLB runtime import removal, HOLD state in evidence helper).

## 7. CI, Parity, Status and Docs Truth Changes

### 7.1 Workflow

`.github/workflows/validate.yml` changes:

1. Line 27-28: rename to R5 parity; run `python3 -B scripts/check_ambp_parity.py --out /tmp/apgge-r5-parity.json` (CI must not rewrite tracked evidence; verifier checks committed R5 report).
2. Lines 33-36: remove `build_r2_status.py` write; run `python3 -B scripts/build_r2_status.py --check` if retained, or drop from current pipeline. Do not run `generate_sbom.py` as a write in CI; use `--check` against committed `sbom.json`/notices or a temp output verification.
3. Lines 44-47: keep `verify_ambp.py --root . --out /tmp/apgge-verify.json`; change mutation output from `AMBP/r1/DESTRUCTIVE-GAP-TESTS.json` to `/tmp/r5-mutations.json` (preserve R1 historical file).
4. Lines 52-63: keep product mutation/build/unit/E2E but ensure `test_product_mutations.py` no longer uses repo-local temp roots; upload `/tmp/r5-mutations.json`, `/tmp/apgge-r5-parity.json`, `/tmp/product-mutations-ci.json`, `/tmp/apgge-verify.json`.
5. Add after verification before packaging: historical guard `git diff --exit-code -- AMBP/r1 AMBP/r2 AMBP/r3 AMBP/r4` and `python3 -B scripts/check_release_tags.py` (read-only Git tag check against `AMBP/r5/historical-tags.json`). Do not mutate `AMBP/r1/` outputs.
6. Keep aggregate `needs.verify.result == success` no-skip/no-cancel/no-neutral; reference GH ruleset/branch protection remains optional external evidence, not a workflow pass condition.

### 7.2 `scripts/check_ambp_parity.py`

- `OUT` -> `evidence/loop/r5/generator-parity.json`; temp prefix `apgge-r5-parity-`; add `--out`.
- `GENERATED_DIRS = ["AMBP/acceptance"]`, `GENERATED_FILES` unchanged (sources, openspec spec, source inventory); expected generated count remains 26 because `r4-*` files are replaced one-for-one by `r5-*` files.
- Do not include `AMBP/r4/` archive, `AMBP/r5/evidence-index.tsv`, evidence files or docs in rebuild parity; archive is checked by `ARCHIVE-MANIFEST.json`.
- Regenerate all four commands (`extract_source_tables.py`, `build_source_inventory.py`, `build_ambp_artifacts.py`, `build_openspec_spec.py`) in temp copy; require exit 0, `changed_files=[]`, matching manifest digest and verdict `GENERATOR_PARITY_PASS`.

### 7.3 R2/R4 status scripts and docs

- `build_r2_status.py`: mark module docstring “historical R2 projection only”; add `--check`/`--out`; never write `AMBP/r2` in current CI. `pg-status.tsv` remains historical `NOT_CONSUMED...` and is validated as history by `validate_loop_r2`, not by current R5 tables.
- `verify_claims.py`: keep historical R2 checks only as history; replace current claim scan with R5 checks (`AMBP/acceptance/*`, `AMBP/r5/*`, `README`, `AGENTS`, `HANDOFF`, `CLOSEOUT`, `docs/*`, `src/main-menu.ts`, `public/PLAYABLE-README.txt`). Remove/update `NOT_CONSUMED` menu requirement and forbidden phrases that conflict with truthful R5 consumption; reject false `NOT_RUN`/HOLD current claims, false Mission/host/release claims, and stale R4-as-current claims.
- `verify_rights.py` / `generate_sbom.py`: remove `LICENSE-PENDING.md`/`OWNER_LICENSE_PENDING`/“No OSV or REUSE” hard-coded fail path; verify R5 rights evidence and root SBOM/notices consistency. Keep explicit note that local checks are not legal opinions.
- Docs to update: `AMBP/MASTER-BLUEPRINT.md:3-8,303-374` (append R5 section and all 044..057), `AMBP/README.md:1-48`, `AMBP/GOAL.md`, `AMBP/blueprint/01..04*.md`, `AMBP/openspec/.../{proposal,design,tasks,spec}.md`, `README.md:130-140`, `AGENTS.md:1,98-99,129-136,168-174`, `HANDOFF.md`/new `AMBP/HANDOFF-R5.md`, `CLOSEOUT.md`, `docs/IMPLEMENTATION-REPORT.md`, `docs/reproduction.md:12,114-137`, `docs/GDD.md`, `docs/ART-DIRECTION.md`. Mark R1-R4 historical; do not delete historical records.

## 8. Risks and Compatibility Gotchas

1. **1,687-check baseline:** do not delete old check coverage, only retarget its file paths and state assertions. Record the actual new `checks_total` after implementation; R4’s `1,687/1,687` claim is historical and must not be copied into R5 docs without re-running.
2. **Mutation reason matching:** `test_mutations.py` matches expected reason as substring of joined errors. Renaming `r4.*` checks without updating M51-M71 causes false `reason_mismatch`; update in the same commit as verifier names.
3. **Do not mutate historical outputs:** CI line 47 currently overwrites `AMBP/r1/DESTRUCTIVE-GAP-TESTS.json`; R5 must keep R1/R2/R3/R4 and release tags byte-immutable. Any R5 output belongs under `evidence/loop/r5/` or `/tmp`.
4. **Parity vs evidence:** `check_ambp_parity` ignores `evidence/` in temp copies. Do not make `build_ambp_artifacts.py` hash evidence files at generation time; keep evidence hashes in `AMBP/r5/evidence-index.tsv` and closure JSON, or add evidence copying explicitly. Otherwise parity will fail or produce stale indices.
5. **Root oracle freeze conflict:** current `verify_ambp.py` still expects R2 `NOT_FROZEN` at root; leaving it unchanged makes every R5 verification fail immediately. Archive R2 freeze and mirror R5 freeze to `evidence/loop/r5/oracle-freeze.json`; make mutation M85 target the R5 copy and M86 mutate distinct artifacts.
6. **Mutation temp cost/isolation:** `test_mutations.py` copies the repo per mutation; large R5 videos/binary captures can make 100+ runs slow/time out. Keep R5 evidence compact JSON plus limited compressed artifacts, or optimize `copy_repo` safely without hardlinking mutable targets. Fix `test_product_mutations.py` lines 97/105 repo-local temp dirs.
7. **R2/R5 status precedence:** `verify_ambp.py` must not treat `AMBP/r2/pg-status.tsv` `NOT_CONSUMED` as current failure nor let old R4 `NOT_RUN` files satisfy R5. Separate historical (`loopr2.*`, `r5.history.*`) from current (`r5.*`, `acceptance.*`).
8. **Case ID/raw-path uniqueness:** preserving the old 165 case IDs while adding `AC-REQ-044..057` and `AC-R5-F01..F28` keeps `raw_requirement` unique (`raw/r5/Fxx.json` distinct from `raw/r3/Fxx.json`). Never replace/rename old IDs; non-shrinking depends on exact superset traceability.
9. **PG scope:** do not silently allow N/A to shrink the 60-PG obligation. R5 current table must carry all 60 `REQUIRED_CONSUMED`/`CONSUMED`; any future N/A requires an explicit Owner CR and would fail this verifier by design.
10. **External optional separation:** never add `OPT-*` rows to `cases.tsv`/`r5-obligations.tsv`, never require `external-optional/` in evidence index. Conversely never call missing J5/host signature a HOLD/FAIL; report it only as `OPTIONAL_NONBLOCKING`.
11. **Bundle digest is not hand-editable:** after changing `sources.json`, run real `pa_ases compile --sources AMBP/sources.json --out AMBP/bundle` and `bundle-info`; update parity evidence afterward. Archive R4 first; never overwrite `AMBP/r4/compiled-bundle-r4/`.
12. **Generated vs authored files:** `AMBP/acceptance/*.tsv` are generator outputs (parity-checked); `AMBP/r5/evidence-index.tsv`, `external-optional.tsv`, promotion JSON and historical tag manifest are authored/verified artifacts. Mixing them into `AMBP/acceptance` will make parity fail when the temp rebuild lacks evidence.
13. **Current docs still advertise R2/R4:** `verify_claims.py`, `AGENTS.md`, `README.md`, `HANDOFF.md`, `CLOSEOUT.md`, docs/blueprint/openspec and `HANDOFF-R4.md` contain active-sounding R2/R4 holds. Update to R5 current + R1-R4 historical, while preserving old docs as archive; do not delete history to make lint pass.
14. **Product mutation anchors:** P01-P05 depend on exact source strings in `src/games/*/state.ts` and `src/engine/recipes.ts`. R5 PG/GLB refactors can break anchors; update anchors intentionally and keep expected failure hints synchronized with unit test messages.

## 9. Acceptance Gate for R5 Upgrade

R5-08 is complete only when:

- `pa_ases compile` and `bundle-info` succeed for revision `2026.12.23-r5-apgge-ambp`, base_ref `21b88a52...d882`, scope_ref `scope:apgge-full-ambp-r5`;
- `AMBP/r4/` archive manifest verifies and all R1-R4 outputs/tags are unchanged;
- `verify_ambp.py` returns `STRUCTURAL_PASS_ONLY` with zero errors, all current state cells allowed, exact 57/207/28/15/7/63/18 sets, and all evidence checks passing;
- all R5 evidence under `evidence/loop/r5/` exists, parses, hashes and status matches; `evidence-index.tsv` covers every case and requirement;
- `evidence/loop/r5/generator-parity.json` is `GENERATOR_PARITY_PASS`, 0 changed files;
- structural mutations reject 100% with expected reasons and product mutations reject 100%;
- docs/claims/rights/secret scans and clean build/unit/E2E pass, with `STRUCTURAL_PASS_ONLY`, `can_accept_mission=false`, `host_authenticity_verified=false`.

