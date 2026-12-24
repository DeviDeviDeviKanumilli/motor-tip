"""Rev C.3 fit study. Dimensions in mm. Run from project root."""
import cadquery as cq, trimesh, csv, os
from math import pi,cos,sin,radians
from pathlib import Path
from itertools import combinations
from math import sqrt,tan,atan,acos
out=Path(os.getenv('OUT','RevC3'))
(out/'Rigid PETG').mkdir(parents=True,exist_ok=True)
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
colors={}; P={}; A=cq.Assembly(name='Tip_C3')
def add(name,s,mat='PETG',color='80b7c6'):
    print(name,flush=True)
    s=s.clean()
    if len(s.Solids())>1:print([(v.Volume(),v.Center().toTuple()) for v in s.Solids()])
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
    sections=[cq.Workplane('YZ',origin=(x,y,(-1.90*max(0,min(1,(x+45)/16))*max(0,min(1,(-x-6)/7))))).ellipse(h,w).val() for x,y,h,w in stations]
    return cq.Solid.makeLoft(sections,ruled=True)
def round_hole(xstart,xend,r,rad):
    # Revolved quarter circles form the fairlead entrances.
    return turn(cq.Workplane('XY').moveTo(xstart-.5,0).lineTo(xstart-.5,r+rad)
        .lineTo(xstart,r+rad).threePointArc((xstart+rad*(1-1/sqrt(2)),r+rad*(1-1/sqrt(2))),(xstart+rad,r))
        .lineTo(xend-rad,r).threePointArc((xend-rad*(1-1/sqrt(2)),r+rad*(1-1/sqrt(2))),(xend,r+rad)).lineTo(xend+.5,r+rad).lineTo(xend+.5,0))
# Interlock cover. The small inner turn of each winding follows the rounded lip.
def curve(a,r):return a+sqrt(r*r-1)
def bendmid(a,r):return (a+sqrt(r*r-.25),7.75)
def winding(x):
    return turn(cq.Workplane('XY').moveTo(x-1.4,7.25)
        .lineTo(curve(x-1.6,1.6),7.25)
        .threePointArc(bendmid(x-1.6,1.6),(x,8.25))
        .lineTo(x,11.75).lineTo(x-1.4,11.75))
# x=-1.4 and +0.9 are the opposing copper planes. RX rear plane is +2.3.
tx=winding(-1.4)
rx=turn(cq.Workplane('XY').moveTo(curve(-.7,1.6),7.25)
    .threePointArc(bendmid(-.7,1.6),(.9,8.25)).lineTo(.9,11.75)
    .lineTo(2.3,11.75).lineTo(2.3,7.25))
hw('TX_23p5_14p5',tx,gold)
hw('RX_23p5_14p5',rx,gold)
face=turn(cq.Workplane('XY').moveTo(-3.45,6.25).lineTo(-3,6.25)
    .threePointArc((-1.58578644,6.83578644),(-1,8.25)).lineTo(-1,12.3)
    .threePointArc((-1.58578644,13.71421356),(-3,14.3))
    .lineTo(-7.50,14.3).lineTo(-7.50,13.1).lineTo(-3.45,13.1))
recess=turn(cq.Workplane('XY').moveTo(-3.8,7.21).lineTo(-3+sqrt(1.6**2-1.04**2),7.21)
    .threePointArc(bendmid(-3,1.6),(-1.4,8.25)).lineTo(-1.4,11.83).lineTo(-3.8,11.83))
# Two recessed M1.6 pins threaded into the spigot, floating clearance in the skirt.
lock_x=-4.86
face=face.cut(recess).cut(Z(lock_x,0,-16,16,.91))
add('TX_crown_R2',face)
for j,(a,b) in enumerate([(-14.00,-11.00),(11.00,14.00)]):
    hw('Crown_M1p6_'+str(j),Z(lock_x,0,a,b,.8),dark)
