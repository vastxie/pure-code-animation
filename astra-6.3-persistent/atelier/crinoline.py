"""Waist close-up. A new low-angle configuration of the shorts, with
a changing seam, a foreshortened leg and two small hem turn-ups."""
from .paint import *
from .puddleboot import roll_corner
from .underbelt import SAND, SMOKE, SMOKED, DAWN, FLESH, TUCK, UNDERSIDE

def strike(p,w=1.,a=.92):
    field(roll_corner(p,w*6),TUCK,a)

def armside(e):
    return keys(e,{149:0,154:.026,156:.045,158:.077,160:.104,162:.18,164:.286,166:.49,168:.746,
                   170:.903,172:.967,174:.992,176:1,182:1.014})
def lower(e):
    if e>=166:
        field('111 1215 L764 1079 1183 1300 1153 1467 92 1576Z',UNDERSIDE)
        # Inside edge of the back section, briefly visible under the
        # first wide hook of the cape behind the sheath.
        shape('846 986 Q1112 1065 1206 1199 L1190 1496 853 1519Z','959da9',.853)
        stroke('955 1050 Q1127 1336 1132 1440',.491)
        return
    with clip('-365 917 L217 851 803 781 958 1076 1316 1741 1659 2095 -295 2146Z'):
        box='-138 1260 L82 1151 135 927 855 922 Q1038 1089 1244 2097 L-189 2189Z'
        shape(box,UNDERSIDE,.99)

        stroke('985 1354 Q985 1770 1052 1946',.55)
        u=keys(e,{149:-15.,150:-23.,151:-22.,152:-25.,153:-20.,154:-25.,156:-21.,158:-12.,160:0.,162:0.})
        with X(u,0):
            shape('900 1297 Q1022 1413 1025 1497 Q1064 1692 1140 2096 L1285 2170 1047 1378Z','b1bbc8',.95)
        stroke('994 1750 L1019 1951',.447)
        d=keys(e,{149:7.,150:4.,151:3.,152:2.,153:5.,154:3.,155:1.,156:5.,158:4.,160:-14.,162:-26.})
        with X(d,0):
            shape('57 1298 Q1 1583 -101 1809 L-188 1667 -68 1321Z',SMOKE,.962)
    if e>162:return
    # Lateral motion at the hem is time-offset from the waist.
    d=keys(e,{149:0,150:-4,151:-6.2,152:-7,153:-8,154:-13.8,155:-13.7,156:-12.,157:-11.,158:-16.1,160:-32.,162:-46.})
    with X(d,0):
        q,l,r=section([(1157,83,489),(1299,78,514),(1431,65,504),(1548,43,485),(1683,24,449),(1809,12,402),(1932,8,347),(2030,20,299)],n=112,m=89)
        with solid(FLESH,DAWN,gain=.032,w=0,edge=0,bias=-.36):mesh(q)
        with clip(join(l,r[::-1])):
            field('-40 1412 C191 1413 340 1517 414 1541 Q463 1554 424 1690 L339 1941 538 2031 547 1451 539 1330 63 1293Z',DAWN,.92)
            field('-29 1503 L157 1432 101 1402 34 1415Z',DAWN,.74)
        line(l,.935);line(r,.937)
    # Inside turn-up showing between the satchel and the near thigh.
    x0,y0,b=keys(e,{149:(65,1462,22.),150:(61,1454,23.),151:(59,1452,22.),
              152:(56,1445,22.),153:(55,1442,22.),154:(49,1427,27.),155:(50,1426,27.),
              156:(55,1417,22.),157:(55,1416,22.),158:(49,1417,22.),160:(34,1405,14.),162:(21,1399,12.)})
    x0=np.interp(y0,l[:,1],l[:,0])+d
    with X(x0,y0):
        q=bez((-b,-b-5.),(-b*.67,-b*.455),(-2.,-.16),(0.,0.))
        u=bez((0.,0.),(4.,-23.),(11.,-43.))
        field(join(q,u,[[-b-19.,-57.]]),SAND if e<160 else TUCK)
        line(q,[.78,.836,.747,.53],'211518')
        line(u,[.877,.98,.856,.67],'211518')
        if e>=156:stroke(q+[0.,4.3],.416,'4e3743')
    h=keys(e,{149:0,150:-4,151:-5,152:-7,153:-8,154:-16,155:-15,156:-23,158:-24,160:-28,162:-16})
    with X(h,0):
        q,l,r=section([(1124,561,919),(1236,554,939),(1391,548,989),(1479,541,1008),(1558,535,1010),(1677,536,993),(1786,543,966),(1929,554,928),(2016,561,891)],n=114,m=97)
        with solid(FLESH,DAWN,gain=.022,w=0,edge=0,bias=-.34):mesh(q)
        with clip(join(l,r[::-1])):
            s=step(149,157,e)
            da=blendcurve('467 1591 Q514 1478 687 1429 Q810 1388 913 1419 C979 1434 953 1683 886 1926 L1059 1964 1094 1322 566 1219Z',
                  '494 1562 Q633 1468 843 1438 Q939 1423 948 1498 Q978 1622 877 1958 L1060 1929 1067 1303 532 1222Z',s)
            field(da,DAWN,.862 if e<=152 else .799)
        line(l,.911);line(r,.917)

