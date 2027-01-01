# 2016 Chevrolet Camaro SS — 220 mm 3D-printable scale model

A CAD-based, 3D-printable static model of a 2016 Chevrolet Camaro SS with a sculpted sixth-generation body, opening hood, detailed LT1 V8, rolling wheels and a motorised rear-wheel drivetrain. Built for a Creality K2 Combo with a 0.4 mm nozzle in PLA / PLA+.

![Closed hood, front three-quarter](renders/01_closed_hood_front34.png)
![Open hood, LT1 engine bay](renders/09_open_hood_engine_bay.png)

## One-piece print-in-place model (single STL)

The brief asks for the vehicle as **one print-in-place assembly**. That is now built:

| File | Description |
|---|---|
| `print_in_place/camaro_ss_2016_print_in_place.stl` | Complete car as **one STL**, closed hood: 220.00 × 87.90 × 55.03 mm, 9 closed bodies in working positions, 58.35 MB (55.65 MiB), re-imports watertight |
| `print_in_place/camaro_ss_2016_print_in_place_hood_open.stl` | Same one-piece model with the hood at 52° (recommended FDM print pose; engine bay open for supports): 220.00 × 87.90 × 79.87 mm |
| `print_in_place/electronics_hatch_cover.stl` | Pass 14 separate print: snap-in cover for the enlarged underside electronics hatch, 25.1 × 57.6 × 11.05 mm, 6,253.4 mm³, watertight |

![Print-in-place, closed hood](print_in_place/pip_closed_front34.png)
![Print-in-place, hood open print pose](print_in_place/pip_hood_open_print_pose.png)

In the single file the static car (Pass 12 shell body, engine, pan, cradle, hinge bases, ESP32 shelf, bay floor plate, hatch frame pad), the hood with its hinge arms, the four wheels (tyre + rim + rotor), the front axle, the rear axle with crown gear and the driveshaft with pinion and coupling are **9 separate watertight bodies** joined only by designed clearance gaps. Checked in CAD: worst body-pair overlap **0.0 mm³** in all 36 pairs (identical at 0 – 52°, so the hood swing adds 0.0 mm³), total length **220.00 mm**, and the re-imported STL is watertight (9 shells, 1,167,050 faces, 126,580.3 mm³).

**Pass 14** (see [docs/PASS_14_UPDATE.md](docs/PASS_14_UPDATE.md)): the underside hatch is now **22.0 × 56.0 mm** (X 186.0 – 208.0, Y ±28.0; Pass 13 was 22.5 × 42.0 mm) in a wider frame pad (X 184 – 211, Y ±30, Z 0.15 – 6.2), behind the rear wheels. The bay floor is lowered to **Z 8.0** and the bay ceiling stays flat at Z 38.6 (**30.6 mm** clear height); the ESP32 shelf is widened to **Y ±28.4** and shortened to X 130.0 – 177.5 (top Z 26.8, 17.3 mm roof room) so bay and tray form one slide corridor. Checked full-size pass-through paths in CAD: the **ESP32-DevKitC V4** envelope (54.4 × 27.9 × 11.0 mm) enters upright through the hatch, turns 90° in the bay (turn envelope margins 0.55 mm front/rear, 0.80 mm sides, 0.30 mm floor/ceiling), lifts flat and slides onto the shelf at X 132.0 – 159.9; the **9 V PP3 on its long edge** (17.5 × 48.5 × 26.5 mm) enters upright through the same hatch and sits on the bay floor Z 8.0 – 34.5. All five swept motion envelopes have **0.0 mm³ overlap** with the static and all moving bodies in the build and in the independent check; stored boxes and fitted cover vs static: **0.0 mm³**. Cover (separate print): 25.1 × 57.6 × 11.05 mm, 6,253.4 mm³, two 0.7 × 7 mm snap arms (8.77 mm flex, 4.0 N estimated pair, 30.7 MPa) hooking the Z 8.0 ledge, two fixed toes, closest gap 0.020 mm. Pass 13 features kept: motor tunnel open from below (X 84.9 – 122.2, Y −4.45 – 7.95, Z −0.5 – 27.2 mm; 0 blocked rays, N20 reference 0 points inside the static at installed/slide/start poses). **No physical print has been made**; the 0.30 mm turn clearance and 0.020 mm cover gap are nominal CAD values, and the horizontal axles/driveshaft inside the fused body are the main FDM risk. Full details, clearances and print guidance: [docs/PRINT_IN_PLACE.md](docs/PRINT_IN_PLACE.md); Pass 12 changes: [docs/PASS_12_UPDATE.md](docs/PASS_12_UPDATE.md). The multi-part kit in `stl/` remains the fallback.

