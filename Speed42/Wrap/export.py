assert not errors,errors
exec(old[old.index('def write'):old.index("\nwrite('TRAZE")])
write('TRAZE-wrap.step')
print('whole',len(P))
import subprocess,sys
colors=json.loads(subprocess.check_output([sys.executable,'Speed42/Source/colors.py']))
def style(names,color):
 return dict(command='appearance.assign',params=dict(bodies=names,color=color))
for p,c in [('Folded_','#F98A35'),('Inversion','#F98A35'),('Seam_','#BE4929'),('Pouch_','#2CC09E'),('Motor_lead','#CF3747'),('TX_lead','#4BB4FA')]:
 colors.append(style([k for k in P if k.startswith(p)],c))
(dest/'colors.json').write_text(json.dumps(colors))
saved=P.copy()
def subset(title):
 print(title,len(P))
 write(title+'.step')
 cmds=[]
 for v in colors:
  a=[n for n in v['params']['bodies'] if n in P]
  if a:cmds.append(style(a,v['params']['color']))
 (dest/(title+'.json')).write_text(json.dumps(cmds))
P={k:v for k,v in saved.items() if k.startswith(('Inversion','Seam_','Pouch_','Motor_lead','TX_lead','Folded_','Cartridge_0','GMP16','Installed_','Roller_core','Shaft','Cross_','Miter','Keyed_','TX_crown'))}
for k in ['Inversion_skin','Seam_return','Pouch_return','TX_crown_R2']:
 v=cut(P[k],box(-130,0,-22,22,0,25))
 a=list(solids(v));assert len(a)==1,(k,len(a))
 P[k]=a[0]
subset('Wrap-cutaway')
P={k:v for k,v in saved.items() if k.startswith(('Installed_','Roller_core','Shaft','Folded_','Pouch_pass','Seam_pass'))}
slab=box(nx-4.4,nx,-10,10,-12,12)
for k,v in P.items():
 blocks=list(solids(op(v,slab,BRepAlgoAPI_Common)))
 assert len(blocks)==1,k
 P[k]=blocks[0]
subset('Pack-section')
for stepfile in dest.glob('*.step'):
 print(stepfile,len(load(stepfile)))
