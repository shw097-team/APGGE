# R5A2 — Deterministic GLB Asset Pipeline Delivery

- Files: `scripts/build_procedural_assets.py`, 12 GLBs under `assets/generated/`, `evidence/loop/r5/procedural-assets.json`.
- 13,868 triangles total; deterministic rebuild byte-identical; alternate seed changes all 12; GLB header/chunk/accessor/bounds/PBR validation + 7 corruption cases rejected; Three.js GLTFLoader parsed all 12.
- Blender 5.3.1 headless additionally generated `assets/generated/blender_hero_tower.glb` (1,968 verts / 1,850 polys, bmesh bevel/UV/normals, 265,384 bytes).
- Runtime copies under `public/assets/generated/` loaded by `src/engine/assets.ts` in every game.
