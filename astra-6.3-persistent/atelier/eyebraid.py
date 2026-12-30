"""Thin brows, partially visible behind the transparent tips at the part."""
from .ink import *
from . import pearly as p
from .greeting import STAGE
def reink(t,f=.738,right=.592):
    for j in range(2):
        x,y,w,h,r=STAGE[t][2+j]
        with X(x,y,-w if j else w,h,r,pivot=(465,782)),pen(2.85),opacity(right if j else f):
            p.brow(t)
