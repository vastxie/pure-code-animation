from geo import *
from mats import M
from parts_boot import onsurf, INK
HH=.262
_h=np.array([0,.02,.05,.10,.15,.22,.30,.41,.52,.61,.70,.78,.85,.92,.965,.99,1.0])
_w=np.array([.0,.0185,.0365,.0565,.0668,.0765,.0835,.0905,.0958,.0980,.0962,.0900,.0800,.0605,.0415,.0215,.0])
_f=np.array([.1110,.1135,.1145,.1150,.1150,.1148,.1145,.1150,.1170,.1175,.1140,.1060,.0930,.0690,.0460,.0230,.0])
_b=np.array([-.070,-.060,-.045,-.012,.022,.060,.086,.108,.119,.121,.117,.108,.093,.069,.046,.024,.0])
_hh=np.linspace(0,1,600)
def _cub(A):
    """monotone cubic (PCHIP) table"""
    h=np.diff(_h); d=np.diff(A)/h; m=np.zeros(len(_h)); m[0],m[-1]=d[0],d[-1]*1.0
    for i in range(1,len(_h)-1):
        if d[i-1]*d[i]>0: w1=2*h[i]+h[i-1]; w2=h[i]+2*h[i-1]; m[i]=(w1+w2)/(w1/d[i-1]+w2/d[i])
    i=np.clip(np.searchsorted(_h,_hh,side='right')-1,0,len(_h)-2); t=(_hh-_h[i])/h[i]
    r=(2*t**3-3*t**2+1)*A[i]+(t**3-2*t**2+t)*h[i]*m[i]+(-2*t**3+3*t**2)*A[i+1]+(t**3-t**2)*h[i]*m[i+1]
    k=np.ones(15)/15; q=np.convolve(np.pad(r,7,'edge'),k,'valid'); e=ss(.0,.04,_hh)*ss(1.,.93,_hh); return r*(1-e)+q*e
_w=_w*lerp(1.,1.075,ss(.18,.5,_h)); _f=_f*.93; _b=_b*.90
_W,_F,_B=_cub(_w),_cub(_f),_cub(_b)
_dome=np.clip(1-(np.clip((_hh-.60)/.40,0,1))**2.2,0,1)**(1/2.2)
for _A in (_W,_F,_B): _m=np.interp(.60,_hh,_A); _A[_hh>.60]=(_m*_dome)[_hh>.60]
def head_sec(h): return np.interp(h,_hh,_W),np.interp(h,_hh,_F),np.interp(h,_hh,_B)
PF=lambda h: 2.0+.85*ss(.02,.22,h)*ss(.98,.70,h)
def head_pts(th,h,grow=0.):
    """th=0 front(-y), th>0 -> +x"""
    w,f,b=head_sec(h); yc=np.where(np.asarray(h)<.3,lerp(-.072,.0,ss(0,.30,h)),0.0)
    yc=np.minimum(yc,(b-f)/2+ (b+f)/2*.6)
    c,s=np.cos(th),np.sin(th); pf=np.where(np.cos(th)>0,PF(np.asarray(h,float)),2.1)
    X=np.sign(s)*np.abs(s)**(2/pf); C=np.sign(c)*np.abs(c)**(2/pf)
    y=np.where(c>0, yc-(f+yc)*C, yc-(b-yc)*C)
    nose=.0185*np.exp(-(X*w/.0095)**2)*np.where(h>.315,np.exp(-((h-.315)/.085)**2),np.exp(-((h-.315)/.035)**2))
    lip=.0055*np.exp(-(X*w/.018)**2)*(np.exp(-((h-.185)/.028)**2)+.8*np.exp(-((h-.125)/.022)**2))
    y=y-(nose+lip)*(c>0)
    return np.stack([X*w*(1+grow),y*(1+grow),np.asarray(h)*HH*1.0+0*X],-1)
def front_y(x,z):
    h=np.clip(np.asarray(z,float)/HH,0,1); w,f,b=head_sec(h); yc=np.where(h<.3,lerp(-.072,.0,ss(0,.30,h)),0.0); yc=np.minimum(yc,(b-f)/2+(b+f)/2*.6)
    q=np.clip(np.abs(x)/w,0,1); pf=PF(h); y=yc-(f+yc)*(1-q**pf)**(1/pf)
    nose=.0185*np.exp(-(x/.0095)**2)*np.where(h>.315,np.exp(-((h-.315)/.085)**2),np.exp(-((h-.315)/.035)**2))
    lip=.0055*np.exp(-(x/.018)**2)*(np.exp(-((h-.185)/.028)**2)+.8*np.exp(-((h-.125)/.022)**2))
    return y-nose-lip
def FP(x,z,o=.0006):
    x,z=np.broadcast_arrays(np.asarray(x,float),np.asarray(z,float)); return np.stack([x,front_y(x,z)-o,z],-1)

