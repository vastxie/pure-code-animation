from common import *; from parts_hair import *; from parts_coat import *; from shots_b import belts_full,buckle_set,pouch_set,sword_R
def handR(y,back):
    y=nrm(np.asarray(y,float)); z=np.asarray(back,float); z=nrm(z-y*(z@y)); return np.stack([np.cross(y,z),y,z],1)
def coat_body(G,op=(.95,.95),hem=.46,corner=.17,flare=.20,twist=0.,lift=0.,amp=.026,n=9,seed=0,rx=.150,ry=.118,ztop=None,phase=0.,hemw=.020,wind=(0,0,0),pw=1.25,open_=.25,nu=420,nv=110,flare_fn=None,slide=0.,curl=.05,zmin=None,lw=2.1,mat='coat',back='lining',lines=True,hem_fn=None,post=None,kick=0.):
    """open robe hanging from the upper arms : phi measured from the front, + = her left; the opening is centred on phi=0"""
    G.group(); u=np.linspace(0,1,nu); a0,a1=op; ph0=a1+(2*pi-a0-a1)*u; v=np.linspace(0,1,nv)[:,None]      # left front edge -> back -> right front edge
    ph=ph0[None]+twist*v**1.2+open_*v**1.1*np.interp(u,[0,.22,.78,1],[1,0,0,-1])[None]; bk=.5-.5*np.cos(ph0); edge=np.minimum(u,1-u)
    zt=(1.115-.075*bk**2) if ztop is None else ztop(ph0); zh=hem+lift*bk-corner*np.exp(-(edge/.055)**2)+hemw*np.sin(n*ph0*.5+phase+seed) if hem_fn is None else hem_fn(ph0,edge)
    z=zt[None]+(zh-zt)[None]*v; fo,w=fold_fn(ph0,n,seed); fo=np.sin(w+phase*.6*0); fl=np.full(nu,flare) if flare_fn is None else flare_fn(ph0)
    ke=np.exp(-(edge/.12)**2)[None]; R_=fl[None]*v**pw+kick*ke*v**5; A=amp*np.clip(v*1.05,0,1)**.8; r_=fo[None]*A
    waist=-.030*np.exp(-((v-.22)/.16)**2)
    x=(rx+waist+R_+r_)*np.sin(ph); y=-(ry+waist*.8+R_*.92+r_)*np.cos(ph)
    z=z+kick*.55*ke*v**7; P=np.stack([x,y,z+curl*fl[None]*np.sin(w*.5+1)[None]*v**5],-1)+np.asarray(wind,float)*(v[...,None]**1.6)
    if zmin is not None: P[...,2]=np.maximum(P[...,2],zmin)
    if post is not None: P=post(P,ph0,v)
    bias=-.22*np.clip((-fo[None]-.10)/.5,0,1)*np.clip(v*2.5,0,1)
    G.grid(P,M[mat],back=M[back],line=G.piece(),flip=True,bias=bias)
    if lines:
        rs=np.random.RandomState(seed+2)
        for i in range(3,nu-3):
            if fo[i]<fo[i-1] and fo[i]<=fo[i+1]:
                a=rs.uniform(.04,.38); b=rs.uniform(max(a+.3,.7),.99); q=P[int(a*(nv-1)):int(b*(nv-1))+1,i]; N_=nrm(np.array([np.sin(ph0[i]),-np.cos(ph0[i]),.0])); G.stroke(q+N_*.001,lw,INK,taper=(.4,.5),bias=.008,a=.95); G.stroke(q-N_*.001,lw,INK,taper=(.4,.5),bias=.008,a=.8)
        for i in (0,nu-1): pass
    return P
def collar(G,armR,armL,drop_=.0,seed=0,r=.026,front=.075,back_z=1.045,mat='coat'):
    """rolled hood / collar : hangs off both upper arms and sags across the back (two nested rolls)"""
    G.group(); lid=None
    for k,(dz,out,rr) in enumerate(((.0,.0,1.1),(-.034,.012,1.25),(-.070,.014,1.1))):
        R0=np.asarray(armR,float); L0=np.asarray(armL,float); o=out
        pts=[R0+[.050,-.052-o,-.030+dz],R0+[.004,-.060-o,.004+dz*.8],R0+[-.048-o,-.012,.018+dz],R0+[-.018-o*.5,.058+o,.012+dz],[R0[0]*.60,.112+o,lerp(R0[2],back_z,.70)+dz],[0,.125+o,back_z+dz],[L0[0]*.60,.112+o,lerp(L0[2],back_z,.62)+dz],L0+[.018+o*.5,.058+o,.012+dz],L0+[.048+o,-.012,.018+dz],L0+[-.004,-.060-o,.004+dz*.8],L0+[-.050,-.052-o,-.030+dz]]
        tube_roll(G,pts,np.array([.35,.85,1.,.95,1.1,1.25,1.1,.95,1.,.85,.35])*r*rr,flat=.75,seed=seed+k,n=260,nu=26,grooves=5,line=G.piece(),wr=.22,lw=2.)
