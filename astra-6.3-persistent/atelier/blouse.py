"""Cloth. Gathered sleeves and chemise, bias cut ruffles which unfold
from the ivory stream. Curvature is exaggerated at the clamped seams."""
from .stays import *
ICE='faf6ef'
UNDER='e6dcd3'
ECRU='d4c9be'

def arcpoint(p,t):
    p=curve(p)
    return at(p,np.asarray(t))
def bias_frill(path,height=92,count=10,side=-1,bias=0,phase=0,weight=.92,shade=1,contrast=1,skew=0):
    """Ruffle swept along an arbitrary hem curve. Fold-mouth rolls over
    itself, attach pleats vanish before they meet the anchoring seam."""
    path=redist(curve(path)[:,:2],251)
    n=count
    span=march(path)
    L=np.linalg.norm(np.diff(path,axis=0),axis=1).sum()
    v=np.arange(n+1)
    bounds=(v+.063*np.sin(15*v+phase)+.046*np.sin(v*23.7))/n
    bounds[0]=0.; bounds[-1]=1.
    a=lin(32)[:,None]
    tangent=unit(np.gradient(path,axis=0))
    def points(t,h=0):
        u=np.clip(t,0,1)
        x,y=[np.interp(u,span,c) for c in path.T]
        tx,ty=[np.interp(u,span,c) for c in tangent.T]
        extra=(t-u)*L
        return xy(x+tx*extra-side*ty*h,y+ty*extra+side*tx*h)
    def ht(v):return np.interp(v,lin(len(height)),height) if np.ndim(height) else height
    # Valley shadow behind the pleats
    base=lin(171)
    deep=points(base,ht(base)*.60)
    shape(join(points(base,-ht(base)*.15),deep[::-1]),UNDER,.45*weight)
    for j in range(n):
        t0=bounds[j];t1=bounds[j+1]
        k=t1-t0
        am=sin(4.32*j+phase)
        hs=ht((t0+t1)*.5)*(1+.081*am)
        ix=j+1
        f=lin(51)
        # shorter inner rim, flaring at the free edge
        u=t0+k*(f*(1.+.056*a)-a*.036+a*(.106*am+bias)+a*a*skew)
        h=hs*a*(.725+.281*np.sin(f*pi)**.63+.033*np.sin(f*tau+am))
        centre=points(u,h)
        d=hs*(.24*np.cos((f-.47)*tau)*(.4+.6*a)+.29*a-.13*a**4)
        q=xyz(centre[:,:,0],centre[:,:,1],d)
        edge=join(centre[:,0],centre[-1],centre[::-1,-1])
        field(edge,ICE)
        with solid(ICE,ECRU,w=0,gain=.46*shade,edge=0,light=(-.46,-.72)):
            mesh(q)
        field(join(centre[:,4],centre[::-1,13]),'d6ccc3',.62*shade)
        stroke(centre[5:28,7],.45*weight,INK,contrast)
        stroke(centre[1:22,41],.52*weight,INK,contrast)
        if j%3==1:
            flick(centre[:19,26],hs*.113,ECRU,.92*shade)
            stroke(centre[:13,23],.51*weight,INK,contrast)
        if j%3!=0:flick(centre[8:26,38],hs*.075,UNDER,.9*shade)
        line(centre[-1],[.75,.93,1,.82,.7]*np.array(weight),INK,contrast)
        if j==0:line(centre[:,0],[.34*weight,.91*weight,.8*weight],INK,contrast)
        if j==n-1:line(centre[:,-1],[.46*weight,.82*weight,.83*weight],INK,contrast)
        if j:
            x,y=centre[-1,0]
            v0=prev
            A1=bez(v0,v0+(old-v0)*.71,centre[-12,1],centre[-1,0],n=25)
            field(join(A1,[[x,y]]),FOLD,.87*shade)
            line(A1,[.71*weight,.8*weight,.6*weight],INK,contrast)
            stroke(centre[17:,0],.55*weight,INK,contrast)
        prev=centre[-1,-1]
        old=centre[-17,-1]

def tuck(p,width=22,dark=1,sharp=.6,both=1,alpha=1):
    # dart of different edge widths
    p=curve(p)
    d=offset(p,[0,width*.48,width,width*.82,0])
    field(join(p,d[::-1]),dye(UNDER,ECRU,dark*.47),alpha)
    stroke(p,sharp,INK,alpha)
    if both:stroke(d,sharp*.76,INK,alpha*both)

