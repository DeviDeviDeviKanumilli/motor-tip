from pathlib import Path
exec((Path('Procurement/Source/inspectfit.py')).read_text())
from math import cos,sin,radians,pi
from OCP.gp import gp_Pnt as Pt,gp_Dir as Dir,gp_Ax2 as Axis,gp_Ax1,gp_Trsf,gp_Vec,gp_Elips
from OCP.BRepPrimAPI import BRepPrimAPI_MakeCylinder as C,BRepPrimAPI_MakeBox as B
from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut,BRepAlgoAPI_Fuse,BRepAlgoAPI_Common
from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform,BRepBuilderAPI_MakeEdge,BRepBuilderAPI_MakeWire
from OCP.BRepOffsetAPI import BRepOffsetAPI_ThruSections
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.STEPControl import STEPControl_Writer,STEPControl_AsIs
from OCP.BRepBndLib import BRepBndLib
from OCP.Bnd import Bnd_Box
from OCP.StlAPI import StlAPI_Writer
from OCP.BRepMesh import BRepMesh_IncrementalMesh
dest=Path('Procurement/CAD');dest.mkdir(parents=True,exist_ok=True)
P={n:v for (n,m,_),v in zip(names,L)}
def box(x,X,y,Y,z,Z):return B(Pt(x,y,z),Pt(X,Y,Z)).Shape()
def X(a,b,r,y=0,z=0):return C(Axis(Pt(a,y,z),Dir(1,0,0)),r,b-a).Shape()
def Z(x,y,a,b,r):return C(Axis(Pt(x,y,a),Dir(0,0,1)),r,b-a).Shape()
def Y(x,a,b,r):return C(Axis(Pt(x,a,0),Dir(0,1,0)),r,b-a).Shape()
def op(a,b,cmd):
 c=cmd(a,b);assert c.IsDone();return c.Shape()
def cut(a,*bs):
 for b in bs:a=op(a,b,BRepAlgoAPI_Cut)
 return a
def join(a,*bs):
 for b in bs:a=op(a,b,BRepAlgoAPI_Fuse)
 return a
def rot(a,t):
 g=gp_Trsf();g.SetRotation(gp_Ax1(Pt(),Dir(1,0,0)),radians(t));return BRepBuilderAPI_Transform(a,g,True).Shape()
def move(a,d):
 g=gp_Trsf();g.SetTranslation(gp_Vec(d,0,0));return BRepBuilderAPI_Transform(a,g,True).Shape()
def export(v,n):
 w=STEPControl_Writer();w.Transfer(v,STEPControl_AsIs);w.Write(str(dest/(n+'.step')))
def load(path):
 r=STEPControl_Reader();r.ReadFile(str(path));r.TransferRoots();return next(solids(r.OneShape()))
changed=set()
def replace(n,v):
 a=list(solids(v));print('change',n,[round(volume(u),4) for u in a]);assert len(a)==1 and BRepCheck_Analyzer(a[0]).IsValid(),n
 changed.add(n);P[n]=a[0]
def shop(n,v):
 a=list(solids(v));assert len(a)==1 and BRepCheck_Analyzer(a[0]).IsValid(),n
 export(a[0],n)
 if 'drum' not in n:
  BRepMesh_IncrementalMesh(a[0],.012,False,.08,True)
  w=StlAPI_Writer();w.ASCIIMode=False;w.Write(a[0],str(dest/(n+'.stl')))
my=-5.569504193826589
# 18 x 10 gearbox with 4 mm station. Reserve 12.10 width for motor and gearhead.
replace('Worm_1218',box(-48.5,-30.5,my-6.05,my+6.05,-5,5))
replace('N20_motor',box(-64,-48.5,my-6.05,my+6.05,-5,5))
replace('Z_output',join(Z(-34.5,my,5,5.5,2),cut(Z(-34.5,my,5.5,7.4,1.5),box(-37,-32,my+1,my+3,5.5,7.9))))
# Full terminal envelope for folded wires, no rear encoder.
P['Terminal_space']=box(-68.5,-64,my-4.6,my+4.6,-2.3,2.3)
joint=-29.15
loft=BRepOffsetAPI_ThruSections(True,True,1e-6)
for x,y,z,h,w in [(-71,4.56,0,3.08,6.9),(-49,4.56,0,3.08,6.6),(-35,4.56,-1.5,3.08,5.55),(-30.35,4.56,-1.86,3.08,5.35),(-29,3.1,-1.9,2.46,5.35)]:
 e=gp_Elips(Axis(Pt(x,y,z),Dir(1,0,0),Dir(0,0,1)),w,h)
 loft.AddWire(BRepBuilderAPI_MakeWire(BRepBuilderAPI_MakeEdge(e).Edge()).Wire())
