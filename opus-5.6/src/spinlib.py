"""Drawing kit for the turn of shot 13 (f437-457). Every shape is a hand-read outline, lifted to an inflated clump; later shapes lie nearer to the camera.
Coordinates are pixels of the study sheet named in at(x0,y0,zoom): x = x0 + X/zoom on the 1200-px scale."""
from fig13 import *
H1=(.930,.845,.715); H2=(.905,.803,.655); PALE=(.86,.84,.81); CD=(.470,.495,.530); SK2=(.945,.765,.690); RED=(.985,.735,.670)
INK_={'H':INKH,'S':INKS,'C':INKC,'N':INKC,'W':(.17,.13,.12),'K':INKB,'T':INKB,'B':INKB,'P':INKB,'G':INKB,'R':INKB,'O':INKB,'X':INKB,'V':(.15,.11,.09)}
MAT_={'H':'hairm','S':'skin','C':'coat','N':'lining','W':'blouse','K':'corset','T':'short','B':'belt','P':'pouch','G':'gold','R':'grip','O':'boot','X':'scabl','V':'flypt'}
SHD_={'H':H1,'S':SHS,'C':SHC,'N':CD,'W':(.80,.768,.728),'K':(.40,.30,.26),'T':(.86,.82,.78),'B':ORS,'P':(.600,.345,.265),'G':(.800,.610,.300),'R':(.850,.790,.700),'O':SHB,'X':(.640,.420,.335),'V':(.900,.850,.770)}
def pt(t): return [tuple(float(v) for v in q.split(',')) for q in t.split()]
class Spin:
    def __init__(s,G,cam,A,dc,sw=2.7): s.G,s.cam,s.A,s.dc,s.sw=G,cam,A,dc,sw; s.d=.20; s.hl=None; s.at(0,0,1.); s.p=None; Spin.last=s
    def at(s,x0,y0,z): s.o=np.array([x0,y0],float); s.z=z; return s
    def m(s,P): return np.asarray(P,float)/s.z+s.o
    def mo(s,S,ink=None): return [s.m(q) for q in S]      # a closed outline in pieces / an open stroke (Stage lets them run out of the picture)
    def ms(s,P): return s.m(P)
    def pen(s,k,st=.010):
        s.d-=st; s.p=pen(s.G,s.cam,s.A,1.,s.dc+s.d,MAT_[k],getattr(s,'ik',INK_).get(k,INK_[k]),SHD_[k],s.sw,None,s.hl if k=='H' else None,.0022)
        if k=='H' and s.hl is None: s.hl=s.p.line
        return s.p
    def a(s,k,t,ct=None,w=1.2,b=5.,st=.010):
        """closed outline: pieces separated by |, neighbouring pieces share their corner; ct = ink per piece (0-9 tenths, 1 = full)"""
        p=s.pen(k,st); g=[pt(q) for q in t.split('|')]; n=len(g); C=[1.]*n if ct is None else [0. if c=='0' else 1. if c=='1' else int(c)/10 for c in ct]; C+=[C[-1]]*(n-len(C)); S=[]; K_=[]
        for i in range(n):
            q,e=g[i],g[(i+1)%n][0]; j=(i+1)%n; gap=q[-1]!=e
            if gap and (C[i]>0)==(C[j]>0): q=q+[e]; gap=False      # corner reached by the piece itself
            if len(q)>1: S.append(q); K_.append(C[i])
            if gap: S.append([q[-1],e]); K_.append(0.)
        n0=len(s.G.O); R=s.mo(S,K_); p.area(R,w=w,b=b,ct=K_,step=5.); s.G.outl=getattr(s.G,'outl',[])+[it for it in s.G.O[n0:] if it[0]=='s']      # contour ink, see touch
        if k=='S': s.PS=getattr(s,'PS',[])+[np.vstack(R)]
        return s
    def hole(s,t,ct=None,w=1.1):
        """a gap between strands: the picture ground shows through (line id 0 = nothing drawn here)"""
        p=s.pen('H',.004); keep=p.line; p.line=0; g=[pt(q) for q in t.split('|')]; n=len(g); C=[1.]*n if ct is None else [int(c) if c in '01' else int(c)/10 for c in ct]; C+=[C[-1]]*(n-len(C))
        p.area(s.mo([q+([g[(i+1)%n][0]] if q[-1]!=g[(i+1)%n][0] else []) for i,q in enumerate(g)],C),w=w,b=.2,ct=C,step=5.); p.line=keep; return s
    def l(s,t,w=.8,col=None,tap=(.35,.35),z=4.,a=1.):
        if col is None and s.p.mat=='hairm_t': col=(.33,.25,.175)        # strands inside the hair: a lighter brown than its outline
        for q in t.split(';'):
            q=q.strip()
            if not q: continue
            q,ww=(q.split('/')+[None])[:2] if '/' in q else (q,None); s.p.i(s.ms(pt(q)),float(ww) if ww else w,z,tap,a=a,col=col)
        return s
    def s(s_,t,col=None,a=.9,tp=(.3,.3),e=(1,1),z=1.):
        for q in t.split(';'): L,R=q.split('|'); soft(s_.p,s_.m(pt(L)),s_.m(pt(R)),z,col or s_.p.shade,a,tp,e)
        return s_
    def dot(s,c,rx,ry,col,z=4.): disc(s.p,s.m([c])[0],rx/s.z,ry/s.z,z,col); return s
    def blush(s,c,rx,ry,a=.6): blob(s.p,s.m([c])[0],rx/s.z,ry/s.z,1.,RED,a,1.5); return s
    def eye(s,c,rx,ry,z=2.,lid=None):
        iris(s.p,s.m([c])[0],rx/s.z,ry/s.z,z); return s
    def white(s,t): ngon(s.p,s.m(pt(t)),1.5,(.985,.975,.970)); return s
    def ring(s,c,ro,ri,w=1.): p=s.pen('G'); p.torus(tuple(s.m([c])[0]),(ro/s.z,ro/s.z*1.06),(ri/s.z,ri/s.z*1.15),z=2.); return s
