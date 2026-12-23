# APGGE R5 AES Full-Stack LOOP — Results

- Mission: `APGGE-LOOP-R5-FULLSTACK`; Owner: user; canonical writer: Main; lanes R5A1-R5A4 wrote disjoint files only.
- AMBP revision: `2026.12.23-r5-apgge-ambp`; bundle digest `cd6e599615315e72ef9937130ca94eea56b590104327ea963db0cd3da4d040fd` (base R4 `21b88a52...d882`).
- Requirements 57 / exact cases 207 (all `PASS_LOCAL`) / R5 closure obligations 28 (`CLOSED_LOCAL`) / stages 7 / gates 15 / tools 63 / TRC 19 / receipt contracts 7 / optional external 6 (`OPTIONAL_NONBLOCKING`).
- `verify_ambp.py`: 1,986/1,986 checks, `STRUCTURAL_PASS_ONLY`, errors 0.
- Structural mutations: 85/85 rejected expected reason; product mutations: 7/7 rejected expected reason.
- Unit tests: 38 passed (7 files); build PASS; Chrome E2E 68 assertions / 9 screenshots PASS; hardware GPU captures: 48/48 visual-oracle checks.
- PG runtime consumption: 60/60 (`pg-consumption.json`); 12 deterministic stdlib GLBs + Blender hero GLB imported into runtime.
- Benchmarks: A real-keyboard journey won/restarted (`benchmark-a.json`); B Godot 4.8 10/10 (`benchmark-b.json`); C sealed holdout freeze/reveal 4/4 tests (`benchmark-c.json`).
- Toolchain probes: Blender 5.3.1, Godot 4.8, FFmpeg 8.1, Chrome hardware ANGLE/D3D11 GTX 1080 consumed locally; AES 0.11.0/r12 doctor readback; CKRS 0.6.0 explicit, 0.7.0 cache drift recorded not consumed; Compiler 0.5.0 skill + pa-ases 0.1.0 runtime.
- Rights/SBOM: MIT repository license; 95 npm packages known licenses; 13 generated GLB exact-set; no imported third-party assets; claims lint PASS_LOCAL; secret scan CLEAN + missing deny-file exit 2; generator parity PASS.
- R4 archive immutable (`AMBP/r4/ARCHIVE-MANIFEST.json`); v0.1.0/v0.1.1 tags and release assets unchanged.
- Evidence root: `evidence/loop/r5/`; final remote readback: `evidence/loop/r5/remote-readback.json` (after push).
- Optional nonblocking external (never HOLD/blocker/PASS): external independent evaluation, J5/host signature or attestation, OSS license legal opinion, GitHub ruleset/branch-protection administration, store submission, online OSV lookup.
- Boundary: local `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`; `formal_qualification=false`, `host_authenticity_verified=false`, `can_accept_mission=false`.

- Remote readback: implementation commit `6715e141bbf98abf25272d1c5678a2df75b1a5fc` pushed to `shw097-team/APGGE` main; `evidence/loop/r5/remote-readback.json` records main/tags (`v0.1.0`, `v0.1.1` tags unchanged).
