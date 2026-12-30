"""The mantle behind the dancer, the spiral and the stays.
The eyelets are pinned to a seam on the curved bodice surface."""
from .gear import *
CACAO='74564d'
CACAO2='543d37'
TEA='b28271'
CORD='b68a79'
SILK='edca94'
MOLASSES=('73554c','4e352e','e9b7ab')

def exposed(t):
    if t<154:return t
    if t<176:
        if t%2==0:return t
        return t-1+keys(t,{155:.19,157:.44,159:.16,161:.24,163:.16,165:.12,167:.14,169:.22,171:.26,173:.27,175:.13})
    if t<179:return 176
    if t<182:return 179
    return 182

def pan(t):
    return keys(t,{149:0,150:74,151:133,152:184,153:224,154:260,155:289,156:321,158:392,160:441,162:475,164:506,166:535,168:555,170:569,172:586,174:590,176:594,179:594,182:594})

def orbit_theta(t):
    return keys(t,{149:0,154:0,156:.03,158:.064,160:.106,162:.23,164:.415,166:.62,168:.77,170:.91,172:.985,174:1})

def cowl(t,v):
    # skyward jet and first gravity fold
    if t<154:return
    if t<169:
        k=step(158,168,t)
        x,y,w,h=keys(t,{152:(941,1159,146,416),154:(928,951,190,506),156:(945,853,146,482),158:(960,949,182,599),160:(977,878,176,614),162:(951,834,221,598),164:(916,846,275,670),166:(931,876,366,742),168:(967,1033,433,618)})
        with X(x,y,w/219,h/594):
            a=blendcurve('-123 224 C-106 153 -77 66 -3 11 Q42 -16 51 64 C69 247 46 280 101 167 Q144 143 139 247 Q188 331 224 442','-216 48 C-121 31 69 -11 126 4 Q199 16 236 81 C302 143 362 176 339 348 Q318 441 346 549 Q364 667 395 706',k)
            cape=join(a,[[440,1230],[-368,1220]])
            shape(cape,'9ba5b2',.96)
            with clip(cape):
                top=blendcurve('30 9 C-10 131 -30 240 67 374 Q119 437 111 203','-101 40 C50 118 151 267 158 380 Q206 509 307 688',k)
                q=join(top,offset(top,[53,93,80,61])[::-1])
                field(q,GREY)
                field(join(top,offset(top,[-17,-46,-13,-28])[::-1]),'737f8f',.71)
                stroke(top,.55)
                stroke(offset(top,68)[33:],.62)
                stroke(offset(top,111)[4:60],.49)
                flick(a[:46]+[1,7],15,'f6f9ff',.91)
                flick(top[:37]+[18,0],13,'f1f7ff',.87*(1-k))
        if t>155:
            drop(x+w*.63,y-31,12,6,-13,MIST,penw=.6)
            if 161<t<163:
                stream([(895,805,9),(941,795,14),(991,818,9),(1004,836,1)],MIST)
    else:
        with X(978,keys(t,{169:1063,172:1252,177:1355,182:1331}),1):
            shape('-221 -22 C-42 -15 64 6 167 81 L307 650 -288 835Z','9ca6b3',.76)
            field('-2 18 Q138 61 165 236 Q139 164 -2 18Z',GREY)
            stroke('13 8 Q148 93 163 180',.52)
    if t<169:return
    y=keys(t,{165:1397,166:1270,168:1067,170:862,172:761,174:694,176:770,179:860,182:971})
    lefts={
      165:'404 1565 Q358 1406 310 1393 Q130 1359 74 1598',
      166:'413 1561 C301 1450 260 1170 167 1331 Q104 1418 82 1587',
      168:'375 1443 Q267 1374 192 1141 Q155 1014 122 1090 C70 1180 95 1306 101 1389',
      170:'366 1250 C226 1164 177 846 134 855 C80 859 92 1077 121 1143 Q142 1212 205 1317',
      172:'344 1069 Q240 1025 179 883 Q160 910 212 1001 Q115 928 135 810 C147 733 98 741 56 809 C5 903 -108 1208 146 1401',
      174:'364 1064 Q177 979 126 808 C279 815 189 615 49 732 Q-94 797 -62 1093 Q-69 1306 134 1453',
      176:'356 952 C296 760 227 771 175 788 Q130 698 36 767 Q-92 759 -144 815 C-83 948 -83 1277 132 1422',
      179:'357 917 C203 795 204 1010 112 927 Q61 883 13 874 L-163 778 -130 1394',
      182:'387 939 C243 1009 178 1180 65 1055 Q-12 972 -48 966 L-217 1026 -66 1352'}
    rights={
       165:'271 1412 C240 1494 174 1629 136 1749',
       166:'305 1334 C179 1397 89 1647 80 1747',
       168:'312 1303 C254 1329 149 1213 111 1147',
       170:'304 1221 Q152 1152 107 926 Q122 1165 234 1221',
       172:'380 1011 Q156 967 135 829 C94 1025 226 1164 278 1208',
       174:'158 803 C44 843 38 1116 272 1256 Q-69 1206 40 926 C55 838 172 835 185 772',
       176:'289 907 C182 934 83 1168 169 1272 Q-148 1163 -17 842 C11 780 171 802 230 836',
       179:'413 920 Q311 911 248 989 Q107 1135 -101 1063',
       182:'366 967 Q290 1060 149 1204 Q27 1348 -126 1265'}
    top=keys(t,{i:redist(curve(s),168) for i,s in lefts.items()})
    r=keys(t,{i:redist(curve(s),126) for i,s in rights.items()})
    inner=keys(t,{
      165: [[165,1658],[660,1731]],
      168:[[219,1742],[662,1665]],170:[[198,1502],[596,1352]],172:[[122,1447],[574,1308]],
      174:[[115,1544],[548,1468]],176:[[78,1430],[577,1415]],179:[[-26,1487],[587,1457]],182:[[-43,1579],[560,1432]]})
    silhouette=join(top,inner)
    if 175.2<=t<178.5:
        shape('-78 822 Q-51 740 29 765 Q78 696 152 758 Q197 751 244 797 Q270 775 334 835 L387 876 C206 925 151 974 215 1143 L128 1450 -108 1405Z','929ca9',.98)
        field('-78 821 Q-41 754 29 766 Q104 694 152 758 Q216 754 241 802 L346 861 Q71 836 -22 966Z',GREY)
        stroke('17 775 Q153 777 231 816',.62)
        stroke('10 831 Q158 772 325 853',.68)
        stroke('209 907 C63 973 18 1240 157 1303',.65)
        field('267 917 Q157 945 128 1123 Q218 933 294 952Z','525f72',.64)
        stroke('269 906 Q134 972 106 1167',.66)
        flick('48 748 Q95 713 154 755',9,'ecf3fa',.93)
        drop(138,652,10,9,-4,MIST)
        return
    shape(silhouette,'8d97a4',.96)
    with clip(silhouette):
        field(join(top,r[::-1]),GREY)
        stroke(r,.76)
        stroke(offset(r,[-31,-62,-18]),.42)
        stroke(offset(top,[-24,-8,-45])[43:93],.63)
        flick(top[39:92],23,'f9fcff',step(177,173,t)*.96)
        if 169<=t<179:
            w=step(169,172,t)
            arc=blendcurve('105 962 Q123 1101 248 1176 Q147 1134 115 1011','153 794 Q123 937 342 1075 Q204 991 166 928',w)
            arc=blendcurve(arc,'147 839 C87 914 130 1164 263 1224 C29 1159 -14 893 41 848',step(172,174,t))
            arc=blendcurve(arc,'317 903 Q205 878 100 949 Q-32 1043 86 1227 C162 1281 174 1248 183 1228 Q73 1072 317 903',step(174,176,t))
            field(arc,'828e9d',.76)
            stroke(arc,.57)
            stroke(offset(arc,19)[17:65],.41)
            flick(top[32:82]+(9,12),14,'f7fcff',.88*step(176,174,t))
        if t>=176:
            a=step(177,182,t)
            stroke(bez((0,1410),(74,1283),(193,1159),(357,1003)),.55)
            flick(bez((217,1102),(276,1049),(313,1005)),11,'f1f7ff',a)
            stroke(bez((-148,928+156*a),(0,1092+135*a),(173,1132),(337,984)),.49)
    if t>=176:
        x,y=keys(t,{176:(137,651),179:(221,933),182:(195,1055)})
        drop(x,y,12,6,-12,MIST,penw=.56)
    if 169<t<176:drop(44,y+18,9,5,-34,MIST,penw=.46)

