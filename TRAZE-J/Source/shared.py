from kernel import *
import kernel
from itertools import combinations,product
root=Path('TRAZE-J')
kernel.dest=dest=root/'Release'
inputs=root/'Inputs'
source=root/'Source'
pal={}
def palette(f):
 for r in json.load(open(f)):
  for n in r['params']['bodies']:pal[n]=r['params']['color']
def input_parts(name):
 metadata=inputs/(name+'.json')
 pal.update({r['name']:r['color'] for r in json.load(open(metadata))['bodies']})
 return get(inputs/(name+'.step'),metadata)
def get(path,metadata):
 rows=json.load(open(metadata))['bodies']
 d=dict(zip([b['name'] for b in rows],read(path),strict=True))
 for r in rows:assert math.isclose(volume(d[r['name']]),r['volume_mm3'],abs_tol=.05,rel_tol=.0001),r['name']
 return d
def verify(A,B=None):
 clashes=[]
 for (n,s),(m,t) in (combinations(A.items(),2) if B is None else product(A.items(),B.items())):
  v=hit(s,t)
  if v>1e-5:clashes.append((n,m,v))
 print('clashes',clashes,flush=True); assert not clashes
def save(name,P):
 f=dest/(name+'.step')
 for n,v in P.items():assert len(list(solids(v)))==1 and BRepCheck_Analyzer(v).IsValid(),n
 write(f.name,P)
 f.write_bytes(f.read_bytes().replace(b'TRAZE Lite',b'TRAZE J '+name.encode()))
 parts=load(f);assert len(parts)==len(P)
 cols={}
 for (n,s),v in zip(P.items(),parts):
  assert math.isclose(volume(v),volume(s),abs_tol=.05,rel_tol=.0001),(name,n)
  cols.setdefault(pal.get(n,'#BAC8CF'),[]).append(n)
 (source/(name+'.json')).write_text(json.dumps([dict(command='appearance.assign',params=dict(bodies=v,color=c)) for c,v in cols.items()]))
 print('reopened',name,len(parts),flush=True)
