"""Free fabric boundary in the rear pod frame. Ideal generator-by-generator feed."""
from pathlib import Path
code=Path('TRAZE-F/Source/build.py').read_text()
exec(code[:code.index('dest=dest.parent')])
tails={n:s for n,s in regions['rear'].items() if n.endswith('_tail') and not n.startswith('TX_lead')}
assert len(tails)==11,len(tails)
def study(name,phi):
 a=radians(32); p=radians(phi)
 # Free boundary x=-173 - theta*n dot (q-origin).
 # Remove material on the negative side of the oblique plane.
 g=gp_Trsf();g.SetRotation(gp_Ax1(Pt(-173,my,0),Dir(0,-cos(p),sin(p))),math.atan(a))
 tool=BRepBuilderAPI_Transform(box(-234,-173,-65,65,-65,65),g,True).Shape()
 parts={k:single(cut(push(face(v,-157),-34),tool),k) for k,v in tails.items()}
 assert not check(parts)
 for n,t in parts.items():
  b=rest[n[:-5]+'_bend']
  props=GProp_GProps();BRepGProp.VolumeProperties_s(b,props)
  q=props.CentreOfMass()
  dl=-a*((q.Y()-my)*sin(p)+q.Z()*cos(p))
  target=volume(tails[n])*(16-dl)/16
  assert abs(volume(t)-target)<.003,(n,volume(t),target)
 write('Feed-'+name+'.step',parts)
 assert len(load(dest/('Feed-'+name+'.step')))==len(parts)
 print('Feed verified',name)
for n,p in [('Side-S',90),('Compound',225),('Reverse-C',270),('Vertical-S',0)]:study(n,p)
