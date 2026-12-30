"""Last half turn. Coordinates in the body frame of the closing shot.
Heel, belt, shoulder girdle and head have four distinct angle curves.
"""
from .heap import *

# Folded knee descends behind the other leg, then steps forward. The
# left boot untwists with the shin. The supporting foot rotates in place.
def poised(e):
    from .instep import planted
    from .kick import floating
    floating(e)
    planted(e)

def spin_body(e):
    from .breeches import tailored
    from .twinbelts import suspended,pouch
    from .pinks import yoke
    from .rosette import channels,blouse
    tailored(e)
    yoke(e)
    channels(e)
    blouse(e)
    suspended(e)
    if e<458 or e>=467:pouch(e)
