"""Portrait dolly. Keep the optics on ones through the pen tests, then
resolve the exposure on twos. The lower edge of the cheek gets a slightly
longer focal scale than the shoulders at the end of the approach.
"""
from .ink import *
from .head import portrait_mesh
from .visage import lobe, COAL
from .bearing import lattice
from .paint import flick

# Position of the chin in the gate, camera magnification, shoulder pitch.
ZOOM={
  353:(539.4,1404.3,1.,0.),354:(539.6,1444.2,1.103,1.2),
  355:(539.8,1471.3,1.182,2.9),356:(539.9,1492.7,1.244,3.5),
  357:(539.8,1511.5,1.299,3.8),358:(539.7,1525.1,1.337,5.1),
  359:(539.6,1533.1,1.365,5.1),360:(539.8,1537.5,1.382,5.5),
  361:(539.9,1543.8,1.401,5.6),362:(540.,1549.4,1.425,5.5),
  363:(540.,1551.7,1.433,5.7),364:(540.,1556.4,1.447,5.6),
  366:(540.,1560.5,1.463,6.3),368:(540.,1563.1,1.476,6.6),
  370:(540.,1565.1,1.486,6.9),372:(540.,1566.5,1.493,7.),
  374:(540.,1567.3,1.498,7.3),376:(540.,1568.,1.5,7.65),
  380:(540.,1568.2,1.501,7.7)}
CHIN=1404.3
SKIN='fce8dd'
DIM='eec7b8'
COCOA='311a19'
HATCH='9b6056'
L='379 1258 C385 1343 396 1498 372 1525 C315 1573 175 1632 -47 1644 L-94 2100'
R='703 1258 C700 1347 686 1490 706 1524 C776 1585 902 1620 1127 1644 L1180 2104'
def shoulders(t,u,alpha):
    p=join(L,curve(R)[::-1])
    def tilt(q):
        x,y,z=q.T
        h=np.clip((y-1350.)/258.,0.,1.)
        return xyz(x+(540.-x)*u*(.014-.02*h**2)-np.clip((405.-x)/31.,0,1)*1.14*u, y+h*(alpha-4.87*u+1.6*u*np.sign(540.-x)-3.02*np.sin(u*3.14)),z)
    with warp(tilt):
        with clip(p):
            field(p,SKIN)
            with solid(SKIN,'eab6a4',w=0,gain=.094,edge=0,light=(-.62,-.33),bias=-.28):
                loft_edges(L,R,.716,n=177,m=123)
            with defocus(2.51,(0,1170,1080,1920)):
                field('100 1589 Q212 1598 341 1577 Q353 1575 358 1581 C392 1621 473 1682 516 1705 Q538 1717 588 1713 Q603 1713 591 1741 C621 1729 661 1695 705 1701 Q884 1703 1059 1653 L1156 1659 1143 1134 84 1183Z',DIM,.952)
                soft(539,1366,219,119,'df9e8e',.15)
                soft(370,1554,48,61,'efa797',.065)
                soft(672,1441,43,106,'f7b69d',.162)
                field('380 1270 Q381 1377 387 1389 Q401 1363 465 1371 L453 1290Z','da9483',.246)
                field('698 1274 Q701 1376 695 1388 Q674 1364 633 1373 L620 1277Z','da9483',.215)
        line(L,[.94,.884,.822,.809,.816,.911,.958,.902,1.,.874,.913,.989,1.02,.94,.916],COAL)
        line(R,[.946,.914,.868,.761,.831,.916,.921,.836,.784,.755,.869,.921,.946,.987],COAL)
        line('383 1492 Q377 1534 363 1549',[.06,.677,.762,.558,.063],COCOA)
        line('699 1491 Q704 1531 714 1546',[.04,.672,.726,.492,.044],COCOA)
        if t<=360:
            a='143 1647 Q282 1688 411 1698 C445 1700 440 1706 490 1744'
            b='590 1742 Q637 1707 651 1703 C701 1693 781 1702 954 1656'
            with defocus(2.35,(0,1540,1080,1920)):
                field('424 1699 Q463 1709 460 1660 Q483 1708 512 1750 Q500 1750 478 1736Z',DIM,.841)
                field('134 1645 Q172 1641 193 1659Z',DIM,.77)
                flick(a,6.37,'e6b09b',.455)
                flick(b,6.66,'dfab95',.296)
            line(a,[.07,.281,.263,.244,.218,.246,.259,.326,.312,.452,.102],HATCH,.897)
            line(b,[.114,.423,.373,.288,.226,.26,.237,.232,.109],HATCH,.927)
        if t==353:
            stroke('65 1855 L85 1942',.434,'8a594e',.799)
            stroke('1073 1888 L1055 1940',.476,'8a594e',.782)

def ears(t,u):
    if t>364:return
    bind=[(177,984),(206,943),(240,966),(177,1031),(214,1092),(265,1136),(287,1138),(233,1024)]
    p=[(-8,915),(37,844),(85,872),(-5,983),(85,1092),(128,1133),(162,1135),(84,955)]
    q=[(1088,924),(1047,848),(996,873),(1084,996),(998,1092),(948,1134),(918,1135),(1004,961)]
    for j,pose in enumerate((p,q)):
        with X((1-2*j)*2.31*u,2.63*u),lattice(bind,pose,1.497,slope=(49,0),softness=.0038):
            lobe(j==0)

