# R6 External / Owner Gates Still Open

These gates cannot be manufactured by APGGE's local verifier. Rows marked
`CLOSED_*` are retained for traceability; all other rows remain open. R5's
`OPTIONAL_NONBLOCKING` table must not be read as a substitute for the original
full-scope acceptance obligations. R6 keeps them explicit and never reports them
as PASS.

| Gate | Original obligation | R6 status | Required authority |
|---|---|---|---|
| EXT-01 | Independent blind visual/semantic review and calibrated judge (HG08-HG10, O3/O4, WP14) | OPEN_EXTERNAL | Qualified independent reviewer/judge; Owner art target approval |
| EXT-02 | Reference/Target/Golden separation with external immutable anchor | OPEN_EXTERNAL | Owner reference rights + external anchor |
| EXT-03 | Authentic AES full-scope FSAR, trusted runner registration, same-digest Mission Gate (HG15, WP22, REQ-024) | OPEN_EXTERNAL | AES external trust authority / host signature |
| EXT-04 | External independent Benchmark C custodian and unseen package | EXTERNAL_CUSTODY_OPEN (local real-keyboard production browser journey passes and is recorded, but `sealed=false`; local fixture is not unseen custody) | Independent custodian outside candidate repo |
| EXT-05 | Benchmark B CNPGP Windforge old/new paired art review (gameplay/save legacy parity now implemented locally: 40/40 WF cases + scene boot for both profiles) | OPEN_OWNER | Owner / visual reviewer paired art acceptance |
| EXT-06 | Benchmark A 600-1200 second complete journey incl. lose/retry/save/replay | OPEN_LOCAL_SCOPE | Owner-approved scenario scope; local game content expansion |
| EXT-07 | 207 exact-case raw evidence and full evidence-index closure | LOCAL_REBUILD_DONE_PARTIAL_EXTERNAL_OPEN | Rebuild 207 raw records + exact gate union/index is complete locally (173 local structural pass, 3 local partial, 28 external gate open, 3 external custody open) and digest-bound with canonical LF bytes; formal closure of the 34 external/partial cases remains OPEN_EXTERNAL and must not be fabricated |
| EXT-08 | Remote GitHub ruleset/branch protection/required-check administration | CLOSED_2026-12-23_REMOTE_PROTECTION_ACTIVE (main: required checks `APGGE local structural validation (R6 hardening)` + `APGGE local structural gate`, strict=true, force-push/deletion disabled, admin bypass kept) | Repository admin (Owner-authorized credential) |
| EXT-09 | Online OSV vulnerability lookup / real REUSE-equivalent receipt | CLOSED_2026-12-23_REAL_TOOLS (OSV-Scanner 2.8.0 online scan of package-lock.json: 95 packages, 0 vulnerable, exit 0; REUSE 6.3.0 lint compliant=true exit 0 with full copyright/licensing coverage via REUSE.toml + LICENSES/) | Real installed tools: cn-tl-osv-scanner 2.8.0; cn-tl-reuse 6.3.0 |
| EXT-10 | Owner GDD required/N/A triage for PG capability scope and External-First provider budget | OPEN_OWNER | Owner CR / GDD decision |
| EXT-12 | Legal opinion / store submission | OPTIONAL_NONBLOCKING_NOT_CLAIMED | Owner / legal / store |

Locally closed in R6: Benchmark B gameplay/save legacy parity (3 zones, 3
resources, 3 repairs, 3 upgrades, gates, combat, Mire Colossus, extraction,
save v2, deterministic replay; 40/40 WF cases for both art profiles); QA debug
mutator gating (`?qa=1` / localStorage), listener cleanup and scene resource
disposal; Breakwater collected-cell provenance; 207 honest per-case raw records
with exact 15-gate union and 57-requirement evidence index (canonical-LF digests
so Windows and Linux verify identically); Benchmark C real-keyboard production
browser journey (win/rest/save-load/replay, 0 mutators) — external custody
remains open; remote `main` branch protection with required verify/aggregate
checks (EXT-08 closed as remote protection active). These remain local structural
receipts, not formal acceptance; EXT-07's external/partial cases remain open.
Also closed in v0.3.0: EXT-09 online OSV lookup and real REUSE 6.3.0 lint
receipts (raw outputs + canonical-LF digests under `evidence/loop/r6/`), not a
legal opinion or continuous vulnerability guarantee.

R6 local receipts demonstrate local engineering remediation only:
`TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`; `formal_qualification=false`,
`host_authenticity_verified=false`, `can_accept_mission=false`.
