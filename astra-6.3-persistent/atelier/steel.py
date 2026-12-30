"""A small prop rig: cast ring with a through-bore, leather-covered
tapered grip, stepped quillons, blade throat and stitched scabbard.
All dimensions are based on a 31-unit pommel. The tip, quillons and
wrist end have independent depth and foreshortening during the spin."""
from .dirk import scab,gold,SUN,roll_corner
from .paint import *
K='1e1013'

def ferrule(y,r,center=0,g=1):
    with X(y=y):
        with solid('f6d396','ae763e',w=.74*g,ink=K,gain=.299,edge=0,bias=-.29,gloss=.025):
            loft([(0,-1.8,r-.9,r-.7,0,center,2.4),(0,-1.,r+.32,r+.24,0,center,2.68),
                  (0,1.25,r+.47,r+.45,0,center,2.13),(0,2.17,r-.73,r-.76,0,center,2.16)],n=46,m=73)
        stroke(bez([-r,-.7],[.2,4.06],[r,-.82]),.349,'71513a')
        flick(bez([-r+1,-.05],[-r*.69,1.38],[-r*.16,1.97]),1.7,SUN,.85)
def bored(squeeze=.66,depth=.45,tilt=0,flip=1,w=.91):
    # A bevel on both entries to the bore. The back, neck and front
    # curve are a continuous 3D surface. The inside nearly closes as
    # the ring turns away.
    radius=15.54
    with X(0,0,flip*radius,radius,tilt):
        m=spline([(.474,.81),(.493,.987),(.91,1.),(.993,.814),(.989,-.76),
                  (.914,-.98),(.53,-.979),(.473,-.752)],n=89,ten=.52,closed=True)
        u=np.linspace(0,tau,161)[:,None]
        q=xyz(np.cos(u)*m[:,0]*squeeze-depth*m[:,1]*.5,
              np.sin(u)*m[:,0]-.019*m[:,1],
              m[:,1]*.554+np.cos(u)*m[:,0]*sqrt(1.-squeeze*squeeze))
        with solid('ffdf94','ba8243','fff8e3',gain=.474,gloss=.18,bias=-.28,
                   w=w,ink=K,edge=0,light=(-.33,-.668)):
            mesh(np.concatenate([q,q[:,:1]],axis=1))
        front=ellipse(-depth*.497,-.018,squeeze*.979,.976,n=148)
        bore=ellipse(-depth*.496,-.019,squeeze*.49,.49)
        with on_surface():
            field(front,'ffe6a7',.772)
            field(bore,'ac6b37',.603)
            field('0.14 0.04 Q0.5 0.18 1.27 -0.086 L1.19 1.03 0.27 0.96 Z','ae753e',.463)
            if depth>.2:
                field(front,'ffe4a7',.831)
                field(bore,'b5834e',.936)
                flick(bez([.017,-.832],[.219,-1.08],[.87,-.491],[.911,.187]),.238,SUN,.926)
            flick(front[73:105],.192,'fff8c9',.948)
            flick(bore[5:30],.174,'ffe992',.873)
        profile=ellipse(depth*.51,.011,squeeze*.988,.985,n=143)
        line(join(front[37:113],profile[107:],profile[:37]),.829*w,K,loop=True)
        line(bore,[.773,.734,.751,.824,.771,.885,.792],K,loop=True)
        with clip(bore):
            ob=ellipse(depth*.493,.017,.469*squeeze,.489,n=113)
            stroke(ob[23:91],.788,K)
        if depth>.07:
            arc=join(front[109:],front[:39])
            line(arc,[.508,.659,.716,.581,.625,.284],K)
def handle(hub,pommel,s,*,yaw=.74,lip=.389,tilt=6,flip=1,w=.937,spin=0,n=8):
    dx,dy=A(hub)-pommel
    l=hypot(dx,dy)/s
    with X(*pommel,s,s,degrees(atan2(-dx,dy))):
        def steep(q,u,a):
            k=np.cos(tau*u*(n+.741)+a+spin)
            q[...,0]*=(.994-.0037*k)
            q[...,2]*=(.95-.054*k)
            return q
        with solid('faeacf','cfab85','fffdf6',ink=K,gain=.287,w=.936*w,bias=-.27,gloss=.049,edge=.039):
            loft([(0,9.,5.87,6.14),(0,16,6.189,6.36),(-.18,.465*l,8.33,7.7),
                  (0,.806*l,8.876,8.61),(.15,l,9.,8.99)],n=151,m=103,deform=steep)
        with on_surface():
            field([(3,13),(11,22),(10,l),(1,l)],'c99774',.216)
            for i,v in enumerate(lin(n)):
                y=15.8+(l-21)*v
                width=6.55+v*3.18
                d=.56+1.814*v
                p=bez([-width,y-2.28],[-width*.55,y+d],[width*.49,y+1.14],[width,y-.94])
                if i%5==1:stroke(p[7:-4],.438*w,'7c5234',.948)
                elif i%3:stroke(p,.427*w,'6c3b20',.938)
                else:
                    stroke(p[:25],.414*w,'6b3f26',.857)
                    stroke(p[30:],.391*w,'5c3122',.79)
                if i%3!=1:flick(p[5:34]+[0,1.51],1.77,'fff8e9',.861)
        # Trim ring seats flush on the metal of the guard.
        band=join(bez((-9.47,l-4),(0,l+2.26),(9.47,l-4.5)),bez((9.47,l-4.5),(10,l),(9,l+.65)),bez((9,l+.65),(.27,l+6.81),(-9.5,l+1.4)))
        field(band,'eac58a')
        stroke(bez([-9,l-4.86],[2,l+1.87],[9.47,l-4.74]),.715*w,K)
        flick(bez([-8,l-2.45],[-3,l+.66],[6,l-.31]),1.68,'fff3cd')
        line(bez([-9.4,l-3.7],[-10.4,l+4],[8,l+7.4],[9.53,l-4.41]),.781*w,K)
        ferrule(13.8,6.214,g=.882*w)
    with X(*pommel,s):bored(yaw,lip,tilt,flip,w)
