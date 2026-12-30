"""Pen pressure. Every ink line of a still has a few control points, evenly spaced along the line (letters a-z = .25 ... 3.03 times its nominal width),
so that lines swell and thin out like hand-drawn ones. A capital letter means: here the line is the silhouette against the backdrop; the
screen-space ink of the silhouette follows the same weight through a coarse field (12-px cells). '*n' = the line is n/10 as bright.
PRESS[still] = (number of lines, {index: letters})."""
import numpy as np
try: from press_tab import PRESS
except ModuleNotFoundError: PRESS={}
LV=.25*1.105**np.arange(26)
def width(code): code=code.split('*')[0]; q=np.frombuffer(code.encode(),np.uint8).astype(int); return LV[np.where(q>=97,q-97,q-65)],q<97
def path(cam,P): p=cam.project(P); return np.c_[540+p[:,0]*540,960-p[:,1]*960]
def blur(A,s):
    r=int(3*s)+1; k=np.exp(-.5*(np.arange(-r,r+1)/s)**2); k/=k.sum()
    for ax in (0,1): A=np.apply_along_axis(lambda v:np.convolve(np.pad(v,r),k,'valid'),ax,A)
    return A
def press(G,cam,h):
    from timing import hold
    n=sum(it[0]=='s' for it in G.O); q=PRESS.get(h) or PRESS.get(hold(h)); G.field=None; G.pressed=set()
    if not q: return
    if q[0]!=n: print('press: still',h,'has',n,'lines, table',q[0]); return
    k=-1; X=[]
    for i,it in enumerate(G.O):
        if it[0]!='s': continue
        k+=1; c=q[1].get(k)
        if not c or it[9] is not None: continue
        p=path(cam,it[1]); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; d/=max(d[-1],1e-6); w,s=width(c); x=np.linspace(0,1,len(w)); u=np.interp(d,x,w); G.pressed.add(k)
        it=list(it); it[9]=u; it[5]=(0.,0.); 
        if '*' in c and np.ndim(it[3])==1: it[3]=tuple(np.asarray(it[3],float)*int(c.split('*')[1])/10)
        G.O[i]=tuple(it); z=s[np.clip((d*(len(w)-1)+.5).astype(int),0,len(w)-1)]
        if z.any(): X.append(np.c_[p[z],u[z]])
    if X:
        X=np.vstack(X); X=X[(X[:,0]>-20)&(X[:,0]<1100)&(X[:,1]>-20)&(X[:,1]<1940)]; i=(X[:,1]/12).astype(int).clip(0,159); j=(X[:,0]/12).astype(int).clip(0,89); a,b=np.zeros((160,90)),np.zeros((160,90)); np.add.at(a,(i,j),np.log(X[:,2])); np.add.at(b,(i,j),1.)
        F=np.zeros((160,90)); W=np.full((160,90),1e-4)      # near the lines their own weight, further off a wider average, then 1
        for s,g in ((.7,1.),(2.,.03),(5.,.001)): F+=g*blur(a,s); W+=g*blur(b,s)
        G.field=np.exp(F/W).astype(np.float32)
