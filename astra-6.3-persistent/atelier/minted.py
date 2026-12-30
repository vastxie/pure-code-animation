"""Specular filaments and aureoles for wet brass and copper."""
from .paint import *

def shine(x,y,rx,ry=None,k=1,c='ffda40',angle=0):
    if ry is None:ry=rx
    soft(x,y,rx*1.46,ry*1.46,c,k*.19,3,angle)
    soft(x,y,rx,ry,c,k*.43,2,angle)
    soft(x,y,rx*.57,ry*.57,'fff7a3',k*.76,2,angle)
    soft(x,y,rx*.33,ry*.33,'fffef0',k*.79,3,angle)

def pearl(x,y,rx,ry,a=0,q=1,pen=.72):
    with X(x,y,a=a):
        if rx+ry<11:
            oval(0,0,rx,ry,'f2d187',.52,'42230e')
        else:
            with solid('f4d582','b8853f','ffffea',w=pen,gain=.96,edge=.11,gloss=.81,light=(-.21,-.86),ink='271615',bias=.27):
                ball(0,0,0,rx,ry,(rx+ry)*.47,n=47,m=53)
        shine(-rx*.14,-ry*.38,max(rx,ry)*1.47,max(rx,ry)*1.26,q*.39,angle=-a)
        oval(-rx*.19,-ry*.34,.49*rx,.27*ry,'ffffde',a=q*.69)

