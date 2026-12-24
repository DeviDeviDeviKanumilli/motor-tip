"""Rev C.3 shop export. Run after revc3.py, using the finished STEP."""
import cadquery as cq, os, csv, trimesh
from math import radians,cos,sin,pi
from pathlib import Path
out=Path(os.getenv('OUT','RevC3'))
a=cq.Assembly.importStep(str(out/'Tip.step'))
def cyl(p,axis,r,depth):return cq.Solid.makeCylinder(r,depth,p,axis)
def part(key):
    v=a.objects[key].obj
    return v.val() if isinstance(v,cq.Workplane) else v
def production(name):
    shape=part(name)
    notes=[]
    def pilot(p,d,depth,r=1,target=.8,limit=None):
        nonlocal shape
        plug=cyl(p,d,r+.035,depth)
        if limit is not None:plug=plug.intersect(limit)
        tool=cyl(p,d,target,depth)
        start=shape.Volume()
        shape=shape.fuse(plug).cut(tool)
        print(name,p,shape.Volume()-start,shape.isValid(),len(shape.Solids()))
        assert shape.Volume()>start+.01 and shape.isValid() and len(shape.Solids())==1,(name,p)
        assert shape.intersect(tool).Volume()<1e-5,(name,'blocked pilot',p)
    if name.startswith('Cartridge'):
        if name=='Cartridge_0':
            for x in (-56,-48,-30):pilot((x,10.55,-5.1),(0,0,1),5.09)
            notes.append('3 x M2x0.4')
        sign=1 if name=='Cartridge_1' else -1
        pilot((-4.86,0,10.64*sign),(0,0,sign),2.5,.8,.625,cyl((-7.50,0,0),(1,0,0),13,4.05))
        notes.append('1 x M1.6x0.35')
        if sign==1:
            ix=-34.5+8.1*cos(pi/8)
            iy=-4.05+8.1*sin(pi/16)
            pilot((ix,iy,7.54),(0,0,1),4.92,1,.975)
            notes.append('Finish idler socket to actual Ø2 dowel fit')
    if name in ['Collar_lower','Collar_upper']:
        for t in (30,120,210,300):
            y=14.3*cos(radians(t))
            if (y>0)==name.endswith('upper'):
                pilot((.75,y,14.3*sin(radians(t))),(1,0,0),3.25)
        notes.append('2 x M2x0.4')
        for t in (45,135,225,315):
            u,v=cos(radians(t)),sin(radians(t))
            if (u>0)==name.endswith('upper'):
                for z,depth in [(-3.15,1.75),(1.4,2.18)]:
                    pilot((-13.5,15.3*u-z*v,15.3*v+z*u),(0,-v,u),depth,1,.96)
        notes.append('Finish tangential pilots for retained Ø2 dowels')
    if name=='Base_flange':
        for t in (30,120,210,300):
            u,v=cos(radians(t)),sin(radians(t))
            pilot((4,10*u,10*v),(1,0,0),3.5,limit=cyl((4,0,0),(1,0,0),19.05,3.5).cut(cyl((4,0,0),(1,0,0),8,3.5)))
        notes.append('4 x M2x0.4 PCB')
    if name=='Bulkhead':
        for t in (0,120,240):
            u,v=cos(radians(t)),sin(radians(t))
            stop=cyl((11,0,0),(1,0,0),17.3,7).cut(cyl((11,10.05*u,10.05*v),(1,0,0),3.075,7))
            pilot((14.5,12*u,12*v),(0,u,v),5.4,.8,.625,stop)
        notes.append('3 x M1.6x0.35 radial')
    if name=='Bearing_plate':
        for t in (60,180,300):
            u,v=cos(radians(t)),sin(radians(t))
            pilot((39.25,14.60*u,14.60*v),(0,u,v),17.37-14.60,limit=cyl((37,0,0),(1,0,0),17.37,4))
        notes.append('3 x M2x0.4 radial blind, retain flat stops')
    return shape,'; '.join(notes)
def export():
    with open(out/'bom.csv') as f: items=list(csv.reader(f))[1:]
    rows=[]
    for name,mat,_ in items:
        if mat=='Reference':continue
        print('Export',name)
        folder=out/('Rigid PETG' if mat=='PETG' else ('Machined' if mat=='Machined' else 'Foaming LW-PEBA'))
        folder.mkdir(exist_ok=True)
        shape,note=production(name)
        assert shape.isValid() and len(shape.Solids())==1
        stl=str(folder/(name+'.stl'))
        step=str(folder/(name+'.step'))
        shape.exportStl(stl,.016,.085,relative=False)
        shape.exportStep(step)
        m=trimesh.load(stl)
        assert m.is_volume and m.body_count==1 and m.is_winding_consistent,(name,m.is_watertight,m.body_count)
        re=cq.importers.importStep(step).solids().vals()
        assert len(re)==1 and re[0].isValid() and abs(re[0].Volume()-shape.Volume())<.01,name
        assert abs(m.volume/shape.Volume()-1)<.005,(name,m.volume,shape.Volume())
        rows.append([name,folder.name,1,round(shape.Volume(),2),len(m.faces),note])
    assert len(rows)==17
    with open(out/'Print_list.csv','w') as f:
        w=csv.writer(f);w.writerow(['Part','Material','Qty','Volume mm3','STL triangles','Finish after printing']);w.writerows(rows)
    (out/'Print_checks.txt').write_text(f'{len(rows)} individual millimetre STL / STEP pairs. Each STL is one watertight, consistently oriented volume. Each reimported STEP is one valid solid. Each mesh volume is within 0.5% of its matching B-rep. Production pilots require finishing per Print_list.csv.\n')
    print('verified',len(rows),'parts')
if __name__!='inspect_only':export()
