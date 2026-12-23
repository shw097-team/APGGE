# APGGE LOOP R2 — Results

## Control

- Goal: `APGGE-LOOP-R2`, single Owner user, single Main canonical writer.
- Lanes: A6 source/AMBP, A7 product/acceptance, A8 toolchain/governance —
  disjoint writes only under `workstreams/loop-r2/`.
- JIT routing: AES governance, CKRS source audit, blueprint contract audit,
  native product QA and TRC audit invoked; physical GPU, external providers
  and formal J5 are BLOCKED/NOT_TRIGGERED and not counted as PASS.

## Findings integrated

- A6: 10 findings (source reverse/AMBP drift, PG proxy, B/C substitution,
  missing named tools, discovery refs, generic AC-T templates).
- A7: 24 findings (dead HUD replay/restart, PG non-consumption, debug-driven
  E2E, unexecuted Oracles/HG, requirement drift, missing rights/GDD/art,
  performance claim, save validation, feedback/determinism/accessibility/CI).
- A8: 16 findings (TRC truth, tool overclaim, secret-scan suffix gap,
  license/release conflict, dual plugin versions, Node/Chrome drift, manifest
  drift, workflow receipts, missing environment evidence, verifier blind spots).

All 50 findings were dispositioned into repairs, truthful status projections
or explicit residual holds in `AMBP/r2/RESIDUAL-HOLDS.md`.

## Repairs

- HUD restart/Play Again dispatch fixed and E2E-tested in all three prototypes.
- Breakwater/Windforge deserializers deep-validated; negative unit tests added.
- Breakwater save v2 preserves exact collected-cell visuals; Holdout capture and
  Windforge pulse feedback only fire on state change.
- Seeded RNG replaces `Math.random()` in game-world setup.
- E2E uses real keyboard/HUD paths for core actions, mute, restart and replay.
- Claims corrected; 60 PG marked `NOT_CONSUMED`; B/C benchmark labels removed.
- Toolchain rows corrected/expanded; SBOM/notices/asset manifest/GDD/Art
  Direction/oracle NOT_FROZEN/environment evidence added.
- R2 verifier checks added; structural mutations extended from 42 to 49.
- Product mutation suite added: 5/5 source mutations rejected by unit tests.

## Regression

Build exit 0; unit 26/26; E2E 68 assertions / 9 screenshots / 0 errors;
AMBP verifier 1,252/1,252; structural mutations 49/49 rejected; product
mutations 5/5 rejected; claims PASS_LOCAL;
rights local structural pass with license HOLD; secret scan CLEAN.
Final counts are re-verified after packaging/manifest and recorded in
`AMBP/r2/SELF-CHECK-REPORT.md`.

## Publication state

- Local commits: `6b50c28`, `39f1c8b`, `b033261` (plus final evidence commit).
- Remote push: succeeded after explicit Owner approval —
  `c756473..b033261 main -> main`.
- Remote readback: `REMOTE_MATCH` at commit
  `b0332615c70e3237594d3b728f04d9a242dc4e71`, 280 remote blobs, bundle
  byte/digest match, manifest byte/digest match; evidence
  `evidence/github/r2-remote-readback.json`.
- Remote CI: run `51208593020` failed on `b033261` because product-layer
  mutation ran before `npm ci`; workflow ordering fixed locally, remote rerun
  pending push approval.
