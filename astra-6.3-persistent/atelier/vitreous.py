"""Convex eye with a band of shadow from the upper lid, dark ring,
grey vitreous, reflected light cards and elliptical pupils. Separate
volumes share the brushwork on their rim. One local chart per eye.
"""
from .ink import *
from .paint import flick

BONE='1c1318'
DUST='6d5850'
SALT='fffaf5'
INKBLUE='1b1b24'

# The two edges of the white meet at the upper arc and turn up
# together at the tear duct. The iris is inset at the foot.
BAY='-71 763 C42 684 104 646 212 662 Q279 669 302 723 C324 803 318 899 269 959 Q248 996 217 999 C91 1020 -61 940 -71 763Z'
A='186 672 C126 674 75 757 75 835 C75 914 111 990 185 1001'
B='186 672 C257 674 291 750 294 837 C297 898 280 944 264 966 C248 991 225 1001 185 1001'
RING=join(A,curve(B)[::-1])
L='189 723 C131 721 83 783 83 837 C82 923 122 988 187 997'
R='189 723 C249 721 288 781 287 844 C292 921 262 987 213 995 Q198 998 187 997'
DISC=join(L,curve(R)[::-1])
REFLECTION='96 851 C129 773 227 753 281 842 Q289 877 276 925 C245 1031 120 1030 98 909 Q93 889 96 851Z'

def region(x0=-60,y0=520,x1=367,y1=1037,pad=22):
    a=project([[x0,y0],[x0,y1],[x1,y0],[x1,y1]])[:,:2]
    return (*np.min(a,axis=0)-pad,*np.max(a,axis=0)+pad)

def white(t=396,fringe=1):
    with clip(BAY):
        field(BAY,'f9f5f2')
        with solid('f9f5f2','ded6d3',w=0,bias=-.29,edge=0,gain=.157,light=(-.36,-.54)):
            ball(129,827,0,201,186,156,n=104,m=143)
        p='-65 858 C-17 757 79 716 159 704 Q232 690 305 757 Q331 779 340 791 L348 598 -129 610Z'
        field(p,'d8d0cf',.893)
        soft(81,780,96,102,'f8f1eb',.095)
        soft(278,926,74,113,'fffdfb',.639)
    if fringe>0:
        with opacity(fringe):
            for k,(x,y,u,v) in enumerate(((22,940,15,944),(39,958,30,965),(63,976,52,985),(90,992,82,998),(120,1001,113,1008))):
                line(bez((x,y),(.45*x+.55*u,(y+v)*.5-.47),(u,v)),[.316,.463,.392,.166],'61382f',.938)
            stroke('161 1006 Q173 1005 197 999',.558,'362023',.941)

