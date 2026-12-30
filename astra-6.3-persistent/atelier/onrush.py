from .outward import *

def moving_out(e):
    from . import heliotrope as waves
    from .foxtail import fall
    from .sunward import head
    waves.behind(e)
    fall(e)
    if e<439:
        for i,j,m,n,rad,angle in ((163,820,61,95,1.29,-12),(263,723,96,88,1.08,-19),(264,931,97,99,1.4,0)):
            x,y=project([[i,j]])[0,:2]
            diffuse(x,y,m,n,rad,.822,angle)
    else:
        for i,j,m,n,rad,angle in ((265,687,61,66,1.43,0),(291,890,93,82,1.18,26),(353,991,94,41,1.14,0)):
            x,y=project([[i,j]])[0,:2]
            diffuse(x,y,m,n,rad,.81,angle)
    from .farsleeve import opposite,wisps
    opposite(e)
    from .baldric import hips,cinch,blade
    from .batwing import underside
    underside(e)
    hips(e)
    from .vellum import fitted
    fitted(e)
    cinch(e)
    blade(e)
    from .batwing import approach
    approach(e)
    head(e)
    waves.crown(e)
    waves.coil(e)
    waves.forward(e)
    waves.laurel(e)
    wisps(e)
    # Shift the focus to the leading edge of the costume.
    for i,j,m,n,rad,wgt in [(550+(e>=439)*61,492,61,76,.835,.477),
             (688+(e>=439)*16,418,53,78,.862,.823),(749,903,80,91,1.035 if e<439 else .628,.78),
             (692,988,61,81,.92,.799)]:
        x,y=project([[i,j]])[0,:2]
        diffuse(x,y,m,n,rad,wgt)
    if e<=438:
        x,y=project([[701,631]])[0,:2]
        diffuse(x,y,97,103,1.377,.71,4.)
