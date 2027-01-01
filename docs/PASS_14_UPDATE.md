# Pass 14 update — full-size ESP32-DevKitC V4 and 9 V battery pass through the hatch

Date: 2027-01-01. This pass fixes the Pass 13 limit: the underside hatch was smaller
than the full-size board/battery footprint and the bay was too low to turn the board.
The hatch opening, bay, shelf and cover are enlarged so both full-size parts pass
through the hatch by checked collision-free paths in CAD.

## 1. Enlarged hatch opening and cover

| Item | Pass 13 | Pass 14 |
|---|---|---|
| Door opening | 22.5 × 42.0 mm, X 180.0 – 202.5, Y ±21.0 | **22.0 × 56.0 mm**, X 186.0 – 208.0, Y ±28.0 (behind the rear wheels) |
| Frame pad | X 176.0 – 206.0, Y ±24.0, Z 0.15 – 4.80 | X 184.0 – 211.0, Y ±30.0, Z 0.15 – 6.20 |
| Seat recess | X 177.5 – 204.0, Y ±22.5, Z −0.50 – 2.55 | X 184.6 – 208.9, Y ±28.9, Z −0.50 – 2.55 |
| Finger notch | X 175.0 – 178.5, Y ±4.0 | X 182.0 – 185.5, Y ±4.0, Z −0.50 – 1.45 |
| Cover plate | X 177.6 – 203.9, Y ±22.4 | X 184.7 – 208.8, Y ±28.8, Z 0.15 – 2.53 |
| Cover plug | X 182.6 – 199.9, Y ±20.7 | X 188.5 – 206.2, Y ±27.7, Z 2.43 – 5.40 |
| Bay floor / ledge | Z 11.40 | **Z 8.00** |
| Snap arms | 0.9 × 7 mm, flex 12.17 mm, 3.18 N pair | **0.7 × 7 mm**, flex 8.77 mm, **4.00 N pair**, 30.7 MPa bending stress (beam, E = 2500 MPa) |
| Toes / grooves | X 203.4 – 204.9 / X 202.9 – 205.2 | X 208.3 – 209.8 / X 207.9 – 210.2 |

The separately printed cover STL is `print_in_place/electronics_hatch_cover.stl`:
watertight, 1 body, 116 faces, **6,253.4 mm³**, bounds X 184.7 – 209.8, Y −28.8 – +28.8,
Z 0.15 – 11.20 → size **25.1 × 57.6 × 11.05 mm**. Fitted cover vs static overlap
**0.0 mm³**; 1500 cover surface samples: 0 inside the static, closest gap 0.020 mm;
fitted cover vs ESP32 and 9 V stored boxes: **0.0 mm³** each.

## 2. Compartment changes for pass-through

| Space | Bounds | Floor / shelf | Room |
|---|---|---|---|
| Turn-around bay + battery bay (one tall room) | X 177.6 – 208.7, Y ±28.0, Z 7.8 – 38.6 (cut before additions) | bay floor plate X 177.3 – 208.9, Y ±28.2, Z 6.0 – 8.0; **floor top Z 8.0** | flat ceiling **Z 38.6**, clear height **30.6 mm** (measured roof inner min 38.9) |
| ESP32 tray (shortened and widened shelf) | shelf X 130.0 – 177.5, Y ±28.4, Z 25.4 – 26.8; room X 130.0 – 178.0, Y ±27.8, Z 25.3 – 40.0 | shelf top **Z 26.8** | measured roof inner 44.1 – 52.5 → clear height **17.3 mm** |

The bay floor is lowered from 11.4 to 8.0 mm (2 mm plate over the rear floor shell) so
the 27.9 mm-wide board can stand upright and turn 90° about Y inside the bay. The tray
room and the bay overlap in X 177.6 – 178.0 and both cover Y ±27.8 / ±28.0 over
Z 26.9 – 37.9, giving one continuous flat slide corridor from the bay to the shelf.
Old `BAY_CUTS` (three boxes) is replaced by one room box.

## 3. Full-size parts and checked pass-through paths

Part envelopes (CAD fit boxes):
- **ESP32-DevKitC V4:** 54.4 × 27.9 × 11.0 mm (long side 54.4 mm).
- **9 V PP3 on its long edge:** 17.5 × 48.5 × 26.5 mm.

Motion paths (cover removed for insertion; all swept envelopes tested against the static
and all 8 moving groups with Manifold booleans):

1. **ESP32 entry:** held upright (11 mm along X, 27.9 mm tall Z, 54.4 mm along Y) at
   X 187.65 – 198.65, Y ±27.2; raise through the hatch (top of swept box Z 37.25).
2. **ESP32 turn:** turn 90° about Y at X 193.15, Z 23.30 inside the bay. Swept envelope
   X 178.15 – 208.15, Y ±27.2, Z 8.30 – 38.30. Margins to the bay: X 0.55 front and
   rear, Y 0.80 each side, Z 0.30 floor and ceiling.
3. **ESP32 lift:** flat board lifts inside the bay at X 179.2 – 207.1, Y ±27.2 from
   Z 17.8 – 28.8 to Z 26.9 – 37.9 (swept box Z 17.8 – 37.9).
4. **ESP32 slide:** flat board at Z 26.9 – 37.9, Y ±27.2 slides from X 179.2 – 207.1
   forward to the stored pose X 132.0 – 159.9 on the shelf (swept box X 132.0 – 207.1).
5. **9 V entry:** held on its long edge (17.5 mm along X, 26.5 mm tall Z, 48.5 mm along
   Y) at X 188.5 – 206.0, Y ±24.25; raise through the hatch and sit on the bay floor
   Z 8.0 – 34.5 (swept box Z −15.0 – 34.5).

