from pathlib import Path
import csv,json
D=Path('TRAZE-D1');src=D/'Source'
p=src/'prior.html'
s=p.read_text();a=s.index('const data=')+11;b=s.index(', $=id=>',a)
d=json.loads(s[a:b]);r=d['rows'];parts=json.loads((src/'finish.json').read_text())
r[-1][13]=', '.join(n for n in parts if n.startswith(('Inversion','Seam','Pouch','Gather','Folded')))
r[-1][12]='See Patterns/Coupon.csv for sample widths. Measure actual seam, fold and pouch buildup. Stock length depends on payout and end allowances.'
r.append(['48','Materials','Stationary tube','PTFE Ø4 × Ø2',1,'trial length',1,None,None,'Design','Project notes','README.md','Separate routing study from X −3000 to −63. Allowance for connection to the base is open. Exclude during retraction.','PTFE_4x2',''])
m={n:row[0] for row in r for n in row[13].split(', ') if n}
assert set(m)==set(parts)|{'PTFE_4x2'}
s=s[:a]+json.dumps(d,ensure_ascii=False)+s[b:]
(D/'BOM.html').write_text(s.replace('REV D •','REV D.1 •').replace('All 106','All 110').replace('TRAZE · D ·','TRAZE · D.1 ·'))
with open(D/'BOM.csv','w',encoding='utf-8-sig',newline='') as out:
 w=csv.writer(out);w.writerow(d['heads']);w.writerows(r)
with open(D/'Body-index.csv','w',encoding='utf-8-sig',newline='') as out:
 w=csv.writer(out);w.writerow(['Model','Body name','BOM line','Closed'])
 for model in sorted((D/'CAD').glob('*.sc')):
  info=json.load(open('/tmp/D1-'+model.stem+'.json'))
  assert not info['total']['open_bodies_skipped']
  for body in info['bodies']:
   key=body['name'].removesuffix('_open').removesuffix('_straight')
   if key not in m:assert key.startswith(('Open_','Bond_')) or model.stem=='Flat-coupon',key
   assert body['closed']
   w.writerow([model.stem,body['name'],m.get(key,'47'),body['closed']])
