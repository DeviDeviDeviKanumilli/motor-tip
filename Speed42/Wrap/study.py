from pathlib import Path
import math,json
source=Path('Speed42/Source')
exec((source/'validate.py').read_text().split('models=')[0])
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
exec('def bb(v):'+(source/'validate.py').read_text().split('def bb(v):')[1].split('service=[]')[0])
r=STEPControl_Reader();r.ReadFile(str(root/'Tip-42.step'));r.TransferRoots()
P=dict(zip([a[0] for a in list(csv.reader(open(root/'Volumes.csv')))[1:]],solids(r.OneShape())))
print('loaded',len(P))