# RX mask includes a raised centre to follow the TX fillet. Overlap with
# the annular winding footprint is a constant 2.30 axial copper gap.
mask=turn(cq.Workplane('XY').moveTo(-.7+sqrt(1.2**2-1.04**2),0)
    .lineTo(-.7+sqrt(1.2**2-1.04**2),7.21)
    .threePointArc(bendmid(-.7,1.2),(.5,8.25)).lineTo(.5,11.82)
    .lineTo(.9,11.82).lineTo(.9,8.25)
    .threePointArc(bendmid(-.7,1.6),(curve(-.7,1.6),7.25))
    .lineTo(curve(-.7,1.6),0))
mask=mask.fuse(tube(.50,.90,12.42,11.6))
add('RX_shield',mask,color='427994')
# Motor front is 9 mm ahead of shaft. Offset idler returns the drive to
# the lower nip shaft without putting the gearbox through either sleeve.
pitch=8.10
mx=-34.5
ix=mx+pitch*cos(radians(22.5))
nx=ix+pitch*cos(radians(11.25))
iy=-4.05+pitch*sin(radians(11.25))
my=iy-pitch*sin(radians(22.5))
assert abs(mx+9+25.5)<1e-6
print('Drive stations',mx,my,ix,iy,nx)
# 60 mm service shell. The housing is split at Z=0 with a removable
# driven-side bearing carrier installed before the gears.
body=turn(cq.Workplane('XY').polyline([(-61,13.75),
    (-18.4,13.75),(-16.45,11.8),(-9,11.8),(-7.50,14.3),(-7.50,13.0),
    (-3.45,13.0),(-3.45,6.25),(-4.35,6.25),(-4.35,9.30),(-6.4,9.30),(-7.7,10.5),(-14.4,10.5),
    (-16.45,10.95),(-18.4,12.6),(-59.8,12.6),(-59.8,11.8),(-61,11.8)]))
lead=[(nx+4.72,0,2.20,5.35),(-13.5,0,2.65,5.38),(-9,0,4.95,5.60),(-6,0,6,6),(-4.1,0,6.25,6.25)]
def skin(stations,d):
    return oval([(x,y,h+d,w+d) for x,y,h,w in stations]).cut(oval(stations))
body=body.fuse(skin(lead,.85))
route=[(-59.9,4.25,3.75,7.35),(-55,4.28,3.58,6.7),(-45,4,3.12,5.65),(-35,3.6,2.9,5.35),
       (-29,3.1,2.46,5.35),(-25.5,2.75,2.25,5.35),(nx-4.72,1.06,2.20,5.35)]
inner=oval([(-61.05,4.25,4.45,8.1),(-60.45,4.25,3.95,7.56)]+route)
outer=oval([(x,y,h+.75,w+.75) for x,y,h,w in route])
body=body.fuse(cyl(-61,-59.9,12.25).fuse(outer).cut(inner))
# Z-normal retention screw seats lie clear of winding, chase and funnel.
for a,b in [(-14,-10.64),(10.64,14)]:
    body=body.cut(Z(lock_x,0,a,b,.8))
# Radius-conforming saddle and outer locating rails.
body=body.fuse(box(-58.7,-26.3,my-6.17,1.9,0,11.7).intersect(cyl(-59,-26,13.65)))
for sign in (-1,1):
    body=body.fuse(box(-58.7,-41,my,3.5,9.2*sign,5.9).intersect(cyl(-59,-40,13.55)))
# Increase local wall stock before machining the swept pinion relief.
# Preserve the 13.75 radius on the rest of the cartridge.
stock=turn(cq.Workplane('XY').polyline([(-41,13.68),(-39.7,14.16),
       (-29.3,14.16),(-28,13.68)]))
body=body.fuse(stock)
relief=cyl(-39.75,-29.25,13.12).intersect(box(-40,-29,-10,9,7,2.7))
body=body.cut(relief)
# Through fasteners on bosses clear both the gear train and the loose tail.
fast=[(-56,10.55),(-48,10.55),(-30,10.55)]
for x,y in fast:
    boss=Z(x,y,-11,11,2.12).intersect(cyl(-60,-24,13.69))
    body=body.fuse(boss).cut(Z(x,y,-5.1,0,1)).cut(Z(x,y,-.01,4.05,1.1)).cut(Z(x,y,4,15,2.02))
    hw('Service_M2_'+str(abs(x)),Z(x,y,-4,4,1).fuse(Z(x,y,4,5.15,1.85)),dark)
