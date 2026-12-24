from pathlib import Path
code=Path('TRAZE-F/Source/build.py').read_text()
exec(code[:code.index('colors=json.load')])
dest=dest.parent/'Release';D=dest.parent
pal={k:r['params']['color'] for r in json.load(open(D/'Source/colors.json')) for k in r['params']['bodies']}
names=[b['name'] for b in json.load(open(D/'Checks/Side-S.json'))['bodies']]
out=D/'Meshes/Side'
out.mkdir(parents=True,exist_ok=True)
for n,s in zip(names,read(dest/'Side-S.step'),strict=True):
 if n in ['Reaction_braid','Torque_liner','Flex_spine','Spine_jacket']:
  s=cut(s,box(-100,-30,-35,35,-30,0))
 s=rot(s,180)
 BRepMesh_IncrementalMesh(s,.035,False,.15,True)
 assert StlAPI_Writer().Write(s,str(out/(n+'.stl')))
(out/'colors.json').write_text(json.dumps(pal))
