# One-piece print-in-place model (single STL)

This folder/file set is the answer to requirement 7 of the brief: **print the complete
vehicle as one assembly**. The separate STL kit in `stl/` is still the source of truth
for every part, but `print_in_place/` now holds the whole car as **one STL file, one
print job**, with the moving parts already in their working positions.

> **Status:** geometry, clearances and mesh integrity are checked in CAD only.
> **No physical print or physical test has been made.** Read the print risks in
> section 7 before slicing. The single-file model is a genuine print-in-place
> assembly in its geometry, but reliable FDM printing of every horizontal captured
> shaft is not proven.

---

> **Pass 14 update — read this first (current model).** The print-in-place model was
> rebuilt on 2027-01-01 on the Pass 12 shell with the motor tunnel open from the bottom
> (Pass 13) and an enlarged RC electronics hatch (Pass 14): closed **220.00 × 87.90 ×
> 55.03 mm**, hood-open 52° **220.00 × 87.90 × 79.87 mm**, 9 closed watertight bodies,
> 58.35 MB each, 1,167,050 faces, **0.0 mm³ overlap in all 36 body pairs** and 0.0 mm³ at
> 0 / 10 / 20 / 30 / 40 / 52°, solid volume 126,580.3 mm³ (about 157.0 g PLA at 100 %),
> re-imported closed STL watertight (9 positive components, 0 cavity shells), 11 weld
> bridges. Motor tunnel X 84.90 – 122.20, Y −4.45 – 7.95, Z −0.50 – 27.20 mm through the
> shell floor and the cradle front wall (N20 reference envelope: 0 of 3000 surface points
> inside the static at the installed, slide and raise poses). Underside hatch
> **22.0 × 56.0 mm** at X 186.0 – 208.0, Y ±28.0 behind the rear wheels with frame pad
> X 184.0 – 211.0, Y ±30.0, Z 0.15 – 6.20, seat, finger notch and groove; separate cover
> `print_in_place/electronics_hatch_cover.stl` (25.1 × 57.6 × 11.05 mm, 116 faces,
> 6,253.4 mm³, 2 snap arms + 2 toes, fitted overlap 0.0 mm³, closest gap 0.020 mm).
> Compartment: turn/battery bay X 177.6 – 208.7, Y ±28.0, floor **Z 8.0**, flat ceiling
> Z 38.6 (30.6 mm clear height); ESP32 shelf X 130.0 – 177.5, Y ±28.4, top Z 26.8 (17.3 mm
> roof room). Full-size pass-through checked in CAD: ESP32-DevKitC V4 54.4 × 27.9 × 11.0
> enters upright, turns 90° in the bay (0.55 / 0.80 / 0.30 mm envelope margins), lifts
> flat and slides onto the shelf at X 132.0 – 159.9; 9 V PP3 on its long edge
> 17.5 × 48.5 × 26.5 enters upright and sits on the bay floor Z 8.0 – 34.5. All five
> swept motion envelopes: **0.0 mm³ overlap** with static and moving groups (build and
> independent check). Limits: CAD only, no physical print; the 0.30 mm turn clearance and
> 0.020 mm cover gap are nominal. Full details: `docs/PASS_14_UPDATE.md` and
> `docs/PRINT_IN_PLACE_METRICS.json`. Where the older blocks and numbers below differ,
> this Pass 14 block applies.
>
> **Pass 11 (shape version 6) update — earlier numbers.** The one-piece model was
> rebuilt on 2026-12-31 from the shape version 6 STL set (wide flat tail, wider roof
> and windshield, refitted lamps, grilles and tail trim): closed **220.00 × 89.4 ×
> 61.6 mm**, hood-open 52° **220.00 × 89.4 × 96.75 mm**, 9 closed watertight bodies,
> 47.83 MB each, 956 622 faces, **0.0 mm³ overlap in all 36 body pairs** and 0.0 mm³ at
> 0 / 10 / 20 / 30 / 40 / 52°, solid volume 136 170.3 mm³ (about 168.9 g PLA at 100 %),
> re-imported closed STL watertight (9 positive components, 0 cavity shells), 56 weld
> bridges in the static group, weld bridges clipped at X = 0.00 and X = 220.0 mm.
> The hinge layout is unchanged from Pass 10 (pivot X = 78.20 mm, Z = 44.55 mm,
> |Y| = 21.80 mm); latch cup top Z 33.51 mm, hood magnet boss bottom Z 34.06 mm
> (0.55 mm magnet gap). No physical print has been made. Where the Pass 10 / Pass 8
> numbers below differ, this block and `docs/PRINT_IN_PLACE_METRICS.json` apply.
>
> **Pass 10 (shape version 5) update — earlier numbers; read this before the Pass 8 text below.**
> The whole vehicle was rebuilt on 2026-12-31 in `cad/body_shape.py` (55-station
> blueprint loft: hood 32, cowl 43.6, roof 60.9 at X 124 – 132, roof end 154.5,
> fastback to the deck at 196.5, ducktail lip 49.5 at X 215.3, rearmost X 220.0;
> axles at X 42.0 / 171.3, arch radius 17.35; new side-glass DLO; plan widths
> 43.4 max, 44.2 rear haunch). The print-in-place build was updated and rebuilt:
>
> * Hinge pivot **X = 78.20 mm, Z = 44.55 mm, |Y| = 21.80 mm** (was 75.45 / 48.20).
>   Static pedestals X 76.40 – 78.20 mm, Z 41.70 – 44.55 mm; lugs |Y| = 19.80 – 20.90
>   and 22.70 – 23.80 mm, bore r = 1.25 mm; arm barrel |Y| = 21.15 – 22.45 mm,
>   r = 1.70 mm; fused pin r = 1.05 mm; cowl swing channel X 69.50 – 78.90 mm,
>   Z 39.80 – 45.40 mm. Hood pad X 71.40 – 73.20 mm, Z 40.55 – 41.80 mm, fused to
>   the new hood corner through a bridge at X 72.20 mm.
> * Latch-post relief cut lowered: cup top **Z = 33.75 mm**; hood magnet boss bottom
>   Z = 34.30 mm (0.55 mm magnet gap). Axle relief cuts and wheel-sweep clearances
>   now use the `cad/params.py` axle values.
> * **Bounds:** closed STL **220.00 × 89.2 × 61.6 mm**; hood-open 52° STL
>   **220.00 × 89.2 × 96.2 mm** (were 220.00 × 89.44 × 62.55 / 94.75 mm).
> * **STL:** 38.2 MB each (36.4 MiB), 763 320 faces; re-imported closed STL: 9
>   positive closed bodies + 2 cavity shells.
> * **Overlaps:** worst body pair static × hood **0.0176 mm³**, the same value at
>   0°, 10°, 20°, 30°, 40° and 52° (hood motion adds 0.0 mm³); all other pairs
>   0.0 mm³.
> * **Solid volume / mass:** 134 127.3 mm³ total → about 166.3 g PLA at 100 %.
> * **Standalone `stl/06_hood_hinges_latch/`** (hinge_base_L/R, hinge_arm_L/R,
>   hinge_pin_L/R, latch posts): regenerated from the same `cad/hood.py` inboard
>   hinge (pivot X = 78.20, Z = 44.55, Y = ±21.80 mm). The old outboard Y = ±26.55 mm
>   parts below are history only.
> * Mesh validation of the rebuilt STL set: 81 files (80 printable + 1 reference),
>   79 OK, 1 repaired by the validator, 0 issues.
> * Both STL files are unchanged in principle: no physical print has been made.

