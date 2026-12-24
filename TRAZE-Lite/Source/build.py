from kernel import *
cfg=json.load(open(src/'parameters.json'))
W=cfg['case_wall']; F=cfg['fold_y']; R=cfg['roll_radius']
Y0=cfg['rack_axis_y']; Z0=cfg['rack_axis_z']; rad=19.05+cfg['rack_clearance']
assert 3<=W<=5 and 43<=R<=47 and 83<=Y0<=87 and 167<=Z0<=170
assert 10<=cfg['lid_key_shift']<=18 and 3<=cfg['lid_pocket_depth']<=5
assert 6.2<=cfg['lid_clearance_diameter']<=7 and 0.4<=cfg['rack_clearance']<=1
H=cfg['nozzle_height']
assert 72<=H<=90 and 30<=cfg['display_tilt']<=40 and 104<=cfg['slot_length']<=150
iron='#303236'

assert 120<=cfg['exposed_link']<=2000 and abs(F-5.95)<1e-6, 'Fold position is fixed by tip STEP'

from OCP.BRepPrimAPI import BRepPrimAPI_MakeRevol as Rev
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeFace
from OCP.gp import gp_Circ
from OCP.BRepFilletAPI import BRepFilletAPI_MakeFillet
from OCP.TopAbs import TopAbs_EDGE
from OCP.TopoDS import TopoDS
from itertools import combinations
P={};pal={};grp={}
dark='#213542';teal='#156068';metal='#AABBC3';white='#DAE3E3';amber='#EDA449';red='#CB5339';black='#27323B';blue='#309AB1';orange='#DC6328'
def add(g,n,s,c=metal):
 assert n not in P and len(list(solids(s)))==1 and BRepCheck_Analyzer(s).IsValid(),n
 P[n]=s;pal[n]=c;grp[n]=g
def yy(x,a,b,r,z):return shift(Y(x,a,b,r),0,0,z)
def tube(fn,args,r,ri):
 return cut(fn(*args,r),fn(*args,ri))
def xr(a,b,r,i,y,z):return cut(X(a,b,r,y,z),X(a-1,b+1,i,y,z))
def yr(x,a,b,r,i,z):return cut(yy(x,a,b,r,z),yy(x,a-1,b+1,i,z))
def zr(x,y,a,b,r,i):return cut(Z(x,y,a,b,r),Z(x,y,a-1,b+1,i))
def plate(x,X,y,Y,z,Z,r):
 s=box(x,X,y,Y,z,Z);f=BRepFilletAPI_MakeFillet(s);e=TopExp_Explorer(s,TopAbs_EDGE);seen=[]
 while e.More():
  v=TopoDS.Edge_s(e.Current());q=bb(v)
  if q[5]-q[2]>Z-z-.01 and q not in seen:seen.append(q);f.Add(r,v)
  e.Next()
 f.Build();return f.Shape()
def elbow(cx,y,z,r,ro,ri):
 # +Z to +X
 def disk(rad):
  edge=BRepBuilderAPI_MakeEdge(gp_Circ(Axis(Pt(cx-r,y,z),Dir(0,0,1)),rad)).Edge()
  return BRepBuilderAPI_MakeFace(BRepBuilderAPI_MakeWire(edge).Wire()).Face()
 ax=gp_Ax1(Pt(cx,y,z),Dir(0,1,0))
 return cut(Rev(disk(ro),ax,pi/2).Shape(),Rev(disk(ri),ax,pi/2).Shape())
G='Deck'
base=plate(-207,158,-161,135,0,8,4)
feet=[(x,y) for x in (-187,112) for y in (-140,111)]
for j,(x,y) in enumerate(feet):
 add(G,'Isolator_'+str(j),Z(x,y,-10,0,10),black)

# Deck through-fastener locations at the mounting feet of the chamber
mount=[(-71,-41),(-71,41),(96,-41),(96,41)]
for j,(x,y) in enumerate(mount):
 base=cut(base,Z(x,y,-1,9,2.75))
 add(G,'Deck_screw_'+str(j),join(Z(x,y,-4,0,4.5),Z(x,y,0,16,2.5)))
v_deck=volume(base)
# Blind pockets on external underside. Leave solid bosses at four feet and all chamber fixings.
for x0,x1 in [(-193,-117),(-109,-33),(-25,51),(59,144)]:
 for y0,y1 in [(-147,-89),(-81,-23),(-15,43),(51,121)]:
  pocket=plate(x0,x1,y0,y1,-1,4.5,6)
  for x,y in feet+mount:
   if x0-14<x<x1+14 and y0-14<y<y1+14:pocket=cut(pocket,Z(x,y,-2,6,13))
  base=cut(base,pocket)
