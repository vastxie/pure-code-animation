"""Upper-body performance for the second turn. Units are the portrait
camera's native gate. Each cel has independent pan and pose controls."""
from .gaze import *

# Exposure sheet. The pan is still travelling over held drawings up to
# exposure 423. 401..407 share the same neutral face but different roots.
# Displacement at the chin and magnification. The first 7 exposures
# lift on ones. The turn is then held on twos beneath a moving camera.
DOLLY={
  401:(0.,0.,1.),402:(.10,159.9,1.009),403:(-.19,252.7,1.0068),
  404:(.13,322.,1.0067),405:(-.18,376.3,1.0068),406:(.54,418.4,1.0028),
  407:(.96,449.7,1.0074),409:(-2.,22.9,.9908),411:(.63,8.45,.9979),
  413:(.24,1.05,1.00008),415:(.5,-25.,.9984),417:(-.31,-51.,1.0037),
  419:(.89,-40.1,1.0017),421:(.0,-12.1,1.0001),423:(0.,-3.9,1.)}
def ride(t):
    dx,dy,s=DOLLY.get(t,(0,0,1.))
    return dx+540.*(1.-s),dy+1174.*(1.-s),s
def keypose(t):
    return t if t<=407 else min(int(tick(t)),434)
def reveal_time(t):
    return keypose(t),ride(t)[1]

# Height of shoulders, forward lean, front of bodice x and apex y,
# left & right outer fabric pitch points, breeze.
BUST={
 401:(1281,0,543,1555,61,1513,1022,1515,0),
 408:(1315+430,.015,538,2013,81,1986,1024,1978,0),
 410:(1782,.033,538,2049,82,2016,1031,2016,.02),
 412:(1791,.054,540,2032,85,2016,1033,2017,.06),
 414:(1777,.067,535,2012,84,2012,1034,2015,.08),
 416:(1702,.103,528,1982,80,1972,1032,1981,.11),
 418:(1598,.083,529,1900,89,1824,1050,1829,.23),
 420:(1521,.24,588,1825,56,1767,1030,1772,.38),
 422:(1480,.66,660,1772,25,1745,1025,1763,.66),
 424:(1462,.78,684,1752,26,1727,998,1758,.75),
 426:(1454,.91,692,1749,28,1728,980,1750,.92),
 428:(1453,.96,694,1746,30,1732,967,1751,.98),
 430:(1453,.986,697,1744,35,1735,959,1759,1),
 432:(1453,1,700,1741,37,1738,948,1760,.98),
 434:(1453,1,700,1740,40,1739,942,1761,1)}
def bust_pose(t):return BUST[min(401,t) if t<=407 else t]

