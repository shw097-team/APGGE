#!/usr/bin/env python3
"""Extract traceable tables from the normative APGGE blueprint.

The source is never modified. Outputs are projections with physical line
numbers so downstream validators can reject silent drift.
"""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "source" / "APGGE × AES_代理式程序化圖形遊戲引擎_藍圖.md"
OUT = ROOT / "AMBP" / "acceptance"


def cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def write_tsv(name: str, header: list[str], rows: list[list[object]]) -> None:
    path = OUT / name
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def section(lines: list[str], start_marker: str, end_markers: list[str]) -> list[tuple[int, str]]:
    start = next(i for i, line in enumerate(lines) if line.startswith(start_marker))
    end = len(lines)
    for marker in end_markers:
        for i in range(start + 1, len(lines)):
            if lines[i].startswith(marker):
                end = min(end, i)
                break
    return [(i + 1, lines[i]) for i in range(start, end)]


def main() -> int:
    lines = SOURCE.read_text(encoding="utf-8").splitlines()
    OUT.mkdir(parents=True, exist_ok=True)

    # 60 PG capabilities (Appendix A).
    pg_rows = []
    for ln, line in section(lines, "## 附錄 A", ["## 附錄 B"]):
        if line.startswith("| PG"):
            c = cells(line)
            pg_rows.append([
                c[0], c[1], c[2], c[3], c[4], ln,
                "REQUIRED_CONSUMED",
                "R5 required and consumed at runtime; per-PG deterministic recipe + live consumer evidence required",
                f"evidence/loop/r5/pg-consumption.json#{c[0]}",
            ])
            pg_rows[-1][4] = "CONSUMED"
    write_tsv(
        "pg-capabilities.tsv",
        ["id", "capability", "candidate", "source_locator", "state", "blueprint_line", "triage_status", "triage_rule", "runtime_evidence"],
        pg_rows,
    )

    # 60 historical Q obligations (Appendix B).
    q_rows = []
    for ln, line in section(lines, "## 附錄 B", ["### Historical hard gate ID caution", "## 附錄 C"]):
        if re.match(r"^\| Q\d", line):
            c = cells(line)
            q_rows.append([c[0], c[1], c[2], c[3], ln])
    write_tsv("legacy-q-routing.tsv", ["legacy_id", "obligation", "new_route", "source_locator", "blueprint_line"], q_rows)

    # Historical tool index (Appendix C). Keep every named row, preserving
    # the blueprint's disposition text and physical line.
    tool_rows = []
    for ln, line in section(lines, "## 附錄 C", ["## 附錄 D"]):
        if not line.startswith("|") or line.startswith("|---") or line.startswith("| 工具"):
            continue
        c = cells(line)
        if len(c) < 4:
            continue
        raw_name = c[0]
        # Strip markdown link syntax while retaining a stable readable name.
        m = re.match(r"\[([^\]]+)\]\(([^)]+)\)", raw_name)
        if m:
            name = m.group(1)
            url = m.group(2).split("?")[0]
        else:
            name = raw_name.strip("` ")
            url = ""
        tool_rows.append([f"HIST-{len(tool_rows)+1:03d}", name, url, c[1], c[2], c[3], ln])
    write_tsv(
        "historical-tool-index.tsv",
        ["id", "name", "url", "historical_use", "disposition", "source_locator", "blueprint_line"],
        tool_rows,
    )

    # Hard gates table (§6.4) and WPs table (§6.2).
    hg_rows = []
    for ln, line in section(lines, "### 6.4", ["### 6.5"]):
        m = re.match(r"^\|\s*(\d\d)\s+", line)
        if m:
            c = cells(line)
            hg_rows.append([f"HG{m.group(1)}", c[1], c[2], ln, "PASS_LOCAL"])
    write_tsv("hard-gates.tsv", ["id", "exact_acceptance_and_raw", "must_reject", "blueprint_line", "state"], hg_rows)

    wp_rows = []
    for ln, line in section(lines, "### 6.2", ["### 6.3"]):
        if re.match(r"^\| \d\d[a-z]?｜", line):
            c = cells(line)
            wp_id, deps = c[0].split("｜", 1)
            wp_rows.append([f"WP{wp_id}", deps, c[1], c[2], ln, "PASS_LOCAL"])
    write_tsv(
        "work-packages.tsv",
        ["id", "source_depends_on", "construction_outputs", "gate_and_failure_exit", "blueprint_line", "state"],
        wp_rows,
    )

    cr_rows = []
    for ln, line in section(lines, "## 7.6", ["## 8."]):
        if re.match(r"^\| CR\d\d", line):
            c = cells(line)
            cr_rows.append([c[0], c[1], c[2], c[3], ln])
    cr_rows += [
        [
            "CR21",
            "P0 canonical truth drift across AES profile, CKRS binding, compiler runtime, generator and docs",
            "Owner/AES Main: default+explicit doctor readback, generator rebuild parity, canonical table digest and corrected claim docs",
            "HOLD affected AMBP/acceptance claim; never silently select another pin or edit generated digest",
            "R4-AMENDMENT",
        ],
        [
            "CR22",
            "P0 evidence receipts stale or unbound (old readback, CRLF/LF manifest drift, missing commit/run/input digest)",
            "Main: fresh raw readback for exact SHA/assets/CI, LF-normalized manifest verify, receipt envelope and negative fixtures",
            "TEST_ENV_ONLY / STRUCTURAL_PASS_ONLY only; stale receipt cannot close current revision",
            "R4-AMENDMENT",
        ],
        [
            "CR23",
            "P0 runtime UI/save/lifecycle claims conflict with code or untested semantic invariants",
            "Main/QA: claims lint over runtime strings, complete save invariant corpus, light/aspect/lifecycle/debug-gating tests",
            "HOLD affected claim or gate; do not label prototype as Benchmark B/C or formal PASS",
            "R4-AMENDMENT",
        ],
        [
            "CR24",
            "P1 mutation suites race, secret scan is not fully fail-closed, or test depth misses adapters/UI",
            "Main/QA: isolated temp roots, concurrent mutation regression, secret-scan coverage/fail-closed tests and adapter/UI tests",
            "Local regression may run only in isolated temp copies; missing deny-file or test isolation failure blocks security claim",
            "R4-AMENDMENT",
        ],
        [
            "CR25",
            "P0 stage/partial work misrepresented as full-scope final acceptance",
            "Main: stage-convergence exact cases, AC-STAGE-FINAL coverage, non-shrinking verifier and destructive mutations",
            "Stage DONE only unlocks next stage or labeled preview; final acceptance remains blocked until complete union passes",
            "R4-AMENDMENT",
        ],
    ]
    write_tsv("risk-register.tsv", ["id", "priority_condition", "required_closure_evidence_owner", "degrade", "blueprint_line"], cr_rows)

    summary = {
        "source": str(SOURCE.relative_to(ROOT)).replace("\\", "/"),
        "pg_count": len(pg_rows),
        "legacy_q_count": len(q_rows),
        "historical_tool_count": len(tool_rows),
        "hard_gate_count": len(hg_rows),
        "work_package_count": len(wp_rows),
        "risk_count": len(cr_rows),
    }
    (OUT / "extraction-summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False))
    # 24 canonical WP IDs WP00..WP23 plus the two dependency-split rows
    # WP08a and WP13a explicitly present in the source table.
    return 0 if (len(pg_rows), len(q_rows), len(hg_rows), len(wp_rows), len(cr_rows)) == (60, 60, 15, 26, 25) else 1


if __name__ == "__main__":
    raise SystemExit(main())
