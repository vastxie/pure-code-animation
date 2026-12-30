"""Dolly out over the belt. Camera-facing and far edges of the hip
turn are independent rails in the cloth loft. Thighs use multiple
elliptical sections, seen in perspective, with a bent-knee hinge."""
from .paint import *
from .puddleboot import roll_corner

SAND='fbf6ee'
WARMWHITE='fefaf4'
TUCK='e1d6ce'
LINEN='c9bfb6'
SMOKE='b7c1d0'
SMOKED='8a94a3'
UNDERSIDE='7e848c'
FLESH='fce8db'
LIT='fffdf9'
DAWN='efc8b9'
def grade(e):
    return int(min(12,(e-122)//2))

from .stance import leg as pelvis

from .pendant import lining as wrap_back,fly as overskirt

from .darts import front as shorts

def basic(e):
    if e<=124:
        from .plait import foundation
        return foundation(e)
    wrap_back(e)
    # Upper stations are retained for the spline tangent but stop
    # contributing at the interior of the waistband.
    with clip('-920 1072 L1830 1072 1830 2500 -920 2500Z'):
        pelvis(e,False)
        pelvis(e,True)
    region=shorts(e)
    overskirt(e)
    return region
