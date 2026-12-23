# AMBP R4 — Full-Scope Upgrade Overlay

R4 revision: `2026.12.23-r4-apgge-ambp`

This directory holds the self-check, migration, toolchain-governance and
promotion record for the upgraded full-scope AMBP. Historical `r1`, `r2` and
`r3` directories remain intact.

| File | Purpose |
|---|---|
| `MIGRATION-FROM-R3.md` | Maps R3 findings to R4 requirements, cases, gates and tables |
| `OWNER-AUTHORITY-PROMOTION.json` | Owner pre-authorization and R4 main+executable promotion boundary |
| `SELF-CHECK-REPORT.md` | Structural self-check, compile and regression results |
| `SOURCE-REVERSE-AUDIT.md` | Source-to-requirement/case reverse coverage and hash lock |
| `DRIFT-AND-COVERAGE-AUDIT.md` | Toolchain/version/generator/document drift disposition |
| `TOOLCHAIN-GOVERNANCE-AUDIT.md` | Provider truth, CKRS/compiler boundary, TRC and rights |
| `FEASIBILITY-AND-AUTOMATION-AUDIT.md` | Unattended execution, JIT/HARNESS/LOOP/DAG and stop boundaries |
| `CONFLICTS-AND-BLOCKERS.md` | Conflicts, holds, blockers and residual decisions |
| `ACCEPTANCE-REPORT.md` | R4 AMBP promotion acceptance (contract-level, not product acceptance) |

All local checks remain `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`;
`host_authenticity_verified=false`; `can_accept_mission=false`.
