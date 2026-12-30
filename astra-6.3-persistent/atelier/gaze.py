"""The approach into the face and the emergence of the eyes. This file
also carries the small-scale eye model used by the travelling camera.
Larger versions for the close inserts are in vitreous, limbus, meniscus
and capillary. Each eye has independent timing and reflections."""
from .head import *

RIM_L='184 675 C114 676 74 766 75 837 C76 932 119 998 194 1000'
RIM_R='184 675 C257 676 296 762 294 845 C293 936 258 1000 194 1000'
IRIS=join(RIM_L,curve(RIM_R)[::-1])
CORNEA='-42 784 C-8 714 69 650 181 668 Q276 671 300 725 Q332 867 289 955 Q269 1000 194 1000 C64 1035 -55 907 -42 784Z'
INK_TOP='-84 705 Q-41 711 -7 690 Q11 677 47 661 Q32 652 21 632 Q44 655 73 650 Q93 640 130 631 Q119 619 115 588 Q124 620 146 626 C208 620 282 652 324 717 L295 694 Q316 715 329 739'
INK_BOTTOM='-84 705 Q-36 720 -42 811 C-13 747 62 678 160 673 Q248 670 315 734 L298 707 329 739'
LASH=join(INK_TOP,curve(INK_BOTTOM)[::-1])
CILIA='-22 862 Q12 978 149 1001'
BROW='-24 441 C91 362 239 306 305 356 C259 338 112 361 -24 441Z'
BROW_L='-24 441 C91 362 239 306 305 356'
BROW_R='-24 441 C112 361 259 338 305 356'

def piece(p,intervals,w=.6,c=INK,a=1):
    """Pen lifts on small arcs of a line as the ink flows down it."""
    p=curve(p)
    if np.ndim(intervals)==1:intervals=[intervals]
    for u,v in intervals:
        q=at(p,np.linspace(u,v,13+int((v-u)*86)))
        line(q,[.03,.85*w,1.04*w,.92*w,.04],c,a)

def blush(right,pink=1,hashes=1):
    soft(112,1090,313,260,'ffab99',.25*pink,2.25)
    soft(99,1091,260,147,'f39688',.16*pink,1.7)
    hatch=[(92,1078,-28,47),(119,1065,-30,71),(143,1068,-29,68),(168,1060,-30,82),(192,1074,-17,57),(214,1091,-8,28)]
    if right:hatch=[(95,1086,1,37),(118,1072,9,61),(143,1067,11,66),(171,1066,17,76),(195,1067,20,62),(218,1079,17,41)]
    for xx,yy,dx,dy in hatch:
        line(bez((xx,yy),(xx+dx*.46,yy+dy*.5),(xx+dx,yy+dy)),[.19,.34,.38,.34,.21],'c27768',hashes*.43)

def eyelid_shadow(t,edge=1):
    shadow='130 600 Q200 567 280 581 Q314 588 323 620 Q327 635 310 626 Q234 563 130 600Z'
    field(shadow,'e7b9a6',.73)
    line('85 613 Q210 556 315 628',[.16,.36,.44,.41,.26],a=.91*edge)
    stroke('174 588 Q255 587 302 603',.44,SEPIA,edge)
    stroke('0 659 L56 624',.38,SEPIA,.21)

def eyebrow():
    field(BROW,'e9d3b3')
    line(BROW_L,[.31,.49,.48,.5,.37],'36252a',.99)
    line(BROW_R,[.29,.47,.45,.37,.48],'342329',.94)
    flick('34 409 Q147 341 242 346',3,'fff1cf',.14)

