#!/usr/bin/env python3
"""Fail-closed claim/status consistency lint for APGGE LOOP R2."""

from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

FORBIDDEN_CLAIMS = [
    "60 FPS RENDER LOOP",
    "60 executable PG recipes",
    "six-oracle evidence pipeline",
    "three complete original games",
    "complete, buildable, playable reference implementation of the blueprint",
    "no pending product gate",
    "62 behaviours",
    "62 Chrome/WebGL E2E assertions",
    "196-file manifest",
    "three distinct original procedural games",
]


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def main() -> int:
    errors: list[str] = []
    r2 = ROOT / "AMBP" / "r2"
    req_path = r2 / "requirements-status.tsv"
    hg_path = r2 / "hard-gates-status.tsv"
    pg_path = r2 / "pg-status.tsv"
    for p in (req_path, hg_path, pg_path, r2 / "ACCEPTANCE-RECONCILIATION.md", r2 / "RESIDUAL-HOLDS.md"):
        if not p.is_file() or p.stat().st_size < 100:
            errors.append(f"MISSING_R2:{p.relative_to(ROOT).as_posix()}")
    if req_path.is_file():
        rows = read_tsv(req_path)
        if len(rows) != 35:
            errors.append(f"REQ_STATUS_COUNT:{len(rows)}")
        if any(r.get("status") == "PASS" for r in rows):
            errors.append("REQ_STATUS_FORBIDDEN_BARE_PASS")
        if any(not r.get("evidence") or not r.get("gap") for r in rows):
            errors.append("REQ_STATUS_EMPTY_EVIDENCE_OR_GAP")
    if hg_path.is_file():
        rows = read_tsv(hg_path)
        if len(rows) != 15:
            errors.append(f"HG_STATUS_COUNT:{len(rows)}")
        if any(r.get("status") == "PASS" for r in rows):
            errors.append("HG_STATUS_FORBIDDEN_BARE_PASS")
    if pg_path.is_file():
        rows = read_tsv(pg_path)
        if len(rows) != 60:
            errors.append(f"PG_STATUS_COUNT:{len(rows)}")
        if any(r.get("status") != "NOT_CONSUMED_NUMERIC_CALCULATOR_ONLY" for r in rows):
            errors.append("PG_STATUS_MUST_REMAIN_UNCONSUMED")

    scan = [
        ROOT / "README.md",
        ROOT / "RELEASE-v0.1.0.md",
        ROOT / "RELEASE-v0.1.1.md",
        ROOT / "CLOSEOUT.md",
        ROOT / "HANDOFF.md",
        ROOT / "docs" / "IMPLEMENTATION-REPORT.md",
        ROOT / "docs" / "releases" / "v0.1.0.md",
        ROOT / "docs" / "releases" / "v0.1.1.md",
        ROOT / "docs" / "reproduction.md",
        ROOT / "src" / "main-menu.ts",
        ROOT / "public" / "PLAYABLE-README.txt",
    ]
    for p in scan:
        if not p.is_file():
            continue
        text = p.read_text(encoding="utf-8", errors="ignore")
        for phrase in FORBIDDEN_CLAIMS:
            if phrase.lower() in text.lower():
                errors.append(f"FORBIDDEN_CLAIM:{p.relative_to(ROOT).as_posix()}:{phrase}")
        if "HG07 PASS" in text or "HG07: PASS" in text:
            errors.append(f"FALSE_HG07_PASS:{p.relative_to(ROOT).as_posix()}")

    for p in sorted((ROOT / "src" / "games").rglob("*.ts")):
        if "Math.random" in p.read_text(encoding="utf-8", errors="ignore"):
            errors.append(f"NONDETERMINISTIC_WORLD:{p.relative_to(ROOT).as_posix()}")

    menu = ROOT / "src" / "main-menu.ts"
    if menu.is_file() and "NOT_CONSUMED" not in menu.read_text(encoding="utf-8"):
        errors.append("MENU_MISSING_UNCONSUMED_PG_DISCLOSURE")

    report = {
        "schema_version": 1,
        "verdict": "PASS_LOCAL" if not errors else "FAIL_CLOSED",
        "errors": errors,
        "claim_boundary": "Local consistency lint only; not acceptance or legal qualification.",
    }
    print(json.dumps(report, ensure_ascii=False))
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