def bubble_panel(top,bottom,drift=0,weight=.85,phase=0,detail=True):
    # radial cotton folds at two drawstrings. Depth falls back to zero
    # at seams so the two separately lofted halves can share a centre.
    top=redist(curve(top),191)
    bottom=redist(curve(bottom),191)
    v=lin(191)
    u=lin(121)[:,None]
    point=mix(top[None],bottom[None],u[...,None])
    f=np.maximum(.0001,np.sin(u*pi))**.65
    r=np.maximum(.0001,np.sin(v*pi))**.7
    width=np.linalg.norm(top[-1]-top[0])
    point[:,:,0]+=drift*f
    z=width*(r*.38+.12)*f+14*np.cos(phase+v*16*pi+.82*np.cos(v*18)+u*3)*(.34+np.abs(2*u-1)**2)*np.sin(u*pi)**.42
    edge=join(top,point[:,-1],bottom[::-1],point[::-1,0])
    field(edge,ICE)
    with clip(edge):
        with solid(ICE,ECRU,w=0,edge=.15,gain=.44,bias=-.16):
            mesh(xyz(point[:,:,0],point[:,:,1],z))
    return edge

PANEL_L='174 1262 Q202 1205 228 1151 C257 1052 304 1002 358 974 Q370 960 389 969 Q395 957 430 957 Q444 939 473 953 Q482 942 501 953 Q523 946 544 959 Q557 947 578 969 Q612 966 632 987 Q688 1013 740 1045'
PANEL_R='740 1045 Q799 975 852 941 Q865 920 887 917 Q894 907 919 923 Q927 908 944 914 Q975 925 994 953'
HEM_L='206 1341 Q173 1323 173 1313 L175 1262'
HEM_D='206 1341 Q249 1272 272 1285 C294 1296 355 1317 372 1315 Q395 1336 415 1324 Q445 1326 457 1320 Q483 1344 520 1320 Q547 1326 566 1312 C614 1300 668 1264 723 1244 L777 1229 795 1228 Q821 1227 899 1250 Q920 1263 943 1248 Q958 1257 981 1238'
SIDE_R='994 953 C1063 1037 1067 1169 981 1238'
HEM_T='206 1341 Q249 1272 272 1285 C294 1296 355 1317 372 1315 Q395 1336 415 1324 Q445 1326 457 1320 Q483 1344 520 1320 Q547 1326 566 1312 C614 1300 668 1264 723 1244 L777 1229'
HEM_B='777 1229 L795 1228 Q821 1227 899 1250 Q920 1263 943 1248 Q958 1257 981 1238'

def peasant(shirring=1,twist=0,lace=1):
    # asymmetric three-quarter view
    top=join(PANEL_L,PANEL_R)
    if lace:
        field(join(top,offset(redist(top,121),-27)[::-1]),ICE)
        bias_frill('171 1257 C254 1006 326 930 466 945 Q614 944 738 1049 Q902 853 993 951',[51,85,84,86,83,71,74,55],12,phase=.8,bias=.047,weight=.91)
        field(join(top,offset(redist(top,149),-15)[::-1]),ICE)
    body=join(top,SIDE_R,curve(HEM_D)[::-1],HEM_L)
    with clip(body):
        field(body,ICE)
        bubble_panel(PANEL_L,HEM_T,-5)
        bubble_panel(PANEL_R,HEM_B,58,phase=3)
        field('989 939 C1050 1033 988 1182 942 1252 L1056 1258 1094 897Z',UNDER,.82)
        field('172 1253 C170 1286 247 1314 294 1269 Q341 1311 408 1295 Q447 1286 458 1284 L453 1229 487 1288 Q551 1303 587 1227 L615 1262 Q668 1242 713 1179 L689 1231 Q747 1245 797 1169 L803 1208 Q857 1182 886 1134 L873 1199 957 1193 1026 1260 738 1298 409 1398 127 1372Z',UNDER,.36)
        # pleats on the three curved bias seams
        for p,w,etch in [
            ('258 1075 Q223 1121 243 1202',-9,.46),
            ('354 992 Q307 1030 320 1114',19,.67),
            ('418 962 Q373 1019 392 1056',13,.64),
            ('477 949 Q483 1004 510 1043',-20,.55),
            ('572 964 Q603 986 620 1049',-10,.65),
            ('655 998 Q695 1016 702 1085',8,.55),
            ('735 1041 Q757 1102 744 1155',8,.51),
            ('771 1022 Q762 1067 777 1110',4,.53),
            ('808 967 Q827 1000 831 1042',-10,.59),
            ('849 941 Q881 963 906 996',-15,.55),
            ('926 931 Q972 936 988 1014',8,.5),
            ('285 1182 Q295 1253 384 1322',18,.69),
            ('365 1195 Q412 1283 466 1328',23,.69),
            ('445 1223 Q459 1287 503 1311',6,.55),
            ('623 1289 Q658 1223 673 1131',25,.61),
            ('703 1259 Q745 1190 773 1167',-19,.69),
            ('771 1238 Q788 1181 808 1154',16,.63),
            ('899 1252 Q949 1182 957 1115',-18,.63),
            ('940 1243 Q976 1215 1009 1137',8,.64)]:
            tuck(p,w*shirring,sharp=etch,both=.86 if abs(w)>=10 else .18)
        stroke('228 1149 Q232 1235 284 1287',.71)
        stroke('207 1249 L251 1300',.52)
        stroke('202 1267 L225 1302',.42)
        stroke('732 1040 L703 1099',.37)
        stroke('469 1195 Q513 1285 529 1320',.64)
        flick('444 1112 Q464 1183 487 1238',27,UNDER,.99)
        stroke('590 1304 Q609 1270 608 1231',.52)
        stroke('635 1014 Q663 1049 668 1105',.58)
        stroke('696 1175 Q723 1130 714 1084',.47)
        stroke('915 918 Q961 908 1000 981',.65)
        stroke('822 1210 L899 1131',.35)
        flick('993 1038 L999 1087',9,'ebe3d7')
    line(PANEL_L,[.71,.8,.47,.53,.82,.58,.47,.77,.48,.58,.35,.6,.24,.41,.3])
    line(PANEL_R,[.23,.55,.32,.41,.63,.35,.74,.82,.8])
    line(SIDE_R,1.07)
    line(HEM_L,.96)
    line(HEM_D,.92)

