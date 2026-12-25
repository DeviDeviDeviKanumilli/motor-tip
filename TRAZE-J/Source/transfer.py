from envelope import *
# clearance volume between the actual packed input and the pleated section
def fan():
 f=BRepOffsetAPI_ThruSections(True,True,1e-6)
 f.CheckCompatibility(False)
 for x,y,z,off,e in [(-13.5,1.16,4.371,-1.90,.18),(-10,2.68,4.53,-1.11,.55),(-7,4.39,4.84,-.38,.86),(-4.3,6.14,6.14,0,1)]:
  pts=[]
  for i in range(48):
   t=2*pi*i/48;u,v=cos(t),sin(t)
   def fun(z):return z/max(abs(u),abs(v)) if x==-13.5 else math.copysign(abs(z)**e,z)
   pts.append((x,y*fun(u),off+z*fun(v)))
  f.AddWire(polygon(pts))
 f.Build()
 return f.Shape()
if __name__=='__main__':
 d=hardware();F=fan()
 for n,s in d.items():
  v=hit(s,F)
  if v>1e-5:print(n,v,bb(op(s,F,BRepAlgoAPI_Common)))
 print('fan',volume(F))