add(G,'Deck',base,dark)
G='Chamber'
bolts=[(x,y) for x in [-74,-31,12,55,99] for y in [-44,44]]+[(-74,0),(99,0)]
ports=[(-46,-15,6),(5,-15,5),(54,-15,7),(56,19,5),(-43,20,5)]
body=cut(plate(-80,105,-50,50,8,144,7),plate(-68,93,-38,38,18,146,5),X(92,106,16.35,0,H),X(-81,-67,5.1,7.5,110),yy(-10,-51,-37,10.1,81.5),yy(-10,37,47,8.1,81.5))
for x,y in mount:body=cut(body,Z(x,y,7,17,2.6))
lid=plate(-80,105,-50,50,146,156,7)
seal=cut(plate(-79,104,-49,49,144,146,6),plate(-69,94,-39,39,143,147,5))
for j,(x,y) in enumerate(bolts):
 hole=Z(x,y,131,160,2.75)
 body=cut(body,hole);lid=cut(lid,hole);seal=cut(seal,hole)
 add(G,'Lid_screw_%02d'%j,join(Z(x,y,132,156,2.5),Z(x,y,156,160,4.3)),metal)
for x,y,r in ports:lid=cut(lid,Z(x,y,145,157,r+.1))
add(G,'Pressure_shell',body,teal);add(G,'Face_gasket',seal,black);add(G,'Service_lid',lid,white)
G='Payout'
xx=-10;h=81.5
def reel(a,b,r,i):return yr(xx,a,b,r,i,h)
add(G,'Spindle',yy(xx,-63,46,4,h))
add(G,'Reel_core',reel(-28,28,10,4),amber)
for j,(a,b) in enumerate([(-31,-28),(28,31)]):
 s=reel(a,b,51,4)
 for i in range(8):
  t=i*pi/4;s=cut(s,yy(xx+32*cos(t),a-1,b+1,10,h+32*sin(t)))
 add(G,'Flange_'+str(j),s,amber)
add(G,'Wound_51mm_tail',reel(-25.5,25.5,R,10),orange)
add(G,'Blind_bushing',reel(38,46,8,4.05))
add(G,'Shaft_seal',reel(-50,-38,10,4),black)
add(G,'Seal_retainer',reel(-54,-50,14,4.3))
add(G,'Coupling',reel(-71,-55,8,4),amber)
add(G,'Thrust_washer',reel(-55,-54,9,4.05),dark)
add(G,'Motor_output',yy(xx,-79,-63,4,h))
add(G,'Gearhead',yy(xx,-99,-79,18,h),metal)
add(G,'Payout_motor_12V',yy(xx,-137,-99,17,h),dark)
add(G,'Encoder_cap',yy(xx,-147,-137,15,h),teal)
add(G,'Motor_saddle',cut(plate(-35,15,-136,-101,8,h,4),yy(xx,-137,-100,17,h)),white)
# Flattened strip transitioning to the folded nozzle envelope
add(G,'Flat_payout',box(-10,22,-25.5,25.5,h-R-.54,h-R),orange)
q=BRepOffsetAPI_ThruSections(True,True,1e-6)
for x,w,t,y0,z0 in [(22,25.5,.27,0,h-R-.27),(60,9,1,2.3,(36+H)/2),(90,1.16,4.371,F,H)]:
 q.AddWire(polygon([(x,y+y0,z0+z) for y,z in [(-w,-t),(w,-t),(w,t),(-w,t)]]))
q.Build();add(G,'Fold_transition',q.Shape(),orange)
add(G,'Fold_exit',box(90,149,F-1.16,F+1.16,H-4.371,H+4.371),orange)
G='Outlet'
def rim(a,b,r,i):return xr(a,b,r,i,0,H)
add(G,'Nozzle',join(rim(93,105,16.25,13),rim(105,111,21,13),rim(111,126,15.75,13),rim(126,129,14.75,13),rim(129,149,15.75,13)),white)
add(G,'Seal_band',rim(126,129,16.05,14.75),black)
add(G,'Vine_stub',rim(114,149,16.25,16.05),orange)
add(G,'Hose_clamp',rim(121,134,17.4,16.25))
add(G,'Clamp_drive',cut(box(122,133,-4,4,H+16,H+23),X(121,134,17.4,0,H)),dark)
G='Air_supply'
# KNF drawing reference, motor along X, upward hose ends
add(G,'Isolation_pad',plate(-189,-110,-25,25,8,14,5),black)
foot=plate(-181,-119,-18.5,18.5,14,20,3)
for j,(x,y) in enumerate([(x,y) for x in [-158,-177] for y in [-13,13]]):
 foot=cut(foot,Z(x,y,13,21,1.3))
 add(G,'Pump_fixing_'+str(j),join(Z(x,y,14,20,1.2),Z(x,y,20,22.2,2.3)))
