"""Walking and pirouette rig for the wide shots.

Legs have separate hip, kneecap, cuff and ankle joints. The camera can
alter foot yaw without rotating the leg. The breast and waist volumes have
a twist independent of the hips. Coordinates are in the rest-pose gate.
"""
from .hand import *
from . import boots
from dataclasses import dataclass

@dataclass
class Stride:
    hip:tuple
    knee:tuple
    opening:tuple
    ankle:tuple
    # relative dimensions of the boot and leg around an axis
    yaw:float=0
    pitch:float=.73
    slope:float=.0
    knot:float=1
    step:float=0 # deepening of shadow at the rear foot
    foot_angle:float=0
    sole:float=0
    radius:float=1
    fold:float=0
    behind:float=0
    twist:float=0
    bow_air:float=0
    boot_w:float=1
    shin:float=0

def floor_shadow(L,R,power=1,offset=(0,0),s=1):
    """Floor contact. The softer shape comes from an elevated key."""
    l=A(L);r=A(R)
    with X(*offset,s):
        p=(l+r)*.5
        with X(*p):
            soft(182,-55,495,81,'111b2c',.35*power,2,-6)
            soft(136,-43,393,57,'131c2a',.44*power,1,-7)
            soft(175,-30,342,27,'202737',.42*power,1,-7)
        for j,(x,y) in enumerate([l,r]):
            soft(x+34,y-14,138,22,'0d1420',(.5 if j else .3)*power,1.5,-9)
            soft(x+2,y-6,44,11,'080d18',(.9 if j else .66)*power,1,-7)

def tibia(leg,index):
    """Sculpt the thigh, knee pads and bulge of the calf. The volume
    is a sequence of tilted elliptical cross sections. Shortening is
    accommodated by the z axis and the upper calf can cross its thigh."""
    h,k,o=map(lambda x:np.array(x,dtype=float),[leg.hip,leg.knee,leg.opening])
    r=leg.radius
    D=k-h;S=o-k
    n1=unit([D[1],-D[0]]);n2=unit([S[1],-S[0]])
    if D[1]<40 or n1[0]<.5:n1=np.array([1.,0.])
    if n2[0]<.5:n2=unit([.55,n2[1]])
    n1=unit(mix([1,0],n1,.66))
    n2=unit(mix([1,0],n2,.78))
    cross=unit(n1+n2)
    v=-1 if index else 1
    # base offsets in local model units
    back=leg.behind
    rows=[]
    def station(center,radius,normal,z,ratio=1,dip=0):
        rows.append([*center,*normal,radius*r,z*r,ratio,dip*r])
    station(h-D*.33,49,[1,0],-21)
    station(h-D*.11,58,[1,0],-7)
    station(h,58,[1,0],0)
    station(h+D*.27+n1*(-2.9*v*r),52.7,n1,5)
    station(h+D*.59+n1*(-2.5*v*r),41.9,n1,9)
    station(h+D*.82+n1*(-.85*v*r)+n2*(1.1*v*r),35.3,unit(mix(n1,cross,.27)),15)
    station(h+D*.92,34.5,unit(mix(n1,cross,.67)),18,1.03,-1)
    station(k+np.array([1.2 if not index else -.5,0])*r,34.8,cross,20,1.06,-2)
    station(k+S*.22+n2*(.35*v*r),32.7,unit(mix(cross,n2,.57)),13)
    station(k+S*.52+n2*(v+leg.shin)*r,35.6,n2,5)
    station(k+S*.78+n2*(v*.5+leg.shin*.6)*r,34.2,n2,1)
    station(o,32.7,n2,-4)
    station(o+unit(S)*r*58,29,n2,-11)
    curve0=spline(rows,196,ten=.17)
    x,y,nx,ny,w,z,ratio,dip=(p[:,None] for p in curve0.T)
    a=lin(109)*tau-pi/2
    grid=xyz(x+w*nx*np.sin(a),y+w*ny*np.sin(a)+dip*np.cos(a),z+w*ratio*np.cos(a))
    with solid(WARM,'dfab9e',w=1.02,edge=.26,bias=-.15,gain=.31):
        mesh(grid)
    with on_surface():
        # Reflected peach light belongs to the leg receding from the lens.
        angle=degrees(atan2(cross[1],cross[0]))
        if leg.step>0:
            with X(*k,r,r,angle):
                field('-165 -46 Q-28 -12 -15 30 Q-6 49 3 13 Q16 37 39 12 L95 -24 147 502 -166 514Z','e5b2a5',.68*leg.step)
        with X(*h,r,r):
            if index:field('-72 -79 L98 -71 80 -9 Q-39 -28 -66 61Z',PINK,.69)
            else:field('39 -38 Q37 37 59 135 L83 -93 -132 -91 -85 25 Q-46 -19 39 -22Z',PINK,.38)
            soft(-17,-5,97,69,'ffdacf',.53)
        with X(*k,r if index else -r,r,angle):
            soft(1,12,49,48,'ffbaa8',.36)
            soft(-11,19,39,44,'fff2eb',.25)
            if back<.52:
                flick('-24 -8 Q-23 16 -16 37' if index else '20 -8 Q11 9 13 29',4.5,'e2b1a2',.81)
                stroke('-24 -8 Q-23 16 -16 37' if index else '20 -8 Q11 9 13 29',.42,'a26e63',.81)
                flick('28 -8 Q9 23 15 29' if index else '-29 10 Q-22 39 -6 50',6,'edb9ab',.52)
            else:
                stroke('-23 8 Q-4 -3 19 9',.42,'b8877e',.62)
                stroke('-9 1 L-29 -4',.38,'b8877e',.53)
        with X(*o,r,r):
            soft(0,12,74,85,'d79588',.21)
    return grid

