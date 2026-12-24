# TRAZE Rev F • Articulated tip engineering prototype

**The fixed-length shaft now reaches throughout the prescribed bend range. Loaded omnidirectional motion remains unproven.** Open [Review.html](Review.html) to compare Rev E and F and inspect cloth travel. Start with [the sideways S](Release/Side-S.sc) in SolidCraft. Each .sc is a static import with a matching STEP. All dimensions below are in mm.

## Design changes

The Ø2.50 shaft stays at Y = −5.569504, Z = 0, retaining alignment with the drive. The rear joint is now defined by the concentric sleeve around this shaft. Its centerline has a prescribed length of 32 in every pose. This changes where the motor pod moves relative to the central housing. The robot centerline is free to change length. The existing 38.10 nominal local diameter and 59.88 longest nominal rigid module are unchanged. A bent robot needs more space than its straight diameter.

- The liner is split into a Ø2.90 ID / Ø4.70 OD bore liner, a Ø4.70 / Ø5.30 balanced flexible reinforcement envelope and a Ø5.30 / Ø7.40 jacket under the existing Ø9.90 reaction braid. Concentric construction aims to keep the extension-neutral axis on the shaft. Effective stiffness, bonding to the braid, allowable curvature, torque rating and end anchorage require supplier and bench qualification. Asymmetric tabs, cloth pressure and external loads may shift that axis.
- Two compliant guide tabs occupy stations 7–9 and 23–25 measured from the central housing. Their shared rounded slot is 1.83 wide by 1.10 high for the two leads. The modeled free ends slide independently. The guides are conceptual bonded features. Their attachment and strain relief beyond the free tails are unresolved.
- Both rotating faces have 0.30 axial relief from the stationary liner. The journal retains a central Ø2.50 land. An independent distance check on the exported parts gives 0.30 minimum separation at the socket and 0.20 at the journal land in the straight datum. The swage recess is shorter and must be qualified for pullout and torque. These dimensions exclude tolerance, bearing float and runout.
- The fold, seams and pouch pass move together at the 5.95 Y reference. The main assembly shows the outer skin as a smooth routing envelope. The separate Feed STEP studies show how much different portions of the fabric would have to slide if none could stretch.

## Scope and evidence

| Assembly in Release | Rear bend and azimuth | Front bend and azimuth | Net turn |
|---|---|---|---:|
| Straight | 0° | 0° | 0° |
| Side-S | 32° at 90° | 24° at 270° | 8° |
| Vertical-S | 32° at 0° | 24° at 180° | 8° |
| Compound | 32° at 225° | 24° at 315° | 39.22° |
| Reverse-C | 32° at 270° | 24° at 270° | 56° |

+X points toward the nose. From the middle housing, each end bends outward toward (0, sin φ, cos φ). At rear angle θ in radians a routed point (y,z) changes length by −θ[(y + 5.569504) sin φ + z cos φ]. The new shaft offset relative to the rear bend axis is zero. At 32° its end spacing is 31.59 and its arc length is 32.00. This equality follows from the prescribed motion and does not predict how a real loaded joint bends.

The independent joint grids each contain straight plus four angles at every whole degree of azimuth. Rear increments are 8° and front increments are 6°. Checks/Results.json covers 2,076,481 pairings, including 5,760 S cases. No shaft chord exceeds 32. Conservative axial projections of measured Rev E group boxes, enlarged relative to the new axis as appropriate, remain separated by at least 15.94 rear, 6.52 front and 82.11 between the two end groups. The changed rotating faces remove material, tab footprints remain inside the bridge envelope, and free-tail changes occur behind the pod. These are separating-plane bounds. They are not nearest-surface measurements.

OpenCascade checked the five full poses for valid solids, positive-volume intersections above 0.00001 mm³ between groups, neck interference and changed rotating parts against their host groups. The straight bridge profiles and tabs were checked before bending. They follow the same circular mapping with all offsets inside its curvature radius. Each STEP reopened with 168 valid solids. Native-checks.csv uses SolidCraft body volumes to verify core length and sliding wire travel. Small STEP import tolerance warnings are in Checks. The appearance conversion disables redundant feature validation. This work excludes a full self-contact solution, steering bellows actuation, twisting, arbitrary buckling and dynamic collision simulation.

## Fabric and wiring

At 32°, maximum travel from straight is ±5.38 for TX0 and ±5.19 for TX1. The fold reference needs ±6.44. Fold edges may differ from that reference by up to 2.53. The actual folded section centroid is slightly asymmetric, so the volume-equivalent change can differ from the chosen reference. The outer skin needs up to ±12.19 at one generator. The length difference between diametrically opposite edges is 18.15. This is substantial for a 32-long bend.

CAD/Feed-*.step shows only the last 16 nominal mm of the 11 cloth layers in the rear pod frame. The oblique free boundary accounts for each longitudinal line's required travel. The volume check compares each layer with its straight volume minus the corresponding bend demand. The studies represent independent sliding, not a cutting pattern. Bonded seams and pressurized cloth may prevent this motion. The full assembly and feed studies are alternative representations of the free boundary. Do not merge them.

See [Bench.md](Bench.md) and Checks/Bench.csv for the required physical checks. No powered, pressurized or fatigue test was performed. Do not release these parts for production on the basis of this package.

## Regeneration

From the archive parent with Python 3, NumPy and cadquery-ocp-novtk 7.9.3.1.1, run Source scripts with the TRAZE-F/Source/ prefix. Run build.py, cloth.py, gauge.py, clearance.py, sweep.py and bench.py. On macOS run `bash TRAZE-F/Source/native.sh Side-S Compound Vertical-S Reverse-C Straight` with SolidCraft installed, then run verify.py. Optional illustration generation uses mesh.py followed by Blender in background mode with render.py and the argument after -- set to Side. Rev E inputs are included for reproducibility. The source scripts are the editable design definition.
