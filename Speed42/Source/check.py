from pathlib import Path
import trimesh,math
exec(Path('Speed42/Source/validate.py').read_text().split('service=[]')[0])
out=[]
for f in sorted(root.glob('*.stl')):
 m=trimesh.load(f)
 out.append(f'{f.name} closed volume = {m.is_volume}')
 print(out[-1])
def probe(a,b):
 v=gp_Vec(gp_Pnt(*a),gp_Pnt(*b))
 s=BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(*a),gp_Dir(v)),.6,v.Magnitude()).Shape()
 hits=[n for n,w in P.items() if hit(s,w)>1e-5]
 out.append(f'Ø1.20 straight probe {a} to {b} overlaps = {hits}')
 print(out[-1])
probe((-98,-10,-8.35),(-41.85,-10,-8.35))
probe((-41.85,-10,-8.35),(-39.37,-12.49,0))
probe((-39.37,-12.49,0),(-29.2,-12.49,0))
(root/'Probes.txt').write_text('\n'.join(out)+'\n')
from OCP.STEPControl import STEPControl_AsIs
import re,json,subprocess,sys
dest=root.parent
P={n:w for n,w in P.items() if re.match('Idler|Shaft|Roller|Installed|Nip|Miter|Cross|GMP|Face_M2|Keyed',n)}
code=Path('Speed42/Source/build.py').read_text()
exec(code[code.index('from OCP.TDocStd'):code.index("with open(dest/'Volumes.csv'")].replace('Tip-42.step','Drive-only.step'))
colors=json.loads(subprocess.check_output([sys.executable,'Speed42/Source/colors.py']))
for g in colors:g['params']['bodies']=[n for n in g['params']['bodies'] if n in P]
(dest/'Source'/'drive-colors.json').write_text(json.dumps([g for g in colors if g['params']['bodies']]))
print(len(P))
