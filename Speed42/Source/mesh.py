"""Interference screen for miter pair by local angular occupancy in the conical overlap region."""
import numpy as np,math as m
from pathlib import Path
R=4.5; N=18
pts=[]
for r in (4.03,4.23,4.36,4.50,4.64,4.76,4.89):
 a=m.acos(min(1,R*m.cos(m.radians(20))/r))
 half=m.pi/(2*N)-.010+m.sqrt(2)*(m.tan(m.radians(20))-m.radians(20)-m.tan(a)+a)
 pts.append((r/(2*R-r)*m.cos(half),r/(2*R-r)*m.sin(half)))
def width(r):
 angle=np.zeros_like(r)
 for (x,y),(X,Y) in zip(pts,pts[1:]):
  dx=X-x;dy=Y-y
  A=dx**2+dy**2; b=x*dx+y*dy
  t=(-b+np.sqrt(np.maximum(0,b*b-A*(x*x+y*y-r*r))))/A
  angle=np.where((t>=0)&(t<=1),np.arctan2(y+t*dy,x+t*dx),angle)
 return angle
# Normalize by distance down the output axis. q = |x|/|z| and u = |y|/|z|.
# Face ends are conservatively extended. Test whether any common drive phase places both teeth here.
minimum=1e6; tot=0; pitch=m.tau/N
for start in range(0,800,10):
 q=np.arange(800,1251)/1000; u=np.arange(start,start+10).reshape(-1,1)/1000
 ra=np.sqrt(q*q+u*u);rb=np.sqrt(1+u*u)/q
 valid=(ra<=4.854/4.146)&(rb<=4.854/4.146)
 if not np.any(valid):continue
 assert np.min(ra[valid])>4.03/4.97 and np.min(rb[valid])>4.03/4.97
 off=np.arctan(u)-np.arctan(u/q)
 margin=pitch/2-np.abs((off+pitch/2)%pitch-pitch/2)-width(ra)-width(rb)
 minimum=min(minimum,margin[valid].min());tot+=valid.sum()
print('Sampled cone positions, minimum phase clearance in degrees:',tot,m.degrees(minimum))
assert minimum>0
Path('Speed42/CAD/Miter-check.txt').write_text(f"""18:18, right-angle, counter-rotating. Normalized spatial grid with step 0.001 in both axes.
{tot} points in the overlapping cone range. At each point the summed tooth occupancy was screened against all coupled angular phases.
Smallest positive angular separation {m.degrees(minimum):.4f} degrees. Unloaded nominal geometry only.
This is a sampling check. Have the gear shop generate matched conjugate teeth and check contact, backlash and torque capacity.
""")