def hip_lining(v):
    # Underside of tunic at each belt loop
    q=blendcurve('5 1310 C34 1164 26 1018 85 972 L177 870 273 922 C121 1081 86 1291 25 1530',
                 '-71 1093 C-10 990 38 986 59 867 L187 739 402 835 Q344 903 247 994 L53 1122',v)
    shape(q,GREY,.87)
    with clip(q):
        for i in range(3):
            p=bez((75+i*42,914),(149+i*32,832),(192+i*52,788))
            p+=mix([0,166],[6,5],v)
            field(strip(p,[0,9,31,2]),'778291',.81)
            stroke(p,.56)
        stroke(bez((0,1109),(44,973),(109,924)),.66)
    q=blendcurve('667 823 Q881 771 926 902 L1083 1602 1044 1596 Q969 1230 814 899Z',
                 '835 860 Q971 796 983 928 L1167 1434 1056 1276 Q988 948 890 884Z',v)
    shape(q,GREY,.87)
    with clip(q):
        stroke('781 798 Q851 870 906 1034',.55)
        field('814 827 Q908 858 964 1215Z','868e99',.82)

def low_hips(t,v):
    shape('57 1105 Q123 885 240 876 L863 846 Q986 888 1114 1694 L1263 2251 -129 2251 -77 1669Z','78818d',.91)
    field('943 977 L1023 1224 1140 2133 889 2133Z',GREY)
    # legs are the same volumes as in the waist shot, viewed lower
    with X(506,1421,1.46,1.26,pivot=(570,1117)):
        thigh(True,.25)
    with X(560,1391,1.49,1.39,pivot=(570,1117)):
        thigh(False,.31)
    edge='37 1421 C70 1157 90 1007 235 935 Q284 895 386 887 L403 892 Q409 881 419 879 Q649 840 777 839 C930 904 956 1109 998 1388 Q986 1370 963 1391 Q644 1407 528 1495 Q516 1495 516 1486 L516 1402 513 1514 Q512 1529 460 1521 Q143 1446 37 1421Z'
    ed2='37 1435 C72 1261 97 966 277 921 Q509 853 614 855 Q795 879 866 891 Q977 973 1003 1155 L1033 1330 Q966 1428 634 1500 L609 1431 592 1502 Q242 1526 37 1435Z'
    bod=blendcurve(edge,ed2,v,300)
    with clip(bod):
        with solid(WHITE,IVORY,gain=.26,w=0,edge=.04):
            loft([(522,742,386,367),(509,912,459,383),(517,1186,517,440),(520,1579,543,442)],n=91,m=93)
        field('982 1110 L1072 1480 940 1479 Q914 1242 839 1183 L785 1131Z',IVORY)
        field('60 1097 L703 934 969 1145 1012 1321 721 1246 649 1226 625 1245 543 1226 507 1186 365 1117 122 1284 244 1341 191 1480 59 1477Z',IVORY,.92)
        a=blendcurve('401 894 Q400 1212 459 1350','695 897 Q687 1155 636 1359',v)
        line(a,[.18,.54,.22,.53,.31,.45,.02])
        p=blendcurve('179 1242 Q465 1369 521 1400','183 1240 Q518 1359 597 1409',v)
        field(join(p,offset(p,[-10,-37,-14,-22])[::-1]),IVORY)
        stroke(p,.49)
        q=blendcurve('524 1399 Q549 1304 714 1212','593 1402 Q663 1376 882 1261',v)
        field(join(q,offset(q,[-13,-33,-6])[::-1]),IVORY)
        stroke(q,.51)
        dx=v*86
        with X(dx,0):
            field('432 1529 L435 1435 405 1405 482 1396 516 1358 539 1401 516 1541Z',IVORY)
            stroke('387 1363 L523 1402',.54)
            stroke('474 1418 L523 1403',.43)
            stroke('562 1331 Q638 1275 701 1255',.41)
            stroke('258 1326 Q356 1347 451 1382',.4)
        stroke('178 1042 Q256 978 319 907',.52)
        stroke('712 886 Q775 1021 864 1031',.39)
    line(bod,.97,loop=True)
    with clip([[-360,568],[1376,568],[1376,2079],[1064,2099],[919,1293],[3,1379],[-340,1829]]):hip_lining(v)

