# TRAZE • Supplier-fit trial based on C.3

**One tip, US sourcing, USD.** Open TRAZE-BOM.html locally for clickable purchase and drawing links. Blue fields accept quotes. Export your changes before closing the tab. The CSV is a static copy. Prices were checked during the sourcing run on December 22, 2026, US local time. Confirm stock, variant, shipping, tax and any minimum order at checkout. No orders, uploads to vendors or requests for quotation have been made.

## Cost and scope

The 42 rows cover the modeled mechanical head, associated fabrication stock, preliminary tip electronics, and local transfer components. The pressure plant, reel, vine, external pouch, base power, communications infrastructure, deployment tether and liquid equipment are outside this tip BOM. CAD labels are mapped once each in Part-map.csv. The 86th body reserves room for terminals, with no extra purchase. Several reference bodies belong to one purchased assembly.

| Line type | Count | Listed pack total |
|---|---:|---:|
| Nominal, stock, sample and modify | 13 | $234.06 |
| On hold pending integration | 11 | $191.27 |
| Supplier quote | 12 | Open |
| Selected pack price pending | 3 | Open |
| Unfinished design | 3 | Open |

The $425.33 sum includes the on-hold items, including a $122.20 wire spool and separate bench transmitter. It is neither a complete cost nor a suggested order. Material counts include full spools. Prices for labor, motor modifications, shaft grinding, tooling, adhesives, board assembly and custom manufacture are excluded. The suggested **$38 trial** is one of each motor and four two-packs of bearings. It is a subset of the priced rows.

## What changed

Use CAD/Tip-Supplier.step for exchange and CAD/Tip-Supplier.sc for SolidCraft. The latter is an imported solid assembly. The complete fabrication set is listed in Fabrication.csv. Use the shop STEP or STL for printing, since the assembly uses finished hole sizes. Keep the old C.3 drawings separate. All dimensions below are in mm.

