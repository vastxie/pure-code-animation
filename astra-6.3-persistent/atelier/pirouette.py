"""From the first head turn until the blink. Local head space is
registered to the jaw. Ear, eyelids and pupils have their own foreshortening."""
from .ink import *
from .paint import flick
from .vitreous import region
from .votive import portrait,EDGE_INK,FACE,nose,lips
from . import pearly as p

# Crown rails, lower cheek and jaw rails. Near ear is attached at the
# second rail endpoint, the last rail begins below the lobe.
JAW={
408:('535 1046 Q437 1024 380 1071 C324 1121 295 1179 297 1291',
     '535 1046 C600 1021 740 1043 777 1178 Q799 1279 761 1405',
     '297 1291 C301 1343 322 1344 353 1501 C360 1545 404 1574 479 1611 Q510 1628 520 1629',
     '713 1517 Q681 1567 643 1580 Q575 1617 520 1629'),
409:('532 1038 C443 1012 344 1056 312 1159 Q293 1225 295 1300',
     '532 1038 C608 1011 739 1044 775 1166 Q801 1268 767 1403',
     '295 1300 C296 1341 328 1361 346 1478 C355 1552 387 1562 456 1603 Q498 1629 514 1631',
     '716 1514 C687 1578 599 1611 514 1631'),
410:('519 1071 C421 1053 349 1094 319 1188 Q297 1241 302 1305',
     '519 1071 C615 1045 734 1098 756 1199 Q785 1304 750 1440',
     '302 1305 C305 1362 330 1397 334 1491 C333 1558 388 1587 470 1640 Q480 1647 490 1646',
     '703 1548 C647 1604 585 1634 490 1646'),
412:('496 1074 Q461 1058 440 1076 C348 1089 301 1185 301 1301',
     '496 1074 C581 1033 686 1091 720 1185 C762 1270 755 1366 738 1441',
     '301 1301 C303 1352 327 1414 323 1466 C318 1540 332 1558 444 1637 Q452 1645 464 1644',
     '694 1550 Q596 1631 464 1644'),
414:('431 1100 Q405 1085 383 1095 C307 1105 251 1179 261 1294',
     '431 1100 C493 1057 624 1099 668 1195 C701 1253 716 1342 705 1426',
     '261 1294 C252 1364 300 1424 301 1498 C304 1575 304 1566 423 1650 Q430 1658 443 1657',
     '679 1540 Q576 1642 443 1657'),
416:('465 1114 C343 1067 227 1162 245 1282',
     '465 1114 C587 1054 731 1156 715 1376',
     '245 1282 C259 1366 308 1424 325 1511 C339 1568 388 1575 463 1624 Q473 1630 486 1629',
     '687 1479 Q612 1588 486 1629')
}
# Helix, antihelix and concha, cartilage volume in coordinates of its attachment.
def near(a,b,side=1,width=1.,slant=.0):
    x,y=a
    u,v=b
    def align(points):
        i,j,z=points.T
        q=np.clip((j+1)/110,0,1.)
        return xyz(x+side*width*i+q*(u-x+46*side*width)+slant*(j-110*q),y+j*(v-y)/108,z*width+side*i*.13)
    with warp(align),pen(3.598):
        helix='0 0 C34 -25 56 -28 65 8 Q77 69 39 87 Q19 96 -11 116 C-23 125 -31 119 -46 108'
        root='0 0 Q-32 40 -46 108'
        if slant>.1:
            helix='0 0 C32 -44 63 -58 75 -2 Q84 52 39 79 Q19 92 -11 114 C-23 122 -34 117 -46 108'
        p=join(helix,curve(root)[::-1])
        rim='-9 42 C-9 36 21 3 34 3 Q54 4 54 47'
        concha='-13 41 Q-8 56 -10 62 Q-11 67 -21 70 Q-28 74 -34 87'
        cavity='-34 87 C-6 72 11 110 43 60'
        with clip(p):
            field(p,FACE)
            with solid(FACE,'e5a791',w=0,gain=.235,edge=.06,bias=-.236,light=(-.4,-.51),relax=4):
                ball(15,47,3,53,73,49,n=71,m=84,rot=Rz(26*side))
                pipe([(0,12,7,13),(38,-6,15,16),(57,35,12,15),(38,74,19,13),(-1,101,14,17),(-30,106,11,14)],n=141,m=67,k=19)
            with defocus(1.29,region(-60,-34,105,150)):
                field(join(rim,'54 47 Q43 66 23 74 Q2 91 -28 84 L-5 42Z'),'f5d3c1',.756)
                field('14 14 Q33 34 54 44 Q49 -21 14 14Z','edae9b',.615)
                field('-7 39 C16 24 42 55 11 82 Q-6 87 -34 86 L-21 77 -13 54Z','f1beab',.89)
                soft(33,19,20,20,'d78e79',.19)
                flick('65 22 Q66 61 39 75',10.69,'fff7ea',.634)
                flick('22 89 Q11 96 -13 93',7.43,'fffdf5',.619)
                soft(-13,92,19,9,'f5b5a2',.324)
                flick('-6 3 Q21 -20 51 -14',6.97,'fff6e9',.543)
                flick('2 77 Q22 72 19 49',6.46,'ffd9c4',.565)
            line(rim,[.268,.632,.738,.746,.591,.626,.684,.607,.278,.128,.058],EDGE_INK)
            line(concha,[.241,.624,.603,.547,.634,.673,.579,.496],EDGE_INK)
            line(cavity,[.521,.574,.573,.438,.361,.322,.382,.363,.197,.051],'452320')
            stroke('10 19 Q17 28 32 28',.441,'6a332a',.844)
            line('-10 40 Q-5 40 2 36 C26 21 30 58 15 76',[.166,.504,.532,.511,.513,.436,.412,.371,.038],'402221')
            stroke('-1 31 Q11 14 32 4',.454,'1e0b14')
        line(helix,[.01,.838,.964,.942,.927,.896,.944,.948,.911,.874,.955,.886,.867,.901,.859,.952,.9],EDGE_INK)
        stroke('-2 4 Q8 -6 16 -9',.626,EDGE_INK)
        return p

