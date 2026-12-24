"""Rev B fit study. Dimensions in mm. Run from project root."""
import cadquery as cq, trimesh, csv, os
from math import pi,cos,sin,radians
from pathlib import Path
from itertools import combinations
from math import sqrt,tan,atan,acos
out=Path(os.getenv('OUT','RevB'))
(out/'STL').mkdir(parents=True,exist_ok=True)
R=19.05
pinR=15.3
groove=11.8
lip=14.3
front=0
D=(1,0,0)
def cyl(a,b,r,y=0,z=0): return cq.Solid.makeCylinder(r,b-a,(a,y,z),D)
def tube(a,b,r,i,y=0,z=0):return cyl(a,b,r,y,z).cut(cyl(a-1,b+1,i,y,z))
def box(a,b,y,h,z,w):return cq.Solid.makeBox(b-a,h,w,(a,y-h/2,z-w/2))
def Z(x,y,a,b,r):return cq.Solid.makeCylinder(r,b-a,(x,y,a))
def Y(x,z,a,b,r):return cq.Solid.makeCylinder(r,b-a,(x,a,z),(0,1,0))
def rot(s,t):return s.rotate((0,0,0),D,t)
colors={}; P={}; A=cq.Assembly(name='Tip_B')
def add(name,s,mat='PETG',color='80b7c6'):
    print(name,flush=True)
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
def turn(w):
    return w.close().revolve(360,(0,0),(1,0)).val()
def pattern(s,a,b,r,rad,ang):
    for t in ang:s=s.cut(rot(cyl(a,b,r,rad),t))
    return s
holes=pattern
def oval(stations):
    sections=[cq.Workplane('YZ',origin=(x,y,0)).ellipse(h,w).val() for x,y,h,w in stations]
    return cq.Solid.makeLoft(sections)
def round_hole(xstart,xend,r,rad):
    # Revolved quarter circles form the fairlead entrances.
    return turn(cq.Workplane('XY').moveTo(xstart-.5,0).lineTo(xstart-.5,r+rad)
        .lineTo(xstart,r+rad).threePointArc((xstart+rad*(1-1/sqrt(2)),r+rad*(1-1/sqrt(2))),(xstart+rad,r))
        .lineTo(xend-rad,r).threePointArc((xend-rad*(1-1/sqrt(2)),r+rad*(1-1/sqrt(2))),(xend,r+rad)).lineTo(xend+.5,r+rad).lineTo(xend+.5,0))
# Protected TX: remove cap axially before separating the cartridge.
face=turn(cq.Workplane('XY').moveTo(-3.3,6.2).lineTo(-3.2,6.2)
    .threePointArc((-1.78578644,6.78578644),(-1.2,8.2)).lineTo(-1.2,lip).lineTo(-3.3,lip))
face=face.cut(tube(-3.4,-1.7,9.12,7.85))
add('TX_lip_R2',face)
hw('TX_18x15p8',tube(-3.1,-1.7,9,7.9),gold)
hw('RX_18x15p8',tube(1,2.4,9,7.9),gold)
add('RX_cover',cyl(.5,1,9.17),color='427994')
# The groove neck uses a 10.5 mm internal radius. Local guide lofts
# constrain the tail near the nip without filling the housing.
body=tube(-52,-17.9,13.75,12.5).fuse(tube(-19.1,-17.9,13.0,10.5)).fuse(tube(-17.9,-9,groove,10.5))
body=body.fuse(cq.Solid.makeCone(groove,lip,5.7,(-9,0,0),D).cut(cyl(-10,-3,10.5)))
body=body.fuse(tube(-3.95,-3.3,11,6.2))
lead=[(-20.4,0,1.85,4.85),(-19,0,2.10,4.95),(-14,0,4.3,5.65),(-8,0,5.75,6.05),(-4,0,6.2,6.2)]
def skin(stations,d):
    return oval([(x,y,h+d,w+d) for x,y,h,w in stations]).cut(oval(stations))
body=body.fuse(skin(lead,1).fuse(tube(-4.15,-3.9,8,6.23)))
# Rising guide over the drive, supported by the rear aperture.
route=[(-51,4,4.05,7.5),(-46,4,3.65,6.8),(-39,3.6,3.25,6),(-34,2.65,2.5,5.4),(-30,1.1,1.5,4.95),(-28.65,.55,1.15,4.8)]
inner=oval([(-52.1,4,4.6,8),(-51.55,4,4.18,7.65)]+route)
outer=oval([(x,y,h+.85,w+.85) for x,y,h,w in route])
back=cyl(-52,-51,13).fuse(outer).cut(inner)
body=body.fuse(back)
body=body.fuse(box(-49,-36,-11.65,1.5,0,11).intersect(cyl(-52,-17.2,13.75)))
for sign in [-1,1]:
    web=box(-28.4,-20.6,0,26,6.55*sign,2.6).intersect(cyl(-30,-19,13.6))
    for y in [-4,4]:web=web.cut(Z(-24.5,y,-10,10,2.525))
    body=body.fuse(web)
