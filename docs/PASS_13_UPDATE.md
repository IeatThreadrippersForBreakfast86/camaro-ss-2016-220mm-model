# Pass 13 update — motor tunnel through the floor, snap-in hatch cover and RC electronics compartment

Date: 2026-12-31. This pass fixes the Pass 12 defect (the shell floor closed the bottom
of the motor tunnel) and adds an electronics compartment for an RC conversion
(microcontroller + battery), closed by a separately printed snap-in hatch cover.

## 1. Motor tunnel open from the bottom

`MOTOR_TUNNEL` in `cad/print_in_place.py` is now X 84.90 – 122.20, Y −4.45 – 7.95,
Z −0.50 – 27.20 mm (was Z −0.50 – 16.75 in the first Pass 13 draft, and Z 6.60 – 16.75
in Pass 12). The cut now goes through the new shell floor, the pan and the full height
of the cradle front end wall, so the N20 motor pocket is open from below.

Checks (CAD only):

- 360 vertical rays inside the tunnel footprint from Z 0.30 up: 0 static hits below
  Z 27.18.
- N20 reference envelope (not printed), 3000 surface points: 0 inside the static at
  the installed pose, at slide −2 / −4 / −6 mm, at the start pose −7 mm, and at raise
  poses −1 / 0 / +1 / +2 / +3 mm at the start position.
- Insertion path: raise the motor body at X 85.4 – 115.0 through the tunnel, slide +7 mm
  along X at final Z so the shaft enters the coupling bore (3 mm default).
- Static group stays one watertight solid (11 weld bridges, 99,925.8 mm³).

## 2. Electronics compartment (static, inside the shell)

Two spaces behind the cabin, added to the static body:

| Space | Bounds | Floor | Room | Fits (CAD fit box) |
|---|---|---|---|---|
| ESP32 tray (over the driveshaft) | X 130.0 – 190.0, Y ±25.5 | shelf top Z 26.80 (shelf 25.40 – 26.80, 2 legs at X 148 – 151, Y ±16 – 20, fused to the wheel-well walls) | roof inner 42.4 – 53.5 → min height 15.6 mm | ESP32-DevKitC V4 envelope 54.4 × 27.9 × 11.0 at X 132.0 – 186.4, Y ±13.95, Z 26.8 – 37.8: overlap with static 0.0000 mm³ |
| Battery bay (behind the rear axle) | X 190.8 – 208.5, Y ±24.8 | bay floor plate top Z 11.40 (plate X 177.6 – 211.0, Y ±25.0, Z 8.60 – 11.40) | roof relief flat at Z 38.6 (2.0 mm roof left) → min height 27.4 mm | 9 V PP3 on its long edge 17.5 × 48.5 × 26.5 at X 190.9 – 208.4, Y ±24.25, Z 11.4 – 37.9: overlap with static 0.0000 mm³ |

Room cuts: `TRAY_CUT` X 130 – 190, Y ±21, Z 25.30 – 40.0; `BAY_CUTS` X 190.8 – 194.0
Y ±24.8, X 194.0 – 208.5 Y ±29.0 (both Z 11.30 – 36.0 / 34.5, cut before the plate is
fused) and a roof relief cut X 193.0 – 208.5, Y ±24.6, Z 36.90 – 38.60 (removes the
inner panel that dipped to Z 37.5 over the battery top). Free-space grids (3-ray
jittered parity test): battery bay envelope 4928 / 4928 free, ESP32 tray envelope
2352 / 2352 free, shelf room 2550 / 2550 free, door shaft 2560 / 2560 free.

## 3. Snap-in door and separately printed cover

Underside, rear (behind the axle, between the rear wheels):

- Hatched opening in the floor + pan: `HATCH_OPEN` X 180.0 – 202.5, Y ±21.0
  (22.5 × 42.0 mm), cut Z −0.5 – 11.70.
- Frame pad fused to the floor: X 176.0 – 206.0, Y ±24.0, Z 0.15 – 4.80; flat seat
  X 177.5 – 204.0, Y ±22.5, Z −0.50 – 2.55 (0.15 mm deep rim), finger notch
  X 175.0 – 178.5, Y ±4.0, Z −0.50 – 1.45.
