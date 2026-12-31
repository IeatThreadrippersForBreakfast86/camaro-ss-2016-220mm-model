"""FG reference -> Pass 12 printable body + hood (Blender, headless).

import raw reference -> scale to 220.00 mm -> weld -> solidify 1.9 mm inward ->
morphological close (dilate 0.55, voxel union 0.45, erode 0.55) -> smooth ->
normalise -> decimate -> wheel-arch cuts -> hood cut-out (0.24-0.38 gap) -> STL.
"""
import bpy, bmesh, math, os
import numpy as np

S = 39.0; WALL = 1.9; VOX = 0.60; CLOSE = 0.60; DEC = None
FA_X, RA_X = 42.0, 171.3
R_ARCH_F, R_ARCH_R = 16.12 + 0.55, 16.03 + 0.55
Z_F, Z_R = 16.12, 16.03
KEEP = {"CamSS-RS3-Body", "CamSS-RS3-Base", "D1", "D2", "D3", "left", "Right",
        "Logo", "CamSS-RS3-Windows", "CamSS-RS3-Light"}
OUT = "work/fg/out"
os.makedirs(OUT, exist_ok=True)

P_HALF = [(66.5, 0.0), (66.5, 33.0), (58.0, 33.3), (48.0, 33.2), (38.0, 32.4),
          (28.0, 31.2), (19.0, 30.2), (13.5, 28.6), (11.0, 24.0), (9.2, 16.0),
          (8.5, 8.0), (8.3, 0.0)]


def poly_full(half):
    right = [p for p in half if p[1] > 0]
    left = [(x, -y) for x, y in reversed(half) if y > 0]
    return half + left  # starts (x,0) -> side -> mirror back to (x,0)


def make_prism(poly, z0, z1, name, scale=1.0, cx=37.0, cy=0.0):
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    vb = [bm.verts.new((cx + (x - cx) * scale, cy + (y - cy) * scale, z0)) for x, y in poly]
    vt = [bm.verts.new((cx + (x - cx) * scale, cy + (y - cy) * scale, z1)) for x, y in poly]
    n = len(poly)
    bm.faces.new(list(reversed(vb)))
    bm.faces.new(vt)
    for i in range(n):
        a, b = i, (i + 1) % n
        bm.faces.new([vb[a], vb[b], vt[b], vt[a]])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    # signed volume check (positive = outward normals)
    vol = 0.0
    for f in bm.faces:
        vs = [v.co for v in f.verts]
        for k in range(1, len(vs) - 1):
            vol += vs[0].dot(vs[k].cross(vs[k + 1])) / 6.0
    if vol < 0:
        bmesh.ops.reverse_faces(bm, faces=bm.faces)
    bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    return ob


def stats(ob, tag):
    me = ob.data
    co = np.empty(len(me.vertices) * 3, dtype=np.float32); me.vertices.foreach_get("co", co); co = co.reshape(-1, 3)
    print("%s: v=%d f=%d bounds %s %s" % (tag, len(me.vertices), len(me.polygons),
          np.round(co.min(0), 2).tolist(), np.round(co.max(0), 2).tolist()))


def apply_mod(ob, mod):
    bpy.context.view_layer.objects.active = ob
    bpy.ops.object.modifier_apply(modifier=mod.name)


# ---------- 1. import + transform + weld ----------
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.wm.obj_import(filepath="work/camaro_ref/camaro_ref.obj", use_split_groups=True)
objs = [o for o in bpy.data.objects if o.type == 'MESH']
for o in list(objs):
    if o.name not in KEEP:
        bpy.data.objects.remove(o, do_unlink=True)
objs = [o for o in bpy.data.objects if o.type == 'MESH']
bpy.ops.object.select_all(action='DESELECT')
for o in objs:
    o.select_set(True)
bpy.context.view_layer.objects.active = objs[0]
bpy.ops.object.join()
ob = bpy.context.view_layer.objects.active
ob.name = "FG_shell"
me = ob.data
co = np.empty(len(me.vertices) * 3, dtype=np.float32); me.vertices.foreach_get("co", co); co = co.reshape(-1, 3)
b1 = co[:, 1].copy(); b2 = co[:, 2].copy()
co[:, 0] = (co[:, 0] + 3.08) * S
co[:, 1] = (b2 + 0.039) * S
co[:, 2] = (b1 + 0.74) * S
me.vertices.foreach_set("co", co.ravel()); me.update()

bm = bmesh.new(); bm.from_mesh(me)
bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.03)
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
c0 = np.mean([v.co[:] for v in bm.verts], axis=0)
score = 0.0
for f in bm.faces:
    c = f.calc_center_median()
    d = np.array([c.x - c0[0], c.y - c0[1], c.z - c0[2]])
    nrm = np.array([f.normal.x, f.normal.y, f.normal.z])
    score += f.calc_area() * float(np.dot(nrm, d))
