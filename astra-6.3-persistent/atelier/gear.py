"""The waist turn. Local datum at the high point of the split of the
trousers. Sword and purse have their own transforms, including overshoot."""
from .paint import *

STRAP='dc987f'
STRAPS='b06d59'
CAMP='b37665'
CAMPD='854d42'
WINE='6f4037'
BRASS='f0c780'
BRASSD='b67e43'
TOFFEE=('b47764','753f35','ffd0b2')

def thigh(R=False,bend=1,flat=0):
    # bent left knee. The pose slackens as the camera pulls back.
    if R:
        stations=[(983,613,870),(1110,606,914),(1225,596,908),(1367,595,881),(1525,603,836),(1666,600,800),(1745,596,784),(1810,604,785),(1910,614,798),(2060,593,805),(2320,600,784)]
        stain='572 1137 L933 1054 913 1242 Q892 1441 813 1663 C776 1819 774 1801 815 2005 L595 2090 Q656 1920 611 1810 Q633 1863 630 1844 L623 1742 Q623 1823 710 1801 Q721 1770 741 1741 C777 1676 896 1292 880 1155 Q880 1135 853 1133 C714 1137 611 1186 607 1212 L583 1253Z'
        knee=['624 1722 Q618 1770 638 1827','737 1740 Q716 1776 716 1816']
    else:
        stations=[(992,256,522),(1109,214,532),(1280,199,499),(1440,206,452),(1556,211,416),(1656,209,394),(1730,190,380),(1790,156,352),(1860,114,307),(1940,85,278),(2090,70,255),(2310,68,251)]
        stain='192 1242 C239 1225 346 1210 400 1221 Q486 1234 479 1253 C479 1437 406 1570 395 1680 C363 1808 337 1800 303 1808 Q256 1811 248 1759 Q247 1804 225 1826 Q199 1815 196 1730 L34 2027 284 2154 551 1235 544 1095 170 1089Z'
        knee=['245 1755 Q253 1795 237 1827','364 1750 Q356 1795 317 1846']
    def flex(v):
        a=np.maximum(v[:,1]-1250,0)
        w=(1-bend)
        v=v.copy()
        if R:v[:,0]-=np.minimum(a*.11,49)*w
        else:v[:,0]+=(.105*a+.41*np.maximum(a-426,0))*w
        return v
    with warp(flex):
        q,l,r=section(stations,n=127)
        skin(q,gain=.13)
        with clip(join(l,r[::-1])):
            field(stain,'efc4b4',.88)
            x=695 if R else 294
            soft(x,1742,93,78,'faafac',.19)
            for p in knee:stroke(p,.42,'a96353',.78)
            flick(bez((x-48,1715),(x-52,1726),(x-49,1743)),4.5,'fff9f3',.83)
            soft(x-52,1728,35,32,'fffbf3',.2)

