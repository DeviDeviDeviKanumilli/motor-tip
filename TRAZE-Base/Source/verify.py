from pathlib import Path
import math,json,csv
d=Path(__file__).resolve().parents[1]
parts={r['Solid']:r for r in csv.DictReader(open(d/'Bodies.csv'))}
summary={}
for n,count in zip(['Station','Inside','Air_train','Pump','Reel','Liquid'],[140,76,63,24,23,13]):
 a=json.load(open(d/'Checks'/(n+'.json')))
 assert a['body_count']==count and all(b['closed'] for b in a['bodies'])
 assert (d/'CAD'/(n+'.sc')).stat().st_size>5000
 errors={b['name']:abs(b['volume_mm3']-float(parts[b['name']]['Volume_mm3'])) for b in a['bodies']}
 assert len(errors)==count
 ext=[max(b['bbox']['max'][i] for b in a['bodies'])-min(b['bbox']['min'][i] for b in a['bodies']) for i in range(3)]
 summary[n]=dict(closed=count,extent_mm=ext,max_volume_difference_mm3=max(errors.values()))
print(summary)
(d/'Checks'/'Summary.json').write_text(json.dumps(summary,indent=2))
with open(d/'Checks'/'Capacity.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['effective_layer_pitch_mm','length_at_91_OD_m','roll_OD_for_10m_mm','flange_margin_mm_at_10m'])
 for t in [.2,.3,.4,.5,.55,.6,.619,.65,.7,.8,1,2.32]:
  r=math.sqrt(100+10000*t/math.pi)
  w.writerow([t,math.pi*(45.5**2-100)/t/1000,2*r,51-r])