def sole_last(amt=1,shade=.4,tilt=0):
    # foreshortened back view. Sole angles forward when the heel lifts.
    side=clamp(1-amt)
    p=blendcurve('-87 -103 Q-111 -8 -89 148 Q-67 226 91 148 C105 121 104 8 85 -103','-92 -73 C-112 29 -147 158 -78 269 Q-11 334 51 277 Q98 221 104 -81 81 -106',amt)
    shape(p,dye(boots.LC,boots.LS,shade),.96)
    with clip(p):
        field('22 -80 Q14 -17 56 72 Q66 128 35 169 L-174 196 -151 322 170 323 146 -171Z',boots.LS,.82)
        stroke('-55 -4 Q-86 67 -56 145',.59)
        stroke('33 -11 L46 103',.38)
        stroke('-6 -76 L2 72',.38)
    with X(-10*amt,147-139*amt,s=.85+.13*amt,sy=.18+.85*amt,a=tilt):
        base='-70 70 Q-66 1 -25 -7 Q52 -37 78 36 Q83 117 74 193 Q67 299 4 318 Q-93 328 -86 211Z'
        shape(base,'634637',.92)
        field('-80 171 L79 167 61 288 -76 263Z','513930',.62)
        shape('-81 73 Q-60 1 -20 -3 Q50 -21 74 15 Q90 50 82 96 Q25 121 -81 109Z','503933',.82)
        line('-73 169 Q0 176 73 162',.49)
        stroke('77 106 Q67 289 34 294',.41,'977970')

