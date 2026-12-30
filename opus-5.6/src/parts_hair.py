from common import *
HLINE=lambda th:np.interp(np.abs(th),[0,.35,.8,1.10,1.32,1.55,1.9,2.15,2.5,pi],[.865,.86,.80,.70,.57,.50,.45,.20,.04,.02])     # hairline height by azimuth
HC=(.42,.32,.21)
def ep(H,th,phi,s=1.):
    """point on the smooth hair dome (ellipsoid round the skull), phi in degrees from the crown"""
    th=np.asarray(th,float); ph=np.radians(np.asarray(phi,float)); th,ph,s=np.broadcast_arrays(th,ph,np.asarray(s,float)); b=np.where(np.cos(th)<0,.150,.136); return H(np.stack([.146*s*np.sin(ph)*np.sin(th),.010-b*s*np.sin(ph)*np.cos(th),.123+.152*s*np.cos(ph)],-1))
def rise(P,h,g): P=np.array(P); P[...,2]+=.22*np.asarray(g)*ss(.40,.95,np.asarray(h,float)); return P
def hp(H,th,h,g,ex=1.): return H(rise(head_pts(np.asarray(th,float),np.asarray(h,float),g),h,g)*np.array([ex,1.,1.]))
def make_locks(seed=1,n=34):
    rs=np.random.RandomState(seed); L=[]
    for i in range(n):          # long back / side curtain, s: -1 her right .. +1 her left
        s=-1+2*(i+.5)/n; s=np.sign(s)*abs(s)**.85; lay=i%3
        L.append(dict(s=s,lay=lay,w=rs.uniform(.062,.088),ph=rs.uniform(0,6.3),wn=rs.uniform(1.4,2.0),am=rs.uniform(.022,.036),end=rs.uniform(-.045,.035),r=rs.uniform(0,1),cu=rs.uniform(.6,1.2)))
    return L
LOCKS=make_locks()
def swing(P,t,lag,lift,out,axis=np.zeros(3)):
    """trail the free ends behind a spin : rotate about the body axis, fling outward and up"""
    a=lag*np.clip((t-.18)/.82,0,1)**1.15; c,s=np.cos(a),np.sin(a); x,y=P[:,0]-axis[0],P[:,1]-axis[1]; k=1+out*np.clip((t-.2)/.8,0,1)**1.3
    return np.c_[(x*c-y*s)*k+axis[0],(x*s+y*c)*k+axis[1],P[:,2]+lift*np.clip((t-.2)/.8,0,1)**1.5]
def lock_down(L,H,t,length=1.,spread=1.):
    """settled path of one long lock"""
    s=L['s']; th=(pi-abs(s)*1.62)*(1 if s>=0 else -1); g=.075+.03*(L['lay']==0)
    k=1.-.035*L['lay']; a=[ep(H,th*.9,3,.965),ep(H,th*.96,34,k),ep(H,th,62,k),ep(H,th,90,k*1.02),ep(H,th,116,k*1.16)]
    y0=.150-.055*abs(s); b=[(s*.212,y0-.01,1.235),(s*.262*spread,y0+.02,1.10),(s*.318*spread,y0+.02,.96),(s*.362*spread,y0+.01,.835+L['end']),(s*.335*spread,y0,.755+L['end']),(s*.330*spread+.022*np.sign(s)*L['cu'],y0-.01,.705+L['end'])]
    c=spline(np.array(a+[np.array(x) for x in b]),len(t)*2); c=resample(c,len(t)*2); c=c[:max(6,int(len(c)*length))]; c=resample(c,len(t))
    w=L['am']*1.5*ss(.32,.62,t)*np.sin(t*2*pi*2.5+s*2.6+.5*np.sin(L['ph'])); d=np.array([1.,0,0]) if abs(s)<.9 else np.array([.8,-.3*np.sign(s),0]); c=c+d*w[:,None]; c[:,2]+=.5*np.abs(w)*0
    return c
def lock_up(L,H,t,hgt,tw=0.,ph=0.):
    """flame : from the hairline over the skull to a twisting column above the head"""
    s=L['s']; th=(pi*.98-(L['r']*.25+abs(s))*2.45)*(1 if s>=0 else -1); th=np.clip(th,-pi,pi); h0=float(HLINE(th)); m=len(t); f=min(1.,hgt/.30); wild=L['lay']==2 and hgt>.3
    q=[hp(H,th,lerp(h0,.995,x),.020+(.010+.065*f)*np.sin(x*2.2)) for x in (0,.25,.55)]; top=hp(H,0.,1.,.03); r=(.060 if not wild else .115)*(1-.25*L['r'])
    a=ph+s*2.4; hh=hgt*(1-.45*abs(s)-.20*L['r']) if not wild else hgt*(.35+.5*L['r']); e=[top+np.array([np.sin(a)*r*.95,np.cos(a)*r*.6,.040*f])]
    for x in (.35,.62,.85,1.):
        rr=r*(1-x)**.6*1.1+(.05*x**2 if wild else 0); e.append(top+np.array([np.sin(a+x*2.2+tw)*rr+.050*np.sin(x*4.6+ph*1.4)*x*f,np.cos(a+x*2.2+tw)*rr*.7,hh*x+.02]))
    return resample(spline(np.array(q+e),m*2),m)
