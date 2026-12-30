"""Portrait at the start of the fountain. Object space is the first
frame before the camera rises. The highlights on the crown turn blonde
over the span of the first six exposures."""
from .pearly import *
from .bearing import lattice
from .visage import lobe
from . import pearly
EDGE_INK='0b060d'
FACE='fce7dc'
ROSE='edb8a4'

def ears(t):
    bind=[(177,984),(206,943),(240,966),(177,1031),(214,1092),(265,1136),(287,1138),(233,1024)]
    left=[(272,938),(289,905),(315,920),(273,973),(300,1009),(338,1041),(358,1043),(310,966)]
    right=[(811,938),(795,907),(770,922),(811,972),(783,1009),(747,1044),(726,1044),(773,967)]
    u=step(401,406,t)
    for j,pose in enumerate((left,right)):
        with pen(3.565),lattice(bind,pose,.739,slope=(34 if j==0 else -34,4),softness=.00217):
            lobe(j==0)
            with defocus(.918,region(160,893,341,1179)):
                field('195 976 Q218 982 248 1018 Q262 1016 268 1051 L273 1085 Q185 1070 195 976Z','ecb59f',.264+.051*u)
                soft(224,1053,29,36,'d68775',.147)
                flick('191 1026 C181 991 197 951 210 969',9.39,'fff5e8',.54)
            if j==0 and t==401:
                soft(224,1014,21,42,'ffede2',.377)
                soft(211,1009,14,25,'ffdcc8',.272)
            line('201 966 Q220 976 241 1004',[.044,.613,.637,.518,.084],BLACK)
            stroke('217 1075 Q245 1090 261 1086',.559,'512b25',.874)

def nose(t):
    with defocus(.853,region(493,973,582,1056)):
        soft(535,1011,16,21,'ffebdc',.393)
        soft(540,1015,6,15,'f0b8a3',.681)
        field('527 1014 Q530 1000 537 997 Q544 998 542 1016 Q541 1021 528 1017Z','fffcfa',.694)
        soft(535,1012,13,24,'ffffff',.24)
        soft(547,1018,11,9,'e5a797',.212)
    oval(543,1021.4,1.76,3.04,'12080f',angle=-6)
    line('543 1018 L543 1025',[.08,.429,.36,.082],BLACK)
    flick('528 1012 L535 999',2.71,'fffdfb',.73)
def lips(t):
    with defocus(.985,region(478,1054,611,1122)):
        soft(539,1088,26,12,'ebbdab',.293)
        soft(545,1092,9,6,'ecb198',.152)
        soft(502,1077,12,8,'e99980',.254)
        soft(583,1076,11,7,'f4a08d',.31)
        flick('533 1091 Q539 1092 546 1091',3.32,'ffe3d8',.41)
    line('502 1075 Q514 1086 542 1086',[.459,.747,.669,.528,.455,.321,.349,.369,.337,.135,.04],BLACK)
    line('550 1086 Q572 1085 584 1075',[.054,.336,.461,.54,.477,.634,.677,.732,.248],BLACK)
    oval(504.31,1076.27,2.85,1.82,'190b10',angle=26)
    oval(582.21,1075.43,2.95,1.73,'150910',angle=-32)

def skull(t):
    a='535 516 C470 503 365 545 315 634 C272 707 269 812 311 913 C334 961 361 1054 379 1082 C400 1118 462 1143 535 1170 Q541 1172 545 1172'
    b='535 516 C603 501 727 544 780 654 C812 721 814 833 772 915 Q751 965 717 1056 C694 1123 617 1144 550 1171 L545 1172'
    if t==402:
        a='535 522 C469 508 366 555 319 636 C274 712 269 817 311 913 C334 961 361 1054 379 1082 C400 1118 462 1143 535 1170 Q541 1172 545 1172'
        b='535 522 C608 508 725 552 777 656 C810 721 811 833 772 915 Q751 965 717 1056 C694 1123 617 1144 550 1171 L545 1172'
    if t>=403:
        a='535 516 C474 501 371 543 320 635 C275 710 268 806 311 913 C334 961 361 1054 379 1082 C400 1118 462 1143 535 1170 Q541 1172 545 1172'
        b='535 516 C603 501 724 544 779 654 C810 721 810 833 770 915 Q750 965 717 1056 C694 1123 617 1144 550 1171 L545 1172'
    if t>=404:
        # A single common contour for the expanding rolls and temples.
        from .amber import FLANK
        rim=redist(curve(FLANK[t][0]),397)
        i=np.argmin(abs(rim[:,0]-535))
        da=bez(rim[0],rim[0]+[3.,(913-rim[0,1])*.481],[307.1,905],[311,913])
        db=bez(rim[-1],rim[-1]+[-5.,(915-rim[-1,1])*.444],[774.6,903],[770,915])
        a=join(rim[i::-1],da[1:],curve(a[a.index("311 913"):])[1:])
        b=join(rim[i:],db[1:],curve(b[b.index("770 915"):])[1:])
    # Flattened edge under the growth rings.
    return a,b