def back_wrap(t):
    k=step(128,140,t)
    top='272 805 Q418 770 747 687 Q818 687 842 761 L858 786'
    rt=blendcurve('858 786 Q954 955 1160 1424 L1359 2390','858 786 Q945 932 952 1124 C968 1273 1231 1670 1420 2390',k)
    lt=blendcurve('272 805 Q178 1048 156 1375 L-45 2374','272 805 Q231 834 199 862 C178 1045 81 1342 -82 1668 L-546 2390',k)
    cape=join(top,rt,[[-520,2402]],lt[::-1])
    shape(cape,'777e89',.98)
    with clip(cape):
        left=blendcurve('337 802 Q220 1135 252 1520 L224 2452','337 802 Q242 863 203 1144 Q113 1756 -245 2460',k)
        shape(join(lt[::-1],left),GREY,.95)
        field(join(left,offset(left,[3,38,32,14,61])[::-1]),'9aa4b6',.75)
        for i in range(4):
            mid=at(lt,.07+i*.17)
            p=bez(mid+[27,-68],mid+[53,2],mid+[7,91])
            stroke(p,.55)
            field(strip(offset(p,6),[0,9,12,0]),'868fa1',.59)
        right=blendcurve('669 695 Q807 878 881 1160 C951 1530 941 2100 943 2452','706 695 Q785 735 895 913 C958 1395 1338 1790 1164 2452',step(130,134,t))
        if t>134:right=blendcurve(right,'706 695 Q834 745 862 844 Q1049 1401 1110 2452',k)
        shape(join(rt[::-1],[[747,687]],right),GREY,.85)
        for i in [1,2,3]:
            p=offset(right,[-14*i,-41*i,-8*i])
            stroke(p[int(i*4):21+16*i],.44)
        field(join(offset(right,-33),offset(right,-57)[::-1]),'939caf',.73)
        for i in [0,1]:
            stroke(offset(right,46+56*i)[12:95],.46)
        for p in ('486 1219 Q455 1647 490 2102','864 1295 Q859 1662 928 1997','910 1107 Q942 1410 924 2110','208 1181 Q165 1539 94 1871'):
            stroke(p,.47,'2d2830')
    # curved inside wall of the waist
    shape('256 824 Q288 752 322 767 Q528 720 759 685 L810 865 256 908Z','c8bdb4',.8)
    flick('334 765 Q535 725 735 690',6.8,WHITE,.68)

def trousers(back=True,shade=True):
    # shell & rolled seams. depth is widest at the hips.
    edge='215 1168 C258 948 197 965 320 791 Q332 772 345 774 L525 767 Q533 767 535 774 Q541 766 551 764 Q691 736 729 720 Q808 697 834 785 C879 921 914 1022 913 1095 Q853 1128 748 1150 L593 1182 Q582 1186 583 1178 L585 1138 581 1120 Q566 1113 556 1134 L547 1194 Q545 1203 509 1205 Q334 1230 215 1168Z'
    q,L,R=section([(696,307,794),(777,273,823),(877,232,866),(982,216,906),(1115,187,933),(1230,173,928)],90,81)
    with clip(edge):
        skin(q,WHITE,'c5b7ad',w=0,gain=.18)
        field('502 1234 L509 1158 529 1130 Q472 1152 442 1138 C464 1129 542 1123 566 1111 Q651 1047 781 1001 L612 1091 Q690 1057 718 1063 L632 1089 Q593 1141 596 1197 L535 1240Z','e5d9cf')
        field('330 1070 Q388 1091 539 1114 L335 1079Z','ded4ce')
        flick('382 1054 L450 1082',7,IVORY,.97)
        for p in ['330 1080 Q383 1084 400 1088','412 1087 L532 1114','551 1130 Q582 1105 601 1097','589 1107 Q619 1079 781 1004','592 1103 Q654 1076 710 1064','675 1155 L713 1151']:
            stroke(p,.45)
        field('777 794 Q880 950 883 1109 L985 1119 870 742Z','e0d1c7',.85)
        p='535 773 Q560 921 567 1018'
        line(p,[.35,.27,.43,.04])
        stroke('568 1027 L572 1089',.45)
        stroke('308 901 Q391 898 538 863 Q650 865 812 815',.43)
        stroke('250 928 Q321 907 345 844',.44)
        stroke('286 917 Q299 898 311 878',.32)
        stroke('742 777 Q773 809 824 839',.39)
        if shade:
            field('220 789 C413 828 710 886 864 902 L897 1009 837 1004 828 982 818 1006 784 1002 777 984 759 1005 Q700 1006 670 988 L660 967 C556 935 257 854 220 822Z','bfa89d',.43)
            field('282 967 L789 697 819 736 Q593 943 355 1041 L338 1190 280 1201Z','b9a196',.4)
    line(edge,1.02,loop=True)
    if back:
        field('592 1181 Q585 1180 591 1178 L601 1176 598 1182Z',FOLD)
        stroke('582 1179 Q587 1175 610 1173',.43)

