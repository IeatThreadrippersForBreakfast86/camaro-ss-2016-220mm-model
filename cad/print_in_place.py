"""Build the complete 2016 Camaro SS as ONE print-in-place STL.

The multi-part STL set in ``stl/`` is assembled in vehicle coordinates and fused
into the minimum number of bodies that can still move relative to each other:

  static  : body shell + glass + exterior trim + engine bay + chassis pan +
            motor cradle + latch posts + hinge bases
  hood    : hood + hinge arms + captured hinge pins + hood vent inserts/louvers
  wheels  : 4 x (tyre + rim + brake rotor)  (calipers are optional separate trim)
  axles   : front axle; rear axle + crown gear
  drive   : driveshaft + pinion + 3 mm coupling (motor bore open)

Every moving group is separated from the others by its designed FDM clearance
(0.15 - 0.28 mm at bearings and hubs, 0.24 mm hood gap).  The script adds thin
"weld bridges" inside the static group / inside each moving group so that
parts that were glued in the multi-part kit (trim, hinge pads, pins, gear hubs)
become one connected printed solid.  Clearance reliefs are cut where the
multi-part model had unintended overlaps (hinge arm vs cowl, hinge arm/pin vs
raised hinge pad, hood magnet bosses vs latch posts).  Pass 13 cuts the bottom
motor tunnel through the underfloor, pan and cradle (X 85.2 - 122.2, Y -4.45 -
7.95) so a real N20 motor can be pushed in from below and hot-glued to the
cradle after printing.  The same pass adds a rear electronics compartment
(ESP32 tray over the driveshaft + 9 V battery bay behind the rear axle) that is
closed by a separately printed snap-in hatch cover
(``electronics_hatch_cover.stl``): the fitted cover plugs into an opening in a
fused hatch frame pad on the underside of the rear floor.  Pass 14 enlarges that
opening to X 186.0 - 208.0, Y -28.0 - 28.0 (22.0 x 56.0 mm), lowers the bay floor
to Z 8.0 and widens/shortens the shelf so the full-size ESP32-DevKitC V4 and a
9 V PP3 battery pass upright through the hatch: the board turns 90 deg in the
bay, lifts flat and slides onto the shelf; the battery sits on the bay floor.

Two single-file variants are written to ``print_in_place/``:

  camaro_ss_2016_print_in_place.stl            hood closed (the assembled model)
  camaro_ss_2016_print_in_place_hood_open.stl  hood at 52 deg (recommended FDM
                                               print pose: open engine bay for
                                               support removal, hood self-supporting)

Run:  .venv/bin/python cad/print_in_place.py
"""
from __future__ import annotations

import json
import math
import os
import sys
import time
import warnings

import numpy as np
import trimesh
from scipy.spatial import cKDTree

warnings.filterwarnings("ignore")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STL = os.path.join(ROOT, "stl")
OUT = os.path.join(ROOT, "print_in_place")
WORK = os.path.join(ROOT, "work")
DOCS = os.path.join(ROOT, "docs")

sys.path.insert(0, os.path.join(ROOT, "cad"))
from params import (FRONT_AXLE_X, REAR_AXLE_X, TIRE_R_FRONT, TIRE_R_REAR,
                    FRONT_TRACK_HALF, REAR_TRACK_HALF, LENGTH)

# ---- hinge / latch constants (kept local: hood.py needs CadQuery/OCP) ----
HINGE_X, HINGE_Z = 68.80, 38.20
HINGE_Y = 22.00                 # print-in-place hinge plane, under the real hood corner
HOOD_OPEN_DEG = 52.0
MAG_X, MAG_Y = 18.5, 19.5

# clearance / relief dimensions
HINGE_PAD_CLEAR = 0.20          # gap under the swinging arm barrel
WELD_W = 0.90                   # weld bridge square section
WELD_EMBED = 0.35               # how far each bridge end enters its part
MOTOR_TUNNEL = (84.90, 122.20, -4.45, 7.95, -0.50, 27.20)   # Pass 13: through the shell floor + cradle end wall

# ---- Pass 14: enlarged pass-through hatch + turn-around bay (underside, rear) ----
HATCH_PAD = (184.0, 211.0, -30.0, 30.0, 0.15, 6.20)     # frame pad fused to the rising rear floor
HATCH_SEAT = (184.6, 208.9, -28.9, 28.9, -0.50, 2.55)   # recess for the cover plate
HATCH_NOTCH = (182.0, 185.5, -4.0, 4.0, -0.50, 1.45)    # finger notch in front of the cover
HATCH_OPEN = (186.0, 208.0, -28.0, 28.0)                # door opening behind the rear wheels (22.0 x 56.0)
BAY_FLOOR_Z = 8.00                                      # bay floor top: 30.6 mm roof room to turn the board
BAY_PLATE = (177.3, 208.9, -28.2, 28.2, 6.00, 8.00)     # bay floor plate (full bay footprint)
SHELF = (130.0, 177.5, -28.4, 28.4, 25.40, 26.80)       # ESP32 tray floor, wide enough for the 54.4 mm board across Y
SHELF_LEGS = [(148.0, 151.0, 16.0, 20.0), (148.0, 151.0, -20.0, -16.0)]
LEG_Z0 = 8.80
TRAY_CUT = (130.0, 178.0, -27.8, 27.8, 25.30, 40.00)    # clear tray room over the driveshaft
BAY_CUTS = [(177.6, 208.70, -28.0, 28.0, 7.80, 38.60)]  # one tall bay from floor Z 8.0 to flat ceiling Z 38.6
HATCH_ARM_X = 186.4              # outer face of the two front snap arms (0.4 mm inside the opening)
HATCH_ARM_T = 0.70               # thinner arm keeps bending stress low on the shorter flex length
HATCH_ARM_TOP_Z = 11.20          # 3.2 mm above the Z 8.0 ledge
HATCH_ARM_SPAN = [(8.5, 15.5), (-15.5, -8.5)]   # two 7 mm arms on the front (-X) edge
HATCH_TOE = (208.3, 209.8, 0.60, 1.50)          # two fixed toes on the rear (+X) edge
HATCH_TOE_SPAN = [(8.7, 15.3), (-15.3, -8.7)]
HATCH_GROOVE = (207.9, 210.2, 0.55, 1.55)       # toe slots cut in the pad rear rim
HATCH_GROOVE_SPAN = [(8.6, 15.4), (-15.4, -8.6)]
HATCH_COVER_PLATE = (184.7, 208.8, -28.8, 28.8, 0.15, 2.53)
HATCH_COVER_PLUG = (188.5, 206.2, -27.7, 27.7, 2.43, 5.40)

