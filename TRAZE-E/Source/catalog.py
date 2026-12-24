from pathlib import Path
import csv,json
D=Path('TRAZE-E');src=D/'Source'
s=(src/'prior.html').read_text();a=s.index('const data=')+11;b=s.index(', $=id=>',a)
d=json.loads(s[a:b]);r=d['rows']
def save(n,rows):
 with (D/n).open('w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerows(rows)
old={n:x[0] for x in r for n in x[13].split(', ')}
r[0][9]='Modify'
r[0][12]='Request factory Ø3 D shaft at 8.10 projection, 2.60 flat length. Standard 10.50 shaft interferes. Confirm against RFQ_GMP16_D_output and a sample. Stock price excludes modification.'
r[42][2]='Spindle and journal bearings';r[42][4]=r[42][6]=4;r[42][8]=round(4*r[42][7],2)
r[27][4]=16
new=[
 ('Flexible drive shaft','Ø2.5 core with swaged ends','Bidirectional assembly. 32 free length. Verify at least 0.10 N·m at 140 rpm at 57.3 mm radius, at least 88.24% added stage efficiency and adequate fatigue life. Confirm both terminations.'),
 ('Reaction sleeve and liner','Ø9.9 braid, Ø7.4 liner, Ø2.9 bore','Anchor to keyed front carrier and motor guard. Check torque reaction, clearance and bond strength.'),
 ('Motor socket','Ø6.5 D socket','Verify revised D engagement, retention, web and swage penetration.'),
 ('Motor guard','Stepped sleeve with bolt clearances','Bond to the keyed motor faceplate. Keep the rotating socket free.'),
 ('Bearing carrier','Keyed split-housing insert','Finish MR63 bearing seats after fabrication. Check axial restraint and adhesive clearance.'),
 ('Input journal','Ø3 bearing journal / D drive','Confirm integral flexible core termination, gear retention and thrust.'),
 ('Articulated neck','Flexible boot, 18 free span','Mold flexible elastomer with 37.9 maximum local OD. Bond at both annular faces. Determine stiffness and strain limit by testing.'),
 ('Signal bundle','Ø2.44 routing allowance','Define actual conductor count, service loop and termination. CAD shows flex span only.')]
for i,(name,sku,note) in enumerate(new):
 r.append([str(49+i),'Articulation',name,sku,1,'custom',1,None,None,'Design','Engineering notes','README.md',note,'',''])
def line(n):
 if n in old:return old[n]
 for j in ['_bend','_pod','_tail']:
  if n.endswith(j):return old[n[:-len(j)]]
 if n.startswith(('Motor_cradle','Roller_shell','Steering_can','RX_cuff')):return '28'
 if n.startswith('Input_MR63'):return '43'
 return dict(Torque_core='49',Cable_swage='49',Torque_liner='50',Reaction_braid='50',Motor_socket='51',Guard_motor='52',Input_carrier='53',Bevel_journal='54',Flex_neck='55',Signal_bundle='56')[n]
parts=json.load(open(D/'Meshes/Curved/colors.json'))
for x in r:x[13]=', '.join(n for n in parts if line(n)==x[0])
r[47][12]='Removed during retraction. The stationary hose study belongs to D.1. No bent hose included in E.'
d['parts']=[x for x in d['parts'] if x[0] not in ['Cartridge_0','Cartridge_1','Base_flange']]
for n in ['Motor_cradle_0','Motor_cradle_1','Roller_shell_0','Roller_shell_1','RX_cuff','Steering_can']:
 note='Check seam and mating faces.'
 if n.endswith('_0'):note='2 × M2 × 0.4 service pilots.'+(' Also 1 × M1.6 crown.' if n.startswith('Roller') else '')
 if n=='RX_cuff':note='4 × M2 × 0.4 PCB pilots. Prepare annular bond.'
 if n=='Roller_shell_1':note='Finish idler journal socket and crown pilot.'
 d['parts'].append([n,'Rigid PETG',1,'E',note,'28'])
save('BOM.csv',[d['heads']]+r)
save('Body-index.csv',[['Body','BOM line']]+[[n,line(n)] for n in parts])
save('Fabrication.csv',[['Part','Material','Qty','Revision','Finish','BOM line']]+d['parts'])
quotes=list(csv.reader(open(src/'prior-quotes.csv',encoding='utf-8-sig')))
for k in ['GMP16_D_output','Guard_motor','Input_carrier','Motor_socket','Bevel_journal','Torque_core','Torque_liner','Reaction_braid','Flex_neck']:
 i=line(k);quotes.append([i,k,1,'RFQ_'+k+'.step',r[int(i)-1][12]])
save('Quote-list.csv',quotes)
s=s[:a]+json.dumps(d,ensure_ascii=False)+s[b:]
s=s.replace('REV D.1','REV E').replace('D.1 ·','E ·').replace('All 110','All 164').replace('two bearings','four bearings').replace('Allow 190 mm for the head. The rigid end positions in the straight assembly span 188.12 mm.','Straight length is 250.30 mm. The longest rigid section is 59.88 mm.').replace('At assumed 72% efficiency the pair delivers 0.62 kgf·cm combined.','With 72% existing train efficiency and a further 90% through the flexible drive, estimated combined torque is 0.561 kgf·cm.').replace('1,17,43,44,45,46','1,17,43,44,45,46,49,50,51,52,53,54')
(D/'BOM.html').write_text(s)
