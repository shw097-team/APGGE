# R6 Canonical Truth Notes (R5 historical table conflicts)

R5's canonical AMBP tables are retained as the historical base contract and
bundle (`2026.12.23-r5-apgge-ambp`). R6 does not silently rewrite them; the
following conflicts are recorded and resolved only in R6 overlay evidence:

- R5 `AMBP/acceptance/toolchain-coverage.tsv` still contains `formal
  FSAR/Mission remain HOLD` and `Benchmark B remains HOLD` prose from the R4→R5
  overlay. R6 treats those as historical R5 authoring statements: formal AES
  Mission remains an external open gate (`EXT-03`), and Benchmark B local
  legacy gameplay/save parity is now implemented with 40/40 WF cases.
- R5 `AMBP/acceptance/toolchain-coverage.tsv` has `REFERENCE_ONLY_NOT_TRIGGERED`
  rows for providers not consumed locally; R6 keeps those as not-consumed
  external/provider facts and does not convert them to PASS.
- R5 `r5-gate-reinforcement.tsv` mandatory case lists omitted each gate's own
  `AC-HG-*` cases. R6 exact union is recomputed in `AMBP/r6/GATE-UNION.tsv`
  (all 207 cases assigned exactly once by `cases.tsv` gate column) and the
  missing/extra R5 deltas are recorded in `AMBP/r6/GATE-UNION-GAPS.tsv`.
- R5 had blanket `PASS_LOCAL` case states without raw files. R6 writes all 207
  exact `raw/` paths with digest-bound honest statuses (`LOCAL_STRUCTURAL_PASS`,
  `LOCAL_PARTIAL`, `EXTERNAL_GATE_OPEN`, `EXTERNAL_CUSTODY_OPEN`) and a complete
  207-case/57-requirement `AMBP/r6/EVIDENCE-INDEX.tsv`; it does not claim a
  blanket formal PASS.
- `AMBP/r6/EXTERNAL-GATES.md` is the authoritative list of remaining open
  external/owner gates. Local structural pass is never formal acceptance.
