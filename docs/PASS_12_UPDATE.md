# Pass 12 update — body and hood rebuilt from a public 2016 Camaro SS reference model

Date: 2026-12-31. This pass replaces the lofted body shell and hood of Pass 11 with a
printable shell derived from a real 2016 Camaro SS 3D model, and rebuilds the
print-in-place model on top of it.

## Source and licence

- Model: `FGMEMBERS/CamaroSS16` (GitHub, GPL-3.0), a FlightGear 2016 Chevrolet Camaro SS
  model in AC3D format (`Models/CamaroSS16.ac`, about 185,000 faces).
- Downloaded 2026-12-31, converted to OBJ with `work/ac2obj.py`.
- The reference is a game model, not a scan. It has the true 2016 SS outer shape: nose with
  the bowtie, slim lamps, hood crease, fastback roof, wide tail, spoiler lip, diffuser and
  quad tips.
- Because the source is GPL-3.0, this derived model must keep GPL-3.0 and credit
  FGMEMBERS/CamaroSS16.
- Previews: `references/fg_camaro_ss16_*.png`.

## Pipeline (Blender 4.2 + trimesh/manifold)

1. `work/fg_build.py`: import the reference objects (Body, Base, doors D1–D3, left, Right,
   Windows, Logo, Light), drop parts outside |Y| > 47 mm, scale 39.0 mm per unit (length
   220.00 mm), weld, keep only outer faces (5-ray test from outside), solidify 1.9 mm
   inward, morphological close (0.6 mm), voxel union at 0.6 mm, smooth, normalise X to
   0..220.00, centre Y.
2. `work/fg_cuts.py`: wheel-arch cuts (radius tyre + 0.55 mm), floor cut at Z = 0.15 mm,
   hood cut-out with a plan polygon prism (shut gap 0.24–0.38 mm), all in trimesh with the
   manifold engine. The body is cut from Z = 30.0 mm up, the hood from Z = 30.6 mm up, so
   the two flat cut faces have a 0.6 mm vertical gap under the hood and never touch.

Results: `stl/01_body_shell/body_shell.stl` (653,808 faces, 72,832 mm³, watertight),
`stl/01_body_shell/hood.stl` (52,746 faces, 4,602 mm³, watertight, Z 30.6–39.69).
The outer-face filter checks five ray directions per face, so lamp recesses, door handles
and grille stay closed.

## Print-in-place model (Pass 12)

`cad/print_in_place.py` changes:

- Loads the new body and hood; no separate glass or trim parts.
- Inner parts (pan, cradle, latch posts, engine) are clipped with five body copies scaled
  0.5–3 % inward about points in the cavity. Every wall then sits 0.3–0.5 mm outside the
  cut, so no part cap lies on the shell wall and the static body stays watertight after an
  STL reload. The pan tail tongue is cut off at X = 196.5 (hidden in the shell, clear of
  the rising rear floor). `engine_bay_details` (small airbox/shroud/battery bits) does
  not fit the new nose and is left out of Pass 12.
- Cowl hinge, pivot X = 68.80, Z = 38.20, |Y| = 22.0 mm: cowl channel, capture-head
  pockets and a pin bore r 1.25 through the cowl, all re-cut after bridging; lug bores
  r 1.25 on pins r 1.05 (0.20 mm radial clearance). The head of each pin is captured in
  its pocket (0.10 mm end gap).
- Weld bridges are round bars, and every bridge is clipped by the closed hood and its
  0.35 mm clearance copy, so no bridge can stick into the hood. Tiny floaters under 5 mm³
  (a cut-off exhaust tip) are dropped instead of bridged.
- Wheel-arch cutters r = tyre + 0.55 mm; axle clearance tunnels r 2.2 mm through the
  wheel wells. Static clip boxes at |Y| = 43.95.

Metrics (`docs/PRINT_IN_PLACE_METRICS.json`):

- 9 bodies: static, hood, 4 wheels, front axle, rear axle + crown, driveshaft + pinion +
  coupling. 1,201,026 faces. Hood group is one connected solid (hood + 2 hinge arms).
- Closed model: 220.00 × 87.90 × 55.03 mm; hood open 52°: 220.00 × 87.90 × 79.87 mm.
- Solid volume 125,571 mm³, about 155.7 g PLA. Static 95,907 mm³ (739,848 faces) with
  12 weld bridges; hood group 4,666 mm³ (55,886 faces).
- Pair overlap: 0.0 mm³ in all 36 pairs. Hood sweep overlap with static: 0.0 mm³ at
  0°, 10°, 20°, 30°, 40° and 52°.
- Re-import of the closed STL: **watertight True**, 9 shells (9 positive, 0 cavity),
  1,201,026 faces. The hood-open STL also re-imports watertight with 9 shells.
- Downloads in `downloads/public/`: `camaro_ss_2016_print_in_place.zip` (25.5 MB),
  `..._hood_open.zip` (25.5 MB), `.stl.gz` (25.5 MB each); each STL is 60.05 MB.

### Previews (Blender renders of the final STL)

- `renders/pass12_front34.png`, `pass12_side.png`, `pass12_rear34.png`: closed STL, top views.
- `renders/pass12_bottom34.png`, `pass12_bottom.png`, `pass12_bottom_rear34.png`: closed
  STL from below. The underside is a closed floor; the driveshaft is not visible from below.
- `renders/pass12_cut_side.png`, `pass12_cut_detail.png`, `pass12_cut_rear34.png`,
  `pass12_cut_bottom.png`: cutaway with the left side removed at Y = -8 mm (rear axle group at
  Y = -10 mm), built by `work/pip_cut_prep.py` from the 9 group STLs and rendered by
  `work/bl_pip_views.py`. Colours: orange = driveshaft + pinion + coupling, blue = rear axle
  + crown gear, green = front axle, grey = static, dark = wheels.

### Drivetrain check from the previews

- The driveshaft group passes through three pan bearing pillars and the pinion sits
  0.45 mm (vertex) from the crown gear; no static part touches it (pair overlap 0.0 mm³).
- The N20 reference envelope (not printed) fits its pocket with no static overlap
  (0 of 4000 sampled surface points inside the static) and its shaft axis (Y 1.75,
  Z about 21.6 mm) lines up with the coupling bore centre (Y 1.75, Z 21.70 mm).
- **Defect found:** the new shell floor closes the bottom of the old motor tunnel. At
  Z = 1.5 mm, 91 % of the tunnel footprint (X 94.0 - 120.2, Y -4.45 - 7.95) is solid, and no
  10 x 12 mm vertical column is free through the footprint. The N20 motor cannot be pushed
  in from below in this STL. Fix: extend the tunnel cut down to Z = 0 through the shell
  floor, then rebuild and re-check.

## Not done / known gaps

- No physical print or test.
- `engine_bay_details` is omitted from the Pass 12 print-in-place model.
- No hood latch magnets: latch posts are clipped inside the shell and have no boss on the
  hood.
- The multi-part CAD scripts (`cad/build_all.py`, `cad/exterior.py`, `cad/hood.py`) still
  build the Pass 11 body; they do not regenerate the Pass 12 shell. Use
  `work/fg_build.py` + `work/fg_cuts.py` for the shell.
- The bottom motor tunnel is blocked by the new shell floor (see above): the N20 cannot be
  pushed in from below in this STL.
- `renders/pass12_front34.png`, `pass12_side.png`, `pass12_rear34.png` (also in
  `downloads/public/`): Blender renders of the closed Pass 12 print-in-place STL.
