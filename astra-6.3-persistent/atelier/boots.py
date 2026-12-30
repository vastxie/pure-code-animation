"""Slouch boots. The shoe last, heel, two collapsing creases, outer gauntlet,
turned edge, bow and the dangling ties all use separate local coordinates."""
from .ink import *

LC='c9a492'
LS='9c7669'
LINING='977466'
LICHT='f8d9c6'
RUBBER='826258'
EDGE='1d1115'

def last(yaw=0,pitch=.68,shine=0,sole=0,dark=0):
    # The welt rises at the bridge of the foot. These are the three extremes
    # of the projected last in the space of the ankle, before rigging.
    u=clamp(abs(yaw)/69.)
    h=step(.1,1,u)
    low=clamp(-pitch)
    c=dye(LC,'b58a79',dark)
    b=dye(LS,'946e62',dark)
    def morph(a,b,n=70):
        return blendcurve(a,b,u,n)
    def project_pitch(p):
        x,y,z=p.T
        # Heel and toe are at different depths. Orthographic pitch affects
        # the two in opposite directions in the low-angle turn.
        k=(max(.24,pitch)-.68)*np.clip((y+80)/205,0,1)
        reach= (1-u)*np.clip((y-60)*.94,0,198)+u*((x+30)*.45-31)
        return xyz(x+8*k,y+k*reach+np.clip((y+20)/230,0,1)*low*20,z)
    with X(s=1 if yaw>=0 else -1),warp(project_pitch):
        # Heel block appears behind the toe from the front.
        heel=morph('-85 114 Q-86 149 -84 176 Q-82 190 -69 191 L-21 185 -10 147',
                   '-87 116 L-77 193 Q-47 205 -1 214 L40 198 109 154')
        shape(heel,dye(RUBBER,'644337',.31),.94,EDGE)
        under=morph('-69 156 L-54 192 -23 178 -16 154','-10 173 L-2 214 57 190 105 163')
        shape(under,'573d35',.72,EDGE)
        base=morph('-81 199 C-95 252 -55 269 -9 286 C44 307 116 298 132 277 Q144 259 132 215',
                   '-87 125 Q-53 145 -5 157 C37 164 48 180 82 211 C117 241 250 246 285 230 Q303 222 297 201')
        bottom=morph('-81 199 C-96 258 -83 275 -10 304 C47 325 121 317 136 296 Q149 276 132 215',
                     '-87 125 Q-82 176 -77 193 Q-40 208 -1 214 L-2 179 C25 182 48 201 78 232 C108 264 264 269 298 247 Q311 238 297 201')
        welt=join(base,bottom[::-1])
        shape(welt,dye(RUBBER,'6b5047',dark),.96,EDGE)
        if low>.23 and u>.8:
            # visible sole when the camera is beneath the boots
            with clip(welt):
                field(blendcurve('-100 238 Q8 295 143 254 L200 362 -100 360','75 222 Q210 254 311 216 L321 330 52 310',u),'5a4139',low)
            if u>.87:
                q=curve('26 197 Q68 245 114 249 Q206 266 297 242 L280 270 120 273 0 247Z')
                shape(q,'614239',.61,EDGE)
        lback=morph('-77 -70 C-85 -6 -101 59 -86 115 C-71 149 -81 179 -81 199',
                    '-70 -80 C-73 -35 -106 67 -87 125')
        fore=morph('68 -80 C91 -16 95 99 101 148 Q117 158 111 174 Q130 198 132 215',
                   '71 -88 C115 -20 144 60 181 116 Q203 117 201 132 C267 164 296 164 297 201')
        toe=at(base,.50)
        mid=len(base)//2
        surfL=join(lback,base[:mid+1])
        surfR=join(fore,base[mid:][::-1])
        padded=join(lback,base,fore[::-1])
        field(padded,c)
        with clip(padded),solid(c,b,w=0,gain=.17,edge=0,bias=-.18):
            loft_edges(surfL,surfR,depth=.78,n=109,m=65)
        padded=join(lback,base,fore[::-1])
        with clip(padded):
            # Narrow cel reflected band under the toes, receding side shade.
            rim=morph('69 -55 C87 57 90 136 95 149 C101 162 100 166 107 182 Q145 247 94 270 Q36 289 -32 284 L-71 322 164 340 185 -38',
                      '337 -77 L282 172 C322 246 154 240 89 214 C63 201 37 181 14 167 Q-55 161 -86 128 L-109 299 330 290')
            field(rim,b,.64 if u>.16 else .76)
            if u>.28:
                also=morph('-108 -71 L-86 61 Q-86 140 -53 148 Q-78 62 -44 -64','-146 -101 L-122 109 Q-90 166 -44 148 Q-68 64 -45 -75')
                field(also,b,.31*h)
            if dark>.05:
                field(morph('-140 208 Q10 118 176 241 L171 -30 -140 -110','-191 176 Q58 115 338 244 L310 -296 -221 -160'),b,.49*dark)
            if shine>.14:
                field(morph('69 51 Q85 111 76 144 Q61 131 58 40Z','83 10 Q125 49 161 107 Q150 120 144 108Z'),'fff5ed',shine)
                field(strip(morph('54 174 Q69 191 74 218','198 155 Q226 173 260 180'),[.1,9,10,10,9,.1]),'fff2e8',shine)
        line(padded,.94,EDGE)
        line(base,.64,EDGE)
        stroke(morph('-49 184 Q16 134 96 166','115 172 Q151 135 196 130'),.53,SEPIA)
        stroke(morph('-9 151 Q30 130 75 146','115 149 Q143 125 181 116'),.48,SEPIA)
        if u>.13:
            line(morph('-83 43 Q-77 108 -77 148','-45 20 Q-22 54 -19 134'),[.02,.41,.58,.28,.03],SEPIA,u)
        if low>.14:
            stroke('12 -30 Q93 74 100 149',.45,SEPIA,low)

