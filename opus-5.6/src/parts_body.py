from geo import *
from mats import M
from parts_boot import onsurf, INK
SKL=(0.36,0.20,0.17)     # soft skin line
SKS=(0.93,0.70,0.60)
# ---------------------------------------------------------------- body profile (rest space, z in metres)
def hipw(z): return np.interp(z,[.76,.79,.82,.86,.90,.93,.96,1.0,1.04,1.08,1.12,1.16,1.20],[.128,.135,.137,.130,.115,.103,.090,.0765,.0785,.085,.0905,.092,.090])
def hipd(z): return np.interp(z,[.76,.79,.82,.86,.90,.93,.96,1.0,1.04,1.08,1.12,1.16,1.20],[.088,.094,.096,.092,.082,.074,.066,.060,.061,.067,.074,.076,.070])
def prof(z): z=np.asarray(z,float); return (hipw(z-.006)+hipw(z)*2+hipw(z+.006))/4,(hipd(z-.006)+hipd(z)*2+hipd(z+.006))/4
def ring(th,z,off=0.):
    """th=0 -> front (-y); th>0 -> character's left (+x)"""
    a,b=prof(z); return np.stack([(a+off)*np.sin(th),-(b+off)*np.cos(th),np.broadcast_to(z,np.shape(th))*1.0],-1)
def ringn(th,z):
    a,b=prof(z); return nrm(np.stack([np.sin(th)/a,-np.cos(th)/b,np.zeros(np.shape(th))],-1))

