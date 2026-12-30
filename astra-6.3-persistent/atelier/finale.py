"""Wide shot and final hold."""
from .motes import *
def thirteenth(t):
    from .marquise import edge_l
    from .glove import mitten
    from .lavender import east_arm,edge_r
    from .final_sleeves import west_arm
    from .damsel import occidental
    from .fraise import west_hand
    from .spathe import lace_set,lace_far
    tailspin(t)
    e=pose(t)
    from .dusk import cast
    from .timing import crane
    from .sabrelast import sabre
    from .airfoil import concave,wave_l,wave_r
    with X(*crane(t)),pen(2.83):
        if e<441:return moving_out(e)
        if e<447:
            back_turn(e)
            with world(),pen(2.79):
                from .meteor import overlap
                overlap(t)
            return
        if e in (447,448):return left_profile(e,t==449)
        if e==450:return around450(t==451)
        if e==452:
            from .glissade import advance
            return advance(t==453)
        from .robin import roots,top
        with warp(roots):
            if e<=467:
                from .bellwind import bell
                bell(e)
            else:
                from .timbrel import closing
                closing(e)
        cast(e)
        if e>=484:
            from .pooling import flattened
            flattened(e)
        elif e>=473:
            from .chute import plunge
            plunge(e)
        else:
            concave(e)
            if e>=467:wave_l(e)
            if e>=456:wave_r(e)
        if e>=461:
            east_arm(e)
            mitten(e)
            lace_far(e)
            if e<=464:edge_r(e)
        if e<461:
            west_arm(e)
            occidental(e,west_hand)
        if e<458:
            lace_set(e)
            wave_l(e)
        if e>=461:sabre(e,-1)
        poised(e)
        spin_body(e)
        if e in (454,456):
            lace_set(e)
            edge_l(e)
        if e in (456,458):
            east_arm(e)
            mitten(e)
            lace_far(e)
            edge_r(e)
        sabre(e,1 if e>=461 else 0)
        if e==454:
            wave_r(e)
            east_arm(e)
            mitten(e)
            lace_far(e)
            edge_r(e)
            from .sabrelast import ivory_grip
            ivory_grip(e)
        if e>=461:
            west_arm(e)
            occidental(e,west_hand)
        if e>=458:lace_set(e)
        if 458<=e<=464:
            wave_l(e)
            edge_l(e)
            from .twinbelts import pouch
            pouch(e)
        from .sonatina import face
        from .tendrils import rootshade
        G.nib=1.159
        G.tooth=0.
        rootshade(e)
        face(e)
        top(e)
