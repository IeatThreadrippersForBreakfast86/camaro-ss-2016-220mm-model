"""Pass 12 cuts in trimesh/manifold: wheel arches + hood cut-out."""
import numpy as np, trimesh, os
from shapely.geometry import Polygon
OUT = "work/fg/out"
S = 1.012
P_HALF = [(66.5, 0.0), (66.5, 33.0), (58.0, 33.3), (48.0, 33.2), (38.0, 32.4),
          (28.0, 31.2), (19.0, 30.2), (13.5, 28.6), (11.0, 24.0), (9.2, 16.0),
          (8.5, 8.0), (8.3, 0.0)]
poly = P_HALF + [(x, -y) for x, y in reversed(P_HALF) if y > 0]
FA_X, RA_X = 42.0, 171.3
Z_F, Z_R = 16.12, 16.03
R_F, R_R = 16.12 + 0.55, 16.03 + 0.55

def rot(axis, deg):
    import math
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    if axis == "x":
        return np.array([[1,0,0,0],[0,c,-s,0],[0,s,c,0],[0,0,0,1]], float)
    return np.eye(4)

def cyl(x, z, r, y0, y1, n=96):
    c = trimesh.creation.cylinder(radius=r, height=float(abs(y1 - y0)), sections=n)
    c.apply_transform(rot("x", 90))
    c.apply_translation([x, (y0 + y1) / 2, z])
    return c

def prism(poly2, scale=1.0, z0=30.0, z1=80.0):
    cx, cy = 37.0, 0.0
    p = Polygon([(cx + (x - cx) * scale, cy + (y - cy) * scale) for x, y in poly2])
    assert p.is_valid and p.area > 0
    m = trimesh.creation.extrude_polygon(p, height=z1 - z0)
    m.apply_translation([0, 0, z0])
    return m

def rep(tag, m):
    b = m.bounds
    print("%-10s f=%d wt=%s vol=%.0f bounds %s %s" % (tag, len(m.faces), m.is_watertight, m.volume,
          np.round(b[0], 2).tolist(), np.round(b[1], 2).tolist()), flush=True)

def clean(m, minvol=0.5):
    cs = [c for c in m.split(only_watertight=False) if c.volume > minvol]
    cs.sort(key=lambda c: -c.volume)
    for c in cs[1:]:
        print("   drop fragment vol %.2f" % c.volume)
    return cs[0] if len(cs) == 1 else trimesh.util.concatenate(cs)

sh = trimesh.load(os.path.join(OUT, "shell_dec.stl"), force="mesh", process=True)
sh.apply_transform(rot("x", -90))
rep("shell", sh)
if not sh.is_watertight:
    print("NOT WATERTIGHT: euler", sh.euler_number, "bodies", len(sh.facets)); raise SystemExit(1)
cutters = [cyl(FA_X, Z_F, R_F, 29.0, 58.0), cyl(FA_X, Z_F, R_F, -58.0, -29.0),
           cyl(RA_X, Z_R, R_R, 28.0, 58.0), cyl(RA_X, Z_R, R_R, -58.0, -28.0)]
arch = trimesh.boolean.difference([sh] + cutters, engine="manifold")
arch = clean(arch); rep("arch", arch)
floor = trimesh.creation.box(extents=[240.0, 120.0, 10.0]); floor.apply_translation([110.0, 0.0, 0.15 - 5.0])
arch = trimesh.boolean.difference([arch, floor], engine="manifold"); arch = clean(arch); rep("arch", arch)
# hood cut 0.6 mm above the body cut (z = 30.0) so the two flat cut faces never touch
P = prism(poly, z0=30.6); Pb = prism(poly, scale=S)
hood = trimesh.boolean.intersection([arch, P], engine="manifold")
hood = clean(hood, 0.2); rep("hood", hood)
body = trimesh.boolean.difference([arch, Pb], engine="manifold")
body = clean(body); rep("body", body)
body.export(os.path.join(OUT, "body.stl")); hood.export(os.path.join(OUT, "hood.stl"))
arch.export(os.path.join(OUT, "shell_arch.stl"))
print("DONE")
