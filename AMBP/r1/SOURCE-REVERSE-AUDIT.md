# AMBP r1 — Source Reverse Audit

## 1. Locked Source Denominator

| Source | SHA-256 | Lines | Bytes |
|---|---|---:|---:|
| `source/APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md` | `12b36b20704e65eb7b1e1871e5c1a75c6723cd92fc8fed42c84ef85af4774e00` | 1,849 | 163,711 |
| `source/APGGE × AES_討論.md` | `ba9408359825954690cc0a637a79bce734cb09ece60138634a3b543e3299bd71` | 7,771 | 386,567 |
| `source/CNPGP_PGF & AVD_重構升級_討論-1.md` | `f726ee473565b0de230094754bf2047472dc1fb5030faf7cfe789d4e38ea802d` | 10,433 | 459,045 |

The files are read-only inputs. `evidence/source/source-inventory.json` binds
the same path, byte count and line count; `scripts/verify_ambp.py` recomputes
all three hashes and fails closed on mismatch.

## 2. Reverse Obligation Closure

| Obligation family | Denominator | Projection / verification | Result |
|---|---:|---|---|
| Owner intents | I01–I16 | `acceptance/intents.tsv`; every intent referenced by ≥1 requirement | CLOSED |
| Active requirements | REQ-APGGE-001–035 | `acceptance/requirements.tsv`; every requirement referenced by ≥1 case | CLOSED |
| Hard Gates | HG01–HG15 | `acceptance/hard-gates.tsv`; exact case gate set | CLOSED |
| Work Packages | WP00–WP23 + WP08a/WP13a (26 rows) | `acceptance/work-packages.tsv`, bundle `dag.tsv`, top-level `DAG.tsv` | CLOSED |
| Programmatic graphics map | PG01–PG60 | `acceptance/pg-capabilities.tsv`; six `AC-PG-*` cases cover all 60 ids | CLOSED |
| Historical Q library | 60 Q rows | `acceptance/legacy-q-routing.tsv`; routed to HG01–HG15 without reusing old PASS | CLOSED |
| Risk register | CR01–CR20 | `acceptance/risk-register.tsv`; root ledger | CLOSED |
| Historical tool index | 305 named rows | `acceptance/historical-tool-index.tsv`; disposition text preserved | CLOSED |
| Curated toolchain | 50 rows | `acceptance/toolchain-coverage.tsv`; owner/state/guard/rollback required | CLOSED |
| Workflow capabilities | 18 rows | `acceptance/workflow-capabilities.tsv`; required workflows named | CLOSED |
| Oracles | O1–O6 | `acceptance/oracles.tsv` | CLOSED |
| RACI roles | 8 roles | `acceptance/owners-raci.tsv` | CLOSED |

“Closed” here is structural reverse closure for AMBP authoring. It does not
claim that the future game cases have executed, nor that external evidence
has reached formal CKRS U1 independence.

## 3. Semantic / Non-lexical Review

- A1 read all 1,849 blueprint lines and extracted I01–I16, WP, HG, PG, T01–T24,
  CR, E01–E12, oracles, benchmarks and tool disposition with physical lines.
- A2 reviewed the full discussion evolution and latest global plan, resolving
  Greenfield, Three/Godot, MiMo/DeepSeek, strict/hybrid, full-vs-slice and A/B/C
  conflicts with line references.
- A3 reviewed the PGF/AVD/RCA source, producing the full PG01–PG60 crosswalk,
  Oracle Semantic Mismatch causal chain, Reference/Target/Golden separation,
  maker/reviewer isolation and dual-LOOP mapping.
- A4 audited AES full-stack reuse, TRC/JIT/RCC/EDL/FSOC/Mission boundaries and
  unattended fail-closed conditions.
- A5 independently produced 42 destructive mutations plus source, rights,
  governance, publication and unattended-acceptance checklists.
- Main reconciled findings into one AMBP, excluded the superseded AES 0.10
  narrative per Owner instruction, recompiled the bundle, and ran structural
  plus mutation verification.

## 4. Unresolved Evidence Boundary

- External technical assertions remain `UNVERIFIED` where two independent
  supports/direct transport were not obtained (CR13/CR16/CR18).
- The discussion and PGF/AVD inputs are historical/operator-fed research, not
  fresh provider measurements for APGGE.
- No GPU, Playwright journey, Greenware/Blender bake, Material Maker bake,
  DeepSeek visual calibration, visual judge or human preference study has
  been executed in this AMBP task; all remain `NOT_RUN` and are owned by their
  future WPs.
