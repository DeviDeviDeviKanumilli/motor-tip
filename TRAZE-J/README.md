# TRAZE J  /  Chamber and fabric transfer

**Unpressurized fit model. No allowable working pressure has been established. Do not fabricate this model as a pressure vessel or use it for powered or human trials.**

Open Release/System_J.sc for the deployed model or Release/Stowed_J.sc for the portable configuration. Both use the Rev I straight tip hardware. Tip_J.sc isolates the robot. Chamber.sc omits the station and reel. Crown_test.sc isolates the full-width section, crown, winding and two locks. Matching STEP files are supplied. Native files are static imports.

![Engineering views](Views/Details.png)

## Pressure boundary

The prior lid used through-clearance geometry at both mating parts. The new joint is specified with twelve blind M5 × 0.8 seats and a separate four-fastener M3 × 0.5 drive-seal carrier. **The thread schedule in Delta.csv is controlling.** CAD represents major-diameter interfaces, not helical threads or machining drill diameters. Smooth cylinder contact cannot carry the assumed tensile load without real engagement. Engagement.csv records the head seats and nominal overlap lengths. It is not a strength calculation.

A continuous captured seal replaces the flat perforated sheet. The closed envelope preserves cross-sectional area. The geometry gives nominal 20% squeeze and 70.1% groove fill. No material, swelling, permeation, finish, extrusion, tolerance or service-life approval is implied. The housing includes the outlet and inlet. Five through-wall adapters are now integral lid bosses. Interfaces to actual valves, gauge, gland and sensor remain conceptual. The moving spindle still uses a seal allowance.

The exported pressure cavity was isolated from the exterior after digitally closing all intentional openings. With the outlet reopened it joined the exterior, the expected negative control. This boolean test cannot detect actual leakage, prove gasket contact pressure or qualify the shaft seal. The earlier audit's illustrative load case gives about 1.22 kN on the opening alone. No test or operating setpoint is specified. Material, fatigue, joint preload, deformation, relief and vent capacity, dynamic seals, independent protections and a competent pressure-system assessment remain mandatory for a pressure release. See [HSE pressure-system guidance](https://www.hse.gov.uk/pressure-systems/user.htm) and [Parker seal design reference](https://www.parker.com/content/dam/Parker-com/Literature/Praedifa/Catalogs/Catalog_O-Ring-Handbook_PTD5705-EN.pdf).

## Textile transfer

The old 0.30 mm gather disk is removed. The incoming six-pass pack now ends at X −13.50. Pack_to_pleat_space reserves a 9.20 mm transition to the paired reverse pleats. From X −4.30 to −3.00 the assembly includes separate 0.10 mm wall, 15 × 0.14 mm seam allowance and 8 × 0.30 mm pocket allowance solids. They are nominal CAD layers, not a qualified seam design. The nearest measured wall clearances were 0.142 mm at the two housing halves and 0.170 mm at the crown. The first available uninterrupted lane is 16.56 mm.

Crown_turn_space is the swept clearance allocation for the turn and return through X −32. It includes the thicker pocket allowance around the full azimuth. The earlier sweep intersected the housing and collar. The revised piecewise sweep passed the selected local hardware checks both nominally and with an extra 0.08 mm offset on each side along the section directions. This offset is not a guaranteed shortest clearance. See Checks/Before.log, Envelope-final.log and Sections.csv.

Turn.obj shows a proposed zero-thickness textile mid-surface in local tip coordinates, in mm. Groups identify wall, seam and pocket locations. The 44 cross sections preserve π × 32.4 = 101.788 mm to within 0.001 mm. The OBJ is a visualization of material correspondence. **This is not a solved cloth simulation.** Corresponding routes span 45.39–66.08 mm through the turn. That spread flags possible axial strain and shear. The ideal folds tend toward zero radius at release. Both fold self-contact and finite bend radius need resolution. The 9.20 mm upstream transition is an allocated space, not a mechanism that guarantees pleat formation. Do not count either space as solid material or mass.

First verify a passive, unpressurized textile specimen with actual seam and empty pouch. Observe whether folds enter and relax in both directions. Track longitudinal marks, snagging, drag and fabric damage. Reject the approach if folds cannot redistribute, crease radii are incompatible, or the force exceeds the independently verified drive budget. The current 90° poses are previous-revision evidence only.

## Remaining work

Pending.csv preserves all 39 original findings and separate Rev J dispositions. The dedicated emergency-stop button is optional for this revision. Its earlier visual geometry is retained. Safe isolation, fault handling and prevention of unintended restart still need a design before powered trials. No physical test, pressure rating or procurement release is claimed.

## Reproduction

Use the repository root as the working directory. Install the Python dependencies from [requirements.txt](../requirements.txt). The [Inputs](Inputs) directory holds the station bodies in deployed and stowed positions, the inherited straight tip, their metadata and the original findings. These are rebuild inputs. Open [Release](Release) for complete assemblies.

Run in a separate checkout because the scripts overwrite generated outputs. The first loop rebuilds geometry and generates the intermediate turn data. The second stage requires the SolidCraft macOS CLI at the path in Source/native.sh.

```sh
set -e
for script in pleat chamber gather envelope transfer assembly; do
  python3 "TRAZE-J/Source/$script.py"
done
bash TRAZE-J/Source/native.sh Chamber Crown_test Tip_J System_J Stowed_J
for script in boundary joint status; do
  python3 "TRAZE-J/Source/$script.py"
done
```

## Review images

The root [engineering handoff](../README.md) uses the straight Rev J exports. To regenerate the three renders from the repository root with OCP and Blender installed, run the following commands with Blender on PATH.

```sh
python3 TRAZE-J/Source/mesh_views.py
blender -b -P TRAZE-J/Source/render.py -- System_J
blender -b -P TRAZE-J/Source/render.py -- Tip_J
```