def neckline(t):
    h,f,m,g,*_=bust_pose(t)
    # The amount of turn of the head leads the shoulder response.
    start_l,start_r,neckraise=keys(t,{401:(465,618,-44),407:(465,618,-44),408:(473,621,-44),410:(483,623,-45),412:(490,630,-41),414:(492,635,-36),416:(492,628,-44),418:(484,626,-43),420:(477,624,-48),422:(463,617,-41),424:(460,611,-39),434:(452,605,-34)})
    with X(0,h):
        l=join(bez((start_l-5,-223),(start_l+9,-187),(start_l+7,-61),(start_l,neckraise)),
            bez((start_l,neckraise),(start_l-12,-19),(382-f*8,6),(335-f*14,0)),
            bez((335-f*14,0),(219+22*f,-1),(219-34*f,93),(201-17*f,222)),
            bez((201-17*f,222),(175-67*f,375),(132-38*f,496),(118-15*f,766)))
        r=join(bez((start_r+5,-231),(start_r-1,-188),(start_r-9,-64),(start_r,-34+f*36)),
            bez((start_r,-34+f*36),(start_r+20,-17+f*39),(713,7+f*31),(752-f*15,0+f*42)),
            bez((752-f*15,0+f*42),(870-f*39,1+f*41),(874-59*f,107),(888-56*f,226)),
            bez((888-56*f,226),(913-59*f,407),(962-57*f,513),(964-27*f,760)))
        p=join(l,r[::-1])
        with clip(p):
            field(p,WARM)
            with solid(WARM,'ecb5a2',w=0,gain=.32,bias=-.22,relax=3,edge=.05):
                loft_edges(l,r,.83,n=147,m=108)
                ball(286+f*22,107,33,124,119,112,k=86,n=67,m=81)
                ball(788-f*33,91+f*38,20,109,134,137,k=87,n=68,m=71)
            # Shadow plane follows the cheek as the chin comes around.
            if t<410:
                s='411 -288 L681 -248 630 -18 Q612 -68 601 -52 Q592 -51 564 -36 Q542 -23 516 -45 L427 -114Z'
            elif t<416:
                s='422 -277 L693 -259 642 -8 Q624 -69 607 -76 Q591 -75 543 -49 Q492 -13 458 -90Z'
            elif t==416:
                s='415 -271 L697 -255 690 -9 Q625 -38 616 -45 Q589 -42 554 -13 Q522 3 495 -25 Q460 -38 419 -94Z'
            elif t==418:
                s='404 -195 L710 -255 817 5 Q635 29 589 47 Q530 59 459 -44Z'
            else:
                s=blendcurve('419 -290 L683 -251 622 26 Q584 24 527 -30 Q482 -78 441 -84Z','421 -286 L692 -227 624 -20 Q588 -6 530 -51 Q490 -100 454 -107Z',f)
            field(s,'edc4b6',.89)
            soft(529,-144,129,96,'dd8c7c',.19)
            soft(559,192,205,214,'ffefdf',.3)
            for side in (1,-1):
                x,y=(269+40*f,39) if side==1 else (804-54*f,42+36*f)
                soft(x,y,133,120,'ffb7a2',.26)
                with X(x,y,side):
                    flick('-24 9 Q-21 -6 -9 -7',7,'fffcf4',.9)
                    if side==1:oval(-3,-11,1.5,1.5,'fffdfa')
            # Sternum and collarbones
            x=keys(t,{401:543,407:543,408:544,410:548,412:544,414:532,416:540,418:538,420:579,422:604,424:608,434:610})
            y=44+32*f+(8 if t in (416,418) else 0)
            with X(x,y):
                field('-32 -33 Q-1 -3 18 -2 L-6 5 -29 -15Z',PINK,.42)
                P=bez((-184-34*f,-38-19*f),(-144,-25-11*f),(-85,-21),(-51,-19))
                P=join(P,bez(P[-1],(-24,-19),(-48,-21),(-10,2)))
                Q=join('22 3 Q35 -15 49 -11',bez((49,-11),(107,-16),(140-34*f,-23),(176-65*f,-34+17*f)))
                for path in (P,Q):
                    flick(path,6,'daa08e',.42)
                    stroke(path,.45,'8f574d',.87)
                flick('-40 -10 Q-12 6 16 0',8,'e5ae9f',.5)
            xarm=298+f*102
            with X(xarm,117+f*77,1,1,37*f-14):
                field('5 5 Q-3 43 13 62 Q-16 137 -8 183 Q-8 214 -67 256 Q-1 264 38 216 Q58 105 5 5Z',PINK,.75)
                line('0 -7 Q-3 23 9 58 Q30 124 -19 238',[.04,.79,.91,.99,1.,.93])
                stroke('-11 -4 L7 62',.45,'b97d6f')
            with X(789-5*f,131+f*14,1,1,-25*f):
                field('22 -13 Q-2 15 -10 69 Q-12 143 30 186 Q75 196 118 139 L106 312 -102 269Z',PINK,.78)
                line('6 -3 Q4 33 -8 57 Q-12 69 -5 102 L41 242',[.03,.58,.89,.87,.99,1.])
                flick('18 -1 Q31 21 44 23',13,'fff4ec',.81)
            with X(m,g-h):
                flick('-29 -71 Q-4 -54 -2 -4',19,'e8a997',.53)
                stroke('-17 -59 L1 -6',.4,'bf8470',.68)
        line(l,[.94,1.05,.94,.95,.94,1.01,1.])
        line(r,[.93,.97,1.,1.04,.92,1.07,1.])
        if t>=408:stroke(bez((start_l-1,neckraise-32),(start_l+4,neckraise),(start_l-8,neckraise+24)),.64)
        stroke(bez((start_r-6,-53),(start_r-4,-41+40*f),(start_r+1,-22+32*f)),.49)
