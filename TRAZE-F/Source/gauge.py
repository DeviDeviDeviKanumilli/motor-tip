"""Open half-round check block for an isolated Ø9.90 test sleeve."""
from pathlib import Path
code=Path('TRAZE-F/Source/build.py').read_text()
exec(code[:code.index('colors=json.load')])
exec((src/'parts.py').read_text().split('A0=')[0])
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeFace
from OCP.BRepPrimAPI import BRepPrimAPI_MakeRevol
from OCP.gp import gp_Ax1
a=radians(32);R=32/a
ax=gp_Ax1(Pt(),Dir(0,0,1))
def sweep(f,ang):return single(BRepPrimAPI_MakeRevol(f,ax,ang).Shape())
vs=[(R-10,0,-9),(R+10,0,-9),(R+10,0,0),(R-10,0,0)]
base=sweep(BRepBuilderAPI_MakeFace(polygon(vs)).Face(),a)
def tube(r):
 edge=BRepBuilderAPI_MakeEdge(gp_Circ(Axis(Pt(R,0,0),Dir(0,1,0)),r)).Edge()
 f=BRepBuilderAPI_MakeFace(BRepBuilderAPI_MakeWire(edge).Wire()).Face()
 return sweep(f,a)
block=single(cut(base,tube(5.15)))
assert hit(block,tube(4.95))<1e-6
write('Spine-gauge',{'Radius_57p30':block})
assert len(load(dest/'Spine-gauge'))==1
(dest/'Spine-gauge').replace(dest/'Spine-gauge.step')
m=BRepMesh_IncrementalMesh(block,.015,False,.08,True)
assert StlAPI_Writer().Write(block,str(dest/'Spine-gauge.stl'))
print('verified gauge',volume(block))
