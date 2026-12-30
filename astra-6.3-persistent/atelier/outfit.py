"""Shot 4. A fast lateral move and dolly out."""
from .ink import *
def fourth(t):
    if t<122:
        from .gear import whip
        whip(t)
        return
    from . import crossing as c,underbelt as u
    e=tick(min(t,146),122)
    with pen(3.87+.75*step(130,122,e)):
        c.topbacks(e)
        body=u.basic(e)
        c.rear(t,e)
        from . import satchel
        if t>=130:satchel.pool(t)
        c.forward(t,e,body)
        if 126<=t<130:
            from .bullion import press
            press(t)
        elif t>=130:
            from .foundry import gild
            gild(t)
        if t>=130:
            from .dirk import blade
            blade(t)
        if 130<=t<=133:
            from .alloy import sparks
            sparks(t)