def edge_seam(p,w=.25,c='4a2924',d=9,gap=5,a=1):
    # leather stitch pitch in model units
    p=curve(p)
    ln=np.linalg.norm(np.diff(p,axis=0),axis=1).sum()
    if not ln:return
    t=np.arange(1,ln,d+gap)
    qs=at(p,np.minimum(1,(t[:,None]+np.linspace(0,d,4))/ln))
    for q in qs:line(q,[.57*w,w,w,.76*w],c,a)

def band(path,width,*,st=1,side=0,holes=(),thread=1,flip=0,dark=0,light=0,mat=STRAP,shadow=0,tip=0,shiny=.1,w=1.02):
    # Extrude a flattened cambered strap with rounded edge bevels.
    path=redist(curve(path),125)
    wid=profile(width,path)
    t=lin(len(path))
    def rail(f):return offset(path,wid*f)
    lo=rail(.50);hi=rail(-.5)
    outline=join(hi,lo[::-1])
    if shadow:
        with X(11*shadow,17*shadow):field(outline,'55302b',.16)
    u=lin(19)*2-1
    surface=xyz(mix(hi[:,0,None],lo[:,0,None],(u+1)*.5),mix(hi[:,1,None],lo[:,1,None],(u+1)*.5),wid[:,None]*.09*(1-u**8))
    with solid(mat,STRAPS,gain=.47,w=0,edge=0):mesh(surface)
    with clip(outline):
        field(join(lo,rail(.452)[::-1]),STRAPS,.76)
        if side>0:
            lt=np.clip(side-.014*(u+1),0,1)
            field(join(at(hi,lt[0])[None],hi[round(lt[0]*124):],lo[round(lt[-1]*124):][::-1],at(lo,lt[-1])[None]),'9d6053',.64)
        if dark:field(outline,'774337',dark)
        if light:
            a,b=(light-.014,light+.014)
            field(join(at(hi,[a,b,b+.009]),at(lo,[b,a,a])),'ffceb1',.79)
            flick(at(hi,np.linspace(light-.034,light+.054,30))+[0,4],5,'ffe0bd',.86)
        if shiny:flick(rail(-.425),4,'ffcdab',shiny)
        if st>0:
            for v in [-.397,.387]:
                p=rail(v)
                edge_seam(at(p,lin(113)*min(st,1)),.278*thread,d=9.3,gap=5,a=.95)
        for h in holes:
            x,y=at(path,h)
            oval(x,y,5.15,5.95,'9b5c4d',.64,'371b17',angle=7)
            stroke(ellipse(x,y,5.5,6.4,7)[:26],.29,'f7b088')
    line(outline,w,loop=True)
    return outline

def buckle(glow=0,shine=0):
    # pivots around the bar. C-shaped brass shoe, keeper and tongue
    p='21 -77 Q27 -77 25 -70 L24 -56 -9 -56 Q-13 -56 -13 -52 L-13 51 Q-13 54 -10 54 L24 55 24 71 Q24 79 17 79 L-50 79 Q-73 79 -73 57 L-73 -52 Q-73 -77 -54 -77 Z'
    q='44 -69 Q46 -76 53 -76 L68 -76 Q78 -76 78 -68 L78 68 Q78 77 69 77 L48 77 Q43 77 43 72Z'
    for part in [p,q]:
        with X(5,6):shape(part,'865333',.72)
        shape(part,BRASS,.85)
    field('-69 44 Q-67 72 -49 72 L23 70 22 78 -52 77 Q-69 76 -69 62Z','ca9558')
    field('68 -74 Q74 -39 68 64 Q66 72 48 72 L70 75 76 72 76 -66Z','ca9558')
    field('-67 -6 L-67 -49 Q-67 -74 -47 -73 L-15 -73 Q-55 -72 -59 -45Z','fff9da')
    flick('-66 27 Q-68 61 -57 70',5.9,'fff8d7')
    flick('47 72 L49 -69',4.8,GLO)
    stroke('-59 73 L12 74',.37,'9f632e')
    stroke('-9 -56 L14 -55',.53)
    shape('-21 -6 Q-27 -6 -27 0 Q-27 6 -21 6 L-6 6 Q-1 6 -1 1 Q-1 -5 -5 -5Z',BRASS,.71)
    flick('-24 -4 L-4 -3',2.8,GLO)
    if glow:
        soft(-43,-48,149,140,'ffb324',.53*glow,2)
        soft(-39,-52,82,61,'fffcc0',glow*.96)
        flick('-65 -12 Q-72 -80 6 -71',16,'ffffef',glow)
    if shine:glint(-49,-65,shine)
