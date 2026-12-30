"""Last drops of hair paint. The two spindles spin out of phase as the
camera pulls back. Coordinates are in the camera gate, not the head rig.
Each brushstroke has a radius profile and may break into smaller drops."""
from .onrush import *

def tailspin(t):
    if 437<=t<=440:
        from .dew import castoff
        with pen(2.745):castoff(t)
        return
    if 441<=t<=446:
        from .meteor import reach
        with pen(2.79):reach(t)
        return
    if t>458:return
    from .comet import drift
    with pen(2.77):drift(t)