---

## 1. Files

| File | What it is |
|---|---|
| `print_in_place/camaro_ss_2016_print_in_place.stl` | Complete car, closed hood. 220.00 × 87.90 × 55.03 mm (Pass 14). One mesh file, 9 closed bodies, 58.35 MB, 1,167,050 triangles. |
| `print_in_place/camaro_ss_2016_print_in_place_hood_open.stl` | Same model with the hood rotated to 52° (as printed). 220.00 × 87.90 × 79.87 mm (Pass 14). **Recommended print pose for FDM**, because it opens the engine bay for supports and the hood panel is self-supporting at 52°. |
| `print_in_place/electronics_hatch_cover.stl` | Pass 14 separate print: snap-in cover for the enlarged underside electronics hatch, 25.1 × 57.6 × 11.05 mm, 116 faces, 6,253.4 mm³, watertight. |
| `print_in_place/pip_closed_front34.png` | Render of the print-in-place groups, closed. |
| `print_in_place/pip_hood_open_print_pose.png` | Render of the hood-open print pose. |
| `print_in_place/pip_hood_open_engine_bay.png` | Render of the open bay. |
| `print_in_place/pip_hinge_closed.png`, `pip_hinge_open.png` | Close-up of the new print-in-place hinge at 0° and 52°. |
| `cad/print_in_place.py` | Build script: loads the repaired STL set, fuses groups, adds weld bridges and reliefs, exports the two STLs and the hatch cover, runs the overlap, compartment and fit checks and writes `docs/PRINT_IN_PLACE_METRICS.json`. |
| `docs/PRINT_IN_PLACE_METRICS.json` | Machine-readable results of the last build (includes the `hatch_compartment` block). |