add(G,'Pump_foot',foot,metal)
add(G,'Diaphragm_motor',X(-180,-152,15,0,35),dark)
add(G,'Head_housing',plate(-152,-121,-16.7,16.7,20,54,4),white)
add(G,'Valve_plate',plate(-152,-121,-16.7,16.7,54,64,4),teal)
for j,y in enumerate([-7.5,7.5]):
 add(G,'Pump_port_'+str(j),zr(-136,y,64,74,2.5,1.6),white)
for j,(x,y) in enumerate([(x,y) for x in [-148,-125] for y in [-12,12]]):
 add(G,'Head_fastener_'+str(j),Z(x,y,64,66,2.1))
add(G,'Intake_stem',zr(-136,-7.5,74,81,4,2.5),dark)
add(G,'Inlet_filter',Z(-136,-7.5,81,95,8.5),white)
add(G,'Filter_cap',Z(-136,-7.5,95,97,9),teal)
add(G,'Discharge_riser',zr(-136,7.5,74,90,4,2.5),blue)
add(G,'Discharge_elbow',elbow(-116,7.5,90,20,4,2.5),blue)
def line(a,b,r,i):return xr(a,b,r,i,7.5,110)
add(G,'Delivery_hose',line(-116,-111,4,2.5),blue)
add(G,'Nonreturn_valve',join(line(-111,-108,5,2.5),line(-108,-95,7,2.5),line(-95,-92,5,2.5)),amber)
add(G,'Inlet_bulkhead',join(line(-92,-80,8,2.5),line(-80,-64,5,2.5)),metal)
add(G,'Bulkhead_nut',line(-68,-64,8,5),amber)
G='Pressure_control'
for n,(x,y,r) in zip(['Relief','Sensor','Vent','Gauge','Cable'],ports):
 add(G,n+'_adapter',join(zr(x,y,141,156,r,3),zr(x,y,156,161,r+3,3)),metal)
 add(G,n+'_locknut',zr(x,y,141,146,r+2.8,r),amber)
add(G,'Relief_valve',cut(zr(-46,-15,161,182,10,3),X(-57,-35,2,-15,179)),amber)
add(G,'Relief_bonnet',Z(-46,-15,182,192,8),red)
for j in range(3):add(G,'Relief_rib_'+str(j),zr(-46,-15,164+j*5,166+j*5,11,10),amber)
add(G,'Digital_sensor',plate(-7,17,-25,-5,161,177,3),dark)
add(G,'Sensor_connector',box(-1,11,-20,-10,177,184),teal)
add(G,'Vent_block',cut(plate(40,68,-27,-3,161,178,3),Z(54,-15,160,173,3),X(54,69,3,-15,170)),metal)
add(G,'Vent_coil_12V',Z(54,-15,178,201,12),dark)
add(G,'Coil_nut',Z(54,-15,201,205,6))
add(G,'Vent_plug',box(66,76,-21,-9,183,197),red)
add(G,'Exhaust_silencer',xr(68,94,6,3,-15,170),amber)
add(G,'Pressure_gauge',Z(56,19,161,175,15),dark)
add(G,'Dial_face',Z(56,19,175,176,13),white)
for i in range(11):
 t=pi*(1.25-i*.15);add(G,'Dial_mark_'+str(i),Z(56+11*cos(t),19+11*sin(t),176,176.35,.55),dark)
add(G,'Pointer',shift(spin(box(-1,10,-.6,.6,0,.45),(0,0,1),pi*1.25),56,19,176),red)
add(G,'Cable_gland',zr(-43,20,161,178,8,3),black)
add(G,'Gland_cap',zr(-43,20,178,182,6,3),teal)
add(G,'Sealed_feedthrough',Z(-43,20,140,189,3),dark)
G='Liquid_module'
add(G,'Liquid_bracket',join(plate(15,85,56,122,8,13,4),box(18,82,91,96,13,96)),teal)
add(G,'Liquid_motor',yy(50,53,91,17,66),dark)
add(G,'Liquid_terminal',cut(box(65,82,63,73,61,71),yy(50,53,91,17,66)),black)
add(G,'Pump_backplate',yy(50,96,103,27,66),white)
add(G,'Rotor',yy(50,103,114,9,66),metal)
for i in range(3):
 t=i*2*pi/3
 add(G,'Peristaltic_roller_'+str(i),yy(50+14*cos(t),103,114,5,66+14*sin(t)),amber)