def low_belts(t,v):
    # front and diagonal tension change as the torso turns away
    p0=bez((-205,1316),(91,1294),(515,860),(891,816),n=125)
    p1=bez((-163,1095),(228,1100),(753,1050),(979,829),n=125)
    rear=mix(p0,p1,v)
    rear[-23:,0]-=v*32*lin(23)**1.55
    # The very end doubles around the hip; foreshorten the buckle-facing edge.
    def curl(a):
        xx,yy,zz=a.T
        amount=v*np.clip((xx-792)/195,0,1)**2
        return xyz(xx-amount*(yy-797)*.60+amount*19,yy+amount*22,zz)
    with warp(curl):
        band(rear,[164,151,146,153,147],side=.904 if .035<v else 0,shadow=0,shiny=.21,thread=1.22)
    # hinged purse hangs independently
    xp,yp,sx,sy,a=keys(t,{149:(145,1063,1.16,1.41,-4),154:(146,1062,1.17,1.4,-4),158:(119,1046,1.13,1.42,-8),160:(108,1035,1.15,1.4,-8),162:(110,1037,1.26,1.41,-3),164:(174,1050,1.38,1.42,7),166:(228,1057,1.46,1.46,14),168:(260,1039,1.55,1.5,14),170:(312,1009,1.55,1.54,12),172:(367,981,1.66,1.6,10),174:(390,981,1.68,1.62,10),176:(399,983,1.68,1.62,8),179:(402,986,1.69,1.64,8),182:(403,988,1.69,1.64,7)})
    with X(xp-7,yp+8,sx,sy,a,pivot=(324,940)),clip('10 984 L145 973 219 957 280 943 331 937 391 934 414 1352 10 1322Z'):
        purse(.04,.035)
    cp0=spline([[121,886],[258,967],[455,1059],[639,1115],[854,1178],[1101,1214]],n=117)
    cp1=spline([[170,702],[284,737],[471,831],[706,977],[931,1127],[1162,1258]],n=117)
    path=mix(cp0,cp1,v)
    path[:,0]-=37*step(153,159,t)*step(168,160,t)
    path[:,1]+=step(151,158,t)*step(165,158,t)*np.linspace(8,31,len(path))
    def fold(a):
        xx,yy,zz=a.T
        f=np.maximum(0,1-np.maximum(0,xx-116)/115)
        return xyz(xx+f*(yy-806)*(.18-.64*v),yy+f**2*v*18,zz)
    with warp(fold):
        band(path,[143,149,149,147,150,144],light=.071,holes=[mix(.111,.329,v),mix(.331,.62,v)],shiny=.12,thread=1.45)
    xb,yb,ang=keys(t,{149:(643,1110,12),154:(640,1118,13),156:(626,1124,15),158:(608,1127,16),160:(622,1124,15),162:(658,1116,15),164:(746,1118,15),166:(814,1118,16),168:(860,1119,17),170:(900,1114,18),172:(918,1115,22),176:(920,1114,21),182:(922,1117,21)})
    with X(xb,yb,1.34-abs(v-.53)*.05-.18*v,1.39,ang):
        shape('100 -62 Q101 -66 109 -67 L140 -65 Q152 -62 147 -20 L145 67 107 67 Q99 66 103 54 Q112 12 100 -62Z',STRAP,.84)
        field('132 -62 L146 -58 142 66 112 66 111 55 135 54Z',CAMP,.62)
        stroke('101 -60 Q111 -54 109 -22',.48)
        stroke('119 64 L141 64',.38)
        buckle()
    # the pommel moves toward edge-on, then out of frame
    x,y,s,a,yaw=keys(t,{149:(928,993,1.28,-19,1),153:(934,999,1.28,-17,1),156:(933,1014,1.32,-16,1),158:(923,1019,1.33,-12,.98),160:(959,1024,1.34,-10,.95),162:(988,1024,1.38,-8,.82),164:(1031,1036,1.38,-8,.70),166:(1085,1036,1.34,-6,.62),168:(1152,1041,1.35,-5,.58),170:(1176,1057,1.36,-3,.55),172:(1157,1065,1.29,1,.51),176:(1158,1068,1.29,1,.48)})
    def twist(p):
        xx,yy,zz=p.T
        tight=np.clip((-yy-268)/43,0,1)
        fan=np.clip(-xx/125,0,1)*np.clip((61-yy)/83,0,1)
        return xyz(xx*(1-tight*(1-yaw))-v*fan*27+(1-v)*fan*12,yy-v*fan*104,zz)
    with X(x+8,y,s,a=a),warp(twist):
        sheath()
        grip()
        guard()

