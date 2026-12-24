from pathlib import Path
exec(Path('TRAZE-D/Source/start.py').read_text())
# Bounds enclose all angles of the new bevel blanks. The mating gears are tested via sweep.py.
sweeps=[
 ('input',join(X(-41.62,-38.25,2.45,my),X(-38.90,-37.25,4.91,my))),
 ('output',join(Z(cx,my,-7.55,-7.11,1.94),Z(cx,my,-7.12,-4.83,2.45),Z(cx,my,-4.96,-3.26,4.30)))]
for label,envelope in sweeps:
 hits={}
 for n,a in base.items():
  if n.startswith('Miter_') or n==('GMP16_D_output' if label=='input' else 'Cross_spindle_16T'):continue
  val=hit(envelope,a)
  if val>1e-5:hits[n]=val
 print(label,'swept clearance envelope overlaps in mm³',hits)