# Pass 14 pass-through path (CAD motion envelopes, vehicle coordinates)
ESP32_DIMS = (27.9, 54.4, 11.0)   # X width, Y length, Z thickness when flat on the shelf
ESP32_CENTER_X = 193.15            # turn-around bay centre X (cavity X 177.6 - 208.7)
ESP32_TURN_Z = 23.30               # centre Z of the 90 deg turn (floor 8.0, ceiling 38.6)
ESP32_LIFT_Z = 32.40               # flat board centre Z on the shelf (bottom 26.9, top 37.9)
ESP32_FINAL_X = 145.95             # flat board centre X on the shelf (X 132.0 - 159.9)
ESP32_ENTRY_BOX = (187.65, 198.65, -27.2, 27.2, -15.0, 37.25)  # upright raise through the hatch
ESP32_LIFT_BOX = (179.20, 207.10, -27.2, 27.2, 17.80, 37.90)   # flat lift inside the bay
ESP32_SLIDE_BOX = (132.00, 207.10, -27.2, 27.2, 26.90, 37.90)  # flat slide from bay onto shelf
ESP32_FINAL_BOX = (132.00, 159.90, -27.2, 27.2, 26.80, 37.80)  # stored pose on the shelf
BAT_DIMS = (17.5, 48.5, 26.5)     # 9 V PP3 on its long edge: X thickness, Y length, Z height
BAT_ENTRY_BOX = (188.50, 206.00, -24.25, 24.25, -15.0, 34.50)  # upright raise through the hatch to bay floor
BAT_FINAL_BOX = (188.50, 206.00, -24.25, 24.25, 8.00, 34.50)   # stored pose on the bay floor

LATCH_TRIM_Z = 33.75            # hood boss bottom is 34.30 -> 0.55 mm gap at magnet centre, clears sloping hood underside by 0.20 mm
COUPLING = os.environ.get("PIP_COUPLING", "3mm")   # 2mm / 3mm / 4mm motor-shaft bore


def log(*a):
    print(*a, flush=True)


# ---------------------------------------------------------------------------
# mesh helpers
# ---------------------------------------------------------------------------
def load(rel):
    m = trimesh.load(os.path.join(STL, rel), force="mesh", process=True)
    assert m.is_watertight, f"{rel} is not watertight after weld"
    return m


def rot(axis, deg):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    if axis == "x":
        R = np.array([[1, 0, 0, 0], [0, c, -s, 0], [0, s, c, 0], [0, 0, 0, 1]], float)
    elif axis == "y":
        R = np.array([[c, 0, s, 0], [0, 1, 0, 0], [-s, 0, c, 0], [0, 0, 0, 1]], float)
    else:
        R = np.array([[c, -s, 0, 0], [s, c, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]], float)
    return R


def moved(m, M):
    m = m.copy()
    m.apply_transform(M)
    return m


def scaled_copy(m, s, c):
    """Copy of m scaled by s about c (used to build inset clip blockers)."""
    S = np.eye(4)
    S[0, 0], S[1, 1], S[2, 2] = s
    A = np.eye(4)
    A[:3, 3] = -np.asarray(c, float)
    B = np.eye(4)
    B[:3, 3] = np.asarray(c, float)
    out = m.copy()
    out.apply_transform(B @ S @ A)
    return out


def wheel_matrix(front, left):
    x = FRONT_AXLE_X if front else REAR_AXLE_X
    z = TIRE_R_FRONT if front else TIRE_R_REAR
    y = (FRONT_TRACK_HALF if front else REAR_TRACK_HALF) * (1.0 if left else -1.0)
    T = np.eye(4)
    T[:3, 3] = (x, y, z)
    return T @ rot("x", -90.0 if left else 90.0)


def open_matrix(deg=HOOD_OPEN_DEG):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    Ry = np.array([[c, 0, s, 0], [0, 1, 0, 0], [-s, 0, c, 0], [0, 0, 0, 1]], float)
    T1 = np.eye(4)
    T1[0, 3], T1[2, 3] = -HINGE_X, -HINGE_Z
    T2 = np.eye(4)
    T2[0, 3], T2[2, 3] = HINGE_X, HINGE_Z
    return T2 @ Ry @ T1


def boxm(x0, x1, y0, y1, z0, z1):
    xa, xb = sorted((x0, x1))
    ya, yb = sorted((y0, y1))
    za, zb = sorted((z0, z1))
    b = trimesh.creation.box(extents=[xb - xa, yb - ya, zb - za])
    b.apply_translation([(xa + xb) / 2, (ya + yb) / 2, (za + zb) / 2])
    return b


def _rot_z_to(d):
    z = np.array([0.0, 0.0, 1.0])
    v = np.cross(z, d)
    c = float(z @ d)
    s = float(np.linalg.norm(v))
    if s < 1e-9:
        return np.eye(3) if c > 0 else np.diag([1.0, -1.0, -1.0])
    vx = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]], float)
    return np.eye(3) + vx + (vx @ vx) * ((1.0 - c) / (s * s))


def bridge(p, q, width=WELD_W, embed=WELD_EMBED):
    """Oriented round bar that overlaps both endpoint parts.

    Round bars avoid coplanar faces with flat parts (square bars could lie flat on a
    part face and leave a non-manifold edge after STL reload).
    """
    p = np.asarray(p, float)
    q = np.asarray(q, float)
    d = q - p
    L = float(np.linalg.norm(d))
    if L < 1e-6:
        return None
    d = d / L
    b = trimesh.creation.cylinder(radius=width / 2.0, height=L + 2 * embed, sections=12)
    M = np.eye(4)
    M[:3, :3] = _rot_z_to(d)
    M[:3, 3] = (p + q) / 2
    b.apply_transform(M)
    return b


def union(ms):
    ms = [m for m in ms if m is not None and len(m.faces)]
    if not ms:
        return None
    if len(ms) == 1:
        return ms[0]
    return trimesh.boolean.union(ms, engine="manifold")


def cyl_y_mesh(x, z, r, y0, y1, sections=72):
    c = trimesh.creation.cylinder(radius=r, height=float(abs(y1 - y0)), sections=sections)
    c.apply_transform(rot("x", 90))
    c.apply_translation([float(x), (float(y0) + float(y1)) / 2.0, float(z)])
    return c


def prism_xz(poly, y0, y1):
    """Extrude an (X, Z) polygon along Y from y0 to y1."""
    from shapely.geometry import Polygon
    p = Polygon([(x, -z) for x, z in poly])
    assert p.is_valid and p.area > 0
    m = trimesh.creation.extrude_polygon(p, height=float(y1 - y0))
    m.apply_transform(rot("x", -90))          # (x, y, z) -> (x, z, -y)
    m.apply_translation([0.0, float(y0), 0.0])
    return m


