"""Pass 14 independent verification (after cad/print_in_place.py).

Checks: PIP STL re-import, static single solid, motor tunnel, enlarged hatch opening,
ESP32 tray + battery bay free space, separate snap-in hatch cover fit, and the full-size
ESP32-DevKitC V4 / 9 V PP3 collision-free pass-through motion envelopes.
Run:  .venv/bin/python work/verify_p14.py
"""
import json
import math
import sys
import time
import numpy as np
import trimesh

sys.path.insert(0, "cad")
import print_in_place as P14

t0 = time.time()
res = {}


def log(*a):
    print("[%5.1fs]" % (time.time() - t0), *a, flush=True)


def inside_counts(solid, pts):
    """Inside test: +Z ray parity (3 small XY jitter offsets, majority vote)."""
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


def inter(a, b):
    try:
        x = trimesh.boolean.intersection([a, b], engine="manifold")
        return round(float(sum(c.volume for c in x.split(only_watertight=False) if c.volume > 0)), 4)
    except Exception as e:
        return "ERR " + str(e)


def bounds_overlap(a, b):
    return not (np.any(a.bounds[1] < b.bounds[0]) or np.any(a.bounds[0] > b.bounds[1]))


def boxm(x0, x1, y0, y1, z0, z1):
    xa, xb = sorted((x0, x1)); ya, yb = sorted((y0, y1)); za, zb = sorted((z0, z1))
    b = trimesh.creation.box(extents=[xb - xa, yb - ya, zb - za])
    b.apply_translation([(xa + xb) / 2, (ya + yb) / 2, (za + zb) / 2])
    return b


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

groups = {"static": static}
for g in ("hood", "driveshaft_pinion_coupling", "rear_axle_crown", "front_axle",
          "wheel_FL", "wheel_FR", "wheel_RL", "wheel_RR"):
    groups[g] = trimesh.load("work/pip_groups/" + g + ".stl", force="mesh", process=True)

# ---- 2. motor tunnel (unchanged pass 13 check) ----
mt = P14.MOTOR_TUNNEL
tr = np.array([[x, y, 0.30] for x in np.linspace(mt[0] + 0.25, mt[1] - 0.25, 30)
               for y in np.linspace(mt[2] + 0.25, mt[3] - 0.25, 12)])
loc, ir, _ = static.ray.intersects_location(tr, np.tile([0.0, 0.0, 1.0], (len(tr), 1)), multiple_hits=True)
blocked = [(tuple(np.round(p, 1))) for p in loc if p[2] < mt[5] - 0.02]
log("tunnel: rays", len(tr), "hits below Z %.2f:" % (mt[5] - 0.02), len(blocked))
res["tunnel_below_top_hits"] = len(blocked)
ref = trimesh.load("stl/00_reference_not_printed/N20_motor_REFERENCE_NOT_PRINTED.stl", force="mesh", process=True)
pts = np.array(ref.sample(3000), float)
n20 = {}
for name, dx in (("installed", 0.0), ("slide_-2", -2.0), ("slide_-4", -4.0), ("slide_-6", -6.0), ("start_-7", -7.0)):
    n20[name] = P14.inside_count(static, pts + np.array([dx, 0.0, 0.0]))
log("N20 ref (3000 surface pts) inside static, slide poses:", n20)
res["n20_slide_inside"] = n20

# ---- 3. enlarged hatch opening + compartment ----
ho_ = P14.HATCH_OPEN
op = np.array([[x, y, z] for x in np.linspace(ho_[0] + 0.1, ho_[1] - 0.1, 24)
               for y in np.linspace(ho_[2] + 0.1, ho_[3] - 0.1, 28)
               for z in (-0.3, 0.5, 1.5, 2.5, 4.0, 5.5, 6.2, 7.0, 7.8, 8.0)])
