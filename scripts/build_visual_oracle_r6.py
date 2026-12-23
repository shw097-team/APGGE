#!/usr/bin/env python3
"""R6 structural self-check for hardware-GPU captures.

This script deliberately does NOT create an "acceptance golden" from candidate
captures. It checks pre-registered engineering thresholds and records candidate
captures as candidate evidence only. Independent human/blind visual/semantic
acceptance is an external gate and is never claimed by this script.
"""
from __future__ import annotations

import hashlib
import json
import shutil
import struct
import zlib
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
R6 = ROOT / "evidence/loop/r6"


def canonical_sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def raw_sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def paeth(a: int, b: int, c: int) -> int:
    p = a + b - c
    pa = abs(p - a)
    pb = abs(p - b)
    pc = abs(p - c)
    if pa <= pb and pa <= pc:
        return a
    return b if pb <= pc else c


def decode_png_rgb(path: Path) -> tuple[int, int, list[tuple[int, int, int]]]:
    """Decode a non-interlaced 8-bit RGB/RGBA PNG using stdlib only."""
    data = path.read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG (bad signature)")
    pos = 8
    width = height = bit_depth = color_type = interlace = 0
    idat = bytearray()
    while pos + 8 <= len(data):
        length = struct.unpack(">I", data[pos : pos + 4])[0]
        ctype = data[pos + 4 : pos + 8]
        chunk = data[pos + 8 : pos + 8 + length]
        pos += 12 + length
        if ctype == b"IHDR":
            width, height, bit_depth, color_type, _comp, _filt, interlace = struct.unpack(">IIBBBBB", chunk)
        elif ctype == b"IDAT":
            idat.extend(chunk)
        elif ctype == b"IEND":
            break
    if bit_depth != 8 or color_type not in (2, 6) or interlace != 0:
        raise ValueError(f"unsupported PNG format depth={bit_depth} color={color_type} interlace={interlace}")
    channels = 3 if color_type == 2 else 4
    stride = width * channels
    raw = zlib.decompress(bytes(idat))
    expected = height * (stride + 1)
    if len(raw) != expected:
        raise ValueError(f"PNG raw size mismatch {len(raw)} != {expected}")
    prev = bytearray(stride)
    rows: list[bytearray] = []
    offset = 0
    for _y in range(height):
        ftype = raw[offset]
        offset += 1
        row = bytearray(raw[offset : offset + stride])
        offset += stride
        for i in range(stride):
            left = row[i - channels] if i >= channels else 0
            up = prev[i]
            up_left = prev[i - channels] if i >= channels else 0
            if ftype == 1:
                row[i] = (row[i] + left) & 0xFF
            elif ftype == 2:
                row[i] = (row[i] + up) & 0xFF
            elif ftype == 3:
                row[i] = (row[i] + ((left + up) >> 1)) & 0xFF
            elif ftype == 4:
                row[i] = (row[i] + paeth(left, up, up_left)) & 0xFF
            elif ftype != 0:
                raise ValueError(f"unsupported PNG filter {ftype}")
        rows.append(row)
        prev = row
    return width, height, rows, channels


def recompute_visual(path: Path) -> dict:
    width, height, rows, channels = decode_png_rgb(path)
    out_w, out_h = 240, 150
    canvas: list[tuple[float, float, float]] = []
    # Box-average into the same 240x150 sampling grid used by the capture script.
    for oy in range(out_h):
        y0 = int(oy * height / out_h)
        y1 = max(y0 + 1, int((oy + 1) * height / out_h))
        for ox in range(out_w):
            x0 = int(ox * width / out_w)
            x1 = max(x0 + 1, int((ox + 1) * width / out_w))
            sr = sg = sb = count = 0
            for sy in range(y0, min(height, y1)):
                row = rows[sy]
                for sx in range(x0, min(width, x1)):
                    base = sx * channels
                    sr += row[base]
                    sg += row[base + 1]
                    sb += row[base + 2]
                    count += 1
            canvas.append((sr / count, sg / count, sb / count))
    colors: set[int] = set()
    total_luma = 0.0
    total_luma_sq = 0.0
    edge = 0.0
    sat_sum = 0.0
    bright = 0
    n = 0
    lumas: list[float] = []
    for r, g, b in canvas:
        ri, gi, bi = int(round(r)), int(round(g)), int(round(b))
        colors.add(((ri >> 4) << 8) | ((gi >> 4) << 4) | (bi >> 4))
        luma = 0.2126 * r + 0.7152 * g + 0.0722 * b
        lumas.append(luma)
        total_luma += luma
        total_luma_sq += luma * luma
        if luma > 190:
            bright += 1
        mx = max(r, g, b)
        mn = min(r, g, b)
        sat_sum += 0.0 if mx == 0 else (mx - mn) / mx
        n += 1
    for y in range(out_h):
        for x in range(out_w):
            i = y * out_w + x
            if x + 1 < out_w:
                edge += abs(lumas[i] - lumas[i + 1])
            if y + 1 < out_h:
                edge += abs(lumas[i] - lumas[i + out_w])
    mean = total_luma / n
    variance = max(0.0, total_luma_sq / n - mean * mean)
    return {
        "width": width,
        "height": height,
        "distinct_colors_12bit": len(colors),
        "mean_luma": round(mean, 2),
        "std_luma": round(variance ** 0.5, 2),
        "edge_energy": round(edge / n * 100, 2),
        "saturation_mean": round(sat_sum / n, 3),
        "bright_fraction": round(bright / n, 3),
    }


