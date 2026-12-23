# R58 CURRENT STATE — APGGE v0.3.0 / R6 HANDOFF

> 本檔是產品 RCA 的證據附錄；主 RCA 見
> `deliverables/APGGE-R58-ART-PLAYABILITY-RCA.md`。不要以本檔的 evidence/audit
> 細節取代美術與玩法的產品結論。

## Baseline

- Product tag: `v0.3.0` at release commit `d815803fbdefef80da62ef976fc018e65bd138a2`.
- Workspace HEAD at audit: `6e95cea` (readback/closeout docs after release).
- Claim ceiling: `TEST_ENV_ONLY / STRUCTURAL_PASS_ONLY`.
- Control-plane readback: AES `1.0.0` / AMBP `2026.12.23-r14` source candidate
  tree (dirty, not tagged/activated; plugin-dist runtime remains 0.11.0),
  CKRS `0.7.0` candidate plugin-dist tree
  `4da41ade1fded274b1a0486b0e331278256cd9f3d360d1b74e11ca7688faed39`.
- APGGE docs still declare AES `0.11.0` / CKRS `0.6.0`; migration is an R58
  Owner-controlled task, not a claim made by this audit.
- Exact subject snapshot: `evidence/loop/r58/baseline/SUBJECT-SNAPSHOT.json`;
  tool identity and dirty-state lock: `evidence/loop/r58/toolchain/TOOLCHAIN-LOCK.json`.
- CKRS `evidence-verify` executed and returned `LIMITED`; both material claims
  are `INSUFFICIENT` because the Owner planning corpus is one origin
  (`evidence/loop/r58/ckrs-run/evidence/evidence-result.json`). Report-audit is
  a coverage heuristic, not semantic truth.

## v0.3.0 / R6 truth

v0.3.0 is a real local rights/evidence release over R6. It adds actual
OSV-Scanner 2.8.0 online output and actual REUSE 6.3.0 output, and carries R6
fixes for PG runtime consumers, determinism, save invariants, lifecycle,
Benchmark B gameplay/save parity, Benchmark C local route, QA mutator gating,
canonical-LF evidence index, CI and remote branch protection.

Experiments rerun in this session:

- `npm run test:unit`: 44/44 passed.
- `tsc --noEmit`: exit 0.
- `python -B scripts/verify_r6.py`: 106/106 `STRUCTURAL_PASS_ONLY`.
- `python -B scripts/verify_claims.py`: `PASS_LOCAL` consistency lint.
- `python -B scripts/verify_rights.py`: OSV 95 packages / 0 vulnerabilities,
  REUSE 6.3.0 1067/1067 licensed files, structural not legal certification.

## What remains materially unfinished

1. M1 professional art scene is not achieved; runtime art remains Three.js
   primitive/Canvas-based. The 13 GLBs contain 1 mesh / 1 material / 0 texture /
   0 animation / 0 skin each; actual container triangle count is 17,704 while
   `ASSET-MANIFEST.json` says 13,868 and records the 3,836-triangle Blender
   tower as 0. No qualified external art-production consumption is recorded.
2. Benchmark A is a 31.08s `journey_seconds` success route plus a 25.36s
   failure/retry/save wall-time route (raw timestamps; CLOSEOUT's historical
   31.85s summary is a prior/different measurement)
   route, not the planned 600–1200s complete game.
3. Benchmark B has local gameplay/save parity (40/40 WF cases, two profile
   scene boots) but no paired old/new blind art acceptance.
4. Benchmark C is honestly `sealed=false`; external custodian/unseen package
   is absent.
5. 60/60 PG consumers are real live objects, but `createPgRuntimeWorld` places
   them in a 10x6 showcase grid; several Material/Production entries are
   proxies or diag grids, not shipped game production features.
6. Visual oracle is a local raw-PNG metric self-check; Reference/Target/Golden
   images and an independent calibrated visual/semantic judge are absent.
7. `raw/` contains 207 **disposition records**, not 207 case-specific raw
   execution artifacts: 173 local passes share three summary files and all 207
   records reference only ten unique files overall.
8. `verify_r6.py` is fail-closed for selected digests, but still trusts summary
   fields for A/B/C/visual outcomes and does not reject all coherent tampering
   or raw-status upgrades.
9. R5 canonical `AMBP/acceptance/*.tsv` still contains blanket `PASS_LOCAL`
   and `OPTIONAL_NONBLOCKING` rows in conflict with the R6 overlay.
10. APGGE's control/instruction docs still use AES 0.11.0/CKRS 0.6.0 and do not
   reflect the newly verified AES 1.0.0/CKRS 0.7.0 toolchain.
11. The AES 1.0.0/r14 source candidate has no r14 toolchain registry, its own
    loop audit is `FAIL_CLOSED`, and its packaged runtime still reports 0.11.0.
    R58 therefore records it as `AES source readback only`, not as a fully
    activated AES full-stack mission.

## Verdict

R6/v0.3.0 is a credible **local prototype / research handoff**, not a completed
APGGE product. The next session must stop release/evidence polishing and
rescue one art-and-gameplay vertical slice under a real stop gate.
