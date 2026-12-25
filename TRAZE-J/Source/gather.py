from shared import *
from pleat import *
from OCP.BRepPrimAPI import BRepPrimAPI_MakePrism
from OCP.BRepExtrema import BRepExtrema_DistShapeShape
from OCP.TopoDS import TopoDS
from OCP.TopAbs import TopAbs_WIRE
from OCP.BRepAlgoAPI import BRepAlgoAPI_Common
def sectionface(v,x):
 return BRepAlgoAPI_Common(v,Face(polygon([(x,y,z) for y,z in [(-20,-20),(20,-20),(20,20),(-20,20)]])).Face()).Shape()
def closed(points,x):return polygon([(x,float(y),float(z)) for y,z in points])
def off(path):
 d=np.roll(path,-1,axis=0)-path
 d/=np.linalg.norm(d,axis=1)[:,None]
 normal=np.c_[d[:,1],-d[:,0]]
 prev=np.roll(normal,1,axis=0)
 return (normal+prev)/(1+np.sum(normal*prev,axis=1))[:,None]
def ply(x=-4.3,end=-3.0):
 u,rec=section(stations[0])
 y=u[:-1,1:]
 normal=off(y)
 a=y+.05*normal;b=y-.05*normal
 face=Face(closed(a,x));face.Add(TopoDS.Wire_s(closed(b,x).Reversed()))
 def push(f):return BRepPrimAPI_MakePrism(f,gp_Vec(end-x,0,0)).Shape()
 wall=push(face.Face())
 print('wall',BRepCheck_Analyzer(wall).IsValid(),volume(wall)/(end-x))
 def strip(start,wd,t):
  mid=start+50
  # Trim ends along the same polygon as the carrier.
  span=wd/2/np.linalg.norm(y[mid]-y[mid-1])
  samples=np.r_[mid-span,np.arange(mid-int(span),mid+int(span)+1),mid+span]
  points=np.vstack([np.array([np.interp(samples,np.arange(len(y)),v) for v in arr.T]).T for arr in [b,y-(.05+t)*normal]][:1]+[np.array([np.interp(samples,np.arange(len(y)),v) for v in (y-(.05+t)*normal).T]).T[::-1]])
  return push(Face(closed(points,x)).Face())
 pal.update(Pleated_wall='#EB8028',Lap_15mm='#C14031',Pocket_8mm='#008A7B')
 return dict(Pleated_wall=wall,Lap_15mm=strip(len(y)//2,15,.14),Pocket_8mm=strip(0,8,.30))
if __name__=='__main__':
 Q=ply()
 for n,s in Q.items():print(n,BRepCheck_Analyzer(s).IsValid(),volume(s))
 verify(Q);save('Gather_section',Q)
 d=get('TRAZE-I/Release/Straight.step','TRAZE-I/Checks/Straight.json')
 mech={n:s for n,s in d.items() if not n.startswith(('Folded','Gather','Pouch','Seam','Inversion')) and bb(s)[0]<-3 and bb(s)[3]>-4.3}
 verify(Q,mech)
 print('hardware compared',list(mech))
 for n in ('TX_crown_R2','Roller_shell_0','Roller_shell_1'):
  print(n,BRepExtrema_DistShapeShape(Q['Pleated_wall'],d[n]).Value())
 save('Crown_test',Q|{n:d[n] for n in ['TX_crown_R2','TX_23p5_14p5','Crown_M1p6_0','Crown_M1p6_1']})
