"""At three quarters: hand, belt, pommel and sword cross in depth."""
from .airstream import *

def half_return_arm(passing):
    from .pelisse import sleeve
    sleeve(passing)
    from .fishtail import near
    near(passing)
def around450(passing=False):
    from .fishtail import deep
    deep(passing)
    from .honeycomb import left,front
    left(passing)
    from .fandango import drift,reverse,near
    with drift(passing):reverse()
    from .levity import legs
    legs(passing)
    from .taffeta import far,top
    far(passing)
    from .valet import gear
    gear()
    top(passing)
    with drift(passing):near()
    from .valet import blade,belt
    blade(passing)
    belt(passing)
    half_return_arm(passing)
    from .thrush import head
    head(passing)
    front(passing)
