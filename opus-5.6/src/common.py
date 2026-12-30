import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from geo import *; from mats import *; from rend import *; from parts_boot import *; from parts_body import *; from parts_head import *; from parts_hand import *
K=1.8          # reference stills were studied at 600 px width; coordinates below use that scale
class CamReady(Exception): pass
CAP={'mode':None,'args':None}        # lets the framing of frame f be combined with the held drawing of hold(f)
def fit(target,yaw,pitch,dist,ppu,sx,sy,roll=0.):
    if CAP['mode'] and CAP['args'] is None:
        CAP['args']=(target,yaw,pitch,dist,ppu,sx,sy,roll)
        if CAP['mode']=='get': raise CamReady()
    return _fit(target,yaw,pitch,dist,ppu,sx,sy,roll)
def framing(fn,f):
    """evaluates only the camera of a shot function at frame f"""
    CAP.update(mode='get',args=None)
    try: fn(f)
    except CamReady: pass
    CAP['mode']=None; return CAP['args']
def _fit(target,yaw,pitch,dist,ppu,sx,sy,roll=0.):
    """camera orbiting `target`; ppu = pixels(1080) per metre at the target; target lands on screen (sx,sy) in 600-scale px"""
    y,p=math.radians(yaw),math.radians(pitch); t=np.asarray(target,float)
    d=np.array([math.sin(y)*math.cos(p),-math.cos(y)*math.cos(p),math.sin(p)])
    fov=2*math.degrees(math.atan(OH/2/(ppu*dist)))
    c=Camera(t+d*dist,t,fov=fov,roll=roll); q=c.project(t[None])[0]
    # shift so the target projects to the requested pixel
    nx=sx*K/OW*2-1; ny=1-sy*K/OH*2
    return Camera(t+d*dist,t,fov=fov,roll=roll,shift=(-nx,-ny))
WHITEC=(1,1,1)
GINK=dict(boot=(.33,.22,.17),coat=(.24,.29,.36),belt=(.36,.17,.11),pouch=(.24,.12,.08),gold=(.55,.35,.12),corset=(.17,.11,.09),white=(.34,.29,.26),hair=(.45,.34,.22))
def drop(G,cam,x0,y0,x1,y1,w,d,mat='goo_boot',sc=1.,hl=True,bend=0.,oval=False):
    """paint droplet drawn from tail (x0,y0) to head (x1,y1); 600-scale screen px * sc"""
    a=np.array([x0,y0],float)*sc; b=np.array([x1,y1],float)*sc; v=b-a; nn=np.array([-v[1],v[0]])
    if w*sc<11 and mat+'_s' in M: mat=mat+'_s'
    t=np.linspace(0,1,26); xy=a+v*t[:,None]+nn*(bend*np.sin(pi*t))[:,None]
    r=w*sc*.5*(np.sqrt(np.clip(1-((t-.72)/.28)**2,0,1))*(t>.72)+(t<=.72)*np.sin(np.clip(t/.72,0,1)*pi/2)**1.7) if not oval else w*sc*.5*np.sqrt(np.clip(1-(2*t-1)**2,0,1))
    r=np.maximum(r,.25*sc); P=cam.unpix(xy[:,0]*K,xy[:,1]*K,np.full(26,d)); ps=cam.px_size(d)*K
    G.tube(P,r*ps,M[mat],ref=cam.r,nu=14,line=G.group()*64+1)
    if hl and w*sc>6:
        q=cam.unpix(xy[8:22,0]*K-r[8:22]*.25*K,xy[8:22,1]*K-r[8:22]*.45*K,np.full(14,d-(w*ps))); G.stroke(q,max(1.5,w*sc*K*.16),WHITEC,taper=(.6,.4),bias=.05,a=.9)
