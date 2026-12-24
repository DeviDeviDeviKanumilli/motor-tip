def manufacture(title,v,printable):
 export(v,title)
 if printable:
  BRepMesh_IncrementalMesh(v,.012,False,.08,True)
  w=StlAPI_Writer();w.ASCIIMode=False;assert w.Write(v,str(dest/(title+'.stl')))
for k,v in shop.items():manufacture(k,v,True)
for k in ['Guard_motor','Bevel_journal','Input_carrier','Motor_socket','GMP16_D_output','Flex_neck','Reaction_braid','Torque_core','Torque_liner']:
 manufacture('RFQ_'+k,P[k],False)
print('shop complete')
for d,t in [(-32,-24),(-24,-18),(-16,-12),(-8,-6),(8,6),(16,12),(24,18)]:
 result=test(d,t)
 print('PASS pose',d,t)
for f in sorted(dest.glob('*.step')):
 print('reimport',f.name,len(load(f)))