print("normal score %.3e" % score)
if score < 0:
    bmesh.ops.reverse_faces(bm, faces=bm.faces)
# outer-surface filter: drop faces that look at another surface within 60 mm (interior, inner skins)
from mathutils.bvhtree import BVHTree
bm.faces.ensure_lookup_table()
tree = BVHTree.FromBMesh(bm)
kill = []
for f in bm.faces:
    c = f.calc_center_median(); nrm = f.normal
    if abs(c.y) > 47.0 or c.x < -0.5 or c.x > 221.0 or c.z < -0.5:
        kill.append(f); continue
    u = nrm.orthogonal().normalized(); v = nrm.cross(u)
    seen = False
    for d in (nrm, (nrm * 0.9 + u * 0.42).normalized(), (nrm * 0.9 - u * 0.42).normalized(),
              (nrm * 0.9 + v * 0.42).normalized(), (nrm * 0.9 - v * 0.42).normalized()):
        hit = tree.ray_cast(c + d * 400.0, -d, 401.0)
        if hit[0] is not None and hit[2] == f.index:
            seen = True
            break
    if not seen:
        kill.append(f)
print("visibility: faces %d, dropped %d, kept %d" % (len(bm.faces), len(kill), len(bm.faces) - len(kill)))
bmesh.ops.delete(bm, geom=kill, context='FACES')
loose = [v for v in bm.verts if not v.link_faces]
if loose:
    bmesh.ops.delete(bm, geom=loose, context='VERTS')
bm.to_mesh(me); bm.free()

# ---------- 2. solidify inward ----------
m = ob.modifiers.new("sol", 'SOLIDIFY')
m.thickness = WALL; m.offset = -1.0; m.use_even_offset = False; m.use_rim = True
m.thickness_clamp = 1.0; m.use_quality_normals = True
apply_mod(ob, m); print("solidified f=%d" % len(ob.data.polygons))

# ---------- 3. morphological close ----------
m = ob.modifiers.new("dil", 'DISPLACE'); m.direction = 'NORMAL'; m.mid_level = 0.0; m.strength = CLOSE
apply_mod(ob, m)
m = ob.modifiers.new("rm", 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = VOX; m.adaptivity = 0.0; m.use_smooth_shade = False
apply_mod(ob, m); print("remeshed f=%d" % len(ob.data.polygons))
m = ob.modifiers.new("ero", 'DISPLACE'); m.direction = 'NORMAL'; m.mid_level = 0.0; m.strength = -CLOSE
apply_mod(ob, m)
m = ob.modifiers.new("sm", 'SMOOTH'); m.factor = 0.5; m.iterations = 2
apply_mod(ob, m)

# ---------- 3b. second closing: seal lamp / handle / sill openings (up to ~2.8 mm) ----------
CLOSE2 = 1.4
m = ob.modifiers.new("dil2", 'DISPLACE'); m.direction = 'NORMAL'; m.mid_level = 0.0; m.strength = CLOSE2
apply_mod(ob, m)
m = ob.modifiers.new("rm2", 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = VOX; m.adaptivity = 0.0; m.use_smooth_shade = False
apply_mod(ob, m)
m = ob.modifiers.new("ero2", 'DISPLACE'); m.direction = 'NORMAL'; m.mid_level = 0.0; m.strength = -CLOSE2
apply_mod(ob, m)
m = ob.modifiers.new("sm2", 'SMOOTH'); m.factor = 0.5; m.iterations = 2
apply_mod(ob, m)
print("closed2 f=%d" % len(ob.data.polygons))

# ---------- 4. normalise X 0..220, centre Y ----------
me = ob.data
co = np.empty(len(me.vertices) * 3, dtype=np.float32); me.vertices.foreach_get("co", co); co = co.reshape(-1, 3)
mn, mx = co.min(0), co.max(0)
sx = 220.0 / (mx[0] - mn[0]); cy = (mn[1] + mx[1]) / 2
co[:, 0] = (co[:, 0] - mn[0]) * sx
co[:, 1] = co[:, 1] - cy
me.vertices.foreach_set("co", co.ravel()); me.update()
print("normalised: X %.3f..%.3f Y %.2f..%.2f Z %.2f..%.2f" % (co[:, 0].min(), co[:, 0].max(), co[:, 1].min(), co[:, 1].max(), co[:, 2].min(), co[:, 2].max()))

# ---------- 5. decimate ----------
if DEC:
    m = ob.modifiers.new("dec", 'DECIMATE'); m.ratio = DEC
    apply_mod(ob, m)
stats(ob, "shell_ready")

bpy.ops.object.select_all(action='DESELECT'); ob.select_set(True)
bpy.ops.wm.stl_export(filepath=os.path.join(OUT, "shell_dec.stl"), export_selected_objects=True)
bpy.ops.wm.save_as_mainfile(filepath="work/fg/shell_dec.blend")
print("DONE")