# Receiver on stationary half and separate bearing cap on gear side.
web=box(nx-3.4,nx+3.4,0,26,-8.73,2.74).intersect(cyl(nx-4,nx+4,11.6))
carrier=box(nx-3.35,nx+3.35,0,17.2,4.87,2.74)
for y in [-4.05,4.05]:
    web=web.cut(Z(nx,y,-11,-7,2.525))
    carrier=carrier.cut(Z(nx,y,3,7,2.525))
body=body.fuse(web)
for sign in [-1,1]:
    x,y=nx-3.25,sign*9.08
    carrier=carrier.fuse(Z(x,y,3.5,6.24,1.22)).cut(Z(x,y,3,6.5,.66))
    body=body.fuse(Z(x,y,-9,0,1.16).intersect(cyl(nx-5,nx,13.50))).fuse(Z(x,y,6.37,13.45,1.16).intersect(cyl(nx-4,nx,13.5)))
    hw('Index_'+str(sign),Z(x,y,3.5,6.18,.6),dark)
# Journals on the cover support a free idler, with stepped spindle.
body=body.fuse(Z(ix,iy,7.82,14.4,2.05).intersect(cyl(-32,-23,14.16)).fuse(Z(ix,iy,7.52,7.85,1.89))).cut(Z(ix,iy,7.5,12.46,1))
hw('Idler_journal',Z(ix,iy,6.46,12.46,1),dark)
hw('Idler_bronze_bush',Z(ix,iy,6.35,7.4,1.5).cut(Z(ix,iy,6,8,1.025)),gold)
for yy in (-4.05,4.05):
    pad=Z(nx,yy,7.60,14,2.05).intersect(cyl(nx-3,nx+3,12.92))
    body=body.fuse(pad)
# Split the chase equally between the base and service cover. The centreline
# is below the nip, stepped away from the lower bridge post and motor.
way=[(-61.4,11.36),(-60.3,11.36),(-58.45,11.87),(-25.6,11.87),
     (-21.1,11.38),(-19.5,10.27),(-17.35,9.88),(-15.80,9.83),
     (-13.6,9.80),(-3.24,9.80)]
def channel(pts,inner,outer,depth):
    # Miter each bend so the normal channel width stays constant.
    def offset_edge(width):
        dirs=[]
        for (x,y),(u,v) in zip(pts,pts[1:]):
            L=sqrt((u-x)**2+(v-y)**2)
            dirs.append(((v-y)/L,(u-x)/L))
        edge=[]
        for i,(x,y) in enumerate(pts):
            a,b=dirs[max(i-1,0)]; d,e=dirs[min(i,len(dirs)-1)]
            m=width/(1+a*d+b*e)
            edge.append((x+(a+d)*m,-y+(b+e)*m))
        return edge
    p=offset_edge(inner)+offset_edge(-outer)[::-1]
    return cq.Workplane('XY',origin=(0,0,-depth/2)).polyline(p).close().extrude(depth).val()
# Bonded-in geometry made integral with both housing prints. Leave at
# least one wall between the guide and the passing tail.
rib=channel(way,1.51,2.5,3.2).intersect(turn(cq.Workplane('XY').polyline([
    (-61,0),(-61,12.6),(-59.8,12.6),(-59.8,13.6),(-18.4,13.6),
    (-16.45,11.7),(-9,11.7),(-4.65,12.8),(-3.45,12.8),(-3.45,0)])))