ins = inside_counts(static, op)
log("hatch opening shaft (X %.1f-%.1f, Y %.1f-%.1f, Z -0.3..8.0):" % ho_,
    int(ins.sum()), "static pts of", len(op), "opening %.1f x %.1f mm" % (ho_[1] - ho_[0], ho_[3] - ho_[2]))
res["hatch_opening_blocked_pts"] = int(ins.sum())
res["hatch_opening_mm"] = [round(ho_[1] - ho_[0], 2), round(ho_[3] - ho_[2], 2)]

# free-space grids: bay envelope, tray envelope, full heights
f, b, n, ex = free_stats(static, (188.5, -24.25, 8.5), (206.0, 24.25, 34.5), 1.75)
log("9 V bay envelope scan: free", f, "blocked", b, "of", n, [tuple(np.round(p, 1)) for p in ex[:4]])
res["battery_bay_blocked_pts"] = b
f, b, n, ex = free_stats(static, (132.0, -27.2, 26.81), (159.9, 27.2, 37.8), 1.8)
log("ESP32 tray envelope scan: free", f, "blocked", b, "of", n, [tuple(np.round(p, 1)) for p in ex[:4]])
res["esp32_tray_blocked_pts"] = b
# bay full cavity grid (turn room): X 177.7..208.6, Y +-27.9, Z 8.1..38.5
f, b, n, ex = free_stats(static, (178.0, -27.7, 8.4), (208.4, 27.7, 38.4), 2.5)
log("bay turn room scan (178-208.4, +-27.7, 8.4-38.4): free", f, "blocked", b, "of", n, [tuple(np.round(p, 1)) for p in ex[:4]])
res["bay_room_blocked_pts"] = b
# corridor grid from bay to tray at board height: X 132..207, Y +-27.2, Z 26.9..37.9
f, b, n, ex = free_stats(static, (132.0, -27.2, 26.9), (207.0, 27.2, 37.9), 2.5)
log("bay-to-tray slide corridor scan: free", f, "blocked", b, "of", n, [tuple(np.round(p, 1)) for p in ex[:4]])
res["slide_corridor_blocked_pts"] = b

# heights above shelf and bay floor
def roof_inner(xs, ys):
    out = {}
    for x in xs:
        for y in ys:
            loc, ir, _ = static.ray.intersects_location([[float(x), float(y), 60.0]], [[0.0, 0.0, -1.0]], multiple_hits=True)
            zz = sorted([float(p[2]) for p in loc], reverse=True)
            out[(x, y)] = zz[1] if len(zz) >= 2 else None
    return out

ri_tray = roof_inner((132, 140, 150, 160, 170, 177), (-27.2, 0, 27.2))
tray_roof = [v for v in ri_tray.values() if v is not None]
log("tray roof inner z (above shelf 26.8): min %.1f max %.1f -> min height %.1f mm" % (
    min(tray_roof), max(tray_roof), min(tray_roof) - 26.8))
res["tray_roof_min_inner_z"] = round(min(tray_roof), 2)
ri_bay = roof_inner((180, 186, 192, 198, 204, 208), (-27.2, -13, 0, 13, 27.2))
bay_roof = [v for v in ri_bay.values() if v is not None]
log("bay roof inner z (above floor 8.0): min %.1f -> min height %.1f mm" % (min(bay_roof), min(bay_roof) - 8.0))
res["bay_roof_min_inner_z"] = round(min(bay_roof), 2)

# ---- 4. hatch cover (separate print) ----
cover = trimesh.load("print_in_place/electronics_hatch_cover.stl", force="mesh", process=True)
cc = cover.split(only_watertight=False)
log("cover: watertight", cover.is_watertight, "comps", len(cc), "vol", round(cover.volume, 1),
    "faces", len(cover.faces), "size", np.round(cover.bounds[1] - cover.bounds[0], 2).tolist())
res["cover"] = dict(watertight=bool(cover.is_watertight), comps=len(cc), volume_mm3=round(float(cover.volume), 1),
                    faces=int(len(cover.faces)),
                    bounds_min=[round(float(v), 2) for v in cover.bounds[0]],
                    bounds_max=[round(float(v), 2) for v in cover.bounds[1]],
                    size=[round(float(v), 2) for v in cover.bounds[1] - cover.bounds[0]])
