"""Pass 13 independent verification (after cad/print_in_place.py).

Checks: PIP STL re-import, static single solid, motor tunnel open column + N20 insertion
poses, electronics compartment free space (opening, bay, tray), 9 V / ESP32 fit boxes, and
the separate snap-in hatch cover fit (no overlap, clearances, barbs, arm deflection).
Run:  .venv/bin/python work/verify_p13.py
"""
import json
import os
import sys
import time
import numpy as np
import trimesh

sys.path.insert(0, "cad")
import print_in_place as P13

t0 = time.time()
ROOT = "."
res = {}


def log(*a):
    print("[%5.1fs]" % (time.time() - t0), *a, flush=True)


def inside_counts(solid, pts, dirs=((0, 0, 1),)):
    """Inside test: +Z ray parity (3 small XY jitter offsets, majority vote).
    An XY jitter keeps the ray off triangle edges of the watertight mesh."""
    pts = np.asarray(pts, float)
    votes = np.zeros(len(pts), int)
    for dx, dy in ((0.011, 0.013), (-0.017, 0.007), (0.006, -0.019)):
        O = pts + np.array([dx, dy, 0.002])
        loc, ir, _ = solid.ray.intersects_location(O, np.tile([0.0, 0.0, 1.0], (len(O), 1)), multiple_hits=True)
        cnt = np.bincount(ir, minlength=len(O))
        votes += (cnt % 2 == 1)
    return votes >= 2


def free_stats(solid, lo, hi, step):
    xs = np.arange(lo[0], hi[0] + 1e-6, step)
    ys = np.arange(lo[1], hi[1] + 1e-6, step)
    zs = np.arange(lo[2], hi[2] + 1e-6, step)
    pts = np.array([[x, y, z] for x in xs for y in ys for z in zs], float)
    ins = inside_counts(solid, pts)
    return int((~ins).sum()), int(ins.sum()), len(pts), pts[ins][:10]


# ---- 1. STL re-import ----
closed = trimesh.load("print_in_place/camaro_ss_2016_print_in_place.stl", force="mesh", process=True)
cs = closed.split(only_watertight=False)
pos = [c for c in cs if c.is_watertight and c.volume > 1e-4]
neg = [c for c in cs if c.volume < -1e-4]
log("closed STL: watertight", closed.is_watertight, "comps", len(cs), "pos", len(pos), "neg", len(neg),
    "faces", len(closed.faces), "size", np.round(closed.bounds[1] - closed.bounds[0], 2).tolist())
res["closed_stl"] = dict(watertight=bool(closed.is_watertight), comps=len(cs), pos=len(pos), neg=len(neg),
                         faces=int(len(closed.faces)),
                         size=[round(float(v), 2) for v in (closed.bounds[1] - closed.bounds[0])])
ho = trimesh.load("print_in_place/camaro_ss_2016_print_in_place_hood_open.stl", force="mesh", process=True)
hc = ho.split(only_watertight=False)
log("hood-open STL: watertight", ho.is_watertight, "comps", len(hc), "size", np.round(ho.bounds[1] - ho.bounds[0], 2).tolist())
res["hood_open_stl"] = dict(watertight=bool(ho.is_watertight), comps=len(hc),
                            size=[round(float(v), 2) for v in (ho.bounds[1] - ho.bounds[0])])

static = trimesh.load("work/pip_groups/static.stl", force="mesh", process=True)
sc_ = [c for c in static.split(only_watertight=False) if c.is_watertight and c.volume > 1e-4]
log("static group: watertight", static.is_watertight, "positive comps", len(sc_), "vol", round(static.volume, 1),
    "faces", len(static.faces))
res["static_group"] = dict(watertight=bool(static.is_watertight), comps=len(sc_), volume_mm3=round(float(static.volume), 1))

# ---- 2. motor tunnel + N20 insertion paths ----
mt = P13.MOTOR_TUNNEL
tr = np.array([[x, y, 0.30] for x in np.linspace(mt[0] + 0.25, mt[1] - 0.25, 30)
               for y in np.linspace(mt[2] + 0.25, mt[3] - 0.25, 12)])
loc, ir, _ = static.ray.intersects_location(tr, np.tile([0.0, 0.0, 1.0], (len(tr), 1)), multiple_hits=True)
blocked = [(tuple(np.round(p, 1))) for p in loc if p[2] < mt[5] - 0.02]
log("tunnel: rays", len(tr), "hits below Z %.2f:" % (mt[5] - 0.02), len(blocked), blocked[:5])
res["tunnel_below_top_hits"] = len(blocked)

# whole floor opening free from Z 0.3 to 16.5 (also above floor gap, pan, etc.)
tr2 = np.array([[x, y, z] for x in np.linspace(mt[0] - 3.0, mt[1] + 3.0, 40)
                for y in np.linspace(mt[2] - 2.0, mt[3] + 2.0, 12) for z in (0.6, 1.5, 3.0, 5.0, 8.0, 12.0, 16.0)])