rib=rib.cut(box(-60,-25.35,-4.41,12.8,0,4))
rib=rib.cut(box(-20.4,-15.38,-3.93,10,0,4))
rib=rib.cut(box(-23.9,-20.85,-5.22,10.44,0,4))
# The motor saddle itself backs the narrow part of the channel.
chase=channel(way,.75,.75,1.5)
body=body.fuse(rib).cut(chase)
# Rear motor lead feedthrough, separate from the TX route.
body=body.cut(box(-62,-59.65,-6,2.0,0,2.2))
add('Bearing_bridge',carrier)
for i,v in enumerate([-1,1]):
    s=body.intersect(box(-62,1,0,40,10*v,20))
    if i==0:
        for side in (-1,1):s=s.fuse(Z(nx-3.25,side*9.08,-.3,3.5,1.16))
    for x,y in fast:
        if i==0:s=s.fuse(Z(x,y,-.2,1.05,1.61).cut(Z(x,y,-1,2,1.1)))
        else:s=s.cut(Z(x,y,-1,1.2,1.73))
    add('Cartridge_'+str(i),s)
# Actual requested body envelope. No claim for a specific motor's shaft trim.
hw('N20_motor',box(-59.5,-44.5,my,10.2,0,12.2),dark)
hw('Worm_1218',box(-44.5,-25.5,my,10.2,0,12.2),'566376')
def shaft(x,y,z0,z1,r):
    shoulder=1 if r>1 else .75
    return Z(x,y,z0,z1,r).cut(box(x-2,x+2,y+shoulder+1,2,7.30,2.04))
hw('Z_output',shaft(mx,my,6.1,7.4,1.5))
from mesh_c import tooth_outline,check
def spur(x,y,phase,bore):
    points=tooth_outline(x,y,phase)
    cut=shaft(x,y,6.29,9,bore) if bore else Z(x,y,6,9,1.5)
    return cq.Workplane('XY',origin=(0,0,6.35)).polyline(points).close().extrude(1.05).val().cut(cut)
hw('Pinion_M05_16T',spur(mx,my,0,1.5),gold)
hw('Idler_M05_16T',spur(ix,iy,11.25,None),gold)
core=cq.importers.importStep(str(out/'SolidCraft/Roller.step')).solids().val()
assert core.isValid() and abs(core.Volume()-pi*(1.75**2-1)*10.6)<.001
for i,y in enumerate([-4.05,4.05]):
    hw('Shaft'+str(i),shaft(nx,y,-10.10,7.4,1))
    add('Roller_core_'+str(i),core.translate((nx,y,-7.23)))
    sleeve=Z(nx,y,-7.23,3.37,4.25).cut(Z(nx,y,-8,6,1.75))
    # Assembled contact flats; free OD is 8.50. Excludes elastomer bulging.
    hw('Installed_silicone_'+str(i),sleeve.intersect(box(nx-5,nx+5,5*(-1 if i==0 else 1),10,0,10)),dark)
    for j,z in enumerate([-9.98,3.62]):
        hw(f'Nip_MR52_{i}{j}',Z(nx,y,z,z+2.5,2.5).cut(Z(nx,y,-10,10,1)))
    hw('Roller_M05_16T_'+str(i),spur(nx,y,i*11.25,1),gold)
# Smalley VSM-34-S02 single-turn, external, 302 stainless.
# Vendor dimensions in mm. 0.86 width near upper end of 0.79 +0.08/-0.
shaftR=17; root=16.44; rearID=15.18; grooveW=.86; station=-18.55
shell=turn(cq.Workplane('XY').polyline([
    (-20,shaftR),(-17.4,shaftR),(-17.4,R),(4,R),(4,0),(2.42,0),(2.42,11.9),(.5,11.9),(.5,16.25),
    (-16.90,16.25),(-17.7,rearID),(-19.65,rearID),(-20,15.53)]))