def foundation(e):
    # The empty upper rim is seen for two exposures before the spiral.
    if e>155:return
    with X(y=keys(e,{149:0,150:-6,151:-7,152:-16,154:-30,155:-31})):
        rear='146 828 Q222 801 435 899 L301 958 127 898Z'
        shape(rear,'875648',.956)
        line('142 829 Q272 823 407 893',.71,'d89b7a')
        stroke('151 832 L214 853',.49)
        shadow='258 919 Q345 883 441 873 L877 931 689 1043 192 1033Z'
        shape(shadow,'c7b9ae',.866)
        flick('263 909 Q361 879 442 875',7,'f6f0e9',.88)
        if e==150:
            with solid('825f52','54392f',w=.76,gain=.48,bias=-.18,edge=.06):
                pipe([[228,845,11],[253,857,16],[279,864,14],[354,878,7]],k=12,n=76,m=54)
            flick('226 845 L276 865',5,'d2957f',.66)
            stroke('258 862 L320 878',.42)
        if e<=151:
            shape('876 954 Q834 847 816 832 Q768 779 619 828 L802 959Z','945b4d',.79)
            stroke('643 824 L716 809',.42)

def hem_at(e):
    if e<=160:
        from .inseam import hem
        return hem(e)
    options={
    162:'26 1382 C175 1456 340 1484 481 1481 Q504 1480 509 1477 L520 1378 Q520 1367 529 1386 L521 1470 Q520 1477 536 1478 L549 1486 Q766 1486 958 1398 Q970 1395 982 1388 Q991 1380 999 1378',
    164:'38 1392 Q279 1450 474 1471 Q499 1469 503 1449 L528 1374 Q531 1365 552 1378 L574 1456 Q576 1476 587 1474 L599 1474 Q794 1468 972 1379 Q986 1371 993 1360 Q1008 1342 1017 1347',
    168:'35 1370 Q211 1463 481 1459 Q527 1456 537 1442 L552 1371 Q559 1361 573 1377 L606 1423 Q618 1449 627 1447 L643 1461 Q850 1446 998 1379 Q1009 1368 1014 1358 Q1024 1342 1030 1355',
    174:'51 1369 C247 1422 372 1468 472 1468 Q522 1467 563 1446 L616 1335 Q618 1325 635 1333 L656 1424 Q669 1447 698 1447 L705 1451 Q891 1439 999 1370 Q1009 1360 1019 1358 Q1029 1351 1045 1344'}
    if e in options:return curve(options[e])
    if e>174:return curve(options[174])
    a=max(x for x in options if x<e);b=min(x for x in options if x>e)
    # Blend the corresponding segments independently at the short slit.
    A0=curve(options[a]);A1=curve(options[b])
    def join_at(p):
        return np.where((p[:,0]>481.)&(p[:,0]<679.))[0][np.argmin(p[(p[:,0]>481.)&(p[:,0]<679.),1])]
    l0=join_at(A0);l1=join_at(A1)
    u=ramp(a,b,e)
    return join(blendcurve(A0[:l0+1],A1[:l1+1],u,169),blendcurve(A0[l0:],A1[l1:],u,169))

