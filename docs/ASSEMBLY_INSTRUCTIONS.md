# Assembly instructions — 220 mm 2016 Chevrolet Camaro SS (Creality K2 Combo, 0.4 mm nozzle, PLA/PLA+)

> **One-piece model:** a complete **single-STL print-in-place** version of the car is in `print_in_place/` — see `docs/PRINT_IN_PLACE.md`. This page describes the multi-part kit in `stl/`. **Pass 11 (shape version 6) status:** the whole STL kit was re-exported for the reshaped body (wide flat tail, wider roof and windshield, refitted lamps, grille slats, diffuser and exhaust; 220.00 × 89.4 × 61.6 mm, 46 exterior trim parts). The standalone hinge parts in `stl/06_hood_hinges_latch/` keep the Pass 10 inboard layout (pivot X = 78.20 mm, Z = 44.55 mm, Y = ±21.80 mm, arm pad X 71.3 – 75.0 mm, Y 21.2 – 22.4 mm) that the print-in-place model also uses; latch posts are current. Mesh validation of the rebuilt set: 86 files (85 printable + 1 reference), 84 OK, 1 repaired by the validator, 0 issues.

Read this whole page once before printing. This kit is made of separate printable STLs; every mechanical joint is made from separate printed parts, and the hood is held with removable pins and small magnets.

> **Status of the information in this file:** dimensions and clearances below come from the CAD model and geometric clearance checks. No physical print or test has been carried out in this project. See `DESIGN_AND_QA_REPORT.md` for the distinction between modelled, clearance-checked and physically tested.

---

## 1. Files and print orientation

All STL paths are relative to `stl/`. Units are millimetres.

| Folder | Part | Print notes |
|---|---|---|
| `01_body_shell/` | `body_shell.stl` | Large sculpted shell. Print in the shown (upright) orientation with tree supports inside the wheel arches, windows, nose and rear; 0.16 mm layers, 3 walls, 10–15 % infill, brim. Sand the hood and wheel-arch edges after printing. |
| | `hood.stl` (hood + two magnet bosses) | Curved thin panel. Print with supports under the underside / edges (tree supports recommended). The magnet pockets face the engine bay. |
| | `glass_windshield.stl`, `glass_rear.stl`, `glass_side_L.stl`, `glass_side_R.stl` | Thin glazing panels. Print from clear/transparent or smoke filament, 0.12–0.16 mm layers, or cut from 0.5 mm clear PET sheet using the STLs as templates. |
| `02_exterior_trim/` | 41 trim parts (curved lattice grilles, bars, LED strips, corner-wrapping headlight lenses with DRL strips, splitter, rocker skirts, dark door shut lines, handles, mirror shells, badges, side markers, fuel door, vent inserts/louvers, shark fin, wipers, slim tail lenses, reverse lamps, rear panel, licence plate, diffuser, fins, quad exhaust tips) | Mostly thin appliqué skins and small detail parts. Print flat as convenient (re-orient in the slicer); 0.12–0.16 mm layers, 2–3 walls. Paint before gluing. |
| `03_engine_bay/` | `engine_block.stl`, `engine_mounts.stl`, `engine_heads.stl`, `engine_intake.stl`, `engine_accessory_drive.stl`, `engine_serpentine_belt.stl`, `engine_headers_exhaust.stl`, `engine_bay_details.stl` | Static LT1 and bay dress-up. Print each grouped file as one job with tree supports where needed (exhaust runners, intake runners, hangers, strut towers). 0.12–0.16 mm layers. |
| `04_chassis_drivetrain/` | `chassis_pan.stl` | Flat, no supports except minor bridging; 0.2 mm layers, 4 walls. |
| | `motor_cradle.stl` | Upright as exported; small overhang for the side pocket; 0.16 mm layers, 4 walls. |
| | `front_axle.stl`, `rear_axle.stl`, `driveshaft.stl`, `drive_pinion.stl`, `crown_gear.stl`, `motor_coupling_2mm.stl`, `motor_coupling_3mm.stl`, `motor_coupling_4mm.stl` | Already re-oriented upright (rotation axis = Z) for printing. 0.12 mm layers, 4 walls, 100 % infill for axles/shafts/pinion/couplings. Print all three couplings, or only the one matching your motor shaft. `crown_gear` is a 24-tooth face gear. |
| `05_wheels/` | `wheel_front_tire.stl`, `wheel_rear_tire.stl`, `wheel_front_rim.stl`, `wheel_rear_rim.stl`, `brake_rotor_front.stl`, `brake_rotor_rear.stl`, `brake_caliper_front.stl`, `brake_caliper_rear.stl` | Print as exported: wheel axis = Z, outer face up. Tyres 0.16 mm layers, 3 walls; rims 0.12–0.16 mm layers with fine supports under the rim lip if needed; rotors flat; calipers flat. |
| `06_hood_hinges_latch/` | `hinge_base_L/R.stl`, `hinge_arm_L/R.stl`, `hood_latch_posts.stl` | Hinge bases/arms print in the shown orientation with a small tree support under the arm web; 0.12 mm layers, 4 walls, 100 % infill. Latch posts upright. |
| | `hinge_pin_L/R.stl` | Already rotated upright (upright pin). 0.10–0.12 mm layers, 100 % infill; the four slotted barb fingers are flexible. Print a spare pair. |
| `00_reference_not_printed/` | `N20_motor_REFERENCE_NOT_PRINTED.stl` | Reference envelope of the recommended N20 6 V gearmotor only. **Do not print.** |

