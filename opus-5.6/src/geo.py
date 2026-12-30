"""Procedural geometry toolkit (numpy): grids, lofted tubes, straps, SDF blobs, ink strokes."""
import numpy as np, math
from numpy import sin, cos, pi
SSX = 2
def V3(*a): return np.array(a, float)
def nrm(v): v=np.asarray(v,float); return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)
def lerp(a,b,t): return a+(b-a)*t
def clamp01(x): return np.clip(x,0,1)
def ss(a,b,x):
    t=np.clip((np.asarray(x,float)-a)/(b-a),0,1); return t*t*(3-2*t)
def ease(t): t=np.clip(t,0,1); return t*t*(3-2*t)
def easeout(t,p=2.): t=np.clip(t,0,1); return 1-(1-t)**p
def key(t, *ks):
    """piecewise smooth interpolation: key(t,(t0,v0),(t1,v1)...)"""
    if t<=ks[0][0]: return np.asarray(ks[0][1],float)*1.0
    for (a,va),(b,vb) in zip(ks[:-1],ks[1:]):
        if t<=b:
            u=ease((t-a)/(b-a)); return np.asarray(va,float)*(1-u)+np.asarray(vb,float)*u
    return np.asarray(ks[-1][1],float)*1.0
def keyl(t,*ks): return np.interp(t,[k[0] for k in ks],[k[1] for k in ks])
def rot(axis, deg):
    a=math.radians(deg); x,y,z=nrm(axis); c,s=cos(a),sin(a); C=1-c
    return np.array([[c+x*x*C,x*y*C-z*s,x*z*C+y*s],[y*x*C+z*s,c+y*y*C,y*z*C-x*s],[z*x*C-y*s,z*y*C+x*s,c+z*z*C]])
RX=lambda d: rot((1,0,0),d); RY=lambda d: rot((0,1,0),d); RZ=lambda d: rot((0,0,1),d)

# --- value noise -----------------------------------------------------------
def _h(i,j,k=0):
    n=(i*374761393+j*668265263+k*1274126177)&0xffffffff
    n=((n^(n>>13))*1274126177)&0xffffffff
    return ((n^(n>>16))&0xffff)/65535.0
def noise2(x,y,seed=0):
    x,y=np.broadcast_arrays(np.asarray(x,float),np.asarray(y,float))
    i=np.floor(x).astype(np.int64); j=np.floor(y).astype(np.int64); f=x-i; g=y-j
    f=f*f*(3-2*f); g=g*g*(3-2*g)
    return (_h(i,j,seed)*(1-f)+_h(i+1,j,seed)*f)*(1-g)+(_h(i,j+1,seed)*(1-f)+_h(i+1,j+1,seed)*f)*g
def pnoise(th,y,per,seed=0):
    """noise periodic in th (radians) with `per` cells around"""
    x=np.asarray(th,float)/(2*pi)*per; x,y=np.broadcast_arrays(x,np.asarray(y,float))
    i=np.floor(x).astype(np.int64); j=np.floor(y).astype(np.int64); f=x-i; g=y-j
    f=f*f*(3-2*f); g=g*g*(3-2*g); a=np.mod(i,per); b=np.mod(i+1,per)
    return (_h(a,j,seed)*(1-f)+_h(b,j,seed)*f)*(1-g)+(_h(a,j+1,seed)*(1-f)+_h(b,j+1,seed)*f)*g

# --- curves ----------------------------------------------------------------
def spline(P, n, closed=False):
    """Catmull-Rom through points P, n samples, roughly uniform in parameter by chord length"""
    P=np.asarray(P,float); one=P.ndim==1
    if one: P=P[:,None]
    if closed: Q=np.vstack([P[-1],P,P[0],P[1]])
    else: Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]])
    m=len(Q)-3; t=np.linspace(0,m,n,endpoint=not closed); i=np.minimum(t.astype(int),m-1); u=(t-i)[:,None]
    a,b,c,d=Q[i],Q[i+1],Q[i+2],Q[i+3]
    r=0.5*((2*b)+(-a+c)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u**3)
    return r[:,0] if one else r
def resample(P,n):
    P=np.asarray(P,float); s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]); t=np.linspace(0,s[-1],n)
    return np.stack([np.interp(t,s,P[:,k]) for k in range(P.shape[1])],1)