def rear_last(yaw,pitch,dark=.2):
    c=dye(LC,LS,dark)
    with X(s=1 if yaw>0 else -1):
        shape('M-77 -74 C-90 18 -114 119 -90 174 Q-62 239 62 243 Q208 257 233 227 Q244 214 230 199 C205 163 154 176 139 145 L73 -84Z',c,1.0)
        shape('M-95 146 Q-47 130 72 156 Q127 170 168 203 Q218 225 235 201 Q249 222 234 236 C186 265 105 239 61 232 L-83 210Z',RUBBER)
        shape('M-83 210 Q-22 185 67 225 Q53 244 -16 238 Q-71 234 -83 210','553c35',.72)
        stroke('-38 -15 Q-59 62 -28 141',.52)
        field('M-77 -47 Q-117 129 -67 141 Q-94 90 -57 16Z',LS)

def shaft(shift,twist=0,lean=0,angle=0,small=0,under=False,dark=0,phase=0):
    # Upper cylinder to soft fragmented folds, with a stitched seam down
    # the outer side. twist is the residual rotation of wet leather.
    c=dye(LC,'987567',dark)
    b=dye(LS,'79584d',dark)
    q=twist
    def leanfn(v):
        x,y,z=v.T
        t=np.clip((y-123)/504,0,1)
        return xyz(x+shift*(.71*t+.29*t*t*(3-2*t))+lean*(1-t)+
                   (16*q*np.sin(phase+(.025*y)))*(1-.3*t),
                   y+x*(angle*(1-t)*.31+np.sin((y-420)*.021+phase)*.19*q)+small*t,z)
    with warp(leanfn):
        # Left/right outlines have unshared knot heights so the folds
        # compress asymmetrically on the bent leg.
        left=curve('-134 108 C-126 215 -111 294 -97 349 C-103 386 -144 420 -119 455 Q-89 489 -93 510 C-102 552 -133 570 -120 595 L-101 626 Q-121 649 -92 683')
        right=curve('134 108 C119 222 104 313 89 374 C96 419 140 446 104 482 Q82 500 91 539 C106 565 135 594 101 626 Q117 657 85 682')
        bottom=curve('-92 683 C-25 610 44 611 85 682')
        if under:
            # Back of the shaft is taut, folds collect above the heel.
            left=curve('-133 124 Q-128 269 -96 349 C-88 395 -140 407 -112 449 Q-78 495 -91 521 Q-129 548 -109 599 Q-77 629 -94 674')
            right=curve('125 112 Q111 259 94 342 Q137 389 104 431 Q83 468 105 517 Q132 559 112 602 Q126 633 90 661')
            bottom=curve('-94 674 Q14 578 90 661')
        outline=join(left,bottom,right[::-1])
        field(outline,c)
        with clip(outline),solid(c,b,w=0,gain=.27,bias=-.17):
            loft_edges(left,right,depth=.98,n=125,m=65,bend=lambda v,t,a:v+xyz(0,-45*np.cos(a)*t**12,4*np.sin(2*a)))
        # Fill the lower scallop exactly along the hem.
        field(join(at(left,lin(43)*.35+.65),bottom,at(right,1-lin(43)*.35)),c)
        with clip(outline):
            field('M-137 199 L135 230 131 481 Q103 436 91 450 Q25 525 -63 436 Q-23 474 28 464 Q65 460 71 447 L85 350 Q18 331 -132 233Z',b,0 if under else .84)
            field('M-137 424 C-106 480 -52 483 -16 548 Q-20 571 -80 563 Q-18 563 -88 506 L-116 518Z',b,.88)
            field('M124 455 Q90 495 33 527 Q44 547 109 554 Q84 541 127 479Z',b,.9)
            field('M-122 583 C-53 643 -2 541 91 584 Q74 578 110 534 Q138 598 91 633 C78 544 -49 610 -111 643Z',b,.88)
            field('M-98 652 Q-42 632 3 617 Q87 590 101 649 L95 698 -88 699Z',b,.85)
            if under:
                field('M-127 245 C-67 230 85 69 138 165 L141 48 -180 17Z',b,.81)
                field('M139 167 L87 577 75 486 Q50 441 87 400 L93 181Z',b,.49)
                stroke('-102 182 Q-67 286 -91 416',.53,SEPIA)
            if not under:
                stroke('-70 434 Q8 520 91 438',.64,EDGE)
                line('-100 479 C-14 540 17 564 -76 564',[.14,.52,.57,.62,.46,.02],EDGE)
                line('107 481 C30 529 2 535 94 551',[.26,.54,.62,.46,.04],EDGE)
                stroke('-110 634 C-69 633 61 521 88 601',.86,EDGE)
                stroke('-36 632 C-8 610 52 585 86 624',.59,EDGE)
            else:
                field('M-104 518 Q-30 548 -76 448 L-57 484 Q-64 546 -104 557Z',b)
                stroke('-65 456 Q-46 500 -88 533',.56)
                stroke('90 510 Q31 514 -39 589',.53)
            seam=curve('-111 211 C-112 327 -91 384 -98 408 C-104 434 -113 444 -90 476 C-69 517 -111 559 -97 587 Q-73 614 -85 647')
            if under:seam=seam*(-.82,1)
            line(seam,[.07,.51,.35,.42,.11,.4,.45,.32,.08],SEPIA,.96)
            stitch(seam,18,7,.32,'4c332d')
        line(outline,[.82,.94,1.04,.9,.85,1,.95,1,.92],EDGE)
        stroke('-92 686 C-48 631 34 600 85 656',.45,EDGE)

