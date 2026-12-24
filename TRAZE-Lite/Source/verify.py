from pathlib import Path
import csv,json,math
D=Path(__file__).resolve().parents[1];result={}
for n,count in [('Base',187),('Stowed',355),('Access',333),('System',367)]:
 tab={r['Solid']:r for r in csv.DictReader(open(D/('System.csv' if n=='System' else 'Stowed.csv')))}
 a=json.load(open(D/'Checks'/(n+'.json')))
 bodies=a['bodies']
 assert a['body_count']==count and all(b['closed'] for b in bodies)
 assert (D/'CAD'/(n+'.sc')).stat().st_size>1000000
 errors={}
 for b in bodies:
  k=b['name'];v=float(tab[k]['Volume_mm3'])
  errors[k]=abs(v-b['volume_mm3'])
  assert math.isclose(v,b['volume_mm3'],rel_tol=.0001,abs_tol=.05),(k,errors[k],v)
 assert len(errors)==count
 ext=[max(b['bbox']['max'][i] for b in bodies)-min(b['bbox']['min'][i] for b in bodies) for i in range(3)]
 result[n]=dict(closed=count,extents_mm=ext,max_abs_volume_delta_mm3=max(errors.values()),largest_delta_body=max(errors,key=errors.get))
 print(n,result[n])
(D/'Checks'/'Summary.json').write_text(json.dumps(result,indent=2))
