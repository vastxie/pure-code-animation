"""Smaller hand, rolled cuffs and shoulder folds used throughout the turns.
The small hand has its own joint limits and drawing scale, to avoid reducing
a dark closeup contour to a single pixel at a distance."""
from .figure import *

def little_hand(x,y,angle=0,s=1,*,mirror=1,spread=.45,flop=.0,curl=0,
                bend=0,slim=1,backs=False,thickness=.9,gesture=None,touch=0,lit=1):
    # In local coordinates the fingers point towards +Y and the thumb
    # is to the left. Targets and mid-joints use the same pose transform.
    with X(x,y,s*mirror*slim,s,a=angle):
        p=clamp(spread,0,1.5)
        def bendfn(v):
            x,y,z=v.T
            u=lift_zone((y-30.)/55.)
            h=lift_zone((y-53)/48)
            return xyz(x+bend*u+flop*h*(1-.016*x),y-curl*h*(1+.01*x),z-abs(curl)*h)
        with warp(bendfn):
            roots=[[-15,22,9.7],[-19,38,6.9],[-5,38,7.2],[8,38,6.8],[19,36,6.2]]
            mids=[[-25-8*p,44,6.7],[-21-7*p,69,6.2],[-7-2*p,73,6.4],[7+7*p,69,5.8],[20+12*p,59,5.2]]
            targets=[(-32-25*p,68-11*p),(-23-14*p,96-5*p),(-8-2*p,100),(7+12*p,93-2*p),(21+27*p,80-8*p)]
            if gesture is not None:
                if len(gesture)==2:
                    targets,motion=gesture
                    for i,(cx,cy) in enumerate(motion):
                        mids[i][0]=cx;mids[i][1]=cy
                else:targets=gesture
            # broad carpals to narrower wrist
            with solid('fce6db','e4b4a5',w=thickness,edge=.15,gain=.31,bias=-.21,relax=1.18):
                loft([(0,-26,14,10,0),(1,-9,18.1,13,1),(.3,5,18.9,13,2),
                      (-2,20,24.8,14,3),(0,34,25.8,14,3),(0,45,24.9,12,2),(-2,53,17.5,8,2),(-3,58,.1,.1,1)],58,75)
                for i,(base,mid,target) in enumerate(zip(roots,mids,targets)):
                    ex,ey=target
                    n=[4.45,4.5,4.5,4.4,4.0][i]
                    bx,by,wr=base
                    mx,my,mw=mid
                    x1=mix(bx,mx,.39)+(.3 if i>0 else -2)
                    y1=mix(by,my,.39)
                    pipe([[bx,by,3,wr],[x1,y1,4,mw*1.13],[mx,my,6,mw*1.15],
                          [ex,ey,4,n]],depth=1.05,k=5.8,n=53,m=49)
            with on_surface():
                field('-28 -27 L30 -22 21 9 Q9 3 -22 11Z',PINK,.73)
                soft(-1,16,25,27,'ffcfc1',.49)
                if lit<1:field('-60 -32 L75 -32 79 125 -61 124Z',PINK,1-lit)
                stroke('-16 3 Q0 7 13 3',.47,'bd8275',.41)
                if not backs:
                    stroke('-22 26 Q-4 30 4 39',.49,'9a5d50')
                    stroke('-22 30 Q-4 47 14 32',.45,'d39c8f')
                    stroke('-16 23 Q-7 18 6 14',.39,'955e54')
                else:
                    for j,(bx,by,r) in enumerate(roots[1:]):
                        stroke(bez([bx*.62,13],[bx-1,28],[bx,43]),.36,'d7a798',.22)
                    flick('18 12 L20 29',2,'fff9f4',.85)
                for i,(mx,my,mr) in enumerate(mids[1:]):
                    stroke(bez((mx-2,my+1),(mx,my),(mx+2,my+2)),.27,SEPIA,.08)

