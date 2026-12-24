"""Read back the manufacturing solids. Measure the material intervals on each drill axis."""
import cadquery as cq
from pathlib import Path
from math import radians,sin,cos
out=Path('RevC2')
def read(n):return cq.importers.importStep(str(out/'Rigid PETG'/(n+'.step'))).val()
report=[]
def probe(obj,point,direction,expected,tag):
    a=cq.Vector(point);v=cq.Vector(direction)
    axis=cq.Edge.makeLine(a,a+v*22)
    segments=obj.intersect(axis).Edges()
    spans=sorted(tuple(sorted((p.Center()-a).dot(v) for p in seg.Vertices())) for seg in segments)
    print(tag,spans)
    for lo,hi in expected:
        assert any(abs(low-lo)<.0001 and abs(high-hi)<.0001 for low,high in spans),tag
        report.append(f'{tag}   {lo:.3f} to {hi:.3f}   material {hi-lo:.3f} mm')
cap=read('TX_crown_R2')
for i,z in enumerate([-1,1]):
    probe(read('Cartridge_'+str(i)),(-4.86,0,0),(0,0,z),[(9.3,10.64)],'Crown blind floor '+str(i))
    probe(cap,(-6.2,0,0),(0,0,z),[(13.1,14.3)],'Sleeve radial '+str(i))
    probe(cap,(-7.5,0,z*13.6),(1,0,0),[(0,1.73)],'Sleeve rear land '+str(i))
plate=read('Bearing_plate')
for deg in [60,180,300]:
    t=radians(deg)
    probe(plate,(39.25,0,0),(0,cos(t),sin(t)),[(12.825,14.0)],'Plate floor '+str(deg))
for name,sign in [('lower',-1),('upper',1)]:
    shell=read('Collar_'+name)
    probe(shell,(-18.55,0,0),(0,sign,0),[(15.18,16.44)],'Ring floor '+name)
    probe(shell,(-20,sign*16.72,0),(1,0,0),[(0,1.02)],'Ring rear land '+name)
    probe(shell,(-18.12,sign*16.72,0),(-1,0,0),[(.86,1.88)],'Across groove to land '+name)
(out/'Section_checks.txt').write_text('Manufacturing STEP line probes in mm. Intervals measured along local probes.\n'+'\n'.join(report)+'\n')
