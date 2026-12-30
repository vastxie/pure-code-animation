"""Hand-drawn contour -> inflated 3D clump. All coordinates are typed in by hand on a 1200-px-wide study scale (sc=.5 of the 600 scale)."""
from common import *
INKH=(.24,.18,.125); SHH=(.898,.792,.668); HLH=(1.,.985,.95)
def fitn(P,n):
    P=np.asarray(P,float); return resample(spline(P,max(60,n*2)),n) if len(P)>2 else resample(P,n)
class Draw:
    def __init__(s,G,cam,d,mat='hairm',ink=INKH,shade=SHH,sc=.5,sw=2.7,dz=.010,line=None,cast=False,off=(0.,0.),lw_mat=None):
        s.G,s.cam,s.d,s.mat,s.ink,s.shade,s.sc,s.sw,s.dz,s.cast,s.off=G,cam,d,mat,ink,shade,sc*K,sw,dz,cast,np.asarray(off,float)
        if line is None: G.group(); line=G.piece()
        s.line=line; s.rs=np.random.RandomState(1); s.ps=cam.px_size(d)*s.sc
    def W(s,P,d): P=np.asarray(P,float)+s.off; return s.cam.unpix(P[...,0]*s.sc,P[...,1]*s.sc,d)
    def surf(s,A,B,z,bulge,bias=0.,nu=20,cap=.05,mat=None,line=None,ridge=None):
        """loft between two contours A,B (n,2)"""
        n=len(A); u=np.linspace(0,1,nu)[None]; hw=np.linalg.norm(B-A,axis=1)/2*s.ps; b=np.minimum(hw*bulge,cap)[:,None]; uu=.5-.5*np.cos(u*pi)
        P2=A[:,None]*(1-uu[...,None])+B[:,None]*uu[...,None]; h=b*np.sqrt(np.clip(1-(2*uu-1)**2,0,1))
        if ridge is not None: h=h+ridge(uu,np.linspace(0,1,n)[:,None])*hw[:,None]
        D=s.d-z*s.dz-h; P=s.W(P2,D); N=gridN(P,False); fl=np.sum(N*(s.cam.eye-P))<0
        s.G.grid(P,M[mat or s.mat],flip=fl,line=s.line if line is None else line,bias=np.broadcast_to(bias(uu,np.linspace(0,1,n)[:,None]) if callable(bias) else bias,uu.shape if uu.shape[0]==n else (n,nu)),cast=s.cast); return P
    def mass(s,base,L,R,z=0.,b=.12,n=110,nu=56,t0=.45,ct=(1,1),e0=(0.,0.),w=1.,mat=None,line=None,cap=.045,tap=(.25,.05),pw=1.6):
        """one body of hair whose root follows a drawn hairline `base` (left -> right) and whose sides are the contours L,R (root -> tip)"""
        A,B=fitn(L,n),fitn(R,n); u=(.5-.5*np.cos(np.linspace(0,1,nu)*pi)); c=fitn(base,200); q=np.linspace(0,1,200); c=np.stack([np.interp(u,q,c[:,k]) for k in (0,1)],-1); t=np.linspace(0,1,n)
        # every column starts where the span between both contours reaches the hairline
        ch=A[:,None]*(1-u[None,:,None])+B[:,None]*u[None,:,None]; ts=np.zeros(nu)
        for j in range(1,nu-1):
            k=np.argmax(ch[:,j,1]<=c[j,1]) if (ch[:,j,1]<=c[j,1]).any() else 0; ts[j]=t[k]
        ts=np.convolve(np.pad(ts,2,'edge'),np.ones(5)/5,'valid'); ts[0]=ts[-1]=0; TC=ts[None]+(1-ts[None])*t[:,None]; at=lambda K,T:np.stack([np.interp(T,t,K[:,k]) for k in (0,1)],-1)
        P2=at(A,TC)*(1-u[None,:,None])+at(B,TC)*u[None,:,None]; P2=P2+(c-P2[0])[None]*(np.clip(1-t/t0,0,1)**pw)[:,None,None]; hw=np.linalg.norm(B-A,axis=1)/2*s.ps; h=np.minimum(hw*b,cap)[:,None]*np.sqrt(np.clip(1-(2*u-1)**2,0,1))[None]
        P=s.W(P2,s.d-z*s.dz-h); N=gridN(P,False); fl=np.sum(N*(s.cam.eye-P))<0; s.G.grid(P,M[mat or s.mat],flip=fl,line=s.line if line is None else line,cast=s.cast)
        if ct[0]: s.edge(A,z,w*ct[0],e0[0],1.,tap)
        if ct[1]: s.edge(B,z,w*ct[1],e0[1],1.,tap)
    def pale(s,pts,w=1.,a=.75): s.i(pts,w,12,tap=(.5,.5),a=a,col=(.88,.86,.82))
    def edge(s,A,z,w=1.,t0=0.,t1=1.,tap=(.35,.06),a=1.,col=None):
        n=len(A); i0,i1=int(t0*(n-1)),int(t1*(n-1))+1
        if i1-i0<4: return
        s.G.stroke(s.W(A[i0:i1],s.d-z*s.dz-.004),s.sw*w,col or s.ink,taper=tap,bias=.0045,a=a)
    def m(s,L,R,z=0.,b=.25,ct=(1,1),n=90,sh=0.,t0=(0.,0.),t1=(1.,1.),tap=(.25,.05),w=1.,mat=None,line=None,cap=.05):
        """clump between a left and a right contour, both root -> tip"""
        A,B=(fitn(L,n),fitn(R,n)) if len(L)!=len(R) else (spline(np.asarray(L,float),n),spline(np.asarray(R,float),n))
        s.surf(A,B,z,b,mat=mat,line=line,cap=cap,bias=(lambda u,t:-.7*np.clip((u-1+sh*np.sin(np.clip(t,0,1)*pi)**.6)*8,0,1)) if sh>0 else 0.,nu=28)
        if ct[0]: s.edge(A,z,w*ct[0],t0[0],t1[0],tap)
        if ct[1]: s.edge(B,z,w*ct[1],t0[1],t1[1],tap)
        return A,B
    def c(s,pts,w,wp=(.8,1.,.9,.6,.03),z=0.,b=.5,ct=(1,1),n=70,sh=0.,t0=(0.,0.),tap=(.25,.05),lw=1.,mat=None,line=None):
        """tapered lock along a centre line; w in study px"""
        c=fitn(pts,n); t=np.linspace(0,1,n); hw=np.interp(t,np.linspace(0,1,len(wp)),wp)*w/2; k=np.ones(7)/7; hw=np.convolve(np.pad(hw,3,'edge'),k,'valid'); hw[-1]=wp[-1]*w/2
        T=np.gradient(c,axis=0); T/=np.maximum(np.linalg.norm(T,axis=1,keepdims=True),1e-6); N=np.c_[T[:,1],-T[:,0]]; A=c+N*hw[:,None]; B=c-N*hw[:,None]
        s.surf(A,B,z,b,mat=mat,line=line,nu=16,bias=(lambda u,t:-.7*np.clip((u-1+sh*np.sin(np.clip(t,0,1)*pi)**.6)*8,0,1)) if sh>0 else 0.)
        if ct[0]: s.edge(A,z,lw*ct[0],t0[0],.99,tap)
        if ct[1]: s.edge(B,z,lw*ct[1],t0[1],.99,tap)
        return A,B
    def fan(s,guides,n=8,z=0.,zs=1.,wk=2.0,wp=None,sh=.45,seed=0,lw=1.,rng=None,flip=1,b=.16,ph=0.,ct=1,wmin=26,jit=.25,last=True,locks=None,lines=2.2,tip=.34,own=None):
        """a broad sweep of hair spanned by hand-drawn guide curves (root -> tip): a few big overlapping locks, flowing inner lines and
        long shade leaves along the lower side of each lock. Guides that end at the frame border are carried on beyond it."""
        rs=np.random.RandomState(seed); m=80; na=72
        def ext(g):
            g=np.asarray(g,float); p,q=g[-1],g[-2]; out=p[0]<45 or p[0]>1155 or p[1]>2090 or p[1]<10
            if not out: return g
            d=(p-q)/max(np.linalg.norm(p-q),1e-6); return np.vstack([g,p+d*70])
        Q=np.array([fitn(ext(g),m) for g in guides]); C=np.stack([spline(Q[:,i],na) if len(Q)>2 else resample(Q[:,i],na) for i in range(m)],1)     # (na,m,2)
        t=np.linspace(0,1,m); nl=locks or max(2,int(round(n/2.6))); cut=np.linspace(0,1,nl+1); cut[1:-1]+=rs.uniform(-jit,jit,nl-1)/nl
        def smp(f,tt):
            f=np.clip(f,0,1)*(na-1); g=np.clip(tt,0,1)*(m-1); i0=np.minimum(f.astype(int),na-2); j0=np.minimum(g.astype(int),m-2); a_=(f-i0)[...,None]; b_=(g-j0)[...,None]
            return (C[i0,j0]*(1-a_)+C[i0+1,j0]*a_)*(1-b_)+(C[i0,j0+1]*(1-a_)+C[i0+1,j0+1]*a_)*b_
        for k in range(nl):
            f0,f1=cut[k],cut[k+1]; fc=(f0+f1)/2; hw=(f1-f0)/2; e=C[int(fc*(na-1)),-1]; vis=25<e[0]<1175 and 5<e[1]<2125; ln=rs.uniform(.93,1.) if vis else 1.
            w=np.where(t>1-tip,np.clip(1-(np.maximum(t-1+tip,0)/tip)**1.7,0,1),1.) if vis else np.ones(m); ov=(.10+.10*t)*hw if k<nl-1 else 0*t       # slides under the next lock
            u=.5-.5*np.cos(np.linspace(0,1,22)*pi); lo=fc-hw*w; hi=fc+hw*w+ov*w; f=lo[:,None]*(1-u)+hi[:,None]*u; P2=smp(f,(t*ln)[:,None]+0*f)
            wd=np.linalg.norm(P2[:,-1]-P2[:,0],axis=1)*s.ps/2; h=np.minimum(wd*b,.035)[:,None]*np.sqrt(np.clip(1-(2*u-1)**2,0,1))[None]; zz=z+zs*k/max(nl-1,1)
            P=s.W(P2,s.d-zz*s.dz-h); N=gridN(P,False); fl=np.sum(N*(s.cam.eye-P))<0; s.G.grid(P,M[s.mat],flip=fl,line=s.line,cast=s.cast); eye=s.cam.eye
            def on(uu,tt,lift):                                                                    # point on this lock, lifted towards the eye
                g=np.clip(tt,0,1)*(m-1); j0=np.minimum(g.astype(int),m-2); b_=(g-j0)[...,None]; x=np.interp(uu,u,np.arange(22)); i0=np.minimum(x.astype(int),20); a_=(x-i0)[...,None]
                p=(P[j0,i0]*(1-a_)+P[j0,i0+1]*a_)*(1-b_)+(P[j0+1,i0]*(1-a_)+P[j0+1,i0+1]*a_)*b_; d=eye-p; return p+d/np.linalg.norm(d,axis=-1,keepdims=True)*lift
            # shade leaves hugging the lower border, sometimes one more inside
            for q in range(2):
                if q==1 and rs.rand()>.55 or sh<=0: continue
                a0=rs.uniform(.02,.22) if q==0 else rs.uniform(.25,.5); a1=rs.uniform(.72,1.) if q==0 else a0+rs.uniform(.25,.4); tt=np.linspace(a0,min(a1,1),44); g=np.linspace(0,1,44); w_=(np.sin(g*pi)**.75)*(sh*rs.uniform(.75,1.25))*(1. if q==0 else .5)
                base=(1. if flip>0 else 0.) if q==0 else rs.uniform(.35,.6); sg=-1. if flip>0 else 1.; v=np.linspace(0,1,8); U=np.clip(base+sg*w_[:,None]*v[None],0,1); s.G.ovgrid(on(U,tt[:,None]+0*U,.0030),s.shade,a=1.,bias=.0045)
            if ct:
                ed=np.linspace(0,1,m); s.G.stroke(on(0*ed+.004,ed,.004),s.sw*lw*(1.1 if k==0 else rs.uniform(.8,1.05)),s.ink,taper=(.35 if k==0 else .3,.04),bias=.0045)
                if last or k<nl-1: s.G.stroke(on(0*ed+.996,ed,.004),s.sw*lw*(1.1 if k==nl-1 else .9),s.ink,taper=(.35,.04),bias=.0045)
                for q in range(int(lines+rs.rand())):
                    a0=rs.uniform(.03,.42); a1=min(1.,a0+rs.uniform(.35,.75)); ed=np.linspace(a0,a1,48); u0=rs.uniform(.14,.86); dr=rs.uniform(-.16,.16); s.G.stroke(on(np.clip(u0+dr*(ed-a0),.04,.96),ed,.004),s.sw*lw*rs.uniform(.5,.95),s.ink,taper=(.45,.40),bias=.0045)
        return C
    def fringe(s,top,L,R,bot,z=4.,b=.018,w=1.,wl=.9,wr=1.,n=36,tl=(.45,.05),tr=(.35,.05),mat=None):
        """bangs as one sheet: columns fall from the parting line `top` to a hand-drawn jagged lower edge `bot` (list of smooth pieces meeting in cusps)"""
        sg=[]
        for g in bot:
            g=np.asarray(g,float); l=np.sum(np.linalg.norm(np.diff(g,axis=0),axis=1)); sg.append(fitn(g,max(8,int(l/5))))
        path=np.vstack(sg); L_,R_=fitn(L,n),fitn(R,n); t=np.linspace(0,1,n)[:,None]; ch=lambda K:K-(K[0]+(K[-1]-K[0])*t); Lb,Rb=ch(L_),ch(R_); T=fitn(top,100)
        u=np.clip((path[:,0]-path[0,0])/(path[-1,0]-path[0,0]),0,1); q=np.linspace(0,1,100); root=np.stack([np.interp(u,q,T[:,k]) for k in (0,1)],-1); ln=np.linalg.norm(path-root,axis=1); a_=(ln/np.linalg.norm(L_[-1]-L_[0]))[None,:,None]; b_=(ln/np.linalg.norm(R_[-1]-R_[0]))[None,:,None]; U=u[None,:,None]; t=t[...,None]
        P2=root[None]*(1-t)+path[None]*t+Lb[:,None]*a_*(1-U)**1.4+Rb[:,None]*b_*U**1.4; h=b*np.sin(np.clip(t[...,0]*1.05,0,1)*pi)**.7*np.sqrt(np.clip(1-(2*u[None]-1)**4,0,1)); P=s.W(P2,s.d-z*s.dz-h); N=gridN(P,False); fl=np.sum(N*(s.cam.eye-P))<0; s.G.grid(P,M[mat or s.mat],flip=fl,line=s.line,cast=s.cast)
        if wl: s.edge(L_,z+b/s.dz,w*wl,0.,1.,tl)
        if wr: s.edge(R_,z+b/s.dz,w*wr,0.,1.,tr)
        for g in sg: s.edge(g,z+.6,w,0.,1.,(.22,.12))
    def i(s,pts,w=1.,z=9.,tap=(.35,.35),a=1.,col=None):
        c=fitn(pts,max(20,len(pts)*8)); s.G.stroke(s.W(c,s.d-z*s.dz-.004),s.sw*w,col or s.ink,taper=tap,bias=.0045 if z<9 else .5,a=a)
    def leaf(s,pts,w,z=9.,col=None,a=1.,wp=(0,.7,1.,.75,0)):
        c=fitn(pts,40); t=np.linspace(0,1,40); hw=np.interp(t,np.linspace(0,1,len(wp)),wp)*w/2; T=np.gradient(c,axis=0); T/=np.maximum(np.linalg.norm(T,axis=1,keepdims=True),1e-6); N=np.c_[T[:,1],-T[:,0]]; u=np.linspace(-1,1,7)[:,None,None]
        s.G.ovgrid(s.W(c[None]+N[None]*hw[None,:,None]*u,s.d-z*s.dz-.003),col or s.shade,a=a,bias=.0045 if z<9 else .5)
    def sh(s,L,R,z=9.,a=1.,col=None,tp=(.30,.30)):
        """flat shade shape between two hand-drawn borders"""
        A,B=fitn(L,48),fitn(R,48); t=np.linspace(0,1,48); q=(ss(0,tp[0],t) if tp[0] else 1.)*(ss(1.,1-tp[1],t) if tp[1] else 1.); m_=(A+B)/2; q=np.broadcast_to(q,(48,))[:,None]; A=m_+(A-m_)*q; B=m_+(B-m_)*q; u=np.linspace(0,1,9)[:,None,None]; s.G.ovgrid(s.W(A[None]*(1-u)+B[None]*u,s.d-z*s.dz-.003),col or s.shade,a=a,bias=.0045 if z<9 else .5)
    def h(s,pts,w,z=9.,a=.8): s.leaf(pts,w,z,HLH,a)
    def jag(s,pts,l=16,step=12,ang=70,z=9.,w=.8,seed=0,jit=.35,side=1):
        """short root hatching along the hairline"""
        rs=np.random.RandomState(seed); c=fitn(pts,200); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))]; q=np.arange(0,L[-1],step)
        for x in q:
            x=x+rs.uniform(-.4,.4)*step; p=np.array([np.interp(x,L,c[:,0]),np.interp(x,L,c[:,1])]); p2=np.array([np.interp(x+4,L,c[:,0]),np.interp(x+4,L,c[:,1])]); T=(p2-p)/max(np.linalg.norm(p2-p),1e-6)
            a=math.radians(ang*side*rs.uniform(1-jit,1+jit)); d=np.array([T[0]*math.cos(a)-T[1]*math.sin(a),T[0]*math.sin(a)+T[1]*math.cos(a)]); r=l*rs.uniform(.6,1.3); s.i(np.array([p-d*r*.35,p+d*r*.25,p+d*r*.65]),w,z,tap=(.1,.7))
    def area(s,segs,z=0.,b=7.,mat=None,w=1.,ct=None,line=None,step=6.,grid=15.,tau=16.,tap=(.0,.0)):
        """closed outline made of smooth pieces that meet in corners -> inflated clump (constrained Delaunay mesh, height grows with the distance to the border).
        ct: ink weight per piece (None = all, 0 = no line)"""
        from mathutils.geometry import delaunay_2d_cdt
        from mathutils import Vector
        sg=[]
        for g in segs:
            g=np.asarray(g,float); l=np.sum(np.linalg.norm(np.diff(g,axis=0),axis=1)); sg.append(fitn(g,max(3,int(l/step)+1)))
        P=np.vstack([q[:-1] for q in sg]); keep=np.linalg.norm(P-np.roll(P,1,0),axis=1)>.6; P=P[keep]; n=len(P); lo,hi=P.min(0),P.max(0)
        gx,gy=np.meshgrid(np.arange(lo[0]+grid/2,hi[0],grid),np.arange(lo[1]+grid/2,hi[1],grid*.87)); gx[1::2]+=grid/2; Q=np.c_[gx.ravel(),gy.ravel()]; A,B=P,np.roll(P,-1,0); e=B-A; L=np.maximum((e**2).sum(1),1e-9)
        def dist(X):
            if len(X)==0: return np.zeros(0)
            r=X[:,None]-A[None]; t=np.clip((r*e[None]).sum(-1)/L[None],0,1); return np.linalg.norm(r-t[...,None]*e[None],axis=-1).min(1)
        ins=(((A[None,:,1]>Q[:,None,1])!=(B[None,:,1]>Q[:,None,1]))&(Q[:,None,0]<(B[None,:,0]-A[None,:,0])*(Q[:,None,1]-A[None,:,1])/np.where(np.abs(B[None,:,1]-A[None,:,1])<1e-9,1e-9,B[None,:,1]-A[None,:,1])+A[None,:,0])).sum(1)%2==1
        Q=Q[ins]; Q=Q[dist(Q)>grid*.35] if len(Q) else Q; X=np.vstack([P,Q]) if len(Q) else P
        r=delaunay_2d_cdt([Vector(p) for p in X.tolist()],[],[list(range(n))],1,1e-4); V=np.array([(v.x,v.y) for v in r[0]]); F=np.array([f for f in r[2] if len(f)==3],int)
        h=b*s.ps*(1-np.exp(-dist(V)/tau)); W=s.W(V,s.d-z*s.dz-h); a_,b_,c_=W[F[:,0]],W[F[:,1]],W[F[:,2]]; fl=np.sum(np.cross(b_-a_,c_-a_)*(s.cam.eye-a_),1)<0; F=np.where(fl[:,None],F[:,::-1],F); mt=mat or s.mat; mt=mt+'_t' if mt+'_t' in M else mt
        s.G.mesh(W,F,M[mt],line=s.line if line is None else line,cast=s.cast)
        for k,q in enumerate(sg):
            wk=1. if ct is None else ct[k]
            if wk: s.edge(q,z+.4,w*wk,0.,1.,tap)
    def poly_(s,c,r,col,z=5.):
        a=np.linspace(0,2*pi,18)[:-1]; c=np.asarray(c,float)
        if c.ndim==2: c=c[0]
        s.G.poly(s.W(np.c_[c[0]+r*s.kk*np.cos(a),c[1]+r*s.kk*np.sin(a)],s.d-z*s.dz-.004),col,bias=.0045)
    kk=1.
    def torus(s,c,ro,ri,z=2.):
        c=np.asarray(c,float).ravel(); a=np.linspace(0,2*pi,48,endpoint=False); v=np.linspace(0,1,9); r=np.array([[ (ri[k]+(ro[k]-ri[k])*x)*s.kk for x in v] for k in (0,1)]); P2=np.stack([c[0]+r[0][:,None]*np.cos(a)[None],c[1]+r[1][:,None]*np.sin(a)[None]],-1); h=(np.sin(v*pi)**.7)[:,None]*(ro[0]-ri[0])*s.kk*s.ps*.45
        P=s.W(P2,s.d-z*s.dz-h); N=gridN(P,True); s.G.grid(P,M[s.mat],closed=True,flip=np.sum(N*(s.cam.eye-P))<0,line=s.line)
        for r_ in (ri,ro): q=np.linspace(0,2*pi,49); s.edge(np.c_[c[0]+r_[0]*s.kk*np.cos(q),c[1]+r_[1]*s.kk*np.sin(q)],z,1.05,0.,1.,(0,0))
    def frame(s,O_,I_,z=2.):
        """flat bevelled rectangular ring between two quads"""
        den=lambda Q:np.vstack([lerp(np.asarray(Q[i],float),np.asarray(Q[(i+1)%4],float),np.linspace(0,1,14,endpoint=False)[:,None]) for i in range(4)]); o,i=den(O_),den(I_); v=np.linspace(0,1,7)[:,None,None]; P2=i[None]*(1-v)+o[None]*v; h=(np.sin(v[...,0]*pi)**.6)*6*s.ps
        P=s.W(P2,s.d-z*s.dz-h); N=gridN(P,True); s.G.grid(P,M[s.mat],closed=True,flip=np.sum(N*(s.cam.eye-P))<0,line=s.line)
        for q in (o,i): s.edge(np.vstack([q,q[:1]]),z,1.05,0.,1.,(0,0))
    def fur(s,pts,step=19,amp=8,z=6.,w=.9,seed=0,side=1,skip=.12):
        """broken saw-tooth where short hair meets skin: long strokes hug the line, short ones flick back"""
        rs=np.random.RandomState(seed+5); c=fitn(pts,400); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))]; T=np.gradient(c,axis=0); T/=np.maximum(np.linalg.norm(T,axis=1,keepdims=True),1e-6); N=np.c_[T[:,1],-T[:,0]]*side; at=lambda x,K:np.array([np.interp(x,L,K[:,0]),np.interp(x,L,K[:,1])]); x=0.
        while x<L[-1]-4:
            d=step*rs.uniform(.7,1.35); 
            if rs.rand()>skip:
                a=at(x,c)-at(x,N)*amp*rs.uniform(.1,.5); b=at(min(x+d*1.25,L[-1]),c)+at(min(x+d*1.25,L[-1]),N)*amp*rs.uniform(.4,1.2); m_=(a+b)/2-at(x+d*.6,N)*amp*.12; s.i([a,m_,b],w*rs.uniform(.75,1.15),z,tap=(.12,.55))
                if rs.rand()<.5: e=at(min(x+d*.98,L[-1]),c)-at(min(x+d,L[-1]),N)*amp*.35; s.i([b,(b+e)/2,e],w*.75,z,tap=(.2,.3))
            x+=d