# The edges are paired from the crown down. They share the last pen
# tangent under the chin, but the cheeks are not mirror images.
CROWN='537 75'
LEFT=CROWN+' C252 75 30 268 24 569 C18 751 82 859 138 1021 C182 1150 196 1217 260 1266 C348 1332 510 1404.3 540 1404.3'
RIGHT=CROWN+' C846 75 1056 286 1059 564 C1070 741 1004 860 946 1032 C901 1152 891 1211 820 1267 C731 1336 570 1404.3 540 1404.3'

def skull(t,u):
    def adjust(q):
        x,y=curve(q).T
        side=np.where(x<=540,-1,1)
        away=np.clip((y-1145)/172.,0.,1.)
        # Mild flattening of the cheeks and a steeper jaw as the
        # camera moves towards the bridge of the nose.
        shape=np.exp(-((y-1315.)/55.)**2)
        open_cheek=keys(t,{353:0,355:-.81,357:2.05,358:4.72,360:2.64,362:1.8,364:1.8,368:2.23,374:3.16,376:3.23})
        lift=np.exp(-((y-1221.)/103.)**4)
        draw=u*(1.52*shape-.884*away)+open_cheek*lift
        return xy(x+side*draw-(side+1)*1.54*u*lift-1.73*u*shape,y+u*1.57*shape-1.18*(1.-u)*shape)
    return adjust(LEFT),adjust(RIGHT)

def head(t,u):
    a,b=skull(t,u)
    # Re-express gate-space controls in the portrait model coordinates.
    # This maintains the size of the sockets, mouth and underlying volume.
    def to_head(p):return (p-[540,CHIN])/1.467+[540,1307]
    with X(540,CHIN,1.467,pivot=(540,1307)):
        portrait_mesh(to_head(a),to_head(b),shadow=.051,col=SKIN)
    f=join(a,b[::-1])
    with clip(f):
        # Strip of warm shadow along the right temple.
        edge=redist(b,292)
        dim=keys(t,{353:.861,357:.951,362:.973,366:.971,368:.964,370:.929,372:.681,374:.465,378:.271,384:.128,386:.328})
        v=profile([0.,.1,1.,3.,9.,13.,16.,19.,22.,25.,24.,26.,20.,18.,13.,11.,8.,.28],edge)
        v*=keys(t,{353:1,356:1.04,358:1.149,364:1.157,366:1.228,368:1.,370:.68,374:.48,380:.361,386:.57})
        with defocus(2.16,(0,0,1080,1600)):
            field(join(edge,offset(edge,v)[::-1]),'edc0b0',dim)
            if t<=356:
                flick('108 371 Q175 222 314 160',18.7,'fffefe',.96,curveprofile=(.06,.612,1.,1.,1.,1.,.31))
                flick('338 146 Q388 114 454 108',8.83,'fffefb',.948)
                flick('71 525 Q74 450 97 393',12.18,'fffdf9',.93)
                flick('103 857 Q66 733 67 590',6.63,'fffefc',.92)
        left=redist(a,337)
        if t<=374:
            light=keys(t,{353:1.,357:1.,362:.99,366:.94,370:.58,372:.32,374:.08})
            w=keys(t,{353:13.4,357:18.2,358:21.1,360:18.1,364:14.2,366:11.7,370:8.24,374:3.})
            h=np.interp([967,1076,1166,1231,1271,1317,1349,1364,1386],left[:,1],march(left))
            with defocus(2.01,(0,900,645,1640)):
                flick(offset(at(left,np.linspace(h[0],h[5],98)),-17.66),w,'fffefd',.953*light,curveprofile=(.05,.688,.97,1.26,1.,.621,.031))
                flick(offset(at(left,np.linspace(h[5]+.009,h[-1],67)),-12.8),6.27,'fffefa',.95*light)
                if t>353:
                    flick(offset(at(left,np.linspace(h[1],h[3],45)),-15.21),6.64,'fffefa',.933*light)
                if 364<=t<=372:
                    k=keys(t,{364:.94,366:.863,368:.847,370:.669,372:.23})
                    flick('480 1376 Q498 1384 515 1384',3.39,'fffdfa',k)
                    flick('522 1388 Q544 1390 575 1380',5.05,'fffefb',k)
    return f,a,b

def outline(t,a,b,u):
    for j,p in enumerate((a,b)):
        q=redist(p,723)
        f=march(q)
        w=np.interp(q[:,1],[75,291,397,560,746,836,868,892,941,1016,1143,1180,1212,1241,1283,1310,1341,1374,1392,1405],
        [1.,.996,.944,.93,.942,1.002,.762,.335,.574,.863,.946,.977,.866,.989,.957,.817,.869,.643,.767,1.067])
        w*=1.+np.sin(73*f+1.34*j)*.041+.013*np.sin(162*f)
        w*=1.+.146*np.exp(-((q[:,1]-1404)/9.4)**2)+.081*np.exp(-((q[:,1]-1273)/86)**2)
        line(q,w,COAL)
        if 362<=t<=366:
            u0,v0=np.interp([1333,1392],q[:,1],f)
            du=(-3.64 if j else 3.)*(.578 if t==362 else 1.)
            hairline=offset(at(q,np.linspace(u0,v0,65)),du)
            if j or t!=366:stroke(hairline,.324,COCOA,.895)
            if t==366 and j:
                stroke(offset(hairline,11.3),.278,COCOA,.716)
                stroke(hairline[37:],.291,COCOA,.854)
        # The side light washes out the black of the nib in two places.
        fall=step(365,377,t)
        a0,b0=np.interp([1343,1394],q[:,1],f)
        if fall>0:
            q1=at(q,np.linspace(a0,b0,64))
            flick(q1,6.47,'edae95',.384*fall,curveprofile=(.02,.787,.948,1.,.87,.562,.021))
