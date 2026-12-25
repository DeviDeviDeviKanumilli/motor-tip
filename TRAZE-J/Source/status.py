import csv,json
from pathlib import Path
p=Path('TRAZE-J')
changes={
'A01':'CAD revised. Specify blind tapped seats using the thread schedule. Pressure rating, material, stresses, thread strength, preload and qualification remain open.',
'A02':'Open. Confirm protective component ratings and independent capacity before any energized trial.',
'A03':'CAD revised. Captured seal and integral penetrations. Digital cavity check passed with virtual caps. Actual seats, spindle, downstream joints and leakage remain open.',
'A04':'Dedicated stop button optional for this design pass. Existing model retained. Safe shutdown, isolation and restart behavior still unresolved for powered use.',
'B07':'Partial. Removed gather disk. Full perimeter at 44 stations and three physical layers in the crown sample. Remaining dynamic transition, re-folding, self-contact and longitudinal strain require validation.',
'B08':'Partial. Tested nominal 15 mm seam and 8 mm pocket at throat plus inflated turn envelope. Verify actual stack, assembly tolerances, wrinkles and continuity.',
'B09':'Partial. Nominal hardware retained. Recheck after normal force, textile drag and wear are measured.',
'C01':'Partly resolved. System_J and Stowed_J now include I hardware, J chamber and J fabric section. The root handoff points to Rev J. A separate service view remains open.',
'C02':'New part changes listed in Delta.csv. Full costing and release part list still open.',
'C03':'Recalculate mass after material selection for the integrated chamber. Do not rely on default export densities.',
'C05':'Stowed fit checked with new chamber and tip. Repeat removal, handles, restraint and environmental checks.',
'C06':'Rev J rebuild inputs are tracked under Inputs. Record tool versions and repeat the build for release.'
}
with open(p/'Pending.csv','w',encoding='utf-8-sig') as f:
 w=csv.writer(f);w.writerow(['ID','Category','Area','Original issue','Rev J disposition','Remaining acceptance evidence'])
 for r in csv.DictReader(open('TRAZE-J/Inputs/Findings.csv',encoding='utf-8-sig')):
  w.writerow([r['ID'],r['Priority'],r['System'],r['Finding'],changes.get(r['ID'],'Open from original audit.'),r['Closure']])
for name,count in [('Chamber',21),('Crown_test',7),('Tip_J',172),('System_J',362),('Stowed_J',350)]:
 b=json.load(open(p/'Checks'/(name+'.json')))['bodies']
 assert len(b)==count and all(x['closed'] for x in b)
 if name.endswith('_J'):
  names={x['name'] for x in b}
  assert {'Pleated_wall','Lap_15mm','Pocket_8mm','Pack_to_pleat_space','Crown_turn_space'}<=names and 'Gather_transition' not in names
 print(name,count,'closed')