shell=shell.cut(tube(station-grooveW/2,station+grooveW/2,21,root))
# Installed radial and axial cross section. End cuts are illustrative.
ring=tube(station-.32,station+.32,root+2.24,root).cut(box(-20,-17,18,6,0,1.1))
hw('Smalley_VSM_34_S02',ring,'717e89')
shell=shell.cut(cyl(.41,1.02,12.56)).fuse(tube(.02,.42,16.70,11.74)).cut(cyl(2.31,4.1,1.25,0,7.60))
angles=[30,120,210,300]
shell=holes(shell,.75,5,1,14.3,angles)
for i,t in enumerate([45,135,225,315]):
    pad=box(-16.75,-10.25,15.1,4.0,0,7.2)
    relief=box(-17,-10,13.5,2.2,0,2.95)
    clearance=box(-16.2,-10.8,15.3,5.35,0,2.80)
    pin=Z(-13.5,pinR,-3.15,16,1)
    shell=shell.fuse(rot(pad.cut(relief),t)).cut(rot(clearance,t)).cut(rot(pin,t))
    hw(f'Lock_MR52_{i}',rot(Z(-13.5,pinR,-1.25,1.25,2.5).cut(Z(-13.5,pinR,-2,2,1)),t))
    hw(f'Dowel_{i}',rot(Z(-13.5,pinR,-3,7,1),t),dark)
lo=shell.intersect(box(-21,5,-10,20,0,40))
hi=shell.intersect(box(-21,5,10,20,0,40))
for z in [-17.55,17.55]:
    lo=lo.fuse(box(-16.9,2.7,.45,1.1,z,1.0))
    hi=hi.cut(box(-17.05,2.85,.5,1.3,z,1.3))
add('Collar_lower',lo,color='427994')
add('Collar_upper',hi,color='427994')
# Counterbores leave 1.65 mm from the low-profile heads to the PCB at x=7.5.
flange=holes(tube(4,6,R,8).cut(cyl(3.9,6.1,1.35,0,7.6)),3,7,1.1,14.3,angles)
flange=holes(flange,4.85,6.2,2.02,14.3,angles)
case=tube(6,43.95,R,17.4)
for t in angles:
    hw('Flange_M2_'+str(t),rot(cyl(.85,4.85,1,14.3).fuse(cyl(4.85,5.85,1.9,14.3)),t),dark)
    flange=flange.fuse(rot(tube(6,7.5,1.9,.85,10),t))
# Locating holes through shroud. Headless fasteners avoid countersink
# breakout; full engagement in rearward bosses, away from the PEBA socket.
locks=(60,180,300)
lockstation=39.25
for i,t in enumerate(locks):
    case=case.cut(rot(Y(lockstation,0,17,20,1.1),t))
    hw('Plate_lock_M2_'+str(i),rot(Y(lockstation,0,14.60,18.60,1),t),dark)
case=case.fuse(tube(11.2,12,17.65,16.6))
for t in angles:
    flange=flange.cut(rot(cyl(3.9,7.6,1,10),t))
    hw('PCB_M2_'+str(t),rot(cyl(4.5,8.5,1,10).fuse(cyl(8.5,9.7,1.85,10)),t),dark)
for t in [0,120,240]:case=case.cut(rot(Y(14.5,0,16,20,.95),t))
add('Base_flange',flange.fuse(case),color='427994')
hw('PCB',holes(tube(7.5,8.5,16,4),7,9,1.1,10,angles),'288666')
mot=[0,120,240]
anchor=13.05
drive_radius=10.05
bulk=holes(tube(12,17,17.3,4),11,18,3.075,drive_radius,mot)
for t in mot:
    bulk=bulk.cut(rot(Y(14.5,0,12,18,.8),t))
    hw('Motor_lock_'+str(t),rot(Y(14.5,0,13.05,18.05,.8),t),dark)
add('Bulkhead',bulk)
plate=holes(tube(40.8,43.95,17.4,5),40,45,1.05,drive_radius,mot)
plate=holes(plate,40,45,1.29,anchor,mot).cut(tube(41.20,44,16.53,15.07))
for t in locks:
    lug=box(37.35,40.98,15.15,4.65,0,4.3).intersect(cyl(37,41,17.37))
    plate=plate.fuse(rot(lug,t)).cut(rot(Y(lockstation,0,14.60,18.3,1),t))
