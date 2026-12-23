# APGGE R6 Self-Check Report

> Product: APGGE 0.3.0 (R6 audit/remediation hardening)  
> AMBP base: `2026.12.23-r5-apgge-ambp`  
> Claim ceiling: `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`;
> `formal_qualification=false`, `host_authenticity_verified=false`,
> `can_accept_mission=false`.

## Verified locally

| Check | Result |
|---|---|
| `npm run build` | PASS (TypeScript + Vite) |
| `npm run test:unit` | 44 passed / 8 files |
| `npm run test:e2e` | 68 assertions / 9 screenshots / 0 console-page errors |
| `node scripts/build_pg_consumption_r6.mjs` | 60/60 live runtime world objects; 10 per group; 0 anchor-only |
| `python scripts/verify_r6.py` | **106/106** checks, `STRUCTURAL_PASS_ONLY`, errors 0 |
| `python scripts/verify_ambp.py` | historical R5 structural contract: **1986/1986**, errors 0 |
| `python scripts/test_r6_mutations.py` | **8/8** R6 evidence tamper mutations rejected |
| `python scripts/test_product_mutations.py` | **8/8** product mutations rejected |
| `python scripts/verify_claims.py` | PASS_LOCAL |
| `python scripts/verify_rights.py` | PASS_LOCAL_STRUCTURAL_NOT_LEGAL_CERT; 95 packages; 13 GLB; real OSV online 95 packages/0 vulnerable; real REUSE 6.3.0 compliant all files |
| Real OSV-Scanner online lookup | OSV-Scanner 2.8.0 / osv-scalibr 0.5.4 online scan of package-lock.json: 95 locked packages scanned, 0 packages with vulnerabilities, exit 0; raw + summary under `evidence/loop/r6/osv-online-*` |
| Real REUSE 6.3.0 lint | `python -m reuse lint --json`: compliant=true, exit 0, every scanned file with copyright + licensing info; `REUSE.toml` + `LICENSES/MIT.txt` + `LICENSES/LicenseRef-Owner-Controlled-Input.txt`; raw + summary under `evidence/loop/r6/reuse-lint*` |
| `python scripts/secret_scan.py --history` | CLEAN; full git history scanned; deny-file used |
| `python scripts/check_ambp_parity.py` | GENERATOR_PARITY_PASS; 27/27 unchanged |
| R6 hardware GPU capture | ANGLE GTX 1080 D3D11; p50 16.7ms, p95 16.8ms; ready 2.5-4.7s |
| R6 visual self-check | 74/74 local structural checks; independent visual acceptance=false |
| R6 Benchmark A journey | won + keyboard restart; 307 key events; mutator audit all 0 |
| R6 Benchmark A failure/retry/save | hazard loss → KeyR retry → F5/F9 checkpoint; production exposed mutators=[] |
| R6 Benchmark B legacy parity | Godot 4.8 40/40 WF cases + scene boot; both art profiles |
| R6 Benchmark C browser journey | PASS_LOCAL: production page no QA; 47 key events; won turn 12/26, score 375; 4 shards, 3 relays; hazard -8 then X rest +4 x2 → stability 100; HUD save/restart/load; R replay; exposed mutators=[]; `sealed=false`, external custody open |
| R6 honest raw cases | 207 digest-bound records in `raw/` (173 local structural, 3 local partial, 28 external gate open, 3 external custody open) |
| R6 exact coverage | `AMBP/r6/GATE-UNION.tsv` 15 gates/207 cases exact; `AMBP/r6/EVIDENCE-INDEX.tsv` 207 cases/57 requirements digest-bound |
| v0.2.7 Linux CI RCA → v0.2.8 | `r6.evidence_index.exact` failed on CRLF-vs-LF raw byte hashes; builder/verifier now hash canonical LF bytes; 207/57 index rebuilt; Windows and LF-archive checks pass; v0.2.8 Linux CI runs 51358873374 and 51358878914 success; `v0.2.7` immutable, `v0.2.8` replacement release |
| v0.2.9 release readback | GitHub Release id `494770063`; tag/commit `v0.2.9` = `0904c6e504ca729b3bfe16ecbd8530b08a86f440`; Linux CI runs `51364136023` and `51364141511` success; 4 assets uploaded with local SHA-256 match; `protection_enabled=true`; historical tags preserved |
| v0.3.0 release readback | GitHub Release id `494801755`; tag/commit `v0.3.0` = `d815803fbdefef80da62ef976fc018e65bd138a2`; Linux CI runs `51368904032` and `51368909250` success; 4 assets uploaded with local SHA-256 match; `protection_enabled=true`; historical tags/releases preserved |
| Benchmark C Sealed tests | 5/5 local tests; audit `sealed=false` |