def case(hub,point,s,*,w=.911,bend=0,chape=1,roll=0,brass=.76,dim=.14,plain=False):
    # The tip is crimped around the leather with a chevron; exposed
    # width decreases independently of the length along the axis.
    dx,dy=A(point)-hub
    l=hypot(dx,dy)/s
    cap=min(62*chape,l*.341)
    angle=degrees(atan2(-dx,dy))
    def curveit(p):
        x,y,z=p.T
        return xyz(x+np.sin(pi*y/l)*bend,y,z+(l-y)*roll)
    with X(*hub,s,s,angle),warp(curveit):
        b=l-cap
        a=b-16
        if cap>2:
            gold(bez((-9.16,b-6.1),(-9.72,b+21),(-5.2,l+1),(-.24,l)),
                 bez((9.303,b-6.1),(9,b+22),(5.4,l+1),(-.24,l)),
                 shade=[([[-8,b-6],[-5,b+7],[-1,l-3],[-4,l],[-13,l]],'b58243',.686)],
                 high=[(bez([6.5,b+2],[5,l-14],[2,l-3]),1.84,.54)],w=([.02,.46,.795,.851,.866,.889,.945],[.02,.489,.816,.882,.92,.916,.941]),g=.18,
                 hue=dye('f4d18a','d79f67',1-brass),wet=.018,fog=1.15)
        L=[(-14.9,3),(-14.,32),(-11.6,.5*b),(-9.22,b+2.15)]
        R=[(14.9,3),(13.8,32),(11.38,.5*b),(9.24,b+2.15)]
        h=bez((-9.22,b+2.15),(-6.7,b+6.02),(-3.35,b+14.97))
        u=bez((9.24,b+2.15),(4.61,b+8.01),(-3.35,b+14.97))
        scab(join(bez(*L),h),join(bez(*R),u),
             shade=[([[-19,-1],[-11,12],[-8,b],[-19,b+3]],'69382c',.246)],
             ink=[([[-12,8],[-9.1,57]],.514,'59271c')],
             base=dye('b4735e','925146',dim),dim='7b493f',col=.217,sp=.043,haze=1.659,w=w)
        if plain:
            scab('-14.1 2 Q-3 3.5 14.2 1.4 L14.07 44',
                 '-14.1 2 Q-15.7 21 -13.12 50 Q-1 39 14.07 44',
                 shade=['-16 1 L13 -1 14 19 Q6 9 -16 14Z'],
                 ink=[('-13 28 Q5 20 14 25',.746),('-14 5 L14 8',.626)],
                 col=.105,sp=.036,haze=1.19,w=.849*w,base='bb7c67')
            line('-13.6 27 Q4 20.48 14.4 25',[.67,.821,.851,.782],K)
            stroke('-12 49 Q.3 39.1 14 44',.891,K)
            return
        # Central and lower rings of the frog.
        for r,edge,d in [(12,16.57,6.95),(30,15.53,4.63)]:
            with X(0,r):
                scab(bez([-edge,-d],[-1,5.7-d],[edge,-d]),
                     join([[-edge,-d],[-edge+.57,d]],bez([-edge+.57,d],[0,6+d],[edge-.61,d]),[[edge-.61,d],[edge,-d]]),
                     shade=[([[-edge,-8],[-4,-2],[-7,d+5],[-edge,d+2]],'713a30',.571)],
                     ink=[(bez([-edge,-2],[0,3.75],[edge,-2]),.51,'6e3829')],
                     col=.183,sp=.019,haze=.82,w=w*.835,base='ac6c5d')
        ferrule(3,15.07,g=w)