def sable(t=396,depth=1):
    # A convex dark ribbon with a rusty inner tip, combed ridges catching
    # the rectangular soft box. A few tufts detach from the main brush.
    with clip(LASH):
        field(LASH,'281e20')
        with solid('302426','110f15',w=0,gain=.73,bias=.28,edge=.17,light=(-.4,-.72)):
            loft_edges(INK_TOP,INK_BOTTOM,.7,169,63)
        soft(298,710,88,113,'d08f7a',.56,1.23,40)
        soft(-11,728,64,124,'b8816d',.45,1.36,44)
        soft(156,651,134,28,'ffdfc2',.11)
        for i in range(34):
            v=i/34
            k=-2+39*v
            p=bez((-11,704+1.46*k),(64+k*.4,633+k*.74),(192,568+k*1.29),(327-24*v,712+k*.91))
            a=.18+.098*cos(7*i)
            col='cbaa9d' if i%3==1 else '100d10'
            u=.13+.24*sin(i*15.3)
            for r,s in [(max(.01,u),.46+.23*cos(i*8.4)),(.65+.11*cos(i*8),.95-.18*sin(9*i))]:
                if s>r:flick(at(p,np.linspace(r,s,37)),1.3+1.28*(i%5==0),col,a*.99)
        flick('63 674 Q113 641 187 648',8,'d6b9af',.14)
        flick('112 658 Q195 637 257 675',3,'ccacab',.25)
        flick('72 663 L93 652',2,'e5c8b8',.3)
        flick('130 630 L120 606',3,'ecc1b3',.28)
        flick('33 644 Q48 654 70 655',2.1,'e6cdb1',.28)
    line(INK_TOP,[.31,.55,.59,.52,.39,.4,.54,.42,.46,.47,.24],'1a1113')
    line(INK_BOTTOM,[.55,.81,.84,.74,.88,.67,.45,.27],'150e13')
    stroke('157 625 Q241 620 326 693',.59,'170f12')
    stroke('238 645 Q280 657 326 716',.47,'190d10')
    stroke('292 695 L325 736',.28)
    stroke('-47 716 Q-10 687 21 669',.67)

def sclera(t=396):
    # The white of the eye is shaded under the lash and picked out
    # with short lower hairs.
    with clip(CORNEA):
        field(CORNEA,'f9f6f3')
        with solid('f9f6f4','dfd6d3',w=0,gain=.21,edge=.1,bias=-.23):
            ball(134,826,0,195,184,159,n=91,m=123)
        field('-60 869 C-14 766 66 716 173 703 Q238 692 315 765 L336 604 -98 554Z','d8cfce',.77)
        soft(288,919,62,144,'fffefa',.46)
        soft(64,940,119,111,'fffbfa',.31)
    if t>=366:
        for j,(x,y) in enumerate([(22,941),(39,959),(63,978),(90,993),(120,1001)]):
            d=9+3*sin(j*4.34)
            line([[x,y],[x-d,y+d*.76]],[.48,.35,.24],'58362f',.94)
        stroke('155 1006 Q181 1004 204 998',.52,'372024',.94)