def ticks(a,b,n,dx,dy,seed=0):
    """short strokes strung between two points"""
    rs=np.random.RandomState(seed); a,b=np.array(a,float),np.array(b,float); o=[]
    for k in range(n): c=a+(b-a)*(k+.5+rs.uniform(-.2,.2))/n; e=c+np.array([dx,dy])*rs.uniform(.7,1.3); o.append(f'{c[0]:.1f},{c[1]:.1f} {(c[0]+e[0])/2+1:.1f},{(c[1]+e[1])/2:.1f} {e[0]:.1f},{e[1]:.1f}')
    return ';'.join(o)
def scal(t,step=17,h=5.,seed=0):
    """scalloped frill edge along a line"""
    c=fitn(pt(t),240); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))]; n=max(3,int(L[-1]/step)); rs=np.random.RandomState(seed); q=np.linspace(0,L[-1],n+1); q[1:-1]+=rs.uniform(-.18,.18,n-1)*step; o=[]
    at=lambda u:np.array([np.interp(u,L,c[:,k]) for k in (0,1)])
    for a,b in zip(q[:-1],q[1:]):
        A,B=at(a),at(b); d=(B-A)/max(np.linalg.norm(B-A),1e-6); N=np.array([d[1],-d[0]]); hh=h*rs.uniform(.75,1.2)
        o+=[A,A+.22*(B-A)+N*hh*.8,A+.5*(B-A)+N*hh,A+.78*(B-A)+N*hh*.8]
    o.append(at(L[-1])); return ' '.join(f'{x:.1f},{y:.1f}' for x,y in o)
def gath(top,bot,n=11,seed=0,a=.42,b=.40):
    """gathers of the band: folds that start at the frill seam and at the lower edge and run out in between"""
    rs=np.random.RandomState(seed); A,B=fitn(pt(top),101),fitn(pt(bot),101); o=[]
    for k in range(n):
        u=(k+.5+rs.uniform(-.3,.3))/n*100; i=int(np.clip(u,0,100)); p,q=A[i],B[int(np.clip(u+rs.uniform(-2,2),0,100))]; m=lambda t,s_:p+(q-p)*t+np.array([s_,0]); la=a*rs.uniform(.6,1.25); lb=b*rs.uniform(.6,1.25); s_=rs.uniform(-2.5,2.5)
        if rs.rand()<.85: o.append(f'{m(.02,0)[0]:.1f},{m(.02,0)[1]:.1f} {m(la*.5,s_)[0]:.1f},{m(la*.5,s_)[1]:.1f} {m(la,s_*.4)[0]:.1f},{m(la,s_*.4)[1]:.1f}')
        p2=p+np.array([rs.uniform(4,9),0]); q2=q+np.array([rs.uniform(4,9),0]); m2=lambda t,s_:p2+(q2-p2)*t+np.array([s_,0])
        if rs.rand()<.85: o.append(f'{m2(.98,0)[0]:.1f},{m2(.98,0)[1]:.1f} {m2(1-lb*.5,-s_)[0]:.1f},{m2(1-lb*.5,-s_)[1]:.1f} {m2(1-lb,-s_*.3)[0]:.1f},{m2(1-lb,-s_*.3)[1]:.1f}')
    return ';'.join(o)
def band(s,top,right,bot,seam,left='',n=12,seed=0,step=17):
    """gathered top with a frill: top edge, right side, lower edge (right to left), left side, seam of the frill"""
    s.a('W',scal(top,step,5.,seed)+'|'+right+'|'+bot+('|'+left if left else ''),'1'*(4 if left else 3)); s.l(seam,.75,None,(.1,.1)); rb=' '.join(reversed(bot.split()))
    s.l(gath(seam,rb,n,seed),.55,(.42,.37,.35),(.05,.7)); T=fitn(pt(top),n+3); M_=fitn(pt(seam),n+3); s.l(';'.join(f'{(b[0]*.92+a[0]*.08):.1f},{(b[1]*.92+a[1]*.08):.1f} {(a[0]*.6+b[0]*.4):.1f},{(a[1]*.6+b[1]*.4):.1f}' for a,b in zip(T[1:-1],M_[1:-1])),.45,(.45,.40,.38),(.05,.6)); return s
def head_(s,t,ct):
    """face: the ink of the hairline belongs to the hair"""
    p=s.a('S',t,ct,1.15).p; return s
def ear_(s,t,ct,ln): s.a('S',t,ct,1.05,3.).l(ln,.7,None,(.3,.3)); return s
