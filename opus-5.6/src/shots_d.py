from timing import PENK
import os
from common import *; from parts_coat import *; from parts_girl import *; from cloth12 import coat12
from hair_burst import *; from fig13 import settled
def lk(f,*k):
    """smooth key interpolation of vectors"""
    t=np.array([x[0] for x in k],float); V=np.array([np.ravel(x[1]) for x in k],float); return np.array([float(key(f,*[(a,b) for a,b in zip(t,V[:,j])])) for j in range(V.shape[1])]).reshape(np.shape(k[0][1]))
def shot9(f):
    if f>=300: f=302      # the last frames of the shot stand still
    from s9 import body9,LW9,shadow9,bg9; from stage import Stage; from timing import nudge
    G=Geo(); cam=fit((0,0,1.),0,0,1.7,3400,300,533.3); h=max(f-(f%2),258); s=Stage(G,cam,LW9(f)); s.off=nudge(h); body9(s,h)
    P=params(bg9(f),L=(-.42,.48,.77),shadows=shadow9(f))
    if h==270: from mats import M; P[3,M['blouse_t'],0]=0.      # the flying paint carries only its typed ink
    return G,cam,P,dict(sh_center=(0,0,1.),sh_rad=.6,lw=3.6,shadows=False)

def ell_arc(cx,cy,rx,ry,a0,a1,rot=0.,n=9):
    a=np.radians(np.linspace(a0,a1,n)); c,s=math.cos(math.radians(rot)),math.sin(math.radians(rot)); x=rx*np.cos(a); y=ry*np.sin(a); return np.c_[cx+x*c-y*s,cy+x*s+y*c]
def s9_trail(G,cam,f,dn,df):
    S=lambda pts,w,d,wp=(.1,.7,1.,.9,.6,.08),mat='goo_skin': ribbon(G,cam,pts,w,d,mat=mat,sc=1.,hl=False,wp=list(wp))
    e=f-(f%2)
    if e==270: S([(400,728),(440,705),(478,690),(520,668)],16,dn); S([(300,722),(380,710),(450,700)],8,dn); S([(100,706),(160,700),(200,702)],14,dn); S([(0,712),(50,714),(98,710)],16,dn); S([(-8,690),(12,686)],5,dn)
    elif e==272: 
        S([(566,448),(590,470),(592,495),(576,528)],17,dn); S([(585,530),(572,560),(540,590),(480,625),(424,650)],20,dn); S([(412,672),(370,690),(330,696),(290,698)],16,dn); S([(270,682),(230,688),(195,692)],9,dn); S([(154,710),(100,712),(60,706)],15,dn); drop(G,cam,(34),681,44,684,5,dn,mat='goo_skin',oval=True); S([(552,575),(546,590),(540,606)],5,dn)
    elif e==274:
        for a0,a1,w in ((200,250,12),(255,300,16),(305,345,10),(350,385,14),(20,70,16),(80,120,9)): S(ell_arc(300,470,270,115,a0,a1,8),w,dn if (a0%360)<180 else df+.5)
    elif e==276:
        for a0,a1,w in ((196,206,5),(212,236,7),(240,262,9),(268,292,6),(296,318,10),(322,350,13),(355,372,10),(378,398,8)): S(ell_arc(320,470,275,140,a0,a1,12),w,df+.5 if 180<(a0%360) else dn)
        S([(180,372),(250,368),(310,378)],10,dn); S([(200,384),(260,380)],5,dn)
    elif e==278:
        for a0,a1,w in ((180,196,5),(205,225,8),(232,256,9),(262,290,7),(296,312,9),(316,334,11),(340,352,6),(100,130,8),(140,170,10)): S(ell_arc(300,430,268,118,a0,a1,8),w,df+.5 if 180<(a0%360) else dn)
    elif e in (280,282):
        for a0,a1,w in ((206,222,9),(226,240,6),(246,262,8),(265,268,3),(274,288,7),(292,306,9),(314,330,10),(336,342,5),(350,356,4)): S(ell_arc(286,400,258,118,a0,a1,3),w,df+.5)
        S([(140,545),(100,540),(56,500),(34,440)],11,dn); S([(150,556),(110,556),(76,530)],6,dn); S([(500,530),(520,500),(520,460),(508,430)],10,dn); S([(596,420),(596,440),(590,460)],4,dn)
    elif e in (284,286):
        for a0,a1,w in ((186,196,6),(204,214,4),(246,256,3),(266,274,3),(296,300,3),(318,322,3),(336,342,5),(350,358,5),(6,12,4),(20,24,4),(150,156,4),(166,172,4)): S(ell_arc(286,430,240,125,a0,a1,3),w,df+.5 if 180<a0 else dn)
        S([(140,585),(200,600),(260,608)],7,dn); S([(290,600),(360,596),(440,590)],9,dn)
    elif e in (288,290):
        S([(440,475),(446,500),(436,540),(420,560)],9,dn); S([(250,620),(300,618),(360,606)],4,dn)
        for q in ((56,490,64,506,4),(100,320,101,322,3),(500,470,502,480,4),(130,605,146,606,3)): drop(G,cam,*q,dn,mat='goo_skin',oval=True)
    elif e in (292,294):
        for q in ((438,470,440,482,5),(436,496,433,508,5)): drop(G,cam,*q,dn,mat='goo_skin',oval=True)
