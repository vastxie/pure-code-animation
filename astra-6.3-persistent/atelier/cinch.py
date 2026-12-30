"""Bent C frame and keeper on the turn towards profile. One edge of
the back wall is revealed progressively on the near side. The pin
projects from a slot in the taper of the lighter hide."""
from .paint import *
from .puddleboot import roll_corner

GILT='efc583'
RUSSET='bb8444'
LIT='fff6df'
CARBON='160d11'
WALNUT='4f291a'
def slide(a,b,pin,e):
    x,y,w,h,angle=pin
    ca,sa=cos(radians(angle)),sin(radians(angle))
    for i,p in enumerate((a,b)):
        u=((p[:,0]-x)*ca+(p[:,1]-y)*sa)/w
        v=((p[:,1]-y)*ca-(p[:,0]-x)*sa)/h
        r=np.where(u<0,64.,76.)
        f=np.clip(1.-(np.abs(u-24.)-46.)/r,0.,1.)
        f*=f*(3.-2.*f)
        ph=step(164,171,e)
        aim=u*ph*.142+(51. if i else -52.)-5.4*np.exp(-((u-83.)/44.)**2)
        f=np.maximum(f,.923*np.exp(-((u-91.)/35.)**2))
        d=(aim-v)*f
        p[:,0]-=d*sa*h
        p[:,1]+=d*ca*h

def brass(a,b,phase,twist=0.,bar=False):
    # Broad turned face and oblique wall share the front rail. A
    # small convex crown is applied after bending across the hip.
    a=redist(curve(a),139)
    b=redist(curve(b),139)
    border=join(a,b[::-1])
    d=phase
    if not bar:
        rear=border+[-.31-10.68*d,.85+.69*d]
    else:
        rear=border+[.34-5.69*d,.49+1.06*d]
    with clip(rear):
        z=(5.6-.00085*border[:,1]**2+.043*border[:,0])
        wall=np.stack([np.c_[border,z],np.c_[rear,z-10.4]])
        field(rear,'cb9458')
        with solid('dfb06d','a26e38',gain=.36,gloss=.23,w=0,edge=0,light=(-.39,-.62)):
            mesh(wall)
        soft(-58. if not bar else 18.,1.,38,119.,'ffdc8d',.415,1.414)
    line(rear,.798,CARBON,loop=True)
    with clip(border):
        field(border,GILT)
        t=lin(37)[None,:]
        uv=mix(a[:,None,:],b[:,None,:],t[...,None])
        relief=5.63+3.26*np.sqrt(np.maximum(0,1-(t*2-1)**14))-.00085*uv[:,:,1]**2+.043*uv[:,:,0]
        with solid(GILT,RUSSET,'fff6c3',gain=.315,gloss=.084,w=0,bias=-.23,light=(-.65,-.49),edge=0):
            mesh(np.dstack((uv,relief)))
        if not bar:
            from .vitreous import region
            with defocus(2.071,region(-80,-93,60,96)):
                field(roll_corner('-17 -53 Q-17 -65 23 -65 L37 -64 41 -37 -4 -31 -5 49 Q-5 57 41 54 L41 79 -63 76 -60 40 Q-50 67 -13 60 Q-24 16 -17 -53Z',3.86),'aa6937',.367)
                field('2 -67 Q30 -68 43 -49 L44 68 26 69 Q35 39 -5 30Z','a76627',.341)
                field('-25 69 L34 62 32 75 -39 74Z','a06a3f',.367)
                soft(-29,-3,64,96,'ffda87',.673)
                soft(-2,7,20,36,'a56431',.527)
            field('10 -85 L48 -71 43 -26 -1 -47 27 -62Z','c79954',.391)
            field('-61 33 Q-56 62 -50 64 Q-37 72 -1 67 L43 66 38 87 -58 82Z','d8a862',.405)
            field(roll_corner('-60 -11 C-57 -63 -58 -73 -32 -72 L24 -71 -2 -69 C-46 -68 -48 -64 -60 -11Z',1.427),LIT,.919)
            flick('-57 5 Q-57 -56 -46 -64 Q-40 -71 -8 -70',7.698,'fffdf7',.89)
            flick('-58 22 Q-57 57 -47 66',6.964,'fffae2',.948)
            stroke('-62 5 Q-60 -57 -51 -64 Q-42 -74 29 -72',.375,'6e4629',.774)
            flick('27 69 L-32 66',3.52,'ffdf9e',.579)
            flick('-3 47 L-4 2',3.195,'ffd794',.836)
            stroke('-56 -61 Q-48 -74 -25 -71 L31 -70',.546,'775135',.776)
            if d>.2:
                stroke('-59 -61 L-61 -14',.52,'552915',d*.731)
                stroke('-63 -22 Q-64 29 -58 53',.57,'683920',d*.769)
                flick('16 65 L-27 67',5.878,'ffda9a',.68)
        else:
            from .vitreous import region
            with defocus(2.1,region(-20,-89,63,91)):
                field('17 -71 Q34 -4 19 56 Q8 62 -2 65 L1 74 44 74 46 -67Z','ac7137',.656)
                field('3 -37 Q-2 35 6 48 Q9 18 9 -44Z','ffdc9e',.818)
                soft(4,-34,32,69,'ffe5b3',.598)
                soft(25,51,24,66,'cb8d49',.246)
            flick('3 -30 Q.5 -66 10 -65 L26 -64',4.385,'fffce5',.555+.336*(1.-d))
            stroke('8 -64 L19 -62',.561,'fff9f1',.793)
            stroke('8 61 Q9 57 9 -50',.542,'e5b876',.611)
            stroke('5 62 L5 9',.446,'683d24',.849*d)
            stroke('7 29 Q9 55 2 62 L-3 64',.516,'61391d',d*.881)
            stroke('2 -68 Q9 -60 8 -21',.523,'462614',d*.943)
            stroke('7 -41 L6 53',.425,'61391d',.823*d)
            flick('4 -62 Q13 -58 12 -13',5.11,'ffe4ae',.913*d)
            stroke('5 -64 L6 -51',.733,'512719',.93*d)
            flick('3 -54 Q1 -25 3 33',4.774,'fffddd',.847*(1.-d*.674))
            flick('13 63 L7 63',3.26,'ffe4af',.332)
    if bar and phase>.24:
        h=step(.21,.78,phase)
        stroke('6 -64 Q12 -52 9 52 Q8 63 2 65',.565,'582712',h*.743)
        stroke('10 -50 Q14 -33 12 25',.62,'ffe8b8',h*.852)
    if bar:
        line(a,[.702,.684,.58,.476,.494,.429,.456,.571,.563,.49,.521,.684,.897],WALNUT,.838)
        line(b,[.802,.847,.936,.899,.937,.847,.898,.96,.988,.938],CARBON)
    else:
        line(a,[.82,.846,.751,.804,.87,.788,.684,.663,.523,.477,.659,.416,.448,.37,.761,.773,.838],CARBON,.989)
        line(b,[.862,.785,.773,.843,.789,.867,.874,.806,.931,.843,.812],CARBON,.988)
    return border