def velvet_center(m,g,f):
    # Leather stays. Independent boning and laces keep thickness at the
    # edge of the turn. The near half occludes the mantle lining.
    with X(m,g,.69,.69):
        def shape_up(p):
            x,y,z=p.T
            u=np.clip(x/306,-1,1)
            return xyz(x*(1-u*f*.253)+21*f*lift_zone((y-156)/211),y-f*x*.011,z)
        with warp(shape_up):
            L='-324 168 C-249 395 -358 664 -295 772'
            R='316 161 C257 429 356 661 290 776'
            top='-324 168 Q-290 145 -248 162 Q-139 159 -7 118 Q13 127 32 124 Q207 185 316 161'
            p=join(L,curve(R)[::-1],curve(top)[::-1])
            with clip(p):
                field(p,'6d4e44')
                with solid('735246','472f2b',w=0,gain=.63,bias=-.08,edge=0):
                    loft_edges(L,R,.68,111,81)
                field('-323 155 Q-285 166 -193 188 L-249 217 -385 228Z','513631',.71)
                field('-319 177 C-201 218 -101 167 -17 146 L43 144 Q245 200 330 169 L308 212 Q208 210 35 151 Q-87 178 -175 202 Q-270 220 -319 192Z','51322a',.74)
                for x in [-249,-181,-158,137,158,261]:
                    s=1 if x>0 else -1
                    q=bez((x,151),(x-17*s,252),(x-29*s,541),(x-19*s,689))
                    line(q,.66)
                    stroke(offset(q,4),.54,'b47960',.54)
                for x in [-12,14]:
                    line(bez((x,116),(x+6,236),(x+1,462),(x-3,619)),.88)
                for j in range(4):
                    with X(5,255+j*131):
                        for xx in (-38,38):
                            for yy in (-37,37):
                                oval(xx,yy,11,10,'523831',.63)
                                oval(xx,yy,9,8,'d7ae71',.41)
                                oval(xx,yy,5.1,4.9,'37241e')
                                flick(bez((xx-7,yy-3),(xx-4,yy-10),(xx+1,yy-7)),3.,'fff8d3')
                        for side in (1,-1):
                            c=bez((-37*side,-38),(-4*side,-6),(28*side,31),(36*side,37))
                            line(c,2.98)
                            line(c,1.43,'b79078')
                            stroke(offset(c,-2),.62,'e0bb91')
            line(p,.96,loop=True)
def chemise(t):
    h,f,m,g,*_=bust_pose(t)
    if g>2042:return
    f=step(0,1,f)
    if g<1855:velvet_center(m,g,f)
    with X(m,g,.69):
        for side in (1,-1):
            w=354-97*f if side==1 else 356+63*f
            with X(a=side*-2):
                fine_linen_panel(side,w,5 if side==1 else 13,.954+.15*f,side*.5)
        stroke('0 -4 L1 94',.77)
def falls(x,y,flip,front=True,dip=0,s=1,tilt=0):
    with X(x,y,s*flip,s,tilt):
        if not front:
            shape('-7 8 C11 -52 158 -4 245 29 Q376 211 255 487 L26 106 Q-9 72 -7 8Z','848d9b',.94)
            field('29 2 Q94 9 213 65 Q198 103 19 14Z','666b76',.9)
            stroke('27 9 Q77 -18 193 37',.6)
            return
        fabric('-63 489 Q-27 312 20 241 Q64 194 36 120 L113 100',
               '273 503 C250 393 260 253 211 192 Q159 141 113 100',.56,turn=.9,
               folds=[('30 220 Q52 301 194 323',25),('-31 369 Q82 264 168 322',-22),('193 236 L240 329',-14)],
               crease=['50 221 Q57 274 89 292','119 492 Q100 395 177 363','244 369 L261 441'])
        fabric('-5 8 C48 8 153 62 206 133 Q252 184 258 285',
               '-5 8 C-18 41 8 81 2 98 Q-56 176 26 216 C104 148 227 223 258 285',.53,
               folds=[('-11 143 Q69 51 188 162',13),('4 102 L40 70',14),('155 135 Q189 149 239 214',-26)])
        fabric('-12 183 C51 103 185 134 257 275',
               '-12 183 Q2 204 27 206 C71 156 184 199 257 275',.66,
               folds=[('6 184 Q30 147 52 158',8),('27 202 Q80 127 200 218',-13)])
