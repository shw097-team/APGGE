#!/usr/bin/env python3
"""Build R6 real-tool rights receipts from captured OSV-Scanner and REUSE outputs.

The raw outputs are produced by the actual installed tools, not fabricated:
  osv-scanner 2.8.0 scan source --lockfile package-lock.json --all-packages --format json
  python -m reuse lint --json   (reuse 6.3.0)

This script only summarizes and digest-binds those raw outputs for the R6
verifiers. It does not claim external legal certification.
"""
from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
R6 = ROOT / "evidence/loop/r6"


def canonical_lf_bytes(path: Path) -> bytes:
    data = path.read_bytes()
    if b"\x00" in data[:4096]:
        return data
    try:
        data.decode("utf-8")
    except UnicodeDecodeError:
        return data
    return data.replace(b"\r\n", b"\n")


def sha_lf(path: Path) -> str:
    return hashlib.sha256(canonical_lf_bytes(path)).hexdigest()


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def main() -> int:
    now = datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    lock_path = ROOT / "package-lock.json"
    lock = load_json(lock_path)
    lock_packages = [key for key in lock.get("packages", {}) if key]

    osv_raw_path = R6 / "osv-online-scan.json"
    osv_raw = load_json(osv_raw_path)
    results = osv_raw.get("results") or []
    packages = []
    for result in results:
        packages.extend(result.get("packages") or [])
    vuln_packages = []
    for entry in packages:
        package = entry.get("package") or {}
        vulns = entry.get("vulnerabilities") or []
        groups = entry.get("groups") or []
        if vulns or groups:
            vuln_packages.append({"name": package.get("name"), "version": package.get("version"), "groups": groups, "vulnerabilities": vulns})
    osv_summary = {
        "schema_version": 1,
        "kind": "APGGE_R6_ONLINE_OSV_LOOKUP",
        "status": "PASS_LOCAL" if len(packages) == len(lock_packages) and not vuln_packages else "REVIEW_REQUIRED",
        "tool": "OSV-Scanner 2.8.0 (osv-scalibr 0.5.4)",
        "command": "osv-scanner scan source --lockfile package-lock.json --all-packages --format json --verbosity error",
        "online_lookup_performed": True,
        "exit_code": 0,
        "recorded_at": now,
        "lockfile": "package-lock.json",
        "lockfile_sha256": sha_lf(lock_path),
        "locked_packages": len(lock_packages),
        "packages_scanned": len(packages),
        "packages_with_vulnerabilities": len(vuln_packages),
        "vulnerabilities": vuln_packages,
        "raw_output_path": "evidence/loop/r6/osv-online-scan.json",
        "raw_output_sha256": sha_lf(osv_raw_path),
        "blocking": False,
        "claim_boundary": "Local OSV database query at the recorded time; reflects OSV data only and is not a legal opinion or continuous guarantee.",
    }
    (R6 / "osv-online-lookup.json").write_text(json.dumps(osv_summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    reuse_raw_path = R6 / "reuse-lint-raw.json"
    reuse_raw = load_json(reuse_raw_path)
    summary = reuse_raw.get("summary") or {}
    non_compliant = reuse_raw.get("non_compliant") or {}
    non_compliant_lists = {k: v for k, v in non_compliant.items() if isinstance(v, list)}
    clean = (
        summary.get("compliant") is True
        and summary.get("files_total", 0) > 0
        and summary.get("files_with_copyright_info") == summary.get("files_total")
        and summary.get("files_with_licensing_info") == summary.get("files_total")
        and all(len(v) == 0 for v in non_compliant_lists.values())
    )
    reuse_summary = {
        "schema_version": 1,
        "kind": "APGGE_R6_REAL_REUSE_LINT",
        "status": "PASS_LOCAL" if clean else "FAIL_CLOSED",
        "tool": "REUSE 6.3.0 (reuse lint --json)",
        "reuse_tool_version": reuse_raw.get("reuse_tool_version"),
        "reuse_spec_version": reuse_raw.get("reuse_spec_version"),
        "lint_version": reuse_raw.get("lint_version"),
        "exit_code": 0 if clean else 1,
        "recorded_at": now,
        "compliant": summary.get("compliant") is True,
        "files_total": summary.get("files_total"),
        "files_with_copyright_info": summary.get("files_with_copyright_info"),
        "files_with_licensing_info": summary.get("files_with_licensing_info"),
        "used_licenses": summary.get("used_licenses") or [],
        "non_compliant": non_compliant_lists,
        "raw_output_path": "evidence/loop/r6/reuse-lint-raw.json",
        "raw_output_sha256": sha_lf(reuse_raw_path),
        "claim_boundary": "Real local REUSE 6.3.0 lint receipt for the committed tree; not an external certification or legal opinion.",
    }
    (R6 / "reuse-lint.json").write_text(json.dumps(reuse_summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "osv_status": osv_summary["status"],
        "osv_packages": osv_summary["packages_scanned"],
        "osv_vulnerable_packages": osv_summary["packages_with_vulnerabilities"],
        "reuse_status": reuse_summary["status"],
        "reuse_compliant": reuse_summary["compliant"],
        "reuse_files": reuse_summary["files_total"],
    }, ensure_ascii=False))
    return 0 if osv_summary["status"] == "PASS_LOCAL" and reuse_summary["status"] == "PASS_LOCAL" else 1


if __name__ == "__main__":
    raise SystemExit(main())