def ribbon(G,cam,pts,w,d,mat='goo_boot',sc=1.,hl=True,wp=None,line=None):
    """tapered paint tendril through screen points (600-scale)"""
    p=np.asarray(pts,float)*sc; c=spline(p,40); t=np.linspace(0,1,40); r=w*sc*.5*(np.interp(t,[0,.15,.5,.85,.96,1],[.7,.85,.75,.9,.7,.12]) if wp is None else np.interp(t,np.linspace(0,1,len(wp)),wp))
    dd=np.broadcast_to(np.asarray(d,float),(40,)) if np.ndim(d)==0 else np.interp(t,np.linspace(0,1,len(d)),d); P=cam.unpix(c[:,0]*K,c[:,1]*K,dd); ps=cam.px_size(dd)*K
    G.group(); G.tube(P,np.maximum(r,.4)*ps,M[mat],ref=cam.f,nu=14,line=line)
    if hl: 
        q=cam.unpix(c[4:34,0]*K-r[4:34]*.3*K,c[4:34,1]*K-r[4:34]*.3*K,dd[4:34]-r[4:34]*ps[4:34]*1.6); G.stroke(q,max(1.4,w*sc*K*.13),WHITEC,taper=(.4,.5),bias=.03,a=.85)
def goo_sdf(G,cam,chains,k,mat,vox,grooves=(),hls=(),noise=0.,phase=0.,depth_ell=1.,gloss=.9,lw=2.4,o=(0,0,0),hlw=7.,hc=(1,1,1),line=None):
    """chains: list of arrays (n,4) x,y,z,r in world units blended smoothly"""
    allp=np.vstack(chains); lo=(allp[:,:3]-allp[:,3:4]).min(0)-.012-noise; hi=(allp[:,:3]+allp[:,3:4]).max(0)+.012+noise
    def f(P):
        d=None
        for c in chains:
            e=sd_chain(P,c[:,:3],c[:,3],k); d=e if d is None else smin(d,e,k)
        if noise>0: d=d+noise*(np.sin(P[:,0]*90+phase)*np.sin(P[:,2]*70+phase*1.3)*.5+np.sin(P[:,0]*160-P[:,2]*60+phase)*.3)
        return d
    
    if line is None: G.group()
    V,F,N=sdf_mesh(f,lo,hi,vox); lid=G.mesh(V,F,M[mat],N=N,gloss=gloss,line=line)
    ray=Ray(V,F); 
    def proj(pts,n=30):
        q=spline(np.asarray(pts,float),n); r=[]
        for p in q:
            dr=nrm(p-cam.eye); h=ray.cast(cam.eye,dr)
            if h is not None: r.append(h)
        return np.array(r) if len(r)>3 else None
    for g in grooves:
        q=proj(g); 
        if q is not None: G.stroke(q,lw,GINK.get(mat.replace('goo_',''),(.55,.33,.27)),taper=(.4,.5),bias=.006)
    for g in hls:
        q=proj(g)
        if q is not None: G.stroke(q,hlw,hc,taper=(.45,.5),bias=.007,n=30)
    return ray
