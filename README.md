# TRAZE motor tip and portable base

![TRAZE Black portable station](TRAZE-Black/Views/Portable.png)

| Assembly | SolidCraft | STEP | Engineering notes |
| --- | --- | --- | --- |
| TRAZE Black, folded | [Portable.sc](TRAZE-Black/CAD/Portable.sc) | [Portable.step](TRAZE-Black/CAD/Portable.step) | [Case and fit checks](TRAZE-Black/README.md) |
| TRAZE Black, handle up | [Carry.sc](TRAZE-Black/CAD/Carry.sc) | [Carry.step](TRAZE-Black/CAD/Carry.step) | [Component index](TRAZE-Black/Bodies.csv) |
| Rev F tip, straight | [Straight.sc](TRAZE-F/Release/Straight.sc) | [Straight.step](TRAZE-F/Release/Straight.step) | [Tip and bend checks](TRAZE-F/README.md) |
| Rev F tip, sideways S-bend | [Side-S.sc](TRAZE-F/Release/Side-S.sc) | [Side-S.step](TRAZE-F/Release/Side-S.step) | [Bench worksheet](TRAZE-F/Checks/Bench.csv) |

For interactive views, download or clone the repository and open [TRAZE-Black/Review.html](TRAZE-Black/Review.html) or [TRAZE-F/Review.html](TRAZE-F/Review.html) locally. Keep the adjacent folders in place. The source generators and verification data are included with each design.

**Prototype status** — These are unpressurized fit studies. Pressure integrity, lifting strength, power endurance and loaded retraction remain unverified.

![Rev F flexible drive cutaway](TRAZE-F/Views/Bridge.png)

## Earlier revisions

### Tip robot • Rev A mechanical fit study

Use RevA/Tip.step as a millimetre assembly, with +X forward and x = 0 in the skin gap. The cartridge begins at −52, the collar spans −20 to +4, and the steering module spans +4 to +93. The nose is recessed, so 145 mm is the design envelope. The section image removes portions of the housings and leaves hardware intact. RevA/STL is for dimensional mockups. **Hold functional fabrication and pressure testing.** The model represents straight, unloaded geometry.

## Part identification

| Group | Model content | Still needed |
|---|---|---|
| Interlock | Four MR52ZZ 2 × 5 × 2.5 on tangential 2 × 5.8 pins, split PETG collar, four M2 × 8 low heads, four nominal Ø3.2 × 4 insert envelopes | Confirm insert and head drawings, pin installation access and retention. The model uses finished 2 mm bores. |
| Cartridge | Two PETG halves with integral cheeks, four more MR52ZZ in Ø5.05 seats, two Ø2 shafts and Ø8 × 10.2 sleeved rollers | Specify sleeve hardness, stops, bearing retention, case fastening and compliant preload. Ø5.05 is clearance on nominal bearings. |
| Drive | 21 × 10 × 12 N20 envelope, two 16T module 0.5 spur pitch cylinders | Actual 150–200:1 gearbox, output drawing, torque curve, gear face width, hub and right-angle drive. Axes are perpendicular. Pitch cylinders omit teeth. |
| Bridge | Two Ø26 × Ø17 × 1.4 annular spaces, faces 1.7 apart | Proposed winding only. Verify actual coils, ferrite, leads, power, data and thermal performance. |
| Steering | Ø32 × 1 board with Ø8 passage, four mounts, three Ø6 × 22 motor envelopes, Ø4 drums, shaft support plate | Supplier motor and bearing dimensions, motor retention, component heights, wire routing and fits. Plates use line-to-line shell fits. |
| Distal tip | 30 mm LW-PEBA flexure with three tendon channels on R14.5, camera body 14 × 14 × 8 with lens and four LED envelopes | Tendon fairleads, terminations, flexure joints, optical window, seals and cable loop. Verify bend range and snag resistance. |

The optional battery, IMU, ranging sensor, audio, beacon, skin, seam, pouch, tubing, tendons, wiring and discrete electronics are absent. Hardware solids are packaging references. Nominal dimensions do not specify an orderable part.

