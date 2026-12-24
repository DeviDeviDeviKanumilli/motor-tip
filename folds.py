"""Screen an inextensible meridional strip with freely hinged folds.

Keep the valley radii fixed. For a constant-curvature backbone and a given
bend angle solve for the crest radii preserving each flank length. Opposite
meridians model opposite bend directions. No claim about off-axis strain,
material stiffness, fold radii or contact against a crevice.
"""
from math import sin,cos,hypot,radians,sqrt
import csv
def evaluate(valley,crest,out):
    length=hypot(5,crest-valley)
    half_offset=length/10 # 1 mm normal wall, half the radial projection
    mid=valley-half_offset
    stack=2*length/(crest-valley)
    rows=[]
    for degree in range(61):
        for side in [1,-1]:
            h=radians(degree)/6
            if degree:
                R=30/radians(degree)
                A=R-side*mid
                B=A*cos(h)-side*sqrt(length**2-(A*sin(h))**2)
                r=side*(R-B)+half_offset
                pitch=2*B*sin(h)
                guide=2*(R-side*14.5)*sin(h)
            else:
                r,pitch,guide=crest,10,10
            rows.append([degree,'inside' if side==1 else 'outside',r,pitch,pitch-stack,guide-1.8])
    with (out/'fold_sweep.csv').open('w') as f:
        w=csv.writer(f)
        w.writerow(['degrees','side','crest R','crest chord pitch','pitch less nominal stack','guide pitch less guide width'])
        w.writerows(rows)
    peak=max(r[2] for r in rows)
    margin=min(r[4] for r in rows)
    guides=min(r[5] for r in rows)
    assert peak<19.05 and margin>0 and guides>0
    return f'Geometric hinge model, 0-60 degrees, both sides: peak R {peak:.3f}, minimum pitch less straight wall stack {margin:.3f}, minimum guide pitch less eyelet width {guides:.3f} mm.'
