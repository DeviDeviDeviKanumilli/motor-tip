"""Rebuild a changed base in memory. The released files are never overwritten."""
from kernel import *
original=json.load(open(src/'parameters.json'))
edited=dict(original,case_wall=4.5,lid_clearance_diameter=6.6,lid_key_shift=15,lid_pocket_depth=4.0,roll_radius=44,rack_axis_y=86,display_tilt=34,slot_length=134)
code=(src/'build.py').read_text().split("save('Base',P)")[0]
env={'test_inputs':edited}
exec(compile(code.replace("cfg=json.load(open(src/'parameters.json'))","cfg=test_inputs"),'variant','exec'),env)
base=env['P']
previous={r['Solid']:r for r in csv.DictReader(open(D/'Stowed.csv'))}
fixed=['Spindle','Pressure_shell','Lid_screw_00','Inlet_bulkhead','Nozzle','Shaft_seal','Payout_motor_12V','Battery_12V_space','Guide_fix_0','Panel','Fold_exit','Coupling','Gearhead','Blind_bushing']
for n in fixed:
 old=[float(previous[n][k]) for k in ['Xmin','Ymin','Zmin','Xmax','Ymax','Zmax']]
 assert max(abs(u-v) for u,v in zip(bb(base[n]),old))<.001,n
 assert abs(volume(base[n])-float(previous[n]['Volume_mm3']))<.001,n
assert abs(bb(base['Wound_51mm_tail'])[5]-81.5-44)<.001
assert abs(volume(base['Storage_rack'])-float(previous['Storage_rack']['Volume_mm3']))<.01
assert abs(volume(base['Lift_off_cover'])-float(previous['Lift_off_cover']['Volume_mm3']))>10
print('invariant envelopes and volumes',fixed)
print('test inputs',edited)
print('PASS')
