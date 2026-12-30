import re,math,os
"""Stage for the hand-read drawings of shots 1-11: every still is a stack of inflated outlines in front of the painted backdrop.
Outlines are typed in pixels of a study sheet, at(x0,y0,zoom); key poses with the same pieces can be blended (mx)."""
from spinlib import *
from timing import PENK,NOW
from cheeks import CHK,cheek
INKK=(.085,.060,.055); GL=(1.,.990,.975)
def mx(a,b,t):
    """blend two outlines piece by piece"""
    if t<=0: return a
    if t>=1: return b
    o=[]
    for p,q in zip(a.split('|'),b.split('|')):
        P,Q=pt(p),pt(q); n=max(len(P),len(Q),2)*3 if len(P)!=len(Q) else 0
        if n: P,Q=fitn(P,n),fitn(Q,n)
        o.append(' '.join(f'{x:.1f},{y:.1f}' for x,y in lerp(np.array(P,float),np.array(Q,float),t)))
    return '|'.join(o)
def mxl(a,b,t):
    """blend stroke lists 'path/width;path/width'"""
    if t<=0: return a
    if t>=1: return b
    return ';'.join(mx(p.split('/')[0],q.split('/')[0],t)+'/'+(p.split('/')+['.8'])[1] for p,q in zip(a.split(';'),b.split(';')))
