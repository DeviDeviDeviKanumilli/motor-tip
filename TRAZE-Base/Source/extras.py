from build import *
for name,classes in [('Pump',['Air_supply']),('Reel',['Payout','Outlet']),('Liquid',['Liquid_module'])]:
 save(name,{n:s for n,s in P.items() if grp[n] in classes})
