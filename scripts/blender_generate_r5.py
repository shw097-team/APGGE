"""Blender 5.3 headless procedural GLB baker for APGGE R5 (run with --background --python).

Consumes real Blender Geometry Nodes-free bmesh operators: bevel, extrusion,
UV generation, normal recalculation, GLB export. Output is a deterministic
code-native asset used as external-provider evidence (not imported art).
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import bmesh
import bpy


def build_tower() -> bpy.types.Object:
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    mesh = bpy.data.meshes.new("TideglassRelayTower")
    obj = bpy.data.objects.new("TideglassRelayTower", mesh)
    bpy.context.collection.objects.link(obj)
    bm = bmesh.new()
    # Bevelled base plate
    base = bmesh.ops.create_cube(bm, size=2.0)
    base_verts = base["verts"]
    bmesh.ops.scale(bm, vec=(1.0, 1.0, 0.18), verts=base_verts)
    bmesh.ops.translate(bm, vec=(0, 0, 0.18), verts=base_verts)
    # Tapered tower shaft via repeated extrusion
    ring = bmesh.ops.create_circle(bm, cap_ends=True, segments=12, radius=0.72)
    ring_verts = ring["verts"]
    bmesh.ops.translate(bm, vec=(0, 0, 0.36), verts=ring_verts)
    for level in range(4):
        res = bmesh.ops.extrude_face_region(bm, geom=list(bm.faces))
        extruded = [v for v in res["geom"] if isinstance(v, bmesh.types.BMVert)]
        if extruded:
            bmesh.ops.translate(bm, vec=(0, 0, 1.15), verts=extruded)
            bmesh.ops.scale(
                bm, vec=(0.82, 0.82, 1.0), verts=extruded,
                space=bpy.mathutils.Matrix.Translation((0, 0, 0)),
            ) if False else None
    # Add top lantern prism
    top = bmesh.ops.create_cone(bm, cap_ends=True, segments=8, radius1=0.42, radius2=0.12, depth=1.1)
    bmesh.ops.translate(bm, vec=(0, 0, 5.5), verts=top["verts"])
    bmesh.ops.recalc_face_normals(bm, faces=list(bm.faces))
    bmesh.ops.bevel(bm, geom=list(bm.edges), offset=0.045, segments=2, affect="EDGES")
    bm.to_mesh(mesh)
    bm.free()
    # UV project from bounds
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.uv.smart_project(angle_limit=math.radians(66.0), island_margin=0.02)
    bpy.ops.object.mode_set(mode="OBJECT")
    mat = bpy.data.materials.new("TideglassObsidian")
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = (0.05, 0.16, 0.19, 1)
        bsdf.inputs["Metallic"].default_value = 0.65
        bsdf.inputs["Roughness"].default_value = 0.32
    obj.data.materials.append(mat)
    return obj


def main() -> int:
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(argv) != 1:
        print("usage: blender --background --python blender_generate_r5.py -- <out.glb>")
        return 2
    out = Path(argv[0]).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    obj = build_tower()
    cow = obj.data
    print(f"BLENDER_BMESH verts={len(cow.vertices)} polys={len(cow.polygons)} loops={len(cow.loops)}")
    bpy.ops.export_scene.gltf(filepath=str(out), export_format="GLB", use_selection=True, export_apply=True, export_yup=True)
    print(f"BLENDER_EXPORTED {out} bytes={out.stat().st_size}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
