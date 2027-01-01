"""Pass 13 preview helpers: mock ESP32 board + 9 V battery (cut at Y = -8) for the
cutaway render, plus a flat copy of the hatch cover for the parts render.
Run: .venv/bin/python work/pip13_prep.py
"""
import os
import trimesh

DST = "work/pip_cut"
os.makedirs(DST, exist_ok=True)


def box(x0, x1, y0, y1, z0, z1):
    b = trimesh.creation.box(extents=[x1 - x0, y1 - y0, z1 - z0])
    b.apply_translation([(x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2])
    return b


def cut_y(m, y0, name):
    c = trimesh.intersections.slice_mesh_plane(m, [0, -1.0, 0], [0, y0, 0], cap=True)
    if c is None or c.bounds[0][1] < y0 - 1e-6:
        c = trimesh.intersections.slice_mesh_plane(m, [0, 1.0, 0], [0, y0, 0], cap=True)
    c.export(os.path.join(DST, name + ".stl"))
    print(name, "faces", len(c.faces), "bounds", c.bounds.round(1).tolist())


# ESP32-DevKitC V4 envelope: 54.4 x 27.9 x 11 mm on the shelf (shelf top Z 26.8)
esp = box(132.0, 186.4, -13.95, 13.95, 26.9, 37.9)
cut_y(esp, -8.0, "esp32_mock")
# 9 V PP3 on its long edge in the rear bay: 17.5 x 48.5 x 26.5 mm (floor Z 11.40)
bat = box(190.9, 208.4, -24.25, 24.25, 11.40, 37.90)
cut_y(bat, -8.0, "battery_mock")
# whole (uncut) versions for reference
esp.export(os.path.join(DST, "esp32_full.stl"))
bat.export(os.path.join(DST, "battery_full.stl"))
print("DONE")
