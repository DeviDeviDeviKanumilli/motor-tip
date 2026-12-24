from pathlib import Path
exec(Path('Speed42/Source/inspectfit.py').read_text().split('L=list')[0])
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.BRepAlgoAPI import BRepAlgoAPI_Common
from OCP.gp import gp_Trsf,gp_Vec,gp_Pnt,gp_Ax2,gp_Dir
from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform
from OCP.BRepPrimAPI import BRepPrimAPI_MakeCylinder
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
root=Path('Speed42/CAD')
def load(f):
 r=STEPControl_Reader();r.ReadFile(str(f));r.TransferRoots();a=list(solids(r.OneShape()))
 assert all(BRepCheck_Analyzer(v).IsValid() for v in a),f
 return a
models=load(root/'Tip-42.step')
P={}
for (n,vol),v in zip(list(csv.reader(open(root/'Volumes.csv')))[1:],models):
 assert abs(volume(v)-float(vol))<.1,n
 P[n]=v
assert len(P)==94
print('reimport ok')
for f in root.glob('*.step'):
 if 'Tip-' not in f.name:assert len(load(f))==1,f
def bb(v):
 b=Bnd_Box();BRepBndLib.AddOptimal_s(v,b,False,False);return b.Get()
def hit(v,w):
 a,b=bb(v),bb(w)
 if any(a[i]>=b[i+3]-1e-6 or b[i]>=a[i+3]-1e-6 for i in range(3)):return 0
 op=BRepAlgoAPI_Common(v,w);assert op.IsDone()
 return volume(op.Shape())
service=[]
for z in [.5,2,4,7,10,14,17]:
 tr=gp_Trsf();tr.SetTranslation(gp_Vec(0,0,z));lid=BRepBuilderAPI_Transform(P['Cartridge_1'],tr,True).Shape()
 for n,v in P.items():
  if n.startswith(('GMP16','Miter_','Cross_','Face_M2','Keyed_','Bearing_bridge','Installed','Shaft','Roller_','Pinion','Nip_MR','Index_','Terminal')):
   if hit(lid,v)>1e-5:service.append((n,z))
print('lift',service)
sweep=BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(-34.5,-5.569504193826589,6.35),gp_Dir(0,0,1)),4.5,1.05).Shape()
from OCP.BRepExtrema import BRepExtrema_DistShapeShape
gap=BRepExtrema_DistShapeShape(sweep,P['Cartridge_1']).Value()
print('sweep gap',gap)
assert not service and gap>.5
(root/'Checks.txt').write_text(f"""TRAZE 42 · drive validation · mm
94/94 valid reimported STEP solids, including a terminal keep-out.
4,371 static pairs screened with bounding-box elimination. Zero intersections above 0.00001 mm³ in generator.
All standalone STEP files reopened as single valid solids.
Cover lift relative to fixed drive checked at 0.5, 2, 4, 7, 10, 14, 17 mm with fasteners and crown removed. No overlaps.
Swept Ø9 pinion to cover {gap:.3f} mm.
These tests use surrogate vendor envelopes. No wires, fabric motion, thermal, load, pressure or camera fit qualification.
""")
