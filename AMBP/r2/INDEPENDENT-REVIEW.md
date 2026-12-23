# AMBP R2 — Fresh Internal Review Lanes

Three read-only subagent lanes were run in disjoint write scopes under
`workstreams/loop-r2/`. They are fresh internal contexts, not external FSAR or
J5 authority.

| Lane | Output | Findings summary |
|---|---|---|
| A6 | `workstreams/loop-r2/A6-source-ambp-audit.md` | 10 findings: AMBP r1/post-release drift, B/C substitution, 60 PG proxy, Oracle overclaim, rights/Mission gap, empty discovery refs, 10 named tools absent, generic AC-T templates, bundle drift, count drift |
| A7 | `workstreams/loop-r2/A7-product-acceptance-audit.md` | 24 findings: dead Play Again/Restart buttons, unconsumed PG, B/C mislabel, debug-driven E2E, unexecuted Oracles/HG, inflated assertion description, requirement drift, missing rights/SBOM/GDD/art, performance/claim, product mutation gap, save validation, feedback/determinism/accessibility/CI gaps |
| A8 | `workstreams/loop-r2/A8-toolchain-governance-audit.md` | 16 findings: TRC truth gap, tool-name overclaim, secret scan suffix gap, license/release conflict, dual plugin versions, Node/Chrome drift, manifest/source line drift, workflow receipts, missing environment evidence, verifier/mutation blind spots |

Main integrated all 50 findings into `requirements-status.tsv`,
`hard-gates-status.tsv`, `pg-status.tsv`, `RESIDUAL-HOLDS.md`, and the R2
repair/regression evidence. No lane signed final acceptance and no lane wrote
canonical files.