loft.Build()
rear=cut(X(-69,joint,15.34),loft.Shape(),box(-64.2,-30.35,my-6.2,my+6.2,-5.15,5.15),box(-70,-64,my-4.9,my+4.9,-2.6,2.6),Z(-34.5,my,-.05,8.05,5.07),Z(-27.01657578666,-2.46976839,-.05,7.51,4.78))
# Open stepped chase transitions upstream of original port
rear=cut(rear,box(-70,-29.14,-14.28,-12.78,-.75,.75),box(-30.3,-29,-14.28,-11.12,-.75,.75))
# Relief slots maintain a ledge on each side of the motor.
for side in [-1,1]:
 a,b=sorted([side*4.9,side*10.5])
 rear=cut(rear,box(-63,-39.7,-7.8,-2.2,a,b))
 a,b=sorted([side*7.7,side*10.9])
 rear=cut(rear,box(-70,-39.7,-7.8,-2.2,a,b))
for i in (0,1):
 n='Cartridge_'+str(i)
 half=op(rear,box(-71,-28,-16,16,0 if i else -16,16 if i else 0),BRepAlgoAPI_Common)
 # clearance around original indexing boss at splice
 for x in (-56,-48,-30):
  if i:half=cut(half,Z(x,10.55,-1,4.05,1.1),Z(x,10.55,4,16,2.02),Z(x,10.55,-1,1.2,1.73))
  else:half=join(half,Z(x,10.55,-.2,1.05,1.61))
 for prod in [False,True]:
  orig=load(Path('RevC3/Rigid PETG')/(n+'.step')) if prod else P[n]
  left=half
  if not i:
   for x in (-56,-48,-30):
    left=cut(left,Z(x,10.55,-5.1,0,.8 if prod else 1),Z(x,10.55,-.01,2,1.1))
  s=join(cut(orig,box(-71,joint,-16,16,-16,16)),left)
  if prod:shop(n,s)
  else:replace(n,s)
print('rear complete')
# NFP 612. Move lock from motor can to gearbox, away from mounting screw pair.
for prod in [False,True]:
 n='Base_flange'
 v=load(Path('RevC3/Rigid PETG')/(n+'.step')) if prod else P[n]
 v=cut(v,X(10.5,17,20))
 s=cut(X(10.5,17,19.05),X(10,18,17.4))
 v=join(v,s,cut(X(23.7,24.5,17.6),X(23,25,16.6)))
 b=cut(X(24.5,29.5,17.3),X(24,30,4))
 for t in [0,120,240]:
  v=cut(v,rot(Y(27,16,20,.95),t))
  b=cut(b,rot(X(24,30,3.125,10.05),t),rot(Y(27,12,19,.625 if prod else .8),t))
 if prod:shop(n,v);shop('Bulkhead',b)
 else:replace(n,v);replace('Bulkhead',b)
for i,t in enumerate([0,120,240]):
 replace('Motor_lock_'+str(t),move(P['Motor_lock_'+str(t)],12.5))
 replace('Planetary_'+str(i),rot(X(10.75,34,3,10.05),t))
 replace('Motor_D_'+str(i),rot(join(X(34,34.6,1.85,10.05),cut(X(34.6,38,1,10.05),box(35,39,10.55,13,-2,2))),t))
 drum=join(X(34.85,40.3,2,10.05),X(40.3,43.85,1,10.05))
 drum=cut(drum,cut(X(34.7,38.38,1.035,10.05),box(35.55,39,10.60,13,-2,2)),Z(39.2,10.05,-3,3,.4))
 n='Winch_drum_'+str(i);replace(n,rot(drum,t));shop(n,P[n])