def glint(x,y,power,s=1,a=-14):
    if power<.001:return
    with X(x,y,s,a=a):
        soft(0,0,177,177,'ffbc3a',.34*power,4)
        soft(0,0,64,64,'fffca4',.99*power,3)
        with opacity(power):
            for angle,r,b in [(0,99,5.1),(90,154,6.2),(41,23,3.5)]:
                with X(a=angle):field([[-r,0],[-b,-b],[0,-4*b],[b,-b],[r,0],[b,b],[0,b*3],[-b,b]],'fffef5')
            oval(0,0,8,8,'fffef7')

def purse(opening=0,flap=0,polish=1):
    # The gusset folds in with damped motion. Shape coordinates are pinned
    # at the top right loop. A separate curved flap pivots at the upper seam.
    def collapse(p):
        x,y,z=p.T
        d=1-np.clip((x-110)/211,0,1)
        f=np.clip((y-936)/255,0,1)
        return xyz(x-opening*(47*d+24*f),y-opening*(36*d+64*f*d),z+opening*90*d)
    with warp(collapse):
        shape('155 979 Q154 949 199 938 L238 919 236 944 185 972 185 1006Z',CAMP,.85)
        shape('269 945 Q280 920 318 916 Q328 896 342 910 Q330 937 337 983 L302 986 301 945Z',CAMP,.89)
        body='126 1032 L149 978 Q159 968 223 954 Q283 938 319 937 Q333 937 332 956 C331 1017 327 1092 323 1131 Q322 1174 287 1184 Q233 1201 176 1201 Q118 1203 116 1155 Q115 1097 126 1032Z'
        with clip(body):
            with solid('955c4e','62332b',gain=.59,w=0,edge=0):
                loft_edges('117 904 Q84 1093 113 1248','343 902 Q344 1132 315 1238',.68,n=61)
            field('121 1105 C117 1174 163 1193 283 1155 Q320 1143 333 1064 L334 1180 183 1220 115 1192Z',WINE,.27)
        line(body,1.01,loop=True)
        q='143 1001 L312 978 Q304 1118 287 1139 C269 1168 202 1173 167 1174 C111 1175 130 1106 143 1001Z'
        shape(q,CAMP,.78)
        line('152 1013 C133 1139 123 1179 196 1166 Q268 1161 282 1134 C298 1108 296 1019 303 986',[.56,.48,.4,.48,.48])
        stroke('159 1166 L223 1163',.33,'efae91')
        with clip(body):
            field('109 999 L327 961 312 1056 Q222 1046 125 1091Z','4b2424',.34)
        with X(320,940,1,.99-.35*flap,a=flap*3,pivot=(320,940)):
            flapPath='109 1064 Q98 1062 113 1021 Q123 973 145 969 C198 957 278 935 313 936 Q328 934 332 956 Q323 939 319 961 L311 1011 Q309 1027 297 1029 Q229 1039 173 1055 Q130 1065 109 1064Z'
            shape(flapPath,'b77864',.98)
            field('111 1055 Q177 1046 249 1028 L308 1012 Q305 1027 286 1029 L122 1063 108 1062Z',CAMPD,.24)
            edge_seam('131 991 Q117 1024 116 1051 C151 1054 228 1029 285 1021 Q300 1020 301 1006 L309 947',.34,d=12,gap=7)
            flick('129 1002 Q135 982 153 979 L228 961',4.5,'ffccae',polish*.75)
            flick('255 954 L297 945',2.8,'ffcfb8',polish*.65)
            stroke('313 943 Q317 935 325 943',.44)
            oval(209,1022,8.5,9.4,BRASS,.82,angle=33)
            oval(207,1021,5,5,'fffada')
            stroke('203 1029 Q213 1034 219 1021',.36,BRASSD)
            flick('220 1022 L236 1017',2.2,'df9a83',.63)

