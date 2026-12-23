# Windforge: Legacy Pulse — Godot Prototype (NOT legacy parity)

A self-contained Godot 4.8 3D action-defense prototype inspired by Windforge.
Every mesh, material, light, HUD element, and entity is constructed in GDScript at
runtime; there are no imported art assets or external dependencies.

## R6 audit: this is not the CNPGP Windforge Expedition legacy remake

The R6 source-reverse audit found this bench does **not** preserve the CNPGP
`games/windforge-expedition` baseline (three zones, `scrap/aether/gear`,
three workshop repair levels, gate/combat/upgrade loop, `Storm Edge` /
`Ember Heart` / `Gale Step`, `mire_colossus`, extraction/END, legacy save v2
and old/new paired art review). It remains a local Godot prototype only.
See `evidence/loop/r6/benchmark-b-audit.json` and `AMBP/r6/FINDINGS.tsv`.

## Prototype mechanics

- **Gather ore**: move near a glowing ore node and press `E` (or call `gather_nearest_ore()`).
  Each node has 3 charges and yields 2 ore per gather.
- **Repair workshop**: move near the workshop and press `R` (or call `repair_workshop()`).
  Repairs cost 2 ore and restore 35 workshop integrity.
- **Pulse attack**: press `Space` (or call `pulse_attack()`). The pulse costs 20 forge
  energy, has a 0.45 s cooldown, regenerates energy over time, and damages nearby drones.
- **Three waves + boss**: wave 1 has 2 drones, wave 2 has 3 drones, and wave 3 has
  2 drones plus a boss with a larger procedural mesh and 8 HP. Clear all three waves
  to win. If workshop integrity reaches zero, the run is lost.
- **Retry**: press `Enter` (or call `retry()`) to restart the current seed from wave 1.
- **Save/load**: `F5` saves to `user://windforge_save.json`; `F9` loads it.
  JSON payloads are schema-versioned and validated (types, ranges, finite positions,
  unique ids, ore count, drone count, phase consistency) before any state is changed.
- **Deterministic RNG**: a serializable Park-Miller RNG drives wave spawn placement,
  and a separate seeded RNG drives ore layout. Identical seeds + identical actions
  produce identical state hashes.

## Scene and controls

- `WASD` / arrow keys: move
- `E`: gather ore
- `R`: repair workshop
- `Space`: forge pulse
- `F5`: save
- `F9`: load
- `Enter`: retry

Runtime nodes include `Player`, `Workshop`, `ForgeCore`, `OreNodes`, `Drones`,
`WorldEnvironment`, `Camera`, and the `HUD` canvas layer.

## Files

- `project.godot` — Godot 4.8 project configuration (`gl_compatibility`, 1280x720)
- `main.tscn` — minimal main scene that attaches `main.gd`
- `main.gd` — full gameplay, 3D construction, HUD, save/load validation, state hash
- `scripts/deterministic_rng.gd` — serializable deterministic RNG
- `scripts/procedural_art.gd` — code-built `ArrayMesh` box/crystal builders and materials
- `tests/run_headless.gd` — deterministic `SceneTree` test harness

## Run the game

```powershell
godot --path benches/windforge-godot
```

## Run the headless checks

From the repository root (`APGGE_Workspace`), using a Godot 4.8 console binary:

```powershell
godot --headless --path benches/windforge-godot --script res://tests/run_headless.gd
```

The harness prints a JSON summary and exits `0` only if all checks pass. It covers:
boot, HUD state data, gather, repair, three-wave/boss win, lose/retry, save/load
hash roundtrip, corrupt/tampered save rejection, procedural mesh vertex counts, and
deterministic replay hash equality.

## Evidence scope

`evidence/loop/r5/benchmark-b.json` records the local headless test invocation,
hashes, exit code, checks, and deterministic state hash. This evidence is
`TEST_ENV_ONLY_LOCAL_STRUCTURAL`: it does not claim formal product acceptance,
qualification, or host authenticity.