def leg(G,hip,knee,ankle,side=1,upto=1.0,frm=0.0,goo=0.,phase=0.,ry=1.0,rs=1.0,gloss=0.,line=None,fwd=None,mat='skin',n=90,knee_marks=True):
    """skin leg through joints; fwd = direction the knee points"""
    hip,knee,ankle=[np.asarray(x,float) for x in (hip,knee,ankle)]
    G.group(); a=nrm(knee-hip); b=nrm(ankle-knee)
    if fwd is None: f=nrm(a-b); fwd=f if np.linalg.norm(a-b)>.05 else np.array([0,-1.,0])
    fwd=nrm(np.asarray(fwd,float))
    lt=np.linalg.norm(knee-hip); ls=np.linalg.norm(ankle-knee)
    pts=np.array([hip-a*.02,hip+a*lt*.33+fwd*.006,hip+a*lt*.72+fwd*.007,knee+fwd*.004,knee+b*ls*.28-fwd*.006,knee+b*ls*.62-fwd*.002,ankle])
    pc=spline(pts,n); v=np.linspace(0,1,n)
    kn=np.array([0,.11,.33,.44,.50,.56,.64,.74,.86,1.]); r=np.array([.050,.0600,.054,.0455,.0425,.0405,.0425,.041,.034,.028])*rs
    rad=np.interp(v,kn,r); rad=np.convolve(np.pad(rad,4,'edge'),np.ones(9)/9,'valid')
    lat=nrm(np.cross(fwd,a)); fr=frames(pc,lat)
    # knee cap bump toward fwd
    def disp(th,s): 
        out=np.zeros(np.broadcast(th,s).shape); T,A,B=fr
        sg=np.sign(B[n//2]@fwd); d=np.angle(np.exp(1j*(th-sg*pi/2)))
        out+= .0045*np.exp(-(d/.75)**2)*np.exp(-((s-.485)/.05)**2)
        out-= .004*np.exp(-(np.abs(np.abs(d)-pi)/.8)**2)*np.exp(-((s-.50)/.045)**2)
        out+= .005*np.exp(-(np.abs(np.abs(d)-pi)/.9)**2)*np.exp(-((s-.64)/.09)**2)
        return out
    i0,i1=int(frm*(n-1)),max(int(upto*(n-1)),4)
    P=tubepts(pc,rad,rad*ry,nu=64,disp=disp,fr=fr)[i0:i1+1]
    lid=G.grid(P,M[mat],closed=True,gloss=gloss,line=line)
    if knee_marks and i1>n*.55:
        T,A,B=fr; sg=np.sign(B[n//2]@fwd); u0=(sg*pi/2)/(2*pi)
        Pf=tubepts(pc,rad,rad*ry,nu=64,disp=disp,fr=fr)
        G.stroke(onsurf(Pf,u0+np.array([.055,.066,.060]),np.array([.468,.490,.512])),1.7,(.72,.45,.38),taper=(.5,.5),bias=.006)
        G.stroke(onsurf(Pf,u0+np.array([-.03,-.036,-.024]),np.array([.478,.497,.516])),1.5,(.80,.54,.46),taper=(.5,.5),bias=.006)
    return pc,rad,fr

def shorts(G,hipL,kneeL,hipR,kneeR,xf,hem=.105,goo=0.,phase=0.,mat='short',vox=.0029,folds=True,open_top=True,extra=None,top=.935,bias=0.):
    """SDF trousers in pelvis space. hip/knee in pelvis-local coordinates"""
    G.group(); L=[]
    for h,k,sg in ((hipL,kneeL,1),(hipR,kneeR,-1)):
        h=np.asarray(h,float); d=nrm(np.asarray(k,float)-h); L.append((h,d,sg))
    zs=np.array([.80,.82,.84,.86,.88,.90,.92,.94,.96])
    def f(P):
        a,b=prof(P[:,2]); a=a+.0015; b=b+.0015
        q=np.sqrt((P[:,0]/a)**2+(P[:,1]/b)**2); d=(q-1)*np.minimum(a,b)
        d=np.maximum(d,sd_ell(P,(0,0,.90),(.17,.13,.098)))   # rounded pelvis bottom
        d=np.maximum(d,P[:,2]-top)
        for h,dr,sg in L:
            t=(P-h)@dr; pr=P-h-t[:,None]*dr; r=np.linalg.norm(pr*np.array([1.,1.0,1.]),axis=1)
            e=r-(.0645-.020*ss(.035,-.035,t)+.060*np.clip(t,0,.2)+.0012*np.sin(np.arctan2(pr[:,1],pr[:,0])*7+sg))
            e=np.maximum(e,t-hem); e=np.maximum(e,-.03-t); 
            d=smin(d,e,.018)
        for h,dr,sg in L: d=np.maximum(d,((P-h)@dr-hem)*np.where(P[:,0]*sg>-.002,1,0)-(P[:,0]*sg<=-.002)*1.0)
        # centre cleft between the legs
        d=np.maximum(d,-(np.hypot(P[:,0]*1.0,np.maximum(P[:,2]-(.795),0))-.0016))
        if goo>0:
            th=np.arctan2(P[:,1],P[:,0]); d=d-goo*(.022*(np.abs(np.sin(th*1.5+P[:,2]*42+phase))-.45)+.006)
        if extra is not None: d=extra(P,d)
        return d
    G.xf,old=xf,G.xf
    lo,hi=(-.175,-.14,.72),(.175,.14,top+.012+.05*(extra is not None))
    V,F,N=sdf_mesh(f,lo,hi,vox)
    lid=G.mesh(V,F,M[mat],N=N,bias=bias)
    ray=Ray(V,F)
    if folds:
        ln=lambda pts,w=1.7,a=.9,d=(0,1,0): (lambda q: G.stroke(q,w,(.22,.18,.16),a=a,taper=(.4,.4),bias=.005) if q is not None else None)(ray.line(np.array(pts),d))
        P2=lambda *p:[(x,-.2,z) for x,z in p]
        ln(P2((.0,.930),(.001,.88),(.0,.845),(.0,.81)),1.6)                 # fly
        ln(P2((.006,.806),(.034,.818),(.075,.830)),1.8); ln(P2((-.006,.806),(-.034,.818),(-.075,.830)),1.8)
        ln(P2((.020,.824),(.045,.842),(.066,.856)),1.4,.8); ln(P2((-.020,.824),(-.045,.842),(-.066,.856)),1.4,.8); ln(P2((.030,.792),(.055,.796),(.075,.803)),1.2,.6)
        ln(P2((-.10,.912),(-.09,.888),(-.07,.878)),1.5); ln(P2((.10,.912),(.09,.888),(.07,.878)),1.5)
        ln(P2((-.095,.80),(-.07,.795),(-.05,.80)),1.2,.6); ln(P2((.095,.80),(.07,.795),(.05,.80)),1.2,.6)
        # soft shade wedges
        for sg in (1,-1):
            for tri in ([(.004,.806),(.034,.818),(.072,.8295),(.045,.812),(.022,.796)],):
                pp=[ray.cast((sg*x,-1,z),(0,1,0)) for x,z in spline(np.array(tri+[tri[0]]),26)[:-1]]
                if all(p is not None for p in pp): G.poly(np.array(pp),(.853,.812,.765),bias=.004)
        # back yoke & seat seam
        ln([(0,.2,.92),(0,.2,.86),(0,.2,.815)],1.6,.9,(0,-1,0))
        for sg in (1,-1): ln([(sg*.004,.2,.815),(sg*.03,.2,.825),(sg*.055,.2,.845)],1.5,.8,(0,-1,0)); ln([(sg*.12,.2,.905),(sg*.06,.2,.895),(0,.2,.89)],1.4,.8,(0,-1,0))
        for sg in (1,-1): # side seams
            ln([(sg*.2,0.0,.925),(sg*.2,.004,.87),(sg*.2,.0,.80)],1.5,.8,(-sg,0,0))
        # waistband
        if goo<.05:
            th=np.linspace(0,2*pi,80); q=ring(th,np.full(80,top-.028),.0023); G.stroke(q,1.5,(.22,.18,.16),taper=(0,0),bias=.004,a=.9)
    # inner waist lining (grey band seen from above/front)
    if open_top:
        th=np.linspace(0,2*pi,72,endpoint=False); a=ring(th,np.full(72,top+.0008),.003); b=a*[.02,.02,1]
        G.grid(np.stack([a,b]),M['waist'],closed=True,N=np.broadcast_to([0,0,1.],(2,72,3)))
    G.xf=old
    return ray

# ---------------------------------------------------------------- belts
def belt_curve(z0,slope,phi0=0.,n=200,off=.012,a0=0.,a1=2*pi,sag=0.):
    th=np.linspace(a0,a1,n); z=z0+slope*np.sin(th+phi0)+sag*np.cos(2*th); p=ring(th,z,off); 
    nn=ringn(th,z); a,_=prof(z); a2,_=prof(z+.01); nn[:,2]=-(a2-a)/.01*.0-0.0; sl=(a2-a)/.01; nn[:,2]=-sl*1.0; return th,p,nrm(nn)
def belt(G,z0,slope,xf,w=.044,off=.012,a0=-pi,a1=pi,stitch=True,phi0=0.,mat='belt',tip_goo=0.,n=220,holes=(),sag=0.,group=True,front_shade=True):
    if group: G.group()
    G.xf,old=xf,G.xf
    th,p,nn=belt_curve(z0,slope,phi0,n,off,a0,a1,sag); wd=np.full(n,w)
    bias=np.zeros(n)
    G.belt_line=G.piece(); G.strap(p,nn,wd,.0065,M[mat],line=G.belt_line,bias=bias)
    T=nrm(np.gradient(p,axis=0)); W=np.cross(nrm(nn-T*np.sum(nn*T,-1,keepdims=True)),T); nq=np.cross(T,W)
    if stitch:
        for sg in (1,-1): G.stroke(p+W*w*.385*sg+nq*.0036,1.7,(.24,.13,.09),taper=(0,0),dash=(.0085,.0048),bias=.004,n=n)
    for h in holes:
        i=int(np.argmin(np.abs(np.angle(np.exp(1j*(th-h)))))); c=p[i]+nq[i]*.0036; t_=np.linspace(0,2*pi,16,endpoint=False)
        G.poly(c+T[i]*np.cos(t_)[:,None]*.0032+W[i]*np.sin(t_)[:,None]*.0038,(.38,.27,.23),bias=.004)
        G.stroke(c+T[i]*np.cos(np.r_[t_,0,.4])[:,None]*.0032+W[i]*np.sin(np.r_[t_,0,.4])[:,None]*.0038,1.4,INK,taper=(0,0),bias=.0045)
    G.xf=old
    return th,p,nn,W
def frame_at(p,nn,W,i):
    n=nrm(nn[i]); t=nrm(np.cross(W[i],n)); w=np.cross(n,t); return p[i],np.stack([t,w,n],1)   # columns: along belt, across(up), out
def rrect(w,h,r,n=6):
    out=[]
    for cx,cy,o in ((w/2-r,h/2-r,0),(-(w/2-r),h/2-r,pi/2),(-(w/2-r),-(h/2-r),pi),(w/2-r,-(h/2-r),1.5*pi)):
        out+=[[cx+r*cos(o+t),cy+r*sin(o+t)] for t in np.linspace(0,pi/2,n)]
    return np.array(out)
def buckle(G,c,R,xf,s=1.0,blob=0.0,phase=0.):
    G.group(); G.xf,old=xf,G.xf
    if blob>0: pass
    def ringtube(w,h,r,rad,ox,rz=.8):
        q=resample(np.vstack([rrect(w,h,r),rrect(w,h,r)[:1]]),64)[:-1]; T=nrm(np.roll(q,-1,0)-np.roll(q,1,0)); nn=np.c_[T[:,1],-T[:,0]]
        a=np.linspace(0,2*pi,14,endpoint=False)+.2; sec=np.stack([np.sign(cos(a))*np.abs(cos(a))**.6*rad,np.sign(sin(a))*np.abs(sin(a))**.6*rad*rz],1)
        P=q[:,None,:]+nn[:,None,:]*sec[None,:,0:1]; P=np.concatenate([P,np.broadcast_to(sec[None,:,1:2],(len(q),14,1))],-1); P=np.concatenate([P,P[:1]])
        P=(P+np.array([ox,0,.010]))*s@R.T+c
        fl=np.sum(gridN(P,True)*(P-P.mean(1,keepdims=True)))<0
        G.grid(P,M['gold'],closed=True,flip=fl,line=G.piece(),gloss=.0)
    ringtube(.040,.048,.005,.0068,0,rz=.55)
    ringtube(.007,.050,.003,.0042,.036,rz=.7)
    # prong
    q=np.array([(-.018,0,.013),(-.004,0,.0165),(.010,0,.0165),(.024,0,.013)])*s@R.T+c
    G.tube(spline(q,12),.0036*s,M['gold'],ref=R[:,1],nu=12,line=G.piece())
    hl=lambda pts,w=2.2: G.stroke(np.array(pts)*s@R.T+c,w,(1,.98,.88),taper=(.3,.3),bias=.006)
    hl([(-.0235,.019,.0150),(-.0235,.0,.0150),(-.0235,-.014,.0150)],2.6); hl([(-.014,.0262,.0150),(.004,.0262,.0150)],2.2)
    G.xf=old
def pouch(G,c,R,xf,s=1.0,mat='pouch'):
    """R columns: right, up, out"""
    G.group(); G.xf,old=xf,G.xf; W=lambda p:(np.asarray(p,float)*s)@R.T+c
    body=[(-.036,.024),(-.038,-.012),(-.036,-.036),(-.026,-.046),(0,-.048),(.026,-.046),(.036,-.036),(.038,-.012),(.036,.024),(0,.026)]
    pb=spline(np.array(body),48,closed=True)
    a=pb if np.cross(pb[1]-pb[0],pb[5]-pb[0])>0 else pb[::-1]
    G.extrude(a*s,W((0,-.004,.014)),R,.028*s,M[mat],bev=.004*s)
    flap=spline(np.array([(-.0385,.030),(-.0405,.006),(-.036,-.008),(-.018,-.0125),(0,-.0135),(.018,-.0125),(.036,-.008),(.0405,.006),(.0385,.030),(0,.033)]),48,closed=True)
    if np.cross(flap[1]-flap[0],flap[5]-flap[0])<0: flap=flap[::-1]
    G.extrude(flap*s,W((0,0,.018)),R,.032*s,M[mat],bev=.003*s)
    z=.0345
    st=spline(np.array([(-.0345,.024),(-.0355,.006),(-.032,-.004),(-.016,-.0085),(0,-.0095),(.016,-.0085),(.032,-.004),(.0355,.006),(.0345,.024)]),60)
    G.stroke(W(np.c_[st,np.full(60,z)]),1.5,(.20,.10,.07),taper=(0,0),dash=(.0065*s,.0036*s),bias=.004)
    st=spline(np.array([(-.030,-.014),(-.030,-.032),(-.022,-.040),(0,-.042),(.022,-.040),(.030,-.032),(.030,-.014)]),60)
    G.stroke(W(np.c_[st,np.full(60,.0285)]),1.9,(.20,.10,.07),taper=(.1,.1),bias=.004)
    G.ball(W((.0,.002,.036)),.0042*s,M['gold'],line=G.piece())
    for x in (-.027,.027): G.strap(W(np.array([(x,.016,.036),(x,.036,.034),(x,.046,.020),(x,.040,.006)])) if False else spline(W(np.array([(x,.022,.036),(x,.036,.033),(x,.044,.020),(x,.040,.004)])),14),np.gradient(spline(W(np.array([(x,.022,.036),(x,.036,.033),(x,.044,.020),(x,.040,.004)])),14),axis=0)@np.array(R@np.array([[1,0,0],[0,0,1],[0,-1,0]])@R.T).T,.012*s,.003*s,M[mat],line=G.piece())
    G.xf=old

def sword(G,c,R,xf=None,s=1.0,L=.50,parts=('hilt','scab','tip'),grow=1.0,hilt_goo=0.):
    """c = guard centre; R columns: right (guard axis), up (towards pommel), out (towards viewer)"""
    G.group(); G.xf,old=xf if xf is not None else G.xf,G.xf; W=lambda p:(np.asarray(p,float)*s)@R.T+c
    if 'hilt' in parts:
        # grip
        t=np.linspace(0,1,40); r=.0118-.0022*t+.0009*np.abs(np.sin(t*pi*7))
        gp=np.c_[0*t,lerp(.008,.105,t),0*t]
        G.tube(W(gp),r*s,M['grip'],ry=r*.8*s,ref=R[:,0],nu=24,line=G.piece())
        for k in range(7):
            y0=.016+k*.0125; q=np.linspace(-1.1,1.1,12); G.stroke(W(np.c_[np.sin(q)*.0108,y0+.005*np.sin(q)+.004,np.cos(q)*.0098]),1.4,(.48,.38,.24),taper=(.3,.3),bias=.004,a=.85)
        # pommel ring + collar
        G.ball(W((0,.108,0)),np.array([.0105,.0052,.0095])*s,M['gold'],R=R,line=G.piece())
        a=np.linspace(0,2*pi,41); cc=W(np.c_[cos(a)*.0150,.131+sin(a)*.0150,0*a]); b=np.linspace(0,2*pi,12,endpoint=False)
        rad=nrm(cc-W((0,.131,0))); P=cc[:,None]+(rad[:,None]*cos(b)[:,None]*.0062+R[:,2]*sin(b)[:,None]*.0070)*s
        fl=np.sum(gridN(P,True)*(P-cc[:,None]))<0; G.grid(P,M['gold'],closed=True,flip=fl,line=G.piece())
        G.stroke(W(np.c_[cos(np.linspace(1.7,3.2,14))*.0165,.131+sin(np.linspace(1.7,3.2,14))*.0165,np.full(14,.0068)]),2.4,(1,.98,.88),bias=.005)
        # guard: flared bar with V dip
        x=np.linspace(-1,1,61); hx=.052*x; yy=.0+.0085*np.abs(x)**2; th=np.interp(np.abs(x),[0,.12,.25,.80,.92,1.0],[.0115,.0100,.0062,.0052,.0085,.0070])
        G.tube(W(np.c_[hx,yy,0*x]),th*s,M['gold'],ry=np.interp(np.abs(x),[0,.2,1],[.011,.0065,.0065])*s,ref=R[:,1],nu=16,line=G.piece(),power=2.6)
        G.stroke(W(np.c_[hx[6:24],yy[6:24]+.002,np.full(18,.0075)]),1.9,(1,.97,.85),bias=.005)
    if 'scab' in parts:
        n=60; t=np.linspace(0,1,n)*grow; y=-.010-t*L; w=np.interp(t,[0,.04,.08,.5,1],[.0195,.0200,.0175,.0150,.0095]); 
        sec=np.array([(-1,-.35),(-1,.35),(-.45,.85),(0,1),(.45,.85),(1,.35),(1,-.35),(.45,-.85),(0,-1),(-.45,-.85)])
        P=np.stack([W(np.c_[w*a,y,.0105*b*np.ones(n)*np.interp(t,[0,1],[1,.75])]) for a,b in sec],1); 
        c0=np.broadcast_to(P[0].mean(0),(1,10,3)); c1=np.broadcast_to(P[-1].mean(0),(1,10,3)); P=np.concatenate([c0,P,c1])
        fl=np.sum(gridN(P[1:-1],True)*(P[1:-1]-P[1:-1].mean(1,keepdims=True)))<0
        G.grid(P,M['scab'],closed=True,flip=fl,line=G.piece())
        G.stroke(W(np.c_[w*.42,y,np.full(n,.0100)])[6:],1.6,(.28,.14,.10),taper=(.02,.02),bias=.005,a=.85)
        # throat bands
        for y0,h,ww in ((-.012,.016,.0225),(-.036,.012,.0210)):
            G.box(W((0,y0,0)),np.array([ww*2,h,.030])*s,M['scab'],R=R,bev=.25,line=G.piece())
        if 'tip' in parts and grow>.97:
            tp=np.linspace(0,1,26); wy=-.010-L+.055-tp*.075; ww=np.interp(tp,[0,.05,.1,.75,1],[.0125,.0125,.0112,.0085,.001])
            P=np.stack([W(np.c_[ww*a,wy,.0095*b*np.interp(tp,[0,.75,1],[1,.9,.1])]) for a,b in sec],1); G.grid(P,M['gold'],closed=True,flip=fl,line=G.piece())
    G.xf=old

# ---------------------------------------------------------------- corset
def corset(G,xf,seed=0,rough=0.,phase=0.,lace_t=1.0,gloss=0.,top=1.125,bot=.885,laces=(1.092,1.062,1.032,1.002,.972,.942),calm=False):
    G.group(); G.xf,old=xf,G.xf
    nu=192; nv=120; th=np.linspace(-pi,pi,nu,endpoint=False)
    # top edge height profile
    a=np.abs(th)
    tz=top-.010*ss(.0,.55,a)+.0*a-.010*np.exp(-((a-1.05)/.35)**2)+.006*np.exp(-((a-.10)/.09)**2)-.010*np.exp(-(a/.035)**2)*1.0
    if calm: tz=top+.003*np.exp(-(a/.13)**4)-.012*ss(.10,.80,a)+.005*ss(1.0,1.6,a)
    tz=tz+rough*.012*(pnoise(th+pi,0*th+phase,9,seed)-.5)
    v=np.linspace(0,1,nv)[:,None]; z=bot+(tz[None]-bot)*v; TH=np.broadcast_to(th[None],z.shape)
    Wm=.075; X=TH*Wm; per=2*pi*Wm
    cr=[]; rs=np.random.RandomState(3+seed)
    # waist creases at the sides
    for sg in (1,-1):
        for (x0,x1,z0,z1,d) in ((1.75,.95,1.012,1.004,.004),(1.85,1.05,.998,.990,.0045),(1.7,1.15,.984,.980,.003)):
            cr.append(dict(c=[(sg*x0*Wm,z0),(sg*(x0+x1)/2*Wm,(z0+z1)/2-.003),(sg*x1*Wm,z1)],d=d,w=.004,sh=.006,k=.35,side=-1 if sg>0 else 1))
    if rough>0:
        for i in range(int(16*rough)):
            t0=rs.uniform(-2.2,2.2); zz=rs.uniform(bot+.03,top-.02); l=rs.uniform(.2,.6); cr.append(dict(c=[(t0*Wm,zz),((t0+l*.5)*Wm,zz-.004),((t0+l)*Wm,zz+rs.uniform(-.006,.006))],d=.006*rough,w=.006,sh=.010,k=.4,side=-1))
    D,O,Bi=crease_field(X,z,cr,per)
    D=D+rough*.006*(pnoise(TH+pi+phase*.3,z*55+phase,10,seed+1)-.5)
    off=.0045+D+(.0015 if calm else .004)*ss(.965,1.0,v)+.004*ss(.96,.92,z)+.0015*ss(1.08,1.115,z)                       # piping swell
    # central placket gap
    P=ring(TH,z,off); P[...,2]=z
    lid=G.piece(); G.grid(P,M['corset'],closed=True,line=lid,bias=Bi,gloss=gloss)
    # top rim piping and inside
    r=P[-1]; G.tube(np.vstack([r,r[:2]]),.0012 if calm else .0032,M['corset'],ref=(0,0,1),nu=10,cap=False,line=lid if False else G.piece())
    inn=np.stack([P[-1],ring(th,tz-.03,-.004)]); G.grid(inn,M['corset'],closed=True,bias=-.6,line=G.piece(),flip=True)
    LN=(.13,.085,.07)
    def vline(t0,z0,z1,w=1.9,dash=None,dt=0.,a=.95):
        n=60; zz=np.linspace(z0,z1,n); tt=t0+dt*np.sin((zz-z0)/(z1-z0)*pi); u=(tt+pi)/(2*pi); vv=(zz-bot)/(np.interp(tt,th,tz)-bot); G.stroke(onsurf(P,u,np.clip(vv,0,1),.0004),w,LN,a=a,taper=(0,0),dash=dash,bias=.003)
    # seams: solid pair + stitch rows
    for t0 in (-.62,-.70,.62,.70): vline(t0,bot,top-.006 if abs(t0)<.65 else top-.009,1.8)
    for t0 in (-.56,-.77,.56,.77): vline(t0,bot,top-.010,1.4,dash=(.0075,.0045))
    for t0 in (-1.35,-1.95,-2.6,1.35,1.95,2.6,3.13): vline(t0,bot,top-.014,1.7); vline(t0-.06,bot,top-.016,1.3,dash=(.0075,.0045))
    for t0,w in ((-.045,2.0),(.045,2.0),(-.085,1.5),(.085,1.5)): vline(t0,bot,top-.004 if w>1.8 else top-.006,w)
    for t0 in (-.175,.175): vline(t0,bot,top-.008,1.3,dash=(.0075,.0045))
    # laces
    for i,zc in enumerate(laces):
        k=np.clip(lace_t*len(laces)-(len(laces)-1-i),0,1)
        if k<=0: continue
        dz=.0085; tl=.125; pts={}
        jit=(1-k)*rs.uniform(-.6,.6)
        for sx in (-1,1):
            for sz in (-1,1):
                tt=sx*tl; zz=zc+sz*dz; p=onsurf(P,(tt+pi)/(2*pi),(zz-bot)/(np.interp(tt,th,tz)-bot),.001); pts[sx,sz]=p
                nn=ringn(np.array([tt]),np.array([zz]))[0]; a_=np.linspace(0,2*pi,19); tx=np.cross([0,0,1.],nn)
                q=p+tx*cos(a_)[:,None]*.0030+np.array([0,0,1.])*sin(a_)[:,None]*.0030
                b=np.linspace(0,2*pi,8,endpoint=False); rd=nrm(q-p); T=q[:,None]+rd[:,None]*cos(b)[:,None]*.0011+nn*sin(b)[:,None]*.0013
                fl=np.sum(gridN(T,True)*(T-q[:,None]))<0; G.grid(T,M['eyelet'],closed=True,flip=fl,line=G.piece()); G.poly(q[:-1]*1.0*.55+p*.45,(.16,.11,.09),bias=.0015)
        for (a_,b_,o) in (((-1,-1),(1,1),.0030),((-1,1),(1,-1),.0052)):
            p0,p1=pts[a_],pts[b_]; mid=(p0+p1)/2; nn=np.array([0,-1.,0]); q=spline(np.array([p0,mid+nn*o+np.array([0,0,jit*.006]),p1]),12); G.tube(q,.0014,M['lace'],ref=nn,nu=8,line=G.piece())
    G.xf=old
    return P

# ---------------------------------------------------------------- blouse
def frill(G,edge,out,up,h=.016,waves=26,amp=.0055,mat='blouse',seed=0,closed=True,flare=.5,rows=12,phase=0.,sc=8,lines=True,lat=.62):
    """ruffle strip growing from curve `edge` (n,3) : out/up are (n,3) direction fields"""
    n=len(edge)*1; m=waves*44; idx=np.linspace(0,n,m,endpoint=False) if closed else np.linspace(0,n-1,m)
    E=np.vstack([edge,edge[:1]]) if closed else edge; O=np.vstack([out,out[:1]]) if closed else out; U=np.vstack([up,up[:1]]) if closed else up
    it=lambda A:np.stack([np.interp(idx,np.arange(len(A)),A[:,k]) for k in range(3)],1)
    e,o,u=it(E),nrm(it(O)),nrm(it(U)); t=np.gradient(e,axis=0) if not closed else (np.roll(e,-1,0)-np.roll(e,1,0)); t=nrm(t)
    q=np.arange(m)/m*2*pi*waves; jr=(noise2(np.arange(m)/44*.9,seed*3.1,seed)-.5)
    q=q+jr*2.2+phase; v=np.linspace(0,1,rows)
    A=amp*(1+.6*jr); Lw=np.linalg.norm(np.roll(e,-1,0)-e,axis=1); Lw[-1]=Lw[-2]; Lw=Lw.mean()*m/(2*pi*waves)
    P=np.stack([e+u*(h*(vv*(1+.30*jr)+.20*vv*vv*np.sin(q)))[:,None]+o*(flare*h*vv**1.3+A*(np.sin(q)+.25)*vv**.8)[:,None]-t*(Lw*lat*np.sin(2*q)*vv**1.1)[:,None] for vv in v])
    G.grid(P,M[mat],closed=closed,line=G.piece())
    if lines:
        k0=[i for i in range(1,m-1) if np.sin(q[i])<np.sin(q[i-1]) and np.sin(q[i])<=np.sin(q[i+1])]
        for i in k0:
            if jr[i]>-.35: G.stroke(P[0:sc,i]+o[i]*.0015,1.9,(.2,.16,.14),taper=(.05,.6),bias=.0035,a=.9)
    return P
def ruffle(G,edge,out,up,h=.022,waves=25,amp=.0060,mat='blouse',seed=0,flare=.30,k=1.45,rows=12,phase=0.):
    """row of rounded scallops: each top arches over and tucks behind its neighbour; ink follows the rim, folds and small shade leaves run down to the gathering"""
    n=len(edge); per=40; m=waves*per; idx=np.linspace(0,n,m,endpoint=False); W=lambda A:np.vstack([A,A[:1]]); it=lambda A:np.stack([np.interp(idx,np.arange(n+1),W(A)[:,j]) for j in range(3)],1)
    e,o,u=it(edge),nrm(it(out)),nrm(it(up)); t=nrm(np.roll(e,-1,0)-np.roll(e,1,0)); rs=np.random.RandomState(seed+11); ci=np.arange(m)//per; f=(np.arange(m)%per)/per; j1=rs.uniform(-1,1,waves)[ci]; ln=np.linalg.norm(np.roll(e,-1,0)-e,axis=1).mean()*per
    T=np.clip(np.sin(pi*f),0,1)**.55; hh=h*(1+.12*j1)*(.42+.58*T); v=np.linspace(0,1,rows)
    P=np.stack([e+u*(hh*vv)[:,None]+o*(flare*h*vv**1.5+amp*(T-.45)*vv**.8)[:,None]-t*(ln*k/(2*pi)*np.sin(2*pi*f)*vv**1.3)[:,None] for vv in v]); G.grid(P,M[mat],closed=True,line=G.piece()); IK=(.17,.13,.12)
    rim=np.vstack([P[-1],P[-1][:3]])+np.vstack([o,o[:3]])*.0012; G.stroke(rim,2.6,IK,taper=(0,0),bias=.0030)
    ey=getattr(G,'eye',None); fc=np.ones(waves)
    if ey is not None: q_=P[rows//2,(np.arange(waves)*per+per//2)%m]; q2=G.xf(q_) if G.xf is not None else q_; o2=(G.xf(q_+o[(np.arange(waves)*per+per//2)%m])-q2) if G.xf is not None else o[(np.arange(waves)*per+per//2)%m]; fc=np.sum(nrm(o2)*nrm(np.asarray(ey)-q2),-1)
    for c in range(waves):
        if fc[c]<.42: continue
        a=c*per; r=lambda q,w0,w1,num=10:np.stack([P[min(int(x*(rows-1)),rows-1),(a+int(q*per))%m] for x in np.linspace(w0,w1,num)])+o[a]*.0016
        G.stroke(r(.03,.96,rs.uniform(.12,.4)),2.2,IK,taper=(.05,.6),bias=.0040)
        if rs.rand()<.75: G.stroke(r(rs.uniform(.3,.7),0.,rs.uniform(.3,.55)),1.7,IK,taper=(.1,.7),bias=.0040,a=.9)
        q0=(.04 if c%2 else .78); jj=np.linspace(q0,q0+.18,5); g=np.stack([np.stack([P[min(int(x*(rows-1)),rows-1),(a+int(q*per))%m] for q in q0+(jj-q0)*w_]) for x,w_ in zip(np.linspace(.05,.98,10),np.sin(np.linspace(.15,pi-.1,10)))])+o[a]*.0012; G.ovgrid(g,(.800,.768,.728),a=1.,bias=.0035)
    return P
def blouse(G,xf,seed=0,rough=0.,phase=0.,bot=1.095,top=1.180,gloss=0.,dip=.013):
    """gathered off-shoulder bodice with frill"""
    G.group(); G.xf,old=xf,G.xf
    nu=460; nv=110; th=np.linspace(-pi,pi,nu,endpoint=False); a=np.abs(th)
    f=np.exp(-(a/1.15)**4)
    tz=top-dip*np.exp(-(a/.24)**2)-.030*ss(.80,1.75,a)-.004*ss(2.,3.,a)+rough*.012*(pnoise(th+pi,0*th+phase,8,seed)-.5)
    v=np.linspace(0,1,nv)[:,None]; z=bot+(tz[None]-bot)*v; TH=np.broadcast_to(th[None],z.shape)
    vb=np.clip((z-bot-.024)/(tz[None]-bot-.024),0,1); puff=np.sin(vb*pi)**.6
    cup=np.exp(-((a-.62)/.50)**2)
    off=.0032+.0125*puff+.018*cup*np.sin(vb*pi)**.75-.006*np.exp(-(a/.10)**2)*puff
    wr=.0016*np.sin(th*38+2*np.sin(th*5+seed))*(np.exp(-vb/.20)*(vb>0)+np.exp(-(1-vb)/.22)); off=off+wr
    rs=np.random.RandomState(seed+5); Wm=.10; cr=[]
    for i in range(44):
        t0=(-2.9+5.8*(i+.5)/44)+rs.uniform(-.06,.06); lo=i%2; z0=.31 if lo else .985; l=rs.uniform(.16,.38)*(1 if lo else -1); lean=-np.sign(t0)*rs.uniform(0,.12)*(1 if lo else .6)
        cr.append(dict(c=[(t0*Wm,z0*.08),((t0+lean*.5)*Wm,(z0+l*.5)*.08),((t0+lean)*Wm,(z0+l)*.08)],d=.0028,w=.004,sh=.0062,k=.6,side=1 if rs.rand()>.5 else -1,tp=(.2,.6)))
    D,O,Bi=crease_field(TH*Wm,np.broadcast_to(v*.08,TH.shape),cr,2*pi*Wm)
    if rough>0: off=off+rough*.012*np.abs(np.sin(TH*2.5+v*7+phase*2))*ss(.1,.4,vb)
    P=ring(TH,z,off+D); P[...,2]=z
    G.grid(P,M['blouse'],closed=True,bias=Bi,line=G.piece(),gloss=gloss)
    for c in cr: G.stroke(onsurf(P,(c['_C'][:,0]/Wm+pi)/(2*pi),np.clip(c['_C'][:,1]/.08,0,1),.0003),2.1,(.2,.16,.14),taper=(.15,.6),bias=.0035,a=.95)
    vv=np.linspace(.1,.95,20); G.stroke(onsurf(P,.5+.004*np.sin(vv*7),vv,.0003),1.6,(.2,.16,.14),taper=(.3,.2),bias=.004)
    e=P[-1]; o=ringn(th,tz); u=np.broadcast_to([0,0,1.],(nu,3)); 
    G.stroke(onsurf(P,np.linspace(0,1,150),.955,.0004),1.4,(.25,.2,.17),taper=(0,0),dash=(.012,.004),bias=.003,a=.8)
    ruffle(G,e,o,u,seed=seed,h=.0225*(1-.6*rough) if rough else .0225,phase=phase)
    G.xf=old
    return P

# ---------------------------------------------------------------- torso skin
def torso(G,xf,shL,elL,shR,elR,neck_top=1.275,neck_dir=(0,0.10,1.),cut=1.258,edge=.004,wav=0.,arm_r=(.0325,.029,.0255),lineart=True,extra=None,vox=.0036,hi_z=None,armcut=None,mat='skin',group=True,back=False,trap=False,nkr=1.):
    """shoulders/neck/upper arms, rest (chest) space"""
    if group: G.group()
    G.xf,old=xf,G.xf
    shL,elL,shR,elR=[np.asarray(x,float) for x in (shL,elL,shR,elR)]
    nb=np.array([0,.012,1.20]); nd=nrm(np.asarray(neck_dir,float)); nt=nb+nd*(neck_top-1.20)
    def f(P):
        d=sd_ell(P,(0,.005,1.135),(.090,.066,.085))
        d=smin(d,sd_ell(P,(0,.012,1.205),(.078,.046,.040)),.03)
        d=smin(d,sd_cone(P,(-.078,.012,1.224),(.078,.012,1.224),.027,.027),.03)
        for s_,e_ in ((shL,elL),(shR,elR)):
            d=smin(d,np.linalg.norm(P-s_,axis=1)-arm_r[0]*1.06,.022); d=smin(d,sd_cone(P,s_,e_,arm_r[0],arm_r[1]),.012)
        # trapezius + neck
        d=smin(d,sd_cone(P,nb+(0,.004,.028),nb+nd*.050,.040,.028),.034)
        nk=sd_cone(P,nb,nt,.0285*nkr,.0275*nkr); d=smin(d,nk,.016)
        if trap:      # straight slope from the neck corner to the shoulder
            for sg in (1,-1): d=smin(d,sd_cone(P,(sg*.020,.014,1.2675-.015),(sg*.100,.012,1.2465-.026),.015,.026),.004)
        # collarbones relief
        for sg in (1,-1): d=smin(d,sd_cone(P,(sg*.012,-.026,1.2275),(sg*.082,-.012,1.241),.0045,.0045),.010)
        if cut is not None:
            z=cut+edge*np.sin(P[:,0]*70+wav)+edge*.7*np.sin(P[:,0]*31+1.3+wav*.5)+.10*P[:,1]; r=np.hypot(P[:,0],P[:,1]-.012); d=np.maximum(d,np.where(r<.085,P[:,2]-z,-1.))
        if extra is not None: d=extra(P,d)
        return d
    zt=(cut+.012 if cut is not None else neck_top+.03) if hi_z is None else hi_z
    lo=np.minimum(np.minimum(elL,elR),[-.10,-.08,1.06])-.04; hi=np.maximum(np.maximum(elL,elR),[.10,.08,zt])+.04; hi[2]=max(zt,max(elL[2],elR[2])+.04)
    lo[2]=max(lo[2],1.06) if min(elL[2],elR[2])>1.1 else lo[2]
    V,F,N=sdf_mesh(f,lo,hi,vox); lid=G.mesh(V,F,M[mat],N=N); G.torso_line=lid
    if lineart:
        ray=Ray(V,F); c=(.62,.38,.32)
        def ln(p,w=2.3,a=.95,col=c,d=(0,1,0)):
            q=ray.line([(x,-.3,z) for x,z in p],d)
            if q is not None: G.stroke(q,w,col,a=a,taper=(.4,.4),bias=.005)
        for sg in (1,-1):
            ln([(sg*.074,1.2405),(sg*.045,1.2355),(sg*.020,1.2290),(sg*.011,1.2215)]) if not trap else ln([(sg*.070,1.2500),(sg*.045,1.2465),(sg*.022,1.2435),(sg*.013,1.2370),(sg*.004,1.2355)],2.2)
            ln([(sg*.098,1.196),(sg*.0935,1.182),(sg*.095,1.166)],2.2,1.,(.32,.18,.15))
        ln([(.012,1.244),(.010,1.234),(.004,1.222)],1.4,.8) if not trap else None
        # soft blush on shoulders & highlight ticks
        for sg,k in ((1,1),(-1,1)):
            p=ray.cast((sg*.112,-1,1.236),(0,1,0))
            if p is not None: G.stroke(np.array([p+(-.0035,0,-.002),p+(.0035,0,.0025)]),4.,(1,1,1),a=.75,bias=.012)
    G.xf=old
    return V,F
