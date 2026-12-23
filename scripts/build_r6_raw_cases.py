#!/usr/bin/env python3
"""Generate honest R6 raw case records for all 207 AMBP acceptance cases.

The files live at the exact raw_requirement paths declared by cases.tsv but
record the R6 disposition instead of copying R5's blanket PASS_LOCAL. External
or partial obligations stay explicit as EXTERNAL_GATE_OPEN / LOCAL_PARTIAL.
"""
from __future__ import annotations

import csv
import hashlib
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "AMBP/acceptance/cases.tsv"
OUT = ROOT / "raw"

EXTERNAL_VISUAL_GATES = {"HG08", "HG09", "HG10"}
EXTERNAL_MISSION_REQS = {"REQ-APGGE-024"}
EXTERNAL_VISUAL_REQS = {"REQ-APGGE-014", "REQ-APGGE-016", "REQ-APGGE-017", "REQ-APGGE-050"}
EXTERNAL_CUSTODY_REQS = {"REQ-APGGE-049"}
PARTIAL_A_REQS = {"REQ-APGGE-047"}
PARTIAL_CASES = {"AC-R3-F11", "AC-R5-F11", "AC-R5-F12"}


def sha_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def classify(row: dict[str, str]) -> tuple[str, list[str], str]:
    cid = row["case_id"]
    gate = row["gate"]
    reqs = {r.strip() for r in row["requirement_ids"].split(",") if r.strip()}
    if gate == "HG15" or reqs & EXTERNAL_MISSION_REQS or cid.startswith("AC-R5-F09"):
        return (
            "EXTERNAL_GATE_OPEN",
            [
                "AMBP/r6/EXTERNAL-GATES.md",
                "AMBP/r6/FINDINGS.tsv",
                "evidence/loop/r6/verify-r6.json",
            ],
            "Authentic AES FSAR/trusted-runner/same-digest Mission Gate is external and not claimed locally.",
        )
    if cid in {"AC-BENCH-C"} or reqs & EXTERNAL_CUSTODY_REQS:
        return (
            "EXTERNAL_CUSTODY_OPEN",
            [
                "evidence/loop/r6/benchmark-c-audit.json",
                "evidence/loop/r6/benchmark-c-browser-journey.json",
                "AMBP/r6/EXTERNAL-GATES.md",
                "evidence/loop/r6/verify-r6.json",
            ],
            "Benchmark C is a local simulated fixture only (sealed=false); local real-keyboard browser journey (win/rest/save-load/replay) passes, but external custodian/unseen evaluation remains open.",
        )
    if gate in EXTERNAL_VISUAL_GATES or reqs & EXTERNAL_VISUAL_REQS:
        return (
            "EXTERNAL_GATE_OPEN",
            [
                "evidence/loop/r6/visual-oracle.json",
                "AMBP/r6/EXTERNAL-GATES.md",
                "AMBP/r6/FINDINGS.tsv",
                "evidence/loop/r6/verify-r6.json",
            ],
            "Local PNG/metric self-check is structural only; independent blind visual/semantic judge is external and not claimed.",
        )
    if cid in PARTIAL_CASES or reqs & PARTIAL_A_REQS:
        return (
            "LOCAL_PARTIAL",
            [
                "evidence/loop/r6/benchmark-a.json",
                "evidence/loop/r6/benchmark-a-failure-retry-save.json",
                "AMBP/r6/FINDINGS.tsv",
                "evidence/loop/r6/verify-r6.json",
            ],
            "Benchmark A real-keyboard success/failure/retry/save evidence exists locally; 600-1200s full content remains open.",
        )
    return (
        "LOCAL_STRUCTURAL_PASS",
        [
            "evidence/loop/r6/verify-r6.json",
            "evidence/loop/r6/verify-ambp-r5.json",
            "AMBP/r6/SELF-CHECK-REPORT.md",
        ],
        "Local structural/executable evidence only (TEST_ENV_ONLY); not formal external acceptance.",
    )


def main() -> int:
    rows = list(csv.DictReader(CASES.open(encoding="utf-8", newline=""), delimiter="\t"))
    if len(rows) != 207:
        raise SystemExit(f"expected 207 cases, got {len(rows)}")
    generated_at = datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    counts: Counter[str] = Counter()
    index = []
    for row in rows:
        status, refs, boundary = classify(row)
        counts[status] += 1
        payload = {
            "schema_version": 1,
            "kind": "APGGE_R6_RAW_CASE_RECORD",
            "case_id": row["case_id"],
            "gate": row["gate"],
            "requirement_ids": [r.strip() for r in row["requirement_ids"].split(",") if r.strip()],
            "task_id": row["task_id"],
            "oracle": row["oracle"],
            "expected": row["expected"],
            "r5_declared_state": row["state"],
            "r6_status": status,
            "claim_boundary": boundary,
            "evidence_refs": [r for r in refs if (ROOT / r).is_file()],
            "missing_evidence_refs": [r for r in refs if not (ROOT / r).is_file()],
            "generated_at": generated_at,
            "verified_by": "scripts/build_r6_raw_cases.py + scripts/verify_r6.py",
        }
        payload_bytes = json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True).encode("utf-8")
        payload["record_sha256"] = sha_bytes(payload_bytes)
        path = ROOT / row["raw_requirement"]
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        index.append({
            "case_id": row["case_id"],
            "raw_path": row["raw_requirement"],
            "r6_status": status,
            "evidence_refs": payload["evidence_refs"],
            "record_sha256": payload["record_sha256"],
        })
    idx = {
        "schema_version": 1,
        "kind": "APGGE_R6_RAW_CASE_INDEX",
        "case_count": len(rows),
        "status_counts": dict(sorted(counts.items())),
        "cases": index,
        "claim_boundary": "Honest R6 per-case evidence records; external/partial obligations are not marked PASS.",
        "generated_at": generated_at,
    }
    (OUT / "INDEX.json").write_text(json.dumps(idx, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"cases": len(rows), "status_counts": idx["status_counts"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