Rebuild (no OCP/CadQuery environment needed):

```bash
.venv/bin/python cad/print_in_place.py
PIP_COUPLING=2mm .venv/bin/python cad/print_in_place.py   # or 4mm, for other N20 shafts
```

---

## 2. The nine bodies in the single STL

Everything that was glued in the multi-part kit is fused into the static body or into
the moving group it belongs to. The STL contains **9 separate closed solids** that
move relative to each other:

| Body | Volume (mm³) | Motion |
|---|---:|---|
| `static` (body shell, glass, trim, engine, engine bay, pan, cradle, latch posts, hinge bases, wide ESP32 shelf, lowered bay floor plate, hatch frame pad, weld bridges) | 96 916.6 | fixed |
| `hood` (hood, vent inserts/louvers, both hinge arms with fused pins) | 4 666.2 | rotates 0 – 52° about the hinge axis Y at X = 68.80, Z = 38.20 |
| `wheel_FL`, `wheel_FR` (tyre + rim + brake rotor) | 5 613.1 each | spin on the front axle, 0.20 mm radial/flat clearance |
| `wheel_RL`, `wheel_RR` (tyre + rim + brake rotor) | 6 240.5 each | spin on the rear axle, 0.20 mm radial/flat clearance |
| `front_axle` | 349.3 | spins in the two front pan pedestals, 0.20 mm radial clearance |
| `rear_axle_crown` (rear axle + crown gear) | 560.7 | spins in the two rear pan pedestals; crown drives the pinion |
| `driveshaft_pinion_coupling` (driveshaft + pinion + motor coupling) | 380.5 | spins in the three driveshaft bearings, 0.20 mm radial clearance |
| **Total solid** | **126 580.3** | ≈ 157.0 g PLA at 100 % solid, before supports (plus the 6.3 cm³ separate cover) |

Calipers are **not** in the print-in-place STL. They are cosmetic parts that would be
loose rings around the rotors if printed in place; the separate caliper STLs remain in
`stl/05_wheels/` if wanted after printing (do not glue them to the wheel or the wheel
will not roll).

---

## 3. How the parts are joined (weld bridges)

The multi-part model relied on glue at many places. In the one-piece model those
joints must be printed solid:

* **Static group:** 11 weld bridges in the Pass 14 model tie floating parts to the main
  body (0.9 – 1.0 mm round bars, 0.4 mm embedded in each side). Typical places: glazing
  edges, rocker skirts, mirror housings, hinge pedestals, hood latch posts, roof of the
  body. Engine and engine-bay floaters are tied down to the pan/engine below the hood
  line. Pass 14 fused additions (frame pad, lowered bay floor plate, wide shelf, legs)
  overlap the shell walls and fuse in the union.
* **Hood group:** vent inserts are bridged to the hood; vent louvers and the new hinge
  arms already overlap the hood and fuse. Pins are fused inside the arm barrels.
* **Wheels:** each rotor is bridged to the rim hub inside the rim (4 bridges).
* **Rear axle:** crown hub bridged to the axle at 4 points inside the hub bore.
* **Driveshaft:** pinion hub bridged to the shaft at 2 points inside the hub bore; the
  coupling overlaps the shaft tip and fuses in the union.

All bridges are inside the parts or in hidden areas; they do not touch any other
moving group (see section 6).

---

## 4. Geometry changes made for the one-piece model

Fusing everything and running real boolean overlap checks exposed several interferences
in the multi-part kit that had not been checked before. They are corrected in the
print-in-place build (the multi-part STLs were left unchanged):

