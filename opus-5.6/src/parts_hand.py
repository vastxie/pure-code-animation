from geo import *
from mats import M
from parts_boot import INK
# hand space: wrist at origin, +y towards fingertips, +x towards thumb, +z = back of hand (palm faces -z). Right-hand mirror through `mir`.
F_BASE=np.array([(.0235,.076,.000),(.0080,.081,.002),(-.0075,.078,.001),(-.0215,.070,-.002)])
F_LEN=np.array([(.036,.025,.021),(.041,.028,.022),(.038,.026,.021),(.029,.020,.018)])
F_RAD=np.array([.0082,.0084,.0080,.0070])
def hand_pose(curl=(0,0,0,0),spread=1.,thumb=(0.,0.),fan=(12,3,-6,-15),bend=None):
    return dict(curl=np.asarray(curl,float),spread=spread,thumb=thumb,fan=np.asarray(fan,float),bend=bend)
def finger_chain(i,curl,fan,tipx=1.0,fl=1.):
    b=F_BASE[i]; p=[b]; a=0.; f=math.radians(fan); 
    for k,(l,c) in enumerate(zip(F_LEN[i],(62,95,60))):
        a+=math.radians(c*(curl if np.isscalar(curl) else curl[k])); d=np.array([math.sin(f)*math.cos(a),math.cos(f)*math.cos(a),-math.sin(a)]); p.append(p[-1]+d*l*fl*(tipx if k==2 else 1))
    return np.array(p)
def hand(G,R,t,pose,s=1.0,mir=False,mat='skin',vox=.0019,lines=True,goo=0.,phase=0.,wrist=.06,grow=1.,tipx=None,nails=False,line_w=1.9,crease=True,fl=1.,fr=1.):
    """R columns = hand axes in world, t = wrist position"""
    R=np.asarray(R,float); t=np.asarray(t,float); mx=np.array([-1. if mir else 1.,1,1])
    ch=[finger_chain(i,pose['curl'][i],pose['fan'][i]*pose['spread'],1. if tipx is None else tipx[i],fl) for i in range(4)]
    ta,tb=pose['thumb']   # ta: abduction out (deg), tb: flexion across the palm (deg)
    A=math.radians(38+ta); Bz=math.radians(tb)
    d1=np.array([math.sin(A)*math.cos(Bz),math.cos(A)*math.cos(Bz),-math.sin(Bz)]); A2=A-math.radians(14+tb*.35); d2=np.array([math.sin(A2)*math.cos(Bz*1.4),math.cos(A2)*math.cos(Bz*1.4),-math.sin(Bz*1.4)])
    t0=np.array([.0165,.020,-.004]); t1=t0+d1*.034; t2=t1+d1*.028; t3=t2+d2*.024
    def f(P):
        P=P*mx
        d=sd_ell(P,(.000,.047,.000),(.0295,.043,.0145)); d=smin(d,sd_cone(P,(.019,.068,.0),(-.018,.064,-.001),.0105,.0095),.012)
        d=smin(d,sd_cone(P,(0,-wrist,0),(0,.012,0),.0148,.0155),.020)
        d=smin(d,sd_cone(P,t0,t1,.0135,.0100),.014)
        d=smin(d,sd_ell(P,(-.017,.030,-.006),(.012,.022,.010)),.010)
        if grow<1:   # emerging: fingers clipped to a blob
            pass
        th=sd_chain(P,[t1*1.,t2,t3],[.0100,.0088,.0068],.004); d=smin(d,th,.008)
        for i in range(4):
            c=ch[i]; r=F_RAD[i]*fr; e=sd_chain(P,[F_BASE[i]+(0,-.012,0),c[1],c[2],c[3]],[r*1.12,r*1.04,r*.93,r*.70],.0006)
            d=smin(d,e,.0060)
        if goo>0: d=d-goo*(.006*np.sin(P[:,0]*140+phase)*np.sin(P[:,1]*120+phase*1.7)*np.sin(P[:,2]*130)+.002)
        return d
    pts=np.vstack([c for c in ch]+[[t3],[t2],[(-.034,-wrist,-.02)],[(.034,.06,.02)]])*mx; lo=pts.min(0)-.014; hi=pts.max(0)+.014
    V,F,N=sdf_mesh(f,lo,hi,vox)
    G.group(); V=V*s@R.T+t; 
    if np.linalg.det(R)*(-1 if mir else 1)<0 and not mir: F=F[:,::-1]
    elif mir and np.linalg.det(R)<0: F=F[:,::-1]
    lid=G.mesh(V,F,M[mat],N=N@R.T)
    W=lambda p:(np.asarray(p,float)*mx*s)@R.T+t
    if lines:
        ray=Ray(V,F); c=(.70,.42,.34)
        def ln(p,w=line_w,back=False,a=.95):
            dr=R[:,2]*(1 if not back else -1); q=ray.line(W(p)-dr*0,dr,20)
            if q is not None: G.stroke(q,w*(line_w/1.9)**1.5,c,a=a,taper=(.35,.45),bias=.003)
        if crease:
            ln([(.026,.058,-.05),(.012,.050,-.05),(.0045,.032,-.05),(.005,.014,-.05)],2.2)
            ln([(.024,.062,-.05),(.006,.057,-.05),(-.016,.044,-.05)],1.8,a=.8)
            ln([(-.026,.060,-.05),(-.010,.0625,-.05),(.008,.070,-.05)],1.6,a=.6)
            ln([(-.012,.004,-.05),(.0,.007,-.05),(.012,.004,-.05)],1.6,a=.7)
    return ch