def iris(t=396,right=False,drift=0,wet=0):
    box=region(61,632,320,1030)
    with clip(RING):
        field(RING,'352f31')
        with solid('393234','151017',w=0,gain=.619,edge=.037,gloss=.019,bias=-.34,light=(-.18,-.7)):
            loft_edges(A,B,1.07,n=169,m=151)
        # Fine concentric striations in the dark band, visible in grazing light.
        for i in range(29):
            d=2.14*i
            p=bez([78,791+d],[119,677+d+2.7*sin(7*i)],[223,639+d],[286,797+d])
            lo=.022+abs(.176*sin(1.157*i))
            hi=.414+.178*cos(i*3.18)
            if i%5==0:hi=min(.75,hi+.128)
            col,a=('ebccc3',.063) if i%3==0 else ('b0998a',.062) if i%3==1 else ('110d14',.242)
            flick(at(p,np.linspace(lo,hi,55)),1.3+1.44*(i%4==0),col,a)
            flick(at(p,np.linspace(.547+.143*cos(i*3.44),.973-.135*sin(i*.728)**2,49)),1.4+1.48*(i%5==0),col,a)
        for p,w,k in [('111 754 Q128 720 158 706',2.77,.156),('136 720 Q140 715 158 708',2.81,.176),
                      ('147 720 L171 708',2.08,.163),('104 761 Q127 732 148 724',2.26,.186),
                      ('216 702 Q241 714 264 740',2.34,.175),('219 713 Q249 727 266 753',2.32,.139),
                      ('231 729 L264 758',1.39,.169),('94 798 L85 827',3.96,.142)]:
            flick(p,w,'f4dbce',k)
        # The lower rim transmits pale light from below.
        soft(185,965,177,194,'d4d2d6',.758,.84)
        soft(254,842,56,114,'827d81',.216,1.44)
        soft(87,852,62,119,'827e82',.342,1.28)
        soft(224,736,67,68,'312d39',.128)
        soft(211,1004,85,64,'ece7de',.618,1.12)
        soft(190,961,45,111,'f7e0d5',.259)
        if t<=370:
            field(RING,'3c4b61',.845*step(371,366,t))
        if wet and t<=374:
            with defocus(1.731,box):
                if t==372:field(RING,'526782',.884)
                soft(183,863,206,186,'75869a',.533 if t==372 else .148)
                wetbot='109 958 Q136 988 173 992 Q259 997 288 887 L289 971 233 1018 138 1018Z'
                field(wetbot,'606d86',.854)
        with clip(DISC):
            field(DISC,'6c7e93')
            with solid('6f8199','394e69',w=0,bias=-.112,gain=.354,edge=0,gloss=.029,light=(-.18,-.64)):
                loft_edges(L,R,.97,167,107)
            soft(182,731,141,92,'28334e',.163)
            soft(191,773,111,46,'b4cde6',.104)
            soft(139,783,40,41,'414e62',.178)
            soft(231,783,38,47,'39475a',.169)
            soft(200,781,23,10,'c1d2e1',.199)
            flick('180 781 Q240 784 201 771',4.67,'c8d3e0',.137)
            # Large diffused white reflector.
            raised=keys(t,{362:124,364:128,366:79,368:32,370:3,372:0})
            with X(y=raised):
                with defocus(.368,box):
                    field(REFLECTION,'b4bbca',1.)
                soft(162,924,112,116,'cdd2db',.198)
                soft(122,849,57,71,'7f879f',.151)
                soft(248,847,54,64,'818b9e',.102)
            # A circle of warm bounce and two combs of speculars. The
            # stronger comb is outside the pupil on both sides.
            v=keys(t,{362:0,364:.06,366:.19,368:.49,370:.78,372:.947,374:.987,376:1})
            if v>0 and t>=366:
                with defocus(.898,box):
                    oval(197,(955 if not right else 954)+(2.75 if wet and t<=374 else 0)+43*(1-v),53.8*sqrt(v),2.21+45.1*v,'eadbce',a=.994)
                    soft(187,968,84,89,'ffefda',.074)
            if t>=374:
                k=.795 if wet and t==374 else step(372,376,t)
                with defocus(.798 if wet else 1.09,box):
                    for x,y,rx,ry,angle in [(138,891,5.84,15.36,48),(149,906,4.5,12.9,45),(158,914,4.6,12.4,43)]:
                        oval(x,y,rx*(.89 if wet and t<=374 else 1.),ry*(.77 if wet and t<=374 else 1.),'eddbd7',angle=angle,a=.869*k if wet else .72*k)
                    for x,y,rx,ry,angle in [(248,889,4.1,10.31,-53),(238,902,4.05,10.62,-57),(230,908,3.84,7.66,-52)]:
                        oval(x,y,rx,ry*(.83 if wet and t<=374 else 1.),'f3e0da',angle=angle,a=.793*k if wet else .636*k)
            if wet and t<=374:
                with defocus(.974,box):
                    field('180 1002 Q255 989 280 884 L296 891 234 1011 176 1017Z','5d6b80',.502)
                    field('84 897 Q113 987 180 993 Q261 999 284 915 L293 1021 121 1014Z','738096',.88)
            if t>=366:
                x=195.64 if not right else 190.67
                y=835.55
                v=keys(t,{366:.45,368:.75,370:.93,372:.975,374:1.})
                with X(x+drift,y+keys(t,{366:7,368:5,370:0})+(3.12 if wet and t<=374 else 0.),mix(.76,1.,v),v,a=-2.33 if not right else 1.38):
                    with solid('5c6777','333949',w=.512,edge=.09,ink='171a24',gain=.212,bias=-.43,light=(-.23,-.67)):
                        ball(0,0,0,22.16,51.3,15.1,n=83,m=68)
                    stroke('-18 27 Q-13 47 -3 50',.511,'16161c',.887)
                    soft(6,33,16,19,'9299ab',.106)
        edge_gain=keys(t,{370:.27,372:.08,374:.414,376:.867,378:1}) if wet else 1.
        line(L,[.71,.786,.68,.721,.675,.497,.41,.182],INKBLUE,edge_gain)
        line(R,[.618,.71,.629,.566,.66,.651,.471,.203],INKBLUE,edge_gain)
    line(A,[1.,1.14,1.14,1.11,.971,.958,.861,.754,.811,.868,.793,.706,.559,.318,.134],'160f16')
    line(B,[.946,1.145,1.217,1.129,.976,.953,.816,.827,.794,.704,.662,.73,.497,.247,.088],'180f15')
    flick('231 989 Q251 974 264 948',6.5,'f5dfd1',.369)
    with defocus(.912,box):
        flick('160 997 Q200 1009 232 993',9.42,'ffefe1',.653)
        flick('281 909 Q269 970 239 984',5.81,'e4e4e8',.379)
        flick('275 935 L283 937',4.12,'fffbef',.94)
        flick('133 980 Q147 994 175 1000',3.4,'fffbee',.366)

