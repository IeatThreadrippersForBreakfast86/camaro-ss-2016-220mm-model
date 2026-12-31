# Bottom + cutaway previews of the Pass 12 print-in-place model in Blender Cycles.
# blender -b -P work/bl_pip_views.py -- outdir closed.stl cutdir
import bpy, sys, os, math
from mathutils import Vector

args = sys.argv[sys.argv.index("--") + 1:]
outdir, closed, cutdir = args[0], args[1], args[2]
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
    "shaft": (1.0, 0.33, 0.04, 1),
    "axle": (0.10, 0.35, 0.90, 1),
    "faxle": (0.10, 0.70, 0.30, 1),
    "wheel": (0.06, 0.06, 0.07, 1),
}
M = {k: mat(k, c) for k, c in COL.items()}


def imp(path, key):
    before = set(sc.objects)
    bpy.ops.wm.stl_import(filepath=path)
    for o in [o for o in sc.objects if o not in before]:
        o.data.materials.clear(); o.data.materials.append(M[key])
        o.data.polygons.foreach_set("use_smooth", [True] * len(o.data.polygons))


w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.62, 0.64, 0.68, 1.0)
w.node_tree.nodes["Background"].inputs[1].default_value = 0.9


def sun(rot, energy):
    l = bpy.data.lights.new("sun", "SUN"); l.energy = energy; l.angle = math.radians(8)
    o = bpy.data.objects.new("sun", l); sc.collection.objects.link(o)
    o.rotation_euler = [math.radians(a) for a in rot]


sun((50, 0, 35), 3.5); sun((60, 0, -120), 1.2)
sun((165, 0, 30), 2.6); sun((195, 0, -110), 1.1)   # below lights for the bottom views
cam_d = bpy.data.cameras.new("cam")
cam = bpy.data.objects.new("cam", cam_d); sc.collection.objects.link(cam); sc.camera = cam


def shot(name, loc, target, lens=50):
    cam_d.lens = lens
    cam.location = Vector(loc)
    cam.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    sc.render.filepath = os.path.join(outdir, name + ".png")
    bpy.ops.render.render(write_still=True)
    print("rendered", name, flush=True)


# ---- scene 1: closed STL as printed, views from below ----
imp(closed, "body")
# car spans x 0..220, y -44..44, z 0..55; centre (110, 0, 27.5)
shot("pass12_bottom34", (-75, -215, -125), (108, 0, 20), lens=50)
shot("pass12_bottom", (110, -6, -330), (110, 0, 27.5), lens=50)
shot("pass12_bottom_rear34", (290, -190, -110), (115, 0, 20), lens=50)
for o in list(sc.objects):
    if o.type == "MESH":
        bpy.data.objects.remove(o, do_unlink=True)

# ---- scene 2: cutaway (left side cut at Y=-8, driveshaft group whole and orange) ----
imp(os.path.join(cutdir, "static_cut.stl"), "body")
for wname in ("wheel_FL", "wheel_RL"):
    imp(os.path.join(cutdir, wname + "_cut.stl"), "wheel")
imp(os.path.join(cutdir, "front_axle_cut.stl"), "faxle")
imp(os.path.join(cutdir, "rear_axle_cut.stl"), "axle")
imp(os.path.join(cutdir, "driveshaft.stl"), "shaft")
shot("pass12_cut_side", (105, -300, 100), (135, 8, 20), lens=50)
shot("pass12_cut_bottom", (165, -185, -185), (140, 10, 16), lens=45)
shot("pass12_cut_detail", (80, -140, 72), (146, 0, 21), lens=55)
shot("pass12_cut_rear34", (320, -150, 90), (145, 10, 20), lens=50)
print("ALL RENDERED")