def sh_(t,dx,dy): return '|'.join(' '.join(f'{x+dx:.1f},{y+dy:.1f}' for x,y in pt(p)) for p in t.split('|'))
THIN=8.      # inner radius (1200 px) from which a piece gets the full ink width
class Stage(Spin):
    ink=None; nk=False; rim=0.
    def __init__(s,G,cam,sw=4.7,dc=None):
        Spin.__init__(s,G,cam,A490_,float(cam.project(np.array([[0,0,1.0]]))[0,2]) if dc is None else dc,sw*PENK[0]); s.one=None; s.J=None
    def pen(s,k,st=.010):
        """all pieces share one line number: only typed ink separates them (plus the silhouette against the backdrop)"""
        s.d-=st; s.p=pen(s.G,s.cam,s.A,1.,s.dc+s.d,MAT_[k],s.ink or getattr(s,'ik',{}).get(k) or (INK_[k] if k!='S' else INKK),SHD_[k],s.sw,None,s.one,.0022)
        if s.one is None: s.one=s.p.line
        return s.p
    def a(s,k,t,ct=None,*a,**q):
        if s.J is not None and k=='S':      # first outline after the body: its ends are tied to the shoulders
            J=[(j-s.o)*s.z for j in s.J]; s.J=None; g=[pt(x) for x in t.split('|')]; ct=(ct+ct[-1]*len(g))[:len(g)-1]+'0'; e=len(g)-2; f=lambda P:' '.join(f'{x:.1f},{y:.1f}' for x,y in P)
            near=lambda P,j:int(np.argmin([math.hypot(x-j[0],y-j[1]) for x,y in P])); k0=near(g[0],J[0]); k1=near(g[e],J[1]); A=[tuple(J[0])]+g[0][k0+1:]; B=g[e][:k1]+[tuple(J[1])]; g[0],g[e]=A,B
            if e==0: g[0]=A[:-1]+B[-1:]
            z=s.z; base=[(J[1][0]-50*z,J[1][1]+75*z),(J[0][0]+50*z,J[0][1]+75*z)]; t='|'.join(f(P) for P in g[:e+1])+'|'+f(base) if e==len(g)-2 else '|'.join(f(P) for P in g)
        if s.nk and k=='S': s.nk=False; n=t.count('|')+1; ct=((ct or '1')+(ct or '1')[-1]*n)[:n-1]+'0'      # the neck melts into the shoulders
        if getattr(s,'aw',None) and a: a=(a[0]*s.aw.get(k,1.),)+a[1:]      # outline weight per material
        if THIN and len(t)<900:      # flying drops, thin locks and ribbons: finer ink than on the big shapes
            r=inrad(s.m(np.array(pt(t.replace('|',' ')),float))); w=a[0] if a else q.pop('w',1.2); a=(w*float(np.clip(.52+.48*r/THIN,.52,1.)),)+a[1:]
        return Spin.a(s,k,t,ct,*a,**q)
    def blush(s,c,rx,ry,a=.6):
        q=CHK.get(NOW[0]) if a>=.5 else None
        if not q: return Spin.blush(s,c,rx,ry,a)
        m=s.m([c])[0]; q=min((q[i:i+5] for i in range(0,len(q),5)),key=lambda v:math.hypot(v[0]-m[0],v[1]-m[1])); cheek(s,*q); return s
    def g(s,t,a=.9,col=GL,z=5.):
        """shine: 'path/width;...'"""
        for q in t.split(';'):
            if q.strip(): c,w=q.split('/'); s.p.leaf(s.m(pt(c)),float(w)/s.z,z,col,a,(.42,.90,1.,.93,.45))
        return s
    def fill(s,t,col,a=1.,soft=0.,z=1.,c2=None,ax=(0,1),step=6.,bias=.0045,gd=None):
        """flat painted shape: smooth pieces separated by | (one piece = smooth closed loop); soft = width of the melting border (sheet px); c2 = colour reached at the far end along ax, or a list of stops (0..1, (r,g,b[,opacity])); gd = spacing of the inner points"""
        from mathutils.geometry import delaunay_2d_cdt
        from mathutils import Vector
        g=[pt(q) for q in t.split('|')]; n=len(g); S=[]; ln=lambda q:np.sum(np.linalg.norm(np.diff(np.asarray(q,float),axis=0),axis=1))
        if n==1 and g[0][0]!=g[0][-1]: q=s.mc(g[0]); P=spline(q,max(24,int(ln(np.vstack([q,q[:1]]))/step)),closed=True)
        else:
            for q in s.mo([q+([g[(i+1)%n][0]] if q[-1]!=g[(i+1)%n][0] else []) for i,q in enumerate(g)]): S.append(fitn(q,max(3,int(ln(q)/step)+1))[:-1])
            P=np.vstack(S)
        P=P[np.linalg.norm(P-np.roll(P,1,0),axis=1)>.4]; m=len(P); X=P; sf=min(soft/s.z,.7*inrad(P)) if soft else 0.
        if soft and c2 is None and soft/s.z<=SOFTM:
            if min(step,2.5)<step and inrad(P)<9: P=dense(P,2.5)
            V,F,w=softmesh(P,soft/s.z)
            if len(F)==0: return s
            s.G.ovmesh(s.p.W(V,s.p.d-z*s.p.dz-.003),F,np.asarray(col,float),a*w,bias); return s
        if sf or c2 is not None:
            lo,hi=P.min(0),P.max(0); gd=gd or max(min(sf*.6 if sf else 30.,30.),7.); gx,gy=np.meshgrid(np.arange(lo[0]+gd/2,hi[0],gd),np.arange(lo[1]+gd/2,hi[1],gd*.87)); gx[1::2]+=gd/2; Q=np.c_[gx.ravel(),gy.ravel()]; A,B=P,np.roll(P,-1,0); e=B-A; L=np.maximum((e**2).sum(1),1e-9)
            def dist(X):
                r=X[:,None]-A[None]; u=np.clip((r*e[None]).sum(-1)/L[None],0,1); return np.linalg.norm(r-u[...,None]*e[None],axis=-1).min(1)
            if sf:      # a ring just inside the border carries the full colour, so the fade is even all round
                T=np.roll(P,-1,0)-np.roll(P,1,0); T/=np.maximum(np.linalg.norm(T,axis=1,keepdims=True),1e-6); sg=np.sign(np.sum(P[:,0]*np.roll(P[:,1],-1)-np.roll(P[:,0],-1)*P[:,1])); R=P+np.c_[-T[:,1],T[:,0]]*sg*sf; R=R[dist(R)>.82*sf]
            if len(Q):
                dy=B[:,1]-A[:,1]; dy=np.where(np.abs(dy)<1e-9,1e-9,dy); ins=(((A[None,:,1]>Q[:,None,1])!=(B[None,:,1]>Q[:,None,1]))&(Q[:,None,0]<(B[:,0]-A[:,0])[None]*(Q[:,None,1]-A[None,:,1])/dy[None]+A[None,:,0])).sum(1)%2==1; Q=Q[ins]; Q=Q[dist(Q)>max(gd*.3,sf*1.35)] if len(Q) else Q; X=np.vstack([P,Q])
            if sf: X=np.vstack([X,R])
        r=delaunay_2d_cdt([Vector(q) for q in X.tolist()],[],[list(range(m))],1,1e-4); V=np.array([(v.x,v.y) for v in r[0]]); F=np.array([f for f in r[2] if len(f)==3],int)
        if len(F)==0: return s
        al=a*np.clip(dist(V)/sf,0,1) if sf else a; C=np.asarray(col,float)
        if c2 is not None: d=V@np.asarray(ax,float); w=np.clip((d-d.min())/max(np.ptp(d),1e-6),0,1)
        if isinstance(c2,list):
            st=np.array([(q[0],)+tuple(q[1])+(1.,)*(4-len(q[1])) for q in c2],float); C=np.stack([np.interp(w,st[:,0],st[:,k]) for k in (1,2,3)],1); al=al*np.interp(w,st[:,0],st[:,4])
        elif c2 is not None: w=w[:,None]; C=C*(1-w)+np.asarray(c2,float)*w
        s.G.ovmesh(s.p.W(V,s.p.d-z*s.p.dz-.003),F,C,al,bias); return s
