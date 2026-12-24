from math import pi,cos,sin,radians,tan,acos
def tooth_outline(x,y,phase):
    pitch=4
    rb=pitch*cos(radians(20))
    def inv(a):return tan(a)-a
    def half(r):return pi/32+inv(radians(20))-inv(acos(rb/r))-.009
    points=[]
    def p(r,a):points.append((x+r*cos(a),y+r*sin(a)))
    for k in range(16):
        a=radians(phase)+k*pi/8
        p(3.375,a-half(rb)-.01)
        for i in range(7):
            r=rb+(4.5-rb)*i/6;p(r,a-half(r))
        p(4.5,a)
        for i in reversed(range(7)):
            r=rb+(4.5-rb)*i/6;p(r,a+half(r))
        p(3.375,a+half(rb)+.01); p(3.375,a+pi/16)
    return points

def segments(points):
    for (x,y),(u,v) in zip(points,points[1:]+points[:1]):
        if max(x,u)>3.48 and min(x,u)<4.52:
            yield x,y,u,v
def cross(x,y,u,v,a,b):
    return (u-x)*(b-y)-(v-y)*(a-x)
def check():
    # All meshes use this phasing because there are axes spaced by multiples of half a pitch.
    for i in range(451):
        a=i*.05
        p=list(segments(tooth_outline(0,0,a)))
        q=list(segments(tooth_outline(8.1,0,11.25-a)))
        for x,y,u,v in p:
            for h,k,s,t in q:
                if max(k,t)<min(y,v) or min(k,t)>max(y,v):continue
                if (cross(x,y,u,v,h,k)*cross(x,y,u,v,s,t)<0 and
                    cross(h,k,s,t,x,y)*cross(h,k,s,t,u,v)<0):
                    raise ValueError('Tooth crossing at angle '+str(a))
    return 'No spur outline crossings over 451 phases in one tooth period (0.05 degree steps).'
if __name__=='__main__':print(check())