def offshoulder(t):
    # headstock and shoulders turn in counterpoint to the orbit
    maps={
        185:'318 361 Q281 436 266 444 C106 492 61 782 198 1117 Q247 1311 351 1354 L738 1465 Q942 1306 966 1168 C959 952 833 844 741 676 Q672 538 628 585 Q615 544 619 484',
        186:'322 379 C235 556 36 747 186 1173 Q257 1346 302 1370 L854 1473 Q1009 1261 937 1066 Q879 877 716 677 Q692 615 626 578 L618 509',
        188:'330 403 C226 580 13 670 73 1112 Q90 1261 152 1330 L871 1480 C940 1309 1043 1189 933 901 L772 679 Q776 531 684 517 L613 510',
        190:'331 427 C175 590 52 486 -73 792 L-119 1183 157 1309 843 1547 Q960 1376 1009 1117 L871 843 Q883 543 728 533 L606 517',
        192:'320 460 C173 615 28 481 -81 702 L-181 1186 99 1354 893 1491 Q979 1224 920 977 L916 843 Q915 567 743 557 Q688 550 608 529',
        194:'317 473 C201 626 92 501 -53 589 Q-264 750 -251 1018 L-30 1096 Q131 834 198 1006 L277 1398 939 1370 Q952 1070 938 875 Q926 579 769 569 Q683 566 597 535',
        196:'320 499 Q209 567 111 531 C-105 462 -198 621 -324 829 L-199 1174 Q40 828 75 912 Q185 1115 215 1377 L960 1391 Q965 1056 1299 1040 L1170 792 Q1005 781 914 628 Q824 521 683 570 Q616 566 568 534',
        198:'327 498 Q232 562 163 544 C-137 471 -207 608 -356 803 L-206 1084 Q-11 915 26 958 C63 974 124 1200 193 1306 L896 1394 Q923 884 1204 1100 L1212 859 Q1059 798 944 631 Q828 502 676 565 Q601 555 554 529',
        200:'331 495 Q251 554 173 554 C-116 507 -162 625 -381 763 L-232 1108 Q-82 1008 12 974 C81 991 90 1144 207 1353 L919 1345 Q983 895 1237 1121 L1206 842 Q1103 815 956 650 Q833 531 737 560 Q645 573 557 527',
        205:'347 497 Q271 500 246 536 Q187 568 129 552 Q-81 517 -301 723 L-239 1126 Q-89 1095 29 966 Q58 977 73 1021 Q133 1200 225 1341 L881 1347 Q901 887 1240 1101 L1233 839 Q1100 788 941 650 Q826 524 684 568 Q626 572 573 530'}
    shell=keys(t,{i:redist(curve(p),381) for i,p in maps.items()})
    x0,y0=shell[0]
    x1,y1=shell[-1]
    n=step(186,197,t)
    top=bez(shell[-1],[x1-57,y1-6],[x1-60,y1+32],[x1-117,y1+6],[x0+41,y0-8],shell[0])
    if t<=190:top=bez(shell[-1],[x1-81,y1-78],[x0+44,y0-4],shell[0])
    allp=join(shell,top)
    with clip(allp):
        field(allp,SKIN)
        with solid(SKIN,PINK,w=0,edge=.09,gain=.25,bias=-.23):
            loft([(451,390,206,201),(481,528,316,172),(486,660,462,220),(499,875,444,309),(520,1209,415,249),(540,1500,350,316)],m=121,n=95)
            if t>=190:
                ball(728,725,8,198,192,168,k=54)
                pipe([[808,702,4,147],[998,875,-120,132],[1288,1007,-138,154]],k=119,m=72)
            if t>=192:
                pipe([[236,669,10,122],[16,799,10,169],[-291,1126,-52,174]],k=127,m=94)
        if t<191:
            field(join(top,bez(shell[0],(x0+167,y0+117),shell[-1])),'efcbbd')
            stroke(bez(shell[0],(x0+167,y0+111),shell[-1]),.47,'97594f')
        # collarbone, subtle shoulder blush and the glancing softbox
        p=blendcurve('430 598 Q511 646 607 627 L636 673','188 565 Q295 601 458 620 Q497 630 527 653',n)
        field(join(p,offset(p,[0,-7,-3,-8,0])[::-1]),'e4ad9e',.5)
        stroke(p,.45,'a66456')
        if t>=188:
            with X(x1,y1,.54+.46*n):
                field('-124 19 Q-8 153 -9 69 Q-20 37 0 1 Q37 42 151 32 Q42 93 15 97 Q-57 164 -124 19Z','e7b9aa',.68)
                stroke('3 119 Q44 83 81 80 L165 44',.42,'a15e51')
                stroke('7 2 L17 47',.54,'97564a')
            p=blendcurve('648 557 Q717 685 787 767','734 562 Q886 595 870 774 Q946 874 1103 953',n)
            field(join(p,[[1240,1036],[1257,438],[662,436]]),'eec3b3',.75)
            stroke(p[10:23],.51,'955a4a')
            x,y=keys(t,{188:(710,635),192:(816,654),194:(823,635),196:(811,622),202:(736,610)})
            soft(x,y+45,117,90,'ffc3b2',.25)
            flick(bez((x-67,y-22),(x+66,y-40),(x+55,y+87)),32,'fff7ee',.37)
            stroke(bez((x+98,y+60),(x+129,y+203),(x+200,y+252)),.59)
        if t>=192:
            a=keys(t,{192:171,194:130,196:56,198:24,202:21})
            with X(a,keys(t,{192:952,194:896,196:874,198:879,201:881})):
                field('-201 215 Q-72 89 40 14 L26 -25 Q158 3 185 132 Q65 34 90 338 L46 308Z',PINK,.82)
                stroke('17 80 Q58 50 86 49',.47)
                stroke('23 -24 Q134 22 167 101',.48,'a56354')
                soft(58,-218,178,177,'ffb7a6',.21)
        flick(shell[:43]+[4,9],12,'fffaf3',.92)
        if t>190:flick(shell[40:75]+[0,10],11,'fffaf4',.83)
    line(allp,[.93,1,.88,1,.9,.96,.99,.83,.94],loop=True)

