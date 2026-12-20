"""An example opening only. Replace with the student's original sequence."""
from director import *
duration=5.0
# Replace these temporary cues with forced alignment of the new narration.
lines=[('Every',0.2,.61),('evening,',.61,1.15),('one',1.37,1.67),
       ('house',1.67,2.07),('floated',2.07,2.56),('above',2.56,2.91),
       ('our',2.91,3.2),('street.',3.2,3.82)]
def scene(s):
    d=Batch()
    air=.12+7.4*smooth((s-.35)/3.25)+.12*sin(3*s)
    house(d,0,air,8,1.06,'ffce83','c41333',True,True)
    person(d,-.88,.08,12.8,'max',s,yaw=pi+.2,nod=-.41,arm=.36,other=.19)
    person(d,1,.08,12.8,'jun',s,yaw=pi-.3,nod=-.47,arm=.24,other=.65)
    keys=((0,-11,16,36,0,4,7.5,62,-1.5),(1.6,-4,8,29,0,5,8,64,0),
          (3.4,2,3,24,0,6,9,72,1.5),(5,6,2.6,23,0,6,8,74,0))
    k=spline(keys)(s)
    light=night()
    light.update(bank=float(k[7]),L0=(0,air+1,11),C0=(3.1,1.82,.7))
    w,g='',0
    for label,a,b in lines:
        if a<=s<b:
            w,g=label,float(np.interp((s-a)*60,[0,2,5],[.8,1.09,1]))
            break
    return fixed('town'),d.freeze(),(k[:3],k[3:6],k[6]),light,s,w,g,1,0