def head(G,xf,gloss=0.,rough=0.,phase=0.,ears=1.,mat='head',nose_shade=True,neck_shade=True,disp=None,hmax=1.0):
    G.group(); G.xf,old=xf,G.xf
    nh=110; nu=128; h=np.r_[np.linspace(0,.94,80)*hmax,(1-.06*(1-np.linspace(0,1,31)[1:])**2)*hmax]; h=np.concatenate([[0],h]); th=np.linspace(-pi,pi,nu,endpoint=False)
    P=head_pts(th[None],h[:,None]); P[0]=P[1].mean(0)
    if disp is not None: P=P+nrm(P-np.array([0,.0,.13]))*disp(th[None],h[:,None])[...,None]
    front=ss(-.15,.55,np.cos(th))[None]*ss(1.05,.6,h)[:,None]+ss(.35,.8,h)[:,None]*.4*ss(-.9,.1,np.cos(th))[None]
    under=ss(.10,.0,h)[:,None]*0
    G.head_line=G.piece(); G.grid(P,M[mat],closed=True,line=G.head_line,bias=.17*front-under+.25*(np.exp(-(P[...,0]/.03)**2)*(P[...,1]<-.05)*ss(.6,.4,h)[:,None]*ss(.02,.08,h)[:,None]),gloss=gloss)
    if ears>0:
        for sg in (1,-1): ear(G,sg,ears)
    G.xf=old
    return P
_EP=lambda q:(np.asarray(q,float)-[260,315])*[1.19e-4,-1.19e-4]      # ear sketch units -> (toward face, up) metres
EAR_OL=_EP([(355,190),(300,130),(250,98),(205,88),(165,95),(130,130),(105,190),(95,260),(100,330),(125,385),(170,425),(220,460),(280,505),(320,535),(360,543),(395,535),(425,518),(440,440),(430,340),(400,250)])
def ear(G,sg,s=1.,tilt=25.):
    a_=math.radians(tilt); c=np.array([sg*.0905,.016,.0765]); out=np.array([sg*math.sin(a_),-math.cos(a_),.04]); out=nrm(out); up=nrm(np.array([0.,0.,1.])-out*out[2]); fw=np.cross(up,out)*1.; fw=fw if fw[0]*sg<0 else -fw
    ol=spline(EAR_OL*s,72,closed=True); r=np.array([0,.25,.5,.68,.80,.90,.97,1.0,.985]); z=np.array([.0015,.002,.003,.0045,.0060,.0062,.0048,.0012,-.005])*s
    P=c+(ol[None,:,0:1]*r[:,None,None])*fw+(ol[None,:,1:2]*r[:,None,None])*up+z[:,None,None]*out
    N=gridN(P,True); fl=np.sum(N[3:]*out)<0
    G.grid(P,M['head'],closed=True,flip=fl,line=G.head_line,bias=.14)
    W=lambda p:c+_EP(p)[:,0:1]*s*fw+_EP(p)[:,1:2]*s*up+out*.0078*s
    G.poly(W(spline(np.array([(240,258),(300,270),(320,300),(303,350),(345,392),(366,434),(300,427),(240,405),(210,350),(220,290)],float),40,closed=True)),(.945,.765,.685),bias=.006)
    G.poly(W(spline(np.array([(168,170),(192,152),(215,152),(262,200),(222,222),(168,206)],float),30,closed=True)),(.955,.800,.722),bias=.006)
    lc=(.40,.24,.19)
    for q,w in (([(140,285),(140,240),(150,195),(172,158),(195,150),(215,152),(250,185),(285,235),(305,268)],1.7),([(300,270),(268,254),(240,257),(218,290),(207,340),(215,385),(238,412)],1.6),([(305,268),(320,295),(318,320),(303,350),(320,375),(350,395),(368,432)],1.9),([(150,345),(185,385),(230,415),(290,430),(340,420),(372,440)],1.6),([(205,212),(225,218),(245,200)],1.1)):
        G.stroke(W(spline(np.array(q,float),30)),w,lc,taper=(.25,.35),bias=.007)

# ------------------------------------------------------------------ face
EB=.0232; EX=.0506; EZ=.1035      # iris half-height, eye spacing, height above chin
def clip_poly(sub,cl):
    """Sutherland-Hodgman; both CCW 2D"""
    out=[tuple(p) for p in sub]
    for i in range(len(cl)):
        a,b=cl[i],cl[(i+1)%len(cl)]; inp=out; out=[]
        if not inp: break
        ins=lambda p:(b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0])>=0
        S=inp[-1]
        for E in inp:
            if ins(E)!=ins(S):
                d1=(b[0]-a[0])*(S[1]-a[1])-(b[1]-a[1])*(S[0]-a[0]); d2=(b[0]-a[0])*(E[1]-a[1])-(b[1]-a[1])*(E[0]-a[0]); t=d1/(d1-d2); out.append((S[0]+t*(E[0]-S[0]),S[1]+t*(E[1]-S[1])))
            if ins(E): out.append(E)
            S=E
    return np.array(out)
def ell(cx,cy,a,b,n=48,a0=0,a1=2*pi):
    t=np.linspace(a0,a1,n,endpoint=abs(a1-a0)<6.28); return np.c_[cx+a*np.cos(t),cy+b*np.sin(t)]
def ccw(p):
    x,y=p[:,0],p[:,1]; return p if np.sum(x*np.roll(y,-1)-np.roll(x,-1)*y)>0 else p[::-1]
