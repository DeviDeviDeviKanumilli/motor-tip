from OCP.TopAbs import TopAbs_FACE
from OCP.TopoDS import TopoDS
from OCP.BRepPrimAPI import BRepPrimAPI_MakePrism
from itertools import combinations
import re
def one(s):
 a=list(solids(s))
 assert len(a)==1 and BRepCheck_Analyzer(a[0]).IsValid(),len(a)
 return a[0]
def save(title,parts):
 for n,v in parts.items():assert BRepCheck_Analyzer(v).IsValid(),n
 print('saving',title,len(parts))
 write(title+'.step',parts)
 groups={}
 for n in parts:groups.setdefault(colors[n],[]).append(n)
 (src/(title+'.json')).write_text(json.dumps([dict(command='appearance.assign',params=dict(bodies=ns,color=c)) for c,ns in groups.items()]))
def sector(a,b,lo,hi,angle=0):return one(profile(.05+a,.05+b,(hi-lo)/16.2,angle+(hi+lo)/32.4))
def add(k,s,c):
 textiles[k]=one(s);colors[k]=c
textiles={}
add('Seam_lap',sector(0,.10,-3,3,pi),'#9B3320')
add('Seam_cap',sector(.10,.14,-7.5,7.5,pi),'#C33F20')
add('Pouch_inner_flap',sector(0,.10,-4,3),'#11797C')
add('Pouch_outer_flap',sector(.10,.20,-3,4),'#00ADAC')
add('Pouch_weld_rail',sector(0,.10,3,4),'#075459')
add('Pouch_lip',sector(.20,.30,-3,-2),'#79E3CF')
P={k:v for k,v in orig.items() if k not in ['Seam_return','Pouch_return']}|textiles
print('new pieces',list(textiles))
def endface(v,x):
 a=TopExp_Explorer(v,TopAbs_FACE);faces=[]
 while a.More():
  f=TopoDS.Face_s(a.Current());b=bb(f)
  if abs(b[0]-x)<1e-5 and abs(b[3]-x)<1e-5:faces.append(f)
  a.Next()
 assert len(faces)==1,len(faces)
 return faces[0]
soft={k:v for k,v in P.items() if k.startswith(('Inversion','Seam','Pouch','Folded','Gather'))}
leads={k:v for k,v in P.items() if '_lead_' in k}
def extend(parts,x):
 a={}
 for k,v in parts.items():
  if k=='Gather_transition':continue
  f=endface(v,-125)
  s=one(BRepPrimAPI_MakePrism(f,gp_Vec(x+125,0,0)).Shape())
  n=k+'_straight';a[n]=s;colors[n]=colors[k]
 return a
ext=extend(soft|leads,-3000)
print('straight',len(ext))
def mesh(parts):
 m=D/'Meshes';m.mkdir(exist_ok=True)
 for n,v in parts.items():
  BRepMesh_IncrementalMesh(v,.018,False,.09,True)
  w=StlAPI_Writer();w.ASCIIMode=False;assert w.Write(v,str(m/(n+'.stl')))
mesh(textiles)
save('Textile',soft)
save('D1-tip',P)
save('Deployed-3m',P|ext)
