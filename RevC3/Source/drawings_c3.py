from pathlib import Path
import json,csv,math,textwrap,re
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
from PIL import Image
d=Path('RevC3')
for n,fn in [('A','Arial'),('B','Arial Bold')]:
 fm.registerFont(TTFont(n,'/System/Library/Fonts/Supplemental/'+fn+'.ttf'))
parts=list(csv.reader(open(d/'Print_list.csv')))[1:]
info=json.loads((d/'Views/bounds.json').read_text())
c=Canvas(str(d/'TRAZE-Schematics.pdf'),pagesize=(1000,710))
c.setTitle('TRAZE   /   Rev C.3   /   Tip assembly and interfaces')
ink='#112F41';teal='#006E70';sub='#456173';pale='#EAF2F4';line='#C8D6DC';orange='#BB510F'
def t(x,y,s,size=12,col=ink,b=False,align='left',limit=None):
 font='B' if b else 'A'
 if limit:size=min(size,limit*1000/max(fm.stringWidth(s,font,1000),1))
 c.setFont(font,size);c.setFillColor(HexColor(col))
 {'left':c.drawString,'r':c.drawRightString,'c':c.drawCentredString}[align](x,710-y,s)
def rect(x,y,w,h,col=pale):
 c.setFillColor(HexColor(col));c.rect(x,710-y-h,w,h,stroke=0,fill=1)
def ln(x,y,X,Y,col=line,lw=1):
 c.setLineWidth(lw);c.setStrokeColor(HexColor(col));c.line(x,710-y,X,710-Y)
def para(x,y,s,width,size=13,lead=19,col=sub):
 for a in simpleSplit(s,'A',size,width):
  t(x,y,a,size,col);y+=lead
 return y
def pic(file,x,y,w,h):
 iw,ih=Image.open(file).size;sc=min(w/iw,h/ih);W,H=iw*sc,ih*sc
 c.drawImage(str(file),x+(w-W)/2,710-y-(h+H)/2,W,H)
num=0
def page(title,group='MECHANICAL',note='Dimensions in mm    /    Views at independent scales    /    Use the STEP for exact geometry'):
 global num
 if num:c.showPage()
 num+=1;key='sheet'+str(num);c.bookmarkPage(key);c.addOutlineEntry('%02d   %s'%(num,title),key)
 t(34,35,'T R A Z E     /     C.3',14,teal,True);t(966,35,group,12,sub,True,'r')
 t(34,75,title,27,ink,True);ln(34,91,966,91,ink,1.4)
 ln(34,664,966,664);t(34,686,note,11,sub);t(966,687,'%02d   /   30'%num,13,teal,True,'r')
def rows(data,y=125,dy=59,x=34,width=932,label=200):
 for a,b in data:
  t(x,y,a,13,teal,True,limit=label-12)
  end=para(x+label,y,b,width-label,13,17,ink)
  assert end<=y+dy+1,(a,end,y+dy)
  ln(x,y+dy-17,x+width,y+dy-17);y+=dy
page('Everting robot   /   Tip assembly','DRAWING REGISTER')
t(34,126,'Ø38.10 × 154 design envelope     /     85 assembly solids     /     13 PETG, 1 LW-PEBA and 3 machined',16,teal,True)
para(34,160,'The reference assembly uses finished bores. Use individual parts with pilots. Machine the three drums. All views use assembly coordinates. +X points toward the camera. Angles run from +Y toward +Z.',922,14,20)
def index(x,y,n,label):
 t(x,y,'%02d'%n,13,teal,True);t(x+34,y,label,13,ink,limit=251);c.linkRect('', 'sheet'+str(n),(x,710-y-5,x+286,710-y+15),relative=0,thickness=0)
for j,group in enumerate(['SYSTEM SHEETS','PARTS    /    1–11','PARTS    /    12–17']):
 x=34+315*j;t(x,230,group,12,sub,True);ln(x,242,x+290,242)
 for k in range(11):
  i=j*11+k
  if i==28:index(x,269+27*k,30,"New interface sections");break
  label=['Assembly and cutaway','Drive and service access','Rolling lock','Inspection sections','Crown and wire exit','Geometry checks','Base wiring','Tip wiring','Air and fluid paths','Hardware register','Assembly sequence'][i] if i<11 else parts[i-11][0]
  index(x,269+27*k,i+2,label)