| Issue found in the multi-part assembly | Overlap | Fix in the print-in-place model |
|---|---:|---|
| **Old hinge arms at Y = ±26.55 mm** sit outboard of the rear hood corner (the hood is only ~23 mm half-width at the cowl): arm web passes through the cowl, arm barrel and pin hit the raised base pad, and the arm pads are mostly glued to the cowl, not the hood | arm–body 7.4 mm³/side; arm–base 2.6 mm³/side; pin–base 0.26 mm³/side | **Inboard print-in-place hinge** at Y = ±21.80 mm (Pass 10 pivot X = 78.20, Z = 44.55): two lug pedestals (bore r = 1.25 mm) fused to the cowl, arm pad fused into the real hood corner, 1.2 mm web, barrel (r = 1.70 mm) with a pin (r = 1.05 mm) fused inside it. Radial clearance in the lugs 0.20 mm; 0.10 mm axial gap to the capture heads. A cowl channel (X 69.50 – 78.90 mm, Y = hinge Y ± 0.86 mm, Z 39.80 – 45.40 mm) clears the arm over the full swing. The standalone `stl/06` hinge parts were regenerated to the same layout in Pass 10. Pass 12 moved the hinge to the cowl: pivot X = 68.80 mm, Z = 38.20 mm, |Y| = 22.00 mm. |
| Hood magnet bosses hit the latch post cups when the hood is closed | 1.17 mm³ | Static latch posts trimmed at Z = 33.75 mm (the hood front slopes down over the cups): 0.55 mm gap at the magnet centre below the hood boss bottom (34.30 mm) and 0.20 mm clear of the hood underside at the cup rim. Magnet pockets are still ~1.15 mm deep. |
| Front axle passes through the static engine block / oil pan | 65.3 mm³ | r = 1.65 mm clearance tunnel cut through the static sump along Y at (X = 42.0, Z = 16.12); 0.35 mm radial clearance on the 1.30 mm axle. The axle now runs through a bore in the display engine's sump. |
| Strut towers reach into the front tyres | 39.0 mm³ per side | Wheel-sweep clearance cut in the static group around all four tyres (front r = 16.44 mm, rear r = 16.35 mm, i.e. +0.32 mm over the tyre); the strut tower bases are scalloped where they faced the tyre. |
| Drivetrain / motor enclosed after fusing pan to body | — | Bottom motor tunnel cut through the shell floor, pan + cradle front wall (Pass 13): X 84.90 – 122.20 mm, Y −4.45 – 7.95 mm, Z −0.50 – 27.20 mm. A real N20 motor can be pushed in from below and hot-glued to the cradle walls; the 3 mm coupling is fused to the driveshaft and its motor bore is open. |
| No place for RC electronics / full-size parts could not pass (Pass 13, fixed in Pass 14) | — | Electronics compartment: tall bay behind the rear axle (X 177.6 – 208.7, Y ±28.0, floor Z 8.0, flat ceiling Z 38.6, clear height 30.6 mm) and wide ESP32 tray over the driveshaft (shelf X 130 – 177.5, Y ±28.4, top Z 26.8, min clear height 17.3 mm), reached through a **22.0 × 56.0 mm** underside opening at X 186.0 – 208.0, Y ±28.0 in a fused frame pad (X 184 – 211, Y ±30, Z 0.15 – 6.2), closed by the separate snap-in cover `electronics_hatch_cover.stl` (2 cantilever arms + 2 toes). Bay and tray overlap in X 177.6 – 178.0 to form one slide corridor. Full-size ESP32-DevKitC V4 and 9 V PP3 pass upright through the hatch: the board turns 90° in the bay, lifts flat and slides onto the shelf; the battery sits on the bay floor. |
| Calipers / rotors free parts | — | Rotors fused into the wheels; calipers omitted from the print-in-place model. |

With these changes the new hinge sweeps 0 – 52° with **0.0 mm³ overlap** (static × hood at
0 – 52°, Pass 12 / 13) and **0.0 mm³ in all 36 body pairs**.

**Hinge layout in the print-in-place model** (per side, mirrored):