# Two lifted tufts on a heavy sable stroke. The liquid separates into
# three tips at the inner corner. Fine comb marks follow the stroke.
COVER='-77 700 Q-38 713 4 690 Q31 669 49 661 Q32 650 21 632 Q44 655 72 651 Q94 640 130 631 Q119 616 115 588 Q124 617 146 626 C218 621 280 655 324 717 L296 694 Q317 716 329 740'
BELOW='-77 700 Q-39 738 -48 805 C-13 753 66 669 163 671 C237 671 278 686 315 729 L307 713 Q320 730 329 740'
INLAY=join(COVER,curve(BELOW)[::-1])

def tuft(t=396,fraction=1.):
    with clip(INLAY):
        field(INLAY,'261c1d')
        with solid('362925','100e13',w=0,gain=.47,bias=.06,edge=0,light=(-.22,-.791)):
            loft_edges(COVER,BELOW,.69,n=251,m=78)
        soft(163,626,171,66,'090910',.404,1.26,8)
        soft(298,701,80,121,'cf917e',.602,1.19,28)
        soft(-31,734,66,109,'bf826f',.602,1.63,38)
        soft(154,648,73,14,'c1aa93',.087,2.18,-9)
        soft(184,670,92,14,'100e12',.397,1.36)
        # Parametrise the leading edges of the bristle fan separately.
        # Colour variations are longitudinal and broken, not a flat band.
        roof=spline([[-8,700],[33,672],[67,655],[101,640],[147,630],[189,628],[234,641],[275,664],[315,710]],n=211,ten=.021)
        base=spline([[-8,758],[27,727],[70,694],[109,682],[156,670],[196,671],[237,679],[278,695],[315,727]],n=211,ten=.046)
        rng=np.random.default_rng(7093)
        a=lin(len(roof))
        for i in range(46):
            u=(i+rng.uniform(-.8,.8))/46.
            p=mix(roof,base,u)+xy(np.sin(a*7.14+i*.74)*2.16,np.sin(a*8.5+i*12.5)*1.42)
            sheen=i%4==0 or i%6==0
            color='c99f8c' if sheen else '09090d'
            for j,(start,finish) in enumerate([(-.049,.31),(.235,.72),(.619,.94)]):
                s=start+rng.uniform(-.052,.147)
                e=finish+rng.uniform(-.109,.053)
                if e<=s+.034:continue
                alpha=rng.uniform(.117,.326) if sheen else rng.uniform(.196,.417)
                if j==1 and not sheen:alpha*=.774
                p1=at(p,np.linspace(s,e,51))
                flick(p1,rng.uniform(.926,2.944),color,alpha*fraction)
        for p,w,bright in [
            ('73 670 Q117 643 188 645',10.41,.229),('83 670 Q126 648 192 651',2.81,.223),
            ('65 663 Q101 641 151 636',2.64,.228),('117 658 Q133 649 186 648',3.26,.182),
            ('96 647 Q112 642 132 640',2.17,.213),('94 674 Q140 651 170 655',1.87,.281),
            ('187 643 Q239 643 272 681',1.97,.236),('204 647 L254 667',2.24,.188),
            ('103 673 L154 659',2.46,.069),('148 631 L168 635',1.84,.176),('92 667 L119 658',2.57,.264),
            ('-8 731 L41 688',2.63,.281),('1 710 L47 678',2.76,.292),('29 699 L51 682',2.24,.378),
            ('117 605 Q125 619 144 626',4.13,.214),('123 615 L136 632',2.43,.182),
            ('32 644 Q44 653 64 655',2.27,.31),('43 652 L54 658',2.1,.291)]:
            flick(p,w,'e2c8b6',bright*fraction)
        field('65 657 Q119 628 162 638 Q114 648 91 661 Q143 646 168 647 Q112 655 101 667 Q136 651 181 655 Q164 651 112 670 Q58 688 45 714 L29 698Z','261a19',.133)
        flick('165 628 Q220 631 268 661',2.54,'090710',.592)
        flick('153 667 Q221 665 293 712',3.48,'130e12',.781)
        flick('252 678 Q277 687 305 714',1.87,'190c10',.876)
        flick('207 656 L267 681',1.96,'241a1c',.849)
        soft(46,682,70,55,'160f14',.308,1.361,-27)
        soft(294,696,90,75,'956b61',.914,1.347,29)
        flick('233 659 Q273 668 323 729',22,'a97464',.277)
        for i in range(8):
            a=i/8.
            p=bez([181+14*a,635+23*a],[256+9*a,637+33*a],[277-19*a,677+11*a])
            flick(p,1.63+.77*(i%2),'161015',.641)
        for i in range(7):
            q=bez([-11,710+4.7*i],[22+5*sin(4*i),678+4.34*i],[55+9*cos(i*3),671+2.37*i])
            flick(at(q,np.linspace(.01+.33*rng.random(),.885+.1*rng.random(),34)),1.94 if i%2 else 1.93,
                  'c08c7b' if i%2 else '120a0e',.317 if i%2 else .601)
        flick('0 735 L34 704',2.06,'cfa899',.273)
        flick('20 702 L48 683',1.61,'d3b7a6',.246)
        flick('48 694 L69 678',1.73,'ceac9b',.214)
        flick('77 666 Q123 637 175 646',5.42,'e8d6cb',.055)
        flick('122 644 Q159 639 185 644',3.73,'0c070e',.519)
        flick('119 652 Q141 646 190 647',2.35,'ebe0d3',.149)
        flick('93 664 Q124 655 145 649',2.03,'1b0c10',.493)
        flick('166 644 Q204 642 230 663',3.57,'fbebda',.199)
        flick('198 640 L256 659',2.94,'e9d8cc',.129)
        flick('200 661 Q237 664 249 678',2.43,'f4dfc9',.231)
        flick('49 657 Q107 630 156 645',7.83,'170f12',.344)
        flick('91 680 Q102 664 144 656',7.84,'1b1214',.322)
        flick('102 667 Q129 653 168 653',2.21,'d9cbbe',.274)
        flick('228 657 Q270 676 280 686',1.98,'3b1813',.921)
        flick('266 687 L316 731',1.94,'271515',.559)
    line(COVER,[.59,.621,.764,.748,.521,.224,.607,.631,.375,.286,.618,.632,.611,.588,.413,.299,.185],'150d10')
    line(BELOW,[.427,.616,.839,.979,.877,.792,.936,.859,.89,.713,.599,.549,.471,.37,.29],'120c10')
    line('145 627 Q237 619 326 690',[.152,.617,.635,.574,.526,.544,.217],'1b1114')
    stroke('221 635 Q289 658 325 719',.321,'211214')
    stroke('280 689 Q305 701 329 740',.287,'2c1311',.71)
    stroke('145 650 Q154 646 184 645',.296,'9c7b6d',.462)
    stroke('-43 718 Q-4 695 19 678',.76,'100c12')
    stroke('-18 688 Q15 660 55 633',.38,'a88272',.243)
    stroke('-21 705 Q22 675 45 665',.47,'352120')

