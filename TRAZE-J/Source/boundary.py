from shared import *
d=get(dest/'Chamber.step',root/'Checks/Chamber.json')
def voids(openport=False):
 stock=box(-110,160,-75,70,-10,185)
 for name,v in d.items():stock=cut(stock,v)
 # digital plugs, only for cavity connectivity test
 for x,y in [(-46,-15),(5,-15),(54,-15),(56,19),(-43,20)]:
  stock=cut(stock,Z(x,y,158,161,3))
 stock=cut(stock,X(-92,-89,2.5,7.5,110),shift(Y(-10,-55,-37,4),0,0,81.5))
 if not openport:stock=cut(stock,X(146,149,13,0,83))
 found=[(volume(s),bb(s)) for s in solids(stock) if hit(s,box(-5,5,-5,5,55,65))>100]
 assert len(found)==1
 print('open port',openport,found)
 assert (found[0][1][0]<-100)==openport
voids()
voids(True)
