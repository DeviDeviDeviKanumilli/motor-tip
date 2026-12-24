def allparts(state):
 a={}
 for group in state:
  assert not set(a).intersection(group)
  a.update(group)
 return a
def save(name,parts):
 groups={}
 for k,v in parts.items():
  groups.setdefault(colors[k],[]).append(k)
 write(name+'.step',parts)
 (src/(name+'.json')).write_text(json.dumps([dict(command='appearance.assign',params=dict(bodies=ns,color=c)) for c,ns in groups.items()]))
 print('assembly',name,len(parts))
def mesh(folder,parts):
 m=D/'Meshes'/folder;m.mkdir(parents=True,exist_ok=True)
 for n,v in parts.items():
  BRepMesh_IncrementalMesh(v,.024,False,.105,True)
  w=StlAPI_Writer();w.ASCIIMode=False;assert w.Write(v,str(m/(n+'.stl')))
 (m/'colors.json').write_text(json.dumps({n:colors[n] for n in parts}))
def cutaway(state):
 A=allparts(state);V={}
 # The bend lies in XZ. Remove negative Y to expose the shaft and nose.
 for k,v in A.items():
  if k.startswith(('Smalley','Collar_lower','Motor_lock','Flange_M','PCB_M','Plate_lock','Dowel','Lock_MR','Seam_lap','Seam_cap','Service_M2','Terminal')):continue
  if k.startswith(('Motor_cradle','Roller_shell','Inversion','Bellows','Dome','RX_cuff','TX_crown_R2','Steering_can','Bulkhead','Bearing_plate','Guard_motor','Torque_liner','Reaction_braid','Flex_neck','Input_carrier')):
   y=-5.57 if k.startswith(('Guard_motor','Torque_liner','Reaction_braid','Input_carrier')) else 0
   r=list(solids(cut(v,box(-250,200,-45,y,-200,200))))
   if len(r)==0:continue
   for j,u in enumerate(r):
    n=k if not j else k+'_section_'+str(j)
    colors[n]=colors[k];V[n]=single(u,n)
  else:V[k]=v
 return V
P=allparts(S);Q=allparts(T)
print('rigid spans')
for parts in (pod,mid,head):
 a=[bb(v) for k,v in parts.items() if not k.startswith(('Motor_lead','Tendon','Bellows','Dome','Lamp','Camera','Clear'))]
 print(min(b[0] for b in a),max(b[3] for b in a))
save('Articulated',Q)
save('Straight',P)
mesh('Curved',Q)
V=cutaway(T)
save('Mechanism',V)
mesh('Open',V)
