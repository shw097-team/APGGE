#!/usr/bin/env python3
"""Build exact R6 gate union and 207-case evidence index from cases/raw records."""
from __future__ import annotations

import csv
import hashlib
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ACC = ROOT / "AMBP/acceptance"
R6 = ROOT / "AMBP/r6"


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def write_tsv(path: Path, header: list[str], rows: list[list[object]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(header)
        for row in rows:
            w.writerow([str(v).replace("\t", " ").replace("\n", " ") for v in row])


def main() -> int:
    cases = read_tsv(ACC / "cases.tsv")
    if len(cases) != 207:
        raise SystemExit(f"expected 207 cases, got {len(cases)}")
    by_gate: dict[str, list[str]] = defaultdict(list)
    for c in cases:
        by_gate[c["gate"]].append(c["case_id"])
    gates = sorted(by_gate)
    union_rows = [[g, len(sorted(by_gate[g])), ",".join(sorted(by_gate[g]))] for g in gates]
    write_tsv(R6 / "GATE-UNION.tsv", ["gate_id", "exact_case_count", "mandatory_cases"], union_rows)

    r5_rows = {r["gate_id"]: r for r in read_tsv(ACC / "r5-gate-reinforcement.tsv")}
    gap_rows = []
    for g in gates:
        expected = set(by_gate[g])
        r5_listed = {x.strip() for x in r5_rows.get(g, {}).get("mandatory_cases", "").split(",") if x.strip()}
        gap_rows.append([
            g,
            len(expected),
            len(r5_listed),
            ",".join(sorted(expected - r5_listed)),
            ",".join(sorted(r5_listed - expected)),
        ])
    write_tsv(
        R6 / "GATE-UNION-GAPS.tsv",
        ["gate_id", "exact_count", "r5_listed_count", "missing_from_r5", "extra_in_r5"],
        gap_rows,
    )

    raw_index = json.loads((ROOT / "raw/INDEX.json").read_text(encoding="utf-8"))
    raw_by_case = {entry["case_id"]: entry for entry in raw_index["cases"]}
    by_case = {c["case_id"]: c for c in cases}
    index_rows = []
    for case_id in sorted(by_case):
        c = by_case[case_id]
        entry = raw_by_case[case_id]
        p = ROOT / entry["raw_path"]
        # Hash canonical LF bytes: Windows/CRLF checkouts and Linux/LF checkouts
        # must produce the same EVIDENCE-INDEX digest (CI runs on Linux).
        data = p.read_bytes().replace(b"\r\n", b"\n")
        index_rows.append([
            f"R6-CASE-{case_id}",
            case_id,
            c["requirement_ids"],
            c["gate"],
            entry["raw_path"],
            hashlib.sha256(data).hexdigest(),
            len(data),
            entry["r6_status"],
            "R6 raw record; local structural/external open boundary preserved",
        ])
    write_tsv(
        R6 / "EVIDENCE-INDEX.tsv",
        ["evidence_id", "case_id", "requirement_ids", "gate", "path", "sha256", "bytes", "status", "claim_boundary"],
        index_rows,
    )
    reqs = sorted({r.strip() for row in index_rows for r in str(row[2]).split(",") if r.strip()})
    print(json.dumps({"gates": len(gates), "cases": len(index_rows), "requirements_covered": len(reqs), "raw_status_counts": raw_index["status_counts"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
