from pathlib import Path
exec(Path('TRAZE-D/Source/start.py').read_text())
palette=json.loads((src/'palette.json').read_text())
parts=read(dest/'TRAZE-D.step')
assert len(parts)==len(palette)
def offset(k):
 if k.startswith(('Inversion','Seam','Pouch','Motor_lead','TX_lead','Folded','Gather','Terminal')):return None
 if k=='Cartridge_0':return (0,0,-32)
 if k=='Cartridge_1':return (0,0,32)
 if k.startswith('Service'):return (0,0,55)
 if k.startswith(('GMP16','Face_M2','Keyed')):return (-17,0,0)
 if k.startswith(('Crown_','TX_crown')):return (19,0,0)
 if k.startswith('TX_23'):return (10,0,0)
 if k.startswith(('Lock_MR','Dowel')):return (41,0,0)
 if k.startswith('Smalley'):return (42,0,0)
 if k.startswith('Collar_'):return (41,30 if k.endswith('upper') else -30,0)
 if k.startswith('RX_'):return (55,0,0)
 if k.startswith('Flange_M'):return (65,0,0)
 if k.startswith('PCB'):return (76,0,0)
 if k=='Base_flange':return (81,0,-46)
 if k.startswith(('Motor_lock','Plate_lock')):return (81,0,-46)
 if k.startswith(('Planetary','Motor_D','Winch','Tendon','PTFE','Bulkhead','Bearing_plate')):return (88,0,0)
 if k=='Bellows':return (132,0,0)
 if k=='Camera':return (147,0,0)
 if k.startswith('Lamp'):return (160,0,0)
 if k=='Dome':return (179,0,0)
 if k=='Clear_window':return (194,0,0)
 return (0,0,0)
delta={k:offset(k) for k in palette if offset(k)!=None}
(src/'offsets.json').write_text(json.dumps(delta))
Xparts={k:shift(v,*delta[k]) for k,v in zip(palette,parts) if k in delta}
from itertools import combinations
for k,l in combinations(Xparts,2):
 if delta[k]!=delta[l]:
  overlap=hit(Xparts[k],Xparts[l])
  assert overlap<1e-5,(k,l,overlap)
write('Exploded-D.step',Xparts)
groups={}
for k in Xparts:groups.setdefault(palette[k],[]).append(k)
(src/'Exploded-D.json').write_text(json.dumps([dict(command='appearance.assign',params=dict(bodies=ns,color=c)) for c,ns in groups.items()]))
assert len(load(dest/'Exploded-D.step'))==len(delta)
print('verified',len(delta))
