# APGGE LOOP R3 — Results

## Control

- Mission: `APGGE-LOOP-R3-RCA`; single Owner `user`; single Main canonical writer.
- Lanes: A1 product/runtime/PG, A2 toolchain/governance/rights, A3
  acceptance/evidence adversarial review — disjoint writes only under
  `workstreams/loop-r3/`.
- JIT: AES/CKRS readback, CKRS lexical ledgers, native subagents and fresh
  local gates invoked; external provider qualification, physical target GPU
  and formal AES FSAR/Mission Gate remain `NOT_TRIGGERED` / `BLOCKED`.

## Findings and report

- `AMBP/r3/FINDINGS.tsv`: 28 findings with severity, evidence, root cause,
  remediation, WP and oracle.
- `AMBP/r3/REMEDIATION-PLAN.tsv`: 10 tasks across Wave 0 to Wave 6.
- `AMBP/r3/HARD-GATES-CLOSURE.tsv`: HG01–HG15 truthful status and closure
  requirements.
- `AMBP/r3/RESIDUAL-HOLDS.md`: 15 residual holds.
- `docs/R3-RCA-FULL-SCOPE-SOLUTION-REPORT.md`: full narrative RCA and solution
  research report.

## Fresh local evidence

- Build: PASS with >500 KB chunk warning.
- Unit: 5 files / 26 tests passed.
- Chrome E2E: 68 assertions / 9 screenshots / 3 `won` / 0 page or console errors.
- AMBP verifier: 1,252/1,252 `STRUCTURAL_PASS_ONLY`;
  `can_accept_mission=false`.
- Structural mutations: 49/49 rejected on serial rerun.
- Product mutations: 5/5 rejected.
- Claims lint: `PASS_LOCAL`; rights: local structural pass with license HOLD;
  secret scan: `CLEAN` on final 312 text files.
- Rebuild parity: `REBUILD_REGRESSION_CONFIRMED` — documented generator emits
  50 rows and drops 10 EXTRA rows versus the 60-row canonical state.
- Mutation concurrency: concurrent execution race confirmed; serial rerun
  green with no game-logic failure.
- AES doctor: explicit `--ckrs-root 0.6.0` -> `VERIFIED_READBACK`; no root ->
  CKRS not checked; explicit 0.7.0 -> `BINDING_MISMATCH`.

## Publication state

- Initial R3 research/evidence commit is prepared on `main`; it does not move
  `v0.1.0` or `v0.1.1` tags and does not rewrite published release assets.
- Remote readback will be stored in `evidence/github/r3-remote-readback.json`
  by the follow-up evidence-only commit, following the repository's existing
  post-release readback convention.
- Claim ceiling remains `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`;
  `host_authenticity_verified=false`.
