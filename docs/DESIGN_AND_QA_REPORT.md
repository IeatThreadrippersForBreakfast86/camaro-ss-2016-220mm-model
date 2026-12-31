# 2016 Chevrolet Camaro SS — 220 mm scale model
## Design, iteration and quality-assurance report

**Status of this document:** the numbers below come from the CAD models, CAD boolean checks and STL mesh checks. **No physical print has been made and no part has been physically tested.** The project is delivered as a set of printable CAD-derived files plus a documented physical test plan.

---

## 1. Deliverable summary

| Item | Value |
|---|---|
| Subject | 2016 Chevrolet Camaro SS (6th generation, 2016 facelift) |
| Scale | 220 mm overall length / 4784 mm real length = 1 : 21.75 |
| Overall bounds (closed hood, wheels fitted) | X 0.00 … 220.00 mm, Y −44.72 … +44.72 mm, Z 0.00 … 62.71 mm |
| Overall length | **220.00 mm** (emblem front tip at X = 0, rear emblem/exhaust at X = 220) |
| Width / height | 89.44 mm (over fender badges) / 62.71 mm |
| Wheelbase / tracks | 129.3 mm / 72.2 mm front, 71.1 mm rear |
| Tyre outer diameter | 32.24 mm front, 32.06 mm rear |
| Printer assumption | Creality K2 Combo, 0.4 mm nozzle, PLA / PLA+ |
| Clearance assumption | 0.15 – 0.5 mm depending on joint (radial 0.15 – 0.28 mm, sliding fits 0.18 – 0.28 mm, static hood gap 0.24 mm) |
| CAD kernel | CadQuery 2.8.0 / OpenCascade (OCP), Python 3.12 |
| Mesh / repair tools | trimesh 5.2.6, manifold3d 4.0.0 |
| Renderer | `cad/render_sw.py`, a software z-buffer renderer (GPU/EGL unavailable in the build VM) |

Coordinate system: **X** along the car (0 at the nose, +X toward the tail), **Y** across the car (+Y = vehicle left / driver side in left-hand-drive), **Z** up (0 = ground, tyres touch Z = 0). All STL files in folders 01, 02, 03, 05 and the chassis pan/cradle use this vehicle frame, so they can be imported together for assembly. Shaft-like drivetrain parts in `04_chassis_drivetrain` and the hinge pins in `06_hood_hinges_latch` are **rotated upright for printing** (noted in section 7 and in the assembly instructions).

---

## 2. What is modelled and how

### 2.1 Sculpted exterior body (`cad/params.py`, `body_shape.py`, `body.py`)
* The outer skin is a **lofted, smooth automotive surface**: 26 cross-sections along X, each built from a closed periodic spline with 20 control points (width stations, shoulder, hood/deck crown, roof, tumblehome, sills). There are **no cubes or extruded rectangles** in the main body surface.
* The inner skin is a second loft offset inward to give a **1.9 mm wall** (3 perimeters at a 0.4 mm nozzle) and is trimmed 1.9 mm short at both X ends so the nose and tail caps close.
* The body is hollow with **no passenger interior**: the cabin is empty; the glazing is four separate conformal glass skins (windscreen, fastback rear window, left/right side glass) sitting in recessed openings cut through the shell.
* Cut through the body: wheel arches with pronounced flares, hood opening (gap 0.24 mm), windscreen, rear glass, side windows, front upper grille, lower grille, two outboard front intakes. A conforming black `front_grille_backing` liner closes the grille apertures behind the bars so the engine bay is not visible through them.
* Headlamp and tail-lamp lenses are **appliqué lenses** on the closed shell (no through-cut pockets, which removed too much rear quarter surface and weakened the shell). This is an intentional simplification and is listed in the limitations.
* The shell contains no interior: the body volume is 53 195 mm³ (clean tessellation), consistent with a 1.9 mm hollow skin.

### 2.2 Exterior trim (39 separate STL parts, `cad/exterior.py`)
Front upper grille bars and backing, lower grille bars and backing, outboard intake bars/backings/LED strips, gold bowtie front emblem and surround, narrow headlamp lenses with LED daytime-running strips, chrome projector bezels and lenses, front splitter, sculpted rocker skirts L/R, door handles, mirror housings and mirror glass, SS fender badge plates and red SS inserts, fuel door, hood vent inserts and louvers, rear spoiler wing and pylons, rear black panel, taillight lenses, twin LED taillight elements, rear diffuser and fins, chrome dual exhaust tips with dark inner pipes, rear bowtie, shark-fin antenna and wipers.

