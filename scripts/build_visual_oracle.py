#!/usr/bin/env python3
"""Evaluate hardware-GPU R5 captures against the frozen visual target oracle."""
from __future__ import annotations
import hashlib, json, shutil
from datetime import datetime, timezone
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
R5 = ROOT / "evidence/loop/r5"

def sha(p: Path) -> str: return hashlib.sha256(p.read_bytes()).hexdigest()

def main() -> int:
    checks: list[dict] = []
    def chk(name: str, ok: bool, observed=None):
        checks.append({"name": name, "passed": bool(ok), "observed": observed})
    freeze = json.loads((ROOT/"evidence/oracle-freeze.json").read_text(encoding="utf-8"))
    prof = json.loads((R5/"gpu-profile.json").read_text(encoding="utf-8"))
    th = freeze.get("target_art", {}).get("thresholds", {})
    chk("freeze-pre-implementation", freeze.get("status") == "FROZEN_LOCAL_PRE_IMPLEMENTATION" and freeze.get("frozen_before_candidate_implementation") is True, freeze.get("status"))
    spec = ROOT/"docs/R5-ART-TARGET.md"
    chk("target-spec-digest-unchanged", spec.is_file() and hashlib.sha256(spec.read_bytes().replace(b"\r\n", b"\n")).hexdigest() == freeze.get("target_art",{}).get("sha256"), "docs/R5-ART-TARGET.md")
    renderer = str(prof.get("webgl", {}).get("renderer") or "")
    chk("hardware-gpu-renderer", any(k in renderer for k in ("NVIDIA","GTX","RTX","Radeon","AMD")) and "SwiftShader" not in renderer, renderer)
    chk("profile-pass", prof.get("verdict") == "PASS", prof.get("verdict"))
    chk("zero-external-requests", len(prof.get("external_requests") or []) == 0, len(prof.get("external_requests") or []))
    chk("zero-console-page-errors", not prof.get("console_errors") and not prof.get("page_errors"), {"console": len(prof.get("console_errors") or []), "page": len(prof.get("page_errors") or [])})
    for gid in ("breakwater","windforge","holdout","sealed-holdout"):
        g = prof.get("games", {}).get(gid) or {}
        m = g.get("metrics") or {}; f = g.get("frame") or {}; a = g.get("assets") or {}; pg = g.get("pg") or {}
        chk(f"{gid}-triangles", int(m.get("triangles") or 0) >= int(th.get("triangles_min", 5000)), m.get("triangles"))
        chk(f"{gid}-draw-calls", int(m.get("calls") or 0) >= int(th.get("draw_calls_min", 8)), m.get("calls"))
        chk(f"{gid}-ready-ms", float(g.get("ready_ms") or 0) <= int(th.get("cold_ready_ms_max", 5000)), g.get("ready_ms"))
        chk(f"{gid}-frame-p50", 0 < float(f.get("frame_ms_p50") or 999) <= float(th.get("p50_frame_ms_max", 16.7)), f.get("frame_ms_p50"))
        chk(f"{gid}-frame-p95", 0 < float(f.get("frame_ms_p95") or 999) <= float(th.get("p95_frame_ms_max", 33.4)), f.get("frame_ms_p95"))
        chk(f"{gid}-glb-assets-loaded", int(a.get("loaded") or 0) >= int(th.get("glb_assets_loaded_min", 1)), a.get("loaded"))
        chk(f"{gid}-pg-consumed-60", int(pg.get("consumed") or 0) >= int(th.get("pg_consumed_min", 60)), pg.get("consumed"))
    for shot in prof.get("screenshots") or []:
        v = shot.get("visual") or {}
        name = shot.get("name", "?")
        if name == "01-menu.png":
            chk(f"{name}-variety", int(v.get("distinct_colors_12bit") or 0) >= 120 and float(v.get("std_luma") or 0) >= 12, v)
            continue
        chk(f"{name}-colors", int(v.get("distinct_colors_12bit") or 0) >= int(th.get("distinct_colors_12bit_min", 120)), v.get("distinct_colors_12bit"))
        chk(f"{name}-luma", float(v.get("std_luma") or 0) >= float(th.get("std_luma_min", 12)), v.get("std_luma"))
        chk(f"{name}-edge", float(v.get("edge_energy") or 0) >= float(th.get("edge_energy_min", 2.2)), v.get("edge_energy"))
    shots_ok = len([s for s in prof.get("screenshots") or [] if str(s.get("name","")).endswith(".png")]) >= 5
    chk("screenshots-captured", shots_ok, len(prof.get("screenshots") or []))
    passed = all(c["passed"] for c in checks)
    golden = R5/"golden-art"; golden.mkdir(parents=True, exist_ok=True)
    gold_entries = []
    if passed:
        for shot in prof.get("screenshots") or []:
            src = ROOT/shot["path"]; dst = golden/Path(shot["path"]).name
            shutil.copy2(src, dst)
            gold_entries.append({"name": dst.name, "path": dst.relative_to(ROOT).as_posix(), "bytes": dst.stat().st_size, "sha256": sha(dst), "visual": shot.get("visual")})
        (golden/"index.json").write_text(json.dumps({"schema_version":1,"kind":"APGGE_R5_GOLDEN_ART_INDEX","revision":"2026.12.23-r5-apgge-ambp","frozen_target_digest":freeze.get("target_art",{}).get("digest"),"captured_at":prof.get("captured_at"),"entries":gold_entries,"claim_boundary":"Local deterministic golden captures evaluated against pre-implementation frozen target; not external independent human/J5 review."},ensure_ascii=False,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    out = {"schema_version":1,"kind":"APGGE_R5_VISUAL_ORACLE_RESULT","revision":"2026.12.23-r5-apgge-ambp","evaluated_at":datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00","Z"),
           "verdict":"PASS_LOCAL_STRUCTURAL" if passed else "FAIL_CLOSED","passed":passed,"checks_total":len(checks),"checks_passed":sum(1 for c in checks if c["passed"]),"checks":checks,
           "hardware_renderer":renderer,"golden_index":"evidence/loop/r5/golden-art/index.json" if passed else None,
           "claim_scope":"TEST_ENV_ONLY_LOCAL_HARDWARE_GPU_STRUCTURAL","formal_qualification":False,"host_authenticity_verified":False,
           "optional_external_nonblocking":["external independent evaluation","J5/host signature"]}
    (R5/"visual-oracle.json").write_text(json.dumps(out,ensure_ascii=False,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    print(json.dumps({k:out[k] for k in ("verdict","passed","checks_total","checks_passed")},ensure_ascii=False))
    for c in checks:
        if not c["passed"]: print("FAIL", c["name"], c["observed"])
    return 0 if passed else 1
if __name__ == "__main__":
    raise SystemExit(main())
