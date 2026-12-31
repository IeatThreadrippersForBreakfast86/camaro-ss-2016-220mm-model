# 2016 Chevrolet Camaro SS — 220 mm 3D-printable scale model

A CAD-based, 3D-printable static model of a 2016 Chevrolet Camaro SS with a sculpted sixth-generation body, opening hood, detailed LT1 V8, rolling wheels and a motorised rear-wheel drivetrain. Built for a Creality K2 Combo with a 0.4 mm nozzle in PLA / PLA+.

> **Status:** the CAD is complete and the exported meshes are validated (78 printable STLs watertight, 0 issues; overall length 220.00 mm after the final exterior fitment pass). **No physical print or physical test has been made.** See [docs/DESIGN_AND_QA_REPORT.md](docs/DESIGN_AND_QA_REPORT.md) for what is modelled, what is clearance-checked in CAD, and what remains untested.

> **Repository scope:** this public repository holds the documentation. The complete delivery — parametric CadQuery source (`cad/`), printable STLs (`stl/`), STEP assemblies (`step/`), the 17 renders (`renders/`), references and full docs — is stored in the Freebuff cloud workspace for this project. Binary CAD files (26 MB of STLs, 390 MB of STEP) are too large for a GitHub API text commit.

## Key facts

| | |
|---|---|
| Length × width × height | 220.00 × 89.44 × 62.71 mm |
| Scale | 1 : 21.75 (220 mm / 4784 mm) |
| Wheelbase / tracks | 129.3 mm / 72.2 mm front · 71.1 mm rear |
| Tyres | 32.24 mm front, 32.06 mm rear outer diameter |
| Hood | Separate part, 52° open, two hinges with snap pins, magnetic catch, 0.24 mm closed gap |
| Engine | Static LT1-style 6.2 V8: block, heads, valve covers, 8 intake runners, throttle body, accessory drive + belt, headers, airbox, strut towers and brace |
| Drivetrain | N20 6 V motor in removable hot-glue cradle → coupling (2/3/4 mm shaft bore) → double-D driveshaft → 10T pinion → 24T crown gear → rear axle (2.4 : 1) |
| Wheels | Four independent wheel assemblies: tyre, five-spoke Y rim, rotor, caliper |
| Clearance assumption | 0.15 – 0.28 mm at rotating joints; 0.20 mm axle/hub; 0.24 mm hood gap |

## Project layout (full cloud delivery)

```
cad/                 parametric CadQuery source, renderer, validation and build scripts
stl/                 final print-ready STLs (watertight)
  00_reference_not_printed/   N20 motor envelope only – do not print
  01_body_shell/              body shell, hood, 4 glass parts
  02_exterior_trim/           39 trim, grille, lamp, mirror, badge, exhaust parts
  03_engine_bay/              8 grouped engine and engine-bay STL files
  04_chassis_drivetrain/      pan, cradle, axles, driveshaft, crown, pinion, couplings
  05_wheels/                  tyres, rims, rotors, calipers
  06_hood_hinges_latch/       hinge bases, arms, snap pins, latch posts
step/                 STEP assemblies (full, body+hood, engine, drivetrain, wheels, hinges)
renders/              17 final inspection renders of the exported CAD
docs/                 design & QA report, assembly instructions, mesh validation, QA metrics
references/           photos and blueprints used for visual comparison only
```

The full STEP assemblies are large (the complete assembly is 228 MB; `body_and_hood.step` is 91 MB) and are kept in the Freebuff cloud workspace.

## Using the model

1. Read `docs/ASSEMBLY_INSTRUCTIONS.md` for print orientation, supports, print order, glue/magnet steps and clearances.
2. Slice the STLs in `stl/` (0.4 mm nozzle, PLA/PLA+; 0.12 mm layers for trim and grille bars, 0.16 – 0.20 mm for shell, pan and engine, 0.08 mm for the crown gear/pinion if your printer can).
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
```

Python dependencies: `cadquery`, `trimesh`, `numpy`, `scipy`, `shapely`, `pillow`, `moderngl`, `pyrender`, `manifold3d` (mesh repair).

## Documentation

- `docs/DESIGN_AND_QA_REPORT.md` — modelling methods, iteration log, verification matrix, limitations, physical test plan.
- `docs/ASSEMBLY_INSTRUCTIONS.md` — print settings, orientation, sub-assemblies, hinge/motor steps.
- `docs/mesh_validation_report.md` — per-file STL results.
- `docs/QA_METRICS.json` — machine-readable dimensions, clearances and counts.

## Limitations in brief

The exterior is a stylised approximation, not an OEM-accurate surface model: the roof/greenhouse is rounder and taller, the side glass smaller, the headlamps less angular and the rear deck/spoiler higher than the production 2016 SS. Headlamp/taillamp lenses are appliqué parts on the closed shell. The engine is static and not connected to the motor; rotors and calipers are cosmetic. The N20 envelope is a reference only and real motors vary. Printability, snap fits, magnets, gear strength and running under motor torque have **not** been physically tested.

## Attribution

Unofficial fan-made model; not affiliated with or endorsed by General Motors. "Chevrolet", "Camaro" and "SS" are GM trademarks. Reference images in `references/` belong to their respective authors and are used only for visual study. OpenCascade, trimesh, Manifold and custom Python scripts were used to create the CAD, code and renders.