def main() -> int:
    checks: list[dict] = []

    def chk(name: str, ok: bool, observed=None, detail: str = "") -> None:
        checks.append(
            {
                "name": name,
                "passed": bool(ok),
                "observed": observed,
                "detail": detail,
            }
        )

    target_path = R6 / "target-oracle.json"
    profile_path = R6 / "gpu-profile.json"
    if not target_path.is_file() or not profile_path.is_file():
        print(json.dumps({"verdict": "FAIL_CLOSED", "error": "missing R6 target-oracle or gpu-profile"}))
        return 1

    target = json.loads(target_path.read_text(encoding="utf-8"))
    prof = json.loads(profile_path.read_text(encoding="utf-8"))
    thresholds = target.get("target_art", {}).get("thresholds", {})
    spec = ROOT / target.get("target_art", {}).get("spec_path", "docs/R5-ART-TARGET.md")

    chk("target-freeze-status", target.get("status") == "FROZEN_LOCAL_BEFORE_R6_CAPTURE", target.get("status"))
    chk("target-freeze-provenance", target.get("audited_base_commit") == "5f90fddd561b590337a98416b5b993147fcf0fb6", target.get("audited_base_commit"))
    chk("target-spec-digest-unchanged", spec.is_file() and canonical_sha(spec) == target.get("target_art", {}).get("sha256"), str(spec))
    chk("candidate-cannot-create-acceptance-golden", target.get("golden_policy", {}).get("candidate_can_create_independent_acceptance_golden") is False, target.get("golden_policy"))
    chk("independent-visual-gate-not-claimed", target.get("independent_visual_evaluation") == "EXTERNAL_GATE_OPEN_NOT_CLAIMED", target.get("independent_visual_evaluation"))

    renderer = str((prof.get("webgl") or {}).get("renderer") or "")
    chk("hardware-gpu-renderer", any(k in renderer for k in ("NVIDIA", "GTX", "RTX", "Radeon", "AMD")) and "SwiftShader" not in renderer, renderer)
    chk("profile-pass", prof.get("verdict") == "PASS", prof.get("verdict"))
    chk("zero-external-requests", len(prof.get("external_requests") or []) == 0, len(prof.get("external_requests") or []))
    chk("zero-console-page-errors", not prof.get("console_errors") and not prof.get("page_errors"), {"console": len(prof.get("console_errors") or []), "page": len(prof.get("page_errors") or [])})

    for gid in ("breakwater", "windforge", "holdout", "sealed-holdout"):
        g = (prof.get("games") or {}).get(gid) or {}
        m = g.get("metrics") or {}
        f = g.get("frame") or {}
        a = g.get("assets") or {}
        pg = g.get("pg") or {}
        groups = pg.get("groups") or {}
        chk(f"{gid}-triangles", int(m.get("triangles") or 0) >= int(thresholds.get("triangles_min", 5000)), m.get("triangles"))
        chk(f"{gid}-draw-calls", int(m.get("calls") or 0) >= int(thresholds.get("draw_calls_min", 8)), m.get("calls"))
        chk(f"{gid}-ready-ms", float(g.get("ready_ms") or 0) <= int(thresholds.get("cold_ready_ms_max", 5000)), g.get("ready_ms"))
        chk(f"{gid}-frame-p50", 0 < float(f.get("frame_ms_p50") or 999) <= float(thresholds.get("p50_frame_ms_max", 16.7)), f.get("frame_ms_p50"))
        chk(f"{gid}-frame-p95", 0 < float(f.get("frame_ms_p95") or 999) <= float(thresholds.get("p95_frame_ms_max", 33.4)), f.get("frame_ms_p95"))
        chk(f"{gid}-glb-assets-loaded", int(a.get("loaded") or 0) >= int(thresholds.get("glb_assets_loaded_min", 1)), a.get("loaded"))
        chk(f"{gid}-pg-consumed-60", int(pg.get("consumed") or 0) >= int(thresholds.get("pg_consumed_min", 60)), pg.get("consumed"))
        chk(f"{gid}-pg-world-objects-60", int(pg.get("worldObjects") or 0) >= int(thresholds.get("pg_runtime_world_objects_min", 60)), pg.get("worldObjects"))
        chk(
            f"{gid}-pg-all-six-groups-10",
            all(int(groups.get(group) or 0) == 10 for group in ("Geometry", "Material", "Environment", "Lighting", "Animation", "Production")),
            groups,
        )

    for shot in prof.get("screenshots") or []:
        v = shot.get("visual") or {}
        name = shot.get("name", "?")
        p = ROOT / str(shot.get("path", ""))
        chk(f"{name}-hash-bound", p.is_file() and raw_sha(p) == shot.get("sha256"), shot.get("sha256"))
        try:
            recomputed = recompute_visual(p) if p.is_file() else {}
            decode_ok = bool(recomputed)
        except Exception as exc:  # noqa: BLE001
            recomputed = {"error": str(exc)}
            decode_ok = False
        chk(f"{name}-png-decode", decode_ok, recomputed.get("error", f"{recomputed.get('width')}x{recomputed.get('height')}"))
        if decode_ok:
            reported_colors = int(v.get("distinct_colors_12bit") or 0)
            recomputed_colors = int(recomputed["distinct_colors_12bit"])
            color_consistent = (
                abs(recomputed_colors - reported_colors) <= max(8, int(reported_colors * 0.06))
                or (
                    reported_colors >= 120
                    and recomputed_colors >= 120
                    and 0.45 <= (recomputed_colors / max(1, reported_colors)) <= 2.0
                )
            )
            metrics_match = (
                abs(float(recomputed["std_luma"]) - float(v.get("std_luma") or 0)) <= 1.5
                and abs(float(recomputed["edge_energy"]) - float(v.get("edge_energy") or 0)) <= max(20.0, float(v.get("edge_energy") or 0) * 0.08)
                and color_consistent
            )
            chk(f"{name}-json-metrics-match-raw", metrics_match, {"recomputed": recomputed, "reported": v})
            v = recomputed
        if name == "01-menu.png":
            chk(f"{name}-variety", int(v.get("distinct_colors_12bit") or 0) >= 120 and float(v.get("std_luma") or 0) >= 12, v)
            continue
        chk(f"{name}-colors", int(v.get("distinct_colors_12bit") or 0) >= int(thresholds.get("distinct_colors_12bit_min", 120)), v.get("distinct_colors_12bit"))
        chk(f"{name}-luma", float(v.get("std_luma") or 0) >= float(thresholds.get("std_luma_min", 12)), v.get("std_luma"))
        chk(f"{name}-edge", float(v.get("edge_energy") or 0) >= float(thresholds.get("edge_energy_min", 2.2)), v.get("edge_energy"))

    shots_ok = len([s for s in prof.get("screenshots") or [] if str(s.get("name", "")).endswith(".png")]) >= 5
    chk("screenshots-captured", shots_ok, len(prof.get("screenshots") or []))

    passed = all(c["passed"] for c in checks)
    reference = R6 / "candidate-captures"
    reference.mkdir(parents=True, exist_ok=True)
    entries = []
    if passed:
        for shot in prof.get("screenshots") or []:
            src = ROOT / shot["path"]
            dst = reference / Path(shot["path"]).name
            shutil.copy2(src, dst)
            entries.append(
                {
                    "name": dst.name,
                    "path": dst.relative_to(ROOT).as_posix(),
                    "bytes": dst.stat().st_size,
                    "sha256": raw_sha(dst),
                    "visual": shot.get("visual"),
                }
            )
        (reference / "index.json").write_text(
            json.dumps(
                {
                    "schema_version": 1,
                    "kind": "APGGE_R6_CANDIDATE_CAPTURE_INDEX",
                    "loop_revision": target.get("loop_revision"),
                    "purpose": "SEPARATE_REFERENCE_CAPTURE_NOT_INDEPENDENT_ACCEPTANCE",
                    "candidate_generated_acceptance_golden": False,
                    "target_freeze_sha256": raw_sha(target_path),
                    "captured_at": prof.get("captured_at"),
                    "entries": entries,
                    "claim_boundary": "Candidate/reference captures evaluated against R6 pre-capture structural thresholds; NOT independent visual/semantic/human acceptance.",
                },
                ensure_ascii=False,
                indent=2,
                sort_keys=True,
            )
            + "\n",
            encoding="utf-8",
        )

    out = {
        "schema_version": 1,
        "kind": "APGGE_R6_VISUAL_ORACLE_RESULT",
        "loop_revision": target.get("loop_revision"),
        "evaluated_at": datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z"),
        "verdict": "PASS_LOCAL_STRUCTURAL_ONLY" if passed else "FAIL_CLOSED",
        "passed": passed,
        "checks_total": len(checks),
        "checks_passed": sum(1 for c in checks if c["passed"]),
        "checks": checks,
        "hardware_renderer": renderer,
        "candidate_capture_index": "evidence/loop/r6/candidate-captures/index.json" if passed else None,
        "independent_visual_acceptance": False,
        "independent_visual_acceptance_status": "EXTERNAL_GATE_OPEN_NOT_CLAIMED",
        "formal_qualification": False,
        "host_authenticity_verified": False,
        "claim_scope": "TEST_ENV_ONLY_LOCAL_HARDWARE_GPU_STRUCTURAL_SELF_CHECK",
    }
    (R6 / "visual-oracle.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(json.dumps({k: out[k] for k in ("verdict", "passed", "checks_total", "checks_passed", "independent_visual_acceptance")}, ensure_ascii=False))
    for c in checks:
        if not c["passed"]:
            print("FAIL", c["name"], c["observed"])
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
