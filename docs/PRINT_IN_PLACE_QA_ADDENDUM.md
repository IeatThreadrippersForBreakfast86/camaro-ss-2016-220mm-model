# QA addendum — Pass 8: one-piece print-in-place model

> **Pass 11 (shape version 6) update — current numbers.** The one-piece model was
> rebuilt on 2026-12-31 from the shape version 6 STL set (wide flat tail, wider roof
> and windshield, refitted trim): closed **220.00 × 89.4 × 61.6 mm**, hood-open 52°
> **220.00 × 89.4 × 96.75 mm**, 9 closed watertight bodies, 47.83 MB, 956 622 faces,
> **0.0 mm³** overlap in all 36 body pairs and 0.0 mm³ at all six sweep angles,
> solid volume 136 170.3 mm³ (about 168.9 g PLA at 100 %), 56 weld bridges in the
> static group, re-imported closed STL watertight (9 positive components, 0 cavity
> shells). Hinge layout unchanged from Pass 10 (pivot X = 78.20 mm, Z = 44.55 mm,
> |Y| = 21.80 mm; latch cup top Z 33.51 mm, hood magnet boss bottom Z 34.06 mm,
> 0.55 mm magnet gap). No physical print has been made. The Pass 10 and Pass 8 text
> below is kept as history; where it differs, this block and
> `docs/PRINT_IN_PLACE_METRICS.json` apply.
>
> **Pass 10 (shape version 5) update — earlier numbers.** The one-piece model was
> rebuilt on 2026-12-31 from the shape version 5 STL set: closed **220.00 × 89.2 ×
> 61.6 mm**, hood-open 52° **220.00 × 89.2 × 96.2 mm**, 9 closed bodies, 38.2 MB,
> 763 320 faces, worst pair overlap **0.0176 mm³** (static × hood, the same at all
> six sweep angles; 0.0 mm³ for every other pair), solid volume 134 127.3 mm³
> (about 166.3 g PLA), hinge pivot **X = 78.20 mm, Z = 44.55 mm, |Y| = 21.80 mm**,
> pedestals X 76.40 – 78.20 mm / Z 41.70 – 44.55 mm, hood pad X 71.40 – 73.20 mm /
> Z 40.55 – 41.80 mm, latch cup top Z = 33.75 mm, cowl channel X 69.50 – 78.90 mm /
> Z 39.80 – 45.40 mm. The standalone `stl/06_hood_hinges_latch/` parts were
> regenerated to the same inboard hinge layout. No physical print has been made.
> The Pass 8 text below is kept as history; where it differs, the Pass 10 numbers
> and `docs/PRINT_IN_PLACE_METRICS.json` apply.

This addendum belongs to `docs/DESIGN_AND_QA_REPORT.md` (the GitHub copy of the main
report predates Pass 8) and to the print-in-place deliverable in `print_in_place/`.
Full guide: `docs/PRINT_IN_PLACE.md`. Metrics: `docs/PRINT_IN_PLACE_METRICS.json`.

**Requirement.** Deliver the whole vehicle as one print-in-place assembly.

**Pipeline.** `cad/print_in_place.py` loads the repaired STL set, places every part in
vehicle coordinates, fuses the static group with 38 internal weld bridges, fuses the
hood with vent inserts/louvers and new hinge arms, fuses rotor-to-rim in each wheel,
crown-to-rear-axle, pinion/coupling-to-driveshaft, then exports one STL for the closed
hood and one for the hood at 52° (recommended FDM pose). Calipers are omitted.

**Results.**

| Check | Result |
|---|---|
| Files | `print_in_place/camaro_ss_2016_print_in_place.stl`, `print_in_place/camaro_ss_2016_print_in_place_hood_open.stl` (38.2 MB each at Pass 10; 34.6 MB at Pass 8) |
| Bodies in one STL | 9 watertight closed bodies (static, hood, 4 wheels, front axle, rear axle + crown, driveshaft + pinion + coupling) |
| Bounds closed / hood open | 220.00 × 89.44 × 62.55 mm / 220.00 × 89.44 × 94.75 mm (re-measured on the Pass 9 shape version 4; at Pass 8 they were 62.71 / 93.75 mm) |
| Re-imported closed STL | watertight, 9 positive components, 0 cavity shells, 691 460 faces |
| Pairwise overlap, all 36 pairs | 0.0 mm³ |
| Hood vs static at 0°, 10°, 20°, 30°, 40°, 52° | 0.0 mm³ at every angle |
| Crown ↔ pinion at rest | 0.349 mm minimum distance (OCCT BRepExtrema) |
| Solid volume / PLA mass at 100 % | 140 826.2 mm³ / ≈ 174.6 g before supports |

**Interferences found in the assembled multi-part geometry and fixed in the one-piece
build.**

* Old hinge arms at Y = ±26.55 mm are outboard of the real hood corner (hood half-width
  ≈ 23 mm at the cowl): arm web pierced the cowl (7.4 mm³/side), arm barrel and pin hit
  the raised base pad (2.6 and 0.26 mm³/side), and the arm pads were mostly bonded to
  the cowl, not the hood. Replaced by a new inboard print-in-place hinge at
  |Y| = 21.80 mm (pivot unchanged at X = 75.45, Z = 48.20): lug bore r = 1.25 mm,
  fused pin r = 1.05 mm (0.20 mm radial clearance), arm pad fused inside the real hood
  wall, 0.10 mm axial gap to each capture head, cowl channel X 67.5 – 76.9 mm,
  Y = hinge ± 0.86 mm, Z 42.6 – 48.8 mm. The standalone `stl/06_hood_hinges_latch/`
  parts are superseded and have not been regenerated.
* Hood magnet bosses vs latch posts 1.17 mm³ → latch posts trimmed at Z = 31.12 mm.
  After the Pass 9 redesign the cup top sits 0.55 mm below the hood boss bottom
  (31.67 mm) and 0.20 mm below the sloping hood underside at the cup rim.
* Front axle passed through the static engine sump 65.3 mm³ → r = 1.65 mm clearance
  tunnel through the sump at (X = 44.0, Z = 16.12), 0.35 mm radial clearance on the
  r = 1.30 mm axle.
* Strut towers reached into the front tyres 39.0 mm³ per side → wheel-sweep reliefs
  (+0.32 mm over tyre radius) cut in the static group; tower bases scalloped.
* Fusing pan and body closed the drivetrain from below → bottom motor tunnel
  X 93.95 – 120.20 mm, Y −4.45 – 7.95 mm, Z 6.60 – 16.75 mm; N20 motor is pushed in
  from below and hot-glued to the cradle walls. Cradle floor under the motor is removed.
* Calipers omitted; rotors fused into the wheels; 3 mm coupling fused to the driveshaft
  (rebuild with `PIP_COUPLING=2mm` or `4mm` for other motor shafts).

**Limitation.** Print-in-place feasibility is checked in CAD only; **no physical print
or test exists**. The horizontal axles and driveshaft captured inside the fused hollow
body cannot get removable supports and are the main FDM risk; hinge pins carry the
same risk at smaller scale. The hood-open variant is recommended for printing because
it opens the engine bay for support removal. If the drivetrain shafts fuse, the
multi-part kit in `stl/` is the fallback. Details and print guidance:
`docs/PRINT_IN_PLACE.md`.
