"""One turn from the side to front. Keep the base of the rising
ivory pinned to the rim of the brown stays on every exposure."""
from .paint import *
from . import hidework

def exposure(t):
    if t==185:return t
    if t>=205:return 205
    if t>=202:return 202
    return tick(t,186)

def sixth(t):
    e=exposure(t)
    with pen(3.83):
        from . import velour,collarbone,piping,spiral,gather,smock
        velour.back(e)
        if e==192:spiral.far_edge()
        piping.under(e)
        collarbone.body(e)
        top=hidework.rim(e)
        hidework.facet(e,top)
        if e<=188:spiral.at_edge(e)
        elif e==190:spiral.crest()
        elif e==192:spiral.ripple()
        else:gather.edge(e);smock.form(e)
        piping.cuff(e)
        velour.hang(e)
        piping.spilled(e)
