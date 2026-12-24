from pathlib import Path
import json,math
D=Path('TRAZE-E');src=D/'Source'
init=(src/'init.py').read_text().replace('TRAZE Rev E','TRAZE Rev F')
exec(init[:init.index('colors=json')]+init[init.index('from math import cos'):init.index('from OCP.GC')])
dest=Path('TRAZE-F/CAD')
colors=json.load(open(D/'Meshes/Curved/colors.json'))
rest=dict(zip(colors,read(D/'CAD/Straight.step'),strict=True))
exec((src/'parts.py').read_text().split('A0=')[0])
A0=-49.3;J=10.35;arc=32.;front=18.
bend=(src/'bend.py').read_text()
exec(bend[bend.index('def push'):bend.index('def roll')])
exec(bend[bend.index('def boot'):bend.index('def configure')])
from OCP.BRepPrimAPI import BRepPrimAPI_MakeRevol
from OCP.gp import gp_Circ
def group(n):
 if n.endswith('_bend') or n in ('Torque_core','Torque_liner','Reaction_braid'):return 'rear_arc'
 if n in ('Flex_neck','Signal_bundle'):return 'neck'
 a=bb(rest[n])
 if a[3]<-81.29999:return 'rear'
 if a[0]>10.34999:return 'front'
 assert a[0]>=-49.30001 and a[3]<=10.35001,(n,a)
 return 'middle'
regions={r:{k:v for k,v in rest.items() if group(k)==r} for r in ['rear','rear_arc','middle','neck','front']}
print({k:len(a) for k,a in regions.items()})
profiles={n:face(s,A0) for n,s in regions['rear_arc'].items()}
from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform
my=sum(bb(rest['Torque_core'])[i] for i in (1,4))/2
assert abs(my+5.569504)<1e-5
dest=dest.parent/'Release'
# Relieve rotating faces, keep swage and central contact land.
pod=regions['rear'];mid=regions['middle']
pod['Motor_socket']=single(cut(pod['Motor_socket'],X(-81.60,-80,3.6,my)))
mid['Bevel_journal']=single(cut(mid['Bevel_journal'],ring(-50,-49.0,2.1,1.25,my)))
assert not check({'Motor_socket':pod['Motor_socket']},pod)
assert not check({'Bevel_journal':mid['Bevel_journal']},mid)
for n,v in [('Motor_socket',pod['Motor_socket']),('Bevel_journal',mid['Bevel_journal'])]:write(n+'.step',{n:v})
# Two compliant guide tabs bonded to the braid. Common rounded slot.
lo,hi=A0-1,A0
tab=cut(box(lo,hi,-11.32,-8.68,-9.39,-3.1),X(lo-1,hi+1,4.95,my))
slot=join(box(lo-1,hi+1,-10.365,-9.635,-8.90,-7.80),*(X(lo-1,hi+1,.55,y,-8.35) for y in [-10.365,-9.635]))
tab=single(cut(tab,slot))
assert not check({'tab':tab},regions['rear_arc'])
# Concentric axial support layer within the liner envelope.
for n,ro,ri in [('Torque_liner',2.35,1.45),('Flex_spine',2.65,2.35),('Spine_jacket',3.70,2.65)]:
 profiles[n]=face(ring(lo,hi,ro,ri,my),hi)
colors.update(Flex_spine='#338888',Spine_jacket='#608896',Guide_A='#F58440',Guide_B='#F58440')
def axis(x,r,p,sign):
 return gp_Ax1(Pt(x,(my if sign==-1 else 0)+r*sin(p),r*cos(p)),Dir(0,-sign*cos(p),sign*sin(p)))
def pose(title,pr,pf,straight=False):
 a,b=(0,0) if straight else (radians(32),radians(24))
 pr,pf=radians(pr),radians(pf)
 def end(v,x,l,ang,phi,sg):
  if not ang:return v
  t=gp_Trsf();t.SetRotation(axis(x,l/ang,phi,sg),ang)
  return BRepBuilderAPI_Transform(move(v,-sg*l),t,True).Shape()
 def wrap(f,x,l,ang,phi,sg,start=0,width=None):
  if width==None:width=l
  if not ang:return move(push(f,sg*width),sg*start)
  ax=axis(x,l/ang,phi,sg)
  t=gp_Trsf();t.SetRotation(ax,ang*start/l)
  return single(BRepPrimAPI_MakeRevol(BRepBuilderAPI_Transform(f,t,True).Shape(),ax,ang*width/l).Shape())
 rear={}
 for n,s in regions['rear'].items():
  if n.endswith('_tail') and n.startswith(('TX_lead','Folded','Seam_pass','Pouch_pass')):
   y,z=(-10.365,-8.35) if 'lead_0' in n else ((-9.635,-8.35) if 'lead_1' in n else (5.95,0))
   delta=-a*((y-my)*sin(pr)+z*cos(pr))
   s=push(face(s,-157),-16+delta)
  rear[n]=end(s,A0,arc,a,pr,-1)
 head={n:end(s,J,front,b,pf,1) for n,s in regions['front'].items()}
 mid=regions['middle']
 bridge={n:wrap(f,A0,arc,a,pr,-1) for n,f in profiles.items()}
 for k,t in zip('AB',[7,23]):bridge['Guide_'+k]=wrap(face(tab,hi),A0,arc,a,pr,-1,t,2)
 neck={'Flex_neck':spin(boot(b),(1,0,0),-pf),'Signal_bundle':wrap(face(rest['Signal_bundle'],J),J,front,b,pf,1)}
 P=rear|bridge|mid|neck|head
 assert len(P)==168 and all(BRepCheck_Analyzer(s).IsValid() for s in P.values())
 assert abs(volume(P['Torque_core'])/(pi*1.25**2)-32)<1e-5
 if straight:assert not check(bridge)
 for k,g in enumerate([rear,bridge,mid,neck,head]):
  for m,h in enumerate([rear,bridge,mid,neck,head][:k]):assert not check(g,h),(k,m)
 assert not check(neck)
 print(title,'checked')
 write(title+'.step',P)
 assert len(load(dest/(title+'.step')))==168;print(title,'REOPEN',168)
 groups={}
 for n in P:groups.setdefault(colors[n],[]).append(n)
 (dest.parent/'Source'/ 'colors.json').write_text(json.dumps([dict(command='appearance.assign',params=dict(bodies=v,color=k)) for k,v in groups.items()]))
for spec in [('Side-S',90,270),('Compound',225,315),('Vertical-S',0,180),('Reverse-C',270,270),('Straight',0,0,True)]:pose(*spec)