## Changes to review before release

- **Clamp.** At z = ±18.8 the original axis left only 0.25 mm to the OD. Try z = ±16.35 and x = −13.5 and +2 with Ø3.8 × 1.3 low heads. The rear bosses sit over the groove. Front counterbores open at the edge. Check tool access, insert edge strength and pullout on a coupon. Axial flange screws use simplified cylindrical engagement.
- **Material path.** The 11 × 6.4 stadium has about 61.6 mm². The proposed 16 × 9 stadium gives 126.6 mm² at each end. The rear opening is shifted up 4.5 mm for the motor. The original Ø8 coil throat has only 50.3 mm². Retaining a coaxial layout requires a larger winding opening or a different routing solution. End openings do not prove transit through the nip. Round and flare entries after a folded seam and pouch sample passes. The groove bore reduces locally to Ø23.1 to retain a 1.25 mm wall.
- **Rollers.** Centers ±4 instead of ±4.05 match nominal 8 mm gear pitch spacing. Zero unloaded gap does not establish 9 N. Measure traction and preload with the coated fabric. The 1.05 mm gear face is provisional. Check actual tooth tips and drive clearance before machining.
- **Synchronization.** For a stationary deployed wall, tail material travels at twice tip velocity in the base frame. Subtract tip velocity for the translating nip. With no slip, roller surface speed relative to the cartridge equals tip speed in magnitude. At 55 mm/s this implies about 131 rpm at Ø8, with 110 mm/s base payout. Verify directions and speed on a marked strip before firmware tuning.
- **Assembly.** The cartridge is split at Z = 0 for a trial assembly. The bearing carriers are integral to their halves. Retention of these halves and installation of captive tangential pins remain open. Screen for binding at the four clevis windows. Check full travel with a real seam before evaluating pressure or steering.

## Rebuild

Use Python 3.13 in a virtual environment. Install requirements.txt and run `python tip.py`. Run `python preview.py` on macOS to also regenerate the review sheet. To check another opening, use `OUT=trial SLOT_WIDTH=16.2 python tip.py`. Only the slot width is exposed as an environment parameter. Edit the other dimensions in tip.py. Do not run with assertions disabled.

Validation covers single valid solids, static containment in a Ø38.1 cylinder, STL mesh volumes, STEP solid count and positive-volume pair intersections after bounding-box rejection. It excludes deformation, tolerances, hardware absent from the model, installation paths and operating loads.

See [SOURCING.md](SOURCING.md) for the motor and bearing shortlist. Run `SUPPLIER=1 python tip.py` for the longer supplier-envelope variant. Its design limits are x = −67 and +101.9 mm.

## First print

Print RevA/Coupon.stl flat in the intended PETG with the intended nozzle and slicer. Generate it with `python coupon.py`. With the large slot on the right and the three largest round holes at the top, the hole diameters in mm run left to right as follows.

| From top | Left | Middle | Right |
|---|---:|---:|---:|
| Steering motor | 6.10 | 6.15 | 6.20 |
| Insert pilot | 3.15 | 3.20 | 3.25 |
| Pin | 1.95 | 2.00 | 2.05 |
| Bearing | 5.00 | 5.05 | 5.10 |

Record actual bores, insertion force, rotation and retention after cooling. Use the 16 × 9 slot to screen a folded skin and pouch sample. The coupon tests vertical holes only. Repeat in component orientation before selecting final compensations.

## Mass and acceptance

At assumed solid densities of 1.27 g/cm³ PETG and 0.52 g/cm³ foamed PEBA, the nine custom parts total 52.1 g in Rev A and 56.3 g in SupplierFit. Adding 9.5 g for a roller motor, an assumed 3 × 3.5 g for steering motors and 4.5 g for the board gives 76.6 and 80.8 g before bearings, shafts, gears, fasteners, camera, coils and wiring. The 83 g target is at risk in both builds. Weigh the prints, pocket the flange and collar outside load paths and reassess. The source code also rebuilt successfully with a 16.2 mm slot width.
