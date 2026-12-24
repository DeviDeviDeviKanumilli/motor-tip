import re
P=rig|G|F
pal=[('Folded|Gather|Inversion','#DB602B'),('Pouch','#33B6AA'),('Seam','#952E20'),('TX_lead','#49C4EF'),('Motor_lead','#EC563C'),('Bevel|Cross_spindle|Roller_M|Idler_M|Winch_drum|TX_23|RX_23','#DDA150'),('Tendon|Lamp|Plate_lock','#FFB741'),('Dome|Collar|Base_flange|Bulkhead|Bearing_plate','#E1E5E2'),('Clear_window','#2A586B'),('Bellows|Installed|Camera|Terminal','#242F39'),('GMP16_motor|Planetary','#71889B'),('Cartridge|TX_crown|RX_shield|Bearing_bridge|Keyed','#245863'),('PCB','#146D5A'),('.*','#98A7B4')]
def color(n):
 return next(c for p,c in pal if re.match(p,n))
def deliver(title,parts):
 print(title,len(parts))
 write(title+'.step',parts)
 groups={}
 for n in parts:groups.setdefault(color(n),[]).append(n)
 (src/(title+'.json')).write_text(json.dumps([dict(command='appearance.assign',params=dict(bodies=ns,color=c)) for c,ns in groups.items()]))
 assert len(load(dest/(title+'.step')))==len(parts)
deliver('TRAZE-D',P)
def lower(v):
 s=cut(v,box(-140,110,-40,40,0,45))
 a=list(solids(s));assert len(a)==1
 return a[0]
Q={k:v for k,v in P.items() if not k.startswith(('Cartridge_1','Service','Bearing_bridge','Index_','Collar_upper','Flange_M','PCB_M','Crown_M','Dowel','Lock_M','Smalley','Nip_MR52_01','Nip_MR52_11'))}
for k in ['Inversion_skin','Seam_return','Pouch_return','TX_crown_R2','Bellows','Dome','Base_flange','Bulkhead','Bearing_plate','RX_shield','TX_23p5_14p5','RX_23p5_14p5']:
 try:Q[k]=lower(P[k])
 except Exception:print('omit',k);del Q[k]
deliver('Inside-D',Q)
deliver('Transmission-D',{k:v for k,v in P.items() if k.startswith(('Roller','Nip','GMP','Shaft','Cross','Bevel','Installed','Idler','Keyed','Face_M','Folded','Gather','Pouch_pass','Seam_pass'))})
m=D/'Meshes';m.mkdir(exist_ok=True)
for n,v in (P|{'half_'+k:v for k,v in Q.items() if P[k]!=v}).items():
 BRepMesh_IncrementalMesh(v,.02,False,.10,True)
 w=StlAPI_Writer();w.ASCIIMode=False;assert w.Write(v,str(m/(n+'.stl')))
(src/'palette.json').write_text(json.dumps({n:color(n) for n in P}))
(src/'inside.json').write_text(json.dumps([n if v==P[n] else 'half_'+n for n,v in Q.items()]))