* pivot axis: Y, through X = 68.80 mm, Z = 38.20 mm, centre plane |Y| = 22.00 mm
* lugs: |Y| = 20.00 – 21.08 and 22.92 – 24.00 mm, r = 1.75 mm, bore r = 1.25 mm
* arm barrel: |Y| = 21.35 – 22.65 mm, r = 1.70 mm, bore r = 0.95 mm
* pin: r = 1.05 mm, fused inside the barrel; runs in the lug bores (0.20 mm radial
  clearance); capture heads r = 1.40 mm at |Y| = 19.40 – 19.90 and 24.10 – 24.60 mm
* hood pad: X = 63.30 – 65.10 mm, |Y| = 21.40 – 22.60 mm, Z = 36.20 – 37.50 mm (sits
  inside the hood wall, hidden when the hood is closed)
* static pedestals: X = 67.20 – 68.80 mm, Z = 36.40 – 38.20 mm, fused to the cowl

---

## 5. Clearances in the print-in-place model

| Joint | Designed clearance |
|---|---|
| Wheel hub D-bore on axle | 0.20 mm radial, 0.20 mm on flats |
| Axles in pan pedestal bores | 0.20 mm radial |
| Driveshaft in three pan bearings | 0.20 mm radial |
| Crown hub / pinion hub welded to their shafts | fused |
| Crown gear ↔ pinion teeth (static position) | **0.349 mm** minimum distance (OCCT BRepExtrema), 0.0 mm³ overlap through the full mesh cycle |
| Hinge pin in lug bores | 0.20 mm radial |
| Hinge arm / pin heads to lug faces | 0.10 mm axial each side |
| Hinge arm barrel to static base pad / cowl | ≥ 0.20 mm (cowl channel + pedestal shaping) |
| Closed hood perimeter to body | 0.24 mm |
| Hood magnet boss to latch post | 0.55 mm (cup top to boss bottom); cup top to sloping hood underside ≥ 0.20 mm |
| Tyre to arch / static parts | ≥ 1.23 mm front, ≥ 1.32 mm rear; wheel sweep cut +0.32 mm |
| Front axle to static sump tunnel | 0.35 mm radial |
| Hatch cover in the fitted pose (Pass 14) | plate 0.10 mm side gap and 0.02 mm under the seat ceiling; plug 0.30 mm gaps; arm barbs 0.02 mm above the Z 8.00 ledge; toes 0.05 mm top/bottom in the grooves |
| Static moving groups vs each other | **worst 0.0 mm³** (all 36 pairs) |

---

## 6. Checks run on the final STLs

| Check | Result |
|---|---|
| Closed STL bounds | X 0.00 – 220.00, Y −43.95 – +43.95, Z 0.15 – 55.023 mm → **220.00 × 87.90 × 55.03 mm** (Pass 14) |
| Hood-open STL bounds | **220.00 × 87.90 × 79.87 mm** (Pass 14) |
| Closed STL watertight, 9 bodies | **Yes** (re-imported after export; 9 positive closed bodies, 0 cavity shells, 1,167,050 faces) |
| Hood-open STL watertight, 9 bodies | **Yes** (same 9 bodies) |
| Pairwise overlap of all 9 bodies (36 pairs) | **0.0 mm³ in all 36 pairs** (Pass 14) |
| Hood vs static over the swing (0, 10, 20, 30, 40, 52°) | **0.0 mm³ at every angle** (so the swing adds 0.0 mm³) |
| Motor tunnel open from below | 360 rays in the tunnel footprint: **0** static hits below Z 27.18; N20 reference envelope 0 of 3000 points inside the static at installed and slide −2/−4/−6/−7 mm poses |
| Hatch opening shaft | 22.0 × 56.0 mm at X 186.0 – 208.0, Y ±28.0; grid Z −0.3 – 8.0: **0 / 6720** static points blocked |
| Compartment free grids | bay 9 V envelope 4620 / 4620, ESP32 tray 3472 / 3472, turn room 3887 / 3887, bay-to-tray slide corridor 3410 / 3410 points free |
| Full-size pass-through swept envelopes | **0.0 mm³** overlap for all five: ESP32 raise, 90° turn, flat lift, shelf slide; 9 V raise against static and every moving group; 29 + 8 discrete path poses: 0 blocked |
| Turn envelope margins | X 0.55 mm front / 0.55 mm rear; Y ±0.80 mm; Z 0.30 mm floor / 0.30 mm ceiling |
| Stored fit boxes (ESP32-DevKitC V4, 9 V PP3 on edge) | **0.0 mm³** overlap with static and with the fitted cover |
| Hatch cover (separate print) | watertight, 1 body, 116 faces, 6,253.4 mm³, 25.1 × 57.6 × 11.05 mm; fitted overlap with static **0.0 mm³**, 1500 surface samples 0 inside static, closest gap 0.020 mm |
| Crown vs pinion minimum distance | **0.349 mm** (OCCT BRepExtrema on cached gear BREPs) |
| Total solid volume | 126,580.3 mm³ (≈ 157.0 g PLA at 100 % solid; infill and supports add/subtract) |
| STL file size | 58.35 MB each (58,352,584 bytes); cover 5,884 bytes |