> **Status:** the CAD is complete and the exported meshes are validated (85 printable STLs + 1 reference: 84 OK, 1 repaired by the validator, 0 issues; overall length 220.00 mm on shape version 6). **No physical print or physical test has been made.** See [docs/DESIGN_AND_QA_REPORT.md](docs/DESIGN_AND_QA_REPORT.md) for what is modelled, what is clearance-checked in CAD, and what remains untested.

## Key facts

| | |
|---|---|
| Length × width × height | 220.00 × 87.90 × 55.03 mm (Pass 12 shell) |
| Scale | 1 : 21.75 (220 mm / 4784 mm) |
| One-piece print-in-place STL | 1 file, 9 closed bodies, worst pair overlap 0.0 mm³, hood sweep adds 0.0 mm³ (0 – 52°), re-imports watertight; closed 220.00 × 87.90 × 55.03 mm, hood-open 220.00 × 87.90 × 79.87 mm |
| Wheelbase / tracks | 129.3 mm / 72.2 mm front · 71.1 mm rear |
| Tyres | 32.24 mm front, 32.06 mm rear outer diameter |
| Hood | Separate part, 52° open, two cowl hinges at Y = ±22.0 mm (pivot X = 68.80, Z = 38.20), 0.24 – 0.38 mm shut gap, 0.6 mm gap under the hood |
| Engine | Static LT1-style 6.2 V8: block, heads, valve covers, 8 intake runners, throttle body, accessory drive + belt, headers, airbox, strut towers and brace |
| Drivetrain | N20 6 V motor in removable hot-glue cradle → coupling (2/3/4 mm shaft bore) → double-D driveshaft → 10T pinion → 24T crown gear → rear axle (2.4 : 1) |
| Wheels | Four independent wheel assemblies: tyre, five-spoke Y rim, rotor, caliper |
| Clearance assumption | 0.15 – 0.28 mm at rotating joints; 0.20 mm axle/hub; 0.24 mm hood gap |

## Repository layout

```
cad/                 parametric CadQuery source, renderer, validation and build scripts
stl/                 final print-ready STLs (watertight)
  00_reference_not_printed/   N20 motor envelope only – do not print
  01_body_shell/              body shell, hood, 4 glass parts
  02_exterior_trim/           46 trim, grille, lamp, mirror, badge, exhaust parts
  03_engine_bay/              8 grouped engine and engine-bay STL files
  04_chassis_drivetrain/      pan, cradle, axles, driveshaft, crown, pinion, couplings
  05_wheels/                  tyres, rims, rotors, calipers
  06_hood_hinges_latch/       hinge bases, arms, snap pins, latch posts
step/                 STEP assemblies (full, body+hood, engine, drivetrain, wheels, hinges)
renders/              17 final inspection renders of the exported CAD
print_in_place/       one-piece print-in-place STL (closed + hood-open), metrics and renders
docs/                 design & QA report, print-in-place guide, assembly instructions, mesh validation, QA metrics
references/           photos and blueprints used for visual comparison only
```

The full STEP assemblies are large (the complete assembly is 228 MB; `body_and_hood.step` is 91 MB) and are kept in the Freebuff cloud workspace. Smaller STEP assemblies are also in `step/`.

## Using the model

