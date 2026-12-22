# AMBP r1 — Conflicts, Links and Blockers

## Resolved Internal Conflicts

| Conflict | Resolution in this AMBP |
|---|---|
| Greenfield vs CNPGP fork | Greenfield APGGE; licensed whitelist migration only |
| Three.js main vs Godot/Windforge | stock Three Web main; Godot only authorized B legacy profile |
| Greenware candidate vs Blender fallback | Greenware P0 candidate; Blender bake+GLB same-Oracle fallback |
| DeepSeek visual candidate vs MiMo-Pro | DeepSeek candidate and calibrated only; MiMo-Pro non-essential DEFER |
| Strict Code-Native vs hybrid timing | strict is official mode; hybrid labeled/rights-gated, never counts as strict |
| Milestone slices vs full delivery | M0–M5 only schedule execution; final A/B/C, WPs, 60 PG, 15 HG all mandatory |
| 60 PG vs 60 Q vs 15 HG | separate tables and routes; no cross-substitution |
| Reference vs Target vs Golden | distinct artifacts with freeze-before-candidate rule |
| Visual score vs hard failure | weighted score diagnostic only; no compensation |
| Spec/AMBP source | one OpenSpec behavioral spec projected into four PACKs and bundle digest |

## Open Blockers / Holds (Fail-Closed by Scope)

| ID | Scope affected | Status | Owner / next evidence |
|---|---|---|---|
| H-01 | CKRS live binding | `BINDING_MISMATCH` 0.7.0 vs 0.6.0 pin | WP00/AES Owner decision or approved pin |
| H-02 | Blueprint Compiler 0.5.0 executable | skill-only; runtime 0.1.0 used | WP00 install/prove 0.5.0 runtime if strict executable claim required |
| H-03 | AES integrated loop / Mission | `loop status` FSOC anchor mismatch; no APGGE Mission receipt | WP22 trusted runner and authentic AES receipt |
| H-04 | Rights/licensing/SBOM | NOT_RUN | WP00/WP03/WP21; quarantine unknown assets |
| H-05 | External technical evidence independence | partial/UNVERIFIED | WP03 CKRS direct/challenge; CR13/16/18 |
| H-06 | Tool/provider qualification | Greenware/ThreeNative/Blender/Material Maker/Playwright/etc TRC NOT_RUN | WP03–06/WP12 |
| H-07 | Visual judge and calibration | NOT_RUN | WP14/WP15; visual gates cannot PASS |
| H-08 | Target hardware/GPU profile | NOT_RUN | WP00/WP13a/WP21 |
| H-09 | Protected ruleset/reporter App/merge queue | NOT_CONFIGURED/NOT_VERIFIED | WP21/WP22 Owner-approved settings readback |
| H-10 | A/B/C game builds and sealed holdout | NOT_RUN | WP17–WP20 |
| H-11 | Package public game release | not authorized | Owner artifact/target/visibility decision |

## Link Integrity

- Every requirement links to ≥1 intent, ≥1 Hard Gate, ≥1 case, ≥1 WP.
- Every intent is referenced; every case gate is one of HG01–HG15; every case
  task is a valid WP/split; PG case union is exact PG01–PG60.
- Every top-level task dependency exists; bundle DAG has one root WP00 and no
  cycles/orphans.
- No unresolved placeholder marker exists in canonical documentation.

## Optional / Non-blocking

External independent evaluation, J5/host signature, public game release,
commercial platform integration and optional model providers do not block AMBP
execution or a private playable demo, but remain explicit Owner decisions and
cannot be claimed as PASS.
