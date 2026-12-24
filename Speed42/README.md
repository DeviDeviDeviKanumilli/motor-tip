# TRAZE • 42 mm/s prototype drive

For the seam, pouch, leads and crown return see [Wrap](Wrap/README.md) and Wrap/Wrap-cutaway.sc. The estimated speed with these additions is 42.37 mm/s before slip.

For the bare fabric-loaded model open **Tail/Tail-path.sc** or **Tail/TRAZE-loaded.sc**. See [the loaded geometry notes](Tail/README.md) for the revised speed estimate and wire clearance issue. The following figures refer to the original roller model.

Open **CAD/TRAZE-42-Drive.sc** in SolidCraft for the complete tip. **Drive-only.sc** isolates the 26 drive and roller bodies. Both are imported solids. The Python generator holds the design parameters. Use CAD/Tip-42.step for exchange and the individual cartridge files for pilot holes. Do not mix this 190 mm assembly with the 162 mm supplier trial or older C.3 cartridge drawings. Length increased 28 mm. The rear is Ø30.68 mm and maximum tip diameter is Ø38.10 mm.

## Motor selection and operating point

Select [NFP-GMP16-1625, 12 V, 64:1](https://nfpshop.com/product/16mm-micro-coreless-motor-model-nfp-gmp16-1625), the 157 rpm no-load option. The catalog gives 140 rpm at 1.01 kgf·cm rated output. Calculations use this simultaneous point. The earlier 0.55 kgf·cm estimate is taken as the **combined** roller requirement. If each roller needs that torque independently, this selection is undersized.

| Quantity | Calculation | Result |
|---|---|---|
| Roller speed at 42 mm/s | 60 × 42 / (π × effective diameter) | 94.4 rpm at Ø8.5 or 99.0 rpm at Ø8.1 |
| Travel at rated motor point | π × diameter × 140 / 60 | 62.3 or 59.4 mm/s before slip |
| Assumed mechanical efficiency | 90% miter × 80% existing train | 72% overall |
| Required gearbox torque | 0.55 / 0.72 | 0.764 kgf·cm |
| Estimated delivered torque | 1.01 × 0.72 | 0.727 kgf·cm, 32% reserve |

The miter and spur stages are 1:1. Efficiency must exceed 54.5% to maintain the torque target at rated load. Effective diameter, slip, gearbox variation and thermal duty need measurement. These are roller surface speeds. Measure actual tip motion separately if the fabric doubles back.

## Before fabrication

1. Check the [motor drawing](https://nfpshop.com/wp-content/uploads/2026/12/nfp-gmp16-1625-16mm-coreless-motor-dimension-drawing.jpg) against a physical sample. The Ø16 body occupies X −91.40 to −47.90 mm. The untrimmed Ø3 shaft projects 10.5 mm with a 5 mm D flat. Verify the estimated 3.4 mm boss projection, terminal clearance and the two M2 holes on a 10.5 mm pitch circle. The 2.20 mm keyed plate leaves 1.80 mm screw engagement. Verify shaft clocking during assembly.
2. Request a matched 18-tooth miter pair with 9 mm pitch diameters and verified ≥0.10 N·m input capacity at 140 rpm. RFQ solids define space and interfaces. Have the shop finalize conjugate teeth, retention of both hubs, bearing thrust, shaft fits, backlash and overload limits. The output gear needs a torque-transmitting joint on its round journal. Confirm the integral spindle and 16-tooth spur with the same shop.
3. Gauge both MR63ZZ seats, the four service screw pilots and the fabric passage. Trial the lead route with real conductors and strain relief. The straight probes do not test bends. Verify steering torque, winch drum fit, camera depth, PCB, coil power transfer and video separately. Assume the planetary drive can backdrive.
4. Use a separate current-limited driver at the base. Verify [Pololu 4035](https://www.pololu.com/product/4035) identity and voltage at the motor under load. Establish the allowed current from the motor and gear suppliers. On a guarded bench apply 0.05394 N·m combined roller load. Measure actual fabric speed, terminal voltage, current and temperature in both directions over 3 m using the intended seam and pouch. Target at least 42 mm/s sustained, equivalent to 3 m in at most 71.43 seconds. Tune PWM from measured speed and check repeated cycles, slip and power-off holding.

## Files and checks

TRAZE-BOM.html filters 46 buying lines with source links. Prices are USD snapshots. The $269.04 priced subtotal includes the optional base driver. It excludes $191.27 in held candidates, 20 unpriced lines, shipping, tax and labor. The $47.48 drive trial subtotal includes only the motor, bearings and driver. Quote-list.csv identifies custom files. Fabrication.csv covers prints and drums. Part-map.csv accounts for 94 bodies including a terminal keep-out.

CAD/Checks.txt, Probes.txt and Miter-check.txt record nominal geometry checks. SolidCraft.log records small STEP translation tolerances. No hardware tests have been performed. The design remains a prototype.

To rebuild in the project workspace, retain sibling Procurement and RevC3 folders. From their parent use Python with cadquery-ocp-novtk 7.9.3.1.1, numpy and trimesh. Run Speed42/Source scripts in order — build.py, validate.py, mesh.py, check.py and bom.py. Generate color commands with colors.py and use SolidCraft CLI run with the color JSON, --in CAD/Tip-42.step and --save CAD/TRAZE-42-Drive.sc relative to Speed42. For the isolated model use Source/drive-colors.json and Drive-only.step.