def lock_spread(L,H,t,R=.42,ph=0.,up=.18):
    """radial burst whose ends hook upward and curl"""
    s=L['s']; sg=1. if s>=0 else -1.; q=np.clip(abs(s)*.95+.10*np.sin(L['ph']*5),0,1); m=len(t); th=sg*lerp(2.7,1.70,q); root=hp(H,th*.75,lerp(.97,.50,q),.05)
    a0=math.radians(lerp(2,120,q**1.35)+14*np.sin(L['ph']*3)); a1=math.radians(lerp(34,0,q)); cu=math.radians(lerp(90,230,L['r']))*(1 if L['lay']!=1 else -.75); n=m*2; u=np.linspace(0,1,n)
    a=a0+a1*ss(0,.40,u)-cu*ss(.38,1.02,u)+.22*np.sin(u*6+L['ph']+ph); ln=R*lerp(1.30,.80,q)*(.75+.45*L['r']); st=ln/n; x=np.cumsum(np.sin(a))*st*sg; z=np.cumsum(np.cos(a))*st; y=.05*u+.05*np.sin(L['ph']*2)*u
    c=root+np.c_[x,y,z]; c=np.vstack([hp(H,sg*.25,.985,.045)[None],c[n//14:]]); return resample(spline(c[::6],n),m)
def hair(G,H,st):
    """st: up, spr (0..1 blend weights), hgt, length, lag, lift, out, phase, bangs, cap, ahoge, sway, front (hairline mode), side, wind"""
    g=dict(up=0.,spr=0.,hgt=.4,length=1.,lag=0.,lift=0.,out=0.,phase=0.,bangs=1.,cap=1.,ahoge=1.,sway=0.,side=1.,wind=(0,0,0),spread=1.,R=.42,ah=dict(),strands=3,sw=1.5,grow=1.,strays=1.,zmin=None,aflip=1); g.update(st); t=np.linspace(0,1,54); wind=np.asarray(g['wind'],float)
    G.group(); g0=G.gid; LL=G.piece()
    # ---- skull cap
    if g['cap']>0:
        nu=150; th=np.linspace(-pi,pi,nu,endpoint=False); v=np.linspace(0,1,34)[:,None]; h0=HLINE(th)+(.006*np.sin(th*26) if g['bangs']<.5 else 0); gr=lerp(.012,.070,v**.6)*g['cap']*(1 if g['bangs']>.5 else .5); HV=h0[None]+(1-h0[None])*v
        if g['bangs']>.5:
            ph0=np.degrees(np.arccos(np.clip((h0*HH-.123)/.152,-1,1))); D_=ep(H,th[None],ph0[None]*(1-v),.955); B0=H(head_pts(th[None],HV,.02)); q_=ss(0,.22,v)[...,None]; P=B0*(1-q_)+D_*q_
        else: P=H(rise(head_pts(th[None],HV,gr),HV,gr))
        G.grid(P,M['hair'],closed=True,line=LL)
        rs=np.random.RandomState(8)
        for i in range(26):
            a=rs.uniform(-pi,pi); 
            if abs(a)<.9 and g['bangs']>.5: continue
            x=np.linspace(rs.uniform(.45,.7),rs.uniform(.0,.3),24); G.stroke(ep(H,np.full(24,a)+.06*np.sin(x*4),lerp(80,8,x),1.006) if g['bangs']>.5 else hp(H,np.full(24,a)+.06*np.sin(x*4),float(HLINE(a))+(1-float(HLINE(a)))*x,.045),g['sw'],HC,taper=(.6,.4),bias=.006,a=.85)
    # ---- long locks
    for i,L in enumerate(LOCKS):
        c=np.zeros((54,3)); wu,ws_=g['up'],g['spr']; wd=1-wu-ws_
        if wd>0: d=lock_down(L,H,t,g['length'],g['spread']); d=swing(d,t,g['lag']*(1+.12*np.sin(L['ph'])),g['lift']*(1+.35*np.sin(L['ph']*2)),g['out']); d=d+wind*(t[:,None]**1.7)*(1+.25*np.sin(L['ph']*3)); d[:,2]+=(g['lag']!=0 or g['lift']!=0)*.018*np.sin(t*9+L['ph']+g['phase'])*t; c+=wd*d
        if wu>0: c+=wu*lock_up(L,H,t,g['hgt'],ph=g['phase'])
        if ws_>0: c+=ws_*lock_spread(L,H,t,g['R'],g['phase'])
        if g['zmin'] is not None: c[:,2]=np.maximum(c[:,2],g['zmin'])
        ctr=H(np.array([0,.0,.13])); o=c-np.array([ctr[0]*.6,0.0,0]); o[:,2]=0; o[:,1]+=.05
        lock(G,c,L['w']*(1. if wd>.5 else (.92 if wu>.5 else .74)),th=.42,out=o+np.array([0,-.02 if wd>.5 else -.25,0]),n=54,nu=12,line=LL,strands=g['strands'],seed=i,sw=g['sw'],col=HC,edge=1.3*g['sw'],wp=[.35,.85,1.,1.,.95,.92,.80,.50,.04] if ws_<.5 else [.35,.8,1.,1.,.9,.72,.52,.30,.03],bias=-.10*(L['lay']==1))
    # ---- side locks that hook under the jaw
    if g['side']>0:
        for sg in (1,-1):
            for k,(w,z1,xo) in enumerate(((.042,-.020,.004),)):
                a=[ep(H,sg*1.75,40,.95),ep(H,sg*1.85,75,.96),H(np.array([sg*.128,.045,.075])),H(np.array([sg*.128,.036,.025])),H(np.array([sg*.116,.020,-.010])),H(np.array([sg*.092,.004,-.024])),H(np.array([sg*.066,-.008,-.010]))]
                c=spline(np.array(a),44); tt=np.linspace(0,1,44); c=swing(c,tt*.6,g['lag']*.5,g['lift']*.3,0.)+wind*.30*(tt[:,None]**2)
                lock(G,c,w*1.15,th=.45,out=(sg*.45,-1.,0),n=44,line=G.piece(),strands=1,seed=60+k,sw=g['sw'],col=HC,wp=[.35,.8,1.,1.,.95,.72,.40,.04])
    # ---- bangs
    if g['bangs']>0:
        b=g['bangs']; part=.012
        B_=[(-1.30,.44,.036),(-1.05,.49,.036),(-.80,.55,.036),(-.52,.47,.038),(-.30,.52,.032),(-.10,.455,.032),(.10,.50,.030),(.34,.45,.036),(.62,.50,.038),(.92,.46,.038),(1.22,.42,.038)]
        I0=Rigid(); order=[5,4,6,3,7,2,8,1,9,0,10]
        for j in order[::-1]:
            te,he,w=B_[j]; phs=np.array([10,30,50,68]); zt=np.array([he+.045,he-.012]); tk=np.interp(phs,[10,30,50,68],[te*.45,te*.70,te*.86,te*.95]); tk[0]+=.10*np.sign(te+.01)*(-1 if j in (4,6) else .6); q=np.vstack([ep(I0,tk,phs,.995),head_pts(np.array([te,te*1.02]),zt,np.array([.150 if abs(te)>.9 else .120,.080]))]); bu=np.clip(b,0,1); qu=head_pts(np.array([te*.2,te*.45,te*.8,te,te*1.1,te*1.15]),np.array([.90,.93,.98,.995,.995,.99]),np.array([.05,.09,.18,.34,.52,.62]))+np.array([[0,0,0],[0,-.01,.0],[0,-.02,.0],[.03*te,-.02,.01],[.06*te,-.02,.0],[.09*te,-.01,-.02-.03*abs(te)]]); q=lerp(qu,q,bu); q[-1,2]+=.03*np.sin(bu*pi); c=H(spline(q,40)); tt=np.linspace(0,1,40); c=c+wind*.10*(tt[:,None]**3)
            lock(G,c,w*1.42,th=.40,out=(c-H(np.array([0,.03,.12]))),n=40,line=LL,strands=1,seed=80+j,sw=g['sw'],col=HC,wp=[.25,.60,.95,1.,.84,.60,.33,.03],edge=1.3*g['sw'])
    if g['ahoge']>0:
        A=dict(s=1.,flip=g['aflip'],sway=g['sway']); A.update(g['ah']); ahoge(G,H,(.004,-.004,.268),line=LL,**A)
        for i in range(9):      # soft shine on the crown
            a0=-.95+.075*i+(.42 if i>4 else 0); x=np.linspace(.80-.02*(i%3),.885-.015*((i*2)%3),8); G.stroke(ep(H,np.full(8,a0),lerp(62,40,(x-.76)/.13),1.012),g['sw']*(5.5 if i%2 else 3.5),(1,.985,.95),taper=(.5,.5),bias=.012,a=.75) if g['bangs']>.5 else None
    # flyaway hairs
    if g['strays']>0 and g['up']<.2 and g['spr']<.2:
        rs=np.random.RandomState(4)
        for i in range(8):
            s=rs.choice([-1,1])*rs.uniform(.75,1.); L=dict(LOCKS[i],s=s,end=rs.uniform(.0,.10)); c=lock_down(L,H,t,1.,g['spread']*1.08); c=swing(c,t,g['lag']*1.1,g['lift']*1.2,g['out']); c=c+wind*(t[:,None]**1.6)*1.15; G.stroke(c,g['sw']*2.0,(.30,.24,.18),taper=(.3,.6)); G.stroke(c,g['sw']*1.1,(.97,.90,.80),taper=(.3,.6),bias=.004)
def bald_rim(G,H,side=-1,a=1.):
    """white rim light on the left contour of the head"""
    for h0,h1,w in ((.62,.93,6.),(.50,.585,4.5),(.30,.40,4.)): h=np.linspace(h0,h1,26); G.stroke(H(head_pts(np.full(26,side*1.28)+side*.0,h,.004)),w,(1,1,1),taper=(.4,.4),bias=.01,a=a)