def crease(t=396):
    shade='139 597 C189 581 277 568 310 592 C326 611 331 637 314 628 Q242 565 139 597Z'
    with defocus(1.63,region(61,534,354,638)):
        field(shade,'e6b7a4',.588)
        flick('203 585 Q243 576 300 599',7.25,'f7d4c4',.462)
    line('85 613 C150 583 225 564 315 628',[.124,.358,.424,.449,.397,.387,.526,.397,.146],BONE)
    line('198 587 Q253 585 299 601',[.164,.475,.427,.39,.148],'653328',.976)

def brow():
    arch='-21 441 C88 363 239 306 305 356'
    lower='-21 441 C73 367 235 338 305 356'
    with solid('e8d3b7','d7b59d',w=0,edge=0,gain=.321,bias=-.21):
        loft_edges(arch,lower,.828,143,59)
    line(arch,[.309,.417,.462,.501,.512,.446,.396,.413,.298],'382525')
    line(lower,[.296,.432,.467,.448,.474,.431,.44,.38,.311],'322123')
    flick('50 398 Q183 338 233 346',3.68,'ffecd3',.326)
    flick('114 371 Q207 337 272 349',2.36,'ac7764',.113)

def rose(right,shade=1.,cross=1.):
    with opacity(shade):
        soft(107,1092,322,237,'f7ab95',.238,2.268)
        soft(125,1091,237,162,'ea958a',.121,1.93)
        soft(140,1082,184,134,'f59686',.08,1.78)
    pattern=[(92,1078,-28,47),(119,1065,-30,71),(143,1068,-29,68),(167,1060,-29,81),(192,1074,-17,56),(214,1091,-8,28)]
    if right:pattern=[(95,1086,1,37),(118,1072,9,61),(143,1067,11,66),(171,1066,17,76),(195,1067,20,62),(218,1079,17,41)]
    for x,y,u,v in pattern:
        line(bez([x,y],[x+.47*u,y+.45*v],[x+u,y+v]),[.162,.361,.381,.344,.157],'b77261',cross*(.224 if right else .301))