def shorts(e):
    hem=hem_at(e)
    foundation(e)
    v=armside(e)
    x=keys(e,{149:400,150:397,152:392,154:380,156:370,158:358,160:378,162:415,164:472,166:564,168:653,170:690,174:718})
    y=keys(e,{149:900,150:896,151:893,152:889,155:877,158:870,164:865,170:863,176:870})
    left=bez((x-191-312*v-56*step(159,165,e),y+36-97*v),(99-35*v,1016-184*v),(82,1198),hem[0])
    right=bez((x+207+52*v,y-39-29*v),(871+131*v,852),(955+105*v,1197),hem[-1])
    if e<=164:
        depth=keys(e,{149:17.,151:21.,154:37.2,156:55.5,158:56.1,160:54.,162:42.7,164:27.8})
        left[:,0]-=depth*np.exp(-((left[:,1]-1028.)/122.)**2)
    if e in (160,162,164):
        # The far corner stays behind the sheath until it falls below
        # the lower gate. Carry the end of the hem with that corner.
        xend,yend=keys(e,{160:(985.,1387.),162:(1015.,1388.),164:(1067.,1360.)})
        dx,dy=xend-right[-1,0],yend-right[-1,1]
        for q in (hem,right):
            r=np.clip((q[:,0]-811.)/(right[-1,0]-811.),0.,1.) if q is hem else np.clip((q[:,1]-1074.)/245.,0.,1.)
            follow=r*r*(3.-2.*r)
            q[:,0]+=follow*dx
            q[:,1]+=follow*dy
    if e>=166:
        # Splay the far leg of the shorts under the belt. As the hip
        # turns out, the pale panel pulls left immediately below the bag.
        lo,hi=keys(e,{166:(1064,1086),168:(1036,1078),170:(1027,1059),
                       172:(1006,1033),174:(989,1025),176:(987,1017),182:(985,1012)})
        k=step(166,174,e)
        l0=keys(e,{166:28,168:21,170:-18,172:-33,174:-71,182:-82})
        for q in (left,right):
            t=np.clip((q[:,1]-1076.)/126.,0.,1.)
            t=t*t*(3.-2.*t)
            u=(q[:,1]-1182.)/194.
            q[:,0]=mix(q[:,0],lo+(hi-lo)*u if q is right else l0+17*u,t)
        g=np.clip((hem[:,0]-747)/251.,0.,1.)
        hem[:,0]+=(right[-1,0]-hem[-1,0])*g*g*(3-2*g)
        g=np.clip((257-hem[:,0])/169,0,1)
        hem[:,0]+=(left[-1,0]-hem[0,0])*g*g*(3-2*g)
    if e>=166:
        right[:,0]+=18.*np.exp(-((right[:,1]-978.)/111)**2)
    if e>=170:
        right[:,0]-=keys(e,{170:29,172:41,174:46,176:46,182:47})*np.exp(-((right[:,1]-941)/172)**2) * np.clip((1246.-right[:,1])/115.,0,1)
    top=join(bez(left[0],(x-73,y-27),(x-7,y-17),(x,y-1)),bez((x,y-1),(x+9,y-16),(x+72,y-17),right[0]))
    assert max(top[:,1])<1202
    bod=join(top,right,hem[::-1],left[::-1])
    with clip(bod):
        field(bod,SAND)
        with solid(SAND,'dbcec5',gain=.183,bias=-.27,edge=0,w=0,light=(-.59,-.52)):
            loft_edges(left,right,depth=.96,n=179,m=123)
        far=keys(e,{149:56,156:42,158:50,160:62,162:81,164:119,166:113,168:89,170:71,172:39,174:33,182:31})
        dr=offset(right,[23,28,33,36,53,far,far*.867])
        if 160<=e<=166:
            dr[-7:,1]+=np.linspace(0.,80.,7)
        field(join(right,dr[::-1]),TUCK,.899)
        if e<=151:stroke('823 1381 Q874 1366 923 1364',.43,'826359',.449)
        field(join(left,offset(left,[-21,-24,-45,-39,-18])[::-1]),TUCK,.81)
        col='9d7d71'
        # Bag contact and raised fold, then the fine fly seam.
        y1=keys(e,{149:1406,152:1399,154:1396,158:1387,160:1381,162:1379,164:1376,166:1369,168:1372,170:1341,172:1349,174:1337,176:1341,182:1348})
        xc=keys(e,{149:519,152:511,154:500,156:492,158:493,160:507,162:521,164:534,166:539,168:552,170:561,172:583,174:606,176:613,182:617})
        ms=keys(e,{149:457,152:450,154:432,158:425,160:445,162:478,164:503,166:541,168:573,170:587,172:610,174:624,176:630,182:633})
        y2=y1-56+step(164,172,e)*29
        seam=bez((x,y-4),(x+9,y+148),(mix(ms,x,.612),y2-89),(ms,y2),n=98)
        from .inseam import pleats
        pleats(e,xc,y1,seam)
        pp=bez((x-165,y+22),(x-193,y+127),(x-264,y+151))
        if e>=166:
            stroke(pp,.51)
            stroke(offset(pp,-17)[3:32],.36)
        pp=bez((x+236-67*v,y+4),(x+333-100*v,y+126),(x+428-137*v,y+91))
        if e<=151:stroke(pp,.288,'543832',.193)
        strike(join(top,offset(top,14)[::-1]),.67,.47)
    line(top,.844)
    line(left,.91);line(right,.92)
    if e<=160:
        from .inseam import twin
        twin(e)
    else:
        line(hem,.898,'21151a')
    return bod

def blouse_tuck(e):
    # At this point two strips of the grey under-layer are visible between
    # the belts. Their top edges become the starts of the unwinding jets.
    from .inseam import selvage,spring
    if e<=164:selvage(e)
    else:spring(e)
    from .farflap import drape
    drape(e)
