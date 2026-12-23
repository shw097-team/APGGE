#!/usr/bin/env python3
"""Fail-closed R5 claim/status consistency lint for APGGE."""
from __future__ import annotations
import csv, json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
FORBIDDEN_CLAIMS = ["60 FPS RENDER LOOP", "six-oracle formal acceptance", "complete, buildable, playable reference implementation of the blueprint", "no pending product gate", "formal Mission acceptance PASS", "host_authenticity_verified=true", "can_accept_mission=true"]
FORBIDDEN_STATES = {"NOT_RUN", "PLANNED", "HOLD", "FAIL", "FAIL_CLOSED", "NOT_VERIFIED", "PARTIAL", "BLOCKED", "PENDING", "DEFERRED", "CANDIDATE"}
def tsv(path: Path): return list(csv.DictReader(path.open(encoding="utf-8", newline=""), delimiter="\t"))
def main() -> int:
    errors: list[str] = []
    acc = ROOT / "AMBP/acceptance"
    for f in ("requirements.tsv", "cases.tsv", "r5-obligations.tsv", "stage-convergence.tsv", "r5-gate-reinforcement.tsv", "toolchain-coverage.tsv", "trc-ledger.tsv", "pg-capabilities.tsv", "optional-external.tsv"):
        if not (acc / f).is_file(): errors.append(f"MISSING:{f}")
    if (acc/"requirements.tsv").is_file():
        rows = tsv(acc/"requirements.tsv")
        if len(rows) != 57: errors.append(f"REQ_COUNT:{len(rows)}")
        if any(r.get("state") != "PASS_LOCAL" for r in rows): errors.append("REQ_STATE_NOT_PASS_LOCAL")
    if (acc/"cases.tsv").is_file():
        rows = tsv(acc/"cases.tsv")
        if len(rows) != 207 or len({r["case_id"] for r in rows}) != 207: errors.append(f"CASE_COUNT:{len(rows)}")
        if any(r.get("state") != "PASS_LOCAL" for r in rows): errors.append("CASE_STATE_NOT_PASS_LOCAL")
    if (acc/"pg-capabilities.tsv").is_file():
        rows = tsv(acc/"pg-capabilities.tsv")
        if len(rows) != 60: errors.append(f"PG_COUNT:{len(rows)}")
        if any(r.get("state") != "CONSUMED" or r.get("triage_status") != "REQUIRED_CONSUMED" for r in rows): errors.append("PG_STATE_NOT_CONSUMED")
    if (acc/"stage-convergence.tsv").is_file():
        if any(r.get("state") != "PASS_LOCAL" for r in tsv(acc/"stage-convergence.tsv")): errors.append("STAGE_STATE_NOT_PASS_LOCAL")
    if (acc/"r5-obligations.tsv").is_file():
        if any(r.get("state") != "CLOSED_LOCAL" for r in tsv(acc/"r5-obligations.tsv")): errors.append("OBLIGATION_NOT_CLOSED_LOCAL")
    if (acc/"toolchain-coverage.tsv").is_file():
        bad = [r["id"] for r in tsv(acc/"toolchain-coverage.tsv") if r.get("state") in FORBIDDEN_STATES or r.get("disposition") in FORBIDDEN_STATES]
        if bad: errors.append(f"TOOL_FORBIDDEN_STATE:{bad[:5]}")
    if (acc/"trc-ledger.tsv").is_file():
        allowed = {"CONTROL_VERIFIED_LOCAL","PROBED_LOCAL","CONSUMED_LOCAL","CONSUMED_LOCAL_TARGET_GPU","ADAPTER_CONSUMED_LOCAL","STANDBY_VERIFIED_LOCAL"}
        if any(r.get("claim_state") not in allowed for r in tsv(acc/"trc-ledger.tsv")): errors.append("TRC_CLAIM_STATE_INVALID")
    if (acc/"optional-external.tsv").is_file():
        rows = tsv(acc/"optional-external.tsv")
        if any(r.get("classification") != "OPTIONAL_NONBLOCKING" or r.get("blocking_gate","").strip() for r in rows): errors.append("OPTIONAL_EXTERNAL_INVALID")
        if any(r.get("claimed_status") == "PASS" for r in rows): errors.append("OPTIONAL_EXTERNAL_FALSE_CLAIM")
    # Current docs/menu must not reuse forbidden overclaims or unconsumed PG wording.
    scan = [ROOT/"README.md", ROOT/"AGENTS.md", ROOT/"HANDOFF.md", ROOT/"CLOSEOUT.md", ROOT/"src/main-menu.ts", ROOT/"public/PLAYABLE-README.txt"]
    for p in scan:
        if not p.is_file(): continue
        text = p.read_text(encoding="utf-8", errors="ignore")
        low = text.lower()
        for phrase in FORBIDDEN_CLAIMS:
            if phrase.lower() in low: errors.append(f"FORBIDDEN_CLAIM:{p.relative_to(ROOT).as_posix()}:{phrase}")
        if "HG07 PASS" in text or "HG07: PASS" in text: errors.append(f"FALSE_HG07_PASS:{p.relative_to(ROOT).as_posix()}")
        if p.name in ("README.md","AGENTS.md","HANDOFF.md","CLOSEOUT.md") and "2026.12.23-r5-apgge-ambp" not in text: errors.append(f"R5_REVISION_MISSING:{p.name}")
    menu = ROOT/"src/main-menu.ts"
    if menu.is_file():
        mt = menu.read_text(encoding="utf-8")
        if "CONSUMED_BY_RUNTIME" not in mt or "NOT_CONSUMED" in mt or "NOT CONSUMED" in mt: errors.append("MENU_PG_CONSUMPTION_DISCLOSURE_INVALID")
        if "not yet consumed" in mt.lower(): errors.append("MENU_STALE_UNCONSUMED_TEXT")
    # Runtime determinism applies to the whole engine and game code, not just
    # src/games. Match actual calls so explanatory comments are not false hits.
    math_random_call = re.compile(r"Math\s*\.\s*random\s*\(")
    for base in ("src/engine", "src/games"):
        for p in sorted((ROOT/base).rglob("*.ts")):
            if math_random_call.search(p.read_text(encoding="utf-8", errors="ignore")):
                errors.append(f"NONDETERMINISTIC_RUNTIME:{p.relative_to(ROOT).as_posix()}")
    # Historical R4 archive remains labeled R4; current AMBP must be R5.
    src = json.loads((ROOT/"AMBP/sources.json").read_text(encoding="utf-8"))
    if src.get("revision") != "2026.12.23-r5-apgge-ambp": errors.append("SOURCES_REVISION_NOT_R5")
    report = {"schema_version": 1, "kind": "APGGE_R5_CLAIMS_LINT", "verdict": "PASS_LOCAL" if not errors else "FAIL_CLOSED", "ok": not errors, "errors": errors,
              "claim_boundary": "Local consistency lint only; not acceptance or legal qualification."}
    print(json.dumps(report, ensure_ascii=False)); return 0 if not errors else 1
if __name__ == "__main__": raise SystemExit(main())