**Recommended filament:** PLA or PLA+ for everything. PETG is a good alternative for the hinge pins and axles. Do not scale the STLs; the model is exactly 1:1 for 220 mm overall length.

---

## 2. Recommended tools and consumables

- Flush cutters, needle files, 400–800 grit paper, tweezers.
- Cyanoacrylate (CA) or plastic cement for trim and static assemblies; hot-glue gun for the motor and serviceable joints.
- Two 3 × 1 mm neodymium disc magnets (optional but recommended for the hood retention).
- Optional: four M2 × 6 mm self-tapping screws for the motor cradle; a few dots of removable hot glue or tape for the pan rim.
- Optional 6 V battery box/switch and thin wire for the motor (not part of the printed model).

---

## 3. Sub-assemblies

### 3.1 Chassis pan, final drive, driveshaft and motor

1. **Rear axle + crown gear.** Slide `crown_gear.stl` onto the double-D section of `rear_axle.stl` so the hub is near the axle centre. The hub D-bore and the shaft have about 0.15 mm clearance on the flats, so it slides on from either end; the gear disc sits toward the negative-Y (right-hand) side of centre, which is required for the pinion mesh. The gear will stay in place by friction; a tiny drop of CA on the hub after alignment is optional.
2. **Axles in the pan.** With `chassis_pan.stl` flat on the bench, slide `front_axle.stl` through the two front pedestal bores (bore Ø 3.0 mm, shaft 2.6 mm → 0.2 mm radial clearance). Slide the rear axle/crown-gear assembly through the two rear pedestal bores. Check both axles turn freely by hand and have no visible wobble. Each axle end should protrude past the pedestal to accept a wheel (ends at Y = ±40.25 mm front, ±40.40 mm rear).
3. **Motor in the cradle.** Push the N20 motor into `motor_cradle.stl`: the pocket is 12.5 × 12.5 mm with a floor at Z = 16.45 mm; the motor body should sit at X = 94–120 mm, width across Y centred on Y = +1.75 mm, height centred on Z = 21.7 mm. The 9 mm output shaft exits the open rear of the cradle toward the driveshaft. Put **small dabs of hot glue** at the two glue grooves on the inner side walls and a thin bead at the floor; do not fill the pocket or glue the shaft. Route the two motor wires out through the top-rear relief cut-out. Do not glue the motor to the body: the motor is only glued to the removable cradle.
4. **Motor cradle to pan.** Fit the cradle onto the pan top (Z = 9.1 mm) and fasten with the four M2 screws from below through the four pan holes at X = 96.4 / 117.6 mm, Y = 6.65 / −3.15 mm. The cradle holes are 1.72 mm pilots for M2 self-tapping screws; a thin layer of CA between cradle base and pan is an alternative.
5. **Coupling.** Select `motor_coupling_3mm.stl` for a 3 mm D-shaft (default), `motor_coupling_2mm.stl` for a 2 mm shaft, or `motor_coupling_4mm.stl` for a 4 mm shaft. Slide the left (motor) bore onto the motor shaft, aligning any D flat with the coupling flat. It should engage 3–4 mm and must not be pushed into the central web. Add one drop of CA or a tiny M2 set screw through the cross hole if the fit is loose. (The right bore is always a 2.2 mm double-D bore for the driveshaft.)
6. **Driveshaft and pinion.** Slide `drive_pinion.stl` onto the rear tip of `driveshaft.stl`; the pinion hub spans X = 168.65–172.25 mm, and the driveshaft ends at X = 172.4 mm. Align the double-D flats (flats normal to Z in the assembly pose). Then feed the driveshaft from the rear of the pan forward through the pinion, through the third driveshaft stand (X = 166.6), the second (155.0) and the first (140.0), and push the front tip into the right bore of the coupling. All three stands have Ø 2.6 mm bores around the 2.2 mm shaft (0.2 mm radial clearance).
7. **Gear timing check.** With the pan upside-down, turn the rear axle by hand. The crown gear teeth are radial bars on its face at Y = −0.98 … +0.02 mm; the pinion sits at Y = +1.75 mm, Z = 21.7 mm. In the as-print CAD rest pose the teeth mesh with zero interference over a full tooth pitch in the direction **crown +Δ about +Y with pinion −Δ/2.4 about +X** (ratio 24:10 = 2.4:1). If your print has tight spots, loosen the pinion hub and rotate it in 5–10° steps until the mesh feels free; add a drop of CA to lock the pinion on the shaft afterwards. Do not force the mesh in the opposite direction.
8. **Pan into body.** Feed the motor wires up through the centre tunnel into the body, then lower the complete pan/drivetrain assembly into the body from below. The pan (196.4 × 64.4 mm) sits in the 64.4 mm underside opening with 0.3 mm clearance at the rim. Press it fully home so the pan top is at Z = 9.1 mm. The pan is a friction fit; secure it with two strips of tape across the sill gap, a few dots of hot glue at the rim, or small screws through the pan edge. It must remain removable to service the motor.