for t in [30,120,210,300]:
 for prefix,x in [('Flange',4.85),('PCB',8.5)]:
  replace(prefix+'_M2_'+str(t),rot(join(X(x-4,x,1,14.3 if prefix=='Flange' else 10),X(x,x+1.55,1.9,14.3 if prefix=='Flange' else 10)),t))
for x in [-56,-48,-30]:
 replace('Service_M2_'+str(-x),join(Z(x,10.55,-4,4,1),Z(x,10.55,4,5.30,1.90)))
# WP7104QWC/D from Kingbright, maximum-length cylindrical envelope, clipped leads.
dome=P['Dome']
for i,t in enumerate([0,90,180,270]):
 lamp=join(X(83,84.2,1.725,10),X(84.2,88.9,1.575,10))
 dome=cut(dome,rot(X(82.9,96,1.83,10),t))
 for z in [-1.27,1.27]:
  lamp=join(lamp,box(79,83.1,9.75,10.25,z-.25,z+.25))
  dome=cut(dome,rot(X(77,83.2,.53,10,z),t))
 replace('Lamp_'+str(i),rot(lamp,t))
replace('Dome',dome);shop('Dome',P['Dome'])

# The shorter gearbox no longer backs the idler. A shoulder traps the bushing and gear.
ix,iy=-27.016575786658578,-2.469768391669361
replace('Idler_journal',join(Z(ix,iy,5.70,6.20,1.70),Z(ix,iy,6.20,12.46,1.00)))
def bb(v):
 q=Bnd_Box();BRepBndLib.AddOptimal_s(v,q,False,False);return q.Get()
from itertools import combinations
bounds={n:bb(v) for n,v in P.items()}
clashes=[]
for n,m in combinations(P,2):
 a,b=bounds[n],bounds[m]
 if any(a[i]>=b[i+3]-1e-6 or b[i]>=a[i+3]-1e-6 for i in range(3)):continue
 v=volume(op(P[n],P[m],BRepAlgoAPI_Common))
 if v>1e-5:clashes.append((n,m,v));print('CLASH',n,m,v)
print('pairs',len(P),clashes)
assert not clashes
from OCP.TDocStd import TDocStd_Document
from OCP.TCollection import TCollection_ExtendedString as U
from OCP.XCAFDoc import XCAFDoc_DocumentTool
from OCP.TDataStd import TDataStd_Name
from OCP.STEPCAFControl import STEPCAFControl_Writer
from OCP.TopLoc import TopLoc_Location
doc=TDocStd_Document(U('MDTV-XCAF'))
tool=XCAFDoc_DocumentTool.ShapeTool_s(doc.Main())
root=tool.NewShape();TDataStd_Name.Set_s(root,U('TRAZE C3 supplier trial'))
for n,v in P.items():
 label=tool.AddShape(v,False);TDataStd_Name.Set_s(label,U(n));instance=tool.AddComponent(root,label,TopLoc_Location());TDataStd_Name.Set_s(instance,U(n))
tool.UpdateAssemblies()
wr=STEPCAFControl_Writer();wr.SetNameMode(True);wr.Transfer(doc,STEPControl_AsIs);wr.Write(str(dest/'Tip-Supplier.step'))
with open(dest/'Volumes.csv','w') as f:
 w=csv.writer(f);w.writerow(['Instance','Volume mm3'])
 for n,v in P.items():w.writerow([n,round(volume(v),5)])
print('Export complete')
for key in ['Idler_journal','Pinion_M05_16T','Roller_M05_16T_0','Idler_M05_16T','Shaft0','Index_1','Idler_bronze_bush','PTFE_fairlead_0','Clear_window','TX_23p5_14p5','RX_23p5_14p5','PCB','Z_output','Motor_D_0']:
 export(P[key],'RFQ_'+key)
export(cut(Z(0,0,0,10.6,4.25),Z(0,0,-1,11,1.75)),'RFQ_Free_sleeve')