def sleeve_mouth(x,y,ang,s=1,opening=.69,wide=1,flip=1,wrist=None,phase=0,
                 bunch=.6,penw=1,far=False):
    """Tubular opening, then the hand, then the visible half of the ruffle.
    ang points down at zero. The swept opening is a ring with six lobes."""
    def ring(fr,shrink=1,n=165):
        a=lin(n)*pi-pi*.5
        h=fr*np.cos(a)
        u=np.sin(a)
        d=(.77+.23*shrink)
        r=59*d+shrink*(5.6*np.sin(a*9+phase+fr)+3.7*np.sin(a*5+.4))
        z=h*r*.84
        return xyz(u*r,5+shrink*(6.8*np.cos(8*a+.75+fr)+2.2*np.sin(5*a+phase))-opening*z*(.42 if fr>0 else .78),z)
    p=ring(1)
    q=ring(-1)
    z=lin(165)*pi-pi*.5
    neckA=xyz(58*np.sin(z),-39-(33*opening+9)*np.cos(z)+np.sin(4*z)*6,48*np.cos(z))
    neckB=xyz(57*np.sin(z),-41+(25*opening+1)*np.cos(z),-48*np.cos(z))
    def local():return X(x,y,flip*s*wide,s,ang)
    with local():
        # wall on the far side, inner dark side, and the visible rim
        back=join(neckB,q[::-1])
        field(back,FOG)
        with solid(FOG,'788391',w=0,gain=.62,edge=0):
            v=lin(19)[:,None,None]
            mesh(mix(neckB[None],q[None],v))
        line(back,penw*.84,loop=True)
        mouth=join(q,p[::-1])
        field(mouth,'707884')
        with clip(mouth):
            soft(1,3,65,56,'5b6572',.88)
            for j,a in enumerate([.06,.23,.41,.66,.81,.97]):
                v=at(q,a)[:2]
                path=bez(v,(v[0]*.6,v[1]*.65-9),(1,-12))
                stroke(path,.43,'352931')
                flick(offset(path,3),4.5,'9ca4ac',.55)
        line(mouth,penw*.87,loop=True)
    if wrist is not None:wrist()
    with local():
        v=lin(27)[:,None,None]
        wall=join(neckA,p[::-1])
        with clip(wall):
            field(wall,FOG)
            with solid(FOG,'838c99',w=0,gain=.59,edge=.21,bias=-.24):
                mesh(mix(neckA[None],p[None],v))
            for i,t in enumerate([.03,.18,.32,.49,.6,.75,.84,.965]):
                pt=at(p,t)[:2]
                tail=at(neckA,t*.84+.09)[:2]
                a=bez(pt,(pt[0]*.9,pt[1]-16),tail,n=31)
                field(join(a,offset(a,[0,5*(-1)**i,4,1])[::-1]),'7f8999',.88)
                line(a,[.7,.59,.4,.06])
            if far:field(wall,'78818d',.23)
        line(p,penw*.94)
        for i in (0,-1):line(join(neckA[i:i+1] if not i else neckA[-1:],p[i:i+1] if not i else p[-1:]),penw*.87)
        # swept, slightly asymmetric binding
        top='-65 -18 Q-80 -37 -47 -67 C-29 -89 17 -88 46 -67 Q76 -46 67 -21'
        bottom='-65 -18 Q-44 -53 -12 -49 C19 -50 37 -43 52 -20 Q59 -15 67 -21'
        def cloth(p):
            x,y,z=p.T
            return xyz(x,y+(1-opening)*(11-10*np.sin((x-12)/37))+bunch*(12*np.cos((x-49)*.038)-3)+7,z)
        with warp(cloth):
            bnd=join(top,curve(bottom)[::-1])
            with clip(bnd):
                field(bnd,FOG)
                with solid(FOG,'848e9b',w=0,gain=.76,bias=-.23,edge=.05):loft_edges(top,bottom,.61,n=78,m=65)
                field('-72 -48 Q-24 -87 61 -44 Q-15 -61 -55 -15 L-80 -4Z','93a1b0',.69)
                stroke('-50 -44 Q-5 -78 41 -61',.64)
            line(bnd,penw,loop=True)
            stroke('-55 -61 Q-26 -91 30 -83',.46)

def shoulder_roll(x,y,side=1,s=1,ang=0,high=0,flare=0):
    # Main upper edge, plus the fold just underneath it
    with X(x,y,s*side,s,ang):
        q='-52 62 Q-68 49 -77 22 C-78 -8 -55 7 -74 -27 Q-85 -50 -33 -63 C-19 -70 20 -46 31 -38 C63 -22 67 -7 70 21 Q20 -1 -19 19 Q-47 29 -52 62Z'
        inner='-62 -3 C-32 -54 27 -48 55 -25 Q70 -14 71 16 Q29 -19 -8 -2 Q-52 14 -52 52 Q-81 23 -62 -3'
        if high:
            q=blendcurve(q,'-65 28 Q-77 17 -65 -7 Q-96 -44 -62 -62 C-34 -83 11 -64 47 -44 Q75 -25 68 24 Q34 -5 -17 8 Q-39 19 -65 28Z',high)
        with clip(q):
            field(q,FOG)
            with solid(FOG,FOGS,w=0,gain=.47,edge=.03):
                pipe([[-50,30,33],[-39,-25,44],[7,-32,41],[57,-9,30]],.83,n=83,m=87)
            field('-62 -5 Q-48 -36 13 -40 Q-32 -44 -42 -31 Q-36 -43 -21 -51 L-78 -23Z','8994a4',.59)
            field('8 -29 Q62 -29 77 19 L45 37Z',FOGS)
            stroke('-64 -12 Q-54 -34 -28 -38',.57)
            stroke('-6 -40 Q32 -35 48 -18',.45)
        line(curve(q)[:int(.70*len(curve(q)))],1)
        stroke(curve(q)[int(.65*len(curve(q))):],.42,SEPIA,.83)
        A1='-65 39 C-90 23 -64 -7 -32 -20 Q11 -43 47 -18 Q70 -6 71 16'
        A2='-65 39 C-61 15 -34 -5 0 -7 Q36 -10 71 16'
        p=join(A1,curve(A2)[::-1])
        field(p,FOG)
        with clip(p):
            with solid(FOG,FOGS,w=0,edge=.13,gain=.6,bias=-.07):loft_edges(A1,A2,.99)
            field('-53 44 Q-23 -21 34 -9 L65 16 -30 47Z',FOGS,.56)
            stroke('-58 10 Q-36 -10 -13 -12',.66)
        line(p,.92,loop=True)
        stroke('-23 -48 Q21 -52 60 -18',.48)