def lining(t):
    # Closed cream foundation garment, beneath the gathered fabric.
    points={
        185:'439 704 Q541 714 715 641 Q790 774 901 889 C1031 1027 1002 1287 887 1445 L424 1517Z',
        186:'401 684 Q568 739 715 672 Q786 794 943 944 C1052 1055 1027 1239 813 1472 L391 1477Z',
        188:'284 704 Q561 749 766 679 Q817 780 922 870 C1064 996 1030 1285 851 1420 L210 1503Z',
        190:'224 785 Q571 833 868 795 Q928 867 988 933 C1106 1069 1058 1267 916 1438 L139 1499Z',
        192:'139 899 Q539 937 930 866 Q1011 888 1054 957 C1125 1089 1114 1293 895 1434 L114 1485Z',
        194:'210 973 Q348 970 530 912 Q688 867 945 891 L1089 1109 1011 1376 226 1478Z'}
    p=keys(t,{j:redist(curve(v),283) for j,v in points.items()})
    # Limit interpolation at changes of silhouette landmarks.
    c=dye('ffece0','fdf0e6',step(186,194,t))
    field(p,c)
    with clip(p):
        with solid(c,'ecd1c1',w=0,edge=.12,gain=.63,bias=-.18):
            q,L,R=section([(615,23,939),(805,35,1007),(1078,73,1106),(1235,108,1121),(1424,166,996),(1550,225,921)],n=96,m=90)
            mesh(q)
            ball(666,1078,217,367,345,255,k=166)
            soft(638,935,492,416,'fee6d8',.57)
        field('205 1029 Q414 1486 1055 1117 L1196 1482 208 1541Z','efc8b9',.57)
        soft(666,915,289,266,'ffefe4',.68)
        stroke(p[:57]+[0,14],.38,'b88670')
        flick(p[12:48]+[0,4],13,'fffdf5',.9)
        flick('595 1048 L697 1051',14,'fffdf8',.72)
        flick('897 883 Q956 923 964 1002',18,'fffdfa',.76)
        if t>=189:
            with opacity(step(188,191,t)):
                tuck('797 931 Q924 1024 949 1169',11,.4,.42,.1)
                stroke('336 1055 Q344 1162 401 1186',.43,'c58475')
    line(p,[.21,.31,.28,.9,1.03,1,.86,.7,.82,.85,.45,.43],loop=True)
    # Running seam appears along the free edge of the lining.
    edge_seam(p[:57]+[0,19],.245,'b27d67',d=14,gap=10,a=.53)