from fig13 import A490 as A490_
def cv0(t,x0,y0,z): return '|'.join(' '.join(f'{x0+x/z:.1f},{y0+y/z:.1f}' for x,y in pt(p)) for p in t.split('|'))
def cvl(t,x0,y0,z): return ';'.join(cv0(q.split('/')[0],x0,y0,z)+'/'+(q.split('/')+['.8'])[1] for q in t.split(';') if q.strip())
def mir(t,c=601.): return '|'.join(' '.join(f'{2*c-x:.1f},{y:.1f}' for x,y in pt(p)) for p in t.split('|'))
def mirl(t,c=601.): return ';'.join(mir(q.split('/')[0],c)+'/'+(q.split('/')+['.8'])[1] for q in t.split(';') if q.strip())
def ell(cx,cy,rx,ry,n=20,a0=0): return ' '.join(f'{cx+rx*math.cos(a):.1f},{cy+ry*math.sin(a):.1f}' for a in np.linspace(0,2*pi,n,endpoint=False)+a0)
# one pleat of a frill between two valleys, in units of its width / height: steps up, bulges, folds back under itself
PLEAT=np.array([(0,0),(.020,.22),(-.015,.42),(.03,.62),(.15,.84),(.34,.98),(.55,1.),(.74,.90),(.88,.70),(.950,.50),(.930,.30),(.885,.20),(.90,.06)],float)
def ruffle(V,H,flip=()):
    """top edge of a frill through the valleys V (left -> right), H = height of each pleat (outwards = to the left of the direction of travel)"""
    V=[np.array(v,float) for v in V]; o=[]; fold=[]
    for i,(a,b) in enumerate(zip(V[:-1],V[1:])):
        d=b-a; L=max(np.linalg.norm(d),1e-6); T=d/L; N=np.array([T[1],-T[0]]); h=H[i]; Q=PLEAT.copy()
        if h<9: Q=np.array([(0,0),(.25,.6),(.5,1.),(.75,.6)],float)
        if i in flip: Q=np.c_[1-Q[::-1,0],Q[::-1,1]]; Q=np.vstack([[(0,0)],Q[:-1]])
        P=a+Q[:,:1]*d+Q[:,1:]*h*N; o+=list(P); k=(2 if i in flip else 9) if h>=9 else None
        if k is not None: fold.append((P[k],P[min(k+2,len(P)-1)],N,T,h))
    o.append(V[-1]); return ' '.join(f'{x:.1f},{y:.1f}' for x,y in o),fold
def blouse(s,V,H,seam,left,bot,right,n=13,seed=0,flip=(),lw=.8,sh=True):
    """gathered top: frill on a cloth band. V 'x,y x,y ..' valleys of the frill; seam left->right; left/bot/right run round the band counter-clockwise from the seam start"""
    V=pt(V); top,fold=ruffle(V,H,flip); S=pt(seam); W_=(.42,.37,.35)
    s.a('W',left+'|'+bot+'|'+right+'|'+' '.join(f'{x:.1f},{y:.1f}' for x,y in reversed(S)),"1110",1.25,4.)
    if sh:
        R_=fitn(pt(right),30); c=np.mean(np.array(S),0); q=R_+(c-R_)*np.linspace(.05,.13,30)[:,None]; s.s(' '.join(f'{x:.1f},{y:.1f}' for x,y in q)+'|'+' '.join(f'{x:.1f},{y:.1f}' for x,y in R_),(.855,.830,.800),.95,(.1,.1),(1,0))
    gathers(s,seam,bot,n,seed,lw)
    e0,e1=S[0],S[-1]; s.a('W',top+f' {e1[0]},{e1[1]}|'+' '.join(f'{x:.1f},{y:.1f}' for x,y in reversed(S)),"10",1.2,3.); s.l(seam,lw,(.20,.15,.13),(.1,.1)); Sf=fitn(S,200); rs=np.random.RandomState(seed+3)
    for P,Q,N,T,h in fold:
        k=int(np.argmin(np.linalg.norm(Sf-(P-N*h*.9),axis=1))); e=Sf[k]; f_=lambda a,b,w,b_=0:' '.join(f'{x:.1f},{y:.1f}' for x,y in (a,(a+b)/2+T*b_*h,b))+f'/{w}'
        s.s(f_(Q,e-T*h*.10,1).split('/')[0]+'|'+f_(P+T*h*.03,e+T*h*.16,1,.10).split('/')[0],(.860,.838,.812),.9,(0,.4),(0,1)); s.l(f_(P,e+(P-e)*.18,.75,.06)+';'+f_(Q,e+(Q-e)*.30-T*h*.16,.6,-.05),lw,(.20,.15,.13),(.05,.5))
        if rs.rand()<.8: a=e+(P-e)*.55-T*h*rs.uniform(.5,.9); s.l(f_(a,e+(a-e)*.05-T*h*.25,.45),lw,W_,(.5,.2))
    return s