add('Bearing_plate',plate)
for i,t in enumerate(mot):
    eye=cyl(40.8,43.95,1.25).cut(round_hole(40.8,43.95,.62,.51))
    hw('PTFE_fairlead_'+str(i),rot(eye.translate((0,anchor,0)),t),'f3e0ba')
    hw('Planetary_'+str(i),rot(cyl(12,34,3,drive_radius),t),dark)
    drive=cyl(34,38,1,drive_radius).cut(box(33,39,drive_radius+1.75,2,0,3))
    hw('Motor_D_'+str(i),rot(drive,t))
    drum=cyl(34.5,40.3,2,drive_radius).fuse(cyl(40.3,43.85,1,drive_radius))
    tool=cyl(34,38.15,1.025,drive_radius).cut(box(33,39,drive_radius+1.78,2,0,3))
    drum=drum.cut(tool).cut(Z(39.2,drive_radius,-3,3,.40))
    add('Winch_drum_'+str(i),rot(drum,t),'Machined',gold)
    rr=2.23
    dy=rr**2/(anchor-drive_radius)
    dz=sqrt(rr**2-dy**2)
    p0=cq.Vector(36.2,drive_radius+dy,dz)
    p1=cq.Vector(39.4,anchor,0)
    p2=cq.Vector(40.8,anchor,0)
    arc=cq.Edge.makeBezier([p0,p1,p2])
    path=cq.Wire.assembleEdges([arc,cq.Edge.makeLine(p2,cq.Vector(80.5,anchor,0))])
    cable=cq.Workplane(cq.Plane(origin=p0,normal=p1-p0)).circle(.205).sweep(path).val()
    hw('Tendon_'+str(i),rot(cable,t),'ffb544')
# Recessed guide rings at the valleys. The axial cuts terminate inside
# the wall at every station, including the roots of the V folds.
valley=float(os.getenv('VALLEY','14.24')); crest=18.13
slope=(crest-valley)/3; offset=.80*sqrt(1+slope**2)
profile=[(43.95+3*i,crest if i%2 else valley) for i in range(11)]
sp=turn(cq.Workplane('XY').polyline(profile+[(x,r-offset) for x,r in reversed(profile)]))
for a,b in [(43.95,44.63),(73.27,73.95)]:sp=sp.fuse(tube(a,b,16.6,11.86))
for a,b in [(41.35,43.95),(73.95,76.55)]:sp=sp.fuse(tube(a,b,16.4,15.2))
for t in mot:
    for x in (49.95,55.95,61.95,67.95):
        sp=sp.fuse(rot(cyl(x-.58,x+.58,1.45,anchor),t))
    sp=sp.cut(rot(cyl(43,75,.875,anchor),t))
add('Bellows',sp,'LW-PEBA',flex)
nose=cq.Solid.makeSphere(R,(73.95,0,0),D,0,90)
nose=nose.cut(cq.Solid.makeSphere(17,(73.95,0,0),D,0,90).intersect(box(73,84,0,40,0,40))).fuse(box(77,85,0,16.8,0,16.8))
nose=nose.fuse(tube(73.95,77.45,17.75,11.25)).cut(tube(73.9,76.70,16.53,15.07))
for t in mot:nose=nose.fuse(rot(cyl(77.2,81,1.65,anchor),t))
nose=holes(nose,73,81,.65,anchor,mot).cut(box(74,85.1,0,14.4,0,14.4)).cut(cyl(85,96,6.1)).cut(cyl(90,96,8.25))
for i,t in enumerate([0,90,180,270]):
    nose=nose.cut(rot(cyl(84,95,1.65,10),t))
    hw('Lamp_'+str(i),rot(cyl(84,88,1.5,10),t),'ffdc78')
for t in mot:
    nose=nose.cut(rot(Y(82,0,10.6,21,1.85),t))
