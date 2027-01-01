# Pass 14 previews: enlarged pass-through hatch, compartment, cover and insertion steps.
# blender -b -P work/bl_pass14_views.py -- outdir closed.stl cutdir cover.stl n20.stl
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
sun((165, 0, 30), 2.8); sun((195, 0, -110), 1.2)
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


def add_mock(name, key="pcb"):
    imp(os.path.join(cutdir, name + ".stl"), key, smooth=False)


# ---- scene 1: closed STL + hatch cover (red) + N20 motor reference (orange) ----
imp(closed, "body")
imp(cover_stl, "cover", smooth=False)
imp(n20_stl, "motor", smooth=False)
shot("pass14_bottom", (110, -6, -330), (110, 0, 27.5), lens=50)
shot("pass14_bottom_rear34", (325, -170, -140), (188, 0, 9), lens=58)
shot("pass14_hatch_closed", (162, -62, -95), (197, 0, 5), lens=62)
shot("pass14_tunnel", (92, -95, -120), (102, 2, 11), lens=70)
clear_all()

# ---- scene 2: cutaway (left side cut at Y = -8) ----
imp(os.path.join(cutdir, "static_cut.stl"), "body")
for wname in ("wheel_FL", "wheel_RL"):
    imp(os.path.join(cutdir, wname + "_cut.stl"), "wheel")
imp(os.path.join(cutdir, "front_axle_cut.stl"), "faxle")
imp(os.path.join(cutdir, "rear_axle_cut.stl"), "axle")
imp(os.path.join(cutdir, "driveshaft.stl"), "shaft")

# stored pose: ESP32 flat on the shelf, 9 V on the bay floor
add_mock("esp32_flat_final", "pcb")
add_mock("battery_final", "batt")
shot("pass14_cut_side", (105, -300, 100), (150, 8, 22), lens=50)
shot("pass14_cut_detail", (135, -200, 105), (170, 6, 24), lens=54)
shot("pass14_cut_rear34", (320, -150, 90), (160, 10, 22), lens=52)
shot("pass14_cut_compartment", (260, -170, 42), (192, 4, 24), lens=58)

def clear_mat(mname):
    for o in [o for o in list(sc.objects) if o.type == "MESH" and o.data.materials and o.data.materials[0].name == mname]:
        bpy.data.objects.remove(o, do_unlink=True)

# remove both stored mocks for the ESP32 insertion steps
clear_mat("pcb")
clear_mat("batt")
cam_ins = ((280, -175, 60), (192, 4, 20), 60)
clear_pcb = lambda: clear_mat("pcb")
clear_batt = lambda: clear_mat("batt")
add_mock("esp32_upright_entry", "pcb")
shot("pass14_insert_1", *cam_ins[:2], lens=cam_ins[2])
clear_pcb()
add_mock("esp32_upright_bay", "pcb")
shot("pass14_insert_2", *cam_ins[:2], lens=cam_ins[2])
clear_pcb()
add_mock("esp32_turn45", "pcb")
shot("pass14_insert_3", *cam_ins[:2], lens=cam_ins[2])
clear_pcb()
add_mock("esp32_flat_lift", "pcb")
shot("pass14_insert_4", *cam_ins[:2], lens=cam_ins[2])
clear_pcb()
# final stored pose with both parts for the last board step
add_mock("esp32_flat_final", "pcb")
add_mock("battery_final", "batt")
shot("pass14_insert_5", *cam_ins[:2], lens=cam_ins[2])
# battery insertion (ESP32 removed)
clear_pcb()
clear_batt()
add_mock("battery_low", "batt")
shot("pass14_battery_1", (275, -150, 42), (196, 2, 14), lens=64)
clear_batt()
add_mock("battery_final", "batt")
add_mock("esp32_flat_final", "pcb")
shot("pass14_battery_2", (280, -175, 60), (192, 4, 20), lens=60)
clear_all()

# ---- scene 3: the separately printed hatch cover alone ----
imp(cover_stl, "cover", smooth=False)
shot("pass14_hatch_cover_top", (160, -85, 95), (197, 0, 4), lens=62)
shot("pass14_hatch_cover_bottom", (155, -105, -110), (197, 0, 3), lens=58)
print("ALL RENDERED")