ov = inter(cover, static)
log("cover x static overlap:", ov, "mm3")
res["cover_static_overlap_mm3"] = ov
for g, m in groups.items():
    if g == "static" or not bounds_overlap(cover, m):
        continue
    o = inter(cover, m)
    if o != 0.0:
        log("  cover x", g, o)
    res["cover_x_" + g] = o
# stored fit boxes vs cover
for nm, lo, hi in (("esp32", (P14.ESP32_FINAL_BOX[0], P14.ESP32_FINAL_BOX[2], P14.ESP32_FINAL_BOX[4]),
                           (P14.ESP32_FINAL_BOX[1], P14.ESP32_FINAL_BOX[3], P14.ESP32_FINAL_BOX[5])),
                   ("battery_9v", (P14.BAT_FINAL_BOX[0], P14.BAT_FINAL_BOX[2], P14.BAT_FINAL_BOX[4]),
                                  (P14.BAT_FINAL_BOX[1], P14.BAT_FINAL_BOX[3], P14.BAT_FINAL_BOX[5]))):
    bx = boxm(lo[0], hi[0], lo[1], hi[1], lo[2], hi[2])
    o = inter(cover, bx)
    log("  cover x %s stored fit box:" % nm, o, "mm3")
    res["cover_x_" + nm] = o
from scipy.spatial import cKDTree
sv = np.asarray(static.vertices)
near = sv[(sv[:, 0] > 182) & (sv[:, 0] < 210) & (np.abs(sv[:, 1]) < 32) & (sv[:, 2] < 14)]
d, _ = cKDTree(near).query(np.asarray(cover.vertices))
log("cover->static nearest vertex distance: %.3f mm (cover verts %d, static near verts %d)" % (float(d.min()), len(cover.vertices), len(near)))
res["cover_static_min_vertex_dist_mm"] = round(float(d.min()), 3)
cpts = np.array(cover.sample(1500), float)
sd = trimesh.proximity.signed_distance(static, cpts)
cov_in = int((sd > 0).sum())
log("cover surface samples inside static:", cov_in, "of", len(cpts),
    "| max signed distance %.3f mm" % float(sd.max()))
res["cover_sample_inside_static"] = cov_in
res["cover_sample_max_signed_distance_mm"] = round(float(sd.max()), 3)

# snap arm numbers (dynamic constants)
arm_t, arm_w = P14.HATCH_ARM_T, 7.0
arm_L = P14.HATCH_ARM_TOP_Z - (P14.HATCH_COVER_PLATE[5] - 0.10)
E = 2500.0
I = arm_w * arm_t ** 3 / 12.0
delta = 0.9
F = 3 * E * I * delta / arm_L ** 3
sig = 3 * E * arm_t * delta / (2 * arm_L ** 2)
log("snap arm: 2 arms, t %.2f w %.1f flexL %.2f deflection %.1f -> F %.2f N/arm (%.2f N for 2), stress %.1f MPa" % (
    arm_t, arm_w, arm_L, delta, F, 2 * F, sig))
res["snap_arm"] = dict(thickness_mm=arm_t, width_mm=arm_w, flex_length_mm=round(arm_L, 2),
                       deflection_mm=delta, force_per_arm_N=round(F, 2), force_pair_N=round(2 * F, 2),
                       stress_MPa=round(sig, 1))

# ---- 5. independent pass-through swept volume checks (rebuilt here, not using P14 helper) ----
from shapely.geometry import Polygon
from shapely.ops import unary_union


def prism_xz(poly, y0, y1):
    p = Polygon([(x, -z) for x, z in poly])
    assert p.is_valid and p.area > 0
    m = trimesh.creation.extrude_polygon(p, height=float(abs(y1 - y0)))
    R = np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, -1, 0, 0], [0, 0, 0, 1]], float)
    m.apply_transform(R)
    m.apply_translation([0.0, min(y0, y1), 0.0])
    return m