def painted(t,right):
    white(t)
    iris(t,right)
    tuft(t)
    crease(t)

def dawn(t,right):
    """The last few millimetres of camera travel. The forelock of
    eyelashes is still thin in two places as the softbox passes."""
    from .caustic import focus
    k=1. if t==372 else .648 if t==374 else .279
    def settling(p):
        x,y,z=p.T
        u=np.clip((735.-y)/46.,0.,1.)
        # Camera parallax: the eyelid moves first, then the sclera.
        guide=4.22+2.36*np.exp(-((x-72.)/83.)**2)
        h=np.clip((y-624.)/41.,0.,1.)
        return xyz(x-1.39*k,y+u*k*(2.+(guide-2.)*h),z)
    with warp(settling):
        white(t,.787 if t<=374 else .904)
    def follow(p):
        x,y,z=p.T
        return xyz(x+1.16*k*(.8-.93*np.clip((x-90)/230.,0.,1.)),y+3.88*k*(1-np.clip((y-675.)/186.,0.,1.)),z)
    with warp(follow):
        iris(t,right,wet=1)
        focus(t,right)
    # Inner ridge is flat and glossy before it takes in the atmosphere.
    edge=.7 if t==372 else .529 if t==374 else .154
    with warp(settling):
        tuft(t,.716 if t==372 else .867 if t==374 else 1)
        with clip(INLAY):
            soft(147,651,172,78,'65534a',.353*edge)
            soft(245,680,147,86,'edc5b1',.176*edge)
            flick('105 660 Q146 640 185 645',8.94,'b19b8c',.257*edge)
            if t<=374:
                field('23 636 Q49 652 80 644 L49 660 Q35 654 23 636Z','fae6db',.918 if t==372 else .497)
                field('116 592 Q129 629 158 627 Q238 618 321 704 Q228 613 140 635 Q131 634 116 592Z','fae6db',.935 if t==372 else .673)
                flick('236 648 Q253 656 273 682',3.6,'e8c0b3',.791)
                flick('317 721 Q298 697 289 697',3.93,'ffd6c2',.631)
        if t<=374:
            line('115 591 Q126 625 152 625 Q243 620 321 706',[.151,.593,.636,.617,.508,.639,.596,.472,.547,.606,.607,.633,.574,.347,.316],BONE)
            stroke('128 616 Q132 632 143 634',.447,BONE)
            stroke('19 633 Q40 661 70 654',.632,BONE)
            stroke('19 633 L21 641',.824,BONE)
            stroke('267 699 L278 710',.478,BONE)
            flick('109 672 Q154 667 194 674',1.99,'080910',.88)
    with X(y=5.84*k),pen(4.376):
        crease(t)
        if t<=374:
            line('86 615 Q156 579 235 588',[.111,.341,.443,.447,.307,.092],BONE)
            with defocus(2.72,region(183,529,360,696)):
                field('130 598 Q268 555 313 596 Q336 626 327 633 Q278 590 234 585 Q205 578 130 598Z','efc7b6',.593)
                flick('255 570 Q310 573 328 615',11.67,'fffdfb',.88)
    if t<=374:
        if right:
            stroke('28 949 Q69 990 135 1005',.437,'4e3430',.862)
            stroke('261 979 L263 983',.557,BONE)
            if t==372:
                stroke('228 991 Q259 989 278 955',.611,BONE)
                stroke('104 1003 L136 1006',.619,BONE)
                flick('151 1010 Q190 1018 238 1007',7.33,'fffbf5',.863)
        else:
            line('16 940 Q68 994 146 1008',[.027,.351,.385,.292,.341,.327,.172,.119],DUST,.81 if t==372 else .53)
            if t==372:
                stroke('271 989 Q290 971 297 948',.517,BONE)
                stroke('313 738 L317 763',.488,BONE)
            if t==374:
                soft(81,1004,106,69,'fffefa',.538,1.278)
                with defocus(3.02,region(183,945,354,1087)):
                    flick('223 1023 Q280 1003 300 978',12.87,'fffdfa',.854)
        soft(178,681,122,97,'fffaf5',.128 if t==372 else .074)
        soft(238,717,87,95,'fffcf9',.115 if t==372 else .061)
        if t==372:
            soft(212,769,87,53,'faf8f6',.199)
            with clip(RING):
                soft(135,743,70,49,'e7ddc9',.162)
            line('118 597 Q130 625 147 627 Q260 625 321 711',[.14,.446,.555,.591,.537,.527,.603,.388,.056],BONE,.819)
        line('119 595 L132 628',[.057,.532,.748,.433,.061],BONE,.79)
        stroke('37 648 L62 654',.61,BONE,.831)