def latch(e):
    ph=keys(e,{149:.048,152:.026,156:.019,160:.025,162:.042,164:.129,166:.281,168:.623,170:.85,172:.942,174:1.,182:1.})
    shear=keys(e,{149:.014,152:.027,154:.041,156:.015,158:.018,160:.017,162:.038,164:.021,166:.014,168:.054,170:.093,172:.127,174:.151,182:.184})
    def bend(g):
        x,y,z=g.T
        return xyz(x+.011*y+1.87*((y*.0133)**2-.5),y+shear*x+.00039*(1.-ph)*x*x,z)
    dx,dy=keys(e,{149:(.286,-.35),150:(.21,-.7),151:(.31,-.84),
        152:(.59,-1.51),153:(1.,-1.6),154:(1.18,-2.28),155:(1.44,-1.85),156:(2.12,-2.44),
        158:(2.28,-2.12),160:(.78,-1.66),162:(-.55,-1.33),164:(-.56,-1.72),166:(-.813,-2.59),
        168:(.35,-2.64),170:(.54,-1.41),172:(.56,-.79),174:(.39,-.31),176:(-.64,-1.1),182:(-1.,-1.21)})
    with X(dx,dy-1.35+ph*.9),warp(bend):
        field(roll_corner('-69 19 L118 29 124 77 81 78 76 91 52 92 26 85 27 97 -46 93Z',9),'673d2b',.14)
        end=keys(e,{149:49.6,151:49.86,154:50.81,156:52.54,158:52.8,160:51.7,162:52.3,164:49.,166:49.36,
            168:50.19,170:51.42,172:51.26,174:51.44,176:51.98,182:52.17})
        frame='37 -65 Q37 -75 27 -75 L-33 -75 Q-60 -75 -62 -51 C-65 -19 -65 19 -62 48 Q-61 73 -37 73 L26 73 Q37 74 37 64'
        cut='37 -65 L37 -53 -1 -53 Q-6 -53 -5 -46 L-5 47 Q-5 53 -1 53 L37 53 37 64'
        brass(frame,cut,ph)
        def keeper():
            shift=keys(e,{149:-.88,152:-1.,154:-1.33,158:-1.72,160:-1.4,162:-1.7,164:-1.71,
                          166:-1.8,168:-1.6,170:-1.87,174:-1.9,182:-1.67})
            with X(end+shift-ph*.92,1.+ph*1.55,1.-ph*.005,1.004,a=-.63+ph*.94):
                brass('8 -69 Q.3 -69 0 -60 L0 57 Q0 69 8 69 L18 69 Q31 69 32 55',
                      '8 -69 Q31 -70 31 -59 Q33 4 32 55',ph,bar=True)
        if e>=166:keeper()
        # The tongue is set inside the frame. Narrow darker lips appear
        # along the edge of the cut and behind the vertical bar.
        tip=keys(e,{149:end+9.,164:end+9.,166:end-1.41,168:end+2.3,170:end+4.2,172:end+5.3,176:end+4.55,182:end+4.75})
        tab=roll_corner(join(bez((-3.4,-51.4),(26,-51.27),(tip,-51.9)),
                  bez((tip,53.),(20,52.7),(-3.6,52.22))),1.83)
        field(tab,'d9977d')
        with clip(tab):
            field('-7 -64 L72 -63 84 67 -9 65Z','ebaa89',.322)
            field('-8 -62 L10 -58 4 66 -12 69Z','975643',.316)
            soft(1.2,5.3,13,66,'6f3a26',.43)
            soft(35,53,68,14,'f0bd99',.48)
            field(bez((16,-57),(43,-47),(29,44),(17,56)),'aa6d5f',ph*.166)
            boundary=15+4.6*ph
            with X(boundary):
                field('0 -58 L69 -58 70 68 -1 66Z','955349',.42*ph)
            field('-8 47 L74 51 75 64 -8 63Z','93554a',.58)
            field('-16 -58 L81 -59 77 -47 -18 -49Z','d9a493',.825)
            flick('39 -52 L5 -49',3.18,'ffdcbd',.934)
            if ph>.45:flick('18 -41 L13 42',4.1,'ffd1a9',ph*.285)
            for j in [-1,1]:
                with X(0.,41.2*j,1.,j):
                    line('2.4 0 L10.7 0',[.342,.567,.504,.42],'271610',.889)
                    line('15 .15 L24 .48',[.352,.473,.529,.24],'39211c',.866)
                    stroke('28 .38 L44 .81',.494,'43211a',.86)
                    stroke('44 1 L54 1.2',.401,'371d1a',.941)
        line(tab,[.702,.756,.827,.797,.77,.797,.811,.747,.794],CARBON,loop=True)
        stroke('-2.7 -52.5 L-2.1 49',.414,'5f3623',.713)
        stroke('-.5 -48 Q21 -46.2 43 -46',.39,'57231a',.654)
        if e<156:stroke('0 48 Q21 48 44 48',.352,'68382a',.51)
        stroke('1 49 Q16 51 38 50',.304,'ffad94',.797)
        # Keeper and curved tongue pin, each turning separately.
        if e<166:keeper()
        with X(-3.75,-.17,.982-.221*ph,1.,3.87*ph):
            with solid('f7d895','b87538','fff8ed',w=.742,ink=CARBON,gain=.453,gloss=.073,bias=-.15,edge=0):
                pipe([[-8.7,-.6,17.,4.63],[2,-.13,17.55,5.15],[8.7,.35,17.,4.71]],depth=1.,n=63,m=41)
            flick('-9 -2.6 Q-2 -4 10 -1',3.21,'fff5d1',.953)
        # A hint of lens softness on the nearest polished metal.
        x,y=project([[9,2]])[0,:2]
        diffuse(x,y,192,187,.883,.682)

