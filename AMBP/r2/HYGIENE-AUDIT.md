# AMBP R2 / v0.1.1 — Engineering Hygiene Audit

## Candidate / discard layer audit

- Reviewed R2 canonical changes are on `main` and were pushed to
  `shw097-team/APGGE`; no reviewed product artifact was found only in a
  candidate, discard, staging or temporary directory.
- No `candidate/`, `discard/`, `staging/` or `tmp-product/` layer exists in the
  repository.
- `workstreams/` is intentionally **non-canonical raw audit evidence** (A1–A5
  and R2 A6–A8 lanes); it is preserved as provenance and is not treated as
  deliverable product or candidate code.
- `evidence/implementation/history/` preserves prior intermediate logs;
  `evidence/loop/r2/history/` now holds superseded R2 intermediate logs.
- `node_modules/` is an ignored local cache, not shipped.
- `deliverables/apgge-0.1.0-*` remains preserved as immutable previous-release
  evidence; `deliverables/apgge-0.1.1-*` is generated alongside it.
- Temporary `.product-mut-*` directories are cleaned by
  `scripts/test_product_mutations.py`; none remain in the worktree.

## Lifecycle actions performed

| Artifact class | Action | Result |
|---|---|---|
| R2 final JSON receipts | Kept at stable `evidence/loop/r2/` paths | Canonical evidence |
| Superseded intermediate R2 logs | Moved to `evidence/loop/r2/history/` | History separated from final evidence |
| Old implementation intermediate logs | Kept in `evidence/implementation/history/` | History preserved |
| Current build/unit/E2E final logs | Regenerated for `0.1.1` | Current evidence |
| `dist/` | Rebuilt from current source | No stale hashed assets |
| `sbom.json`, `THIRD_PARTY_NOTICES.md` | Regenerated for `0.1.1` | Version-aligned metadata |
| `deliverables/apgge-0.1.0-*` | Preserved | Immutable release history |
| `deliverables/apgge-0.1.1-*` | Generated | Current release assets |
| Package duplicate members | Removed duplicate explicit R2 JSON entries | No duplicate zip warning |
| `DELIVERY-MANIFEST.json` | Rebuilt and verified | Current tree digest |
| Secret scan / claims / rights | Re-run before commit | No secret findings; truthful claims |

## Local designated folder

The canonical local folder for this session remains:

`C:\Projects\Agent_Workspace\APGGE_Workspace`

No alternate local candidate folder was found for APGGE.

## Release state

`v0.1.1` was published from commit
`a8e9d66a5d93d67010e3dcc06700b3a24e74218e`; release ID `493839990`. Main CI
`51215958178` succeeded; tag CI `51215997687` succeeded on rerun attempt 2 after
an initial SwiftShader timing flake. Release asset hashes match local files in
`evidence/release/v0.1.1/readback.json`.