def gathered_roll(cx,cy,cr,s=1,opening=.42,flip=1,wrist=None,kind=0):
    """Foreshortened ruffle on a tucked arm. An oval tilted away from
    the wearer, the nearer half tailored to crinkle against the wrist."""
    def here():return X(cx,cy,s*flip,s,cr)
    with here():
        back='-59 -16 Q-71 10 -55 18 Q-38 26 -21 21 Q-14 33 0 28 Q9 34 16 28 Q25 33 35 23 Q54 25 53 16 Q65 11 58 -10 Q38 -30 0 -30 Q-43 -24 -59 -16Z'
        with clip(back):
            field(back,'737c89')
            with solid('7c8591','464e5d',w=0,edge=.23,gain=.48):
                ball(1,6,0,68,46,60,n=44,m=79)
            for k in [-40,-20,14,36]:
                stroke(bez((k,32),(k*.6,0),(5,-14)),.55)
        line(back,.88,loop=True)
    if wrist is not None:wrist()
    with here():
        outer='-61 -24 Q-71 -7 -62 9 Q-61 16 -54 10 Q-42 4 -34 3 Q-28 16 -13 6 Q-8 20 3 16 Q14 9 17 13 Q20 22 28 15 Q38 5 39 10 Q43 25 51 17 Q69 -2 59 -27'
        if kind:
            # low cuff with a large thumb-side fold
            outer='-61 -24 Q-66 -6 -60 3 Q-56 12 -53 5 C-47 -4 -46 17 -37 13 Q-24 -6 -19 -4 C-5 -29 17 -13 23 -13 Q32 6 40 3 Q52 -7 52 11 Q73 -1 59 -27'
        else:
            # The first curl tucks behind the index finger
            outer='-61 -24 Q-67 -3 -60 11 Q-44 1 -38 8 Q-32 17 -27 13 C-27 1 -17 -7 -10 3 Q-2 19 6 16 Q13 17 12 10 C25 -6 28 33 36 12 C40 1 45 15 47 15 Q62 9 59 -27'
        inner='-61 -24 C-35 -69 46 -62 59 -27'
        wall=join(outer,curve(inner)[::-1])
        with clip(wall):
            field(wall,FOG)
            with solid(FOG,FOGS,w=0,gain=.49,edge=.04,bias=-.06):
                loft_edges(inner,outer,.71)
            for m in [-51,-28,2,28,48]:
                p=bez((m+5*sin(m),17),(m+4*sin(m),-3),(m-4*cos(m),-16),(m-.24*m,-37))
                field(join(p,offset(p,[3,7,4,0])[::-1]),'7f8997',.84)
                line(p,[.24,.62,.52,.04])
            field('52 -35 Q45 -4 27 28 L70 30 79 -19Z','737a85',.8 if kind else .45)
        line(wall,.9,loop=True)
        bottom='-61 -20 C-37 -21 6 -44 53 -25 Q71 -18 62 -37'
        top='-61 -20 C-76 -32 -43 -54 -27 -54 Q43 -75 62 -37'
        if kind:
            bottom='-60 -33 C-23 -16 24 -56 62 -31'
            top='-60 -33 Q-45 -68 12 -61 Q52 -60 62 -31'
        p=join(top,curve(bottom)[::-1])
        with clip(p):
            field(p,FOG)
            with solid(FOG,FOGS,w=0,gain=.51,edge=.03,bias=-.08):
                loft_edges(top,bottom,.81)
            field('30 -26 Q47 -48 44 -67 L81 -51 57 -11Z','8e98a7',.64)
            stroke('0 -39 Q22 -48 51 -41',.67)
        line(p,.95,loop=True)
        if not kind:
            stroke('-48 -39 Q-31 -59 -10 -56',.57)
