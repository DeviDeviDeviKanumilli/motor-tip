# TRAZE | Fabric in the retraction cartridge

Open Tail-path.sc for the exposed routing view or TRAZE-loaded.sc for the complete assembly. The orange body Hollow_tail_70D_6_pass is one continuous hollow wall. The free ends are section cuts at X −125 and −0.4 mm. Nip-section.sc isolates the roller stack cut through the shaft centers. Look from positive X to inspect the folded section. All dimensions are mm.

This alternate loaded state keeps the drive centers fixed. It replaces the two unloaded silicone envelopes with full 10.60 long sleeves and contact flats spaced 1.74 apart. The previous installed envelopes ended at Z −5, short of the roller core at −7.23. Use the free sleeve drawing for procurement. The tail is fabric, not a printed component.

## Assumed fold

One 32.5 OD coated 70D tube with an assumed 0.10 wall folds into six parallel passes on 0.30 pitch. The cross-section preserves the nominal mid-wall circumference of 101.79 mm. The idealized bundle measures 1.74 × 8.59. Each flattened pass has only 0.04 internal clearance. The path uses translated cross-sections, without modeling strain at bends. The section does not include seam tape, the fluid pouch, wires, or the outer wall turning back over the crown. The loaded shape is a routing study. Do not use the CAD material density for fabric mass.

## Checks before use

The 95 STEP bodies passed solid validation. A rectangular envelope enclosing the folded section clears the stationary components with contact at the two sleeve flats. The two revised sleeves clear the rest of the hardware. This does not demonstrate feed under load.

With 8.10 center spacing the nominal contact radius is 3.18 per roller. Each Ø8.50 sleeve must deflect 1.07 radially, about 43% of its 2.50 radial thickness. A first-order 6.36 effective diameter would need 126 rpm for 42 mm/s and give 46.6 mm/s at 140 rpm before slip. This supersedes the unloaded speed estimate for this trial only. Measure actual feed, foam compression, force and current using the full seam and pouch stack. Do not assume a wire can pass inside the 0.04 clearance. Resolve the lead bypass before powered testing.

Run tail.py from the project root with the parent Speed42 source dependencies, then bash Speed42/Tail/show.sh on macOS. Original rigid fabrication files are unchanged.