def bow(x,y,flip=1,scale=1,angle=0,wind=0,behind=0,shade=0):
    col=dye(LC,LS,shade)
    with X(x,y,scale*flip,scale,angle):
        with X(a=wind):
            shape('-4 3 C-14 52 -69 124 -89 181 Q-74 182 -46 210 Q-35 137 4 5Z',col,.81)
            field('-4 6 Q-39 68 -49 101 L-19 73 3 8Z',LS,.76)
            stroke('-9 23 Q-34 84 -50 112',.31,SEPIA)
        shape('-5 -12 C-41 -5 -99 20 -112 47 Q-113 53 -100 66 Q-88 82 -76 99 Q-69 106 -60 99 Q-34 75 5 2Z',col,.9)
        field('M-105 51 Q-92 63 -21 1 Q-64 10 -105 51',LS,.97)
        stroke('-106 48 Q-94 60 -24 3',.72)
        stroke('-61 50 Q-35 8 -7 2',.68)
        shape('-4 -12 C-23 -21 -22 -37 -15 -44 Q-1 -53 2 -74 Q20 -39 16 -7Z',col,.61)
        field('M-18 -20 Q-2 -40 7 -35 L16 -9 -9 -7Z',LS,.77)
        shape('M-12 10 C-27 -10 -2 -32 13 -15 C20 -9 10 14 3 18 Q-5 18 -12 10Z',col,.94)
        field('-9 -8 Q-14 11 6 5 Q6 17 -5 14 Q-15 8 -9 -8Z',LS,.97)
        shape('M9 -8 C35 -15 100 17 84 43 Q75 67 17 7Z',col,.8)
        stroke('16 -5 Q64 16 77 30',.44)
        field('15 -3 Q45 1 62 16 Q45 8 31 11Z',LS)

