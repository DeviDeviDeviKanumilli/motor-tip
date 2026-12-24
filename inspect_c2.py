"""Cut four orthographic slices directly from the assembly STEP."""
import cadquery as cq,os
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
out=Path(os.getenv('OUT','RevC2'))
model=cq.Assembly.importStep(str(out/'Tip.step'))
bg='#f2f6f7';ink='#142f40';blue='#4885a3';pale='#a2cbd5';amber='#ea9136';grey='#75868a'
sheet=Image.new('RGB',(2000,1520),bg)
draw=ImageDraw.Draw(sheet)
def label(x,y,text,size=30,color=ink):
    draw.text((x,y),text,font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',size),fill=color)
def cut(center,normal,ax,scale,location,colors):
    before=sheet.copy()
    face=cq.Face.makePlane(130,130,center,normal)
    mid=cq.Vector(*center)
    for name,color in colors.items():
        v=model.objects[name].obj
        v=v.val() if isinstance(v,cq.Workplane) else v
        for f in v.intersect(face).Faces():
            for j,w in enumerate([f.outerWire()]+f.innerWires()):
                points=[]
                for p in w.sample(max(90,int(w.Length()*18)))[0]:
                    q=(p-mid).toTuple()
                    points.append((location[0]+q[ax[0]]*scale,location[1]-q[ax[1]]*scale))
                draw.polygon(points,fill=color if j==0 else bg,outline=ink,width=2)
    x=0 if location[0]<1000 else 1000
    y=220 if location[1]<800 else 902
    panel=sheet.crop((x+45,y,x+955,y+535))
    sheet.paste(before,(0,0))
    sheet.paste(panel,(x+45,y))
draw.rectangle((0,0,2000,125),fill=ink)
label(52,30,'TRAZE   /   Rev C.2     •     Retention and clearance sections',48,'white')
label(56,160,'01     Pinion and housing',34)
label(1050,160,'02     Crown retention',34)
label(56,852,'03     Winch plate, looking along the axis',34)
label(1050,852,'04     Rear collar, one side of the groove',34)
cut((-34.5,0,0),(1,0,0),(2,1),18,(493,488),{'Cartridge_0':pale,'Cartridge_1':blue,'Worm_1218':grey,'Pinion_M05_16T':amber,'Z_output':ink})
cut((-5,.05,7.5),(0,1,0),(0,2),34,(1460,489),{'Cartridge_1':pale,'TX_crown_R2':blue,'TX_23p5_14p5':grey,'Crown_M1p6_1':amber})
cut((39.25,0,0),(1,0,0),(2,1),12,(480,1175),{'Base_flange':blue,'Bearing_plate':pale,**{'Plate_lock_M2_'+str(i):amber for i in range(3)},**{'Drum_'+str(i):grey for i in range(3)}})
cut((-18,-16.9,.08),(0,0,1),(0,1),105,(1520,1175),{'Collar_lower':blue,'Smalley_VSM_34_S02':amber})
label(55,789,'Minimum swept clearance 0.624 mm',26)
label(1050,789,'Rear land 1.73   /   radial wall 1.20   /   recess 0.30 mm',26)
label(55,1450,'3 × M2 × 5 on blind stops   /   1.175 mm floor',26)
label(1050,1450,'Smalley VSM-34-S02   /   0.86 wide   /   1.26 mm floor',26)
sheet.save(out/'Sections.png')
