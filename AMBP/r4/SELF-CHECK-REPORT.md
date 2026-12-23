# AMBP R4 — Self-Check Report

> Revision: `2026.12.23-r4-apgge-ambp`  
> Claim ceiling: `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`;
> `host_authenticity_verified=false`; `can_accept_mission=false`.

## Canonical set

- Requirements: 43 (`REQ-APGGE-001..043`).
- Exact acceptance cases: 165, all `NOT_RUN`.
- R3 remediation obligations: 28 (`R3-F01..F28`), each mapped to one
  `AC-R3-Fxx` exact case.
- Stage convergence rows: 7 (`M0..M5`, `FINAL`); all
  `full_scope_required=true`, `allowed_partial_scope_claim=false`.
- Hard Gates: 15 (`HG01..HG15`), each reinforced in
  `r4-gate-reinforcement.tsv`.
- Work Packages: 26 rows (24 WPs + WP08a/WP13a).
- PG capability coverage rows: 60, each `REQUIRED_TRIAGE_REQUIRED`.
- Toolchain rows: 60 (including EXTRA-01..10); workflow rows: 19; risks: 25.
- Receipt contracts: 6; per-tool TRC rows: 12.

## Executed verification

| Check | Result |
|---|---|
| Source extraction | 60 PG / 60 legacy Q / 305 historical tools / 15 HG / 26 WP / 25 risks |
| Canonical generator rebuild parity | `GENERATOR_PARITY_PASS`: 26 generated files, 0 changed, identical digest |
| Real compiler `pa_ases compile` | exit 0; revision `2026.12.23-r4-apgge-ambp`, `scope_state=OPEN` |
| `pa_ases bundle-info` | exit 0; bundle digest `21b88a52bdb0e6b6fa5217da630849f2c36403fbeaf70045f7e34a55bb49d882` |
| `scripts/verify_ambp.py` | `STRUCTURAL_PASS_ONLY`, 1,687/1,687 checks, 0 errors, `can_accept_mission=false` |
| `scripts/test_mutations.py` | `70/70` rejected with expected reason, 0 unexpected pass, 0 reason mismatch |
| Concurrent mutation isolation | structural 70/70 and product 5/5 both pass in parallel; no repo-local temp race |
| `scripts/test_product_mutations.py` | `5/5` rejected with expected reason |
| Product build | exit 0; chunk >500KB warning remains a tracked performance obligation |
| Unit tests | 5 files / 26 tests passed |
| Chrome E2E | 68 assertions / 9 screenshots / 3 `won` / 0 page or console errors; SwiftShader smoke only |
| Claims lint | `PASS_LOCAL` (does not perform formal semantic review) |
| Rights lint | local structural pass with Owner-license HOLD; not HG07 |
| Secret scan | CLEAN on current text candidates; deny-file test reveals `deny_file_used=true`; missing deny-file returns exit 2 `DENY_FILE_UNAVAILABLE` |

## Non-claims

R4 self-check proves the upgraded AMBP contract is machine-consistent and
reproducible. It does not prove any game product acceptance, Benchmark A/B/C
completion, target-GPU performance, visual quality, rights/license
qualification, host attestation or AES Mission acceptance.