# ============================================================ SHOT 10 : neck and head swirl into place (f305-352)
ARMD=dict(eR=np.array([-.165,.01,1.03]),wR=np.array([-.20,-.06,.86]),eL=np.array([.165,.01,1.03]),wL=np.array([.20,-.06,.86]))
CROSS=dict(eR=np.array([-.150,-.085,1.020]),wR=np.array([.080,-.205,1.052]),eL=np.array([.170,-.02,1.0]),wL=np.array([.060,-.178,.918]))
def swirl_disp(a,k,m,ph,mask):
    return lambda th,h:a*mask(th,h)*(np.abs(np.sin(k*th*.5+m*h+ph))**.8-.45+.35*np.sin(3*th+5*h+ph))
def shot10(f):
    from timing import hold
    if f>=335: f=hold(f)
    """neck and head; stills typed in s10.py / s10h.py, the camera only slides"""
    from s10 import pan; from s10h import HEAD10; from stage import Stage
    G=Geo(); kk=lambda *a:float(key(f,*a)); cam=fit((0,0,1.),0,0,1.7,3400,300+{309:-1.5,313:-1.5,314:0.,315:0.}.get(f,0)/K,533.3+(pan(f)-1047)/2)
    h=f if f in HEAD10 else (342 if 342<=f<345 else 345 if f>=345 else max(f-(f%2),305))
    from timing import nudge; s=Stage(G,cam); s.off=nudge(h); s.vo=np.array([0,0.]); s.aw=dict(W=.74,C=.62,N=.7,K=.8); s.ik=dict(W=(.085,.06,.055))
    if h<310:
        from s10a import bust306; s.sw=4.6*PENK[0]; s.lk=.85; bust306(s,h)
    elif h<316:
        from s10b import bust10,collar10; from s10g import GOO; s.sw=4.6*PENK[0]; s.lk=.85; bust10(s,h); GOO[h](s); collar10(s,h)
    elif h==316:
        from s10c import stillD; from s10g import GOO; s.sw=4.6*PENK[0]; s.lk=.85; stillD(s,h,GOO[h])
    elif 322<=h<336:
        from s10e import bodyE,collarE; from s10f import HEADF; s.sw=4.6*PENK[0]; s.lk=.85; bodyE(s,h); HEADF[h](s); collarE(s,h)
    else:
        from s10i import stillF; from s10g import GOO; from s10f import HEADF; s.sw=4.6*PENK[0]; s.lk=.85; stillF(s,h,GOO.get(h) or HEADF[h])
    par=params(dict(y=kk((305,1300),(308,2050),(345,2150)),up=700,dn=300,wob=200,seed=10.,k=.55),L=(-.42,.46,.78))
    from mats import M; par[4,M['blouse_t'],:3]=(.035,.027,.027)      # the frills are drawn in full black
    return G,cam,par,dict(sh_center=(0,0,1.),sh_rad=.6,lw=4.2)