def far(t):
    if t>410:return
    u=1 if t==410 else 0
    with X(321 if u else 323,1427 if u else 1396,.52 if u else 1.,.78 if u else 1.):
        a='0 0 C-27 -25 -32 -1 -30 36 C-30 91 -5 84 18 110 Q31 127 51 114'
        b='0 0 Q60 16 51 114'
        q=join(a,curve(b)[::-1])
        with clip(q):
            field(q,'fae3d7')
            with solid('fae3d4','efb8a2',w=0,edge=.14,gain=.361,bias=-.21,relax=3.29):
                loft_edges(a,b,.79,138,84)
                pipe([(-5,-1,5,9),(-22,3,11,13),(-19,61,15,13),(23,97,14,14),(48,109,5,12)],n=127,m=57,k=14)
            with defocus(1.89,region(-56,-67,80,163)):
                field('-23 42 Q-21 -8 -5 9 L30 43 41 94 Q-11 93 -23 42Z','eab29b',.761)
                field('-17 69 L-9 33 Q7 44 29 32 L45 69 34 98 Q-1 87 -17 69Z','f5cdc0',.78)
                soft(-19,22,6,33,'fff0d8',.829)
                soft(21,65,23,24,'ebaf9e',.474)
            stroke('-22 43 Q-25 4 -16 5 Q8 11 19 31',.718,'37171b')
            stroke('-18 57 Q-10 83 14 88',.432,'5a3127')
            stroke('-1 38 Q14 45 25 36',.525,'773f39')
        line(a,[.814,.966,.954,.964,.999,.934,.921,.854,.918,.924],EDGE_INK)

def roots(a,outward,count,amount=1.,strength=1.,crowd=.35):
    # Short pairs of broken strokes opening along the hairline. The
    # tangential spacing changes near both the cowlick and the ear.
    q=curve(a)
    sa=lin(count+1)
    sa[1:-1]+=np.sin(sa[1:-1]*count*4.21+outward)*crowd/count*.77
    xyz=at(q,sa)
    d=unit(np.gradient(xyz,axis=0))
    n=perp(d)*-outward
    best=[xyz[0]]
    for i in range(1,count+1):
        u=sa[i]
        noise=.58+.41*cos(i*6.91+outward*1.43)
        z=amount*(.71+.32*sin(i*2.54))*(.847+.53*noise)
        c=xyz[i-1]+d[i-1]*(11+noise*9)*(.78+.22*amount)+n[i-1]*(3.22+z*5.57)
        e=xyz[i-1]-.82*n[i-1]
        f=bez(c,mix(c,e,.57)+n[i]*(1.2+noise),e)
        aa=.89 if i%4 else .71
        strength1=strength*(.503+.142*noise)
        line(f,[.073,strength1*.83,strength1,strength1*.76,.10],EDGE_INK,aa)
        if i%3!=2:
            stroke(bez(xyz[i],mix(xyz[i],c,.54)+n[i]*.69,c),.312*strength,EDGE_INK,aa*.469)
        best.extend((c,e))
    return np.array(best)
