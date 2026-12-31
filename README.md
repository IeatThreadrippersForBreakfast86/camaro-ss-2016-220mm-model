# 2016 Chevrolet Camaro SS — 220 mm 3D-printable scale model

A CAD-based, 3D-printable static model of a 2016 Chevrolet Camaro SS with a sculpted sixth-generation body, opening hood, detailed LT1 V8, rolling wheels and a motorised rear-wheel drivetrain. Built for a Creality K2 Combo with a 0.4 mm nozzle in PLA / PLA+.

![Closed hood, front three-quarter](renders/01_closed_hood_front34.png)
![Open hood, LT1 engine bay](renders/09_open_hood_engine_bay.png)

## One-piece print-in-place model (single STL)

The brief asks for the vehicle as **one print-in-place assembly**. That is now built:

| File | Description |
|---|---|
| `print_in_place/camaro_ss_2016_print_in_place.stl` | Complete car as **one STL**, closed hood: 220.00 × 89.2 × 61.6 mm, 9 closed bodies in working positions, 38.2 MB (36.4 MiB) |
| `print_in_place/camaro_ss_2016_print_in_place_hood_open.stl` | Same one-piece model with the hood at 52° (recommended FDM print pose; engine bay open for supports): 220.00 × 89.2 × 96.2 mm |

![Print-in-place, closed hood](print_in_place/pip_closed_front34.png)
![Print-in-place, hood open print pose](print_in_place/pip_hood_open_print_pose.png)

In the single file the static car (body, glass, trim, engine, pan, cradle, new hinge bases), the hood with its hinge arms, the four wheels (tyre + rim + rotor), the front axle, the rear axle with crown gear and the driveshaft with pinion and coupling are **9 separate watertight bodies** joined only by designed clearance gaps. Checked in CAD: worst body-pair overlap **0.018 mm³** (static × hood, identical at 0 – 52°, so the hood swing adds 0.0 mm³), total length **220.00 mm**. The print-in-place build uses inboard hinges at |Y| = 21.8 mm (pivot X = 78.20 mm, Z = 44.55 mm), a bottom motor tunnel (N20 pushes in from below), a 3 mm coupling (rebuild with `PIP_COUPLING=2mm` or `4mm` for other shafts) and omits calipers. **No physical print has been made**; the horizontal axles/driveshaft inside the fused body are the main FDM risk. Full details, clearances and print guidance: [docs/PRINT_IN_PLACE.md](docs/PRINT_IN_PLACE.md). The multi-part kit in `stl/` remains the fallback; the standalone `stl/06_…` hinge parts were regenerated in Pass 10 to the same inboard hinge layout.

> **Status:** the CAD is complete and the exported meshes are validated (80 printable STLs + 1 reference: 79 OK, 1 repaired by the validator, 0 issues; overall length 220.00 mm on shape version 5). **No physical print or physical test has been made.** See [docs/DESIGN_AND_QA_REPORT.md](docs/DESIGN_AND_QA_REPORT.md) for what is modelled, what is clearance-checked in CAD, and what remains untested.

## Key facts

| | |
|---|---|
| Length × width × height | 220.00 × 89.2 × 61.6 mm |
| Scale | 1 : 21.75 (220 mm / 4784 mm) |
| One-piece print-in-place STL | 1 file, 9 closed bodies, worst pair overlap 0.018 mm³, hood sweep adds 0.0 mm³ (0 – 52°); closed 220.00 × 89.2 × 61.6 mm, hood-open 220.00 × 89.2 × 96.2 mm |
| Wheelbase / tracks | 129.3 mm / 72.2 mm front · 71.1 mm rear |
| Tyres | 32.24 mm front, 32.06 mm rear outer diameter |
| Hood | Separate part, 52° open, two inboard hinges at Y = ±21.8 mm with snap pins (pivot X = 78.20, Z = 44.55), magnetic catch, 0.24 mm closed gap |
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
  02_exterior_trim/           41 trim, grille, lamp, mirror, badge, exhaust parts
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

- [Print-in-place guide](docs/PRINT_IN_PLACE.md) — one-piece STL, nine bodies, hinge/motor/clearance changes, print guidance and risks.
- [Design and QA report](docs/DESIGN_AND_QA_REPORT.md) — modelling methods, iteration log, verification matrix, limitations, physical test plan.
- [Assembly instructions](docs/ASSEMBLY_INSTRUCTIONS.md) — print settings, orientation, sub-assemblies, hinge/motor steps.
- [Mesh validation report](docs/mesh_validation_report.md) — per-file STL results.
- [QA metrics](docs/QA_METRICS.json) — machine-readable dimensions, clearances and counts.

## Limitations in brief

The exterior is a stylised approximation, not an OEM-accurate surface model. Pass 10 (shape version 5) rebuilt the body in `cad/body_shape.py` from the calibrated 2016 Camaro SS blueprint: 55 stations lofted through longitudinal feature-line tables (roof/hood centre line, top edge, shoulder crease, maximum width, lower crease, rocker) with 12 spline segments per half section so the creases stay crisp. Side-view targets now follow the blueprint: hood edge 32 mm, cowl 43.6 mm, roof 60.9 mm at X 124-132, roof end 154.5 mm, straight fastback to the deck at 196.5 mm, ducktail lip 49.5 mm at X 215.3 mm, rearmost point X 220.0 mm at Z 34.5 mm. The side glass is the blueprint DLO with the steep rear quarter-glass kink (155.2, 52.5); the axles moved to the blueprint positions X 42.0 / 171.3 mm (arch radius 17.35 mm); hood vents moved to X 22.5-42.8 mm; the hood rear edge is at X 76.05 mm. Front and rear trim were re-fitted to the new surface: curved lattice grilles, corner intakes, corner-wrapping headlamp lenses with DRL strips, bowtie, black tail panel with red LED strips and reverse lamps, licence plate, diffuser, quad exhaust tips at Z 15.2 mm, rocker skirts, mirrors, handles, badges, markers, wipers and shark fin. The standalone `stl/06` hinges were regenerated to the new hood corner (pivot X = 78.20, Z = 44.55, |Y| = 21.80 mm) and the print-in-place hinge/pedestal/pad geometry and latch relief were updated to match (print-in-place STLs: closed 220.00 × 89.2 × 61.6 mm, hood-open 220.00 × 89.2 × 96.2 mm, worst pair overlap 0.018 mm³). Remaining differences from the real car: the rear face is about 1-1.5 mm short of the blueprint at Z 40-46 mm and has no undercut below the ducktail lip; the lower rear body sits 2-3 mm lower than the blueprint bumper (covered by the black diffuser trim); the headlamp lenses are slightly bulbous and carry no projectors; the front splitter blade is flat and protrudes at the corners; the tail LED elements and licence plate read blocky; the engine is static and not connected to the motor; rotors and calipers are cosmetic; there is no interior; the N20 envelope is a reference only and real motors vary. Printability, snap fits, magnets, gear strength and running under motor torque have **not** been physically tested. Print-in-place is verified by CAD boolean checks only; the captured horizontal shafts inside the fused body are the highest risk (see `docs/PRINT_IN_PLACE.md`). The 38.2 MB print-in-place STLs are in the cloud workspace (GitHub holds the text docs and scripts; binaries cannot be pushed through the text-only repository API used here).

## Attribution

Unofficial fan-made model; not affiliated with or endorsed by General Motors. "Chevrolet", "Camaro" and "SS" are GM trademarks. Reference images in `references/` belong to their respective authors and are used only for visual study. CAD, code and renders were created for this project with CadQuery/OpenCascade, trimesh, Manifold and custom Python scripts.
