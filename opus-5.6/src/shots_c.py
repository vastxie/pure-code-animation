from common import *; from parts_coat import *; from shots_b import belts_full,buckle_set,pouch_set,sword_R,outfit_low,at_belt
T6=600/384
SHL=np.array([.104,.012,1.208]); SHR=np.array([-.104,.012,1.208])
def pxc(cam,pts,d,sc=T6):
    """(x,y,r[,dz]) in tile px -> world chain (x,y,z,r) at depth d"""
    p=np.asarray(pts,float); d_=np.full(len(p),float(d))+(p[:,3] if p.shape[1]>3 else 0); P=cam.unpix(p[:,0]*sc*K,p[:,1]*sc*K,d_); return np.c_[P,p[:,2]*sc*K*cam.px_size(d_)]
def pxl(cam,pts,d,sc=T6): p=np.asarray(pts,float); return cam.unpix(p[:,0]*sc*K,p[:,1]*sc*K,np.full(len(p),float(d)))
def drops(G,cam,lst,d,mat,sc=T6,**k):
    for q in lst: drop(G,cam,*q,d,mat=mat,sc=sc,**k)
# ============================================================ SHOT 6 : blouse gathers itself (f185-208)
INK6=(.016,.012,.018)
def shot6(f):
    from timing import hold,nudge; from s6 import body6; from stage import Stage
    G=Geo(); cam=typed_cam(); s=Stage(G,cam); s.ink=INK6; s.off=nudge(hold(f)); body6(s,hold(f))
    return G,cam,params(dict(y=float(key(f,(185,1170),(188,1420),(192,1660),(197,2300))),up=620,dn=560,wob=240,seed=6.,k=float(key(f,(185,.95),(192,1.05),(198,.6)))),L=(-.42,.48,.77),ink=INK6),dict(sh_center=(0,0,1.),sh_rad=.6,lw=9.,shadows=False)
# ============================================================ SHOT 7 : paint whips out from the shoulder and becomes a sleeve (f209-232)
INK7=(.016,.018,.040)
def typed_cam(f=None):
    """flat camera of the typed drawings; between two drawings the framing may glide on"""
    from timing import PAN
    dx,dy=PAN.get(f,(0,0)); return fit((0,0,1.),0,0,1.7,3400,300+dx/K,533.3+dy/K)
def shot7(f):
    from timing import hold,nudge; from s7 import body7; from stage import Stage
    kk=lambda *a:float(key(f,*a)); G=Geo(); cam=typed_cam(); s=Stage(G,cam); s.ink=INK7; s.off=nudge(hold(f)); body7(s,hold(f))
    return G,cam,params(dict(y=kk((209,1890),(212,1985),(216,2140),(219,2140),(222,2500)),up=kk((209,480),(216,560)),dn=420,wob=220,seed=7.,k=.8),L=(-.42,.48,.77),ink=INK7),dict(sh_center=(0,0,1.),sh_rad=.6,lw=9.,shadows=False)
# ============================================================ SHOT 8 : fist and open hand (f233-256)
def shot8(f):
    from timing import hold,nudge; from s8 import body8,bg8; from stage import Stage
    G=Geo(); cam=typed_cam(); s=Stage(G,cam); s.ink=INK7; s.off=nudge(hold(f)); body8(s,hold(f)); return G,cam,params(bg8(f),L=(-.42,.48,.77),ink=INK7),dict(sh_center=(0,0,1.),sh_rad=.6,lw=9.,shadows=False)

def funnel(G,cam,o,el,di,R0,f):
    """wide ruffled sleeve mouth, dark lining visible inside"""
    G.group(); n=70; back=o-di*.075; c=spline(np.array([el+(el-back)*.6,el,lerp(el,back,.6),back,o]),n); v=np.linspace(0,1,n)[:,None]; T,A,B=frames(c,(0,0,1)); nu=420; th=np.linspace(0,2*pi,nu,endpoint=False)[None]
    ww=7*th+.9*np.sin(2*th+1)+.5*np.sin(3*th+2); fl=np.clip((v-.72)/.28,0,1)
    rad=np.interp(v[:,0],[0,.3,.6,.8,.9,1.],[1.05,1.0,.86,.80,1.0,1.28])*R0; 
    rs=np.random.RandomState(3); Wm=R0; L=.22; cr=[dict(c=[(t*Wm,.90*L),((t+a*.5)*Wm,.70*L),((t+a)*Wm,(.90-l)*L)],d=.006,w=.007,sh=.010,k=.55,side=rs.choice([-1,1]),tp=(.15,.6)) for t,a,l in [(i*.63,rs.uniform(.3,.9),rs.uniform(.3,.65)) for i in range(10)]]
    X_=np.broadcast_to(th*Wm,(n,nu)); Y_=np.broadcast_to(v*L,(n,nu)); D,O,Bi=crease_field(X_,Y_,cr,2*pi*Wm)
    r_=rad[:,None]+D*(1-fl)+R0*.20*np.sin(ww)*fl**1.1; dq=-.60/7*np.sin(2*ww)*fl**1.1; ax=R0*.16*np.cos(ww+.6)*fl**1.5
    P=c[:,None]+(A[:,None]*cos(th+dq)[...,None]+B[:,None]*sin(th+dq)[...,None])*r_[...,None]+di*ax[...,None]
    G.grid(P,M['coat'],closed=True,back=M['lining'],bias=Bi,line=G.piece())
    for c_ in cr: G.stroke(onsurf(P,c_['_C'][:,0]/(2*pi*Wm),np.clip(c_['_C'][:,1]/L,0,1),.0005),2.6,INK,taper=(.3,.55),bias=.003)
    for i in range(1,nu-1):
        if np.sin(ww[0,i])>np.sin(ww[0,i-1]) and np.sin(ww[0,i])>=np.sin(ww[0,i+1]): G.stroke(P[int(n*.80):int(n*.96),i]*1-(A[-1]*cos(th[0,i])+B[-1]*sin(th[0,i]))*.0012,2.2,INK,taper=(.5,.2),bias=.002)