def silver_iris(t=396,right=False,drift=0):
    with clip(IRIS):
        field(IRIS,'383136')
        with solid('3e373a','18171b',w=0,gain=.64,edge=.02,gloss=.011,bias=-.19):
            loft_edges(RIM_L,RIM_R,1.11,n=151,m=145)
        for j in range(12):
            var=sin(j*731)
            k=j*4
            q=bez((80,800+k),(123,670+var*3+k),(229,639+k),(288,797+k))
            flick(at(q,np.linspace(.08,.39+.26*var,39)),1.6+float(j%3==0),'f6e5d5',.108+.054*var)
            flick(at(q,np.linspace(.62,.91+var*.08,31)),1.5,'d6bfaf',.18)
        soft(181,938,129,139,'d6dce4',.56,.59)
        L='191 724 C135 719 78 778 81 855 C82 927 125 997 200 1001'
        R='191 724 C268 726 299 794 288 879 Q280 993 200 1002'
        p=join(L,curve(R)[::-1])
        with clip(p):
            field(p,'63768f')
            with solid('6a7e98','384961',w=0,bias=-.24,gain=.4,edge=.11):
                loft_edges(L,R,.76,141,83)
            soft(184,750,137,98,'263047',.11)
            soft(183,792,94,42,'b0cae3',.086)
            # Floor and face of the studio light reflected in the pupil
            pool='98 852 Q124 788 190 783 Q250 782 282 843 C299 952 242 1026 181 1007 C125 991 79 948 98 852Z'
            with X(y=keys(t,{362:122,364:141,366:75,368:29,370:0})):field(pool,'b8bfcc',.98)
            soft(173,906,79,110,'cfd4dc',.19)
            soft(187,855,41,68,'7585a1',.14)
            q=keys(t,{362:0,364:.05,366:.15,368:.52,370:.79,372:.89,374:.985,376:1})
            if q>0 and t>=366:
                oval(197,994-40*q,53*sqrt(q),4+41*q,'eddfd2',a=.94)
                soft(195,958,64,62,'fff3dd',.21)
            if t>=372:
                g=step(372,376,t)
                for x,y,rx,ry in [(138,893,5,15),(147,908,4,13),(158,914,3.5,10)]:
                    oval(x,y,rx,ry,'f6e0df',angle=47,a=.63*g)
                for x,y,rx,ry in [(248,891,4,10),(240,903,3.5,10),(232,908,3.3,8)]:
                    oval(x,y,rx,ry,'f9e6e5',angle=-59,a=.54*g)
            with X((195 if not right else 192)+drift,836+keys(t,{364:-160,366:14,368:7,370:0}),keys(t,{362:.78,366:.84,370:.93,376:1}),1,a=-2):
                with solid('556071','343c49',w=.51,edge=.3,ink='211d26',gain=.46,bias=-.25):
                    ball(0,0,0,22.5,51,16,n=66,m=51)
        if t<=370:
            field('71 877 Q72 723 187 728 Q261 726 305 852 L317 661 68 657Z','46546c',.89)
        line(L,[.59,.7,.68,.69,.57,.27,.04],'25242a',step(370,372,t))
        line(R,[.54,.61,.58,.63,.59,.51,.05],'25242a',step(370,372,t))
    line(RIM_L,[.76,1.01,.87,.63,.84,.92,.49,.18],'1e1820')
    line(RIM_R,[.87,.85,.78,.82,.73,.68,.54,.25],'191820')
    flick('125 969 Q171 1010 241 991',10,'fff3e8',.37)

def eye(x=185,y=836,s=1,sy=None,angle=0,*,right=False,t=396,cheek=True,brow=True,brow_shift=(0,0)):
    with X(x,y,(-1 if right else 1)*s,sy if sy is not None else s,angle,pivot=(185,836)):
        if cheek:blush(right,step(368,376,t),step(374,378,t))
        if brow:
            with X(*brow_shift):eyebrow()
        sclera(t)
        silver_iris(t,right)
        sable(t)
        eyelid_shadow(t)

def nose(t=396,sparkle=1):
    with X(540,1084,keys(t,{358:.56,360:.67,362:.78,364:.89,366:.96,368:1})):
        with opacity(.89*step(358,362,t)*step(380,371,t)):
            field('1 1 C4 -86 19 -82 49 -38 Q73 -8 29 7 Q11 11 1 1Z','efcbbd',.72)
        p='-57 -33 C-53 -41 -29 -83 -12 -72 Q2 -64 3 -42 Q1 -1 -12 1 Q-38 6 -56 -19 Q-62 -24 -57 -33Z'
        field(p,'fffdf8',.92*sparkle)
        soft(-24,-36,47,61,'fffef8',.34*sparkle)
        oval(0,1,2.27,7.38,'211417',angle=-3)
        if t<=362:
            piece(p,[(.02,.17),(.701,.74),(.8,.849)],.62,'4b3330',step(363,358,t))