STAND=dict(hL=(.070,.0,.86),kL=(.066,-.040,.50),aL=(.050,-.055,.066),hR=(-.070,.0,.86),kR=(-.040,-.050,.50),aR=(-.118,.045,.070),fL=8,fR=-22)
def girl(G,p,head_fn=None):
    """assembles the whole character in her own frame (front = -y)"""
    g=dict(coat=True,collar=True,sleeves=True,neck=1.262,sw=True,sw_tilt=-9,sw_c=(.118,-.095,.915),sw_fwd=0.,lean=0.,side=0.,belts=True,wav=.8,handL=relaxed(.2),handR=relaxed(.2),hs=1.,vox=.0030,head=False,footpL=0.,footpR=0.,low=True,hyaw=0.,hpit=0.,hroll=0.,face=None,hair=None,hdisp=None,frills=False,hpos=(0,0,1.302),bald=False); g.update(STAND); g.update(p); G.wk=g.get('wk',1.); G.nodash=g.get('nodash',False); A=lambda k:np.asarray(g[k],float)
    I=Rigid()
    # legs and boots
    for sg,s,ba,sd in ((1,'L',-.85,4),(-1,'R',pi+.85,1)) if g['low'] and g.get('legs',True) else ():
        h,k,a=A('h'+s),A('k'+s),A('a'+s); fr=RZ(-g['f'+s])@RX(g['footp'+s]); fr=RZ(g['f'+s])@RX(g['footp'+s])
        boot(G,a,nrm(k-a+np.array([0,.012,0])),fr,side=sg,seed=sd,L=.305,bow_ang=ba,cuff_tilt=(0,.06),slouch=1.05,hl=None); leg(G,h,k,a,sg,rs=1.0)
    Xc=Rigid(RY(g['side'])@RX(g['lean']),(0,0,0)); piv=np.array([0,0,.92]); Xc=Rigid(Xc.R,piv-Xc.R@piv); I=Rigid()
    Xs=Rigid(np.diag([g.get('tsx',1.),1.,1.]),(g.get('tdx',0.),0,0)); G.eye=g.get('eye')
    if g['low']: shorts(G,g['hL'],g['kL'],g['hR'],g['kR'],I@Xs,vox=.0034,hem=g.get('hem_s',.105))
    if g['belts'] and g['low']:
        r1,r2=belts_full(G,I); buckle_set(G,I,r1); pouch_set(G,I,r2)
    if g['sw'] and g['low']: sword(G,np.asarray(g['sw_c'],float),sword_R(g['sw_tilt'],8,g['sw_fwd']),s=.98,L=.50,parts=g.get('sw_parts',('hilt','scab','tip')))
    corset(G,Xc@Xs,bot=.905,seed=1,top=1.112,laces=(1.078,1.040,1.002,.964),calm=True); blouse(G,Xc@Xs,seed=2,bot=1.097,top=1.177,dip=.022)
    shw=g.get('shw',.104); SL,SR=np.array([shw,.012,1.212]),np.array([-shw,.012,1.212]); eL,eR,wL,wR=A('eL'),A('eR'),A('wL'),A('wR'); Xi=Xc.inv; X2=Rigid(np.eye(3),(0,0,.006)); Xt=Xc@X2
    torso(G,Xt,SL,Xt.inv(eL),SR,Xt.inv(eR),cut=None if g['head'] else g['neck'],neck_top=1.335 if g['head'] else 1.31,edge=.004,wav=g['wav'],vox=.0038,trap=g.get('trap',g['head']),nkr=g.get('nkr',1.))
    sL,sR=Xt(SL),Xt(SR)
    if g['sleeves']:
        cs=lambda s,e:s+nrm(e-s)*g.get('slip',.075)
        for sg,s,e,w,sd in ((1,sL,eL,wL,2),(-1,sR,eR,wR,5)):
            sleeve(G,cs(s,e),e,w,r=g.get('sr',(.048,.052,.058,.058)),seed=sd,cw=.031,frill_h=.030,hem_flare=.55,lw=2.0,puff=g.get('puff',.018),bag=g.get('bag',1.))
    if g['collar']:
        cR=sR+nrm(eR-sR)*g.get('slip',.075); cL=sL+nrm(eL-sL)*g.get('slip',.075); collar(G,cR,cL,back_z=g.get('back_z',1.06),seed=3)
    if g['coat'] and g['low']: coat_body(G,**g.get('ck',{}))
    for s,w,pose,mir in (('L',wL,g['handL'],False),('R',wR,g['handR'],True)):
        if 'R'+s in g: hand(G,g['R'+s],w,pose,s=g['hs'],mir=mir,vox=.0026,line_w=1.6,crease=g.get('crease',False))
    if g['frills']:       # white under-sleeve ruffles once the coat is gone
        for sg,s,e in ((1,sL,eL),(-1,sR,eR)):
            d=nrm(e-s); c=s+d*(g.get('slip',.075)-.004); fr=np.cross(d,[0,1.,0]); a=nrm(fr); b=np.cross(d,a); u=np.linspace(0,2*pi,80,endpoint=False); o=a*np.cos(u)[:,None]+b*np.sin(u)[:,None]; G.group(); frill(G,c+o*.034,o,np.broadcast_to(-d,o.shape),h=.018,waves=11,amp=.005,flare=.4,seed=4); v=np.linspace(0,1,10)[:,None,None]; G.grid(c+o[None]*(.034+.010*np.sin(v*pi))+d*.036*v,M['blouse'],closed=True,line=G.piece())
    if g['head']:
        H=Xt@Rigid(RZ(g['hyaw'])@RX(g['hpit'])@RY(g['hroll'])@np.diag(g.get('hsc',(1.,1.,1.))),np.asarray(g['hpos'],float)); head(G,H,disp=g['hdisp'],ears=g.get('ears',1.)); 
        if g['face'] is not None: face(G,H,**g['face'])
        if g['hair'] is not None: hair(G,H,g['hair'])
        G.wk=1.; G.nodash=False; return Xt,H
    G.wk=1.; G.nodash=False; return Xt,None
