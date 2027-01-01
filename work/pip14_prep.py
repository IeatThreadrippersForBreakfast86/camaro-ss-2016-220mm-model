"""Pass 14 preview helpers: cut mock ESP32-DevKitC V4 and 9 V PP3 at several path poses.

The mocks are sliced at Y = -8 like the cutaway static body. Output: work/pip_cut/*.stl.
Run:  .venv/bin/python work/pip14_prep.py
"""
import math
import os
import trimesh

DST = "work/pip_cut"
os.makedirs(DST, exist_ok=True)


def cut_y(m, y0, name):
    c = trimesh.intersections.slice_mesh_plane(m, [0, -1.0, 0], [0, y0, 0], cap=True)
    if c is None or c.bounds[0][1] < y0 - 1e-6:
        c = trimesh.intersections.slice_mesh_plane(m, [0, 1.0, 0], [0, y0, 0], cap=True)
    c.export(os.path.join(DST, name + ".stl"))
    print("%-28s faces %6d bounds %s" % (name, len(c.faces), c.bounds.round(1).tolist()), flush=True)


def box_at(cx, cy, cz, dx, dy, dz, ry=0.0):
    b = trimesh.creation.box(extents=[dx, dy, dz])
    if ry:
        c, s = math.cos(math.radians(ry)), math.sin(math.radians(ry))
        R = [[c, 0, s, 0], [0, 1, 0, 0], [-s, 0, c, 0], [0, 0, 0, 1]]
        b.apply_transform(R)
    b.apply_translation([cx, cy, cz])
    return b


# ESP32-DevKitC V4 envelope 54.4 long (Y), 27.9 wide, 11.0 thick
esp_final = box_at(145.95, 0, 32.40, 27.9, 54.4, 11.0)
cut_y(esp_final, -8.0, "esp32_flat_final")
esp_entry = box_at(193.15, 0, 10.0, 11.0, 54.4, 27.9)
cut_y(esp_entry, -8.0, "esp32_upright_entry")
esp_bay = box_at(193.15, 0, 23.30, 11.0, 54.4, 27.9)
cut_y(esp_bay, -8.0, "esp32_upright_bay")
esp_turn = box_at(193.15, 0, 23.30, 11.0, 54.4, 27.9, ry=45.0)
cut_y(esp_turn, -8.0, "esp32_turn45")
esp_lift = box_at(193.15, 0, 32.40, 27.9, 54.4, 11.0)
cut_y(esp_lift, -8.0, "esp32_flat_lift")
# 9 V PP3 on its long edge: 48.5 long (Y), 17.5 thick (X), 26.5 tall (Z)
bat_low = box_at(197.25, 0, 5.0, 17.5, 48.5, 26.5)
cut_y(bat_low, -8.0, "battery_low")
bat_final = box_at(197.25, 0, 21.25, 17.5, 48.5, 26.5)
cut_y(bat_final, -8.0, "battery_final")
esp_final.export(os.path.join(DST, "esp32_full_final.stl"))
bat_final.export(os.path.join(DST, "battery_full_final.stl"))
print("DONE")
