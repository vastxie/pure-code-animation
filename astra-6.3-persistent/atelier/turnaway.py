"""Order of large shapes in the last half-turn."""
from .braidturn import *
from .furling import under,lip,mantle
from .swingback import arm,retreat

def back_turn(e):
    under(e)
    from .recede import far,sheath
    far(e)
    if e < 446:sheath(e)
    if e == 446:retreat()
    lip(e)
    mantle(e)
    if e == 446:sheath(e)
    from .parabola import glimpse,veils,crown,crest,fringe
    if e<=442:veils(e)
    glimpse(e)
    arm(e)
    if e>442:veils(e)
    if e<=442:
        from .drag import rim,sunken,curls,apron,front
        rim(e)
        apron(e)
        sunken(e)
        curls(e)
    elif e<=445:
        from .fleece import loom
        loom(e)
        from .hurricane import low
        low(e)
    else:
        from .fleece import arc
        arc(e)
        from .anemone import underneath,slice
        underneath()
    crown(e)
    if e<=442:front(e)
    elif e<=445:
        from .hurricane import top
        top(e)
    else:slice()
    fringe(e)
    crest(e)