def swirl_stays(t):
    # Elastic strips of dye swelling above the waist. Each strip wraps
    # around an oval in xz and climbs on a slightly different pitch.
    if t<150:return
    if t<154:
        u=step(149,153,t)
        ph=step(150,151,t)
        m=step(151,153,t)
        with wet(MOLASSES,w=.93,gloss=.65,edge=.64,relax=5):
            pipe([[197,909,0,19+30*m],[258,934-99*m,0,32+26*m],[380,966-95*m,-41,22+m*41],[605,981-182*m,-20,26+m*34],[789,878-53*m,0,30+m*45]],m=92)
            if t>=151:
                pipe([[281,920,51,34],[206,902-m*62,49,42],[175,846-m*71,40,24+19*m],[259,817-m*62,0,38]],k=29,m=87)
                pipe([[507,943-m*118,0,38],[690,820-m*106,38,41],[751,806-m*120,28,34],[795,881-m*107,23,51]],k=19,m=91)
                pipe([[720,817-m*90,18,39],[616,842-m*102,31,33],[540,900-m*103,22,26]],k=19,m=93)
        if t>=151:
            flick(bez((152,826-m*69),(201,807-m*60),(237,829-m*72)),14,'e5ac9f')
            flick(bez((576,880-m*102),(645,814-m*113),(719,820-m*121)),12,'cb9789')
        return
    if t<156:
        # alternate front / back coils visible on either side of a gap
        with wet(MOLASSES,w=.95,gloss=.68,edge=.83,relax=6):
            pipe([[144,863,45,30],[194,916,69,58],[385,979,54,55],[579,829,0,38],[751,704,35,36],[741,621,16,46],[672,677,38,41],[523,764,65,39]],m=115)
            pipe([[217,859,31,68],[371,952,35,69],[701,847,32,57],[780,794,-17,53]],k=24,m=98)
            pipe([[369,923,38,50],[249,853,76,53],[193,787,74,52],[225,733,38,39],[294,695,0,16]],k=14)
            pipe([[455,921,-22,47],[681,841,-4,59],[790,774,6,48],[756,697,24,57]],k=12)
        with wet(MOLASSES,w=.88,gloss=.47,edge=.68,relax=5):
            pipe([[232,844,28,51],[363,803,44,68],[557,729,38,62],[697,666,34,60],[738,628,18,33]],m=113)
            pipe([[282,617,5,30],[225,629,7,34],[216,657,5,31],[196,711,10,61],[347,684,24,51],[489,641,38,36]],k=18)
        flick('168 704 Q182 665 209 692',24,'e9b1a1')
        flick('256 689 Q344 639 456 627',19,'db9f97')
        flick('249 833 Q346 820 524 726',20,'dca69a')
        stroke('263 748 Q407 688 454 664',.53)
        return
    # hardening stacked helix. Path keys are silhouette generators on
    # the visible side, with a bifurcating crown.
    K={
        156:[[198,923,665,832,112],[204,834,725,603,97],[211,698,669,520,85],[234,579,706,553,64],[205,506,592,436,47]],
        158:[[222,794,786,695,103],[224,684,713,509,94],[244,540,708,374,91],[228,409,708,279,78],[192,274,686,261,68]],
        160:[[206,741,802,676,111],[211,613,688,494,83],[243,502,679,361,87],[229,372,714,233,92],[212,242,667,193,82]],
        162:[[222,691,794,660,102],[232,563,683,483,92],[241,453,689,308,88],[238,336,738,208,85],[210,191,758,150,87]],
        164:[[235,643,822,622,93],[250,520,736,466,82],[276,426,722,339,84],[252,300,764,213,79],[227,179,787,163,72]],
        166:[[256,649,826,665,83],[275,514,747,488,86],[301,394,745,330,80],[291,241,792,200,74],[242,156,800,138,64]]}
    v=keys(t,K)
    dry=step(159,163,t)
    v[0,2]-=77*dry
    v[0,1]+=16*dry
    v[0,4]-=15*dry
    v[-1,1]+=31*(1-dry)
    v[-1,3]+=14*(1-dry)+19*dry
    def breathe(p):
        x,y,z=p.T
        pull=keys(t,{156:84,158:110,160:81,162:46})
        return xyz(x,y+pull*np.clip(1-(y-155)/375,0,1)*(.84+.24*np.cos((x-330)*.007)),z)
    with warp(breathe),wet(MOLASSES,w=.95,gloss=.37,edge=.83,seam=4.2,bias=-.10,relax=6):
        if t>=157:
            loft([(480,975,264,203),(482,845,316,268),(472,678,285,259),(455,476,248,250),(456,332,251,239),(463,v[-1,1]+14,224,186)],n=110,m=135)
        else:
            ball(468,881,-38,305,164,229)
            pipe([[683,615,-30,63],[722,715,-69,83],[717,828,-95,89]],k=24)
        for j,(x0,y0,x1,y1,r) in enumerate(v):
            q=bez([x0,y0,0],[x0+96,y0+8,301],[x1-111,y1-57,318],[x1,y1,21],n=145)
            rr=[.93*r,r,1.02*r,r,r*.92]
            tube(q,rr,depth=.98,k=18,m=105)
        if t>=157:
            xx,yy,ex,ey,rr=keys(t,{158:(187,354,373,219,58),160:(209,263,685,171,62),162:(191,205,436,119,61),164:(264,161,442,111,48),166:(359,117,398,99,46)})
            q=bez((xx,yy,15),(xx+16,yy-103,104),(ex-64,ey-31,113),(ex,ey,48),n=124)
            if t>=161:tube(q,[rr*.94,rr,rr*.67,rr*.47],k=19,m=113)
        else:
            pipe([[186,639,-21,40],[186,556,48,54],[189,490,37,31]],k=27)
    for j,(x0,y0,x1,y1,r) in enumerate(v):
        q=bez([x0-r*.34,y0-4],[x0+96,y0+8],[x1-111,y1-57],[x1,y1],n=125)
        q=breathe(arr3(q))[:,:2]
        yoff=offset(q,-r*.5)
        a=step(165,159,t)*.61+.26
        flick(yoff[3:29+15*(j%3)],13+j*2,'e4a99f',a)
        if j>0:
            flick(yoff[77:116],10+j,'dfa296',a*.64)
            stroke(offset(q,r*.76)[10:97],.74,INK,.85)
            stroke(offset(q,r*.84)[23:54],.39,INK,.6)
    if 157<=t<161:
        q=bez((xx,yy,15),(xx+16,yy-103,104),(ex-64,ey-31,113),(ex,ey,48),n=124)
        with wet(MOLASSES,w=.88,gloss=.27,gain=.96,relax=6):
            tube(q,[rr*.91,rr*.95,rr*.66,rr*.5],m=90)
    if 157<=t<161:
        flick(bez((xx-31,yy-23),(xx+17,yy-104),(ex-46,ey-48),(ex,ey-8)),14,'e6b0a4',step(167,161,t))

