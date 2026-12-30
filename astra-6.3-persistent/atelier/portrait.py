"""Painted character head at medium scale. Volumes, facial controls,
line of sight, blink and hairline with parting follow separate poses."""
from .bust import *

# Apex to temples / temples to chin. The nearer side has an opening at
# the ear, and untinted areas along the jaw in the reflected light.
FACE={
408:('535 1045 C425 1025 313 1084 300 1217 Q287 1309 315 1368',
     '535 1045 C719 1022 834 1172 761 1410',
     '315 1368 C361 1511 338 1530 426 1579 Q499 1627 521 1628',
     '761 1410 C731 1450 751 1528 628 1585 Q558 1620 521 1628'),
410:('519 1071 C358 1038 253 1190 321 1398',
     '519 1071 C675 1037 828 1140 750 1440',
     '321 1398 C342 1472 320 1521 379 1575 Q426 1612 472 1641 Q478 1646 487 1645',
     '750 1440 Q733 1490 704 1547 Q607 1627 487 1645'),
412:('498 1074 Q284 1048 301 1318',
     '498 1074 C638 1033 804 1119 738 1440',
     '301 1318 C312 1391 324 1412 321 1465 C317 1552 357 1570 443 1636 Q451 1645 461 1644',
     '738 1440 Q729 1507 692 1550 Q583 1626 461 1644'),
414:('432 1098 C323 1075 244 1166 262 1317',
     '432 1098 C553 1054 733 1184 705 1429',
     '262 1317 C273 1372 298 1424 301 1481 C297 1562 328 1572 425 1651 Q432 1658 443 1657',
     '705 1429 Q697 1492 679 1540 Q573 1638 443 1657'),
416:('466 1116 C318 1076 214 1153 247 1294',
     '466 1116 C593 1037 710 1142 715 1386',
     '247 1294 C262 1367 304 1419 327 1506 Q341 1556 394 1584 C432 1603 466 1628 482 1628',
     '715 1386 Q709 1434 687 1479 Q637 1572 482 1628'),
418:('566 1090 C444 1094 331 1183 351 1309',
     '566 1090 C740 1082 812 1170 783 1306',
     '351 1309 C348 1345 362 1360 383 1403 Q424 1481 483 1507 Q558 1544 575 1549',
     '783 1306 C739 1421 740 1469 650 1514 Q592 1549 575 1549'),
420:('573 909 C421 891 390 1006 401 1203',
     '573 909 C750 871 893 1036 817 1207',
     '401 1203 C414 1276 420 1290 426 1306 Q496 1410 630 1445',
     '817 1207 C778 1283 804 1349 718 1393 Q639 1447 630 1445'),
422:('619 808 C465 787 420 937 408 1160',
     '619 808 C785 776 894 943 834 1135',
     '408 1160 C407 1212 425 1230 433 1254 Q493 1349 645 1394',
     '834 1135 C772 1283 828 1283 693 1369 Q659 1397 645 1394'),
424:('612 798 C472 794 404 955 406 1147',
     '612 798 C792 784 886 947 828 1130',
     '406 1147 C409 1207 413 1211 431 1247 Q493 1345 651 1379',
     '828 1130 C768 1264 841 1275 682 1366 Q660 1380 651 1379'),
434:('615 791 C476 782 424 960 403 1142',
     '615 791 C784 776 862 937 811 1113',
     '403 1142 C406 1200 412 1218 427 1246 Q507 1346 652 1366',
     '811 1113 C765 1227 824 1253 727 1318 Q698 1338 665 1361 Q659 1366 652 1366')
}
FACEDY={426:6,428:4,430:2,432:.7,434:0}
# Temple x,y, width, height and local pitch of the ear cartilage.
EARS={
408:((365,1393,.75,.735,1),(758,1415,-.96,.75,7)),
410:((363,1420,.57,.624,0),(755,1442,-1,.741,-4)),
412:(None,(744,1443,-1.,.743,-2)),
414:(None,(705,1425,-1.,.777,2)),
416:(None,(708,1380,-1.,.796,7)),
418:((353,1312,.94,.787,-3),(772,1301,-.61,.71,11)),
420:((401,1205,.966,.747,1),None),
422:((408,1160,.966,.714,2),None),
424:((406,1147,.967,.716,3),None),
434:((403,1142,.972,.735,2),None)}
# Projected iris centers, width of opening, height, pitch, foreshortening
# of globe, sclera shift, pupil shift, vertical shear of globe in degrees.
EXPRESS={
408:((415,1378,.319,.332,0,.98,-1,1,-1),(650,1378,.347,.333,1,1.,0,-1,0),(514,1448,0),(525,1520,.337,.33,-1)),
410:((400,1383,.288,.336,1,.94,2,3,-2),(632,1380,.342,.34,0,1.,0,-1,1),(470,1439,2),(496,1518,.337,.317,0)),
412:((389,1378,.241,.33,-1,1.,7,4,-4),(611,1370,.341,.336,1,1.,-6,1,2),(438,1431,6),(471,1509,.335,.323,-5)),
414:((350,1410,.216,.326,-4,.99,10,6,-5),(569,1390,.34,.337,-3,1.,-8,1,5),(385,1474,9),(436,1545,.319,.314,-7)),
416:((363,1410,.24,.317,-13,.992,7,7,-7),(592,1388,.336,.327,-6,.99,-9,0,4),(430,1493,-4),(470,1550,.32,.306,-5)),
418:((451,1369,.339,.336,-1,1.,0,0,0),(698,1370,.313,.325,3,1.,0,0,0),(588,1441,-3),(578,1490,.302,.321,0)),
420:((522,1215,.348,.286,0,1.,10,-1,0),(744,1226,.284,.281,9,.934,-6,-7,5),(685,1305,2),(644,1365,.301,.348,5)),
422:((528,1144,.339,.314,2,1.,9,-3,-2),(750,1167,.266,.31,12,.905,-6,-9,3),(705,1231,7),(655,1297,.306,.323,7)),
424:((529,1119,.341,.337,1,1.,8,-4,-3),(746,1146,.263,.312,10,.895,-8,-9,3),(707,1207,2),(658,1276,.304,.314,8)),
426:((528,1111,.343,.343,0,1.,7,-4,-3),(745,1137,.253,.323,9,.892,-9,-10,1),(709,1197,3),(658,1267,.305,.325,9)),
428:((527,1107,.344,.341,.5,1.,7,-4,-3),(745,1137,.25,.322,9,.89,-9,-9,1),(709,1193,3),(658,1262,.305,.325,9)),
430:((526,1105,.345,.343,0,1.,7,-4,-3),(745,1134,.25,.326,9,.89,-9,-9,1),(710,1190,3),(658,1259,.305,.325,9)),
434:((525,1102,.343,.344,.5,1.,7,-4,-3),(743,1130,.249,.324,10,.889,-8,-10,1),(711,1186,3),(658,1256,.303,.325,9))}
# Brows: attachment of inner end, horizontal width and tilt.
ARCHES={
408:((446,1214,102,-1),(604,1212,118,2)),
410:((426,1215,90,-3),(577,1211,122,4)),
412:((401,1211,81,-8),(548,1202,124,5)),
414:((336,1243,66,-12),(484,1226,126,1)),
416:((357,1262,88,-4),(497,1257,132,-2)),
418:((514,1253,113,6),(658,1252,110,-5)),
420:((596,1047,124,3),(761,1053,76,6)),
422:((629,974,129,1),(773,996,69,11)),
424:((629,948,123,0),(775,975,67,12)),
426:((628,942,130,-1),(773,965,68,12)),
428:((625,936,132,0),(765,964,68,12)),
430:((621,933,132,-1),(761,963,67,12)),
434:((620,931,131,0),(765,961,68,12))}