def torus(x,y,radius,small,ry=None,height=0,tint=BRASS,tilt=0):
    if ry is None:ry=radius
    u=lin(131)[:,None]*tau
    v=lin(67)*tau
    with X(x,y,yaw=tilt):
        ring=xyz((radius+small*np.cos(v))*np.cos(u),(ry+small*np.cos(v))*np.sin(u),small*np.sin(v)+height)
        with solid(tint,BRASSD,'fffce4',w=.91,gain=.75,edge=.22,gloss=.57,light=(-.58,-.48)):
            mesh(ring)

def pommel():
    with X(9,-351):
        # extruded annular pommel with a chamfer around the eye
        with solid(BRASS,BRASSD,'ffffec',w=.97,gain=.77,gloss=.59,edge=.27):
            u=lin(133)[:,None]*tau
            sectionP=spline([(-13,19,-9),(-18,31,-12),(-9,43,-4),(5,45,0),(13,43,9),(17,30,14),(13,23,12),(8,22,9),(-12,19,-9)],55,ten=.05)
            x,r,z=sectionP.T
            mesh(xyz(x+r*.83*np.cos(u),r*np.sin(u),z))
        oval(4,-1,13.8,19.8,'2f3d4e',.64,angle=2)
        stroke('-10 -41 Q-50 4 -12 38',.5)
        stroke('-28 -20 Q-19 -41 3 -43',.53,'fffde1')
        oval(12,0,19.2,23.9,None,.72)
        field('6 -23 Q36 -23 31 6 Q30 22 7 23 Q29 0 6 -23Z','a9744e')
        stroke('4 -22 Q30 -1 6 24',.56)
        flick('-36 -21 Q-25 -44 14 -42',7,'fff9d7')
        stroke('13 -43 Q42 -39 47 -6',.38,'fffad8')

def grip():
    with solid('f9e9d1','b99175',w=.89,gain=.59,bias=-.17,edge=.17):
        loft([(8,-313,22,23),(7,-265,28.4,27),(5,-178,32,31),(2,-89,34,33),(1,-27,33,34)],n=69,m=101)
    for i in range(6):
        y=-275+i*41.8
        w=min(32,24+i*2)
        x=7-i
        p=bez((x-w,y+4),(x-w*.65,y+15),(x+6,y+5),(x+w,y-13))
        if i!=1:line(p,[.29,.45,.44,.26,.05],SEPIA)
        else:
            stroke(p[:19],.43,SEPIA)
            stroke(p[23:],.28,SEPIA)
        if i in (1,4,5):stroke(bez((x-w-1,y+15),(x-w+11,y+21),(x-w+17,y+20)),.41,SEPIA)
    shape('-18 -317 Q6 -328 35 -318 L35 -302 Q5 -295 -18 -302 Q-22 -309 -18 -317Z',BRASS,.72)
    shape('-34 -52 Q-3 -39 34 -57 L38 -35 -35 -22Z',BRASS,.66)
    stroke('-31 -38 Q-5 -32 33 -43',.36,BRASSD)
    pommel()

