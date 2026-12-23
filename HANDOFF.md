# HANDOFF — APGGE 0.2.7 / R6 Audit & Remediation over AMBP R5

## Fresh-session start

1. Open `C:\Projects\Agent_Workspace\APGGE_Workspace`.
2. Read `README.md`, `AGENTS.md`, `CLOSEOUT.md`, `AMBP/r6/R6-AUDIT-RCA.md`,
   `AMBP/r6/FINDINGS.tsv`, `AMBP/r6/EXTERNAL-GATES.md`.
3. Read `evidence/loop/r6/verify-r6.json`, `evidence/loop/r6/pg-consumption.json`,
   `evidence/loop/r6/visual-oracle.json`, `evidence/loop/r6/benchmark-a.json`.
4. Check `git status --short --branch`, `git log --oneline -8`, tags/remotes.

## Current truth

- Product version: **APGGE 0.2.7** (adds Benchmark B Godot 4.8 legacy-parity remake 40/40 WF cases + both art profiles, real-keyboard hazard-loss/retry/F5-F9 save journey, 207 honest digest-bound raw case records, exact R6 gate-union/evidence-index/TRC delta overlays, QA debug-mutator gating, named-listener/scene resource disposal and Breakwater collected-cell provenance).
- AMBP base contract: `2026.12.23-r5-apgge-ambp`; R6 audit overlay under
  `AMBP/r6/`. AMBP R5 tables are retained as historical contract; R6 findings
  record where R5 `PASS_LOCAL` / `CLOSED_LOCAL` claims were unsupported.
- Control plane: AES `0.11.0` / AMBP `2026.12.22-r12`; CKRS `0.6.0` explicit
  readback; local FDE/compiler contracts remain local only.
- Canonical repo/branch: `https://github.com/shw097-team/APGGE`, `main`.
- Immutable prior releases: `v0.2.0`, `v0.1.1`, `v0.1.0` tags/releases/assets
  and archived `AMBP/r1..r4` must never be moved or overwritten.
- Boundary: local `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`;
  `formal_qualification=false`, `host_authenticity_verified=false`,
  `can_accept_mission=false`.

## R6 verdict in one paragraph

R5 delivered real playable Web games and useful local tests, but the R6 four-lane
audit proved that its full-scope/formal acceptance claim was not supported:
Benchmark B was a new action-defense prototype rather than the CNPGP Windforge
legacy remake; Benchmark C was a self-simulated holdout with a tracked key and
plaintext spec; R5 created only 40 PG runtime world objects and ignored
Material/Production PG specs; engine audio used `Math.random()`; and R5's
verifier trusted self-reported JSON. R6 repairs the locally-fixable defects and
does **not** conceal the remaining Owner/external gates.

## R6 locally-fixed items

- True 60/60 PG runtime consumption: 60 live THREE objects, 10 per group, zero
  anchor-only; Material meshes bind real materials/maps; Production creates
  InstancedMesh/LOD/frustum/DataTexture/cache/deterministic/review/capture/
  regression/profile objects.
- Determinism: seeded audio noise, engine+games lint, determinism test, P08
  product mutation.
- Save invariants: Holdout/Sealed/Windforge fail-closed semantic validation and
  invalid corpora; 43 unit tests pass.
- Lifecycle: camera resize aspect tracking; Sealed R/M after end; Sealed rest
  action (+4 stability, 1 AP).
- Evidence/oracle: R6 pre-capture target freeze; raw PNG decode/metric
  recomputation; candidate captures separated and marked non-independent.
- Secret/CI: secret scan `--history`, deny-file negative fixture, CI diff drift
  check.
- Benchmark truth: A instrumented real-keyboard journey with all mutator counts
  zero; B legacy-parity Godot scene with 40/40 WF cases + scene boot for both
  art profiles; C key removed/quarantined, builder requires external custodian
  inputs, audit says `sealed=false`.

## Reproduce / verify

```powershell
npm ci
npm run build
npm run test:unit
npm run test:e2e
node scripts\build_pg_consumption_r6.mjs
python -B scripts\verify_ambp.py --root . --out evidence\loop\r6\verify-ambp-r5.json
python -B scripts\verify_r6.py --root . --out evidence\loop\r6\verify-r6.json
python -B scripts\test_product_mutations.py --root . --out evidence\loop\r6\product-mutations.json
python -B scripts\verify_claims.py
python -B scripts\verify_rights.py
python -B scripts\secret_scan.py --root . --history --out evidence\loop\r6\secret-scan-history.json
python -B scripts\build_visual_oracle_r6.py
python -B scripts\build_manifest.py --root . --out DELIVERY-MANIFEST.json --verify
```

Hardware GTX 1080 ANGLE/D3D11 local capture/journey:

```powershell
node scripts\run_r6_capture.mjs
python -B scripts\build_visual_oracle_r6.py
node scripts\run_r6_journey.mjs
```

## Remaining open gates (not PASS, not HOLD-hidden)

See `AMBP/r6/EXTERNAL-GATES.md`: independent blind visual/semantic review;
external oracle anchor; authentic AES FSAR/trusted-runner/Mission Gate;
external Benchmark C custodian; paired old/new human art review for Benchmark B;
600-1200s Benchmark A journey; 207 raw exact-case coverage/evidence-index
rebuild; Owner GDD 60-PG required/N-A and provider triage; remote GitHub ruleset
admin; online OSV/REUSE.

## Remote readback

- Current release: **v0.2.6** at release commit
  `e26c49036312e2fda67252f059add2adf8cc17f3`; GitHub Release id `494696889`
  (`https://github.com/shw097-team/APGGE/releases/tag/v0.2.6`).
- Assets uploaded and SHA-256 matched local deliverables:
  `apgge-0.2.6-web.zip`, `apgge-0.2.6-source.zip`, `apgge-0.2.6-evidence.zip`,
  `SHA256SUMS.txt`.
- GitHub Actions on release commit: main run `51353404673` success; tag run
  `51353411574` success.
- Remote branch protection remains `protected=false` — ruleset administration
  is an open external admin gate (see `AMBP/r6/EXTERNAL-GATES.md`).
- Full readback: `evidence/loop/r6/remote-readback.json` and
  `evidence/release/v0.2.6/readback.json`; an evidence-only commit may advance
  `main` without moving tag `v0.2.6`.
- Historical CI drift-fix iterations: `v0.2.1`/`v0.2.2`/`v0.2.3` remain as
  immutable historical tags/releases; `v0.2.6` is the current R6 release.