def skin_light(): return (-.45,.5,.8)
def goo_limb(G,cam,path,rad,front,amp=.02,freq=9.,k=1,phase=0.,mat='goo_skin',tongues=(),settle=.45,seed=0,base=0.,n=150,nu=96,ry=1.,gloss=0.,lw=2.3,hl=True,ink=(.40,.24,.20),rough=1.,ref=(0,-1,0),hlw=8.,tail=0.05,line=None,hc=(1,1,1),bias=0.,nl=9,cover=1.,vmin=None):
    """twisting paint column climbing `path` ; front in [0,1]; ridges relax into the finished limb `settle` behind the front"""
    G.group() if line is None else None; path=np.asarray(path,float); c=resample(path,n) if len(path)!=n else path; v=np.linspace(0,1,n); rad=np.interp(v,np.linspace(0,1,len(rad)),rad) if len(np.atleast_1d(rad))!=n else np.asarray(rad)
    m=max(int(front*(n-1)),6); vv=v[:m+1]; cc=c[:m+1]; r=rad[:m+1]
    fr=frames(cc,ref); T,A,B=fr; th=np.linspace(0,2*pi,nu,endpoint=False)[None]; V_=vv[:,None]
    age=(front-vv)/settle; win=np.clip(1-age,0,1)**.8*rough+base
    if vmin is not None: win=win*ss(vmin,vmin+.07,vv)
    nz=(pnoise(th,V_*7+phase*.6,5,seed)-.5); z=V_*freq+k*th/(2*pi)-phase+nz*.9
    roll=np.abs(np.sin(pi*z))**.75-.5
    D=win[:,None]*(amp*roll+amp*.8*(pnoise(th,V_*5-phase,4,seed+3)-.35))
    endt=np.clip((front-vv)/tail,0,1); sh=np.sqrt(np.clip(1-(1-endt)**2,0,1)); R_=(r[:,None]+D)*sh[:,None]
    P=cc[:,None]+(A[:,None]*cos(th)[...,None]+B[:,None]*sin(th)[...,None]*ry)*R_[...,None]
    P[...,2]-=0; 
    # bottoms stay open, top closed by sh->0
    lid=G.grid(P,M[mat],closed=True,line=line,gloss=gloss,bias=bias)
    toc=lambda i:cam.eye-cc[i]
    L=cam.r*-.55+cam.u*.55-cam.f*.75; rs=np.random.RandomState(seed+int(phase*0))
    def surf(t_,v_): return onsurf(P,(t_%(2*pi))/(2*pi),np.clip(v_/max(vv[-1],1e-3),0,1),.0005)
    # valley ink + ridge shine
    for q in range(int(-phase)-3,int(freq-phase)+4):
        for part in range(3):
            a0=rs.uniform(0,2*pi); a=np.linspace(a0,a0+rs.uniform(1.1,2.6),28); f0=(q+phase-k*a/(2*pi))/freq
            nz_=np.array([float(np.asarray(pnoise(np.array([x]),np.array([y*7+phase*.6]),5,seed))[0])-.5 for x,y in zip(a,f0)]); f1=f0-nz_*.9/freq
            ok=(f1>.0)&(f1<front-.02); w=float(np.interp(np.clip(f1.mean(),0,1),vv,win))
            if ok.all() and w>.12: G.stroke(surf(a,f1),lw*(.6+.5*min(1,w)),ink,taper=(.4,.5),bias=.005,a=min(1,w*2.2)*.95)
        if hl:
            i=int(np.clip((q+.5+phase)/freq,0,front)*(n-1)); i=min(i,m); hd=L-T[i]*(L@T[i]); a1=math.atan2(hd@B[i],hd@A[i]); a=np.linspace(a1-.55,a1+.45,22); f1=(q+.52+phase-k*a/(2*pi))/freq
            w=float(np.interp(np.clip(f1.mean(),0,1),vv,win))
            if f1.min()>.01 and f1.max()<front-.03 and w>.25: G.stroke(surf(a,f1),hlw*min(1,w*1.3),hc,taper=(.5,.5),bias=.007,a=min(1,w*1.5))
    # curling tongues
    for (ta,ln,cu,rr,dv) in tongues:
        i=max(0,int((front-dv)*(n-1))); i=min(i,m-1); d=A[i]*cos(ta)+B[i]*sin(ta); b=cc[i]+d*r[i]*.45; side=np.cross(T[i],d)
        q=spline(np.array([b-T[i]*.03,b+T[i]*ln*.35+d*ln*.10,b+T[i]*ln*.72+d*ln*.16+side*cu*ln*.12,b+T[i]*ln*.98+d*ln*.05+side*cu*ln*.38,b+T[i]*ln*.93-d*ln*.08+side*cu*ln*.62]),34)
        t=np.linspace(0,1,34); rr_=rr*np.interp(t,[0,.3,.6,.85,.97,1],[1.,.9,.66,.44,.25,.05]); G.tube(q,rr_,M[mat],ref=d,nu=22,line=lid)
        if hl:
            hp=q[6:28]+nrm(L)*rr_[6:28,None]*.95; G.stroke(hp,hlw,hc,taper=(.4,.5),bias=.008)
    return P,cc,fr
