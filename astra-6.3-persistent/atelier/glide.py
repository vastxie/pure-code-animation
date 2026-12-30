"""Tracking dolly past the near shoulder. Directions expressed in
the gate of frame 209. After 215 the arm covers the field of view."""
from .paint import *
ANCHOR=(955,756)
push={
    209:(955,756,1.),
    210:(996,749,1.0545),
    211:(1044,742,1.114),
    212:(1106,734,1.182),
    213:(1185,722,1.264),
    214:(1283,706,1.352),
    215:(1409,684,1.46),
    216:(1579,663,1.6),
}

def seventh(t):
    if t<=215:
        from .vest import costume
        x,y,s=push[t]
        with X(x,y,s,pivot=ANCHOR),pen(3.31*s**.68):
            costume(t)
    # Liquid crest and the sleeve are built in the moving camera space.
    if t<=215:
        from .plume import plume
        with pen(3.64):
            plume(t)
        from .vest import satchel
        with X(x,y,s,pivot=ANCHOR),pen(3.31*s**.68):
            satchel(t)
    elif t<=221:
        from .surge import surge
        with pen(3.918):
            surge(t)
    elif t<=225:
        from .whorl import whorl
        with pen(3.965):
            whorl(t)
    else:
        from .muslin import cuff
        with pen(3.677):
            cuff(226+(t-226)//2*2)
