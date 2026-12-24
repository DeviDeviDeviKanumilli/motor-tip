# TRAZE • Air station A

Open Review.html in a browser or CAD/Station.sc in SolidCraft. Units are mm. This is a separate base module for the Rev F tip. The connecting vine is represented by its wound stock, a folding transition and a short outlet stub. The full deployed length and the tip are outside this assembly.

**Use for unpressurized layout review only.** The box is an unqualified geometry study. It has no established working pressure. The modeled valve and pump envelopes do not establish protection, flow or sealing. No breathing-air, medical, rescue or human-use approval is implied.

## What to open

| CAD stem | Solids | Contents |
|---|---:|---|
| Station | 140 | Full base, cabling, pneumatic and liquid modules |
| Inside | 76 | Deck and mechanism with pressure housing and harness hidden |
| Air_train | 63 | Pump, inlet plumbing and lid devices in their station positions |
| Pump | 24 | Diaphragm pump, pad, filter, hose, check and bulkhead |
| Reel | 23 | Payout, textile envelopes, motor and outlet |
| Liquid | 13 | Independent motor, bracket, roller head and tube envelope |

Each has a native SolidCraft import and a STEP. Bodies.csv lists the grouped solids, bounds and volumes. The assembled envelope is 399 × 287 × 215 including feet, free fabric and ports. The deck is 335 × 287 × 8. The 185 × 100 shell has an open top, a 2 mm gasket envelope and a 10 mm cover. Positive X is payout. The shaft center is X −10, Z 81.5. The outlet center is Y 0, Z 36.

## Pneumatics

The inlet filter feeds the external diaphragm unit. Its pressure hose turns through a 20 mm centerline radius into the nonreturn component and rear-wall fitting. The pressure sensor, gauge, solenoid vent and mechanical relief each have independent lid ports. A fifth port is reserved for the sealed electrical feedthrough. The control panel models an emergency stop, speed demand, screen and power entry. Cable runs represent space for the harness. No functional circuit, switching logic or pressure control is implemented.

The [KNF NMP850KPDC-BI4 HP data sheet, page 2](https://knf.com/fileadmin/Global_files/Downloads/Product_OEM_Process/Datasheets/DB_NMP850HP_EN_05062025.pdf#page=2) lists a 12 V version with 7 L/min at atmospheric pressure and 2.2 bar relative maximum operating pressure. These are different operating points. Neither is a chamber rating. I used this family as the packaging reference, including the nominal 5 mm port and 2.6 mm fixing-hole features. Housing, pad, fastener placement, port directions and hose ends are simplified. Obtain the exact supplier model before making mounts. Every other purchased component is a generic envelope.

The original design targets of 30–100 kPa growth and 12 ± 2 kPa retraction remain inputs only. No relief setpoint was selected. A nominal relief range beginning at the upper operating target leaves no documented control margin. The original target of 100 kPa acting across the approximate 161 × 76 opening would exert about 1.22 kN on the lid. Independent engineering review is required for a rated enclosure, retained fittings, lid loads, sealing, fault venting and relief sizing. The direct relief path follows the no-intervening-valve principle in [OSHA 1917.155(b)](https://www.osha.gov/laws-regs/regulations/standardnumber/1917/1917.155), cited as a design reference only. Applicability has not been established.

## Fabric capacity and mechanism

The requested 20 mm core and 51 mm flat width are retained. With a 55 mm roll, 10 m would require an effective winding pitch of at most 0.206 mm. Thickness and winding gaps at the pouch and seams have not been measured. I used 102 mm flanges, 56 mm clear width and a 91 mm roll. This provides 2.5 mm per side and 5.5 mm radial flange margin. At a uniform 0.60 mm pitch it holds approximately 10.32 m. The exact 10 m threshold is 0.619 mm. Measure the wound sample at its thickest region. Uneven winding may reduce usable capacity. The interactive calculator assumes uniform layers. The 2.32 mm folded nip stack from the tip is a different cross-section.

The payout motor, coupling, dynamic seal, blind bushing and encoder are envelopes. The drawing assumes bonded or clamped torque interfaces. Detailed retention, seal grooves, slip ring or lead management across the rotating spool, fabric guidance at different roll radii, and strain relief remain open. The transition from a flat strip to a folded tail is illustrative, with no contact or strain simulation. The outlet has a Ø32.5 register, Ø31.5 grip land, seal envelope, clamp and Ø26 passage. The textile is drawn at nominal Ø32.5 OD. Clamp compression and sealing require a real sample. The cylindrical seal band is a compressed space allowance.

The side-mounted liquid module is isolated from the air circuit. Its roller and tube model represents an uncompressed contact layout. Rotor drive hardware, actual occlusion, tube selection, external connections and flow performance are unresolved.

## Checks and source

The generator screened all 9,730 body pairs at the one nominal pose, using a bounding-box rejection followed by OpenCascade intersections for candidates. No detected common volume exceeded 0.00001 mm³. Zero-clearance contacts are allowed. This does not verify motion, hose fit, threaded retention, leaks, service access, mounting fasteners or load capability. The native importer reported STEP face orientation warnings on four station solids. All 140 bodies measured closed. The maximum absolute volume difference against the rounded source table was below 0.018 mm³. Logs, measured body data and the winding table are in Checks.

From the parent of TRAZE-Base, use Python with NumPy and cadquery-ocp-novtk 7.9.3.1.1. Run python3 TRAZE-Base/Source/extras.py, bash TRAZE-Base/Source/native.sh on macOS with SolidCraft, then python3 TRAZE-Base/Source/verify.py. Blender can regenerate the illustrations with its background -P option and TRAZE-Base/Source/render.py. Source geometry is editable in the generator. The .sc files contain colored static imports. Meshes are visualization intermediates.