def gathers(s,top,bot,n=9,seed=0,lw=.8,a=.30,b=.34):
    """folds of the gathered cloth: slim curved leaves hanging from the seam and rising from the lower edge"""
    rs=np.random.RandomState(seed); A,B=fitn(pt(top),101),fitn(pt(bot),101); o=[]; L=[]
    for e,(P,Q,ln) in enumerate(((A,B,a),(B,A,b))):
        u0=(np.arange(n)+.5+rs.uniform(-.38,.38,n))/n*100
        for u in u0:
            if rs.rand()<.12: continue
            i=int(np.clip(u,1,99)); p,q=P[i],Q[int(np.clip(u+(50-u)*.10+rs.uniform(-3,3),0,100))]; d=(q-p)*ln*rs.uniform(.45,1.5); c=rs.uniform(-.10,.10)*np.linalg.norm(d); t=np.array([-d[1],d[0]])/max(np.linalg.norm(d),1e-6); p=p+d*.03; m=p+d*.5+t*c; r=p+d; w=rs.uniform(.6,1.15); f=lambda *k:' '.join(f'{x:.1f},{y:.1f}' for x,y in k)
            o.append(f(p,m,r)+f'/{w:.2f}')
            if rs.rand()<.55: g=rs.choice([-1,1])*rs.uniform(7,13); o.append(f(p+t*g,m+t*g*.9,p+d*.86+t*g*.25)+f'/{w*.75:.2f}'); L.append(f(p,m,r)+'|'+f(p+t*g,m+t*g*.9,p+d*.9+t*g*.2))
    if L: s.s(';'.join(L),(.862,.842,.815),.9,(.05,.5),(0,0),.8)
    s.l(';'.join(o),lw,(.33,.27,.25),(.04,.75)); return s
def lace(s,cx,ys,w,h,col=(.80,.70,.63),dk=(.15,.08,.06)):
    """crossed lacing: two thin straps with a dark edge, their ends bent into small holes"""
    n=len(s.G.O)
    for y in ys:
        for sg in (1,-1):
            a,b=(cx-sg*w,y-h),(cx+sg*w,y+h); q=f'{a[0]},{a[1]} {(a[0]+b[0])/2},{(a[1]+b[1])/2} {b[0]},{b[1]}'; s.l(q+'/3.1',1.,dk,(0,0),4.+.3*(sg<0)); s.l(q+'/1.25',1.,col,(0,0),4.1+.3*(sg<0))
        for sx in (1,-1):
            for sy in (1,-1): X,Y=cx+sx*w,y+sy*h; s.dot((X,Y),h*.165,h*.165,dk,4.8); s.dot((X+sx*.8,Y+sy*.8),h*.105,h*.105,(.93,.83,.75),4.9); s.dot((X-sx*1.4,Y-sy*1.4),h*.05,h*.05,dk,5.)
    for i in range(n,len(s.G.O)):          # their width stays as typed
        it=list(s.G.O[i])
        if it[0]=='s': it[9]=np.ones(len(it[1])); s.G.O[i]=tuple(it)
    return s
SKS=(.950,.790,.715); SKP=(.965,.835,.775); CS=(.592,.620,.662); ND=(.400,.425,.460); WS=(.862,.842,.812); LC=(.20,.20,.23)
def dash(s,t,w=.6,col=(.45,.23,.16),on=7,off=5,z=4.):
    """stitching"""
    for q in t.split(';'):
        c=fitn(pt(q),200); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))]; at=lambda u:' '.join(f'{np.interp(v,L,c[:,0]):.1f},{np.interp(v,L,c[:,1]):.1f}' for v in (u,u+on/2,min(u+on,L[-1])))
        s.l(';'.join(at(u) for u in np.arange(0,max(L[-1]-on*.5,1),on+off)),w,col,(.05,.05),z)
    return s
