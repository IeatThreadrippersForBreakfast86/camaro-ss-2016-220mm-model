"""Cut the Pass 12 print-in-place groups open on the -Y side for a cutaway preview.

Slice the static body/pan, front axle, rear axle and wheels at Y = -8 mm (and the rear
axle group at Y = -10 mm so the crown gear stays whole); the driveshaft group is kept
whole.  Output: work/pip_cut/*.stl (capped).  Run: .venv/bin/python work/pip_cut_prep.py
"""
import os
import numpy as np
import trimesh

SRC = "work/pip_groups"
DST = "work/pip_cut"
os.makedirs(DST, exist_ok=True)


def cut(src, y0, dst, normal_y=-1.0):
    m = trimesh.load(os.path.join(SRC, src + ".stl"), force="mesh", process=True)
    plane = np.array([0.0, normal_y, 0.0])
    c = trimesh.intersections.slice_mesh_plane(m, plane, [0.0, y0, 0.0], cap=True)
    if c is None:
        c = trimesh.intersections.slice_mesh_plane(m, -plane, [0.0, y0, 0.0], cap=True)
    assert c is not None, src
    if c.bounds[0][1] < y0 - 1e-6:
        c = trimesh.intersections.slice_mesh_plane(m, -plane, [0.0, y0, 0.0], cap=True)
    cs = c.split(only_watertight=False)
    # keep every piece on the kept side (some parts have separate shells)
    c = trimesh.util.concatenate(cs) if cs else c
    c.export(os.path.join(DST, dst + ".stl"))
    print("%-28s y0=%6.1f -> faces %7d bounds y %.1f..%.1f vol %.0f" % (
        dst, y0, len(c.faces), c.bounds[0][1], c.bounds[1][1], abs(c.volume)), flush=True)


cut("static", -8.0, "static_cut")
cut("front_axle", -8.0, "front_axle_cut")
cut("rear_axle_crown", -10.0, "rear_axle_cut")
# wheels: the left wheels (FL, RL, y > +29) are on the kept side; copy them whole,
# the right wheels (FR, RR, y < -29) are on the cut-away side and stay out of the scene
for w in ("wheel_FL", "wheel_RL"):
    m = trimesh.load(os.path.join(SRC, w + ".stl"), force="mesh", process=True)
    m.export(os.path.join(DST, w + "_cut.stl"))
    print("%-28s copied whole faces %d" % (w + "_cut", len(m.faces)))
for w in ("wheel_FL", "wheel_RL"):
    pass
m = trimesh.load(os.path.join(SRC, "driveshaft_pinion_coupling.stl"), force="mesh", process=True)
m.export(os.path.join(DST, "driveshaft.stl"))
print("driveshaft whole: faces %d bounds %s %s" % (len(m.faces), np.round(m.bounds[0], 1).tolist(), np.round(m.bounds[1], 1).tolist()))
print("DONE")