WHITE=np.array([(-.80,.62),(-.79,.2),(-.72,-.35),(-.50,-.82),(-.15,-1.0),(.35,-.97),(.82,-.70),(1.2,-.15),(1.40,.38),(1.2,.80),(.7,1.10),(.1,1.2),(-.45,1.05)])
LT=np.array([(1.74,.36),(1.52,.70),(1.2,1.0),(.75,1.26),(.2,1.40),(-.3,1.32),(-.68,1.05),(-.93,.60)]); LB=np.array([(1.42,.33),(1.08,.70),(.66,.98),(.2,1.10),(-.2,1.06),(-.5,.92),(-.80,.66)])
C_LASH=(.165,.13,.12); 
FACE_A=dict(ex=.0496,ez=.1013,kx=(1.,1.),kz=.98,nd=.0322,md=.0592,mw=.0170)      # close-up of shot 11
FACE_B=dict(ex=.0464,ez=.0842,kx=(1.01,1.01),kz=.85,nd=.0276,md=.0492,mw=.0155)  # shots 12, 13
LT2=np.array([(1.52,.61),(1.33,.72),(1.08,1.02),(.64,1.33),(.20,1.46),(-.25,1.37),(-.57,1.14),(-.80,.79)]); LB2=np.array([(1.25,.50),(1.10,.46),(.93,.72),(.64,.96),(.25,1.12),(-.15,1.13),(-.49,.99),(-.80,.77)])
WHITE2=np.array([(-.72,.80),(-.78,.3),(-.74,-.30),(-.52,-.74),(-.15,-.93),(.30,-.92),(.70,-.68),(.98,-.22),(1.12,.25),(1.10,.50),(.9,.80),(.5,1.10),(.1,1.2),(-.4,1.08)])
def eye1(G,E,lk,sg,look,B,crease=True):
    P=lambda p,c,a=1.:G.poly(E(p),c,a=a,bias=B); wh=ccw(spline(WHITE2,60,closed=True)); cx,cy=-.02+look*sg,.10; P(wh,(.968,.958,.950))
    lb=spline(LB2,36); lt=spline(LT2,36); q=clip_poly(ccw(np.vstack([lb,(lb-[0,.17])[::-1]])),wh); P(q,(.880,.868,.872)) if len(q)>2 else None
    zone=ccw(np.vstack([wh[wh[:,1]<.55],[(1.12,.6),(.95,1.0),(.5,1.3),(-.3,1.3),(-.75,.95)]])); zone=ccw(spline(np.array([(-.80,.9),(-.86,.2),(-.80,-.4),(-.55,-.85),(-.1,-1.0),(.35,-1.0),(.8,-.75),(1.08,-.2),(1.2,.4),(1.0,.95),(.5,1.3),(-.3,1.35)]),70,closed=True))
    ir=clip_poly(ccw(ell(cx,cy,.645,1.0,70)),zone); 
    if len(ir)>3:
        P(ir,(.365,.470,.605)); yy=np.linspace(.02,1.,14); hw=np.sqrt(np.clip(1-yy**2,0,1))*.63; xx=np.linspace(-1,1,11); g=np.stack([np.clip(cx+hw[:,None]*xx[None],-.86,1.15),np.broadcast_to(cy+yy[:,None],(14,11))],-1); v=np.clip(yy/.8,0,1)[:,None]; col=lerp(np.array([.365,.470,.605])[None],np.array([.285,.365,.480])[None],v); G.ovgrid(E(g),np.broadcast_to(col[:,None],(14,11,3)).copy(),bias=B)
        lo=clip_poly(ccw(ell(cx,cy-.66,.84,.92,60)),ccw(ell(cx,cy,.62,.965,60))); lo=clip_poly(lo,zone) if len(lo)>3 else lo; P(lo,(.590,.660,.745)) if len(lo)>3 else None
        bg=clip_poly(ccw(ell(cx-.03,cy-.70,.275,.30,40)),ccw(ell(cx,cy,.625,.965,60))); bg=clip_poly(bg,zone) if len(bg)>3 else bg; P(bg,(.925,.848,.780)) if len(bg)>3 else None
        pu=ell(cx+look*sg*.12,cy+.09,.130,.315,30); P(pu,(.275,.340,.435)); G.stroke(E(np.vstack([pu,pu[:2]])),lk(1.0),(.19,.23,.31),taper=(0,0),bias=B)
        ta=np.linspace(.10,pi-.10,40); o1=np.c_[cx+.645*np.cos(ta),cy+1.0*np.sin(ta)]; i1=np.c_[cx+.575*np.cos(ta),cy+.10+.56*np.sin(ta)]; keep=lambda p:np.c_[np.clip(p[:,0],-.86,1.17),p[:,1]]; G.ovgrid(E(np.stack([keep(i1),keep(o1)])),(.185,.180,.210),bias=B)
        ta=np.linspace(-pi/2+.42,1.5*pi-.42,80); ol=np.c_[cx+.645*np.cos(ta),cy+1.0*np.sin(ta)]; ok=(ol[:,0]>-.88)&(ol[:,0]<1.18); i0=np.flatnonzero(ok); G.stroke(E(ol[i0[0]:i0[-1]+1]),lk(2.1),(.15,.16,.20),taper=(.08,.08),bias=B) if ok.all() else [G.stroke(E(ol[s_]),lk(2.1),(.15,.16,.20),taper=(.05,.05),bias=B) for s_ in np.split(np.arange(80),np.flatnonzero(np.diff(ok.astype(int)))+1) if ok[s_[0]] and len(s_)>4]
    # lash : dark band, red-brown towards the outer corner, fish-tail wing
    u=np.linspace(0,1,36)[:,None]; k_=np.clip((.34-u)/.34,0,1)+.35*np.clip((u-.86)/.14,0,1); cl=np.array([.135,.105,.105])*(1-k_)+np.array([.43,.275,.240])*k_; G.ovgrid(np.stack([E(lb),E((lb+lt)/2),E(lt)]),np.stack([cl,cl,cl*.92]),bias=B)
    P(np.array([(1.26,.56),(1.20,.25),(1.15,-.04),(1.11,.22),(1.06,.50)]),(.40,.255,.225)); P(np.array([(1.10,.46),(1.25,.50),(1.52,.61),(1.33,.74)]),(.41,.265,.235))
    G.stroke(E(lt),lk(1.7),(.10,.075,.075),bias=B,taper=(.12,.1)); G.stroke(E(np.array([(1.52,.61),(1.36,.55),(1.25,.48),(1.20,.25),(1.15,-.06)])),lk(1.5),(.26,.16,.145),bias=B,taper=(.2,.4),n=20); G.stroke(E(np.array([(1.10,.44),(1.12,.22),(1.15,-.06)])),lk(1.1),(.30,.19,.17),bias=B,taper=(.2,.4),n=12)
    for q in ([(.10,1.50),(.26,1.55),(.36,1.70)],[(.58,1.40),(.76,1.38),(.95,1.44)],[(1.00,1.12),(1.16,1.05),(1.36,1.08)]): G.stroke(E(np.array(q)),lk(2.1),(.12,.09,.09),taper=(0,.75),bias=B,n=12)
    for q in ([(-.60,1.12),(-.76,.92),(-.90,.70)],[(-.50,1.05),(-.70,.84),(-.80,.62)],[(-.66,1.10),(-.84,.96),(-.97,.80)]): G.stroke(E(np.array(q)),lk(1.6),(.24,.17,.155),taper=(.2,.7),bias=B,n=10)
    for (x,y) in ((1.02,-.58),(.84,-.72),(.93,-.66),(.62,-.86)): G.stroke(E(np.array([(x,y),(x+.05,y-.09)])),lk(1.1),(.62,.45,.38),taper=(0,.5),bias=B,n=5,a=.8)
    if crease:
        G.poly(E(np.array([(-.76,1.47),(-.62,1.63),(-.38,1.75),(-.20,1.73),(-.40,1.62),(-.62,1.50)])),(.965,.790,.705),bias=B,a=.9); G.stroke(E(np.array([(-.76,1.47),(-.55,1.66),(-.2,1.75),(.2,1.70),(.52,1.55)])),lk(1.5),(.50,.35,.31),bias=B,n=26,a=.9)
