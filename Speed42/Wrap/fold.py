t=.10
R=[.19,.19,.12,.12,.27,.12]
gap=sum(R)+.15
U=[-gap+R[0]]
for i in range(5):U.append(U[-1]+R[i]+R[i+1]+.06)
L=(pi*(32.5-t)/2-pi*(gap-t/2))/6
h=L/2+.43
print('section',gap,L,h,U)
for i,y in enumerate([-4.05,4.05]):
 s=cut(Z(nx,y,-7.23,3.37,4.25),Z(nx,y,-8,6,1.75),box(-25,-13,-gap if not i else -10,10 if not i else gap,-9,5))
 P['Installed_silicone_'+str(i)]=next(solids(s))
stations=[(-125,5.95,0),(-49,5.95,0),(-44,5.5,-.5),(-36,4.50,-1.4),(-31,4.25,-1.82),(-29.15,3.16,-1.90),(-25.5,2.75,-1.90),(nx-4.72,1.06,-1.9),(nx-3.5,0,-1.9),(-13.5,0,-1.9),(-9,0,-.91),(-6,0,0),(-5,0,0)]
def loft(fn):
 a=BRepOffsetAPI_ThruSections(True,True,1e-6);a.CheckCompatibility(False)
 for x,y,z in stations:a.AddWire(fn(x,y,z))
 a.Build();return a.Shape()
def rect(x,y,z):
 a=BRepBuilderAPI_MakeWire()
 pts=[Pt(x,y+j*gap,z+k*h) for j,k in [(-1,-1),(1,-1),(1,1),(-1,1),(-1,-1)]]
 for p,q in zip(pts,pts[1:]):a.Add(BRepBuilderAPI_MakeEdge(p,q).Edge())
 return a.Wire()
env=loft(rect)

for n in ['Installed_silicone_0','Installed_silicone_1']:
 v=collisions(P[n],[n])
 print(n,v)
 if v:errors[n]=v
v=collisions(env)
print('bundle envelope',v)
if v:errors['pack']=v
def section(x,y,z,a):
 w=BRepBuilderAPI_MakeWire()
 def pt(u,v):return Pt(x,y+u,z+v)
 def line(p,q):w.Add(BRepBuilderAPI_MakeEdge(p,q).Edge())
 def arc(p,m,q):w.Add(BRepBuilderAPI_MakeEdge(GC_MakeArcOfCircle(p,m,q).Value()).Edge())
 for side in [1,-1]:
  for i in (range(6) if side==1 else reversed(range(6))):
   u=U[i];ai=R[i]-a
   d=(-1)**i
   v=u-side*d*ai
   b=side*d*L/2
   line(pt(v,-b),pt(v,b))
   if i+side in range(6):
    c=(v+U[i+side]+side*d*(R[i+side]-a))/2
    arc(pt(v,b),pt(c,b+side*d*abs(c-v)),pt(2*c-v,b))
   else:arc(pt(v,b),pt(u,b-ai),pt(2*u-v,b))
 assert w.IsDone()
 return w.Wire()
def tube(a):return loft(lambda x,y,z:section(x,y,z,a))
tail=cut(tube(0),tube(t))
assert len(list(solids(tail)))==1
tail=next(solids(tail))
print('tail',volume(tail),BRepCheck_Analyzer(tail).IsValid())
assert BRepCheck_Analyzer(tail).IsValid()

P['Folded_tube']=tail
for k,i,d,width in [('Seam_pass_A',0,.14,7.5),('Seam_pass_B',1,.14,7.5),('Pouch_pass',4,.30,7.8)]:
 def strip(x,y,z):
  w=BRepBuilderAPI_MakeWire()
  pts=[Pt(x,y+U[i]+j*d/2,z+l*width/2) for j,l in [(-1,-1),(1,-1),(1,1),(-1,1),(-1,-1)]]
  for p,q in zip(pts,pts[1:]):w.Add(BRepBuilderAPI_MakeEdge(p,q).Edge())
  return w.Wire()
 P[k]=loft(strip)
 assert BRepCheck_Analyzer(P[k]).IsValid() and hit(P[k],tail)<1e-6
print('fold complete',errors)