def laces(s,cs,w,h,col=(.40,.27,.21),lw=.75):
    """small crossed laces"""
    for x,y in cs: s.l(f'{x-w},{y-h} {x},{y} {x+w},{y+h};{x+w},{y-h} {x},{y} {x-w},{y+h}',lw*2.2,(.16,.10,.08),(0,0)); s.l(f'{x-w},{y-h} {x},{y} {x+w},{y+h};{x+w},{y-h} {x},{y} {x-w},{y+h}',lw,col,(0,0))
    return s
def pommel(s,x,y,R,r): s.ring((x,y),R,r,.9); return s
def grip(s,t,n=6,ct="1010",w=1.1):
    """wrapped handle: outline 'left side|end|right side|end' + binding lines"""
    s.a('R',t,ct,w); g=[pt(q) for q in t.split('|')]; A,B=fitn(g[0],n+2),fitn(g[2],n+2)[::-1]; s.l(';'.join(f'{a[0]:.1f},{a[1]:.1f} {(a[0]+b[0])/2+1:.1f},{(a[1]+b[1])/2+2.5:.1f} {b[0]:.1f},{b[1]:.1f}' for a,b in zip(A[1:-1],B[1:-1])),.55,(.52,.40,.28),(.05,.15)); return s
def bow_(s,c,loops,tails,w=.95):
    for t in tails: s.a('O',t,None,w,2.)
    for t in loops: s.a('O',t,None,w,2.)
    s.a('O',ell(c[0],c[1],c[2],c[2]*.95,8),None,w,2.); return s
class Tape:
    """records the calls of a drawing so that two drawings with the same build can be blended"""
    def __init__(s): s.q=[]
    def __getattr__(s,n):
        if n.startswith('__'): raise AttributeError(n)
        def f(*a,**k): s.q.append((n,a,k)); return s
        return f
def _bl(a,b,t):
    if type(a) is type(b) and not isinstance(a,(list,tuple)) and a==b: return a
    if isinstance(a,str) and isinstance(b,str):
        if ',' not in a: return a
        return mxl(a,b,t) if '/' in a else ';'.join(mx(p,q,t) for p,q in zip(a.split(';'),b.split(';'))) if ';' in a else mx(a,b,t)
    if type(a) is int and type(b) is int: return int(round(a*(1-t)+b*t))
    if isinstance(a,(int,float)) and isinstance(b,(int,float)) and not isinstance(a,bool): return a*(1-t)+b*t
    if isinstance(a,(tuple,list)) and isinstance(b,(tuple,list)) and len(a)==len(b): return type(a)(_bl(x,y,t) for x,y in zip(a,b))
    return a
def between(s,fa,fb,t):
    """in-between of two drawings that make the same calls in the same order"""
    A,B=Tape(),Tape(); fa(A); fb(B); assert len(A.q)==len(B.q),(len(A.q),len(B.q))
    for (n,a,k),(m,b,l) in zip(A.q,B.q):
        assert n==m,(n,m); getattr(s,n)(*[_bl(x,y,t) for x,y in zip(a,b)],**{i:_bl(k[i],l.get(i,k[i]),t) for i in k})
    return s
for _n in ('blouse','ruffle','gathers','lace','dash','laces','pommel','grip','bow_'): (setattr(Stage,_n,globals()[_n]) if _n!='ruffle' else None)

BD=(.670,.510,.430); SOLE=(.335,.255,.215)
def sole(s,t,w=.95):
    """dark sole or heel: flat shape with its own ink, pieces separated by |"""
    s.a('O',t,None,w,1.); s.fill(t,SOLE,1.,0); return s
def paint_(s,t,w=.95,sh=None,ct=None):
    """stroke of white paint: outline, optional soft pink shade along one side"""
    if s.p is None: s.pen('W')
    g=t.split('|'); ct=(ct or '1')+(ct or '1')[-1]*len(g); s.fill(t,(.985,.955,.930),1.,0,step=3.5,bias=1e6)
    if sh: s.fill(sh,(.965,.850,.800),.8,5,step=3.5,bias=1e6)
    for q,k in zip(g,ct):
        if k!='0': P=fitn(s.m(pt(q)),max(16,len(pt(q))*8)); s.G.stroke(s.p.W(P,s.p.d-.004),s.sw*w*.8,(.13,.10,.09),taper=(.06,.06),bias=1e6,a=.95)
    return s
