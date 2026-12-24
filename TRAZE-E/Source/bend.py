from OCP.BRepPrimAPI import BRepPrimAPI_MakeRevol
def push(f,d):
 return single(BRepPrimAPI_MakePrism(f,gp_Vec(d,0,0)).Shape())
def swing(v,x,L,a,sign,t=1):
 if a==0:return move(v,sign*L*t)
 g=gp_Trsf()
 g.SetRotation(gp_Ax1(Pt(x,0,L/a),Dir(0,-sign,0)),a*t)
 return BRepBuilderAPI_Transform(v,g,True).Shape()
def roll(f,x,L,a,sign):
 if a==0:return push(f,L*sign)
 return single(BRepPrimAPI_MakeRevol(f,gp_Ax1(Pt(x,0,L/a),Dir(0,-sign*(1 if a>0 else -1),0)),abs(a)).Shape())
# All rear routing profiles are invariant at the -49.3 station.
rear={};fixed=dict(mid);sections={}
for n,s in lines.items():
 fixed[n]=slab(s,A0,1)
 rear[n]=slab(s,-126,A0)
 sections[n]=face(rear[n],A0)
print('split lines')
def boot(a):
 nodes=[(0,18.95),(.85,18.95)]
 for j in range(4):
  x=1+4*j
  nodes.extend([(x,18.9),(x+1.55,15.0),(x+2.45,15.0),(x+4,18.9)])
 nodes.extend([(17.15,18.95),(18,18.95)])
 nodes=list(dict.fromkeys(nodes))
 def bell(d):
  q=BRepOffsetAPI_ThruSections(True,True,1e-6);q.CheckCompatibility(False)
  for x,r in nodes:
   rad=r-d
   if x in (0,18):rad=r-1.45 if d else r
   axis=Axis(Pt(J,0,0),Dir(1,0,0),Dir(0,1,0))
   wire=BRepBuilderAPI_MakeWire(BRepBuilderAPI_MakeEdge(gp_Circ(axis,rad)).Edge()).Wire()
   from OCP.TopoDS import TopoDS
   q.AddWire(TopoDS.Wire_s(swing(wire,J,front,a,1,x/front)))
  q.Build();return q.Shape()
 return single(cut(bell(0),bell(.88)))
def configure(deg,theta):
 a=radians(deg);b=radians(theta)
 reararc=lambda v:swing(v,A0,arc,a,-1)
 B={k:reararc(move(v,A0-B0)) for k,v in pod.items()}
 H={k:swing(v,J,front,b,1) for k,v in head.items()}
 route={}
 for k,f in sections.items():
  name=k+'_bend'
  put(route,name,roll(f,A0,arc,a,-1),colors[k])
  put(route,k+'_pod',reararc(rear[k]),colors[k])
 # The original rear fabric segment is extended at its free end to clear the pod.
 for k,v in rear.items():
  put(route,k+'_tail',reararc(push(face(v,-125),-16)),colors[k])
 link={}
 def sweep(v):return roll(face(v,A0),A0,arc,a,-1)
 put(link,'Torque_core',sweep(X(A0,A0+1,1.25,my)),gold)
 put(link,'Torque_liner',sweep(ring(A0,A0+1,3.70,1.45,my)),metal)
 put(link,'Reaction_braid',sweep(ring(A0,A0+1,4.95,3.70,my)),flex)
 # Cuff bonds to the annular shell on both ends. Centre chase reserved for a flexible harness.
 put(link,'Flex_neck',boot(b),flex)
 put(link,'Signal_bundle',roll(face(X(J,J+1,1.22),J),J,front,b,1),orange)
 return fixed,B,H,route,link
def test(d,t):
 M,B,H,R,L=configure(d,t)
 print('state',d,t,len(M|B|H|R|L))
 for a,b in [(B,M),(H,M),(L,None),(L,M|B|H|R),(B,R),(H,R)]:
  assert not check(a,b)
 return M,B,H,R,L
S=test(0,0)