def guard(hub,posts,s,w=.922,reverse=False,plain=False):
    # Curved handguard, narrow at each end and deep at the trough.
    # Local x points down the length of the quillon. Let the two
    # pierced terminal beads turn about their own axes.
    dx,dy=A(posts[1])-posts[0]
    theta=degrees(atan2(dy,dx))
    with X(*hub,s,s,theta):
        l=-hypot(*(A(posts[0])-hub))/s
        r=hypot(*(A(posts[1])-hub))/s
        a=spline([(l,-4.4),(.669*l,-4.89),(.412*l,-6.03),(-6,-10.6),(5,-10.9),(.41*r,-8.14),
                  (.93*r,-6.11),(r,-7.44)],n=163,ten=.634)
        b=spline([(l,4.34),(.66*l,4.53),(.421*l,6.46),(-6,11.86),(6,12.52),(.488*r,8.66),
                  (.898*r,6.76),(r,7.62)],n=163,ten=.624)
        if reverse:a[:,1]*=-1;b[:,1]*=-1
        if plain:
            a[:,1]*=.671;b[:,1]*=.704
            p=gold(a,b,w=(w*.875,w*.9),g=.216,wet=.013,hue='f8dc9f',fog=1.14)
            with clip(p):
                field(join(b,((a+b)*.5)[::-1]),'d3a460',.471)
                flick(bez([l,-2.6],[0,-5.74],[r,-2.91]),2.24,'fffbe7',.86)
                stroke(bez([l*.96,-2.1],[3,-6.67],[r-6,-3.3]),.447,'683d24',.634)
            for x,y,dx,dy,tilt in [(l,0,3.76,7.36,17),(r,.13,4.63,7.72,4)]:
                with X(x,y,a=tilt):
                    gold(bez([-dx,-dy],[-4.8,3],[-dx+1,dy]),join(bez([-dx,-dy],[0,-dy-2],[dx,-dy+2],[dx,dy]),bez([dx,dy],[0,dy+2],[-dx+1,dy])),
                         shade=[([[-5,-dy],[0,0],[6,dy],[-6,dy]],'c68d47',.303)],w=(.74,.703),g=.191,hue='fde0a3',wet=.028,fog=.78)
            return
        p=gold(a,b,w=(w*.846,w*.897),g=.283,wet=.039,hue='f9dc99',fog=1.33)
        with clip(p):
            field(join(a,((a+b)*.5)[::-1]),'ffedb6',.539)
            field(join(b,((a+b)*.5)[::-1]),'c28744',.351)
            flick(bez([l,-2.11],[-3,-7.11],[r-2,-2.27]),3.33,'fffadd',.831)
            line(bez([l,.56],[l*.32,.89],[-2,1.4],[r-4,.944]),
                 [.086,.674,.61,.817,.763,.677,.656,.773,.113],K,.99)
        for t,extent in ((l,6.22),(r,8.02)):
            with X(t,0,1,1,a=-38 if t==r else -19):
                if t==l:
                    gold('-1.5 -6 Q-6 -6 -3 4 Q-2 8 2 6','-1.5 -6 Q2 -6 3 -4 L3 5 2 6',
                         marks=['0 -5 Q-3 1 1 6'],high=[('-3 -4 Q-2 -5 1 -5',1.754)],w=.831*w,g=.15,hue='f0ca8c',fog=.675)
                else:
                    gold('-3 -7 Q-5 -5 -4 7 Q-1 12 5 7',
                         '-3 -7 Q6 -11 6 -6 L5 7',shade=['1 -5 L8 -9 6 7 0 8Z'],
                         marks=[('1 -9 Q-.1 -4 0 8',.638)],high=[('-2 -7 L-2 5',1.87)],
                         w=.837*w,g=.179,hue='ffe5a6',fog=.735)
# x/y centre of the throat, pommel, projected ends of the cross,
# projected chape, scale, cosine of the view angle, visible wall.
BELT=[
 ((948,1396),(1035,1230),[(904,1318),(982,1487)],(766,1723),2.151,.545,.437,7),
 ((924,1340),(1009,1189),[(881,1273),(965,1420)],(640,1978),1.991,.624,.443,11),
 ((893,1272),(969,1130),[(843,1214),(931,1345)],(687,1578),1.776,.643,.443,8),
 ((831,1182),(914,1070),[(775,1123),(873,1255)],(430,1719),1.551,.768,.343,8),
 ((779,1120),(861,1026),[(737,1065),(815,1175)],(380,1580),1.321,.912,.072,12)]
def blade(j,front=False):
    hub,pom,posts,tip,s,c,d,a=BELT[j]
    if front:
        guard(hub,posts,s)
        handle(hub,pom,s,yaw=c,lip=d,tilt=a,n=[7,7,8,6,6][j])
    else:
        case(hub,tip,s,w=.977,chape=[0,.858,0,1.46,1.394][j],bend=[-4,-9,-2,0,1][j],dim=.472,brass=.316)
