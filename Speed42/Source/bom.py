import csv, json, re, shutil, math, html
from pathlib import Path
from collections import Counter
D=Path('Speed42')
cad=D/'CAD'
def csvrows(p):return list(csv.reader(open(p)))[1:]
parts=csvrows(cad/'Volumes.csv')
rows=[];matches={};labels=[]
def add(group,title,sku,qty,lot,price,status,supplier,url,notes,pattern='',ref='',packs=1):
 id='%02d'%(len(rows)+1)
 hits=[n for n,_ in parts if pattern and re.fullmatch(pattern,n)]
 if pattern:assert len(hits)>0,pattern
 for n in hits:
  assert n not in matches,n
  matches[n]=id
 rows.append([id,group,title,sku,qty,lot,packs,price,round(price*packs,2) if price else None,status,supplier,url,notes,', '.join(hits),ref])
nfp='https://nfpshop.com/product/16mm-micro-coreless-motor-model-nfp-gmp16-1625'
mg='https://microdcmotors.com/product/6mm-planetary-geared-motor-23mm-type-model-nfp-612-266-mg'
gear='https://www.sdp-si.com/contact-forms/request-for-quote-2023.php'
cnc='https://jlccnc.com/'
proto='https://www.protolabs.com/services/cnc-machining/'
dk='https://www.digikey.com/en/products/detail/'
def one(group,name,part,q,price,status,seller,url,comment,pattern='',reference=''):
 add(group,name,part,q,'1 pc',price,status,seller,url,comment,pattern,reference,q)