Stage.sole=sole; Stage.paint_=paint_

def grow(P,d):
    """push a closed outline outwards by d px along its normals"""
    t=np.roll(P,-1,0)-np.roll(P,1,0); n=np.stack([t[:,1],-t[:,0]],1)/np.maximum(np.hypot(*t.T),1e-6)[:,None]; x,y=P.T; a=(x*np.roll(y,-1)-y*np.roll(x,-1)).sum()
    return P+n*d*(1 if a>0 else -1)
def rim_(s,t,k=1.):
    """thin dark rim under a flying speck, if the shot asks for it (s.rim = width in study px)"""
    if not s.rim: return
    P=np.array(pt(t.replace('|',' ')),float); P=P[np.r_[True,np.hypot(*np.diff(P,axis=0).T)>.4]]
    if np.hypot(*(P[0]-P[-1]))<.4: P=P[:-1]
    if len(P)>2: c=P.mean(0); L=np.hypot(*(P-c).T).max(); P=np.array(fitn(np.vstack([P,P[:1]]),max(16,3*len(P))))[:-1]; s.fill(' '.join(f'{x:.2f},{y:.2f}' for x,y in grow(P,s.rim*k*s.z)),(.055,.065,.10),1.,0,step=2.5,bias=1e6)
def fleck(s,*ts):
    """flying droplets of white paint, no ink"""
    for t in ts: rim_(s,t); s.fill(t,(.988,.998,1.012),1.,0,step=2.5,bias=1e6)      # painted over everything, also over the bare ground
    return s
Stage.fleck=fleck

def rt(t,cx,cy,a,k=1.):
    """rotate (degrees, clockwise on screen) and scale an outline string about a point"""
    c,n=math.cos(math.radians(a))*k,math.sin(math.radians(a))*k
    def q(w):
        h,_,z=w.partition('/'); x,y=(float(v) for v in h.split(',')); x-=cx; y-=cy; return f'{cx+x*c-y*n:.1f},{cy+x*n+y*c:.1f}'+(('/'+z) if z else '')
    return re.sub(r'-?[\d.]+,-?[\d.]+(?:/[\d.]+)?',lambda m:q(m.group(0)),t)

Stage.off=None; Stage.wp=None; Stage.wq=None      # local warp of a drawing part, and a last one for the whole sheet (1200-px coordinates)
def _m(s,P):
    Q=np.asarray(P,float)/s.z+s.o; Q=Q if s.wp is None else s.wp(Q); Q=Q if s.wq is None else s.wq(Q); return Q if s.off is None else s.off(Q)      # off: fine registration of one whole drawing
Stage.m=_m
PIC=(1200.,1920/.9)
def bleed(P,Q,ok,closed):
    """what was typed to run out of the picture still does so after the fine registration has moved it a little: P typed, Q moved points; ok = points that count as lying on the border when typed up to 3.5 px inside it"""
    n=len(P); Q=np.array(Q,float)
    for ax,far in ((0,0),(0,1),(1,0),(1,1)):
        d=lambda X:(PIC[ax]-X[...,ax]) if far else X[...,ax]
        d0,d1=d(P),d(Q); near=(d0<=-2)|((d0<=3.5)&ok); need=near&(d1>-6)
        if not need.any() or near.all(): continue
        k0=int(np.flatnonzero(~near)[0]); I=[(k0+i)%n for i in range(n)] if closed else list(range(n)); runs=[]; new=Q.copy()
        for i in I:
            if near[i]: runs[-1].append(i) if runs and runs[-1] else runs.append([i])
            elif runs and runs[-1]: runs.append([])
        for g in (g for g in runs if g):
            for i in g:
                if not need[i]: continue
                e=[q for q,c in ((i-1,i==g[0]),(i+1,i==g[-1])) if c and (closed or 0<=q<n)]
                if len(e)==1 or (len(e)==2 and not closed):      # carried on in its own direction
                    q=e[0]%n; v=Q[i]-Q[q]; L=np.linalg.norm(v); out=d1[q]-d1[i]
                    if out>.2*L: new[i]=Q[i]+v*min((d1[i]+10)/out,60/L)
                c=d(new[i])
                if c>-10: new[i,ax]+=(c+10)*(1 if far else -1)
        Q=new
    return Q
