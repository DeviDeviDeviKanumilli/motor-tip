# TRAZE Lite | Integrated mechanical prototype

Open [System.sc](CAD/System.sc) for the deployed assembly or [Stowed.sc](CAD/Stowed.sc) for the closed travel case. Review.html provides an offline visual index. Dimensions use millimetres. The case front faces +X. The floor datum is Z0, with the equipment seat at Z8.

| Model | Contents | Bodies |
|---|---|---:|
| System | Station with outlet open, 240 mm textile extension and complete Rev F tip | 367 |
| Stowed | Capped case with full tip on its internal rack and two restraint envelopes | 355 |
| Access | Stowed tip and station with the control lid lifted off | 333 |
| Base | Capped base with empty rack and restraint envelopes | 187 |

Every view above has a STEP and a SolidCraft file. CAD/Parts contains 14 selected individual STEP models in the common datum frame. Input/Tip.step preserves the source Rev F tip. Stowed.csv and System.csv list positions and volumes. The native files hold static imports. The editable geometry is defined in Source/build.py, Source/kernel.py and Source/parameters.json. The tip is an imported subassembly with a fixed interface.

## Design choices

The flat enclosure, two chamfered slotted end panels, angled screen, joystick, dial, perforated insert, red stop button, front legend and flanged outlet follow the supplied reference. The case is charcoal black. The interface is blank and the status lens is a placeholder. The two small front fittings are blank plugs. No external air hose or extra steering hoses have been invented. The air supply remains internal. The side openings retain the power and liquid-module interfaces. The closed case measures approximately 403 × 310 × 301 including the cap, feet and display. The display is fixed in this revision and extends above the end cheeks.

The rear removable rack carries the complete tip. The 126 × 28 slots provide two carrying positions without moving hinges. The deployed model places the tip on a straight, unsupported display axis. Its pose does not predict gravity sag or demonstrate lifting force. Stowed and deployed are separate static configurations. They do not demonstrate a continuous deployment sequence. The transition assumes access to the textile and harness ends during setup. A serviceable attachment and disconnection scheme still needs design.

The 51 mm stock leaves the lower reel tangent. A ruled envelope changes to a folded section at Y5.95, Z83 before the nozzle. The deployed span continues the actual rear profiles of the tip at X389 back to X149. It includes the inversion skin, folded tail, seam, pouch layers and four conductors. The transmitter leads shift toward the center near the nozzle. The conductors end at the outlet plane. Their in-chamber routing, strain relief, electrical termination and handling on a rotating reel remain unresolved. The smooth outer skin and transition are space reservations. The model does not prove cloth sliding, continuity of welds, pneumatic integrity or constant wire length under changing extension.

## Design for assembly

The shell combines the deck, side grips, locating pin, cover bosses and shelf supports. The hub and flanges form one reel. The outlet plug includes its pull tab. The liquid tube and discharge hose each use a single continuous modeled run. The rack remains removable to access the pump below it. The cover hole pattern is asymmetric, and a pin blocks reversed placement. The rack also uses an offset pattern. The pressure chamber is independent of the outer shell. Seals, moving interfaces, service parts and bought modules remain separate.

Engineering/DFMA.csv assigns a disposition to each unique body. The ID references point to earlier BOM items or new S-series features. They are a design review with suggested grouping. Modeled solids include indications, supplier subfeatures and flexible route segments. The body count is not a purchasing quantity or proof of minimum part count. Engineering/Design-matrix.csv links requirements to datums and identifies dependencies. Process capability distributions are unavailable, so probability of success and information content have not been quantified.

For a fit prototype the outer chassis is conceived as a single large-format printed part with separate trim. The pressure chamber is an unqualified envelope. A 3D-printed pressure boundary is not authorized by this study. The inner shell, overhangs and lid pockets require manufacturing review. The thin panels use pocketed regions and retained webs. Critical locations refer to coordinate planes and axes, independent of edge numbering. Local rounded blank profiles are generated before functional cuts where needed. No general fillet suppression is required to edit the datums.

## Assembly review

1. Inspect the empty shell, control cover and unobstructed hand slots. Populate the removable modules off the chassis.
2. Dry-fit the lower equipment and reel chamber through the open top. The four chamber fasteners need underside access. The reel drive, seals and outlet need lateral access. Full one-direction assembly has not been established.
3. Check the cabling and independent lid connections. Place the rack onto its ledges, align the asymmetric holes and secure from above. Lay the tip into the saddles and verify restraint closure. The band ends and fastening details are conceptual.
4. Check the lid key before seating the control panel. The model reserves space for the console lead and a connector break. Actual connector, service loop and lid retention hardware must be finalized.
5. For the access study remove the cover and both bands. Lift the tip vertically. Remove the rack screws to lift the carrier out. The swept boss footprints are cleared by rear edge notches.

## Limits and evidence

Use only as an unpressurized packaging and fit study. The separated relief and vent devices are placeholders. The shell, outlets, seals, relief capacity, power system, stop circuit, mounting hardware, control travel and carrying strength are unqualified. No rated pressure, usable battery life, impact rating, medical use or loaded robot performance is claimed.

The script checks all base pairs using bounding-box rejection followed by positive-volume intersections above 0.00001 mm³. It checks the tip against the base and tests the deployed span internally and against both ends. It reuses the Rev F tip without repeating every internal tip pair. It checks the tip against the cradle in 2 mm lift steps through 24 mm, the rack against the vertical boss footprints, and reversed cover and rack placement. This is not a continuous collision simulation. Import logs include face-orientation and edge-tolerance warnings. Checks/Summary.json compares the four native imports with source volumes using tolerances of 0.05 mm³ absolute or 0.01% relative. Independent review of critical faces remains necessary.

## Rebuild

From the directory containing TRAZE-Lite, use Python 3 with NumPy and cadquery-ocp-novtk 7.9.3.1.1. Run the following commands in order. The conversion script uses the installed macOS SolidCraft CLI. Blender generates the views from the resulting meshes.

```
python3 TRAZE-Lite/Source/build.py
bash TRAZE-Lite/Source/native.sh Base Stowed System Access
python3 TRAZE-Lite/Source/verify.py
python3 TRAZE-Lite/Source/parts.py
python3 TRAZE-Lite/Source/decisions.py
python3 TRAZE-Lite/Source/regression.py
blender -b -P TRAZE-Lite/Source/render.py
```

The regression rebuilds a modified base in memory. Its parameter values and invariant checks are recorded in Checks/regression.log. The JSON exposes selected parameters within design guardrails. Every new combination requires another interference and engineering review.
