from pathlib import Path
import csv,re
d=Path(__file__).resolve().parents[1]
lookup={r['CAD solid']:(r['ID'],r['BOM item']) for r in csv.DictReader(open(d/'Input/LegacyIDs.csv'))}
st,sys=[{r['Solid']:r['Group'] for r in csv.DictReader(open(d/(n+'.csv')))} for n in ['Stowed','System']]
def decision(n):
 special=[
 ('Blank_', 'Blank plugs','Access','Two reserved positions. No external hose or electrical function assigned.'),
 ('Console_lead','Console wiring space','Representation','Lead goes to the cover interface. Cover connector and pinout unresolved.'),
 ('Control_plate','Top control insert','Access','Operator module can be serviced off the lid.'),
 ('Display_frame','Display housing','Access','Retains replaceable display. Define seals and retention after screen selection.'),
 ('Display_stand','Angled support','Access','Removable for display service. Attachment needs detail.'),
 ('Grid_head_', 'Grille fastening detail','Representation','Head envelopes only. Specify retainers with panel thickness.'),
 ('Guide_fix_', 'Flange fastening','Access','Six fastener envelopes for independent flange replacement.'),
 ('Inlet_grille','Vent guard','Access','Remove for cleaning. Flow and contamination limits unverified.'),
 ('Mode_stick','Joystick envelope','Motion','Operation requires lever travel. Center position only.'),
 ('Outlet_flange','Fabric outlet guard','Access','Independent of pressure nozzle. Removes from front.'),
 ('Series_','LITE marking','Marking','Printed legend rather than four purchased pieces.'),
 ('Service_jack','Service port envelope','Module','Status and connector definition pending.'),
 ('Status_lens','Indicator lens','Material','Optical allowance only.'),
 ('Stop_plate','Stop mount','Access','Retain independently for switch servicing.')]
 for j,(prefix,item,reason,detail) in enumerate(special,4):
  if n.startswith(prefix):return 'S%02d'%j,item,reason,detail
 if n=='Storage_rack':return 'S01','Lift-out rack','Access','Remove for service of the rear pump.'
 if n.startswith('Rack_screw'):return 'S02','Rack fasteners','Access','Two removable top fasteners.'
 if n.startswith('Removable_band'):return 'S03','Rack retention band','Material','Flexible restraint, retention force and closure unresolved.'
 if n.startswith('Run_'):return 'T42' if 'lead' in n else 'T47','Continuation of lead or fabric','Representation','Continuous with the corresponding tip route. No separate purchase.'
 i,item=lookup[n]
 if n in ['Monocoque','Lift_off_cover','Reel_core','Overmold','Delivery_hose','Liquid_loop','Port_dust_cap']:
  return i,item,'Integrated',{'Monocoque':'Shell, deck, slotted end cheeks, cover bosses, rack ledges and key pin.','Lift_off_cover':'Pocketed lid retains the control and display subassemblies.','Reel_core':'Hub and flanges turn as a single spool.','Overmold':'Pivoting one-piece handle.','Delivery_hose':'Riser, elbow and downstream leg form one run.','Liquid_loop':'One tube through the pump.','Port_dust_cap':'One-piece transport closure.'}[n]
 if n.startswith(('Badge','Dial_mark')):return i,item,'Marking','Apply as print or molded detail. No separate hardware.'
 if n.startswith(('Fold','Flat_payout','Wound','Vine','Inversion','Pouch','Seam','Gather','TX_lead','Motor_lead','Terminal_space')):return i,item,'Representation','Route or stock segment. Group with its parent item.'
 if n.startswith(('Spindle','Pivot','Thrust','Shaft','Coupling','Bevel','Winch','Tendon','Cross','Idler','Roller_core','Roller_M','Lock_M','Nip_M','Input_M','Dowel','Bearing','Torque_core','Motor_socket','Cable_swage','Blind_bushing')):return i,item,'Motion','Rotation, torque transfer, bearing alignment or articulation interface.'
 if n.startswith(('Cover_fastener','Lid_screw','Deck_screw','Pump_fixing','Service','Face_M','Crown_M','Flange_M','PCB_M','Plate_lock','Motor_lock','Smalley','Index','Panel_gland','Panel_inlet','Hose_clamp','Clamp_drive','Seal_retainer','Bulkhead_nut','Motor_cradle','Roller_shell','Collar','Motor_saddle','Liquid_bracket','Pack_tray','Service_lid','Panel','Pressure_shell','Nozzle','Input_carrier','Keyed_motor_plate','Guard_motor','Steering_can','Bulkhead','RX_cuff')):return i,item,'Access','Separate for installation, replacement or independent interface inspection.'
 if n.startswith(('Isolator','Face_gasket','Shaft_seal','Seal_band','Isolation_pad','Pack_strap','Clear','Guide_','Torque_liner','Flex_','Spine','Reaction','Signal_bundle','Installed','PTFE','Bellows','Gauge_window','Outlet_trim','Cover_reveal','Dome','TX_crown','RX_shield','Control_ribbon')):return i,item,'Material','Compliant, optical, insulating, shielding or low-friction interface. Validate material selection.'
 return i,item,'Module','Retain supplier or electrical module boundary. Subfeatures are not individual purchases.'
with open(d/'Engineering/DFMA.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['CAD body','Stowed','Deployed','BOM reference','Parent','Disposition','Rationale or review action'])
 for n in sorted(st|sys):w.writerow([n,int(n in st),int(n in sys),*decision(n)])
print(len(st),len(sys),len(st|sys))
