# APGGE 0.1.1 — Art Direction (Reference Slice)

> Status: descriptive design record only. No Owner-approved frozen Target Art,
> Golden Art, blind paired review, or calibrated visual judge exists yet.

## Shared visual language

- Code-native procedural geometry with 12 CanvasTexture material families:
  steel, rust, concrete, wet, paint, glass, brass, sand, obsidian, circuit,
  hull, gold.
- 10 reusable procedural builders: container, crate, barrel, breaker console,
  energy cell, mech, drone, ore, relay, wind turbine.
- Emissive accents, fog, sky-dome shader, deterministic world layout.
- Screenshots under `evidence/implementation/screenshots/` are local evidence,
  not Target/Golden baselines.

## Prototype directions

| Prototype | Palette | Lighting / atmosphere | Composition |
|---|---|---|---|
| Breakwater Protocol | wet steel, teal, amber | overcast harbor, rain, fog, hazard orange | first-person industrial dock |
| Windforge: Ember Line | brass, ember orange, desert sand, indigo sky | warm forge core, dust, sun disc | elevated third-person arena |
| Signal Vault | violet, cyan, obsidian | holographic board, starfield, spot/rim accents | isometric 2.5D tactics board |

## Explicit non-claims

- Palette/luminance/edge-energy metrics are proxy blank/flat-frame checks, not
  semantic recognition or art-direction acceptance.
- No Reference Art vs Target Art vs Golden Art freeze has been performed.
- HG09/HG10 and O3/O4 remain `NOT_VERIFIED` / `FAIL` until independent
  calibrated review and Owner Target approval exist.

## R5 Frozen Target and Golden Library (2026-12-23)

R5 freezes a pre-implementation deterministic target specification at `docs/R5-ART-TARGET.md` (`evidence/oracle-freeze.json`, status `FROZEN_LOCAL_PRE_IMPLEMENTATION`). Reference Art, Target Art and Golden Art remain distinct; the accepted local captures are in `evidence/loop/r5/golden-art/` with `index.json`. Hardware GPU capture uses Chrome ANGLE/D3D11 on NVIDIA GTX 1080; 48/48 local visual-oracle checks pass (`evidence/loop/r5/visual-oracle.json`). External independent evaluation/J5/host signature remain OPTIONAL_NONBLOCKING and are not claimed as PASS.