### 2.3 LT1 V8 engine and engine bay (8 grouped STL files, `cad/engine.py`)
The engine is a static display model placed on the chassis pan (top of pan at Z = 9.1 mm).
* V8 architecture: 90° V cylinder banks, engine block with lower crankcase/oil pan, two cylinder heads, two valve covers with coil packs, eight individual intake runners running from the plenum, intake manifold plenum, throttle body, oil filler neck/cap.
* Front accessory drive: crank pulley, alternator, water pump/idler/tensioner pulleys, belt wrapped around the pulleys, timing cover.
* Exhaust: two cast exhaust manifolds with four runners per side and collector pipes.
* Engine-bay dress-up: strut towers with ring and three bolts per side, strut brace, radiator support/upper tie bar, inner fender aprons, firewall/cowl, cold-air intake duct and airbox on the right side, coolant reservoir, fuse box, hood latch posts with magnet pockets, battery and other service details.
* Recognisability: the V8 layout, eight runners, valve covers, front pulley/belt drive and headers are the visual cues. The engine is a **stylised LT1**, not an OEM-accurate casting.

### 2.4 Opening hood and hardware (separate printable parts, `cad/hood.py`)
* The hood is a real cut-out piece of the lofted skin with a 1.9 mm wall, inner reinforcement/bosses, two magnet bosses and vent openings; it sits flush in the opening with a 0.24 mm perimeter gap.
* **Mechanical hinges** at the cowl (X = 75.45 mm, Z = 48.20 mm, Y = ±26.55 mm): each side has a conforming hinge base with two lugs bonded to the cowl (raised 0.14 mm above the cowl skin to avoid skin interference), a hood arm bonded under the hood, and a snap-in hinge pin (Ø1.60 mm pin with four barbed fingers, Ø3.24 mm head). The pin passes through base lugs and arm barrel; the arm pivots in the lug gap.
* Open position is modelled and rendered at **52°**.
* **Retention:** two Ø3 × 1 mm neodymium disc magnets (not printed) glue into pockets in the hood underside and into the tops of two latch posts standing on the pan; the closed hood is held down magnetically. Adhesive or magnets must be added by the builder; FDM plastic alone does not hold the hood shut.
* All hood hardware is printed **separately** (not print-in-place) and bonded/assembled; this was chosen because the pin barb and the arm barrel print reliably upright while print-in-place would require supports inside the hinge.

### 2.5 Chassis pan, motor cradle and drivetrain (`cad/drivetrain.py`)
* `chassis_pan.stl`: 1.9 mm floor pan with eight large lightening windows, longitudinal rails, seven cross-members, four axle bearing pedestals with Ø3.0 mm through-bores, three driveshaft pedestals, motor-cradle screw holes and wheel-tub relief cylinders (R17.05 front / R16.95 rear) so the tyres can sweep inboard. It is a **separate part** that is fitted into the body shell (friction fit with optional hot glue or tape; no screws through the body).
* **Rear-wheel drive:** N20 6 V gearmotor envelope reference (`00_reference_not_printed`, not printed) with body X 94 – 120 mm, centre Y = +1.75 mm, shaft axis Z = 21.70 mm, Ø3 mm shaft to X = 129.0 mm. The supplied **motor cradle** is a separate pocketed block that the N20 motor is glued into with a small amount of hot glue; the cradle is placed on the pan and fastened at four holes (X = 96.4 / 117.6 mm, Y = 1.75 ± 4.9 mm). It can be lifted out after removing the body shell, so the motor is accessible and replaceable.
* **Motor coupling:** three variants with Ø2 / Ø3 / Ø4 mm motor-shaft bore, Ø2.2 mm double-D output bore for the driveshaft and a clamping slit. Pick the one that matches the actual motor shaft.
* **Driveshaft:** Ø2.8 mm double-D shaft (across-flats 2.2 mm) from X = 129.2 to 172.4 mm, running in three pedestal bearing slots at X = 140.0 / 155.0 / 166.6 mm. The double-D profile keys it to the coupling and to the pinion so it transmits torque.
* **Final drive:** 10-tooth spur pinion (module ≈ 0.373 mm, root R1.50, tip R2.36, keyed double-D hub) on the driveshaft axis meshing with a 24-tooth crown/face gear on the rear axle (ratio **2.4 : 1**). Crown gear: disc Ø11.0 mm, face teeth zone R3.55 – 5.48 mm, keyed double-D bore on the rear axle.
* **Gear timing check:** a CAD boolean sweep over one tooth pitch in 48 steps and a second pitch gave **0.0000 mm³** interference for the stored phases (crown 0.0°, pinion 0.0°, pinion rotates opposite to the crown with the − sign). The wrong rotation sign jams with 3.92 mm³ overlap. This is a geometric simulation of the tooth mesh, not a physical run.
* **Axles:** front and rear full-width double-D axles (Ø2.6 mm, across-flats 1.84 mm; ends Y = ±40.25 / ±40.40 mm). The rear axle carries the crown gear; both axles run in the pan's Ø3.0 mm pedestal bores and pass through the wheel hubs.