def ear_shell(anchor,other,width,height,tilt=-1):
    x,y=anchor;dx,dy=A(other)-anchor
    sign=1 if width>0 else -1
    def pin(p):
        u,v,z=p.T
        pct=lift_zone((v-89)/57)
        return xyz(x+u*width+(dx-24*width)*pct-.017*tilt*v*(1-pct),y+v*height+(dy-146*height)*pct,z)
    with warp(pin):
        helix='0 0 C-44 -68 -80 -46 -84 16 C-89 82 -61 77 -17 129 Q2 157 24 146'
        if width<0:helix='0 0 C-52 -61 -90 -40 -86 25 C-87 80 -64 95 -21 129 Q0 158 24 146'
        p=join(helix,'24 146 L27 92 12 35 2 17Z')
        with clip(p):
            field(p,WARM)
            with solid(WARM,'e8ab9c',w=0,gain=.18,bias=-.22,edge=.12):
                ball(-29,47,2,59,90,57,rot=Rz(-14),n=65,m=81)
                pipe([(-1,7,14,5),(-43,-20,19,16),(-66,18,23,17),(-41,86,14,19),(0,128,9,12)],m=59,k=29)
            cavity='-69 44 Q-72 -51 -22 7 Q8 40 -7 68 Q-16 81 6 90 L11 104 Q-43 85 -69 44Z'
            field(cavity,'f1c5b6')
            field('-66 52 Q-29 123 12 105 Q-30 91 -31 47 Q-30 26 -18 16 Q-44 39 -61 8Z',WARM,.93)
            soft(-25,51,26,42,'ca7b6e',.18)
            stroke('-69 47 C-72 -32 -58 -50 -13 22 Q2 38 -7 65 Q-14 77 -1 84 Q13 95 14 110',.6)
            stroke('-61 22 Q-57 36 -43 20 L-33 15',.43,SEPIA)
            stroke('-10 43 C-45 4 -48 56 -34 80',.55,SEPIA)
            stroke('-72 32 C-58 86 -34 96 -10 97 L14 109',.46,SEPIA)
            flick('-78 32 Q-77 -35 -42 -29',7,'fff6e8',.83)
        line(helix,[.43,.93,.97,1.04,.99,.92,.98,.98,.92,.98])
        stroke('0 0 Q-3 -13 -1 -20',.47)
