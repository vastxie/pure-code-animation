"""Shadows in the final shot. The two point contacts and the
broad directional penumbra grow independently, until the folded
cloth on the floor arrests the spread of the light at the foot."""
from .ink import *
from .vitreous import region

def cast(e):
    if e<=454:return
    plant=step(456,462,e)
    gather=step(467,484,e)
    cliptoe=step(454,458,e)
    # The heel shadow first moves forward and toward the main pool,
    # while the outer left foot has less than a boot length of travel left.
    x,y=(435,1694) if e<461 else (419,1710)
    soft(587,1720,130,24,'101522',.263*cliptoe,.89,-6.7)
    soft(x+71,y-10,164,21,'151f2f',.322*plant,.91,-7)
    soft(x+71,y-33,188,25,'192332',.219*plant,1.32,-6)
    # The body and garment both cast toward the upper right. The
    # shadow of the loose hem comes closer to the ground on the way down.
    soft(747,1672,296,44,'1c2735',.192+.044*plant,1.44,-7.7)
    soft(701,1685,243,47,'111e2c',.119,1.02,-7.4)
    soft(857,1640,161,29,'121c2b',.058+.071*gather,.86,2.)
    soft(689,1686,174,26,'1a2131',.18,.981,-11.)
    if plant>0.:
        with defocus(4.6-2.01*gather,region(331,1604,987,1757)):
            field('397 1682 C494 1652 530 1656 606 1657 C752 1612 886 1633 971 1644 Q867 1655 739 1681 Q653 1705 578 1735 L545 1724 601 1699 Q501 1714 401 1708Z',
                  '14202d',(.145+.226*gather)*plant)
        soft(714,1654,231,24,'1f2b37',.083*plant,.83,-1.77)
        soft(661,1703,154,25,'141d28',.099+.276*gather,1.04,-7.67)
    if e>=473:
        # Indirect shadow under the cape settles more slowly than the folds.
        rest=step(473,487,e)
        soft(516,1663,544,44,'111926',.194+.125*rest,.813,-.1)
        soft(591,1666,166,36,'17232e',.174*rest,1.)
        for x0,y0,rx,ry in [(246,1671,227,13.6),(836,1676,203,16.9)]:
            soft(x0,y0+3*rest,rx,ry,'1b2333',.352*rest,.911,-.344)
            soft(x0+8,y0-3,rx,ry*.666,'131e29',.183*rest,1.181)
    # Narrow ambient occlusion immediately under each loaded sole.
    if e>=461:
        soft(424,1712,49,7.37,'0c141e',.496,.843,-4.8)
        soft(411,1704,47,9.1,'0c1423',.261,1.21,8.8)
    foot=1748 if e<461 else 1740
    soft(578,foot-2,51,7.75,'080d16',.551*cliptoe,1.)
    soft(599,foot-6,81,12,'10131f',.229*cliptoe,.969,-7.1)