### 3.2 Engine bay (static)

1. Place `engine_bay_details.stl` first, then `engine_block.stl`: the oil-pan bottom (Z = 9.1 mm) and the engine-mount bases (X = 26.8–34.6 mm, Y = ±5.9–9.5 mm) sit on the pan top. The transmission tail ends near X = 71 mm, just ahead of the firewall. Glue the mounts and oil pan to the pan with CA or epoxy.
2. Add `engine_heads.stl` (valve covers, coil packs, oil cap, exhaust flanges), `engine_intake.stl` (plenum, eight runners dropping toward the heads, throttle body, fuel rails), `engine_accessory_drive.stl`, `engine_serpentine_belt.stl` and `engine_headers_exhaust.stl`. Each grouped file is already in its final position and only needs to be seated on the block/heads and glued at the contact points. The belt is a separate ring: fit it around the pulleys before gluing the front drive.
3. Fit the two hinge bases and the two latch posts last so you can check hood alignment (next section). The strut towers are shaped to stop below the hood underside; their outboard braces reach under the fenders.

### 3.3 Hood, hinges, captured pins and magnets

1. **Hinge arms to hood.** The hood STL already includes two magnet bosses underneath; the hinge arms are separate. Offer each `hinge_arm_L/R.stl` pad to the hood underside at X = 71.30–75.00 mm, Y = ±(21.20–22.40) mm. The pad top is tilted to follow the hood arch; the thin web runs rearward and slightly upward to the barrel. Check the pad sits below (not through) the hood skin. Glue the pad with CA or hot glue.
2. **Hinge bases to body.** `hinge_base_L/R.stl` each have a conforming pad that copies the cowl surface beside the windshield at X = 76.60–79.50 mm, Y = ±(19.80–23.20) mm. Clean the cowl, dry-fit the pad on the cowl, and glue it down. The two round lugs stand up at the hinge pivot (X = 78.20 mm, Z = 44.55 mm), Y = ±(20.05–21.00) and ±(22.60–23.55) mm, with 1.6 mm between them for the arm barrel.
3. **Pin the arm.** Slide the arm barrel between the two lugs of its base. Push `hinge_pin_L/R.stl` from the inboard side through the first lug, the arm and the second lug. The four slotted fingers on the barb compress as they pass through the 2.16 mm bores and spring open behind the outer lug; the head cannot pass through, so the pin is captured. Check the arm rotates about 50–55°; our CAD swing check uses **52°**. If a finger breaks, reprint the pin; do not glue it.
4. **Magnets (retention).** Each hood magnet boss and each latch post cup takes one 3 × 1 mm disc magnet in a 3.24 × 1.15 mm pocket. Before gluing, touch the magnets together to identify the attracting faces; mark the faces so that, when the hood closes, each hood magnet faces the opposite pole in its post. Glue them with a tiny drop of CA or epoxy, flush with the pocket mouth.
5. **Latch posts.** Glue `hood_latch_posts.stl` upright on the pan top at X = 18.5 mm, Y = ±19.5 mm, with the open magnet pockets facing up. The posts reach Z = 33.75 mm and the hood magnet bosses come down to Z = 34.30 mm, giving a **0.55 mm gap** at the magnet centre between the glued-in magnets; the cup top is also 0.20 mm below the sloping hood underside at its rim. Fit the posts before the pan is fully pushed into the body, or reach in from below.
6. **Hood fit.** Lower the hood; it should sit flush with the fenders and cowl with an even 0.24 mm panel gap, and the magnets should pull it down at the front corners. Lift the front edge gently to open: the hood hinges at the cowl and swings up 52°. Do not open beyond 60°; at larger angles the hood rear edge approaches the cowl.
7. **Magnet force.** The two 3 mm magnets are only retention aids for a display model. If you want a more secure hold, add a third magnet pair or a small piece of low-tack tape at the front edge. No spring latch is modelled.