def hswirl(G,H,d,f,n,ear=True):
    """ink valleys and shines that follow the swirl on the skull"""
    rs=np.random.RandomState(int(f)//2)
    for i in range(n):
        th0=rs.uniform(-pi,pi); h0=rs.uniform(.45 if ear else .15,.92); l=rs.uniform(.5,1.1); a=np.linspace(0,1,24); th=th0+l*a; h=np.clip(h0+.10*a*l-.03*np.sin(a*pi),.05,.985); P=head_pts(th,h); 
        if ear and abs((th0+pi)%(2*pi)-pi)<.9 and h0<.75: continue
        P=P+nrm(P-np.array([0,0,.13]))*(d(th,h)+.0012)[:,None]; G.stroke(H(P),2.1 if i%3 else 6.5,(.62,.38,.31) if i%3 else (1,1,1),taper=(.4,.5),bias=.010)
# ============================================================ SHOT 11 : the face is engraved, painted and lit (f353-400)
def shot11(f):
    if f>=365: from timing import hold; f=hold(f)      # the zoom has come to rest: held frames stand still
    from s11 import face11,Z_,D_,CX,CY; from s11s import glow11; from timing import hold,nudge; from stage import Stage
    G=Geo(); r=Z_(f)/Z_(hold(f)); cam=fit((0,0,1.),0,0,1.7,3400*r,CX/2+r*(300-CX/2),CY/2+r*(533.3-CY/2)+(D_(f)-D_(hold(f)))*.9/K); s=Stage(G,cam); s.vo=np.array([0,0.]); s.off=nudge({377:376,381:380}.get(hold(f),hold(f))); face11(s,f)      # the zoom glides on between two drawings
    par=params(dict(y=2050,up=900,dn=300,wob=200,seed=11.,k=.95),L=(-.30,.52,.80),glow=glow11(f))
    return G,cam,par,dict(sh_center=(0,0,1.),sh_rad=.6,lw=4.2)
# ============================================================ SHOT 12 : hair (f401-436)
# head pose per key drawing, solved from facial landmarks: yaw pitch roll x y | nose dx, z-stretch, mouth dx, nose dz, mouth dz
POSE12={401:(0,0,0,301.5,660,0,1.02,.001,.001,.001),402:(0,0,0,301.5,749.5,0,1.02,.001,.001,.001),403:(0,0,0,301.5,801,0,1.02,.001,.001,.001),404:(-0.3,-0.7,0.0,301.3,839.8,0.0006,1.023,0.0012,0.0008,0.0014),405:(0,0,0,301.5,870,0,1.02,.001,.001,.001),406:(-0.1,-0.8,-0.2,301.6,894.7,0.0007,1.013,0.0009,0.0007,0.0012),407:(-3,-2,0,304,911,0,1.03,.001,.002,.002),
    408:(-6.9,-4.2,1.1,306.1,921.3,-0.0034,1.068,0.0027,0.0065,0.0046),410:(-9,-11.7,2.4,290.6,950.3,-0.0133,1.151,-0.0010,0.0106,0.0082),412:(-13.8,-13.8,1.1,293.4,955.1,-0.0160,1.174,-0.0008,0.0117,0.0091),414:(-16.7,-8.8,-2.6,289.6,949.7,-0.0228,1.101,0.0003,0.0070,0.0042),416:(-8.9,1.2,-4.1,294.0,910.5,-0.0160,0.963,-0.0006,0.0003,0.0010),
    418:(1.9,9.5,-0.1,315.1,845.9,0.0038,0.816,0.0001,-0.0007,-0.0004),420:(8.6,3.4,1.3,327.7,801.3,0.0176,0.941,0.0014,0.0017,0.0021),422:(17,-6.,3.9,313,790.5,0.0200,1.035,-0.0005,0.0052,0.0033),424:(17,-9,4.3,317,792.5,.0207,1.06,0,.0060,.0033),428:(17.2,-10.,4.6,316.5,792,.021,1.07,.0,.007,.0036),436:(17.3,-10.7,5.1,316.1,793.4,0.0208,1.083,0.0002,0.0079,0.0038)}
NOHAIR=bool(os.environ.get('NOHAIR'))
PEN12={416:(.85,.80),420:(.80,.78),422:(.68,.70),424:(.58,.66),426:(.70,.74),428:(.62,.70),430:(.76,.80),432:(.80,.85),434:(.80,.85),436:(.80,.85)}      # pen width of hair outlines and strands per still, matched to the reference
def shot12_end(f):
    """last drawings of the shot, typed in fig436.py; sheet coordinates are screen coordinates"""
    from fig436 import figure436,INK12; from figs12 import FIG; from timing import PAN; from stage import Stage; from shots_c import typed_cam
    G=Geo(); cam=typed_cam(f); s=Stage(G,cam,3.45); s.vo=np.array([0,0.]); s.ink=INK12; hw,s.lk=PEN12.get(f-f%2,(1.,.85)); s.aw={'H':hw}; dy=PAN.get(f,(0,0))[1]
    if dy<-6: s.wqs=lambda Q,d=np.array(PAN[f])/.9:Q+d; s.wq=lambda Q,d=np.array(PAN[f])/.9:Q+d+np.stack([0*Q[...,1],np.maximum(0,Q[...,1]-2080)*(12-dy/.9)/60],-1)      # the framing glides up: the lowest part of the body runs on below the edge
    e=f if f in FIG else f-f%2; from timing import nudge; s.off=nudge(e); FIG[e](s) if e in FIG else figure436(s,e)
    par=params(dict(y=2300,up=700,dn=400,wob=200,seed=12.,k=.5),L=(-.08,.27,.96),ink=INK12)
    return G,cam,par,dict(sh_center=(0,0,1.),sh_rad=.6,lw=4.2,shadows=False)
END12=int(os.environ.get('END12','401'))
def shot12(f):
    if f>=END12: return shot12_end(f)
    G=Geo(); kk=lambda *a:float(key(f,*a)); I_=lambda xs,ys:float(np.interp(f,xs,ys)); PK=np.array([(k,)+v for k,v in POSE12.items()]); yw,pt,rl,bx,by,ndx,sq,mdx,ndz,mdz=[I_(PK[:,0],PK[:,i]) for i in range(1,11)]; far=1.01*(1-.26*abs(yw)/17); nea=1.01*(1-.10*abs(yw)/17)
    bt=I_([418,420,422,424,428,436],[0,5,12,15,18,20])                     # the whole figure turns with the head
    pu=kk((401,2523),(436,2556)); ox=I_([401,404,410,412,414,416,418,420,422,424,436],[301.5,302,312,314,317,320,314,306,300,296,291]); oy=I_([401,402,403,404,405,406,407,408,409,410,411,412,413,414,415,416,417,418,419,420,421,422,423,424,428,436],[646,736,787,825,855,879,896,908,917,924,928,930,930,927,913,893,864,838,816,796,789,771,768.5,763,758,759])
    cam=fit((0,0,1.302),-bt,1.,2.0,pu,ox,oy); d=1.75; e=f if f<=410 else f-(f%2); hp=np.array([0,0,1.302])+cam.r*(bx-ox)*K/pu-np.array([0,0,1.])*(by-oy)*K/pu
    fc=dict(detail=1,open_=0. if e==418 else 1.,k=1.12,smile=1.,brow=1.,look=(-.36*yw/33.,0),slant=1. if yw<8 else -1.,browb=None if f<422 else .03,**{**FACE_B,'ndx':ndx,'mdx':mdx,'ndz':ndz,'mdz':mdz,'kx':(nea,far) if yw>0 else (far,nea)})
    X,H=girl(G,dict(low=False,head=True,face=fc,hyaw=yw-bt,hpit=pt,hroll=rl,hsc=(.97,1.,1.025*sq),hpos=hp,hair=None,collar=False,sleeves=False,back_z=1.15,slip=.10,nkr=1.04,shw=I_([401,412],[.100,.088]),**ARMD))
    cq=float(cam.project(np.array([[0,0,1.18]]))[0,2]); coat12(G,cam,f,cq,ss(5,14,bt))
    if f>=403 and not NOHAIR: burst(G,cam,f,float(cam.project(H(np.array([[0,0,.13]])))[0,2]))
    dl={406:[(300,425,301,428,5)],408:[(290,400,291,404,5),(330,330,332,334,5),(360,430,361,431,4)],410:[(265,82,268,100,12),(280,120,281,121,6),(230,265,235,285,9),(245,325,246,326,6),(275,360,276,361,6),(350,455,351,456,7),(225,395,226,398,5)],412:[(230,190,232,200,8),(250,130,252,136,6),(345,250,346,255,6),(130,320,132,330,7),(340,440,341,442,5)],414:[(360,110,362,118,8),(160,180,164,196,7),(500,240,502,246,6)],416:[(225,30,228,40,10),(410,260,412,266,8),(540,180,543,186,7)],
        418:[(80,170,84,176,6),(520,200,530,190,8),(550,230,551,231,5),(140,120,141,124,6)],420:[(490,110,492,114,8),(560,240,562,250,7),(420,70,424,60,6),(540,320,541,321,5),(300,60,302,66,6)],422:[(155,15,150,130,14),(420,10,445,90,13),(430,120,426,160,9),(395,175,410,210,6),(170,170,180,200,5)],424:[(150,40,152,80,5),(180,0,220,-8,6),(410,-5,440,20,8),(480,120,481,122,4)],426:[(590,270,596,300,8),(540,280,541,281,4)]}
    for q in dl.get(e,[]): drop(G,cam,*q,d,mat='goo_hair',oval=True)
    par=params(dict(y=kk((401,1500),(406,1900),(436,2300)),up=700,dn=400,wob=200,seed=12.,k=.5),L=(-.08,.27,.96))
    return G,cam,par,dict(sh_center=(0,0,1.30),sh_rad=.55,lw=3.8)
# ============================================================ SHOT 13 : final spin, the coat slides off (f437-496)
_T13=np.cumsum([0,12,14.7,19.8,23.5,21,21.4,20.6,21.4,21.5,21.6,18.6,17.8,17.4,16.6,16.3,15.8,15.3,14.7,14.1,13.5,11.8,10.1,8.9,7.9,7.4,6.9,6.1,5.5,5.1,4.5,3.8,3.5,2.9,2.4,2.1,1.8,1.4,.8,.6,.1])     # px per frame from f437 on
def s13_y(f):
    A=np.array([(437,796),(439,768),(440,743),(442,676),(444,643),(446,605),(448,561),(450,519),(452,480),(454,445),(456,415),(458,392),(462,358),(466,334),(470,328),(474,322),(477,320),(496,320)],float); t=np.arange(437,497); g=796-1.045*np.interp(t,437+np.arange(len(_T13)),_T13); r=np.interp(t,A[:,0],A[:,1])-g; w=np.exp(-.5*(np.arange(-8,9)/3.)**2); w/=w.sum(); r=np.convolve(np.pad(r,8,'edge'),w,'valid'); return float(np.interp(f,t,g+r))
SX13=([437,440,442,444,446,448,450,454,458,462,466,470,496],[335,350,358,346,308,312,290,290,303,316,309,304,298])
def s13_cam(f):
    from timing import hold,PAN
    I_=lambda xs,ys,g=f:float(np.interp(g,xs,ys)); kk=lambda *a:float(key(f,*a))
    yaw=I_([437,439,440,442,444,446,448,450,452,454,456,458,464,496],[-42,-66,-80,-124,-172,-214,-262,-314,-336,-354,-366,-376,-378,-378])
    sy=s13_y(f); sx=I_(*SX13)
    h=hold(f)
    if f in PAN: sx=I_(SX13[0],SX13[1],h)+PAN[f][0]/K; sy=s13_y(h)+PAN[f][1]/K      # measured glide of the framing
    return fit((0,0,1.302),yaw,I_([437,454,496],[1,5,6.5]),3.0,I_([437,454,466,496],[925,915,908,900],h),sx,sy),yaw
def shot13(f):
    from timing import hold
    f=490 if f>=487 else hold(f) if f>=476 else f      # held frames stand still at the end
    G=Geo(); cam,yaw=s13_cam(f); I_=lambda xs,ys:float(np.interp(f,xs,ys)); kk=lambda *a:float(key(f,*a)); t=f-437
    hy=I_([437,440,442,444,446,448,450,452,454,457,460],[-20,-10,-18,-22,-24,-22,-16,-10,-6,-2,0]); hr=kk((450,0),(454,-4),(462,-5),(468,0)); fr=kk((437,1),(450,1),(466,0))
    # arms float out, then settle by the hips
    lift=kk((437,.55),(444,.7),(450,.6),(454,.75),(458,.45),(468,0)); eL=lerp(np.array([.166,.030,1.020]),np.array([.225,.02,1.055]),lift); wL=lerp(np.array([.232,-.040,.850]),np.array([.345,-.07,.945]),lift); mir=np.array([-1,1,1.]); eR=eL*mir; wR=wL*mir
    if f<452: k=kk((437,1),(446,.6),(452,0)); wR=wR+k*np.array([.02,.05,.0]); wL=wL+k*np.array([-.03,-.03,.03])
    d=lambda s,u:nrm(np.array([s*(.85+.1*u),-.40,-.55+.25*u])); RL=handR(d(1,lift),(.25,-.35,.9)); RR=handR(d(-1,lift),(-.25,-.35,.9)); ho=hand_pose((.05,.03,.06,.12),1.35,(16,8))
    # legs
    kL=lk(f,(437,(.06,-.04,.50)),(446,(.075,-.05,.50)),(448,(.070,.02,.51)),(450,(.055,.01,.51)),(454,(.060,-.075,.505)),(458,STAND['kL'])); aL=lk(f,(437,(.05,.02,.07)),(445,(.06,.05,.10)),(448,(.11,.27,.28)),(450,(.085,.27,.26)),(452,(.07,.10,.14)),(454,(.045,-.13,.072)),(458,STAND['aL']))
    kR=lk(f,(437,(-.06,-.04,.50)),(446,(-.055,-.035,.50)),(450,(-.055,-.04,.50)),(454,(-.055,-.02,.505)),(458,STAND['kR'])); aR=lk(f,(437,(-.06,.03,.07)),(446,(-.045,.0,.068)),(450,(-.05,.0,.068)),(454,(-.095,.14,.12)),(458,STAND['aR']))
    fpL=I_([444,447,451,454],[0,75,70,0]); fpR=I_([451,454,458],[0,35,0])
    # coat : flares, settles, then slips off
    sl=I_([466,468,470,472,474,476,478,480],[0,.10,.24,.36,.50,.66,.82,.95]); 
    ck=dict(seed=6,phase=t*.35 if t<30 else 10.5,op=(.95,.95),hem=kk((437,.44),(444,.50),(450,.50),(454,.44),(460,.50),(466,.47)),kick=kk((437,.05),(454,.10),(466,.14)),corner=kk((437,.10),(448,.13),(454,.16),(460,.08),(466,.03)),flare=kk((437,.29),(444,.28),(450,.30),(454,.29),(460,.37),(466,.42)),twist=kk((437,-.75),(442,-.85),(448,-.65),(452,-.45),(455,-.05),(458,.12),(464,0)),amp=kk((437,.032),(456,.026),(466,.022)),n=8,open_=kk((437,.25),(454,.12),(466,.02)),hemw=kk((437,.045),(460,.028)),curl=.2,pw=kk((437,1.4),(454,1.7),(460,2.1),(466,2.3)),
        wind=lk(f,(437,(-.02,.05,0)),(450,(0,.03,0)),(460,(0,.06,0)),(466,(0,.07,0))))
    fc=dict(detail=1,k=.52); 
    hs=dict(phase=t*.45,lag=kk((437,-.75),(442,-.80),(447,-.62),(450,-.50),(454,.20),(457,.28),(462,-.10),(467,.05),(474,0)),lift=kk((437,.14),(444,.10),(448,.13),(452,.13),(456,.06),(462,.05),(470,0)),out=kk((437,.34),(446,.14),(450,.30),(455,.10),(470,0)),wind=lk(f,(437,(0,.05,0)),(450,(0,.03,0)),(454,(.03,.02,.0)),(458,(-.04,.0,.01)),(463,(-.045,0,0)),(470,(0,0,0))),strands=2,sw=1.15,sway=I_([437,444,450,454,457,462,466,496],[.02,-.02,.03,-.05,.02,-.012,.0,0]),aflip=1,ah=dict(s=1.12),strays=1.)
    if f>=458: hs['aflip']=1
    p=dict(eL=eL,eR=eR,wL=wL,wR=wR,RL=RL,RR=RR,handL=ho,handR=ho,kL=kL,aL=aL,kR=kR,aR=aR,footpL=fpL,footpR=fpR,head=True,hyaw=hy,hroll=hr,face=fc,hair=hs,sw_tilt=kk((437,-26),(446,-30),(452,-24),(456,-12),(460,1),(466,10),(472,13)),sw_c=(kk((452,.118),(466,.165),(472,.170)),kk((452,-.095),(466,-.075)),kk((452,.915),(466,.895))),ck=ck,back_z=1.150,vox=.0032,hs=.80,shw=.086,sr=(.037,.041,.047,.052),puff=.006,bag=.6,lean=kk((437,-2),(456,0)))
    if f>=468: p.update(coat=False,collar=False,frills=True,slip=.080)
    from spin13 import SPIN
    from timing import SPLIT
    FIN=f>=458 or f in SPIN or f in SPLIT
    if FIN: s13_settled(G,cam,f)
    else: X,H=girl(G,p)
    if FIN: pass
    elif f>=468: s13_coat(G,f,sl)
    aL_,aR_=aL,aR; q=cam.pix(np.array([[(aL_[0]+aR_[0])/2,(aL_[1]+aR_[1])/2,0.]]))[0]; k_=I_([448,456],[0,1]); k_=k_*I_([467,474,479],[.42,.62,.85]); shd=[(q[0]+170,q[1]-24,280,34,.32*k_,-.10),(q[0]+24,q[1]-2,125,20,.30*k_,-.05)] if k_>0 and f<479 else [(q[0]+230,q[1]-20,330,30,.30,-.06),(q[0]+10,q[1]+2,130,18,.32,-.03)] if f>=479 else []
    if f not in SPIN and f not in SPLIT: s13_trail(G,cam,f)
    par=params(dict(y=I_([437,440,443,446,449,452,455,459,466,496],[2300,2150,1950,1780,1720,1560,1450,1400,1300,1290]),up=470,dn=390,tail=420,wob=150,seed=13.,k=1.),L=(-.42,.48,.77),shadows=shd)
    return G,cam,par,dict(sh_center=(0,0,.80),sh_rad=1.0,lw=4.3 if f>=458 and not os.environ.get('OLD490') else 3.2)
def s13_fit(cam):
    """anchor (neck) and scale of the study drawings for a camera"""
    return np.array(cam.pix(np.array([[0,0,1.302]]))[0][:2])/.9-(2.6,0.),1./(cam.px_size(3.0)*900.)
S13KEY={470:472,473:474,476:476,478:478,480:480,482:482}      # held drawing -> still from which its coat was read
S13SWAY={470:((-24,-20),(22,-18)),473:((2,3),(30,-25)),476:((10,7),(14,-16)),478:((4,4),(8,-10)),480:((2,2),(6,-7)),482:((-1,-1),(-1,-3))}
def s13_settled(G,cam,f):
    from timing import nudge
    from fig13 import A490,settled
    A,s=s13_fit(cam); dc=float(cam.project(np.array([[0,0,1.0]]))[0,2]); at=lambda g:s13_fit(s13_cam(g)[0])[0]
    if f<458:
        from turn13 import TURN,ribbons,SWT
        from timing import SPLIT,PAN
        if f in SPLIT:                       # the paint is one drawing ahead of the figure
            from stage import Stage; b=SPLIT[f]; g=nudge(b); d=np.array(PAN[f],float)/.9; s=Stage(G,cam,SWT.get(b,2.65),dc); s.off=None; ribbons(s,f); s.one=None; s.off=lambda Q:(g(Q) if g else Q)+d; TURN[b](s); return
        if f in TURN:
            from stage import Stage
            from timing import nudge; s=Stage(G,cam,SWT.get(f,2.65),dc); s.off=nudge(f); ribbons(s,f); s.one=None; TURN[f](s); return
        from spin13 import spin
        spin(G,cam,f,A490,dc); return
    if f<470:
        if os.environ.get('OLD468'):
            from fig13b import moving,KEYF
            moving(G,cam,f,at(KEYF[f]),A,dc); return
        from fig468 import moving2,KEYF; from stage import Stage
        S_=Stage(G,cam,2.65,dc); S_.off=nudge(f); moving2(S_,G,cam,f,at(KEYF[f]),A,dc); return
    if not os.environ.get('OLD490'):
        from fig490 import figure; from stage import Stage
        from fig490 import floor490,floor484; S_=Stage(G,cam,2.65,dc); S_.off=nudge(f); S_.A=A; S_.d=.26; S_.lk=1.
        if f in S13KEY: settled(G,cam,A,s,dc,parts=('coat',),coat=(S13KEY[f],A490+(A-at(S13KEY[f])),1.))
        else: (floor490 if f>=487 else floor484)(S_)
        if f in (470,473):         # just landed: own drawing of the hair, belts / pouch / sword bent to their places
            from hair470 import hair47,lockwarp; from fig13b import TPS; from land13 import pairs
            D=np.asarray(A,float)-A490; UP=[(540,700),(650,700),(600,800),(540,860),(680,860),(600,920)]; mk=lambda *g:TPS(UP+pairs(f,*g)[0],UP+[tuple(np.array(q)-D) for q in pairs(f,*g)[1]],3.); W=lambda w:(lambda P:w(np.asarray(P,float).reshape(-1,2)).reshape(np.shape(P)))
            all_=W(mk('HIP','MORE','POUCH','SWORD')); S_.one=None; S_.d=.20; S_.hatch=f!=470; figure(S_,dict(body=W(mk('HIP','MORE')),belts=all_,sword=all_,locks=W(lockwarp(f))),lambda s:hair47(s,f,D)); return
        dL,dR=[np.array(q,float) for q in S13SWAY.get(f,((0,0),(0,0)))]
        S_.one=None; S_.d=.20; figure(S_,dict(hair=lambda P:np.asarray(P,float)+(dL+(dR-dL)*ss(560,640,np.asarray(P)[...,:1]))*ss(690,1080,np.asarray(P)[...,1:2])) if f in S13SWAY else None); return
    ck=(S13KEY[f],A490+(A-at(S13KEY[f])),1.) if f in S13KEY else None; dL,dR=[np.array(q,float) for q in S13SWAY.get(f,((0,0),(0,0)))]
    sway=lambda P:P+(dL+(dR-dL)*ss(560,640,P[:,:1]))*ss(690,1080,P[:,1:2])
    settled(G,cam,A,s,dc,coat=ck,sway=sway)
def s13_coat(G,f,sl):
    I_=lambda xs,ys:float(np.interp(f,xs,ys)); u_=np.linspace(0,1,420)
    if f<482:
        zt=lerp(1.02,.10,sl); zt=I_([468,470,472,474,476,478,480,482],[.93,.80,.68,.58,.48,.40,.32,.24]); r=I_([468,474,480],[.0,.05,.10]); fl=I_([468,472,476,480],[.36,.34,.30,.24])
        def post(P,ph,v):
            z=P[...,2]; over=np.clip(.03-z,0,None); P=P.copy(); d=np.stack([np.sin(ph),-np.cos(ph)*.7,0*ph],-1)[None]; P=P+d*over[...,None]*.9; P[...,2]=np.maximum(z,.012+.030*np.abs(np.sin(ph*9+P[...,0]*14))*np.clip(over*8,0,1)); P[...,1]=P[...,1]+.05; return P
        side=I_([468,480],[.10,.02])
        coat_body(G,op=(1.0,1.0),hem_fn=lambda ph,e:I_([468,470,472,474,480],[.24,.16,.08,.02,-.10])+.03*np.sin(ph*4+f*.3)-I_([468,474],[.10,.0])*np.exp(-(e/.05)**2),ztop=lambda ph:zt+.03*np.sin(ph*5+f*.5)+side*np.abs(np.sin(ph)),rx=.16+r,ry=.13+r*.8,flare=fl*1.2,seed=6,n=9,amp=.034,open_=.10,curl=.1,post=post,pw=2.8)
        c=ring_top(zt,.165+r,.150+r*.8,f,side); tube_roll(G,c,np.array([.3,.9,1.,1.,1.,.9,.3])*.030,seed=9,n=200,grooves=5,lw=2.)
    if f>=478:
        k=I_([478,480,482,484,487,496],[.0,.25,.55,.8,1.,1.]); up=lerp(2.6,1.,k); G.group()
        # heap : nested stadium-shaped folds, open towards the viewer
        nu=260; nv=70; q=np.linspace(0,1,nu); V=np.linspace(0,1,nv)[:,None]; La=.36; Ls=.34; tt=q*(2*La+Ls); A_=pi*.62; ang=np.where(tt<La,pi/2-A_+(tt/La)*A_,np.where(tt>La+Ls,pi*.5-((tt-La-Ls)/La)*A_,pi/2)); left=tt<La; right=tt>La+Ls
        cx=np.where(left,-Ls/2,np.where(right,Ls/2,-Ls/2+(tt-La))); dx=np.where(left,-np.cos(ang),np.where(right,np.cos(ang),0.)); dy=np.where(left|right,np.sin(ang),1.)
        ph_=tt*9; dd=.035+V*(.215+.025*np.sin(tt*14)+.03*np.sin(tt*31+1)*V); wv=2*pi*(dd/.052)+1.1*np.sin(ph_)+.7*np.sin(ph_*2.3+1); e_=np.exp(-((dd-.115)/.070)**2)*(.75+.25*np.sin(tt*11+2)); z_=np.clip(V*8,0,1)*np.clip((1-V)*10,0,1)*(.012+.050*e_*up*np.where(np.abs(cx)<.17,1,1.12)+.017*np.sin(wv)*np.clip(e_*2.2,.25,1))+.006
        P=np.stack([cx+dx*dd*1.30,.150+dy*dd*.72,z_],-1); fo_=np.sin(wv); G.grid(P,M['coat'],back=M['coat'],line=G.piece(),flip=False,bias=-.24*np.clip((-fo_-.1)/.5,0,1)); PL=G.gid*64+1
        rs=np.random.RandomState(3)
        for lv in range(1,6):      # valley lines
            for rep in range(4):
                i0=rs.randint(0,200); i1=min(nu-1,i0+rs.randint(35,95)); ii=np.arange(i0,i1); pts=[]
                for i in ii:
                    col=wv[:,i]; tgt=2*pi*lv-pi/2+2*pi*0; j=int(np.argmin(np.abs(col-tgt-2*pi)));  pts.append(P[j,i]) if 2<j<nv-3 else None
                if len(pts)>12: G.stroke(np.array(pts)+[0,0,.003],2.,INK,taper=(.4,.5),bias=.008)
        for sg in (1,-1):   # flat pointed corners on the floor
            X_=np.linspace(0,1,60); V=np.linspace(0,1,14)[:,None]; xx=sg*(.20+.385*X_); yy=.19-.10*X_; wd=.125*(1-X_**1.6)+.004; P=np.stack([np.broadcast_to(xx,(14,60)),yy[None]-wd[None]*(V-.5)*1.5+.012*np.sin(X_[None]*9+V*2),.010+.016*np.sin(V*pi)*(1-X_[None])],-1); G.grid(P,M['coat'],back=M['coat'],flip=sg<0,line=PL); G.stroke(P[6,6:52]+[0,0,.004],2.,INK,taper=(.4,.5),bias=.006); G.stroke(P[9,18:50]+[0,0,.004],1.8,INK,taper=(.4,.5),bias=.006)
def ring_top(zt,rx,ry,f,side):
    ph=np.linspace(1.0,2*pi-1.0,14); return np.c_[rx*np.sin(ph),-ry*np.cos(ph)+.05,zt+.03*np.sin(ph*5+f*.5)+side*np.abs(np.sin(ph))]
def s13_trail(G,cam,f):
    e=f-(f%2) if f>437 else 438; T=600/260; S=lambda pts,w,d=2.: ribbon(G,cam,np.asarray(pts,float),w,d,mat='goo_hair',sc=T,hl=False,wp=[.12,.7,1.,.9,.6,.08])
    Q={438:[([(140,0),(141,18),(140,36)],3.6),([(141,60),(143,78),(141,92)],3.6),([(127,94),(131,120),(134,160),(133,196),(132,220)],4.2),([(131,226),(145,252),(165,276),(180,312)],3.6),([(82,302),(76,308),(71,315)],4.),([(180,340),(190,360),(186,390),(200,412)],2.4)],
       440:[([(148,0),(150,26),(142,58),(128,90)],4.2),([(118,142),(120,170),(130,196),(142,212)],3.4),([(159,166),(154,192),(140,216),(126,236)],4.4),([(112,250),(104,258),(98,264)],3.4),([(66,300),(62,318),(68,334)],3.8),([(188,362),(182,384),(190,404)],2.4)],
       442:[([(140,28),(158,56),(164,86),(160,118)],5.),([(120,82),(116,104),(120,122)],3.),([(155,140),(148,164),(136,176)],2.),([(94,180),(100,204),(108,220)],4.),([(132,226),(104,246),(80,270),(62,306)],4.),([(98,234),(118,226)],3.),([(192,266),(208,300),(206,340),(192,374)],4.)],
       444:[([(140,0),(150,18),(156,36)],3.6),([(176,92),(180,120),(166,160),(130,220)],4.4),([(122,94),(100,110),(90,136),(94,162)],3.4),([(102,180),(118,190),(128,200)],2.6),([(196,240),(208,274),(208,316)],3.8),([(60,236),(66,248),(76,246)],2.4)],
       446:[([(142,0),(156,30),(162,64),(150,100)],4.),([(168,24),(140,54),(110,82)],2.4),([(104,100),(126,136),(158,170)],4.4),([(172,148),(150,170)],2.4),([(158,172),(182,204),(198,236)],2.8),([(60,272),(80,276),(100,274)],3.)],
       448:[([(98,22),(94,46),(98,68)],3.4),([(168,0),(174,20),(166,46)],3.6),([(166,54),(140,102),(100,154),(74,188)],3.4),([(184,88),(180,120),(158,156)],2.8),([(46,240),(52,248)],2.6),([(20,306),(34,312)],2.6)],
       450:[([(176,10),(180,40),(178,76)],3.6),([(190,84),(198,98),(200,110)],3.4),([(138,90),(110,126),(72,166),(64,216)],2.2),([(92,30),(96,14),(110,4)],2.2),([(38,262),(42,270)],3.)],
       452:[([(186,40),(188,80),(178,120)],3.4),([(150,60),(120,110),(90,150)],2.4)],454:[([(172,70),(164,92),(140,122)],2.6),([(200,86),(198,116),(188,150)],3.4),([(178,18),(179,24)],2.)],456:[([(196,70),(192,100)],2.6)]}
    for pts,w in Q.get(e,[]): S(pts,w*1.35)
