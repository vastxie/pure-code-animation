"""Profile head and golden mantle of hair. Two apertures of the eye
and separate near and far cheek silhouettes."""
from .around import *

def left_profile(e,passing=False):
    from .merino import inside,face
    inside(e)
    from .gambol import low
    low(e,passing)
    face(e,passing)
    from .ferrule import scabbard
    scabbard(e,passing)
    from .pelerine import top,thong
    top(e,passing)
    from .solstice import wake
    if e==447:wake()
    from .bracer import sleeve
    sleeve(e,passing)
    if e==448:thong(passing)
    from .holly import behind,cap
    n=449 if passing else e
    from .peony import outer
    with pen(2.705):outer(n)
    from .nimbus import falling,across447,recoil,after,toss,across448
    if n==447:
        with pen(2.54):falling()
    else:
        with recoil(n),pen(2.343):
            after()
            toss()
    behind(n)
    from .jasper import head
    head(e,passing)
    from .holly import front
    with pen(2.518 if n!=447 else 2.316):front(n)
    if n==447:across447()
    else:
        with recoil(n),pen(2.49):across448(passing)
