# APGGE AMBP

`APGGE` mission revision: `2026.12.23-r1-apgge-ambp`

## Canonical Files

| Path | Role |
|---|---|
| `MASTER-BLUEPRINT.md` | Human + agent master blueprint; full-scope authority |
| `GOAL.md` | Mission goal, scope, acceptance, stop conditions |
| `sources.json` | Inputs consumed by PA-ASES Blueprint Compiler 0.5.0 |
| `blueprint/01-intent-outcomes.md` | PACK01 intent/outcomes |
| `blueprint/02-domain-requirements.md` | PACK02 requirements/domain |
| `blueprint/03-architecture-contracts.md` | PACK03 architecture/contracts |
| `blueprint/04-implementation-verification.md` | PACK04 construction/verification |
| `bundle/` | Compiled digest-bound bundle (do not hand-edit digest) |
| `acceptance/` | Exact matrices and extracted source tables |
| `contracts/` | JSON Schema 2020-12 domain contracts |
| `openspec/` | OpenSpec change proposal/design/tasks/spec |
| `r1/` | Self-check, destructive tests, reverse/drift/feasibility review |
| `r2/` | Post-release truthful acceptance reconciliation, status projections, independent internal review lanes, toolchain delta and residual holds |

## Compiler Boundary

The bundle was compiled under the mounted `pa-ases-blueprint-compiler 0.5.0`
skill contract using the available local `pa-ases 0.1.0` compiler runtime
(`AES-PA-ASES/src`) and validated by its `validate_bundle` / `bundle-info` path.
The compiler emits `packs/*`, `dag.tsv` and `discovery.json` as declared
members plus `bundle.json`. The skill prose mentions six files while the
actual 0.5.0 compiler emits a seventh declared `discovery.json`; this observed
contract drift is recorded in `r1/DRIFT-AND-COVERAGE-AUDIT.md` rather than
silently stripping a compiler-generated member.

Structural receipts are `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY` and cannot
replace product implementation evidence or formal AES Mission acceptance.

## Current-state overlay

`r1/` remains the frozen pre-implementation construction baseline. The
post-release current state is in `r2/ACCEPTANCE-RECONCILIATION.md`,
`r2/requirements-status.tsv`, `r2/hard-gates-status.tsv`, `r2/pg-status.tsv`
and `r2/RESIDUAL-HOLDS.md`. R2 does not claim full-scope AMBP acceptance.
