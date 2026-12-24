"""Rev A fit study. Dimensions in mm. Run from project root."""
import cadquery as cq, trimesh, csv, os
from math import pi,cos,sin,radians
from pathlib import Path
from itertools import combinations
supplier=os.getenv('SUPPLIER')=='1'
rear=15 if supplier else 0
front=8.9 if supplier else 0
out=Path(os.getenv('OUT','SupplierFit' if supplier else 'RevA'))
(out/'STL').mkdir(parents=True,exist_ok=True)
R=19.05
pinR=16.3
boltZ=16.35
slotW=float(os.getenv('SLOT_WIDTH','16'))
slotH=9
D=(1,0,0)
def cyl(a,b,r,y=0,z=0): return cq.Solid.makeCylinder(r,b-a,(a,y,z),D)
def tube(a,b,r,i,y=0,z=0):return cyl(a,b,r,y,z).cut(cyl(a-1,b+1,i,y,z))
def box(a,b,y,h,z,w):return cq.Solid.makeBox(b-a,h,w,(a,y-h/2,z-w/2))
def Z(x,y,a,b,r):return cq.Solid.makeCylinder(r,b-a,(x,y,a))
def Y(x,z,a,b,r):return cq.Solid.makeCylinder(r,b-a,(x,a,z),(0,1,0))
def rot(s,t):return s.rotate((0,0,0),D,t)
def slot(a,b,y):
    return cq.Workplane('YZ',origin=(a,y,0)).slot2D(slotW,slotH,90).extrude(b-a).val()
colors={}; P={}; A=cq.Assembly(name='Tip_A')
def add(name,s,mat='PETG',color='80b7c6'):
    s=s.clean()
    assert len(s.Solids())==1 and s.isValid(),(name,len(s.Solids()))
    s=s.Solids()[0]
    colors[name]=color
    P[name]=(s,mat)
    A.add(s,name=name,color=cq.Color(*[int(color[i:i+2],16)/255 for i in (0,2,4)]))
def hw(name,s,color='aab7c3'):add(name,s,'Reference',color)
gold='d79942'
dark='304257'
flex='ef8044'
# Tube and lip. Keep at least 1.2 mm in the neck.
body=tube(-52-rear,-17.2,13.75,12.5).fuse(tube(-17.2,-9,12.8,11.55))
crown=cq.Solid.makeCone(12.8,15,6.2,(-9,0,0),D).fuse(cyl(-2.8,-1.2,15))
body=body.fuse(crown.cut(cyl(-10,-4,11.55)).cut(slot(-5,0,0)).cut(cyl(-2.6,0,13.15)))
body=body.fuse(cyl(-52-rear,-50.5-rear,13).cut(slot(-53-rear,-49-rear,4.5)))
hw('TX_26x17',tube(-2.6,-1.2,13,8.5),gold)
# Motor cradle, carrier webs, axle bores
body=body.fuse(box(-49-rear,-31-(10 if supplier else 0),-11.8,1.8,0,11).intersect(cyl(-52-rear,-17.2,13.75)))
for sign in [-1,1]:
    web=box(-28.4,-20.6,0,26,6.55*sign,2.6).intersect(cyl(-30,-19,13.6))
    for y in [-4,4]:web=web.cut(Z(-24.5,y,-10,10,2.525))
    body=body.fuse(web)
if supplier:
    hw('3042_conservative',box(-65.2,-39.2,-5.8,10,0,12),dark)
    hw('3042_shaft_keepout',cyl(-39.2,-29.2,1.5,-5.8))
else:
    hw('N20_case_only',box(-50.2,-29.2,-5.8,10,0,12),dark)
for i,y in enumerate([-4,4]):
    hw('Shaft'+str(i),Z(-24.5,y,-8,8.95,1))
    hw('Sleeved_roller'+str(i),Z(-24.5,y,-5.1,5.1,4).cut(Z(-24.5,y,-6,6,1)),dark)
    for j,z in enumerate([-7.8,5.3]):
        hw(f'Nip_MR52_{i}{j}',Z(-24.5,y,z,z+2.5,2.5).cut(Z(-24.5,y,-10,10,1)))
    hw('Gear_pitch_only'+str(i),Z(-24.5,y,7.9,8.95,4).cut(Z(-24.5,y,7,10,1)),gold)
