from pathlib import Path
import json,math,csv
D=Path(__file__).resolve().parents[1];d=D/'Checks'
spec={'Side-S':(32,90),'Vertical-S':(32,0),'Compound':(32,225),'Reverse-C':(32,270),'Straight':(0,0)}
def get(n):
 a=json.load(open(d/(n+'.json')))
 assert a['body_count']==168 and all(b['closed'] for b in a['bodies'])
 assert (D/'Release'/(n+'.sc')).stat().st_size>1000000
 g={b['name']:b for b in a['bodies']}
 assert len(g)==168
 return g
ref=get('Straight')
assert abs(ref['Motor_socket']['bbox']['max'][0]+81.60)<1e-5
rows=[]
for n,(ang,p) in spec.items():
 g=get(n)
 def volume(k):return g[k]['volume_mm3']
 shaft=volume('Torque_core')/(math.pi*1.25**2)
 assert abs(shaft-32)<1e-5
 for k in ['Motor_socket','Bevel_journal','Torque_liner','Flex_spine','Spine_jacket','Reaction_braid']:
  assert abs(volume(k)-ref[k]['volume_mm3'])<1e-4,k
 row=[n,len(g),shaft]
 for prefix,dy,z in [('TX_lead_0',-10.365,-8.35),('TX_lead_1',-9.635,-8.35),('Folded_tube',5.95,0)]:
  t=math.radians(ang);q=math.radians(p)
  expected=-t*((dy+5.569504193827)*math.sin(q)+z*math.cos(q))
  tail=prefix+'_tail';bend=prefix+'_bend'
  delta=16*(1-volume(tail)/ref[tail]['volume_mm3'])
  actual=32*(volume(bend)/ref[bend]['volume_mm3']-1)
  assert abs(expected-delta)<.001,(prefix,expected,delta)
  if prefix.startswith('TX'):assert abs(actual-delta)<.001,(prefix,actual,delta)
  row.extend([delta,actual])
 rows.append(row);print(row)
with open(d/'Native-checks.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow('pose closed_solids shaft_mm TX0_paid_mm TX0_route_change_mm TX1_paid_mm TX1_route_change_mm fold_paid_mm folded_volume_equivalent_mm'.split());w.writerows(rows)
