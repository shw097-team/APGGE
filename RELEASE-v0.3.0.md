# APGGE 0.3.0 — Real Online OSV Lookup + Real REUSE 6.3.0 Compliance Receipts

Release date: 2026-12-23  
Base: APGGE 0.2.0 / AMBP `2026.12.23-r5-apgge-ambp`; supersedes 0.2.1–0.2.9 iterations.  
Claim scope: local `TEST_ENV_ONLY` / `STRUCTURAL_PASS_ONLY`.

## Added/fixed in 0.3.0

- **Real online OSV vulnerability lookup (EXT-09 OSV part closed):**
  installed `OSV-Scanner 2.8.0` (`osv-scalibr 0.5.4`) was run online against
  `package-lock.json` with `scan source --lockfile package-lock.json
  --all-packages --format json --verbosity error`. Actual result: exit 0,
  **95 locked packages scanned, 0 packages with vulnerabilities**. Raw output:
  `evidence/loop/r6/osv-online-scan.json`; digest-bound summary:
  `evidence/loop/r6/osv-online-lookup.json` (includes lockfile SHA-256 and raw
  output SHA-256).
- **Real REUSE 6.3.0 compliance receipt (EXT-09 REUSE part closed):**
  added `REUSE.toml`, `LICENSES/MIT.txt` and
  `LICENSES/LicenseRef-Owner-Controlled-Input.txt`. Real `reuse 6.3.0`
  (`python -m reuse lint --json`) exits 0 with `compliant=true`, every scanned
  file having copyright and licensing information; `source/**` is explicitly
  `LicenseRef-Owner-Controlled-Input` (Owner-controlled reference inputs,
  excluded from MIT relicensing). Raw output: `evidence/loop/r6/reuse-lint-raw.json`;
  digest-bound summary: `evidence/loop/r6/reuse-lint.json`.
- **Rights verifiers strengthened:** `scripts/verify_rights.py` validates
  REUSE metadata, the OSV receipt (package counts, zero vulnerabilities,
  lockfile/raw digests) and the REUSE receipt (exit 0, compliant, full file
  coverage, raw digest); `scripts/verify_r6.py` adds two real-tool checks and
  now runs **106/106** `STRUCTURAL_PASS_ONLY`.
- **Boundary preserved:** these are real local tool receipts, not a legal
  opinion, continuous vulnerability guarantee or external certification.
  External legal opinion/store submission remains `OPTIONAL_NONBLOCKING` and
  not claimed.
- **Carried R6 0.2.5–0.2.9 deliverables:** Benchmark C real-keyboard production
  browser journey, active remote `main` branch protection with required CI
  checks, canonical-LF cross-OS evidence index, 多子代理並行協作 parallel audit
  lanes A1–A4, Benchmark B Godot 4.8 legacy-parity remake (40/40 WF cases +
  both art profiles), Benchmark A success and failure/retry/save journeys,
  QA mutator gating, listener/resource disposal, Breakwater provenance, 60/60
  live PG runtime, raw-PNG visual self-check, secret history scan and parity
  gate.

## Verification snapshot

- Build PASS; unit **44 passed / 8 files**; E2E 68 assertions / 9 screenshots.
- R6 verifier **106/106** `STRUCTURAL_PASS_ONLY`; R5 historical verifier 1986/1986.
- R6 mutations **8/8**; product mutations **8/8**; R5 structural mutations 85/85.
- Real OSV-Scanner 2.8.0 online lookup: 95 packages, 0 vulnerabilities, exit 0.
- Real REUSE 6.3.0 lint: compliant=true, exit 0, full copyright/licensing
  coverage on the committed tree.
- Benchmark B **40/40 WF cases + 1 scene boot** for both art profiles.
- Benchmark C local browser journey PASS_LOCAL (47 key events, won turn 12/26);
  `sealed=false`, external custody remains open.
- Benchmark A success/restart and failure/retry/save journeys pass; production
  pages expose zero mutators.
- R6 PG consumption 60/60 live objects, 10/group, zero anchor-only.
- Hardware capture GTX 1080 ANGLE/D3D11; 74/74 local structural visual checks;
  independent visual acceptance=false.
- Remote `main` branch protection active with required verify + aggregate CI
  checks; GitHub Actions on the v0.3.0 release commit: Linux CI success on both
  push runs (run IDs in `evidence/loop/r6/remote-readback.json`).

## Open gates

Independent blind visual/semantic review, external oracle anchor, authentic AES
FSAR/Mission Gate, external Benchmark C custodian/unseen evaluation, paired
old/new human art review for Benchmark B, 600-1200s Benchmark A complete
journey, formal closure of externally gated/partial raw cases, R5 canonical
table migration decision, Owner GDD/provider triage and external legal
opinion/store remain open (`AMBP/r6/EXTERNAL-GATES.md`).
`formal_qualification=false`, `host_authenticity_verified=false`,
`can_accept_mission=false`.
