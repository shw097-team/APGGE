#!/usr/bin/env python3
"""Build the APGGE LOOP R2 truthful acceptance-status projections.

This script projects the frozen AMBP acceptance universe into an additive r2
status overlay. It never edits AMBP/r1 or the compiled bundle.
"""

from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ACC = ROOT / "AMBP" / "acceptance"
OUT = ROOT / "AMBP" / "r2"

REQ_STATUS = {
    "REQ-APGGE-001": ("PARTIAL", "AMBP/r2/ACCEPTANCE-RECONCILIATION.md; tests/unit/*", "Implementation report mapping corrected; full OIRP raw cases remain NOT_RUN"),
    "REQ-APGGE-002": ("PARTIAL", "evidence/implementation/qa-report.json; tests/qa/e2e.mjs", "Three prototypes playable with win/retry; not full benchmark/delivery demo"),
    "REQ-APGGE-003": ("PASS_LOCAL", "AGENTS.md; orchestration/loop-r2/harness-contract.json", "Local control plane only; no formal Mission"),
    "REQ-APGGE-004": ("PASS_LOCAL", "package.json; package-lock.json", "No CNPGP runtime dependency"),
    "REQ-APGGE-005": ("PARTIAL", "orchestration/loop-r2/harness-contract.json; workstreams/loop-r2/A6..A8", "Single Owner/Main; fresh internal subagent review only, no external FSAR"),
    "REQ-APGGE-006": ("PARTIAL", "evidence/loop/r2/aes-doctor-ckrs.json; workstreams/loop-r2/A6-source-ambp-audit.md", "CKRS 0.6.0 readback verified; external claims still historical/UNVERIFIED"),
    "REQ-APGGE-007": ("PARTIAL", "AMBP/acceptance/toolchain-coverage.tsv; AMBP/r2/trc-ledger.json", "Used tools pinned/consumed locally; formal TRC/rollback receipts incomplete"),
    "REQ-APGGE-008": ("PARTIAL", "package.json; evidence/loop/r2/build-after-code-fixes.txt", "Three/TS/Vite/WebGL2 used; target GPU not measured"),
    "REQ-APGGE-009": ("FAIL", "docs/IMPLEMENTATION-REPORT.md", "Godot legacy Benchmark B not implemented"),
    "REQ-APGGE-010": ("FAIL", "AMBP/acceptance/toolchain-coverage.tsv", "Greenware/Blender fallback not consumed; Three code-native substitute only"),
    "REQ-APGGE-011": ("PARTIAL", "src/engine/materials.ts; evidence/implementation/screenshots/", "12 Canvas material families; Material Maker/LYGIA not consumed; no visual art gate"),
    "REQ-APGGE-012": ("FAIL", "src/engine/recipes.ts; src/main-menu.ts", "60 PG numeric calculators unconsumed; no required/N-A disposition or runtime evidence"),
    "REQ-APGGE-013": ("PARTIAL", "src/engine/*; package-lock.json", "Code-native rebuild/no imported assets; PG provenance incomplete"),
    "REQ-APGGE-014": ("FAIL", "docs/GDD.md; docs/ART-DIRECTION.md; evidence/oracle-freeze.json", "No frozen Reference/Target/Golden; Owner target not supplied"),
    "REQ-APGGE-015": ("FAIL", "AMBP/r2/hard-gates-status.tsv; evidence/loop/r2/verify-raw.json", "O1/O2 partial; O3-O6 NOT_VERIFIED; 15 HG not formally executed"),
    "REQ-APGGE-016": ("PARTIAL", "tests/unit/*; tests/qa/e2e.mjs", "Negative save/input tests added; blind semantic negative suite not run"),
    "REQ-APGGE-017": ("PARTIAL", "workstreams/loop-r2/A6..A8; evidence/implementation/review", "Fresh internal subagent lanes; no calibrated independent visual judge"),
    "REQ-APGGE-018": ("PARTIAL", "tests/qa/e2e.mjs; evidence/implementation/qa-report.json", "Real keyboard/HUD paths exercised; A/B still use debug teleport for positioning; no O5 trace/video"),
    "REQ-APGGE-019": ("FAIL", "evidence/implementation/qa-report.json", "SwiftShader only; no target GPU p50/p95/p99/memory profile"),
    "REQ-APGGE-020": ("PARTIAL", "src/games/*/state.ts; tests/unit/*", "Deep fail-closed save validation added; legacy active behavior not tested"),
    "REQ-APGGE-021": ("PARTIAL", "evidence/loop/r2/red/*; evidence/loop/r2/*", "Red-to-green local loop; no LKG rollback/formal EDL receipt"),
    "REQ-APGGE-022": ("FAIL", "src/games/*; docs/IMPLEMENTATION-REPORT.md", "B/C benchmarks not satisfied; three web prototypes only"),
    "REQ-APGGE-023": ("FAIL", "LICENSE-PENDING.md; sbom.json; THIRD_PARTY_NOTICES.md", "Owner license pending; SBOM/notices local only; no formal OSV/REUSE"),
    "REQ-APGGE-024": ("FAIL", "evidence/loop/r2/*", "No AES Mission Gate/FSAR/trusted-runner receipt"),
    "REQ-APGGE-025": ("PARTIAL", ".github/workflows/validate.yml", "Pinned actions/aggregate gate; merge_group/ruleset readback not configured; CI status unverified offline"),
    "REQ-APGGE-026": ("PARTIAL", "orchestration/loop-r2/*", "JIT/HARNESS/LOOP/DAG present; no grant/lease/effect reconciliation receipts"),
    "REQ-APGGE-027": ("PASS_LOCAL", "AMBP/contracts/*.json; scripts/verify_ambp.py", "Five 2020-12 schemas validated structurally; no full instance suite"),
    "REQ-APGGE-028": ("PASS_LOCAL", "package.json; vite.config.ts; tests/qa/e2e.mjs", "Clean build/offline static; no runtime API dependency"),
    "REQ-APGGE-029": ("PARTIAL", "AMBP/acceptance/risk-register.tsv; AMBP/r2/RESIDUAL-HOLDS.md", "Risks recorded; closures remain evidence-gated"),
    "REQ-APGGE-030": ("PASS_LOCAL", "AGENTS.md; orchestration/loop-r2/harness-contract.json", "No second scheduler/daemon/task store/fourth runtime found"),
    "REQ-APGGE-031": ("PARTIAL", "AMBP/acceptance/toolchain-coverage.tsv; AMBP/r2/TOOLCHAIN-DELTA.md", "Named dispositions expanded; many external tools remain CANDIDATE/DEFER/NOT_RUN"),
    "REQ-APGGE-032": ("PASS_LOCAL", "scripts/verify_ambp.py; evidence/loop/r2/verify-raw.json", "Returns STRUCTURAL_PASS_ONLY; no Mission/host attestation"),
    "REQ-APGGE-033": ("PARTIAL", "AMBP/r2/SOURCE-REVERSE-SUPPLEMENT.md; evidence/source/source-inventory.json", "Hashes/locators verified; discovery.json refs remain empty (HOLD)"),
    "REQ-APGGE-034": ("FAIL", "AMBP/r2/ACCEPTANCE-RECONCILIATION.md", "Full-scope non-shrinking not achieved; B/C/PG/visual/GPU/Mission open"),
    "REQ-APGGE-035": ("PARTIAL", "README.md; docs/*; deliverables/*", "Playable build/source/evidence/docs exist; license/art/LKG gaps remain"),
}

