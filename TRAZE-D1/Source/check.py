def compare(assembly,focus):
 tested=0;errors=[]
 for a,b in combinations(assembly,2):
  if a not in focus and b not in focus:continue
  tested+=1
  value=hit(assembly[a],assembly[b])
  if value>1e-5:errors.append((a,b,value))
 print('checked',tested,errors)
 assert not errors
compare(RS,RS)
compare(SS,SS)
compare(P,textiles)
for step in sorted(dest.glob('*.step')):
 print(step.name,len(load(step)))
