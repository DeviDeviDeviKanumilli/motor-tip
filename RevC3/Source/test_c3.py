"""Read back the manufacturing solids. Measure the material intervals on each drill axis."""
import cadquery as cq
from pathlib import Path
from math import radians,sin,cos
out=Path('RevC3')
def read(n):return cq.importers.importStep(str(out/('Foaming LW-PEBA' if n=='Bellows' else 'Rigid PETG')/(n+'.step'))).val()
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
    probe(plate,(39.25,0,0),(0,cos(t),sin(t)),[(12.825,14.60)],'Plate floor '+str(deg))
for name,sign in [('lower',-1),('upper',1)]:
    shell=read('Collar_'+name)
    probe(shell,(-18.55,0,0),(0,sign,0),[(15.18,16.44)],'Ring floor '+name)
    probe(shell,(-20,sign*16.72,0),(1,0,0),[(0,1.02)],'Ring rear land '+name)
    probe(shell,(-18.12,sign*16.72,0),(-1,0,0),[(.86,1.88)],'Across groove to land '+name)
(out/'Section_checks.txt').write_text('Manufacturing STEP line probes in mm. Intervals measured along local probes.\n'+'\n'.join(report)+'\n')
# Verify the lead exit, tool access, drive socket, knot ports and collar feed paths on the shop geometry.
def free(shape,tool):
    assert shape.intersect(tool).Volume()<1e-5
def X(a,b,r,z):return cq.Solid.makeCylinder(r,b-a,(a,0,z),(1,0,0))
for n in ['Collar_lower','Collar_upper','Base_flange']:
    free(read(n),X(2.3,7.4,1.249,7.6))
for j in range(3):
    a=120*j
    free(read('Dome'),cq.Solid.makeCylinder(1.849,10,(82,10.61,0),(0,1,0)).rotate((0,0,0),(1,0,0),a))
    free(read('Bellows'),cq.Solid.makeCylinder(.874,30,(43.95,13.05,0),(1,0,0)).rotate((0,0,0),(1,0,0),a))
    drum=cq.importers.importStep(str(out/'Machined'/('Winch_drum_'+str(j)+'.step'))).val()
    free(drum,cq.Solid.makeCylinder(.399,6,(39.2,10.05,-3)).rotate((0,0,0),(1,0,0),a))
for a in (45,135,225,315):
    shell=read('Collar_upper' if a in [45,315] else 'Collar_lower')
    free(shell,cq.Solid.makeCylinder(.959,22,(-13.5,15.3,-3.14)).rotate((0,0,0),(1,0,0),a))
from math import pi
for n in ['Roller_core_0','Roller_core_1']:
    b=read(n).BoundingBox()
    assert abs(b.zlen-10.6)<.001 and abs(b.xlen-3.5)<.001
    assert abs(read(n).Volume()-pi*10.60*(1.75**2-1))<.001
with open(out/'Section_checks.txt','a') as f:
    print('Passed Ø2.498 RX outlet to board bay, three Ø3.698 knot accesses, three Ø1.748 bellows paths, three Ø0.798 drum tie bores, four Ø1.918 collar pin pilot paths and both SolidCraft roller extents and volumes.',file=f)
# Use the generator's miter geometry to measure material outboard of the chase.
src=(Path(__file__).parent/'revc3.py').read_text()
from math import sqrt
exec(src[src.index('way=['):src.index('# Bonded-in')])
strip=channel(way,-.75,1.75,1.50).intersect(cq.Solid.makeBox(57.55,30,5,(-61,-20,-2)))
miss=strip.cut(read('Cartridge_0')).cut(read('Cartridge_1'))
print('Outward 1 mm missing stock',miss.Volume(),[(s.Center().toTuple(),s.Volume()) for s in miss.Solids()])
assert miss.Volume()<1e-5
with open(out/'Section_checks.txt','a') as f:
 print('Continuous 1.00 wall strip verified in production cartridge solids over full 1.50 chase height, X −61 to −3.45.',file=f)
