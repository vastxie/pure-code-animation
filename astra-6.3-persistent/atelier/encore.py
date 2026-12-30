"""Overlapping actions in the last 27 frames of the pullback."""
from .surf import under,lap,support
from .ink import *

def front(j):
    with pen(2.695):
        under(j)
        support(j)
        from .shortsilk import encore,belts
        encore(j)
        belts(j)
        lap(j)
        from .rotor import sword
        if j>=2:sword(j)
        if j>=3:
            from .surf import leeward
            leeward(j)
        if j==0:
            from .pas import wide_left,wide_right
            from .gossamer import crown
            crown()
            wide_left()
            wide_right()
        elif j==1:
            from .pas import low_left,low_right
            from .gossamer import circle
            circle()
            low_left()
            low_right()
        if j<2:sword(j)
        if j==2:
            from .facing import descent,descend_left,descend_right
            descent()
            from .slingshot import fall,seam
            fall()
            with X(9,0):descend_left()
            descend_right()
            seam()
        elif j==3:
            from .facing import overlap_far,overlap_near
            overlap_far()
            overlap_near()
            from .slingshot import uncouple
            uncouple()
        elif j>=4:
            from .counter import bell,lower_hand
            bell(j)
            lower_hand(j)
            from .resolution import billow,inside_cuff,outside_cuff,salute
            billow(j)
            inside_cuff(j)
            salute(j)
            outside_cuff(j)
            if j<=8:
                from .slingshot import subside
                subside(j)