# ESP32 upright: X 11 thick, Y 54.4 long, Z 27.9 tall, centre (193.15, 0, z)
# derive rectangle from final box dimensions instead of constants
Lx, Ly, Lz = P14.ESP32_FINAL_BOX[1] - P14.ESP32_FINAL_BOX[0], P14.ESP32_FINAL_BOX[3] - P14.ESP32_FINAL_BOX[2], P14.ESP32_FINAL_BOX[5] - P14.ESP32_FINAL_BOX[4]
# board dims from stored 27.9 x 54.4 x 11 box: X=27.9, Y=54.4, Z=11
assert (round(Lx, 1), round(Ly, 1), round(Lz, 1)) == (27.9, 54.4, 11.0), (Lx, Ly, Lz)
cx = (P14.ESP32_FINAL_BOX[0] + P14.ESP32_FINAL_BOX[1]) / 2.0 + 0.0  # final X centre 145.95; turn centre set below
turn_x = P14.ESP32_CENTER_X
turn_z = P14.ESP32_TURN_Z
hx, hz = 11.0 / 2.0, 27.9 / 2.0
rects = []
for deg in np.linspace(0.0, 90.0, 361):
    th = math.radians(float(deg))
    c, s = math.cos(th), math.sin(th)
    pts = [(turn_x + c * sx + s * sz, turn_z - s * sx + c * sz)
           for sx, sz in ((-hx, -hz), (hx, -hz), (hx, hz), (-hx, hz))]
    rects.append(Polygon(pts))
tp = unary_union(rects)
turn_env = prism_xz(list(tp.exterior.coords)[:-1], -27.2, 27.2)
raise_env = boxm(turn_x - 5.5, turn_x + 5.5, -27.2, 27.2, -15.0, 37.25)
lift_env = boxm(turn_x - 13.95, turn_x + 13.95, -27.2, 27.2, 17.80, 37.90)
slide_env = boxm(132.0, turn_x + 13.95, -27.2, 27.2, 26.90, 37.90)
bat_env = boxm(188.5, 206.0, -24.25, 24.25, -15.0, 34.5)
envs = {"esp32_raise": raise_env, "esp32_turn_90deg": turn_env, "esp32_lift": lift_env,
        "esp32_slide": slide_env, "battery_9v_raise": bat_env}
res["pass_through"] = {}
worst_all = 0.0
for nm, vol in envs.items():
    hits = {}
    worst = 0.0
    for gname, g in groups.items():
        if not bounds_overlap(vol, g):
            continue
        v = inter(vol, g)
        assert not isinstance(v, str), (nm, gname, v)
        if v > 1e-4:
            hits[gname] = v
            worst = max(worst, v)
    log("swept %-18s bounds %s..%s -> worst overlap %.4f mm3 %s" % (
        nm, np.round(vol.bounds[0], 2).tolist(), np.round(vol.bounds[1], 2).tolist(), worst, hits))
    res["pass_through"][nm] = dict(worst_overlap_mm3=round(worst, 4), overlaps=hits,
                                   bounds_min=[round(float(x), 2) for x in vol.bounds[0]],
                                   bounds_max=[round(float(x), 2) for x in vol.bounds[1]])
    worst_all = max(worst_all, worst)
res["pass_through_worst_overlap_mm3"] = round(worst_all, 4)

# clearance margins of the motion envelopes to the compartment surfaces
turn_b = turn_env.bounds
log("turn envelope margins: X front %.2f rear %.2f | Y walls %.2f | Z floor %.2f ceiling %.2f mm" % (
    turn_b[0][0] - 177.6, 208.7 - turn_b[1][0], 28.0 - turn_b[1][1],
    turn_b[0][2] - 8.0, 38.6 - turn_b[1][2]))
