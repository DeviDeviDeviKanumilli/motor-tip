# Rebuild Rev C.1

From this source folder, set up a Python 3.13 environment with the packages in requirements.txt. Run these commands from the source folder, with assertions enabled.

```sh
export OUT=../Rebuilt
python3 revc1.py
python3 trial_c1.py
python3 inspect_c1.py
```

The first program generates the nominal assembly and checks, the second exports the material folders with drill allowances, and the last renders the inspection sections. The drawing uses macOS Arial. CAD lengths are millimetres. The STEP assembly uses simplified thread and fastener envelopes. Each print mesh is generated from its individual STEP geometry with pilot allowance applied before both exports.