add(G,'Liquid_race',cut(yr(50,103,115,27,24,66),box(22,78,102,116,35,66)),teal)
def arc_tube(rad):
 edge=BRepBuilderAPI_MakeEdge(gp_Circ(Axis(Pt(28.5,109,66),Dir(0,0,1)),rad)).Edge()
 return Rev(BRepBuilderAPI_MakeFace(BRepBuilderAPI_MakeWire(edge).Wire()).Face(),gp_Ax1(Pt(50,109,66),Dir(0,1,0)),pi).Shape()
add(G,'Liquid_loop',cut(arc_tube(2.5),arc_tube(1.5)),blue)
add(G,'Clear_cover',yy(50,115,117,27,66),'#8EB7BF')
for j,x in enumerate([28.5,71.5]):
 add(G,'Liquid_stub_'+str(j),zr(x,109,20,66,2.5,1.5),blue)
G='Control'
add(G,'Electronics_envelope',plate(36,118,-140,-66,8,47,6),teal)
add(G,'Panel',cut(plate(36,118,-140,-66,47,51,6),Z(55,-70,46,52,2.6),Z(102,-85,46,52,2.5)),white)

add(G,'Power_entry',yr(77,-148,-140,7,3,27),black)
G='Harness'
# Circular cable envelopes with tangent quarter bends.
import numpy as np
def cable(name,pts,r=1.8,R=6,c=dark):
 pts=np.array(pts,dtype=float)
 pieces=[];a=pts[0]
 def straight(a,b):
  v=b-a;l=float(np.linalg.norm(v));assert l>0
  pieces.append(C(Axis(Pt(*a),Dir(*v)),r,l).Shape())
 for u,v,w in zip(pts,pts[1:],pts[2:]):
  i=(v-u)/np.linalg.norm(v-u);j=(w-v)/np.linalg.norm(w-v)
  assert abs(i@j)<1e-6
  start=v-R*i;straight(a,start);center=start+R*j
  edge=BRepBuilderAPI_MakeEdge(gp_Circ(Axis(Pt(*start),Dir(*i)),r)).Edge()
  arc=Rev(BRepBuilderAPI_MakeFace(BRepBuilderAPI_MakeWire(edge).Wire()).Face(),gp_Ax1(Pt(*center),Dir(*np.cross(i,j))),pi/2).Shape()
  pieces.append(arc);a=v+R*j
 straight(a,pts[-1])
 add(G,name,join(*pieces),c)
cable('Transducer_lead',[(5,-20,180),(5,-64,180),(25,-64,180),(25,-64,38),(25,-88,38),(36,-88,38)],1.65,7,blue)
cable('Vent_lead',[(71,-21,190),(71,-57,190),(71,-57,32),(71,-66,32)],2,6)
cable('Motor_encoder_loom',[(5,-142,81.5),(22,-142,81.5),(22,-142,32),(22,-122,32),(36,-122,32)],2.4,6)
cable('Pump_power', [(-180,0,35),(-194,0,35),(-194,-113,35),(-194,-113,19),(-49,-113,19),(-49,-151,19),(19,-151,19),(19,-130,19),(36,-130,19)],2,7)
cable('Liquid_drive',[(82,68,66),(113,68,66),(113,68,18),(113,-66,18)],1.9,10)
for k,(y,z) in enumerate([(-88,38),(-122,32),(-130,19)]):
 add(G,'Panel_gland_'+str(k),xr(32,36,4.5,[1.65,2.4,2][k],y,z),black)
for k,(x,z,r) in enumerate([(113,18,1.9),(71,32,2)]):
 add(G,'Panel_inlet_'+str(k),yr(x,-66,-64,4,r,z),black)

G='Case'
cream='#DEE3DF'; graphite='#20323C'; copper='#E57C32'
def contour(lo,hi):return plate(-207,158,-161,135,lo,hi,4)
wall=cut(contour(8,212),plate(-207+W,154,-157,131,7,213,2))
wall=cut(wall,yy(77,-162,-155,8,27),X(153,160,23,0,H))
for i in range(12):
 y=-115+i*18
 wall=cut(wall,box(-209,-201,y,y+5,118,178))
wall=cut(wall,box(18,82,129,136,16,39))
add(G,'Monocoque',wall,teal)
add(G,'DC_extension',yr(77,-168,-148,7.8,3,27),black)
# Replace the side trim with structural end cheeks and radiused lifting slots.
from OCP.BRepPrimAPI import BRepPrimAPI_MakePrism
def panel_profile(xz,start,width):
 f=BRepBuilderAPI_MakeFace(polygon([(x,start,z) for x,z in xz])).Face()
 return BRepPrimAPI_MakePrism(f,gp_Vec(0,width,0)).Shape()
