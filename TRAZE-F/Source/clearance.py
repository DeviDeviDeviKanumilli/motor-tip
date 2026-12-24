from pathlib import Path
code=Path('TRAZE-F/Source/build.py').read_text()
exec(code[:code.index('colors=json.load')])
from OCP.BRepExtrema import BRepExtrema_DistShapeShape
from math import isclose
r=dest.parent/'Release'
my=-5.569504193827
parts={k:load(r/(k+'.step'))[0] for k in ('Motor_socket','Bevel_journal')}
liner=cut(X(-81.3,-49.3,3.70,my),X(-82,-48,1.45,my))
results={}
for n,v in parts.items():
 d=BRepExtrema_DistShapeShape(v,liner);d.Perform();assert d.IsDone()
 results[n]=d.Value()
 print(n,d.Value())
assert isclose(results['Motor_socket'],.30,abs_tol=1e-6)
assert isclose(results['Bevel_journal'],.20,abs_tol=1e-6)
(dest.parent/'Checks'/'Interface.json').write_text(json.dumps(results,indent=2))
