from shared import *
for key in ['Tip_J','System_J']:
 folder=root/'Meshes'/key
 folder.mkdir(parents=True,exist_ok=True)
 palette(source/(key+'.json'))
 shapes=get(dest/(key+'.step'),root/'Checks'/(key+'.json'))
 (folder/'colors.json').write_text(json.dumps({n:pal[n] for n in shapes}))
 for name,s in shapes.items():
  BRepMesh_IncrementalMesh(s,.045,False,.17,True)
  w=StlAPI_Writer()
  w.ASCIIMode=False
  assert w.Write(s,str(folder/(name+'.stl')))