one('Drive','Retraction drive','NFP-GMP16-1625 · 12 V · 64:1',1,20.00,'Sample','NFP',nfp,'Choose 157 rpm no load. Rated 140 rpm at 1.01 kgf·cm. Check Ø3 D shaft, 10.5 projection, boss depth, terminals and tapped holes against a sample. Keep shaft intact.','GMP16_.*|Terminal_space','https://nfpshop.com/wp-content/uploads/2026/12/nfp-gmp16-1625-16mm-coreless-motor-dimension-drawing.jpg')
one('Steering','All-metal winch drive','NFP-612-266-MG · 266:1 · 3.7 V',3,18.50,'Sample','Micro DC Motors',mg,'Buy one for load testing first. Ø6 ±0.1 × 23.25 body, 4 ±0.3 projection, Ø2 D shaft. 101 rpm unloaded. The 250 gf·cm figure is stall torque. Obtain continuous curve, output radial load and clamp approval.','Planetary_.*|Motor_D_.*','https://microdcmotors.com/wp-content/uploads/2025/03/NFP-612-266-MG-dc-gear-metal-motor-dimension.jpg')
add('Drive','Shielded bearings','MR52-ZZ · 2 × 5 × 2.5',8,'2 pc',1.75,'Nominal','Fullforce RC','https://www.fullforcerc.com/MR52-ZZ','Four nip and four collar bearings. Verify shielded width. Ø5.05 nip seats need retention. Match pin and shaft fits to samples.','Nip_MR52_.*|Lock_MR52_.*',packs=4)
add('Collar','Collar dowels','M55580.020.0010 · stainless',4,'10 pc',3.59,'Sample','Zoro','https://www.zoro.com/zoro-select-standard-dowel-pin-2-mm-nominal-dia-10-mm-l-stainless-steel-10-pk-m555800200010/i/G3411880/','Ø2 × 10. Check tolerance through the actual MR52 bore before sizing the cheek pilots. Match bearing seat without forcing the inner race.','Dowel_.*')
add('Drive','Roller axle blanks','M55580.020.0020 · stainless',2,'10 pc',4.69,'Modify','Zoro','https://www.zoro.com/zoro-select-standard-dowel-pin-2-mm-nominal-dia-20-mm-l-stainless-steel-10-pk-m555800200020/i/G3411838/','Finish Ø2 to bearing fit, grind from 20 to 17.50 and machine D flat 0.25 deep over final 1.12. Match RFQ_Shaft0. Machining excluded.','Shaft[01]')
add('Drive','Index pin stock','Harfington P-1289506 · 304',2,'20 rods',9.86,'Modify','Harfington','https://www.harfington.com/products/p-1289506','Cut two Ø1.20 × 2.68 pins from 300 mm rod and deburr. Check slip in Ø1.32 bridge holes.','Index_.*')
one('Collar','Single-turn external ring','VSM-34-S02 · 302 stainless',1,None,'Quote','Smalley','https://www.smalley.com/ring/vsm-34','Request stainless suffix S02. Ø34 land and Ø32.88 groove. Width 0.86 within 0.79–0.87. Verify ring seating with gap at +Y.','Smalley_.*','https://store.smalley.com/vsm-34.html')
add('Fasteners','Flange, PCB and motor screws','CNC Kitchen M2 × 4 TX6 low profile',10,'25 pc',6.40,'Nominal','CNC Kitchen US','https://cnckitchenus.store/products/m2-screw-stainless-steel-aisi-304-low-head','Select M2×4. Four on flange, four on PCB and two on drive face. Verify 1.80 engagement. Ø3.8 × 1.55 head now modeled. Flange-to-board axial gap 1.10. Check head and local solder mask clearance.','Flange_M2_.*|PCB_M2_.*|Face_M2_.*')
add('Fasteners','Service screws','EcoPower M2 × 8 BHSCS · 694485093550',4,'10 pc',3.49,'Sample','Show Me Hobbies','https://www.showmemohobbies.com/shop/Hardware/p/EcoPower-M2x8-Steel-Button-Head-Screws-10-BHSCS-x104560292.htm','Check actual heads against Ø3.80 × 1.30 reserved. ISO chart is a comparator. Verify 0.4 pitch and the Ø4.04 seat.','Service_M2_.*','https://monsterbolts.com/pages/m2-bolt-size')
for title,sku,q,pat,spec,remark in [('Crown locks','M1.6 × 3',2,'Crown_M1p6_.*','4488-SSF-M1-6-3-A2','Set at R14.00 and inspect the PTFE contact surface.'),('Motor locks','M1.6 × 5',3,'Motor_lock_.*','152537-SSF-M1-6-5-A2-BL','Through Ø1.90 shroud opening at X27. Confirm permissible force on gearhead.'),('Plate locks','M2 × 4',3,'Plate_lock_.*','4496-SSF-M2-4-A2','Seat at R14.60. Gauge thread runout, screw length and rim clearance.')]:
 add('Fasteners',title,sku+' · A2 flat point',q,'5 pc',None,'Variant','eBay','https://www.ebay.com/itm/388853283787','Listing starts at $2.97. Select exact size and 5 pieces. Require DIN 913 flat end. Accu is a dimensional reference only. '+remark,pat,'https://accu-components.com/us/flat-point-set-screws/'+spec)
add('Steering','Tendon line','SpiderWire Stealth SCS80G-125',3,'125 yd',13.99,'Sample','Walmart','https://www.walmart.com/ip/43926725','Select 80 lb moss green, nominal 0.40 mm. Cut three oversize lengths. Verify knots through Ø0.80 holes and check abrasion. Nominal test rating is not a working load.','Tendon_.*','https://www.locally.com/product/1504972/spiderwire-stealth-125yd-114m-80lb-362kg-model-scs80g-125')
one('Vision','Camera candidate','Caddx Ant Nano 1200TVL · 1.8 mm',1,15.99,'Hold','Black Market FPV','https://blackmarketfpv.com/product/caddx-ant-1200tvl-nano-camera-43-ratio-choose-color/','14 × 14 without bracket fits 14.4 square in plan only. Obtain full lens, connector and mounting depth. Analog video needs its own transmission path.','Camera','https://en.caddxfpv.com.cn/products/ant.html')
one('Vision','White lamp','Kingbright WP7104QWC/D',4,.45,'Sample','DigiKey',dk+'kingbright/WP7104QWC-D/26231032','T-1 package. Ø3.66 bores, clipped leads on 2.54 centers. Check light output and glare. No sealed wire path qualified.','Lamp_.*','https://www.kingbrightusa.com/images/catalog/SPEC/WP7104QWC-D.pdf')
one('Vision','Optical window','Clear PC · Ø16.30 × 1.00',1,None,'Quote','Protolabs',proto,'Order polished, uncoated sample. Ø16.50 recess. Require lens clearance and optical test before bonding. See RFQ_Clear_window.','Clear_window')
for name,sku,qty,pat,info in [('Integral cross spindle','Ø3 ground journals',1,'Cross_spindle_16T','Match bearing fits and specify torque joint to output miter.'),('Idler gear','Ø3 round bushing seat',1,'Idler_M05_16T','Match bronze bushing OD and check spin.'),('Roller spur gears','Ø2 D bore',2,'Roller_M05_16T_.*','Match two axle flats and verify axial retention.')]:
 one('Drive',name,'m0.5 · 16T · '+sku,qty,None,'Quote','SDP/SI',gear,'Custom 1.05 face, Ø9 tips, 8.10 centers. Supply RFQ gear STEP. Confirm backlash, material, tolerances and actual tooth form. '+info,pat,'https://www.sdp-si.com/Custom-Gear-Manufacturing/index.php')