0. To print the whole car in **one job**, read [docs/PRINT_IN_PLACE.md](docs/PRINT_IN_PLACE.md) and slice `print_in_place/camaro_ss_2016_print_in_place_hood_open.stl`. Print `print_in_place/electronics_hatch_cover.stl` separately, flat on its outer face.
1. To build the multi-part kit, read [docs/ASSEMBLY_INSTRUCTIONS.md](docs/ASSEMBLY_INSTRUCTIONS.md) for print orientation, supports, print order, glue/magnet steps and clearances (the `stl/06_…` hinge hardware uses the same inboard hinge layout as the print-in-place model).
2. Slice the STLs in `stl/` (0.4 mm nozzle, PLA/PLA+; 0.12 mm layers for trim and font/grille bars, 0.16 – 0.20 mm for shell, pan and engine, 0.08 mm for the crown gear/pinion if your printer can).
3. Print shafts, hinge pins and the wheels upright as exported. For pan/cradle, body shell and hood, use the orientations described in the instructions.
4. Dry-fit axles, gear pair and wheels before gluing. Ream bores with the matching drill if tight.
5. Assemble in this order: pan → axles, crown, motor cradle, pinion/driveshaft, coupling → wheels → body shell → engine bay → hinge bases, arms, pins → latch posts and magnets → hood → trim.
6. Run the physical test plan in section 8 of the design report.

## Rebuilding from source

```bash
export LD_LIBRARY_PATH="$PWD/.libs/usr/lib/x86_64-linux-gnu:$LD_LIBRARY_PATH"
.venv/bin/python cad/build_all.py --full          # rebuild CAD, export STL/STEP, repair meshes, validate
.venv/bin/python cad/build_all.py --exports-only  # re-export, repair and validate from work/ caches
.venv/bin/python cad/render_final.py              # re-render all final views
.venv/bin/python cad/print_in_place.py           # rebuild the one-piece print-in-place STLs + metrics
```

Python dependencies: `cadquery`, `trimesh`, `numpy`, `scipy`, `shapely`, `pillow`, `moderngl`, `pyrender`, `manifold3d` (mesh repair), `pymeshlab` (optional, not used in the final pipeline).

## Documentation

- [Pass 14 update](docs/PASS_14_UPDATE.md) — enlarged 22 × 56 mm hatch, full-size ESP32-DevKitC V4 + 9 V battery pass-through paths, lowered bay, wide shelf, new snap-in cover, checks and limits.
- [Pass 13 update](docs/PASS_13_UPDATE.md) — motor tunnel open from the bottom, first snap-in hatch cover, ESP32 tray + battery bay (previous opening/cover superseded by Pass 14).
- [Pass 12 update](docs/PASS_12_UPDATE.md) — body and hood rebuilt from the public GPL-3.0 reference model FGMEMBERS/CamaroSS16; rebuilt print-in-place STL (overlap 0.0 mm³, re-imports watertight), metrics and known gaps.
- [Pass 11 update](docs/PASS_11_UPDATE.md) — shape version 6: wide flat tail, wider roof and windshield, refitted lamps and trim, results.
- [Print-in-place guide](docs/PRINT_IN_PLACE.md) — one-piece STL, nine bodies, hinge/motor/clearance changes, print guidance and risks.
- [Design and QA report](docs/DESIGN_AND_QA_REPORT.md) — modelling methods, iteration log, verification matrix, limitations, physical test plan.
- [Assembly instructions](docs/ASSEMBLY_INSTRUCTIONS.md) — print settings, orientation, sub-assemblies, hinge/motor steps.
- [Mesh validation report](docs/mesh_validation_report.md) — per-file STL results.
- [QA metrics](docs/QA_METRICS.json) — machine-readable dimensions, clearances and counts.

## Limitations in brief

