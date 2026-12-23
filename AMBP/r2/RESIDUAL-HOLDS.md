# AMBP R2 — Residual Holds and Blockers

All items below remain open and must not be represented as PASS.

| ID | Scope | Status | Owner / next evidence |
|---|---|---|---|
| H-R2-01 | Owner license / distribution rights | `HOLD` — `LICENSE-PENDING.md` remains | Owner chooses license; external legal review |
| H-R2-02 | SBOM/OSV/REUSE/formal HG07 | `HOLD` — local `sbom.json` + notices only | Run OSV/REUSE/legal review; close HG07 with evidence |
| H-R2-03 | Benchmark B Godot legacy Windforge remake | `FAIL / HOLD` — not implemented; web prototype is not B | WP18 authorized Godot profile + rights |
| H-R2-04 | Benchmark C external sealed holdout | `NOT_VERIFIED` — in-repo Signal Vault is not C | WP20 external freeze-before-reveal + sealed evaluator |
| H-R2-05 | 60 PG runtime consumption | `FAIL / NOT_CONSUMED` — numeric calculator catalog only | WP05/06/07 implement or formally N/A with frozen approval |
| H-R2-06 | Reference/Target/Golden freeze and O4/HG10 | `NOT_VERIFIED` — no Owner Target/Golden | WP08a/13/14 freeze target before candidate |
| H-R2-07 | Blind semantic recognition and independent visual judge | `FAIL / NOT_VERIFIED` — proxy metrics only | WP14/15 calibrated judge, A/A/swap, negative fixtures |
| H-R2-08 | Physical target GPU 60 FPS / O6/HG12 | `FAIL / NOT_VERIFIED` — SwiftShader only | WP13a/WP21 target hardware profile, p50/p95/p99/memory |
| H-R2-09 | AES FSAR / Mission Gate / J5 | `HOLD` — no authentic receipt | WP22 trusted runner + same-digest Mission binding |
| H-R2-10 | External providers (Greenware/Blender/Material Maker/LYGIA/DeepSeek) | `CANDIDATE / DEFER / NOT_RUN` | WP03–06/12/14 separate qualification |
| H-R2-11 | Godot legacy / controller / pause / full accessibility | `NOT_IMPLEMENTED` | Future WP; not claimed in 0.1.1 |
| H-R2-12 | Blueprint Compiler 0.5.0 executable runtime | `SKILL_CONTRACT_ONLY` — bundle compiled with pa-ases 0.1.0 | WP00 prove/install 0.5.0 executable or approve pin |
| H-R2-13 | CKRS 0.6.0 vs 0.7.0 dual mount | `0.6.0 live binding verified; 0.7.0 not selected` | Owner/plugin hygiene decision; do not silently switch |
| H-R2-14 | GitHub ruleset/required checks/remote CI readback | `PARTIAL` — CI fixed: `20e266a` run `51213577303` success; v0.1.1 main run `51215958178` success and tag run `51215997687` rerun attempt 2 success; ruleset/branch protection still not verified | Capture ruleset/branch protection readback |
| H-R2-15 | `discovery.json` empty refs and turn locators | `HOLD` — compiler-generated drift | Recompile with locator-bearing sources under approved compiler |
| H-R2-16 | GitHub push and remote readback | `CLOSED_REMOTE_MATCH` — R2 commits and v0.1.1 release commit `a8e9d66` pushed to `shw097-team/APGGE` main; release `v0.1.1` ID `493839990`; asset readback match | Evidence: `evidence/github/r2-remote-readback.json`, `evidence/release/v0.1.1/readback.json`; follow-up evidence commit may advance main without moving tags |

Local structural passes (`verify_ambp.py`, mutations, unit, E2E, manifest)
do not close any item in this table.