def form(turn,u):
    # Waist stations. u=0 faces viewer. turn is the visible front seam bias.
    a0=[
      [104,192,804],[148,165,840],[256,190,806],[367,219,782],
      [409,225,779],[438,219,778],[456,222,779],[474,216,777],[554,189,804],
      [676,133,864],[751,108,890],[881,131,919],[942,231,834]]
    a1=[
      [108,290,890],[161,248,921],[251,283,913],[362,328,900],
      [409,341,892],[436,334,890],[456,344,886],[476,330,890],[553,305,901],
      [676,219,930],[751,205,946],[881,191,961],[942,258,940]]
    sta=mix(a0,a1,turn)
    sta[:,0]+=u*22
    sta[0,1]+=5
    if u:
        sta[:,1]-=u*14
        sta[:,2]+=u*17
    return sta

def topface(turn,rough):
    a='191 146 Q175 134 191 117 Q222 79 320 78 L461 47 Q482 43 487 51 Q490 58 490 73 Q507 67 526 71 L540 52 C605 38 704 81 785 97 Q835 98 838 165'
    b='250 185 Q245 174 285 128 Q302 93 334 88 C415 75 505 84 560 64 Q571 63 579 69 C624 56 708 41 738 47 Q746 51 750 63 L774 69 Q783 57 794 65 Q847 90 878 122 Q893 119 903 144 Q929 153 923 190'
    q=blendcurve(a,b,turn,197)
    if rough:
        ar=lin(len(q))
        q[:,1]+=rough*(np.sin(ar*37)*10+np.sin(ar*23+3)*9+np.cos(ar*73)*4)
        q[:,0]+=rough*8*np.cos(ar*32)
    return q

