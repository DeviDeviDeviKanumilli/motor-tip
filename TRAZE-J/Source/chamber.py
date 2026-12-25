from shared import *
from OCP.BRepPrimAPI import BRepPrimAPI_MakeRevol as Rev
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeFace
from OCP.gp import gp_Circ
from OCP.BRepFilletAPI import BRepFilletAPI_MakeFillet
from OCP.TopAbs import TopAbs_EDGE
from OCP.TopoDS import TopoDS
from itertools import combinations
P={};grp={}
dark='#213542';teal='#156068';metal='#AABBC3';white='#DAE3E3';amber='#EDA449';red='#CB5339';black='#27323B';blue='#309AB1';orange='#DC6328'
def add(g,n,s,c=metal):
 assert n not in P and len(list(solids(s)))==1 and BRepCheck_Analyzer(s).IsValid(),n
 P[n]=s;pal[n]=c;grp[n]=g
def yy(x,a,b,r,z):return shift(Y(x,a,b,r),0,0,z)
def tube(fn,args,r,ri):
 return cut(fn(*args,r),fn(*args,ri))
def xr(a,b,r,i,y,z):return cut(X(a,b,r,y,z),X(a-1,b+1,i,y,z))
def yr(x,a,b,r,i,z):return cut(yy(x,a,b,r,z),yy(x,a-1,b+1,i,z))
def zr(x,y,a,b,r,i):return cut(Z(x,y,a,b,r),Z(x,y,a-1,b+1,i))
def plate(x,X,y,Y,z,Z,r):
 s=box(x,X,y,Y,z,Z);f=BRepFilletAPI_MakeFillet(s);e=TopExp_Explorer(s,TopAbs_EDGE);seen=[]
 while e.More():
  v=TopoDS.Edge_s(e.Current());q=bb(v)
  if q[5]-q[2]>Z-z-.01 and q not in seen:seen.append(q);f.Add(r,v)
  e.Next()
 f.Build();return f.Shape()
def elbow(cx,y,z,r,ro,ri):
 # +Z to +X
 def disk(rad):
  edge=BRepBuilderAPI_MakeEdge(gp_Circ(Axis(Pt(cx-r,y,z),Dir(0,0,1)),rad)).Edge()
  return BRepBuilderAPI_MakeFace(BRepBuilderAPI_MakeWire(edge).Wire()).Face()
 ax=gp_Ax1(Pt(cx,y,z),Dir(0,1,0))
 return cut(Rev(disk(ro),ax,pi/2).Shape(),Rev(disk(ri),ax,pi/2).Shape())
from OCP.BRepExtrema import BRepExtrema_DistShapeShape
C='boundary'
# Z146 metal joint datum. Thread geometry follows simplified major-diameter convention.
def frame(d,z1,z2):return plate(-68-d,93+d,-38-d,38+d,z1,z2,5+d)
def band(i,o,a,b):return cut(frame(o,a,b),frame(i,a-1,b+1))
body=cut(plate(-80,105,-50,50,8,146,7),frame(0,18,150),X(92,106,13,0,83),X(-81,-67,2.5,7.5,110),yy(-10,-51,-37,10,81.5),yy(-10,37,47,8.1,81.5))
# Integral inlet, outlet, inlet boss. No tube slip joints at vessel wall.
body=join(body,xr(-92,-80,8,2.5,7.5,110),*[xr(a,b,r,13,0,83) for a,b,r in [(105,111,21),(111,126,15.75),(126,129,14.75),(129,149,15.75)]])
for x in (-71,96):
 for y in (-41,41):body=cut(body,Z(x,y,7,17,2.5))
lid=plate(-80,105,-50,50,146,156,7)
for x,y,r in [(-46,-15,6),(5,-15,5),(54,-15,7),(56,19,5),(-43,20,5)]:
 lid=cut(join(lid,Z(x,y,156,161,r+3)),Z(x,y,145,162,3))
# Closed perimeter groove outside the wet opening, inside the screw line.
groove=band(.85,2.95,144.8,147)
body=cut(body,groove)
width=pi*.75**2/1.2
seal=band(1.90-width/2,1.90+width/2,144.8,146)
add(C,'Captured_seal_installed_envelope',seal,orange)
def screw(x,y,bottom,seat,r,head,h,key):
 v=join(Z(x,y,bottom,seat,r),Z(x,y,seat,seat+h,head))
 rr=key/math.sqrt(3)
 poly=polygon([(x+rr*cos(i*pi/3),y+rr*sin(i*pi/3),seat+h*.45) for i in range(6)])
 from OCP.BRepPrimAPI import BRepPrimAPI_MakePrism
 return cut(v,BRepPrimAPI_MakePrism(Face(poly).Face(),gp_Vec(0,0,h)).Shape())
bolts=[(x,y) for x in [-74.6,-31,12,55,99.6] for y in [-44.6,44.6]]+[(-74.6,0),(99.6,0)]
for j,(x,y) in enumerate(bolts):
 lid=cut(lid,Z(x,y,145,157,2.75))
 body=cut(body,Z(x,y,133,147,2.5),Z(x,y,131,134,2.1))
 add(C,'Lid_M5x20_%02d'%j,screw(x,y,136,156,2.5,4.25,3.5,3))
# Independent retainer around shaft seal and blind fasteners
ret=yr(-10,-54,-50,17.5,4.3,81.5)
for j in range(4):
 a=pi/4+j*pi/2
 x=-10+13.7*cos(a);z=81.5+13.7*sin(a)
 ret=cut(ret,yy(x,-55,-49,1.65,z))
 body=cut(body,yy(x,-51,-42,1.5,z),yy(x,-43,-41,1.25,z))
 add(C,'Retainer_M3x10_'+str(j),spin(screw(x,z,44,54,1.5,2.75,2,2),(1,0,0),pi/2))
add(C,'Spindle_carrier',ret,metal)
add(C,'Integral_chamber',body,teal)
add(C,'Ported_cover',lid,white)
add(C,'Shaft_seal_allowance',yr(-10,-50,-38,10,4,81.5),black)
if __name__=='__main__':
 verify(P)
 save('Chamber',P)
 for n in ('Integral_chamber','Ported_cover','Spindle_carrier'):save(n,{n:P[n]})
 for mode in ('Stowed','System'):
  base=input_parts(mode)
  verify(P,base)
  print('checked',mode)