def walker(leg,index=0):
    a0=A(leg.opening)
    a1=A(leg.ankle)
    r=leg.radius
    S=a1-a0
    ang=degrees(atan2(-S[0],S[1]))
    if abs(ang)>77:ang=clamp(ang,-77,77)
    stretch=max(45,np.linalg.norm(S))
    sgn=1 if leg.knot>=0 else -1
    side=abs(leg.knot)
    # The foot pivots about a separate ankle hinge
    yaw=leg.yaw
    fore_width=leg.boot_w*r*.35
    foot_w=fore_width*(1-.11*step(6,68,abs(yaw)))
    if abs(yaw)<19 and leg.sole<.2:
        with X(*a1,r*leg.boot_w,r,leg.foot_angle):
            short_last(leg.step,yaw,leg.pitch)
    elif abs(yaw)<100:
        with X(*a1,foot_w,fore_width*1.08,a=leg.foot_angle):
            boots.last(yaw,leg.pitch,0,dark=.48*leg.step)
    else:
        with X(*a1,fore_width,fore_width,a=leg.foot_angle):
            sole_last(leg.sole,.4*leg.step)
    with X(*a0,fore_width,stretch/635,a=ang):
        if leg.step>.41 and abs(leg.yaw)<19 and leg.behind<.52:
            rumpled_shaft(leg)
        else:boots.shaft(0,leg.twist,0,leg.slope,.0,leg.behind>.5,leg.step*.38,leg.fold)
        if leg.step>.22 and abs(yaw)>19:
            field('-85 296 Q-48 399 80 416 L-80 459 -91 384Z','a58070',.53)
            stroke('-82 342 Q-62 421 53 440',.6)
            stroke('-82 484 Q12 509 55 486',.62)
            stroke('-111 542 Q-88 615 -18 596',.65)
    # The bent opening is wider than the boot shaft.
    with X(*a0,fore_width,fore_width,a=ang*.56):
        tilt=clamp(leg.slope,-.65,.65)
        h=137 if not index else 72
        p0=bez((-177,-177*tilt),(-189,-h+tilt*-164),(169,-h-14),(177,tilt*177))
        p1=bez((-177,-177*tilt),(-189,165+tilt*-94),(165,176),(177,tilt*177))
        shape(join(p0,p1[::-1]),boots.LC,.88)
        p2=bez((-147,-144*tilt+5),(-158,-h+17+tilt*-145),(148,22-h),(144,139*tilt))
        p3=bez((-147,-144*tilt+5),(-131,182-tilt*131),(113,166+116*tilt),(144,139*tilt))
        shape(join(p2,p3[::-1]),boots.LINING,.7)
    tibia(leg,index)
    with X(*a0,fore_width,fore_width,a=ang*.56):
        lip=bez((-177,-177*tilt),(-126,108-144*tilt),(8,94+12*tilt),(80,58+112*tilt))
        lip=join(lip,bez(lip[-1],(161,43+155*tilt),(176,177*tilt)))
        if not index:
            lip=bez((-177,-177*tilt),(-142,65-100*tilt),(3,155),(67,114+91*tilt))
            lip=join(lip,bez(lip[-1],(146,76+112*tilt),(177,177*tilt)))
        if leg.behind>.48:
            lip=bez((-177,-177*tilt),(-101,-47-98*tilt),(102,-52+tilt*114),(177,177*tilt))
        l=lip[0];r0=lip[-1]
        L=spline([l,[-172,75-125*tilt],[-182,115-122*tilt],[-166,150-117*tilt],[-184,207-110*tilt],[-141,247-121*tilt]],90,ten=.35)
        R=spline([r0,[169,48+143*tilt],[151,113+119*tilt],[169,152+129*tilt],[158,191+109*tilt],[146,220+114*tilt]],90,ten=.34)
        depth=307 if index else 329
        hem=bez(L[-1],[-84,depth-29-105*tilt],[-38,depth],[5,depth+15*tilt])
        hem=join(hem,bez(hem[-1],[69,depth-12+56*tilt],R[-1]))
        if leg.behind>.49:hem=bez(L[-1],[-77,203-52*tilt],[62,176+62*tilt],R[-1])
        panel=join(lip,R,hem[::-1],L[::-1])
        col=dye(boots.LC,'987567',leg.step*.52)
        field(panel,col)
        with clip(panel):
            with solid(col,'977163',w=0,edge=.14,gain=.41,bias=-.12):
                v=lin(89)[:,None,None]
                top=redist(lip,93);low=redist(hem,93)
                p=(1-v)*top+v*low
                mesh(np.dstack([p,156*np.cos(lin(93)*pi-pi*.5)[None,:]*np.ones((len(v),1))]))
            field('166 31 Q113 160 -27 199 Q-10 292 -60 327 L208 375Z','a17b6b',.44+.24*leg.step)
            field('-172 -14 L-102 201 -164 170 -189 214Z','946b61',.49)
            stroke('144 137 Q112 174 80 236',.75,SEPIA)
            stroke('-170 93 L-102 203',.57,SEPIA)
        line(panel,1,loop=True)
        if side>=.06:
            by=151+tilt*145*sgn
            k=sgn*(173-34*side)
            with X(k,by,1.18,1.14):
                boots.bow(0,0,-sgn,.77+.18*side,sgn*(-1)+leg.fold*8,wind=leg.bow_air,shade=leg.step*.32)
            stroke(bez((147*sgn,by-84),(132*sgn,by-41),(k,by)),.52)

