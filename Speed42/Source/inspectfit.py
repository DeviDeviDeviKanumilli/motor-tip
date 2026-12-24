from OCP.STEPControl import STEPControl_Reader
from OCP.TopAbs import TopAbs_SOLID
from OCP.TopExp import TopExp_Explorer
from OCP.GProp import GProp_GProps
from OCP.BRepGProp import BRepGProp
import csv
rd=STEPControl_Reader();print(rd.ReadFile('Procurement/CAD/Tip-Supplier.step'));rd.TransferRoots()
def volume(s):
 g=GProp_GProps();BRepGProp.VolumeProperties_s(s,g);return g.Mass()
def solids(s):
 ex=TopExp_Explorer(s,TopAbs_SOLID)
 while ex.More():
  yield ex.Current()
  ex.Next()
L=list(solids(rd.OneShape()))
names=[(n,'',v) for n,v in list(csv.reader(open('Procurement/CAD/Volumes.csv')))[1:]]
print(len(L),[(i,n,round(volume(sh),3),v) for i,((n,m,v),sh) in enumerate(zip(names,L)) if abs(volume(sh)-float(v))>.01][:10])
