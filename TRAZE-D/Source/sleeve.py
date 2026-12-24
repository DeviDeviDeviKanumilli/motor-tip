nx=-19.07221501539
for i,y in enumerate([-4.05,4.05]):
 n='Installed_silicone_'+str(i)
 s=cut(Z(nx,y,-7.23,3.37,3.75),Z(nx,y,-8,6,1.75),box(-25,-13,-1.16 if not i else -10,10 if not i else 1.16,-9,5))
 assert BRepCheck_Analyzer(s).IsValid()
 assert volume(s)-hit(s,rig[n])<1e-5
 rig[n]=next(solids(s))
 print('sleeve subset',n,volume(s))
export(cut(Z(0,0,0,10.6,3.75),Z(0,0,-1,11,1.75)),'RFQ_Free_sleeve')