Hatch entry margins: ESP32 X 1.65 / 9.35 mm, Y 0.80 mm each side; 9 V X 2.50 / 2.00 mm,
Y 3.75 mm each side. Stored poses: ESP32 X 132.0 – 159.9, Y ±27.2, Z 26.8 – 37.8;
9 V X 188.5 – 206.0, Y ±24.25, Z 8.0 – 34.5. Both stored boxes vs static and vs fitted
cover: 0.0 mm³.

### Checks (CAD only)

- Build (`work/pip14.log`, EXIT 0, 155.9 s): swept overlap **0.0000 mm³** for all five
  motion envelopes against every solid group; stored ESP32/9 V overlap **0.0 mm³**;
  cover × static **0.0 mm³**; tunnel blocked rays 0; N20 reference inside static 0 at
  all listed poses; worst pair overlap **0.0 mm³** in all 36 pairs; hood sweep 0.0 mm³
  at 0 – 52°; re-import closed STL watertight, 9 bodies (9 positive, 0 cavity).
- Independent verification (`work/verify_p14.py`, `work/verify_p14.log`, EXIT 0):
  - hatch shaft grid X 186.0 – 208.0, Y ±28.0, Z −0.3 – 8.0: **0 / 6720** points blocked;
  - 9 V bay envelope 4620 / 4620 free; ESP32 tray envelope 3472 / 3472 free; bay turn
    room 3887 / 3887 free; bay-to-tray slide corridor 3410 / 3410 free;
  - swept envelopes rebuilt independently: **0.0 mm³** overlap for all five;
  - 29 discrete poses along the ESP32 path and 8 along the 9 V path: **0 blocked**;
  - motor tunnel: 360 rays, 0 hits below Z 27.18; N20 3000-point reference 0 inside
    static at installed and slide −2/−4/−6/−7 mm poses;
  - cover: watertight, 1 body, 116 faces, 6,253.4 mm³, overlap 0.0 mm³, nearest vertex
    distance to static 0.141 mm, closest surface gap 0.020 mm;
  - snap arm: 2.00 N per arm, 4.00 N pair, 30.7 MPa at 0.9 mm deflection.

## 4. Pipeline, metrics and packages

- `cad/print_in_place.py`: new constants `BAY_FLOOR_Z`, `ESP32_*`, `BAT_*`, updated
  `HATCH_*`, `BAY_PLATE`, `SHELF`, `TRAY_CUT`, `BAY_CUTS`, `HATCH_ARM_T`,
  `HATCH_ARM_TOP_Z`; new helper `pass_through_volumes`; build now checks all five swept
  volumes and writes them into `hatch_compartment.pass_through` in
  `docs/PRINT_IN_PLACE_METRICS.json`.
- Metrics: static 96,916.6 mm³ / 705,872 faces / 11 weld bridges; total 126,580.3 mm³
  (about 157.0 g PLA at 100 %); closed STL **220.00 × 87.90 × 55.03 mm**, hood-open
  **220.00 × 87.90 × 79.87 mm**, both 58.35 MB (55.65 MiB), 1,167,050 faces.
- Packages in `downloads/public/`: closed ZIP 24.68 MB, hood-open ZIP 24.70 MB, cover
  ZIP 1,114 B, matching `.stl.gz` files; CRC/decompress checks passed.
- Helpers: `work/verify_p14.py`, `work/pip14_prep.py`, `work/bl_pass14_views.py`,
  `work/pip_cut_prep.py`.

## 5. Previews (Blender renders of the final STLs)

- `renders/pass14_bottom.png`, `pass14_bottom_rear34.png`: closed STL from below with
  the fitted red cover and the orange N20 reference envelope in the tunnel.
- `renders/pass14_hatch_closed.png`: fitted cover, frame pad and finger notch.
- `renders/pass14_tunnel.png`: motor tunnel from below.
- `renders/pass14_cut_side.png`, `pass14_cut_detail.png`, `pass14_cut_rear34.png`,
  `pass14_cut_compartment.png`: cutaway (Y = −8 mm) with stored ESP32 mock (green) on
  the shelf and 9 V mock (blue) on the bay floor.
- `renders/pass14_insert_1.png` … `pass14_insert_5.png`: ESP32 steps — entering
  upright through the hatch, upright in the bay, turned 45°, flat lifted, stored.
- `renders/pass14_battery_1.png`, `pass14_battery_2.png`: 9 V entering upright through
  the hatch and stored on the bay floor.
- `renders/pass14_hatch_cover_top.png`, `pass14_hatch_cover_bottom.png`: separate cover
  alone (inner face: plug, two arms, two toes; outer face: plain plate).

## 6. Not done / limits

- **No physical print or test.** All checks are CAD/mesh booleans and beam estimates.
- The fit boxes are rectangular envelopes, not the real PCB header/cable shape. The
  ESP32 path leaves 0.30 mm vertical clearance at the turn and 0.55 mm at the bay X
  ends; printed tolerances, elephant foot and warp could make the real fit tight.
  Clear the bay/hatch edges with a blade or sand the board envelope if needed.
- The cover are printed separately; its snap force, retention and the 0.020 mm nominal
  clearance are not measured.
- No wire holes, switch hole or battery retainer are modelled; wires run through the
  open hatch/bay gap.
- Roof over the bay is locally about 2.7 – 3 mm thick at the flat ceiling Z 38.6
  (it was 2.0 mm in Pass 13); no physical strength test was made.
