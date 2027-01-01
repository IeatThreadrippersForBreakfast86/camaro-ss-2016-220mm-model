# Pass 13 previews: motor tunnel, snap-in hatch cover, electronics compartment.
# blender -b -P work/bl_pass13_views.py -- outdir closed.stl cutdir cover.stl n20.stl
import bpy, sys, os, math
from mathutils import Vector

args = sys.argv[sys.argv.index("--") + 1:]
outdir, closed, cutdir, cover_stl, n20_stl = args[:5]
os.makedirs(outdir, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = 24; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = 960, 600


def mat(name, col, rough=0.45):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = col; b.inputs["Roughness"].default_value = rough
    return m


COL = {
    "body": (0.62, 0.63, 0.65, 1),
    "cover": (0.86, 0.16, 0.10, 1),
    "motor": (1.0, 0.55, 0.05, 1),
    "shaft": (1.0, 0.33, 0.04, 1),
    "axle": (0.10, 0.35, 0.90, 1),
    "faxle": (0.10, 0.70, 0.30, 1),
    "wheel": (0.06, 0.06, 0.07, 1),
    "pcb": (0.08, 0.18, 0.10, 1),
    "chip": (0.75, 0.77, 0.80, 1),
    "batt": (0.10, 0.30, 0.85, 0.9),
}
M = {k: mat(k, c) for k, c in COL.items()}


def imp(path, key, smooth=True):
    before = set(sc.objects)
    bpy.ops.wm.stl_import(filepath=path)
    for o in [o for o in sc.objects if o not in before]:
        o.data.materials.clear(); o.data.materials.append(M[key])
        if smooth:
            o.data.polygons.foreach_set("use_smooth", [True] * len(o.data.polygons))


w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.62, 0.64, 0.68, 1.0)
w.node_tree.nodes["Background"].inputs[1].default_value = 0.9


def sun(rot, energy):
    l = bpy.data.lights.new("sun", "SUN"); l.energy = energy; l.angle = math.radians(8)
    o = bpy.data.objects.new("sun", l); sc.collection.objects.link(o)
    o.rotation_euler = [math.radians(a) for a in rot]


sun((50, 0, 35), 3.5); sun((60, 0, -120), 1.2)
sun((165, 0, 30), 2.8); sun((195, 0, -110), 1.2)   # below lights
cam_d = bpy.data.cameras.new("cam")
cam = bpy.data.objects.new("cam", cam_d); sc.collection.objects.link(cam); sc.camera = cam


def shot(name, loc, target, lens=50):
    cam_d.lens = lens
    cam.location = Vector(loc)
    cam.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    sc.render.filepath = os.path.join(outdir, name + ".png")
    bpy.ops.render.render(write_still=True)
    print("rendered", name, flush=True)


def clear_all():
    for o in list(sc.objects):
        if o.type == "MESH":
            bpy.data.objects.remove(o, do_unlink=True)


# ---- scene 1: closed STL + hatch cover (red) + N20 motor reference (orange) ----
imp(closed, "body")
imp(cover_stl, "cover", smooth=False)
imp(n20_stl, "motor", smooth=False)
# car spans x 0..220, y -44..44, z 0..55; hatch at x 177..205, tunnel at x 85..122
shot("pass13_bottom", (110, -6, -330), (110, 0, 27.5), lens=50)
shot("pass13_bottom_rear34", (300, -165, -135), (170, 0, 12), lens=58)
shot("pass13_hatch_closed", (172, -55, -95), (190.8, 0, 6), lens=72)
shot("pass13_tunnel", (92, -95, -120), (102, 2, 11), lens=70)
clear_all()

# ---- scene 2: cutaway (left side cut at Y = -8) with ESP32 + 9 V battery mocks ----
imp(os.path.join(cutdir, "static_cut.stl"), "body")
for wname in ("wheel_FL", "wheel_RL"):
    imp(os.path.join(cutdir, wname + "_cut.stl"), "wheel")
imp(os.path.join(cutdir, "front_axle_cut.stl"), "faxle")
imp(os.path.join(cutdir, "rear_axle_cut.stl"), "axle")
imp(os.path.join(cutdir, "driveshaft.stl"), "shaft")
imp(os.path.join(cutdir, "esp32_mock.stl"), "pcb", smooth=False)
imp(os.path.join(cutdir, "battery_mock.stl"), "batt", smooth=False)
shot("pass13_cut_side", (105, -300, 100), (150, 8, 22), lens=50)
shot("pass13_cut_detail", (135, -200, 105), (170, 6, 24), lens=54)
shot("pass13_cut_rear34", (320, -150, 90), (160, 10, 22), lens=52)
shot("pass13_cut_compartment", (250, -160, 30), (190, 4, 24), lens=62)
clear_all()

# ---- scene 3: the separately printed hatch cover alone ----
imp(cover_stl, "cover", smooth=False)
shot("pass13_hatch_cover_top", (146, -125, 115), (190.8, 0, 4), lens=58)
shot("pass13_hatch_cover_bottom", (148, -110, -100), (190.8, 0, 3), lens=58)
print("ALL RENDERED")