The box-check of the exported file was done with trimesh; overlap and sweep checks use
the Manifold boolean engine on the group meshes before export. These are CAD/mesh
checks, **not** a physical print test.

---

## 7. Printing the one-piece model: guidance and honest risks

**Recommended file:** `camaro_ss_2016_print_in_place_hood_open.stl`.

**Recommended orientation:** as exported, +Z up, wheels on the build plate. Do not
scale. Use a 0.4 mm nozzle, PLA/PLA+, 0.08 – 0.12 mm layers for the hinge/gears/trim,
4 perimeters and 100 % infill for the hinge and wheel areas if your slicer supports
per-part modifiers (otherwise 4 walls / 30 – 50 % infill for the whole job).

**Supports:** use tree supports from the build plate:
* under the chassis/body underside between the wheels (accessible from outside);
  keep supports out of the motor tunnel and the 22 × 56 mm hatch opening;
* inside the engine bay through the hood opening (this is why the hood-open file is
  recommended — the hood panel at 52° prints without support);
* around the hinge pedestals and the front splitter and splitter lip.

**Print the hatch cover separately:** `print_in_place/electronics_hatch_cover.stl`, flat
on its outer face (plate down, plug and arms up). Its two front arms (0.7 × 7 mm,
8.77 mm flex length) hook over the bay floor ledge (Z 8.00) and its two rear fixed toes
slide into grooves in the frame pad rear rim. Hook the toes in first, then press the
front edge up until the barbs click over the ledge; pull the front edge down to open.
The snap force is estimated as 4.0 N for the pair (beam calculation, E = 2500 MPa,
30.7 MPa at 0.9 mm deflection), not measured.

**Inserting the full-size parts (cover removed, CAD-checked path):** hold the
ESP32-DevKitC V4 upright on its long side (54.4 mm along Y, 27.9 mm tall, 11 mm thick)
and raise it through the 22 × 56 mm hatch into the bay. Turn it 90° about Y inside the
tall bay (floor Z 8.0, ceiling Z 38.6), lift it flat to shelf height (bottom Z 26.9)
and slide it forward onto the shelf (X 132.0 – 159.9, Z 26.8 – 37.8). Hold the 9 V PP3 on
its long edge (48.5 mm along Y, 26.5 mm tall, 17.5 mm thick), raise it through the same
hatch and set it on the bay floor (X 188.5 – 206.0, Y ±24.25, Z 8.0 – 34.5). The turn
leaves 0.30 mm floor/ceiling clearance and the hatch leaves 0.80 mm side clearance
around the board; clean the opening edges if the real part feels tight.

**Known print risks (unverified without a physical print):**

1. **Horizontal captured shafts inside the hollow body.** The front axle, rear axle
   and driveshaft are horizontal cylinders sitting in 0.2 mm-clearance bores inside
   the fused body. On a single-extruder FDM printer the inner cavity is closed after
   the pan fuses to the body, so supports cannot be removed from under the driveshaft
   and between the axle pedestals. The shafts must print as free-floating features
   inside their bores. This may work with well-tuned bridging/overhangs, may need the
   bores reamed (2.6 / 3.0 mm) and the shafts freed with a blade, or may fuse/warp.
   **This is the highest-risk part of the one-piece print.** If the drivetrain shafts
   fuse and cannot be freed, the multi-part kit in `stl/` (pan separate, axles printed
   upright) remains the reliable fallback for a working drivetrain.
