from pleat import *
p=Path('TRAZE-J')
s='''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 590" width="1100" height="590" style="background:white;font-family:Arial">'''
def txt(x,y,t,size=18,col='#183040',anchor='start'):
 global s
 s+=f'<text x="{x}" y="{y}" font-size="{size}" fill="{col}" text-anchor="{anchor}" font-weight="600">{t}</text>'
def line(d,c='#759293',w=1):
 global s
 s+=f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"/>'
txt(44,52,'TRAZE J   /   Chamber and fabric path',30)
txt(44,102,'01    Chamber lid removed',22)
txt(640,102,'02    Fabric at the crown bore',22)
s+='<g transform="translate(250 312) scale(2.76 -2.76)">'
for x,y,w,h,r,c in [(-80,-50,185,100,7,'#345967'),(-70.95,-40.95,166.9,81.9,7.95,'#162d38'),(-70.63,-40.63,166.26,81.26,7.63,'#ff9940'),(-69.16,-39.16,163.32,78.32,6.16,'#162d38'),(-68.85,-38.85,162.7,77.7,5.85,'#345967'),(-68,-38,161,76,5,'#f1f5f5')]:
 s+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>'
for x,y in [(x,y)for x in [-74.6,-31,12,55,99.6] for y in [-44.6,44.6]]+[(-74.6,0),(99.6,0)]:
 s+=f'<circle cx="{x}" cy="{y}" r="2.5" fill="white"/>'
s+='</g>'
txt(285,299,'161 × 76 mm opening',20,'#345967','middle')
txt(285,329,'12 blind M5 seats',18,'#345967','middle')
txt(285,499,'Captured perimeter seal',19,'#aa5208','middle')
line('M285 475V422','#aa5208',2)
s+='<g transform="translate(842 309) scale(26 -26)">'
s+='<circle r="6.73" fill="none" stroke="#345967" stroke-width=".96"/>'
u,_=section(stations[0])
line('M'+' L'.join('%.5f %.5f'%tuple(r) for r in u[:,1:]),'#c75c0e',.10)
for start,wd,t,col in [(0,8,.30,'#008579'),(348,15,.14,'#b42750')]:
 R=5.61-.05-t/2
 a=np.linspace(-wd/2/5.61,wd/2/5.61,130)+pi*(start>0)
 line('M'+' L'.join('%.5f %.5f'%(R*cos(x),R*sin(x))for x in a),col,t)
s+='</g>'
txt(842,283,'101.79 mm',25,'#183040','middle')
txt(842,308,'wall perimeter',17,'#183040','middle')
txt(842,343,'Ø12.50 mm bore',17,'#345967','middle')
txt(735,377,'15 mm seam',15,'#b42750')
txt(855,377,'8 mm pouch',15,'#008579')
line('M733 372L705 345','#b42750',1.5)
line('M951 373L978 345','#008579',1.5)
line('M44 530H1056','#d3dddf')
txt(44,562,'Unpressurized fit study',17)
txt(1056,562,'Top view and section shown at different scales',15,'#56707a','end')
s+='</svg>'
(p/'Views/Details.svg').write_text(s)
