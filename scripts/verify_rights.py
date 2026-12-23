#!/usr/bin/env python3
"""Fail-closed local R5/R6 rights/SBOM/provenance consistency check (not legal certification)."""
from __future__ import annotations
import hashlib, json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def sha(p: Path) -> str: return hashlib.sha256(p.read_bytes()).hexdigest()
def canonical_lf_bytes(p: Path) -> bytes:
    data = p.read_bytes()
    if b"\x00" in data[:4096]: return data
    try: data.decode("utf-8")
    except UnicodeDecodeError: return data
    return data.replace(b"\r\n", b"\n")
def sha_lf(p: Path) -> str: return hashlib.sha256(canonical_lf_bytes(p)).hexdigest()
def main() -> int:
    errors: list[str] = []
    for rel, min_size in (("LICENSE", 500), ("docs/RIGHTS.md", 300), ("sbom.json", 200), ("ASSET-MANIFEST.json", 200), ("THIRD_PARTY_NOTICES.md", 200)):
        p = ROOT / rel
        if not p.is_file() or p.stat().st_size < min_size: errors.append(f"MISSING_OR_SHORT:{rel}")
    sbom = json.loads((ROOT/"sbom.json").read_text(encoding="utf-8")) if (ROOT/"sbom.json").is_file() else {}
    asset = json.loads((ROOT/"ASSET-MANIFEST.json").read_text(encoding="utf-8")) if (ROOT/"ASSET-MANIFEST.json").is_file() else {}
    pkg = json.loads((ROOT/"package.json").read_text(encoding="utf-8"))
    names = {p["name"] for p in sbom.get("packages", [])}
    for dep in list(pkg.get("dependencies", {})) + list(pkg.get("devDependencies", {})):
        if dep not in names: errors.append(f"DEP_NOT_IN_SBOM:{dep}")
    if sbom.get("project", {}).get("license") != "MIT": errors.append("SBOM_PROJECT_LICENSE_NOT_MIT")
    if sbom.get("project", {}).get("version") != pkg.get("version"): errors.append("SBOM_PROJECT_VERSION_STALE")
    if str(pkg.get("version")) not in str(asset.get("project", "")): errors.append("ASSET_MANIFEST_PROJECT_VERSION_STALE")
    if sbom.get("unknown_license_packages"): errors.append("SBOM_UNKNOWN_LICENSES")
    if asset.get("imported_third_party_assets") != []: errors.append("UNEXPECTED_IMPORTED_ASSET_CLAIM")
    if asset.get("license_status") != "OWNER_AUTHORIZED_MIT_LOCAL_NOT_LEGAL_CERT": errors.append("ASSET_LICENSE_STATUS_INVALID")
    if asset.get("pg_recipe_catalog", {}).get("status") != "CONSUMED_BY_RUNTIME": errors.append("PG_STATUS_NOT_CONSUMED")
    # Exact asset set: every generated GLB on disk is listed with matching hash, no missing/extra.
    disk = sorted((ROOT/"assets/generated").glob("*.glb"))
    listed = {e["path"]: e for e in asset.get("generated_glb_assets", [])}
    if {p.relative_to(ROOT).as_posix() for p in disk} != set(listed): errors.append("GENERATED_GLB_EXACT_SET_MISMATCH")
    for p in disk:
        e = listed.get(p.relative_to(ROOT).as_posix())
        if not e or e.get("sha256") != sha(p) or e.get("bytes") != p.stat().st_size: errors.append(f"ASSET_HASH_MISMATCH:{p.name}")
        pub = ROOT / "public/assets/generated" / p.name
        if not pub.is_file() or sha(pub) != sha(p): errors.append(f"PUBLIC_ASSET_HASH_MISMATCH:{p.name}")
    right_files = {}
    for name in ("sbom", "osv", "reuse", "provenance", "rights-register"):
        p = ROOT / "evidence/loop/r5/rights" / f"{name}.json"
        if not p.is_file() or p.stat().st_size < 60: errors.append(f"MISSING_R5_RIGHTS_EVIDENCE:{name}")
        else: right_files[name] = json.loads(p.read_text(encoding="utf-8"))
    for name, obj in right_files.items():
        if obj.get("status") != "PASS_LOCAL": errors.append(f"RIGHTS_EVIDENCE_NOT_PASS_LOCAL:{name}")
        if obj.get("unresolved"): errors.append(f"RIGHTS_UNRESOLVED:{name}")
    # R6 real-tool receipts: actual OSV-Scanner online lookup and actual REUSE 6.3.0 lint.
    for rel in ("REUSE.toml", "LICENSES/MIT.txt", "LICENSES/LicenseRef-Owner-Controlled-Input.txt"):
        p = ROOT / rel
        if not p.is_file() or p.stat().st_size < 40: errors.append(f"MISSING_REUSE_FILE:{rel}")
    osv_p = ROOT / "evidence/loop/r6/osv-online-lookup.json"
    reuse_p = ROOT / "evidence/loop/r6/reuse-lint.json"
    osv_obj = json.loads(osv_p.read_text(encoding="utf-8")) if osv_p.is_file() else {}
    reuse_obj = json.loads(reuse_p.read_text(encoding="utf-8")) if reuse_p.is_file() else {}
    if not osv_obj: errors.append("MISSING_R6_OSV_ONLINE_RECEIPT")
    else:
        raw = ROOT / str(osv_obj.get("raw_output_path", ""))
        if osv_obj.get("status") != "PASS_LOCAL" or osv_obj.get("online_lookup_performed") is not True or osv_obj.get("exit_code") != 0:
            errors.append("R6_OSV_ONLINE_RECEIPT_INVALID")
        if osv_obj.get("packages_scanned") != len(names) or osv_obj.get("locked_packages") != len(names):
            errors.append("R6_OSV_PACKAGE_COUNT_MISMATCH")
        if osv_obj.get("packages_with_vulnerabilities") != 0 or osv_obj.get("vulnerabilities"):
            errors.append("R6_OSV_VULNERABILITIES_PRESENT")
        if osv_obj.get("lockfile_sha256") != sha_lf(ROOT / "package-lock.json"):
            errors.append("R6_OSV_LOCKFILE_DIGEST_MISMATCH")
        if not raw.is_file() or osv_obj.get("raw_output_sha256") != sha_lf(raw):
            errors.append("R6_OSV_RAW_DIGEST_MISMATCH")
    if not reuse_obj: errors.append("MISSING_R6_REUSE_RECEIPT")
    else:
        raw = ROOT / str(reuse_obj.get("raw_output_path", ""))
        if reuse_obj.get("status") != "PASS_LOCAL" or reuse_obj.get("compliant") is not True or reuse_obj.get("exit_code") != 0:
            errors.append("R6_REUSE_RECEIPT_INVALID")
        total = int(reuse_obj.get("files_total") or 0)
        if total <= 0 or int(reuse_obj.get("files_with_copyright_info") or 0) != total or int(reuse_obj.get("files_with_licensing_info") or 0) != total:
            errors.append("R6_REUSE_FILE_COVERAGE_INCOMPLETE")
        if "6.3.0" not in str(reuse_obj.get("tool", "")):
            errors.append("R6_REUSE_TOOL_VERSION_MISMATCH")
        if not raw.is_file() or reuse_obj.get("raw_output_sha256") != sha_lf(raw):
            errors.append("R6_REUSE_RAW_DIGEST_MISMATCH")
    report = {"schema_version": 1, "kind": "APGGE_R5_RIGHTS_VERIFICATION", "verdict": "PASS_LOCAL_STRUCTURAL_NOT_LEGAL_CERT" if not errors else "FAIL_CLOSED", "ok": not errors, "errors": errors,
              "sbom_packages": len(names), "generated_glb_count": len(disk), "rights_evidence": sorted(right_files),
              "r6_real_reuse_cli": {"status": reuse_obj.get("status"), "tool": reuse_obj.get("tool"), "files_total": reuse_obj.get("files_total"), "files_with_licensing_info": reuse_obj.get("files_with_licensing_info")},
              "r6_online_osv": {"status": osv_obj.get("status"), "tool": osv_obj.get("tool"), "packages_scanned": osv_obj.get("packages_scanned"), "packages_with_vulnerabilities": osv_obj.get("packages_with_vulnerabilities")},
              "claim_boundary": "Local structural rights/SBOM register; not a legal opinion or external certification. External legal review is OPTIONAL_NONBLOCKING."}
    print(json.dumps(report, ensure_ascii=False)); return 0 if not errors else 1
if __name__ == "__main__": raise SystemExit(main())