2. **Hinge pins.** Pins are fused to the arms and run horizontally in the lug bores
   (0.20 mm radial clearance). Print them with fine layers and good cooling; work the
   hood free gently after printing. Do not force it if the pin has fused — ream the lug
   bores (Ø 2.5 mm) or use the multi-part hinge. The standalone `stl/06` hinge hardware was
   regenerated to the same inboard layout (see section 4).
3. **Gears.** The crown/pinion are tiny (module 0.373 mm) with 0.349 mm tooth gap in
   the printed pose. In a fused print they are already in mesh; fine layers and a
   well-tuned machine are essential. Do not expect the plastic gears to survive high
   motor torque; they are a scale demonstration pair.
4. **Motor installation.** The bottom tunnel is open through the shell floor and the
   cradle front wall (Pass 13: X 84.9 – 122.2, Y −4.45 – 7.95, Z −0.5 – 27.2 mm). Raise
   the N20 body at X 85.4 – 115.0 through the tunnel, slide it +7 mm along X so its
   shaft enters the coupling bore (3 mm default), hold the shaft coaxial, and apply
   hot glue from below around the motor into the cradle grooves. A 2 mm or 4 mm motor shaft needs a rebuild with
   `PIP_COUPLING=2mm` / `PIP_COUPLING=4mm` (the coupling is fused to the driveshaft).
   Check the real motor against `stl/00_reference_not_printed/N20_motor_REFERENCE_NOT_PRINTED.stl`
   before printing. The tunnel leaves no floor under the motor, so vertical position
   is set by the shaft/coupling during gluing — check alignment carefully.
5. **Hatch cover and compartment (Pass 14).** The cover is a separate part and clips
   into the fused frame pad; the printed fit and the snap force are unverified. The
   pass-through is checked in CAD with rectangular envelopes (27.9 mm wide board,
   0.30 mm turn clearance; 54.4 × 11 mm hatch entry, 0.80 mm side clearance). Real
   headers, wires, print tolerance, warp or elephant foot can make the fit tight;
   clear the hatch/bay edges with a blade if needed. The fit envelopes do not model
   board components or cables. Roof over the bay is locally about 2.7 – 3 mm thick at
   the flat ceiling Z 38.6. No wire holes, switch hole or battery retainer are modelled.
6. **Engine bay supports.** Only the hood-open variant gives access to remove supports
   from the V8/bay. In the closed-hood STL the bay is a 0.5 – 1.1 mm gap around the
   engine and supports there cannot be removed.
7. **Thin trim.** Grille bars, wipers, badges and fins are near the 0.4 mm nozzle
   limit; expect to clean or reprint small blemishes.
8. **Single colour.** The fused model prints in the filament you load; paint after
   printing if a multi-colour look is wanted. The glazing, badges and engine will be
   the same colour as the body.

**After printing (if it succeeds):** gently flex each wheel on its axle, turn the
driveshaft at the coupling, check the crown/pinion turn a full revolution without a
hard spot, and open/close the hood 10 times. Clip the hatch cover in and out a few times.
Free any stringing with a knife and ream bores only lightly. Glue the two 3 × 1 mm hood
magnets into the hood bosses and latch post cups (check polarity) if you want the
magnetic hood hold.

---

## 8. What is still not done

* **No physical print or physical test** of the print-in-place STL, the hatch cover or
  any other STL in this project.
* The printability risks in section 7 are not resolved by CAD checks. Treat the
  one-piece model as a print-in-place design candidate and the multi-part kit as the
  proven-geometry fallback until a real print is made.
* Pass 14 pass-through is proven by CAD envelopes only: the full-size ESP32-DevKitC V4
  and 9 V PP3 pass upright through the 22 × 56 mm hatch and reach the shelf/bay with
  0.0 mm³ swept overlap, but the real parts, headers, wires and printed tolerance are
  untested. The 0.30 mm turn clearance and 0.020 mm cover gap are nominal values.
* The exterior accuracy limitations of the model are the same as in
  `docs/DESIGN_AND_QA_REPORT.md` (shape version 5, Pass 10: blueprint-lofted body with
  crisp feature lines, blueprint side glass, axles at X 42.0 / 171.3 mm; the lamps,
  splitter blade, tail LED blocks and lower rear are still stylised). The one-piece
  model was rebuilt from the Pass 12 reference shell and re-checked in Pass 14.