def portrait(a,b,x=541.,y=1015.,pitch=0,yaw=0,shadow=.082):
    face=join(a,curve(b)[::-1])
    def sculpt(q,v,angle):
        u,w,z=q.transpose((2,0,1))
        span=u-x+(y-w)*.17*pitch
        d=w-y+.036*span*yaw
        k=np.maximum(0,np.cos(angle))**1.771
        offset=np.abs(span)-115.
        ext=np.exp(-(span/29.)**2-((d+12.)/44.)**2)*42
        ext-=np.exp(-(offset/68.)**2-((d+81.)/46.)**2)*23
        ext+=np.exp(-((span+134.)/91.)**2-((d-10.)/53.)**2)*16
        ext+=np.exp(-((span-134.)/83.)**2-((d-7.)/51.)**2)*15
        ext+=np.exp(-(span/55.)**2-((d-67.)/33.)**2)*9
        return xyz(u,w,z+k*ext+(x-u)*yaw*.236)
    with clip(face):
        field(face,FACE)
        with solid(FACE,'efb49e',w=0,light=(-.648,-.13),bias=-.18,edge=0,gain=shadow):
            loft_edges(a,b,1.056,n=243,m=155,bend=sculpt)
        soft(x-141,y-173,230,259,'fff4e5',.079)
        soft(x+128,y+51,122,115,'ffe1d7',.116)
        soft(x,y+151,144,57,'fff7ee',.157)
    return face

def front(t):
    from .nocturne import outer,porcelain
    with pen(3.575):outer(t)
    a,b=skull(t)
    face=portrait(a,b)
    with clip(face):
        glow=step(402,400,t)
        soft(533,582,413,255,'fff4df',.121+.347*glow,1.14)
        soft(530,527,133,55,'faedd3',.127+.274*step(402,405,t))
        with defocus(1.42,region(228,463,863,1179)):
            field('305 926 Q270 830 282 705 Q259 769 278 842 L305 926Z','ecbda9',.653)
            field('801 700 Q811 779 790 845 Q791 906 738 983 C789 870 796 774 787 692Z','efcbb7',.783)
            field('320 935 Q372 1084 391 1103 Q335 1068 320 935Z','ecb7a1',.225)
            soft(401,582,117,94,'fff3eb',.674)
            if t<=403:
                soft(556,610,291,213,'fff6d7',.354 if t==401 else .123)
                soft(487,581,153,217,'fbefdb',.386 if t==401 else .137)
                soft(680,632,118,143,'fcecdc',.714 if t==401 else .274)
                soft(349,697,182,253,'fdf3e5',.47 if t==401 else .213)
                soft(408,600,103,82,'fff6e7',.64 if t==401 else .218)
                soft(544,747,111,111,'ffe5d9',.365 if t==401 else .214)
                flick('800 730 Q797 854 765 914',13.4,'e9b9a0',.767)
                flick('795 753 Q787 830 750 944',9.5,'fff5e9',.491)
                flick('295 697 Q336 558 480 525',19.74,'fffdfa',.798)
                flick('396 557 Q402 548 418 548',11.61,'fffefa',.623)
                flick('458 531 Q474 526 500 523',16.32,'fffefc',.436)
            flick('284 708 C303 583 473 489 571 522',14.24,'fffdfa',.64)
            flick('435 533 Q507 503 573 524',13.61,'fffdfa',.943)
            flick('787 717 Q805 834 757 926',5.92,'ffefde',.456)
            flick('290 753 Q302 906 333 955',4.07,'fff2e1',.814)
        with pen(3.41):porcelain(t)
        with pen(2.816):
            with X(543,1022,1.-.22*step(401,403,t),.91,pivot=(543,1022)):
                nose(t)
            with X(542,1086,1.-.066*step(402,404,t),.968,pivot=(542,1086)):
                lips(t)
                stroke('501 1075 Q511 1085 539 1086',.429,BLACK)
                stroke('552 1086 Q575 1084 585 1074',.436,BLACK)
                soft(532,1086,10,5,'fce4d3',.374)
                soft(559,1084,11,4,'f9e1cf',.248)
                soft(501,1076,8,5,'65291e',.39)
    with pen(3.837):
        if t>=404:
            a0,b0=curve(a),curve(b)
            a=a0[np.argmin(abs(a0[:,1]-838)):]
            b=b0[np.argmin(abs(b0[:,1]-837)):]
        line(a,[.789,1.04,.986,.958,1.012,.889,.748,.627,.741,.631,.7,.752,.726,.729,.721,.712,.753,.787,.762,.789,.755,.757,.766,.868],EDGE_INK)
        line(b,[.941,.922,.923,1.018,.915,.936,.971,.774,.62,.614,.637,.754,.789,.813,.822,.81,.708,.741,.818,.823,.864,.802,.821,.978],EDGE_INK)
        stroke('521 1165 Q544 1176 556 1169',.632,EDGE_INK,.957)
        stroke('304 900 L330 959',.372,EDGE_INK)
        stroke('774 915 L752 966',.383,EDGE_INK)