one('Drive','Captive idler spindle','Ground stainless · headed Ø2',1,None,'Quote','JLC CNC',cnc,'Ø2 × 6.26 shank plus Ø3.40 × 0.50 head. The revised gearbox no longer supports the free idler. Use RFQ_Idler_journal. Ream cover pilot to measured fit.','Idler_journal')
one('Drive','Plain idler bearing','Bronze 3.00 OD × 2.05 ID × 1.05',1,None,'Quote','JLC CNC',cnc,'Micro-turn and finish bore after fitting. Keep the shaft free. Confirm minimum feature capability.','Idler_bronze_bush')
one('Drive','Compliant roller sleeves','Ø8.50 free × Ø3.50 ID × 10.60',2,None,'Quote','REDCO','https://www.redco1.com/custom-molded-rubber-rollers','Request soft silicone and compressible foam samples. Use RFQ_Free_sleeve, not the flattened contact geometry. Require sleeve retention and loaded fabric tests.','Installed_silicone_.*')
one('Steering','Winch drums','Machined · 4 OD × 5.45 barrel',3,None,'Quote','JLC CNC',cnc,'Quote three identical drums using Winch_drum_0. Ø2.07 socket, 0.55 flat offset, Ø0.8 tie hole, integral Ø2 × 3.55 journal. Confirm D form process or EDM.','Winch_drum_.*')
one('Steering','Rounded guide inserts','PTFE Ø2.5 OD × 1.24 ID × 3.15',3,None,'Quote','Protolabs',proto,'Machine three with rounded lead-in per RFQ_PTFE_fairlead_0. Inspect the thin lip and check retention in Ø2.58 seats.','PTFE_fairlead_.*')
for k in ['TX','RX']:
 one('Power',k+' shaped winding',k+' · Ø23.5 OD × Ø14.5 ID × 1.4',1,None,'Quote','PWI','https://pwi-e.com/coil-winding-transformers','Request a matched pair with formed inner turns per RFQ_'+k+' STEP. Determine inductance, resistance, resonant frequency, ferrite space and power experimentally. A generic flat coil is not interchangeable.',k+'_23p5_14p5')
