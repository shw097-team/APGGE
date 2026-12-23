# CLOSEOUT — APGGE 0.3.0 R6 Full-Stack Audit & Remediation

Date: 2026-12-23
Repository: `https://github.com/shw097-team/APGGE`
Workspace: `C:\Projects\Agent_Workspace\APGGE_Workspace`
Product: **APGGE 0.3.0** (R6 hardening over APGGE 0.2.0 / AMBP
`2026.12.23-r5-apgge-ambp`)
Prior immutable releases: `v0.2.0`, `v0.1.1`, `v0.1.0`, and all published
`v0.2.1`-`v0.3.0` iteration tags/releases/assets

## Session result

This session started from the R5 handoff and both APGGE x AES assessment/
acceptance reports, executed **多子代理並行協作** by launching four parallel
read-only audit lanes concurrently (A1 product runtime, A2 toolchain/governance,
A3 oracle/evidence, A4 source drift), then had Main integrate and repair
locally-fixable gaps while recording remaining Owner/external gates.

R6 conclusion: R5's full-scope/formal acceptance claim was **not supported**.
R6 fixes local code/evidence defects and reports the remaining gates honestly;
it does not claim formal AES Mission acceptance, independent blind visual
acceptance, external Benchmark C custody or external paired human art review.
R6 also rebuilt Benchmark B as a Godot 4.8 legacy-parity implementation with
40/40 WF contract cases for both procedural art profiles.

## R6 local verification snapshot

- Build PASS; unit tests **44 passed / 8 files**; E2E **68 assertions / 9
  screenshots** (SwiftShader smoke).
- R6 PG runtime evidence: **60/60** live world objects, 10 per group, zero
  anchor-only (generated from actual TS through Vite SSR).
- R6 hardware capture: GTX 1080 ANGLE/D3D11 WebGL2; 74/74 local structural
  visual self-checks; independent visual acceptance false.
- R6 Benchmark A: real-keyboard 15-waypoint journey, won + keyboard restart,
  instrumented mutator audit all zero (31.85s; duration gap remains open).
- Benchmark B legacy parity: Godot 4.8 `LegacyState` 40/40 WF cases + scene
  boot for painted-frontier and inked-myth; old/new human paired art review
  remains external.
- Benchmark C audit: `LOCAL_SIMULATION_ONLY_NOT_SEALED_ACCEPTANCE`; tracked key
  removed/quarantined; builder requires external custodian inputs; 5 Sealed
  unit tests pass; real-keyboard production browser journey wins turn 12/26
  (4 shards, 3 relays, hazard -8 then X rest +4 x2 → stability 100, HUD
  save/restart/load, R replay, 47 key events, 0 production mutators/errors)
  while `sealed=false` and external custody remains open.
- Product mutations **8/8** rejected; R5 structural gate remains historical;
  R6 verifier result in `evidence/loop/r6/verify-r6.json`.
- Secret scan with history + deny-file input: CLEAN; SBOM/assets regenerated
  for v0.2.9; claims/rights lints pass local structural checks.
- v0.2.7 Linux CI failure RCA (R6-R1): `EVIDENCE-INDEX.tsv` hashed CRLF
  working-tree bytes; builder and verifier now hash canonical LF bytes and the
  index was rebuilt (207 cases / 57 requirements). v0.2.7 tag/release is
  preserved immutable with failed CI recorded; v0.2.8 was the replacement
  release and must pass Linux CI before closeout readback is final.
- v0.2.9 local gap closure: Benchmark C real-keyboard browser journey evidence
  `evidence/loop/r6/benchmark-c-browser-journey.json`; R6 verifier extended to
  **102/102** checks; remote `main` branch protection enabled (required verify
  + aggregate CI checks, strict, no force-push/deletion, admin bypass kept).
- v0.3.0 real rights receipts: OSV-Scanner 2.8.0 online lookup of
  `package-lock.json` scanned 95 packages with 0 vulnerable packages (exit 0);
  REUSE 6.3.0 lint exits 0 compliant=true with copyright/licensing info on
  every scanned file (`REUSE.toml`, `LICENSES/MIT.txt`,
  `LICENSES/LicenseRef-Owner-Controlled-Input.txt`); R6 verifier extended to
  **106/106** checks; raw outputs and digests under `evidence/loop/r6/`.

## Remaining gaps

`AMBP/r6/EXTERNAL-GATES.md` is authoritative. Highlights: independent blind
visual/semantic review; external oracle anchor; authentic AES FSAR/Mission
Gate; external Benchmark C custodian; paired old/new human art review for
Benchmark B; 600-1200s Benchmark A complete journey; formal closure of
externally gated/partial raw cases (local 207-case evidence and exact gate
union/index are rebuilt and digest-bound); Owner GDD/provider triage. (Online
OSV/REUSE is closed in v0.3.0 by real tool receipts; remote branch protection
is active; Benchmark C local browser route is closed while external custody
remains open.)

## Boundary

All local receipts are `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`;
`formal_qualification=false`, `host_authenticity_verified=false`,
`can_accept_mission=false`. Prior tags/releases/assets remain immutable.

## Remote release readback

- Current release: **v0.3.0**; release commit
  `d815803fbdefef80da62ef976fc018e65bd138a2`; GitHub Release id `494801755`
  at `https://github.com/shw097-team/APGGE/releases/tag/v0.3.0`.
- Assets uploaded and SHA-256 matched local deliverables
  (`assets_match_local_sha256=true`): `apgge-0.3.0-web.zip`,
  `apgge-0.3.0-source.zip`, `apgge-0.3.0-evidence.zip`, `SHA256SUMS.txt`.
- CI on release commit: runs `51368904032` and `51368909250` both success.
- Historical `v0.2.6` was the last earlier green release; `v0.2.7` remains
  immutable with its failed Linux CI recorded at
  `evidence/release/v0.2.7/ci-failure.json`; `v0.2.8` remains green/immutable
  at release id `494734000`; `v0.2.9` remains green/immutable at release id
  `494770063`; `v0.3.0` is the current release.
- Branch protection is active (`protection_enabled=true`): required verify +
  aggregate checks, strict, force-push/deletion disabled, admin bypass kept.
- Readback evidence: `evidence/loop/r6/remote-readback.json`,
  `evidence/release/v0.3.0/readback.json`,
  `evidence/release/v0.3.0/github-release.json`,
  `evidence/release/v0.3.0/assets-readback.json`.

## Promotion, hygiene and continuation notes

- All approved session output is promoted to canonical `main` and local
  `APGGE_Workspace`; release tag `v0.3.0` and assets are pushed/read back, CI
  on release commit and closeout main is green. No approved artifact remains
  only in a candidate/discard layer.
- Intentionally non-promoted: `evidence/loop/r6/candidate-captures/`
  (candidate-only captures, not independent acceptance), quarantined Benchmark
  C custodian material outside repo, and historical superseded audit files
  retained for provenance. Temporary OSV/REUSE diagnostics were removed.
- Uncommitted external edit to `APGGE_0.2.5_一鍵啟動.html` is intentionally
  preserved in the working tree (not committed/released).
- New-session start: read `HANDOFF.md`, `AMBP/r6/EXTERNAL-GATES.md`,
  `AMBP/r6/FINDINGS.tsv`, `AMBP/r6/R6-AUDIT-RCA.md`, and
  `evidence/loop/r6/verify-r6.json`; remaining work is the listed
  Owner/external gates, not hidden local PASS claims. Claim boundary stays
  `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`, `formal_qualification=false`,
  `host_authenticity_verified=false`, `can_accept_mission=false`.
