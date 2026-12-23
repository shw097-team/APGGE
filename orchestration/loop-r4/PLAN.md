# PLAN — APGGE AMBP R4 Full-Scope Upgrade

## 1. Method

Use `JIT orchestration + HARNESS + LOOP + dynamic DAG`:

- **JIT**: invoke AES/CKRS/Compiler and verifier capabilities by need; record
  blocked external/provider/GPU/Mission items as HOLD, not removed scope.
- **HARNESS**: Main is sole canonical writer; A1/A2/A3 write only their
  disjoint `workstreams/loop-r4/` files.
- **LOOP**: inspect current truth -> design upgrade -> implement canonical
  AMBP -> compile -> adversarial test -> repair -> regression -> promote.
- **Dynamic DAG**: acyclic task dependencies; no stage can collapse final
  mandatory scope.

## 2. Stages

| Stage | Purpose | Outputs | Exit gate |
|---|---|---|---|
| R4-L0 | Mount toolchain and lock sources | `GOAL-CARD.json`, evidence/toolchain/r4 | AES/CKRS/Compiler identity readback |
| R4-L1 | Parallel design/review lanes | `workstreams/loop-r4/A1..A3` | all design obligations mapped |
| R4-L2 | Upgrade canonical AMBP data + scripts | `AMBP/acceptance/*`, `scripts/*` | generator rebuild parity |
| R4-L3 | Rewrite PACKs/master/OpenSpec/r4 overlay | `AMBP/blueprint/*`, `AMBP/r4/*` | coherent full-scope revision |
| R4-L4 | Compile bundle and run adversarial checks | `AMBP/bundle/*`, `evidence/loop/r4/*` | compile + verifier + mutations green |
| R4-L5 | Promote and publish | `AMBP/r4/*AUTHORIZATION*`, manifests, GitHub | remote readback matches |

## 3. Non-Negotiable Scope Rule

Stages M0–M5 are execution-order gates only. Stage completion MAY authorize the
next stage and may produce a labeled preview; it SHALL NOT authorize final
mission acceptance, public product release, or removal of any remaining WP,
PG, gate, benchmark or formal evidence obligation. `AC-STAGE-FINAL` must pass
over the complete mandatory set before full acceptance.

## 4. Claim Boundary

R4 promotes the **AMBP contract** to `MAIN_PRIMARY_EXECUTABLE_CONSTRUCTION`.
It does not promote the existing v0.1.1 game slice to full blueprint completion,
does not create an AES Mission receipt, and does not move any release tag.