Pass 12 replaced the lofted body shell and hood with a shell derived from the public 2016 Camaro SS reference model `FGMEMBERS/CamaroSS16` (GPL-3.0): the outer shape now matches the real car much better (nose with bowtie, slim lamps, hood crease, fastback roof, wide tail, spoiler lip, diffuser), but the detail is game-model quality and the surface remains a simplified, non-OEM model.
The multi-part lofted kit and the Pass 11 notes below still describe the earlier parts (`cad/body_shape.py`, `cad/body.py`, `cad/exterior.py`); Pass 12 shell source is `work/fg_build.py` + `work/fg_cuts.py`, see [docs/PASS_12_UPDATE.md](docs/PASS_12_UPDATE.md).
Pass 11 history: the exterior is a stylised approximation, not an OEM-accurate surface model.
Pass 11 (shape version 6) widened the tail, roof and windshield and refitted the trim in `cad/body_shape.py`, `cad/body.py` and `cad/exterior.py`: the tail is wide and flat with a leaning tail face (bumper face at X 219.6 mm, half-width about 30 - 33 mm, spoiler lip 50.65 mm at X 216.2 mm); the roof half-width is 28.6 mm at X 124 mm and the windshield 27.2 mm at X 90.5 mm; the side glass DLO runs X 96 - 158.6 mm, Z 44.9 - 58.3 mm with a B-pillar and the rear glass X 155 - 192 mm.
Trim: slim upper grille slot with 4 horizontal slats, wide lower grille with 9 slats, corner intakes with 6 slats and LED blades, slim wrap-around headlamp lenses with DRL strips, wrap-around twin-LED tail lamps with reverse lamps on a wide black tail panel, gold bowtie, licence plate recess and plate, solid diffuser with 5 fins, four exhaust tips, door handles, fuel door, SS badges, markers, mirrors, wipers and shark fin.
Print-in-place STLs (Pass 14): closed 220.00 × 87.90 × 55.03 mm, hood-open 220.00 × 87.90 × 79.87 mm, 9 watertight bodies, 1,167,050 faces, 126,580.3 mm³ (about 157.0 g PLA), worst pair overlap 0.0 mm³, re-imports watertight (9 shells); separate hatch cover 25.1 × 57.6 × 11.05 mm, 116 faces, 6,253.4 mm³, watertight. Pass 14 previews: `renders/pass14_bottom.png`, `pass14_bottom_rear34.png`, `pass14_hatch_closed.png`, `pass14_tunnel.png`, `pass14_cut_side.png`, `pass14_cut_detail.png`, `pass14_cut_rear34.png`, `pass14_cut_compartment.png`, `pass14_insert_1.png`–`pass14_insert_5.png`, `pass14_battery_1.png`, `pass14_battery_2.png`, `pass14_hatch_cover_top.png`, `pass14_hatch_cover_bottom.png`.
Remaining differences from the real car: the model is lofted from tables and reads as a simplified 2016 SS rather than an OEM surface; the tail lamp lenses, LED strips and bowtie read blocky; the rear bumper below the lamps is plainer than the real car (the diffuser covers the lower part); the headlamp lenses are simple skins with no projector optics; the front splitter is a flat blade; there is no interior; the engine is static and not connected to the motor; rotors and calipers are cosmetic; the N20 envelope is a reference only and real motors vary.
Pass 12 previews: bottom views `renders/pass12_bottom34.png`, `pass12_bottom.png`, `pass12_bottom_rear34.png`, and cutaway views `renders/pass12_cut_side.png`, `pass12_cut_detail.png`, `pass12_cut_rear34.png`, `pass12_cut_bottom.png` (left side cut at Y = -8 mm; orange = driveshaft group, blue = rear axle + crown).
Printability, snap fits, magnets, gear strength and running under motor torque have **not** been physically tested.
Print-in-place is verified by CAD boolean checks only; the captured horizontal shafts inside the fused body are the highest risk (see `docs/PRINT_IN_PLACE.md`).
The 58.35 MB print-in-place STLs (ZIP 24.68 / 24.70 MB) and the hatch cover (ZIP 1 KB) are in the cloud workspace and on the download site (GitHub holds the text docs and scripts; binaries cannot be pushed through the text-only repository API used here).

## Attribution

Unofficial fan-made model; not affiliated with or endorsed by General Motors. "Chevrolet", "Camaro" and "SS" are GM trademarks. Reference images in `references/` belong to their respective authors and are used only for visual study. CAD, code and renders were created for this project with CadQuery/OpenCascade, trimesh, Manifold and custom Python scripts.
