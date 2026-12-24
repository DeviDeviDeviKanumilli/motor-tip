# TRAZE Rev E | Articulated tip prototype

Open Review.html for the renders and the joint diagram. CAD/Articulated.sc shows the two new passive bends. CAD/Straight.sc is the assembly datum and CAD/Mechanism.sc exposes the shaft and neck. Each has a STEP counterpart. SolidCraft holds imported solids. The source regenerates the three static configurations. All dimensions are in mm.

## What changed

The old 97 mm cartridge is split into a 52.95 long rear cradle and a 45.85 long roller shell, with the motor coupling extending beyond the rear cradle. The rollers remain near the inversion lip. A stationary liner and torque-reaction sleeve surround the rotating flexible core. Two additional MR63 bearings support the input journal. The 21/18 bevel pair and the downstream spur train are retained. A second compliant joint separates the receiver and PCB from the steering motors. The original nose bellows remains straight in these views.

| Straight station range | Function | Length |
|---|---|---:|
| −141.18 to −81.30 | Rear motor pod through coupling | 59.88 |
| −81.30 to −49.30 | Flexible shaft | 32.00 |
| −49.30 to +10.35 | Rollers, interlock and receiver | 59.65 |
| 10.35 to 28.35 | Passive corrugated neck | 18.00 |
| 28.35 to 61.95 | Steering can | 33.60 |
| 61.95 to 91.95 | Exposed original steering bellows | 30.00 |
| 91.95 to 109.12 | Camera dome | 17.17 |

The longest nominal rigid group is 59.88, down from 140.95. The straight mechanical length is 250.30, up 62.18. Fabric and leads extend beyond that length. The local design diameter remains 38.10. A curved head sweeps a wider path. The small 0.12 margin below 60 does not include manufacturing tolerances.

## Evidence and limits

The model uses prescribed constant-curvature arcs in one plane. The rear core has 57.30 centerline radius at 32° and the neck has 42.97 at 24°. These are local joint radii. The 56° combined change of heading does not establish a 90° cornering capability or minimum passage size. The original steering bellows angle has not been added to these results. Actual deflection depends on contact, stiffness, steering authority and load.

The geometry run sampled rear angles −32, −24, −16, −8, 0, 8, 16, 24 and 32 degrees with simultaneous neck angle 0.75 times the rear angle. Checks covered the pod and forward can against the central group, joint bodies against one another and the surrounding groups, and the routed spans against the pod and forward housing. No overlap above 0.00001 mm³ appeared in those checks. The checks are discrete and limited to these groups. They do not test arbitrary combinations, self-contact between all flexible layers, twisting, or pressure loads. Both full assemblies reopened as 164 closed solids and the section as 127.

The rear fabric, seam, empty pouch, folded tail and leads follow the bend. The fixed-length deployed vine, stationary delivery hose and base station are outside this model. The swept solids allow differential path length geometrically. At 32° a transmitter lead 8.35 off the bend neutral plane needs about 4.66 of sliding travel from straight, or 9.33 across both extremes. Verify slack, abrasion, lead exits and cloth gathering with a real sample. A smooth bent skin is an envelope for wrinkling. The central signal bundle reserves space through the new neck only.

## Drive acceptance

The NFP 12 V 64:1 catalog operating point used in the previous design is 140 rpm at 1.01 kgf·cm. The target is 0.55 kgf·cm combined. With the 21/18 speed increase and assumed 72% efficiency for the existing train, the added drive needs at least 88.24% efficiency. At 90% it delivers an estimated 0.561 kgf·cm, only 2% reserve. With 10% slip, 2.32 compressed fabric stack and 8.10 shaft centers, calculated fabric feed is 44.49 mm/s. Extra losses can reduce loaded motor speed. Neither value has been physically verified.

1. Confirm a custom 8.10 shaft projection with 2.60 D-flat length. The original 10.50 projection collides with the socket. Confirm the motor plate, bearing seats, axial retention, socket attachment and input journal with the suppliers.
2. Qualify a bidirectional Ø2.5 flexible shaft at the specified bend and torque. The core, liner, braid, swage and journal interfaces are envelope models. Supplier construction, tolerances, rotary termination, fatigue life and attachment to the guard and carrier remain open. The front boot needs material selection, bond design and mechanical travel limits. These links have no active steering actuators.
3. Test a guarded bench assembly with the actual welded tail and empty pouch. Check feed at 0.55 kgf·cm combined in both directions straight and bent. Target 42 mm/s sustained or 3 m in 71.43 seconds. Measure torque loss, power draw, heat and slip. Check actual tip travel separately. Then test the intended physical corners with measured clearances. This is a prototype for fit review.

## Files

BOM.html retains previous supplier price snapshots. The custom motor change and articulation assemblies need quotes. Body-index.csv maps the assembly names to BOM lines. Fabrication.csv lists the standalone print and drum files in CAD. RFQ files are supplier references. Meshes contains rendering assets, including cuts through components. Do not use them as shop files.

The model uses Python 3.13 with cadquery-ocp-novtk 7.9.3.1.1. From the folder containing TRAZE-E run python3 TRAZE-E/Source/build.py then bash TRAZE-E/Source/solid.sh Straight Articulated Mechanism on macOS with SolidCraft installed. Source/Seed.step is the original D.1 geometry input. The individual unchanged shop files are retained in CAD. Blender 5.3 can render each view using blender -b -P TRAZE-E/Source/render.py -- Curved and the same command with Open.
