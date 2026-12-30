"""The pocket unfurls. A single convex pool becomes a double lipped
satchel with a gusset, bound front edge, hinged lid and brass stud."""
from .lacquer import runstitch
from .curds import ivory
from .puddleboot import roll_corner
from .paint import *
RUSSET='ae7361'
RU='b37764'
BRUN='905749'
OLIVE='633429'
CALF='b57561'
PALE='f6b59a'
SHINE='ffdaca'
HIDE=(RU,BRUN,PALE)

def hide(a,b,ridges=(),shade=(),ink=(),reflection=(),*,base=RU,dim=BRUN,sp=.22,col=.58,w=.992,haze=2.6,proj=(14,22,.19),thick=.77):
    p=join(a,curve(b)[::-1])
    if proj:
        with X(proj[0],proj[1]):field(p,'61332d',proj[2])
    ivory(a,b,ridges,shade,ink,(),col=base,sh=dim,k=w,gain=col,gloss=sp,soften=6.3,haze=haze,depth=thick)
    if reflection:
        with clip(p):
            bnds=project(p)
            with defocus(haze,(*bnds.min(0)[:2]-10,*bnds.max(0)[:2]+10)):
                for g in reflection:
                    if isinstance(g,str):field(roll_corner(g,4.7),PALE,.83)
                    else:
                        path,k,*level=g
                        a=level[0] if level else .89
                        flick(path,1.48*k,PALE,a*.64)
                        flick(path,k,SHINE,a*.68)
    return p
def pool(t):
    if t<132:
        from .russet import bead,nodule
        return bead() if t==130 else nodule()
    if t==132:
        from .russet import roundel
        return roundel()
    if t==133:
        from .russet import lift
        return lift()
    if t==134:
        from .gusset import cove
        return cove()
    if t==135:
        from .gusset import unroll
        return unroll()
    if t<138:
        from .purse import opened
        return opened(t)
    from .traveller import gate
    gate(t)