def roots(edge,t,side):
    # Tapered teeth with uneven pitch. They are part of the head's
    # silhouette, with the blond volume visible beyond the edge.
    p=curve(edge)
    extent=np.linalg.norm(np.diff(p,axis=0),axis=1).sum()
    n=round(extent/18)
    part=0
    if side<0 and t==408:part=.72
    if side<0 and t==410:part=.59
    if side<0 and t==412:part=.57
    if side<0 and t in (414,416):part=.54
    if side==1 and t>=420:part=.63
    if not part:part=1
    us=np.arange(n+1)/n*part
    us[1:-1]+=np.cos(np.arange(n-1)*97.54-.72)*.24/n*part
    v=at(p,us)
    d=unit(np.gradient(v,axis=0))
    out=perp(d)*-side
    a=[v[0]]
    for i in range(1,len(v)):
        f=.64+.42*cos(i*1.989)*sin(i*5.9)
        rt=min(1,(len(v)-i)*.57)
        l=v[i]+rt*(out[i]*(2.8+4.7*f)-d[i]*(13.5+10.1*f))
        a.extend([l,v[i]])
    return A(a),at(p,np.linspace(part,1,91)) if part<1 else None
def sculpted_face(t,parts,nose_x,nose_y):
    l,r,c,d=map(curve,parts)
    A1,L=roots(l,t,-1);B1,R=roots(r,t,1)
    left=join(l,c);right=join(r,d)
    edge=join(A1,L if L is not None else A1[-1:],c,d[::-1],R[::-1] if R is not None else B1[-1:],B1[::-1])
    def structure(q,v,a):
        x,y,z=q.transpose((2,0,1))
        u=np.abs(x-nose_x)
        front=np.maximum(0,np.cos(a))**1.55
        delta=-np.exp(-((u-106)/83)**2-((y-nose_y+74)/57)**2)*26
        delta+=np.exp(-(u/32)**2-((y-nose_y+14)/55)**2)*48
        delta+=np.exp(-((u-128)/98)**2-((y-nose_y-25)/72)**2)*18
        return xyz(x,y,z+delta*front)
    if t==408 or t==410:frontal_ear(*EARS[t][0])
    with clip(edge):
        field(edge,WARM)
        with solid(WARM,'efb29e',w=0,edge=0,light=(-.6,-.23),gain=.09,bias=-.17):
            loft_edges(left,right,1.04,181,143,bend=structure)
        soft(nose_x-43,nose_y-282,194,267,'fff2de',.16)
        if t<416:
            for h in (A1,B1):
                flick(redist(h,157),11,PINK,.28)
        else:
            # The cast shadow follows the amount of overhang.
            shadows={
             416:'227 1211 Q284 1199 309 1140 Q344 1108 376 1132 Q506 1194 596 1110 L685 1082 431 949 272 1022Z',
             418:'269 1287 Q346 1254 407 1190 Q583 1313 674 1212 L796 1337 844 985 363 958Z',
             420:'302 1207 L466 1117 Q489 1160 557 1096 Q751 1244 831 1097 L805 845 342 874Z',
             422:'438 1137 Q506 1126 606 982 Q610 1065 665 1088 L681 1059 Q827 1134 850 1074 L895 842 505 775Z',
             424:'344 1111 L489 1111 Q563 1019 574 967 L644 986 Q756 1089 836 1071 L860 770 436 741Z',
             434:'312 1124 Q513 1121 595 936 L596 1060 Q647 1097 758 1069 L817 1153 863 743 427 728Z'}
            field(shadows[t],PINK,.55 if t<=422 else .36)
            soft(nose_x-69,nose_y-226,233,97,'eabfae',.12)
    for p,q in ((A1,L),(B1,R)):
        for j in range(0,len(p)-2,2):
            k=.66+.21*sin(j*.33)+.074*cos(j*.66)
            line(bez(p[j+1],p[j+1]*.43+p[j+2]*.57+.6,p[j+2]),[.16,.52*k,k,.67*k,.18],a=.91)
            if j%6!=2:stroke(p[j:j+2],.38,SEPIA,.67)
        if q is not None:line(q,[.35,.88,.97,1.03,.96])
    for side,p,e in ((-1,c,EARS[t][0]),(1,d,EARS[t][1])):
        if t==408 and side==-1 or t==410 and side==-1:
            # Far ear slips behind cheek.
            line(p,[.94,.89,1.01,1.08,1,.98,1.09])
        elif e:
            anchor=p[0]
            # Ear attachment is specified in the same world coordinates
            # as the jaw, with a shared endpoint at the lobe.
            m=at(p,lin(321))
            u=lin(321)[np.argmin(np.abs(m[:,1]-(anchor[1]+(144 if t>=420 else 137)*e[3])))]
            b=at(p,u)
            # Tangent infill under the concha at steep yaw.
            field(join(at(p,np.linspace(0,u,63))-[side*5,0],[b,b+[side*18,-10],anchor+[side*38,31],anchor+[side*5,2]]),WARM)
            ear_shell(anchor,b,e[2]*(.79 if e[2]<0 else 1),e[3],e[4])
            y=at(p,np.linspace(u,1,91))
            if t==418 or t==408 or t==416:line(y,[.92,1.,.95,1.02,.99])
            else:
                line(y,[.94,1.,.95,.58,.026,.01,.01,.014,.024,.76,1.,1.06])
        else:line(p,[.91,1.,.97,.95,1.05,1.05,1.,.96,.98,1.06])
    return edge