def lacecurve(p,diam=9,eye=(True,True),loose=0):
    # waxed cord with brass ferrules. A pin pair casts a brief contact shadow
    for k,b in enumerate(eye):
        if not b:continue
        x,y=p[k*-1][:2]
        soft(x+1,y,26,22,'2b161b',.42)
        oval(x,y,9.8,11.9,SILK,.55,angle=-14)
        oval(x+1,y,5,7,'392221',.28)
        stroke(ellipse(x,y,8,10)[44:70],.36,GLO)
    field(strip(p+[1,6],diam+6),BROWNS,.62)
    field(strip(p,diam+5),INK)
    for q in [p[0],p[-1]]:oval(*q,diam*.5+2,diam*.5+2,INK)
    with solid(CORD,'875947',w=0,gain=.65,edge=0):
        tube(p,.5*diam,depth=.92,m=39)
    stroke(offset(p,-diam*.22),.38,'daa892')
    if loose:flick(offset(p,-1),1.6,'f5c4ac',loose*.55)

def cordset(t,cen,turn,curve_amp=1):
    # While the front is still liquid the laces lay level, then wind
    # towards the centre and lock in pairs at different heights.
    count=keys(t,{161:0,162:1,164:2,166:6,168:7,170:8})
    if count<.05:return
    dy=keys(t,{162:86,164:91,166:96,168:94,170:91,172:84})
    for j in reversed(range(4)):
        # centres are measured from bottom up
        add=step(169,173,t)
        yc=mix(758-j*dy*2,726-j*174,add)
        h=mix(44,41,add)
        c=at(cen,np.clip((yc-55)/885,0,1))
        cx=c[0]
        # compensate for the arc length of the wrinkled opening
        width=mix(50,34,turn)+[2,1,-1,2][j]+(3-j)*2.5
        k=step(166.7+j*.56,171.7+j*.16,t)
        alpha=clamp((count-j*2))
        if alpha==0:continue
        dd=turn*6.5
        x1,y1=cx-width,yc-h-dd
        x2,y2=cx+width,yc-h+dd
        x3,y3=cx-width-4,yc+h-dd
        x4,y4=cx+width-1,yc+h+dd
        if t<164:
            y1-=23;y2-=23;y3-=23;y4-=23
        low=mix([x4,y4],[x2,y2],k)
        # initially the two thread ends are hidden by the still-wet seam
        with opacity(alpha):
            p=bez([x3,y3],[cx-5,yc+h-4-k*43],low,n=43)
            if t<166:p[:,1]-=6*lin(43)
            if t>166.35:
                f=step(166+j*.35,169+j*.39,t)*step(171.7,169.5,t)
                with opacity(f):
                    diag=bez([x3+4,y3-17],[cx,yc+4],[x2-4,y2+17])
                    lacecurve(diag,7,(False,False),1)
            if count-j*2>=1.01:
                with opacity(clamp(count-j*2-1)):
                    other=mix([x2,y2],[x4,y4],k)
                    q=bez([x1,y1],[cx+11,yc-h-8+k*31],other,n=45)
                    lacecurve(q,9,(True,True),1-k)
            lacecurve(p,9.4,(True,True),1-k)

