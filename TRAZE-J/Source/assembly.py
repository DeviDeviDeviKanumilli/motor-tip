from transfer import *
import sys
def change(tip):
 P=dict(tip)
 del P['Gather_transition']
 for n in ['Folded_tube','Seam_pass_A','Seam_pass_B','Pouch_pass']:
  P[n]=cut(P[n],box(-13.5,1,-20,20,-20,20))
 for n in ['Inversion_skin','Seam_lap','Seam_cap','Pouch_lip','Pouch_inner_flap','Pouch_outer_flap','Pouch_weld_rail']:
  P[n]=cut(P[n],box(-32,2,-20,20,-20,20))
 plies=dict(zip(['Pleated_wall','Lap_15mm','Pocket_8mm'],load(dest/'Gather_section.step'),strict=True))
 palette(source/'Gather_section.json')
 new=dict(Pack_to_pleat_space=fan(),Crown_turn_space=sweep(skip=1))
 pal.update(Pack_to_pleat_space='#F1B13A',Crown_turn_space='#C9732F')
 verify(new,P)
 verify(new)
 # Pleat section already verified against hardware, new interfaces are planar butt joints.
 return P|plies|new
if __name__=='__main__':
 from chamber import P
 T=input_parts('Straight')
 J=change(T)
 save('Tip_J',J)
 for mode in ['System','Stowed']:
  base=input_parts(mode)
  palette(source/'Chamber.json')
  Q={k:shift(s,*((562,0,83) if mode=='System' else (0,85,168))) for k,s in J.items()}
  verify(P,base);verify(Q,base|P)
  save(mode+'_J',base|P|Q)