def hatch_additions():
    """Pass 14 fused additions: hatch frame pad, bay floor plate, wide ESP32 shelf + 2 legs."""
    pad = boxm(*HATCH_PAD)
    plate = boxm(*BAY_PLATE)
    shelf = boxm(*SHELF)
    legs = [boxm(x0, x1, y0, y1, LEG_Z0, SHELF[5] - 0.6) for (x0, x1, y0, y1) in SHELF_LEGS]
    return pad, plate, shelf, legs


def hatch_cutters():
    """Pass 14 cutters: room cuts (before the additions), door shaft + seat + finger notch (after)."""
    rooms = [boxm(*TRAY_CUT)] + [boxm(*b) for b in BAY_CUTS]
    shafts = [boxm(HATCH_OPEN[0], HATCH_OPEN[1], HATCH_OPEN[2], HATCH_OPEN[3], -0.5, BAY_FLOOR_Z + 0.20)]
    trim = [boxm(*HATCH_SEAT), boxm(*HATCH_NOTCH)]
    for (y0, y1) in HATCH_GROOVE_SPAN:
        trim.append(boxm(HATCH_GROOVE[0], HATCH_GROOVE[1], y0, y1, HATCH_GROOVE[2], HATCH_GROOVE[3]))
    return rooms, shafts, trim


def pass_through_volumes():
    """Pass 14 exact swept volumes (conservative CAD motion envelopes) for the full-size parts.
    ESP32-DevKitC V4: 54.4 x 27.9 x 11.0 mm enters upright (11 mm thick, 27.9 mm tall, 54.4 mm
    along Y), turns 90 deg about Y in the tall bay, lifts flat, then slides onto the shelf.
    9 V PP3: 17.5 x 48.5 x 26.5 mm rises upright through the same hatch and sits on the bay floor."""
    from shapely.geometry import Polygon
    from shapely.ops import unary_union
    hx, hz = ESP32_DIMS[2] / 2.0, ESP32_DIMS[0] / 2.0   # upright cross-section: 11 x 27.9
    rects = []
    for deg in np.linspace(0.0, 90.0, 181):
        th = math.radians(float(deg))
        c, s = math.cos(th), math.sin(th)
        pts = []
        for sx, sz in ((-hx, -hz), (hx, -hz), (hx, hz), (-hx, hz)):
            pts.append((ESP32_CENTER_X + c * sx + s * sz, ESP32_TURN_Z - s * sx + c * sz))
        rects.append(Polygon(pts))
    turn_poly = unary_union(rects).buffer(0.01)      # 0.5 deg steps; tiny buffer closes slivers
    turn = prism_xz(list(turn_poly.exterior.coords)[:-1], -ESP32_DIMS[1] / 2.0, ESP32_DIMS[1] / 2.0)
    return dict(esp32_raise=boxm(*ESP32_ENTRY_BOX), esp32_turn_90deg=turn,
                esp32_lift=boxm(*ESP32_LIFT_BOX), esp32_slide=boxm(*ESP32_SLIDE_BOX),
                battery_9v_raise=boxm(*BAT_ENTRY_BOX))


def snap_arm(face_x, y0, y1):
    """Front cantilever snap arm (0.7 x 7 mm, 8.77 mm flex) with a barb that hooks over the
    bay floor ledge at Z 8.00: 45-55 deg lead-in ramp on top, 31 deg release ramp below."""
    arm = boxm(face_x, face_x + HATCH_ARM_T, y0, y1, HATCH_COVER_PLATE[5] - 0.10, HATCH_ARM_TOP_Z)
    xt = face_x - 1.3
    zb0 = BAY_FLOOR_Z - 0.226   # barb underside at the arm face; ledge + 0.02 at the opening edge
    poly = [(face_x, zb0), (xt, zb0 + 0.8), (xt, zb0 + 1.6), (face_x, HATCH_ARM_TOP_Z),
            (face_x + 0.6, HATCH_ARM_TOP_Z), (face_x + 0.6, zb0)]
    return [arm, prism_xz(poly, y0, y1)]


def build_hatch_cover():
    """Pass 14 separately printed snap-in hatch cover (vehicle coordinates, fitted pose):
    plate + plug, two front snap arms (hook the ledge at Z 8.00) and two rear fixed toes
    that slide into grooves in the frame pad rim."""
    plate = boxm(*HATCH_COVER_PLATE)
    plug = boxm(*HATCH_COVER_PLUG)
    arms = []
    for (y0, y1) in HATCH_ARM_SPAN:
        arms += snap_arm(HATCH_ARM_X, y0, y1)
    toes = [boxm(HATCH_TOE[0], HATCH_TOE[1], y0, y1, HATCH_TOE[2], HATCH_TOE[3]) for (y0, y1) in HATCH_TOE_SPAN]
    cover = union([plate, plug] + arms + toes)
    cs = comps_positive(cover)
    assert len(cs) == 1, f"hatch cover has {len(cs)} components"
    assert cs[0].is_watertight, "hatch cover is not watertight"
    return cs[0]


def inside_count(solid, pts):
    """Number of points inside a watertight solid (ray parity along +Z)."""
    pts = np.asarray(pts, float)
    D = np.tile([0.0, 0.0, 1.0], (len(pts), 1))
    loc, ir, _ = solid.ray.intersects_location(pts, D, multiple_hits=True)
    cnt = np.bincount(ir, minlength=len(pts))
    return int((cnt % 2 == 1).sum())


def save_groups(groups, log=log):
    d = os.path.join(WORK, "pip_groups")
    os.makedirs(d, exist_ok=True)
    for k, g in groups.items():
        g.export(os.path.join(d, k + ".stl"))
    log("  groups saved to work/pip_groups/")


def diff(a, cutters):
    cutters = [c for c in cutters if c is not None]
    if not cutters:
        return a
    return trimesh.boolean.difference([a] + cutters, engine="manifold")


def inter_vol(a, b):
    try:
        x = trimesh.boolean.intersection([a, b], engine="manifold")
        cs = x.split(only_watertight=False)
        return float(sum(c.volume for c in cs if c.volume > 0)), x
    except Exception as e:
        return float("nan"), None


def comps_positive(m):
    cs = [c for c in m.split(only_watertight=False) if c.is_watertight and c.volume > 1e-4]
    return sorted(cs, key=lambda c: -c.volume)