L=cfg['slot_length']; a=-24.5-(L-28)/2; b=-24.5+(L-28)/2
for j,y in enumerate([-168,135]):
 cheek=panel_profile([(-208,21),(-187,0),(136,0),(159,23),(159,216),(108,279),(-157,279),(-208,228)],y,7)
 cheek=cut(cheek,join(box(a,b,y-1,y+8,236,264),yy(a,y-1,y+8,14,250),yy(b,y-1,y+8,14,250)))
 if j:cheek=cut(cheek,box(18,82,134,143,16,39))
 else:cheek=cut(cheek,yy(77,-169,-160,8.2,27))
 add(G,'End_grip_'+str(j),cheek,graphite)
# External guide concentric with the vine; no isolation function.
flange=join(rim(154,158,22.8,19),rim(158,163,43,19),rim(163,173,27,19),rim(173,187,22,19))
for j in range(6):
 t=j*pi/3;y,z=35*cos(t),H+35*sin(t)
 flange=cut(flange,X(157,164,2.2,y,z))
 P['Monocoque']=cut(P['Monocoque'],X(153,159,2.1,y,z))
 add(G,'Guide_fix_'+str(j),join(X(154,163,2,y,z),X(163,166,3.6,y,z)),dark)
add(G,'Outlet_flange',flange,metal)
add(G,'Port_dust_cap',join(X(181,187,18.75,0,H),X(187,191,23,0,H),box(191,195,-3,3,H-14,H+14)),black)
# Front panel service connector, light and two blanked expansion positions
for j,(y,z,r) in enumerate([(-120,162,9),(-120,46,7),(50,H+37,6),(50,H-37,6)]):
 P['Monocoque']=cut(P['Monocoque'],X(153,159,r+.25,y,z))
 add(G,['Service_jack','Status_lens','Blank_A','Blank_B'][j],join(X(154,158,r,y,z),X(158,161,r+2,y,z),X(161,165,r-1,y,z)),[metal,cream,black,black][j])
# Service loop envelope to the removable control cover
cable('Console_lead',[(102,-85,47),(102,-85,208),(85,-85,208),(85,-85,215)],2,5)

# bottom battery bay and harness
G='Energy'
add(G,'Pack_tray',cut(plate(-180,-58,-109,-52,8,22,6),plate(-177,-61,-106,-55,11,23,4)),graphite)
add(G,'Battery_12V_space',plate(-176,-62,-105,-56,11,68,4),dark)
for x in [-158,-88]:
 add(G,'Pack_strap_'+str(-x),join(box(x,x+12,-108,-105,22,70),box(x,x+12,-56,-53,22,70),box(x,x+12,-105,-56,68,70)),copper)
add(G,'Pack_socket',box(-69,-55,-81,-59,68,77),black)
cable('Pack_lead',[(-55,-70,73),(-45,-70,73),(-45,-70,116),(25,-70,116),(25,-70,57),(55,-70,57),(55,-70,47)],2.2,5,red)
G='Lid'
band=cut(contour(212,215),plate(-203,154,-157,131,211,216,12))
lid=contour(215,223)
studs=[(x,y) for x in [-181,-45,132] for y in [-148,122]]
studs[0]=(studs[0][0]+cfg["lid_key_shift"],studs[0][1])
for j,(x,y) in enumerate(studs):
 hole=Z(x,y,195,230,cfg["lid_clearance_diameter"]/2)
 lid=cut(lid,hole,Z(x,y,219,225,5.8))
 add(G,'Cover_fastener_'+str(j),join(Z(x,y,197,219,3),Z(x,y,219,222.5,5.4)),dark)
# Vent grid above the air supply. The remaining top devices are cover-mounted.
lid=cut(lid,Z(67,-88,214,224,23))
grid=plate(30,104,-125,-51,223,225,5)
for j in range(-4,5):
 for k in range(-4,5):
  if j*j+k*k<=17:grid=cut(grid,Z(67+j*5,-88+k*5,222,226,1.65))
add(G,'Inlet_grille',grid,iron)
for j,(x,y) in enumerate([(x,y) for x in [36,98] for y in [-119,-57]]):
 gridfix=Z(x,y,225,226,2)
 add(G,'Grid_head_'+str(j),gridfix,black)
