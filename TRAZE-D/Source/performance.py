import csv,math
from pathlib import Path
D=Path('TRAZE-D')
with (D/'Drive-check.csv').open('w',newline='') as f:
 w=csv.writer(f)
 w.writerow(['stack mm','gearbox rpm','slip percent','efficiency percent','effective diameter mm','feed mm/s','combined kgf cm','meets assumed 42 and 0.55'])
 for h in [2.32,2.52,2.72,2.92]:
  for rpm in [140,133,126]:
   for slip in [0,.05,.10,.15]:
    for eff in [.72,.65,.60]:
     v=math.pi*(8.1-h)*rpm/60*21/18*(1-slip)
     torque=1.01*eff*18/21
     w.writerow([h,rpm,round(100*slip),round(100*eff),round(8.1-h,3),round(v,3),round(torque,4),v>=42 and torque>=.55])