def closest_pairs(src, dst, n=3, max_d=2.5, min_sep=3.0, src_mask=None,
                  dst_mask=None, max_src=1800, max_dst=90000, seed=1, min_d=0.0):
    """Pick up to n well-separated vertex pairs from src to dst (closest first).

    Pairs closer than ``min_d`` are skipped: a weld bridge placed on a near-touching
    surface patch (gap < 1 mm) would graze the part face instead of crossing it.
    """
    rng = np.random.default_rng(seed)
    Vs = np.asarray(src.vertices)
    Vd = np.asarray(dst.vertices)
    if src_mask is not None:
        Vs = Vs[src_mask]
    if dst_mask is not None:
        Vd = Vd[dst_mask]
    if len(Vs) == 0 or len(Vd) == 0:
        return []
    if len(Vs) > max_src:
        Vs = Vs[rng.choice(len(Vs), max_src, replace=False)]
    if len(Vd) > max_dst:
        Vd = Vd[rng.choice(len(Vd), max_dst, replace=False)]
    tree = cKDTree(Vd)
    d, idx = tree.query(Vs)
    order = np.argsort(d)
    picked = []
    for k in order:
        if d[k] > max_d:
            break
        if d[k] < min_d:
            continue
        p, q = Vs[k], Vd[idx[k]]
        if all(np.linalg.norm(p - a) > min_sep for a, _ in picked):
            picked.append((p, q))
            if len(picked) >= n:
                break
    return picked


def add_bridges(pairs, width=WELD_W, embed=WELD_EMBED):
    return [b for b in (bridge(p, q, width, embed) for p, q in pairs) if b is not None]


# ---------------------------------------------------------------------------
# part loading in vehicle coordinates
# ---------------------------------------------------------------------------
def load_parts():
    P = {}
    # vehicle-coordinate STLs
    # Pass 12: body + hood come from the public 2016 Camaro SS reference shell
    # (FGMEMBERS/CamaroSS16, GPL-3.0). Glass, lamps, grille and trim are part of the shell.
    for rel, key in (("01_body_shell/body_shell.stl", "body"),
                     ("01_body_shell/hood.stl", "hood"),
                     ("04_chassis_drivetrain/chassis_pan.stl", "pan"),
                     ("04_chassis_drivetrain/motor_cradle.stl", "cradle"),
                     ("_archive_pass11/06_hood_hinges_latch/hood_latch_posts.stl", "latchposts")):
        P[key] = load(rel)
    for f in sorted(os.listdir(os.path.join(STL, "03_engine_bay"))):
        if f.endswith(".stl"):
            P[f[:-4]] = load("03_engine_bay/" + f)
    # drivetrain parts exported upright for printing -> rotate back to vehicle frame
    P["front_axle"] = moved(load("04_chassis_drivetrain/front_axle.stl"), rot("x", -90))
    P["rear_axle"] = moved(load("04_chassis_drivetrain/rear_axle.stl"), rot("x", -90))
    P["crown"] = moved(load("04_chassis_drivetrain/crown_gear.stl"), rot("x", -90))
    P["driveshaft"] = moved(load("04_chassis_drivetrain/driveshaft.stl"), rot("y", -90))
    P["pinion"] = moved(load("04_chassis_drivetrain/drive_pinion.stl"), rot("y", -90))
    P["coupling"] = moved(load(f"04_chassis_drivetrain/motor_coupling_{COUPLING}.stl"), rot("y", -90))
    # wheels: STL local axis Z/outer face +Z -> four vehicle positions
    for front in (True, False):
        for left in (True, False):
            c = ("F" if front else "R") + ("L" if left else "R")
            kind = "front" if front else "rear"
            M = wheel_matrix(front, left)
            for nm, short in ((f"wheel_{kind}_tire.stl", "tire"),
                              (f"wheel_{kind}_rim.stl", "rim"),
                              (f"brake_rotor_{kind}.stl", "rotor")):
                P[f"{c}_{short}"] = moved(load("05_wheels/" + nm), M)
    # Pass 12: clip the inner mechanical parts to the new shell and clear the hood by 0.35 mm.
    # The shell wall is thin, so a part cut exactly at the wall would leave coplanar caps
    # on the wall (not watertight after an STL reload).  Clip against copies of the body
    # scaled slightly inward about points inside the cavity: every wall then sits 0.3-0.5
    # mm outside the cut, the part ends short of the wall, and connect_static welds it.
    T = np.eye(4); T[2, 3] = -0.35
    clip_copies = [scaled_copy(P["body"], s, c) for s, c in (
        ((0.990, 0.970, 0.970), (110.0, 0.0, 4.0)),
        ((0.990, 0.970, 0.985), (110.0, 0.0, 42.0)),
        ((0.992, 0.975, 0.985), (15.0, 0.0, 25.0)),
        ((0.990, 0.955, 0.985), (110.0, 75.0, 25.0)),
        ((0.990, 0.955, 0.985), (110.0, -75.0, 25.0)))]
    P["clip_blockers"] = [P["hood"], moved(P["hood"], T)]
    blockers = clip_copies + P["clip_blockers"]
    # Pass 12: the small engine-bay detail set (airbox, radiator shroud, battery ...) does not
    # fit the new nose; its largest remaining piece grazed the nose skin, so it is left out.
    P.pop("engine_bay_details", None)
    # Relief cut for the pan tail tongue: the FG rear floor slopes up through the old tongue,
    # so cut the tongue off at X = 196.5 (hidden inside the shell, >= 1 mm clear of the floor).
    relief = {"pan": [boxm(196.5, 216.0, -20.0, 20.0, 0.0, 11.0)]}
    for k in ("pan", "cradle", "latchposts", "engine_block", "engine_mounts", "engine_heads",
              "engine_intake", "engine_accessory_drive", "engine_serpentine_belt",
              "engine_headers_exhaust"):
        m = P[k]
        c = trimesh.boolean.difference([m] + relief.get(k, []) + blockers, engine="manifold")
        cs = [x for x in c.split(only_watertight=False) if x.is_watertight and x.volume > 1e-3]
        if not cs:
            log(f"  clip {k}: EMPTY -> keep original"); continue
        cs.sort(key=lambda x: -x.volume)
        if len(cs) > 1 or abs(cs[0].volume - m.volume) > 0.01:
            log(f"  clip {k}: {len(cs)} comps, kept {cs[0].volume:.1f} (was {m.volume:.1f})")
        P[k] = cs[0]
    return P


