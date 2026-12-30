"""Paint. Swept volumes in camera or object coordinates, animated helical
sections and streaks cut loose on elliptical orbits."""
from .ink import *
from contextlib import contextmanager

TAN=('c7a18f','976f61','fff0e5')
PEACH=(SKIN,'e9bcae','fffefa')
MILK=(WHITE,'d3c7bb','ffffff')
MIST=(GREY,'727f90','f7fbff')
UMBER=('715048','472f27','e9b5ac')
CINNAMON=('d89076','995441','ffe6cd')
HONEY=('f1c46c','bc7a2c','ffffe4')
CREAM=(HAIR,'d9b593','fffcf3')
@contextmanager
def wet(pal=TAN,w=.89,gloss=.72,gain=1.,shift=0,**kw):
    with solid(*pal,w=w,gloss=gloss,gain=gain,shift=shift,**kw):yield

def flick(path,width,col='fffaf5',alpha=.95,depth=False,curveprofile=(.06,.63,.94,1,.74,.38,.025)):
    p=curve(path)
    if len(p)<15:p=redist(p,45)
    field(strip(p,A(curveprofile)*width),col,alpha)

def drop(x,y,rx,ry=None,a=0,pal=TAN,tail=0,shine=.92,penw=.7,curveamt=0,flip=1):
    """Orientation in degrees, pointy tail trailing the center."""
    if ry is None:ry=rx
    if rx<=.1 or ry<=.1:return
    with X(x,y,flip,1,a):
        if tail>0:
            # Tension pulls a thread off the rear of the droplet.
            w=ry
            x0=-rx*(1+tail)
            with wet(pal,w=penw,gloss=shine*.62,bias=.08,seam=4,edge=.26):
                path=bez((x0,ry*curveamt,0),(-rx*tail*.44,ry*curveamt*.52,0),(-rx*.36,0,0),(rx*.59,0,0),n=48)
                tube(path,[.012,.10*w,.29*w,.50*w,.87*w,w*.93,w*.72],depth=1.1,m=63,cap=(False,True))
            flick(bez((-rx*.81,-ry*.18),(rx*.08,-ry*.58),(rx*.38,-ry*.18),n=23),ry*.42,pal[2],shine*.66)
        elif ry>8 and rx>11:
            with wet(pal,w=penw,gloss=shine*.81,bias=.13):
                ball(0,0,0,rx,ry,ry,n=45,m=61)
            if shine>.05:flick(bez((-rx*.7,-ry*.25),(0,-ry*.85),(rx*.62,-ry*.37),n=15),ry*.37,pal[2],shine*.77)
        else:
            oval(0,0,rx,ry,pal[0],penw)
            oval(rx*-.16,-ry*.33,.54*rx,.27*ry,pal[2],a=shine*.85)

def stream(points,pal=TAN,gloss=.72,w=.72,gain=1,shine=.78,cut=(True,True),n=107,edge=.57,bias=.06):
    """Tapered comet. Input points (x,y,r) or (x,y,z,r)."""
    q=spline(points,n)
    with wet(pal,w=w,gloss=gloss,gain=gain,edge=edge,bias=bias):
        tube(q[:,:-1],q[:,-1],m=83,cap=cut)
    if shine>0:
        d=q[round(.10*n):round(.92*n)]
        centers=offset(d[:,:2],-d[:,-1]*.29)
        a=np.maximum(.025,d[:,-1])*.26*np.sin(lin(len(d))*pi)**.5
        field(strip(centers,a),pal[2],shine)

def orbit(xc,yc,r,ry,tilt,u0,u1,width,pal=TAN,phase=0,count=9,angle=0,steep=0,w=.58,seed=17,trail=1):
    """Fragments of a ring in a tilted plane, with velocity stretch."""
    rng=np.random.default_rng(seed)
    with X(xc,yc,a=angle):
        for j in range(count):
            t0=u0+(u1-u0)*((j+rng.random()*.29)/count)
            dt=(u1-u0)/count * rng.uniform(.22,.91)
            if j%5==3:dt*=.18
            amp=width*(1.26 if j%6==0 else rng.uniform(.21,.87))
            u=np.linspace(t0,t0+dt,37)
            a=u+phase
            rr=r*(1+rng.uniform(-.04,.04))
            path=xyz(rr*np.sin(a),ry*np.cos(a)+tilt*(u-pi)+steep*np.sin(a),rr*np.cos(a))
            thick=amp*(.89+.26*np.cos(a))*np.maximum(0,np.sin(lin(37)*pi))**.65*(.31+1.02*lin(37))
            if amp<4.1:field(strip(path,thick*2),pal[0])
            else:
                with wet(pal,w=w,gloss=.81,edge=.45):
                    tube(path,thick,m=32,cap=(False,False))
            if trail and j%2:
                for z in range(2):
                    b=t0+phase-(z+1)*.038
                    dv=rng.uniform(-1.,1.)*amp
                    rr0=rng.uniform(.11,.28)*amp
                    oval(rr*sin(b)+dv,ry*cos(b)+tilt*(t0-pi)+steep*sin(b),2.1*rr0,rr0,pal[0],.28,angle=degrees(atan2(-ry*sin(b),rr*cos(b))))
def fill_spiral(x,y,r,high,loops,thickness,pal,phase=0,depth=1,tilt=.0,curl=0,gloss=.65,w=.95,core=.81,gain=.98,tip=1,turn=1,dx=0):
    """Rising skein. Clockwise angle measured from the camera. The axial
    section shrinks around the waist and the top opens in a free curl."""
    u=lin(max(96,int(loops*156)))
    angle=turn*(u*loops*tau)+phase
    xx=x+dx*u
    yy=y-high*u
    rr=r*((1-curl*.34*np.sin(u*pi))+.066*np.sin(angle*.76+1))
    path=xyz(xx+np.sin(angle)*rr,yy+tilt*rr*np.sin(angle),np.cos(angle)*rr*depth)
    rad=thickness*(1+.072*np.sin(u*17+phase)+.098*np.cos(angle*1.31))
    rad*=np.interp(u,[0,.08,.7,.92,1],[.77,1,1,1,tip])
    with wet(pal,w=w,gloss=gloss,gain=gain,edge=.73,seam=4):
        if core>0:
            loft([(x+dx*a,y-high*a,r*core*(1-.28*curl*sin(a*pi)),r*core*depth*(1-.28*curl*sin(a*pi))) for a in lin(10)*.93],n=78,m=135)
        tube(path,rad,k=thickness*.65,m=146)
    return path