- Cover STL: `print_in_place/electronics_hatch_cover.stl` — separate print, 116 faces,
  4,560.8 mm³, watertight, 1 body, 27.3 × 44.8 × 14.45 mm
  (X 177.6 – 204.9, Y ±22.4, Z 0.15 – 14.60):
  - plate 2.38 mm thick (Z 0.15 – 2.53) with 0.1 mm side gap in the seat and 0.02 mm
    gap under the seat ceiling;
  - plug 17.3 × 41.4 mm rising 2.2 mm into the opening (0.3 mm gaps);
  - two cantilever snap arms 0.9 × 7.0 mm on the front (−X) edge, flex length 12.2 mm,
    barbs hook over the bay floor ledge at Z 11.40 with a 0.02 mm vertical gap;
  - two fixed toes on the rear (+X) edge (1.5 × 6.6 × 0.9 mm) that slide into grooves
    in the frame pad rear rim (0.05 mm top/bottom clearance, 0.3 mm end clearance).
  - Snap fit estimate (beam, E = 2500 MPa): 1.59 N per arm at 0.9 mm deflection,
    3.18 N for the pair, 20.5 MPa bending stress.
- Fitted cover vs static: overlap 0.0000 mm³; 1500 cover surface samples: 0 inside the
  static, closest gap 0.020 mm; fitted cover vs ESP32 fit box 0.0000 mm³; fitted cover
  vs 9 V fit box 0.0000 mm³.

## 4. Pipeline and metrics

- `cad/print_in_place.py`: new constants `MOTOR_TUNNEL`, `HATCH_*`, `BAY_PLATE`, `SHELF`,
  `SHELF_LEGS`, `TRAY_CUT`, `BAY_CUTS`; new helpers `prism_xz`, `hatch_additions`,
  `hatch_cutters`, `snap_arm`, `build_hatch_cover`, `inside_count`; new checks and the
  `hatch_compartment` block in `docs/PRINT_IN_PLACE_METRICS.json`.
- Independent check: `work/verify_p13.py` (log `work/verify_p13.log`).
- Preview helpers: `work/pip_cut_prep.py`, `work/pip13_prep.py`, `work/bl_pass13_views.py`,
  `work/bl_pass13_cover.py`.

Metrics (`docs/PRINT_IN_PLACE_METRICS.json`):

- 9 bodies: static, hood, 4 wheels, front axle, rear axle + crown, driveshaft + pinion +
  coupling. Closed STL 220.00 × 87.90 × 55.03 mm, 59.18 MB, 1,183,596 faces.
- Static 99,925.8 mm³ (722,418 faces, 11 weld bridges). Total solid 129,589.5 mm³
  (about 160.7 g PLA at 100 %).
- Pair overlap 0.0 mm³ in all 36 pairs; hood sweep 0.0 mm³ at 0 – 52°.
- Re-import of the closed STL: watertight True, 9 bodies (9 positive, 0 cavity);
  hood-open STL also watertight with 9 bodies.
- Downloads in `downloads/public/`: `camaro_ss_2016_print_in_place.zip` (25.07 MB),
  `..._hood_open.zip` (25.09 MB), `.stl.gz` for both, `electronics_hatch_cover.zip`
  (1 KB) and `electronics_hatch_cover.stl.gz`.

## 5. Previews (Blender renders of the final STLs)

- `renders/pass13_bottom.png`, `pass13_bottom_rear34.png`: closed STL from below with
  the red cover fitted and the orange N20 reference envelope in the tunnel.
- `renders/pass13_hatch_closed.png`: close-up of the fitted cover, frame pad and finger
  notch.
- `renders/pass13_tunnel.png`: view into the tunnel opening from below (motor inside).
- `renders/pass13_cut_side.png`, `pass13_cut_detail.png`, `pass13_cut_rear34.png`,
  `pass13_cut_compartment.png`: cutaway (left side removed at Y = −8 mm) with mock
  ESP32 board (green, 54.4 × 27.9 × 11) on the shelf and mock 9 V battery (blue,
  17.5 × 48.5 × 26.5 on edge) in the bay.
- `renders/pass13_hatch_cover_top.png`, `pass13_hatch_cover_bottom.png`: the separate
  cover part alone (inner face: plug, two snap arms, two toes; outer face: plain plate).

## 6. Not done / limits

- No physical print or test. Snap force and stiffness are beam estimates, not measured.
- Fit boxes prove compartment volume, not an insertion motion: the 22.5 × 42 mm door
  opening is smaller than the 54.4 × 27.9 mm ESP32 board footprint and than the
  17.5 × 48.5 mm 9 V on-edge footprint, and the 27 mm high bay is too low to turn a
  54 mm long part after passing it edge-on. Through this opening you can reach the
  compartment with small boards and packs (for example ESP32-C3 SuperMini / XIAO
  size boards and small flat LiPo packs, or reach the wiring of the tray); putting the
  full-size DevKitC V4 on the tray or the 9 V on edge in the bay is not shown as a
  collision-free path. Make the opening larger if full-size parts must pass.
- No wire holes, switch hole or battery retainer are modelled; wires run through the
  open door shaft.
- Roof over the bay was thinned locally to 2.0 mm for the roof relief cut.