def frames(path, ref):
    path=np.asarray(path,float); T=nrm(np.gradient(path,axis=0)); A=np.zeros_like(T)
    a=np.asarray(ref,float); a=nrm(a-T[0]*(a@T[0]))
    for i in range(len(T)):
        a=a-T[i]*(a@T[i]); a=a/max(np.linalg.norm(a),1e-9); A[i]=a
    B=np.cross(T,A); return T,A,B
def tubepts(path, rx, ry=None, ref=(1,0,0), nu=48, disp=None, fr=None, power=2.0, twist=None):
    path=np.asarray(path,float); n=len(path)
    rx=np.broadcast_to(np.asarray(rx,float),(n,)); ry=rx if ry is None else np.broadcast_to(np.asarray(ry,float),(n,))
    T,A,B=fr if fr is not None else frames(path,ref)
    th=np.linspace(0,2*pi,nu,endpoint=False); c,s=cos(th),sin(th)
    if power!=2.0:
        c=np.sign(c)*np.abs(c)**(2/power); s=np.sign(s)*np.abs(s)**(2/power)
    if twist is not None:
        tw=np.asarray(twist)[:,None]; c,s=cos(th[None]+tw),sin(th[None]+tw)
    else: c=np.broadcast_to(c,(n,nu)); s=np.broadcast_to(s,(n,nu))
    X=c*rx[:,None]; Y=s*ry[:,None]
    P=path[:,None]+A[:,None]*X[...,None]+B[:,None]*Y[...,None]
    if disp is not None:
        D=disp(th[None,:],np.linspace(0,1,n)[:,None]) if callable(disp) else disp
        dirv=nrm(A[:,None]*(X/np.maximum(rx[:,None],1e-6))[...,None]+B[:,None]*(Y/np.maximum(ry[:,None],1e-6))[...,None])
        P=P+dirv*np.broadcast_to(D,(n,nu))[...,None]
    return P
