"""Proposed test cases only. No physical measurements are generated."""
import csv,math
from pathlib import Path
d=Path(__file__).resolve().parents[1]/'Checks'
with (d/'Bench.csv').open('w',newline='') as f:
 w=csv.writer(f)
 w.writerow('case rear_deg rear_az front_deg front_az motion TX0_expected_mm TX1_expected_mm fold_expected_mm skin_min_mm skin_max_mm actual_core_path_mm TX0_measured_mm TX1_measured_mm fold_measured_mm skin_min_measured_mm skin_max_measured_mm load_condition combined_roller_kgf_cm feed_mm elapsed_s motor_rpm continuity slip_pct wear_or_bunching notes'.split())
 cases=[('straight',0,0,0,0)]
 for a,b in [(16,12),(32,24)]:
  for p in sorted(set(range(0,360,45))|{30,210}):
   for name,r in [('C',0),('S',180),('cross',90),('cross',-90),('rear',None)]:
    cases.append((name,a,p,b if r!=None else 0,(p+(r or 0))%360 if r!=None else 0))
 for p in range(0,360,45):cases.append(('front',0,0,24,p))
 for k,a,p,b,q in cases:
  t=math.radians(a);s=math.sin(math.radians(p));c=math.cos(math.radians(p))
  y=5.56950419
  predicted=[t*((v-y)*s+8.35*c) for v in (10.365,9.635)]+[-t*(5.95+y)*s,-t*(16.25+y*s),t*(16.25-y*s)]
  for m in ('advance','retract'):w.writerow([k,a,p,b,q,m]+[round(v,4) for v in predicted]+['']*15)
with (d/'Drive-sensitivity.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['loaded_motor_rpm','slip_fraction','spine_efficiency','assumed_motor_kgf_cm','feed_mm_s','combined_roller_kgf_cm','both_targets_at_assumed_point'])
 for rpm in (120,125,130,135,140):
  for slip in (0,.05,.1,.15,.2):
   for eff in (.8,.85,.88,.9,.95,1):
    speed=rpm*21/18*math.pi*(8.10-2.32)/60*(1-slip)
    torque=1.01*18/21*.72*eff
    w.writerow([rpm,slip,eff,1.01,speed,torque,speed>=42 and torque>=.55])
