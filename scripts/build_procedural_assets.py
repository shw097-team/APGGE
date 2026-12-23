#!/usr/bin/env python3
"""Deterministic procedural GLB asset pipeline for APGGE R5 (stdlib only).

The script builds a fixed catalogue of industrial, environment and character
GLB assets from pure-Python parametric primitives.  Every asset receives a
seed derived from its name and the base seed, is serialized as binary glTF 2.0
(.glb), rebuilt in-memory to prove determinism, validated structurally and
written under assets/generated.  A manifest receipt is written to
evidence/loop/r5/procedural-assets.json.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import struct
import sys
from pathlib import Path
from typing import Dict, List, Sequence, Tuple


DEFAULT_BASE_SEED = "APGGE-R5-PROCEDURAL-V1"
TOOL_NAME = "python stdlib deterministic glb builder v1"
KIND = "APGGE_R5_PROCEDURAL_ASSETS"
SCHEMA_VERSION = 1

GLB_MAGIC = b"glTF"
GLB_VERSION = 2
CHUNK_JSON = 0x4E4F534A
CHUNK_BIN = 0x004E4942

FLOAT = 5126
UNSIGNED_SHORT = 5123
UNSIGNED_INT = 5125
ARRAY_BUFFER = 34962
ELEMENT_ARRAY_BUFFER = 34963
TRIANGLES = 4

ASSET_NAMES: Tuple[str, ...] = (
    "hull_container",
    "energy_cell",
    "breaker_console",
    "wind_turbine",
    "gate_arch",
    "relay_beacon",
    "ore_crystal",
    "drone",
    "mech",
    "terrain_tile",
    "bridge_segment",
    "forge_core",
)

MATERIAL_SPECS: Dict[str, Dict[str, object]] = {
    "hull_container": {
        "name": "hull_container_painted_steel",
        "baseColor": [0.16, 0.33, 0.39, 1.0],
        "metallic": 0.65,
        "roughness": 0.48,
    },
    "energy_cell": {
        "name": "energy_cell_ceramic_composite",
        "baseColor": [0.10, 0.55, 0.50, 1.0],
        "metallic": 0.40,
        "roughness": 0.30,
    },
    "breaker_console": {
        "name": "breaker_console_bakelite_steel",
        "baseColor": [0.32, 0.28, 0.22, 1.0],
        "metallic": 0.35,
        "roughness": 0.55,
    },
    "wind_turbine": {
        "name": "wind_turbine_galvanized_steel",
        "baseColor": [0.78, 0.80, 0.82, 1.0],
        "metallic": 0.55,
        "roughness": 0.40,
    },
    "gate_arch": {
        "name": "gate_arch_reinforced_concrete",
        "baseColor": [0.38, 0.42, 0.46, 1.0],
        "metallic": 0.60,
        "roughness": 0.42,
    },
    "relay_beacon": {
        "name": "relay_beacon_signal_alloy",
        "baseColor": [0.20, 0.42, 0.62, 1.0],
        "metallic": 0.50,
        "roughness": 0.35,
    },
    "ore_crystal": {
        "name": "ore_crystal_luminous_mineral",
        "baseColor": [0.25, 0.68, 0.95, 1.0],
        "metallic": 0.20,
        "roughness": 0.25,
    },
    "drone": {
        "name": "drone_carbon_composite",
        "baseColor": [0.24, 0.27, 0.31, 1.0],
        "metallic": 0.65,
        "roughness": 0.32,
    },
    "mech": {
        "name": "mech_armored_titanium",
        "baseColor": [0.42, 0.36, 0.25, 1.0],
        "metallic": 0.55,
        "roughness": 0.50,
    },
    "terrain_tile": {
        "name": "terrain_tile_ground",
        "baseColor": [0.24, 0.38, 0.22, 1.0],
        "metallic": 0.05,
        "roughness": 0.90,
    },
    "bridge_segment": {
        "name": "bridge_segment_weathered_steel",
        "baseColor": [0.46, 0.47, 0.44, 1.0],
        "metallic": 0.50,
        "roughness": 0.55,
    },
    "forge_core": {
        "name": "forge_core_cast_iron",
        "baseColor": [0.48, 0.22, 0.12, 1.0],
        "metallic": 0.55,
        "roughness": 0.38,
    },
}

EPS = 1e-9
MASK64 = (1 << 64) - 1


class ValidationError(RuntimeError):
    """Raised when a GLB or build invariant fails validation."""


class DetRNG:
    """Small SplitMix64 PRNG with stable cross-run output."""

    __slots__ = ("state",)

    def __init__(self, seed: int) -> None:
        self.state = int(seed) & MASK64

    def next_u64(self) -> int:
        self.state = (self.state + 0x9E3779B97F4A7C15) & MASK64
        z = self.state
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK64
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK64
        return (z ^ (z >> 31)) & MASK64

    def random(self) -> float:
        return (self.next_u64() >> 11) * (1.0 / 9007199254740992.0)

    def uniform(self, low: float, high: float) -> float:
        return low + (high - low) * self.random()

    def randint(self, low: int, high: int) -> int:
        if high < low:
            raise ValueError("empty randint range")
        return low + (self.next_u64() % (high - low + 1))


def seed_for_asset(base_seed: str, name: str) -> int:
    digest = hashlib.sha256(f"{base_seed}|{name}".encode("utf-8")).digest()
    return int.from_bytes(digest[:8], "big")


def clean_float(value: float) -> float:
    rounded = round(float(value), 6)
    if abs(rounded) < 1e-7:
        return 0.0
    return rounded


def f32(value: float) -> float:
    return struct.unpack("<f", struct.pack("<f", float(value)))[0]


def v_add(a: Sequence[float], b: Sequence[float]) -> Tuple[float, float, float]:
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def v_sub(a: Sequence[float], b: Sequence[float]) -> Tuple[float, float, float]:
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def v_scale(a: Sequence[float], s: float) -> Tuple[float, float, float]:
    return (a[0] * s, a[1] * s, a[2] * s)


def v_dot(a: Sequence[float], b: Sequence[float]) -> float:
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def v_cross(a: Sequence[float], b: Sequence[float]) -> Tuple[float, float, float]:
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def v_len(a: Sequence[float]) -> float:
    return math.sqrt(v_dot(a, a))


def v_norm(a: Sequence[float]) -> Tuple[float, float, float]:
    length = v_len(a)
    if length < 1e-12:
        return (0.0, 0.0, 0.0)
    return (a[0] / length, a[1] / length, a[2] / length)


def rotate_vec(v: Sequence[float], rot: Sequence[float]) -> Tuple[float, float, float]:
    x, y, z = float(v[0]), float(v[1]), float(v[2])
    rx, ry, rz = float(rot[0]), float(rot[1]), float(rot[2])
    if rx:
        cx, sx = math.cos(rx), math.sin(rx)
        y, z = y * cx - z * sx, y * sx + z * cx
    if ry:
        cy, sy = math.cos(ry), math.sin(ry)
        x, z = x * cy + z * sy, -x * sy + z * cy
    if rz:
        cz, sz = math.cos(rz), math.sin(rz)
        x, y = x * cz - y * sz, x * sz + y * cz
    return (x, y, z)


def basis_from_y(
    direction: Sequence[float], spin: float = 0.0
) -> Tuple[
    Tuple[float, float, float],
    Tuple[float, float, float],
    Tuple[float, float, float],
]:
    ey = v_norm(direction)
    if v_len(ey) < 0.5:
        raise ValueError("zero direction")
    ref = (0.0, 0.0, 1.0) if abs(ey[2]) < 0.9 else (1.0, 0.0, 0.0)
    ex = v_norm(v_cross(ref, ey))
    ez = v_norm(v_cross(ex, ey))
    if spin:
        c, s = math.cos(spin), math.sin(spin)
        ex, ez = (
            v_add(v_scale(ex, c), v_scale(ez, s)),
            v_add(v_scale(ez, c), v_scale(ex, -s)),
        )
    return ex, ey, ez


class Mesh:
    """Flat-shaded triangle mesh with indexed positions/normals/UVs."""

    __slots__ = ("positions", "normals", "uvs", "indices")

    def __init__(self) -> None:
        self.positions: List[Tuple[float, float, float]] = []
        self.normals: List[Tuple[float, float, float]] = []
        self.uvs: List[Tuple[float, float]] = []
        self.indices: List[int] = []

    def add_vertex(
        self,
        position: Sequence[float],
        normal: Sequence[float],
        uv: Sequence[float],
    ) -> int:
        n = v_norm(normal)
        if v_len(n) < 0.5:
            raise ValueError("zero normal encountered")
        idx = len(self.positions)
        self.positions.append(
            (clean_float(position[0]), clean_float(position[1]), clean_float(position[2]))
        )
        self.normals.append((clean_float(n[0]), clean_float(n[1]), clean_float(n[2])))
        self.uvs.append((clean_float(uv[0]), clean_float(uv[1])))
        return idx

    def add_flat_polygon(
        self,
        points: Sequence[Sequence[float]],
        uvs: Sequence[Sequence[float]] = None,
        outward_hint: Sequence[float] = None,
    ) -> None:
        count = len(points)
        if count < 3:
            return
        nx = ny = nz = 0.0
        for i in range(count):
            x1, y1, z1 = points[i]
            x2, y2, z2 = points[(i + 1) % count]
            nx += (y1 - y2) * (z1 + z2)
            ny += (z1 - z2) * (x1 + x2)
            nz += (x1 - x2) * (y1 + y2)
        normal = v_norm((nx, ny, nz))
        if v_len(normal) < 0.5:
            return
        pts = [tuple(float(c) for c in p) for p in points]
        if outward_hint is not None and v_dot(normal, outward_hint) < 0.0:
            pts.reverse()
            normal = (-normal[0], -normal[1], -normal[2])
            if uvs is not None:
                uvs = list(reversed(list(uvs)))
        if uvs is None:
            if count == 3:
                uv_list = [(0.0, 0.0), (1.0, 0.0), (0.0, 1.0)]
            elif count == 4:
                uv_list = [(0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.0, 1.0)]
            else:
                uv_list = [
                    (0.5 + 0.5 * math.cos(2.0 * math.pi * i / count),
                     0.5 + 0.5 * math.sin(2.0 * math.pi * i / count))
                    for i in range(count)
                ]
        else:
            uv_list = list(uvs)
        if len(uv_list) != count:
            raise ValueError("uv count mismatch")
        start = len(self.positions)
        for p, uv in zip(pts, uv_list):
            self.add_vertex(p, normal, uv)
        for i in range(1, count - 1):
            self.indices.extend((start, start + i, start + i + 1))

    def add_flat_triangle(
        self,
        p0: Sequence[float],
        p1: Sequence[float],
        p2: Sequence[float],
        outward_hint: Sequence[float] = None,
    ) -> None:
        self.add_flat_polygon([p0, p1, p2], [(0.0, 0.0), (1.0, 0.0), (0.0, 1.0)], outward_hint)

    def extend(self, other: "Mesh") -> None:
        offset = len(self.positions)
        self.positions.extend(other.positions)
        self.normals.extend(other.normals)
        self.uvs.extend(other.uvs)
        self.indices.extend(i + offset for i in other.indices)

    def transformed(
        self,
        translate: Sequence[float] = (0.0, 0.0, 0.0),
        rotate: Sequence[float] = (0.0, 0.0, 0.0),
        scale: Sequence[float] = (1.0, 1.0, 1.0),
    ) -> "Mesh":
        out = Mesh()
        tx, ty, tz = translate
        sx, sy, sz = scale
        if abs(sx) < 1e-12 or abs(sy) < 1e-12 or abs(sz) < 1e-12:
            raise ValueError("zero scale")
        for p, n, uv in zip(self.positions, self.normals, self.uvs):
            sp = (p[0] * sx, p[1] * sy, p[2] * sz)
            rp = rotate_vec(sp, rotate)
            wp = (rp[0] + tx, rp[1] + ty, rp[2] + tz)
            sn = (n[0] / sx, n[1] / sy, n[2] / sz)
            wn = rotate_vec(sn, rotate)
            out.add_vertex(wp, wn, uv)
        out.indices = list(self.indices)
        return out

    def mapped(
        self,
        origin: Sequence[float],
        ex: Sequence[float],
        ey: Sequence[float],
        ez: Sequence[float],
    ) -> "Mesh":
        out = Mesh()
        ox, oy, oz = origin
        for p, n, uv in zip(self.positions, self.normals, self.uvs):
            wp = (
                ox + p[0] * ex[0] + p[1] * ey[0] + p[2] * ez[0],
                oy + p[0] * ex[1] + p[1] * ey[1] + p[2] * ez[1],
                oz + p[0] * ex[2] + p[1] * ey[2] + p[2] * ez[2],
            )
            wn = (
                n[0] * ex[0] + n[1] * ey[0] + n[2] * ez[0],
                n[0] * ex[1] + n[1] * ey[1] + n[2] * ez[1],
                n[0] * ex[2] + n[1] * ey[2] + n[2] * ez[2],
            )
            out.add_vertex(wp, wn, uv)
        out.indices = list(self.indices)
        return out

    def triangle_count(self) -> int:
        return len(self.indices) // 3


# ---------------------------------------------------------------------------
# Parametric primitives
# ---------------------------------------------------------------------------


def make_box(sx: float, sy: float, sz: float) -> Mesh:
    hx, hy, hz = sx * 0.5, sy * 0.5, sz * 0.5
    m = Mesh()
    uv = [(0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.0, 1.0)]
    faces = [
        ([(hx, -hy, -hz), (hx, hy, -hz), (hx, hy, hz), (hx, -hy, hz)], (1, 0, 0)),
        ([(-hx, -hy, -hz), (-hx, -hy, hz), (-hx, hy, hz), (-hx, hy, -hz)], (-1, 0, 0)),
        ([(-hx, hy, -hz), (hx, hy, -hz), (hx, hy, hz), (-hx, hy, hz)], (0, 1, 0)),
        ([(-hx, -hy, -hz), (-hx, -hy, hz), (hx, -hy, hz), (hx, -hy, -hz)], (0, -1, 0)),
        ([(-hx, -hy, hz), (hx, -hy, hz), (hx, hy, hz), (-hx, hy, hz)], (0, 0, 1)),
        ([(-hx, -hy, -hz), (-hx, hy, -hz), (hx, hy, -hz), (hx, -hy, -hz)], (0, 0, -1)),
    ]
    for pts, hint in faces:
        m.add_flat_polygon(pts, uv, hint)
    return m


def make_beveled_box(sx: float, sy: float, sz: float, bevel: float) -> Mesh:
    dx, dy, dz = sx * 0.5, sy * 0.5, sz * 0.5
    b = min(float(bevel), dx * 0.42, dy * 0.42, dz * 0.42)
    if b <= 1e-5:
        return make_box(sx, sy, sz)
    m = Mesh()
    uv = [(0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.0, 1.0)]
    vx: Dict[Tuple[int, int, int], Tuple[float, float, float]] = {}
    vy: Dict[Tuple[int, int, int], Tuple[float, float, float]] = {}
    vz: Dict[Tuple[int, int, int], Tuple[float, float, float]] = {}
    for sx_sign in (-1, 1):
        for sy_sign in (-1, 1):
            for sz_sign in (-1, 1):
                key = (sx_sign, sy_sign, sz_sign)
                vx[key] = (sx_sign * dx, sy_sign * (dy - b), sz_sign * (dz - b))
                vy[key] = (sx_sign * (dx - b), sy_sign * dy, sz_sign * (dz - b))
                vz[key] = (sx_sign * (dx - b), sy_sign * (dy - b), sz_sign * dz)

    for s in (-1, 1):
        pts_x = [vx[(s, a, c)] for a, c in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        m.add_flat_polygon(pts_x, uv, (s, 0, 0))
        pts_y = [vy[(a, s, c)] for a, c in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        m.add_flat_polygon(pts_y, uv, (0, s, 0))
        pts_z = [vz[(a, c, s)] for a, c in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        m.add_flat_polygon(pts_z, uv, (0, 0, s))

    # 12 bevel strips along edges.
    for sx_sign in (-1, 1):
        for sy_sign in (-1, 1):
            pts = [
                vx[(sx_sign, sy_sign, 1)],
                vy[(sx_sign, sy_sign, 1)],
                vy[(sx_sign, sy_sign, -1)],
                vx[(sx_sign, sy_sign, -1)],
            ]
            m.add_flat_polygon(pts, uv, (sx_sign, sy_sign, 0))
    for sy_sign in (-1, 1):
        for sz_sign in (-1, 1):
            pts = [
                vy[(1, sy_sign, sz_sign)],
                vz[(1, sy_sign, sz_sign)],
                vz[(-1, sy_sign, sz_sign)],
                vy[(-1, sy_sign, sz_sign)],
            ]
            m.add_flat_polygon(pts, uv, (0, sy_sign, sz_sign))
    for sx_sign in (-1, 1):
        for sz_sign in (-1, 1):
            pts = [
                vx[(sx_sign, 1, sz_sign)],
                vz[(sx_sign, 1, sz_sign)],
                vz[(sx_sign, -1, sz_sign)],
                vx[(sx_sign, -1, sz_sign)],
            ]
            m.add_flat_polygon(pts, uv, (sx_sign, 0, sz_sign))

    # 8 corner triangles.
    for sx_sign in (-1, 1):
        for sy_sign in (-1, 1):
            for sz_sign in (-1, 1):
                key = (sx_sign, sy_sign, sz_sign)
                m.add_flat_triangle(
                    vx[key],
                    vy[key],
                    vz[key],
                    (sx_sign, sy_sign, sz_sign),
                )
    return m


def make_lathe(
    profile: Sequence[Tuple[float, float]],
    segments: int,
    center: Sequence[float] = (0.0, 0.0, 0.0),
    phase: float = 0.0,
) -> Mesh:
    """Revolve a radial profile (radius, y) around +Y.

    Profile points are ordered so outward normals are derived from the
    bottom-to-top profile tangent.  Each profile span is shaded as a hard
    ring while the revolve is smooth around the axis.
    """

    m = Mesh()
    if len(profile) < 2 or segments < 3:
        return m
    cx, cy, cz = center
    lengths = [0.0]
    for i in range(1, len(profile)):
        r0, y0 = profile[i - 1]
        r1, y1 = profile[i]
        lengths.append(lengths[-1] + math.hypot(r1 - r0, y1 - y0))
    total_len = lengths[-1] if lengths[-1] > 1e-9 else 1.0

    for s in range(len(profile) - 1):
        r0, y0 = float(profile[s][0]), float(profile[s][1])
        r1, y1 = float(profile[s + 1][0]), float(profile[s + 1][1])
        if r0 <= EPS and r1 <= EPS:
            continue
        dr, dy = r1 - r0, y1 - y0
        span = math.hypot(dr, dy)
        if span <= EPS:
            continue
        nr, ny = dy / span, -dr / span
        v0 = lengths[s] / total_len
        v1 = lengths[s + 1] / total_len

        for j in range(segments):
            th0 = phase + 2.0 * math.pi * j / segments
            th1 = phase + 2.0 * math.pi * (j + 1) / segments
            thm = 0.5 * (th0 + th1)

            def pt(r: float, y: float, th: float) -> Tuple[float, float, float]:
                return (cx + r * math.cos(th), cy + y, cz + r * math.sin(th))

            def nrm(th: float) -> Tuple[float, float, float]:
                return (nr * math.cos(th), ny, nr * math.sin(th))

            u0 = j / segments
            u1 = (j + 1) / segments
            if r0 > EPS and r1 > EPS:
                p0 = pt(r0, y0, th0)
                p1 = pt(r1, y1, th0)
                p2 = pt(r1, y1, th1)
                p3 = pt(r0, y0, th1)
                n0 = nrm(th0)
                n1 = nrm(th1)
                i0 = m.add_vertex(p0, n0, (u0, v0))
                i1 = m.add_vertex(p1, n0, (u0, v1))
                i2 = m.add_vertex(p2, n1, (u1, v1))
                i3 = m.add_vertex(p3, n1, (u1, v0))
                m.indices.extend((i0, i1, i2, i0, i2, i3))
            elif r0 <= EPS < r1:
                pa = pt(0.0, y0, th0)
                p1 = pt(r1, y1, th0)
                p2 = pt(r1, y1, th1)
                n_apex = (nr * math.cos(thm), ny, nr * math.sin(thm))
                n1 = nrm(th0)
                n2 = nrm(th1)
                i0 = m.add_vertex(pa, n_apex, (0.5 * (u0 + u1), v0))
                i1 = m.add_vertex(p1, n1, (u0, v1))
                i2 = m.add_vertex(p2, n2, (u1, v1))
                m.indices.extend((i0, i1, i2))
            else:
                p0 = pt(r0, y0, th0)
                p1 = pt(r0, y0, th1)
                pa = pt(0.0, y1, th0)
                n0 = nrm(th0)
                n1 = nrm(th1)
                n_apex = (nr * math.cos(thm), ny, nr * math.sin(thm))
                i0 = m.add_vertex(p0, n0, (u0, v0))
                i1 = m.add_vertex(pa, n_apex, (0.5 * (u0 + u1), v1))
                i2 = m.add_vertex(p1, n1, (u1, v0))
                m.indices.extend((i0, i1, i2))
    return m


def make_cylinder(
    radius: float,
    height: float,
    segments: int = 12,
    radius_top: float = None,
    phase: float = 0.0,
) -> Mesh:
    rt = radius if radius_top is None else radius_top
    half = height * 0.5
    profile = [
        (0.0, -half),
        (radius, -half),
        (rt, half),
        (0.0, half),
    ]
    return make_lathe(profile, segments, phase=phase)


def make_sphere(radius: float, segments: int = 12, rings: int = 4) -> Mesh:
    profile: List[Tuple[float, float]] = []
    for i in range(rings + 1):
        lat = -0.5 * math.pi + math.pi * i / rings
        r = 0.0 if i in (0, rings) else radius * math.cos(lat)
        profile.append((r, radius * math.sin(lat)))
    return make_lathe(profile, segments)


def make_cylinder_between(
    p1: Sequence[float],
    p2: Sequence[float],
    radius: float,
    segments: int = 10,
    bevel_caps: float = 0.0,
) -> Mesh:
    delta = v_sub(p2, p1)
    length = v_len(delta)
    if length <= 1e-9:
        return Mesh()
    ex, ey, ez = basis_from_y(delta)
    if bevel_caps > 0.0 and length > bevel_caps * 2.5:
        b = bevel_caps
        rr = max(0.01, radius - b * 0.35)
        profile = [
            (0.0, 0.0),
            (rr, 0.0),
            (radius, b),
            (radius, length - b),
            (rr, length),
            (0.0, length),
        ]
    else:
        profile = [
            (0.0, 0.0),
            (radius, 0.0),
            (radius, length),
            (0.0, length),
        ]
    local = make_lathe(profile, segments)
    return local.mapped(p1, ex, ey, ez)


def make_beam_between(
    p1: Sequence[float],
    p2: Sequence[float],
    width: float,
    depth: float,
    bevel: float = 0.0,
) -> Mesh:
    delta = v_sub(p2, p1)
    length = v_len(delta)
    if length <= 1e-9:
        return Mesh()
    ex, ey, ez = basis_from_y(delta)
    if bevel > 0.0:
        local = make_beveled_box(width, length, depth, bevel)
    else:
        local = make_box(width, length, depth)
    local = local.transformed(translate=(0.0, length * 0.5, 0.0))
    return local.mapped(p1, ex, ey, ez)


def point_in_triangle_2d(
    p: Tuple[float, float],
    a: Tuple[float, float],
    b: Tuple[float, float],
    c: Tuple[float, float],
) -> bool:
    def cross2(u: Tuple[float, float], v: Tuple[float, float]) -> float:
        return u[0] * v[1] - u[1] * v[0]

    ab = (b[0] - a[0], b[1] - a[1])
    bc = (c[0] - b[0], c[1] - b[1])
    ca = (a[0] - c[0], a[1] - c[1])
    ap = (p[0] - a[0], p[1] - a[1])
    bp = (p[0] - b[0], p[1] - b[1])
    cp = (p[0] - c[0], p[1] - c[1])
    c1 = cross2(ab, ap)
    c2 = cross2(bc, bp)
    c3 = cross2(ca, cp)
    return c1 >= -1e-10 and c2 >= -1e-10 and c3 >= -1e-10


def triangulate_polygon_2d(points: Sequence[Tuple[float, float]]) -> List[Tuple[int, int, int]]:
    pts = [(float(p[0]), float(p[1])) for p in points]
    if len(pts) < 3:
        raise ValueError("polygon needs at least 3 points")
    area = 0.0
    for i in range(len(pts)):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % len(pts)]
        area += x1 * y2 - x2 * y1
    if abs(area) < 1e-12:
        raise ValueError("degenerate polygon")
    if area < 0.0:
        pts.reverse()

    remaining = list(range(len(pts)))
    tris: List[Tuple[int, int, int]] = []
    guard = 0
    while len(remaining) > 3:
        guard += 1
        if guard > len(pts) * len(pts) + 10:
            raise ValueError("ear clipping failed")
        ear_found = False
        n = len(remaining)
        for k in range(n):
            ia = remaining[(k - 1) % n]
            ib = remaining[k]
            ic = remaining[(k + 1) % n]
            a, b, c = pts[ia], pts[ib], pts[ic]
            ab = (b[0] - a[0], b[1] - a[1])
            bc = (c[0] - b[0], c[1] - b[1])
            cross = ab[0] * bc[1] - ab[1] * bc[0]
            if cross <= 1e-10:
                continue
            contains = False
            for j in remaining:
                if j in (ia, ib, ic):
                    continue
                if point_in_triangle_2d(pts[j], a, b, c):
                    contains = True
                    break
            if contains:
                continue
            tris.append((ia, ib, ic))
            remaining.pop(k)
            ear_found = True
            break
        if not ear_found:
            raise ValueError("no ear found in polygon")
    tris.append((remaining[0], remaining[1], remaining[2]))
    return tris


def make_extruded_polygon(
    points_2d: Sequence[Tuple[float, float]],
    depth: float,
    center: Sequence[float] = (0.0, 0.0, 0.0),
) -> Mesh:
    pts = [(float(p[0]), float(p[1])) for p in points_2d]
    # Normalize winding to CCW before triangulating.
    area = 0.0
    for i in range(len(pts)):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % len(pts)]
        area += x1 * y2 - x2 * y1
    if area < 0.0:
        pts.reverse()
    tris = triangulate_polygon_2d(pts)
    # triangulate_polygon_2d may reverse its local copy; compute area again on pts.
    area = 0.0
    for i in range(len(pts)):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % len(pts)]
        area += x1 * y2 - x2 * y1
    if area < 0.0:
        pts.reverse()
        tris = triangulate_polygon_2d(pts)

    m = Mesh()
    hz = depth * 0.5
    min_x = min(p[0] for p in pts)
    max_x = max(p[0] for p in pts)
    min_y = min(p[1] for p in pts)
    max_y = max(p[1] for p in pts)
    span_x = max(max_x - min_x, 1e-6)
    span_y = max(max_y - min_y, 1e-6)

    def uv_of(p: Tuple[float, float]) -> Tuple[float, float]:
        return ((p[0] - min_x) / span_x, (p[1] - min_y) / span_y)

    for tri in tris:
        a, b, c = pts[tri[0]], pts[tri[1]], pts[tri[2]]
        m.add_flat_polygon(
            [(a[0], a[1], hz), (b[0], b[1], hz), (c[0], c[1], hz)],
            [uv_of(a), uv_of(b), uv_of(c)],
            (0, 0, 1),
        )
        m.add_flat_polygon(
            [(a[0], a[1], -hz), (b[0], b[1], -hz), (c[0], c[1], -hz)],
            [uv_of(a), uv_of(b), uv_of(c)],
            (0, 0, -1),
        )
    for i in range(len(pts)):
        p0 = pts[i]
        p1 = pts[(i + 1) % len(pts)]
        dx, dy = p1[0] - p0[0], p1[1] - p0[1]
        hint = (dy, -dx, 0.0)
        quad = [
            (p0[0], p0[1], hz),
            (p1[0], p1[1], hz),
            (p1[0], p1[1], -hz),
            (p0[0], p0[1], -hz),
        ]
        m.add_flat_polygon(quad, None, hint)
    if any(abs(c) > 1e-12 for c in center):
        m = m.transformed(translate=center)
    return m


def make_crystal_shard(
    height: float,
    radius: float,
    sides: int,
    rng: DetRNG,
    phase: float = 0.0,
    twist: float = 0.18,
) -> Mesh:
    m = Mesh()
    ring_specs = [
        (0.00, 0.36, 0.0),
        (0.14, 0.86, 0.35),
        (0.56, 1.00, 0.75),
        (0.82, 0.64, 1.0),
        (1.00, 0.00, 1.0),
    ]
    angles = []
    for i, (_, r_mul, _) in enumerate(ring_specs):
        row = []
        for j in range(sides):
            base = phase + 2.0 * math.pi * j / sides
            ang = base + twist * i * (1.0 if i else 0.0) + rng.uniform(-0.035, 0.035)
            row.append(ang)
        angles.append(row)

    def pt(ring_idx: int, j: int) -> Tuple[float, float, float]:
        y_frac, r_mul, _ = ring_specs[ring_idx]
        ang = angles[ring_idx][j]
        jitter_r = 1.0 + 0.04 * math.sin(j * 2.3 + ring_idx)
        rr = radius * r_mul * jitter_r
        return (rr * math.cos(ang), height * y_frac, rr * math.sin(ang))

    # Bottom cap.
    bottom_ring = [pt(0, j) for j in range(sides)]
    m.add_flat_polygon(bottom_ring, None, (0, -1, 0))

    for ri in range(len(ring_specs) - 1):
        r0, r1 = ring_specs[ri][1], ring_specs[ri + 1][1]
        for j in range(sides):
            k = (j + 1) % sides
            a = pt(ri, j)
            b = pt(ri, k)
            if r1 <= 1e-9:
                tip = pt(ri + 1, j)
                mid_ang = angles[ri][j] + math.pi / sides
                hint = (math.cos(mid_ang), 0.35, math.sin(mid_ang))
                m.add_flat_polygon([a, b, tip], None, hint)
            else:
                c = pt(ri + 1, k)
                d = pt(ri + 1, j)
                mid_ang = angles[ri][j] + math.pi / sides
                hint = (math.cos(mid_ang), 0.15, math.sin(mid_ang))
                m.add_flat_polygon([a, b, c, d], None, hint)
    return m


def make_arch_polygon(
    outer_radius: float,
    inner_radius: float,
    leg_height: float,
    segments: int = 14,
) -> List[Tuple[float, float]]:
    pts: List[Tuple[float, float]] = [(-outer_radius, 0.0)]
    for k in range(segments + 1):
        theta = math.pi * (1.0 - k / segments)
        pts.append((outer_radius * math.cos(theta), leg_height + outer_radius * math.sin(theta)))
    pts.append((outer_radius, 0.0))
    pts.append((inner_radius, 0.0))
    for k in range(segments + 1):
        theta = math.pi * (k / segments)
        pts.append((inner_radius * math.cos(theta), leg_height + inner_radius * math.sin(theta)))
    pts.append((-inner_radius, 0.0))
    return pts


# ---------------------------------------------------------------------------
# Asset builders
# ---------------------------------------------------------------------------


def add_beveled(
    target: Mesh,
    dims: Sequence[float],
    center: Sequence[float],
    bevel: float,
    rotate: Sequence[float] = (0.0, 0.0, 0.0),
) -> None:
    part = make_beveled_box(dims[0], dims[1], dims[2], bevel)
    if any(abs(r) > 1e-12 for r in rotate):
        part = part.transformed(translate=center, rotate=rotate)
    else:
        part = part.transformed(translate=center)
    target.extend(part)


def add_box(
    target: Mesh,
    dims: Sequence[float],
    center: Sequence[float],
    rotate: Sequence[float] = (0.0, 0.0, 0.0),
) -> None:
    part = make_box(dims[0], dims[1], dims[2])
    if any(abs(r) > 1e-12 for r in rotate):
        part = part.transformed(translate=center, rotate=rotate)
    else:
        part = part.transformed(translate=center)
    target.extend(part)


def add_cylinder(
    target: Mesh,
    radius: float,
    height: float,
    segments: int,
    center: Sequence[float],
    rotate: Sequence[float] = (0.0, 0.0, 0.0),
    radius_top: float = None,
) -> None:
    part = make_cylinder(radius, height, segments, radius_top=radius_top)
    if any(abs(r) > 1e-12 for r in rotate):
        part = part.transformed(translate=center, rotate=rotate)
    else:
        part = part.transformed(translate=center)
    target.extend(part)


def build_hull_container(rng: DetRNG) -> Mesh:
    m = Mesh()
    length = 5.4 + rng.uniform(-0.12, 0.12)
    height = 2.40 + rng.uniform(-0.04, 0.04)
    width = 2.50 + rng.uniform(-0.04, 0.04)
    cy = 0.18 + height * 0.5
    add_beveled(m, (length, height, width), (0.0, cy, 0.0), 0.12)

    # Skids and structural rails.
    for sz in (-1, 1):
        add_box(m, (length + 0.15, 0.14, 0.34), (0.0, 0.07, sz * (width * 0.34)))
        add_box(m, (length + 0.22, 0.16, 0.13), (0.0, 0.18 + 0.08, sz * (width * 0.5 + 0.02)))
        add_box(
            m,
            (length + 0.22, 0.16, 0.13),
            (0.0, 0.18 + height - 0.08, sz * (width * 0.5 + 0.02)),
        )

    # Corrugation ribs on long sides.
    rib_count = 9
    rib_jitter = rng.uniform(-0.035, 0.035)
    usable = length - 0.9
    for side in (-1, 1):
        for i in range(rib_count):
            x = -usable * 0.5 + usable * i / (rib_count - 1) + rib_jitter * (1 if i % 2 else -1)
            add_box(
                m,
                (0.11, height * 0.78, 0.09),
                (x, cy, side * (width * 0.5 + 0.045)),
            )
    # Roof ribs.
    for i in range(5):
        x = -length * 0.36 + length * 0.72 * i / 4
        add_box(m, (0.10, 0.07, width * 0.82), (x, 0.18 + height + 0.035, 0.0))

    # Corner posts.
    for sx in (-1, 1):
        for sz in (-1, 1):
            add_box(
                m,
                (0.18, height + 0.08, 0.18),
                (sx * (length * 0.5 - 0.03), cy, sz * (width * 0.5 - 0.02)),
            )

    # End doors with lock rods on +X end.
    door_z = rng.uniform(0.0, 0.05)
    for dz in (-0.58, 0.58):
        add_beveled(
            m,
            (0.08, height * 0.82, 0.98),
            (length * 0.5 + 0.045, cy, dz + door_z),
            0.025,
        )
    for bar_z in (-0.82, -0.22, 0.38, 0.92):
        part = make_cylinder_between(
            (length * 0.5 + 0.12, 0.30, bar_z + door_z),
            (length * 0.5 + 0.12, 0.18 + height - 0.12, bar_z + door_z),
            0.045,
            8,
        )
        m.extend(part)
    # Hinges.
    for hy in (0.72, 1.72):
        for hz in (-1.08, 1.08):
            add_box(m, (0.10, 0.24, 0.12), (length * 0.5 + 0.07, hy, hz))
    return m


def build_energy_cell(rng: DetRNG) -> Mesh:
    m = Mesh()
    height = 3.20 + rng.uniform(-0.16, 0.16)
    radius = 0.85 + rng.uniform(-0.035, 0.035)
    base_y = 0.18
    phase = rng.uniform(0.0, 2.0 * math.pi)

    # Foot ring.
    foot = make_lathe(
        [(0.0, 0.0), (1.02, 0.0), (1.02, 0.16), (0.92, 0.24), (0.0, 0.24)],
        18,
        center=(0.0, 0.0, 0.0),
        phase=phase,
    )
    m.extend(foot)

    # Main pressure body.
    half = height * 0.5
    body_center_y = base_y + half + 0.10
    profile = [
        (0.0, -half),
        (radius * 0.62, -half),
        (radius * 0.92, -half + 0.16),
        (radius, -half + 0.38),
        (radius, half - 0.34),
        (radius * 0.88, half - 0.15),
        (radius * 0.52, half),
        (0.0, half),
    ]
    body = make_lathe(profile, 18, center=(0.0, body_center_y, 0.0), phase=phase)
    m.extend(body)

    # Clamping bands.
    band_ys = [
        body_center_y - half * 0.55,
        body_center_y + 0.02,
        body_center_y + half * 0.55,
    ]
    for by in band_ys:
        band = make_lathe(
            [(0.0, -0.07), (radius + 0.07, -0.07), (radius + 0.07, 0.07), (0.0, 0.07)],
            18,
            center=(0.0, by, 0.0),
            phase=phase + 0.1,
        )
        m.extend(band)

    # Radial cooling fins.
    for i in range(8):
        ang = phase + 2.0 * math.pi * i / 8
        r = radius + 0.04
        fin = make_box(0.12, height * 0.72, 0.12)
        fin = fin.transformed(
            translate=(r * math.cos(ang), body_center_y, r * math.sin(ang)),
            rotate=(0.0, -ang, 0.0),
        )
        m.extend(fin)

    # Top terminals.
    top_y = body_center_y + half + 0.08
    add_cylinder(m, 0.42, 0.16, 16, (0.0, top_y, 0.0))
    for sx in (-1, 1):
        add_cylinder(m, 0.14, 0.40, 12, (sx * 0.27, top_y + 0.27, 0.0))
        add_cylinder(m, 0.19, 0.06, 12, (sx * 0.27, top_y + 0.47, 0.0))
    # Side conduit box.
    conduit_angle = phase + 0.55
    add_box(
        m,
        (0.30, 0.55, 0.16),
        ((radius + 0.09) * math.cos(conduit_angle), body_center_y, (radius + 0.09) * math.sin(conduit_angle)),
        rotate=(0.0, -conduit_angle, 0.0),
    )
    return m


def build_breaker_console(rng: DetRNG) -> Mesh:
    m = Mesh()
    tilt = math.radians(rng.uniform(14.0, 22.0))
    width = 2.75 + rng.uniform(-0.07, 0.07)
    depth = 1.15 + rng.uniform(-0.04, 0.04)

    # Base cabinet.
    add_beveled(m, (width, 0.92, depth), (0.0, 0.46, 0.0), 0.08)
    # Recessed kick plate and side bumpers.
    add_box(m, (width * 0.80, 0.22, 0.08), (0.0, 0.25, depth * 0.5 + 0.035))
    for sx in (-1, 1):
        add_beveled(m, (0.12, 0.96, depth * 0.92), (sx * (width * 0.5 + 0.05), 0.50, 0.0), 0.03)
        add_box(m, (0.10, 0.10, depth * 0.82), (sx * (width * 0.5 + 0.035), 0.06, 0.0))

    # Raised back housing with monitor.
    add_beveled(m, (width * 0.92, 1.18, 0.42), (0.0, 1.37, -depth * 0.27), 0.07)
    add_beveled(m, (1.18, 0.54, 0.07), (-0.28, 1.56, -depth * 0.27 + 0.24), 0.025)
    add_box(m, (0.93, 0.34, 0.025), (-0.28, 1.56, -depth * 0.27 + 0.283))
    # Small status lights on back housing.
    for i in range(4):
        add_cylinder(
            m,
            0.035,
            0.045,
            8,
            (0.34 + i * 0.15, 1.66, -depth * 0.27 + 0.225),
            rotate=(math.pi * 0.5, 0.0, 0.0),
        )

    # Slanted control deck built in local space and transformed as one unit.
    deck = Mesh()
    add_beveled(deck, (width * 0.88, 0.14, depth * 0.78), (0.0, 0.0, 0.0), 0.04)
    # Keyboard-style button matrix.
    for row in range(2):
        for col in range(7):
            bx = -0.78 + col * 0.26
            bz = -0.17 + row * 0.32
            add_cylinder(deck, 0.052, 0.065, 8, (bx, 0.10, bz))
    # Two large rotary knobs.
    for kx in (-1.02, 1.02):
        add_cylinder(deck, 0.095, 0.09, 10, (kx, 0.115, 0.05))
        add_cylinder(deck, 0.055, 0.12, 8, (kx, 0.16, 0.05))
    deck_t = deck.transformed(
        translate=(0.0, 1.02, depth * 0.19),
        rotate=(-tilt, 0.0, 0.0),
    )
    m.extend(deck_t)

    # Lever on the right.
    lever_base = (width * 0.34, 1.02, depth * 0.22)
    add_cylinder(m, 0.11, 0.10, 10, lever_base)
    part = make_cylinder_between(
        lever_base,
        (width * 0.34, 1.52, depth * 0.22 + 0.20),
        0.042,
        8,
    )
    m.extend(part)
    add_cylinder(m, 0.095, 0.16, 10, (width * 0.34, 1.55, depth * 0.22 + 0.22))

    # Top warning beacon.
    add_cylinder(m, 0.075, 0.16, 10, (width * 0.27, 2.04, -depth * 0.28))
    add_cylinder(m, 0.11, 0.22, 12, (width * 0.27, 2.22, -depth * 0.28), radius_top=0.08)
    return m


def build_wind_turbine(rng: DetRNG) -> Mesh:
    m = Mesh()
    tower_h = 7.4 + rng.uniform(-0.30, 0.30)
    blade_len = 2.75 + rng.uniform(-0.22, 0.22)
    blade_phase = rng.uniform(-0.06, 0.06)
    hub_y = tower_h + 0.55

    # Foundation and tower.
    foundation = make_lathe(
        [(0.0, 0.0), (1.55, 0.0), (1.55, 0.28), (1.20, 0.48), (0.0, 0.48)],
        16,
        phase=0.2,
    )
    m.extend(foundation)
    tower = make_lathe(
        [
            (0.0, 0.42),
            (0.64, 0.42),
            (0.56, tower_h * 0.35),
            (0.43, tower_h * 0.72),
            (0.32, tower_h),
            (0.0, tower_h),
        ],
        16,
        phase=math.pi / 16.0,
    )
    m.extend(tower)
    # Service door and climbing rungs.
    add_beveled(m, (0.36, 0.62, 0.10), (0.0, 0.92, 0.60), 0.025)
    for i in range(5):
        add_box(m, (0.42, 0.055, 0.055), (0.0, 1.55 + i * 0.36, 0.53 - i * 0.012))

    # Nacelle.
    add_beveled(m, (0.88, 0.78, 1.70), (0.0, hub_y, -0.34), 0.12)
    add_beveled(m, (0.70, 0.22, 0.82), (0.0, hub_y + 0.48, -0.25), 0.05)
    add_box(m, (0.05, 0.18, 0.44), (0.0, hub_y + 0.64, -0.44))

    # Hub and nose cone.
    hub = make_sphere(0.36, segments=12, rings=4).transformed(translate=(0.0, hub_y, 0.58))
    m.extend(hub)
    add_cylinder(m, 0.18, 0.38, 12, (0.0, hub_y, 0.92), rotate=(math.pi * 0.5, 0.0, 0.0), radius_top=0.06)

    # Three extruded tapered blades.
    for blade_idx in range(3):
        poly = [
            (-0.14, 0.0),
            (0.14, 0.0),
            (0.11, blade_len * 0.26),
            (0.055, blade_len * 0.64),
            (0.018, blade_len),
            (-0.045, blade_len * 0.93),
            (-0.095, blade_len * 0.42),
        ]
        blade = make_extruded_polygon(poly, 0.085).transformed(translate=(0.0, 0.0, 0.0))
        ang = blade_phase + 2.0 * math.pi * blade_idx / 3.0 + 0.30
        blade = blade.transformed(
            translate=(0.0, hub_y, 0.66),
            rotate=(0.0, 0.0, ang),
        )
        m.extend(blade)

    # Rear yaw vane / sensor.
    add_box(m, (0.08, 0.38, 0.52), (0.0, hub_y + 0.52, -1.18), rotate=(math.radians(-18.0), 0.0, 0.0))
    add_cylinder(m, 0.09, 0.22, 8, (0.0, hub_y, -1.22), rotate=(math.pi * 0.5, 0.0, 0.0))
    return m


def build_gate_arch(rng: DetRNG) -> Mesh:
    m = Mesh()
    outer_r = 2.30 + rng.uniform(-0.10, 0.10)
    inner_r = 1.55 + rng.uniform(-0.055, 0.055)
    leg_h = 2.0 + rng.uniform(-0.06, 0.06)
    depth = 1.20 + rng.uniform(-0.04, 0.04)
    segments = 14

    arch_poly = make_arch_polygon(outer_r, inner_r, leg_h, segments=segments)
    arch = make_extruded_polygon(arch_poly, depth, center=(0.0, 0.30, 0.0))
    m.extend(arch)

    pillar_x = (outer_r + inner_r) * 0.5
    # Footings.
    for sx in (-1, 1):
        add_beveled(m, (1.10, 0.34, depth + 0.36), (sx * pillar_x, 0.17, 0.0), 0.06)
        add_beveled(
            m,
            (0.22, leg_h * 0.78, depth + 0.18),
            (sx * (outer_r + 0.04), 0.34 + leg_h * 0.42, 0.0),
            0.035,
        )
        add_box(
            m,
            (0.08, leg_h * 0.52, depth * 0.55),
            (sx * (inner_r - 0.04), 0.34 + leg_h * 0.48, 0.0),
        )

    # Keystone and crown blocks.
    crown_y = 0.30 + leg_h + outer_r
    keystone_y = crown_y - 0.25 + rng.uniform(-0.025, 0.025)
    add_beveled(m, (0.58, 0.52, depth + 0.20), (0.0, keystone_y, 0.0), 0.07)
    for sx in (-1, 1):
        block_y = 0.30 + leg_h + math.sqrt(max(outer_r * outer_r - (sx * 0.95) ** 2, 0.01))
        add_beveled(
            m,
            (0.46, 0.28, depth + 0.12),
            (sx * 0.95, block_y + 0.05, 0.0),
            0.045,
            rotate=(0.0, 0.0, -sx * math.radians(22.0)),
        )
    # Signal lamps on outer pillars.
    for sx in (-1, 1):
        add_cylinder(
            m,
            0.13,
            0.26,
            12,
            (sx * (outer_r - 0.10), 0.30 + leg_h + 0.08, depth * 0.5 + 0.02),
            rotate=(math.pi * 0.5, 0.0, 0.0),
        )
    return m


def build_relay_beacon(rng: DetRNG) -> Mesh:
    m = Mesh()
    mast_h = 4.7 + rng.uniform(-0.30, 0.30)
    dish_yaw = rng.uniform(-0.45, 0.45)
    dish_scale = 1.0 + rng.uniform(-0.08, 0.08)

    # Base platform.
    add_beveled(m, (1.95, 0.28, 1.95), (0.0, 0.14, 0.0), 0.07)
    add_beveled(m, (1.20, 0.20, 1.20), (0.0, 0.38, 0.0), 0.05)

    # Three tripod legs.
    for i in range(3):
        ang = math.pi * 0.5 + 2.0 * math.pi * i / 3.0
        p1 = (0.86 * math.cos(ang), 0.30, 0.86 * math.sin(ang))
        p2 = (0.26 * math.cos(ang), 1.35, 0.26 * math.sin(ang))
        m.extend(make_beam_between(p1, p2, 0.12, 0.12, bevel=0.015))
    # Cross-brace ring.
    for i in range(3):
        a0 = 2.0 * math.pi * i / 3.0
        a1 = 2.0 * math.pi * (i + 1) / 3.0
        p0 = (0.54 * math.cos(a0), 0.85, 0.54 * math.sin(a0))
        p1 = (0.54 * math.cos(a1), 0.85, 0.54 * math.sin(a1))
        m.extend(make_beam_between(p0, p1, 0.075, 0.075))

    # Mast.
    mast_profile = [
        (0.0, 1.05),
        (0.28, 1.05),
        (0.22, 2.0),
        (0.17, 3.2),
        (0.12, mast_h),
        (0.0, mast_h),
    ]
    m.extend(make_lathe(mast_profile, 12, phase=0.2))

    # Mid equipment platform and panels.
    platform = make_lathe(
        [(0.0, 0.0), (0.72, 0.0), (0.72, 0.10), (0.60, 0.16), (0.0, 0.16)],
        12,
        center=(0.0, 1.98, 0.0),
        phase=0.2,
    )
    m.extend(platform)
    for sx in (-1, 1):
        add_beveled(
            m,
            (0.48, 0.62, 0.12),
            (sx * 0.89, 2.18, 0.0),
            0.025,
            rotate=(0.0, 0.0, sx * math.radians(7.0)),
        )
    # Support struts from platform to panels.
    for sx in (-1, 1):
        m.extend(
            make_beam_between(
                (sx * 0.26, 2.04, 0.0),
                (sx * 0.70, 2.10, 0.0),
                0.055,
                0.055,
            )
        )

    # Satellite dish oriented toward a seeded azimuth.
    dish_dir = v_norm((math.sin(dish_yaw), 0.32, math.cos(dish_yaw)))
    ex, ey, ez = basis_from_y(dish_dir, spin=0.25)
    dish_origin = (0.0, 3.05, 0.0)
    dish_profile = [
        (0.0, 0.0),
        (0.46 * dish_scale, 0.07),
        (0.62 * dish_scale, 0.20),
        (0.60 * dish_scale, 0.25),
        (0.42 * dish_scale, 0.13),
        (0.18 * dish_scale, 0.045),
        (0.0, 0.025),
    ]
    dish_local = make_lathe(dish_profile, 14, phase=0.1)
    dish = dish_local.mapped(dish_origin, ex, ey, ez)
    m.extend(dish)
    # Feed arm and receiver.
    feed_end = v_add(dish_origin, v_scale(ey, 0.62 * dish_scale))
    m.extend(make_cylinder_between(dish_origin, feed_end, 0.045, 8))
    add_cylinder(
        m,
        0.12 * dish_scale,
        0.15,
        10,
        (feed_end[0], feed_end[1], feed_end[2]),
    )
    # Dish mounting collar.
    add_cylinder(m, 0.34, 0.14, 12, (0.0, 2.86, 0.0))

    # Top beacon and antenna rods.
    add_cylinder(m, 0.16, 0.16, 12, (0.0, mast_h + 0.06, 0.0))
    add_cylinder(m, 0.13, 0.34, 12, (0.0, mast_h + 0.30, 0.0), radius_top=0.06)
    add_cylinder(m, 0.07, 0.16, 10, (0.0, mast_h + 0.55, 0.0), radius_top=0.015)
    for i in range(4):
        ang = math.pi * 0.25 + 2.0 * math.pi * i / 4.0
        p1 = (0.11 * math.cos(ang), mast_h - 0.25, 0.11 * math.sin(ang))
        p2 = (0.58 * math.cos(ang), mast_h + 0.16, 0.58 * math.sin(ang))
        m.extend(make_cylinder_between(p1, p2, 0.025, 6))
    return m


def build_ore_crystal(rng: DetRNG) -> Mesh:
    m = Mesh()
    # Rock mound built from several seeded beveled blocks.
    for i in range(5):
        ang = 2.0 * math.pi * i / 5.0 + rng.uniform(-0.25, 0.25)
        r = rng.uniform(0.25, 0.62)
        dims = (
            rng.uniform(0.75, 1.15),
            rng.uniform(0.26, 0.44),
            rng.uniform(0.70, 1.05),
        )
        add_beveled(
            m,
            dims,
            (r * math.cos(ang), 0.16 + rng.uniform(-0.04, 0.05), r * math.sin(ang)),
            0.06,
            rotate=(rng.uniform(-0.12, 0.12), rng.uniform(0.0, math.pi), rng.uniform(-0.12, 0.12)),
        )

    # Main crystal and surrounding shards.
    shard_count = 7
    main_h = 2.35 + rng.uniform(-0.20, 0.20)
    main_r = 0.43 + rng.uniform(-0.04, 0.04)
    for i in range(shard_count):
        if i == 0:
            h = main_h
            r = main_r
            x = 0.0
            z = 0.0
            tilt_x = rng.uniform(-0.08, 0.08)
            tilt_z = rng.uniform(-0.08, 0.08)
            sides = 6
        else:
            ang = 2.0 * math.pi * (i - 1) / (shard_count - 1) + rng.uniform(-0.28, 0.28)
            dist = rng.uniform(0.55, 1.02)
            h = rng.uniform(0.72, 1.75)
            r = rng.uniform(0.21, 0.34)
            x = dist * math.cos(ang)
            z = dist * math.sin(ang)
            outward = v_norm((x, 0.0, z))
            tilt_strength = rng.uniform(0.12, 0.38)
            tilt_x = -math.sin(ang) * tilt_strength
            tilt_z = math.cos(ang) * tilt_strength
            sides = rng.randint(5, 6)
        shard = make_crystal_shard(
            h,
            r,
            sides,
            rng,
            phase=rng.uniform(0.0, 2.0 * math.pi),
            twist=rng.uniform(0.12, 0.24),
        )
        shard = shard.transformed(
            translate=(x, 0.20, z),
            rotate=(tilt_x, rng.uniform(0.0, math.pi), tilt_z),
        )
        m.extend(shard)

    # Small loose fragments.
    for _ in range(4):
        ang = rng.uniform(0.0, 2.0 * math.pi)
        dist = rng.uniform(0.85, 1.25)
        frag = make_crystal_shard(
            rng.uniform(0.28, 0.48),
            rng.uniform(0.10, 0.16),
            5,
            rng,
            phase=rng.uniform(0.0, 2.0 * math.pi),
        )
        frag = frag.transformed(
            translate=(dist * math.cos(ang), 0.12, dist * math.sin(ang)),
            rotate=(rng.uniform(-0.35, 0.35), rng.uniform(0.0, math.pi), rng.uniform(-0.35, 0.35)),
        )
        m.extend(frag)
    return m


def build_drone(rng: DetRNG) -> Mesh:
    m = Mesh()
    body_len = 1.28 + rng.uniform(-0.08, 0.08)
    body_w = 0.98 + rng.uniform(-0.06, 0.06)
    spread_x = 1.25 + rng.uniform(-0.08, 0.08)
    spread_z = 1.05 + rng.uniform(-0.08, 0.08)
    body_y = 1.05
    rotor_phase = rng.uniform(0.0, 2.0 * math.pi)

    # Central body and canopy.
    add_beveled(m, (body_w, 0.36, body_len), (0.0, body_y, 0.0), 0.08)
    add_beveled(m, (0.58, 0.20, 0.72), (0.0, body_y + 0.25, -0.08), 0.06)
    add_box(m, (0.64, 0.06, 0.10), (0.0, body_y + 0.36, -0.08))
    # Nose bumper.
    add_beveled(m, (0.62, 0.22, 0.20), (0.0, body_y, body_len * 0.5 + 0.04), 0.04)

    rotor_positions = [
        (-spread_x, body_y, -spread_z),
        (spread_x, body_y, -spread_z),
        (-spread_x, body_y, spread_z),
        (spread_x, body_y, spread_z),
    ]
    for idx, (rx, ry, rz) in enumerate(rotor_positions):
        # Arm from body corner to rotor mount.
        body_sx = -1 if rx < 0 else 1
        body_sz = -1 if rz < 0 else 1
        p1 = (body_sx * body_w * 0.34, ry, body_sz * body_len * 0.32)
        p2 = (rx, ry, rz)
        m.extend(make_beam_between(p1, p2, 0.14, 0.12, bevel=0.018))
        # Motor mount and rotor hub.
        add_cylinder(m, 0.16, 0.22, 12, (rx, ry - 0.02, rz))
        add_cylinder(m, 0.20, 0.08, 12, (rx, ry + 0.13, rz))
        add_cylinder(m, 0.075, 0.16, 10, (rx, ry + 0.24, rz))
        # Three rotor blades.
        for blade_i in range(3):
            ang = rotor_phase + 0.4 * idx + 2.0 * math.pi * blade_i / 3.0
            blade = make_beveled_box(0.98, 0.035, 0.115, 0.012)
            blade = blade.transformed(
                translate=(0.54, 0.0, 0.0),
                rotate=(0.0, 0.0, 0.0),
            )
            blade = blade.transformed(
                translate=(rx, ry + 0.25, rz),
                rotate=(0.0, ang, 0.0),
            )
            m.extend(blade)
        # Rotor guard ring suggestions with four short posts.
        for guard_i in range(4):
            ga = math.pi * 0.25 + guard_i * math.pi * 0.5
            gx, gz = rx + 0.38 * math.cos(ga), rz + 0.38 * math.sin(ga)
            add_cylinder(m, 0.022, 0.28, 6, (gx, ry + 0.10, gz))

    # Landing skids and struts.
    for sx in (-1, 1):
        add_beveled(m, (0.10, 0.10, 1.90), (sx * 0.62, 0.28, 0.0), 0.025)
        for sz in (-1, 1):
            m.extend(
                make_beam_between(
                    (sx * body_w * 0.30, body_y - 0.16, sz * body_len * 0.28),
                    (sx * 0.62, 0.33, sz * 0.70),
                    0.075,
                    0.075,
                )
            )

    # Camera gimbal under nose.
    add_cylinder(m, 0.13, 0.14, 10, (0.0, body_y - 0.24, body_len * 0.30))
    cam = make_sphere(0.19, segments=12, rings=4).transformed(
        translate=(0.0, body_y - 0.43, body_len * 0.34)
    )
    m.extend(cam)
    lens = make_cylinder(0.115, 0.14, 12).transformed(
        translate=(0.0, body_y - 0.43, body_len * 0.48),
        rotate=(math.pi * 0.5, 0.0, 0.0),
    )
    m.extend(lens)

    # Rear antenna pair.
    for sx in (-1, 1):
        m.extend(
            make_cylinder_between(
                (sx * 0.22, body_y + 0.18, -body_len * 0.38),
                (sx * 0.30, body_y + 0.72, -body_len * 0.48),
                0.018,
                6,
            )
        )
    return m


def build_mech(rng: DetRNG) -> Mesh:
    m = Mesh()
    hip_w = 0.44 + rng.uniform(-0.025, 0.025)
    shoulder_w = 1.06 + rng.uniform(-0.04, 0.04)
    stance = rng.uniform(-0.025, 0.025)
    head_yaw = rng.uniform(-0.06, 0.06)
    cannon_len = 0.95 + rng.uniform(-0.08, 0.08)

    # Pelvis and abdomen.
    add_beveled(m, (1.12, 0.52, 0.76), (0.0, 2.10, 0.0), 0.08)
    add_cylinder(m, 0.28, 0.34, 12, (0.0, 2.42, 0.0))

    # Torso and chest plates.
    add_beveled(m, (1.52, 1.24, 0.96), (0.0, 3.04, 0.0), 0.12)
    add_beveled(m, (0.62, 0.66, 0.16), (0.0, 3.22, 0.53), 0.045)
    add_box(m, (0.42, 0.46, 0.06), (0.0, 3.22, 0.63))
    # Reactor core on chest.
    add_cylinder(
        m,
        0.28,
        0.18,
        14,
        (0.0, 3.12, 0.60),
        rotate=(math.pi * 0.5, 0.0, 0.0),
    )
    add_cylinder(
        m,
        0.17,
        0.21,
        12,
        (0.0, 3.12, 0.65),
        rotate=(math.pi * 0.5, 0.0, 0.0),
    )

    # Backpack and exhaust stacks.
    add_beveled(m, (0.94, 0.88, 0.38), (0.0, 3.10, -0.64), 0.08)
    for sx in (-1, 1):
        p1 = (sx * 0.32, 3.48, -0.72)
        p2 = (sx * 0.38, 4.04, -0.88)
        m.extend(make_cylinder_between(p1, p2, 0.095, 10))
        add_cylinder(m, 0.12, 0.08, 10, p2, rotate=(math.radians(14.0), 0.0, 0.0))

    # Head with visor and antenna.
    add_beveled(m, (0.66, 0.39, 0.56), (0.0, 3.89, 0.05), 0.06, rotate=(0.0, head_yaw, 0.0))
    add_beveled(m, (0.46, 0.13, 0.08), (0.0, 3.91, 0.35), 0.02, rotate=(0.0, head_yaw, 0.0))
    for sx in (-1, 1):
        m.extend(
            make_cylinder_between(
                (sx * 0.24, 4.06, 0.02),
                (sx * 0.30, 4.40, -0.04),
                0.016,
                6,
            )
        )

    # Shoulder pauldrons and arms.
    for side in (-1, 1):
        sx = side * shoulder_w
        add_beveled(
            m,
            (0.72, 0.56, 0.74),
            (sx, 3.38, 0.0),
            0.085,
            rotate=(0.0, 0.0, side * math.radians(-6.0)),
        )
        arm_x = side * (shoulder_w + 0.27)
        add_beveled(m, (0.36, 0.78, 0.42), (arm_x, 2.75, 0.0), 0.055)
        add_cylinder(m, 0.20, 0.30, 12, (arm_x, 2.34, 0.02), rotate=(0.0, 0.0, math.pi * 0.5))
        add_beveled(m, (0.40, 0.86, 0.44), (arm_x, 1.88, 0.08), 0.055)
        # Hands / grippers.
        add_beveled(m, (0.34, 0.30, 0.38), (arm_x, 1.32, 0.12), 0.045)
        for finger in (-1, 1):
            add_beveled(
                m,
                (0.10, 0.26, 0.16),
                (arm_x + finger * 0.13, 1.10, 0.18),
                0.025,
            )
        if side == 1:
            # Arm cannon replacing the right gripper detail.
            add_cylinder(m, 0.20, 0.46, 12, (arm_x, 1.52, 0.18), rotate=(math.pi * 0.5, 0.0, 0.0))
            m.extend(
                make_cylinder_between(
                    (arm_x, 1.52, 0.28),
                    (arm_x, 1.52, 0.28 + cannon_len),
                    0.115,
                    12,
                )
            )
            add_cylinder(
                m,
                0.155,
                0.16,
                12,
                (arm_x, 1.52, 0.28 + cannon_len - 0.05),
                rotate=(math.pi * 0.5, 0.0, 0.0),
            )
        # Shoulder hydraulic strut.
        m.extend(
            make_cylinder_between(
                (side * (shoulder_w - 0.30), 3.42, -0.30),
                (arm_x, 2.58, -0.20),
                0.035,
                6,
            )
        )

    # Legs, knees, feet.
    for side in (-1, 1):
        lx = side * hip_w
        fx = lx + side * stance
        add_cylinder(m, 0.24, 0.34, 12, (lx, 1.98, 0.0), rotate=(0.0, 0.0, math.pi * 0.5))
        add_beveled(m, (0.54, 0.78, 0.60), (lx, 1.54, 0.0), 0.065)
        add_cylinder(m, 0.24, 0.34, 12, (lx, 1.08, 0.05), rotate=(0.0, 0.0, math.pi * 0.5))
        add_beveled(m, (0.44, 0.82, 0.50), (fx, 0.66, 0.02), 0.055)
        add_beveled(m, (0.66, 0.26, 1.08), (fx, 0.13, 0.18), 0.055)
        add_beveled(m, (0.46, 0.20, 0.28), (fx, 0.10, 0.80), 0.035)
        # Knee guard.
        add_beveled(m, (0.42, 0.30, 0.15), (lx, 1.10, 0.35), 0.035)
    return m


def build_terrain_tile(rng: DetRNG) -> Mesh:
    m = Mesh()
    grid = 17
    size = 9.0 + rng.uniform(-0.3, 0.3)
    cell = size / (grid - 1)
    half = size * 0.5
    base_y = -0.18
    phase_a = rng.uniform(0.0, 2.0 * math.pi)
    phase_b = rng.uniform(0.0, 2.0 * math.pi)
    amp_a = rng.uniform(0.14, 0.24)
    amp_b = rng.uniform(0.05, 0.10)

    heights: List[List[float]] = []
    for j in range(grid):
        row = []
        for i in range(grid):
            u = i / (grid - 1)
            v = j / (grid - 1)
            h = (
                0.18
                + amp_a * math.sin(2.0 * math.pi * 1.35 * u + phase_a) * math.cos(2.0 * math.pi * 1.1 * v + phase_b)
                + amp_b * math.sin(2.0 * math.pi * 2.2 * (u + v) + phase_a * 0.7)
                + rng.uniform(-0.035, 0.035)
            )
            row.append(h)
        heights.append(row)

    top_indices: List[List[int]] = [[0] * grid for _ in range(grid)]
    for j in range(grid):
        for i in range(grid):
            x = -half + i * cell
            z = -half + j * cell
            h = heights[j][i]
            h_l = heights[j][max(i - 1, 0)]
            h_r = heights[j][min(i + 1, grid - 1)]
            h_d = heights[max(j - 1, 0)][i]
            h_u = heights[min(j + 1, grid - 1)][i]
            dhdx = (h_r - h_l) / (2.0 * cell)
            dhdz = (h_u - h_d) / (2.0 * cell)
            normal = v_norm((-dhdx, 1.0, -dhdz))
            idx = m.add_vertex(
                (x, h, z),
                normal,
                (i / (grid - 1), j / (grid - 1)),
            )
            top_indices[j][i] = idx

    for j in range(grid - 1):
        for i in range(grid - 1):
            a = top_indices[j][i]
            b = top_indices[j + 1][i]
            c = top_indices[j + 1][i + 1]
            d = top_indices[j][i + 1]
            m.indices.extend((a, b, c, a, c, d))

    # Vertical skirt around the heightfield boundary.
    def add_skirt_quad(p0: Tuple[float, float, float], p1: Tuple[float, float, float], hint: Tuple[float, float, float]) -> None:
        q = [
            p0,
            p1,
            (p1[0], base_y, p1[2]),
            (p0[0], base_y, p0[2]),
        ]
        m.add_flat_polygon(
            q,
            [(0.0, 1.0), (1.0, 1.0), (1.0, 0.0), (0.0, 0.0)],
            hint,
        )

    for i in range(grid - 1):
        x0 = -half + i * cell
        x1 = -half + (i + 1) * cell
        add_skirt_quad(
            (x0, heights[0][i], -half),
            (x1, heights[0][i + 1], -half),
            (0.0, 0.0, -1.0),
        )
        add_skirt_quad(
            (x0, heights[grid - 1][i], half),
            (x1, heights[grid - 1][i + 1], half),
            (0.0, 0.0, 1.0),
        )
    for j in range(grid - 1):
        z0 = -half + j * cell
        z1 = -half + (j + 1) * cell
        add_skirt_quad(
            (-half, heights[j][0], z0),
            (-half, heights[j + 1][0], z1),
            (-1.0, 0.0, 0.0),
        )
        add_skirt_quad(
            (half, heights[j][grid - 1], z0),
            (half, heights[j + 1][grid - 1], z1),
            (1.0, 0.0, 0.0),
        )
    # Bottom face.
    m.add_flat_polygon(
        [(-half, base_y, half), (half, base_y, half), (half, base_y, -half), (-half, base_y, -half)],
        [(0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.0, 1.0)],
        (0.0, -1.0, 0.0),
    )
    return m


def build_bridge_segment(rng: DetRNG) -> Mesh:
    m = Mesh()
    length = 6.0 + rng.uniform(-0.25, 0.25)
    width = 2.45 + rng.uniform(-0.10, 0.10)
    deck_y = 1.02 + rng.uniform(-0.04, 0.04)
    truss_bias = rng.uniform(-0.035, 0.035)
    half_len = length * 0.5

    # Deck and road strips.
    add_beveled(m, (length, 0.34, width), (0.0, deck_y, 0.0), 0.07)
    strip_count = 8
    for i in range(strip_count):
        x = -half_len * 0.82 + half_len * 1.64 * i / (strip_count - 1)
        add_box(m, (0.22, 0.05, width * 0.86), (x, deck_y + 0.195, 0.0))
    # Side girders.
    for sz in (-1, 1):
        z = sz * (width * 0.5 - 0.02)
        add_box(m, (length + 0.10, 0.44, 0.18), (0.0, deck_y - 0.20, z))

    # Rail trusses on both sides.
    post_xs = [-half_len * 0.88 + half_len * 1.76 * i / 4.0 for i in range(5)]
    rail_y = deck_y + 1.28 + truss_bias
    for sz in (-1, 1):
        z = sz * (width * 0.5 + 0.08)
        # Top rail.
        add_box(m, (length * 0.96, 0.13, 0.13), (0.0, rail_y, z))
        # Vertical posts.
        for px in post_xs:
            m.extend(
                make_beam_between(
                    (px, deck_y + 0.16, z),
                    (px, rail_y, z),
                    0.11,
                    0.11,
                )
            )
        # Diagonal braces between adjacent posts.
        for i in range(len(post_xs) - 1):
            x0, x1 = post_xs[i], post_xs[i + 1]
            if (i + (0 if sz > 0 else 1)) % 2 == 0:
                p0, p1 = (x0, deck_y + 0.18, z), (x1, rail_y - 0.04, z)
            else:
                p0, p1 = (x0, rail_y - 0.04, z), (x1, deck_y + 0.18, z)
            m.extend(make_beam_between(p0, p1, 0.075, 0.075))
    # End posts and caps.
    for sx in (-1, 1):
        for sz in (-1, 1):
            add_beveled(
                m,
                (0.26, 1.42, 0.26),
                (sx * (half_len * 0.92), deck_y + 0.70, sz * (width * 0.5 + 0.08)),
                0.045,
            )
            add_box(
                m,
                (0.36, 0.12, 0.36),
                (sx * (half_len * 0.92), deck_y + 1.45, sz * (width * 0.5 + 0.08)),
            )

    # Four piers under the deck with cross braces and footings.
    for px in (-half_len * 0.68, half_len * 0.68):
        for sz in (-1, 1):
            pz = sz * (width * 0.32)
            m.extend(
                make_beam_between(
                    (px, 0.10, pz),
                    (px, deck_y - 0.34, pz),
                    0.24,
                    0.24,
                    bevel=0.025,
                )
            )
            add_beveled(m, (0.62, 0.16, 0.50), (px, 0.08, pz), 0.035)
        # Cross beam between pier pair and diagonal braces.
        m.extend(
            make_beam_between(
                (px, deck_y - 0.34, -width * 0.32),
                (px, deck_y - 0.34, width * 0.32),
                0.16,
                0.16,
            )
        )
        m.extend(
            make_beam_between(
                (px, 0.25, -width * 0.32),
                (px, deck_y - 0.42, width * 0.32),
                0.075,
                0.075,
            )
        )
    # Two signal lamps on top of end posts.
    for sx in (-1, 1):
        add_cylinder(
            m,
            0.12,
            0.20,
            10,
            (sx * (half_len * 0.92), deck_y + 1.66, width * 0.5 + 0.08),
        )
        add_cylinder(
            m,
            0.09,
            0.18,
            10,
            (sx * (half_len * 0.92), deck_y + 1.83, width * 0.5 + 0.08),
            radius_top=0.035,
        )
    return m


def build_forge_core(rng: DetRNG) -> Mesh:
    m = Mesh()
    body_radius = 1.45 + rng.uniform(-0.06, 0.06)
    body_height = 2.35 + rng.uniform(-0.12, 0.12)
    fin_phase = rng.uniform(0.0, 2.0 * math.pi)
    pipe_side = 1.0 if rng.random() > 0.5 else -1.0

    # Foundation.
    base = make_lathe(
        [
            (0.0, 0.0),
            (2.05, 0.0),
            (2.05, 0.28),
            (1.86, 0.46),
            (1.62, 0.58),
            (0.0, 0.58),
        ],
        18,
        phase=0.15,
    )
    m.extend(base)

    # Main furnace shell.
    top_y = 0.58 + body_height
    profile = [
        (0.0, 0.58),
        (body_radius, 0.58),
        (body_radius + 0.10, 0.88),
        (body_radius, 0.88 + body_height * 0.34),
        (body_radius * 0.88, 0.88 + body_height * 0.64),
        (body_radius * 0.68, top_y - 0.20),
        (body_radius * 0.62, top_y),
        (0.0, top_y),
    ]
    m.extend(make_lathe(profile, 18, phase=0.25))

    # Riveted lower band and bolt ring.
    band = make_lathe(
        [
            (0.0, 0.55),
            (body_radius + 0.16, 0.55),
            (body_radius + 0.16, 0.76),
            (0.0, 0.76),
        ],
        18,
        phase=0.25,
    )
    m.extend(band)
    for i in range(12):
        ang = fin_phase + 2.0 * math.pi * i / 12.0
        add_cylinder(
            m,
            0.085,
            0.12,
            6,
            (1.92 * math.cos(ang), 0.65, 1.92 * math.sin(ang)),
            rotate=(math.pi * 0.5, 0.0, 0.0),
        )

    # Radial stiffening fins.
    for i in range(8):
        ang = fin_phase + 2.0 * math.pi * i / 8.0
        r = body_radius * 0.95
        fin = make_beveled_box(0.26, body_height * 0.72, 0.18, 0.035)
        fin = fin.transformed(
            translate=(r * math.cos(ang), 0.75 + body_height * 0.40, r * math.sin(ang)),
            rotate=(0.0, -ang, 0.0),
        )
        m.extend(fin)

    # Chimney stack with flared cap.
    chimney_top = top_y + 1.55
    chimney = make_lathe(
        [
            (0.0, top_y),
            (0.58, top_y),
            (0.52, top_y + 0.70),
            (0.46, chimney_top - 0.18),
            (0.64, chimney_top - 0.04),
            (0.64, chimney_top + 0.12),
            (0.50, chimney_top + 0.12),
            (0.50, chimney_top),
            (0.0, chimney_top),
        ],
        14,
        phase=0.35,
    )
    m.extend(chimney)

    # Front furnace hatch and glowing core sphere.
    hatch_z = body_radius * 0.97
    m.extend(
        make_cylinder_between(
            (0.0, 1.55, hatch_z - 0.10),
            (0.0, 1.55, hatch_z + 0.22),
            0.58,
            16,
            bevel_caps=0.03,
        )
    )
    core = make_sphere(0.40, segments=14, rings=4).transformed(
        translate=(0.0, 1.55, hatch_z + 0.20)
    )
    m.extend(core)
    # Hatch clamps around the opening.
    for i in range(6):
        ang = 2.0 * math.pi * i / 6.0 + 0.3
        cx = 0.50 * math.cos(ang)
        cy = 1.55 + 0.50 * math.sin(ang)
        add_beveled(m, (0.16, 0.11, 0.24), (cx, cy, hatch_z + 0.26), 0.025)

    # Side pipe assembly with elbows.
    px = pipe_side * (body_radius + 0.16)
    p1 = (px, 1.65, 0.0)
    p2 = (pipe_side * 2.18, 1.65, 0.0)
    p3 = (pipe_side * 2.18, 2.85, 0.0)
    p4 = (pipe_side * 1.95, 3.15, 0.0)
    m.extend(make_cylinder_between(p1, p2, 0.13, 12))
    m.extend(make_sphere(0.17, 12, 3).transformed(translate=p2))
    m.extend(make_cylinder_between(p2, p3, 0.13, 12))
    m.extend(make_sphere(0.17, 12, 3).transformed(translate=p3))
    m.extend(make_cylinder_between(p3, p4, 0.13, 12))

    # Side hopper/control box on the opposite side.
    add_beveled(m, (0.86, 0.70, 0.78), (-pipe_side * 1.76, 0.95, 0.0), 0.07)
    add_box(m, (0.08, 0.40, 0.42), (-pipe_side * 2.20, 1.02, 0.0))
    add_cylinder(
        m,
        0.11,
        0.72,
        10,
        (-pipe_side * 1.65, 1.26, 0.44),
        rotate=(math.pi * 0.5, 0.0, 0.0),
    )
    return m


BUILDERS = {
    "hull_container": build_hull_container,
    "energy_cell": build_energy_cell,
    "breaker_console": build_breaker_console,
    "wind_turbine": build_wind_turbine,
    "gate_arch": build_gate_arch,
    "relay_beacon": build_relay_beacon,
    "ore_crystal": build_ore_crystal,
    "drone": build_drone,
    "mech": build_mech,
    "terrain_tile": build_terrain_tile,
    "bridge_segment": build_bridge_segment,
    "forge_core": build_forge_core,
}


# ---------------------------------------------------------------------------
# GLB serialization and validation
# ---------------------------------------------------------------------------


def build_glb(name: str, mesh: Mesh, material_spec: Dict[str, object]) -> bytes:
    if not mesh.indices:
        raise ValidationError(f"{name}: empty mesh")
    if len(mesh.indices) % 3 != 0:
        raise ValidationError(f"{name}: index count is not divisible by 3")
    vertex_count = len(mesh.positions)
    if vertex_count == 0:
        raise ValidationError(f"{name}: no vertices")
    if vertex_count != len(mesh.normals) or vertex_count != len(mesh.uvs):
        raise ValidationError(f"{name}: attribute length mismatch")
    for idx in mesh.indices:
        if idx < 0 or idx >= vertex_count:
            raise ValidationError(f"{name}: index out of range during build")

    pos_vals = [(f32(p[0]), f32(p[1]), f32(p[2])) for p in mesh.positions]
    norm_vals = [(f32(n[0]), f32(n[1]), f32(n[2])) for n in mesh.normals]
    uv_vals = [(f32(uv[0]), f32(uv[1])) for uv in mesh.uvs]
    idx_vals = [int(i) for i in mesh.indices]

    pos_flat = [c for p in pos_vals for c in p]
    norm_flat = [c for n in norm_vals for c in n]
    uv_flat = [c for uv in uv_vals for c in uv]
    pos_blob = struct.pack("<" + "f" * len(pos_flat), *pos_flat)
    norm_blob = struct.pack("<" + "f" * len(norm_flat), *norm_flat)
    uv_blob = struct.pack("<" + "f" * len(uv_flat), *uv_flat)
    idx_blob = struct.pack("<" + "I" * len(idx_vals), *idx_vals)

    offset = 0
    pos_off = offset
    offset += len(pos_blob)
    norm_off = offset
    offset += len(norm_blob)
    uv_off = offset
    offset += len(uv_blob)
    idx_off = offset
    offset += len(idx_blob)
    bin_blob = bytearray(pos_blob + norm_blob + uv_blob + idx_blob)
    while len(bin_blob) % 4:
        bin_blob.append(0)

    def vec3_min_max(values: Sequence[Sequence[float]]) -> Tuple[List[float], List[float]]:
        mins = [min(v[i] for v in values) for i in range(3)]
        maxs = [max(v[i] for v in values) for i in range(3)]
        return mins, maxs

    pos_min, pos_max = vec3_min_max(pos_vals)
    norm_min, norm_max = vec3_min_max(norm_vals)
    uv_min = [min(v[0] for v in uv_vals), min(v[1] for v in uv_vals)]
    uv_max = [max(v[0] for v in uv_vals), max(v[1] for v in uv_vals)]
    idx_min = [min(idx_vals)]
    idx_max = [max(idx_vals)]

    gltf = {
        "asset": {
            "version": "2.0",
            "generator": TOOL_NAME,
        },
        "scene": 0,
        "scenes": [{"name": name, "nodes": [0]}],
        "nodes": [{"name": name, "mesh": 0}],
        "meshes": [
            {
                "name": name,
                "primitives": [
                    {
                        "attributes": {
                            "POSITION": 0,
                            "NORMAL": 1,
                            "TEXCOORD_0": 2,
                        },
                        "indices": 3,
                        "material": 0,
                        "mode": TRIANGLES,
                    }
                ],
            }
        ],
        "materials": [
            {
                "name": material_spec["name"],
                "pbrMetallicRoughness": {
                    "baseColorFactor": [float(c) for c in material_spec["baseColor"]],
                    "metallicFactor": float(material_spec["metallic"]),
                    "roughnessFactor": float(material_spec["roughness"]),
                },
            }
        ],
        "buffers": [{"byteLength": len(bin_blob)}],
        "bufferViews": [
            {
                "buffer": 0,
                "byteOffset": pos_off,
                "byteLength": len(pos_blob),
                "target": ARRAY_BUFFER,
            },
            {
                "buffer": 0,
                "byteOffset": norm_off,
                "byteLength": len(norm_blob),
                "target": ARRAY_BUFFER,
            },
            {
                "buffer": 0,
                "byteOffset": uv_off,
                "byteLength": len(uv_blob),
                "target": ARRAY_BUFFER,
            },
            {
                "buffer": 0,
                "byteOffset": idx_off,
                "byteLength": len(idx_blob),
                "target": ELEMENT_ARRAY_BUFFER,
            },
        ],
        "accessors": [
            {
                "bufferView": 0,
                "componentType": FLOAT,
                "count": vertex_count,
                "type": "VEC3",
                "min": pos_min,
                "max": pos_max,
            },
            {
                "bufferView": 1,
                "componentType": FLOAT,
                "count": vertex_count,
                "type": "VEC3",
                "min": norm_min,
                "max": norm_max,
            },
            {
                "bufferView": 2,
                "componentType": FLOAT,
                "count": vertex_count,
                "type": "VEC2",
                "min": uv_min,
                "max": uv_max,
            },
            {
                "bufferView": 3,
                "componentType": UNSIGNED_INT,
                "count": len(idx_vals),
                "type": "SCALAR",
                "min": idx_min,
                "max": idx_max,
            },
        ],
    }

    json_bytes = json.dumps(
        gltf,
        ensure_ascii=True,
        separators=(",", ":"),
        sort_keys=True,
    ).encode("utf-8")
    while len(json_bytes) % 4:
        json_bytes += b" "
    while len(bin_blob) % 4:
        bin_blob.append(0)
    total_length = 12 + 8 + len(json_bytes) + 8 + len(bin_blob)
    out = bytearray()
    out += struct.pack("<4sII", GLB_MAGIC, GLB_VERSION, total_length)
    out += struct.pack("<II", len(json_bytes), CHUNK_JSON)
    out += json_bytes
    out += struct.pack("<II", len(bin_blob), CHUNK_BIN)
    out += bin_blob
    if len(out) != total_length:
        raise ValidationError(f"{name}: GLB length mismatch")
    return bytes(out)


COMPONENT_INFO = {
    5120: ("b", 1),
    5121: ("B", 1),
    5122: ("h", 2),
    5123: ("H", 2),
    5125: ("I", 4),
    5126: ("f", 4),
}
TYPE_COMPONENTS = {
    "SCALAR": 1,
    "VEC2": 2,
    "VEC3": 3,
    "VEC4": 4,
    "MAT2": 4,
    "MAT3": 9,
    "MAT4": 16,
}


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise ValidationError(message)


def _is_number(value: object) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(float(value))


def _read_accessor_values(
    gltf: Dict[str, object],
    bin_data: bytes,
    accessor_index: int,
) -> Tuple[List[object], Dict[str, object]]:
    accessors = gltf["accessors"]
    buffer_views = gltf["bufferViews"]
    _require(isinstance(accessors, list) and 0 <= accessor_index < len(accessors),
             f"accessor index out of range: {accessor_index}")
    acc = accessors[accessor_index]
    _require(isinstance(acc, dict), "accessor must be an object")
    comp_type = acc.get("componentType")
    acc_type = acc.get("type")
    _require(comp_type in COMPONENT_INFO, f"accessor {accessor_index}: unsupported componentType")
    _require(acc_type in TYPE_COMPONENTS, f"accessor {accessor_index}: unsupported type")
    fmt_char, comp_size = COMPONENT_INFO[comp_type]
    components = TYPE_COMPONENTS[acc_type]
    count = acc.get("count")
    _require(isinstance(count, int) and count > 0, f"accessor {accessor_index}: invalid count")
    bv_index = acc.get("bufferView")
    _require(isinstance(bv_index, int) and 0 <= bv_index < len(buffer_views),
             f"accessor {accessor_index}: invalid bufferView")
    bv = buffer_views[bv_index]
    _require(isinstance(bv, dict), "bufferView must be an object")
    bv_offset = bv.get("byteOffset", 0)
    bv_length = bv.get("byteLength")
    _require(isinstance(bv_offset, int) and bv_offset >= 0, "bufferView invalid byteOffset")
    _require(isinstance(bv_length, int) and bv_length > 0, "bufferView invalid byteLength")
    _require(bv.get("buffer") == 0, "bufferView must reference buffer 0")
    buffers = gltf.get("buffers")
    _require(isinstance(buffers, list) and len(buffers) >= 1, "missing buffer")
    buf_len = buffers[0].get("byteLength")
    _require(isinstance(buf_len, int) and 0 < buf_len <= len(bin_data), "buffer byteLength invalid")
    _require(bv_offset + bv_length <= buf_len, "bufferView exceeds buffer")

    acc_offset = acc.get("byteOffset", 0)
    _require(isinstance(acc_offset, int) and acc_offset >= 0, "accessor invalid byteOffset")
    element_size = comp_size * components
    stride = bv.get("byteStride", element_size)
    _require(isinstance(stride, int) and stride >= element_size, "invalid byteStride")
    _require(acc_offset + (count - 1) * stride + element_size <= bv_length,
             f"accessor {accessor_index}: data exceeds bufferView")

    start = bv_offset + acc_offset
    values: List[object] = []
    for i in range(count):
        offset = start + i * stride
        raw = struct.unpack_from("<" + fmt_char * components, bin_data, offset)
        if components == 1:
            values.append(raw[0])
        else:
            values.append(tuple(raw))
    return values, acc


def _validate_accessor_bounds(
    accessor_index: int,
    values: Sequence[object],
    acc: Dict[str, object],
) -> None:
    comp_type = acc["componentType"]
    acc_type = acc["type"]
    components = TYPE_COMPONENTS[acc_type]
    if isinstance(values[0], tuple):
        actual_min = [min(v[i] for v in values) for i in range(components)]
        actual_max = [max(v[i] for v in values) for i in range(components)]
    else:
        actual_min = [min(values)]
        actual_max = [max(values)]
    for key, actual in (("min", actual_min), ("max", actual_max)):
        if key in acc:
            declared = acc[key]
            _require(
                isinstance(declared, list) and len(declared) == components,
                f"accessor {accessor_index}: {key} must have {components} components",
            )
            for d, a in zip(declared, actual):
                _require(_is_number(d), f"accessor {accessor_index}: non-finite {key}")
                tolerance = 1e-3 if comp_type == FLOAT else 0
                _require(
                    abs(float(d) - float(a)) <= tolerance,
                    f"accessor {accessor_index}: {key} mismatch (declared {d}, actual {a})",
                )


def validate_glb(data: bytes) -> Dict[str, object]:
    """Validate a binary glTF 2.0 file and return summary statistics."""

    _require(isinstance(data, (bytes, bytearray)), "GLB data must be bytes")
    _require(len(data) >= 12 + 8 + 8, "GLB too short")
    magic, version, total_length = struct.unpack_from("<4sII", data, 0)
    _require(magic == GLB_MAGIC, "invalid GLB magic")
    _require(version == GLB_VERSION, f"invalid GLB version: {version}")
    _require(total_length == len(data), "GLB header length does not match file size")
    _require(total_length % 4 == 0, "GLB total length is not 4-byte aligned")

    chunks: List[Tuple[int, bytes]] = []
    pos = 12
    while pos < len(data):
        _require(pos + 8 <= len(data), "truncated chunk header")
        chunk_length, chunk_type = struct.unpack_from("<II", data, pos)
        pos += 8
        _require(chunk_length % 4 == 0, "chunk length is not 4-byte aligned")
        _require(pos + chunk_length <= len(data), "chunk exceeds file length")
        chunks.append((chunk_type, bytes(data[pos : pos + chunk_length])))
        pos += chunk_length
    _require(pos == len(data), "trailing bytes after GLB chunks")
    _require(len(chunks) == 2, "expected exactly JSON and BIN chunks")
    _require(chunks[0][0] == CHUNK_JSON, "first chunk is not JSON")
    _require(chunks[1][0] == CHUNK_BIN, "second chunk is not BIN")

    json_chunk = chunks[0][1]
    bin_chunk = chunks[1][1]
    stripped = json_chunk.rstrip(b" ")
    _require(len(json_chunk) - len(stripped) <= 3, "JSON chunk has excessive padding")
    _require(all(b == 0x20 for b in json_chunk[len(stripped):]), "JSON chunk padding must be spaces")
    try:
        gltf = json.loads(stripped.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ValidationError(f"invalid JSON chunk: {exc}") from exc
    _require(isinstance(gltf, dict), "glTF root must be an object")
    _require(gltf.get("asset", {}).get("version") == "2.0", "asset.version must be 2.0")

    buffers = gltf.get("buffers")
    _require(isinstance(buffers, list) and len(buffers) == 1, "expected one buffer")
    buf_len = buffers[0].get("byteLength")
    _require(isinstance(buf_len, int) and buf_len > 0, "invalid buffer byteLength")
    _require(buf_len <= len(bin_chunk), "buffer byteLength exceeds BIN chunk")
    padding = bin_chunk[buf_len:]
    _require(len(padding) <= 3, "BIN chunk has excessive padding")
    _require(all(b == 0 for b in padding), "BIN chunk padding must be zero")

    buffer_views = gltf.get("bufferViews")
    _require(isinstance(buffer_views, list) and len(buffer_views) > 0, "missing bufferViews")
    for i, bv in enumerate(buffer_views):
        _require(isinstance(bv, dict), f"bufferView {i} must be an object")
        _require(bv.get("buffer") == 0, f"bufferView {i}: buffer must be 0")
        off = bv.get("byteOffset", 0)
        length = bv.get("byteLength")
        _require(isinstance(off, int) and off >= 0, f"bufferView {i}: invalid byteOffset")
        _require(isinstance(length, int) and length > 0, f"bufferView {i}: invalid byteLength")
        _require(off + length <= buf_len, f"bufferView {i} exceeds buffer")

    accessors = gltf.get("accessors")
    _require(isinstance(accessors, list) and len(accessors) > 0, "missing accessors")
    parsed_accessors: Dict[int, Tuple[List[object], Dict[str, object]]] = {}
    for i in range(len(accessors)):
        values, acc = _read_accessor_values(gltf, bin_chunk, i)
        _validate_accessor_bounds(i, values, acc)
        parsed_accessors[i] = (values, acc)

    materials = gltf.get("materials")
    _require(isinstance(materials, list) and len(materials) > 0, "missing materials")
    material_names: List[str] = []
    for i, mat in enumerate(materials):
        _require(isinstance(mat, dict), f"material {i} must be an object")
        pbr = mat.get("pbrMetallicRoughness")
        _require(isinstance(pbr, dict), f"material {i}: missing PBR block")
        base_color = pbr.get("baseColorFactor", [1.0, 1.0, 1.0, 1.0])
        _require(
            isinstance(base_color, list)
            and len(base_color) == 4
            and all(_is_number(c) and 0.0 <= float(c) <= 1.0 for c in base_color),
            f"material {i}: invalid baseColorFactor",
        )
        _require(
            _is_number(pbr.get("metallicFactor", 1.0))
            and 0.0 <= float(pbr.get("metallicFactor", 1.0)) <= 1.0,
            f"material {i}: invalid metallicFactor",
        )
        _require(
            _is_number(pbr.get("roughnessFactor", 1.0))
            and 0.0 <= float(pbr.get("roughnessFactor", 1.0)) <= 1.0,
            f"material {i}: invalid roughnessFactor",
        )
        material_names.append(str(mat.get("name", f"material_{i}")))

    meshes = gltf.get("meshes")
    _require(isinstance(meshes, list) and len(meshes) > 0, "missing meshes")
    total_triangles = 0
    total_vertices = 0
    primitive_count = 0
    used_materials = set()
    for mi, mesh_obj in enumerate(meshes):
        _require(isinstance(mesh_obj, dict), f"mesh {mi} must be an object")
        primitives = mesh_obj.get("primitives")
        _require(isinstance(primitives, list) and len(primitives) > 0, f"mesh {mi}: no primitives")
        for pi, prim in enumerate(primitives):
            _require(isinstance(prim, dict), f"mesh {mi} primitive {pi}: invalid object")
            primitive_count += 1
            mode = prim.get("mode", TRIANGLES)
            _require(mode == TRIANGLES, f"mesh {mi} primitive {pi}: mode must be TRIANGLES")
            attrs = prim.get("attributes")
            _require(isinstance(attrs, dict), f"mesh {mi} primitive {pi}: missing attributes")
            _require("POSITION" in attrs and "NORMAL" in attrs,
                     f"mesh {mi} primitive {pi}: POSITION and NORMAL required")
            _require("TEXCOORD_0" in attrs,
                     f"mesh {mi} primitive {pi}: TEXCOORD_0 required for procedural pipeline")
            pos_idx = attrs["POSITION"]
            norm_idx = attrs["NORMAL"]
            uv_idx = attrs["TEXCOORD_0"]
            for semantic, ai in (("POSITION", pos_idx), ("NORMAL", norm_idx), ("TEXCOORD_0", uv_idx)):
                _require(isinstance(ai, int) and 0 <= ai < len(accessors),
                         f"mesh {mi} primitive {pi}: invalid {semantic} accessor")
            pos_values, pos_acc = parsed_accessors[pos_idx]
            norm_values, norm_acc = parsed_accessors[norm_idx]
            uv_values, uv_acc = parsed_accessors[uv_idx]
            _require(pos_acc.get("type") == "VEC3" and pos_acc.get("componentType") == FLOAT,
                     "POSITION accessor must be FLOAT VEC3")
            _require(norm_acc.get("type") == "VEC3" and norm_acc.get("componentType") == FLOAT,
                     "NORMAL accessor must be FLOAT VEC3")
            _require(uv_acc.get("type") == "VEC2" and uv_acc.get("componentType") == FLOAT,
                     "TEXCOORD_0 accessor must be FLOAT VEC2")
            pos_count = len(pos_values)
            _require(len(norm_values) == pos_count and len(uv_values) == pos_count,
                     "vertex attribute counts differ")
            _require("min" in pos_acc and "max" in pos_acc,
                     "POSITION accessor requires min/max")
            for v in pos_values:
                _require(all(_is_number(c) for c in v), "POSITION has non-finite value")
            for n in norm_values:
                _require(all(_is_number(c) for c in n), "NORMAL has non-finite value")
                nlen = math.sqrt(n[0] * n[0] + n[1] * n[1] + n[2] * n[2])
                _require(0.5 <= nlen <= 1.5, "NORMAL is not unit length")
            for uv in uv_values:
                _require(all(_is_number(c) for c in uv), "TEXCOORD_0 has non-finite value")

            idx_accessor = prim.get("indices")
            _require(isinstance(idx_accessor, int) and 0 <= idx_accessor < len(accessors),
                     f"mesh {mi} primitive {pi}: invalid indices accessor")
            idx_values, idx_acc = parsed_accessors[idx_accessor]
            _require(idx_acc.get("type") == "SCALAR", "indices accessor must be SCALAR")
            _require(idx_acc.get("componentType") in (5121, 5123, 5125),
                     "indices accessor must be unsigned integer")
            _require(len(idx_values) >= 3 and len(idx_values) % 3 == 0,
                     "indices count must be a positive multiple of 3")
            for idx in idx_values:
                _require(isinstance(idx, int) and 0 <= idx < pos_count,
                         "index out of bounds")
            material_index = prim.get("material")
            _require(isinstance(material_index, int) and 0 <= material_index < len(materials),
                     "primitive material index invalid")
            used_materials.add(material_index)

            total_triangles += len(idx_values) // 3
            total_vertices += pos_count

    _require(primitive_count > 0, "no mesh primitives")
    _require(total_triangles > 0, "zero triangles")
    _require(len(used_materials) == len(materials), "unused material present")

    # Validate scene/node references where present.
    if "scenes" in gltf:
        scenes = gltf["scenes"]
        _require(isinstance(scenes, list) and len(scenes) > 0, "invalid scenes")
        scene_index = gltf.get("scene", 0)
        _require(isinstance(scene_index, int) and 0 <= scene_index < len(scenes),
                 "invalid scene index")
        nodes = gltf.get("nodes", [])
        _require(isinstance(nodes, list), "invalid nodes")
        for scene in scenes:
            for node_idx in scene.get("nodes", []):
                _require(isinstance(node_idx, int) and 0 <= node_idx < len(nodes),
                         "scene node out of range")
        for node in nodes:
            if "mesh" in node:
                _require(isinstance(node["mesh"], int) and 0 <= node["mesh"] < len(meshes),
                         "node mesh out of range")

    used_material_names = [material_names[i] for i in sorted(used_materials)]
    return {
        "valid": True,
        "triangles": total_triangles,
        "vertices": total_vertices,
        "primitives": primitive_count,
        "materials": used_material_names,
        "material": used_material_names[0],
        "bytes": len(data),
    }


def build_asset(name: str, base_seed: str = DEFAULT_BASE_SEED) -> Tuple[bytes, Dict[str, object]]:
    if name not in BUILDERS:
        raise ValidationError(f"unknown asset: {name}")
    if name not in MATERIAL_SPECS:
        raise ValidationError(f"missing material spec: {name}")
    rng = DetRNG(seed_for_asset(base_seed, name))
    mesh = BUILDERS[name](rng)
    glb = build_glb(name, mesh, MATERIAL_SPECS[name])
    stats = validate_glb(glb)
    return glb, stats


def build_all(base_seed: str = DEFAULT_BASE_SEED) -> Dict[str, Tuple[bytes, Dict[str, object]]]:
    results: Dict[str, Tuple[bytes, Dict[str, object]]] = {}
    for name in ASSET_NAMES:
        results[name] = build_asset(name, base_seed)
    return results


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def repo_root() -> Path:
    return Path(__file__).resolve().parent.parent


def write_outputs(base_seed: str = DEFAULT_BASE_SEED) -> Dict[str, object]:
    first = build_all(base_seed)
    rebuild = build_all(base_seed)

    first_hashes = {name: sha256_hex(first[name][0]) for name in ASSET_NAMES}
    rebuild_hashes = {name: sha256_hex(rebuild[name][0]) for name in ASSET_NAMES}
    identical = first_hashes == rebuild_hashes and all(
        first[name][0] == rebuild[name][0] for name in ASSET_NAMES
    )
    if not identical:
        raise ValidationError("deterministic rebuild mismatch")

    root = repo_root()
    output_dir = root / "assets" / "generated"
    manifest_path = root / "evidence" / "loop" / "r5" / "procedural-assets.json"
    output_dir.mkdir(parents=True, exist_ok=True)
    manifest_path.parent.mkdir(parents=True, exist_ok=True)

    files_entries = []
    total_triangles = 0
    all_valid = True
    for name in ASSET_NAMES:
        glb, stats = rebuild[name]
        # Revalidate bytes that will actually be written.
        validation = validate_glb(glb)
        all_valid = all_valid and bool(validation["valid"])
        out_path = output_dir / f"{name}.glb"
        out_path.write_bytes(glb)
        rel_path = f"assets/generated/{name}.glb"
        total_triangles += int(stats["triangles"])
        files_entries.append(
            {
                "name": name,
                "path": rel_path,
                "bytes": len(glb),
                "sha256": first_hashes[name],
                "triangles": int(stats["triangles"]),
                "vertices": int(stats["vertices"]),
                "material": str(stats["material"]),
            }
        )

    manifest = {
        "schema_version": SCHEMA_VERSION,
        "kind": KIND,
        "tool": TOOL_NAME,
        "deterministic_build": {
            "first_hashes": first_hashes,
            "rebuild_hashes": rebuild_hashes,
            "identical": identical,
        },
        "validation": {
            "glb_count": len(files_entries),
            "total_triangles": total_triangles,
            "all_valid": all_valid,
        },
        "files": files_entries,
    }
    manifest_text = json.dumps(manifest, indent=2, ensure_ascii=True) + "\n"
    manifest_path.write_text(manifest_text, encoding="utf-8")
    return manifest


def parse_args(argv: Sequence[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Build deterministic procedural GLB assets for APGGE R5."
    )
    parser.add_argument(
        "--seed",
        default=DEFAULT_BASE_SEED,
        help="Base seed string; per-asset seeds are derived by SHA-256(name|seed).",
    )
    return parser.parse_args(argv)


def main(argv: Sequence[str] = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    try:
        manifest = write_outputs(args.seed)
    except Exception as exc:  # fail loud and nonzero
        print(f"ERROR: procedural asset build failed: {exc}", file=sys.stderr)
        return 1

    summary = {
        "kind": manifest["kind"],
        "tool": manifest["tool"],
        "seed": args.seed,
        "deterministic_build": {
            "identical": manifest["deterministic_build"]["identical"],
            "hashes": manifest["deterministic_build"]["first_hashes"],
        },
        "validation": manifest["validation"],
        "files": [
            {
                "name": f["name"],
                "path": f["path"],
                "bytes": f["bytes"],
                "triangles": f["triangles"],
                "vertices": f["vertices"],
                "sha256": f["sha256"],
                "material": f["material"],
            }
            for f in manifest["files"]
        ],
    }
    print(json.dumps(summary, indent=2, ensure_ascii=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