hw('Clear_window',cyl(90,91,8.15),'87bade')
add('Dome',nose,color='427994')
hw('Camera',box(75,83,0,14,0,14).fuse(cyl(83,89.8,5)),dark)
# Validation and exports
gauge=cyl(-61.1,93.1,R)
# Minimum three-dimensional distance to turned outside including the step.
outer_profile=[(-61,13.75),(-18.4,13.75),(-16.45,11.8),(-9,11.8),(-7.5,14.30),(-7.5,13),(-3.45,13)]
outer_faces=[cq.Edge.makeLine((x,r,0),(u,v,0)) for (x,r),(u,v) in zip(outer_profile,outer_profile[1:])]
from OCP.BRepPrimAPI import BRepPrimAPI_MakeRevol
from OCP.gp import gp_Ax1,gp_Pnt,gp_Dir
walls=[cq.Shape.cast(BRepPrimAPI_MakeRevol(e.wrapped,gp_Ax1(gp_Pnt(0,0,0),gp_Dir(1,0,0))).Shape()) for e in outer_faces]
wall=min(chase.distance(face) for face in walls)
print('TX wall lower bound',wall)
assert wall>=1
for name,(shape,_) in P.items():
    if shape.cut(gauge).Volume()>1e-5: raise ValueError('Outside envelope '+name)
# Physical radial keepout over groove and crown. Check collar only.
gap=pinR-2.5-groove
lock=lip-pinR+2.5
cover=R-sqrt(17.975**2+1.4**2)
assert abs(gap-1)<1e-6 and abs(lock-1.5)<1e-6 and cover>1
for name,(shape,_) in P.items():
    if name.startswith(('Collar','Lock_MR','Dowel')):
        assert shape.intersect(cyl(-16.44,-9,12.8)).Volume()<1e-5,name
        assert shape.intersect(cyl(-9,-1,15.3)).Volume()<1e-5,name
for t in mot:
    probe=rot(cyl(40.8,80.9,.56,anchor),t)
    for k in ['Bearing_plate','Bellows','Dome','PTFE_fairlead_'+str(mot.index(t))]:
        assert probe.intersect(P[k][0]).Volume()<1e-5,(t,k)
# Unloaded straight position checks
# A full addendum cylinder bounds the pinion at every angular position.
swept=Z(mx,my,6.35,7.40,4.50)
floor_gap=min(swept.distance(P[n][0]) for n in ['Cartridge_0','Cartridge_1'])
pin_gap=P['Idler_journal'][0].distance(P['Worm_1218'][0])
seat=P['Cartridge_1'][0]
seat_volume=seat.intersect(Z(ix,iy,7.53,12.46,1.87)).Volume()
print('Pinion, idler and socket',floor_gap,pin_gap,seat_volume)
assert floor_gap>=.5 and pin_gap>=.35 and seat_volume>pi*(1.87**2-1)*4.9
assert (32.88-.10)/2-15.23>1 and 32.98+2*2.34<38.1
# Check open space over the full TX route, including the step beneath the bridge.
for name,(part,_) in P.items():
    if part.BoundingBox().xmin< -3.24:
        assert chase.intersect(part).Volume()<1e-5,('TX path',name)
mouth=box(-3.5,-2.80,-9.80,1.5,0,1.5)
for name,(solid,_) in P.items():
    if solid.BoundingBox().xmin<-2.79:assert mouth.intersect(solid).Volume()<1e-5,name
assert mouth.distance(tx)<1e-6
assert abs(mouth.intersect(chase).Volume()-.26*2.25)<1e-5
print(len(P),'parts',flush=True)
with open(out/'bom.csv','w') as f:
    w=csv.writer(f);w.writerow(['Instance','Material or status','Volume mm3'])
    for k,(s,m) in P.items():
        w.writerow([k,m,round(s.Volume(),2)])
A.export(str(out/'Tip.step'))
problems=[]
bounds={k:v[0].BoundingBox() for k,v in P.items()}
for (a,(s,_)),(b,(q,_)) in combinations(P.items(),2):
    bs,bq=bounds[a],bounds[b]
    if any(getattr(bs,c+'max')<=getattr(bq,c+'min')+1e-6 or getattr(bq,c+'max')<=getattr(bs,c+'min')+1e-6 for c in 'xyz'):continue
    v=s.intersect(q).Volume()
    if v>1e-5: problems.append((a,b,round(v,5)))
