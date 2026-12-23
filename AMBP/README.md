# APGGE AMBP R5

Revision: `2026.12.23-r5-apgge-ambp`  
Promotion: `MAIN_PRIMARY_EXECUTABLE_CONSTRUCTION` (local full-scope implementation contract + evidence; not formal product acceptance or AES Mission acceptance)

## Current canonical files
- `AMBP/sources.json` — R5 compiler input (base R4 bundle `21b88a52...d882`; revision `2026.12.23-r5-apgge-ambp`)
- `AMBP/bundle/` — R5 compiled bundle from real local PA-ASES compiler (Compiler 0.5.0 skill contract + pa-ases 0.1.0 runtime)
- `AMBP/acceptance/` — 57 requirements, 207 exact cases (`PASS_LOCAL`), 28 R5 closure obligations (`CLOSED_LOCAL`), 60 PG rows (`CONSUMED`), 63 tools, 19 TRC rows, 7 receipt contracts, 6 optional nonblocking items
- `AMBP/r5/` — R5 owner authorization, promotion, self-check, closure report, evidence index
- `AMBP/r4/` — archived R4 acceptance tables, compiled bundle, sources and archive manifest (immutable)
- `AMBP/HANDOFF-R5.md` — fresh-session handoff
- `evidence/loop/r5/` — all R5 raw/generated evidence (pg-consumption, procedural-assets, benchmark-a/b/c, gpu-profile, visual-oracle, toolchain-probes, rights, closure receipts, compile/bundle info, verify/mutations)

## Boundary
Local results are `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`; `formal_qualification=false`, `host_authenticity_verified=false`, `can_accept_mission=false`. External independent evaluation, J5/host signature, legal opinion, ruleset administration, store submission and online OSV lookup are OPTIONAL_NONBLOCKING only and never claimed PASS. v0.1.0/v0.1.1 tags and release assets are unchanged.

## Product Release v0.2.0

Owner-authorized APGGE **0.2.0** release (tag `v0.2.0`, `MAIN_PRIMARY_RELEASED_V0_2_0`) packages the R5 full-scope local implementation and evidence. Prior releases `v0.1.0` and `v0.1.1` remain immutable. See `RELEASE-v0.2.0.md` and `evidence/release/v0.2.0/`.
