# AMBP R4 — Conflicts and Blockers

## Resolved in AMBP contract

- Full-scope final obligation vs staged execution: resolved by `stage-convergence.tsv`; all stages keep full scope, FINAL covers all 26 WP IDs.
- R3 research vs canonical requirements: resolved by REQ-APGGE-036..043 and 28 `AC-R3-Fxx` exact cases.
- Toolchain generator/canonical drift: resolved by updated generator and parity check.
- Stage/partial-claim ambiguity: forbidden by `allowed_partial_scope_claim=false` and `AC-STAGE-FINAL`.

## Remaining blockers / holds

| ID | Blocker | Required next evidence |
|---|---|---|
| H-R4-01 | Owner license and formal rights | Owner decision, license texts, dependency/asset exact-set, legal review |
| H-R4-02 | OSV/REUSE qualification | Authentic OSV and REUSE outputs, disposition for unknown licenses |
| H-R4-03 | External provider qualification | Greenware/Blender/Material Maker/LYGIA/DeepSeek/Godot probe/consume/rollback receipts |
| H-R4-04 | Benchmark B authorization and remake | Owner rights scope, Godot legacy baseline, paired old/new art review |
| H-R4-05 | Benchmark C external sealed holdout | Independent custodian freeze-before-reveal, sealed harness, no leakage |
| H-R4-06 | Target GPU performance | Owner profile and p50/p95/p99, cold/hot, memory, crash evidence |
| H-R4-07 | Authentic AES FSAR/Mission/LKG | Trusted runner, same-digest binding, authentic acceptance receipt and rollback test |
| H-R4-08 | CI protection and release immutability | Raw ruleset/branch protection/required checks readback and immutable release setting if authorized |
| H-R4-09 | CKRS binding reconciliation | Owner/AES decision to align profile default, product pin and docs |

No blocker is converted to N/A by R4. R4 promotion makes the plan executable;
the affected downstream work remains `HOLD` until evidence exists.
