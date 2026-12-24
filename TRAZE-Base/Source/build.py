from kernel import *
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
base=plate(-205,130,-158,129,0,8,12)
feet=[(x,y) for x in (-187,112) for y in (-140,111)]
for j,(x,y) in enumerate(feet):
 add(G,'Isolator_'+str(j),Z(x,y,-10,0,10),black)
for x in [-186,111]:
 for y in [-90,75]:base=cut(base,Z(x,y,-1,9,3.4))
# Deck through-fastener locations at the mounting feet of the chamber
mount=[(-71,-41),(-71,41),(96,-41),(96,41)]
for j,(x,y) in enumerate(mount):
 base=cut(base,Z(x,y,-1,9,2.75))
 add(G,'Deck_screw_'+str(j),join(Z(x,y,-4,0,4.5),Z(x,y,0,16,2.5)))
add(G,'Deck',base,dark)
G='Chamber'
bolts=[(x,y) for x in [-74,-31,12,55,99] for y in [-44,44]]+[(-74,0),(99,0)]
ports=[(-46,-15,6),(5,-15,5),(54,-15,7),(56,19,5),(-43,20,5)]
body=cut(plate(-80,105,-50,50,8,144,7),plate(-68,93,-38,38,18,146,5),X(92,106,16.35,0,36),X(-81,-67,5.1,7.5,110),yy(-10,-51,-37,10.1,81.5),yy(-10,37,47,8.1,81.5))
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
add(G,'Wound_51mm_tail',reel(-25.5,25.5,45.5,10),orange)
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
add(G,'Flat_payout',box(-10,22,-25.5,25.5,35.46,36),orange)
q=BRepOffsetAPI_ThruSections(True,True,1e-6)
for x,w,t in [(22,25.5,.27),(60,11,.65),(90,4.4,1.16)]:
 q.AddWire(polygon([(x,y,35.73+z) for y,z in [(-w,-t),(w,-t),(w,t),(-w,t)]]))
q.Build();add(G,'Fold_transition',q.Shape(),orange)
add(G,'Fold_exit',box(90,194,-4.4,4.4,34.57,36.89),orange)
G='Outlet'
def rim(a,b,r,i):return xr(a,b,r,i,0,36)
add(G,'Nozzle',join(rim(93,105,16.25,13),rim(105,111,21,13),rim(111,126,15.75,13),rim(126,129,14.75,13),rim(129,149,15.75,13)),white)
add(G,'Seal_band',rim(126,129,16.05,14.75),black)
add(G,'Vine_stub',rim(114,194,16.25,16.05),orange)
add(G,'Hose_clamp',rim(121,134,17.4,16.25))
add(G,'Clamp_drive',cut(box(122,133,-4,4,52,59),X(121,134,17.4,0,36)),dark)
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
add(G,'Panel',plate(36,118,-140,-66,47,51,6),white)
add(G,'Screen',plate(44,110,-101,-74,51,53,3),dark)
add(G,'Stop_base',Z(56,-120,51,56,13),amber)
add(G,'Stop_button',Z(56,-120,56,66,11),red)
add(G,'Demand_knob',Z(96,-120,51,63,10),black)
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
cable('Motor_encoder_loom',[(5,-142,81.5),(26,-142,81.5),(26,-142,32),(26,-122,32),(36,-122,32)],2.4,7)
cable('Pump_power', [(-180,0,35),(-194,0,35),(-194,-113,35),(-194,-113,19),(-49,-113,19),(-49,-151,19),(19,-151,19),(19,-130,19),(36,-130,19)],2,7)
cable('Liquid_drive',[(82,68,66),(113,68,66),(113,68,18),(113,-66,18)],1.9,10)
for k,(y,z) in enumerate([(-88,38),(-122,32),(-130,19)]):
 add(G,'Panel_gland_'+str(k),xr(32,36,4.5,[1.65,2.4,2][k],y,z),black)
for k,(x,z,r) in enumerate([(113,18,1.9),(71,32,2)]):
 add(G,'Panel_inlet_'+str(k),yr(x,-66,-64,4,r,z),black)

print('built',len(P))
clash={}
for a,b in combinations(P,2):
 v=hit(P[a],P[b])
 if v>1e-5:clash[a+' / '+b]=v
print('overlaps',clash)
assert not clash
def save(name,parts):
 write(name+'.step',parts)
 assert len(load(dest/(name+'.step')))==len(parts)
 colors={}
 for n in parts:colors.setdefault(pal[n],[]).append(n)
 (src/(name+'.json')).write_text(json.dumps([dict(command='appearance.assign',params=dict(bodies=v,color=k)) for k,v in colors.items()]))
 print('verified',name,len(parts))
save('Station',P)
save('Inside',{k:v for k,v in P.items() if grp[k] not in ['Pressure_control','Chamber','Harness']})
save('Air_train',{k:v for k,v in P.items() if grp[k] in ['Air_supply','Pressure_control']})
with open(D/'Bodies.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['Group','Solid','Xmin','Ymin','Zmin','Xmax','Ymax','Zmax','Volume_mm3'])
 for n,s in P.items():w.writerow([grp[n],n,*[round(a,4) for a in bb(s)],round(volume(s),3)])
(D/'Meshes/colors.json').write_text(json.dumps(pal))
for n,s in P.items():
 BRepMesh_IncrementalMesh(s,.04,False,.16,True)
 assert StlAPI_Writer().Write(s,str(D/'Meshes'/(n+'.stl')))