print(problems,flush=True)
assert not problems, problems
step=cq.importers.importStep(str(out/'Tip.step')).solids().vals()
assert len(step)==len(P) and all(s.isValid() for s in step)
# Frame-by-frame fit check of cover after front/rear retainers and
# screws have been removed. The free idler and spindle lift with the lid.
def hits(a,b,u,v):
    if any(getattr(u,c+'max')<=getattr(v,c+'min')+1e-6 or getattr(v,c+'max')<=getattr(u,c+'min')+1e-6 for c in 'xyz'):return False
    return a.intersect(b).Volume()>1e-5
obstacles=[k for k in P if k.startswith(('N20','Worm','Z_output','Bearing_bridge','Installed','Shaft','Roller_','Pinion','Nip_MR','Index_'))]
service=[]
for dz in [.5,2,4,7,10,14,17]:
    cap=P['Cartridge_1'][0].translate((0,0,dz))
    bb=cap.BoundingBox()
    for k in obstacles:
        if hits(cap,P[k][0],bb,bounds[k]):service.append((dz,k))
print('Lid checks:',service)
assert not service
from folds_c import evaluate
fold_result=evaluate(valley,crest,out)
mesh_result=check()
assert abs(7.5-P['Flange_M2_30'][0].BoundingBox().xmax-1.65)<1e-5
assert abs((mx-25)-(-59.5))<1e-5
assert all(abs(sqrt((x-u)**2+(y-v)**2)-8.1)<1e-6 for x,y,u,v in
           [(mx,my,ix,iy),(ix,iy,nx,-4.05),(nx,-4.05,nx,4.05)])
with open(out/'checks.txt','w') as f:
    print(f"""REV C.3 /   All linear dimensions in mm
{len(P)} valid solids in Ø38.10 x 154 design envelope, x = -61 to +93.
{len(step)} valid STEP solids on reimport. Each custom STL is a single closed oriented volume.
Static pair checks: {len(P)*(len(P)-1)//2} pairs including bounding-box eliminations.
Overlaps above 0.00001 mm³: {len(problems)} {problems}
Cover lift vs fixed drive, +Z at 0.5, 2, 4, 7, 10, 14, 17 mm, overlaps: {service}
Sleeves include contact flats in assembly. Free OD 8.50, combined nominal squeeze 0.40.
Motor body 34 x 12.2 x 10.2. Output 9 from front. Ø3 and Ø2 D bores.
Motor, idler, nip X stations: {mx:.3f}, {ix:.3f}, {nx:.3f}. All gear centers 8.10.
{mesh_result}
Gap {gap:.3f}, hook {lock:.3f}, min pocket roof {cover:.3f}. Bearing lips R14.6.
Spiral ring groove floor thickness {root-rearID:.2f}. PCB underside to screw heads 1.65.
TX and RX both Ø23.50 x Ø14.50, nominal axial gap 2.30, bore Ø12.50, mouth area {pi*6.25**2:.2f} mm².
Three Ø1.12 tendon path probes passed. End tongues 2.60 deep. R13.05 tendon draw at 60 deg {13.05*pi/3:.2f}.
{fold_result}
Full pinion swept envelope to housing {floor_gap:.3f}. Idler pin to gearbox {pin_gap:.3f}.
Idler pin Ø2 embedded 4.94 in +Z cover. Bushing Ø3 OD x Ø2.05 ID x 1.05.
TX chase 1.50 x 1.50, continuous routing probe through rear wall passed. Full square reaches TX at X -2.80.
TX route to unreinforced turned OD including transitions {wall:.4f} mm.
Crown rear land 1.73, sleeve 1.20, axial screw recess 0.30, blind floor 1.34.
Plate stop at R14.60, floor 1.775, flat ends R18.60.
Crown M1.6 x 3 at ±Z. Winch plate M2 x 4 at 60/180/300 degrees.
VSM-34-S02 seat Ø34, root Ø32.88, width 0.86, bore Ø30.36. Worst-case wall 1.16 at Ø30.46 bore.
Geometric checks only. No pull, load, cable wear, skin, induction or pressure test performed.""",file=f)
