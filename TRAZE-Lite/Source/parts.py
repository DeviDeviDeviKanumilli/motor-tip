"""Extract custom design solids from the verified base, preserving common datums."""
from kernel import *
index=json.load(open(D/'Checks/Base.json'))['bodies']
shapes=read(dest/'Base.step')
custom=['Monocoque','Lift_off_cover','Storage_rack','Reel_core','Display_stand','Outlet_flange','Inlet_grille','Display_frame','Port_dust_cap','Motor_saddle','Liquid_bracket','Pack_tray','Panel','Nozzle']
(dest/'Parts').mkdir(exist_ok=True)
for s,r in zip(shapes,index,strict=True):
 n=r['name']
 if n in custom:
  assert math.isclose(volume(s),r['volume_mm3'],rel_tol=.0001,abs_tol=.05)
  write('Parts/'+n+'.step',{n:s})
  assert len(load(dest/'Parts'/(n+'.step')))==1
assert all((dest/'Parts'/(n+'.step')).exists() for n in custom)
print('verified',custom)
