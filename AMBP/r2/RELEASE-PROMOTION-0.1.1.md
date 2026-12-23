# AMBP R2 — v0.1.1 Release Promotion Audit

## Promotion decision

Owner authorized promoting the R2-hardened APGGE reference slice from reviewed
upgrade state to `MAIN_PRIMARY`, merging on `main`, publishing the release and
uploading related evidence.

| Field | Value |
|---|---|
| Release | `APGGE 0.1.1` |
| Promotion state | `MAIN_PRIMARY_RELEASED_V0_1_1` |
| Release commit | `a8e9d66a5d93d67010e3dcc06700b3a24e74218e` |
| Tag | `v0.1.1` (immutable) |
| Previous tag | `v0.1.0` (immutable) |
| GitHub Release ID | `493839990` |
| Release URL | `https://github.com/shw097-team/APGGE/releases/tag/v0.1.1` |

## Reviewed content promoted

- All R2 canonical code, tests, scripts, docs, evidence and reconciliation
  overlays are on `main`; no reviewed product item was left in a candidate or
  discard layer.
- `README.md` and `AGENTS.md` were refactored for v0.1.1, truthful claim
  boundaries, release protocol, directory lifecycle and engineering hygiene.
- `deliverables/apgge-0.1.1-{web,source,evidence}.zip` and `SHA256SUMS.txt`
  were uploaded to the release; `apgge-0.1.0-*` remains preserved as immutable
  prior-release evidence.

## CI and readback

- Main CI run `51215958178`: success.
- Tag CI run `51215997687`: initial attempt failed on a SwiftShader timing
  flake at the Breakwater W-key movement assertion; rerun attempt 2 succeeded.
  The tag was not moved.
- Post-release `main` contains E2E timing stabilization (`waitForFunction`
  bounded waits) for SwiftShader reliability; release tag/assets remain
  immutable at release commit `a8e9d66`.
- Release asset SHA-256 values match local files (see
  `evidence/release/v0.1.1/readback.json`).
- Local receipts remain `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`; this product
  release is not full-scope AMBP acceptance.
