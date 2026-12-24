# TRAZE C.3 · Tip assembly

Start with Audit.md and TRAZE-Schematics.pdf. Sheet 30 compares the new interfaces. Assembly.pdf is the standalone shop sequence. Use the individual STEP or STL files in Rigid PETG and Foaming LW-PEBA for the 14 printed parts. Machine the three winch drums from Machined. Each instance retains assembly coordinates in millimetres. Print_list.csv identifies the finishing operations. The finished assembly Tip.step includes reference hardware and lacks the smaller tap pilots.

## SolidCraft

Open SolidCraft/Tip-C3.sc for the named, imported 85-body assembly. Open SolidCraft/Roller.sc to edit the roller master. The parameter span is 10.60. The master also rebuilt at 11.00 in a separate check. Both cores in the assembly come from SolidCraft/Roller.step. The master and assembly are separate files. Regenerate the STEP and rebuild the assembly after editing the master. The bearing station, shafts and funnel require corresponding changes for other widths.

The imported assembly reopened as 85 closed bodies. Six SolidCraft translation warnings concern edge-to-face differences of at most 0.000000166 mm. See SolidCraft/import.log. Ignore default SolidCraft mass figures because hardware and polymer densities have not been assigned. See checks.txt for assembly checks, Section_checks.txt for independent production probes and Print_checks.txt for mesh and STEP checks.

## Reproduction

Use macOS with Arial, Python 3.13 and Source/requirements.txt installed. Run from the parent of RevC3 with the supplied SolidCraft master export and Assembly.md in place. Use a copy to preserve the reviewed output.

```
python RevC3/Source/revc3.py
python RevC3/Source/trial_c3.py
python RevC3/Source/test_c3.py
python RevC3/Source/inspect_c3.py
python RevC3/Source/visual_c3.py
python RevC3/Source/parts_c3.py
python RevC3/Source/drawings_c3.py
pdfseparate -f 12 -l 12 RevC3/TRAZE-Schematics.pdf RevC3/Assembly-%d.pdf
```

To reproduce the roller independently, run SolidCraft CLI from the SolidCraft subfolder.

```
solidcraft-cli run Roller.json --results --save Roller.sc --out Roller.step --json-out check.json
solidcraft-cli run Roller.sc --param 'span=11 mm' --json-out rebuild.json
solidcraft-cli run ../Tip.step --save Tip-C3.sc
```

SolidCraft independently screened the reopened assembly. All 85 bodies were checked, with 264 candidate pairs, no exclusions, no skipped pairs and no reported interference. See SolidCraft/Interference.json and SolidCraft/Reopen.csv.