### 2.6 Wheels and brakes (`cad/wheels.py`, `cad/finalize.py`)
* Each wheel is a separate printable assembly: tyre, five-spoke Y rim, brake rotor (disc + hat) and caliper.
* **Tyre:** sculpted profile with rounded shoulders, sidewall bulge and 60 tread blocks around the circumference; front 32.24 mm OD × 11.3 mm wide, rear 32.06 mm OD × 12.7 mm wide.
* **Rim:** SS-style five-spoke Y design (spokes split into two branches toward the rim), hub with Ø3.4 mm double-D centre bore (0.2 mm radial / 0.2 mm flat clearance on the axle), outer lip and recessed barrel. Wheels are printed with the axis vertical (print orientation in `05_wheels`: outer face +Z, ready to slice).
* **Rotors/calipers:** rotors have a full disc, hat and centre bore; calipers are half-thickness (0.80 mm) in red and sit with about 0.2 mm clearance to the rim spokes. They are cosmetic parts carried on the axle behind the wheel; they do not float or brake.
* Wheel fit: hub axial spans front Y ≈ ±31.65 … ±41.05 mm, rear ±30.4 … ±41.2 mm; wheels are retained on the axle with a small dot of hot glue or a drop of CA at the hub end after setting ride height; axle ends are recessed about 0.8 mm inside the hub.
* Tyre-to-arch static radial clearance measured from the CAD: 1.53 mm front, 1.62 mm rear.

---

## 3. Iterative QA log — what was found and changed

Major passes:

**Pass 1 — initial full vehicle render.**
* Finding: the rear fascia showed a large open hole; the inner loft had the same X extent as the outer loft, so the ends were not closed. A helper `cyl_y` also extruded cylinders to double length.
* Fix: rewrote `cyl_y` with exact Y extents; rebuilt the inner loft and trimmed it 1.9 mm short at both X ends; rendered body-only and confirmed closed nose/tail. Removed the rear pockets that had cut through the tail.

**Pass 2 — exterior detail pass.**
* Finding: merged front intakes, oversized grille openings with engine visible through them, taillights cutting into the rear quarters, missing upper/lower grille definition, heavy skirt look, hood sitting proud at the cowl.
* Fix: separated upper grille, lower grille and outboard intakes; added conforming black backing for all front apertures; changed tail lamps and head lamps to appliqué lenses on the closed shell; reduced rocker skirts; added hood vent inserts, SS badges, fuel door, spoiler wing (corrected thickness bug), diffuser and twin exhaust tips.

**Pass 3 — wheels.**
* Finding: first wheel had 10 thin turbine spokes and a floating rotor ring; the caliper was too thick and touched the spokes.
* Fix: rebuilt a five-spoke Y-spoke rim with hub/barrel/lip, added a full brake disc with hat, thickened tyre tread and sidewall detail, halved caliper thickness to 0.80 mm.

