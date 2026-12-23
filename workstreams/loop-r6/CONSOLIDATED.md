# R6 Consolidated Audit Summary

Four parallel read-only lanes audited the released R5 baseline (`5f90fdd`):

| Lane | Report | Verdict | Main weight |
|---|---|---|---|
| A1 | `A1-product-runtime-audit.md` | FAIL-CLOSED | Benchmark B/C, 60-PG, determinism, save invariants, lifecycle |
| A2 | `A2-toolchain-governance-audit.md` | FAIL_CLOSED | AES/CKRS evidence, TRC identity, rights, secret history, CI, optional boundary |
| A3 | `A3-acceptance-oracle-audit.md` | FAIL_CLOSED_FOR_FORMAL_ACCEPTANCE | oracle freeze timing, self-golden, verifier tamper bypass, mutation coverage |
| A4 | `A4-source-drift-audit.md` | REJECT_FULL_SCOPE_SOURCE_DRIFT | original WP/HG/Oracle/60-PG/A-B-C scope drift and unauthorized downgrades |

Main accepted the lanes' evidence-backed findings and converted them into
`AMBP/r6/FINDINGS.tsv`. The R6 remediation loop fixed the locally-fixable code
and evidence defects (true 60-object PG runtime consumption, engine determinism,
save invariants, camera resize, sealed rest action, secret history scan, R6
raw-recompute oracle, Benchmark C key/spec removal, Benchmark A instrumentation)
and kept all remaining source/owner/external gaps explicit in `AMBP/r6/`.

No local R6 receipt is represented as formal AES Mission acceptance, independent
blind visual acceptance, external Benchmark C custody, or legal certification.