def front_arm(t):
    if t>195:return
    paths={
        185:'316 533 C172 583 188 967 239 1110 L288 1442 Q532 1469 629 1431 C666 1137 840 717 562 635',
        186:'326 496 Q117 677 200 1168 L202 1401 Q353 1413 532 1353 C569 967 707 765 433 627',
        188:'284 504 Q64 723 83 1117 L76 1282 Q185 1345 392 1287 C421 1059 588 776 399 641',
        190:'173 546 Q-56 584 -112 978 L-179 1220 Q51 1309 230 1282 C306 1003 440 806 276 628',
        192:'125 620 Q-129 696 -172 922 L-223 1185 Q-38 1177 98 1222 Q177 975 211 904 Q245 780 209 651',
        194:'51 609 Q-89 651 -302 862 L-397 1047 35 1192 Q99 1021 124 944 Q172 799 145 697'}
    q=keys(t,{i:redist(curve(v),211) for i,v in paths.items()})
    with clip(q):
        field(q,SKIN)
        with solid(SKIN,PINK,w=0,gain=.21,bias=-.25,edge=.02):
            loft_edges(q[:107],q[106:][::-1],depth=.56,n=106,m=84)
        x,y=keys(t,{185:(481,727),186:(343,712),188:(217,690),190:(101,691),192:(10,682)})
        soft(x,y,195,190,'f9b7a7',.35)
        flick(bez((x+26,y-37),(x+13,y-5),(x+17,y+28)),12,'fffaf3',.95)
        soft(x+18,y-4,54,47,'fff7ef',.42)
        r=offset(q[128:],-19)
        field(join(r,q[128:][::-1]),PINK,.66)
        if t<=188:
            p=offset(q[37:91],-18)
            stroke(p,.38,'a26057')
            flick(offset(p,-24),11,'fffcf3',.84)
            field(join(offset(q[58:84],15),offset(q[58:84],-5)[::-1]),PINK,.66)
    stroke(q[35:83],.43 if t<188 else .34,INK,step(189,185,t))
    line(q[118:],[.08,.88,.93,.7,.52,.05],INK,step(194,189,t))
    if 185<t<=194:
        p=keys(t,{186:[[176,1167],[296,1313],[449,1192],[531,1261]],188:[[61,1144],[178,1198],[282,1177],[400,1197]],190:[[-104,1157],[19,1160],[169,1141],[268,1259]],192:[[-203,1033],[4,1039],[115,1172],[154,1236]],194:[[-218,946],[-43,997],[7,1123],[107,1146]]})
        a=bez(*p,n=121)
        bias_frill(a,68,6,phase=.43)
        q=offset(a,136)
        shape(join(a,q[::-1]),ICE,.71)
        for i in range(9):
            v=(i+.5)/9
            c=at(a,v)
            d=at(q,v)
            b=bez(c+[4,1],mix(c,d,.56)+[sin(i*5)*23,6],d)
            stroke(b,.5)
            field(strip(offset(b,8),[0,16,3]),UNDER)
        stroke(a+[0,9],.55)

