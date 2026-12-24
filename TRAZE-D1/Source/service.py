# Separate stationary routing example, all dimensions in mm.
from math import atan2,acos,hypot
def raised(sign,R,seat,free):
 x=-3000;cy=18.54;th=3/16.2
 y=seat*cos(th);z=seat*sin(th)
 dist=hypot(y-cy,z)
 # Straight tangent from the attachment edge, followed by an arc over the hose.
 phi=atan2(z,y-cy)-acos(R/dist)
 angle=phi-(free-math.sqrt(dist**2-R**2))/R
 print('flap',sign,phi,angle)
 def path(d):
  return [(x,y+d*cos(phi),sign*(z+d*sin(phi)))]+[(x,cy+(R+d)*cos(a),sign*(R+d)*sin(a)) for a in (phi,(phi+angle)/2,angle)]
 a,b=path(0),path(.10)
 w=BRepBuilderAPI_MakeWire()
 def edge(p,q):w.Add(BRepBuilderAPI_MakeEdge(Pt(*p),Pt(*q)).Edge())
 def arc(p,q,r):w.Add(BRepBuilderAPI_MakeEdge(GC_MakeArcOfCircle(Pt(*p),Pt(*q),Pt(*r)).Value()).Edge())
 edge(a[0],a[1]);arc(*a[1:]);edge(a[3],b[3]);arc(*b[:0:-1]);edge(b[1],b[0]);edge(b[0],a[0])
 return one(BRepPrimAPI_MakePrism(Face(w.Wire()).Face(),gp_Vec(2875,0,0)).Shape())
def rail(lo,hi,h):return one(cut(spin(C(Axis(Pt(-3000,0,0),Dir(1,0,0),Dir(0,1,0)),16.25+h,2875,(hi-lo)/16.2).Shape(),(1,0,0),lo/16.2),X(-3001,-124,16.25)))
W={'PTFE_4x2':one(cut(X(-3000,-63,2,18.54),X(-3001,-62,1,18.54))),'Open_left':raised(-1,2.03,16.25,6),'Open_right':raised(1,2.145,16.35,6),'Bond_left':rail(-4,-3,.10),'Bond_right':rail(3,4,.20)}
for side in ['left','right']:
 W['Bond_'+side]=one(cut(W['Bond_'+side],W['Open_'+side]))
for k in W:colors[k]='#F1EACF' if k=='PTFE_4x2' else '#098E8C'
servicebase=P|{k:v for k,v in ext.items() if not k.startswith('Pouch_') or k=='Pouch_pass_straight'}
issues=[]
for k,v in W.items():
 for n,s in (servicebase|W).items():
  if n==k:continue
  d=hit(v,s)
  if d>1e-5:issues.append((k,n,d))
print('issues',issues)
assert not issues
save('Hose-stationary',servicebase|W)
