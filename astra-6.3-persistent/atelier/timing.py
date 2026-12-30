"""Last shot exposure sheet. Vertical camera dolly continues through
held key drawings. Units are final gate pixels from the rest pose."""
PAN=[900,874,831,796,748,712,672,635,595,552,510,468,437,396,366,327,297,258,232,201,176,152,134,118,102,89,77,62,53,44,36,29,23,17,13,9,5,2,1,0]
def pano(t):
    return PAN[t-437] if 437<=t<=476 else 0
def pose(t):
    if t<448:return t
    if t<458:return (t//2)*2
    if t<476:return 458+((t-458)//3)*3
    if t<487:return min(484,(t//2)*2)
    return 487

def crane(t):
    """Small fractional dolly on the exposures between the main poses.
    Values are relative to the nearest prior key, in portrait gate units."""
    x,y,s={
        449:(3.22,-26.91,.9953),451:(-.39,-27.62,.9975),
        453:(1.81,-26.54,.9964),455:(-.36,-28.49,1.0017),
        457:(2.4,-21.13,.9963),459:(1.04,-16.81,.9984),460:(.51,-33.2,.9988),
        462:(-.91,-13.41,1.0006),463:(-.88,-25.31,1.0003),
        465:(.32,-7.69,.999),466:(-1.42,-17.71,1.0001),
        468:(-.77,-7.21,1.0006),469:(-.48,-12.77,1.),
        471:(.19,-4.02,.9999),472:(-.28,-7.68,1.),
        474:(.12,-2.62,.9999),475:(.108,-3.71,.9998),
        477:(.064,-.13,1.),479:(-.03,-.01,1.00008)
    }.get(t,(0.,0.,1.))
    return x,pano(pose(t))*s+y,s
