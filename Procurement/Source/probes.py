from pathlib import Path
exec(Path('Procurement/Source/validatefit.py').read_text().split('service=[]')[0])
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox
from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut
def block(x,y,z,X,Y,Z):return BRepPrimAPI_MakeBox(gp_Pnt(x,y,z),gp_Pnt(X,Y,Z)).Shape()
def probe(n,b):
 v=[(k,hit(b,o)) for k,o in P.items() if k not in ['Terminal_space']]
 v=[(k,h) for k,h in v if h>1e-5]
 print(n,v)
 assert not v
def cylinder(p,d,r,l):
 return BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(*p),gp_Dir(*d)),r,l).Shape()
for j,z in enumerate([-.335,.335]):
 for i,(p,d,l) in enumerate([((-69,-13.53,z),(1,0,0),39.3),((-29.7,-13.53,z),(0,1,0),1.66),((-29.7,-11.87,z),(1,0,0),4.1)]):
  probe('TX pair %s-%s'%(j,i),cylinder(p,d,.305,l))
for name in ['Cartridge_0','Cartridge_1','Bulkhead','Dome','Base_flange']:
 m=load(root/(name+'.step'))[0]
 diff=BRepAlgoAPI_Cut(P[name],m);assert diff.IsDone()
 print(name,'stock removed vs finished',volume(diff.Shape()))
 assert abs(volume(diff.Shape()))<1e-4
for n in ['N20_motor','Worm_1218','Motor_D_0','Idler_journal','Planetary_0','Winch_drum_0','Terminal_space']:
 print(n,bb(P[n]))
