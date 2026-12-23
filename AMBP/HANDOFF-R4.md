# HANDOFF-R4 — APGGE AMBP Main + Executable Construction

## Fresh session start

1. Open `C:\Projects\Agent_Workspace\APGGE_Workspace`.
2. Read `AGENTS.md`, `README.md`, `AMBP/README.md`, `AMBP/MASTER-BLUEPRINT.md`,
   `AMBP/GOAL.md`, `AMBP/r4/ACCEPTANCE-REPORT.md`,
   `AMBP/r4/SELF-CHECK-REPORT.md`, `AMBP/r4/CONFLICTS-AND-BLOCKERS.md`.
3. Read `AMBP/HANDOFF-R4.md` (this file) and
   `orchestration/loop-r4/GOAL-CARD.json`.
4. Do not treat older `AMBP/r1`, `r2`, `r3` or root initial plans as the
   current AMBP; they are historical baselines/provenance.

## Current state

- AMBP revision: `2026.12.23-r4-apgge-ambp`.
- Promotion status: `MAIN_PRIMARY_EXECUTABLE_CONSTRUCTION` (contract only).
- Compiled R4 bundle: see `AMBP/bundle/bundle.json`; previous R1 bundle is
  archived at `AMBP/r1/compiled-bundle-r1/`.
- Requirements: 43; exact cases: 165 (all `NOT_RUN`); R3 obligations: 28;
  stage convergence rows: 7; Hard Gates: 15; WPs: 26; PG rows: 60; tools: 60;
  workflows: 19; risks: 25; receipt contracts: 6; TRC rows: 12.
- R4 self-check: `STRUCTURAL_PASS_ONLY`; extended mutations 70/70 rejected;
  generator parity PASS; real compiler PASS.

## Next work

Begin WP00 and WP03 identity/rights/toolchain closure:

1. Reconcile AES profile default CKRS 0.7.0 vs explicit 0.6.0 pin.
2. Obtain Owner license/rights decision and OSV/REUSE/legal disposition.
3. Qualify external providers under TRC before consuming.
4. Execute M0–M5, never treating a stage exit as final full acceptance.
5. Keep `v0.1.0` and `v0.1.1` tags immutable; product release remains separate.

## Verification commands

```powershell
python -B scripts\build_ambp_artifacts.py
python -B scripts\check_ambp_parity.py
python -B scripts\verify_ambp.py --root . --out evidence\loop\r4\verify-raw.json
python -B scripts\test_mutations.py --root . --out evidence\loop\r4\destructive-gap-tests.json
python -B scripts\test_product_mutations.py --root . --out evidence\loop\r4\product-mutations.json
$env:PYTHONPATH = "C:\Projects\Agent_Workspace\AES_Workspace\AES-PA-ASES\src"
python -B -m pa_ases compile --sources AMBP\sources.json --out AMBP\bundle
python -B -m pa_ases bundle-info --bundle AMBP\bundle
```

## Boundary

`TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`; `host_authenticity_verified=false`;
`can_accept_mission=false`. No product acceptance or Mission receipt is implied.