res["turn_margins_mm"] = dict(x_front=round(float(turn_b[0][0] - 177.6), 2),
                              x_rear=round(float(208.7 - turn_b[1][0]), 2),
                              y_side=round(float(28.0 - turn_b[1][1]), 2),
                              z_floor=round(float(turn_b[0][2] - 8.0), 2),
                              z_ceiling=round(float(38.6 - turn_b[1][2]), 2))
# hatch entry margins
log("hatch entry margins: ESP32 X left %.2f right %.2f Y %.2f | 9V X left %.2f right %.2f Y %.2f mm" % (
    P14.ESP32_ENTRY_BOX[0] - 186.0, 208.0 - P14.ESP32_ENTRY_BOX[1], 28.0 - P14.ESP32_ENTRY_BOX[3],
    P14.BAT_ENTRY_BOX[0] - 186.0, 208.0 - P14.BAT_ENTRY_BOX[1], 28.0 - P14.BAT_ENTRY_BOX[3]))
res["hatch_entry_margins_mm"] = dict(
    esp32_x_left=round(P14.ESP32_ENTRY_BOX[0] - 186.0, 2), esp32_x_right=round(208.0 - P14.ESP32_ENTRY_BOX[1], 2),
    esp32_y=round(28.0 - P14.ESP32_ENTRY_BOX[3], 2),
    bat9v_x_left=round(P14.BAT_ENTRY_BOX[0] - 186.0, 2), bat9v_x_right=round(208.0 - P14.BAT_ENTRY_BOX[1], 2),
    bat9v_y=round(28.0 - P14.BAT_ENTRY_BOX[3], 2))

# discrete pose check against static (30 poses on each path, exact boolean)
def pose_box_esp(center_x, center_z, deg):
    b = trimesh.creation.box(extents=[11.0, 54.4, 27.9])
    th = math.radians(deg); c, s = math.cos(th), math.sin(th)
    R = np.array([[c, 0, s, 0], [0, 1, 0, 0], [-s, 0, c, 0], [0, 0, 0, 1]], float)
    b.apply_transform(R); b.apply_translation([center_x, 0.0, center_z])
    return b

pbad = 0
for z in np.linspace(2.0, 23.3, 8):
    pbad += int(inter(pose_box_esp(turn_x, z, 0.0), static) != 0.0)
for deg in np.linspace(0.0, 90.0, 10):
    b = pose_box_esp(turn_x, turn_z, float(deg))
    pbad += int(inter(b, static) != 0.0)
flat = trimesh.creation.box(extents=[27.9, 54.4, 11.0])
for z in np.linspace(23.3, 32.4, 6):
    b = flat.copy(); b.apply_translation([turn_x, 0.0, z])
    pbad += int(inter(b, static) != 0.0)
for x in np.linspace(turn_x, 145.95, 8):
    b = flat.copy(); b.apply_translation([x, 0.0, 32.4])
    pbad += int(inter(b, static) != 0.0)
for z in np.linspace(0.0, 21.25, 8):
    b = trimesh.creation.box(extents=[17.5, 48.5, 26.5]); b.apply_translation([197.25, 0.0, z])
    pbad += int(inter(b, static) != 0.0)
log("discrete path poses blocked:", pbad)
res["discrete_pose_blocked"] = pbad

# ---- 6. compare with metrics json ----
m = json.load(open("docs/PRINT_IN_PLACE_METRICS.json"))
log("metrics: worst overlap", m["worst_pairwise_overlap_mm3"], "hood sweep", m["hood_sweep_overlap_mm3"],
    "reimport", m["stl_reimport"], "total vol", m["total_solid_volume_mm3"])
log("metrics pass_through worst", m.get("hatch_compartment", {}).get("pass_through", {}).get("worst_swept_overlap_mm3"))
res["metrics_worst_overlap"] = m["worst_pairwise_overlap_mm3"]
res["metrics_reimport"] = m["stl_reimport"]
log("DONE %.1fs" % (time.time() - t0))
json.dump(res, open("work/verify_p14.json", "w"), indent=1)
