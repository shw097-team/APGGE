# APGGE R5 Art Direction & Deterministic Visual Target (FROZEN PRE-IMPLEMENTATION)

Frozen before R5 candidate implementation. This is a local deterministic target specification, not an external independent human or J5 attestation.

## Art direction
- Breakwater Protocol: rain-lashed industrial harbor; wet steel, teal sea-glass, amber hazard accents; readable silhouettes; layered fog/rain; emissive energy cells/breakers; extraction gate focal point.
- Windforge: Ember Line: brass/ember desert workshop; warm forge core, turbines, titan ore; high value contrast on objective objects.
- Signal Vault: violet/cyan holographic 2.5D tactics board; obsidian tiles, bright relay beacons; clean grid readability.
- Reference Art, Target Art and Golden Art are distinct: Reference = source documents/art direction; Target = this frozen specification; Golden = post-acceptance local captures in `evidence/loop/r5/golden-art/`.

## Deterministic visual target thresholds (per captured game frame, 1440x900 hardware ANGLE/D3D11)
- distinct_colors_12bit >= 120
- std_luma >= 12
- edge_energy >= 2.2
- non_blank / non_placeholder: 0 console errors, 0 page errors, 0 external network requests
- runtime geometry: triangles >= 5000 per game after PG runtime + GLB assets, draw calls >= 8
- all 60 PG capabilities consumed (60/60) and at least one generated GLB asset loaded in each game
- temporal: gameplay state transitions observed in real input/E2E (>= 68 assertions baseline retained + R5 assertions)
- performance (local hardware GPU profile): p50 frame time <= 16.7 ms, p95 <= 33.4 ms, no fatal errors; cold ready <= 5 s.
- strict code-native: no imported third-party art/texture/model/audio; GLB assets generated deterministically from repository script; SHA-256 rebuild parity.
