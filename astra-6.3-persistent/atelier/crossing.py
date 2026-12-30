"""Double belts on the withdrawing camera. Separate flat section,
welt bevel, cut end, reflected light and running stitching."""
from .underbelt import grade
from .lacquer import molten,runstitch
from .puddleboot import roll_corner
from .paint import *

TANBELT='dc9c82'
TANDARK='ab6652'
BEVEL='995847'
SEAM='321816'
GLOW='ffe5ce'
LACQUER=(TANBELT,'9a5645',GLOW)
def bridle(a,b,*,end=None,hole=(),side=0,flash=0,d=1,thread=.352,bevel=6.2,k=.944,cut=True,noend=False,hilite=.43,darken=0.,punch=None,spacing=14.07,liner=0.):
    a=redist(curve(a),139);b=redist(curve(b),139)
    if end is None:end=bez(a[-1],(a[-1]+b[-1])*.5,b[-1])
    edge=join(a,end,b[::-1])
    edge=roll_corner(edge,min(7,4*d))
    span=np.linalg.norm(a-b,axis=1)
    v=lin(42)
    u=(1.-np.cos(pi*v))*.5
    points=mix(a[:,None],b[:,None],u[None,:,None])
    h=span[:,None]*.142*np.sqrt(np.maximum(0.,1-(u*2-1)**12))+.25*np.cos(v*22+2*lin(len(a))[:,None])
    with clip(edge):
        field(edge,TANBELT)
        with solid(TANBELT,TANDARK,w=0,edge=0,gain=.31,light=(-.36,-.54),bias=-.04):
            mesh(np.dstack((points,h)))
        field(join(b,offset(b,-bevel*.79)[::-1]),BEVEL,.42)
        field(join(a,offset(a,bevel*.67)[::-1]),'ffcfb9',hilite)
        if side:
            x=clamp(side-.016)
            p=at(a,side)
            q=at(b,x)
            field(join(bez(p,p+(3*d,9*d),q+[7*d,-20*d],q),
                       at(b,np.linspace(x,1,40)),offset(curve(end),-30)[::-1],at(a,np.linspace(1,side,40))),
                   'a16053',.59)
        if darken:field(edge,'915347',darken)
        if flash:
            a1,b1=at(a,flash),at(b,flash-.002)
            a2,b2=at(a,flash+.024),at(b,flash+.023)
            field(join(bez(a1,a1+[2,11],b1),bez(b2,b2+[-2,-17],a2)),'ffccb0',.86)
            flick(offset(at(a,np.linspace(flash-.02,flash+.05,35)),6),5*d,'ffdec1',.95)
        for n,q in enumerate([offset(a,10.8*d-liner),offset(b,-12.8*d+liner)]):
            p=at(q,np.linspace(.005,1 if noend else max(0,.991-d*.009),102))
            runstitch(p,spacing*d,thread*1.095,SEAM,n+7)
        if cut:
            p=redist(curve(end),92);dist=unit(b[-1]-a[-1])
            near=offset(p,10*d)
            runstitch(near[7:-7],14.33*d,thread,SEAM,18)
        if punch:punch(hole)
        for val in (() if punch else hole):
            x,y,*r=val
            r=(r[0] if r else 1)*d
            with X(x,y,r,1.13*r,13):
                oval(0,0,5.22,5.68,'5a3932',.76,'2d1716')
                oval(0,-.24,3.66,4.18,'987568',.11,'794332')
                flick('0 5 Q5 4 6 -2',1.3,'ffe2c4')
    line(edge,k,'201316',loop=True)
    return edge

def topbacks(e):
    if e in (126,128):
        from .saddler import backs
        return backs(e)
    if e>=130:
        from .buckskin import backs
        return backs(e)

def rear(t,e):
    if e==122:
        from .plait import rear_close
        rear_close()
        return
    if e==124:
        from .plait import rear_wide
        rear_wide()
        return
    if e in (126,128):
        from .saddler import exposure
        return exposure(t,e)
    from .buckskin import back_band
    back_band(t,e)

def forward(t,e,basic):
    if e in (126,128):
        from .saddler import foreground
        return foreground(t,e)
    if e<=124:
        from .plait import stern
        stern(e)
        return
    from .buckskin import front_band
    return front_band(t,e)