class Rec:
    """records drawing calls so neighbouring drawings with the same structure can be blended"""
    def __init__(s): s.q=[]
    def __getattr__(s,n):
        if n.startswith('__'): raise AttributeError(n)
        return lambda *a,**k:s.q.append((n,a,k))
def _mp(x,T):
    if isinstance(x,np.ndarray): return T(x)
    if isinstance(x,list) and x and isinstance(x[0],tuple) and len(x[0])==2: return T(x)
    if isinstance(x,list) and x and isinstance(x[0],(list,np.ndarray)): return [_mp(g,T) for g in x]
    return x
def play(r,D,off=(0,0),sc=1.,piv=(0,0)):
    piv=np.asarray(piv,float); T=lambda P:(np.asarray(P,float)-piv)*sc+piv+np.asarray(off,float)
    for n,a,k in r.q: getattr(D,n)(*[_mp(x,T) for x in a],**k)
def _mx(x,y,t):
    if isinstance(x,np.ndarray) or (isinstance(x,list) and x and isinstance(x[0],tuple) and len(x[0])==2):
        if len(x)!=len(y): n=max(len(x),len(y))*3; x,y=fitn(x,n),fitn(y,n)
        return lerp(np.array(x,float),np.array(y,float),t)
    if isinstance(x,list) and x and isinstance(x[0],(list,np.ndarray)): return [_mx(g,h,t) for g,h in zip(x,y)]
    return lerp(x,y,t) if isinstance(x,(int,float)) and isinstance(y,(int,float)) else x
def mix(A,B,t):
    R=Rec()
    for (n,a,k),(n2,b,k2) in zip(A.q,B.q):
        assert n==n2,(n,n2); R.q.append((n,[_mx(x,y,t) for x,y in zip(a,b)],k))
    return R
