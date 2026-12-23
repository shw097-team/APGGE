# Design: APGGE Domain Layer over AES

## Context

APGGE must produce high-quality original games without building a new graphics
engine, agent framework, scheduler or mission state machine. The architecture
therefore separates:

1. Owner intent and native Codex host capabilities;
2. AES engineering control and evidence authority;
3. APGGE game-domain design, graphics, gameplay, audio/UI, QA and reuse;
4. mature external runtime/asset/QA providers.

## Decisions

- **Stock Web profile:** Three.js + TypeScript + Vite + WebGL2 is the main
  runtime; WebGPU is conditional; ThreeNative is isolated donor candidate.
- **Asset profile:** Greenware is P0 candidate; Blender Geometry Nodes/Python
  bake+GLB is the same-Oracle fallback; no self-built geometry kernel.
- **Material profile:** Material Maker, LYGIA and engine-native PBR/shader are
  used with TRC evidence; one flat scene shader is forbidden.
- **Legacy profile:** Godot only preserves authorized Windforge gameplay in
  Benchmark B; it is not a second concurrent main runtime.
- **Quality:** six Oracles, 15 non-compensatory Hard Gates, blind semantic
  recognition, calibration, negative cases and independent review.
- **Improvement:** LOOP A improves the current game; LOOP B promotes reusable
  recipes/capabilities; both use AES EDL, same Oracle, regression, reconcile
  and LKG.
- **Control:** Main is the sole canonical writer; worker lanes have disjoint
  scopes; reviewer is fresh/read-only; AES Mission Gate is the only final
  acceptance route.

## Risks / Trade-offs

- AES 0.11.0 / r12 is the Owner-selected canonical control-plane baseline;
  WP00 still qualifies actual tools, rights and execution grants.
- Most external providers are candidates, not yet installed or qualified.
- GPU, visual judge calibration, A/B/C games, legal/licensing and protected CI
  controls remain downstream obligations; the AMBP marks them fail-closed.
- Compiler 0.5.0 emits a declared `discovery.json` member beyond the six-file
  prose convention; the repository records this drift rather than tampering
  with compiler output.

## Migration / Repository

APGGE is Greenfield. CNPGP files are read-only and require a per-file
whitelist, license/compatibility verification and actual consumption evidence
before any migration. Historical screenshots and legacy gates are regression
negatives only, not new Golden baselines.

## R4 Design Addendum

- Blueprint Compiler 0.5.0 is a skill contract; local pa-ases 0.1.0 is the actual compiler runtime and must be recorded honestly.
- CKRS 0.6.0 is verified only through explicit research binding; 0.7.0 profile-default drift is quarantined and disclosed.
- `acceptance/stage-convergence.tsv` limits stage completion to sequencing; `AC-STAGE-FINAL` requires the full mandatory union.
- Evidence contracts cover compile bundle, gate run, remote readback, delivery manifest, generator parity and R4 promotion.

## R5 Update

Current revision `2026.12.23-r5-apgge-ambp`: R5 upgrades all requirement/case/closure rows to local implementation evidence, 60/60 PG runtime consumption, deterministic GLB pipeline, Benchmarks A/B/C, frozen visual/performance oracle and rights/SBOM/provenance. Local boundary `STRUCTURAL_PASS_ONLY`; external independent evaluation/J5/host signature optional nonblocking.