def old_coat(t,front=True):
    if not front:
        if t<186:
            shape('-98 1550 Q52 1145 49 913 Q47 876 171 758 L682 1115 645 1411 278 1802Z','9099a6',.93)
            stream([[83,850,12],[100,955,29],[161,1150,38],[214,1192,11]],MILK)
        elif t<193:
            x=keys(t,{186:223,188:113,190:17,192:-100})
            with X(x,1144):
                shape('-343 171 C-202 -24 -139 -35 3 -47 L700 141 631 1153 -340 1129Z',GREYS,.86)
        else:
            a=keys(t,{
                192:[[ -245,1087],[117,1280],[512,1493],[1278,922]],
                196:[[-117,913],[124,1294],[752,1342],[1250,868]],
                205:[[-158,964],[225,1518],[774,1385],[1240,659]]})
            q=bez(*a,n=146)
            shape(join(q,[[1486,2274],[-264,2274]]),'828994',.91)
            field(join(q,offset(q,[-5,17,65,51,15])[::-1]),'9ba4b2')
            stroke('15 1078 Q113 1485 336 1638',.53)
            stroke('1187 804 Q1021 1203 913 1311',.57)
            stroke('48 1690 Q131 2019 380 2114',.43)
            stroke('1162 1147 Q1001 1419 1010 1732',.63)
        return
    x,y,f,a=keys(t,{185:(632,1381,1,0),186:(513,1373,.97,10),188:(407,1342,1.04,6),190:(259,1321,1.08,6),192:(171,1338,1.15,13),194:(121,1351,1.12,11),196:(102,1385,1.05,2),198:(23,1476,1.16,10),200:(-12,1530,1,2),205:(-17,1529,1.11,1)})
    with X(x,y,f,a=a):
        shell='-1048 -363 Q-921 -268 -667 -120 Q-588 -61 -427 -67 C-273 -59 -43 -139 -2 7 Q45 130 19 255 Q39 331 14 394 C-53 559 -107 653 -58 874 L-971 934Z'
        shape(shell,GREY,1.02)
        with clip(shell):
            field('-361 32 Q-201 173 -22 129 Q-108 323 -93 376 Q-224 531 -419 825 L-860 818 -775 91Z','939baa',.92)
            field('-469 130 Q-268 330 -101 233 Q-164 510 -395 805 L-700 733Z',GREY)
            p=blendcurve('-991 -73 C-652 177 -453 275 -143 84 Q-55 105 22 176','-939 42 C-664 253 -145 -82 19 152',step(185,188,t))
            field(join(p,[[-114,-345],[-926,-467]]),GREY)
            line(p,[.3,.61,.41,.8,.99,.72,.17])
            stroke('12 243 Q-14 110 -120 83',.65)
            stroke('-4 358 Q-22 295 -48 183',.52)
            stroke('-239 168 Q-218 371 -598 581',.55)
            stroke('-90 175 C-186 358 -293 273 -361 422',.51)
            stroke('-26 367 L-167 631',.48)
            stroke('-424 -49 Q-219 -19 -107 8',.52)
            field('-344 188 Q-231 242 -201 187 L-349 403 Q-289 328 -344 188Z','828b9b')
            flick('-593 -51 Q-504 2 -448 12',11,'eef3f8',.91)
        if t<=187:
            with wet(MILK,gloss=.44,w=.72,relax=4):
                pipe([[-171,-49,21],[-86,-33,28],[-14,-14,35],[4,45,3]])
                pipe([[-104,-64,23],[-81,-56,33],[-49,-66,28],[-24,-34,33]],k=22)
            stroke('-93 -51 Q-66 -30 -32 -35',.56)
    if t>=192:
        u=keys(t,{192:977,194:915,196:921,198:986,200:1053,205:1070})
        with X(u,1185):
            shape('386 -267 Q139 -182 111 28 C39 206 68 329 -82 585 Q-104 658 -118 783 L381 873Z',GREY,.95)
            field('230 -188 Q42 243 142 452 L77 673 -125 783 Q36 444 75 252 Q70 -25 230 -188Z',GREYS,.72)
            stroke('217 -213 Q65 67 81 395',.73)
            stroke('41 344 L139 514',.51)

def close_stays(t):
    # bespoke lower boundary to meet the orbiting blouse
    AB={
     185:'398 1440 Q555 1372 730 1377 Q861 1390 939 1332',
     186:'365 1395 Q564 1370 736 1385 Q838 1412 936 1285',
     188:'255 1367 Q452 1366 635 1392 Q804 1428 970 1280',
     190:'144 1368 Q265 1346 420 1368 Q666 1440 814 1331 Q879 1303 970 1309',
     192:'174 1350 Q237 1310 284 1337 C467 1394 558 1403 764 1307 Q816 1270 950 1293',
     194:'202 1368 Q253 1302 280 1309 Q498 1401 790 1248 Q878 1308 975 1276',
     196:'177 1319 Q231 1255 292 1274 C463 1294 528 1340 808 1199 Q925 1240 993 1226',
     198:'192 1334 Q228 1262 311 1282 C484 1325 615 1305 800 1225 Q900 1262 971 1231',
     200:'196 1346 Q243 1287 289 1297 C511 1364 587 1322 795 1229 Q929 1279 978 1246',
     205:'206 1341 Q249 1272 272 1285 C294 1296 355 1317 372 1315 Q395 1336 415 1324 Q445 1326 457 1320 Q483 1344 520 1320 Q547 1326 566 1312 C614 1300 668 1264 723 1244 L777 1229 795 1228 Q821 1227 899 1250 Q920 1263 943 1248 Q958 1257 981 1238'}
    return keys(t,{i:redist(curve(p),235) for i,p in AB.items()})