def limb_path(hip,knee,ankle,n=150,fwd=(0,-1,0)):
    """ankle -> hip centre line + radii (same profile as parts_body.leg)"""
    hip,knee,ankle=[np.asarray(x,float) for x in (hip,knee,ankle)]; a=nrm(knee-hip); b=nrm(ankle-knee); fwd=nrm(np.asarray(fwd,float)); lt=np.linalg.norm(knee-hip); ls=np.linalg.norm(ankle-knee)
    pts=np.array([hip-a*.02,hip+a*lt*.33+fwd*.006,hip+a*lt*.72+fwd*.007,knee+fwd*.004,knee+b*ls*.28-fwd*.006,knee+b*ls*.62-fwd*.002,ankle]); pc=spline(pts,n)
    r=np.interp(np.linspace(0,1,n),[0,.11,.33,.44,.50,.56,.64,.74,.86,1.],[.050,.0600,.054,.0455,.0425,.0405,.0425,.041,.034,.028]); return pc[::-1],r[::-1]

def tongue_px(G,cam,pts,w,d,mat,line=None,hl=True,hc=(1,1,1),sc=1.,hlw=8.):
    """fat paint tongue through 600-scale screen points; w list of widths (px)"""
    p=np.asarray(pts,float)*sc; c=spline(p,40); t=np.linspace(0,1,40); r=np.interp(t,np.linspace(0,1,len(w)),w)*sc*.5; r=r*np.sqrt(np.clip(np.minimum(t,1-t)*12,0.0,1)); ps=cam.px_size(d)*K
    if line is None: G.group()
    P=cam.unpix(c[:,0]*K,c[:,1]*K,np.full(40,d)); lid=G.tube(P,np.maximum(r,.3)*ps,M[mat],ref=cam.f,nu=24,line=line)
    if hl: q=cam.unpix(c[7:33,0]*K-r[7:33]*.25*K,c[7:33,1]*K-r[7:33]*.45*K,np.full(26,d)-r[7:33]*ps*1.05); G.stroke(q,hlw,hc,taper=(.4,.5),bias=.02)
    return lid
def cloth_px(G,cam,top,bot,d0,d1,mat='coat',back='lining',n=5,amp=.012,seed=0,sc=1.,mid=None,lines=True,gloss=0.,nu=120,nv=60,lw=2.3,edge=0.,bias=0.,hem=0.,taper_fold=True):
    """fabric sheet spanned between two screen-space edge curves (600-scale px) at depths d0,d1 (scalars or lists)"""
    G.group(); A=spline(np.asarray(top,float)*sc,nu); B=spline(np.asarray(bot,float)*sc,nu); v=np.linspace(0,1,nv)[:,None,None]
    C=A[None]*(1-v)+B[None]*v
    if mid is not None: m=np.asarray(mid,float)*sc; C=C+(4*v*(1-v))*(spline(m,nu) if m.ndim==2 else m)[None]
    u=np.linspace(0,1,nu); dd=lambda d:np.interp(u,np.linspace(0,1,len(d)),d) if np.ndim(d) else np.full(nu,float(d))
    D=dd(d0)[None]*(1-v[...,0])+dd(d1)[None]*v[...,0]; rs=np.random.RandomState(seed+31); w=n*2*pi*u+1.5*np.sin(2*pi*u*1.3+rs.uniform(0,6))+rs.uniform(0,6); f=np.sin(w); f=np.sign(f)*np.abs(f)**.8
    D=D-f[None]*amp*((.25+.75*v[...,0]) if taper_fold else 1.)
    if hem: C[...,1]=C[...,1]+hem*sc*np.sin(w*1.0+.6)*v[...,0]**6
    P=cam.unpix(C[...,0]*K,C[...,1]*K,D); N=gridN(P,False); fl=np.sum(N*(cam.eye-P))<0
    lid=G.grid(P,M[mat],back=M[back],flip=fl,line=G.piece(),gloss=gloss,bias=bias-.20*np.clip((-f[None]-.2)/.5,0,1)*np.ones((nv,1)))
    if lines:
        for i in range(2,nu-2):
            if f[i]<f[i-1] and f[i]<=f[i+1]:
                a=rs.uniform(.02,.4); b=rs.uniform(max(a+.3,.6),.98); G.stroke(P[int(a*nv):int(b*nv),i],lw,INK,taper=(.4,.5),bias=.012,a=.95)
    return P
