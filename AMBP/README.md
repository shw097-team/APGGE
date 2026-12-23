# APGGE AMBP

`APGGE` mission revision: `2026.12.23-r4-apgge-ambp`

Canonical status: **`MAIN_PRIMARY_EXECUTABLE_CONSTRUCTION`** — promoted under
the Owner's pre-authorization after R4 adversarial self-check. This promotes
the AMBP construction contract only; it is not game product acceptance, AES
Mission acceptance, host attestation or authorization to move release tags.

## Canonical Files

| Path | Role |
|---|---|
| `MASTER-BLUEPRINT.md` | Full-scope human + agent master blueprint authority |
| `GOAL.md` | Mission goal, full-scope finality, stop conditions and boundary |
| `sources.json` | R4 inputs consumed by the mounted Blueprint Compiler contract |
| `blueprint/01..04` | Four domain PACK documents |
| `bundle/` | Compiled R4 digest-bound bundle; do not hand-edit digests |
| `acceptance/` | 43 requirements, 165 exact cases, 28 R3 obligations, 7 stage rows, 15 gate reinforcements, receipts, TRC, toolchain and source tables |
| `contracts/` | JSON Schema 2020-12 domain contracts |
| `openspec/` | Single behavioral specification and build change |
| `r1/` | Frozen original construction baseline |
| `r2/` | Historical post-v0.1.1 truth reconciliation |
| `r3/` | Historical deep RCA findings and remediation research |
| `r4/` | Current R4 self-check, migration, toolchain governance and promotion record |
| `HANDOFF-R4.md` | Fresh-session entry for the promoted R4 AMBP |

## R4 Upgrade Contract

- Base: previous R1 bundle digest
  `dbaaca94bb25715f06743ec4b27a254375dc3eab26deb426e9d367610dedc5f0`.
- R4 adds REQ-APGGE-036..043, one exact case for every R3 finding
  (`AC-R3-F01..F28`), request-level cases for the new requirements, and
  `AC-STAGE-M0..M5` / `AC-STAGE-FINAL` convergence cases.
- Stages M0–M5 are execution order only. They never remove remaining scope or
  authorize final acceptance. `AC-STAGE-FINAL` requires the complete mandatory
  union of all 26 WP rows, 60 PG triage obligations, A/B/C benchmarks,
  HG01–HG15 and formal evidence.
- Blueprint Compiler `0.5.0` skill contract is mounted; the local executable
  remains `pa-ases 0.1.0`, compiled and recorded without claiming a 0.5.0
  executable runtime exists.
- CKRS `0.6.0` is used only through an explicit research binding; the AES
  profile default `0.7.0` drift is disclosed in `CTL-05` and remains HOLD
  until Owner/AES authority reconciles it.

## Compiler Boundary

The R4 bundle is compiled with the actual local `pa-ases 0.1.0` compiler under
the mounted Blueprint Compiler `0.5.0` skill contract, then validated with
`pa_ases compile` and `bundle-info`. The compiler emits four PACKs, `dag.tsv`,
`discovery.json` and `bundle.json`; exact member hashes and digests are
machine-verifiable.

All local receipts remain `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`;
`host_authenticity_verified=false`; `can_accept_mission=false`.
