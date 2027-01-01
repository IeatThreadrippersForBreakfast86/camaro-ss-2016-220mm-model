# Pass 13: two extra previews of the separately printed snap-in hatch cover alone.
# blender -b -P work/bl_pass13_cover.py -- outdir cover.stl
import bpy, sys, os, math
from mathutils import Vector

args = sys.argv[sys.argv.index("--") + 1:]
outdir, cover_stl = args[:2]
os.makedirs(outdir, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = 24; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = 960, 600

m = bpy.data.materials.new("cover"); m.use_nodes = True
b = m.node_tree.nodes["Principled BSDF"]
b.inputs["Base Color"].default_value = (0.86, 0.16, 0.10, 1); b.inputs["Roughness"].default_value = 0.45
bpy.ops.wm.stl_import(filepath=cover_stl)
for o in list(sc.objects):
    if o.type == "MESH":
        o.data.materials.clear(); o.data.materials.append(m)
        o.data.polygons.foreach_set("use_smooth", [False] * len(o.data.polygons))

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


def shot(name, loc, target, lens=58):
    cam_d.lens = lens
    cam.location = Vector(loc)
    cam.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    sc.render.filepath = os.path.join(outdir, name + ".png")
    bpy.ops.render.render(write_still=True)
    print("rendered", name, flush=True)


shot("pass13_hatch_cover_top", (146, -125, 115), (190.8, 0, 4), lens=58)
shot("pass13_hatch_cover_bottom", (148, -110, -100), (190.8, 0, 3), lens=58)
print("ALL RENDERED")