def resting_legs(t):
    # Nominal rest pose in the final shot. First stage of the spin uses a
    # slightly smaller gate and a less pronounced bend in the tucked leg.
    u=1 if t>=437 else 0
    left=Stride((503,1027),(525,1251),mix([474,1366],[463,1366],u),
                mix([437,1583],[406,1589],u),yaw=10,pitch=.74,slope=.22,
                knot=-.96,step=.83,foot_angle=-1,twist=.44,bow_air=3,fold=-.33,shin=-4)
    right=Stride((633,1025),(603,1254),(599,1382),(580,1615),yaw=0,
                 pitch=.72,slope=-.02,knot=.99,step=0,foot_angle=1,twist=.14,bow_air=15,shin=1)
    return left,right

def stand(t):
    legs=resting_legs(t)
    with pen(2.91):
        floor_shadow([411 if t>=437 else 443,1710],[579,1735])
        for i,l in enumerate(legs):walker(l,i)

def inframe(t):
    if t<437:return X(556,1047,.921,.932,pivot=(565,1037))
    return X()

def rig_test(t):
    with inframe(t):
        stand(t)

def short_last(back,yaw,pitch):
    # Soft leather following a rounded toe last, seen nearly face-on.
    turn=clamp(yaw/12.,-1,1)
    def bend(p):
        x,y,z=p.T
        d=lift_zone((y+27)/113)
        return xyz(x+turn*d*11,y*(pitch/.72),z)
    with warp(bend):
        if back>.45:
            shape('-29 -2 Q-50 30 -33 59 L-18 54Z','62483a',.79)
        L=blendcurve('-28 -31 Q-27 39 -37 87 Q-40 107 -32 111 Q-25 118 1 117','-29 -26 Q-38 53 -32 74 C-24 110 10 122 25 117',back)
        R=blendcurve('27 -31 Q24 43 37 84 Q44 104 32 111 Q23 117 1 117','28 -24 Q18 48 29 66 C45 98 38 109 25 117',back)
        hem=join(L,R[::-1])
        q=redist(hem,115)[34:83]
        rubber=join(q,q[::-1]+[0,9])
        shape(rubber,'75594c',1.02)
        with clip(join(hem,R[:1])):
            field(hem,boots.LC)
            with solid(boots.LC,'9c7666',w=0,gain=.39,bias=-.2,edge=0):
                loft_edges(L,R,.9,n=121)
            field('26 -50 Q11 23 22 70 Q35 99 26 113 L48 122 55 -41Z','a38373',.45+.41*back)
            if back:
                field('-40 -51 L42 -29 Q21 55 34 97 C16 65 -31 56 -40 -51Z','91705f',.53*back)
                field('-28 -22 Q-5 -5 7 35 Q-14 84 21 120 L-47 102Z','a27c6e',.31*back)
            p=blendcurve('-30 73 Q-10 57 23 70','-27 67 Q-7 54 22 62',back)
            stroke(p,.59)
        line(hem,1)

