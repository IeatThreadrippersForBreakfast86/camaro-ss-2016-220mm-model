# Pass 11 update — shape version 6 (2026-12-31)

**This file supersedes the Pass 10 "current" block in `docs/DESIGN_AND_QA_REPORT.md`
and the Pass 10 notes in `docs/PRINT_IN_PLACE.md`, `docs/PRINT_IN_PLACE_QA_ADDENDUM.md`,
`docs/RENDER_NOTES.md` and `docs/ASSEMBLY_INSTRUCTIONS.md` where they differ.** The
cloud workspace copies of those files were refreshed in place; this page is the
GitHub-side record of the same change. **No physical print or physical test has been
made — all results are CAD and STL mesh checks.**

## What changed (user finding: the model still did not read as the real 2016 SS)

* **`cad/body_shape.py` — wide, flat tail.** `STATION_X` now ends at X 219.6 mm. Tail
  tables rewritten: bumper face at X 219.6 mm, half-width about 30 – 33 mm (the top
  blueprint taper to 13.8 mm at X 219 mm looks wrong against the rear reference photo,
  where the body stays wide and the lamps reach 93 – 94 % of the half width); tail
  face leaning back from X 217.2 at Z 41 mm to X 219.6 at Z 35 mm; spoiler lip peak
  50.65 mm at X 216.2 mm, falling to 35.8 mm at the tail cap.
* **`cad/body_shape.py` — wider roof and windshield.** Roof half-width 28.6 mm at
  X 124 mm (R_YZ +0.8 to +1.1 mm over X 84 – 189 mm); windshield half-width up to
  27.2 mm at X 90.5 mm (header 24.2 mm at X 100.2 mm). Inner cavity ends at X 217.7 mm
  so the nose and tail plates stay closed.
* **`cad/body.py`.** Rear glass X 155 – 192 mm; side glass DLO X 96 – 158.6 mm,
  Z 44.9 – 58.3 mm with B-pillar; hood blank bottom Z 32.55 mm (0.25 mm above the
  body hood-cut ledge at Z 32.3 mm); new `TAILLIGHT_POLY_R` wrapping the wide tail
  corners; outer loft built with `n_extra=0` (valid single solid, 667 207 mm³).
* **`cad/exterior.py`.** Slim upper grille slot (Z 29.2 – 31.5 mm, 4 horizontal slats
  + backing); wide lower grille (Z 14.8 – 26.2 mm, 9 slats + backing, red SS badge);
  corner intakes (Z 18.0 – 28.4 mm, 6 slats per side + backings + LED blades); slim
  wrap-around headlamp lenses with DRL strips; twin LED tail lamps and reverse lamps
  on a wide black tail panel; gold bowtie + surround (front centre Z 29.75 mm);
  licence plate recess (X 217.9 – 219.8 mm) and plate (X 219.30 – 219.92 mm); solid
  rear diffuser (prism to X 220.0 mm) with 5 fins; four exhaust tips (Y ±24.8 and
  ±31.2 mm, Z 15.6 mm) with dark inner pipes; door handles, fuel door and side trim
  re-fitted to the narrower body. Grille bars are now built as one closed horizontal
  slat per row (`_lattice`): lower grille 9 solids (225.4 mm³), upper grille 4 solids
  (50.7 mm³), intakes 12 solids (33.5 mm³) — all watertight. (The earlier crossing-bar
  grid produced touching faces that could not be meshed cleanly.)
* **Overlap / sliver fixes.** Hood blank bottom Z 32.55 mm (hood-body overlap
  11.5 → 0 mm³); upper grille backing limited to the slot (hood overlap 26.7 → 0 mm³);
  front liner top Z 31.9 mm (4.1 → 0 mm³); front emblem centre Z 29.75 mm (removed a
  nose-crest sliver that caused one non-manifold edge in the one-piece mesh);
  print-in-place weld bridges clipped at X = 220.0005 mm so the one-piece STL ends at
  X = 220.0 mm (this is the only change in `cad/print_in_place.py` since Pass 10:
  one extra `boxm(220.0005, 235.0, -60, 60, -5, 80)` clip box).
* **Standalone `stl/06_hood_hinges_latch/` parts:** unchanged from Pass 10
  (pivot X = 78.20 mm, Z = 44.55 mm, Y = ±21.80 mm).

## Results (rebuilt 2026-12-31, shape version 6, CAD checks only)

* **STL set:** 86 files (85 printable + 1 reference); **84 OK, 1 repaired by the
  validator (hood), 0 issues**; 14 STLs rebuilt in the Manifold pre-pass;
  `body_shell.stl` 50 040.6 mm³, 1 watertight component. 46 exterior trim parts
  (was 41). Per-file table: `docs/mesh_validation_report.md`.
* **Assembly bounds:** X 0.00 – 220.00, Y −44.70 to +44.70, Z 0.00 – 61.60 mm →
  **220.00 × 89.4 × 61.6 mm**; wheelbase 129.3 mm; tyres 32.24 mm front / 32.06 mm
  rear; engine under closed hood min 3.64 mm; engine-bay dress-up min 1.55 mm.
  Machine-readable: `docs/QA_METRICS.json`.
* **Print-in-place STLs:** closed **220.00 × 89.4 × 61.6 mm**, hood-open 52°
  **220.00 × 89.4 × 96.75 mm**; 9 closed watertight bodies; 47.83 MB each
  (45.6 MiB); 956 622 faces; total solid volume 136 170.3 mm³ → about 168.9 g PLA at
  100 %; **0.0 mm³ overlap in all 36 body pairs**; hood swing 0.0 mm³ at 0 / 10 / 20 /
  30 / 40 / 52°; re-imported closed STL watertight, 9 positive components, 0 cavity
  shells; static group 56 weld bridges; latch cup top Z 33.51 mm, hood magnet boss
  bottom Z 34.06 mm (0.55 mm magnet gap). Machine-readable:
  `docs/PRINT_IN_PLACE_METRICS.json` (cloud workspace).
* **Downloads:** `downloads/public/camaro_ss_2016_print_in_place.zip` (19 351 399 B)
  and `…_hood_open.zip` (19 356 389 B), each with one 47.8 MB STL. Site page:
  `downloads/public/index.html` (preview:
  https://camaro-ss-stl-download-t1qxy7-preview.freebuff.site/).
* **Renders:** `renders/01_…` to `17_…` and the five `print_in_place/pip_*.png`
  images were regenerated from this STL set and inspected: wide flat tail,
  wrap-around tail lamps, black panel with bowtie and plate recess, diffuser with
  quad tips, wider roof and windshield, side DLO with B-pillar, slim upper slot with
  wide lower grille, corner intakes and slim headlamps.

## Still true / still open

* The exterior remains a table-lofted CadQuery approximation, not an OEM surface.
  Known differences: blocky tail lamp lenses / LED strips / bowtie; plain lower rear
  bumper under the lamps (diffuser covers the lower part); simple headlamp skins with
  no projector optics; flat splitter blade; no interior; static engine not connected
  to the motor; cosmetic rotors and calipers; the N20 envelope is a reference only.
* Printability, snap fits, magnets, gear strength and running under motor torque
  have **not** been physically tested. The horizontal axles and driveshaft captured
  inside the fused body are the main FDM risk.