ins = inside_counts(static, tr2)
log("surrounding floor/pan scan (outside tunnel footprint):", int(ins.sum()), "inside of", len(tr2))

ref = trimesh.load("stl/00_reference_not_printed/N20_motor_REFERENCE_NOT_PRINTED.stl", force="mesh", process=True)
pts = np.array(ref.sample(3000), float)
n20 = {}
for name, dx in (("installed", 0.0), ("slide_-2", -2.0), ("slide_-4", -4.0), ("slide_-6", -6.0), ("start_-7", -7.0)):
    q = pts + np.array([dx, 0.0, 0.0])
    n20[name] = P13.inside_count(static, q)
# raise path at start pose: z offsets 0..+3
raise_ = {}
for dz in (-1.0, 0.0, 1.0, 2.0, 3.0):
    q = pts + np.array([-7.0, 0.0, dz])
    raise_[dz] = P13.inside_count(static, q)
log("N20 ref (3000 surface pts) inside static, slide poses:", n20, " raise poses at start:", raise_)
res["n20_slide_inside"] = n20
res["n20_raise_inside"] = {str(k): v for k, v in raise_.items()}
# static points inside N20 at installed pose (cradle walls must stay outside the motor)
v = np.asarray(static.vertices)
box_lo = np.array([91.0, -6.5, 14.5]); box_hi = np.array([130.0, 10.0, 29.0])
sel = v[np.all((v > box_lo) & (v < box_hi), axis=1)]
log("static vertices in N20 region:", len(sel))
res["static_verts_in_n20_region"] = int(len(sel))

# ---- 3. electronics compartment ----
ho_ = P13.HATCH_OPEN
op = np.array([[x, y, z] for x in np.linspace(ho_[0] + 0.1, ho_[1] - 0.1, 16)
               for y in np.linspace(ho_[2] + 0.1, ho_[3] - 0.1, 16) for z in (0.5, 1.2, 2.0, 3.0, 4.0, 5.0, 7.0, 9.0, 10.5, 11.2)])
ins = inside_counts(static, op)
log("door opening shaft (X %.1f-%.1f, Y %.1f-%.1f, Z 0.5-11.2):" % (ho_[0], ho_[1], ho_[2], ho_[3]),
    int(ins.sum()), "static pts of", len(op))
res["door_shaft_blocked_pts"] = int(ins.sum())

# bay: x 190.9..208.4, y -24.25..24.25, z 11.5..37.8  (battery envelope + clearance)
f, b, n, ex = free_stats(static, (190.9, -24.25, 11.5), (208.4, 24.25, 37.8), 1.75)
log("battery bay envelope scan: free", f, "blocked", b, "of", n, "example blocked", [tuple(np.round(p, 1)) for p in ex[:4]])
res["battery_bay_blocked_pts"] = b
# tray: x 132..186.4, y -13.95..13.95, z 26.9..37.8 (ESP32 envelope + clearance)
f, b, n, ex = free_stats(static, (132.0, -13.95, 26.9), (186.4, 13.95, 37.8), 2.0)
log("ESP32 tray envelope scan: free", f, "blocked", b, "of", n, "example blocked", [tuple(np.round(p, 1)) for p in ex[:4]])
res["esp32_tray_blocked_pts"] = b
# wider shelf: x 130..190, y -21..21, z 27.0..40.0 (how much room around the board)
f, b, n, ex = free_stats(static, (130.0, -21.0, 27.0), (190.0, 21.0, 40.0), 2.5)
log("shelf room scan (130-190, +-21, 27-40): free", f, "blocked", b, "of", n, [tuple(np.round(p, 1)) for p in ex[:4]])
res["shelf_room_blocked_pts"] = b

# measured clear height above shelf and bay floor (roof inner z)
def roof_inner(xs, ys):
    out = {}
    for x in xs:
        for y in ys:
            O = np.array([[float(x), float(y), 60.0]])
            loc, ir, _ = static.ray.intersects_location(O, np.array([[0.0, 0.0, -1.0]]), multiple_hits=True)
            zz = sorted([float(p[2]) for p in loc], reverse=True)
            out[(x, y)] = zz[1] if len(zz) >= 2 else None
    return out

ri_tray = roof_inner((132, 140, 150, 160, 170, 178, 182, 186), (-13.95, 0, 13.95))
tray_roof = [v for v in ri_tray.values() if v is not None]
log("tray roof inner z (above shelf 26.8): min %.1f max %.1f -> min height %.1f mm" % (
    min(tray_roof), max(tray_roof), min(tray_roof) - 26.8))
res["tray_roof_min_inner_z"] = round(min(tray_roof), 2)
ri_bay = roof_inner((192, 196, 200, 204, 208), (-24.25, -12, 0, 12, 24.25))
bay_roof = [v for v in ri_bay.values() if v is not None]
log("bay roof inner z (above floor 11.4): min %.1f -> min height %.1f mm" % (min(bay_roof), min(bay_roof) - 11.4))
res["bay_roof_min_inner_z"] = round(min(bay_roof), 2)

