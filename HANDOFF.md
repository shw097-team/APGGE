# HANDOFF — APGGE 0.1.0 to a Fresh Session

## Start here

1. Open `C:\Projects\Agent_Workspace\APGGE_Workspace`.
2. Read `AGENTS.md`, `README.md`, `RELEASE-v0.1.0.md`, `CLOSEOUT.md`, then
   `docs/IMPLEMENTATION-REPORT.md`.
3. Check repository state:

```powershell
git fetch --all --tags
git status --short --branch
git log --oneline --decorate -5
```

Expected canonical branch: `main`; release tag: `v0.1.0`; repository:
`https://github.com/shw097-team/APGGE`.

## Reproduce / verify

```powershell
npm ci
npm run build
npm run test:unit
npm run test:e2e
python -B scripts\package_apgge.py
python -B scripts\verify_ambp.py --root . --out evidence\loop\verify-raw.json
python -B scripts\test_mutations.py --root . --out AMBP\r1\DESTRUCTIVE-GAP-TESTS.json
python -B scripts\secret_scan.py --root . --out evidence\secret-scan.json
python -B scripts\build_manifest.py --root . --out DELIVERY-MANIFEST.json
python -B scripts\build_manifest.py --root . --out DELIVERY-MANIFEST.json --verify
```

Chrome path can be overridden with `CHROME_PATH`; on this workstation the
default detected path is `C:\Program Files\Google\Chrome\Application\chrome.exe`.
The E2E script launches Vite preview on `127.0.0.1:4173` and writes fresh
`evidence/implementation/qa-report.json` and screenshots.

Play locally with `npm run preview`, then open
`http://127.0.0.1:4173/`.

## Authority and ownership

- Owner: user; single canonical writer for future sessions must remain Main.
- Engineering control plane: AES 0.11.0 / AMBP 2026.12.22-r12.
- APGGE product code is a thin game-domain layer; do not introduce a second
  scheduler, task store, mission state machine or fourth runtime.
- Credentials are read only into process memory/environment. Never commit,
  print, pass in argv, or include them in logs/manifests.
- Local receipts are `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`; no formal J5 or
  host attestation has been claimed.

## Current delivery / evidence map

| Item | Path |
|---|---|
| Product entry | `index.html`, `breakwater.html`, `windforge.html`, `holdout.html` |
| Product source | `src/engine/`, `src/games/`, `src/ui/`, `src/main-menu.ts` |
| Unit tests | `tests/unit/` |
| Chrome E2E | `tests/qa/e2e.mjs` |
| QA report + screenshots | `evidence/implementation/` |
| Release/promotion record | `RELEASE-v0.1.0.md`, `evidence/release/v0.1.0/` |
| AMBP design/contract | `AMBP/` and `docs/IMPLEMENTATION-REPORT.md` |
| Packages/checksums | `deliverables/` |
| Raw non-canonical research | `workstreams/README.md` + A1–A5 drafts |
| Final manifest | `DELIVERY-MANIFEST.json` |

## Open follow-ups

See `CLOSEOUT.md` §5. In priority order: Owner license choice; physical GPU
performance measurement; optional Godot legacy profile; optional external
provider qualifications; optional external independent evaluation/J5.
Do not fabricate any of these or downgrade the AMBP gates to claim them.

## Rollback / recovery

If a future change breaks `main`, revert to the release commit by checking out
tag `v0.1.0` or reverting the offending commit; the release ZIPs remain in
`deliverables/` and on the GitHub Release. Re-run `npm run test:unit`,
`npm run test:e2e`, `scripts/verify_ambp.py`, secret scan and manifest verify
before claiming recovery.