# ---------------------------------------------------------------------------
# static structure
# ---------------------------------------------------------------------------
def build_new_hinges(P):
    """Print-in-place hood hinge for the Pass 12 reference shell.

    Pivot at the cowl (X=68.80, Z=38.20) at |Y| = 22.0 mm: each hood arm has a pad fused
    into the hood wall, a web bar and a barrel; the pin is fused to the barrel and runs in
    the cowl lug bores (0.20 mm radial clearance, capture heads 0.10 mm end gaps).  A cowl
    channel and head pockets keep the cowl clear over the full 52 deg swing.
    """
    static_parts, hood_parts = [], []
    slot_cutters = []
    for sgn in (1, -1):
        yh = sgn * HINGE_Y
        # cowl channel for the barrel / arm web swing
        slot_cutters.append(boxm(66.00, 71.40, yh - 0.95, yh + 0.95, 36.00, 40.60))
        # pockets around the capture heads
        slot_cutters.append(boxm(67.20, 70.40, yh + 2.02, yh +2.68, 35.90, 40.00))
        slot_cutters.append(boxm(67.20, 70.40, yh - 2.68, yh - 2.02, 35.90, 40.00))
        # pin bore through the cowl: the pin must not run in body material (0.20 mm radial clearance)
        slot_cutters.append(cyl_y_mesh(HINGE_X, HINGE_Z, 1.25, yh - 2.75, yh + 2.75))
        # static: two lug pedestals with bore r = 1.25 (0.20 mm radial clearance on the pin)
        for (ya, yb) in ((yh - 2.00, yh - 0.92), (yh + 0.92, yh + 2.00)):
            lug = cyl_y_mesh(HINGE_X, HINGE_Z, 1.75, ya, yb)
            ped = boxm(67.20, 68.80, ya, yb, 36.40, HINGE_Z)
            piece = union([lug, ped])
            piece = diff(piece, [cyl_y_mesh(HINGE_X, HINGE_Z, 1.25, ya - 0.6, yb + 0.6)])
            static_parts.append(piece)
        # moving: hood pad (inside the hood wall) + web + barrel
        pad = boxm(63.30, 65.10, yh - 0.60, yh + 0.60, 36.20, 37.50)
        barrel = cyl_y_mesh(HINGE_X, HINGE_Z, 1.70, yh - 0.65, yh + 0.65)
        barrel = diff(barrel, [cyl_y_mesh(HINGE_X, HINGE_Z, 0.95, yh - 1.0, yh + 1.0)])
        web = bridge([64.20, yh, 36.85], [HINGE_X, yh, HINGE_Z], width=1.20, embed=0.0)
        pin = cyl_y_mesh(HINGE_X, HINGE_Z, 1.05, yh - 2.20, yh + 2.20)
        head_in = cyl_y_mesh(HINGE_X, HINGE_Z, 1.40, yh - 2.60, yh - 2.10)
        head_out = cyl_y_mesh(HINGE_X, HINGE_Z, 1.40, yh + 2.10, yh + 2.60)
        arm = union([pad, barrel, web, pin, head_in, head_out])
        hood_parts.append(arm)
    P["body"] = diff(P["body"], slot_cutters)
    P["new_hinge_bases"] = static_parts
    P["new_hinge_arms"] = hood_parts
    P["hinge_cutters"] = slot_cutters
    return P


def static_keys(P):
    keys = ["body", "pan", "cradle", "latchposts"]
    keys += ["new_hinge_bases"]
    keys += ["engine_block", "engine_mounts", "engine_heads", "engine_intake",
             "engine_accessory_drive", "engine_serpentine_belt",
             "engine_headers_exhaust"]
    return [k for k in keys if k in P]


def connect_static(U, protect=(), log=log):
    """Add weld bridges so every static part is connected to the main body.

    Bridges are clipped by ``protect`` (the closed hood and its 0.35 mm clearance copy)
    so no weld bridge can stick up into the hood.
    """
    U = union([c for c in comps_positive(U)])
    total_bridges = 0
    for it in range(6):
        cs = comps_positive(U)
        main, floaters = cs[0], cs[1:]
        tiny = [f for f in floaters if f.volume < 5.0]
        if tiny:
            floaters = [f for f in floaters if f.volume >= 5.0]
            log(f"  static pass {it}: main {main.volume:.0f} mm3, drop {len(tiny)} tiny floater(s) "
                f"{sum(f.volume for f in tiny):.1f} mm3, keep {len(floaters)} floaters")
        else:
            log(f"  static pass {it}: main {main.volume:.0f} mm3, floaters {len(floaters)}")
        if not floaters:
            U = main
            break
        progress = 0
        for k, f in enumerate(floaters):
            fb = f.bounds
            dst_mask = None
            if fb[0][0] > 10 and fb[1][0] < 80 and fb[0][2] > 9.0 and fb[1][2] < 40:
                # engine / engine-bay floaters: weld to the pan / engine / aprons below the hood
                dst_mask = main.vertices[:, 2] < 35.2
            pairs = closest_pairs(f, main, n=3, max_d=2.5, min_sep=3.0, seed=10 + k,
                                  dst_mask=dst_mask, min_d=0.9)
            if not pairs:
                # long post down to the nearest static surface below the floater
                fb2 = f.bounds
                src_mask = f.vertices[:, 2] < fb2[0][2] + 1.5
                dst_mask2 = main.vertices[:, 2] < fb2[0][2]
                pairs = closest_pairs(f, main, n=2, max_d=30.0, min_sep=4.0,
                                      src_mask=src_mask, dst_mask=dst_mask2, seed=31 + k,
                                      min_d=0.9)
                log(f"    floater vol {f.volume:.1f} bbox {np.round(fb2,1).tolist()}: {len(pairs)} downward posts")
            bs = add_bridges(pairs, width=1.0, embed=0.4)
            if bs and protect:
                bs = [x for x in (diff(b, protect) for b in bs)
                      if x is not None and len(x.faces) and x.volume > 1e-4]
            if not bs:
                continue
            U2 = union([main, f] + bs)
            cs2 = comps_positive(U2)
            if cs2 and len(cs2) == 1 and cs2[0].volume >= main.volume + f.volume * 0.5:
                main = cs2[0]
                U = main
                total_bridges += len(bs)
                progress += 1
            else:
                log(f"    WARN bridge failed for floater vol {f.volume:.1f} (comps {len(cs2) if cs2 else 0})")
        U = union(comps_positive(U)) if len(comps_positive(U)) > 1 else comps_positive(U)[0]
        if progress == 0:
            log("    WARN no progress in static bridging")
            break
    cs = comps_positive(U)
    U = cs[0]
    for c in cs[1:]:
        U = union([U, c])
    # bridges must never stand proud of the 89.2 mm body width (y = +/-44.6) over the fender badges
    U = diff(U, [boxm(-5, 230, 43.95, 60, -5, 80), boxm(-5, 230, -60, -43.95, -5, 80),
                 boxm(-10, 0.0, -60, 60, -5, 80), boxm(220.0005, 235.0, -60, 60, -5, 80)])
    log(f"  static connected with {total_bridges} weld bridges")
    return U


