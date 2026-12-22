#!/usr/bin/env python3
"""Project the exact APGGE requirement/case TSVs into the single OpenSpec spec."""

from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ACC = ROOT / "AMBP" / "acceptance"
OUT = ROOT / "AMBP" / "openspec" / "changes" / "build-apgge" / "specs" / "apgge" / "spec.md"


def read(name: str) -> list[dict[str, str]]:
    with (ACC / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def main() -> int:
    reqs = read("requirements.tsv")
    cases = read("cases.tsv")
    gates = read("hard-gates.tsv")
    by_req: dict[str, list[dict[str, str]]] = {}
    for c in cases:
        for rid in [x.strip() for x in c["requirement_ids"].split(",") if x.strip()]:
            by_req.setdefault(rid, []).append(c)

    out: list[str] = [
        "# APGGE Behavioral Specification",
        "",
        "Mission: `APGGE`  ",
        "Revision: `2026.12.23-r1-apgge-ambp`  ",
        "Authority: Owner > AES sole control plane > this specification and compiled AMBP  ",
        "Evidence boundary: all case states are pre-implementation `NOT_RUN`; structural checks are `STRUCTURAL_PASS_ONLY` and cannot accept a game product.",
        "",
        "## Normative Language",
        "",
        "`SHALL` requirements below are projected one-to-one from `AMBP/acceptance/requirements.tsv`. Cases are exact-set projections from `AMBP/acceptance/cases.tsv`. A `NOT_RUN`, `MISSING`, `FAIL`, `SKIPPED`, or `STALE` case SHALL NOT count as pass. Weighted quality scores SHALL NOT compensate for any failed Hard Gate.",
        "",
        "## Hard Gate Index",
        "",
        "| Gate | Exact acceptance | Must reject |",
        "|---|---|---|",
    ]
    for g in gates:
        out.append(f"| {g['id']} | {g['exact_acceptance_and_raw']} | {g['must_reject']} |")
    out += ["", "## Requirements", ""]
    for r in reqs:
        out.extend([
            f"### Requirement: {r['id']}",
            "",
            f"The APGGE engineering system SHALL satisfy: {r['text']}",
            "",
            f"Mapping: intents `{r['intents']}`; Hard Gates `{r['hard_gates']}`; Work Packages `{r['work_packages']}`; Oracle `{r['oracle']}`.",
            "",
            "#### Acceptance scenarios",
            "",
        ])
        for c in by_req.get(r["id"], []):
            out.extend([
                f"- **{c['case_id']}** ({c['gate']}, task `{c['task_id']}`, state `{c['state']}`): {c['expected']} Raw expectation: `{c['raw_requirement']}`.",
            ])
        if not by_req.get(r["id"]):
            out.append("- No scenario is allowed: missing coverage SHALL fail closed.")
        out.append("")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(out).rstrip() + "\n", encoding="utf-8")
    print(f"wrote {OUT} ({len(reqs)} requirements, {len(cases)} cases)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