rect(34,572,932,73)
t(48,596,'Prototype review   /   Select a sheet above to jump to it',14,teal,True)
para(48,617,'Sheets 08–10 describe proposed connections. Board pin assignments, driver ratings, pressure hardware and purchased equipment still need verification. No physical fit, retention, pressure or powered tests have been performed.',890,12,16)
for title,file in [('Assembly and cutaway','Review'),('Drive and service access','Drive'),('Rolling lock','Bearing_section'),('Inspection sections','Sections')]:
 page(title);pic(d/(file+'.png'),34,100,932,552)
page('Crown retention and TX lead exit')
im=Image.open(d/'Sections.png').crop((1045,220,1955,755))
im.save(d/'Crown.png')
pic(d/'Crown.png',34,115,559,329)
t(34,469,'+Z screw shown    /    A second screw faces −Z',13,teal,True)
for i,(a,b) in enumerate([('Rear edge','X −7.50'),('Hole axis','X −4.86'),('Skirt clearance','Ø1.82'),('Rear land','1.73'),('Sleeve','R14.30 − R13.10 = 1.20'),('Outer end','R14.00   /   0.30 recessed'),('Screw tip','R11.00   /   0.36 to seat'),('Blind floor','R10.64 − R9.30 = 1.34'),('Tap pilot','Ø1.25 for M1.6 × 0.35')]):
 y=136+i*39;t(619,y,a,13,sub);t(965,y,b,13,ink,True,'r');ln(619,y+11,966,y+11)
t(34,508,'Wire path in the Z = 0 split plane    /    −Y side',15,teal,True)
for j,(a,b) in enumerate([('Rear port','X −61   /   Y −11.36'),('Below gearbox','Y −11.87'),('Backing wall','X −3.45   /   Y −9.80'),('TX face','X −2.80   /   Y −9.80')]):
 x=34+j*243;rect(x,525,203,59);t(x+12,548,a,13,ink,True);t(x+12,568,b,12,sub)
 if j<3:t(x+222,559,'→',22,teal,True,'c')
para(34,610,'A 1.50 × 1.50 square probe passes through the backing wall to the rear winding face. The chase is 0.75 deep in each half. Check insulation diameter, strain relief and bend radius on the real leads. Keep the PTFE surface smooth over both screw ends.',923)
page('Mechanical checks and fit limits')
rows([
('Drive sweep','Ø9.00 pinion envelope clears the housing by 0.624. The margin above 0.50 is 0.124. Check runout. The four module 0.5 gears have 16 teeth each on 8.10 centers.'),
('Idler anchor','Ø2 × 6 pin engages 4.94 in a 4.94 deep socket on the +Z cover. Allow 0.360 to the gearbox and 0.12 between the gear and boss. Finish the Ø1.95 pilot to the measured pin.'),
('Roller contact','Free Ø8.50 sleeves on 8.10 centers give 0.40 total squeeze. The model uses contact flats. Fabric, bulging and traction require physical testing.'),
('Plate stops','M2 × 4 flat points seat at R14.60. Each boss has 2.77 nominal depth and 1.775 floor. Face recess 0.45, rim clearance 0.423. Gauge every screw.'),
('Retainer','VSM-34-S02 on Ø34.00 land. Root Ø32.88 ±0.10 at X −18.55. Width 0.86 target, 0.79–0.87 finished. Ring OD 37.36 nominal. PETG floor 1.26 nominal, 1.16 at tolerance limits.'),
('Interlock','Gap 1.00, radial overlap 1.50 and minimum pocket roof 1.021. Confirm 25 N retention on a fixture. The steeper shoulder at X −9 to −7.50 needs a fabric drag test.'),
('Steering','Three Ø1.12 path probes pass. A 60° bend gives 13.67 nominal draw at R13.05. The hinge calculation omits material strain, guide wear and tendon tension.'),
('Scope','3,570 static pairs screened including bounding-box eliminations. No overlap above 0.00001 mm³. Seven discrete cover lift positions checked against fixed drive parts. See checks.txt.')],130,67)
def system(title,heads,paths,notes):
 page(title,'PROPOSED INTERFACES','Bench concept only    /    Connections are functional    /    Component selection and pin assignments remain open')
 for j,h in enumerate(heads):t(34+330*j,123,h,12,teal,True)
 for i,path in enumerate(paths):
  y=138+69*i
  for j,name in enumerate(path):
   x=34+j*330;rect(x,y,272,54,pale if j!=1 else '#D9EBE9')
   a,b=name.split('|');t(x+12,y+22,a,14,ink,True,limit=247);t(x+12,y+41,b,11.5,sub,limit=248)
   if j<2:
    ln(x+273,y+27,x+329,y+27,teal,1.4)
    for dy in [-4,4]:ln(x+322,y+27+dy,x+329,y+27,teal,1.4)
 rows(notes,509,51,label=164)