# split longitudinally for assembly
for i,v in enumerate([-1,1]):add('Cartridge_'+str(i),body.intersect(box(-54-rear,1,0,40,10*v,20)))
# continuous collar with reinforced roller pockets
shell=tube(-20,0.5,R,16.25).fuse(cyl(.5,4,R).cut(cyl(0,1.9,13.15)))
hw('RX_26x17',tube(.5,1.9,13,8.5),gold)
for i,t in enumerate([45,135,225,315]):
    cheek=box(-16.9,-10.1,16.55,5,0,6.4).intersect(cyl(-20,0,R))
    pocket=box(-16.2,-10.8,16,7,0,2.8)
    shell=shell.fuse(rot(cheek,t)).cut(rot(pocket,t)).cut(rot(Z(-13.5,pinR,-4,4,1),t))
    hw(f'Lock_MR52_{i}',rot(Z(-13.5,pinR,-1.25,1.25,2.5).cut(Z(-13.5,pinR,-2,2,1)),t))
    hw(f'Dowel_{i}',rot(Z(-13.5,pinR,-2.9,2.9,1),t),dark)
for z in [-boltZ,boltZ]:
    shell=shell.fuse(box(-16.8,-10.2,0,11,z,6).intersect(tube(-17,-10,R,13.95)))
    shell=shell.fuse(box(-.15,4,0,11,z,6).intersect(tube(-1,5,R,13.95)))
    for x in [-13.5,2.0]:
        shell=shell.cut(Y(x,z,-4.2,.01,1.6)).cut(Y(x,z,-.1,4.1,1.1)).cut(Y(x,z,4,20,2.05))
        hw(f'Clamp_{x}_{z}',Y(x,z,-4,4,1).fuse(Y(x,z,4,5.3,1.9)),dark)
        hw(f'Insert_{x}_{z}',Y(x,z,-4,0,1.6).cut(Y(x,z,-5,1,1)),gold)
angles=[30,120,210,300]
def holes(s,a,b,r,rad,ang):
    for t in ang:s=s.cut(rot(cyl(a,b,r,rad),t))
    return s
shell=holes(shell,1.95,5,1,14.3,angles)
for i,v in enumerate([-1,1]):add('Collar_'+str(i),shell.intersect(box(-21,5,10*v,20,0,40)),color='427994')
# Outer electronics and supported winches
flange=holes(tube(4,6,R,9),3,7,1.1,14.3,angles)
case=tube(6,43.95+front,R,17.4)
for t in angles:
    hw('Flange_M2_'+str(t),rot(cyl(2,6,1,14.3).fuse(cyl(6,7.3,1.9,14.3)),t),dark)
    flange=flange.fuse(rot(tube(6,7.5,1.9,.85,10),t))
add('Base_flange',flange.fuse(case),color='427994')
hw('PCB',holes(tube(7.5,8.5,16,4),7,9,1.1,10,angles),'288666')
mot=[0,120,240]
add('Bulkhead',holes(tube(13,15,17.4,4),12,16,3.075,11,mot))
plate=holes(tube(40.8+front,43.95+front,17.4,5),40+front,45+front,1.05,11,mot)
add('Bearing_plate',holes(plate,40+front,45+front,.65,14.5,mot))
for i,t in enumerate(mot):
    hw('Planetary_'+str(i),rot(cyl(12,34+front,3,11),t),dark)
    hw('Winch_axle_'+str(i),rot(cyl(34+front,43.95+front,1,11),t))
    hw('Drum_'+str(i),rot(tube(34.5+front,40.3+front,2,1,11),t),gold)
