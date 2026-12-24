"""Render native Rev C B-rep solids, including planar slices through the rolling lock."""
import cadquery as cq, csv
from pathlib import Path
out=Path('RevC2')
a=cq.Assembly.importStep(str(out/'Tip.step'))
P={};colors={}
for name,mat,_ in list(csv.reader(open(out/'bom.csv')))[1:]:
    v=a.objects[name]
    P[name]=(v.obj.val() if isinstance(v.obj,cq.Workplane) else v.obj,mat)
    colors[name]=''.join('%02x'%round(n*255) for n in v.color.toTuple()[:3]) if v.color else ('6398ab' if mat=='PETG' else 'bd8c50')
nx=P['Shaft0'][0].BoundingBox().xmin+1
def box(a,b,y,h,z,w):return cq.Solid.makeBox(b-a,h,w,(a,y-h/2,z-w/2))
def rot(s,t):return s.rotate((0,0,0),(1,0,0),t)

import vtkmodules.vtkRenderingOpenGL2
import vtkmodules.vtkRenderingCore as vtk
from PIL import Image,ImageDraw,ImageFont
from vtk.util.numpy_support import vtk_to_numpy
import sys
bg='#f3f6fa'; ink='#113246'; muted='#42647a'; teal='#007870'
def sheet(w,h):
    global page,draw
    page=Image.new('RGB',(w,h),bg)
    draw=ImageDraw.Draw(page)
def txt(x,y,s,size=26,c=ink,b=False,anchor='la'):
    fontfile='Arial Bold.ttf' if b else 'Arial.ttf'
    draw.text((x,y),s,font=ImageFont.truetype('/System/Library/Fonts/Supplemental/'+fontfile,size),fill=c,anchor=anchor)
def header(w,title,subtitle):
    draw.rectangle((0,0,w,124),fill=ink)
    txt(45,20,title,38,'white',True)
    txt(47,77,subtitle,24,'#b7d9e0')
    txt(w-50,39,'REV C.2',32,'#ffc17d',True,'ra')
def picture(mode,width,height,focus,eye,scale):
    w=vtk.vtkRenderWindow()
    w.SetOffScreenRendering(1)
    w.SetSize(width*2,height*2);w.SetMultiSamples(4)
    r=vtk.vtkRenderer();w.AddRenderer(r)
    r.SetBackground(243/255,246/255,250/255)
    for name,(s,_) in P.items():
        if mode=='long' and name.startswith(('Cartridge','Collar','Base_flange','Dome','Bellows','TX','RX','Rear_retention','Smalley','Bearing_bridge','Bearing_plate','Bulkhead')):
            s=s.cut(box(-63,100,0,60,15,30))
        if mode in ('cross','detail'):
            if not name.startswith(('Cartridge','Collar','Lock','Pin_keeper','Dowel')):continue
            if mode=='cross':
                s=s.intersect(box(-13.53,-13.47,0,42,0,42))
            else:
                s=rot(s,-45).intersect(box(-20,-6,15,14,0,.06))
        if mode=='split':
            if name.startswith(('RX','Lock','Collar','Dowel','Pin_keeper','Smalley')) or s.BoundingBox().xmin>0: continue
            if name=='Cartridge_1' or name=='Idler_journal':s=s.translate((0,0,25))
            if name.startswith('Service'):s=s.translate((0,0,43))
            if name.startswith('Crown'):s=s.translate((10,0,6 if name.endswith('1') else -6))
            if name.startswith('TX'):s=s.translate((10,0,0))
            if name.startswith('Rear_retention'):s=s.translate((-8,0,0))
        if mode=='drive':
            if name.startswith(('Cartridge','Collar','Rear_retention','Smalley','Bearing_bridge','Lock','Dowel','Pin_keeper','TX','RX')):continue
            if s.BoundingBox().xmin>0 or name.startswith(('Crown','Service','Index','Bearing_bridge','Smalley','Rear_retention')):continue
        if mode=='nip':
            if name.startswith(('Collar','Smalley')):continue
            if s.BoundingBox().xmin>nx or s.BoundingBox().xmax<nx:continue
            s=s.intersect(box(nx-.03,nx+.03,0,36,0,36))
        if not s.Solids() or s.Volume()<.00001:continue
        data=s.toVtkPolyData(.015,.09,normals=True)
        mapper=vtk.vtkPolyDataMapper();mapper.SetInputData(data);mapper.ScalarVisibilityOff()
        actor=vtk.vtkActor();actor.SetMapper(mapper)
        prop=actor.GetProperty()
        c=colors[name]
        if mode in ['cross','detail','nip'] and 'MR52' in name:c='d78732'
        prop.SetColor(*[int(c[i:i+2],16)/255 for i in (0,2,4)])
        prop.SetSpecular(.18);prop.SetSpecularPower(30);prop.SetAmbient(.26);prop.SetDiffuse(.76)
        r.AddActor(actor)
    cam=r.GetActiveCamera();cam.SetFocalPoint(*focus);cam.SetPosition(*eye)
    cam.SetViewUp(*((0,0,1) if mode=='split' else (0,1,0)));cam.ParallelProjectionOn();cam.SetParallelScale(scale)
    r.ResetCameraClippingRange();w.Render()
    filt=vtk.vtkWindowToImageFilter();filt.SetInput(w);filt.Update()
    arr=vtk_to_numpy(filt.GetOutput().GetPointData().GetScalars())
    im=Image.fromarray(arr.reshape(height*2,width*2,3)[::-1]).resize((width,height),Image.Resampling.LANCZOS)
    w.Finalize()
    return im