add(G,'Control_plate',plate(-115,1,-124,-52,223,226,5),graphite)
add(G,'Demand_knob',Z(-89,-88,226,242,10),black)
add(G,'Mode_stick',join(Z(-32,-88,226,231,16),Z(-32,-88,231,244,5),Z(-32,-88,244,251,10)),dark)
add(G,'Stop_plate',plate(-180,-118,58,109,223,226,5),black)
add(G,'Stop_base',Z(-149,83,226,231,21),amber)
add(G,'Stop_button',join(Z(-149,83,231,239,12),Z(-149,83,239,249,19)),red)
# Tilted screen and open support. Screen's local positive Z faces the operator.
theta=radians(cfg['display_tilt'])
sx=-8; sy=32; sz=262
def tilt(s):return shift(spin(s,(0,1,0),theta),sx,sy,sz)
add(G,'Display_frame',tilt(plate(-47,47,-68,68,-6,0,5)),dark)
add(G,'Screen',tilt(plate(-40,40,-61,61,0,1.4,3)),'#151D22')
# Wedge rails meet the underside of the display exactly.
def height(x):return sz-6/cos(theta)-(x-sx)*tan(theta)
x0,x1=sx-26,sx+26
rail=panel_profile([(x0,223),(x1,223),(x1,height(x1)),(x0,height(x0))],sy-49,98)
# Side pass-through
rail=cut(rail,box(x0+7,x1-7,sy-51,sy+51,228,height(x1)-1))
add(G,'Display_stand',rail,graphite)
# Display foot is removable with the lid

add(G,'Cover_reveal',band,graphite);add(G,'Lift_off_cover',lid,cream)
for j,(x,y) in enumerate(studs):
 block=box(x-8,x+8,y-9,y+9,186,215)
 add('Case','Cover_boss_'+str(j),cut(block,Z(x,y,194,216,3.1)),teal)

# Front badge
add('Case','Badge',box(-137,-33,-161.45,-161,82,130),graphite)
# Stroke lettering on the badge
font={'T':[[(0,1),(1,1)],[(.5,1),(.5,0)]],'R':[[(0,0),(0,1),(.8,1),(1,.8),(1,.6),(.8,.5),(0,.5)],[(.45,.5),(1,0)]],'A':[[(0,0),(.5,1),(1,0)],[(.2,.37),(.8,.37)]],'Z':[[(0,1),(1,1),(0,0),(1,0)]],'E':[[(1,1),(0,1),(0,0),(1,0)],[(0,.5),(.8,.5)]]}
for i,char in enumerate('TRAZE'):
 strokes=[]
 for path in font[char]:
  pts=[(-130+i*19+12*u,103+17*v) for u,v in path]
  for (x,z),(u,v) in zip(pts,pts[1:]):
   strokes.append(shift(spin(box(0,math.hypot(u-x,v-z),-162,-161.45,-1,1),(0,1,0),-math.atan2(v-z,u-x)),x,0,z))
   strokes.append(yy(x,-162,-161.45,1.0,z));strokes.append(yy(u,-162,-161.45,1.0,v))
 add('Case','Badge_'+char,join(*strokes),cream if i!=4 else copper)
for n in list(P):
 if n.startswith('Badge'):P[n]=shift(spin(P[n],(0,0,1),pi/2),-3,-13,0)
# Slim secondary identifier
for i,segments in enumerate([[(0,1),(0,0),(1,0)],[(.5,0),(.5,1)],[(.5,0),(.5,1),(0,1),(1,1)],[(1,1),(0,1),(0,.5),(.8,.5),(0,.5),(0,0),(1,0)]]):
 marks=[]
 for (a,b),(c,d) in zip(segments,segments[1:]):
  u,v=-141+i*12+a*5,89+b*7
  w,z=-141+i*12+c*5,89+d*7
  marks.append(box(158.45,158.8,min(u,w)-.4,max(u,w)+.4,min(v,z)-.4,max(v,z)+.4))
 add('Case','Series_'+str(i),join(*marks),cream)
v_lid=volume(P['Lift_off_cover'])
for x0,x1 in [(-193,-117),(-109,-33),(-25,51),(59,144)]:
 for y0,y1 in [(-132,-81),(-73,-37),(-29,25),(33,105)]:
  if x0==-193 and -81<y0<30:continue
  pocket=plate(x0,x1,y0,y1,214,215+cfg["lid_pocket_depth"],5)
  for x in [-91,43]:
   if x0-20<x<x1+20 and y0<=-13<=y1:pocket=cut(pocket,plate(x-18,x+18,-31,5,213,221,5))
  if x1>35 and y1>=0:pocket=cut(pocket,Z(56,19,213,221,23))
  P['Lift_off_cover']=cut(P['Lift_off_cover'],pocket)
