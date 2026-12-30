"""Rise across the waist. Independent compound tilt, torso turn and
stepped exposures. The core stays high while the two belts turn under it."""
from .ink import *
def take(t):
    if t<158:return t
    if t<176:return tick(t,158)
    return tick(t,176,3)
def crane(t):
    e=take(t)
    return int(keys(e,{149:0,150:81,151:139,152:188,153:228,154:277,155:303,156:343,157:347,158:395,160:440,162:478,164:513,166:540,168:556,170:569,172:578,174:584,176:589,179:595,182:598}))+(2 if 177<=t<=178 else 0)

def fifth(t):
    from .crinoline import shorts,lower,blouse_tuck
    e=take(t)
    with X(y=crane(t)),pen(3.86):
        from .shoal import offshore
        offshore(e)
        from .shoal import shore
        shore(e)
        lower(e)
        body=shorts(e)
        blouse_tuck(e)
        from . import girdles
        if e>=166:girdles.secondary(e,body,True)
        from . import maelstrom
        if 150<=e<=153:maelstrom.twins(e)
        if e in (154,155):maelstrom.fork(e)
        if e in (156,157):maelstrom.thread(e)
        if e==158:maelstrom.spiral()
        if e==160:maelstrom.pressure()
        if e==162:maelstrom.iron()
        from . import busk
        if e==164:busk.leather164()
        if e==166:busk.leather166()
        if e==168:busk.leather168()
        if e==170:busk.leather170()
        if e>=172:busk.leather(e)
        busk.cross(e)
        from .rapier import backsweep
        backsweep(e)
        girdles.secondary(e,body)
        from .hanger import bag
        bag(e,body)
        girdles.primary(e,body)
        from .rapier import rapier
        rapier(e)
