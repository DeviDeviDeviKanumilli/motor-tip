from pathlib import Path
import math,json,csv
D=Path('TRAZE-D1');dest=D/'CAD';src=D/'Source'
from OCP.STEPControl import STEPControl_Reader
from OCP.TopAbs import TopAbs_SOLID
from OCP.TopExp import TopExp_Explorer
from OCP.GProp import GProp_GProps
from OCP.BRepGProp import BRepGProp
import csv

def volume(s):
 g=GProp_GProps();BRepGProp.VolumeProperties_s(s,g);return g.Mass()
def solids(s):
 ex=TopExp_Explorer(s,TopAbs_SOLID)
 while ex.More():
  yield ex.Current()
  ex.Next()
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.BRepAlgoAPI import BRepAlgoAPI_Common
from OCP.gp import gp_Trsf,gp_Vec,gp_Pnt,gp_Ax2,gp_Dir
from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform
from OCP.BRepPrimAPI import BRepPrimAPI_MakeCylinder
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
from functools import lru_cache
def load(f):
 r=STEPControl_Reader();r.ReadFile(str(f));r.TransferRoots();a=list(solids(r.OneShape()))
 assert all(BRepCheck_Analyzer(v).IsValid() for v in a),f
 return a
@lru_cache(maxsize=512)
def bb(v):
 b=Bnd_Box();BRepBndLib.AddOptimal_s(v,b,False,False);return b.Get()
def hit(v,w):
 a,b=bb(v),bb(w)
 if any(a[i]>=b[i+3]-1e-6 or b[i]>=a[i+3]-1e-6 for i in range(3)):return 0
 op=BRepAlgoAPI_Common(v,w);assert op.IsDone()
 return volume(op.Shape())

def read(path):
 r=STEPControl_Reader();r.ReadFile(str(path));r.TransferRoots();return list(solids(r.OneShape()))
colors=json.loads((src/'palette.json').read_text())
orig=dict(zip(colors,read(src/'Seed.step'),strict=True))
print('Loaded',len(orig))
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

def write(filename,P):
 from OCP.TDocStd import TDocStd_Document
 from OCP.TCollection import TCollection_ExtendedString as U
 from OCP.XCAFDoc import XCAFDoc_DocumentTool
 from OCP.TDataStd import TDataStd_Name
 from OCP.STEPCAFControl import STEPCAFControl_Writer
 from OCP.TopLoc import TopLoc_Location
 doc=TDocStd_Document(U('MDTV-XCAF'))
 tool=XCAFDoc_DocumentTool.ShapeTool_s(doc.Main())
 root=tool.NewShape();TDataStd_Name.Set_s(root,U('TRAZE Rev D.1'))
 for n,v in P.items():
  label=tool.AddShape(v,False);TDataStd_Name.Set_s(label,U(n));instance=tool.AddComponent(root,label,TopLoc_Location());TDataStd_Name.Set_s(instance,U(n))
 tool.UpdateAssemblies()
 wr=STEPCAFControl_Writer();wr.SetNameMode(True);wr.Transfer(doc,STEPControl_AsIs);wr.Write(str(dest/filename))

from OCP.GC import GC_MakeArcOfCircle
from OCP.gp import gp_Ax1,gp_Circ
from OCP.BRepPrimAPI import BRepPrimAPI_MakeRevol
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeFace
from math import pi,cos,sin
# Offsets from the nominal skin mid-surface, positive toward the outside of the deployed tube.
def profile(a,b,width,angle,end=-125):
 w=BRepBuilderAPI_MakeWire()
 def pt(p):return Pt(*p,0)
 def line(p,q):w.Add(BRepBuilderAPI_MakeEdge(pt(p),pt(q)).Edge())
 def arc(p,m,q):w.Add(BRepBuilderAPI_MakeEdge(GC_MakeArcOfCircle(pt(p),pt(m),pt(q)).Value()).Edge())
 def path(d):
  r=2.58+d
  return [(-4.7,8.25-r),(-3,8.25-r),(-3+r,8.25),(-3+r,12.3),(-3,12.3+r),(-7.7,14.88+d),(-9.45,12.18+d),(-16.18,12.18+d),(-18.24,14.35+d),(-20.1,14.35+d),(-26,15.3+d),(-32,16.2+d),(end,16.2+d)]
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