def close_lower(t,top):
    a=step(187,197,t)
    L,R=top[0],top[-1]
    b=blendcurve('390 1416 Q548 1541 460 1688 L421 1905 376 2064','203 1344 L296 1574 285 1601 295 1626 276 1656 Q243 1717 94 1950',a)
    b[:]+=np.maximum(0,1-lin(len(b))*2.7)[:,None]*(L-b[0])
    if t<=192:
        b=bez(L,[L[0]+51,1505],[L[0]+112,1692],[L[0]+6,2187],n=122)
    if 186<=t<=190:
        b[:,0]-=65*np.sin(np.pi*lin(len(b)))
    d=blendcurve('929 1331 Q893 1591 863 1695 L908 2092','983 1245 Q967 1535 935 1623 Q924 1661 1009 2008',a)
    d+=np.maximum(0,1-lin(len(d))*2.3)[:,None]*(R-d[0])
    shell=join(top,d,b[::-1])
    with clip(shell):
        with solid(CACAO,CACAO2,w=0,gain=.48,edge=0,bias=-.19):
            mesh(section([(1175,83,1063),(1328,68,1035),(1604,183,955),(1748,105,983),(2142,-84,1140)],n=67)[0])
        field(join(top,offset(top,[-18,51,40,30,18])[::-1]),'512f2f',.45)
        field(join(d,offset(d,[47,46,69,80])[::-1]),'513335',.61)
        seam=offset(top,16)
        edge_seam(seam,.35,'331c19',23,13)
        line(offset(b,-14),[.36,.69,.32,.37,.54])
        stroke(offset(d,19),.64)
        with X(255*(1-a),112*(1-a)):
            stroke('331 1289 L354 1487',.56)
            stroke('355 1524 Q381 1646 417 1650',.49)
            p='569 1252 Q614 1574 528 1952'
            line(p,[.52,.64,.51,.63,.38])
            edge_seam(offset(p,28),.34,'2c1514',27,13)
            stroke(offset(p,35)[:24],.55)
            p0=curve('272 1593 Q321 1626 404 1651')
            field(join(p0,offset(p0,[0,-19,-15,0])[::-1]),BROWNS,.52)
            stroke(p0,.69)
            stroke('280 1641 L423 1660',.57)
            stroke('275 1660 L343 1731',.58)
            flick('337 1709 L268 1889',6,'d09989',.75)
        with X(*keys(t,{185:(1012,1527),186:(960,1523),188:(914,1486),190:(883,1481),192:(841,1466),194:(812,1381),196:(791,1342),198:(792,1370),205:(796,1394)}),.78+.43*a,1.19,a=9-6*a):
            c=curve('-2 -138 Q23 71 8 251 L-14 659')
            field(strip(c,32),BROWNS,.75)
            for i in [1,-1]:
                line(offset(c,13*i),[.87,.73,.5,.81])
                edge_seam(offset(c,21*i),.26,'43211c',21,13)
            for y in (0,166,334,504):
                with X(11-y*y*.000098,y):
                    lacecurve(bez((-32,-38),(16,6),(36,40)),8.4)
                    lacecurve(bez((-33,36),(8,4),(32,-41)),8.4)
    line(shell,.99,loop=True)
    if t>=192:
        with X(153,1869+keys(t,{192:70,196:-50,200:13,205:-9}),a=29):
            shape('-34 256 Q-19 -18 0 -19 C208 -52 408 -37 668 -1 L675 104Z',STRAP,.98)
            edge_seam('6 -7 Q292 -48 641 6',.34,'53291d',18,9)
            flick('28 54 L48 -19',20,'ffceaf')