def punch(e,holes):
    # The two round holes flatten at different rates, with a narrow
    # shadow beneath the inner rim. A reflection skims the first one.
    dx,dy,u,v=keys(e,{
        149:(-.7,.1,-.4,-1.6),150:(0,.44,.09,-5.46),151:(.1,2.4,.21,1.9),
        152:(-1.,-.15,1.4,-1.26),153:(-.72,1.46,-.6,-2.56),154:(-.43,-1.1,-1.99,-1.832),
        155:(-1.15,.54,-.98,-.44),156:(1.33,11.7,1.,-.13),157:(1.9,11.5,2.28,1.2),
        158:(-.86,14.48,1.46,3.5),160:(-.25,11.,-2.13,4.3),162:(.61,18.85,-1.18,-.1),
        164:(-1.31,20.68,.1,12.3),166:(.07,1.72,-.55,.61),168:(-1.87,-2.19,.3,.32),
        170:(-.11,.08,-.77,3.68),172:(-1.45,.09,.08,2.96),174:(-.96,-1.74,.49,.2),
        176:(-.87,1.82,4.02,-.94),179:(-.73,.97,2.02,-1.02),182:(-1.97,.17,.57,-.55)})
    f=step(161,168,e)
    for i,(x,y,_) in enumerate(holes):
        x,y=(x+dx,y+dy) if not i else (x+u,y+v)
        rx=(5.91+2.1*f) if not i else 6.68+f*.69
        ry=(8.664+f*.44) if not i else 7.58+1.47*f
        with X(x,y,rx/8,ry/9,11.4):
            with solid('825949','301614','ecd5c8',gain=.259,bias=-.03,w=.758,ink='17080d',edge=.04):
                ball(0,0,0,8.,8.77,4.,n=49,m=71)
            with on_surface():
                oval(-.39,-1.03,6.75,7.61,'683836',a=.979)
                oval(.47,.42,6.4,7.76,dye('967368','a78373',f),a=.93)
                flick('4 4 L1 7',2.127,'f5d5bf',.549)
            line(ellipse(-.12,.25,7.66,8.52,0,81),[.623,.67,.59,.642,.617,.636,.579,.588,.534,.531,.412],'1b0608',.957,loop=True)
            if not i and e==157:
                with defocus(3.39):flick('-5 -21 L-4 31',14,'edbfa7',.877)