def _mo(s,S,ink=None):
    R=[s.m(q) for q in S]
    if s.off is None: return R
    k=s.off; s.off=None; R0=[s.m(q) for q in S]; s.off=k; n=len(S); ink=[0]*n if ink is None else list(ink)+[1]*(n-len(ink)); P=np.vstack([q[:-1] for q in R0]); Q=np.vstack([q[:-1] for q in R]); ok=[]
    for i in range(n): ok+=[not ink[i] or not ink[i-1]]*(len(S[i])>1)+[not ink[i]]*(len(S[i])-2)
    Q2=bleed(P,Q,np.array(ok),True)
    if Q2 is None or np.array_equal(Q2,Q): return R
    o=[]; a=0
    for q in S: b=a+len(q)-1; o.append(np.vstack([Q2[a:b],Q2[b%len(Q2)][None]])); a=b
    return o
def _ms(s,P):
    Q=s.m(P)
    if s.off is None: return Q
    k=s.off; s.off=None; P0=s.m(P); s.off=k; ok=np.zeros(len(Q),bool); ok[0]=ok[-1]=True; return bleed(P0,Q,ok,False)
def _mc(s,P):
    Q=s.m(P)
    if s.off is None: return Q
    k=s.off; s.off=None; P0=s.m(P); s.off=k; return bleed(P0,Q,np.ones(len(Q),bool),True)
Stage.mo=_mo; Stage.ms=_ms; Stage.mc=_mc
def bend(*rows):
    """warp: rows (y, dx, dy) in 1200 coordinates, linear in between"""
    r=np.array(rows,float)
    def f(Q):
        Q=np.array(Q,float); y=Q[...,1].copy(); Q[...,0]+=np.interp(y,r[:,0],r[:,1]); Q[...,1]+=np.interp(y,r[:,0],r[:,2]); return Q
    return f

SOFTM=float(os.environ.get('SOFTM','4'))      # up to this width (study px) a melting border is centred on the outline
def dense(P,d):
    """closed polygon with points at most d apart"""
    o=[]
    for a,b in zip(P,np.roll(P,-1,0)): k=max(1,int(np.ceil(np.linalg.norm(b-a)/d))); o+=[a+(b-a)*i/k for i in range(k)]
    return np.array(o)
def softmesh(P,sf):
    """closed outline with a melting border of width sf centred on it: vertices, triangles, weights (half on the outline, nothing sf/2 outside, full sf/2 inside); narrow ends keep a middle line"""
    from mathutils.geometry import delaunay_2d_cdt
    from mathutils import Vector
    m=len(P); A,B=P,np.roll(P,-1,0); E=B-A; L=np.maximum((E**2).sum(1),1e-9); T=B-np.roll(P,1,0); T/=np.maximum(np.linalg.norm(T,axis=1,keepdims=True),1e-6)
    sg=np.sign(np.sum(A[:,0]*B[:,1]-B[:,0]*A[:,1])) or 1.; N=np.c_[T[:,1],-T[:,0]]*sg      # outwards
    c=lambda a,b:a[...,0]*b[...,1]-a[...,1]*b[...,0]; D=-N; AO=A[None]-P[:,None]; den=c(D[:,None],E[None]); den=np.where(np.abs(den)<1e-9,1e-9,den); t=c(AO,E[None])/den; u=c(AO,D[:,None])/den
    ok=(t>.05)&(u>=0)&(u<=1); i=np.arange(m); ok[i,i]=ok[i,(i-1)%m]=False; w=np.where(ok,t,1e9).min(1); h=np.minimum(sf/2,w/2)
    def dist(X):
        r=X[:,None]-A[None]; v=np.clip((r*E[None]).sum(-1)/L[None],0,1); return np.linalg.norm(r-v[...,None]*E[None],axis=-1).min(1)
    I=P-N*h[:,None]; d=dist(I); I=I[d>.7*h]; _,k=np.unique(np.round(I/.6).astype(int),axis=0,return_index=True); I=I[np.sort(k)]
    r=delaunay_2d_cdt([Vector(q) for q in np.vstack([P,I]).tolist()],[],[list(range(m))],1,1e-4); V=np.array([(v.x,v.y) for v in r[0]]); F=np.array([f for f in r[2] if len(f)==3],int).reshape(-1,3)
    if len(F):      # outlines with a slit round a hole: keep what the outline really runs round (winding number)
        C=V[F].mean(1); up=(A[None,:,1]<=C[:,None,1])&(B[None,:,1]>C[:,None,1]); dn=(A[None,:,1]>C[:,None,1])&(B[None,:,1]<=C[:,None,1]); sd=c(E[None],C[:,None]-A[None]); F=F[((up&(sd>0)).sum(1)-(dn&(sd<0)).sum(1))!=0]
    if len(F)==0: return V,F,None
    k=len(V); j=(i+1)%m; Q=np.vstack([np.c_[k+i,k+j,k+m+j],np.c_[k+i,k+m+j,k+m+i]]); return np.vstack([V,P,P+N*h[:,None]]),np.vstack([F,Q]),np.r_[np.clip(.5+dist(V)/sf,0,1),np.full(m,.5),np.zeros(m)]
