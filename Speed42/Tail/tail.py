from pathlib import Path
import math,json
source=Path('Speed42/Source')
exec((source/'validate.py').read_text().split('service=[]')[0])
from OCP.gp import gp_Pnt as Pt,gp_Ax2 as Axis,gp_Dir as Dir
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox as B,BRepPrimAPI_MakeCylinder as C
from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeWire,BRepBuilderAPI_MakeEdge
from OCP.BRepOffsetAPI import BRepOffsetAPI_ThruSections
from OCP.GC import GC_MakeArcOfCircle
from OCP.STEPControl import STEPControl_AsIs
dest=Path('Speed42/Tail')
code=(source/'build.py').read_text()
exec(code[code.index('def box'):code.index('def join')])
nx=(bb(P['Shaft0'])[0]+bb(P['Shaft0'])[3])/2
pitch=.30
r=.12
t=.10
gap=5*pitch/2+r
L=(math.pi*(32.5-t)/2-math.pi*(r-t/2)-5*math.pi*pitch/2)/6
h=L/2+pitch/2+r
print(nx,gap,L,h)
for i,y in enumerate([-4.05,4.05]):
 s=cut(Z(nx,y,-7.23,3.37,4.25),Z(nx,y,-8,6,1.75),box(-25,-13,-gap if not i else -10,10 if not i else gap,-9,5))
 P['Installed_silicone_'+str(i)]=next(solids(s))
stations=[(-125,5.95,0),(-49,5.95,0),(-44,5.5,-.5),(-36,4.50,-1.4),(-31,4.25,-1.82),(-29.15,3.16,-1.90),(-25.5,2.75,-1.90),(nx-4.72,1.06,-1.9),(nx-3.5,0,-1.9),(-13.5,0,-1.9),(-9,0,-.91),(-6,0,0),(-.4,0,0)]
def loft(fn):
 a=BRepOffsetAPI_ThruSections(True,True,1e-6);a.CheckCompatibility(False)
 for x,y,z in stations:a.AddWire(fn(x,y,z))
 a.Build();return a.Shape()
def rect(x,y,z):
 a=BRepBuilderAPI_MakeWire()
 pts=[Pt(x,y+j*gap,z+k*h) for j,k in [(-1,-1),(1,-1),(1,1),(-1,1),(-1,-1)]]
 for p,q in zip(pts,pts[1:]):a.Add(BRepBuilderAPI_MakeEdge(p,q).Edge())
 return a.Wire()
env=loft(rect)
def collisions(s,skip=()):
 hits={}
 for n,w in P.items():
  if n in skip:continue
  v=hit(s,w)
  if v>1e-6:hits[n]=v
 return hits
for n in ['Installed_silicone_0','Installed_silicone_1']:print(n,collisions(P[n],[n]))
print('envelope',collisions(env))
def section(x,y,z,a):
 w=BRepBuilderAPI_MakeWire()
 def pt(u,v):return Pt(x,y+u,z+v)
 def line(p,q):w.Add(BRepBuilderAPI_MakeEdge(p,q).Edge())
 def arc(p,m,q):w.Add(BRepBuilderAPI_MakeEdge(GC_MakeArcOfCircle(p,m,q).Value()).Edge())
 for side in [1,-1]:
  for i in (range(6) if side==1 else reversed(range(6))):
   u=(i-2.5)*pitch
   d=(-1)**i
   v=u-side*d*a
   b=side*d*L/2
   line(pt(v,-b),pt(v,b))
   if i+side in range(6):
    c=u+side*pitch/2
    arc(pt(v,b),pt(c,b+side*d*abs(c-v)),pt(2*c-v,b))
   else:arc(pt(v,b),pt(u,b-a),pt(2*u-v,b))
 assert w.IsDone()
 return w.Wire()
def tube(a):return loft(lambda x,y,z:section(x,y,z,a))
tail=cut(tube(r),tube(r-t))
assert len(list(solids(tail)))==1
tail=next(solids(tail))
print('tail',volume(tail),BRepCheck_Analyzer(tail).IsValid())
assert BRepCheck_Analyzer(tail).IsValid()
P['Hollow_tail_70D_6_pass']=tail
def write(filename):
 exec(code[code.index('from OCP.TDocStd'):code.index("with open(dest/'Volumes.csv'")].replace('Tip-42.step',filename),globals())
write('TRAZE-loaded.step')
loaded=load(dest/'TRAZE-loaded.step')
assert len(loaded)==95 and abs(volume(loaded[-1])-volume(tail))<.01
assert not collisions(env,['Hollow_tail_70D_6_pass'])
assert all(not collisions(P[k],[k,'Hollow_tail_70D_6_pass']) for k in ('Installed_silicone_0','Installed_silicone_1'))
assert abs(volume(tail)-math.pi*(32.5-t)*t*124.6)<.01
print('95 valid STEP solids. Envelope and sleeve checks passed.')
P={k:v for k,v in P.items() if k.startswith(('Installed_','Roller_core','Shaft','Hollow_tail'))}
slab=box(nx-4.4,nx,-10,10,-12,12)
for k,v in P.items():
 blocks=list(solids(op(v,slab,BRepAlgoAPI_Common)))
 assert len(blocks)==1,k
 P[k]=blocks[0]
write('Nip-section.step')
