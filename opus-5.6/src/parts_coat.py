from common import *
def fold_fn(phi,n=9,seed=0,jit=.8):
    rs=np.random.RandomState(seed+21); w=n*phi
    for k,a in ((1,.9),(2,.6),(3,.45)): w=w+jit*a*np.sin(k*phi+rs.uniform(0,6.3))
    s=np.sin(w); return np.sign(s)*np.abs(s)**.85, w
def skirt(G,xf,phi0,phi1,ztop,length,flare=.10,n=11,amp=.018,seed=0,nu=260,nv=90,top_off=.014,mat='coat',back='lining',drips=None,thick=0.,warp=None,hug=.6,pw=1.1,zmin=None,lines=True,gloss=0.,flare_fn=None,topwave=.004,lw=2.3,a_lines=.95,line_span=(.10,.97),vfold=.9,sway=None,group=True,bias=0.,shade=.22):
    """cloth panel hanging from the waist ring between azimuths phi0..phi1 (0 = front, + = character's left)"""
    if group: G.group()
    G.xf,old=xf,G.xf
    ph=np.linspace(phi0,phi1,nu); v=np.linspace(0,1,nv)[:,None]; fo,w=fold_fn(ph,n,seed)
    zt=ztop(ph) if callable(ztop) else np.full(nu,float(ztop)); L=length(ph) if callable(length) else np.full(nu,float(length))
    if drips is not None:   # list of (phi, half width, extra length)
        e=np.zeros(nu)
        for (pc,pw_,le) in drips: e=np.maximum(e,le*np.sqrt(np.clip(1-((ph-pc)/pw_)**2,0,1))**.8)
        L=L+e
    zt=zt+topwave*np.sin(w*1.7+1); z=zt[None]-L[None]*v
    a0,b0=prof(np.clip(zt,.76,1.2)); a,b=prof(np.clip(z,.80,1.2)); se=.014*ss(.93,.89,z); hgx=np.maximum.accumulate(a+top_off+se,axis=0); hgy=np.maximum.accumulate(b+top_off+se,axis=0)
    fl=(flare_fn(ph) if flare_fn is not None else np.full(nu,flare))[None]*np.clip(v*L[None]/.6,0,3)**pw
    rx=np.maximum(hgx*hug+(1-hug)*(a0+top_off),0)+fl; ry=np.maximum(hgy*hug+(1-hug)*(b0+top_off),0)+fl
    A=amp*np.clip(v*1.15,0,1)**vfold*np.clip(L[None]/.35,0.15,1.6)
    r_=fo[None]*A
    if thick>0:
        dist=(1-v)*L[None]; r_=r_+thick*np.sqrt(np.clip(1-(1-np.clip(dist/(thick*3.5),0,1))**2,0,1))
    P=np.stack([(rx+r_)*np.sin(ph),-(ry+r_)*np.cos(ph),z],-1)
    if sway is not None: P=P+sway(ph[None],v)
    if warp is not None: P=warp(P,ph,v)
    if zmin is not None:
        P[...,2]=np.maximum(P[...,2],zmin)
    bias=bias-shade*np.clip((-fo[None]-.15)/.5,0,1)*np.clip(v*2.2,0,1)
    lid=G.grid(P,M[mat],back=M[back],line=G.piece(),gloss=gloss,flip=True,bias=bias)
    N=gridN(P,False)
    if lines:
        c=np.sin(w); k0=[i for i in range(2,nu-2) if c[i]<c[i-1] and c[i]<=c[i+1]]; rs=np.random.RandomState(seed+2)
        for i in k0:
            v0=rs.uniform(line_span[0],line_span[0]+.35); v1=rs.uniform(max(v0+.25,.6),line_span[1]); q=P[int(v0*(nv-1)):int(v1*(nv-1))+1,i]
            if len(q)>4: G.stroke(q,lw,INK,taper=(.4,.5),bias=.008,a=a_lines)
    G.xf=old
    return P,w
def tube_roll(G,pts,r,flat=.7,mat='coat',back='lining',seed=0,ref=(0,0,1),n=120,nu=30,line=None,grooves=3,phase=0.,wr=.25,lw=2.2,gloss=0.):
    """bunched roll of fabric (hood / collar) with lengthwise grooves"""
    c=spline(np.asarray(pts,float),n); t=np.linspace(0,1,n); r=np.interp(t,np.linspace(0,1,len(r)),r) if np.ndim(r) else np.full(n,r)
    rs=np.random.RandomState(seed); ph=rs.uniform(0,6,6)
    def disp(th,s): return r[:,None]*(wr*np.sin(3*th+4*s*pi+ph[0])*.5+wr*.6*np.sin(5*th-6*s*pi+ph[1])*.5+.12*np.sin(9*s*pi+ph[2]))
    P=tubepts(c,r,r*flat,ref=ref,nu=nu*2,disp=disp); lid=G.piece() if line is None else line
    G.grid(P,M[mat],closed=True,back=M[back],line=lid,gloss=gloss)
    for k in range(grooves):
        th0=rs.uniform(0,2*pi); s0=rs.uniform(.05,.4); s1=s0+rs.uniform(.25,.5); s=np.linspace(s0,min(s1,.96),40); G.stroke(onsurf(P,(th0+rs.uniform(-1.2,1.2)*(s-s0)/(s1-s0))/(2*pi),s,.0006),lw,INK,taper=(.4,.5),bias=.005,a=.95)
    return P
