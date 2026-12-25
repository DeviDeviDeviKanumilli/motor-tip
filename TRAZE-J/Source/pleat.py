import numpy as np,math,csv,json
from pathlib import Path
from math import pi,cos,sin
p=Path('TRAZE-J')
L=32.4*pi
# (x,r,normal-x,normal-r), following the direction of textile feed
stations=[(-4.3,5.67,0,-1)]
for i in range(13):
 t=i*pi/24
 stations.append((-3+2.58*sin(t),8.25-2.58*cos(t),sin(t),-cos(t)))
for r in (9,10,11,12,12.3):stations.append((-.42,r,1,0))
for i in range(1,13):
 t=i*pi/24
 stations.append((-3+2.58*cos(t),12.3+2.58*sin(t),cos(t),sin(t)))
for x,r in [(-4,14.88),(-7.7,14.88),(-9.45,12.18),(-12,12.18),(-16.28,12.18),(-16.75,12.56),(-17.02,13.26),(-18.24,14.35),(-20.1,14.35),(-26,15.3),(-30,15.9),(-31,16.05),(-32,16.2)]:stations.append((x,r,0,1))
def length(v):return np.linalg.norm(np.diff(v,axis=0),axis=1)
def section(st):
 x,r,dx,dr=st
 # A paired reverse pleat, with an uninterrupted sector for each reinforcement
 c=-.15 if r<8 else (-0.21 if dx>0.6 else (0 if r<13 else 0))
 R=r+dr*c
 a=min(0.18 if dr>0 and 0<=dx<.6 and r<14 else .21,max(0,(16.2-r)*.24))
 g=1.10
 pitch=pi*R
 A=pitch-g
 def form(d):
  def part(s,n):
   s,n=np.broadcast_arrays(s,n)
   return np.c_[s,n]
  t=np.linspace(0,pi,17)
  sn=np.vstack([part(np.linspace(0,A,101),a),
      part(A+a*.5*np.sin(t),a*.5*(1+np.cos(t)))[1:],
      part(np.linspace(A,A-d,101),0)[1:],
      part(A-d-a*.5*np.sin(t),-a*.5*(1-np.cos(t)))[1:],
      part(np.linspace(A-d,A,101),-a)[1:],
      part(np.linspace(A,pitch,17),-a*np.cos(t))[1:]])
  theta=(sn[:,0]-A/2)/R
  rr=R+dr*sn[:,1]
  xyz=np.c_[x+dx*(sn[:,1]+c),rr*np.cos(theta),rr*np.sin(theta)]
  return np.vstack([xyz[:-1],xyz*[1,-1,-1]])
 lo,hi=0,A
 for _ in range(33):
  d=(lo+hi)/2
  if length(form(d)).sum()<L:lo=d
  else:hi=d
 w=form(d)
 if not a:
  th=np.linspace(-A/2/R,2*pi-A/2/R,len(w));w=np.c_[np.full(len(th),x),r*np.cos(th),r*np.sin(th)]
 assert A-d>a/2 and (R+dr*a)*A/R>15
 return w,[x,r,dx,dr,c,R,a,A,d,(R+dr*a)*A/R,length(w).sum()]
if __name__=='__main__':
 ws,rows=zip(*(section(s) for s in stations))
 print('rows',len(rows),'first',rows[0],'max perimeter error',max(abs(r[-1]-L) for r in rows))
 with open(p/'Checks/Sections.csv','w') as f:
  w=csv.writer(f);w.writerow('x r normal_x normal_r center_offset R half_stack run backfold flat_lane perimeter'.split());w.writerows(rows)
 # Material coordinates, not fixed angular sectors
 u=np.linspace(0,L,1201)
 material=[]
 for w,row in zip(ws,rows):
  d=np.r_[0,length(w).cumsum()]; d*=L/d[-1]
  material.append(np.array([np.interp((u+0.5*row[9])%L,d,col) for col in w.T]).T)
 material=np.array(material)
 with open(p/'Release/Turn.obj','w') as f:
  f.write('o Full_width_mid_surface_mm\n')
  for x,y,z in material[:,:-1,:].reshape(-1,3):f.write(f'v {x:.6f} {y:.6f} {z:.6f}\n')
  for name in ('Wall','Seam','Pocket'):
   f.write('g '+name+'\n')
   for i in range(len(rows)-1):
    for j,t in enumerate(u[:-1]):
     if ('Pocket' if min(t,L-t)<4 else 'Seam' if abs(t-L/2)<7.5 else 'Wall')!=name:continue
     a=i*1200+j+1;b=i*1200+(j+1)%1200+1
     f.write(f'f {a} {b} {b+1200} {a+1200}\n')
 np.savez_compressed(p/'Checks/Turn.npz',surface=material,rows=rows)
 path=length(np.array(stations)[:,:2])
 lengths=np.linalg.norm(np.diff(material,axis=0),axis=2).sum(axis=0)
 print('paths',path.sum(),lengths.min(),lengths.max())
