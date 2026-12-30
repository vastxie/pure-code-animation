from geo import *
from mats import M
INK=(0.10,0.07,0.06)
def onsurf(P,u,v,off=0.0,N=None,closed=True):
    """bilinear sample of grid P[nv,nu,3]; u in [0,1) around, v in [0,1] along"""
    nv,nu=P.shape[:2]; u,v=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float))
    x=(u%1.0)*nu if closed else np.clip(u,0,1)*(nu-1); y=np.clip(v,0,1)*(nv-1)
    i=np.minimum(np.floor(y).astype(int),nv-2); j=np.floor(x).astype(int); fy=(y-i)[...,None]; fx=(x-j)[...,None]
    j1=(j+1)%nu if closed else np.minimum(j+1,nu-1); j=j%nu if closed else np.minimum(j,nu-1)
    s=lambda A:(A[i,j]*(1-fx)+A[i,j1]*fx)*(1-fy)+(A[i+1,j]*(1-fx)+A[i+1,j1]*fx)*fy
    r=s(P)
    if off: r=r+nrm(s(gridN(P,closed) if N is None else N))*off
    return r

def fold_bump(x, up=0.5, dn=5.0): return np.where(x>0, np.exp(-up*x*x), np.exp(-dn*x*x))

def bow(G,c,R,s=1.0,mat='boot',swing=0.,limp=0.,gloss=0.):
    """ribbon bow; R columns: right, up, outward"""
    c=np.asarray(c,float); R=np.asarray(R)
    W=lambda p:c+(np.asarray(p,float)*s)@R.T
    def loop(sgn,ang,L=0.034):
        t=np.linspace(0,1,26); a=np.radians(ang)
        out=[]
        for q,sg in ((t,1),):
            x=L*np.sin(pi*q)**0.8*0.98; y=0.0105*np.sin(2*pi*q)*(0.6+0.8*np.sin(pi*q)); z=0.006+0.004*np.sin(pi*q)
            p=np.c_[sgn*(x*cos(a)-y*sin(a)*sgn*0-0*y), x*np.sin(a)+y, z]
            out=p
        nrmv=np.c_[-np.gradient(out[:,1])*0, np.gradient(out[:,0])*0, np.zeros(26)]
        wd=0.004+0.017*np.sin(pi*t)**0.7
        # band: width along outward direction with tilt so that the inside of the loop is visible
        T=nrm(np.gradient(out,axis=0)); wdir=nrm(np.array([0.25*sgn,0.45,1.0])); 
        P=np.stack([W(out+wdir*wd[:,None]*k) for k in (-0.5,-0.2,0.1,0.5)],1)
        G.grid(P,M[mat],back=M['bootin'] if mat=='boot' else M[mat],gloss=gloss,line=G.piece())
    def tail(pts,w0,w1):
        q=spline(np.array(pts),22); t=np.linspace(0,1,22); T=nrm(np.gradient(q,axis=0)); sd=nrm(np.c_[T[:,1],-T[:,0],np.full(22,0.25*np.sign(pts[-1][0]) if pts[-1][0] else .2)])
        w=lerp(w0,w1,t)[:,None]
        P=np.stack([W(q+sd*w*k+np.array([0,0,0.0015*(1-4*k*k)])) for k in (-.5,-.17,.17,.5)],1)
        G.grid(P,M[mat],back=M[mat],gloss=gloss,line=G.piece())
    sw=swing
    tail([(0,0,.003),(-.007+sw*.3,-.02,.009),(-.011+sw,-.045,.007),(-.016+sw*1.6,-.066,.006)],.007,.017)
    tail([(0,0,.003),(.006+sw*.3,-.016,.010),(.013+sw,-.034,.010),(.016+sw*1.6,-.05,.008)],.007,.016)
    for sgn,ang in ((-1,-14),(1,-20)):
        t=np.linspace(0,1,30); a=np.radians(ang-limp*50); L=.036
        # teardrop loop outline as a flattened, slightly open ring
        x=L*np.sin(pi*t)**0.75; y=0.0095*np.sin(2*pi*t)*(0.5+np.sin(pi*t)*.8); 
        px=sgn*(x*cos(a)-y*sin(a)); py=x*sin(a)+y; z=.007+.006*np.sin(pi*t)
        q=np.c_[px,py,z]; wd=(.005+.014*np.sin(pi*t)**.8)[:,None]; dirn=nrm(np.array([.30*sgn,.25,1.]))
        P=np.stack([W(q+dirn*wd*k) for k in (-.5,-.17,.17,.5)],1)
        G.grid(P,M[mat],back=M['bootin'] if mat=='boot' else M[mat],gloss=gloss,line=G.piece())
        # filled front face of loop
        cc=np.array([px.mean(),py.mean(),.006]); G.mesh(np.vstack([W(q-dirn*wd*.42),W(cc)]),np.r_[[[i,(i+1)%30,30] for i in range(30)],[[(i+1)%30,i,30] for i in range(30)]],M[mat],N=np.broadcast_to(R[:,2],(31,3)),gloss=gloss)
    G.ball(W((0,0,.008)),(.0075*s,.0085*s,.0075*s),M[mat],R=R,gloss=gloss)