### 3.4 Wheels, rotors and calipers

1. Assemble each wheel: press the printed tyre over the rim lip. The tyres are sized for a snug friction fit on the rim barrel (about 0.05–0.15 mm radial interference at the bead); warm the tyre in hot water if needed, or glue the bead lightly. Front: 11.3 mm wide tyre on the front rim; rear: 12.7 mm wide tyre on the rear rim.
2. Fit the rotor and caliper on the inner side of each rim: slide the rotor's 6.76 mm centre bore over the rim hub barrel (6.5 mm OD → 0.13 mm radial clearance), then clip the caliper around the rotor edge at the +X side of the wheel (in wheel-print orientation). The caliper clears the back of the spokes by 0.2 mm and the rim barrel by 1.2 mm. The rotor and caliper are cosmetic and are not keyed to anything; they may stay stationary while the wheel turns, or spin lightly with it. Omit them if your print has binding.
3. Slide the left wheels (hub outer face to +Y) onto the +Y axle ends and the right wheels onto the −Y axle ends. The hub D-bore (Ø 3.0 mm, flats 2.24 mm) matches the double-D axle (Ø 2.6 mm, flats 1.84 mm) with **0.20 mm clearance** radially and on the flats. Push each wheel fully in; the axle end stays recessed about 0.8 mm inside the hub. The wheel should spin freely on the axle with no side play in the wheel arch.

### 3.5 Glazing and exterior trim

1. Paint the body, hood and loose trim before final assembly.
2. Glue the four glazing panels into their recesses from outside. The panels are conformal skins already offset 0.44 mm inward from the body surface. Use a thin bead of clear-drying glue around the edge; avoid glue on the visible face. There is no interior.
3. Glue on the trim in this order: `front_grille_backing` (curved black liner behind the grille openings), grille backs and bars, intake backs/bars/LED, front emblem and surround, headlight lenses and DRL strips, front splitter, rocker skirts, door handles, mirror housings and glass, fender badge plates and SS bars, fuel door, hood vent inserts and louvers, shark fin, wipers, side markers, door shut lines, slim taillight lenses with LED strips and reverse lamps, rear black panel, rear emblem, licence plate, rear diffuser and fins, exhaust tips and inner pipes.
4. The appliqué skins are very thin; use tweezers and a tiny amount of CA applied with a pin. Note that the grille liner and rear trim sit on top of or just inside the closed body shell; no paint is needed on hidden faces.

---

## 4. First-run checks (before powering the motor)

1. **Roll test.** With the pan installed and wheels on, place the model on a smooth flat surface and push it gently. All four wheels should turn independently; the front and rear axle ends must not touch the pan or body.
2. **Drivetrain by hand.** Lift the car, turn a rear wheel, and watch the opposite rear wheel: both are keyed to the same rear axle, so both must turn together. The driveshaft should spin with the rear axle; the motor shaft should turn through the coupling. If the gear mesh is tight, re-time the pinion as described in 3.1 step 7.
3. **Hood cycle.** Open and close the hood 10 times, checking the rear edge for cowl contact and the hinges for smooth rotation. Check that the hood closes flush and that the magnets hold it.
4. **Motor test.** Power the N20 motor with 4.5–6 V DC, current-limited if possible. The wheels should turn slowly in the forward direction when the rear axle is driven. Stop immediately if the gears click or bind; re-check gear timing and axle end play.
5. **Motor removal.** To replace the motor, cut the hot glue at the cradle pocket sides only, slide the motor out, and pull the cradle screws from below. The body and pan need not be cut.

---

## 5. Known limitations

- The static LT1 and transmission are display pieces: the engine is not mechanically coupled to the driveshaft or axles. The motor drives the rear axle through the coupling, 43.2 mm driveshaft, 10-tooth pinion and 24-tooth crown gear; the engine sits above the pan and is not connected to the running gear.
- N20 motor shaft height/width are based on a common 12 × 10 × 26 mm N20 with a 3 mm D-shaft 9 mm long; the shaft is assumed centred in the 12 mm width of the motor. Measure your motor and adjust the STL or coupling variant before gluing.
- The pan is retained by friction and optional removable adhesive/tape, not by modelled body screws.
- Hood retention uses two glue-in magnets, not a printed spring latch.
- Brake rotors and calipers are cosmetic and have no torque or mounting connection.
- Print-in-place was deliberately limited to none of the moving joints. Axles, wheels, hinges, pins, gears and couplings are separate printable parts with designed FDM clearances of 0.15–0.30 mm.
