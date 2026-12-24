from pathlib import Path
exec((Path('Speed42/Source/inspectfit.py')).read_text())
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
dest=Path('Speed42/CAD');dest.mkdir(parents=True,exist_ok=True)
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
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakePolygon as Poly, BRepBuilderAPI_MakeFace as Face
from OCP.BRepPrimAPI import BRepPrimAPI_MakeRevol as Revol
from math import sqrt,tan,acos
cx=-34.5
def shift(v,x,y,z):
 t=gp_Trsf();t.SetTranslation(gp_Vec(x,y,z));return BRepBuilderAPI_Transform(v,t,True).Shape()
def spin(v,axis,ang):
 t=gp_Trsf();t.SetRotation(gp_Ax1(Pt(),Dir(*axis)),ang);return BRepBuilderAPI_Transform(v,t,True).Shape()
def polygon(pts):
 w=Poly()
 for p in pts:w.Add(Pt(*p))
 w.Close();return w.Wire()
def miter():
 R=4.5;K=.705;N=18
 half=lambda a:pi/(2*N)-.010+sqrt(2)*(tan(radians(20))-radians(20)-tan(a)+a)
 prof=[]
 for j in range(N):
  a=2*pi*j/N
  flank=[]
  for r in [4.03,4.23,4.36,4.50,4.64,4.76,4.89]:
   angle=acos(min(1,R*cos(radians(20))/r))
   flank.append((r/(2*R-r),half(angle)))
  for rad,d in flank:prof.append((rad,a-d))
  for rad,d in flank[::-1]:prof.append((rad,a+d))
 loft=BRepOffsetAPI_ThruSections(True,True,1.e-6);loft.CheckCompatibility(False)
 for z in (2.6,5.3):loft.AddWire(polygon([(r*z*cos(a),r*z*sin(a),-z) for r,a in prof]))
 loft.Build()
 blank=Revol(Face(polygon([(r,0,-h) for r,h in [(0,5.08),(3.92,5.08),(4.854,4.146),(K*4.854,K*4.146),(K*3.92,K*5.08),(0,K*5.08)]])).Face(),gp_Ax1(Pt(),Dir(0,0,1))).Shape()
 tooth=op(loft.Shape(),blank,BRepAlgoAPI_Common)
 print('tooth',len(list(solids(tooth))),volume(tooth))
 return join(tooth,Z(0,0,-7.12,-4.7,2.65))
for k in ['N20_motor','Worm_1218','Z_output','Pinion_M05_16T','Terminal_space','Service_M2_56','Service_M2_48','Service_M2_30']:P.pop(k)
def put(n,v):replace(n,shift(v,cx,my,0))
def new(n,v):replace(n,v)
gear=miter()
# D flat oriented toward +Y. Flat starts 5.5 mm ahead of the mounting face.
input_blank=spin(spin(gear,(0,0,1),pi/18),(0,1,0),pi/2)
put('Miter_input_18T',cut(input_blank,cut(X(-8,1,1.52),box(-8,1,1.03,4,-3,3))))
put('Miter_output_18T',cut(join(gear,Z(0,0,-7.55,-7.0,1.94)),Z(0,0,-8,1,1.5)))
# Ground shaft and integral 16T spur. Nominal contact faces at the bearing inner races.
oldpin=L[[n for n,m,v in names].index('Pinion_M05_16T')]
new('Cross_spindle_16T',join(cut(oldpin,Z(cx,my,6.1,7.6,1.51)),Z(cx,my,-10.05,10.47,1.50),Z(cx,my,6.35,7.4,1.55),Z(cx,my,7.4,8.02,1.94)))
for ii,z in enumerate((-10.05,8.02)):
 put('Cross_MR63ZZ_'+str(ii),cut(Z(0,0,z,z+2.5,3),Z(0,0,z-.1,z+2.6,1.5)))
# Motor body and faceplate. Position the mounting holes on the Z axis.
face=-47.9
new('GMP16_motor',X(face-43.5,face-18.5,8,my))
housing=join(X(face-18.5,face,8,my),X(face,face+3.4,3.025,my))
plate=box(face,face+2.2,my-8.1,my+8.1,-8,8)
plate=op(plate,X(face-.1,face+2.3,8.48,my),BRepAlgoAPI_Common)
plate=cut(plate,X(face-.1,face+2.3,3.2,my))
for ii,z in enumerate((-5.25,5.25)):
 housing=cut(housing,X(face-2.25,face+.1,1,my,z))
 plate=cut(plate,X(face-.1,face+2.3,1.1,my,z))
 new('Face_M2_'+str(ii),join(X(face-1.8,face+2.2,1,my,z),X(face+2.2,face+3.75,1.90,my,z)))