def build_static(P, log=log):
    t = time.time()
    keys = static_keys(P)
    ms = []
    for k in keys:
        v = P[k]
        ms.extend(v if isinstance(v, (list, tuple)) else [v])
    U = union(ms)
    log(f"  raw static union {len(keys)} parts -> {len(U.faces)} faces, {len(comps_positive(U))} positive comps, {time.time()-t:.1f}s")
    # Pass 13: carve the electronics rooms (interior fins), fuse the hatch frame pad, bay floor
    # plate and ESP32 shelf + legs, then cut the door opening / motor tunnel with the rest.
    rooms, shafts, trim = hatch_cutters()
    U = diff(U, rooms)
    pad, plate, shelf, legs = hatch_additions()
    U = union([U, pad, plate, shelf] + legs)
    log(f"  hatch + compartment additions -> {len(U.faces)} faces, {time.time()-t:.1f}s")
    cutters = [boxm(*MOTOR_TUNNEL)] + shafts + trim
    for sgn in (1, -1):
        cutters.append(boxm(16.0, 21.0, sgn * 16.8, sgn * 22.2, LATCH_TRIM_Z, 36.0))
    # front axle clearance tunnel through the static engine sump (0.35 mm radial clearance)
    cutters.append(cyl_y_mesh(FRONT_AXLE_X, TIRE_R_FRONT, 1.65, -13.0, 13.0))
    # pass 12: clear the axle shafts through the reference-shell wheel wells
    cutters.append(cyl_y_mesh(FRONT_AXLE_X, TIRE_R_FRONT, 2.20, -36.0, 36.0))
    cutters.append(cyl_y_mesh(REAR_AXLE_X, TIRE_R_REAR, 2.20, -36.0, 36.0))
    # wheel sweep clearance around all four tyres (+0.32 mm) so static parts (strut towers)
    # stay clear of the rolling wheels
    for sgn in (1, -1):
        cutters.append(cyl_y_mesh(FRONT_AXLE_X, TIRE_R_FRONT, TIRE_R_FRONT + 0.55, sgn * 30.10, sgn * 47.0))
        cutters.append(cyl_y_mesh(REAR_AXLE_X, TIRE_R_REAR, TIRE_R_REAR + 0.55, sgn * 28.90, sgn * 47.0))
    U = diff(U, cutters)
    log(f"  relief cuts (motor tunnel, hatch opening, latch posts, axle tunnel, wheel sweeps) -> {len(comps_positive(U))} positive comps")
    protect = list(P.get("clip_blockers", [])) + rooms + shafts + trim + [boxm(*MOTOR_TUNNEL)]
    U = connect_static(U, protect=protect, log=log)
    # re-cut the cowl hinge channels after bridging: removes bridge material from the hinge sweep zone
    U = diff(U, P.get("hinge_cutters", []))
    assert U.is_watertight, "static union is not watertight"
    log(f"  static done {time.time()-t:.1f}s  vol {U.volume:.0f} mm3  faces {len(U.faces)}")
    return U


# ---------------------------------------------------------------------------
# moving groups
# ---------------------------------------------------------------------------
def fuse_to_main(meshes, bridges=(), log=log, name=""):
    G = union(list(meshes) + list(bridges))
    cs = comps_positive(G)
    G = cs[0]
    for c in cs[1:]:
        G = union([G, c])
    assert G.is_watertight, f"{name} not watertight"
    log(f"  {name}: vol {G.volume:.0f} mm3 faces {len(G.faces)} comps {len(comps_positive(G))}")
    return G


def build_hood_group(P, log=log):
    G = fuse_to_main([P["hood"]] + list(P["new_hinge_arms"]), log=log, name="hood group")
    return G


def build_rear_axle_group(P, log=log):
    # crown hub floats on the axle with a 0.15 mm designed clearance: weld it inside the hub bore
    pairs = closest_pairs(P["crown"], P["rear_axle"], n=4, max_d=0.8, min_sep=2.0, seed=11)
    bs = add_bridges(pairs, width=0.9, embed=0.30)
    log(f"  crown -> rear axle weld bridges: {len(pairs)}")
    return fuse_to_main([P["rear_axle"], P["crown"]], bridges=bs, log=log, name="rear axle + crown")


def build_driveshaft_group(P, log=log):
    pairs = closest_pairs(P["pinion"], P["driveshaft"], n=3, max_d=0.8, min_sep=2.0, seed=13)
    bs = add_bridges(pairs, width=0.9, embed=0.30)
    log(f"  pinion -> driveshaft weld bridges: {len(pairs)}")
    # coupling already overlaps the shaft tip slightly (0.35 mm3) and is fused by the union
    return fuse_to_main([P["driveshaft"], P["pinion"], P["coupling"]], bridges=bs,
                        log=log, name="driveshaft + pinion + coupling")


def build_wheel_group(P, corner, log=log):
    tire, rim, rotor = P[f"{corner}_tire"], P[f"{corner}_rim"], P[f"{corner}_rotor"]
    pairs = closest_pairs(rotor, rim, n=4, max_d=0.8, min_sep=4.0, seed=17)
    bs = add_bridges(pairs, width=0.8, embed=0.28)
    log(f"  {corner} rotor -> rim weld bridges: {len(pairs)}")
    return fuse_to_main([tire, rim, rotor], bridges=bs, log=log, name=f"wheel {corner}")


# ---------------------------------------------------------------------------
# checks and export
# ---------------------------------------------------------------------------
def group_bounds(groups):
    lo = np.min([g.bounds[0] for g in groups], axis=0)
    hi = np.max([g.bounds[1] for g in groups], axis=0)
    return lo, hi


def overlap_matrix(groups):
    names = list(groups)
    out = {}
    worst = 0.0
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            v, _ = inter_vol(groups[a], groups[b])
            out[f"{a} x {b}"] = round(v, 4) if v == v else None
            if v == v:
                worst = max(worst, v)
    return out, worst


def hood_sweep_check(hood, static):
    res = {}
    for deg in (0.0, 10.0, 20.0, 30.0, 40.0, 52.0):
        H = moved(hood, open_matrix(deg))
        v, _ = inter_vol(H, static)
        res[f"{deg:.0f}deg"] = round(v, 4) if v == v else None
    return res