## Fixed in R6

- 60/60 PG live runtime consumers (Material/Production plus all remaining spec
  IDs), no anchor-only fallback.
- Seeded engine audio, engine+games determinism lint, unit test and P08.
- Save invariant hardening for Holdout/Sealed/Windforge with invalid corpora.
- Camera resize aspect; Sealed R/M after end; Sealed rest action (+4 stability).
- R6 pre-capture target oracle; raw-PNG metric recomputation; candidate
  captures separated from acceptance golden.
- Secret history scanning; CI tracked-drift check.
- Benchmark A instrumentation/KeyR; Benchmark B legacy-parity Godot remake
  (40/40 WF cases + scene boot for painted-frontier and inked-myth); Benchmark C
  custodian key removed from tree and builder requires external inputs.
- QA debug mutators gated behind explicit QA mode; named listeners removed on
  unload; scene geometries/materials/textures disposed; Breakwater collected-cell
  provenance validated against indexed events and save wrapper.
- Benchmark C local browser route closed: `scripts/run_r6_sealed_journey.mjs`
  drives production `sealed-holdout.html` via real keyboard/HUD controls
  (win/rest/save-load/replay) with zero mutators; `sealed=false` and external
  custody remain explicit; raw custody cases cite the journey while preserving
  `EXTERNAL_CUSTODY_OPEN`.
- Remote `main` branch protection enabled with required verify + aggregate CI
  checks, strict status checks, force-push/deletion disabled, admin bypass kept
  (`enforce_admins=false`); readback records `protection_enabled=true`.
- Real rights tool receipts (v0.3.0): OSV-Scanner 2.8.0 online query of
  `package-lock.json` scanned 95 packages with 0 vulnerable packages (exit 0);
  REUSE 6.3.0 lint exits 0 `compliant=true` with copyright/licensing info on
  all files (`REUSE.toml`, `LICENSES/`; `source/**` is Owner-controlled
  `LicenseRef-Owner-Controlled-Input`); raw outputs and canonical-LF digests
  bound in `evidence/loop/r6/osv-online-lookup.json` and
  `evidence/loop/r6/reuse-lint.json`; EXT-09 closed as real local tools, not
  legal certification.
- SBOM/assets regenerated for version 0.3.0; v0.2.1-v0.2.3 were superseded while closing CRLF/LF, absolute-path, and cross-OS bundle/zip metadata differences exposed by the CI drift gate; v0.2.7 was superseded by v0.2.8 after Linux CI exposed CRLF/LF raw-byte digest differences in `EVIDENCE-INDEX.tsv` (v0.2.7 remains immutable and its failed CI is recorded in `evidence/release/v0.2.7/ci-failure.json`); v0.2.9 added the Benchmark C browser journey and active remote protection; v0.3.0 adds real OSV/REUSE receipts.
- Execution method: **多子代理並行協作** — A1 (product/runtime), A2
  (toolchain/governance), A3 (acceptance/oracle) and A4 (source drift) were
  launched concurrently by Main; their disjoint reports are integrated in
  `workstreams/loop-r6/CONSOLIDATED.md`, with Main the sole canonical writer.

## Open gates (not claimed as PASS)

`AMBP/r6/EXTERNAL-GATES.md`: independent blind visual/semantic review;
external oracle anchor; authentic AES FSAR/Mission Gate; external Benchmark C
custodian; paired old/new human art review for Benchmark B; 600-1200s
Benchmark A journey; formal closure of externally gated/partial raw cases
(local 207-case raw records and exact index/gate union rebuilt; 28 external
gate open, 3 external custody open, 3 partial remain open); Owner GDD/provider
triage. (Online OSV/REUSE closed in v0.3.0 by real tool receipts.)

## Boundary

All receipts are local structural evidence only. R6 does not claim formal
product acceptance, external independent evaluation, J5/host attestation, legal
certification, or a release beyond Owner authorization.
