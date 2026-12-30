"""Hardened C buckle with rolled edges, internal tongue,
cross-bar and short gold pin. The curvature relaxes after impact."""
from .paint import *
from .minted import shine
from .saddler import stitch_list
from .puddleboot import roll_corner

BITE='28130f'
CUT='130a0f'
SILT='a7693b'
LIGHT='fff9d9'
CITRON='ffd783'
DUST='efc889'
MUSTARD='c18842'
BURN='ad733e'
GLINT='fffde9'
FRAME={
    130:(587.8,1014.3,1.437,1.418,21.94),
    131:(589.4,1007.4,1.305,1.304,20.8),
    132:(624.45,983.4,1.239,1.171,18.0),
    134:(674.85,950.45,1.134,1.086,14.42),
    136:(720.66,908.03,1.057,1.059,7.58),
    138:(739.32,904.55,1.04,1.034,8.8),
    140:(739.3,895.11,1.021,1.011,5.64),
    142:(735.18,897.54,1.015,1.022,6.08),
    144:(731.02,898.86,1.017,1.033,6.43),
    146:(727.49,900.56,1.014,1.034,6.71)}
def frame(t):
    return FRAME[min(t if t<=131 else t//2*2,146)]

def toes(t):
    if t==130:return -52.15,53.07,-54.75,52.8
    if t==131:return -49.56,51.72,-49.6,57.61
    if t<=133:return -51.25,54.43,-52.73,62.17
    if t<=135:return -51.53,54.03,-51.46,60.02
    if t<=137:return -54.48,57.08,-53.86,59.45
    if t<=139:return -52.09,55.41,-53.8,57.69
    if t<=141:return -49.95,54.01,-50.57,60.17
    if t<=143:return -50.74,53.22,-50.58,58.18
    if t<=145:return -51.13,54.75,-50.72,59.84
    return -50.9,54.16,-50.3,59.63

def trap(t,edge,lower):
    # Conform the band in the jaws. The two thicknesses of leather
    # sandwiched here have different edges at either side of the bar.
    cx,cy,w,h,theta=frame(t)
    a=Rz(theta)[:2,:2]
    q=redist(curve(edge),418)
    s=((q-(cx,cy))@a)/[w,h]
    x,y=s.T
    k=toes(t)
    v=np.interp(x,[-78,-51,-32,-15,2,47,71,101,129,158,186],[0,0,.54,.94,1,1,1,1,.96,.86,.0])
    stop=k[int(lower)+2]
    slide=np.interp(x,[-21,4,43,62,82,121,161],[k[int(lower)]-2,k[int(lower)],k[int(lower)]+.32,stop,stop,stop+.18,stop-.32 if t<132 else stop-.9])
    y[:]=y*(1-v)+slide*v
    return (s*[w,h])@a.T+(cx,cy)


def blank(t):
    # Draw the dies through slightly different radii in the first
    # two exposures, while the buckle is still hot.
    if t==130:L,R,T,B,c=-68.,41.,-77.7,82.7,-1.73
    elif t==131:L,R,T,B,c=-66.7,42.,-78.2,78.4,-1.65
    elif t<134:L,R,T,B,c=-64.2,35.96,-80.85,79.6,-2.98
    elif t<136:L,R,T,B,c=-63.46,36.74,-79.1,80.09,-2.17
    elif t<138:L,R,T,B,c=-63.41,34.85,-78.71,78.74,-3.78
    elif t<140:L,R,T,B,c=-63.78,34.06,-77.72,78.51,-2.77
    elif t<142:L,R,T,B,c=-63.56,37.51,-76.71,78.13,-2.29
    elif t<144:L,R,T,B,c=-63.72,36.80,-76.65,78.23,-2.04
    elif t<146:L,R,T,B,c=-63.66,35.45,-76.60,77.84,-2.60
    else:L,R,T,B,c=-64.07,35.99,-76.29,77.77,-2.44
    L+=.41 if t<136 else .88
    R+=.23 if t<=131 else 1.12
    c+=.56 if t<=131 else 1.67 if t<134 else .86
    u,b=toes(t)[:2]
    x0=R-1-.56*step(140,130,t)
    top=(x0,u-1.3)
    bot=(R-.8,b+1.7)
    outer=[
      (top,(R,u-17.2),(R-1,T+3.1),(R-10.8,T+1.84)),
      ((R-10.8,T+1.84),(-5,T+.3),(-20,T-1.4),(L+24,T+.12)),
      ((L+24,T+.12),(L+5,T+1),(L+3.1,T+12.58),(L+1.95,T+27)),
      ((L+1.95,T+27),(L-.21,-22.8),(L-.69,22.1),(L+1.59,B-25)),
      ((L+1.59,B-25),(L+2.91,B-5.64),(L+9.16,B-.39),(L+23.65,B+.05)),
      ((L+23.65,B+.05),(-26,B+.9),(-3,B+.83),(R-10.36,B+.13)),
      ((R-10.36,B+.13),(R,B-.48),(R+1.32,B-9.9),bot)]
    inner=[(top,(R-6,u-1.53),(R-10,u-1.69)),
      ((R-10,u-1.69),(11,u-1.67),(c+2.1,u-1.44)),
      ((c+2.1,u-1.44),(c,u-1.37),(c,u+.91)),
      ((c,u+.91),(c-.91,-21),(c-.76,28),(c+.48,b-1.1)),
      ((c+.48,b-1.1),(c+.48,b+1.17),(c+2.79,b+1.2)),
      ((c+2.79,b+1.2),(14,b+1.98),(R-10.3,b+1.68)),
      ((R-10.3,b+1.68),(R-4.98,b+1.65),bot)]
    a=np.concatenate([bez(*g,n=n)[:-1] for g,n in zip(outer,(28,50,37,113,34,42,32))]+[np.asarray([bot])])
    q=np.concatenate([bez(*g,n=n)[:-1] for g,n in zip(inner,(28,50,37,113,34,42,32))]+[np.asarray([bot])])
    return (a,q),(L,R,T,B,c,u,b)

def bevel(a,b,col,dim,gain=.31,gloss=.061,*,r=6.,edge=.91,depth=1.,hot='fffad8'):
    # The middle of the face is broad, almost flat. Extrude the
    # bevel and roll the rim around it. The walls turn darker.
    p=join(a,b[::-1])
    full=np.linalg.norm(a-b,axis=1)[:,None]
    v=(.5-.5*np.cos(lin(73)*pi))[None,:]
    rail=mix(a[:,None],b[:,None],v[...,None])
    rad=np.minimum(full*.494,r)
    dist=np.minimum(v,1-v)*full
    z=np.sqrt(np.maximum(0,rad**2-np.maximum(0,rad-dist)**2))
    z+=np.sin(v*pi)*np.minimum(1.22,full*.037)
    z-=np.square(rail[:,:,1])*.000743
    z+=np.sin(rail[:,:,1]*.041)*.287
    q=np.dstack((rail,z*depth))
    with clip(p):
        field(p,col)
        with solid(col,dim,hot,w=0,edge=0,gain=gain,gloss=gloss,bias=-.175,light=(-.43,-.49),relax=2.75,vary=.033):
            mesh(q)
    if edge:line(p,edge,BITE,loop=True)
    return p

def bounds(p,k=19):
    v=project(p)[:,:2]
    return (*v.min(0)-k,*v.max(0)+k)

def body(t):
    (a,b),(L,R,T,B,c,u,v)=blank(t)
    outline=join(a,b[::-1])
    gate=bounds(outline,42)
    o=1. if t<=131 else .0
    # Narrow core shadow, then the attenuated transfer onto cloth.
    with defocus(1.29,gate):
        field(outline+[3.1,4.32],'51291b',.193)
        field(outline+[8.6,23.4],'865a42',.171)
    hot=dye('eec37e','f4cb7a',o)
    p=bevel(a,b,hot,'a17341',.297,.052,r=8.,edge=0,depth=.97)
    with clip(p):
        with defocus(.961 if t>131 else 1.597,gate):
            # Inner ledge of the opening and the turned lower edge.
            hood=join(bez((c-6,u-7.4),(12,u-7.96),(R-1,u-7.1)),
                     bez((R+3,u+2),(2,u+4),(c-7,u+1)))
            field(hood,'9f672f',.636 if t<136 else .773)
            flick(bez((c-5,u-7),(3,u-8.2),(R-3,u-7.28)),3.41,'6e421e',.73)
            field(join(bez((c-3.2,u-9),(c-4.8,-4),(c-4,v+6.5)),
                       bez((c+2,v+4),(c+3,u-8),(c+4,u-7))),'d29250',.507)
            field(roll_corner(join(bez((L+2,B-19),(L+7,B-6),(L+23,B-6.35)),
                        bez((L+23,B-6.35),(2,B-4.2),(R+3,B-8.4)),
                        [(R+3,B+15),(L-6,B+13)]),4.3),'ba8b46',.921)
            field(roll_corner(np.asarray([(c-.5,v-13),(c-3.2,v+3.5),(c+1.2,v+6.65),(R-.6,v+7.04),
                (R+2,v+1.18),(c+4,v-2)]),3.87),'ab7735',.629)
            flick(bez((c-1,v+4.6),(4,v+7.4),(R,v+6.09)),3.94,'866334',.711)
            flick(bez((R-1,B-22),(R-2,B+1),(R-12,B-2)),9.66,'b88641',.855)
            soft(-24,6,50,61,hot,.772,1.873)
            soft(-16,51,24,31,'f4c277',.309,1.48,14)
            soft(-19,-55,31,31,'f8c67d',.476,2.2,0)
            # Axial highlight, cut by the load on the bottom bend.
            p0=join(bez((L+8.9,62),(L+5.1,33),(L+5.3,-35),(L+10.52,T+26)),
                    bez((L+10.52,T+26),(L+14.55,T+7),(L+27,T+5.41),(-29,T+6.43)),
                    bez((-29,T+6.43),(-4,T+6.73),(26,T+6.76)))
            flick(p0,4.62,'fff6d1',.833,curveprofile=(.24,.93,.81,.995,1.,.69,.38,.065))
            flick(bez((L+8.51,T+51),(L+8,T+3.64),(-23,T+3.1)),9.37,'ffecc5',.771)
            flick(bez((L+10.46,T+68),(L+6.91,T+4),(-23,T+7.74)),5.68,'fffef6',.99)
            flick(bez((L+8.41,T+59),(L+8.4,T+8.98),(-10,T+8.1)),3.56,'fffdf4',.991)
            flick(bez((L+8,T+59),(L+6.56,22),(L+8.53,53)),2.54,'fff3cb',.761)
            flick(bez((L+10.21,9),(L+8.91,61),(L+14.7,68.22)),8.97 if t>=132 else 6.85,'fffee6',.969)
            flick(bez((L+8.47,28),(L+6.62,61),(L+10.7,65.36)),3.18,'ffffff',.975)
            if t>=136:
                flick(bez((L+18,73),(L+34,76),(R-4,71)),4.14,'b88745',.947)
                flick(bez((-18,-68),(1,-66),(25,-66)),6.6,'f3c57f',.894)
            if t<=133:
                soft(-33,-46,26,38,'f5c882',.363,1.8,32)
                flick(bez((L+6,18),(L+3,64),(L+21,B-9)),2.84,'ffffff',.951)
        helm=join(bez((L+35,T+4.93),(L+10,T+4),(L+6,T+8),(L+5.03,T+33)),
                  bez((L+5.03,T+33),(L+3.95,-10),(L+3.12,46),(L+6.18,B-20)),
                  bez((L+6.18,B-20),(L+7,B-5.11),(L+14,B-5.32),(L+44,B-4.56)))
        line(helm,[.114,.292,.381,.407,.394,.481,.389,.296,.301,.177,.068,.219,.431,.46,.415,.317,.267,.255,.066],'673612',.929 if t>=132 else .518)
        soft(L+14,T+37,11,24,'fff9e1',.389,angle=9)
        flick(bez((L+9,21),(L+9,62),(L+14,B-14)),4.63,'fffdf3',.938)
        stroke(bez((c+1,u-5.54),(13,u-6.9),(R-.7,u-6.34)),.43,'642e14',.875)
        stroke(bez((c+1,v+3.24),(15,v+5.89),(R-.8,v+5.43)),.471 if t<135 else .394,'673217',.821)
        stroke(bez((L+7,45),(L+4,B-6.33),(L+37,B-5.49)),.289,'60320f',.735)
        if t<=131:
            stroke(bez((L+13,66),(L+25,76),(14,B-5.3)),.431,'93571a')
            flick(bez((L+13,T+32),(L+14,T+6.3),(-31,T+5.77)),5.,'fff7be',.92)
    line(a,[.91,.951,.916,.916,.894,.896,.878,.857,.879,.857,.868,.871,.868,.818,.827,.898,.897,.886,.873,.907,.964,.923],CUT)
    line(b,[.813,.706,.716,.834,.849,.796,.827,.823,.778,.869,.883,.879,.781,.729],BITE)
    return c,u,v,R

def tongue(t,c,u,v,R):
    # A shadow inside the recessed aperture falls on the leather.
    a=bez((c,u+.15),(16,u+.28),(38,u+.18),(62,u+.58))
    b=bez((c+.44,v-.91),(9,v+.16),(41,v+.59),(62,v+.61))
    inside=join(a,b[::-1])
    with clip(inside):
        field(inside,'d9997f')
        with solid('d9997f','9f5a42',gain=.116,edge=0,w=0,gloss=.008,bias=-.2):
            loft_edges(a,b,depth=.069,n=83,m=53)
        with defocus(1.331,bounds(inside)):
            field(join(a,a[::-1]+[0,6.03]),'9b5b4b',.233)
            field(bez((c+1,u-3),(c+11,u+11),(c+1,v+7)),'9e5c4e',.619)
            field(join([(41,u-2),(52,u-2),(57,v+5),(42,v+3)]),'b87262',.498)
            field(join(b,b[::-1]-[0,4.19]),'98534a',.435)
            soft(23,-3,28,58,'d8977d',.604,angle=-5)
            if t==130:
                flick('7 20 L4 54',11,'ba7462',.703)
                soft(28,21,19,47,'eeb08c',.694)
        if t<132:
            out=[(1,10),(14,21.1),(23,32),(33,48)]
            lower=[(2,15),(17,29),(34,49)]
        elif t<136:
            out=[(0,10.25),(13.1,26),(32.7,44),(47.17,56)]
            lower=[(2.1,12.6),(14.2,23.9),(26,31),(33.6,49)]
        else:
            out=[(1.47,9.1),(10.32,16.4),(19.9,31.8),(32.3,45),(46.72,52)]
            lower=[(1.11,10.8),(14.1,23.09),(27.3,39.63),(43.06,52.1)]
        up,low=u+(11.2 if t<=133 else 12.34),v-(12.97 if t>=136 else 11.431)
        k=.437 if t<=131 else .413
        for j,(seam,y) in enumerate(((out,up),(lower,low))):
            stitch_list([(x,y+.22*sin(n+.46),s,y+.11+.26*cos(n+.36)+.23*j) for n,(x,s) in enumerate(seam)],k,'3b1612',.984,t/8)
    line(a,.819 if t<=131 else .797,CUT)
    line(b,.889,CUT)
    line(bez(a[0],(c-.84,-22),(c-.47,19),b[0]),[.993,.865,.869,.892,.918,.878,.924,1.045],CUT)
    stroke(bez((c,v-6),(c+1,v+4),(51,v+2.88)),.483,CUT,.893)
    stroke(bez((c+4,v+.74),(26,v+1.73),(51,v+1.9)),.341,'763e32',.874)
    if t<134:
        stroke(bez((c+2,u-1),(31,u+1),(51,u-.02)),.594,'200909',.945)


def bar(t):
    # Two long edges plus the domed cap. Face taper and cast move
    # separately as the ring behind the clasp comes apart.
    if t==130:P,S,T,B=50.7,87.9,-64.3,79.27
    elif t==131:P,S,T,B=54.2,90.5,-67.37,74.48
    elif t<134:P,S,T,B=48.66,81.5,-71.6,75.65
    elif t<136:P,S,T,B=47.74,82.9,-70.34,74.71
    elif t<138:P,S,T,B=47.65,83.21,-69.23,74.26
    elif t<140:P,S,T,B=47.56,81.3,-69.4,74.26
    elif t<142:P,S,T,B=48.62,83.4,-66.4,74.45
    elif t<144:P,S,T,B=48.59,83.65,-66.8,73.87
    else:P,S,T,B=47.18,82.65,-67.65,73.63
    P+=[1.93,1.26,1.78,1.46,2.35,1.95,3.28,3.56,3.77,4.15][list(FRAME).index(min(146,t if t<=131 else (t//2)*2))]
    S+=.93 if t<136 else 1.46 if t<140 else 2.08
    if t>=138:
        P+=[2.72,.67,.57,1.32,2.19][min(4,(t-138)//2)]
        S+=[2.33,.99,-.87,-.21,.67][min(4,(t-138)//2)]
    x=(P+S)*.5-.72
    a=redist(join(bez((x,T),(P-.24,T-.05),(P+.26,T+3.3),(P+.09,T+16.66)),
        bez((P+.09,T+16.66),(P+1.6,-3.61),(P+1.4,25),(P+.71,B-16.29)),
        bez((P+.71,B-16.29),(P-1.44,B-1.61),(P+2.91,B+.2),(x,B))),199)
    b=redist(join(bez((x,T),(S-.17,T+.74),(S-1.8,T+4.18),(S-1.01,T+17.8)),
        bez((S-1.01,T+17.8),(S+1.4,-5.26),(S-.23,33.36),(S-1.59,B-16.12)),
        bez((S-1.59,B-16.12),(S-2.3,B+.17),(S-5.27,B+.44),(x,B))),199)
    p=join(a,b[::-1])
    gate=bounds(p,31)
    with defocus(.994,gate):
        field(p+[3.9,4.31],'612613',.221)
        field(p+[7.05,5.41],'6c2c16',.17)
        soft(S+7.1,7.3,11.52,68,'682c20',.285,angle=2)
    bevel(a,b,'efc37c' if t>131 else 'f3cb7b','a77745',.304,.053,r=7.61,edge=0,depth=1.21)
    with clip(p):
        with defocus(1.083 if t<133 else .967,gate):
            side=join(b,offset(b,5.53)[::-1])
            field(side,'ce9346',.658)
            field(join(bez((P-3,B-6.25),(S-6,B-8.13),(S-4,B-5.89)),[(S+4,B-7),(S+4,B+3),(P-2,B+3)]),
               'b38248',.893)
            heel=join(bez((P+9,T+8),(P+13,-4),(P+14,B-7),(P+7,B-3)),
                   bez((P+7,B-3),(P+15,B-6),(P+10,T+31),(P+9,T+8)))
            field(heel,'825126',.642)
            flick(bez((P+12,T+6),(P+10,B-16),(P+9,B-12),(P+5,B-3)),2.12,'6f451c',.896)
            flick(bez((P+5.65,T+4.1),(P+6.2,12),(P+6.1,B-7),(P+3.44,B-4)),5.24,GLINT,.816,
                curveprofile=(.003,.667,.953,.981,.864,.929,.676,.073))
            flick(bez((P+5,T+5),(P+6.65,-28),(P+5.5,26),(P+5.24,B-11)),2.6,'ffffff',.763)
            flick(bez((P+5,T+16),(P+6.4,T+1.3),(S-2,T+8.3)),6.4,'fffbd8',.779)
            soft(x-6.,-8,18,79,'efc67e',.396,angle=1)
            soft(S-9.76,-7,9.4,67,'efbe7a',.641)
            soft(P+4.4,66,6.9,11.53,'f8da92',.671)
            soft(x,62,15.6,11.6,'d2964c',.417)
            if t<=131:soft(x+1,-13,23,67,'f3c679',.727)
        line(bez((P+8.1,T+10.5),(P+9.6,15),(P+10.7,B-4),(P+3,B-5)),[.043,.461,.526,.536,.474,.448,.368,.496,.487,.496,.491,.38,.279,.216],'401c0a',.991 if t>=132 else .582)
        stroke(bez((P+2,B-5.4),(x,B-8.4),(S-2,B-5.63)),.299,'8f5b2d',.763)
    line(a,[.903,.837,.879,.836,.927,.867,.918,.917,.837,.889,.814,.863,.863,.893,.873],CUT)
    line(b,[.927,.899,.901,.896,.91,.876,.921,.894,.881,.866,.882,.911],CUT)

def pin(t):
    u=step(136,130,t)
    w=12.44+1.69*u
    h=5.281+.651*u
    left=-w
    right=w
    a=join(bez((left,0),(left+.07,-h*.9),(left+1.61,-h),(-w+6,-h)),
           bez((-w+6,-h),(-3,-h-.27),(5,-h+.059),(w-4.4,-h+.77)),
           bez((w-4.4,-h+.77),(w-.19,-h+.9),(w-.15,-3),(right,.29)))
    b=join(bez((left,0),(left-.19,h*.71),(left+1.11,h*.91),(-w+5,h)),
           bez((-w+5,h),(.99,h+.57),(w-2.5,h+.38)),
           bez((w-2.5,h+.38),(w+.066,h+.13),(right,.29)))
    a=redist(a,120);b=redist(b,120);p=join(a,b[::-1])
    with defocus(1.349,bounds(p,17)):
        field(p+[.61,2.09],'401d14',.524)
        field(p+[1.42,3.13],'4c2210',.313)
    bevel(a,b,'f1d098' if t>133 else 'f6de9e','986539',.287,.121,edge=.865,depth=1.03,r=4.141)
    with clip(p):
        with defocus(.771,bounds(p,10)):
            flick('-11 -1 Q-9 -5 -1 -3',3.81,'fffdf0',.991)
            flick('-7 -3 Q3 -4 11 -2',2.64,'fff4d4',.922)
            field('-12 3 Q-1 2 13 2 L14 9 -14 10Z','9d6c3f',.561)
            soft(-6,-1,6.57,5.54,'ffe7b4',.783)
    stroke(bez((left,3),(-10,h+1.36),(10,h+.81),(w+1,3)),.591,CUT)

def gild(t):
    x,y,s,h,a=frame(t)
    wet=t<=131
    with X(x,y,s,h,a):
        c,u,v,R=body(t)
        tongue(t,c,u,v,R)
        bar(t)
        with X(0,0,a=5.05 if t==130 else 1.6 if t<134 else .42):pin(t)
        if t>=132:
            with opacity(.855):
                line('-57 -43 Q-61 53 -54 65 Q-52 76 -28 74 L26 74',[.041,.351,.335,.356,.442,.391,.497,.472,.413,.564,.454,.396,.368,.348,.447,.431,.221,.147,.027],'6b431a')
                stroke('-14 -74 Q-58 -78 -56 -32',.481,'80521d')
                flick('-51 -42 Q-52 -72 -14 -71',7.39,'ffffff',.852)
                stroke('58 -52 Q58 31 56 68',.396,'5b3110')
                flick('-53 20 Q-55 55 -49 64',6.25,'ffffff',.825)
                soft(68,12,11,53,'eec27b',.533,angle=0)
        if wet:
            shine(-39,-52,52,64,.708 if t==130 else .639)
            soft(-31,-56,62,64,'ffde63',.229)
            soft(-29,-42,52,68,'ffdf6d',.157)
            soft(-48,-51,25,41,'fff674',.334,angle=26)
            with defocus(1.421,(399,839,774,1164)):
                flick('-63 -15 C-57 -62 -53 -70 -33 -70 Q4 -66 12 -65',10.89,'fffef9',.994)
                flick('-59 -19 Q-59 -72 -34 -69',12.74,'fffeff',.984)
                flick('-57 -53 Q-58 -76 -18 -65',10.01,'ffffff',.99)
                flick('-61 -11 Q-61 -38 -41 -57 Q-9 -72 3 -59',13.26,'ffffff',.956)
            soft(-40,-63,20,20,'ffffff',.982,angle=12)
            flick('-56 -19 Q-53 -65 -21 -61 L7 -62',14.22,'ffffff',.873)
            stroke('-11 -73 Q16 -74 30 -72',.513,'87551a',.876)
            flick('18 -69 L36 -70',6.72,'f5dc80',.819)
            soft(-57,32,8.64,18.37,'fff7d1',.861)
            soft(67,-23,14.28,46,'f1cc80',.518)
            stroke('54 -57 Q56 -67 64 -64',.495,'77420b')
            (aa,bb),dims=blank(t)
            with clip(join(aa,bb[::-1])):
                with defocus(1.464,bounds(aa)):
                    flick('-54 -9 Q-54 -60 -29 -62 Q-12 -63 25 -67',11.69,'fffdf7',.965)
                    flick('-51 52 Q-56 44 -55 4',10.12,'fff5ce',.906)
                    soft(-48,-45,19,25,'fffef3',.641,angle=21)
                    flick('-52 51 Q-56 9 -53 -4',3.21,'fffbea',.909)
                stroke('-46 69 Q-22 76 -6 76',.414,'77430e')
            flick('-54 -22 Q-59 -73 -17 -67',13.8,'ffffff',.927)
            soft(59,-63,12,14,'fffcd0',.765)
        elif t<136:
            shine(-47,-53,43,39,.172 if t<=133 else .083)
    if wet:
        diffuse(x+32,y-76,21,10,1.19,.457,18)
        diffuse(x+32,y+98,29,15,1.251,.614,22)
    elif t<136:
        diffuse(x+49,y-53,34,13,1.283,.477,16)