def smile(t=396):
    if t<=359:
        line('492 1283 L502 1285',[.3,.59,.23])
        return
    width=keys(t,{360:.72,362:.86,364:.95,366:1,368:1.02,374:1})
    soft(538,1292,101,30,'f5bfae',.18)
    with X(540,1288,width,1):
        for side in (1,-1):
            with X(s=side,sy=1):
                p='-118 -31 Q-90 -8 -20 -1'
                if t<378:
                    r=keys(t,{360:.7,362:1.,364:1.,368:.96,372:.8,374:.51,376:.21,378:0})
                    with X(-117,-29,r,r):
                        field('59 13 Q-12 -38 -15 -1 Q-17 29 59 13Z','ebbcab',.51)
                        stroke('72 18 Q37 13 11 -10 C-13 -28 -29 0 -12 5',.67,'29191a')
                if t>=364 or side==1:
                    line(p,[1.51*step(359,377,t)+.4,1.04,.48,.36,.31,.27,.23],'1b0d10')
                    if t>=374:oval(-117.4,-31,3.33,3.,'190c0e')
                else:
                    piece(p,(.05,.62),.72)
        if 360<=t<372:
            piece('-35 -1 L43 0',[(.1,.3),(.45,.6),(.6,.99)],.39)
        if t>=362:
            soft(-11,18,16,7,'fffef0',.74)
            oval(-11,18,8,2.5,'fffffc',a=.58)

def face_time(t):
    return int(tick(t)) if 364<=t<=375 else 378 if t==379 else t

def eleventh(t):
    from . import closeup,vitreous,caustic
    t=face_time(t)
    x,y,s,alpha=keys(t,closeup.ZOOM)
    u=clamp((s-1.)/.5)
    with X(x,y,s,pivot=(540,closeup.CHIN)),pen(4.29+2.04*u):
        closeup.shoulders(t,u,alpha)
        closeup.ears(t,u)
        f,a,b=closeup.head(t,u)
        if t>=370:
            with clip(f),X(540,closeup.CHIN,1/s,pivot=(x,y)):
                for right in (False,True):
                    with X(1080 if right else 0,0,-1 if right else 1):vitreous.rose(right,step(369,377,t)*(.825 if t<377 else 1.),step(374,379,t)*(.652 if t<=376 and right else 1.))
                caustic.ribbon(t)
        closeup.outline(t,a,b,u)
    caustic.flare(t)
    if t>=358:
        with pen(3.93):
            for right in (False,True):
                if t>=376:
                    with X(1080 if right else 0,0,-1 if right else 1):
                        vitreous.brow()
                        if t<=377:vitreous.dawn(t,right)
                        else:
                            vitreous.painted(t,right)
                            caustic.focus(t,right)
                    continue
                from . import arch
                with X(1080 if right else 0,0,-1 if right else 1):arch.form(t,right)
                if t<=363:
                    from . import capillary
                    with X(1080 if right else 0,0,-1 if right else 1),pen(4.526 if t<=361 else 4.756):
                        if t<=359:capillary.first(t,right)
                        elif t<=361:capillary.second(t,right)
                        else:capillary.tide(t,right)
                elif t<=366:
                    from . import meniscus
                    with X(1080 if right else 0,0,-1 if right else 1),pen(4.439):
                        if t==364:meniscus.rise(right)
                        else:meniscus.fan(right)
                elif t<=370:
                    from . import limbus
                    with X(1080 if right else 0,0,-1 if right else 1),pen(4.205):
                        limbus.eye(t,right)
                else:
                    with X(1080 if right else 0,0,-1 if right else 1):
                        vitreous.dawn(t,right)
            from .rouge import bridge,crescent,curve_in
            bridge(t)
            with opacity(.658 if t==378 else 1.):
                crescent(t)
                curve_in(t)
            if t==378:
                soft(515,1273,225,84,'fffefc',.286,1.42)
                soft(422,1259,36,31,'ffebd5',.116,1.02)
                soft(655,1255,38,32,'ffebd8',.095,1.27)