# ---- 4. hatch cover (separate print) ----
cover = trimesh.load("print_in_place/electronics_hatch_cover.stl", force="mesh", process=True)
cc = cover.split(only_watertight=False)
log("cover: watertight", cover.is_watertight, "comps", len(cc), "vol", round(cover.volume, 1),
    "faces", len(cover.faces), "size", np.round(cover.bounds[1] - cover.bounds[0], 2).tolist())
res["cover"] = dict(watertight=bool(cover.is_watertight), comps=len(cc), volume_mm3=round(float(cover.volume), 1),
                    faces=int(len(cover.faces)), size=[round(float(v), 2) for v in cover.bounds[1] - cover.bounds[0]])

def inter(a, b):
    try:
        x = trimesh.boolean.intersection([a, b], engine="manifold")
        return round(float(sum(c.volume for c in x.split(only_watertight=False) if c.volume > 0)), 4)
    except Exception as e:
        return "ERR " + str(e)

ov = inter(cover, static)
log("cover x static overlap:", ov, "mm3")
res["cover_static_overlap_mm3"] = ov
for g in ("hood", "driveshaft_pinion_coupling", "rear_axle_crown", "front_axle", "wheel_FL", "wheel_RL"):
    m = trimesh.load("work/pip_groups/" + g + ".stl", force="mesh", process=True)
    o = inter(cover, m)
    if o != 0.0:
        log("  cover x", g, o)
    res["cover_x_" + g] = o
# fit boxes vs the fitted cover (the installed cover must not block the ESP32 or the 9 V battery)
for nm, lo, hi in (("esp32", (132.0, -13.95, 26.8), (186.4, 13.95, 37.8)),
                   ("battery_9v", (190.9, -24.25, 11.4), (208.4, 24.25, 37.9))):
    bx = trimesh.creation.box(bounds=np.array([lo, hi]))
    o = inter(cover, bx)
    log("  cover x %s fit box:" % nm, o, "mm3")
    res["cover_x_" + nm] = o
# min distance cover vertices -> static surface (sample)
from scipy.spatial import cKDTree
sv = np.asarray(static.vertices)
near = sv[(sv[:, 0] > 174) & (sv[:, 0] < 208) & (np.abs(sv[:, 1]) < 27) & (sv[:, 2] < 17)]
d, _ = cKDTree(near).query(np.asarray(cover.vertices))
log("cover->static nearest vertex distance: %.3f mm (cover verts %d, static near verts %d)" % (float(d.min()), len(cover.vertices), len(near)))
res["cover_static_min_vertex_dist_mm"] = round(float(d.min()), 3)

# clearance of the cover in the fitted pose: signed distance of 1500 cover surface samples
# (trimesh signed_distance: positive = inside the static, negative = outside)
cpts = np.array(cover.sample(1500), float)
sd = trimesh.proximity.signed_distance(static, cpts)
cov_in = int((sd > 0).sum())
log("cover surface samples inside static:", cov_in, "of", len(cpts),
    "| max signed distance %.3f mm (negative = outside -> closest gap)" % float(sd.max()))
res["cover_sample_inside_static"] = cov_in
res["cover_sample_max_signed_distance_mm"] = round(float(sd.max()), 3)

# snap arm numbers
arm_t, arm_w, arm_L = 0.9, 7.0, 14.60 - 2.43
E = 2500.0  # MPa PLA (conservative)
I = arm_w * arm_t ** 3 / 12.0
delta = 0.9
F = 3 * E * I * delta / arm_L ** 3
sig = 3 * E * arm_t * delta / (2 * arm_L ** 2)
log("snap arm: 2 arms, t %.1f w %.1f flexL %.1f  deflection %.1f -> F %.2f N/arm (%.2f N for 2), stress %.1f MPa" % (
    arm_t, arm_w, arm_L, delta, F, 2 * F, sig))
res["snap_arm"] = dict(thickness_mm=arm_t, width_mm=arm_w, flex_length_mm=round(arm_L, 2),
                       deflection_mm=delta, force_per_arm_N=round(F, 2), stress_MPa=round(sig, 1))

# ---- 5. compare with metrics json ----
m = json.load(open("docs/PRINT_IN_PLACE_METRICS.json"))
log("metrics: worst overlap", m["worst_pairwise_overlap_mm3"], "hood sweep", m["hood_sweep_overlap_mm3"],
    "reimport", m["stl_reimport"], "total vol", m["total_solid_volume_mm3"])
log("metrics hatch:", json.dumps(m.get("hatch_compartment", {}), default=str)[:600])
res["metrics_worst_overlap"] = m["worst_pairwise_overlap_mm3"]
res["metrics_reimport"] = m["stl_reimport"]
log("DONE %.1fs" % (time.time() - t0))
json.dump(res, open("work/verify_p13.json", "w"), indent=1)