def edge_back(e,a,b):
    # Thin cross section behind each turned end. The inside of the
    # belt stays in shadow until the camera can see over the upper rim.
    if e<=166:
        sx,sy=keys(e,{149:(142,821),150:(139,814),151:(134,804),152:(132,796),
            153:(131,793),154:(130,784),156:(125,766),158:(125,766),160:(123,753),162:(119,732),164:(123,708),166:(139,687)})
        with X(sx,sy,a=keys(e,{149:0.,156:1.,164:2.7,166:4.1})):
            if e<151:
                q='-3 12 Q-1 -2 12 -1 Q38 0 103 13 L81 44 4 44Z'
                if e==149:field(q,'975f4c')
                line('-3 12 Q-1 -2 12 -1 Q38 0 103 13',[.83,.86,.83,.753,.529,.1])
                flick('2 8 Q3 -3 34 2 L94 14',5,'ffc8a9',.988)
            else:
                # Squeeze to a tangent at the outer edge of the paint.
                q=bez((.3,9.),(.55,.4),(12.,-4.1),(30.,-1.2))
                lip=bez((30.,-1.2),(14.,7.),(30.,31.),(65.,55.))
                p=join(q,lip,[(24.,52.),(-3.,15.)])
                field(p,'e6a189')
                field('13 4 L27 1 24 10 33 20Z','9b5949',.86)
                line(q,[.515,.88,.85,.819,.84,.916])
                line(lip,[.81,.792,.571,.46,.786,.634,.426,.049])
                stroke('13 6 Q16 1 26 4',.519)
                flick('5 4 Q11 -2 24 -1',3.,'ffd6b8',.8)
        start=A([sx+1,sy+5])
        shift=start-a[0]
        a[:]+=shift*np.exp(-((a[:,0]-a[0,0])/54.)**2)[:,None]
        if e<=162:
            b[:]+=[.46,2.]
    if e>=170:
        # Both edges are offset from the bend, in the SAME changing
        # coordinate frame, so no intervening space opens up.
        path=b[:67].copy()
        d=path[:,0]-path[0,0]
        width=5.4+3.13*step(170,172,e)
        p=path.copy()
        p[:,1]+=(width+.98+10.*np.exp(-d/20.)+1.8*np.sin(d/102.))*(1.-np.clip((d-232)/92,0.,1.))
        p[:,0]+=7.7*np.exp(-d/22.)
        start=bez(path[0]+[.75,-5.],path[0]+[-4.7,5.],p[0]+[-2.1,-1.],p[0])
        v=join(path-[0,3],p[::-1],start[::-1])
        with X(2,8):
            field(v,'34202a',.187)
        field(v,'b27963')
        line(join(start,p),[.784,.922,.893,.868,.932,.865,.7,.601,.413,.272,.02])
        stroke(bez(start[20],start[30]+[3.,-14.],p[3]-[0.,3.]),.497)

def edge_front(e,a,b):
    if e<=166:
        with X(*a[0]):
            stroke('8 3 Q26 19 93 49',.483,'4c2c21')
            stroke('8 3 Q7 -1 19 -2',.547,'472816')
            flick('1 8 Q4 -3 12 -1',3.6,'ffdfbc',.838)
    if e>=170:
        stroke(offset(b[:13],3.5),.371,'582c29')