def rumpled_shaft(leg):
    # The compressed ankle has one extra forward pleat beside the heel.
    L='-132 120 Q-118 247 -96 350 C-75 392 -141 405 -116 468 C-146 497 -107 538 -121 558 C-158 584 -97 618 -95 668'
    R='139 120 Q113 252 99 343 C79 405 117 423 97 466 Q77 494 115 529 Q124 550 108 568 Q125 585 114 598 Q146 652 93 661'
    edge=join(L,'-95 668 C-53 665 51 559 93 661',curve(R)[::-1])
    with clip(edge):
        field(edge,'b38b77')
        with solid('c8a08b','8a665a',w=0,gain=.58,edge=.03):
            loft_edges(L,R,.88)
        field('-133 270 Q-21 337 133 254 L118 468 Q50 518 -31 466 Q-106 413 -133 270Z','916b5f',.55)
        field('-124 471 Q-107 432 -74 460 Q-67 441 -90 331 Q-38 400 -31 466 Q49 490 88 465 Q56 497 -71 477Z',boots.LC)
        field('-141 525 Q-91 533 -62 566 Q-26 540 104 530 L114 571 Q-39 560 -85 605Z','8e665f',.73)
        field('-115 586 Q-46 634 35 564 Q-70 602 -97 557Z','efbf9b',.56)
        for p in ['-84 380 Q-19 485 66 449','-116 489 Q-21 548 66 485','-113 551 L-59 586','-96 605 C-47 650 80 553 109 608','85 396 Q62 455 86 510','-70 487 L-11 518']:
            stroke(p,.65,SEPIA)
    line(edge,.93,loop=True)

def shorts(twist=0):
    # Flattened waistband, two free hems. The open edges wrap around the
    # thigh and have an asymmetric centre split.
    d=clamp(twist,-1,1)
    x=568+29*d
    L=curve('430 1028 C438 986 444 896 482 864')
    R=curve('698 1017 C694 974 677 903 650 865')
    upper=bez(L[-1],[531,848],[610,837],R[-1])
    s=[x,1015]
    split=join(bez(R[0],[662,1033],[x+61,1042],[x+7,1040]),
               [[x+7,1040],[x+6,1016],[x,1016],[x+1,1046]],
               bez([x+1,1046],[x-39,1022],[484,1020],L[0]))
    shapeP=join(L,upper,R[::-1],split)
    with clip(shapeP):
        field(shapeP,ICE)
        with solid(ICE,ECRU,w=0,edge=.09,gain=.38,bias=-.11):
            loft_edges(L,R,.75,n=156)
            for sign in (-1,1):
                ball(x+sign*64,1014,20,72,121,90,k=34,n=63,m=81)
        field('442 889 Q522 933 679 864 L720 1016 654 999 Q639 974 519 951 L449 976Z',IVORY,.65)
        field(bez([605,967],[650,981],[681,1017]),FOLD,.4)
        with X(x,1015):
            field('-79 -42 Q-36 -7 2 -12 Q60 -41 77 -46 L12 -10 56 -13 Q3 -2 16 27 L-3 41 0 7 Q-8 -7 -79 -42Z',IVORY)
            for p in ['-71 -38 Q-32 -20 -20 -13','-55 -44 L-21 -17','-3 -1 Q41 -14 71 -40','20 -7 L64 -15','20 -70 Q29 -56 21 -12','-2 -13 L-17 -22']:
                stroke(p,.53)
        field('443 1024 C443 982 455 927 498 872 Q444 891 411 1030Z',IVORY)
        stroke('446 960 Q458 894 493 865',.67)
        stroke('454 926 Q481 933 522 908',.42)
        stroke('477 924 L484 911',.42)
        field('421 953 Q448 979 511 947 L520 1026 428 1042Z','cab6a8',.69)
    # reverse at sides of shorts
    shape('430 1027 Q426 1036 440 1043 L442 1026Z',FOLD,.78)

    line(shapeP,1,loop=True)

