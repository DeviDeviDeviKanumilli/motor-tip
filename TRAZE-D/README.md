# TRAZE Rev D | Tip assembly

Open **Review.html** in a browser for the four renders, SolidCraft links and interactive drive estimates. Keep the folder together. All linear dimensions are in millimeters. This is a prototype design for a straight tip. It excludes the base station, reel and the rest of the deployed vine.

| SolidCraft file under CAD | Closed bodies | Purpose |
|---|---:|---|
| TRAZE-D.sc | 106 | Assembled rear cartridge, fabric, coil interface, collar, steering, flexure and camera head |
| Inside-D.sc | 76 | Housing cutaway with drive, lead channels and steering exposed |
| Transmission-D.sc | 31 | Motor, right-angle gears, spindle, rollers and folded material |
| Exploded-D.sc | 93 | Groups separated for inspection. Fabric, four leads and the terminal keep-out are hidden. |

Each view has a STEP counterpart. Use the assembled file for dimensions. Exploded spacing illustrates grouping only. SolidCraft holds imported solids, and the Python source regenerates the changed parts from the prior assembly. The white housing, teal cartridge, orange fabric and brass-colored gears are presentation finishes. The TRAZE wordmark and accent stripe appear only in the exterior render. The cutaway render hides additional parts for clarity.

## Dimensions and drive

The straight head spans X −97.00 to +91.12, or 188.12 overall. Reserve 190 for packaging. The collar diameter is 38.10 and rear cartridge diameter is 30.68. Fabric and lead samples extend back to X −125. The front camera points along positive X.

Retain the [NFP-GMP16-1625](https://nfpshop.com/product/16mm-micro-coreless-motor-model-nfp-gmp16-1625), 12 V, 64:1, 157 rpm no load. The rated point used here is 140 rpm at 1.01 kgf·cm. Replace both equal gears with a matched 21-tooth input and 18-tooth output bevel pair. The axes intersect at (−34.50, −5.5695, 0). The nominal outer module is 0.44 and pitch diameters are 9.24 and 7.92. The downstream spur train is unchanged.

| Assumed condition | Calculated result |
|---|---:|
| Gearbox at 140 rpm, speed multiplier 21/18 | 163.33 roller rpm |
| 8.10 shaft spacing less 2.32 folded stack | 5.78 effective diameter |
| Feed without slip | 49.43 mm/s |
| Feed at 10% slip | 44.49 mm/s |
| Feed at 15% slip | 42.02 mm/s |
| Combined roller torque at 72% mechanical efficiency | 0.623 kgf·cm |
| Minimum efficiency for 0.55 kgf·cm combined | 63.53% |

The earlier equal gears gave 42.37 mm/s before slip. The new design trades some torque for speed. It meets the assumed combined requirement on paper. If the requirement is per roller or extra drag exceeds the reserve, the rating is insufficient. Feed estimates use a flat contact approximation. Neither tip travel nor actual roller speed has been measured. Drive-check.csv varies stack thickness, speed, slip and efficiency independently at fixed torque.

The proposed Ø7.50 × Ø3.50 × 10.60 sleeves compress by 0.86 per side, or 43% of 2.00 radial thickness, versus 54% previously. The loaded contact radius stays 2.89. Check traction at thinner stacks, especially below 0.60 where the free sleeves would lose contact. Select compressible foam using measured force and wear. The free sleeve file is the purchasing reference.

## Fit and limitations

- Changed gear and transition solids passed static intersection checks against their neighbors. A conservative rotation envelope for each bevel cleared surrounding hardware, excluding the paired gear and its own shaft. Both new loaded sleeves fit inside the previous envelopes. SolidCraft imported every body closed. The STEP translator reported small edge tolerance adjustments.
- The nominal angular screen sampled 89,714 normalized cone positions. The minimum computed input phase separation was 0.958°. This screen checks tooth occupancy, not torque transmission, backlash under load or contact quality. Have the gear shop finalize conjugate flanks, thrust loads, mounting distance, bore retention, shaft fit and capacity before cutting. The RFQ gear shapes are packaging references.
- The folded tail uses a 0.10 wall, a 15 wide seam with 0.14 added thickness, and an empty 0.30 thick pouch. The new 0.30-long transition at X −5.00 to −4.70 joins the folded opening to the return envelope. The annular web approximates gathered fabric. The seam and pouch are separate references and their return widths vary with radius. The model does not conserve cloth area through this turn or simulate wrinkles. Do not print the transition or use the skin as a cutting pattern.
- The four Ø0.61 lead envelopes enter alongside the folded tail and bypass the nip. Confirm the rear feed, bend radii, seals, slack and terminations. Routing inside a collapsed lumen remains unresolved. The fluid line is withdrawn for retraction and is excluded from this model.
- Steering motors, camera, electronic board, winding and terminal volumes remain fit references. Validate drum retention, steering torque, cable knots, camera depth, flexure travel, power transfer, heat and data routing. The board layout and harness are unfinished.

## Purchasing and verification

BOM.html and BOM.csv contain 47 lines. Part-map.csv ties every assembly body to a line. The $269.04 priced subtotal includes the optional base driver. A further $191.27 covers held candidates. There are 21 unpriced lines. Prices carry forward from the sourcing review. Shipping, tax, custom manufacturing and labor remain open. Use Quote-list.csv for custom requests, and Fabrication.csv with the individual CAD files for the print and drum list. Only use the 14 standalone STLs in CAD for printing. Meshes contains rendering assets.

Before release, gauge the actual motor and bearing fits. Verify the gear contact pattern by hand. Measure stack thickness and pull force on a full welded seam and pouch sample. Check passage at the crown and under each locking bearing. In a guarded fixture, confirm 42 mm/s sustained at 0.55 kgf·cm combined over 3 m in both directions, equivalent to 71.43 seconds maximum at steady speed. Record slip, motor voltage, current, temperature, chafing and power-off holding. Separately measure tip motion and check turns. No hardware qualification has been performed.

## Rebuilding

From the folder containing TRAZE-D, use Python 3.13 with cadquery-ocp-novtk 7.9.3.1.1 and numpy. Run Source/build.py, Source/sweep.py and Source/envelopes.py using the TRAZE-D/ prefix. Source/Inputs stores the previous revision as a build input. Keep the unchanged shop files in CAD. Run bash TRAZE-D/Source/solid.sh with SolidCraft installed on macOS, then run the Python package.py and performance.py scripts in Source. Render with blender -b -P TRAZE-D/Source/render.py using Blender 5.3 and Arial Bold Italic. The SolidCraft script opens the cutaway and writes reports under /tmp for the BOM checks.
