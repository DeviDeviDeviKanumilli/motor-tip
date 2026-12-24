import vtkmodules.vtkRenderingOpenGL2
import vtkmodules.vtkRenderingCore as vtk
from vtkmodules.vtkIOGeometry import vtkSTLReader
from vtkmodules.vtkFiltersCore import vtkPolyDataNormals
from vtk.util.numpy_support import vtk_to_numpy
from PIL import Image
from pathlib import Path
import csv,json,numpy as np
out=Path('RevC3')
dst=out/'Views'
dst.mkdir(exist_ok=True)
w=vtk.vtkRenderWindow()
w.SetOffScreenRendering(1)
w.SetSize(1060,610);w.SetMultiSamples(4)
r=vtk.vtkRenderer();w.AddRenderer(r); r.SetBackground(1,1,1)
info={}
for name,mat,*_ in list(csv.reader(open(out/'Print_list.csv')))[1:]:
    rd=vtkSTLReader();rd.SetFileName(str(out/mat/(name+'.stl')));rd.Update()
    f=vtkPolyDataNormals();f.SetInputConnection(rd.GetOutputPort());f.SetFeatureAngle(40);f.Update()
    m=vtk.vtkPolyDataMapper();m.SetInputConnection(f.GetOutputPort());m.ScalarVisibilityOff()
    act=vtk.vtkActor();act.SetMapper(m)
    p=act.GetProperty();p.SetColor(*((.30,.56,.67) if mat.startswith('Rigid') else (.95,.52,.21)));p.SetAmbient(.28);p.SetDiffuse(.75);p.SetSpecular(.13)
    r.AddActor(act);cam=r.GetActiveCamera();cam.ParallelProjectionOn()
    b=np.array(act.GetBounds()).reshape(3,2)
    center=b.mean(axis=1); d=b[:,1]-b[:,0]
    info[name]=[b.tolist(),[]]
    for i,(eye,up,dx,dy) in enumerate([((0,0,1),(0,1,0),0,1),((1,0,0),(0,0,1),1,2),((0,-1,0),(0,0,1),0,2),((.76,-1,.72),(0,0,1),0,1)]):
        if mat=="Machined" and i in (1,3):eye=(-eye[0],eye[1],eye[2])
        height=(np.linalg.norm(d) if i==3 else max(d[dy],d[dx]*610/1060))*1.13
        info[name][1].append(float(height))
        cam.SetFocalPoint(*center);cam.SetPosition(*(center+np.array(eye)*180));cam.SetViewUp(*up);cam.SetParallelScale(height/2)
        r.ResetCameraClippingRange();w.Render()
        grab=vtk.vtkWindowToImageFilter();grab.SetInput(w);grab.Update()
        a=vtk_to_numpy(grab.GetOutput().GetPointData().GetScalars())
        Image.fromarray(a.reshape(610,1060,3)[::-1]).save(dst/(name+str(i)+'.png'))
    print('Views',name)
    r.RemoveActor(act)
w.Finalize()
(dst/'bounds.json').write_text(json.dumps(info))
