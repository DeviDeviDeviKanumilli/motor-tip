from pathlib import Path
if 'base' not in globals():
 exec(Path('Speed42/Wrap/study.py').read_text())
 base=P.copy()
dest=Path('Speed42/Wrap')
old=Path('Speed42/Tail/tail.py').read_text()
exec(old[old.index('from OCP.gp import gp_Pnt as'):old.index("dest=Path")])
exec(old[old.index('code='):old.index('pitch=.30')])
from OCP.gp import gp_Ax1,gp_Circ
from OCP.BRepPrimAPI import BRepPrimAPI_MakeRevol
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeFace
from math import pi,cos,sin
# Offsets from the nominal skin mid-surface, positive toward the outside of the deployed tube.
def profile(a,b,width,angle):
 w=BRepBuilderAPI_MakeWire()
 def pt(p):return Pt(*p,0)
 def line(p,q):w.Add(BRepBuilderAPI_MakeEdge(pt(p),pt(q)).Edge())
 def arc(p,m,q):w.Add(BRepBuilderAPI_MakeEdge(GC_MakeArcOfCircle(pt(p),pt(m),pt(q)).Value()).Edge())
 def path(d):
  r=2.58+d
  return [(-4.7,8.25-r),(-3,8.25-r),(-3+r,8.25),(-3+r,12.3),(-3,12.3+r),(-7.7,14.88+d),(-9.45,12.18+d),(-16.18,12.18+d),(-18.24,14.35+d),(-20.1,14.35+d),(-26,15.3+d),(-32,16.2+d),(-125,16.2+d)]
 for d,rev in [(a,False),(b,True)]:
  p=path(d);q=(2.58+d)/2**.5
  for i in (reversed(range(len(p)-1)) if rev else range(len(p)-1)):
   j,k=(p[i+1],p[i]) if rev else (p[i],p[i+1])
   if i in [1,3]:arc(j,(-3+q,8.25-q if i==1 else 12.3+q),k)
   else:line(j,k)
  if not rev:line(p[-1],path(b)[-1])
 line(path(b)[0],path(a)[0])
 f=BRepBuilderAPI_MakeFace(w.Wire()).Face()
 ax=gp_Ax1(Pt(),Dir(1,0,0))
 tr=gp_Trsf();tr.SetRotation(ax,angle-width/2)
 return BRepBuilderAPI_Transform(BRepPrimAPI_MakeRevol(f,ax,width).Shape(),tr,True).Shape()
def lead(path):
 a=BRepOffsetAPI_ThruSections(True,True,1e-6);a.CheckCompatibility(False)
 for j,p in enumerate(path):
  prev=path[max(j-1,0)];nxt=path[min(j+1,len(path)-1)]
  import numpy as np
  v=np.array(nxt)-p;u=np.array(p)-prev
  d=v/max(1e-9,np.linalg.norm(v))+u/max(1e-9,np.linalg.norm(u))
  axis=Axis(Pt(*p),Dir(*d),Dir(0,1,0))
  a.AddWire(BRepBuilderAPI_MakeWire(BRepBuilderAPI_MakeEdge(gp_Circ(axis,.305)).Edge()).Wire())
 a.Build();return a.Shape()
exec(old[old.index('def collisions'):old.index('for n in [')])
def add(n,s,skip=()):
 assert BRepCheck_Analyzer(s).IsValid(),n
 hits=collisions(s,skip)
 print(n,hits)
 if hits:errors[n]=hits
 P[n]=s
errors={}
def routes():
 add('Inversion_skin',profile(-.05,.05,2*pi,0))
 add('Seam_return',profile(.05,.19,15/16.2,pi),['Inversion_skin'])
 add('Pouch_return',profile(.05,.35,8/16.2,0),['Inversion_skin'])
 for i,j in enumerate([-1,1]):
  add('Motor_lead_'+str(i),lead([(-125,-5.57+4.2*j,0),(-96,-5.57+4.2*j,0)]))
  pts=[(-125,-10,-8.35),(-42.45,-10,-8.35),(-41.87,-10,-8.1),(-41.57,-10.24,-7.45),(-39.67,-12.19,-1.04),(-39.31,-12.34,-.36),(-38.5,-12.18,0),(-30,-11.87,0),(-25.6,-11.87,0),(-21.1,-11.38,0),(-19.5,-10.27,0),(-17.35,-9.88,0),(-13.6,-9.8,0),(-2.8,-9.8,0)]
  add('TX_lead_'+str(i),lead([(x,y+j*.365*cos(max(0,min(1,(k-6)/2))*pi/2),z+j*.365*sin(max(0,min(1,(k-6)/2))*pi/2)) for k,(x,y,z) in enumerate(pts)]))
routes()
