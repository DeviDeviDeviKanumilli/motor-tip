# TRAZE tip assembly · C.2

Start with TRAZE-Schematics.pdf. The first sheet links to the other 33 sheets. The print files retain assembly coordinates in millimetres. Use the individual parts in Rigid PETG and Foaming LW-PEBA for fabrication. Tip.step is the assembly reference with hardware envelopes and finished bores. Use Print_list.csv to plan finishing operations.

Read Fit_notes.md before printing. Inspect the parts and follow Assembly.pdf. Check the 0.86 groove after printing at the proposed 0.12 layer height. Match the blind plate stops to actual flat-point screw lengths. The nominal outer rim clearance is only 0.024 mm. The revised inner shoulder changes the fabric path. Check for snags with the real seam, PTFE finish and sleeve.

The interference report in checks.txt covers the straight model with nominal hardware. Print_checks.txt covers individual files. Section_checks.txt records line measurements on the production STEP files. See fold_sweep.csv for the hinge calculation. The physical prototype and wiring design remain unqualified.

## Regeneration

On macOS with Python 3.13, install Source/requirements.txt into a virtual environment. From the directory containing RevC2 run the following with that interpreter. The drawing scripts use macOS Arial. Keep the existing Assembly.md for drawing generation. The last command uses Poppler.

```
python RevC2/Source/revc2.py
python RevC2/Source/trial_c2.py
python RevC2/Source/test_c2.py
python RevC2/Source/inspect_c2.py
python RevC2/Source/visual_c2.py
python RevC2/Source/parts_c2.py
python RevC2/Source/drawings_c2.py
pdfseparate -f 12 -l 12 RevC2/TRAZE-Schematics.pdf RevC2/Assembly-%d.pdf
```