def comb(t,a,b):
    ra,rb=[(15,26),(15,27),(13,23),(11,20),(10,21),(9,17)][[408,409,410,412,414,416].index(t)]
    k={408:.88,409:.756,410:.49,412:.472,414:.495,416:.451}[t]
    with pen(3.22):
        roots(at(a,np.linspace(0,k,131)),-1,ra,1.,1.069)
        line(at(a,np.linspace(k-.043,1,137)),[.04,.672,.769,.792,.671,.694,.851,.934,.886,.985],EDGE_INK)
        roots(b,1,rb,1.013,1.151)
        if t in (408,409):
            stroke(at(b,np.linspace(.653,1,87)),.688,EDGE_INK,.886)
        if t in (410,412,414,416):
            line(at(b,np.linspace(.836,1,75)),[.133,.467,.51,.715,.198],EDGE_INK,.93)
        for z in [.11,.17,.24,.43,.46,.635,.758]:
            stroke(offset(at(b,np.linspace(z,z+.049,24)),-4.1),.291,'692f2b',.537)

def turn(t):
    a,b,c,d=map(curve,JAW[t])
    if t==410:
        from .noon import rim_far
        rim_far()
    elif t<=409:
        from .firstlight import distant
        distant(t)
    face=portrait(join(a,c),join(b,d),*ACT[t][4][:2],pitch=-.11,yaw=min(.8,.19+(t-408)*.14),shadow=.081)
    with clip(face):
        with defocus(1.684,region(189,991,856,1674)):
            for arc,side in ((a,1),(b,-1)):
                flick(offset(arc,side*2.31),11,'f1b7a7',.498)
                flick(offset(at(arc,np.linspace(.61,1.,51)),side*6.7),4.6,'fccdb7',.483)
            soft(467,1083,325,218,'ffefde',.197)
            flick(offset(c,-3),7.3,'ffc7b3',.302)
            flick(offset(d,5),6.82,'fff7ee',.224 if t<=409 else .462)
            soft(553,1438,187,124,'fff7e6',.133)
            if t==410:
                soft(557,1623,78,18,'f8e2d4',.811,angle=-17)
                soft(593,1609,44,10,'f9e1d1',.754,angle=-22)
            if t==412:
                soft(467,1627,37,12,'ffecdf',.677)
                soft(567,1618,86,16,'f9e2d2',.753,angle=-21)
                soft(503,1634,34,7,'f8e0d1',.771,angle=-13)
            if t==416:
                p='251 1219 Q318 1119 365 1144 Q459 1186 569 1131 C635 1087 686 1186 720 1294 L731 1043 251 1040Z'
                field(p,'edbfb0',.427)
                soft(443,1141,146,23,'e4af98',.161)
    if t==416:
        from .seabreeze import hairline416,rim416
        with pen(3.695):rim416()
        hairline416()
    elif t==414:
        from .marquetry import rim414,hairline414
        with pen(3.567):
            rim414()
            hairline414()
    elif t==412:
        from .helios import roots412,ear412
        with pen(3.587):
            ear412()
            roots412()
    elif t==410:
        from .noon import ear410,roots410
        with pen(3.626):
            ear410()
            roots410()
    else:
        from .firstlight import ear,hairline
        ear(t)
        hairline(t)
    if t==408:
        stroke('762 1430 Q740 1477 713 1517',.396,'431a17',.713)
    with pen(3.772):
        cw=[.798,.932,.841,.945,.936,.931,.952,.89,.926,.887,.839,.877,.832,.836,.845,.801,.819,.939,.974,1.046]
        if t<=409:cw[:6]=[.032,.078,.442,.771,.817,.869]
        line(c,cw,EDGE_INK)
        wd={408:[.95,.854,.926,.85,.793,.653,.296,.134,.108,.497,.752,.911,1.064],
            409:[.927,.863,.804,.901,.751,.779,.33,.012,.01,.348,.75,.977,1.113],
            410:[.997,.939,.885,.847,.388,.021,.006,.007,.178,.873,1.04,1.047],
            412:[.911,.823,.792,.583,.044,.01,.008,.021,.089,.752,.998,1.059],
            414:[.967,.912,.927,.837,.071,.006,.013,.006,.047,.712,.861,.936,1.053],
            416:[.964,.894,.889,.747,.606,.461,.463,.701,.779,.839,.875,.986,1.03]}[t]
        line(d,wd,EDGE_INK)
        stroke(join(at(c,np.linspace(.913,1.,24)),at(d,np.linspace(1,.925,30))),.717,EDGE_INK)
        if t<=409:
            spine=join(at(c,np.linspace(.938,1.,31)),at(d,np.linspace(1.,.762,47)))
            flick(spine+[0,1.3],4.72,EDGE_INK,.878)
        if t>=410:
            flick(join(at(c,np.linspace(.937,1.,21)),at(d,np.linspace(1,.79,24)))+[0,1.55],4.76,EDGE_INK,.901)
            if t==410:flick('468 1641 Q485 1658 553 1633',5.574,EDGE_INK,.93)
            if t==416:stroke(at(a,np.linspace(.49,.76,41)),.587,EDGE_INK)
    animate(t,face)
    return face

