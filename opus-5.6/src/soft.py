"""motion blur of the paint in flight: the finished frame is blurred inside the outline of each flying piece, mostly along its long axis"""
import numpy as np
def _gauss(a,s):
    if s<.3: return a
    n=int(np.ceil(s*3)); k=np.exp(-.5*(np.arange(-n,n+1)/s)**2); k/=k.sum()
    for ax in (0,1):
        q=np.take(a,np.clip(np.arange(-n,a.shape[ax]+n),0,a.shape[ax]-1),axis=ax); q=np.moveaxis(q,ax,0); q=sum(w*q[i:i+a.shape[ax]] for i,w in enumerate(k)); a=np.moveaxis(q,0,ax)
    return a
def _along(a,v,s):
    """gaussian of width s along the direction v (bilinear taps)"""
    if s<.4: return a
    n=int(np.ceil(s*2.2)); k=np.exp(-.5*(np.arange(-n,n+1)/s)**2); k/=k.sum(); H,W=a.shape[:2]; Y,X=np.mgrid[0:H,0:W].astype(float); o=np.zeros_like(a)
    for i,w in zip(range(-n,n+1),k):
        x=np.clip(X+v[0]*i,0,W-1.001); y=np.clip(Y+v[1]*i,0,H-1.001); x0=x.astype(int); y0=y.astype(int); fx=(x-x0)[...,None]; fy=(y-y0)[...,None]
        o+=w*((a[y0,x0]*(1-fx)+a[y0,x0+1]*fx)*(1-fy)+(a[y0+1,x0]*(1-fx)+a[y0+1,x0+1]*fx)*fy)
    return o
def inside(P,x0,y0,w,h):
    Y,X=np.mgrid[y0:y0+h,x0:x0+w]+.5; m=np.zeros((h,w),bool); Q=np.roll(P,-1,0)
    for (ax,ay),(bx,by) in zip(P,Q):
        if ay==by: continue
        m^=((ay>Y)!=(by>Y))&(X<(bx-ax)*(Y-ay)/(by-ay)+ax)
    return m
def soften(im,regs):
    H,W=im.shape[:2]; out=im.astype(np.float32); src=out.copy()
    for P,s,l in regs:
        P=np.asarray(P,float); g=int(4*s+2*l+8); x0=max(int(P[:,0].min())-g,0); y0=max(int(P[:,1].min())-g,0); x1=min(int(P[:,0].max())+g,W); y1=min(int(P[:,1].max())+g,H)
        if x1-x0<4 or y1-y0<4: continue
        C=P-P.mean(0); v=np.linalg.svd(C,full_matrices=False)[2][0]; c=src[y0:y1,x0:x1].astype(float); b=_gauss(_along(c,v,l),s)
        m=np.clip(_gauss(_along(inside(P,x0,y0,x1-x0,y1-y0)[...,None].astype(float),v,l),s*1.3+2.)*6.,0,1); d=out[y0:y1,x0:x1]; d[...]=d*(1-m)+b*m
    return np.clip(out+.5,0,255).astype(np.uint8) if im.dtype==np.uint8 else out
