"""Shot 03. Low rear to profile, crane upward with changing parallax."""
from .mercury import *
def exposure(t):
    if t<88:return t,0,0
    if t>=106:return (109 if t>=109 else 106),0,0
    return t//2*2,*({89:(0,12),91:(0,10),93:(0,8),95:(1,6),97:(1,4),99:(0,2)}.get(t,(0,0)))
def third(t):
    e,dx,dy=exposure(t)
    with X(dx,dy),pen(3.78):
        if e<=87:
            for near in (False,True):
                lengthen(e,near)
                shoes(e,near)
            caps(e)
        else:
            if e==92:burst()
            if e==94:cusp()
            if e>=96:behind(e)
            below(e)
            for near in (False,True):turnlegs(e,near)
            surf=back(e)
            if e>=94:torrent(e,surf)
