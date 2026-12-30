"""Colour carries less detail than light and dark, as in the film: the chroma of a finished frame is spread by a Gaussian of 3 px
while its luma stays sharp. So the same black ink turns brown on skin and hair, blue-black on the grey coat and neutral at the silhouette."""
import numpy as np
W=np.array([.2126,.7152,.0722],np.float32); SIGMA=3.
def _blur(A,s):
    r=int(3*s+.5); k=np.exp(-.5*(np.arange(-r,r+1)/s)**2); k=(k/k.sum()).astype(np.float32)
    for ax in (0,1):
        P=np.pad(A,[(r,r) if a==ax else (0,0) for a in range(3)],'edge'); A=sum(w*(P[i:i+A.shape[0]] if ax==0 else P[:,i:i+A.shape[1]]) for i,w in enumerate(k))
    return A
def spread(im,s=SIGMA):
    if s<=0: return im
    A=im.astype(np.float32); Y=A@W; D=np.stack([A[...,0]-Y,A[...,2]-Y],-1)
    d=(D[::2,::2]+D[1::2,::2]+D[::2,1::2]+D[1::2,1::2])/4; d=_blur(d,max((s*s-.5)**.5/2,.3)); d=np.pad(d,((1,1),(1,1),(0,0)),'edge')      # worked out at half size, brought back linearly
    y=(np.arange(im.shape[0])+.5)/2+.5; x=(np.arange(im.shape[1])+.5)/2+.5; i,j=y.astype(int),x.astype(int); u=(y-i)[:,None,None].astype(np.float32); v=(x-j)[None,:,None].astype(np.float32)
    e=d[i]*(1-u)+d[i+1]*u; e=e[:,j]*(1-v)+e[:,j+1]*v; g=-(W[0]*e[...,0]+W[2]*e[...,1])/W[1]
    return (np.clip(np.stack([Y+e[...,0],Y+g,Y+e[...,1]],-1),0,255)+.5).astype(np.uint8)
