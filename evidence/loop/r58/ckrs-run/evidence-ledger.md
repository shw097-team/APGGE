# R58 Evidence Ledger

All entries are local/session evidence or explicitly labeled operator-fed
external search. They do not constitute external acceptance.

| ID | Evidence | Type | Claim supported | Limitation |
|---|---|---|---|---|
| E01 | `evidence/loop/r58/toolchain/aes-1.0.0-version.json` | local CLI raw | AES source readback is 1.0.0 / r14 | source candidate is dirty; not released/activated |
| E02 | `evidence/loop/r58/toolchain/aes-1.0.0-doctor.json` | local CLI raw | CKRS live binding VERIFIED_READBACK; v1 live bindings PASS | doctor is structural, not Mission acceptance |
| E03 | `evidence/loop/r58/toolchain/ckrs-0.7.0-version.json` | local CLI raw | CKRS 0.7.0 plugin tree hash | candidate plugin tree, not committed/tagged release |
| E04 | `evidence/loop/r58/toolchain/TOOLCHAIN-LOCK.json` | session manifest | exact AES/CKRS commit, dirty and release states | no external attestation |
| E05 | `evidence/loop/r58/baseline/SUBJECT-SNAPSHOT.json` | session manifest | exact APGGE HEAD, tag commit, dirty state and key hashes | R58 files are untracked session outputs |
| E06 | `workstreams/loop-r58/evidence/baseline-unit.txt` | executed test raw | 44/44 unit tests pass | unit/functional coverage only |
| E07 | `workstreams/loop-r58/evidence/baseline-verify-r6.json` | executed verifier raw | R6 verifier 106/106 STRUCTURAL_PASS_ONLY | selected digest/summary fail-closed only |
| E08 | `workstreams/loop-r58/evidence/baseline-verify-claims.txt` | executed lint raw | claims consistency PASS_LOCAL | local lint only |
| E09 | `workstreams/loop-r58/evidence/baseline-verify-rights.txt` | executed rights raw | OSV 95 packages/0 vulnerable; REUSE 1067/1067 | point-in-time local receipt, not legal opinion |
| E10 | `workstreams/loop-r58/A1-product-art-gameplay-audit.md` | lane report | GLB 17,704 triangles; 60 PG sample grid; A 31.08s; B palette-only; C local fixture | read-only audit |
| E11 | `workstreams/loop-r58/A2-intent-requirements-reconstruction.md` | lane report | 26 Owner atoms; 10 scope/semantic changes | key-path reading; not full line-by-line semantic proof |
| E12 | `workstreams/loop-r58/A3-control-plane-toolchain-audit.md` | lane report | AES r14/ CKRS 0.7 release boundary gaps; GOAL_CARD initially invalid; harness declared only at snapshot | Main subsequently validated GoalCard and added snapshot lock |
| E13 | `workstreams/loop-r58/A4-acceptance-evidence-audit.md` | lane report | 207 records share 10 files; 173 passes share 3 summaries; canonical tables still all PASS | local recomputation of current files |
| E14 | `source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md` | Owner planning source | intent, M1 stop-loss, hard gates, benchmark goals | historical/proposed norm; not executed evidence |
| E15 | `source/APGGE × AES_討論.md` | Owner/assistant discussion | External-First stack, tool routes, 3-layer benchmarks | assistant proposals distinguished from Owner |
| E16 | `source/CNPGP_PGF & AVD_重構升級_討論-1.md` | Owner/assistant discussion | Code-Native != Code-Only; PGF technical priority; Art Vertical Slice; Visual Target Contract | historical RCA, not new test |
| E17 | `RELEASE-v0.3.0.md`, `HANDOFF.md`, `AMBP/r6/*` | current repo truth | v0.3.0 OSV/REUSE and R6 repair/open gates | local claims with explicit boundary |

## External research handling

External 2026-11-01+ results are operator-fed search summaries and public
URLs. They are `SUPPORT`, not `DIRECT_U1_GET` and not independent VERIFIED
support. Details and limitations live in
`workstreams/loop-r58/A5-external-research-2026-11plus.md` and in
`research-report.md`.
