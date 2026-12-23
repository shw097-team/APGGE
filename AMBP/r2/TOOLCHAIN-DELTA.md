# AMBP R2 — Toolchain Delta

## Verified local readbacks

- AES CLI: `0.11.0`, AMBP revision `2026.12.22-r12`, profile `aes-joint`.
- AES doctor with CKRS root `0.6.0`: `ok=true`, `ckrs_live_binding=VERIFIED_READBACK`,
  observed/expected tree SHA-256
  `6ec12a4d597fd94036e0cf58139ed9dc91a576c0213f9258e245f31ca956ded1`.
- CKRS CLI: `0.6.0`; plugin tree SHA-256 matches the AES profile pin.
- Blueprint Compiler `0.5.0`: skill contract/references mounted; no executable
  0.5.0 runtime found. Existing bundle was compiled with local pa-ases 0.1.0
  and retains the recorded `discovery.json` 7-file drift.
- FDE stack `0.4.0` skills mounted.
- Local environment: Python 3.11.9, Git 2.53.0, Node 24.19.0 (AES r12 pin
  observed as 24.24.0), npm 11.17.0, Chrome 159.0.8154.113.

## Corrected toolchain rows

- `CTL-05` now records pinned CKRS 0.6.0 live binding verified; 0.7.0 is also
  present in plugin cache but is not selected/bound for this mission.
- Used runtime/test tools (`Three.js`, `TypeScript`, `Vite`, `Vitest`,
  `playwright-core`, native Web Audio, WebGL2 SwiftShader) are recorded as
  locally consumed with exact evidence, not as formal qualified.
- `AUDIO-01` and `QA-02` now disclose that ZzFX/Tone.js and Trace Viewer were
  not consumed.
- `STD-04` records local SBOM/notices only; OSV/REUSE/legal qualification is
  still open.
- Ten previously omitted source-named candidates were added as `EXTRA-01..10`
  with explicit disposition/owner/trigger/fallback/anti-degrade/source locator.
- `CTL-07..10` source references now point to existing
  `evidence/toolchain/environment.json`.

## Remaining drift

Node version vs AES pin, Blueprint Compiler executable version, dual CKRS
mount hygiene, Chrome/system browser pinning, and formal TRC/rollback receipts
remain recorded in `RESIDUAL-HOLDS.md`.
