"""Rebuild the optional M2 tap-drill print variants from the finished STEP."""
import cadquery as cq
from pathlib import Path
import os, trimesh
out=Path(os.getenv('OUT','RevC'))
a=cq.Assembly.importStep(str(out/'Tip.step'))
print(list(a.objects)[:14])
for name in ('Cartridge_0','Collar_lower','Collar_upper'):
    obj=a.objects[name].obj
    shape=obj.val() if isinstance(obj,cq.Workplane) else obj
    def reduce_bore(start,direction,depth):
        global shape
        plug=cq.Solid.makeCylinder(1.055,depth,start,direction)
        hole=cq.Solid.makeCylinder(.8,depth,start,direction)
        shape=shape.fuse(plug).cut(hole).clean()
    if name=='Cartridge_0':
        for x in (-48,-30):
            reduce_bore((x,10.55,-5.1),(0,0,1),5.09)
    else:
        from math import sin,cos,radians
        for t in (30,120,210,300):
            y=14.3*cos(radians(t))
            if (y>0)==name.endswith('upper'):
                reduce_bore((.75,y,14.3*sin(radians(t))),(1,0,0),3.25)
    assert len(shape.Solids())==1 and shape.isValid()
    d=out/'Tap_pilots'
    d.mkdir(exist_ok=True)
    path=str(d/(name+'_M2_pilot.stl'))
    shape.exportStl(path,.025,.1,relative=False)
    m=trimesh.load(path)
    assert m.is_volume and m.body_count==1
    print(name,'pilot OK')