def inrad(P):
    """radius of the largest circle that fits into a closed outline (coarse)"""
    lo,hi=P.min(0),P.max(0); g=max(np.max(hi-lo)/60,1.5); gx,gy=np.meshgrid(np.arange(lo[0]+g/2,hi[0],g),np.arange(lo[1]+g/2,hi[1],g)); Q=np.c_[gx.ravel(),gy.ravel()]; A,B=P,np.roll(P,-1,0); dy=B[:,1]-A[:,1]; dy=np.where(np.abs(dy)<1e-9,1e-9,dy)
    ins=(((A[None,:,1]>Q[:,None,1])!=(B[None,:,1]>Q[:,None,1]))&(Q[:,None,0]<(B[:,0]-A[:,0])[None]*(Q[:,None,1]-A[None,:,1])/dy[None]+A[None,:,0])).sum(1)%2==1; Q=Q[ins]
    if len(Q)==0: return 1.
    e=B-A; r=Q[:,None]-A[None]; u=np.clip((r*e[None]).sum(-1)/np.maximum((e**2).sum(1),1e-9)[None],0,1); return float(np.linalg.norm(r-u[...,None]*e[None],axis=-1).min(1).max())

def tps(t,k=1.):
    """smooth warp through landmarks 'x,y>x2,y2 ...' (1200 coordinates); k scales the displacement"""
    A=[];B=[]
    for q in t.split(): a,b=q.split('>'); A.append([float(v) for v in a.split(',')]); B.append([float(v) for v in b.split(',')])
    A,B=np.array(A)/1000.,np.array(B)/1000.; n=len(A); U=lambda r:np.where(r>1e-9,r*r*np.log(np.maximum(r,1e-9)),0.); K=U(np.linalg.norm(A[:,None]-A[None],axis=2))+np.eye(n)*1e-4; P=np.c_[np.ones(n),A]; M=np.block([[K,P],[P.T,np.zeros((3,3))]]); W=np.linalg.solve(M,np.vstack([(B-A)*k,np.zeros((3,2))]))
    def f(Q):
        Q=np.asarray(Q,float); S=Q.shape; q=Q.reshape(-1,2)/1000.; R=U(np.linalg.norm(q[:,None]-A[None],axis=2)); return ((q+R@W[:n]+np.c_[np.ones(len(q)),q]@W[n:])*1000.).reshape(S)
    return f

def _hole(s,t,ct=None,w=1.1):
    """a gap in the cloth: the backdrop shows through"""
    p=s.pen('C',.012); keep=p.line; p.line=0; g=[pt(q) for q in t.split('|')]; n=len(g); C=[1.]*n if ct is None else [0. if c=='0' else 1. if c=='1' else int(c)/10 for c in ct]; C+=[C[-1]]*(n-len(C))
    p.area([s.m(q+([g[(i+1)%n][0]] if q[-1]!=g[(i+1)%n][0] else [])) for i,q in enumerate(g)],w=w,b=.2,ct=C,step=5.); p.line=keep; return s
Stage.hole=_hole

# fills that directly follow a piece go beneath that piece's ink (switch on with Stage.und=True)
Stage.und=False; Stage._k=None
_a0=Stage.a; _f0=Stage.fill
def _a1(s,*a,**k):
    G=s.G; n=len(G.O); r=_a0(s,*a,**k); s._k=[n,len(G.O)] if s.und else None; return r
def _f1(s,*a,**k):
    G=s.G; n=len(G.O); r=_f0(s,*a,**k)
    if s._k and s._k[1]==n:
        new=G.O[n:]; del G.O[n:]; i=s._k[0]; G.O[i:i]=new; s._k=[i+len(new),len(G.O)]
    return r
Stage.a=_a1; Stage.fill=_f1

Stage.lk=1.       # scales the width of typed inner lines
_l0=Stage.l
def _l1(s,t,w=.8,*a,**k):
    if s.lk!=1.: t=';'.join('%s/%.3f'%(q.split('/')[0],float(q.split('/')[1] if '/' in q else w)*s.lk) for q in t.split(';') if q.strip())
    return _l0(s,t,w,*a,**k)
Stage.l=_l1