one('Controls','Bare tip board','4-layer FR4 · Ø32 × 1 · Ø8 opening',1,None,'Design','JLCPCB','https://jlcpcb.com/features/4-layer-pcb','Outline and four mounting holes only. Layout, antenna keep-out, thermal design and Gerbers needed before quotation.','PCB')
add('Materials','Rigid prints','Ambrosia PETG 1.75 mm',13,'1 kg',20.99,'Stock','Filastruder','https://www.filastruder.com/products/ambrosia-petg-filament-copy','One spool covers all rigid prints by CAD volume. Check thin sections, pilot bores and foam interfaces. Labor, waste and tools excluded.','TX_crown_R2|RX_shield|Bearing_bridge|Cartridge_[01]|Roller_core_[01]|Collar_(lower|upper)|Base_flange|Bulkhead|Bearing_plate|Dome')
add('Materials','Flexible bellows','varioShore PEBA 45D/90A natural',1,'600 g',48.16,'Sample','3DJake','https://www.3djake.com/colorfabb/varioshore-peba','1.75 mm. Category price. Confirm US delivery and stock. Print guide and bonding coupons. Check Ø1.75 passages after expansion.','Bellows','https://colorfabb.us/varioshore-peba-45d-90a-natural')
add('Materials','Sliding finish','3M 5490-0.5-5',1,'1 roll',46.09,'Sample','DigiKey',dk+'3m-tc/5490-0-5-5/2649797','Use a short layer of PTFE film on the crown. Check edges, added thickness and drag with actual fabric. Excluded from solid model.')
add('Harness','Thin stranded hookup wire','Belden 83043 002100 · 30 AWG',1,'100 ft',122.20,'Hold','DigiKey','https://www.digikey.com/en/products/base-product/belden-inc/135/83043/490996','Red TFE Ø0.61, 7/38. 100 ft × $1.222. For short pigtails only pending current, voltage drop and coil tuning checks. Mark each end. Final full-length tether and gauge depend on deployment length.')
for title,sku,q,price,path,info in [
('Radio and MCU','ESP32-C3FH4',2,2.50,'espressif-systems/ESP32-C3FH4/14115592','One per end of local link. Requires antenna, crystal, RF matching and inner endpoint packaging.'),
('Motor bridges','DRV8833PWR',2,2.88,'texas-instruments/DRV8833PWR/4251166','Three steering channels only. Keep the 12 V retraction motor on a separate driver. Validate simultaneous current and copper temperature.'),
('Logic supply','TLV75533PDBVR',1,.45,'texas-instruments/TLV75533PDBVR/9356541','3.3 V logic candidate. Check transient and thermal margins.'),
('Motor supply','TPS62160DSGR',1,2.22,'texas-instruments/TPS62160DSGR/2782701','Adjustable buck candidate for 3.7 V. Confirm simultaneous motor demand before selection.'),
('IMU','BMI270',1,4.23,'bosch-sensortec/BMI270/9974486','Tip sensor candidate. Verify orientation and interface.'),
('Microphone','ICS-43434',1,3.74,'tdk-invensense/ICS-43434/6140298','Check lifecycle and sound port. No acoustic port modeled.'),
('LED ballast','RC0603FR-07220RL',4,.10,'yageo/RC0603FR-07220RL/727061','220 ohms per lamp as 5 V bench starting point. Confirm current and optical performance.'),
('Receiver IC','BQ51013BRHLR',1,4.33,'texas-instruments/BQ51013BRHLR/5142996','Qi candidate only. Custom coil and controller compatibility unresolved. Confirm frequency, thermal and alignment behavior.')]:
 one('Electronics',title,sku,q,price,'Hold','DigiKey',dk+path,info)