**Pass 4 — engine, hinges and clearances.**
* Finding: OCCT boolean fuses sometimes returned partial results and dropped engine components; strut-tower tops and the airbox corner were too close to the hood (first 0.15 mm clearance at the tower bolt, then 0.34 mm at the airbox corner); latch posts collided with the airbox.
* Fix: added a guarded fuse `_fuse()` that falls back to a compound if OCCT returns an invalid or incomplete result, and verified all parts are present; lowered the strut towers to top Z = 36.15 mm (bolts 36.58, brace 36.00); lowered the airbox and duct by 0.66 mm; moved the latch magnet posts to X = 18.5 mm, Y = ±19.5 mm.
* Result (measured on final STLs against the lofted outer surface minus 1.98 mm skin): engine-proper minimum **1.08 mm** (intake plenum near X = 18.0, Y = 2.4), engine-bay dress-up minimum **0.54 mm** (strut-tower bolt at X = 41.5, Y = −25.0), accessory drive 3.34 mm. These are conservative estimates at mesh vertices, not exact minimum surface distances.

**Pass 5 — hood mechanics.**
* Finding: base pad on the cowl had 0.02 mm nominal clearance; boolean check of the left/right bases against the body gave 0.0 mm³ for the left but **0.1492 mm³** for the right base. Hinge pins were rotated for printing but the renderer initially drew the printing-orientation files in the car, producing poles under the body.
* Fix: raised the conforming hinge pad lift from 1.92 to 2.04 mm (about 0.14 mm clear of the cowl; pad top cut at Z 47.92, lugs still embedded ~1.25 mm into the pad). Closed hood vs body boolean: **0.0 mm³**. The renderer now uses vehicle-coordinate hinge files. The right-base interference was removed by the 0.12 mm pad lift, but a repeat boolean of the raised base against the body was not completed (boolean was very slow); this is listed as a clearance-by-construction item to confirm on the print.

**Pass 6 — mesh validation and repair.**
* Finding: every small `rbox` fillet in OpenCascade tessellates with 8 tiny degenerate corner patches. After trimesh welds vertices these appear as non-manifold edges; multi-solid groups exported as one STL therefore failed watertight tests (15 files ISSUE). `body_ext.stl` contained several overlapping shells; the chassis pan was a compound of overlapping pieces with 9 070 non-manifold edges; a Ø3 mm axle bore had cut four thin pedestal tops into loose slivers.
* Fix:
  1. Rebuilt `make_chassis_pan()` from sharp-edged boxes with wider (±2.5 mm) axle pedestals so the 1.0 mm walls each side of the bore keep the pedestal top attached. New pan: 1 valid solid, watertight STL, 4 612 faces, 1 component, 18 724 mm³.
  2. `cad/repair_meshes.py`: replaced `body_shell.stl` with a clean single-solid tessellation of the valid body BREP; for the other multi-shell STLs it keeps only closed shells, unions them with the Manifold boolean engine, drops zero-volume corner debris and writes watertight STLs. 14 files repaired, raw exports backed up in `work/stl_raw/` (not shipped).
  3. `cad/validate_meshes.py`: final check of all 79 STLs → **77 OK, 1 repaired by the validator, 0 issues, 1 reference (N20 dummy, not printed)**; all 78 printable STLs are watertight, winding-consistent and have positive volume.
* Consequence of the repair: small engine parts lost their invalid fillet slivers, so a few engine and engine-bay sub-parts are visually slightly simplified at corners. Grouped files still contain several closed shells where separate bosses/bolts are not physically connected (for example the two door handles in one STL).

**Pass 7 — final render inspection and fitment fixes.**
* The planar shadow approximation left thin shadow slivers from the latch posts that looked like support poles under the car; shadows were disabled for the final studio renders. Front and rear cameras were moved closer, and the exploded, engine-bay, underbody and rear-detail cameras were reframed after the first full-resolution pass.
* Full-resolution inspection found real fitment defects in the appliqué parts:
  * the full-face black `front_grille_backing` liner showed ragged black speckles through the painted nose. It is now trimmed to the aperture zone (Y ±39, Z 10.5 – 31.25) and moved 4.3 mm back;
  * the rear tail-lamp lenses, LED elements and black tail panel were partly buried in the rear fascia. They are now pushed out 0.66 mm (lens, LED, panel), which keeps every rear appliqué at X ≤ 219.87 mm so the rear emblem still sets the 220.00 mm overall length (a larger 1.3 mm shift with a boolean clamp produced invalid lens solids and was discarded);
  * the fender badge plates and red SS digits were half buried. Plates now sit at |Y| 44.35 – 44.62 mm with digits at 44.60 – 44.72 mm, clearly proud of the widest body point;
  * the hood extractor vent inserts and louvers z-fought with the hood skin. They are now recessed 1.75 mm / 1.05 mm below the outer surface inside the cut vent openings;
  * the rocker skirts overlapped both tyres and were trimmed to the span between the arches (X 62.8 – 157.0 mm), with tyre static clearance rechecked.