# iris centre and radii, roll, pupil offset / eyelid registration,
# cheek centre / brows / nose and top of smile.
ACT={
408:((414.4,1377,.895,.997,-2.6,4.6,413.5,1376,.915,.992,.37,398,1462),
     (651,1377,1.02,.999,-2.16,.24,644,1376,1.019,1.017,-.31,659,1461),
     (446,1212,.871,.985,-1.75),(602,1211,1.049,.995,-.422),
     (513,1448,2),(526,1521,.961,.697,-.59)),
409:((414.5,1380,.91,.991,-.93,2.45,413.7,1377,.929,.986,.7,396,1465),
     (649,1380,.982,1.004,-1.,1.42,645,1377,1.021,1.014,-.68,658,1462),
     (444,1211,.884,.928,-1.75),(599,1211,1.049,.986,.453),
     (506,1446,-1),(521,1521,.966,.747,.466)),
410:((401,1383,.816,.988,-1.,4.8,398,1380,.845,.963,.58,372,1468),
     (632.2,1383,.977,.986,.87,-1.89,621,1382,1.042,1.033,.052,631,1465),
     (425,1214,.774,1.044,-1.9),(577,1211,1.046,1.071,2.1),
     (470,1439,2),(495,1517,.976,.692,-.63)),
412:((389,1379,.73,.986,.84,7.4,384,1374,.734,.994,.73,343,1463),
     (611.2,1372,1.028,1.001,3.18,-4.38,597,1370,1.041,1.011,-.38,600,1453),
     (402,1211,.701,1.01,-4.4),(547,1202,1.063,1.041,1.7),
     (438,1430,3),(470,1509,.982,.756,-4)),
414:((351,1410,.652,.979,-5.68,10.7,343,1410,.69,.981,-5.1,327,1493),
     (569,1393,1.019,1.001,.12,-4.2,550,1391,1.05,.972,-3.49,562,1481),
     (336,1242,.663,1.02,-7.),(483,1226,1.065,1.036,-1.61),
     (385,1473,6),(437,1545,.939,.797,-6.28)),
416:((364.4,1407,.698,.957,-12.53,8.75,352,1404,.777,.907,-10.9,348,1486),
     (592.4,1389,.98,.914,-1.94,-2.41,570,1388,1.081,.907,-2.72,592,1480),
     (355,1261,.831,1.033,-3.39),(498,1256,1.13,.934,-6.39),
     (431,1491,-8),(470,1550,.923,.91,-5.3))
}

def one_eye(t,j,spec,brow):
    x,y,s,h,r,d,u,v,w,k,a,tx,ty=spec
    sign=1-2*j
    with X(tx,ty,.953 if j or t<=410 else .749,1.021,r*.28,pivot=(413,1024)):
        p.cheek(False, .887 if t<412 else .723, (.567 if j or t<=410 else .263) if t!=409 else .346)
    with X(u,v,w*sign,k,a,pivot=(425,940)):
        p.whites(.474 if t<=412 else .142)
        soft(455,962,24,44,FACE,.386)
    with X(x,y,s*sign,h,r,pivot=(425,940)):
        p.rim(t,j,d,1.,.368)
        soft(436,998,41,16,'fff1e7',.426)
        soft(427,984,20,16,'ffd6ba',.273)
        soft(462,973,29,35,'fff8f7',.175)
    with X(u,v,w*sign,k,a,pivot=(425,940)):
        p.paintlash(t)
        soft(466,899,28,21,'fadfd5',.327)
        with X(425,940,1.,.967 if t<=412 else 1.,pivot=(425,940)),opacity(.816):p.lid(t)
        stroke('443 887 Q455 894 468 906',.514,'160c17',.673)
        if t==416:stroke('364 879 Q377 895 394 883',.591,'291821')
    bx,by,bw,sy,rot=brow
    with X(bx,by,bw*sign,sy,rot,pivot=(465,782)):
        p.brow(t)

def animate(t,face):
    a,b,c,d,n,m=ACT[t]
    with pen(2.852):
        with clip(face):
            if t==410:
                from .noon import open410
                open410()
                return
            if t==412:
                from .helios import open412
                open412()
                return
            if t==414:
                from .marquetry import features414
                features414()
                return
            if t==416:
                from .seabreeze import open416
                open416()
                from .seabreeze import smile416
                smile416()
                return
            else:
                from .firstlight import eyes,smile
                eyes(t)
                smile(t)
                return
            x,y,angle=n
            with X(x,y,-.875 if t!=416 else -.921,1.,angle,pivot=(543,1021)):
                with opacity(.59 if t<=412 else .736):nose(t)
                oval(543,1021,1.723,3.117,'12090e',angle=-4)
            x,y,s,h,angle=m
            with X(x,y,s,h,angle,pivot=(543,1086)):
                lips(t)
                if t==414 or t==416:
                    soft(527,1082,16,6,FACE,.661)