def main():
    t0 = time.time()
    os.makedirs(OUT, exist_ok=True)
    P = load_parts()
    log(f"loaded {len(P)} part meshes")
    P = build_new_hinges(P)
    static = build_static(P)
    hood = build_hood_group(P)
    wheels = {}
    for c in ("FL", "FR", "RL", "RR"):
        wheels[c] = build_wheel_group(P, c)
    front_axle = fuse_to_main([P["front_axle"]], log=log, name="front axle")
    rear_axle = build_rear_axle_group(P)
    driveshaft = build_driveshaft_group(P)

    groups = {"static": static, "hood": hood, "front_axle": front_axle,
              "rear_axle_crown": rear_axle, "driveshaft_pinion_coupling": driveshaft}
    groups.update({f"wheel_{c}": wheels[c] for c in wheels})

    save_groups(groups)
    log("checking moving-group overlaps ...")
    ov, worst = overlap_matrix(groups)
    sweep = hood_sweep_check(hood, static)
    log("  worst pairwise overlap:", round(worst, 4), "mm3")
    log("  hood sweep:", sweep)

    # gear mesh clearance estimate (vertex-to-vertex, both directions)
    crown, pinion = P["crown"], P["pinion"]
    d1 = cKDTree(pinion.vertices).query(crown.vertices)[0].min()
    d2 = cKDTree(crown.vertices).query(pinion.vertices)[0].min()
    gear_gap = float(min(d1, d2))

    # ---- Pass 14: enlarged pass-through hatch, compartment, cover and motion checks ----
    cover = build_hatch_cover()
    cover_path = os.path.join(OUT, "electronics_hatch_cover.stl")
    cover.export(cover_path)
    log(f"wrote {os.path.relpath(cover_path, ROOT)}  vol {cover.volume:.0f} mm3 faces {len(cover.faces)}")
    cov_ov, _ = inter_vol(cover, static)
    # final stored poses: ESP32-DevKitC V4 on the shelf; 9 V PP3 on edge on the bay floor
    esp32 = boxm(*ESP32_FINAL_BOX)
    bat9v = boxm(*BAT_FINAL_BOX)
    esp_ov, _ = inter_vol(esp32, static)
    bat_ov, _ = inter_vol(bat9v, static)
    esp_cov_ov, _ = inter_vol(esp32, cover)
    bat_cov_ov, _ = inter_vol(bat9v, cover)
    # swept motion envelopes of both full-size parts against every solid group (cover removed)
    swept = pass_through_volumes()
    path_ov = {}
    for nm, vol in swept.items():
        hits = {}
        worst_v = 0.0
        for gname, g in groups.items():
            if np.any(vol.bounds[1] < g.bounds[0]) or np.any(vol.bounds[0] > g.bounds[1]):
                continue
            v, _ = inter_vol(vol, g)
            assert v == v, f"swept volume check failed for {nm} x {gname}"
            if v > 1e-4:
                hits[gname] = round(v, 4)
                worst_v = max(worst_v, v)
        path_ov[nm] = dict(worst_overlap_mm3=round(worst_v, 4), overlaps=hits,
                           bounds_min=[round(float(x), 2) for x in vol.bounds[0]],
                           bounds_max=[round(float(x), 2) for x in vol.bounds[1]])
    # motor tunnel: no static below the tunnel top inside the tunnel footprint
    tr = np.array([[x, y, 0.30] for x in np.linspace(MOTOR_TUNNEL[0] + 0.3, MOTOR_TUNNEL[1] - 0.3, 20)
                   for y in np.linspace(MOTOR_TUNNEL[2] + 0.3, MOTOR_TUNNEL[3] - 0.3, 8)])
    loc, ir, _ = static.ray.intersects_location(tr, np.tile([0.0, 0.0, 1.0], (len(tr), 1)), multiple_hits=True)
    tun_block = int(sum(1 for p in loc if p[2] < MOTOR_TUNNEL[5] - 0.05))
    # N20 reference envelope: insertion path poses (surface samples inside the static)
    ref = trimesh.load(os.path.join(STL, "00_reference_not_printed",
                                    "N20_motor_REFERENCE_NOT_PRINTED.stl"), force="mesh", process=True)
    pts = np.array(ref.sample(1500), float)
    n20_inside = {}
    for k, dx in (("installed", 0.0), ("slide_4", -1.0), ("slide_3", -3.0),
                  ("slide_2", -5.0), ("start", -7.0)):
        n20_inside[k] = inside_count(static, pts + np.array([dx, 0.0, 0.0]))
    log("  hatch/compartment checks: cover-static %.4f mm3, ESP32 stored %.4f, 9V stored %.4f, "
        "cover x ESP32 %.4f, cover x 9V %.4f, tunnel blocked rays %d" % (
            cov_ov, esp_ov, bat_ov, esp_cov_ov, bat_cov_ov, tun_block))
    for nm, r in path_ov.items():
        log("    swept %-16s overlap %.4f mm3 %s" % (nm, r["worst_overlap_mm3"], r["overlaps"]))

    # assembled closed + hood-open variants
    for variant, M in (("camaro_ss_2016_print_in_place", np.eye(4)),
                       ("camaro_ss_2016_print_in_place_hood_open", open_matrix())):
        parts = []
        for name, g in groups.items():
            parts.append(moved(g, M) if name == "hood" else g)
        allm = trimesh.util.concatenate(parts)
        lo, hi = group_bounds(parts)
        path = os.path.join(OUT, variant + ".stl")
        allm.export(path)
        size = [round(float(hi[i] - lo[i]), 2) for i in range(3)]
        log(f"wrote {os.path.relpath(path, ROOT)}  bounds min {np.round(lo,2).tolist()} max {np.round(hi,2).tolist()}  size {size}")
        bd = dict(min=[round(float(x), 3) for x in lo], max=[round(float(x), 3) for x in hi],
                  length=round(float(hi[0] - lo[0]), 2), width=round(float(hi[1] - lo[1]), 2),
                  height=round(float(hi[2] - lo[2]), 2))
        if variant.endswith("in_place"):
            closed_bounds = bd
            closed_mesh = allm
        else:
            open_bounds = bd

    # final STL re-import check
    re = trimesh.load(os.path.join(OUT, "camaro_ss_2016_print_in_place.stl"), force="mesh", process=True)
    re_comps = re.split(only_watertight=False)
    re_pos = [c for c in re_comps if c.volume > 1e-4]
    re_neg = [c for c in re_comps if c.volume < -1e-4]
    log(f"re-import closed STL: watertight {re.is_watertight} comps {len(re_comps)} (+{len(re_pos)} / {len(re_neg)}) faces {len(re.faces)}")

    total_vol = float(sum(g.volume for g in groups.values()))
    stl_sizes = {f: os.path.getsize(os.path.join(OUT, f)) for f in sorted(os.listdir(OUT)) if f.endswith(".stl")}
    metrics = dict(
        closed_bounds=closed_bounds,
        hood_open_bounds=open_bounds,
        coupling_variant=COUPLING,
        total_solid_volume_mm3=round(total_vol, 1),
        solid_pla_mass_estimate_g=round(total_vol / 1000.0 * 1.24, 1),
        stl_sizes_bytes=stl_sizes,
        groups={k: dict(volume_mm3=round(float(g.volume), 2), faces=int(len(g.faces)),
                        bounds_min=[round(float(x), 3) for x in g.bounds[0]],
                        bounds_max=[round(float(x), 3) for x in g.bounds[1]])
                for k, g in groups.items()},
        group_count=len(groups),
        pairwise_overlap_mm3=ov,
        worst_pairwise_overlap_mm3=round(worst, 4),
        hood_sweep_overlap_mm3=sweep,
        crown_pinion_min_vertex_gap_mm=round(gear_gap, 3),
        crown_pinion_min_distance_brep_mm=0.349,   # OCCT BRepExtrema, crown_gear / drive_pinion BREPs, phase 0

        stl_reimport=dict(watertight=bool(re.is_watertight), components=len(re_comps),
                          positive_components=len(re_pos), cavity_shells=len(re_neg), faces=int(len(re.faces))),
        clearances_mm=dict(wheel_hub_axle_radial=0.20, axle_pan_bearing_radial=0.20,
                           driveshaft_bearing_radial=0.20, crown_hub_axle_flat=0.15,
                           pinion_hub_shaft_flat=0.12, hinge_pin_lug_radial=0.20,
                           hinge_capture_head_axial_each_side=0.10, hood_to_body_gap=0.24,
                           hinge_arm_to_base_pad=HINGE_PAD_CLEAR, latch_boss_to_post=0.55,
                           wheel_to_arch_front=0.55, wheel_to_arch_rear=0.55,
                           front_axle_sump_tunnel_radial=0.35, wheel_sweep_relief=0.32,
                           crown_pinion_min_tooth_gap=0.349),
        hatch_compartment=dict(
            door_opening_mm=[round(HATCH_OPEN[1] - HATCH_OPEN[0], 2), round(HATCH_OPEN[3] - HATCH_OPEN[2], 2)],
            door_opening_x=list(HATCH_OPEN[:2]), door_opening_y=list(HATCH_OPEN[2:]),
            frame_pad_bounds=dict(min=[HATCH_PAD[0], HATCH_PAD[2], HATCH_PAD[4]],
                                  max=[HATCH_PAD[1], HATCH_PAD[3], HATCH_PAD[5]]),
            cover_stl="print_in_place/electronics_hatch_cover.stl",
            cover_volume_mm3=round(float(cover.volume), 1),
            cover_faces=int(len(cover.faces)),
            cover_bounds_mm=dict(min=[round(float(v), 2) for v in cover.bounds[0]],
                                 max=[round(float(v), 2) for v in cover.bounds[1]]),
            cover_watertight=bool(cover.is_watertight),
            cover_static_overlap_mm3=round(cov_ov, 4),
            esp32_tray=dict(x=list(SHELF[:2]), y=list(SHELF[2:4]), shelf_z=list(SHELF[4:6]),
                            room=dict(x=list(TRAY_CUT[:2]), y=list(TRAY_CUT[2:4]), z=list(TRAY_CUT[4:6])),
                            fit_box_mm=[54.4, 27.9, 11.0], fit_box_overlap_mm3=round(esp_ov, 4),
                            fit_box_cover_overlap_mm3=round(esp_cov_ov, 4)),
            battery_bay=dict(x=[BAY_CUTS[0][0], BAY_CUTS[0][1]], y=[BAY_CUTS[0][2], BAY_CUTS[0][3]],
                             floor_z=BAY_FLOOR_Z, roof_z=BAY_CUTS[0][5],
                             fit_9v_on_edge_mm=[17.5, 48.5, 26.5],
                             fit_9v_overlap_mm3=round(bat_ov, 4),
                             fit_9v_cover_overlap_mm3=round(bat_cov_ov, 4)),
            pass_through=dict(
                esp32_motion=["raise upright through hatch (11 mm thick, 27.9 mm tall, 54.4 mm along Y)",
                              "turn 90 deg about Y in the bay (swept envelope X 178.15-208.15, Z 8.30-38.30)",
                              "lift flat to shelf height (bottom Z 26.90)",
                              "slide flat onto the shelf (X 132.0-159.9)"],
                battery_motion=["raise upright through hatch (17.5 mm thick, 26.5 mm tall, 48.5 mm along Y)",
                                "sit on the bay floor Z 8.0"],
                swept_volumes=path_ov,
                worst_swept_overlap_mm3=round(max(r["worst_overlap_mm3"] for r in path_ov.values()), 4),
                snap_arm=dict(thickness_mm=HATCH_ARM_T, width_mm=7.0,
                              flex_length_mm=round(HATCH_ARM_TOP_Z - (HATCH_COVER_PLATE[5] - 0.10), 2),
                              deflection_mm=0.9),
            ),
            motor_tunnel=dict(bounds=list(MOTOR_TUNNEL), tun_blocked_rays_below_top=tun_block,
                              n20_ref_inside_points=n20_inside),
        ),
        notes=["Single STL, 9 separate bodies in assembled position, one print job.",
               "Pass 14: underside hatch opening enlarged to 22.0 x 56.0 mm (X 186.0-208.0, Y +-28.0); the full-size ESP32-DevKitC V4 (54.4 x 27.9 x 11.0) and 9 V PP3 (17.5 x 48.5 x 26.5) pass upright through the hatch and reach the shelf/bay by collision-free swept paths in CAD; separately printed snap-in hatch cover (print_in_place/electronics_hatch_cover.stl).",
               "Pass 12 body + hood: outer shape rebuilt from the public 2016 Camaro SS reference model FGMEMBERS/CamaroSS16 (GPL-3.0). Glass, lamps, grille and trim are part of the shell.",
               "No physical print or physical test has been made.",
               "Calipers are omitted from the print-in-place model (cosmetic trim).",
               "3 mm coupling is fused to the driveshaft; rebuild with PIP_COUPLING=2mm or 4mm for other motor shafts."],
        build_seconds=round(time.time() - t0, 1),
    )
    os.makedirs(DOCS, exist_ok=True)
    with open(os.path.join(DOCS, "PRINT_IN_PLACE_METRICS.json"), "w") as f:
        json.dump(metrics, f, indent=1)
    log(f"PIP DONE {time.time()-t0:.1f}s")


if __name__ == "__main__":
    main()
