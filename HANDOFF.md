# HANDOFF — APGGE 0.2.9 / R6 Audit & Remediation over AMBP R5

## Fresh-session start

1. Open `C:\Projects\Agent_Workspace\APGGE_Workspace`.
2. Read `README.md`, `AGENTS.md`, `CLOSEOUT.md`, `AMBP/r6/R6-AUDIT-RCA.md`,
   `AMBP/r6/FINDINGS.tsv`, `AMBP/r6/EXTERNAL-GATES.md`.
3. Read `evidence/loop/r6/verify-r6.json`, `evidence/loop/r6/pg-consumption.json`,
   `evidence/loop/r6/visual-oracle.json`, `evidence/loop/r6/benchmark-a.json`.
4. Check `git status --short --branch`, `git log --oneline -8`, tags/remotes.

## Current truth

- Product version: **APGGE 0.2.9** (adds Benchmark C real-keyboard production browser journey — win turn 12/26, 4 shards, 3 relays, rest after hazard, HUD save/restart/load, R replay, 0 production mutators — plus active remote `main` branch protection with required verify/aggregate CI checks, strict checks, no force-push/deletion; carries 0.2.5-0.2.8 work: canonical-LF cross-OS evidence index, explicit **多子代理並行協作** A1-A4 lanes, Benchmark B Godot 4.8 legacy-parity remake 40/40 WF cases + both art profiles, Benchmark A real-keyboard success and hazard-loss/retry/F5-F9 save journeys, 207 honest digest-bound raw case records, exact R6 gate-union/TRC delta overlays, QA debug-mutator gating, named-listener/scene resource disposal and Breakwater collected-cell provenance).
- AMBP base contract: `2026.12.23-r5-apgge-ambp`; R6 audit overlay under
  `AMBP/r6/`. AMBP R5 tables are retained as historical contract; R6 findings
  record where R5 `PASS_LOCAL` / `CLOSED_LOCAL` claims were unsupported.
- Control plane: AES `0.11.0` / AMBP `2026.12.22-r12`; CKRS `0.6.0` explicit
  readback; local FDE/compiler contracts remain local only.
- Canonical repo/branch: `https://github.com/shw097-team/APGGE`, `main`.
- Immutable prior releases: `v0.2.0`, `v0.1.1`, `v0.1.0` and all published
  `v0.2.1`-`v0.2.9` iteration tags/releases/assets plus archived `AMBP/r1..r4`
  must never be moved or overwritten.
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
  invalid corpora; 44 unit tests pass.
- Lifecycle: camera resize aspect tracking; Sealed R/M after end; Sealed rest
  action (+4 stability, 1 AP).
- Evidence/oracle: R6 pre-capture target freeze; raw PNG decode/metric
  recomputation; candidate captures separated and marked non-independent.
- Secret/CI: secret scan `--history`, deny-file negative fixture, CI diff drift
  check. v0.2.7's Linux CI failed `r6.evidence_index.exact` because
  `EVIDENCE-INDEX.tsv` hashed Windows CRLF working-tree bytes; v0.2.8 makes
  the builder/verifier hash canonical LF bytes and rebuilds the index. The
  immutable v0.2.7 tag/release is preserved with its failed CI runs recorded
  in `evidence/release/v0.2.7/ci-failure.json`.
- Benchmark truth: A instrumented real-keyboard journey with all mutator counts
  zero; B legacy-parity Godot scene with 40/40 WF cases + scene boot for both
  art profiles; C key removed/quarantined, builder requires external custodian
  inputs, audit says `sealed=false`; C production browser route now passes with
  real keyboard/HUD input (win turn 12/26, 47 key events, rest +4 x2 restoring
  stability 100 after -8 hazard, HUD save/restart/load, R replay, 0 exposed
  mutators) while external custody stays open.
- Remote governance: GitHub branch protection on `main` is active with required
  status checks `APGGE local structural validation (R6 hardening)` and
  `APGGE local structural gate`, `strict=true`, force pushes/deletions disabled,
  admin bypass retained (`enforce_admins=false`).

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
node scripts\run_r6_sealed_journey.mjs
```

## Remaining open gates (not PASS, not HOLD-hidden)

See `AMBP/r6/EXTERNAL-GATES.md`: independent blind visual/semantic review;
external oracle anchor; authentic AES FSAR/trusted-runner/Mission Gate;
external Benchmark C custodian; paired old/new human art review for Benchmark B;
600-1200s Benchmark A journey; formal closure of the externally gated/partial
raw cases (local 207-case records + exact gate union/evidence index are already
rebuilt and digest-bound: 173 local structural pass, 3 local partial, 28
external gate open, 3 external custody open); Owner GDD 60-PG required/N-A and
provider triage; online OSV/REUSE.

## Multi-subagent parallel execution

The active thread GOAL already mandates 多子代理; the R6 operational GOAL-CARD
(`orchestration/loop-r6/GOAL-CARD.json`), PLAN, task list, DAG and JIT routing
explicitly require **多子代理並行協作**. Main launched four parallel subagent
lanes concurrently via `multi_agent_v1__spawn_agent`:

- A1 product/runtime audit → `workstreams/loop-r6/A1-product-runtime-audit.md`
- A2 toolchain/governance audit → `workstreams/loop-r6/A2-toolchain-governance-audit.md`
- A3 acceptance/oracle audit → `workstreams/loop-r6/A3-acceptance-oracle-audit.md`
- A4 source drift audit → `workstreams/loop-r6/A4-source-drift-audit.md`

Main integrated the lanes in `workstreams/loop-r6/CONSOLIDATED.md` and remained
the single canonical writer.

## Remote readback

- Current release: **v0.2.9** at release commit
  `0904c6e504ca729b3bfe16ecbd8530b08a86f440`; GitHub Release id `494770063`
  at `https://github.com/shw097-team/APGGE/releases/tag/v0.2.9`.
- Assets uploaded and SHA-256 matched local deliverables:
  `apgge-0.2.9-web.zip`, `apgge-0.2.9-source.zip`, `apgge-0.2.9-evidence.zip`,
  `SHA256SUMS.txt` (`assets_match_local_sha256=true`).
- GitHub Actions on release commit: runs `51364136023` and `51364141511`
  both success. Remote `main` matched the release commit at readback.
- Historical releases `v0.2.1`-`v0.2.8` are immutable; `v0.2.6` was the last
  earlier green release and `v0.2.7` remains published with its Linux CI
  failure explicitly recorded in `evidence/release/v0.2.7/ci-failure.json`
  (tag object `170150f2a7ca267aa196574ae76db2224e8958b9`, peeled commit
  `8483735d848cd772f2c32b8aa0bd2aaaef2f5971`, release id `494708508`;
  historical tag refs preserved, fixed in `v0.2.8`; `v0.2.8` remains green
  and immutable at release id `494734000`).
- Remote branch protection is **active** (`protection_enabled=true`): required
  checks `APGGE local structural validation (R6 hardening)` and
  `APGGE local structural gate`, strict=true, force pushes/deletions disabled,
  admin bypass kept (EXT-08 closed as remote protection active).
- Full readback: `evidence/loop/r6/remote-readback.json` and
  `evidence/release/v0.2.9/readback.json`; an evidence-only commit may advance
  `main` without moving tag `v0.2.9`.
- Historical CI drift-fix iterations: `v0.2.1`/`v0.2.2`/`v0.2.3` and the
  `v0.2.7` Linux-CI failure remain immutable historical tags/releases;
  `v0.2.9` is the current R6 release.
