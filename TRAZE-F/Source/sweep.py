"""Evaluate the Rev F planar circular-arc model in two independent bend planes."""
from pathlib import Path
import numpy as np, csv, json, math
dest=Path(__file__).resolve().parents[1]/'Checks'
g={b['name']:b for b in json.load(open(Path('TRAZE-E/Validation/Straight-measurements.json')))['bodies']}
assert len(g)==164 and all(b['closed'] for b in g.values())
def bbox(k):
 b=g[k]['bbox'];return np.array([b['min'],b['max']])
x0,x1=bbox('Torque_core')[:,0];x2,x3=bbox('Signal_bundle')[:,0]
L=x1-x0;F=x3-x2
assert np.allclose([x0,x1,x2,x3],[-81.3,-49.3,10.35,28.35])
def region(k):
 lo,hi=bbox(k)[:,0]
 if hi<=x0+1e-5:return 'pod'
 if lo>=x3-1e-5:return 'steering'
 if lo>=x1-1e-5 and hi<=x2+1e-5:return 'mid'
 if lo>=x0-1e-5 and hi<=x1+1e-5:return 'bridge'
 if lo>=x2-1e-5 and hi<=x3+1e-5:return 'neck'
 raise ValueError(k)
origin=np.array(g['Torque_core']['center_of_mass'][1:])
def extent(k):return np.linalg.norm(abs(bbox(k)[:,1:]-(origin if region(k) in ('bridge','pod') else 0)).max(axis=0))
bounds={n:max(extent(k) for k in g if region(k)==n) for n in ['pod','steering','bridge','neck']}
def planecheck(label,length,angles,side,face):
 # Rotation about axis perpendicular to axial and radial bend directions.
 deg=np.r_[0,np.repeat(angles,360)]
 azi=np.r_[0,np.tile(np.arange(360),len(angles))]
 a=np.radians(deg);p=np.radians(azi)
 di=np.array([np.sin(p),np.cos(p)]).T
 limits=[]
 for k in g:
  if region(k)!=label:continue
  pts=bbox(k)
  if side<0:pts[:,1:]-=origin
  depth=min((pts[:,0]-face)*side)
  radial=(np.maximum(di*pts[0,1:],di*pts[1,1:])).sum(axis=1)
  limits.append(length*np.sinc(a/np.pi)+depth*np.cos(a)-radial*np.sin(a))
 return deg,azi,a,di,np.min(limits,axis=0)
dr,pr,a,u,gap=planecheck('pod',L,[8,16,24,32],-1,x0)
df,pf,b,v,fgap=planecheck('steering',F,[6,12,18,24],1,x3)
def delta(name):
 yz=g[name]['center_of_mass'][1:]
 return -a*(u@(yz-origin))
d=delta('Torque_core')
chord=(L+d)*np.sinc(a/(2*np.pi))
axgap=(x2-x1)+gap[:,None]+fgap[None,:]
assert gap.min()>0 and fgap.min()>0 and axgap.min()>0
assert bounds['bridge']<L/a.max() and bounds['neck']<F/b.max()
ang=np.degrees(np.arccos(np.clip(np.cos(a)[:,None]*np.cos(b)[None,:]-np.sin(a)[:,None]*np.sin(b)[None,:]*(u@v.T),-1,1)))
def report(name,heads,rows):
 with (dest/name).open('w',newline='') as f:
  w=csv.writer(f);w.writerow(heads);w.writerows(rows)
report('Rear.csv',['rear_deg','azimuth_deg','rigid_axial_lower_bound_mm','core_path_mm','core_change_mm','core_chord_mm','chord_exceeds_32','TX0_change_mm','TX1_change_mm','fold_centroid_change_mm'],zip(dr,pr,gap,L+d,d,chord,chord>L+1e-6,delta('TX_lead_0_bend'),delta('TX_lead_1_bend'),delta('Folded_tube_bend')))
report('Front.csv',['front_deg','azimuth_deg','rigid_axial_lower_bound_mm'],zip(df,pf,fgap))
rows=[]
for i in range(360):
 for rel in [0,45,90,135,180]:
  j=(i+rel)%360;ii=len(dr)-360+i;jj=len(df)-360+j
  rows.append([i,j,rel,ang[ii,jj],axgap[ii,jj],L+d[ii],chord[ii]])
report('Combined-limits.csv',['rear_azimuth','front_azimuth','relative_deg','net_heading_deg','end_groups_axial_lower_bound_mm','shaft_path_mm','shaft_chord_mm'],rows)
result={'poses':int(axgap.size),'S_cases':360*16,'rear_bound':float(gap.min()),'front_bound':float(fgap.min()),'end_groups_bound':float(axgap.min()),'conservative_radial_bounds':{k:float(t) for k,t in bounds.items()},'shaft_change':float(d.max()),'chord':float(chord.max()),'wire0':float(delta('TX_lead_0_bend').max()),'wire1':float(delta('TX_lead_1_bend').max()),'rear_overlength':int((chord>L+1e-6).sum()),'overlength_32':int(((chord>L+1e-6)&(dr==32)).sum()),'net_max_deg':float(ang.max())}
print(result);(dest/'Results.json').write_text(json.dumps(result,indent=2))

assert np.max(abs(d))<1e-9 and np.all(chord<=32.000001)
theta=np.radians(32)
result.update(S_failures=int(np.count_nonzero(chord>L+1e-6)*4),fold_travel=float(theta*(5.95-origin[0])),skin_travel=float(theta*(16.25-origin[0])),fold_edge_relative=float(theta*math.hypot(4.371,1.16)),skin_differential=float(32.5*theta))
for y in [0,.1,.2,.5,1,2]:
 print('axis error',y,'maximum path error',theta*y)
report('Axis-sensitivity.csv',['neutral_axis_error_mm','worst_path_error_mm'],[(e,theta*e) for e in [0,.05,.1,.2,.5,1,2]])
report('Route-travel.csv',['body','centroid_travel_plus_minus_mm','bbox_point_upper_bound_mm'],[(n,theta*np.linalg.norm(np.array(g[n]['center_of_mass'][1:])-origin),theta*extent(n)) for n in g if region(n)=='bridge'])
print(result)
(dest/'Results.json').write_text(json.dumps(result,indent=2))
