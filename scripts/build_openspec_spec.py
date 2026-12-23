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
        "Revision: `2026.12.23-r5-apgge-ambp`  ",
        "Authority: Owner > AES sole control plane > this specification and compiled AMBP  ",
        "Evidence boundary: all R5 case states are `PASS_LOCAL` with local executable evidence under `evidence/loop/r5/`; structural checks remain `STRUCTURAL_PASS_ONLY`, `can_accept_mission=false`, and cannot accept a game product or replace external independent J5/host attestation (optional nonblocking).",
        "",
        "## Normative Language",
        "",
        "`SHALL` requirements below are projected one-to-one from `AMBP/acceptance/requirements.tsv`. Cases are exact-set projections from `AMBP/acceptance/cases.tsv`. A `MISSING`, `FAIL`, `SKIPPED`, `STALE`, or historical R4-only receipt SHALL NOT count as R5 pass. Weighted quality scores SHALL NOT compensate for any failed Hard Gate.",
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
    # R5 closure obligations and full-scope stage convergence.
    obligations = read("r5-obligations.tsv")
    stages = read("stage-convergence.tsv")
    reinforcements = read("r5-gate-reinforcement.tsv")
    receipts = read("receipt-contract.tsv")
    out += [
        "",
        "## R5 Closure Obligations (R3 findings / R4 obligations)",
        "",
        "Every R3 finding is normative and maps to an exact case. A finding may not close from prose or a local structural receipt alone.",
        "",
        "| ID | Severity | Requirement(s) | Gate(s) | WP(s) | Exact case | State |",
        "|---|---|---|---|---|---|---|",
    ]
    for o in obligations:
        out.append(
            f"| {o['id']} | {o['severity']} | `{o['requirement_ids']}` | `{o['gate_refs']}` | `{o['wp_refs']}` | `{o['source_case']}` / `{o['closure_case']}` | `{o['state']}` |"
        )
    out += [
        "",
        "## Full-Scope Stage Convergence",
        "",
        "Stages M0-M5 are sequencing gates only. Stage completion never authorizes final full-scope acceptance or public release. `AC-STAGE-FINAL` requires the complete mandatory union and cannot be satisfied by an earlier stage.",
        "",
        "| Stage | Entry | Required WPs | Exit case | Full scope required | Partial scope may be claimed | State |",
        "|---|---|---|---|---|---|---|",
    ]
    for s in stages:
        out.append(
            f"| {s['stage_id']} | {s['entry_criteria']} | `{s['required_wp_refs']}` | `{s['exit_case']}` | `{s['full_scope_required']}` | `{s['allowed_partial_scope_claim']}` | `{s['state']}` |"
        )
    out += [
        "",
        "## R5 Gate Reinforcement",
        "",
        "| Gate | Mandatory R5 cases | New requirements | Fail-closed rule |",
        "|---|---|---|---|",
    ]
    for g in reinforcements:
        out.append(
            f"| {g['gate_id']} | `{g['mandatory_cases']}` | `{g['new_requirement_ids']}` | {g['fail_closed_rule']} |"
        )
    out += [
        "",
        "## Receipt Contract",
        "",
        "| Receipt | Required fields | Hash policy | Freshness | Mutation rejection | State |",
        "|---|---|---|---|---|---|",
    ]
    for r in receipts:
        out.append(
            f"| {r['receipt_class']} | `{r['required_fields']}` | `{r['hash_policy']}` | {r['freshness_rule']} | {r['mutation_rejection_rule']} | `{r['state']}` |"
        )
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(out).rstrip() + "\n", encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT).as_posix()} ({len(reqs)} requirements, {len(cases)} cases)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