# 30 mm compliant segment, tendon channels
sp=tube(43.95+front,73.95+front,6.5,4)
for n in range(6):
    x=43.95+front+n*5
    sp=sp.fuse(cq.Solid.makeCone(16.8,18.85,2.5,(x,0,0),D).fuse(cq.Solid.makeCone(18.85,16.8,2.5,(x+2.5,0,0),D)).cut(cyl(x-1,x+6,15.9)))
    sp=sp.fuse(holes(tube(x+2,x+3,17,5),x,x+5,.65,14.5,mot))
add('Spine',sp,'LW-PEBA',flex)
nose=cq.Solid.makeSphere(R,(73.95+front,0,0),D,0,90).cut(cyl(73+front,77+front,12))
nose=nose.cut(cq.Solid.makeSphere(17,(73.95+front,0,0),D,0,90).intersect(box(73+front,84+front,0,40,0,40))).fuse(box(77+front,85+front,0,16.8,0,16.8))
for t in mot:nose=nose.fuse(rot(cyl(73.95+front,81+front,2.75,14.5),t))
nose=holes(nose,73+front,81+front,.65,14.5,mot).cut(box(77+front,96+front,0,14.4,0,14.4))
for i,t in enumerate([0,90,180,270]):
    nose=nose.cut(rot(cyl(84+front,95+front,1.65,10),t))
    hw('Lamp_'+str(i),rot(cyl(84+front,88+front,1.5,10),t),'ffdc78')
add('Dome',nose,color='427994')
hw('Camera',box(77+front,85+front,0,14,0,14).fuse(cyl(85+front,91.8+front,5)),dark)
# Validation and exports
# Cylinder containment includes the screw heads, not just the shell.
gauge=cyl(-53-rear,94+front,R)
for name,(shape,_) in P.items():
    if shape.cut(gauge).Volume()>1e-5: raise ValueError('Outside envelope '+name)
assert abs(pinR-2.5-12.8-1)<1e-6 and abs(15-pinR+2.5-1.2)<1e-6
for k in ['Cartridge_0','Cartridge_1','Collar_0','Collar_1']:
    assert P[k][0].Volume()>100
for label,base,offset in [('back',-51.25-rear,4.5),('front',-3.3,0)]:
    probe=slot(base-.1,base+.1,offset)
    for half in ['Cartridge_0','Cartridge_1']:
        assert P[half][0].intersect(probe).Volume()<1e-5,label
print(len(P),'parts',flush=True)
with open(out/'bom.csv','w') as f:
    w=csv.writer(f);w.writerow(['Instance','Material or status','Volume mm3'])
    for k,(s,m) in P.items():
        w.writerow([k,m,round(s.Volume(),2)])
        if m!='Reference':
            path=str(out/'STL'/(k+'.stl'))
            s.exportStl(path,.025,.1,relative=False)
            mesh=trimesh.load(path)
            assert mesh.is_volume and mesh.body_count==1,k
A.export(str(out/'Tip.step'))
problems=[]
for (a,(s,_)),(b,(q,_)) in combinations(P.items(),2):
    bs,bq=s.BoundingBox(),q.BoundingBox()
    if any(getattr(bs,c+'max')<=getattr(bq,c+'min')+1e-6 or getattr(bq,c+'max')<=getattr(bs,c+'min')+1e-6 for c in 'xyz'):continue
    v=s.intersect(q).Volume()
    if v>1e-5: problems.append((a,b,round(v,5)))
print(problems,flush=True)
area=slotH*(slotW-slotH)+pi*(slotH/2)**2
assert area>=120 and slotW<17
assert len(cq.importers.importStep(str(out/'Tip.step')).solids().vals())==len(P)
with open(out/'checks.txt','w') as f:
    print(f'Containment passed: diameter 38.1 mm, design length {145+rear+front} mm. Slot probes clear.\n{len(P)} valid single solids. STEP reimport count verified. STL volumes closed and oriented.\nSlot area {area:.2f} mm2\nNominal lock gap {pinR-2.5-12.8:.2f} mm and overlap {15-pinR+2.5:.2f} mm\nStatic overlapping pairs above 0.00001 mm3: {problems}',file=f)
assert not problems