def stays(turn=1,rough=0,t=182,closed_base=True):
    # Raised panels follow the silhouette and share one parametrisation
    # for their seams, contact folds and stitch placement.
    sta=form(turn,rough)
    top=topface(turn,rough)
    sta[0,:]=[np.mean([top[0,1],top[-1,1]]),top[0,0],top[-1,0]]
    sta[1,0]=sta[0,0]+26
    sta[1,1]=sta[0,1]+1
    sta[1,2]=sta[0,2]+2
    sl=spline(sta,241)
    def wave(y):
        return rough*(11*np.sin(.044*y)+7*np.sin(.027*y+1.2)+4*np.cos(.066*y+5))
    y=sl[:,0]
    L=xy(sl[:,1]+wave(y),y)
    R=xy(sl[:,2]-wave(y+75),y)
    L[:,1]+=(top[0,1]-y[0])*np.maximum(0,1-lin(len(y))*3)**2
    R[:,1]+=(top[-1,1]-y[0])*np.maximum(0,1-lin(len(y))*3)**2
    L[:,0]+=np.clip(1-lin(len(y))*12,0,1)*(top[0,0]-L[0,0])
    R[:,0]+=np.clip(1-lin(len(y))*12,0,1)*(top[-1,0]-R[0,0])
    if 163<=t<185:
        s=orbit_theta(t)
        xleft=mix(143,207,s)
        xright=mix(833,933,s)
        xl=np.linspace(xleft,xright,126)
        pL=mix(spline([[121,886],[258,967],[455,1059],[639,1115],[854,1178],[1101,1214]]),spline([[170,702],[284,737],[471,831],[706,977],[931,1127],[1162,1258]]),s)
        pR=mix(bez((-205,1316),(91,1294),(515,860),(891,816)),bez((-163,1095),(228,1100),(753,1050),(979,829)),s)
        bx=np.minimum(np.interp(xl,*pL.T),np.interp(xl,*pR.T))-keys(t,{163:-25,164:-18,168:12,172:24,182:27})
        base=xy(xl,bx)
        a=np.clip((L[:,1]-476)/(bx[0]-476),0,1)**1.55
        b=np.clip((R[:,1]-472)/(bx[-1]-472),0,1)**1.8
        L[:,0]+=a*(xleft-np.interp(bx[0],L[:,1],L[:,0]))
        R[:,0]+=b*(xright-np.interp(bx[-1],R[:,1],R[:,0]))
    elif closed_base:
        base=blendcurve('133 671 C329 812 419 842 496 865 Q703 803 886 708','222 648 Q478 736 709 878 Q842 842 952 757',turn)
    else:
        base=blendcurve('116 761 Q321 906 515 948 Q699 899 893 763','193 736 Q567 894 722 934 Q857 887 962 785',turn)
    li=np.argmin(abs(L[:,1]-base[0,1]))
    ri=np.argmin(abs(R[:,1]-base[-1,1]))
    # extend back of hem slightly; it disappears beneath the strap
    if closed_base:
        base[:,1]+=8
    shapeP=join(top,R[:ri],base[::-1],L[li::-1])
    # shallow diagonal flutes smooth away as the leather sets
    def corrug(q,u,a):
        phase=(q[:,:,1]+np.sin(a)*73)*tau/132
        h=(11*np.sin(phase)-7*np.cos(phase*2)+2*np.sin(phase*5))*rough
        q[:,:,2]+=h
        return q
    with clip(shapeP):
        field(shapeP,CACAO)
        # whole volumes under the rolled edges
        with solid(CACAO,CACAO2,w=0,gain=.67,edge=.27,bias=-.19,gloss=.083*rough):
            q,L1,R1=section([[3,160+turn*86,877+turn*38]]+[[i,j-15,k+17] for i,j,k in sta],n=219,m=144,deform=corrug)
            mesh(q)
        # camera-right shadow
        dark=blendcurve('793 98 Q752 324 699 406 Q731 609 790 827 L989 896 993 138Z','878 107 Q917 143 821 414 C810 592 904 669 767 853 L1092 895 1018 143Z',turn)
        field(dark,'452c2b',.39*(1-.68*rough))
        if rough>.15:
            for i in range(5):
                y0=163+138*i
                p=bez([144,y0+121],[229,y0+64],[633,y0-92],[926,y0-37])
                stroke(p[24+3*(i%2):46],.65*rough,'2f1a19')
                flick(p[7:13+2*(i%2)]+[1,-62],16*rough,'cf978c',rough*.89)
                flick(p[15:18]+[0,-57],7,'edb8a2',rough*.64)
                flick(p[26:31+i%4]+[0,-52],8,'efc1ac',rough*.73)
                flick(p[6+2*i:38]+[1,-5],13*rough,'46271e',rough*.39)
        # inset opening narrows as the wet leather contracts
        cx=keys(t,{161:368,162:389,164:449,166:541,168:647,170:717,172:753,174:764,176:767,182:770})
        if t>=200:cx=mix(510,770,turn)
        q=lin(193)
        centre=xy(cx+turn*24*np.sin(pi*(q+.138))-turn*q*39+(1-turn)*11*np.sin(q*6+1)+rough*(20*np.sin(q*43)+7*np.cos(q*89)),54+q*884)
        seamw=mix(6,17,step(163,170,t))
        fld=join(offset(centre,seamw),offset(centre,-seamw)[::-1])
        field(fld,BROWNS,.45-.36*rough)
        for k in [-1,1]:
            p=offset(centre,k*seamw*.72)
            line(p,[.48,.58,.34,.46,.55,.43,.59],INK,.95-rough*.37)
            if t>=167:
                edge_seam(offset(p,k*9),.29,'3b2020',13,8,.91)
                stroke(offset(p,-k*4),.36,TEA)
        stroke(centre[4:43],.42,BROWNS)
        seams=[
          ('230 94 Q290 337 310 424 Q310 543 221 785','285 117 Q311 234 363 363 Q359 384 375 396 Q350 411 371 430 L338 449 Q313 492 262 656'),
          ('295 72 Q355 351 351 461 Q326 632 290 751','381 86 Q425 258 447 363 Q457 389 442 399 L443 448 Q417 578 364 649'),
          ('325 66 Q370 371 364 454 Q360 575 295 821','579 55 Q631 395 535 818'),
          ('700 53 Q650 311 661 441 L719 799','896 86 Q886 238 861 440 L894 809'),
          ('734 77 Q688 337 701 437 L804 808','911 118 Q901 348 884 433 L923 797')]
        for i,(s0,s1) in enumerate(seams):
            p=blendcurve(s0,s1,turn,92)
            if turn<.52 and i==1:continue
            a=clamp((t-162)*.29) if t<175 else 1
            p[:,0]+=rough*5*np.sin(p[:,1]*.075)
            line(p,[.36,.53,.43,.48,.49,.41,.72],INK,a)
            if i in (2,3):
                d=offset(p,(1 if i==2 else -1)*17)
                edge_seam(d,.33,'352023',18,8,a)
                stroke(offset(p,(1 if i==2 else -1)*21)[10:78],.47,INK,a*.87)
        # interrupted light at the cinch
        with X(247+turn*101,404),opacity(1-.71*rough):
            field('-47 17 Q28 -17 142 -14 Q57 -10 -1 21 L-5 43 Q53 36 132 59 Q33 49 -35 62Z','422325',.66)
            field('-3 -2 Q38 -16 105 -11 L6 9Z','352022',.47)
            stroke('-15 10 Q29 -13 81 -8',.72)
            stroke('36 16 Q78 3 149 7',.36)
            stroke('16 49 Q41 35 110 52',.58)
            flick('-9 47 Q23 20 82 55',6,'906459')
            for j,(x,y,w) in enumerate([(83,-30,11.6),(94,3,6),(84,67,10)]):
                flick(bez([x-14,y+7],[x,y-9],[x+12,y+1]),w,'e1a79b',.83)
        flick(bez((303+61*turn,123),(322+46*turn,115),(331+42*turn,136)),14,'e3a99b',.85)
        flick(bez((296+75*turn,145),(305+75*turn,160),(309+80*turn,209)),4.5,'e0a597',.82)
        flick(bez((320+88*turn,252),(338+78*turn,291),(346+80*turn,343)),4.5,'e5a898',.85)
        flick(bez((352+83*turn,487),(343+70*turn,592),(277+82*turn,651)),5.2,'e2a193',.85)
        flick(top[39:76]+(0,6),4,'e8b09f',.74)
        edge_seam(top+[0,11],.31,'43241f',21,13,1-.78*rough)
        cordset(t,centre,turn)
    line(shapeP,[1.03,1.07,.92,1,1.07,1.07,.98],loop=True)
    flick(top[11:42]+[2,8],11,'fac3ac',rough*.68)

