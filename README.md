# 2016 Chevrolet Camaro SS — 220 mm 3D-printable scale model

A CAD-based, 3D-printable static model of a 2016 Chevrolet Camaro SS with a sculpted sixth-generation body, opening hood, detailed LT1 V8, rolling wheels and a motorised rear-wheel drivetrain. Built for a Creality K2 Combo with a 0.4 mm nozzle in PLA / PLA+.

![Closed hood, front three-quarter](renders/01_closed_hood_front34.png)
![Open hood, LT1 engine bay](renders/09_open_hood_engine_bay.png)

## One-piece print-in-place model (single STL)

The brief asks for the vehicle as **one print-in-place assembly**. That is now built:

| File | Description |
|---|---|
| `print_in_place/camaro_ss_2016_print_in_place.stl` | Complete car as **one STL**, closed hood: 220.00 × 89.44 × 62.55 mm, 9 closed bodies in working positions, 34.6 MB |
| `print_in_place/camaro_ss_2016_print_in_place_hood_open.stl` | Same one-piece model with the hood at 52° (recommended FDM print pose; engine bay open for supports): 220.00 × 89.44 × 94.75 mm |

![Print-in-place, closed hood](print_in_place/pip_closed_front34.png)
![Print-in-place, hood open print pose](print_in_place/pip_hood_open_print_pose.png)

In the single file the static car (body, glass, trim, engine, pan, cradle, new hinge bases), the hood with its hinge arms, the four wheels (tyre + rim + rotor), the front axle, the rear axle with crown gear and the driveshaft with pinion and coupling are **9 separate watertight bodies** joined only by designed clearance gaps. Checked in CAD: all 36 body-pair overlaps **0.0 mm³**, hood swing 0 – 52° **0.0 mm³** at every tested angle, total length **220.00 mm**. The print-in-place build uses new inboard hinges at |Y| = 21.8 mm, a bottom motor tunnel (N20 pushes in from below), a 3 mm coupling (rebuild with `PIP_COUPLING=2mm` or `4mm` for other shafts) and omits calipers. **No physical print has been made**; the horizontal axles/driveshaft inside the fused body are the main FDM risk. Full details, clearances and print guidance: [docs/PRINT_IN_PLACE.md](docs/PRINT_IN_PLACE.md). The multi-part kit in `stl/` remains the fallback; the old `stl/06_…` hinge parts are superseded by the new hinge design.

> **Status:** the CAD is complete and the exported meshes are validated (82 printable STLs watertight, 0 issues; overall length 220.00 mm after the final exterior redesign pass). **No physical print or physical test has been made.** See [docs/DESIGN_AND_QA_REPORT.md](docs/DESIGN_AND_QA_REPORT.md) for what is modelled, what is clearance-checked in CAD, and what remains untested.

## Key facts

| | |
|---|---|
| Length × width × height | 220.00 × 89.44 × 62.55 mm |
| Scale | 1 : 21.75 (220 mm / 4784 mm) |
| One-piece print-in-place STL | 1 file, 9 closed bodies, 0.0 mm³ overlap between bodies, hood sweep 0.0 mm³ (0 – 52°); closed 220.00 × 89.44 × 62.55 mm, hood-open 220.00 × 89.44 × 94.75 mm |
| Wheelbase / tracks | 129.3 mm / 72.2 mm front · 71.1 mm rear |
| Tyres | 32.24 mm front, 32.06 mm rear outer diameter |
| Hood | Separate part, 52° open, two hinges with snap pins, magnetic catch, 0.24 mm closed gap |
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
  02_exterior_trim/           43 trim, grille, lamp, mirror, badge, exhaust parts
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

0. To print the whole car in **one job**, read [docs/PRINT_IN_PLACE.md](docs/PRINT_IN_PLACE.md) and slice `print_in_place/camaro_ss_2016_print_in_place_hood_open.stl`.
1. To build the multi-part kit, read [docs/ASSEMBLY_INSTRUCTIONS.md](docs/ASSEMBLY_INSTRUCTIONS.md) for print orientation, supports, print order, glue/magnet steps and clearances (note: the standalone `stl/06_…` hinge hardware is superseded by the print-in-place hinge design).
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

- [Print-in-place guide](docs/PRINT_IN_PLACE.md) — one-piece STL, nine bodies, hinge/motor/clearance changes, print guidance and risks.
- [Design and QA report](docs/DESIGN_AND_QA_REPORT.md) — modelling methods, iteration log, verification matrix, limitations, physical test plan.
- [Assembly instructions](docs/ASSEMBLY_INSTRUCTIONS.md) — print settings, orientation, sub-assemblies, hinge/motor steps.
- [Mesh validation report](docs/mesh_validation_report.md) — per-file STL results.
- [QA metrics](docs/QA_METRICS.json) — machine-readable dimensions, clearances and counts.

## Limitations in brief

The exterior is a stylised approximation, not an OEM-accurate surface model. Pass 9 (shape version 4) rebuilt the body to a 29-station loft with a flatter, wider nose, a lower beltline, a higher long fastback and a flat wide tail with an integrated ducktail lip instead of a wing. It added swept headlamp lenses with daytime-running strips and twin projectors, a slim upper grille with the bowtie, a large lower grille with a red SS badge, corner intakes with LED blades, a wider splitter, slim horizontal tail lamps with LED strips and reverse lamps, a black tail panel, quad exhaust tips, dark door shut lines, side markers and door handles. The roof/greenhouse is still a little rounder, the side glass a little smaller and the rear haunches fuller than the production 2016 SS. Headlamp/taillamp lenses are appliqué parts on the closed shell. The engine is static and not connected to the motor; rotors and calipers are cosmetic. The N20 envelope is a reference only and real motors vary. Printability, snap fits, magnets, gear strength and running under motor torque have **not** been physically tested. Print-in-place is verified by CAD boolean checks only; the captured horizontal shafts inside the fused body are the highest risk and the old standalone hinge parts are superseded (see `docs/PRINT_IN_PLACE.md`). The 34.6 MB print-in-place STLs are in the cloud workspace (GitHub holds the text docs and scripts; binaries cannot be pushed through the text-only repository API used here).

## Attribution

Unofficial fan-made model; not affiliated with or endorsed by General Motors. "Chevrolet", "Camaro" and "SS" are GM trademarks. Reference images in `references/` belong to their respective authors and are used only for visual study. CAD, code and renders were created for this project with CadQuery/OpenCascade, trimesh, Manifold and custom Python scripts.