def gridN(P, closed):
    if closed: du=np.roll(P,-1,1)-np.roll(P,1,1)
    else: du=np.gradient(P,axis=1)
    dv=np.gradient(P,axis=0)
    N=np.cross(du,dv); l=np.linalg.norm(N,axis=-1)
    bad=l<1e-12
    if bad.any():
        # degenerate rows (tips): borrow neighbour rows
        for i in range(len(P)):
            if bad[i].any():
                j=min(max(i+(1 if i<len(P)//2 else -1),0),len(P)-1); N[i]=np.where(bad[i][:,None],N[j],N[i])
    return nrm(N)

def crease_field(X,Y,creases,per=None):
    """X,Y: physical param coordinates (m). creases: dicts(c=[(x,y)..], d=depth, w=falloff, sh=shade width, side=+-1, k=shade strength, over=lateral)
    returns inward displacement D (<=0), lateral shift along +Y, shading bias B"""
    D=np.zeros(X.shape); O=np.zeros(X.shape); B=np.zeros(X.shape)
    for c in creases:
        C=spline(np.asarray(c['c'],float),18) if len(c['c'])<18 else np.asarray(c['c'],float)
        c['_C']=C; n=len(C); best=np.full(X.shape,1e9); bt=np.zeros(X.shape); bs=np.zeros(X.shape)
        for i in range(n-1):
            a,b=C[i],C[i+1]; dx=X-a[0]; dy=Y-a[1]
            if per: dx=(dx+per/2)%per-per/2
            ex,ey=b-a; L=ex*ex+ey*ey+1e-12; h=np.clip((dx*ex+dy*ey)/L,0,1); qx=dx-h*ex; qy=dy-h*ey; d=np.hypot(qx,qy)
            m=d<best; best=np.where(m,d,best); bt=np.where(m,(i+h)/(n-1),bt); bs=np.where(m,np.sign(ex*dy-ey*dx),bs)
        t0,t1=c.get('tp',(.3,.3)); win=np.clip(bt/max(t0,1e-3),0,1)**.7*np.clip((1-bt)/max(t1,1e-3),0,1)**.7
        w=c.get('w',.01); D-=c.get('d',.004)*win*np.exp(-best/w)
        if c.get('over'): O-=c['over']*win*np.exp(-(best/(w*1.3))**2)*(bs*c.get('side',1)<0)
        sw=c.get('sh',0)
        if sw: B-=c.get('k',.55)*np.clip((sw*win-best)/(sw*.55)+.35,0,1)*(bs*c.get('side',1)>0)*(win>0.02)
        if c.get('hl'): B+=c['hl']*np.clip((sw*win-best)/(sw*.55),0,1)*(bs*c.get('side',1)<0)
    return D,O,B

class Geo:
    def __init__(s): s.S=[]; s.O=[]; s.gid=0; s.pid=0; s.xf=None
    # ---- ids: group = silhouette-level object, piece = part inside the group
    def group(s): s.gid+=1; s.pid=0; return s.gid
    def piece(s): s.pid+=1; return s.gid*64+min(s.pid,63)
    def lid(s,line):
        if line=='new' or line is None: return s.piece()
        return line
    def mesh(s,V,F,mat,back=None,line=None,N=None,bias=0.,gloss=0.,tint=(1,1,1),cast=True):
        V=np.asarray(V,float).reshape(-1,3); F=np.asarray(F,np.int64).reshape(-1,3); n=len(V)
        if N is None: N=vnormals(V,F)
        if s.xf is not None: N=s.xf.dirs(V,np.asarray(N,float).reshape(-1,3)); V=s.xf(V)
        a0=np.empty((n,4),np.float32); a0[:,0]=mat; a0[:,1]=mat if back is None else back; a0[:,2]=s.lid(line); a0[:,3]=np.asarray(bias,float).reshape(-1) if np.ndim(bias) else bias
        a1=np.empty((n,4),np.float32); a1[:,:3]=np.asarray(tint,float).reshape(-1,3) if np.ndim(tint)>1 else np.asarray(tint); a1[:,3]=np.asarray(gloss,float).reshape(-1) if np.ndim(gloss) else gloss
        s.S.append((V.astype(np.float32),F,np.asarray(N,np.float32).reshape(-1,3),a0,a1,cast)); return int(a0[0,2])
    def grid(s,P,mat,closed=False,flip=False,N=None,**k):
        nv,nu=P.shape[:2]
        if N is None: N=gridN(P,closed)
        if flip: N=-N
        F=gridF(nv,nu,closed,flip); return s.mesh(P.reshape(-1,3),F,mat,N=N.reshape(-1,3),**k)
    def tube(s,path,rx,mat,ry=None,ref=(1,0,0),nu=32,disp=None,cap=True,fr=None,power=2.0,twist=None,**k):
        P=tubepts(path,rx,ry,ref,nu,disp,fr,power,twist)
        if cap: # close with collapsed rings
            c0,c1=P[0].mean(0),P[-1].mean(0)
            P=np.concatenate([np.broadcast_to(c0,(1,nu,3)),lerp(c0,P[:1],0.96),P,lerp(c1,P[-1:],0.96),np.broadcast_to(c1,(1,nu,3))])
            for nm in ('bias','gloss'):
                if nm in k and np.ndim(k[nm]): a=np.broadcast_to(k[nm],(len(P)-4,nu)); k[nm]=np.concatenate([a[:1],a[:1],a,a[-1:],a[-1:]])
        return s.grid(P,mat,closed=True,**k)
    def ball(s,c,r,mat,R=None,nu=24,nv=14,**k):
        ph=np.linspace(-pi/2,pi/2,nv); th=np.linspace(0,2*pi,nu,endpoint=False)
        D=np.stack([cos(ph)[:,None]*cos(th),cos(ph)[:,None]*sin(th),np.broadcast_to(sin(ph)[:,None],(nv,nu))],-1)
        r=np.broadcast_to(np.asarray(r,float),(3,)); P=D*r; N=nrm(D/r)
        if R is not None: P=P@np.asarray(R).T; N=N@np.asarray(R).T
        return s.grid(P+np.asarray(c),mat,closed=True,N=N,**k)
    def box(s,c,size,mat,R=np.eye(3),bev=0.15,line=None,**k):
        """rounded box (superellipsoid-like bevel) ; size = full extents, R columns = axes"""
        sx,sy,sz=np.asarray(size,float)/2; b=min(sx,sy,sz)*bev
        def rr(w,h,r,n=5):
            a=np.linspace(0,pi/2,n); out=[]
            for (cx,cy,o) in ((w-r,h-r,0),(-(w-r),h-r,pi/2),(-(w-r),-(h-r),pi),(w-r,-(h-r),3*pi/2)):
                out+= [[cx+r*cos(o+t),cy+r*sin(o+t)] for t in a]
            return np.array(out)
        rows=[]; zs=[(-sz,-1),(-sz+b*0.3,-0.45),(-sz+b,0),(sz-b,0),(sz-b*0.3,-0.45),(sz,-1)]
        for z,o in zs:
            q=rr(sx+o*b,sy+o*b,max(b*(1+o)+b*0.5,b*0.3)); rows.append(np.c_[q,np.full(len(q),z)])
        P=np.array(rows); P=np.concatenate([np.broadcast_to([0,0,-sz],P[:1].shape),P,np.broadcast_to([0,0,sz],P[:1].shape)])
        return s.grid((P@np.asarray(R).T)+np.asarray(c),mat,closed=True,line=line,**k)
    def extrude(s,poly,c,R,depth,mat,bev=0.0,line=None,**k):
        """extrude 2D polygon (n,2, CCW) lying in R[:,0],R[:,1], thickness along R[:,2]"""
        poly=np.asarray(poly,float); n=len(poly)
        def off(d):
            a=np.roll(poly,1,0); b=np.roll(poly,-1,0); t=nrm(b-a); return poly-np.c_[t[:,1],-t[:,0]]*d
        h=depth/2; L=[(off(bev),-h),(poly,-h+bev),(poly,h-bev),(off(bev),h)]
        rows=np.array([np.c_[q,np.full(n,z)] for q,z in L])
        lid=s.lid(line); R=np.asarray(R); c=np.asarray(c)
        # flat shaded side + caps (separate normals)
        s.grid(rows@R.T+c,mat,closed=True,line=lid,**k)
        from mathutils.geometry import tessellate_polygon
        from mathutils import Vector
        for q,z,fl in ((L[0][0],-h,True),(L[3][0],h,False)):
            tr=np.array(tessellate_polygon([[Vector((x,y,0)) for x,y in q]]))
            Q=np.c_[q,np.full(n,z)]
            a,b_,d=q[tr[:,0]],q[tr[:,1]],q[tr[:,2]]; sg=np.cross(np.c_[b_-a,np.zeros(len(tr))],np.c_[d-a,np.zeros(len(tr))])[:,2]
            tr=np.where((sg<0)[:,None],tr[:,::-1],tr)
            if fl: tr=tr[:,::-1]
            N=np.broadcast_to((-1 if fl else 1)*R[:,2],(n,3)); s.mesh(Q@R.T+c,tr,mat,N=N,line=lid,**k)
        return lid
    def strap(s,path,nrmv,width,thick,mat,line=None,wid_dir=None,**k):
        """flat band following path; nrmv (n,3) outward normals; rounded rectangular section"""
        path=np.asarray(path,float); T=nrm(np.gradient(path,axis=0)); Nn=nrm(nrmv-T*np.sum(nrmv*T,-1,keepdims=True)); W=np.cross(Nn,T)
        width=np.broadcast_to(np.asarray(width,float),(len(path),))[:,None]; h=thick/2; b=min(thick*0.45,0.004)
        sec=[(-.5,-h+b),(-.5,h-b),(-.5+.0,h-b),(-.47,h),(-.25,h),(0,h),(.25,h),(.47,h),(.5,h-b),(.5,-h+b),(.47,-h),(0,-h),(-.47,-h)]
        P=np.stack([path+W*width*a+Nn*o for a,o in sec],1)
        vol=np.cross(P[0,3]-P[0,0],P[0,7]-P[0,0])@T[0]
        P0=np.broadcast_to(P[0].mean(0),(1,)+P.shape[1:]); P1=np.broadcast_to(P[-1].mean(0),(1,)+P.shape[1:])
        P=np.concatenate([P0,P,P1])
        for nm in ('bias','gloss'):
            if nm in k and np.ndim(k[nm]): a=np.broadcast_to(np.asarray(k[nm]).reshape(len(path),-1),(len(path),len(sec))); k[nm]=np.concatenate([a[:1],a,a[-1:]])
        fl=vol<0
        return s.grid(P,mat,closed=True,flip=not fl if False else fl,line=line,**k), (path,Nn,W)
    def sdf(s,f,lo,hi,vox,mat,iso=0.,**k):
        V,F,N=sdf_mesh(f,lo,hi,vox,iso)
        if len(V)==0: return 0
        return s.mesh(V,F,mat,N=N,**k)
    # ---- overlays (ink strokes, decals) -----------------------------------
    def stroke(s,pts,w=2.2,col=(0.09,0.06,0.05),a=1.,taper=(0.35,0.35),n=None,bias=0.004,world=False,dash=None,wprof=None):
        P=np.asarray(pts,float)
        if len(P)<2: return
        if n is None: n=max(16,len(P))
        if n and len(P)<n: P=spline(P,n)
        if s.xf is not None: P=s.xf(P)
        if getattr(s,'nodash',False) and dash is not None: return
        s.O.append(('s',P,w*getattr(s,'wk',1.),col,a,taper,bias,world,dash,wprof))
    def poly(s,pts,col,a=1.,bias=0.004,center=None,ac=None):
        P=np.asarray(pts,float)
        if s.xf is not None:
            P=s.xf(P); center=None if center is None else s.xf(np.asarray(center)[None])[0]
        s.O.append(('p',P,col,a,bias,center,ac))
    def ovgrid(s,P,col,a=1.,bias=0.004):
        P=np.asarray(P,float)
        if s.xf is not None: P=s.xf(P.reshape(-1,3)).reshape(P.shape)
        s.O.append(('g',P,col,a,bias))
    def ovmesh(s,P,F,col,a=1.,bias=0.004): s.O.append(('m',np.asarray(P,float),np.asarray(F,int),col,a,bias))
    def collect(s):
        if not s.S: z=np.zeros((0,3),np.float32); return z,np.zeros((0,3),int),z,np.zeros((0,4)),np.zeros((0,4)),np.zeros(0,bool)
        o=0; Fs=[]; cs=[]
        for V,F,N,a0,a1,c in s.S: Fs.append(F+o); cs.append(np.full(len(F),c)); o+=len(V)
        return (np.concatenate([x[0] for x in s.S]),np.concatenate(Fs),np.concatenate([x[2] for x in s.S]),
                np.concatenate([x[3] for x in s.S]),np.concatenate([x[4] for x in s.S]),np.concatenate(cs))
    def collect_overlay(s,cam):
        Ps=[];Cs=[];Ss=[];Fs=[];o=0
        def add(P,C,S,F):
            nonlocal o
            Ps.append(P);Cs.append(C);Ss.append(S);Fs.append(F+o);o+=len(P)
        for it in s.O:
            if it[0]=='s':
                _,P,w,col,a,tap,bias,world,dash,wprof=it
                q=cam.project(P); n=len(P)
                xy=np.c_[q[:,0]*1080,q[:,1]*1920]          # 2x pixels
                d=np.gradient(xy,axis=0); d/=np.maximum(np.linalg.norm(d,axis=1,keepdims=True),1e-6); nn=np.c_[-d[:,1],d[:,0]]
                t=np.linspace(0,1,n)
                hw=np.full(n,w*SSX/2.) if not world else np.asarray(w)/2/cam.px_size(q[:,2])*SSX*np.ones(n)
                if wprof is not None: hw=hw*np.asarray(wprof)
                else:
                    if tap[0]>0: hw=hw*np.clip(t/tap[0],0,1)**0.7
                    if tap[1]>0: hw=hw*np.clip((1-t)/tap[1],0,1)**0.7
                hw=np.maximum(hw,0.05); e=1+0.7/hw
                L=xy+nn*(hw*e)[:,None]; R=xy-nn*(hw*e)[:,None]
                aa=np.asarray(a)*np.ones(n)*np.clip(hw/0.5,0,1)
                if dash is not None:
                    sl=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]); ph=(sl/(dash[0]+dash[1]))%1
                    aa=aa*(ph<dash[0]/(dash[0]+dash[1]))
                X=np.concatenate([L,R])/np.array([1080,1920]); D=np.r_[q[:,2],q[:,2]]
                C=np.empty((2*n,4)); 
                C[:,:3]=np.concatenate([np.asarray(col)]*2) if np.ndim(col)>1 else np.asarray(col)
                C[:,3]=np.r_[aa,aa]
                S=np.stack([np.r_[e,-e],np.r_[hw,hw],np.full(2*n,bias)],1)
                i=np.arange(n-1); 
                if dash is not None: i=i[(aa[:-1]>0)|(aa[1:]>0)]
                F=np.concatenate([np.c_[i,i+n,i+1],np.c_[i+1,i+n,i+n+1]])
                add(np.c_[X,D],C,S,F)
            elif it[0]=='p':
                _,P,col,a,bias,ce,ac=it; ce=P.mean(0) if ce is None else np.asarray(ce,float)
                Q=np.vstack([P,ce]); q=cam.project(Q); n=len(P)
                C=np.empty((n+1,4)); 
                if np.ndim(col)>1: C[:,:3]=col
                else: C[:,:3]=np.asarray(col)
                C[:,3]=a
                i=np.arange(n); F=np.c_[i,(i+1)%n,np.full(n,n)]
                r=np.linalg.norm((q[:n,:2]-q[n,:2])*np.array([1080,1920]),axis=1).mean()
                S=np.stack([np.r_[np.ones(n),0],np.full(n+1,max(r,1.)),np.full(n+1,bias)],1)
                add(q,C,S,F)
            elif it[0]=='m':
                _,P,Fm,col,a,bias=it; q=cam.project(P); m=len(q); C=np.empty((m,4)); C[:,:3]=np.asarray(col); C[:,3]=a
                add(q,C,np.stack([np.zeros(m),np.full(m,9.),np.full(m,bias)],1),Fm)
            else:
                _,P,col,a,bias=it; nv,nu=P.shape[:2]; q=cam.project(P.reshape(-1,3)); m=len(q)
                C=np.empty((m,4)); C[:,:3]=np.asarray(col).reshape(-1,3) if np.ndim(col)>1 else np.asarray(col); C[:,3]=np.asarray(a).reshape(-1) if np.ndim(a) else a
                S=np.stack([np.zeros(m),np.full(m,9.),np.full(m,bias)],1); add(q,C,S,gridF(nv,nu,False,False))
        if not Ps: return [],[],[],[]
        return np.concatenate(Ps),np.concatenate(Cs),np.concatenate(Ss),np.concatenate(Fs)

def gridF(nv,nu,closed,flip):
    i=np.arange(nv-1)[:,None]; j=np.arange(nu if closed else nu-1)[None]; j2=(j+1)%nu
    a=(i*nu+j).ravel(); b=(i*nu+j2).ravel(); c=((i+1)*nu+j2).ravel(); d=((i+1)*nu+j).ravel()
    F=np.concatenate([np.c_[a,b,c],np.c_[a,c,d]])
    return F[:,::-1] if flip else F
def vnormals(V,F):
    n=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); N=np.zeros_like(V)
    for k in range(3):
        for c in range(3): N[:,c]+=np.bincount(F[:,k],n[:,c],len(V))
    return nrm(N)
