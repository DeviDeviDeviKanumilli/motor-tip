from pathlib import Path
import json,math
D=Path('TRAZE-E');src=D/'Source';dest=D/'Validation'
init=(src/'init.py').read_text()
exec(init[:init.index('colors=json')]+init[init.index('from math import cos'):init.index('from OCP.GC')])
dest=D/'Validation'
colors=json.load(open(D/'Meshes/Curved/colors.json'))
rest=dict(zip(colors,read(D/'CAD/Straight.step'),strict=True))
exec((src/'parts.py').read_text().split('A0=')[0])
A0=-49.3;J=10.35;arc=32.;front=18.
bend=(src/'bend.py').read_text()
exec(bend[bend.index('def swing'):bend.index('def roll')])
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
assert not check(regions['rear_arc'])
def axis(x,r,p,sign):
 return gp_Ax1(Pt(x,r*sin(p),r*cos(p)),Dir(0,-sign*cos(p),sign*sin(p)))
def pose(title,pr,pf):
 a,b=radians(32),radians(24);pr,pf=radians(pr),radians(pf)
 def end(v,x,l,ang,phi,sg):
  t=gp_Trsf();t.SetRotation(axis(x,l/ang,phi,sg),ang)
  return BRepBuilderAPI_Transform(move(v,-sg*l),t,True).Shape()
 rear={n:end(s,A0,arc,a,pr,-1) for n,s in regions['rear'].items()}
 head={n:end(s,J,front,b,pf,1) for n,s in regions['front'].items()}
 mid=regions['middle']
 bridge={n:single(BRepPrimAPI_MakeRevol(f,axis(A0,arc/a,pr,-1),a).Shape(),n) for n,f in profiles.items()}
 neck={'Flex_neck':spin(boot(b),(1,0,0),-pf),'Signal_bundle':single(BRepPrimAPI_MakeRevol(face(rest['Signal_bundle'],J),axis(J,front/b,pf,1),b).Shape())}
 print(title,'shapes built')
 for k,g in enumerate([rear,bridge,mid,neck,head]):
  for m,h in enumerate([rear,bridge,mid,neck,head][:k]):
   assert not check(g,h),(k,m)
 assert not check(neck)
 P=rear|bridge|mid|neck|head
 assert len(P)==164 and all(BRepCheck_Analyzer(s).IsValid() for s in P.values())
 write(title+'.step',P)
 print(title,'REOPEN',len(load(dest/(title+'.step'))))
for spec in [('S-bend',0,180),('Sideways',90,90),('Compound',225,315)]:
 pose(*spec)
