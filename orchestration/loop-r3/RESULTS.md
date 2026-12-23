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

- Initial R3 research/evidence commit:
  `1dc702f0dc45c7af8313904b238a0f00f05f49bd` on `main`; it does not move
  `v0.1.0` or `v0.1.1` tags and does not rewrite published release assets.
- GitHub API readback (`evidence/github/r3-remote-readback.json`): remote
  `main` matched the local verified commit; tree had 413 entries; bundle,
  report and findings bytes matched; `DELIVERY-MANIFEST.json` had a known
  CRLF/LF byte mismatch with LF-normalized match (R3-F22). All four `v0.1.1`
  release asset digests matched local files.
- CI for verified commit: run `51266275301` completed with conclusion
  `success`.
- GitHub API readback also confirmed branch `protected=false`, rulesets count
  0, branch protection API 404, and release `immutable=false`; these remain
  open governance holds, not PASS.
- A follow-up evidence-only commit may advance `main` with this readback and
  close the R3 control pack without changing the verified research commit or
  any release tag.
- Claim ceiling remains `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`;
  `host_authenticity_verified=false`.