def fist(): return hand_pose((1.,1.,1.,1.),.3,(-14,52))
def relaxed(k=.25): return hand_pose((k,k*1.1,k*1.25,k*1.4),.55,(-10,18))
def openh(): return hand_pose((.02,.0,.02,.05),1.9,(22,4))

def arm_skin(G,el,wr,r0=.027,r1=.0185,mat='skin',frm=0.,to=1.):
    G.group(); p=spline(np.array([el,lerp(np.asarray(el,float),np.asarray(wr,float),.5),wr]),24); G.tube(p,np.linspace(r0,r1,24),M[mat],nu=28)

def sleeve(G,sh,el,wr,xf=None,r=(.044,.052,.060,.066),cuff=True,seed=0,mat='coat',out=None,cw=.034,goo=0.,gloss=0.,phase=0.,start=0.0,hem_flare=1.0,frill_h=.034,puff=.018,folds=9,band=True,lw=2.3,bag=1.,cuffw=1.):
    """wide gathered sleeve: shoulder -> elbow -> wrist, band and ruffle at the wrist"""
    G.group(); sh,el,wr=[np.asarray(x,float) for x in (sh,el,wr)]
    n=170; nu=220; ax=nrm(wr-el); a1=nrm(el-sh)
    e1=wr-ax*.030; c=spline(np.array([sh,lerp(sh,el,.5),el-a1*.01+ax*.01,lerp(el,wr,.45),e1]),n); v=np.linspace(0,1,n)[:,None]
    rad=np.interp(v[:,0],[0,.25,.5,.72,.90,.97,1.],[r[0],r[1],r[2],r[3],r[3]*.86,cw*1.05,cw*.92])
    # gravity sag: belly hangs down
    ref=np.array([0,0,1.]) if abs(ax[2])<.9 and abs(a1[2])<.9 else np.array([0,-1.,0]); fr=frames(c,ref); T,A,B=fr; th=np.linspace(0,2*pi,nu,endpoint=False)[None]
    rs=np.random.RandomState(seed); Wm=r[2]; L=np.linalg.norm(np.diff(c,axis=0),axis=1).sum(); X=np.broadcast_to(th*Wm,(n,nu)); Y=np.broadcast_to(v*L,(n,nu)); cr=[]
    for i in range(folds):   # long diagonal drapes + elbow compression folds
        t0=rs.uniform(0,2*pi); 
        if i<folds*.55: z0=rs.uniform(.12,.55); z1=z0+rs.uniform(.18,.34); dt=rs.uniform(-1.3,1.3)
        else: z0=rs.uniform(.36,.62); z1=z0+rs.uniform(-.05,.07); dt=rs.choice([-1,1])*rs.uniform(.7,1.3)
        cr.append(dict(c=[(t0*Wm,z0*L),((t0+dt*.45)*Wm,lerp(z0,z1,.5)*L),((t0+dt)*Wm,z1*L)],d=.010*bag,w=.012,sh=.012,k=.55,side=rs.choice([-1,1]),over=.003))
    for i in range(11):      # gathers entering the wrist band
        t0=i/11*2*pi+rs.uniform(-.2,.2); cr.append(dict(c=[(t0*Wm,.985*L),((t0+rs.uniform(-.12,.12))*Wm,(.985-rs.uniform(.10,.2))*L)],d=.006,w=.007,sh=.007,k=.5,side=rs.choice([-1,1]),tp=(.1,.7)))
    D,O,Bi=crease_field(X,Y,cr,2*pi*Wm); D=D+.004*np.sin(2*th+v*7+seed)+puff*.3*np.sin(v*pi)
    if goo>0: D=D+goo*.014*(np.abs(np.sin(th*1.5+v*8+phase))-.5)
    ring_=A[:,None]*cos(th)[...,None]+B[:,None]*sin(th)[...,None]
    sag=np.zeros((n,nu,3)); sag[...,2]=-(np.clip(-ring_[...,2],0,1)*np.sin(np.clip(v*1.05,0,1)*pi)**1.2)*.030*bag
    P=c[:,None]+ring_*(rad[:,None]+D)[...,None]+sag; i0=int(start*(n-1))
    kw=dict(back=M['lining'] if mat=='coat' else M[mat],gloss=gloss)
    G.grid(P[i0:],M[mat],closed=True,bias=Bi[i0:],line=G.piece(),**kw)
    for c_ in cr:
        if c_['c'][0][1]/L<start: continue
        from parts_boot import onsurf
        G.stroke(onsurf(P,c_['_C'][:,0]/(2*pi*Wm),np.clip(c_['_C'][:,1]/L,0,1),.0004),lw,INK,taper=(.35,.55),bias=.004,a=.95)
    if cuff:
        # gathered band (a rolled fabric ring) then a ruffle
        T1,A1,B1=T[-1],A[-1],B[-1]; e=c[-1]
        if band:
            u=np.linspace(0,2*pi,97); rr=cw*1.06*cuffw+.0025*np.sin(u*5+seed); pth=e+T1*.004+(A1*np.cos(u)[:,None]+B1*np.sin(u)[:,None])*rr[:,None]+T1*(.004*np.sin(u*2+seed))[:,None]
            G.tube(pth,.0095+.002*np.sin(u*3+seed),M[mat],ry=.0115,ref=T1,nu=16,cap=False,line=G.piece(),**kw)
        frill_sleeve(G,e+T1*.006,T1,A1,B1,cw*.92,frill_h,seed,mat,hem_flare,**kw)
    return c,fr,P
def frill_sleeve(G,c,T,A,B,r,h,seed,mat,flare=1.,waves=8,**kw):
    m=waves*40; q=np.linspace(0,2*pi,m,endpoint=False); v=np.linspace(0,1,16)[:,None]; rs=np.random.RandomState(seed+11); ph=rs.uniform(0,6)
    ww=waves*q+1.1*np.sin(2*q+ph)+.6*np.sin(3*q+ph*2); amp=h*.40*(1+.4*np.sin(q*2+ph))
    R_=r*.92+flare*h*.75*v**1.15+amp*np.sin(ww)*v**.9; z=h*(v*(1+.12*np.sin(2*q+ph))-.10*v*v*np.cos(ww)); dq=-.58/waves*np.sin(2*ww)*v**1.1
    P=c+(A*np.cos(q+dq)[...,None]+B*np.sin(q+dq)[...,None])*R_[...,None]+T*z[...,None]
    G.grid(P,M[mat],closed=True,line=G.piece(),**kw)
    for i in range(1,m-1):
        if np.sin(ww[i])<np.sin(ww[i-1]) and np.sin(ww[i])<=np.sin(ww[i+1]): G.stroke(P[1:11,i],1.9,INK,taper=(.1,.6),bias=.0035,a=.9)
    return P
