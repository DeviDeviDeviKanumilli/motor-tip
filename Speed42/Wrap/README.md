# TRAZE | Fabric and lead routing study

Open Wrap-cutaway.sc to see the lower half of the return skin, the full folded bundle and the lead routes. TRAZE-wrap.sc includes the closed exterior and the steering head. Pack-section.sc is a short longitudinal sample cut at the roller axes. The original rigid CAD and purchase files are unchanged.

| Color | Model | Assumption |
|---|---|---|
| Orange | Hollow folded tail and returning skin | Ø32.5 deployed, 0.10 wall, six passes |
| Brick red | Seam allowance | 15 wide × 0.14 added thickness, split between two passes |
| Green | Empty pouch | 8 wide × 0.30 folded, 7.8 wide at the nip, no delivery tube |
| Blue | Two transmitter leads | Ø0.61 jackets, rear bore to winding face |
| Red | Two motor leads | Ø0.61 jackets, to the terminal keep-out |

All dimensions in mm. This is a static fit study. The wires enter the rear of the cartridge within the deployed skin, alongside the folded return tail. They bypass the nip. This assumes a rear feed in the pressurized space. Routing from the base, feedthroughs, slack control, strain relief, allowable bend radii and solder joints remain unresolved. The modeled paths do not establish that leads can be threaded down the collapsed lumen.

## What the model represents

The folded section preserves the 101.79 mm nominal mid-wall perimeter. At the crown the return is an axisymmetric clearance envelope following the front radii and turning back under the collar. It has a different perimeter. The seam and pouch use constant-angle sectors on the return, so their local widths decrease toward the center. The end at X −5 and the start at X −4.7 are deliberately separate. The actual change from folds to gathered fabric and the wrinkles needed through the turn are unresolved. The dimensions on the return cannot establish a physical fit of the full-width seam and pouch. Do not fabricate the skin from the revolved solid.

## Drive implications

At 8.10 center distance a 2.32 stack leaves 2.89 effective radius per roller under the flat-contact approximation. Each free Ø8.50 sleeve deflects 1.36 radially, about 54% of its 2.50 radial thickness. The core clearance exists in CAD. Foam response, bulging, compression force and traction need measurement.

Using the [motor vendor's rated 140 rpm](https://nfpshop.com/product/16mm-micro-coreless-motor-model-nfp-gmp16-1625) with an estimated 5.78 effective diameter gives 42.37 mm/s before slip. Just 0.87% slip consumes the margin. At 5% slip the estimated speed is 40.25 mm/s. This replaces the earlier bare-tail estimate for this scenario only. The previous torque budget excludes any extra drag from this stack. Do not release the drive based on these calculations.

Make a coupon with the actual weld, tape and pouch. Measure loaded thickness and pull force, confirm free passage around the lip and under each bearing, then measure loaded line speed at the roller and tip travel separately. Check for wire chafing and fabric accumulation. Physical testing has not been performed.

The assembly, cutaway and roller section reimported as 105, 28 and 10 valid STEP solids. The nominal skin, sector bands and wires were checked against the hardware. A bounding envelope screened the folded pack against the same parts. No positive overlap above 0.000001 mm³ was found in these checks. Terminal ends and the packed inserts are simplified. The collar and fold transition require physical validation.

Rebuild from the project root with the Speed42 dependencies using python3 Speed42/Wrap/build.py followed by bash Speed42/Wrap/show.sh. Preserve the sibling Tail, Source and CAD folders.
