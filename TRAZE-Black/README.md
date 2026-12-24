# TRAZE Black • Portable base concept

Open CAD/Portable.sc for transport or CAD/Carry.sc for the upright handle. Both configurations contain the same 221 bodies. Access shows the cover removed. Layout hides the outer walls as well. Open Review.html to compare the four views. All measurements are in mm.

The package combines the air pump, winding reel, separate pressure chamber, vent and relief hardware, liquid module, control panel and battery bay on one removable-cover chassis. External dimensions include feet, badge and grip bands.

| State | Length | Width | Height |
|---|---:|---:|---:|
| Handle down | 373 | 304 | 257.6 |
| Handle up | 373 | 304 | 326.6 |

Compared with the exposed 399 × 287 × 215 station, the enclosure shortens the longest dimension by 26 and adds 17 in width and 42.6 in stowed height. This is a portable package with a larger total bounding volume. The envelope covers the stowed reel and short sample fabric stub. It excludes the separate Rev F tip, deployed vine, fluid supply and any charger.

## Finish and dimensions

The black edition retains the TRAZE Go layout. Four external wraparound guards and matching lid caps add 8 mm to length and 6 mm to overall width compared with Go, without changing the maximum height. The case is matte black with graphite hardware, a silver wordmark, orange grip bands and a bright stop control. The display is shown unpowered. The new parts are appearance and fit concepts.

## Carry and access

- The folding handle pivots through 90° on two pins. Four concealed fasteners connect the clevises to a ribbed removable cover. Six recessed fasteners retain the cover. The deck, walls and cover bosses are separate CAD bodies representing an integrated chassis. Joint construction, inserts, detents and carry strength remain to be engineered.
- The underside pockets remove 580.2 cm³ from the two solid plate blanks while retaining ribs and attachment lands. Material, stiffness, payload, balance and finished mass are unverified. Do not assume the handle has a rated load.
- The front recess protects the controls. The dark transport plug covers the vine port. The rear cutout reserves access to the independent liquid module. Vents and openings mean the outer case has no water or dust rating. The removable cap is not a pressure closure.
- The leads, cables and tubing are routing envelopes. A 114 × 49 × 57 battery volume fits under the two straps, with a separate connector envelope. This is a 12 V packaging assumption. No pack, charger, protection circuit or runtime has been qualified. External DC access remains at the front. Electrical switching and interlocks are unresolved.
- Removing the lid exposes the battery bay and inner chamber. With the cover removed, the vertical bounding boxes above the battery, pressure shell and chamber lid clear the stationary outer case and deck. This test excludes harnesses, straps, fittings, tools and internal subassemblies. The sensor and vent leads require disconnects or service slack for chamber access.

## Evidence and limits

The source checks all 24,310 folded-state body pairs, dismissing separated bounding boxes before checking candidate intersections. No common volume above 0.00001 mm³ was detected. The handle was screened against the lid hardware in 19 poses from 0° to 90°. These are rigid geometry checks. The mechanical stops, finger clearance throughout motion, shock, vibration, pressure integrity, electrical isolation, cable retention and heat dissipation have not been validated.

All four STEP files were reopened in OpenCascade. SolidCraft imported each design as closed solids. Import logs record face orientation corrections. Checks/Summary.json compares native volume measurements with the source index. The corner boots and top rails represent separate bonded trim. Their impact resistance, adhesion and durability have not been tested. The black appearance is defined in the SolidCraft files. Neutral STEP importers may display uncolored geometry.

The pressure system inherits the prior base design's unresolved qualifications. The outer case is ventilated and must never serve as the pressure chamber. Treat this as an unpressurized fit model. No pressure rating, relief setting, rescue suitability or human-use qualification is established. The original 20 mm spool core and 91 mm roll envelope remain. Ten metres requires effective winding pitch at or below 0.619 mm. Actual capacity depends on the folded textile, seams and pouch.

## Source

The generator is the editable design definition. SolidCraft contains colored static imports. From the extracted parent use Python 3 with NumPy and cadquery-ocp-novtk 7.9.3.1.1 to run TRAZE-Black/Source/build.py, then bash TRAZE-Black/Source/native.sh on macOS with SolidCraft installed. Run TRAZE-Black/Source/verify.py for the volume checks. Use Blender in background mode with TRAZE-Black/Source/render.py for product views. Bodies.csv is the folded-state component index.