def stays_transition(t,v):
    if t<163:
        with clip('24 -380 L1186 -380 1160 845 881 816 484 993 113 873 -17 852Z'):
            swirl_stays(t)
            if 155.5<=t<=157:
                with wet(MOLASSES,w=.79,gain=.91,gloss=.4,relax=4):
                    pipe([[204,655,55],[361,582,61],[594,505,41],[629,496,32]],m=91)
                    pipe([[191,653,44],[193,526,30],[216,505,28]],k=28)
                flick('268 621 Q389 534 562 512',17,'d19b8f',.8)
        if t>161.25:
            p=bez((382,376),(364,590),(388,707),(431,913))
            p[:,0]+=np.cos(lin(len(p))*33)*11
            stroke(p,.55)
            stroke(p+[16,0],.39)
            lacecurve(bez((361,789),(407,779),(451,778)),9,eye=(False,True))
    else:
        s=keys(t,{163:0,164:.095,166:.28,168:.52,170:.78,172:.97,174:1})
        y=keys(t,{163:-49,164:-32,166:-22,168:-15,170:-14,172:-9,174:1,176:8,179:14,182:14})
        with X(0,y):
            stays(s,keys(t,{163:1,164:.9,166:.63,168:.35,170:.16,172:.048,174:0}),t)

def fifth(t):
    t=exposed(t)
    v=orbit_theta(t)
    cowl(t,v)
    with X(y=pan(t)),pen(3.94):
        if t<155:
            shape('161 829 Q321 851 495 896 Q809 780 871 798 L931 1056 101 1180Z','8a5749',.77)
            stroke('165 839 L404 873',.42,'d49072')
            shape('106 1080 Q233 893 394 874 Q605 840 791 827 L924 1061 505 1184Z','cbc0b5',.84)
        low_hips(t,v)
        stays_transition(t,v)
        low_belts(t,v)