def sdf_mesh(f,lo,hi,vox,iso=0.,smooth=0):
    import openvdb as vdb
    lo=np.asarray(lo,float); hi=np.asarray(hi,float); n=np.ceil((hi-lo)/vox).astype(int)+1
    ax=[lo[k]+np.arange(n[k])*vox for k in range(3)]
    D=np.empty(n,np.float32)
    Y,Z=np.meshgrid(ax[1],ax[2],indexing='ij'); yz=np.c_[Y.ravel(),Z.ravel()]
    ch=max(1,int(600000/len(yz)))
    for a in range(0,n[0],ch):
        xs=ax[0][a:a+ch]; P=np.empty((len(xs)*len(yz),3)); P[:,0]=np.repeat(xs,len(yz)); P[:,1:]=np.tile(yz,(len(xs),1))
        D[a:a+ch]=f(P).reshape(len(xs),n[1],n[2])
    g=vdb.FloatGrid(vox*6); g.copyFromArray(np.clip(D,-vox*6,vox*6))
    pts,tri,quad=g.convertToPolygons(isovalue=iso,adaptivity=0.0)
    if len(pts)==0: return np.zeros((0,3)),np.zeros((0,3),int),np.zeros((0,3))
    F=np.concatenate([quad[:,[0,1,2]],quad[:,[0,2,3]]]+([tri] if len(tri) else [])).astype(np.int64)
    V=pts.astype(float)
    # outward normals from the sampled field (trilinear gradient)
    G=np.gradient(D,vox); ii=np.clip(V,0,n-1.001); i0=ii.astype(int); fr=ii-i0; N=np.zeros_like(V)
    for c in range(3):
        g_=G[c]; acc=0
        for dx in (0,1):
            for dy in (0,1):
                for dz in (0,1):
                    w=(fr[:,0] if dx else 1-fr[:,0])*(fr[:,1] if dy else 1-fr[:,1])*(fr[:,2] if dz else 1-fr[:,2])
                    acc=acc+w*g_[np.minimum(i0[:,0]+dx,n[0]-1),np.minimum(i0[:,1]+dy,n[1]-1),np.minimum(i0[:,2]+dz,n[2]-1)]
        N[:,c]=acc
    N=nrm(N); V=lo+V*vox
    fn=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])
    if np.sum(fn*N[F[:,0]])<0: F=F[:,::-1]
    return V,F,N