def cuff(slope=.22,pitch=.72,bowside=-1,turn=1,wind=0,shine=.38,leg=None,wrinkle=0,dark=0,flair=0,knot=None):
    # A double-sided rolled lip on a truncated elliptical shell. The back
    # edge is drawn before the leg. The lip then occludes its lower end.
    u=lin(113)*pi-pi/2
    x=np.sin(u)
    z=np.cos(u)
    c=dye(LC,'997366',dark)
    sh=dye(LS,'71503d',dark)
    tilt=clamp(slope,-.55,.55)
    openY=max(0,pitch)*81
    low=max(-pitch,0)
    d=wrinkle
    def ring(front,inner=False):
        sx=149 if inner else 177
        zz=z*front;xx=x*sx
        y=tilt*xx+(openY*(.96 if inner else 1)+6)*zz*(1-.12*np.sin(2*u))
        if front<0:y-=zz*min(26,openY*.39)*(1 if inner else .28)
        y+=xx*zz*.077*np.cos(u)
        y+=.065*d*sx*(np.sin(4*u+.32)+np.cos(7*u)*zz)
        if front>0:y+=zz*(3.+4*np.sin(u*3))
        return xyz(xx,y,zz*sx*.82)
    topB=ring(-1);topF=ring(1)
    if pitch<0:
        topB[:,1]+=low*109*z;topF[:,1]-=low*95*z
    rb,rf=ring(-1,True),ring(1,True)
    hemcurve=61*max(pitch,0)-85*low
    hx=158*x
    hy=191+hemcurve*z+tilt*hx*.65+(21*turn+6)*z+21*np.sin(2.0*u+.6)*z+17*turn*np.sin(4*u+.42)*z
    if pitch>=0:hy+=9*(1-turn)*z
    if knot is not None and pitch>0:
        hy=176+hemcurve*1.39*z+tilt*hx*.83+4*np.cos(6*u)
    hf=xyz(hx,hy,121*z)
    hb=xyz(hx,188-(46+low*44)*z+tilt*hx*.65,-121*z)
    atx=161
    if pitch<=0:
        # Continuous double return on the low-angle silhouette.
        # The back-facing lip and its lining are placed behind the shaft.
        hy=186-68*low*z+tilt*hx*.64+5*np.sin(4*u)
        hf=xyz(hx,hy,139*z)
        topF[:,1]=tilt*topF[:,0]-(32+84*low)*z
    if turn<.25 and bowside!=0:
        with X(127*bowside,117+tilt*144*bowside,s=-bowside*.84,sy=.90,a=16*bowside):
            shape('-11 5 Q-37 82 -23 177 L-72 196 Q-55 111 -55 26Z',c,.88)
            shape('-15 2 C-43 5 -73 15 -76 39 Q-68 61 -48 82 Q-32 75 -4 41Z',c,.86)
            stroke('-25 9 Q-49 36 -71 41',.52)
    if pitch>0:
        # underside and top bevel
        shape(join(topB,topF[::-1]),c,.8,EDGE)
        shape(join(rb,rf[::-1]),dye(LINING,'775649',dark),.86,EDGE)
        stroke(rb,1.33,c,.95)
        line(topB,.99,EDGE)
    if leg is not None:leg()
    # Curved sides of gauntlet.
    def side(sg):
        j=0 if sg<0 else -1
        base=topF[j]; end=hf[j]
        cfg=[base,[sg*(171+flair*7),base[1]+37,0],
             [sg*(148+flair*4),base[1]*.45+end[1]*.55,0],
             [sg*(157+flair*19),end[1]-21,0],end]
        return spline(cfg,48,.28)
    L,R=side(-1),side(1)
    edgeT=rf if pitch>0 else topF
    if pitch>0:
        top=join(topF[:1],rf,topF[-1:])
    else:top=topF
    gauntlet=join(L,hf,R[::-1],top[::-1])
    # Coons patch between lip and hem. The edge curves are kept independent
    # of height to preserve the tension at the bow.
    v=lin(len(L))[:,None,None]
    f=lin(len(hf))[None,:,None]
    topgrid=topF.copy()
    if pitch>0: topgrid[:,1]-=25*z
    q=(1-v)*topgrid+v*hf
    q+=((1-f)*(L[:,None]-q[:,:1])+f*(R[:,None]-q[:,-1:]))
    q[:,:,2]+=np.sin(v[:,:,0]*2*pi)*9*z
    field(gauntlet,c)
    with clip(gauntlet):
        with solid(c,sh,w=0,gain=.21,bias=-.21):mesh(q)
        rt=tilt*164
        with X(0,rt):
            field('M179 4 C169 71 98 117 97 184 Q103 201 133 157 L139 218 173 222 211 78Z',sh,.85)
            stroke('166 62 Q141 105 117 161',.63)
            field('M169 67 Q145 122 136 129 Q164 99 169 67Z',sh)
        with X(s=-1):
            with X(0,-rt):
                field('M177 32 Q151 80 142 123 Q142 164 169 151 L184 91Z',sh,.86)
                stroke('164 51 Q145 100 143 127',.53)
        if knot is not None:
            if pitch<0:
                field('M170 -101 Q134 -56 136 -17 Q94 -37 86 -3 Q140 -4 169 50 L206 -83Z',sh,.8)
                stroke('142 -25 Q148 -12 156 16',.55,INK)
            elif pitch>.26:
                field('M-134 146 Q-47 197 -29 171 Q26 112 101 87 Q73 153 -39 194 C-72 201 -103 168 -134 146Z',sh,.71)
        if shine>.02:
            if pitch>=0:
                pts=rf[42:93]+(0,13,2)
            else:pts=topF[17:75]+(0,13,2)
            # tapered reflection of the studio strip
            field(strip(pts,[.2,5.1+shine*6,7+shine*7,6+shine*5,.15]),dye(LICHT,'fff7f1',shine),.56+.44*shine)
        stitch(hf[8:-6]+(0,-10,0),24,11,.32,'53342e')
        stroke(hf[8:41]+(0,-11,0),.33,SEPIA,.71)
    line(join(L,hf,R[::-1]),[.95,1,1,.86,.9,.92,.96],EDGE)
    if pitch>0:
        line(rf,[.51,.92,.92,.72,1,.79,.49],EDGE)
    else:line(topF,.97,EDGE)
    if turn>.06 and bowside!=0:
        bx=bowside*mix(164,144,min(turn,1))
        by=159+bx*tilt
        if knot is not None:bx,by=knot
        with X(bx,by,1,1):
            line('0 0 Q4 52 9 62',[.3,.59,.74],EDGE,turn)
            bow(0,0,flip=-bowside,scale=clamp(.52+turn*.5,.52,1.05)*(.84 if knot is not None else 1),angle=tilt*16,wind=wind,shade=dark)
            stroke('3 53 Q21 70 36 72',.37,SEPIA)

