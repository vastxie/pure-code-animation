"""Tilt past the crossed arms and the collarbone. The dolly is on ones,
the painted turns on twos. Camera-space shoulder landmarks define the
depth sections of the rig, shared with the projection of the neck."""
from .turn import *
from . import blouse

# Exposure index and remaining tilt after each drawing is held.
def chamber_time(t):
    if t<310:return 305,[0,255.2,388.9,497.8,571.7][t-305]
    elif t<342:
        e=int(tick(t))
        return e,([50.68,31.73,21.08,15.35,11.45,9.68,7.62,7.3,5.19,3.68,2.12,2.22,1.89,1.02,.13,.12][(e-310)//2] if t>e else 0)
    elif t<345:return 342,0
    elif t<349:return 345,0
    else:return 349,0

# Upper edge of the yoke, from neck/shoulder join to outside of each
# shoulder. Arms continue below these points, sharing one continuous volume.
NECK={
 305:('272 443 L221 438','762 485 L823 490'),
 310:('294 1076 Q247 1069 202 1072','769 1103 Q786 1114 821 1118'),
 312:('329 1163 Q302 1176 193 1171','771 1196 Q803 1207 835 1207'),
 314:('397 1173 Q350 1191 329 1231 Q301 1247 218 1247','667 1180 Q701 1201 728 1229 Q782 1256 856 1259'),
 316:('410 1019 C452 1096 412 1124 433 1160 Q425 1210 416 1217 Q347 1295 206 1301','682 1089 C664 1117 693 1112 678 1183 Q677 1218 702 1248 Q782 1304 855 1310'),
 318:('420 1061 C457 1179 424 1142 426 1232 Q426 1282 406 1289 Q348 1332 239 1340','670 1120 C648 1185 682 1215 681 1259 Q720 1321 887 1336'),
 320:('416 1063 C451 1167 415 1217 431 1256 Q438 1337 307 1367 L234 1369','695 1082 C659 1155 656 1201 673 1287 Q713 1335 819 1354'),
 322:('304 970 C396 1031 415 1076 421 1138 Q438 1284 424 1331 Q382 1382 292 1390','661 1127 C646 1170 650 1232 655 1297 Q660 1342 769 1366'),
 324:('247 989 C302 1030 390 1052 400 1116 C411 1179 428 1323 417 1358 Q379 1396 322 1404','892 1051 C855 1131 734 1090 692 1119 Q652 1118 648 1147 Q605 1322 737 1373'),
 326:('200 1017 C254 1051 354 1074 376 1117 C394 1160 417 1320 412 1379 Q384 1409 347 1415','840 1048 Q779 1100 688 1111 Q610 1112 627 1257 Q631 1327 709 1384'),
 328:('193 1103 C264 1122 343 1111 362 1146 C407 1247 426 1353 418 1394 Q388 1425 340 1430','788 1067 C682 1110 609 1099 625 1233 Q636 1339 726 1397'),
 330:('211 1180 C333 1180 359 1167 376 1206 Q441 1357 425 1405 Q382 1441 314 1441','765 1055 Q615 1120 627 1178 Q623 1363 753 1415'),
 332:('393 1224 C431 1307 454 1392 438 1410 Q351 1438 311 1447','734 1083 Q625 1136 637 1217 Q642 1386 785 1432'),
 334:('408 1152 C387 1271 463 1338 451 1401 Q363 1451 290 1456','683 1085 C634 1167 646 1304 681 1368 Q727 1439 857 1453'),
 336:('436 1183 C434 1260 462 1380 453 1399 Q364 1451 270 1460','672 1162 C648 1287 659 1357 681 1390 Q729 1431 874 1459'),
 338:('443 1204 C456 1324 454 1389 450 1401 Q363 1460 231 1469','674 1204 Q647 1358 681 1391 Q749 1450 899 1466'),
 340:('443 1208 C454 1322 459 1388 446 1400 Q364 1462 222 1471','664 1211 Q646 1370 675 1399 Q736 1447 895 1472'),
 342:('437 1214 C449 1322 453 1382 441 1396 Q354 1462 222 1471','651 1206 Q642 1371 660 1397 Q725 1449 875 1473'),
 345:('435 1208 C447 1311 450 1384 435 1396 Q348 1462 216 1471','648 1193 Q630 1368 656 1397 Q751 1457 874 1472'),
 349:('432 1208 C443 1301 445 1384 431 1396 Q344 1463 204 1472','646 1193 Q634 1353 654 1399 Q724 1451 872 1474')}
# x controls at left arm, right arm, sternum point (x/y), left and right
# inner arms, collarbones and the grey yoke below them
ARM={
 305:(61,955,586,533,301,885),
 310:(53,955,572,1155,287,885),
 312:(44,962,562,1248,265,878),
 314:(34,973,566,1318,238,895),
 316:(28,1002,545,1363,196,908),
 318:(62,999,493,1393,181,843),
 320:(113,964,452,1423,188,775),
 322:(151,916,428,1444,190,712),
 324:(201,867,396,1461,239,661),
 326:(236,831,373,1474,241,610),
 328:(221,846,386,1494,248,631),
 330:(193,872,395,1505,241,665),
 332:(170,914,421,1519,223,701),
 334:(146,969,462,1527,218,816),
 336:(96,987,473,1535,193,855),
 338:(72,1014,511,1534,193,878),
 340:(62,1016,540,1535,204,881),
 342:(61,1015,542,1534,204,881),
 345:(60,1014,545,1535,205,882),
 349:(60,1011,545,1536,199,888)}

def shoulder_mesh(t):
    x0,x1,cx,sy,ia,ib=ARM[t]
    left,right=map(curve,NECK[t])
    a,b=left[-1]
    c,d=right[-1]
    skew=step(318,326,t)*step(339,330,t)
    tx=step(305,316,t)
    l=join(left,bez([a,b],[x0+39,b+4],[x0-21,b+68],[x0,b+264]),bez([x0,b+264],[x0-30*tx+34*(1-tx),b+476],[x0+43-121*tx,b+750]))
    r=join(right,bez([c,d],[x1+25,d+8],[x1+4,d+132],[x1+33,d+255]),bez([x1+33,d+255],[x1+62,d+461],[x1+89,d+758]))
    if t==305:
        top=curve('272 443 Q335 445 382 415 Q416 391 438 405 Q563 469 630 429 Q641 425 657 437 Q713 473 762 485')
    else:top=bez(l[0],r[0])
    p=join(l,r[::-1],top[::-1])
    with clip(p):
        field(p,WARM)
        with solid(WARM,'e9b4a2',w=0,edge=.04,gain=.26,light=(-.25,-.57),bias=-.29,relax=4):
            loft_edges(l,r,.82,n=196,m=119)
            ball(x0+129,b+160,26,154,182,135,k=103,n=67,m=97)
            ball(x1-93,d+173,26,177,192,141,k=77,n=61,m=79)
        if t in (310,312,314,316):
            soft(543, l[0,1]+31,560,120,WARM,.99,.53)
        soft(cx,sy+141,376,206,'ffefdd',.41)
        # shoulder blush, rim bounce and an oblique, cel-cut shadow
        for i,(s,x,y) in enumerate([(1,x0+94,b+53),(-1,x1-58,d+48)]):
            soft(x,y,156,142,'ffb69e',.32)
            soft(x,y,91,76,'ffcdad',.26)
            if not i or skew>.19:
                with X(x-12*s,y,s):
                    flick('-24 23 Q-15 -5 4 -9',15 if i==0 else 13,'fffefa',.9)
                    flick('-3 -13 L6 -19',5,'fffefa',.66)
        with X(x1+36,d+200):
            field('0 -194 Q-41 -162 -16 -51 C-18 94 -24 187 -59 178 Q-105 175 -121 70 L-142 324 191 533 156 -271Z',PINK,.71)
        # highlights where the clavicles meet
        end1=A([cx-21,sy])
        end2=A([cx+22,sy-2])
        clav1=join(bez([a-20,b+4],(mix(a,cx,.23),b+22),end1+[-42,-28]),bez(end1+[-42,-28],end1+[-28,-29],end1))
        clav2=join(bez(end2,end2+[22,-25],end2+[55,-25]),bez(end2+[55,-25],(c-106,d+24),[c-8,d+3]))
        for h,pth in enumerate([clav1,clav2]):
            flick(pth,6,ROSE,.46)
            stroke(pth,.46,'985b50',.7)
            if h:soft(cx+82,sy+7,45,14,'cc877b',.26,1.7,-14)
        with X(cx,sy):
            field('-12 3 Q-30 -11 -59 -83 Q-53 -20 -90 -31 L-49 -22Z',PINK,.69)
            flick('-50 -46 Q-48 -28 -31 -22',11,'dfa892',.27)
        # Inside creases of both arms narrow with rotation.
        ly=b+186
        ry=d+158+67*tx
        with X(ia,ly,1,a=skew*22),opacity(0 if 322<=t<=332 else 1):
            field('-19 -21 Q21 63 31 225 L78 129 Q8 93 15 18 Q1 54 -19 -21Z','e1a395',.58)
            line('-18 2 Q-3 47 2 85 Q9 156 29 223',[.02,.48,.82,.91,.55])
            stroke('10 1 Q12 62 0 83',.48,'8b5546')
            soft(13,117,27,74,'cc876d',.21)
        with X(ib+13*skew,ry-12*skew,a=-17*skew):
            field('3 -56 Q-4 11 -35 28 Q-25 141 -5 163 L-12 87 Q-2 69 3 -56Z','e7b09e',.79)
            line('0 -48 C0 9 -31 32 -13 114 L-5 349',[.06,.59,.83,.94,.68])
            stroke('0 -9 Q-7 34 -32 46',.44,'a34e47')
            flick('18 -6 L24 32',8,'fff9ef',.81)
    line(l,[.96,.98,1,1.11,1.06])
    line(r,[.98,.98,1,1.08,1])
    if t==305:line(top,1.02)
    return p

def fine_linen_panel(side,width,drop,s,phase):
    # Side is -1 at left. The oblique seam in profile has a slight
    # skew that increases with the deflection of the gather.
    def depth(p):
        x,y,z=p.T
        u=np.clip(x/360.,0,1.1)
        v=lift_zone((x-65)/281.)
        scaleh=1-.52*step(243,115,width)*lift_zone((60-y)/92.)
        return xyz(x*side*width/365.-side*drop*(y*.00021), y*s*scaleh+drop*u**1.49 +12*lift_zone((45-x)/36.),z)
    with warp(depth):
        top='0 0 Q29 -17 45 -33 Q61 -45 77 -48 Q92 -63 112 -61 Q139 -80 165 -75 Q206 -88 223 -78 Q246 -83 262 -71 Q305 -72 338 -23 Q356 8 356 47'
        hem='-5 141 Q24 140 34 146 Q101 179 138 184 Q184 209 200 196 Q263 204 277 188 Q306 189 328 150 Q354 126 356 47'
        # Set eye and thread over a gathered, nonuniform rim
        base=redist(curve(top),180)
        b=bez([0,5],[63,-57],[118,-64],[169,-82],[301,-96],[336,-18])
        b=join(b,'336 -18 Q354 5 355 29')
        field(join(at(b,lin(93)),base[::-1]),IVORY)
        bias_frill(b,[54,75,77,73,69,46,27],6 if width>256 else 4,phase=phase,bias=.024,skew=.013,weight=.96)
        wall=join(top,curve(hem)[::-1])
        with clip(wall):
            bubble_panel(top,hem,1,phase=phase)
            field('362 -82 Q295 -109 338 -48 C363 4 354 66 310 133 Q266 202 145 169 Q144 190 110 170 L153 222 405 251Z',UNDER,.6)
            for p,w,etch in [
                ('16 -11 Q18 2 13 38',7,.6),
                ('65 -42 Q41 -10 47 44',12,.71),
                ('109 -62 Q102 -27 77 -4',-10,.5),
                ('155 -70 Q176 -40 168 -4',-11,.68),
                ('197 -81 Q220 -50 215 -10',16,.63),
                ('229 -82 Q274 -57 273 -14',-10,.46),
                ('285 -60 Q310 -44 320 17',-12,.58),
                ('329 -29 Q332 1 338 32',6,.53),
                ('25 145 Q65 107 66 72',11,.63),
                ('62 164 Q116 129 124 68',-18,.65),
                ('134 177 Q155 164 175 125',17,.53),
                ('202 196 Q249 145 237 78',-21,.6),
                ('252 200 Q271 179 298 124',-13,.56),
                ('272 193 Q320 112 318 92',8,.68)]:
                tuck(p,w*min(1,375/width),sharp=etch,both=.64 if abs(w)>9 else .19,alpha=.87)
            stroke('113 181 Q145 152 143 102',.48)
            flick('219 113 L213 187',29,UNDER,.67)
            stroke('290 120 Q322 77 315 42',.53,INK,.78)
        line(top,[.68,.63,.52,.49,.33,.72,.51,.49,.84,1.01,1.03])
        line(hem,[.84,.92,1.,1.09,.94,1.01])
def mount(t):
    e,dy=chamber_time(t)
    if t<=309:
        s=[1.,1.0138,1.0143,1.0144,1.0139][t-305]
        x=[0,.53,-.61,-3.43,-5.11][t-305]
        return x+540*(1.-s),dy+900*(1.-s),s
    dx,k=[(0,0),(-2.13,-.0014),(1.48,-.0011),(.245,-.00063),(-.18,-.00044),(.144,.00052),(.749,.00065),(.671,.0012),(.824,.0004),(.277,0),(-.668,0),(-.36,0),(-.08,0),(.07,0),(.06,0),(.05,0)][(e-310)//2] if e!=t and t<342 else (0.,0.)
    return dx-540*k,dy-1350*k,1+k

def tenth(t):
    frame=t
    opening=t==305
    x,y,s=mount(t)
    t,dy=chamber_time(t)
    with X(x,y,s),pen(3.91):
        if t>=314:
            from .shawl import behind,well,front
            behind(t)
        from .nape import build
        if t<=312:
            from .mantle import backing
            backing(t,frame)
        surface=build(t)
        if t>=314:well(t)
        if t<=314:
            from .chantilly import fitted
            fitted(t,surface,opening)
        elif t in (316,318) or t>=336:
            from .cambric import panel
            panel(t,surface)
        else:
            from .turnlace import view
            view(t,surface)
        if t<=312:
            from .mantle import folded
            folded(t,frame)
        else:front(t)
        if t>305:
            from .head import forming_head
            forming_head(t,surface)
            from .nape import clavicle
            with clip(surface):clavicle(t)