def upper_body(t):
    if t<=407:
        from .offwhite import shoulders
        from .serge import left_roll,right_roll
        from .ruche import top
        from .bearing import lattice
        if t==401:
            shoulders()
            top()
            left_roll()
            right_roll()
        else:
            # The shoulders come forward a little relative to the head.
            # The top of each arm projects inward while the neck stays put.
            g=step(404,406,t)
            l=step(402,404,t)
            bind=[(467,1180),(618,1180),(464,1230),(621,1232),(302,1281),(785,1287),(539,1332),
                  (206,1441),(889,1443),(354,1451),(534,1521),(699,1456),(409,1535),(752,1542),
                  (60,1547),(1019,1552),(85,1692),(322,1662),(530,1660),(782,1667),(1020,1698)]
            posed=[(469,1180),(617,1180),(465,1234+l),(621,1233),(306,1283),(783,1288),(539,1333),
                  (209,1442),(886+g,1443),(357-3*g,1452-2*g),(532,1523),(697,1455),(411-2*g,1536),(750,1542),
                  (65,1547),(1018,1553),(92,1694),(325,1667),(528,1665),(780,1666),(1014,1699)]
            with lattice(bind,posed,.995,slope=(-1.65,3.),softness=.0011):
                shoulders()
                top()
                left_roll()
                right_roll()
        return
    h,f,m,g,l,yl,r,yr,v=bust_pose(t)
    if t<=407:tilt=0
    else:tilt=keys(t,{408:0,416:0,418:4,420:1,422:-5,424:-7,434:-5})
    for front in [False,True]:
        if front:
            neckline(t)
            if t>=422:
                # Cloth between the underarm and boning visible only
                # behind the turned neckline on raised exposures.
                with X(m,g):
                    shape('-341 220 Q-297 100 -263 43 L-251 94 121 71 168 62 205 81 250 202 290 343 -362 369Z','797b85',.91)
            if t>=422:
                # The lower edge of the far cuff passes behind the
                # chemise in three-quarter view.
                falls(r,yr,-1,True,0,.77,-tilt*1.25+3*f)
            if t>=408:chemise(t)
        if min(yl,yr)>1970:continue
        falls(l,yl,1,front,0,1.055+.15*f,tilt)
        if not (front and t>=422):falls(r,yr,-1,front,0,1.071-.31*f,-tilt*1.25+5*f)
def twelfth(t):
    from .tresses import turned,cap,hair_back,hair_front
    e=keypose(t)
    x,y,s=ride(t)
    if t==409:
        from .sheaf import burst409
        with pen(3.647):burst409()
    with X(x,y,s),pen(3.67):
        if t==408:
            from .sheaf import burst408
            burst408()
        elif e==410:
            from .copper import twist
            twist()
        elif e==412:
            from .barley import open412
            open412()
        elif e==414:
            from .palmette import launch
            launch()
        elif e==416:
            from .cataract import back
            back()
        elif e==418:
            from .fission import behind
            behind()
        elif e==420:
            from .aurora import back
            back()
        elif e==422:
            from .garland import back
            back()
        elif e>=424:
            from .cascade import core
            core(e)
        elif t!=409:hair_back(e)
        if e>=408 and e<=418:
            from .port import body
            body(409 if t==409 else e)
        elif e>=420:
            from .reverence import upright
            upright(e)
        else:upper_body(e)
        if e<=407:
            from .votive import front
            front(e)
            from .amber import kindle
            kindle(e)
            from .sepals import pan
            pan(e)
        else:
            if e<=416:
                from .pirouette import turn
                turn(t if t==409 else e)
            elif e==418:
                from .sleepy import blink
                blink()
            else:
                from .greeting import smile
                smile(e)
            if e==416:
                from .cataract import front
                front()
            elif e==418:
                from .fission import bangs
                bangs()
            elif e==420:
                from .aurora import front
                front()
            elif e==422:
                from .garland import front
                front()
            elif e<424:hair_front(e)
            else:
                from .sway import front
                front(e)
