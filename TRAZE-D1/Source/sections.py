def block(parts,x,y):
 slab=box(x,y,-30,30,-30,30)
 return {k:one(op(v,slab,BRepAlgoAPI_Common)) for k,v in parts.items()}
SS=block({k:v for k,v in servicebase.items() if k.endswith('_straight')}|W,-150,-140)
RS=block(ext,-150,-140)
shifted={}
for k,v in SS.items():
 key=k+'_open'
 colors[key]=colors[k]
 shifted[key]=shift(v,0,-23,0)
for k,v in RS.items():shifted[k]=shift(v,0,23,0)
save('Pouch-sections',shifted)
from math import pi
cw=32.4*pi+6
spec=[('Wall_70D',cw,.10,'#DB602B'),('Cap_strip',15,.04,'#C33F20'),('Flap_A',7,.1,'#147C7F'),('Flap_B',7,.1,'#03ABA8'),('Fold_lip',1,.10,'#79E3CF'),('Edge_rail',1,.10,'#075459')]
flat={};y=0
dxf=['0','SECTION','2','HEADER','9','$INSUNITS','70','4','0','ENDSEC','0','SECTION','2','ENTITIES']
def line(layer,x1,y1,x2,y2):
 dxf.extend(['0','LINE','8',layer,'10',str(x1),'20',str(y1),'11',str(x2),'21',str(y2)])
for n,w,t,c in spec:
 flat[n]=box(0,250,y,y+w,0,t);colors[n]=c
 for a,b,i,j in [(0,y,250,y),(250,y,250,y+w),(250,y+w,0,y+w),(0,y+w,0,y)]:line('CUT_'+n,a,b,i,j)
 edges={'Wall_70D':[6,cw-6,cw/2-4,cw/2-3,cw/2+3,cw/2+4],'Cap_strip':[7.5],'Flap_A':[1],'Flap_B':[6]}.get(n,[])
 for u in edges:line('REFERENCE_ONLY',0,y+u,250,y+u)
 y+=w+5
save('Flat-coupon',flat)
dxf+=['0','ENDSEC','0','EOF']
(D/'Patterns'/'Coupon-250mm.dxf').write_text('\n'.join(dxf)+'\n')
with open(D/'Patterns'/'Coupon.csv','w') as out:
 w=csv.writer(out);w.writerow(['Component','Sample length mm','Width mm','Thickness mm'])
 for n,width,t,c in spec:w.writerow([n,250,round(width,4),t])