for k in ['Lift_off_cover','Deck']:assert len(list(solids(P[k])))==1 and BRepCheck_Analyzer(P[k]).IsValid()
print('removed cc',(v_lid+v_deck-volume(P['Lift_off_cover'])-volume(P['Deck']))/1000)
# Black edition. Four wraparound corner boots, split at the service lid.
ink='#101114'; carbon='#191B1F';rubber='#0C0D10';iron='#34373D';signal='#FF591B'
for n,c in list(pal.items()):
 if c in (teal,graphite,dark,black,cream,white):pal[n]=carbon if c in (teal,white,cream) else ink
 if c==copper:pal[n]=signal
 if n.startswith(('Handle_clevis','Pivot_','Cover_fastener_')):pal[n]=iron
 if n.startswith('Badge_'):pal[n]='#D9DADB'
 if n.startswith('Folding_arm'):pal[n]='#292B2F'
pal.update(Monocoque='#191B1D',Lift_off_cover='#24272A',Screen='#0A1015',Stop_button='#D72A23',Stop_base='#FFBA19',Outlet_flange='#53585D',Status_lens='#E8E8E5',Display_frame='#101113',Control_plate='#303337',Inlet_grille='#282A2D',Badge='#191B1D',End_grip_0='#101214',End_grip_1='#101214',Vine_stub='#58616A',Port_dust_cap='#141719',Dial_face='#D8D8D4')
for n in pal:
 if n.startswith(('Badge_','Series_')):pal[n]='#CBD0D3'

def merge(target,*names):
 s=join(P[target],*[P[k] for k in names])
 assert len(list(solids(s)))==1 and BRepCheck_Analyzer(s).IsValid(),target
 P[target]=s
 for n in names:del P[n],grp[n],pal[n]
def tray():
 rack=plate(-178,120,61,127,140,145,5)
 # Cut the swept boss projections from the rear edge before adding pads.
 for x,y in studs:
  if y>0 and x-9<120:
   rack=cut(rack,box(x-10,x+10,y-11,131,139,146))
 for i,(x,y) in enumerate([(-130,120),(50,118)]):
  foot=cut(box(x-12,x+12,110,131,130,140),Z(x,y,131,141,2.1))
  add('Case','Shelf_stop_'+str(i),foot,carbon)
  rack=cut(rack,Z(x,y,139,146,2.3))
  add('Stow','Rack_screw_'+str(i),join(Z(x,y,132,145,2),Z(x,y,145,148,3.6)),iron)
 for x,X1 in [(-166,-140),(-92,-33),(-23,23),(62,107)]:
  rack=cut(rack,plate(x,X1,69,107,139,146,5))
 for i,(x,rr) in enumerate([(-110,16.5+cfg['rack_clearance']),(43,rad)]):
  pad=cut(box(x-8,x+8,Y0-22,Y0+22,145,Z0),X(x-9,x+9,rr,Y0,Z0))
  rack=join(rack,pad)
  strap=op(xr(x-6,x+6,rr+1.6,rr,Y0,Z0),box(x-8,x+8,55,119,Z0,Z0+26),BRepAlgoAPI_Common)
  add('Restraint','Removable_band_'+str(i),strap,rubber)
 return rack
add('Stow','Storage_rack',tray(),iron)
merge('Monocoque',*['Cover_boss_'+str(i) for i in range(6)],'Shelf_stop_0','Shelf_stop_1','Deck')
merge('Monocoque','End_grip_0','End_grip_1')

merge('Reel_core','Flange_0','Flange_1')

# Keep polymer interface parts distinct from metal components.
merge('Liquid_loop','Liquid_stub_0','Liquid_stub_1')
merge('Delivery_hose','Discharge_elbow','Discharge_riser')
# The cover is keyed both by hole layout and a positive peg.
P['Lift_off_cover']=cut(P['Lift_off_cover'],Z(-45,116,214,221,1.8))
P['Monocoque']=join(P['Monocoque'],Z(-45,116,215,219,1.5))
print('base',len(P))
def clashes(left,right=None):
 pairs=combinations(left,2) if right is None else ((a,b) for a in left for b in right)
 if right is None:right=left
 return {(a,b):v for a,b in pairs if (v:=hit(left[a],right[b]))>1e-5}
def verify(a,b=None):
 v=clashes(a,b);print('overlaps',v);assert not v
verify(P)
def save(name,parts):
 write(name+'.step',parts)
 assert len(load(dest/(name+'.step')))==len(parts)
 colors={}
 for n in parts:colors.setdefault(pal[n],[]).append(n)
 (src/(name+'.json')).write_text(json.dumps([dict(command='appearance.assign',params=dict(bodies=v,color=k)) for k,v in colors.items()]))
 print('verified',name,len(parts))