def hip_belts(spin=0,purse_lift=0,buckle_x=0,sheen=.36,dark=.04):
    # Deep saddle belt, keeper, diagonal overbelt and the two belt loops.
    v=clamp(spin,-1,1)
    m=A([654+buckle_x+52*v,957+4*v])
    end=m+[47,17]
    path=bez((448,964),(496,969),(596,919),(664,870))
    band(path,[36,36,37,37],dark=dark,shiny=.13,side=.996,thread=.72,st=0)
    band(bez((472,866),(532,886),(m[0]-41,940),end),[37,37,38,41,37],dark=dark,holes=(),thread=.6,st=0,light=.085 if sheen>.42 else 0,shadow=.13,shiny=.19)
    for h in (.312,.582):
        cx,cy=at(bez((472,866),(532,886),(m[0]-41,940),end),h)
        oval(cx,cy,2.19,2.41,STRAPS,.52)
    with X(*m,.338,.345,a=22-v*5):
        band('-44 3 Q59 -4 118 1 L162 4',[103,115,101],st=.1,dark=.1,shiny=0)
        shape('80 -49 Q92 -65 102 -60 L114 -57 Q128 -34 119 51 Q117 64 100 65 L79 63 Q70 38 80 -49Z',CAMP,.78)
        shape('130 -59 L157 -58 167 56 142 64 Q124 65 130 -59Z',CAMP,.79)
        stroke('92 -29 L96 43',.49,STRAPS)
        buckle(0,0)
    # The pouch follows the opposite belt. It swings out on the turn.
    with X(468+70*max(v,0)+35*min(v,0)-18*purse_lift,984-21*purse_lift,.382*(1-.41*max(0,-v)),.329,a=4+24*purse_lift+v*11,pivot=(218,1056)):
        purse(0,0,sheen)

def blade(x,y,angle,scale=1,guard_turn=.96,length=1,back=0,just=0,pitch=1,mirror=1):
    # Hilt is the pivot, with the case separately foreshortened.
    with X(x,y,.354*scale*mirror,.383*scale*pitch,a=angle):
        if just!=1:
            with X(s=.86,sy=1):sheath(length=length)
        if just!=-1:
            grip()
            with X(s=guard_turn,sy=1,a=54 if angle>=8 else 12 if abs(angle)<18 else -8):guard()