for i,v in enumerate([-1,1]):add('Cartridge_'+str(i),body.intersect(box(-54,1,0,40,10*v,20)))
# Custom right-angle reducer envelope, plus Z output and external spur train
hw('N20_motor',box(-50.4,-35.4,-5.85,10,0,12),dark)
hw('Worm_reducer_envelope',box(-35.4,-29.0,-5.65,8.5,0,11.8),'566376')
def shaft(x,y,z0,z1,r):
    # Flats begin beyond the bearing journal; verify actual supplier dimensions.
    shoulder=.85 if r>1 else .75
    return Z(x,y,z0,z1,r).cut(box(x-2,x+2,y+shoulder+1,2,8.93,2.12))
hw('Z_output',shaft(-32.5,-4,5.9,8.95,1.25))
# Profile-sampled 20 degree involute. Add backlash by thinning both teeth.
from meshcheck import tooth_outline,check
def spur(x,y,phase,bore):
    points=tooth_outline(x,y,phase)
    return cq.Workplane('XY',origin=(0,0,7.9)).polyline(points).close().extrude(1.05).val().cut(shaft(x,y,7.88,10,bore))
hw('Pinion_M05_16T',spur(-32.5,-4,11.25,1.25),gold)
for i,y in enumerate([-4,4]):
    hw('Shaft'+str(i),shaft(-24.5,y,-8,8.95,1))
    add('Roller_core_'+str(i),Z(-24.5,y,-5.1,5.1,2.8).cut(Z(-24.5,y,-6,6,1)))
    hw('Silicone_sleeve_'+str(i),Z(-24.5,y,-5.1,5.1,4).cut(Z(-24.5,y,-6,6,2.8)),dark)
    for j,z in enumerate([-7.8,5.3]):
        hw(f'Nip_MR52_{i}{j}',Z(-24.5,y,z,z+2.5,2.5).cut(Z(-24.5,y,-10,10,1)))
    hw('Roller_M05_16T_'+str(i),spur(-24.5,y,i*11.25,1),gold)
# Collar: captive C ring with axial shoulders and a front axial screw pair per half.
shell=tube(-20,.5,R,16.25).fuse(cyl(.5,4,R).cut(cyl(0,2.45,9.2)))
shell=shell.cut(tube(-19.55,-17.75,21,17.95))
ring=tube(-19.45,-17.85,19,18.02).cut(box(-21,-16,19,5,0,2.5))
hw('External_C_ring',ring,'717e89')
angles=[30,120,210,300]
shell=holes(shell,1.9,5,1,14.3,angles)
# Internal slots for loading preassembled pins from the bore. The shoulders
# trap the dowel ends under outward rolling loads. Retention fit to be tested.
for i,t in enumerate([45,135,225,315]):
    pad=box(-16.75,-10.25,15.1,4.0,0,7.2)
    clearance=box(-16.2,-10.8,15.3,5.35,0,2.80)
    pin=Z(-13.5,pinR,-3.15,3.15,1)
    channel=box(-14.5,-12.5,14.05,2.5,0,6.3)
    shell=shell.fuse(rot(pad,t)).cut(rot(clearance,t)).cut(rot(pin.fuse(channel),t))
    hw(f'Lock_MR52_{i}',rot(Z(-13.5,pinR,-1.25,1.25,2.5).cut(Z(-13.5,pinR,-2,2,1)),t))
    for j,side in enumerate([-1,1]):
        keeper=box(-14.45,-12.55,13.7,1.18,side*2.23,1.5)
        add(f'Pin_keeper_{i}_{j}',rot(keeper,t),color='50a3a9')
    hw(f'Dowel_{i}',rot(Z(-13.5,pinR,-2.9,2.9,1),t),dark)
lo=shell.intersect(box(-21,5,-10,20,0,40))
hi=shell.intersect(box(-21,5,10,20,0,40))
for z in [-17.55,17.55]:
    lo=lo.fuse(box(-16.9,2.7,.45,1.1,z,1.0))
    hi=hi.cut(box(-17.05,2.85,.5,1.3,z,1.3))