one('Electronics','TX reference board','Adafruit 2162 Qi transmitter',1,26.95,'Hold','Adafruit','https://www.adafruit.com/product/2162','Bench reference only. Does not fit the cartridge. Confirm availability and compatibility before committing to Qi.')
one('Electronics','Board completion and backhaul','Tuning, clocks, decoupling, antenna, protection, video interface and harness',1,None,'Design','JLCPCB','https://jlcpcb.com/','No netlist or PCB routing exists. Resolve analog video, moving-boundary data, inner relay location, termination, and power budget. Component quantities and price remain open.')
one('Materials','Joining and sealing','Hub retention, PEBA joints, window and cable strain relief',1,None,'Design','Henkel','https://next.henkel-adhesives.com/us/en/products/industrial-adhesives/central-pdp.html/loctite-609/BP000000153471/variation/135511.html','609 is a metal-fit candidate only. Select separate polymer-compatible materials after coupon tests. Do not apply it to the optical window, sleeves or moving bearings.')
one('Drive','Spindle bearings','MR63ZZ · 3 × 6 × 2.5',2,7.77,'Sample','VXB','https://vxb.com/products/mr63zz-miniature-shielded-bearing-3mm-x-6mm-x','Check axial load rating, race shoulders and Ø6.05 seats.','Cross_MR63ZZ_.*')
add('Drive','Matched miter gears','18T each · module 0.5 · 90°',1,'pair',None,'Quote','SDP/SI',gear,'Request conjugate tooth design, retention and verified ≥0.10 N·m input rating at 140 rpm. Check thrust, backlash and contact. STEP sets envelope only.','Miter_.*')
one('Drive','Keyed motor plate','2.20 thick · Ø6.4 through',1,None,'Quote','JLC CNC',cnc,'Verify face boss, tap depth and hole spacing on motor sample.','Keyed_motor_plate')
one('Drive','Base-side motor driver','Pololu 4035 · DRV8874',1,11.94,'Sample','RobotShop','https://www.robotshop.com/products/pololu-drv8874-single-brushed-dc-motor-driver-carrier','Optional if equivalent driver exists. Confirm 4035 before checkout due to mixed product copy. Set current limit and measure tether drop. External to head.','','https://www.pololu.com/product/4035')
assert len(parts)==94 and len(matches)==94,set(n for n,v in parts)-set(matches)
headers=['ID','Group','Item','Part / selection','Needed','Purchase unit','Units to buy','USD per unit','USD extended','Decision','Supplier','Purchase or quote URL','Fit and ordering notes','Assembly names','Reference URL']
def save(path,h,items):
 with open(path,'w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(h);w.writerows(items)
save(D/'TRAZE-BOM.csv',headers,rows)
save(D/'Part-map.csv',['Assembly name','Line ID','Item','Model volume mm³'],[[n,matches[n],rows[int(matches[n])-1][2],v] for n,v in parts])
fab=[]
for name,mat,q,_,_,notes in csvrows('RevC3/Print_list.csv'):
 t='Machined' if mat=='Machined' else 'Print'
 if t=='Machined':notes='Confirm motor sample before machining D socket and tie bore.'
 f=(cad/(name+'.step')).exists()
 for ext in (['step'] if t=='Machined' else ['step','stl']):
  p=(cad if f else Path('RevC3')/mat)/(name+'.'+ext)
  assert p.exists()
  if not f:shutil.copy2(p,cad/p.name)
 if name=='Cartridge_0':notes='4 × M2×0.4 and 1 × M1.6×0.35. Gauge bearing seat and lead channel.'
 fab.append([name,mat,q,'Revised' if name in ['Cartridge_0','Cartridge_1','Dome','Bulkhead','Base_flange'] or t=='Machined' else 'C.3',notes,matches[name]])
save(D/'Fabrication.csv',['Part','Material or route','Qty','Source','Finish','BOM line'],fab)
print(len(rows),Counter(r[9] for r in rows))
print('prices',sum(r[8] or 0 for r in rows),sum(r[8] or 0 for r in rows if r[9]!='Hold'),sum(1 for r in rows if r[8] is not None))
print('sample',sum(r[8] or 0 for r in [rows[0],*rows[42:]]))
d={'rows':rows,'parts':fab,'heads':headers}
(D/'Source'/'rows.json').write_text(json.dumps(d,ensure_ascii=False))
template=D/'Source'/'template.html'
if template.exists():(D/'TRAZE-BOM.html').write_text(template.read_text().replace('/*INSERT*/',json.dumps(d,ensure_ascii=False).replace('</','<\\/')))

quotes=csvrows('Procurement/Quote-list.csv')
for r in quotes:
 if r[0]=='17':r[1:]=['Integral spindle and spur',1,'RFQ_Cross_spindle_16T.step','m0.5 16T face 1.05. Grind Ø3 journals. Specify retention to miter.']
for k in ['input','output']:quotes.append(['44','Miter '+k,1,'RFQ_Miter_'+k+'_18T.step',rows[43][12]])
quotes.append(['45','Keyed motor plate',1,'RFQ_Keyed_motor_plate.step',rows[44][12]])
save(D/'Quote-list.csv',['Line','Part','Qty','STEP in CAD folder','Request'],quotes)