* After these changes the exterior was rebuilt, re-exported, repaired, validated and re-rendered. The final renders in `renders/` are from this final STL set.

---

## 4. Final quantitative checks

| Check | Result | Method |
|---|---|---|
| Overall length | 220.00 mm | Bounding box of the final assembly (vehicle-coordinate STLs; print-oriented shafts taken from `work/`) |
| Width × height | 89.44 × 62.71 mm | same |
| Printable STLs | 78 watertight, 0 issues (77 OK + 1 repaired by validator hole-fill), 1 reference | `cad/validate_meshes.py` (watertight, winding, positive volume) |
| Hood closed vs body shell | 0.0 mm³ overlap | CadQuery boolean on cached BREPs |
| Hood-to-body perimeter gap | 0.24 mm | Body construction parameter |
| Engine under closed hood | min 1.08 mm (intake) | `surface_z(x,y) − 1.98 − z` at every engine STL vertex |
| Engine bay dress-up under hood | min 0.54 mm (tower bolt) | same |
| Crown/pinion mesh | 0.0000 mm³ worst overlap, 48 steps × 2 pitches; wrong sign 3.92 mm³ | CadQuery boolean sweep, phases in `work/dt/phases.json` |
| Bearing / hub / hinge clearances | axle-pan 0.20; hub-axle 0.20 radial / 0.20 flat; crown hub 0.15 / 0.15; driveshaft-bearings 0.20; coupling bore 0.20; pinion bore 0.18; hinge pin 0.28 radial; hinge arm axial 0.25 per side | Design dimensions in code and `QA_METRICS.json` |
| Tyre-arch static clearance | 1.53 mm front / 1.62 mm rear | CAD geometry |

Detailed per-file STL results are in `docs/mesh_validation_report.md`; machine-readable values are in `docs/QA_METRICS.json`.

---

## 5. Final renders and what was seen

All images are software renders of the actual exported CAD meshes, not concept art.

* `01_closed_hood_front34.png`, `02_closed_hood_side.png`, `06_side_left.png`, `07_top.png`: low wide front, long sculpted hood with vents, sloping windscreen, low roof and fastback rear glass, pronounced arches; overall proportions read as a sixth-generation Camaro. The greenhouse is slightly taller/rounder and the side glass smaller than the real car.
* `03_closed_hood_rear34.png`, `05_rear.png`, `17_rear_detail.png`: the rear is closed and painted, with spoiler wing on pylons, tail lamps, diffuser fins and twin exhaust tips. The tail is taller and more slab-sided than the real 2016 SS; the spoiler sits on taller pylons than the production car.
* `04_front.png`, `09_open_hood_engine_bay.png`, `08_open_hood_front34.png`: narrow dark headlamp lenses with LED strips, upper and lower grille and outboard intakes with black backing; the hood opens to 52° and the V8 with intake runners, black engine cover, oil cap, strut brace and airbox is visible.
* `10_open_hood_side.png`, `11_engine_detail.png`, `12_engine_powertrain.png`: engine-only and open side views show the V8 block/heads/valve covers, eight runners, plenum, front accessory drive and belt, headers, and the motor/coupling/driveshaft/crown gear. A few small dress-up parts (tower caps, brackets) float in the body-hidden engine view because they belong to the body structure.
* `13_exploded_view.png`: body lifted off the pan/wheels; hood/glass raised; engine raised; drivetrain lowered; wheels, rotors and calipers drawn out sideways.
* `14_underbody.png`: pan, motor cradle, driveshaft, axles, pinion/crown and wheel-tub reliefs.
* `15_hinge_detail.png`: open hinge, base, arm, pin and latch posts.
* `16_wheel_detail.png`: five-spoke Y rim, tyre, rotor and red caliper in the front arch.