add('Collar_lower',lo,color='427994')
add('Collar_upper',hi,color='427994')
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
for t in mot:
    guide=round_hole(40.8,43.95,.7,.7)
    plate=plate.cut(rot(guide.translate((0,14.5,0)),t))
add('Bearing_plate',plate)
for i,t in enumerate(mot):
    hw('Planetary_'+str(i),rot(cyl(12,34+front,3,11),t),dark)
    hw('Winch_axle_'+str(i),rot(cyl(34+front,43.95+front,1,11),t))
    hw('Drum_'+str(i),rot(tube(34.5+front,40.3+front,2,1,11),t),gold)
    # Unloaded cable centreline, tangent to the wound drum at departure.
    rr=2.22
    dy=rr**2/3.5
    dz=sqrt(rr**2-dy**2)
    points=[(38,11+dy,dz),(40.8,14.5,0),(80.5,14.5,0)]
    line=cq.Wire.makePolygon(points)
    norm=cq.Vector(*points[1])-cq.Vector(*points[0])
    cable=cq.Workplane(cq.Plane(origin=points[0],normal=norm)).circle(.21).sweep(line,transition='right').val()
    hw('Tendon_'+str(i),rot(cable,t),'ffcc57')
# Three 10 mm folds. Radial offset compensates for slant to give 1 mm normal thickness.
valley=float(os.getenv('VALLEY','9.95')); crest=17.55
slope=(crest-valley)/5; offset=sqrt(1+slope**2)
profile=[(43.95+5*i,crest if i%2 else valley) for i in range(7)]
sp=turn(cq.Workplane('XY').polyline(profile+[(x,r-offset) for x,r in reversed(profile)]))
sp=sp.fuse(tube(73,73.95,17.6,8.8))
# Guide eyelets bridge into the inner flank of each crest.
for t in mot:
    for x in (48.95,58.95,68.95):
        boss=cyl(x-.9,x+.9,1.62,14.5)
        sp=sp.fuse(rot(boss,t))
    sp=sp.cut(rot(cyl(43,75,.75,14.5),t))
add('Bellows',sp,'LW-PEBA',flex)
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
gauge=cyl(-52.1,93.1,R)
for name,(shape,_) in P.items():
    if shape.cut(gauge).Volume()>1e-5: raise ValueError('Outside envelope '+name)
# Physical radial keepout over groove and crown. Check collar only.
gap=pinR-2.5-groove
lock=lip-pinR+2.5
cover=R-sqrt(17.975**2+1.4**2)
assert abs(gap-1)<1e-6 and abs(lock-1.5)<1e-6 and cover>1
for name,(shape,_) in P.items():
    if name.startswith(('Collar','Pin_keeper','Lock_MR','Dowel')):
        assert shape.intersect(cyl(-17.89,-9,12.8)).Volume()<1e-5,name
        assert shape.intersect(cyl(-9,-1.2,15.3)).Volume()<1e-5,name
for t in mot:
    probe=rot(cyl(40.8,80.9,.62,14.5),t)
    for k in ['Bearing_plate','Bellows','Dome']:
        assert probe.intersect(P[k][0]).Volume()<1e-5,(t,k)
# Unloaded straight position checks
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
assert not problems
step=cq.importers.importStep(str(out/'Tip.step')).solids().vals()
assert len(step)==len(P) and all(s.isValid() for s in step)
# Necessary geometric screens for 60 degrees at constant curvature
theta=pi/3
compressed=(30-crest*theta)/3
required=(30+crest*theta)/3
flat=10*offset
stack=2*offset/slope
assert compressed>stack and required<flat
from folds import evaluate
fold_result=evaluate(valley,crest,out)
mesh_result=check()
with open(out/'checks.txt','w') as f:
    print(f"""Rev B straight, nominal, mm
{len(P)} solids within diameter 38.10 and axial design envelope 145.0
{len(step)} valid solids after STEP import. Each custom STL is a single oriented volume.
Static intersections above 1e-5 mm^3: {problems}
{mesh_result}
{fold_result}
Minimum bearing radial gap {gap:.3f}. Hook {lock:.3f}. Enclosed bearing pocket minimum cover {cover:.3f}.
Groove and crown keep-out probes passed. Three diameter 1.24 tendon probes clear through plate, bellows and nose.
TX entrance R2, bore 12.4, area {pi*6.2**2:.2f} mm^2 before funnel.
60 deg geometric screen only, no mechanical load or contact simulation
Inside pitch {compressed:.3f} versus nominal two-wall axial stack {stack:.3f}
Outside pitch {required:.3f} versus unfolded flank length {flat:.3f}
Tendon draw at R14.5 = {14.5*theta:.3f}
""",file=f)