def waist_shape(turn=.37):
    # Stays contract over the small of the back. A second, slightly
    # larger section flares over the hips.
    t=turn
    w=abs(t)
    seam=559+t*66
    u=lin(123)
    L=curve('480 739 Q497 767 502 794 Q498 800 503 803 Q500 809 501 814 Q492 842 452 909')
    R=curve('641 733 Q632 775 636 813 Q656 861 681 910')
    def drift(p,side):
        d=p.copy();x,y=p.T
        a=lift_zone((y-729)/171)
        d[:,0]+=(1-a)*(2*t+sin(t*pi*.52)*2.8-side*w*3)
        d[:,1]+=(1-a)*t*(-side*4.)
        return d
    L=drift(L,-1);R=drift(R,1)
    top=join(bez(L[0],L[0]+[8,-26],[seam-37,738],[seam,720]),bez([seam,720],[seam+21,727],R[0]+[-8,-7],R[0]))
    center=seam+6*t
    base=join(bez(L[-1],(501,925),(center-39,949),(center,958)),
              bez((center,958),(center+19,931),(666,917),R[-1]))
    p=join(top,R,base[::-1],L[::-1])
    with clip(p):
        field(p,CACAO)
        with solid('75574e','513833',w=0,edge=.05,gain=.49,bias=-.17):
            loft_edges(L,R,.82,n=182,m=133)
        edge=offset(R,[18,21,12,33])
        field(join(R,edge[::-1]),'452c28',.31)
        field('448 715 Q523 750 624 722 L635 746 Q522 757 463 732Z','4d332b',.51)
        for j,f in enumerate([.098,.218,.331,.825,.881]):
            h=f+(1-abs(f-.5)*1.64)*t*.307
            z=mix(redist(L,144),redist(R,144),h)
            line(z,[.33,.68,.56,.37,.66,.53])
            if j in (2,4):
                line(offset(z,-3.2),.36,INK,.75)
                stroke(offset(z,2.1),.34,'d09975',.42)
        for x in [490,500,520]:stroke(bez((x-4,800),(x+5,807),(x+13,803)),.27)
        path=bez([seam,720],[seam+4,771],[seam+5*t,824],[seam+3*t,948])
        for sign in (1,-1):
            line(offset(path,sign*2.3),.66)
            stroke(offset(path,sign*4),.31,'cc8d71')
        # small crossed cord, double ink with a muted leather core
        for j in range(4):
            y=754+j*37
            x=seam+2+t*j
            for side in (-1,1):
                a=[x-8.3*side,y-8.4];b=[x+8.3*side,y+8.4]
                for x0,y0 in (a,b):oval(x0,y0,2,2.4,'af7f6b',.5)
                c=bez(a,(x+side,y+.7),b,n=24)
                line(c,1.36)
                line(c,.42,'be9281')
    line(p,.99,loop=True)
    return seam

def scallop_rim(path,width,count=7,phase=.2,side=-1):
    p=redist(curve(path),211)
    u=lin(len(p))
    theta=(u*count+phase)*tau
    n=unit(perp(np.gradient(p,axis=0)))*side
    a=lin(19)[:,None,None]
    h=width*(.54+.4*(.5+.5*np.cos(theta))**.28+.076*np.cos(theta*.71))
    q=p+a*n*h[:,None]
    mesh3=xyz(q[:,:,0],q[:,:,1],a[:,:,0]*np.cos(theta-.5)*width*.42)
    field(join(q[0],q[-1,::-1]),IVORY)
    with solid(ICE,IVORY,w=0,gain=.69,edge=.15):
        mesh(mesh3)
    line(join(q[:,0],q[-1],q[::-1,-1]),[.74,.89,.85,.94,.98,.78])
    for i in range(count):
        f=int((i+.5-phase)/count*210.)
        if f>0 and f<len(p)-4:
            k=bez(q[-1,f],q[8,f-1],p[min(f+3,len(p)-1)])
            line(k,[.67,.51,.03])
            stroke(q[:14,f+2],.4,'a08c80')

def chemise(turn=.37):
    center=559+turn*65
    for side in (1,-1):
        width=82+55*turn*side
        with X(center,724,-side*width/86,1):
            upper='0 -36 C12 -54 39 -60 61 -50 C82 -44 87 -24 87 -10 Q86 3 78 12'
            c=curve(upper)
            field(join(c,[[70,8],[20,1],[0,0]]),IVORY)
            scallop_rim(c,13.5,9 if side*turn>0 else 8,phase=.41*side)
            top='0 -35 Q23 -63 59 -49 Q86 -39 85 -16 Q85 -2 70 11'
            btm='-3 -1 Q4 -3 16 2 Q48 16 66 7 L70 11'
            btm=blendcurve(btm,'-3 -1 Q20 1 33 4 Q56 12 64 4 L70 11',clamp(-turn*side))
            p=join(top,btm[::-1])
            field(p,ICE)
            with clip(p):
                with solid(ICE,IVORY,w=0,edge=0,gain=.41,bias=-.17):
                    loft_edges(top,btm,.99,n=111,m=65)
                field('13 -40 Q40 -68 66 -25 Q81 -23 78 -16 L96 -50 29 -86Z',UNDER,.46)
                field('27 -5 Q50 11 65 -2 Q79 -11 78 -33 L96 -7 70 24 31 17Z',IVORY,.62)
                for k,z in [('13 -45 L17 -28',-2.8),('30 -51 Q39 -48 40 -32',4),('48 -53 Q55 -45 55 -36',3),('67 -45 L75 -24',3.1),('18 -2 Q25 -8 26 -20',-4.8),('40 11 Q50 3 52 -14',4),('51 9 Q59 5 64 -9',3.1),('66 8 Q72 5 79 -7',-3.6)]:
                    f=curve(k)
                    field(join(f,offset(f,[0,z,z*.61,0])[::-1]),FOLD,.79)
                    stroke(f,.57)
            line(top,[.62,.53,.65,.72,.88])
            line(btm,[.89,.89,1.01,.93,.76])
    stroke(bez((center-1,685),(center+4,699),(center,716)),.58,SEPIA)

