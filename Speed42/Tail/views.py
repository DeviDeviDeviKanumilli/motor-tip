import json,csv,re,subprocess,sys
from pathlib import Path
d=Path('Speed42/Tail')
colors=json.loads(subprocess.check_output([sys.executable,'Speed42/Source/colors.py']))
tail='Hollow_tail_70D_6_pass'
colors.append(dict(command='appearance.assign',params=dict(bodies=[tail],color='#ff7021')))
names=[n for n,v in list(csv.reader(open('Speed42/CAD/Volumes.csv')))[1:]]
(d/'colors.json').write_text(json.dumps(colors))
hide=[n for n in names if not re.match('Roller_core|Installed|Shaft|Nip_MR52|GMP16|Miter_|Cross_|Keyed_motor_plate|Cartridge_0|TX_crown',n)]
(d/'cutaway.json').write_text(json.dumps([dict(command='browser.visibility',params=dict(visible=False,items=hide))]))
(d/'section.json').write_text(json.dumps([colors[-1],dict(command='appearance.assign',params=dict(bodies=['Installed_silicone_0','Installed_silicone_1'],color='#345365'))]))