def boot(cx,cy,sx,ay,ax,sz,yaw,pitch=.74,slope=.2,bowside=-1,turn=1,wind=0,shine=.3,leg=None,twist=0,phase=0,cuffsize=1,under=False,dark=0,lean=0,footrot=0,spiral=None,fore=True,footpitch=None,crest=None,shoe=None,knot=None):
    # ankle in world x,y. Width and shaft length can vary independently.
    v=(ay-cy)/635; shift=(ax-cx)/sx
    with X(ax,ay,sz,sz,footrot):
        if shoe:shoe()
        elif abs(yaw)<115:last(yaw,pitch if footpitch is None else footpitch,shine=clamp((shine-.49)*2.1),dark=dark)
        else:rear_last(yaw,pitch,dark=dark)
    if pitch<=0:
        with X(cx,cy,sx*cuffsize,cuffsize*(.7*sx+.3*v)):
            a=lin(90)*pi-pi/2
            pts=xyz(158*np.sin(a),183+abs(pitch)*84*np.cos(a)+slope*102*np.sin(a),-117*np.cos(a))
            shape(join(pts,pts[::-1]*[1,.51,1]),LS,.97)
    with X(cx,cy,sx,v):
        if spiral:spiral(shift)
        else:shaft(shift,twist,lean,slope,0,under,dark,phase)
    with X(cx,cy,sx*cuffsize,cuffsize*(.7*sx+.3*v)):
        cuff(slope,pitch,bowside,turn,wind,shine,leg,twist,dark,twist,knot)
        if crest:crest()

from .paint import TAN,wet,drop,stream,flick
from .born import emerge as rise

def first(t):
    if t<10:return rise(min(t,6) if t<8 else 8)
    if t<16:
        from .puddleboot import wet_shoes
        return wet_shoes(t)
    from .runway import pairs
    return pairs(t)