new('GMP16_64_planetary',housing)
new('Keyed_motor_plate',plate)
new('GMP16_D_output',cut(X(face+3.4,face+10.5,1.5,my),box(face+5.5,face+11,my+1,my+2,-2,2)))
new('Terminal_space',box(face-48.1,face-43.5,my-4.9,my+4.9,-1.6,1.6))
print('drive ready')
joint=-29.15
loft=BRepOffsetAPI_ThruSections(True,True,1e-6)
for x,y,z,h,w in [(-98,5.95,0,2.45,7.25),(-49,5.95,0,2.45,7.00),(-44,5.50,-.5,2.60,6.7),(-36,4.50,-1.4,3.02,5.7),(-31,4.25,-1.82,3.1,5.35),(-29,3.10,-1.90,2.46,5.35)]:
 e=gp_Elips(Axis(Pt(x,y,z),Dir(1,0,0),Dir(0,0,1)),w,h)
 loft.AddWire(BRepBuilderAPI_MakeWire(BRepBuilderAPI_MakeEdge(e).Edge()).Wire())
loft.Build()
rear=cut(X(-97,joint,15.34),loft.Shape(),X(-92.3,face+.15,8.16,my),box(-98,-92.1,my-5.15,my+5.15,-2.2,2.2))
# Split motor-mount pocket. Its two flats transfer reaction torque.
key=op(box(face-.10,face+2.30,my-8.22,my+8.22,-8.12,8.12),X(face-.2,face+2.5,8.61,my),BRepAlgoAPI_Common)
rear=cut(rear,key,X(face+2.1,-36.8,5.43,my),Z(cx,my,-7.35,8.02,5.16),Z(cx,my,-10.14,10.60,3.025),Z(cx,my,-10.36,10.84,2.12))
for z in [-5.25,5.25]:rear=cut(rear,X(face+2.15,face+4,2.02,my,z))
# Clearance for motor gear and the transverse gearset to drop into the lower cradle.
rear=cut(rear,Z(-27.01657578666,-2.46976839,-.05,7.51,4.78))
def between(a,b,r):
 d=gp_Vec(Pt(*a),Pt(*b));return C(Axis(Pt(*a),Dir(d)),r,d.Magnitude()).Shape()
rear=cut(rear,X(-98,-41.0,.93,-10,-8.35),between((-41.9,-9.95,-8.55),(-39.3,-12.57,.25),.93),box(-40.4,-29.1,-13.24,-11.12,-.85,.85))
# Open the lower end of the diagonal lead route into the seam.
rear=cut(rear,box(-40.9,-38.2,-13.5,-11.1,-2.3,.9))
# Axial weight relief. Leave solid annuli around the motor, fabric and screws.
for sign in [-1,1]:
 for y,z,r in [(-4.20,11.58,1.90),(.95,10.90,2.35),(6.05,10.15,1.8)]:
  rear=cut(rear,X(-98,-49.4,r,y,z*sign))
fast=[(-86,11.0),(-63,11.0),(-43,11.0),(-30,10.55)]
for x,y in fast:
 new('Service_M2_'+str(-x),join(Z(x,y,-4,4,1),Z(x,y,4,5.30,1.9)))
for i in (0,1):
 n='Cartridge_'+str(i)
 half=op(rear,box(-99,-28,-16,16,0 if i else -16,16 if i else 0),BRepAlgoAPI_Common)
 for x,y in fast:
  if i:half=cut(half,Z(x,y,-1,4.05,1.1),Z(x,y,4,16,2.02),Z(x,y,-1,1.2,1.73))
  else:half=join(half,Z(x,y,-.2,1.05,1.61))
 for prod in [False,True]:
  orig=load(Path('RevC3/Rigid PETG')/(n+'.step')) if prod else P[n]
  left=half
  if not i:
   for x,y in fast:
    left=cut(left,Z(x,y,-5.10,0,.8 if prod else 1),Z(x,y,-.01,2,1.1))
  s=join(cut(orig,box(-100,joint,-16,16,-16,16)),left)
  if prod:shop(n,s)
  else:replace(n,s)
print('rear done')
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
root=tool.NewShape();TDataStd_Name.Set_s(root,U('TRAZE 42 mm per second'))
for n,v in P.items():
 label=tool.AddShape(v,False);TDataStd_Name.Set_s(label,U(n));instance=tool.AddComponent(root,label,TopLoc_Location());TDataStd_Name.Set_s(instance,U(n))
tool.UpdateAssemblies()
wr=STEPCAFControl_Writer();wr.SetNameMode(True);wr.Transfer(doc,STEPControl_AsIs);wr.Write(str(dest/'Tip-42.step'))
with open(dest/'Volumes.csv','w') as f:
 w=csv.writer(f);w.writerow(['Instance','Volume mm3'])
 for n,v in P.items():w.writerow([n,round(volume(v),5)])
print('Export complete')
for key in ['Keyed_motor_plate','Cross_spindle_16T','Miter_input_18T','Miter_output_18T','GMP16_D_output']:
 export(P[key],'RFQ_'+key)
print('done')
