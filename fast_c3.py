import cadquery as cq
a=cq.Assembly.importStep('RevC3/Tip.step')
def part(n):
 s=a.objects[n].obj
 return s.val() if isinstance(s,cq.Workplane) else s
v=part('Cartridge_1').translate((0,0,7)).intersect(part('Roller_M05_16T_1'))
for s in v.Solids():print('hit',s.Center().toTuple(),s.Volume())