def collarbone(turn=.37,open_neck=False,shoulder=0):
    # Shoulder and neck surfaces. The upper rim remains filled until
    # the following cut to the neck.
    s=turn
    v=abs(turn)
    top='434 622 Q444 598 466 599 C498 600 506 590 511 585 Q514 581 521 585 L540 592 Q549 590 556 587 Q563 596 593 601 Q626 600 637 627'
    if open_neck:
        top='434 622 Q444 598 466 599 C505 596 514 593 511 570 L508 532 562 533 560 570 C559 599 561 598 592 601 Q626 600 637 627'
    l='434 622 Q424 642 424 699 Q453 685 477 702 L486 686 Q484 719 495 750 L557 780'
    r='637 627 Q648 670 653 698 L622 693 623 657 Q639 708 624 759 L557 780'
    path=join(top,r,curve(l)[::-1])
    with clip(path):
        field(path,WARM)
        with solid(WARM,'e5b4a8',w=0,gain=.42,edge=.13,bias=-.2):
            q=section([(570,501,568),(595,475,589),(601,458,612),(628,431,640),(666,424,643),(735,455,635),(785,509,571)])[0]
            mesh(q)
            if open_neck:
                loft([(535,512,27,36),(534,570,26,32),(536,618,34,41)],k=57)
        soft(541,682,96,89,'ffcfbf',.47)
        for d in [-1,1]:
            soft(534+d*85,622,40,29,'ffaf9e',.28)
            with X(547+d*69,604,s=d):
                field('3 30 Q13 64 0 82 L11 97 10 75Z',PINK)
                stroke('5 39 Q15 56 8 88' if d==1 else '5 50 Q-6 67 6 94',.72,'5c352e')
        if open_neck:field('505 550 Q524 588 578 604 Q548 615 525 598 L501 590Z',PINK,.85)
        with X(16*turn,0):
            flick('474 601 Q507 608 526 607 L545 615',4,'dda695',.74)
            flick('553 616 Q566 602 599 606',4,'d6a396',.71)
            stroke('476 602 Q488 608 527 607 L545 615',.5,'8f5d50',.74)
            stroke('553 616 Q566 603 593 606',.47,'8f5d50',.71)
            stroke('546 648 Q558 653 569 672',.76,'9e6458',.83)
        soft(447,621,15,9,'fff9ec',.78)
        soft(614,617,21,9,'fff7ea',.71)
    line(path,1,loop=True)

def outfit(turn=.4,open_neck=False,bagswing=0,hip=0):
    shorts(hip)
    collarbone(turn,open_neck)
    waist_shape(turn)
    chemise(turn)
    hip_belts(hip,bagswing)

def costumed(t):
    with inframe(t),pen(2.93):
        if t>436:blade(715,946,15,just=-1)
        stand(t)
        outfit(.46 if t>436 else .31,t>436)
        if t>436:blade(715,946,15,just=1)
        else:blade(707,945,-6.4,guard_turn=.6,length=1.14)