def shutter():
    p='-89 820 Q-71 811 -38 805 L-4 790 C86 813 144 833 274 805 Q297 797 328 818 Q317 821 305 823 Q256 845 224 843 Q207 846 206 855 Q147 852 143 859 Q67 848 50 866 L47 851 Q39 849 5 846 L18 837 L-47 842 L-28 833Z'
    field(p,'362124')
    line(p,[.52,.43,.55,.57,.46,.42,.48],loop=True)
    stroke('-33 810 L-52 844',.44)
    stroke('101 794 Q249 777 285 759',.73)
    flick('118 793 Q257 760 282 768',16,'d5897b',.65)
    stroke('56 848 L31 864',.54)
    stroke('77 851 L61 858',.49)
    stroke('221 847 L225 855',.63)
    flick('-28 816 Q72 810 123 837',9,'8b625c',.27)
def performance_eye(p,t,right,browpos,gate):
    x,y,s,sy,angle,k,sc,pc,ia=p
    if t>=420 and right:
        angle+=4.5
        ia-=3
        sc-=3
        pc-=1
    elif t<418 and not right:
        angle-=2
        sc-=4
        pc+=1
    xm=-1 if right else 1
    bx,by,bw,ba=browpos
    with X(bx,by,xm*bw/329.,.285,ba,pivot=(305,355)):
        eyebrow()
    with clip(gate):
        with X(x+sc*.42,y+7,s*xm,.316 if t!=418 else .306,angle*.32,pivot=(185,836)):
            if t==418:
                with X(13,-98):blush(right,.79,.49)
            else:blush(right,.9,.61)
        if t==418:
            with X(x,y,xm*s,sy,angle,pivot=(128,827)):shutter()
            return
        with X(x+sc,y,xm*s,sy,angle,pivot=(185,836)):
            sclera(365)
        with X(x,y,s*k*xm,sy,angle+ia,pivot=(185,836)):
            silver_iris(396,right,drift=pc/(s*k*xm)-7)
            # Lower edge melts into the reflection from below.
            soft(187,1005,72,28,'fff4e5',.72,1.14)
            field('161 987 Q182 1004 213 989 L219 1013 151 1016Z','fff0e3',.49)
    with X(x+sc,y,s*xm,sy,angle,pivot=(185,836)):
        if t>=420 or t<=410:
            for i in range(4):
                u,v=at(curve(CILIA),.39+i*.099)
                stroke([[u-2,v+3],[u-12,v+11]],.46,SEPIA,.52)
        if t==420:
            with X(0,704,1,.82,pivot=(0,671)):
                sable()
                eyelid_shadow(396)
        else:
            sable()
            eyelid_shadow(396)
def turned(t):
    e=t if t<426 else 434
    sel=430 if t==432 else t
    shift=FACEDY.get(t,0)
    eyes=EXPRESS[sel]
    nose_x,nose_y,a=eyes[2]
    mx,my,s,h,b=eyes[3]
    with X(y=shift):
        gate=sculpted_face(e,FACE[e],nose_x,nose_y-shift)
        gate=gate+(0,shift)
    with pen(G.pen*.644):
        for j in range(2):
            performance_eye(eyes[j],t,j==1,ARCHES[sel][j],gate)
        with X(nose_x,nose_y,-.219 if t<418 else .226,.238,a,pivot=(540,1084)):
            nose(sparkle=.66)
            oval(540,1085,6.3,13,'190e13',angle=8)
        with X(mx,my,s,h,b,pivot=(540,1288)):
            smile()
    return gate
