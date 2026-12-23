# AMBP R4 — Drift and Coverage Audit

## Repaired drift

| Drift | R4 disposition |
|---|---|
| Generator emitted 50 tools and old CTL-05 while canonical had 60 | Generator now embeds the 60-row tool table and passes isolated rebuild parity with 0 changed files |
| AES profile default CKRS 0.7.0 vs declared 0.6.0 pin | `CTL-05` explicitly records `EXPLICIT_0_6_0_VERIFIED_DEFAULT_PROFILE_0_7_0_DRIFT_HOLD`; 0.7.0 is quarantined from APGGE verification |
| Compiler 0.5.0 skill vs pa-ases 0.1.0 executable | `CTL-03` separates skill contract and executable runtime; real compile/bundle-info evidence is retained |
| FDE 0.4.0 tree/execution unverified | `CTL-04` records `MOUNTED_TREE_UNVERIFIED_DEFERRED_EXECUTION` |
| `AMBP/README.md` and PACKs still described r1 | Canonical README/GOAL/PACKs/Promotion updated to R4; historical r1/r2/r3 retained |
| R3 findings existed only as research | 28 findings mapped into normative `r4-obligations.tsv` and exact cases |
| Stage/score could obscure final scope | `stage-convergence.tsv` enforces full scope all stages and rejects partial scope claims |
| Toolchain did not cover all source-named candidates | 60 rows include EXTRA-01..10; 12 key tools have per-tool TRC rows |
| Manifest text CRLF/LF drift | `build_manifest.py` normalizes text to LF (`text_lf_binary_raw`) and checks file_count/total_bytes |
| Secret scanner missing deny-file was silently skipped | Missing/invalid `--deny-file` now exits 2 with `DENY_FILE_UNAVAILABLE`; coverage metadata is recorded |

## Coverage boundary

All acceptance cases remain `NOT_RUN`. The audit confirms that the upgraded
AMBP covers all identified issues and obligations; it does not claim those
downstream product obligations have already been implemented or accepted.