def guard(shine=0):
    p='-108 5 Q-44 -15 -32 -20 L32 -37 102 -49 Q113 -75 129 -54 C146 -42 137 4 123 -9 Q116 -22 111 -18 L42 3 Q28 8 18 19 Q-9 9 -94 22 Q-105 23 -111 37 C-123 51 -149 32 -140 1 Q-133 -18 -108 5Z'
    with clip(p):
        field(p,BRASS)
        with solid(BRASS,'c08f4c','fffbe7',w=0,gain=.45,edge=0):
            q=bez((-137,16,0),(-14,-1,4),(46,-22,1),(139,-35,0))
            tube(q,[25,19,26,17,26],depth=.47,m=61)
        field('-137 25 Q-111 18 -93 16 L-17 6 18 -6 34 -25 106 -43 116 -40 148 -38 142 31 -120 58Z','d99d56',.47)
        field('-128 -16 L-102 4 19 -39 29 -37 22 11 15 -21 -107 11Z','fff4c7')
        flick('38 -32 L117 -49',7.8,GLO)
    line(p,.91,loop=True)
    line('102 -49 L116 -46 124 -57',.49)
    stroke('116 -18 Q135 -24 131 -8',.68)
    line('-119 39 Q-139 22 -126 -4',[.3,.61,.72,.45])
    stroke('-110 5 L-101 9',.5)
    flick('-138 16 Q-136 -13 -121 -4',4.5,'fff6cd')
    glint(24,-28,shine)

def sheath(cap=1,length=1,wetness=0):
    with X(0,55,1,length,pivot=(0,55)):
        shape('-45 15 Q-46 4 -33 -6 L42 -22 Q57 -19 53 23 L55 144 Q44 564 33 835 L16 1051 Q12 1060 8 1051 L-30 828 -48 127Z',BRASS,.93)
        field('8 792 L31 793 13 1050 6 1041Z','c08742')
        flick('-25 822 L9 1046',5,'fff4bd')
        stroke('-21 847 L6 1025',.4,'8b551f')
        case='-49 42 L51 37 Q58 151 48 331 L32 805 13 842 Q-26 814 -33 792 L-48 180Z'
        with clip(case):
            with solid('bc7964','81473c',gain=.86,edge=.1,w=0,bias=-.1):
                loft([(0,-2,65,45),(0,200,55,49),(0,364,47,44),(1,700,39,38),(3,900,33,34)],n=89,m=119)
            field('27 92 L63 102 37 826 17 840Z','885042',.56)
            flick('-37 185 Q-37 282 -34 343',6.7,'ffb997',.92)
            flick('-36 401 L-34 444',4.1,'ffc9ad',.74)
        line(case,.96,loop=True)
        edge_seam('-38 205 L-23 798',.28,d=21,gap=8,a=.91)
    if cap:
        shape('-53 82 L49 78 55 164 Q46 162 39 155 L-9 173 -32 201 Q-40 207 -59 194Z',STRAP,.94)
        field('30 98 L50 99 54 162 40 152 31 156Z',CAMPD,.63)
        flick('-42 109 L-43 191',5.9,'ffd2b8',.84)
        stroke('-50 190 L-33 194 -14 170',.56)
        stroke('36 155 L52 145',.52)
        shape('-47 32 L57 52 55 92 26 98 -51 73 Q-57 66 -47 32Z',STRAP,.97)
        field('-47 36 L-33 39 -38 74 -51 71 -51 50Z',CAMPD,.55)
        field('36 50 L54 54 53 91 35 95Z',CAMPD,.69)
        stroke('-39 35 L55 55',.49)
        stroke('43 52 L52 92',.29,CAMPD)

def sword(shine=0,length=1):
    sheath(length=length)
    grip()
    guard(shine)

def whip(t):
    from .selvedge import crosscut
    crosscut(t)
    from .lacquer import front_fork,return_flow
    with pen(4.54):
        if t>=116:return_flow(t)
        front_fork(t)
