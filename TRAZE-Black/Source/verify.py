from pathlib import Path
import csv,json
root=Path(__file__).resolve().parents[1]
parts={r['Solid']:r for r in csv.DictReader(open(root/'Bodies.csv'))}
result={}
for n,count in [('Portable',221),('Carry',221),('Access',193),('Layout',146)]:
 a=json.load(open(root/'Checks'/(n+'.json')))
 assert a['body_count']==count and all(b['closed'] for b in a['bodies'])
 errors={b['name']:abs(b['volume_mm3']-float(parts[b['name']]['Volume_mm3'])) for b in a['bodies']}
 assert len(errors)==count and max(errors.values())<.1,(n,sorted(errors.items(),key=lambda i:-i[1])[:3])
 ext=[max(b['bbox']['max'][i] for b in a['bodies'])-min(b['bbox']['min'][i] for b in a['bodies']) for i in range(3)]
 result[n]=dict(closed=count,extent_mm=ext,max_volume_delta_mm3=max(errors.values()))
print(result)
(root/'Checks'/'Summary.json').write_text(json.dumps(result,indent=2))
