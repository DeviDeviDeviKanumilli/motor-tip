"""Print flat as drawn. Each row increases by 0.05 mm in +X."""
import cadquery as cq
import trimesh
from pathlib import Path
out=Path('RevA')
c=cq.Workplane('XY').box(44,30,4,centered=(False,False,False)).edges('|Z').fillet(2)
for i in range(3):
    for y,d in [(5,5+0.05*i),(12,1.95+0.05*i),(19,3.15+.05*i),(26,6.1+.05*i)]:
        c=c.cut(cq.Workplane('XY',origin=(5+8*i,y,-1)).circle(d/2).extrude(6))
c=c.cut(cq.Workplane('XY',origin=(34,15,-1)).slot2D(16,9,90).extrude(6))
s=c.val()
assert s.isValid() and len(s.Solids())==1
s.exportStep(str(out/'Coupon.step'))
s.exportStl(str(out/'Coupon.stl'),.015,.08,relative=False)
assert trimesh.load(str(out/'Coupon.stl')).is_volume