def rise(t,hem):
    if t<185.5:
        shape('544 1339 Q699 1351 771 1392 L479 1449Z',ICE,.77)
        return
    if t<=188.5:
        edge=offset(hem,-mix(18,61,step(186,188,t)))
        edge[:,1]+=11*np.sin(lin(len(edge))*28)+6*np.sin(lin(len(edge))*68)
        shape(join(edge,hem[::-1]),ICE,.79)
        stroke(bez(edge[80],edge[130]+[21,74],edge[-15]),.6)
        if t>=188:
            flick(edge[81:213]+[0,23],16,UNDER,.98)
            for i in range(3):
                p=bez(edge[43+i*55]+[-79,47],edge[62+i*55]+[1,27],edge[72+i*55])
                tuck(p,11,sharp=.49)
        return
    if t<193:
        f=step(190,192,t)
        a=blendcurve('230 1251 Q494 1242 678 1218 Q899 1152 1012 990','166 1256 Q365 1132 644 1066 Q761 1032 812 1106 Q989 946 1032 948',f,187)
        b=hem.copy()
        b=redist(b,187)
        q=join(a,bez(a[-1],(1114,1022),(1054,1221),b[-1]),b[::-1])
        shape(q,ICE,.85)
        with clip(q):
            with wet(MILK,w=.86,gain=.81,gloss=.24,edge=.78,relax=6):
                for j in range(6):
                    p=a[4+32*j]
                    g=b[14+25*j]
                    u=bez(g+[-116,6,-0.0][:2],g+[48,0],p+[133,-33],p+[135,2],n=94)
                    tube(u,[39,60,71,27],depth=.86,k=23,m=92)
        bias_frill(a,34+35*f,12,phase=1.82,weight=.96,skew=.08)
        for j in range(4):
            g=b[29+j*27]
            p=a[65+j*37]
            p1=bez(g-[49,4],g+[173,-9],p+[122,19],p+[35,2])
            with clip(q):
                field(strip(p1,[0,16,27,5]),UNDER,.77)
                stroke(p1,.54)
        return
    with warp(billow_fn(t)):
        peasant()

def billow_fn(t):
    # A quick overshoot then two held exposures as the cotton relaxes.
    dx,dy,squeeze,tilt,shx=keys(t,{194:(67,-56,.93,-.034,103),196:(-6,-127,1.1,.005,59),198:(-17,-60,1.046,-.012,29),200:(13,13,1,-.009,0),202:(-6,-6,1,.002,0),205:(0,0,1,0,0)})
    def billow(p):
        x,y,z=p.T
        alpha=np.clip((1321-y)/344,0,1)
        left=step(0,1,1)*np.clip((868-x)/676,0,1)
        bot=keys(t,{194:28,196:-35,198:-8,200:8,202:-6,205:0})
        xx=(x-493)*(1+(squeeze-1)*alpha)+493+dx*alpha+shx*left*.66*alpha
        yy=y+alpha*(dy+tilt*(x-543))+(1-alpha)*bot
        return xyz(xx,yy,z)
    return billow

def sixth(t):
    if t>204:t=205
    elif t>=202:t=202
    elif t>185:t=tick(t)
    h=close_stays(t)
    old_coat(t,False)
    if t>=194:
        h=billow_fn(t)(arr3(redist(curve(HEM_D),260)))[:,:2]
        with clip(join([[-573,-10],[1651,-10],[1619,904]],[[1043,1071],[971,1175]],h[::-1],[[-423,1049]])):
            offshoulder(t)
    else:
        right=keys(t,{185:939,186:940,188:971,190:971,192:951})
        boundary=join([[-253,0],[1513,0],[1352,885],[1025,1098],[right+42,h[-1,1]-95],[right+3,h[-1,1]+1]],h[::-1]+[0,2],[[-310,1190]])
        with clip(boundary):
            offshoulder(t)
            lining(t)
    if t<194:
        rise(t,h)
        if t==190:
            with clip('217 1137 L998 932 1055 1317 466 1425 216 1346Z'):
                with wet(MILK,w=.77,gloss=.27,relax=4,gain=.7):
                    pipe([[202,1302,38],[353,1270,39],[490,1274,52],[570,1248,23]])
                    pipe([[388,1322,34],[589,1318,43],[722,1273,48],[844,1176,69],[896,1173,42]],k=14)
                    pipe([[606,1331,45],[812,1285,42],[920,1216,44],[982,1163,29]],k=22)
                stroke('318 1298 Q411 1312 474 1264',.48)
                stroke('578 1319 Q698 1263 813 1259',.57)
                stroke('754 1322 Q812 1245 864 1192',.56)
        if t==192:
            stroke('271 1326 Q592 1392 724 1131',.61)
            stroke('510 1356 Q715 1347 787 1180',.42)
    close_lower(t,h)
    if t>=194:rise(t,h)
    front_arm(t)
    old_coat(t,True)
    if t<188:
        p=blendcurve('367 1329 Q424 1312 491 1336 Q528 1323 561 1327 Q618 1342 658 1371','285 1319 Q354 1306 396 1282 Q503 1266 526 1355',step(185,186,t))
        line(p,[.2,.61,.44,.25,.73,.78,.07])
    elif t>=198:
        stroke('777 803 Q819 835 849 879',.42,'b2756d')
        flick('725 767 L809 847',36,'f7d7c9',.58)
    if t==185:
        with X(1101,1737,1.25,a=37):
            with solid(BRASS,BRASSD,w=.78,gain=.5):
                loft([(0,0,22,21),(0,45,25,24),(0,282,29,23)])
            for i in range(5):
                with X(y=42*i):
                    stroke('-24 28 Q0 37 28 19',.52,'79462c')
