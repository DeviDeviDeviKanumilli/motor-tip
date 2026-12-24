from pathlib import Path
import json,csv,shutil
D=Path('TRAZE-D');src=D/'Source';prev=src/'Inputs'
d=json.loads((prev/'Source/rows.json').read_text())
def rev(s):
 return s.replace('The 190 mm design envelope adds 28 mm to the previous supplier assembly.', 'Allow 190 mm for the head. The rigid end positions in the straight assembly span 188.12 mm.').replace('Ø8.50 free × Ø3.50','Ø7.50 free × Ø3.50').replace('free OD8.50 ID','free OD7.50 ID').replace('Miter_input_18T','Bevel_input_21T').replace('Miter_output_18T','Bevel_output_18T').replace('18T each · module 0.5','21T input / 18T output · outer module 0.44').replace('Miter','Bevel').replace('miter','bevel').replace('42 mm/s drive','D · 42 mm/s drive').replace('42 MM/S DRIVE','REV D • 42 MM/S').replace('All 94 bodies including terminal space','All 106 modeled bodies including textile and wire references').replace('59.4 mm/s with an 8.1 mm effective roller','49.4 mm/s at Ø5.78 effective with 21/18 step-up before slip').replace('0.73 kgf·cm','0.62 kgf·cm')
rows=d['rows']
rows[43][12]+=' Supersede both old gears. 21 drives 18. Match apex at station X −34.50. Confirm shaft tolerances and working depth.'
rows[41][13]='Motor_lead_0, Motor_lead_1, TX_lead_0, TX_lead_1'
rows[41][12]+=' Two pairs of Ø0.61 wire envelopes. Verify insulation and current. Leads and termination costs open.'
rows[41][2]='Joining, wiring and sealing'
rows.append(['47','Materials','Vine skin, seam and pouch','70D TPU-coated nylon, welded sample',1,'trial set',1,None,None,'Design','Project notes','README.md','0.10 wall, 0.14 added seam and 0.30 empty pouch are estimates. Confirm stock against a welded sample.','Inversion_skin, Seam_return, Pouch_return, Folded_tube, Seam_pass_A, Seam_pass_B, Pouch_pass, Gather_transition',''])
def save(path,rows):
 with path.open('w',newline='',encoding='utf-8-sig') as f:csv.writer(f).writerows(rows)
d=json.loads(rev(json.dumps(d,ensure_ascii=False)))
save(D/'BOM.csv',[d['heads']]+d['rows'])
template=rev((prev/'Source/template.html').read_text()).replace('/*INSERT*/',json.dumps(d,ensure_ascii=False))
(D/'BOM.html').write_text(template)
for f in ['Quote-list.csv','Fabrication.csv']:(D/f).write_text(rev((prev/f).read_text()))
mapping={n:r[0] for r in d['rows'] for n in r[13].split(', ') if n}
a=json.load(open('/tmp/TRAZE-D.json'))
assert set(mapping)==set(b['name'] for b in a['bodies'])
save(D/'Part-map.csv',[['CAD body','BOM ID','Closed']]+[[b['name'],mapping[b['name']],b['closed']] for b in a['bodies']])
