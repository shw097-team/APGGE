# APGGE 0.1.1 — Game Design Document (Reference Slice)

> This GDD describes the three web prototypes actually present in this
> repository. It does not redefine AMBP Benchmark B (Godot legacy Windforge
> remake) or Benchmark C (externally sealed unseen holdout).

## Shared shell

- One Vite multi-page build with launcher, HUD, Save/Load, Sound, Restart,
  Play Again and a `window.__APGGE__` QA debug surface.
- Keyboard/mouse controls; Web Audio synthesis; procedural geometry and
  CanvasTexture materials; deterministic seeded world generation.
- No imported art, model, texture, audio or remote API dependency at runtime.

## Prototype 1 — Breakwater Protocol (original web demo)

- Camera/genre: first-person industrial exploration.
- Objective: collect 3 energy cells, repair 3 grid breakers, avoid hazards,
  reach the extraction gate before storm time/stability expires.
- Controls: WASD move, mouse/arrows look, Shift sprint, E/F interact, R/Shift+R
  restart when finished or modified, M mute.
- Win/lose: gate extraction wins; time zero or stability zero loses; HUD
  Play Again resets.
- Art direction: wet steel/teal/amber harbor, rain, fog, hazard rings.

## Prototype 2 — Windforge: Ember Line (extra web prototype)

- Camera/genre: elevated third-person desert workshop defense.
- Objective: harvest ember ore, pulse drones, repair the forge core, survive
  three waves.
- Controls: WASD move, Shift sprint, E collect, R repair, F/Space pulse, M mute.
- Win/lose: three waves cleared wins; core integrity zero loses; HUD Play Again
  resets.
- Art direction: brass/ember desert, turbines, warm forge core.
- Boundary: original web prototype; **not** the authorized Godot legacy
  Windforge remake required by AMBP Benchmark B.

## Prototype 3 — Signal Vault (in-repo tactics prototype)

- Camera/genre: 2.5D isometric grid tactics on a 5×5 board.
- Objective: spend AP to move/strike adjacent wardens and capture 3 relays
  before turn/health runs out.
- Controls: click adjacent tile, WASD/arrows move, E/Space capture, F strike,
  Enter end turn, M mute.
- Win/lose: 3 relays captured wins; health zero or turn limit loses; HUD Play
  Again resets.
- Art direction: violet/cyan holographic vault.
- Boundary: authored in this repository; **not** an externally sealed unseen
  Benchmark C.

## Scope boundary

This GDD is a reference-slice design record. Frozen Reference/Target/Golden
art, Owner preference thresholds, independent blind review, Godot legacy
profile, controller support, pause/resume and full accessibility remain open
items in `AMBP/r2/RESIDUAL-HOLDS.md`.

## R5 Implementation Update (2026-12-23)

Current revision `2026.12.23-r5-apgge-ambp` implements four playable web games: Breakwater Protocol (Benchmark A, real keyboard-complete journey), Windforge: Ember Line (extra prototype), Signal Vault (extra 2.5D tactics prototype), and Tideglass Foundry (Benchmark C revealed sealed holdout, selectable from the launcher). The launcher now displays 60/60 PG capabilities runtime consumed. The authorized Godot legacy Windforge remake is Benchmark B in `benches/windforge-godot/`. Local hardware-GPU and structural evidence is under `evidence/loop/r5/`; local boundary `STRUCTURAL_PASS_ONLY`, not formal Mission acceptance.