sheet(1800,1360)
header(1800,'Everting vine  /  Steering and retraction head','Ø38.1 mm   •   154 mm design envelope   •   Straight configuration')
page.paste(picture('iso',1800,500,(16,0,0),(147,74,250),35),(0,130))
txt(60,642,'Longitudinal cutaway',34,ink,True)
txt(1740,650,'Housing section with hardware retained',24,muted,False,'ra')
page.paste(picture('long',1800,530,(16,0,0),(19,12,250),25.7),(0,700))
for x,s in [(67,'Worm drive'),(445,'Rollers'),(605,'Rolling collar'),(862,'Winches'),(1207,'Bellows'),(1543,'Camera')]:txt(x,1248,s,23,ink,True)
txt(67,1305,'Gearbox and electronics shown as fit envelopes. Dimensions in mm.',23,muted)
page.save(out/'Review.png')
sheet(1800,1060)
header(1800,'Rolling lock  /  Bearing clearance','True CAD sections through x = −13.5 mm and the 45° bearing centreline   •   Bearings highlighted in amber')
page.paste(picture('cross',880,810,(-13.5,0,0),(230,0,0),21.2),(0,178))
page.paste(picture('detail',870,650,(-13.5,15.1,0),(-13.5,15.1,230),5.2),(906,201))
txt(40,148,'A    Transverse section',27,ink,True)
txt(937,148,'B    Radial section',27,ink,True)
def dim(x,y1,y2,label):
    y1,y2=sorted([526+(15.1-y)*62.5 for y in (y1,y2)])
    draw.line((x,y1,x,y2),fill=ink,width=3)
    for y in (y1,y2):draw.line((x-14,y,x+14,y),fill=ink,width=3)
    txt(x+25,(y1+y2)/2,label,22,ink,True,'lm')
dim(1341,11.8,12.8,'1.00 gap')
dim(1341,17.975,19.05,'1.075 wall on axis')
txt(930,862,'1.50 mm radial lock overlap',29,teal,True)
txt(930,914,'Minimum curved wall at pocket corners is 1.02 mm.',24,muted)
txt(930,957,'Recessed lips at R14.60   /   Rear shoulder at 45°.',24,muted)
txt(48,995,'Four MR52ZZ positions on R15.3, spaced 90° apart.',23,muted)
page.save(out/'Bearing_section.png')
sheet(1800,1580)
header(1800,'Service cartridge  /  Housing and drive','60 mm cartridge   •   34 mm right-angle motor   •   Four module 0.5 gears   •   Nominal center distance 8.10 mm')
page.paste(picture('split',1740,760,(-30,0,15),(24,-216,145),37),(30,137))
txt(52,162,'A    Split housing',27,ink,True)
txt(52,214,'Cover lifts along +Z',24,muted)
txt(52,255,'Retainers slide off axially',24,muted)
txt(52,895,'B    Pinion, idler and roller gears',27,ink,True)
txt(1085,895,'C    Roller shaft section',27,ink,True)
page.paste(picture('drive',1010,490,(-37,0,0),(-37,5,250),12.5),(20,960))
page.paste(picture('nip',700,530,(nx,0,0),(220,0,0),15.5),(1070,932))
txt(45,1468,'Ø3 drive shaft   /   Ø2 roller shafts',26,ink,True)
txt(45,1515,'The idler clears the 9 mm gearbox overhang.',23,muted)
txt(1080,1468,'Removable bearing bridge',26,ink,True)
txt(1080,1515,'Ø4.5 cores and Ø8.5 silicone sleeves at contact.',22,muted)
page.save(out/'Drive.png')
