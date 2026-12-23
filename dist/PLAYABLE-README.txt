APGGE 0.1.1 — Playable Procedural Worlds (Reference Slice)
==========================================================

Serve this folder with any static HTTP server, for example:

  npx serve .

Open index.html to choose a prototype. All three prototypes are fully
client-side and need no network, API key, agent runtime or external asset pack.

Breakwater Protocol: WASD move, mouse/arrows look, Shift sprint, E interact.
Windforge: Ember Line (extra web prototype, not AMBP Benchmark B): WASD move,
E collect ore, R repair core, F/Space pulse.
Signal Vault (in-repo tactics prototype, not externally sealed Benchmark C):
click grid tiles or use WASD/arrows, E/Space capture, F strike, Enter end turn.

Geometry, materials, world visuals and game state are generated from source
code and seeded RNG; sound is synthesized at runtime with Web Audio. No
imported art assets are shipped. This is a local reference slice, not
full-scope AMBP acceptance; see AMBP/r2/RESIDUAL-HOLDS.md.


APGGE R5: four web games (Breakwater Protocol = Benchmark A, Windforge extra, Signal Vault extra, Tideglass Foundry = revealed Benchmark C) plus Godot 4.8 Benchmark B in benches/windforge-godot. All 60 PG capabilities are consumed at runtime and generated GLB assets are loaded. Local hardware-GPU/structural evidence only.
