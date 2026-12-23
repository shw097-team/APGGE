# Windforge Expedition — Godot 4.8 Legacy-Parity Remake

APGGE R6 Benchmark B implementation. The playable Godot 4.8 scene delegates
gameplay to `scripts/legacy_state.gd`, which implements the CNPGP Windforge
Expedition contract:

- 3 zones / stages, `scrap`, `aether`, `gear`;
- workshop repair levels 1–3 with contract costs;
- powered breach gates, Cinder Hound / Slag Sentry combat waves;
- forge boons `Storm Edge`, `Ember Heart`, `Gale Step`;
- Mire Colossus boss, extraction lift and END state;
- save schema v2 validation, corrupt/tamper rejection, retry and deterministic replay;
- switchable procedural art profiles `painted-frontier` and `inked-myth`.

All meshes, materials, lighting and HUD are code-built at runtime from
`scripts/procedural_art.gd` and `main.gd`; no CNPGP proprietary asset or code is
imported into the APGGE MIT repository.

## Controls

- `ENTER` / `SPACE` — start from TITLE / confirm tutorial
- `WASD` / arrows — move
- `E` — collect node / repair workshop / enter gate / extract at lift
- `SPACE` / `J` — attack in combat
- `1` / `2` / `3` — choose forge boon in UPGRADE
- `R` — retry after DEAD
- `F5` / `F9` — save / load (`user://windforge_legacy_save.json`)
- `F2` — switch art profile (`painted-frontier` ↔ `inked-myth`)

## Run

```powershell
godot --path benches/windforge-godot
```

Optional art profile environment:

```powershell
$env:WINDFORGE_ART_PROFILE = "inked-myth"
godot --path benches/windforge-godot
```

## Headless checks

```powershell
godot --headless --path benches/windforge-godot --script res://tests/run_legacy_headless.gd
```

`tests/run_headless.gd` is a compatibility copy of the same R6 harness. The
harness runs all 40 `WF-CASE-01..40` contract cases against `LegacyState` and a
`BOOT-LEGACY-SCENE` check proving the playable scene consumes `LegacyState`.
The evidence builder runs the harness for both art profiles:

```powershell
python -B scripts\build_benchmark_b_legacy_evidence.py
```

Evidence: `evidence/loop/r6/benchmark-b-legacy.json` — 40/40 legacy contract
cases + scene boot for `painted-frontier` and `inked-myth`.

## Claim boundary

Local evidence is `TEST_ENV_ONLY_LOCAL_RUNTIME_STRUCTURAL`; formal
qualification and host authenticity remain false. Old/new paired **human/visual**
art acceptance of the two profiles is an external Owner/reviewer gate recorded
in `AMBP/r6/EXTERNAL-GATES.md`.