def face(G,xf,open_=1.,fill=1.,lash=1.,color=1.,carve=0.,blush=1.,detail=2,smile=1.,shine=None,look=(0,0),brow=1.,k=1.0,ex=EX,ez=EZ,kx=(1.,1.),kz=1.,nd=.0315,md=.0600,mw=.0172,ndx=0.,mdx=0.,ndz=0.,mdz=0.,slant=1.,browb=None):
    """fill: iris paint level 0..1 bottom->top; carve: engraved construction lines; detail 0..2 LOD"""
    G.xf,old=xf,G.xf; B=.0055; _ta=np.linspace(-pi/2+.42,1.5*pi-.42,80)
    lk=lambda w:w*k
    for sg in (-1,1):            # -1: character's right (viewer left)
        E=lambda p,o=.0008:FP(sg*(ex+np.asarray(p,float)[...,0]*EB*kx[(sg+1)//2]),ez+np.asarray(p,float)[...,1]*EB*kz,o)
        if detail<2 and ez==EZ:
            cx_=lambda p:np.concatenate([np.where(p[...,0:1]>1.,1+(p[...,0:1]-1)*.50,p[...,0:1]),p[...,1:]],-1); E0=E; E=lambda p,o=.0008,E0=E0:E0(cx_(np.asarray(p,float)),o)
        wh=ccw(spline(WHITE,60,closed=True))
        if blush>0:
            for (cx,cz,rr,a) in ((sg*(ex+.0029),ez-.0365*(.5+.5*kz),.0235*(.4+.6*kz),.62),):
                r=np.linspace(0,1,9); t=np.linspace(0,2*pi,41); 
                Pq=FP(cx+rr*(1.25 if detail>1 else 1.45)*r[:,None]*np.cos(t),cz+rr*.82*r[:,None]*np.sin(t),.0008); al=np.broadcast_to((1-r[:,None]**2)**1.35*a*blush*(1. if detail>1 else .86),(9,41)); G.ovgrid(Pq,(.976,.745,.665),a=al,bias=B)
            if blush>.35 and detail>0:
                nh=6 if detail>1 else 5
                for i in range(nh):
                    x0=sg*(ex+.0025)+(i-(nh-1)/2)*.0040*kz; zc=ez-.0360*(.35+.65*kz); G.stroke(FP(np.linspace(x0+.0014*slant,x0-.0014*slant,6),np.linspace(zc+.0042,zc-.0042,6)),lk(1.4),(.905,.665,.585) if detail<2 else (.86,.56,.47),taper=(.3,.3),bias=B,a=(.62 if detail<2 else .75)*blush)
        if open_>.05 and detail<2: eye1(G,E,lk,sg,look[0],B)
        elif open_>.05:
            sq=lambda p:np.c_[p[:,0],np.where(p[:,1]>0,p[:,1]*open_,p[:,1]*(.6+.4*open_))]
            ir=ell(-.02+look[0]*sg,look[1],.66,1.0,64)
            if carve>0:
                # engraved outlines before the paint arrives
                cc=(.30,.20,.17); al=min(carve,1.)
                for pp,w in ((ell(-.02,0,.60,.93,70),2.3),):
                    G.stroke(E(np.vstack([pp,pp[:1]])),lk(w),cc,a=al,taper=(0,0),dash=(.017,.0016),bias=B)
                for q in ([( -.02,1.0),(.36,.55),(.42,-.1),(.20,-.72)],[(-.02,1.0),(-.42,.5),(-.44,-.2),(-.2,-.7)]):
                    G.stroke(E(np.array(q)),lk(1.7),cc,a=al*.8,bias=B,n=30)
                G.stroke(E(LT[:]),lk(2.4),cc,a=al,bias=B,n=40); G.stroke(E(LB[:]),lk(2.0),cc,a=al,bias=B,n=40)
                G.stroke(E(np.vstack([LT[-1:],LB[-1:]])),lk(2.0),cc,a=al,bias=B,n=8)
                w2=spline(WHITE*1.08,60,closed=True); G.stroke(E(np.vstack([w2,w2[:1]])),lk(1.7),cc,a=al*.8,taper=(0,0),dash=(.010,.0045),bias=B)
                G.poly(E(np.vstack([spline(LT,24),spline(LB[::-1],24)])),(.985,.87,.80),a=al*.65,bias=B)
            if fill>0:
                yl=lerp(-1.1,1.35,np.clip(fill,0,1)); xs=np.linspace(-1.6,1.6,40); wavy=(1-fill)*fill*4
                lim=lambda ph,off=0:np.vstack([np.c_[xs,yl+off+wavy*(.10*np.sin(xs*5+ph)+.06*np.sin(xs*11+ph*2))],[(1.6,-2),(-1.6,-2)]])
                full=fill>=.999
                cut=(lambda p,ph=0.,off=0.: p if full else cut2(p,ph,off))
                def cut2(p,ph,off):
                    y=lambda x:yl+off+wavy*(.10*np.sin(x*5+ph)+.06*np.sin(x*11+ph*2)); q=p.copy(); q[:,1]=np.minimum(q[:,1],y(q[:,0])); return q
                fillp=lambda p,col,a=1.:G.poly(E(p),col,a=a,bias=B)
                whc=cut(wh,1.,.05); fillp(np.c_[whc[:,0]*1.0,whc[:,1]*1.0],(.965,.955,.945))
                if full and lash>0:   # lid shadow on the white
                    sh=np.vstack([spline(LB,30),spline(LB[::-1]*[1,.0]+LB[::-1]*[0,1.]-[0,.20],30)]); sh=clip_poly(ccw(sh),wh)
                    if len(sh)>2: fillp(sh,(.80,.79,.80) if detail>1 else (.885,.87,.87))
                clipw=wh
                iris=cut(clip_poly(ccw(ir),clipw),0.); 
                if len(iris)>3 and yl>-1.0:
                    fillp(iris,(.392,.494,.624))
                    # vertical gradient grid
                    yy=np.linspace(-1,1,21); hw=np.sqrt(np.clip(1-yy**2,0,1))*.65; xx=np.linspace(-1,1,13)
                    g=np.stack([-.02+look[0]*sg+hw[:,None]*xx[None],np.broadcast_to(yy[:,None]+look[1],(21,13))],-1)
                    if not full: g[...,1]=np.minimum(g[...,1],yl+wavy*(.10*np.sin(g[...,0]*5)+.06*np.sin(g[...,0]*11)))
                    lo=np.array([.655,.700,.765]); mi=np.array([.375,.485,.625]); up_=np.array([.30,.385,.505])
                    v=yy[:,None]; col=np.where(v>.0,lerp(mi,up_,np.clip(v,0,1)[...,None][:,0]),mi)
                    G.ovgrid(E(g),np.broadcast_to(col[:,None,:] if col.ndim==2 else col,(21,13,3)).copy(),bias=B)
                    lowp=np.vstack([ell(-.02,-.02,.64,.97,30,pi*1.0+.32-.5,2*pi-.32+.5),ell(-.02,-.02,.60,.42,24,.32-.1,pi-.32+.1)])
                    lowp=clip_poly(ccw(ell(-.02,-.62,.86,1.02,60)),ccw(ell(-.02+look[0]*sg,look[1],.645,.98,60))); lowp=cut(lowp,1.5,-.22)
                    if len(lowp)>3: fillp(lowp+[look[0]*sg,look[1]],(.625,.672,.738))
                    # beige bounce light
                    bg=clip_poly(ccw(ell(.0,-.72,.36,.36,40)),ccw(ell(-.02,0,.63,.965,60)))
                    if len(bg)>3 and yl>-.45: fillp(bg+[look[0]*sg,look[1]],(.918,.842,.780))
                    if yl>.35 and detail>0:
                        pu=ell(.02,.03,.135,.315,30); fillp(pu+[look[0]*sg,look[1]],(.285,.345,.435))
                        if detail>1: G.stroke(E(np.vstack([pu,pu[:2]])+[look[0]*sg,look[1]]),lk(1.6),(.17,.19,.24),taper=(0,0),bias=B)
                    if yl>.0 and detail>1:
                        for sx in (-1,1):
                            for i in range(3):
                                x0=sx*(.26+.075*i)-.0; y0=-.33+.055*(2-i)*-1+.02*i; G.stroke(E(np.array([(x0,y0),(x0+sx*.045,y0-.10)])+[.02,.0]),lk(5.0),(.86,.80,.77),taper=(.2,.2),bias=B,a=.9,n=8)
                    if full or yl>.9:
                        a=np.clip((fill-.85)/.15,0,1) if not full else 1.
                        ta=np.linspace(.16,pi-.16,44); o1=np.c_[-.02+.655*np.cos(ta),.99*np.sin(ta)]; i1=np.c_[-.02+.60*np.cos(ta),.12+.44*np.sin(ta)**.9+.10*np.sin(ta)]
                        o1[:,1]=np.minimum(o1[:,1],1.12); G.ovgrid(E(np.stack([i1,o1])+[look[0]*sg,look[1]]),(.175,.170,.195),a=a,bias=B)
                    ol=clip_poly(ccw(ell(-.02+look[0]*sg,look[1],.655,.99,72)),wh); ol=cut(ol,0.)
                    (G.stroke(E(np.vstack([ol,ol[:2]])),lk(3.0),(.15,.15,.18),taper=(0,0),bias=B) if detail>1 or not full else G.stroke(E(np.c_[-.02+look[0]*sg+.655*np.cos(_ta),look[1]+.99*np.sin(_ta)]),lk(2.1),(.16,.17,.21),taper=(.08,.08),bias=B))
                    if not full: G.stroke(E(np.c_[xs[12:28],np.minimum(yl+wavy*(.10*np.sin(xs[12:28]*5)+.06*np.sin(xs[12:28]*11)),2)]),lk(3.),(.15,.16,.2),bias=B)
            if shine is not None and shine>0:
                hx=lerp(0.,-.42,.0); hp=ell(-.30*sg*0-.32,.62-.2*(1-shine),.17*shine+.05,.34*shine+.05,26); fillq=clip_poly(ccw(hp),ccw(ell(-.02,0,.62,.95,50))); 
                if len(fillq)>3: G.poly(E(fillq),(1,1,1),bias=B)
            if lash>0:
                lt=spline(LT,48); lb=spline(LB,48); la=lash
                lt=lb*0+lerp(lb,lt,min(1,la)); 
                if open_<1: lt=sq(lt); lb=sq(lb)
                cc=np.array(C_LASH); red=np.array([.46,.30,.255]); u=np.linspace(0,1,48)[:,None]; kk=np.clip(np.abs(u-.45)/.5,0,1)**2.2*(.85 if detail>1 else .35); cl=cc*(1-kk)+red*kk
                G.ovgrid(np.stack([E(lb),E(lerp(lb,lt,.5)),E(lt)]),np.stack([cl,cl*.9,cl*.85]),bias=B)
                G.stroke(E(lt),lk(1.8),(.10,.08,.08),bias=B,taper=(.1,.1)); 
                # outer wing + upper flicks
                G.stroke(E(np.array([(1.30,.52),(1.56,.44),(1.80,.52)])),lk(3.4 if detail>1 else 2.2),(.14,.10,.10),taper=(0,.7),bias=B,n=12)
                G.stroke(E(np.array([(1.35,.45),(1.46,.28),(1.50,.08)])),lk(3. if detail>1 else 1.6),(.30,.19,.17),taper=(0,.7),bias=B,n=12)
                if detail>1 or k<=1:
                    for (x,y,dx,dy) in ((1.16,1.02,.24,.17),(.62,1.30,.10,.25)): G.stroke(E(np.array([(x-.12,y-.02),(x+dx*.4,y+dy*.35),(x+dx,y+dy)])),lk(4.0 if detail>1 else 2.),(.12,.09,.09),taper=(0,.8),bias=B,n=12)
                if detail>1:
                    rs=np.random.RandomState(3)
                    for i in range(46):
                        a=rs.uniform(0,.94); i0=int(a*47); L_=rs.randint(4,10); i1=min(47,i0+L_); w0=rs.uniform(.1,.9); G.stroke(E(lerp(lb[i0:i1+1],lt[i0:i1+1],w0)),1.2,tuple(np.array([.45,.33,.28])*rs.uniform(.5,1.05)),a=.6,taper=(.4,.4),bias=B)
                    for i in range(6): G.stroke(E(np.array([(-.62-.05*i,1.04-.09*i),(-.80-.035*i,.86-.10*i),(-.92-.02*i,.60-.08*i)])),1.8,(.30,.19,.165),taper=(.2,.7),bias=B,n=10)
                    for (x,y) in ((.95,-.62),(1.12,-.42),(.72,-.84),(.45,-.98)): G.stroke(E(np.array([(x,y),(x+.06,y-.10)])),1.7,(.35,.24,.2),taper=(0,.6),bias=B,n=6)
                # lid crease
                G.stroke(E(np.array([(.95,1.62),(.45,1.76),(-.1,1.78),(-.55,1.62),(-.78,1.42)])),lk(1.6),(.45,.30,.26),bias=B,n=30,a=.9)
                G.poly(E(np.array([(-.10,1.80),(-.45,1.72),(-.72,1.56),(-.84,1.34),(-.66,1.44),(-.38,1.60)])),(.968,.80,.715),bias=B)
        else:
            top=np.array([(1.12,.06),(.72,.31),(.60,.20),(.22,.05),(-.24,-.02),(-.66,.03),(-.95,.13),(-1.2,-.04)]); bot=np.array([(-.95,-.12),(-.70,-.27),(-.45,-.36),(-.11,-.42),(.14,-.36),(.53,-.42),(.43,-.29),(.60,-.16),(.90,-.21),(.77,-.10)])
            G.poly(E(np.vstack([spline(top[1:],30),bot,top[:1]])),(.20,.15,.14),bias=B)
            for q in ([(1.12,.06),(.92,.16),(.72,.31)],[(-1.2,-.04),(-1.05,.02),(-.90,.12)]): G.stroke(E(np.array(q)),lk(1.5),(.30,.21,.19),bias=B,n=10)
            for (x,y,dx,dy) in ((.35,-.36,.10,-.10),(.12,-.38,.05,-.12),(-.25,-.40,.0,-.10),(-.55,-.33,-.03,-.09)): G.stroke(E(np.array([(x,y),(x+dx,y+dy)])),lk(2.),(.20,.15,.14),taper=(0,.7),bias=B,n=8)
            G.stroke(E(np.array([(-.11,.29),(-.49,.31),(-1.03,.47)])),lk(1.7),(.45,.32,.28),bias=B,n=20,a=.85)
        # brows
        if brow>0:
            t=np.linspace(0,1,40); bc=spline(np.array([(1.45,2.42),(.75,2.82),(.05,3.03),(-.42,3.03),(-.78,2.92)] if detail>1 else [(1.30,2.40),(.72,2.86),(.05,3.10),(-.38,3.10),(-.70,2.98)]),40); th=.085*np.sin(np.clip(t*1.15,0,1)*pi*.92)**.8*np.interp(t,[0,.4,.85,1],[.5,1.1,1.05,.25])
            up_=bc+np.c_[0*t,th]; dn_=bc-np.c_[0*t,th*.35]; cb=np.array((.940,.850,.745)); BB=B if browb is None else browb
            if color>0: G.ovgrid(np.stack([E(dn_),E(up_)]),cb,a=color*brow,bias=BB)
            else: G.ovgrid(np.stack([E(dn_),E(up_)]),(.985,.87,.80),a=.6,bias=B)
            G.stroke(E(up_),lk(1.6),(.36,.27,.2),bias=BB,taper=(.1,.1),a=brow); G.stroke(E(dn_),lk(1.4),(.42,.32,.24),bias=BB,taper=(.1,.1),a=brow)
    # nose + mouth
    nz=ez-nd+ndz; NX=lambda x,z,o=.0006:FP(np.asarray(x,float)+ndx,z,o)
    if detail>1:
        G.poly(NX(*(np.array(spline(np.array([(-.0068,nz+.003),(-.004,nz+.0085),(-.0004,nz+.0105),(.0006,nz+.004),(-.0002,nz-.001),(-.004,nz-.0005)]),30,closed=True)).T),.001),(1,.985,.955),bias=B)
        if carve>.0: G.poly(NX(*(np.array(spline(np.array([(.0008,nz+.008),(.0055,nz+.004),(.004,nz-.0005),(.0006,nz)]),20,closed=True)).T),.001),(.984,.85,.78),a=carve,bias=B)
    else: G.poly(NX(-.0040+.0030*np.cos(np.linspace(0,6.1,16)),nz+.0045+.0044*np.sin(np.linspace(0,6.1,16)),.001),(1,.985,.955),a=.9,bias=B)
    G.stroke(NX(np.array([.0002,.0004,.0002]),np.array([nz-.0002,nz-.0014,nz-.0028]),.001),lk(3.6 if detail>1 else 2.6),(.12,.08,.08),taper=(.25,.25),bias=B,n=8)
    mz=ez-md+mdz; x=np.linspace(-1,1,50)
    yy=mz-.0042*(1-np.abs(x)**2.0)*smile
    prof_=np.interp(np.abs(x),[0,.2,.75,.92,1],[.35,.4,.75,1.4,.6])
    if carve<=0:
        for g0,g1 in ((-1.,-.13),(1.,.15)):
            q=np.linspace(g0,g1,30); G.stroke(FP(mdx+q*mw,mz-.0042*(1-np.abs(q)**2.0)*smile,.001),lk(3.4),(.16,.09,.08),bias=B,wprof=np.interp(np.linspace(0,1,30),[0,.10,.22,.7,1],[.9,1.35,.85,.55,.2]))
    else:
        o=.0014*np.interp(np.abs(x),[0,.8,.95,1],[.2,.7,1.4,.2]); 
        G.stroke(FP(x*mw,yy+o,.001),1.9,(.25,.15,.13),bias=B,taper=(0,0)); G.stroke(FP(x*mw,yy-o,.001),1.9,(.25,.15,.13),bias=B,taper=(0,0),dash=(.006,.002))
    if detail>1: G.poly(FP(*(np.array([(-.0105,mz-.0050),(-.004,mz-.0052),(.004,mz-.0052),(.0105,mz-.0050),(.006,mz-.0072),(0,mz-.0078),(-.006,mz-.0072)]).T),.001),(.988,.845,.785),a=.6*(1 if carve<=0 else 0),bias=B); G.stroke(FP(np.array([-.0026,-.0004]),np.full(2,mz-.0064),.001),4.2,(1,.97,.95),bias=B,a=.9,n=6)
    G.xf=old

# ------------------------------------------------------------------ hair
def lock(G,pts,w,mat='hair',th=.35,out=None,n=44,nu=14,line=None,strands=2,seed=0,col=(.42,.32,.21),tip=.02,root=1.,wp=None,gloss=0.,bias=0.,sw=1.35,tw=None,edge=0.):
    """flattened tapered hair clump. pts control points, w max width, out: outward dir(s) for flat side"""
    c=spline(np.asarray(pts,float),n); t=np.linspace(0,1,n)
    if wp is None: wp=np.interp(t,[0,.12,.45,.75,.92,1],[root*.65,root*.9,1,.78,.36,tip])
    else: wp=np.interp(t,np.linspace(0,1,len(wp)),wp)
    T=nrm(np.gradient(c,axis=0)); o=np.broadcast_to(np.asarray(out,float) if out is not None else np.array([0,-1.,0]),c.shape); o=o-T*np.sum(o*T,-1,keepdims=True)
    # keep the frame continuous
    A=np.zeros_like(c); a=nrm(o[0])
    for i in range(n):
        q=o[i]; q=q if np.linalg.norm(q)>.12 else a; q=nrm(q); q=q if q@a>-.2 else a; a=nrm(a*.6+q*.4); a=nrm(a-T[i]*(a@T[i])); A[i]=a
    S=np.cross(A,T); hw=w*wp/2; ph=np.linspace(0,2*pi,nu,endpoint=False); 
    sec=np.c_[np.cos(ph),np.sin(ph)]
    P=c[:,None]+S[:,None]*(hw[:,None]*sec[None,:,0])[...,None]+A[:,None]*(np.minimum(hw*th,w*th*.5)[:,None]*np.sign(sec[None,:,1])*np.abs(sec[None,:,1])**.8)[...,None]
    fl=np.sum(gridN(P,True)*(P-c[:,None]))<0
    lid=G.grid(P,M[mat],closed=True,flip=fl,line=line,gloss=gloss,bias=bias)
    rs=np.random.RandomState(seed)
    for i in range(strands):
        x=rs.uniform(-.55,.55); a0=rs.uniform(.02,.45); a1=min(a0+rs.uniform(.25,.6),.97); i0,i1=int(a0*(n-1)),int(a1*(n-1))
        if i1-i0<4: continue
        q=c+S*(hw*x)[:,None]+A*(hw*th*np.sqrt(1-x*x)+.0006)[:,None]; G.stroke(q[i0:i1],sw,col,taper=(.35,.5),bias=.0035,a=.85)
    if edge>0:       # one drawn contour per clump, fading towards the crown
        for sg_,a0,a1 in ((rs.choice([-1,1]),rs.uniform(.30,.50),.985),):
            i0,i1=int(a0*(n-1)),int(a1*(n-1)); q=c+S*(hw*.93*sg_)[:,None]+A*(hw*th*.38+.0008)[:,None]; G.stroke(q[i0:i1],edge,(.30,.22,.15),taper=(.55,.08),bias=.004,a=.95)
    return c,S,A
def ahoge(G,xf,base,sway=0.,s=1.0,curl=1.0,flip=1,line=None):
    G.xf,old=xf,G.xf; f=flip
    pts=np.array([(0,0,0),(.010*f,0,.030),(.006*f,0,.055),(-.018*f,-.003,.073),(-.046*f,-.005,.070),(-.066*f,-.006,.049)])*s
    pts[:,0]+=sway*np.linspace(0,1,6)**1.5; pts=pts+np.asarray(base)
    lock(G,pts,.024*s,th=.5,out=(0,-1,0),n=50,strands=1,wp=[.22,.62,.95,1.0,.72,.42,.03],line=line)
    G.xf=old