system('Base wiring and cartridge leads',['SOURCE OR INPUT','CONTROL OR DRIVER','DESTINATION'],[
['12 V supply |Protected input and disconnect','Power distribution|Separate actuator and logic branches','Base rails|12 V loads and regulated logic power'],
['Joystick and encoder|Pressure sensor on chamber','Base controller|Read pressure and spool travel','Command outputs|PWM, direction and vent command'],
['12 V and pump command|Base controller','Pump and valve switches|Inductive load protection','Air pump and vent|Separate switched loads'],
['12 V and motion commands|Two independent motor channels','Reversible motor drivers|Spool and cartridge','Reel motor and N20|N20 pair via rear motor exit'],
['12 V supply branch|Inside base','Regulated TX supply and driver|5 V input target, matched to coil','TX winding|Two leads via −Y seam chase']],
[('Harness','Run motor and TX pairs separately through the inner tail. Verify cable length, voltage drop, flex life, strain relief and conductor size before applying power.'),
('Motion reference','Ideal payout at the base is twice tip speed. At the translating nip the relative speed is one tip speed. Verify direction and slip with marked fabric.'),
('Data return','Allow for a wired backhaul to an inner transceiver. Protocol, antenna placement, and transceiver packaging remain open.')])
system('Power transfer, steering and sensing',['INPUT','INTERFACE','OUTPUT'],[
['Inner TX coil|Ø23.5 OD × Ø14.5 ID','Inductive link across rolling skin|2.30 nominal copper separation','Outer RX coil|Separate electrical domain'],
['RX winding|Alternating output','Rectifier and regulator|Target 5 V bus, 3.3 V logic regulator','Tip power|Qualify motor rail and peak current'],
['Inner link endpoint|Base commands','2.4 GHz RF across skin|Bidirectional data, protocol open','Tip controller|RP2040 or STM32 candidate'],
['Tip controller|PWM and direction per axis','Two DRV8833 dual bridges|Three channels used, one spare','Winches A, B and C|0°, 120°, 240° at R10.05'],
['IMU, camera and microphone|Candidate sensor inputs','Sensor and media interfaces|Video encoding and bandwidth open','Return link to base|LED driver controlled separately']],
[('Board envelope','Ø32 × 1, Ø8 central opening at X 7.5–8.5. Four Ø2.20 holes on R10. Verify component height and motor clearance.'),
('Moving boundary','Keep power and signal wires off the rolling skin. Allow a flex loop between the steering board and dome. No shared return across the inductive gap.'),
('Before layout','Select motors and measure peak and stalled current. Verify RX heating, driver limits, current feedback, loss-of-link behavior and video throughput.')])
system('Pneumatic circuit and separate fluid path',['SOURCE','CONNECTION','DESTINATION'],[
['Ambient inlet|Pneumatic circuit','Diaphragm pump|Switched at base','Sealed spool chamber|Pressure manifold'],
['Spool chamber|Main outlet','Sealed nozzle collar|Ø32.5 vine interface','Everting tube|TPU-coated 70D nylon'],
['Chamber pressure tap|Sensor branch','Pressure transducer|Range and interface pending','Base controller|Feedback to pump and vent'],
['Chamber manifold|Two independent branches','Commanded vent and mechanical relief|Parallel paths to atmosphere','Atmosphere|Valve sizing and settings unverified'],
['Bench liquid reservoir|Separate circuit','Peristaltic pump|Flexible pump segment','PTFE line to closed bite valve|Ø4 OD × Ø2 ID in external sleeve']],
[('Fabric path','The spool pays out the inner tail. The tube turns at the head. Check passage of the external seam and empty sleeve during forward and reverse travel.'),
('Separation','The optional liquid line runs in the outer pouch after deployment. Keep it independent of the inflation chamber, rolling interface and electrical harness.'),
('Open tests','No operating pressure or delivery setting is released. Validate seals, seam strength, relief capacity and controlled venting on a bench fixture. No human use.')])
page('Hardware and reference geometry','HARDWARE REGISTER')
rows([
('Cartridge drive','1 right-angle motor assembly, 34 × 12.2 × 10.2 envelope, Ø3 D output. 4 module 0.5 gears, 16T × 1.05 face. Confirm actual shaft length, flats and retention.'),
('Idler and rollers','1 Ø2 pin and bronze sleeve Ø3 × Ø2.05 × 1.05. 2 Ø2 × 17.50 roller shafts, 4 MR52 bearings, 2 silicone sleeves Ø8.50 × Ø3.50 × 10.60.'),
('Housing','3 M2 × 8 low heads, 2 bridge index pins Ø1.2 × 2.68 and 2 flat-point M1.6 × 3 screws.'),
('Collar','4 MR52 bearings (2 × 5 × 2.5), 4 Ø2 × 10 dowels, 1 Smalley VSM-34-S02 and 4 low-profile M2 × 4 flange screws.'),
('Power and control','1 TX winding and 1 RX winding with shaped inner turns. 1 Ø32 board envelope. 4 low M2 × 4 PCB screws. Confirm the actual components.'),
('Steering set','3 Ø6 × 22 motor envelopes, 3 M1.6 × 5 locks, 3 Ø4 × 5.8 drums, 3 PTFE fairleads, 3 Ø0.41 tendons and 3 flat-point M2 × 4 screws.'),
('Nose','1 camera with 14 × 14 × 8 body and Ø10 lens envelope. 4 Ø3 lamps and a Ø16.30 × 1 window. Confirm field of view, sealing and harness before bonding.'),
('Scope','See bom.csv for the 85 named solids. Some solids are subfeatures of purchased items. The base, fabric, liquid system, wiring and electronics components are outside this mechanical BOM.')],130,67)
page('Assembly order','SHOP SEQUENCE')
steps=re.findall(r'^\d+\. \*\*(.*?)\.\*\* (.*)$',(d/'Assembly.md').read_text(),re.M)
assert len(steps)==7
for i,(a,b) in enumerate(steps):
 y=123+i*77;t(34,y,'%02d'%(i+1),14,teal,True);t(70,y,a,14,ink,True,limit=163)
 end=para(248,y,b,714,12,15)
 assert end<=y+65,(end,y)
 ln(34,y+57,966,y+57)