* **Retraction.** The [supplier drawing](https://nfpshop.com/wp-content/uploads/2024/03/sha-yang-ye-planetary-gear-motor.jpg) places the output 4 from the front. The shaft stays at X −34.5 while the gearbox now spans −48.5 to −30.5. The conservative body envelope ends at −64. The rear terminal volume extends to −68.5. The new housing starts at −69, adding 8 to the C.3 design envelope. Rear barrel OD is 30.68. The 32.5 nominal outer vine diameter leaves only 0.91 radial difference before wall, weld and folding. Confirm insertion with the actual tube. The larger rear shell increases weight.
* **Shaft and gears.** Stock Ø3 output projects 8 ±0.3. The modeled projection is 2.40 including a 0.50 shoulder. Ask for a factory short output. If unavailable, have a shop shorten and deburr an isolated shaft and measure runout and the D flat. The stock shaft cannot be installed unmodified. The rear motor stub and terminal space are simplified. The gearbox no longer provides axial restraint for the idler. Fit the new headed spindle from the gear side with the bushing and gear already on it. Head-to-gear gap is 0.15, cover-side gap 0.12. Ignore the previous Ø2 × 6 idler instruction. Retain the spindle in the cover and confirm gear float.
* **Speed.** The [12 V A35 603:1 table](https://nfpshop.com/product/12mm-metal-gear-motor-model-nfp-n20-gm1218s) lists 0.8 kgf·cm at 27 rpm. The former 0.55 kgf·cm roller estimate divided by assumed 80% efficiency requires 0.6875 kgf·cm. With 1:1 gearing and Ø8.5 free sleeves, 27 × π × 8.5 / 60 ≈ 12.0 mm/s. The former 42 mm/s goal requires 94.4 rpm under load. The 236:1 option only lists 0.3 kgf·cm at 70 rpm. No listed 12 V ratio meets both assumptions. Resolve the measured pull requirement before accepting this tradeoff.
* **Steering.** The [motor drawing](https://microdcmotors.com/wp-content/uploads/2025/03/NFP-612-266-MG-dc-gear-metal-motor-dimension.jpg) gives a 23.25 body with 4 ±0.3 projection. The body occupies X10.75–34. The 5 thick bulkhead occupies X24.5–29.5 with Ø6.25 bores. The three radial screws index at X27. Confirm their contact on the measured gearbox. The position is close to the pair of gearbox fasteners, so clock the cans first. The PCB face at X8.5 leaves 2.25 for leads and component clearance. The board has no placed electronics. Test lead egress before soldering. The 3.7 V motor needs a suitable rail and current limit. Stall torque is not a continuous rating.
* **Drums.** Barrel starts at X34.85, ends at X40.30. Journal ends at X43.85. The Ø2.07 blind socket ends at X38.38, only 0.08 beyond the maximum catalog shaft tip. The flat starts at X35.55 and is 0.55 from center. This is a nominal fit with little axial margin. Measure the pilot boss, D flat and shaft on all three motors before machining. Tie off through Ø0.80 before closing the plate. Verify axial retention, slip and loaded winding diameter.
* **Lamps and camera.** [Kingbright package drawing](https://www.kingbrightusa.com/images/catalog/SPEC/WP7104QWC-D.pdf) informed the enlarged lamp pockets and clipped-lead envelope. Bonding and light sealing remain unresolved. The Caddx candidate is only checked in plan. Maximum modeled camera body depth is 8 with a Ø10 lens extending 6.8 farther. Obtain a full drawing or sample before committing to the dome. An analog camera needs a video path. A control radio alone cannot accept its output.
* **Wiring and coils.** Two Ø0.61 conductors stack across Z in the rear TX seam. Route the pair around the offset at X −29.7 before closing the cover. Trial-fit bend radius and strain relief. The two shaped coils are custom envelopes. A 5 V module or stock Qi winding has no demonstrated fit or power margin. Confirm electrical design with the winder before ordering the PCB. The inner radio requires its own physical location and backhaul.

## Build sequence and validation

1. Measure drive samples, bearing fits, the fabric stack, and loaded roller current and torque. Use the actual seam and pouch for the nip test. Confirm whether the speed tradeoff is acceptable.
2. Print the two cartridge halves and gauge their pilot bores. Use Fabrication.csv for drilling and tapping. Confirm that the tail and motor leads pass, the PCB and winch stacks clear, and the gear-side cover lifts. Trial-assemble the sleeves, shafts, bridge and retained gears before bonding anything.
3. Seat the opposed M1.6 × 3 crown screws at R14.00. Use three M2 × 8 service screws. Fit the bearing pins through the collar access bores and clock the ring gap at +Y, 90° from the split plane. Capture the RX shield and route the leads before fitting the flange.
4. Fit four M2 × 4 low heads at the flange and four at the PCB. Fit the bearing plate with three flat M2 × 4 screws on R14.60 stops. Thread the tendons through fairleads and bellows and tie stopper knots inside the dome. Fit lamp leads, window and camera only after a dry fit. Confirm all skin contact areas are smooth.
5. Check collar load, motor temperatures, sleeve traction, axial play, power transfer and wire movement on a fixture. No pressure, rescue or human-use qualification is implied.

See CAD/Checks.txt for exact CAD checks and CAD/SolidCraft.log for translator notices. All 86 bodies imported closed. Edge tolerances adjusted by at most 0.000001495 mm in SolidCraft. Vendor envelopes are simplified. Static checks do not establish real tolerances, motor performance, insertion order, contact force or flexible motion.

## Regeneration

Source scripts expect the project directory containing both RevC3 and Procurement. In a copy of that directory run Source/fit.py, Source/validatefit.py, Source/probes.py and Source/bom.py via their Procurement/Source paths in that order. Python 3.13 and cadquery-ocp-novtk 7.9.3.1.1 were used. To refresh the SolidCraft file use SolidCraft CLI to import CAD/Tip-Supplier.step. The files already supplied do not require Python to open.