def boot(G, ankle, shin, footR, side=1, L=0.315, s=1.0, seed=0, goo=0.0, gloss=0.0, bow_on=1.0, cuff_t=1.0, slouch=1.0, cuff_tilt=(0,0),
         bow_ang=None, swing=0., top_open=True, rng_phase=0., mat='boot', lean=0.0, hl=None, hlc=(1,.95,.90), hlw=9., fs=1.0, hlv=.26):
    """ankle: world pos of ankle centre (0.07 above sole); shin: unit dir ankle->knee; footR columns: right(x), back(+y), up.
    side=+1 : character's left (bow on +x side)"""
    ankle=np.asarray(ankle,float); shin=nrm(shin); fx,fy,fz=footR[:,0],footR[:,1],footR[:,2]
    m=M[mat]; G.group()
    # ---------------- foot
    org=ankle-fz*0.066*s                    # sole reference point below ankle
    FW=lambda p: org+(np.asarray(p,float)*np.array([fs**.5,fs,1.])*s)@footR.T
    n=34; t=np.linspace(0,1,n)
    y=lerp(0.050,-0.150,t)
    hw=np.interp(t,[0,.05,.15,.3,.5,.7,.85,.95,1],[.004,.022,.034,.037,.037,.043,.0415,.029,.004])
    top=np.interp(t,[0,.05,.15,.33,.45,.6,.75,.88,.96,1],[.055,.080,.088,.086,.079,.066,.057,.050,.038,.020])
    hw=spline(hw,n) if False else np.convolve(np.r_[hw[0],hw,hw[-1]],[.25,.5,.25],'valid'); top=np.convolve(np.r_[top[0],top,top[-1]],[.25,.5,.25],'valid')
    ek=np.maximum(1-np.abs(2*t-1)**9,0)**.5; hw=hw*ek
    lift=0.020*ss(.62,.30,t); bot=lift+0.004
    cen=np.c_[side*0.004*np.sin(pi*t),y,(top+bot)/2]; ry=(top-bot)/2*ek; cen[:,2]=bot+ry*.9+.001
    th=np.linspace(0,2*pi,40,endpoint=False)
    c_,s_=cos(th),sin(th); pw=np.where(s_>0,1.0,0.55)
    X=np.sign(c_)*np.abs(c_)**0.85; Z=np.sign(s_)*np.abs(s_)**pw
    P=np.stack([cen[:,0,None]+hw[:,None]*X, np.broadcast_to(cen[:,1,None],(n,40)), cen[:,2,None]+ry[:,None]*Z],-1)
    if goo>0: 
        d=nrm(P-cen[:,None])*((pnoise(th[None],t[:,None]*5+rng_phase,5,seed)-.4)*.03*goo)[...,None]; P=P+d
    Pw=FW(P); Nf=gridN(Pw,True)
    fl=np.sum(Nf*(Pw-FW(cen)[:,None]))<0
    lid=G.piece()
    G.grid(Pw,m,closed=True,flip=fl,gloss=gloss,line=lid)
    # vamp crease strokes and heel counter stitching
    if goo<.35:
        # arc across the toe
        for vv,u0,u1,w in ((.70,.13,.40,1.9),(.735,.17,.30,1.6)):
            u=np.linspace(u0,u1,14); G.stroke(onsurf(Pw,u,vv+.02*np.sin((u-u0)/(u1-u0)*pi)),w,INK,taper=(.4,.4),bias=.006)
        u=np.full(12,.02); G.stroke(onsurf(Pw,np.linspace(.0,.06,12),np.linspace(.27,.33,12)),1.5,INK,a=.8,dash=(.008,.004),taper=(0,0),bias=.006)
        G.stroke(onsurf(Pw,np.linspace(.5,.44,12),np.linspace(.27,.33,12)),1.5,INK,a=.8,dash=(.008,.004),taper=(0,0),bias=.006)
    # sole plate
    k=48; ph=np.linspace(0,2*pi,k,endpoint=False); 
    tt=0.5-0.5*cos(ph); yy=lerp(0.054,-0.156,tt); sg=np.where(np.sin(ph)>=0,1,-1)
    ww=np.interp(tt,[0,.15,.3,.5,.7,.85,1],[.036,.039,.0395,.038,.046,.045,.040])*np.maximum(1-np.abs(2*tt-1)**5,0)**.5
    lf=0.020*ss(.60,.34,tt)
    ox=side*0.004*np.sin(pi*tt)+sg*ww
    rowsS=np.stack([np.c_[ox*.97,yy,lf+.0105],np.c_[ox,yy,lf+.009],np.c_[ox,yy,lf+.001],np.c_[ox*.97,yy,lf]])
    cen2=np.array([0,-.04,0.0])
    ms=M['sole'] if mat=='boot' else m
    Ps=FW(np.concatenate([np.broadcast_to(rowsS[0].mean(0),(1,k,3)),rowsS,np.broadcast_to(rowsS[-1].mean(0),(1,k,3))])); 
    # centre-line caps follow the lift curve
    Ps[0]=FW(np.c_[np.zeros(k),yy,lf+.0125]); Ps[-1]=FW(np.c_[np.zeros(k),yy,lf])
    fl=np.sum(gridN(Ps[1:5],True)*(Ps[1:5]-FW(cen2)))<0; G.grid(Ps,ms,closed=True,flip=fl,line=G.piece())
    # heel block
    hy=np.linspace(0,2*pi,28,endpoint=False); hx_=.0365*np.sign(cos(hy))*np.abs(cos(hy))**.6; hyv=.026+.024*np.sign(sin(hy))*np.abs(sin(hy))**.7
    rw=np.stack([np.c_[hx_*0,hyv*0+.026,np.zeros(28)],np.c_[hx_*.93,(hyv-.026)*.93+.026,np.zeros(28)],np.c_[hx_,hyv,np.full(28,.021)],np.c_[hx_*0,hyv*0+.026,np.full(28,.021)]])
    Ph=FW(rw); fl=np.sum(gridN(Ph[1:3],True)*(Ph[1:3]-FW(np.array([0,.026,.01]))))<0; G.grid(Ph,ms,closed=True,flip=fl,line=G.piece())
    # ---------------- shaft
    ns=190; nu=120; v=np.linspace(0,1,ns)
    ax=nrm(lerp(fz,shin,0.35)); 
    b0=ankle-fz*.022*s-fy*.006*s; p1=ankle+ax*.045*s; p3=ankle+shin*L*s; Lc=L
    path=spline(np.array([b0,p1,ankle+shin*L*.42*s+fy*lean,ankle+shin*L*.7*s,p3]),ns)
    ref=nrm(fx-shin*(fx@shin)); fr=frames(path,ref); T,A,B=fr
    rad=np.interp(v,[0,.12,.3,.5,.75,1.],[.043,.043,.0435,.045,.048,.052])*s
    th=np.linspace(0,2*pi,nu,endpoint=False)[None]; vv=v[:,None]
    D=np.zeros((ns,nu)); DZ=np.zeros((ns,nu))
    rs=np.random.RandomState(seed+7)
    Rm=.045*s; per=2*pi*Rm; X=th*Rm+np.zeros_like(vv); Y=vv*L*s+np.zeros_like(th)
    # rolls: alternating diagonal valleys stacked up the shaft
    def ring_c(z0,tl,ph,a0,a1,n=16):
        a=np.linspace(a0,a1,n); return np.c_[a*Rm,(z0+tl*np.sin(a-ph))*s]
    q=rng_phase*.25
    cr=[]
    for (z0,tl,ph,a0,a1,d,shw,sd) in [(.026,.010,0.3+q,-2.6,1.2,.012,.013,-1),(.050,.022,2.2,.5,4.2,.012,.018,-1),(.070,.022,.4+q,-2.7,.7,.012,.018,-1),
              (.097,.024,2.4,.9,4.0,.0115,.020,-1),(.117,.022,.7-q,-2.3,.7,.0105,.016,-1),(.146,.022,2.5,1.1,3.8,.009,.016,-1),(.166,.018,.8,-1.8,.5,.006,.012,-1)]:
        o=rs.uniform(-.5,.5); cr.append(dict(c=ring_c(z0+rs.uniform(-.004,.004),tl,ph+o*.5,a0+o,a1+o),d=1.3*d*s*slouch*(1-goo*.4),w=.0105*s,sh=shw*s,side=sd,over=.003*s*slouch,k=.42))
    D,DZ,Bi=crease_field(X,Y,cr,per)
    low=ss(.62,.28,vv); D=D+(.0145*low*slouch+.003*np.sin(vv*40+th*1.0+seed)*low)*s
    D/=s; DZ/=s
    if goo>0:
        q=pnoise(th+vv*5+rng_phase,vv*7-rng_phase*2,6,seed+3); D+=goo*(np.abs(q-.5)*-.05+.012)
        D+=goo*.010*np.abs(np.sin(2*th+vv*16+rng_phase*3))
    D=D*s; DZ=DZ*s
    ring=A[:,None]*cos(th)[...,None]+B[:,None]*sin(th)[...,None]
    P=path[:,None]+ring*(rad[:,None]+D)[...,None]*np.array(1.0)+T[:,None]*DZ[...,None]
    # slightly elliptical (deeper front/back)
    lid=G.piece(); Pin=P
    G.grid(P,m,closed=True,line=lid,gloss=gloss,bias=Bi*(1-.5*goo))
    for c in cr: G.stroke(onsurf(P,c['_C'][:,0]/per,c['_C'][:,1]/(L*s)),3.1,INK,taper=(.45,.45),bias=.0045,a=1-goo*.5)
    if goo<.35:
        # seam lines down the shaft (both sides)
        for u0 in (.0,.5):
            vs=np.linspace(.30,.93,40); G.stroke(onsurf(P,u0+.012*np.sin(vs*20),vs),1.5,INK,a=.85,dash=(.016,.007),taper=(0,0),bias=.004)
    # ---------------- cuff
    if cuff_t>0:
        nr=60; u=np.linspace(0,1,nr); topc=path[-1]+T[-1]*.045*s; H=.100*cuff_t*s
        a_=np.linspace(0,2*pi,nu,endpoint=False)
        bowth=0. if side>0 else pi
        if bow_ang is not None: bowth=bow_ang
        # profile (r, z) : inside bottom -> rim -> hem -> back under
        pr=spline(np.array([(.050,-.12),(.054,-.05),(.0605,-.004),(.0655,.004),(.0715,.0005),(.0715,-.026),(.0695,-.055),(.0725,-.082),(.0735,-.0885),(.0670,-.0855),(.052,-.080)]),nr)
        r=pr[:,0]; z=pr[:,1]*np.where(pr[:,1]<0,cuff_t,1)
        outer=np.clip((np.linspace(0,1,nr)-.32)/.45,0,1)
        wav=.0045*sin(2*a_+seed)+.003*sin(3*a_+seed*2.1)
        R_=(r[:,None]+outer[:,None]*wav[None]*1.0+ .0022*sin(5*a_+seed)[None]*outer[:,None])*s
        # tuck near the bow
        dth=np.angle(np.exp(1j*(a_-bowth))); tuck=np.exp(-(dth/.28)**2)
        R_-=outer[:,None]*tuck[None]*.007*s*bow_on
        Zz=(z[:,None]-outer[:,None]*(.005*sin(a_*2+seed*1.7)+.010*tuck*bow_on)[None]*np.where(outer>.9,1,outer)[:,None])*s
        tilt=cuff_tilt[0]*cos(a_)+cuff_tilt[1]*sin(a_); Zz=Zz+(tilt*.05*s)[None]+(.003*sin(2*a_+1+seed)+.002*sin(3*a_+seed))[None]*s
        if goo>0: R_+=goo*.012*s*(pnoise(a_[None],np.linspace(0,4,nr)[:,None]+rng_phase,6,seed+9)-.4); Zz+=goo*.02*s*(pnoise(a_[None],np.zeros((nr,1))+rng_phase,5,seed+4)-.5)
        TT,AA,BB=T[-1],A[-1],B[-1]
        ringt=AA*cos(a_)[:,None]+BB*sin(a_)[:,None]
        P=topc+ringt[None]*R_[...,None]+TT*Zz[...,None]
        kr=int(nr*.215)
        g_in=G.piece(); g_out=G.piece()
        G.grid(P[1:kr+1],M['bootin'] if mat=='boot' else m,closed=True,flip=True,line=g_in,back=M['bootin'] if mat=='boot' else m)
        # dents on the cuff body: shading bias
        bias=.0-.10*np.exp(-((np.angle(np.exp(1j*(a_-bowth-2.6)))/.22)**2))[None]*outer[:,None]
        G.grid(P[kr:],m,closed=True,flip=True,line=g_out,gloss=gloss,bias=np.broadcast_to(bias[kr:],P[kr:].shape[:2]))
        G.cuff=P[kr:]; Pc=P[kr:]
        if goo<.35:
            uu=np.linspace(0.0,1.0,150); vh=.60
            G.stroke(onsurf(Pc[:,::1],uu,vh,-.0008,closed=True),1.6,INK,a=.9,dash=(.013,.006),taper=(0,0),bias=.004)
        if hl is not None:
            hd=np.asarray(hl,float); a0=math.atan2(hd@BB,hd@AA); 
            q=np.linspace(a0-.62,a0+.42,30); G.stroke(onsurf(Pc,q/(2*pi),hlv+.05*np.sin((q-a0+.62)/1.04*pi),.0006),hlw,hlc,taper=(.5,.5),bias=.006)
        if bow_on>0:
            cc=onsurf(Pc,bowth/(2*pi),.42); out=nrm(AA*cos(bowth)+BB*sin(bowth)); up=TT; rt=np.cross(up,out)
            bow(G,cc+out*.002*s,np.stack([rt,up,out],1),s=s*bow_on*1.25,mat=mat,swing=swing,gloss=gloss)
    return path,fr