HG_STATUS = {
    "HG01": ("PARTIAL", "AMBP/r2/requirements-status.tsv; AMBP/r2/SOURCE-REVERSE-SUPPLEMENT.md", "ID coverage structural; discovery refs and raw cases incomplete"),
    "HG02": ("PARTIAL", "tests/qa/e2e.mjs; evidence/implementation/qa-report.json", "Local Chrome/SwiftShader smoke PASS; no formal clean-host raw case"),
    "HG03": ("PARTIAL", "tests/qa/e2e.mjs; tests/unit/*", "Win/retry and real key paths tested; teleport positioning remains in A/B; no formal raw journey"),
    "HG04": ("PARTIAL", "tests/qa/e2e.mjs; src/ui/hud.ts", "Keyboard/HUD restart/mute tested; no controller/pause/formal focus audit"),
    "HG05": ("PARTIAL", "src/engine/geometry.ts; evidence/implementation/screenshots", "Runtime assets loaded/interactable locally; no GLB/collision/LOD acceptance"),
    "HG06": ("PARTIAL", "src/engine/*; package-lock.json", "Clean code-native rebuild; PG consumption/provenance incomplete"),
    "HG07": ("FAIL", "LICENSE-PENDING.md; sbom.json; THIRD_PARTY_NOTICES.md", "Owner license pending; SBOM/notices not formal rights qualification"),
    "HG08": ("FAIL", "tests/unit/*; evidence/implementation/qa-report.json", "No locked blind semantic judge; palette/edge proxies insufficient"),
    "HG09": ("NOT_VERIFIED", "evidence/implementation/screenshots", "No independent multi-view/full-journey severe-defect review"),
    "HG10": ("NOT_VERIFIED", "docs/ART-DIRECTION.md; evidence/oracle-freeze.json", "No frozen Owner target/Golden or blind paired review"),
    "HG11": ("PARTIAL", "src/engine/audio.ts; src/games/*/world.ts", "Audio/VFX feedback fixed and synthesized; no trace/video/audio sync evidence"),
    "HG12": ("FAIL", "evidence/implementation/qa-report.json", "SwiftShader only; no target GPU profile or p50/p95/p99"),
    "HG13": ("PARTIAL", "tests/unit/*; tests/qa/e2e.mjs; evidence/loop/r2/red/*", "Local regression/save validation green; legacy compatibility not tested"),
    "HG14": ("PARTIAL", "evidence/loop/r2/*; DELIVERY-MANIFEST.json", "Local digests/manifest only; no immutable formal raw runner"),
    "HG15": ("FAIL", "evidence/loop/r2/*", "No authentic AES FSAR/Mission Gate receipt"),
}


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, str]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    # R2 is a historical 35-requirement projection. R4 adds REQ-APGGE-036..043;
    # they are validated in the R4 overlay and must not be silently injected
    # into the frozen R2 status files.
    reqs = [row for row in read_tsv(ACC / "requirements.tsv") if row["id"] in REQ_STATUS]
    gates = [row for row in read_tsv(ACC / "hard-gates.tsv") if row["id"] in HG_STATUS]
    pgs = read_tsv(ACC / "pg-capabilities.tsv")
    if len(reqs) != 35 or len(gates) != 15 or len(pgs) != 60:
        raise SystemExit("AMBP R2 projection source count mismatch")

    req_rows = []
    for row in reqs:
        status, evidence, gap = REQ_STATUS[row["id"]]
        req_rows.append({
            "id": row["id"], "status": status, "requirement": row["text"],
            "evidence": evidence, "gap": gap,
        })
    write_tsv(OUT / "requirements-status.tsv", req_rows, ["id", "status", "requirement", "evidence", "gap"])

    gate_rows = []
    for row in gates:
        status, evidence, gap = HG_STATUS[row["id"]]
        gate_rows.append({
            "id": row["id"], "status": status, "gate": row["exact_acceptance_and_raw"],
            "evidence": evidence, "gap": gap,
        })
    write_tsv(OUT / "hard-gates-status.tsv", gate_rows, ["id", "status", "gate", "evidence", "gap"])

    pg_rows = []
    for row in pgs:
        pg_rows.append({
            "id": row["id"], "capability": row["capability"],
            "status": "NOT_CONSUMED_NUMERIC_CALCULATOR_ONLY",
            "evidence": "src/engine/recipes.ts; src/main-menu.ts",
            "gap": "Numeric compute(seed) calculator exists; no runtime asset/evidence consumption; AMBP pg state remains NOT_RUN",
        })
    write_tsv(OUT / "pg-status.tsv", pg_rows, ["id", "capability", "status", "evidence", "gap"])
    print(f"wrote r2 status: requirements={len(req_rows)} gates={len(gate_rows)} pg={len(pg_rows)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
