from math import hypot
def dims(N,M):
 module=.44; R=N*module/2; H=M*module/2; c=H/hypot(R,H);s=R/hypot(R,H)
 return R,H,c,s
def shape(N,M):
 R,H,c,s=dims(N,M)
 for f in [-.53,-.32,-.18,-.08,0,.08,.18,.27,.36,.46]:
  r=R+c*f
  a=acos(min(1,R*cos(radians(20))/r))
  yield r/(H-s*f),pi/(2*N)-.009+(tan(radians(20))-radians(20)-tan(a)+a)/c
def bevel(N,M):
 R,H,c,s=dims(N,M)
 prof=[]
 for j in range(N):
  a=2*pi*j/N
  flank=list(shape(N,M))
  prof.extend((rad,a-d) for rad,d in flank)
  prof.extend((rad,a+d) for rad,d in reversed(flank))
 loft=BRepOffsetAPI_ThruSections(True,True,1.e-6);loft.CheckCompatibility(False)
 for z in (2.5,5.6):loft.AddWire(polygon([(r*z*cos(a),r*z*sin(a),-z) for r,a in prof]))
 loft.Build()
 K=.76
 x,h=R-.49*c,H+.49*s
 y,g=R+.44*c,H-.44*s
 blank=Revol(Face(polygon([(r,0,-l) for r,l in [(0,h),(x,h),(y,g),(K*y,K*g),(K*x,K*h),(0,K*h)]])).Face(),gp_Ax1(Pt(),Dir(0,0,1))).Shape()
 tooth=op(loft.Shape(),blank,BRepAlgoAPI_Common)
 return join(tooth,Z(0,0,-7.12,-h+.18,2.45))
def gears():
 i=spin(spin(bevel(21,18),(0,0,1),pi/21),(0,1,0),pi/2)
 o=bevel(18,21)
 return {'Bevel_input_21T':shift(cut(i,cut(X(-8,1,1.52),box(-8,1,1.03,4,-3,3))),cx,my,0),'Bevel_output_18T':shift(cut(join(o,Z(0,0,-7.55,-7.,1.94)),Z(0,0,-8,1,1.5)),cx,my,0)}
G=gears()
def verify(new,rest):
 for n,v in new.items():
  assert len(list(solids(v)))==1 and BRepCheck_Analyzer(v).IsValid(),n
  print(n,bb(v))
  clashes={}
  for k,a in rest.items():
   if n==k:continue
   val=hit(v,a)
   if val>1e-5:clashes[k]=val
  print('intersections',clashes)
  assert not clashes
rig={k:v for k,v in base.items() if not k.startswith('Miter')}
verify(G,rig|G)
for n,v in G.items():export(v,'RFQ_'+n)
