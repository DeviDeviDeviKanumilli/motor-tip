"""Render native Rev B B-rep solids, including planar slices through the rolling lock."""
from revb import *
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
    txt(w-50,39,'REV B',32,'#ffc17d',True,'ra')
def picture(mode,width,height,focus,eye,scale):
    w=vtk.vtkRenderWindow()
    w.SetOffScreenRendering(1)
    w.SetSize(width*2,height*2);w.SetMultiSamples(4)
    r=vtk.vtkRenderer();w.AddRenderer(r)
    r.SetBackground(243/255,246/255,250/255)
    for name,(s,_) in P.items():
        if mode=='long' and name.startswith(('Cartridge','Collar','Base_flange','Dome','Bellows','TX','RX','External','Bearing_plate','Bulkhead')):
            s=s.cut(box(-60,100,0,60,15,30))
        if mode in ('cross','detail'):
            if not name.startswith(('Cartridge','Collar','Lock','Pin_keeper','Dowel')):continue
            if mode=='cross':
                s=s.intersect(box(-13.53,-13.47,0,42,0,42))
            else:
                s=rot(s,-45).intersect(box(-20,-6,15,14,0,.06))
        if mode=='drive':
            if name.startswith(('Cartridge','Collar','External','Lock','Dowel','Pin_keeper','TX','RX')):continue
            if s.BoundingBox().xmin>0:continue
        if mode=='nip':
            if s.BoundingBox().xmin>-24.5 or s.BoundingBox().xmax<-24.5:continue
            s=s.intersect(box(-24.53,-24.47,0,36,0,36))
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
    cam.SetViewUp(0,1,0);cam.ParallelProjectionOn();cam.SetParallelScale(scale)
    r.ResetCameraClippingRange();w.Render()
    filt=vtk.vtkWindowToImageFilter();filt.SetInput(w);filt.Update()
    arr=vtk_to_numpy(filt.GetOutput().GetPointData().GetScalars())
    im=Image.fromarray(arr.reshape(height*2,width*2,3)[::-1]).resize((width,height),Image.Resampling.LANCZOS)
    w.Finalize()
    return im
sheet(1800,1360)
header(1800,'Everting vine  /  Steering and retraction head','Ø38.1 mm   •   145 mm design envelope   •   Straight configuration')
page.paste(picture('iso',1800,500,(20,0,0),(151,74,250),33),(0,130))
txt(60,642,'Longitudinal cutaway',34,ink,True)
txt(1740,650,'Housing section with hardware retained',24,muted,False,'ra')
page.paste(picture('long',1800,530,(20,0,0),(23,12,250),24),(0,700))
for x,s in [(67,'Worm drive'),(369,'Rollers'),(542,'Rolling collar'),(826,'Winches'),(1207,'Bellows'),(1543,'Camera')]:txt(x,1248,s,23,ink,True)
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
txt(930,957,'The nominal 1.25 mm includes bearing running space.',24,muted)
txt(48,995,'Four MR52ZZ positions on R15.3, spaced 90° apart.',23,muted)
page.save(out/'Bearing_section.png')
sheet(1800,880)
header(1800,'Retraction cartridge  /  Drive layout','Right-angle output and three 16-tooth module 0.5 gears   •   Section through x = −24.5 mm')
page.paste(picture('drive',1060,600,(-35,0,0),(-35,22,250),10.7),(0,170))
page.paste(picture('nip',700,620,(-24.5,0,0),(220,0,0),15.3),(1090,155))
txt(45,780,'N20 and worm gearbox envelope',26,ink,True)
txt(45,824,'Worm internals and shaft fixation require a supplier drawing.',22,muted)
txt(1100,780,'Four roller bearings',26,ink,True)
txt(1100,824,'Ø5.05 seats in the two PETG carrier walls.',22,muted)
page.save(out/'Drive.png')