**Visual accuracy judgment:** the model is clearly a low, red, sixth-generation-style Camaro coupe with SS cues, but it is a **stylised approximation**. It is not a scan or OEM surface model. The main visible deviations from the 2016 SS photos are: a rounder/heavier roof and rear quarter, smaller side-glass opening, less angular headlamp shape, slimmer/more recessed upper grille, tall rear deck/spoiler, and simplified bumper creases. These remain as limitations rather than being hidden.

---

## 6. Verification status: what is proven and what is not

| Feature | Geometrically modelled | Simulated / clearance-checked in CAD | Physically tested |
|---|---|---|---|
| Sculpted body shell, glass, vents, arches | Yes | Mesh watertight; length 220.00 mm | **No** |
| Exterior trim parts | Yes | All STLs valid (see report) | **No** |
| Static LT1 V8 and engine bay | Yes | Closed-hood clearance ≥ 1.08 mm engine, ≥ 0.54 mm bay | **No** |
| Opening hood, hinges, pins, magnets | Yes | Boolean closed hood vs body 0.0 mm³; 52° open pose; pin/lug clearances 0.25 – 0.28 mm; raised base 0.14 mm above cowl (repeat boolean not finished) | **No** |
| Four rolling wheels | Yes | Hub/axle clearance 0.20 mm radial and flat; wheel-tub relief; tyre-arch 1.53 / 1.62 mm | **No** |
| RWD drivetrain, driveshaft, motor cradle | Yes | Bore clearances 0.18 – 0.20 mm; gear mesh overlap 0.0000 mm³ over 48 steps × 2 pitches | **No** |
| Motor mounting with hot glue | Modelled cradle pocket + 4 screw holes + N20 reference envelope | Fit checked only against the CAD reference envelope, not a real N20 motor | **No** |
| Printability / tolerances | Print orientations and clearances chosen for FDM | STL watertightness only | **No** (no test print) |
| Gear strength / motor torque | Not analysed | Not analysed (contact geometry only) | **No** |

**Nothing in this project has been printed or physically run.** Claims about rolling, opening, snapping, magnet retention, meshing under motor torque and glue strength are design intent and must be confirmed on a real print.

---

## 7. Known limitations and build risks

1. **Stylised exterior.** See section 5. Improving accuracy would need a proper surface model or scan-based rework of the roof, rear quarters, front fascia and lamps.
2. **No interior** (as requested); the cabin is an empty hollow shell; glazing consists of thin skins.
3. **Appliqué lamps and grille bars.** Headlamp/taillamp lenses and many trim pieces are thin overlays bonded to the shell (CA or 2-part epoxy). They are not structural and are fragile.
4. **Thin trim parts** (grille bars, backing liner, fins, wipers, badges) are near the limit for a 0.4 mm nozzle and need fine layer height (0.08 – 0.12 mm), slow speeds and good part cooling; expect to reprint some.
5. **Body shell size** (220 mm long) fits the K2 build plate. Print orientation must be chosen carefully: standing on its nose/side with supports inside is likely needed; some sag in the hood opening and wheel arches is possible and the 0.24 mm hood gap may need light filing. No print has been attempted.
6. **Pan fit.** The pan is a separate part retained by friction/tape/glue in the body; there are no body screws. The pan-to-shell interface must be checked on the print.
7. **Engine is static and decorative.** It has no crankshaft connection to the N20 motor; the motor drives only the driveshaft → pinion → crown gear → rear axle. Oil pan, headers and accessories are simplified for printability.
8. **Motor reference only.** The N20 body, shaft position and length are modelled from a typical N20 datasheet envelope. Real motors vary in shaft diameter (2/3/4 mm couplings provided), shaft length, mounting-hole spacing and gearbox shape. Check your motor against `00_reference_not_printed/N20_motor_REFERENCE_NOT_PRINTED.stl` before gluing the cradle.
9. **Gears are small and thin.** Module ≈ 0.373 mm with 0.50 mm tooth width at 1 : 21.75 scale. They mesh in CAD but tooth strength, wear and backlash at FDM resolution are unverified; fine 0.06 – 0.08 mm layers and a well-tuned printer are required. Printing the crown/pinion in a small batch and testing them on the axle before final assembly is recommended.
10. **Rotors/calipers** are cosmetic and attached to the axle behind the wheels; no brake function.
11. **Hinges, pins and magnets** are separate parts and must be glued; the snap pin is printed upright, and the barb fingers may need light sanding. Magnet pockets Ø3.2 mm suit 3 × 1 mm discs; check polarity before gluing.
12. **Filament fit.** Clearances of 0.15 – 0.28 mm assume a well-calibrated PLA/PLA+ profile. Dry-fit axles in the pan bores and hub D-bores; ream with a 2.6 / 3.0 mm drill bit if tight.
13. **No environment / strength analysis.** No mechanical load, thermal or fatigue analysis was done.