notes={
'TX_crown_R2':'Ø28.60 skirt, Ø26.20 inside. Two Ø1.82 clearance holes at X −4.86. Preserve the R2 rollover and smooth both openings. See sheet 06.',
'RX_shield':'Match the raised center to the RX inner winding profile. Check the 0.40 nominal cover thickness and inspect for gaps before assembly.',
'Bearing_bridge':'Two Ø5.05 seats on 8.10 centers. Check Ø1.32 index holes against the Ø1.20 locating pins. Install before fitting gears.',
'Cartridge_0':'Tap three Ø1.60 pilots M2 × 0.4 and one Ø1.25 pilot M1.6 × 0.35. Preserve the 1.50 wide seam channel. Inspect the tail passage for burrs.',
'Cartridge_1':'Tap the crown pilot M1.6 × 0.35. Finish the Ø1.95 socket to the actual Ø2 journal. Seat 4.94 deep. Check for free idler rotation.',
'Roller':'SolidCraft core. Ø3.50 outside, Ø2 shaft bore, length 10.60. Fit the silicone sleeve and confirm torque transfer to the shaft before closing the drive.',
'Winch':'Machine Ø4 × 5.80 barrel. Rear Ø2.05 D socket 3.65 deep, flat 0.78 off center. Ø0.80 tie hole 4.70 from rear. Integral Ø2 × 3.55 journal. Confirm drive fit.',
'Collar':'Tap two M2 × 0.4 pilots. Finish the paired groove to Ø32.88 × 0.86. Finish retained Ø2 cheek seats from the outer end. Check Ø2.50 RX port and shield rebate.',
'Base_flange':'Four Ø2.20 holes at R14.30 with Ø4.04 counterbores. Three radial Ø2.20 openings at X 39.25. Tap four PCB pilots M2 × 0.4.',
'Bulkhead':'Ø8 central opening. Three Ø6.15 motor bores on R10.05 at 0°, 120° and 240°. Tap three radial pilots M1.6 × 0.35. Flat points must bear on structural gearbox stock.',
'Bearing_plate':'Three Ø1.60 blind pilots at 60°, 180° and 300°. Tap M2 × 0.4 to suit flat points. Preserve R14.60 stops. Gauge the screw rims per sheet 07.',
'Bellows':'Five pleats, 6.00 pitch and 0.80 nominal normal wall. Three Ø1.75 channels on R13.05. Calibrate foaming and check that all guides remain open.',
'Dome':'14.40 camera cavity. Ø16.50 × 1 window seat at X90. Three Ø3.70 knot access ports at X82. Verify knot seating and lens field before closing.'}
for i,(name,mat,qty,vol,faces,finish) in enumerate(parts):
 page(name,'PART %02d    /    %s    /    QTY 1'%(i+1,mat.upper()))
 b,heights=info[name];ds=[v-u for u,v in b]
 for j,(label,u,v) in enumerate([('X–Y    /    from +Z',0,1),('Y–Z    /    from +X',1,2),('X–Z    /    from −Y',0,2),('Isometric',0,1)]):
  x=34+(j%2)*473;y=99+(j//2)*228
  if mat=="Machined" and j==1:label="Rear socket    /    from −X"
  t(x,y+14,label,11,teal,True)
  h=168;w=h*1060/610;cx=x+219;cy=y+108
  pic(d/'Views'/(name+str(j)+'.png'),cx-w/2,cy-h/2,w,h)
  if j==1 and mat=='Machined':
   # Trace the recessed D boundary. Parallel lighting gives the bottom and rim identical shading.
   theta=int(name[-1])*2*math.pi/3
   ratio=h/heights[j]
   alpha=math.acos(.78/1.025)
   points=[(cx-ratio*1.025*math.cos(theta+alpha+k*(2*math.pi-2*alpha)/160),cy-ratio*1.025*math.sin(theta+alpha+k*(2*math.pi-2*alpha)/160)) for k in range(161)]
   for u0,u1 in zip(points,points[1:]+points[:1]):ln(*u0,*u1,ink,1)
  if j==3:continue
  a=ds[u]*h/heights[j]/2;e=ds[v]*h/heights[j]/2
  yy=y+196;xx=x+384
  for sgn in [-1,1]:
   X=cx+sgn*a;Y=cy+sgn*e
   ln(X,cy+e+2,X,yy+4);ln(cx+a+2,Y,xx+4,Y)
   ln(X-3,yy+3,X+3,yy-3,sub);ln(xx-3,Y+3,xx+3,Y-3,sub)
  ln(cx-a,yy,cx+a,yy,sub);ln(xx,cy-e,xx,cy+e,sub)
  t(cx,yy+16,'%.2f'%ds[u],12,ink,True,'c');t(xx+9,cy+4,'%.2f'%ds[v],12,ink,True)
 ln(496,105,496,540);ln(34,321,966,321)
 rect(34,556,932,95)
 t(48,578,'Assembly limits',12,teal,True)
 for j,(lo,hi) in enumerate(b):t(198+177*j,578,'%s    %.2f to %.2f'%('XYZ'[j],lo,hi),12,ink)
 t(950,578,vol+' mm³',12,ink,True,'r')
 para(48,607,notes.get(name) or notes[name.split('_')[0]],893,13,18,ink)
page("New interface sections")
pic(d/"Interfaces.png",34,100,932,552)
assert num==30
c.save()
