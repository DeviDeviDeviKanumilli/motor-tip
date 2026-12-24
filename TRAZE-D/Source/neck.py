from OCP.GC import GC_MakeArcOfCircle
from OCP.BRepPrimAPI import BRepPrimAPI_MakePrism
from OCP.gp import gp_Vec
t=.10
R=[.19,.19,.12,.12,.27,.12]
gap=sum(R)+.15
U=[-gap+R[0]]
for i in range(5):U.append(U[-1]+R[i]+R[i+1]+.06)
L=(pi*(32.5-t)/2-pi*(gap-t/2))/6
h=L/2+.43
print('section',gap,L,h,U)
def section(x,y,z,a):
 w=BRepBuilderAPI_MakeWire()
 def pt(u,v):return Pt(x,y+u,z+v)
 def line(p,q):w.Add(BRepBuilderAPI_MakeEdge(p,q).Edge())
 def arc(p,m,q):w.Add(BRepBuilderAPI_MakeEdge(GC_MakeArcOfCircle(p,m,q).Value()).Edge())
 for side in [1,-1]:
  for i in (range(6) if side==1 else reversed(range(6))):
   u=U[i];ai=R[i]-a
   d=(-1)**i
   v=u-side*d*ai
   b=side*d*L/2
   line(pt(v,-b),pt(v,b))
   if i+side in range(6):
    c=(v+U[i+side]+side*d*(R[i+side]-a))/2
    arc(pt(v,b),pt(c,b+side*d*abs(c-v)),pt(2*c-v,b))
   else:arc(pt(v,b),pt(u,b-ai),pt(2*u-v,b))
 assert w.IsDone()
 return w.Wire()
# Annular web with an exact serpentine opening at one end and Ø11.34 outlet.
def throat():
 hole=BRepPrimAPI_MakePrism(Face(section(-5.12,0,0,t)).Face(),gp_Vec(.5,0,0)).Shape()
 prof=[(-5,0),(-5,5.72),(-4.70,5.72),(-4.70,5.62),(-4.9,5.62),(-4.9,0)]
 solid=Revol(Face(polygon([(x,y,0) for x,y in prof])).Face(),gp_Ax1(Pt(),Dir(1,0,0))).Shape()
 return cut(solid,hole)
neck=throat()
F={'Gather_transition':neck}
verify(F,rig|G)
print('neck',volume(neck))
