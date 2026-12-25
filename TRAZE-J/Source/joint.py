from shared import *
from OCP.BRepExtrema import BRepExtrema_DistShapeShape
from math import pi
parts=get(dest/'Chamber.step',root/'Checks/Chamber.json')
lid=parts['Ported_cover']
seal=parts['Captured_seal_installed_envelope']
body=parts['Integral_chamber']
def gap(a,b):return BRepExtrema_DistShapeShape(a,b).Value()
results=[]
for n,s in parts.items():
 if not n.startswith(('Lid_M5','Retainer_M3')):continue
 q=bb(s);is_lid=n.startswith('Lid')
 if is_lid:
  x,y=(q[0]+q[3])/2,(q[1]+q[4])/2
  axis=Z(x,y,136,155,2.5)
  counterpart=lid
  eng=146-q[2]
 else:
  x,z=(q[0]+q[3])/2,(q[2]+q[5])/2
  axis=shift(Y(x,-53.9,-44,1.5),0,0,z)
  counterpart=parts['Spindle_carrier']
  eng=q[4]+50
 results.append([n,round(eng,4),round(gap(axis,counterpart),5),round(gap(s,counterpart),6),round(gap(s,body),6),round(gap(s,seal),5)])
assert len(results)==16 and all(a[2]>0 and a[3]==a[4]==0 for a in results)
with open(root/'Checks/Engagement.csv','w') as f:
 w=csv.writer(f);w.writerow(['screw','nominal_overlap_length_mm','radial_clearance_mm','head_gap_mm','thread_envelope_gap_mm','min_seal_distance_mm']);w.writerows(results)
print(results[0],results[-1])
print('opening mm2',161*76-(4-pi)*25,'gland area fill %',100*pi*.75**2/(1.2*2.1),'nominal section squeeze %',100*(1-1.2/1.5))
print('seal contact gaps',gap(seal,lid),gap(seal,body))
