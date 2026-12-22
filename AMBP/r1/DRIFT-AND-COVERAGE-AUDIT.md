# AMBP r1 — Drift and Coverage Audit

## 1. Owned Bundle

- Mission: `APGGE`
- Revision: `2026.12.23-r1-apgge-ambp`
- Scope state: `OPEN`
- Bundle revision: `bundle_digest=dbaaca94bb25715f06743ec4b27a254375dc3eab26deb426e9d367610dedc5f0`
- Content digest: `afaf3220d73802a3298ae2dd04af788e19e5d26e84cd447d0b9313dec99dcdf5`
- Exact declared member set: four PACK files, `dag.tsv`, `discovery.json`;
  plus `bundle.json` metadata. No undeclared file is allowed.

## 2. Toolchain Identity

- Canonical control plane: **AES 0.11.0 / AMBP 2026.12.22-r12** (Owner-selected
  `AES_Workspace/AES` baseline). `aes version` and `aes doctor` readback are in
  `evidence/toolchain/aes-r12-version.json` and `aes-r12-doctor.json`; plan
  projection validation is in `aes-r12-plan-validate.json` (ok, 19 tasks).
- CKRS: mounted/executed `0.7.0`; AES r12 doctor with that root reports
  `BINDING_MISMATCH` because profile expects product pin `0.6.0/tree 6ec12a...`.
  This is recorded, not hidden; WP00 owns the Owner decision on live binding.
- Blueprint Compiler: `0.5.0` skill/contract is mounted; no 0.5.0 executable
  runtime is present. Compilation used local `pa-ases 0.1.0` under the same
  four-PACK/DIGEST contract. The actual runtime also emits a declared
  `discovery.json` member (7 files incl. `bundle.json`) while skill prose says
  six files. Compiler output is not hand-edited; drift is documented.
- AES r12 `loop status` on the local AES checkout returned `FAIL_CLOSED`
  (FSOC anchor/raw-set/tree mismatch) in this environment. APGGE therefore
  cites only the successful version/doctor/plan structural reads and does not
  claim AES integrated loop PASS or Mission acceptance.
- Python `3.11.9`, Git `2.53.0`; Node `24.19.0` observed vs AES r12 pin
  `24.24.0`; OpenSpec `2.4.1` not independently consumed for a game task yet.

## 3. Coverage Result

| Dimension | Required | Actual | Drift |
|---|---:|---:|---|
| Intents | 16 | 16 exact | none |
| Requirements | 35 | 35 exact | none |
| Acceptance cases | 122 baseline | 122 unique | none |
| Hard Gates | 15 | 15 exact | none |
| Work Packages | 26 rows (24 WP + 2 splits) | 26 exact | none |
| PG capabilities | 60 | 60 exact | none |
| Legacy Q routes | 60 | 60 unique | none |
| Risk register | 20 | 20 exact | none |
| Historical tool index | ≥300 | 305 | none |
| Curated tool rows | ≥45 | 50 | none |
| Workflows | required set 16+ | 18 | none |
| Oracles | 6 | O1–O6 | none |
| RACI roles | required set | 8 | none |
| Source files | 3 | 3 hash/line/byte verified | none |

No source file was modified. Coverage is exact at id/reference level and was
also manually reviewed by the parallel lane synthesis; external claim
independence remains a WP00/WP03 obligation, not a PASS.

Structural verifier result after repair: 1,154/1,154 checks passed, 0 errors,
`STRUCTURAL_PASS_ONLY`. Destructive mutation suite: 42/42 rejected with expected
reason, 0 unexpected pass, 0 reason mismatch.
