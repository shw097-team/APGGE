# PLAN — APGGE LOOP R3 Deep RCA and Full-Scope Solution Research

## 1. Method

This loop uses `JIT orchestration + HARNESS + LOOP + dynamic DAG`.

- **JIT orchestration**: activate only capabilities needed by this research
  mission. Read AES/CKRS identity and source evidence, run local gates, and
  route external-provider / physical-GPU / formal-FSAR work to explicit HOLD.
- **HARNESS**: Main is the sole canonical writer. A1/A2/A3 are isolated
  research lanes with disjoint write scopes and no merge or signing authority.
- **LOOP**: read truth -> independent audit -> red discovery -> minimal repair
  proposal -> same-oracle regression -> fresh evidence -> integrated report.
- **Dynamic DAG**: dependencies, review gates and evidence obligations are
  explicit and acyclic; blocked external gates stay blocked instead of being
  represented as PASS.

## 2. Work Stages

| Stage | Objective | Outputs | Exit condition |
|---|---|---|---|
| L0 Govern | Mount AES/CKRS, read cross-session HANDOFFs, lock sources | `GOAL-CARD.json`, AES/CKRS readback, hash ledger | version/tree/hash match |
| L1 Parallel RCA | A1 product/runtime/PG; A2 toolchain/governance/rights; A3 acceptance/evidence | `workstreams/loop-r3/A1..A3` | locator-backed findings and UNVERIFIED list |
| L2 Fresh Gates | Re-run build, unit, E2E, AMBP verifier, mutation suites, claims/rights/secret | `evidence/loop/r3/*` | green or preserved red evidence |
| L3 Integrate | Cross-check both reports, blueprint, AMBP r2 and fresh runs | findings/RCA table, `AMBP/r3/*` | every flaw has causal claim, severity, remediation, oracle |
| L4 Report | Write full solution research report | `docs/R3-RCA-FULL-SCOPE-SOLUTION-REPORT.md` | scope, sequence, gates, owners, stop/rollback rules complete |
| L5 Publish Evidence | Build deliverable/report manifests, secret scan, commit, push, remote readback | root manifest, `evidence/github/r3-remote-readback.json` | remote SHA/worktree match and claim boundary preserved |

## 3. Parallel Lanes

| Lane | Role | Write Scope | Required Result |
|---|---|---|---|
| A1 | Product/runtime/PG auditor | `workstreams/loop-r3/A1-product-runtime-rca.md` | real implemented capabilities, 60 PG gap, A/B/C comparison, test semantics, code-level flaws |
| A2 | Toolchain/governance/rights auditor | `workstreams/loop-r3/A2-toolchain-governance-rca.md` | TRC truth, AES/Compiler/CKRS binding, rights/CI/claims defects |
| A3 | Acceptance/evidence adversarial reviewer | `workstreams/loop-r3/A3-acceptance-evidence-rca.md` | 35 REQ / 15 HG / 60 PG verification, report cross-check, evidence integrity gaps |
| Main | Canonical writer/integrator | `AMBP/r3/`, `docs/`, `evidence/loop/r3/`, Manifest/Git | integrated RCA, roadmap, fresh evidence, publish |

## 4. Required Conclusions

The report must keep these dimensions separate:

1. Product code actually present and buildable.
2. Local tests or CI evidence actually passing.
3. Scope requirement actually satisfied without substitution.
4. Formal acceptance actually signed by the required independent authority.

## 5. Stop and Degradation Rules

- Missing evidence, rights, host, hardware or authority -> `HOLD` / `BLOCKED`,
  never guessed PASS.
- No AMBP mandatory work package or Hard Gate may be marked complete by prose.
- Any discovered defect is preserved as red evidence before proposing a fix.
- Product/release artifacts remain untouched unless an Owner-approved repair
  changes their canonical scope.
- The current answer is a research/remediation report, not a product release;
  pushing evidence must not move existing release tags.
