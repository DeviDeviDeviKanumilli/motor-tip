from OCP.TopAbs import TopAbs_FACE
from OCP.TopoDS import TopoDS
from OCP.BRepPrimAPI import BRepPrimAPI_MakePrism
from itertools import combinations
from functools import lru_cache
from OCP.gp import gp_Circ
def single(v,k=''):
 a=list(solids(v));assert len(a)==1 and BRepCheck_Analyzer(a[0]).IsValid(),(k,len(a))
 return a[0]
def slab(v,a,b):return single(op(v,box(a,b,-40,40,-40,40),BRepAlgoAPI_Common))
def ring(a,b,r,i,y=0):return single(cut(X(a,b,r,y),X(a-1,b+1,i,y)))
def check(A,B=None):
 pairs=combinations(A,2) if B is None else ((k,n) for k in A for n in B if k!=n)
 clash={};parts=A if B is None else A|B
 for k,n in pairs:
  v=hit(parts[k],parts[n])
  if v>1e-5:clash[k,n]=round(v,6)
 print('interference',clash)
 return clash
def put(d,n,s,c):
 d[n]=single(s,n);colors[n]=c
def face(v,x):
 a=TopExp_Explorer(v,TopAbs_FACE);L=[]
 while a.More():
  f=TopoDS.Face_s(a.Current());q=bb(f)
  if max(abs(q[i]-x) for i in (0,3))<2e-5:L.append(f)
  a.Next()
 assert len(L)==1,len(L)
 return L[0]
A0=-49.30;B0=-37.12;C0=-44.05;J=10.35
arc=32.;front=18.;podshift=arc+A0*-1+B0
print('add',podshift,front)
dark='#233746';metal='#ADBCC3';gold='#E8A857';flex='#374553';teal='#13767A';orange='#EB7635'
pod={};mid={};head={};lines={};changed={};shop={}
for n,s in orig.items():
 if n.startswith(('Cartridge_','Base_flange')):continue
 if n.startswith(('TX_lead','Inversion','Seam','Pouch','Folded')):lines[n]=s
 elif n.startswith(('GMP16','Terminal','Keyed','Face_M2','Service_M2_86','Service_M2_63','Motor_lead')):pod[n]=s
 elif n.startswith(('Plate_lock','Motor_lock','Bulkhead','Bearing_plate','PTFE','Planetary','Motor_D','Winch','Tendon','Bellows','Lamp','Clear_window','Dome','Camera')):head[n]=s
 else:mid[n]=s
for work in [False,True]:
 for i in [0,1]:
  n='Cartridge_'+str(i)
  v=load(src/(n+'.step'))[0] if work else orig[n]
  for group,name,q in [(mid,'Roller_shell_',slab(v,A0,0)),(pod,'Motor_cradle_',slab(v,-100,C0))]:
   if work:shop[name+str(i)]=q
   else:put(group,name+str(i),q,teal)
 v=load(src/'Base_flange.step')[0] if work else orig['Base_flange']
 for group,n,q in [(mid,'RX_cuff',slab(v,0,J)),(head,'Steering_can',slab(v,J,50))]:
  if work:shop[n]=q
  else:put(group,n,q,'#DFE6E5')
print('split done')
# Shortened D-end leaves a web between the D seat and the flex cable crimp.
pod['GMP16_D_output']=slab(orig['GMP16_D_output'],-45,-39.80)
put(pod,'Motor_socket',cut(X(-43.65,B0,3.25,my),cut(X(-44,-39.70,1.54,my),box(-42.32,-36,my+1.04,my+3,-2,2)),X(-39.20,-37,1.26,my)),gold)
put(pod,'Cable_swage',X(-39.20,B0,1.25,my),gold)
# Guard seats on the motor faceplate around the boss and clears both face screws.
guard=join(ring(-45.7,-43.80,5.28,3.15,my),ring(-43.80,B0,5.25,3.65,my))
for z in [-5.25,5.25]:guard=cut(guard,X(-46,-44.07,1.98,my,z))
put(pod,'Guard_motor',guard,dark)
# Fitted keyed journal carrier replaces the original motor volume in the forward cradle.
plug=join(X(A0,-47.9,8.08,my),orig['Keyed_motor_plate'],X(-45.7,-41.79,5.29,my))
plug=cut(plug,X(-50,-41,2.28,my),X(-50,-46.04,3.025,my),X(-44.62,-41,3.025,my))
put(mid,'Input_carrier',plug,teal)
for i,x in enumerate([-48.58,-44.56]):put(mid,'Input_MR63_'+str(i),ring(x,x+2.5,3,1.50,my),metal)
shaft=join(X(-48.62,-44.40,1.50,my),orig['GMP16_D_output'],X(A0,-48.62,1.96,my))
put(mid,'Bevel_journal',shaft,gold)
print('rigid',len(pod),len(mid),len(head),len(lines))
assert not check({n:v for n,v in pod.items() if n in ['Guard_motor','Motor_socket','Cable_swage']},pod)
assert not check({n:v for n,v in mid.items() if n.startswith(('Input','Bevel_journal'))},mid)
assert not check({'Input_carrier':mid['Input_carrier'],'Guard_motor':pod['Guard_motor']},lines)
