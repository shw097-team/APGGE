# APGGE R58 Consolidated Audit

> **主交付：** `deliverables/APGGE-R58-ART-PLAYABILITY-RCA.md`。本檔保留
> A1–A5 交叉審查與治理事實，作為產品 RCA 的證據支撐，不將 audit 當成產品成果。

## Scope and method

Five read-only audit/research lanes were launched concurrently by Main:

- A1 product/runtime/art/gameplay
- A2 intent/design/requirements
- A3 AES/AES-CKRS/control-plane/toolchain
- A4 acceptance/oracle/benchmark/evidence
- A5 2026-11-01+ external research

Main is the single writer of this consolidation, `R58-CURRENT-STATE.md`,
`R58-GAP-LEDGER.tsv`, `R58-ACCEPTANCE-CONTRACT.json`, and
`deliverables/APGGE-R58-FULLSTACK-REMEDY.md`. Child lanes wrote only their
disjoint reports under `workstreams/loop-r58/`.

## Common verdict

`LOCAL_REMEDIATION_REAL / FORMAL_FULL_SCOPE_NOT_ACCEPTED / ORIGINAL_PRODUCT_INTENT_OPEN`

R6/v0.3.0 fixed real local defects and made the evidence boundary more honest,
but did not achieve M1 professional art, complete gameplay, Benchmark A/B/C
original purposes, independent review, or authentic AES Mission acceptance.

## Cross-lane findings

1. **Art truth:** runtime depends on Three.js only; 13 GLBs are each one mesh,
   one material, zero texture, zero animation and zero skin. Container parsing
   finds 17,704 triangles versus 13,868 in `ASSET-MANIFEST.json`; the
   3,836-triangle Blender tower is recorded as 0. M1 is not achieved.
2. **PG truth:** 60/60 live objects is real, but the world is a fixed 10x6
   display grid; several Material/Production PG items are recipe/showcase
   proxies or diagnostics, not shipped game-production features.
3. **Gameplay truth:** Benchmark A is 31.08s `journey_seconds` success plus
   25.36s failure/retry/save wall time (CLOSEOUT 31.85s is a historical
   summary), not 600-1200s; B is real 40/40 legacy state parity but only palette
   changes across 26-mesh arena, not an art remake; C is local `sealed=false`
   (10.70s, turn 12/26), not external unseen custody.
4. **Evidence truth:** 207 `raw` records are disposition records. 173 local
   passes share three summary files; all 207 records reference only ten unique
   files. `verify_r6.py` is fail-closed for selected digests/summary fields, not
   a full raw recomputation/replay verifier.
5. **Canonical truth:** R5 `AMBP/acceptance` still has blanket 207/207,
   57/57 and 15/15 `PASS_LOCAL`, plus conflicting `OPTIONAL_NONBLOCKING` rows,
   while the R6 overlay says many gates are open. Single current truth has not
   been migrated.
6. **Intent truth:** A2 reconstructed 26 Owner/planning atoms and ten
   un-CR'd scope or semantic downgrades. The plan did not forget external tools
   or M1 stop-loss; execution substituted adapter-first and local evidence for
   them.
7. **Control-plane truth:** APGGE still pins AES 0.11/CKRS 0.6. AES 1.0.0/r14
   source is a dirty candidate without r14 registry and with its own loop
   FAIL_CLOSED; plugin-dist runtime still reports 0.11.0. CKRS 0.7.0 is a
   candidate plugin-dist tree on a v0.6.0 commit. R58 records these as local
   candidate readback, validates its GOAL-CARD as `PORTABLE_GOAL`, and does not
   claim AES activation.
8. **External truth:** 2026-11-01+ research consistently separates code
   correctness, asset/visual quality, and playability; iterative visual/playtest
   feedback matters, but still does not make tools a substitute for Owner
   rights, a hard M1 gate, and real external acceptance.
9. **A5 detail:** Playfulness as Feedback, 3D GameDev Arena, PlayCompass,
   3AGameFactory-GameBench, GameEvoBench, GameAnything, GameCrafter and
   Coding4Games all support real playtest/visual-feedback loops and separate
   functional/asset/gameplay axes. 2026-11+ GitHub tools
   (`threejs-generator`, `three-js-asset-studio`, `ts23d`,
   `Godot-AI-GameDev-Framework`, `game-asset-engineering-toolkit`,
   `mcp-game-asset-forge`, `AssetForge`, `PCG-AI`, `easy-props`) are
   candidates only; no snippet proved maturity, license or reproducible heat.
10. **Evidence-axis boundary:** CKRS `evidence-verify` was run and returned
    `LIMITED` with both material claims `INSUFFICIENT` because the Owner
    planning corpus is a single origin. This is an accepted limitation, not a
    semantic-verification PASS.

## Required main disposition

1. Accept v0.3.0 only as credible local prototype/research handoff.
2. Run no new evidence-only product release before R58-0 Owner decision gate and
   M1 art vertical slice.
3. Make only one art/gameplay vertical slice; no 60-PG blanket expansion.
4. Migrate canonical truth and raw-evidence semantics before claiming gates.
5. Close AES/CKRS release identity and activation boundary before calling the
   next implementation "AES full-stack activated".
