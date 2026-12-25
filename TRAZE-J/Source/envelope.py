from shared import *
from pleat import *
def sweep(extra=0,skip=0):
 rows=np.load(p/'Checks/Turn.npz')['rows']
 edges=[]
 for sign in (-1,1):
  line=[]
  for x,r,dx,dr,c,R,a,A,d,w,l in rows[skip:]:
   n=c+sign*(a+.05+extra)+(.30 if sign==1 else 0)
   line.append((x+dx*n,r+dr*n,0))
  edges+=line if sign==-1 else line[::-1]
 v=Revol(Face(polygon(edges)).Face(),gp_Ax1(Pt(),Dir(1,0,0)),2*pi).Shape()
 assert BRepCheck_Analyzer(v).IsValid()
 return v
def hardware():
 d=get('TRAZE-I/Release/Straight.step','TRAZE-I/Checks/Straight.json')
 return {n:s for n,s in d.items() if not n.startswith(('Folded','Gather','Pouch','Seam','Inversion')) and bb(s)[0]<1 and bb(s)[3]>-32}
if __name__=='__main__':
 parts=hardware()
 for extra in (0,.08):
  v=sweep(extra);print('margin',extra)
  for n,b in parts.items():
   z=hit(v,b)
   if z>1e-5:print(n,z)