# --- SDF primitives --------------------------------------------------------
def smin(a,b,k):
    h=np.clip(0.5+0.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def sd_cone(P,a,b,ra,rb):
    a=np.asarray(a,float);b=np.asarray(b,float); pa=P-a; ba=b-a; h=np.clip(pa@ba/max(ba@ba,1e-12),0,1)
    return np.linalg.norm(pa-h[:,None]*ba,axis=1)-(ra+(rb-ra)*h)
def sd_ell(P,c,r,R=None):
    q=P-np.asarray(c,float)
    if R is not None: q=q@np.asarray(R)
    r=np.asarray(r,float); k0=np.linalg.norm(q/r,axis=1); k1=np.linalg.norm(q/(r*r),axis=1)
    return k0*(k0-1)/np.maximum(k1,1e-9)
def sd_chain(P,pts,rad,k):
    d=None
    for a,b,ra,rb in zip(pts[:-1],pts[1:],rad[:-1],rad[1:]):
        e=sd_cone(P,a,b,ra,rb); d=e if d is None else smin(d,e,k)
    return d

class Rigid:
    def __init__(s,R=np.eye(3),t=(0,0,0)): s.R=np.asarray(R,float); s.t=np.asarray(t,float)
    def __call__(s,P): return np.asarray(P,float)@s.R.T+s.t
    def dirs(s,P,N): return N@s.R.T
    def inv(s,P): return (np.asarray(P,float)-s.t)@s.R
    def __matmul__(s,o): return Rigid(s.R@o.R, s.R@o.t+s.t)
class Blend:
    """two-bone linear blend skinning over rest z"""
    def __init__(s,A,B,z0,z1): s.A,s.B,s.z0,s.z1=A,B,z0,z1
    def w(s,P): return ss(s.z0,s.z1,np.asarray(P)[...,2])[...,None]
    def __call__(s,P): P=np.asarray(P,float); w=s.w(P); return s.A(P)*(1-w)+s.B(P)*w
    def dirs(s,P,N): w=s.w(P); return nrm(s.A.dirs(P,N)*(1-w)+s.B.dirs(P,N)*w)
class Ray:
    """BVH projector for drawing strokes on arbitrary meshes"""
    def __init__(s,V,F):
        from mathutils.bvhtree import BVHTree
        s.b=BVHTree.FromPolygons([tuple(v) for v in V.tolist()],[tuple(f) for f in F.tolist()])
    def cast(s,o,d):
        h=s.b.ray_cast(tuple(o),tuple(d)); return None if h[0] is None else np.array(h[0])
    def line(s,pts,d,n=24):
        """project polyline pts along direction d; drops misses"""
        q=spline(np.asarray(pts,float),n); r=[s.cast(p-np.asarray(d)*1.0,d) for p in q]; r=[x for x in r if x is not None]
        return np.array(r) if len(r)>2 else None