# For a vertical lift each rear boss is bounded by its rectangular projection.
for x,y in studs:
 if y>0:
  assert hit(P['Storage_rack'],box(x-8,x+8,y-9,y+9,139,215))<1e-5
assert hit(P['Storage_rack'],Z(-45,116,139,220,1.5))<1e-5
def reverse(s,cx,cy):return shift(spin(s,(0,0,1),pi),2*cx,2*cy,0)
back=reverse(P['Lift_off_cover'],-24.5,-13)
assert hit(back,P['Monocoque'])>5
wrong=reverse(P['Storage_rack'],-29,94)
assert hit(wrong,P['Rack_screw_0'])>5
print('reverse lid and rack rejected; rack boss projections clear')
save('Base',P)
# Import the approved tip geometry, validating STEP ordering against its part measurements.
from OCP.TopAbs import TopAbs_FACE
from OCP.BRepPrimAPI import BRepPrimAPI_MakePrism
inp=D/'Input'
records=json.load(open(inp/'Measurements.json'))['bodies']
colors={n:c['params']['color'] for c in json.load(open(inp/'Tip.json')) for n in c['params']['bodies']}
tip={}
for r,s in zip(records,read(inp/'Tip.step'),strict=True):
 n=r['name'];assert math.isclose(volume(s),r['volume_mm3'],rel_tol=.0001,abs_tol=.05),(n,volume(s),r['volume_mm3'])
 tip[n]=s;pal[n]='#525B63' if n.startswith(('Inversion_skin','Seam_cap','Pouch_')) else colors[n];grp[n]='Tip'
assert not set(tip)&set(P)
stowed={n:shift(s,0,Y0,Z0) for n,s in tip.items()}
print('stowed fit');verify(P,stowed)
# Test tip against rack every 2 mm until clear, with bands removed.
for lift in range(2,25,2):
 for name,s in stowed.items():
  if bb(s)[2]+lift<=Z0:
   assert hit(shift(s,0,0,lift),P['Storage_rack'])<1e-5,(lift,name)
assert min(bb(s)[1] for s in stowed.values())>50
assert max(bb(s)[4] for s in stowed.values())<113
print('tip lift clear with bands removed')
save('Stowed',P|stowed)
opens={n:s for n,s in P.items() if grp[n] not in ['Lid','Grip']}
save('Access',opens|stowed)
# In the field the guards and lid are refitted, the transport plug and two loose straps set aside.
active={n:s for n,s in P.items() if grp[n]!='Restraint' and n!='Port_dust_cap'}
datum=149+cfg['exposed_link']+173
extended={n:shift(s,datum,0,H) for n,s in tip.items()}
span={}
def profile(s,x):
 e=TopExp_Explorer(s,TopAbs_FACE);ff=[]
 while e.More():
  f=TopoDS.Face_s(e.Current());b=bb(f)
  if abs(b[0]-x)<.0001 and abs(b[3]-x)<.0001:ff.append(f)
  e.Next()
 assert len(ff)==1,(n,len(ff))
 return ff[0]
for n,s in extended.items():
 if not (n.endswith('_tail') or n.startswith('Motor_lead')):continue
 end=bb(s)[0];name='Run_'+n
 f=profile(s,end)
 if n.startswith('TX_lead'):
  # Offset into the Ø26 throat, preserving the terminal section at the tip.
  v=BRepPrimAPI_MakePrism(f,gp_Vec(149-end,2.2,2.2)).Shape()
 else:v=BRepPrimAPI_MakePrism(f,gp_Vec(149-end,0,0)).Shape()
 assert BRepCheck_Analyzer(v).IsValid()
 span[name]=v;pal[name]=pal[n];grp[name]='Span'
print('span checks',len(span));verify(span);verify(span,active);verify(span,extended);verify(extended,active)
save('System',active|span|extended)
def index(n,parts):
 with open(D/(n+'.csv'),'w',newline='') as f:
  w=csv.writer(f);w.writerow(['Group','Solid','Xmin','Ymin','Zmin','Xmax','Ymax','Zmax','Volume_mm3'])
  for k,v in parts.items():w.writerow([grp[k],k,*[round(a,5) for a in bb(v)],round(volume(v),5)])
index('Stowed',P|stowed);index('System',active|span|extended)
# Render stowed geometry and reuse translated tip meshes for the field view.
(D/'Meshes/colors.json').write_text(json.dumps(pal));(D/'Meshes/groups.json').write_text(json.dumps(grp))
for n,s in (P|stowed|span).items():
 BRepMesh_IncrementalMesh(s,.04,False,.16,True)
 assert StlAPI_Writer().Write(s,str(D/'Meshes'/(n+'.stl')))