---

## 8. Recommended physical test plan (after printing)

1. Dry-fit axles into the pan pedestals: should rotate freely by hand with no visible wobble. Ream if tight.
2. Slide crown gear onto the rear axle; check it sits in the pinion plane with the pinion on the driveshaft. Turn the driveshaft by hand and confirm the crown rotates smoothly through several full turns with no hard spot.
3. Fit wheels on axles; confirm each wheel rotates independently and does not rub the arch or the caliper. Rotate each wheel through 360°.
4. Assemble the hood hardware on the body and hood; close the hood and check the 0.24 mm gap and flush height. Open/close 20 times; check pin retention and hinge screw/lug bond.
5. Glue magnets (check attraction polarity) and confirm the closed hood stays shut when the car is lifted by the roof; add a small tape/putty shim if weak.
6. Glue the N20 motor into the cradle, fit the coupling that matches its shaft, slide the driveshaft into the pinion, and run the motor at 1.5 – 3 V (no load) then with the car on a stand. Listen for gear skipping; do not run at 6 V until the mesh is proven.
7. Run the car on a smooth floor at low voltage; check that it drives straight and the wheels stay on the axles.
8. If any clearance is tight, adjust the parameter in `cad/params.py` or the relevant module and rebuild with `cad/build_all.py --exports-only` (or `--full`).

---

## 9. Files and how to regenerate

* `stl/` — final watertight printable STLs (folders 01 – 06) and `00_reference_not_printed` (N20 envelope, do not print).
* `step/` — STEP assemblies: `camaro_ss_2016_full_assembly.step` (228 MB), `body_and_hood.step` (91 MB), `engine_bay.step`, `drivetrain.step`, `wheels.step`, `hood_hardware.step`.
* `renders/` — 17 final inspection renders (`01_…` to `17_…`).
* `docs/` — this report, `ASSEMBLY_INSTRUCTIONS.md`, `mesh_validation_report.md`, `QA_METRICS.json`.
* `cad/` — parametric source: `params.py`, `geom.py`, `body_shape.py`, `body.py`, `exterior.py`, `engine.py`, `drivetrain.py`, `wheels.py`, `hood.py`, `finalize.py`, `repair_meshes.py`, `validate_meshes.py`, `render_sw.py`, `render_final.py`, `build_all.py`.
* `references/` — photos and blueprints used for visual comparison (public web sources; see `references/README.md`).
* `work/` — build caches and logs (not required to use the deliverables; excluded from the git repository).

Regenerate:
```bash
export LD_LIBRARY_PATH="$PWD/.libs/usr/lib/x86_64-linux-gnu:$LD_LIBRARY_PATH"
.venv/bin/python cad/build_all.py --full            # all CAD stages, export, repair, validate
.venv/bin/python cad/build_all.py --exports-only    # re-export, repair, validate from caches
.venv/bin/python cad/render_final.py                # all 17 renders (slow software renderer)
```

---

## 10. Reference and attribution notes

* Vehicle references in `references/` are third-party photographs, press images and blueprint drawings of the 2016/2017 Camaro SS collected from public web sources purely for non-commercial visual study. They are not included in the CAD and remain the property of their respective authors; see `references/README.md`.
* Chevrolet, Camaro and SS are trademarks of General Motors. This is an unofficial fan-made scale model, not affiliated with or endorsed by GM.
* The model, CAD source and renders were produced for this project with CadQuery/OpenCascade, trimesh, Manifold and custom Python scripts.
