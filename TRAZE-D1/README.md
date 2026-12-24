# TRAZE D.1 | Tip, fabric and leads

Start with [Review.html](Review.html) in a browser. Select a render and use its SolidCraft link. Each CAD view also has a matching STEP file. All dimensions are in millimeters. The scope is the tip and a straight length of vine. The remote base, reel, pump, controller and pressure vessel are outside the model.

| SolidCraft file in CAD | Bodies | What to inspect |
|---|---:|---|
| D1-tip.sc | 110 | Complete tip and short fabric sample. Includes the three steering tendons, four leads and terminal clearance. |
| Inside-fabric.sc | 75 | Section through the skin, roller passage, motor and steering head. Some cover hardware and gears hidden. |
| Exploded-all.sc | 110 | Same body names as the assembled tip. The outer skin, folded tail and wiring sit to the left of the hardware. Spacing illustrates grouping only. |
| Textile.sc | 12 | Isolated skin, tail, closure, seam, split flaps, edge reinforcement and the gathering at the lip. |
| Deployed-3m.sc | 125 | Straight outer wall and folded tail continue to X −3000. Four leads continue alongside the tail. Empty pouch for the retraction study. |
| Hose-stationary.sc | 126 | Separate stationary layout with raised flaps, bond edges and a hollow 4 OD × 2 ID tube between X −3000 and −63. |
| Pouch-sections.sc | 31 | Two 10-long samples at X −150 to −140, separated for inspection. The cream ring is the hose. |
| Flat-coupon.sc | 6 | Six flat sample pieces at modeled thickness. Use Patterns/Coupon-250mm.dxf for outlines. |

## Fabric construction

The nominal deployed OD is 32.50. A 0.10 wall gives 101.79 mid-wall circumference. With 6.00 overlap the trial wall blank is 107.79 wide. The cap is 15 wide and 0.04 thick over the 0.10 lap. The pouch sits opposite the seam. Two 7-wide flaps overlap by 6 across an 8-wide footprint. The 1-wide lip and edge rail are local buildup allowances. The maximum added thickness is 0.30. These dimensions are assumptions for a 70D coated nylon sample. The model does not specify a validated weld or adhesive process.

The DXF uses millimeters at 1:1. Use only CUT layers for sample boundaries. REFERENCE_ONLY marks the lap, center and bond locations. Check the 250 length against the imported scale. This is a sample for measuring fit and friction. The full tube requires material for both the deployed wall and returning tail, plus the turn, attachment and reel allowances. Do not use the 3 m datum as a production cut length.

The split pouch is modeled in two states. The stationary tube exits the raised section at X −125 and ends behind the collar. The change from raised to flat sections is schematic. The tube does not reach the camera or model an end fitting. Its smallest nominal radial clearance under the inner raised flap is only 0.03. Do not infer working clearance from the static view. The empty configuration excludes the tube. No medical or pressure qualification has been performed.

## Assembly and limits

The head runs from X −97 to +91.12 and reaches Ø38.10. The skin and wires extend past the rear. The 3 m models use joined sections at X −125 for inspection. The cap is supported at the seam center. Its edges approximate a bridge over the lap. Return strips follow constant angles, so their widths decrease near the crown. The 0.30-long Gather_transition web connects the six-pass section and the return envelope in CAD. It approximates gathering without simulating cloth strain, wrinkles or preserving area through the turn. The packed inserts represent thickness. They do not trace every tape edge through the folds.

The lead model assumes a rear feed alongside the return tail. Threading inside the flattened lumen, strain relief, soldering and base routing are unresolved. The electronics, coils, camera, motors and terminal space include supplier envelopes. The PCB has no finished trace layout. Body-index.csv maps all views to BOM lines. Multiple segments of a continuous part are inspection bodies, not additional order quantities. The earlier sourcing prices are carried forward. Use BOM.html, Quote-list.csv and Fabrication.csv for the purchasing and fabrication status.

The 21-tooth input drives an 18-tooth bevel gear. At 140 rated gearbox rpm and a 2.32 stack the estimated feed is 49.43 mm/s before slip and 44.49 mm/s at 10% slip. At assumed 72% mechanical efficiency the combined torque estimate is 0.623 kgf·cm. These are predictions. The Ø7.50 sleeves need 43% radial compression in this configuration. A sample test must establish traction, fabric drag, tip travel and thermal performance. Custom gear flanks, retention and load capacity still need supplier approval.

Only the standalone CAD folder STLs listed by Fabrication.csv are print inputs. Meshes is for Blender. Keep Source/Seed.step as the prior geometry input. For regeneration from the parent folder use Python 3.13, cadquery-ocp-novtk 7.9.3.1.1 and numpy. Run the following commands in order with the macOS SolidCraft CLI and Blender 5.3 installed.

```sh
python3 TRAZE-D1/Source/build.py
bash TRAZE-D1/Source/export.sh D1-tip Inside-fabric Textile Exploded-all Deployed-3m Hose-stationary Pouch-sections Flat-coupon
python3 TRAZE-D1/Source/catalog.py
blender -b -P TRAZE-D1/Source/render.py
```

The STEP and SolidCraft models contain imported solids. Changes to fabric sections and offsets are made in Source. The saved section image is a separate SolidCraft snapshot. Prior rigid shop files remain unchanged.
