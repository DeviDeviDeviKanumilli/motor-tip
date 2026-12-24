import math as m,numpy as np
from math import *
exec(open('TRAZE-D/Source/gear.py').read().split('def bevel')[0])
def width(r,N,M):
 angle=np.zeros_like(r)
 pts=[(p*cos(h),p*sin(h)) for p,h in shape(N,M)]
 for (x,y),(X,Y) in zip(pts,pts[1:]):
  dx=X-x;dy=Y-y
  A=dx**2+dy**2; b=x*dx+y*dy
  t=(-b+np.sqrt(np.maximum(0,b*b-A*(x*x+y*y-r*r))))/A
  angle=np.where((t>=0)&(t<=1),np.arctan2(y+t*dy,x+t*dx),angle)
 assert np.min(angle)>0
 return angle*N
def tip(n,m):
 r,h,c,s=dims(n,m)
 return (r+.44*c)/(h-.44*s)
minimum=1e6;count=0
for start in range(0,1000,20):
 q=np.arange(600,1301)/1000; u=np.arange(start,start+20).reshape(-1,1)/1000
 ra=np.sqrt(q*q+u*u);rb=np.sqrt(1+u*u)/q
 valid=(ra<=tip(18,21))&(rb<=tip(21,18))
 if not np.any(valid):continue
 off=(21*np.arctan(u)-18*np.arctan(u/q))[valid]
 margin=pi-np.abs((off+pi)%tau-pi)-width(ra[valid],18,21)-width(rb[valid],21,18)
 minimum=min(minimum,margin.min());count+=valid.sum()
print(count,'sample positions, minimum separation in input degrees',degrees(minimum)/21)
assert minimum>0
