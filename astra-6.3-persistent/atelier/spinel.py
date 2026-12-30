"""Small-scale rendering of the blue irises. The epithelium, lower
caustic and iris sit on the meridian of a corneal cap. Thickness of
the upper lid controls the darkening at the top of each eye."""
from .ink import *
from .paint import flick
from .vitreous import region

KELP='231720'
SMOKE='35404e'
INK='171018'
def iris(x,y,rx=14.,ry=20.,a=0,drift=0.,glare=0.,shade=1.,lid=1.,limb=.883,thin=0.,kind=0):
    with X(x,y,rx/14.,ry/20.,a):
        with solid('8090a6','1d3041','c7d2dd',w=0,gain=.573,gloss=.127,edge=.032,light=(.29,.782),bias=-.09):
            ball(0,0,-1.,14.,20.,11.73,n=69,m=83)
        o=ellipse(0,0,14.,20.)
        with clip(o):
            with defocus(.843,region(-21,-32,21,30)):
                soft(0,-20,29,32,'172134',.985*shade,1.17)
                soft(-7,-11,13.4,18.2,'374055',.591*shade,1.17)
                soft(11,-12.5,15.3,20.4,'536384',.784,1.)
                soft(0,10,19.,12.97,'a2b0bd',.736,1.67)
                soft(1,15.,12.2,7.21,'d4cebf',.682,1.)
                if kind in (1,3):
                    soft(-5.,9.17,7.21,15.8,'c3c6d8',.68,1.39)
                    soft(6.,3.8,7.2,14.4,'52617b',.825,1.19)
                else:
                    soft(-9.,4.1,7.5,11.7,'7d93b3',.533)
                    soft(7.,8.,9.65,12.61,'9faac2',.489)
                # The pupil has a soft return toward the lower rim.
                soft(1.03+drift,-3.,4.16,12.97,'1e2d3c',.933,1.06)
                oval(.4+drift,-1.41,2.9*(1.-.328*thin),8.37,'344760',a=.77)
                soft(drift,.4,4.47,10.13,'223449',.673)
                flick('-13 -15 Q1 -25 13 -9',13.13,'182334',.691*lid)
                flick('-10 -14 Q0 -18 15 -9',8.2,'393b49',.438*shade)
                if glare>0:
                    soft(-5.7,-5.7,7.48,7.9,'c8dbed',glare*.785,1.17)
                    soft(-5.88,-6.1,5.63,4.78,'edf5f2',glare,1.3)
                    oval(-5.8,-5.9,2.16,2.57,'fffbf6',a=.863*glare)
                    soft(6.47,5.68,3.61,7.67,'c6cce5',glare*.769)
                    soft(3.2,11.7,5.98,5.14,'d5e8ff',glare*.794)
                if kind==0:
                    soft(5.,-2.,24.,30.,'1c2c3b',.204,1.08)
                    flick('-10 -17 C-19 -5 -13 13 -3 18',7.58,'455262',.697)
                if kind==2:
                    soft(1.,-4.,22.,22.,'476e99',.274,1.44)
                    soft(-.34,-14.,26.,27.,'12243a',.329,1.29)
                if kind==3:
                    soft(7.,-8.,19.,29.,'242b3a',.411,1.41)
                    soft(-9.,7.,8.9,16.7,'a7aeba',.757,1.04)
        line('4 -19 C-8 -23 -16 -11 -13 6 Q-12 17 -4 19',
             np.array([.163,.283,.484,.491,.835,.883,.928,.94,.826,.816,.67,.614,.538,.464,.451,.217,.14])*limb,KELP)
        line('5 -18 Q14 -15 14 -1 Q13 14 5 19',
             np.array([.13,.331,.795,.781,.938,.892,.757,.689,.672,.576,.38,.318,.226,.142,.036])*limb,SMOKE)
        if kind==0:
            flick('11 -14 Q18 3 8 16',3.93,'323142',.719)
        if kind==3:
            line('9 -19 C19 -12 15 13 5 19',[.431,.819,.888,.734,.513,.282,.131],KELP)

def rouge(x,y,sx,sy,level=1.,a=0,etch=0):
    soft(x,y,sx,sy,'ef9d99',.531*level,1.72,a)
    soft(x,y-1,sx*.76,sy*.81,'f3acaa',.256*level,1.38,a)
    soft(x+.17*sx,y+3,sx*.62,sy*.592,'eda08c',.227*level,1.38,a)
    if etch:
        with X(x,y,1,1,a):
            for j in range(-2,3):
                u=j*5.5
                flick([[u-2,4.54],[u+2.7,-4.97]],1.36,'db8478',etch*(1.-.1*abs(j)))

def smiles(p,q,under=None):
    a,b=project(join(p,q))[:,:2].mean(axis=0)
    with defocus(.828,(a-65,b-45,a+65,b+45)):
        line(p,[.287,.447,.672,.706,.781,.763,.71,.411,.076],'764938',.964)
        line(q,[.203,.427,.689,.837,.834,.644,.551,.284,.046],'51312a')
        if under:
            flick(under,5.21,'e09581',.254)
    stroke(p,.5,'381d16')
    stroke(q,.628,'342321')
