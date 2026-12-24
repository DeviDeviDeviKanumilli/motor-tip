delta=json.loads((src/'offsets.json').read_text())
for k in P:
 if k in delta:continue
 if k=='Terminal_space':delta[k]=(-17,0,0)
 elif k.startswith(('Inversion','Seam_lap','Seam_cap','Pouch_inner','Pouch_outer','Pouch_weld','Pouch_lip')):delta[k]=(-134,0,0)
 elif k in leads:delta[k]=(-134,0,-29)
 else:delta[k]=(-134,0,32)
(src/'all-offsets.json').write_text(json.dumps(delta))
Xparts={k:shift(v,*delta[k]) for k,v in P.items()}
for k,l in combinations(Xparts,2):
 if delta[k]!=delta[l]:
  overlap=hit(Xparts[k],Xparts[l])
  assert overlap<1e-5,(k,l,overlap)
print('separated groups OK')
save('Exploded-all',Xparts)
def half(s):return one(cut(s,box(-140,110,-40,40,0,45)))
inside=json.loads((src/'inside.json').read_text())
I={};sub={}
for k in inside:
 n=k.removeprefix('half_')
 if n not in P:continue
 I[n]=half(P[n]) if k.startswith('half_') else P[n]
 if k.startswith('half_'):sub[k]=I[n]
for k,v in textiles.items():
 if k=='Pouch_weld_rail':continue
 I[k]=half(v)
 sub['half_'+k]=I[k]
for k in ['Collar_lower','Roller_M05_16T_0','Roller_M05_16T_1','Idler_M05_16T']:I.pop(k,None)
save('Inside-fabric',I)
mesh(sub)
(src/'exposed.json').write_text(json.dumps(['half_'+n if 'half_'+n in sub else n for n in I]))
(src/'finish.json').write_text(json.dumps({n:colors[n] for n in P}))
