"""Native cel drawing operators, space transforms, curves and animated lofts.
No input resources. Units are local to the parts and the outer camera has
a portrait 1080 by 1920 gate. Z positive is towards the viewer.
"""
from math import *
import numpy as np
import cv2, re, ctypes as ct
from contextlib import contextmanager
from functools import lru_cache
from pathlib import Path

cv2.setNumThreads(1)
lib=ct.CDLL('./tmp/ink.dylib')
F,I,P=ct.c_float,ct.c_int,ct.c_void_p
for name,sig in dict(start='iifp',region='ipifi',unclip='',surfaceStencil='',nib='ipif',soft='ffffffiff',clearZ='',surface='iipf',relax='f',expose='iiiifffffffffff').items():
    f=getattr(lib,name); f.restype=None; f.argtypes=[{'f':F,'i':I,'p':P}[a] for a in sig]
A=np.asarray
def fl(a):return np.ascontiguousarray(a,dtype='f')
def clamp(x,low=0,hi=1):return max(low,min(x,hi))
def step(a,b,x):
    y=clamp((x-a)/(b-a))
    return y*y*(3-2*y)
def ramp(a,b,x):return clamp((x-a)/(b-a))
def mix(a,b,t):
    if isinstance(a,(tuple,list)):a,b=A(a),A(b)
    return a+(b-a)*t
def ease(t):return step(0,1,t)
def keys(t,ks,sm=0):
    """Exposure & motion track. sm=0 linear, 1 ease, 'c' cardinal."""
    if isinstance(ks,dict):ks=list(ks.items())
    def val(i):
        x=ks[i][1]
        return x if not isinstance(x,(list,tuple)) else A(x,float)
    if t<=ks[0][0]:return val(0)
    if t>=ks[-1][0]:return val(-1)
    for i,(s,_) in enumerate(ks[:-1]):
        nt=ks[i+1][0]
        if t<=nt:
            u=(t-s)/(nt-s)
            a,b=val(i),val(i+1)
            if sm=='c':
                il,ir=max(0,i-1),min(len(ks)-1,i+2)
                l=(b-val(il))*((nt-s)/(nt-ks[il][0]))
                r=(val(ir)-a)*((nt-s)/(ks[ir][0]-s))
                return mix(a,b,ease(u))+u*(1-u)*((1-u)*l-u*r)
            return mix(a,b,mix(u,ease(u),sm))
def tick(t,start=0,skip=2):return start+floor((t-start)/skip)*skip
def hexcol(c):
    if type(c)==str:return int(c.lstrip('#'),16)
    return int(c)
def rgb(c):
    x=hexcol(c)
    return np.array((x>>16,(x>>8)&255,x&255))
def dye(a,b,t):
    v=np.rint(mix(rgb(a),rgb(b),clamp(t))).astype(int)
    return int((v[0]<<16)+(v[1]<<8)+v[2])
def arr3(xyz):
    p=np.array(xyz,float)
    if p.shape[-1]==2:p=np.concatenate((p,np.zeros((*p.shape[:-1],1))),axis=-1)
    return p
def Rz(a):
    c,s=cos(radians(a)),sin(radians(a))
    return np.array([[c,-s,0],[s,c,0],[0,0,1.]])
def Ry(a):
    c,s=cos(radians(a)),sin(radians(a))
    return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def Rx(a):
    c,s=cos(radians(a)),sin(radians(a))
    return np.array([[1.,0,0],[0,c,-s],[0,s,c]])
def unit(v):return v/np.maximum(1e-8,np.linalg.norm(v,axis=-1,keepdims=True))
def perp(v):return np.stack([-v[...,1],v[...,0]],axis=-1)
def lin(n):return np.linspace(0,1,n)
def xyz(x,y,z=0):
    return np.stack(np.broadcast_arrays(x,y,z),axis=-1)
def xy(x,y):return np.stack(np.broadcast_arrays(x,y),axis=-1)
def march(p):
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=-1))]
    return s/max(1e-12,s[-1])
def at(p,t):
    p=A(p)
    u=march(p)
    return np.stack([np.interp(t,u,a) for a in p.T],axis=-1)
def redist(p,n):return at(A(p),lin(n))
def blendcurve(a,b,t,n=96):return mix(redist(curve(a),n),redist(curve(b),n),t)
def spline(ctrl,n=58,ten=0.0,closed=False):
    """Cardinal spline with one-sided tangents at endpoints."""
    x=A(ctrl,float)
    if closed:x=np.concatenate([x[-1:],x,x[:2]])
    else:x=np.concatenate([x[:1]*2-x[1:2],x,x[-1:]*2-x[-2:-1]])
    v=lin(n)*(len(x)-3)
    i=np.minimum(v.astype(int),len(x)-4)
    t=(v-i).reshape((-1,)+(1,)*(x.ndim-1))
    a,b,c,d=(x[i+k] for k in range(4))
    return b+(c-b)*(3-2*t)*t*t+.5*(1-ten)*t*(1-t)*((1-t)*(c-a)-t*(d-b))
def bez(*points,n=50,t=None):
    p=A(points,float)
    if t is None:t=lin(n)
    a=A(t)[...,None,None]
    for i in range(len(points)-1):p=p[...,:-1,:]*(1-a)+p[...,1:,:]*a
    return p[...,0,:]
def cubic(ctrl,n=60):return bez(*ctrl,n=n)

_token=re.compile(r'[MmCcQqLlHhVvSsZz]|[-+]?(?:[0-9]*\.)?[0-9]+(?:[eE][-+]?[0-9]+)?')
@lru_cache(1024)
def _parse(s):
    tokens=_token.findall(s);i=0
    out=[];pt=np.zeros(2);prev=pt;op='M'
    while i<len(tokens):
        if tokens[i].isalpha():
            op=tokens[i];i+=1
        code=op.upper()
        if code=='Z':
            out.append(out[0][:1]);pt=out[0][0];op='M';continue
        k={'C':6,'M':2,'L':2,'Q':4,'H':1,'V':1,'S':4}[code]
        cp=np.asarray(tokens[i:i+k],float);i+=k
        if code=='H' or code=='V':
            pt=pt.copy();j=int(code=='V')
            pt[j]=cp[0]+(pt[j] if op.islower() else 0);prev=pt
            out.append(pt[None]);continue
        cp=cp.reshape(-1,2)
        if op.islower():cp=cp+pt
        if code=='S':cp=np.vstack([pt*2-prev,cp])
        prev=cp[-2] if len(cp)>1 else cp[-1]
        if len(cp)==1:
            out.append(cp)
            if code=='M':op='l' if op.islower() else 'L'
        else:
            extent=np.linalg.norm(cp[0]-pt)+np.linalg.norm(cp[-1]-cp[-2])
            n=min(96,int(12+sqrt(extent)*1.35))
            out.append(bez(pt,*cp,n=n)[1:])
        pt=cp[-1]
    return np.concatenate(out)
def curve(p):
    if type(p)==str:return _parse(p)
    return A(p,float)
def join(*paths):return np.concatenate([curve(p) for p in paths])
def closed(p):return join(p,curve(p)[:1])
def ellipse(x,y,w,h=None,a=0,n=85):
    if h is None:h=w
    u=lin(n)*tau
    return xy(np.cos(u)*w,np.sin(u)*h)@Rz(a)[:2,:2].T+(x,y)
def offset(p,w):
    p=curve(p)[:,:2]
    w=profile(w,p)
    return p+unit(perp(np.gradient(p,axis=0)))*w[:,None]
def profile(w,p):
    if callable(w):return w(march(p))
    if np.ndim(w)==0:return np.full(len(p),w)
    if len(w)==len(p):return A(w)
    return np.interp(march(p),lin(len(w)),w)
def strip(p,w):
    return join(offset(p,-A(w)/2),offset(p,A(w)/2)[::-1])

INK='201519'
SEPIA='4e3430'
HAIR='fbead1'; HAIRS='e1c5a5'; HAIRL='fff6e6'
SKIN='fce6da'; PINK='edc6b7'; ROSE='d49e90'
WHITE='fbf6ee'; IVORY='e2d7ce'; FOLD='c0b4aa'
GREY='b3bdcc'; GREYS='818b9a'; GREYD='6f7681'
LEATHER='c69f8e'; LEATHERS='987264'; SOLE='79574c'
BELT='d9957c'; BELTS='aa6956'; BAG='a56a57'
GOLD='efc57b'; GOLDS='bc8844'; GLO='fff5ce'
BROWN='674840'; BROWNS='4d332d'

class _Camera:
    pass
G=_Camera()
def begin(w=1080,ss=2,bg=None,pen=3.4):
    h=round(w*16/9)
    G.w,G.h,G.ss=w,h,ss
    G.nib=1; G.bristle=0; G.tooth=0.
    G.pen=pen;G.stack=[];G.primary=True; G.alpha=1
    G.img=np.empty((h*ss,w*ss,3),np.uint8)
    if bg is None:G.img[:]=(44,59,77)
    elif type(bg)==str:G.img[:]=rgb(bg)
    else:cv2.resize(bg,(w*ss,h*ss),dst=G.img,interpolation=cv2.INTER_LINEAR)
    lib.start(w*ss,h*ss,w*ss/1080.,G.img.ctypes.data)
@contextmanager
def warp(fn):
    G.stack.append(fn)
    try:yield
    finally:G.stack.pop()
@contextmanager
def X(x=0,y=0,s=1,sy=None,a=0,*,z=0,sz=None,yaw=0,pitch=0,pivot=(0,0),matrix=None):
    if sy is None:sy=abs(s)
    if sz is None:sz=sqrt(abs(s*sy))
    m=Rz(a)@Rx(pitch)@Ry(yaw)@np.diag([s,sy,sz]) if matrix is None else matrix
    d=np.array([x,y,z])-m@arr3(pivot)
    with warp(lambda v:v@m.T+d):yield
@contextmanager
def pen(w):
    q=G.pen;G.pen=w
    try:yield
    finally:G.pen=q
@contextmanager
def opacity(o):
    q=G.alpha;G.alpha*=o
    try:yield
    finally:G.alpha=q
def project(p):
    a=arr3(curve(p))
    orig=a.shape;a=a.reshape(-1,3)
    for fn in reversed(G.stack):a=fn(a)
    return a.reshape(orig)
def lens(distance,center=(540,960)):
    def cam(p):
        z=distance/np.maximum(1,distance-p[:,2:3])
        return np.c_[(p[:,:2]-center)*z+center,p[:,2:]]
    return warp(cam)
def _region(p,col,a,o):
    q=fl(p[:,:2])
    lib.region(len(q),q.ctypes.data,hexcol(col),a*G.alpha,o)
@contextmanager
def clip(p):
    _region(project(p),0,0,1)
    try:yield
    finally:lib.unclip()
def treatment(t):
    G.current_pose=t
    # The ink changes from dense lacquer on the pooling leather to
    # finer, warm hairlines on the face. Pressure follows a low-frequency
    # lobe shared across joints that meet at the same drawing coordinate.
    G.fineness=193 if 401<=t<437 or 113<=t<149 else 32
    if t<10:G.nib=1.19
    elif t<56:G.nib=1.22
    elif t<76:G.nib=1.29
    elif t<88:G.nib=1.177
    elif t<113:G.nib=1.145
    elif t<149:
        G.nib=1.247+.044*step(113,116,t)-.042*step(116,122,t)-.033*step(122,130,t)-.033*step(130,146,t)
        G.tooth=.087+.064*step(114,123,t)
    elif t<185:
        G.nib=1.182-.015*step(158,166,t)
        G.tooth=.082+.078*step(162,174,t)
    elif t<257:G.nib=1.134
    elif t<305:G.nib=1.115
    elif t<353:G.nib=1.106
    elif t<401:G.nib=1.053
    elif t<408:G.nib=1.147
    elif t<410:G.nib=1.142
    elif t<412:G.nib=1.141 if t==410 else 1.153
    elif t<414:G.nib=1.122
    elif t<416:
        G.nib=1.175 if t==414 else 1.19
        G.tooth=.154
    elif t<418:
        G.nib=1.176 if t==416 else 1.189
        G.tooth=.152
    elif t<420:
        G.nib=1.183
        G.tooth=.162
    elif t<422:
        G.nib=1.143 if t==420 else 1.112
        G.tooth=.126 if t==420 else .098
    elif t<424:
        G.nib=1.201
        G.tooth=.179
    elif t<437:
        strong=t in (426,427,430,431,434,435,436)
        G.nib=1.177 if strong else 1.132
        G.tooth=.147 if strong else .047
    elif t<454:G.nib=1.157
    else:
        G.nib=1.192
        G.tooth=.084-.036*step(458,467,t)
    G.bristle=.16 if 40<=t<76 else .067 if 126<=t<149 else .095 if t<305 else (.067 if t<401 else .092)
def _line(p,w,col,a,loop=False):
    if col is None or (np.ndim(w)==0 and w<=0) or a<=0:return
    if loop and len(p) and np.linalg.norm(p[0,:2]-p[-1,:2])>1e-4:p=join(p,p[:1])
    if len(p)<2:return
    if np.ndim(w)!=0 and len(p)<max(len(w),10):
        p=redist(p,getattr(G,'fineness',32) if len(w)>28 else 32)
    f=profile(w,p[:,:2])*G.pen
    if G.bristle and (hexcol(col)>>16)<129:
        x=p[:,0];y=p[:,1]
        flex=(.56*np.sin(x*.029+y*.044)+.27*np.sin(x*.079-y*.13)+.19*np.sin(x*.37+y*.149))
        f*=1+(G.nib-1)*np.clip((f-.48)/2.6,.28,1)+G.bristle*flex
        if G.tooth:
            f*=1+G.tooth*np.clip((3.35-f)*.54,.117,1.)
    pts=fl(np.c_[p[:,:2],f])
    lib.nib(len(pts),pts.ctypes.data,hexcol(col),a*G.alpha)
def line(p,w=.55,c=INK,a=1,loop=False):
    _line(project(p),w,c,a,loop)
def stroke(p,w=.64,c=INK,a=1):
    line(p,[.018,w*.82,w,w*.8,.012],c,a)
def stitch(p,d=19,gap=10,w=.26,c=SEPIA,a=1):
    v=project(p)
    l=np.linalg.norm(np.diff(v[:,:2],axis=0),axis=1).sum()
    if l<.1:return
    for q in np.arange(0,l,d+gap):
        _line(at(v,np.linspace(q/l,min(1,(q+d)/l),5)),[w*.6,w,w,w*.7],c,a)
def field(p,col,a=1):
    if a>0:_region(project(p),col,a,0)
def shape(p,col,w=1,c=INK,a=1):
    v=project(p)
    if col is not None and a>0:_region(v,col,a,0)
    if w is not None:_line(v,w,c,a,True)
def oval(x,y,rx,ry,col,w=0,c=INK,angle=0,a=1):
    shape(ellipse(x,y,rx,ry,angle),col,w,c,a)
def soft(x,y,rx,ry,col,a=1,sharp=2,angle=0):
    if a<=0:return
    pts=xy([0,rx,0],[0,0,ry])@Rz(angle)[:2,:2].T+(x,y)
    v=project(pts)[:,:2];v[1:]-=v[:1]
    lib.soft(*v.ravel(),hexcol(col),a*G.alpha,sharp)
def mesh(grid,k=0):
    q=np.array(project(grid),dtype='f',copy=True,order='C')
    if not np.isfinite(q).all():raise ValueError('Invalid mesh')
    lib.surface(q.shape[0],q.shape[1],q.ctypes.data,k)
@contextmanager
def solid(col,shade=None,high='fffaf6',w=1,*,ink=INK,gain=1,gloss=0,edge=.70,seam=5,shift=0,light=(-.46,-.61),bias=0,vary=.08,relax=0):
    """A group of parametric surfaces sharing a depth buffer and cel shader."""
    if shade is None:shade=col;gain=0
    if not G.primary:raise ValueError('nested depth groups')
    G.primary=False
    lib.clearZ()
    try:yield
    finally:
        if relax:lib.relax(relax)
        lib.expose(*map(hexcol,(col,shade,high,ink)),w*G.pen*(G.nib if w>.62 else .79+.21*G.nib),gain,gloss,edge,seam,shift,G.alpha,*light,bias,vary*1.43)
        G.primary=True
def loft(rings,n=50,m=65,*,smoothing=0,k=0,theta=None,deform=None):
    """X, Y, radius X, radius Z [, Z, Y tilt, Y dip]."""
    v=spline(rings,n,smoothing).T
    x,y,w,h,*p=(a[:,None] for a in v)
    z,u,d=(p+[0]*3)[:3]
    a=lin(m)*tau if theta is None else A(theta)
    sa,ca=np.sin(a),np.cos(a)
    q=xyz(x+w*sa,y+u*sa+d*ca,z+h*ca)
    if deform is not None:q=deform(q,lin(n)[:,None],a)
    mesh(q,k)
    return q
def loft_edges(L,R,depth=.8,n=72,m=51,k=0,bend=None):
    l=redist(curve(L),n);r=redist(curve(R),n)
    mid=(l+r)/2; half=(r-l)/2
    y=lin(n)[:,None]
    a=lin(m)*tau
    q=arr3(mid[:,None,:]+half[:,None,:]*np.sin(a)[None,:,None])
    q[:,:,2]+=np.cos(a)*np.linalg.norm(half[:,:2],axis=1)[:,None]*depth
    if bend is not None:q=bend(q,y,a)
    mesh(q,k)
    return q
def ball(x,y,z,rx,ry=None,rz=None,k=0,n=121,m=201,rot=None):
    if ry is None:ry=rx
    if rz is None:rz=rx
    lat=(lin(n)[:,None]-.5)*pi
    ang=lin(m)*tau
    p=xyz(np.cos(lat)*np.sin(ang)*rx,np.sin(lat)*ry,np.cos(lat)*np.cos(ang)*rz)
    if rot is not None:p=p@rot.T
    q=p+(x,y,z);mesh(q,k)
    return q
def tubing(path,radius,depth=1,m=213,cap=(True,True),tilt=0.0):
    p=arr3(curve(path))
    r=np.maximum(.001,profile(radius,p))[:,None]
    T=unit(np.gradient(p,axis=0))
    B=unit(np.cross([0,0,1],T))
    N=unit(np.cross(T,B))
    if np.any(A(tilt)):
        a=profile(tilt,p)[:,None]
        B,N=B*np.cos(a)+N*np.sin(a),N*np.cos(a)-B*np.sin(a)
    d=profile(depth,p)[:,None]
    x=lin(m)*tau
    circ=B[:,None]*np.sin(x)[None,:,None]+(N*d)[:,None]*np.cos(x)[None,:,None]
    result=p[:,None]+r[:,None]*circ
    for i,sgn,want in [(0,-1,cap[0]),(-1,1,cap[1])]:
        if not want:continue
        a=(lin(46)[1:]*pi*.5)[:,None,None]
        e=p[i]+(circ[i]*np.cos(a)+sgn*T[i]*np.sin(a))*r[i]
        result=np.concatenate((e[::-1],result) if i==0 else (result,e))
    return result
def tube(path,radius,depth=1,k=0,**kw):
    q=tubing(path,radius,depth,**kw);mesh(q,k)
    return q
def pipe(ctrl,depth=1,k=0,n=191,**kw):
    p=spline(ctrl,n)
    return tube(p[:,:-1],p[:,-1],depth,k,**kw)
def backdrop(t,w=1080):
    """Blue cyclorama: an octave cloud texture and a diffused pool of light."""
    h=round(w*16/9)
    rng=np.random.default_rng(619)
    def noise(size):
        arr=rng.normal(0,1,(round(1920/size),round(1080/size))).astype('f')
        return cv2.resize(arr,(w,h),interpolation=cv2.INTER_CUBIC)
    y=np.arange(h,dtype='f')[:,None]*1920/h;x=np.arange(w,dtype='f')*1080/w
    if t<40:
        cy=keys(t,{0:604,10:604,14:607,15:632,16:669,17:736,18:789,19:821,20:852,22:856,26:866,29:878,33:881},'c')
        bw=keys(t,{0:285,13:294,15:306,17:269,19:241,26:247,30:258})
        power=keys(t,{0:.822,11:.823,14:.848,16:.952,17:.966,19:.99,28:1.01})
    elif t<76:
        # The base of the cove rises much faster than either shoe
        # at the beginning of the swing into a top view.
        cy=keys(t,{40:1540,41:1496,42:1370,43:1274,44:1157,45:1048,46:937,47:852,48:752,49:689,50:605,51:548,52:491,53:439,54:393,55:356,56:314,57:290,58:264,60:222,64:175,70:141,75:135},'c')
        bw=keys(t,{40:326,43:324,46:331,49:338,52:392,58:421,69:426})
        power=keys(t,{40:1.09,43:1.068,47:1.07,52:1.068,56:1.04,60:.996,68:.966,73:.94})
    elif t<113:
        cy=keys(t,{76:1116,77:1223,78:1312,79:1396,80:1462,82:1538,84:1605,86:1650,88:1692,90:1729,92:1756,94:1772,96:1788,98:1794,100:1798,104:1810,109:1817})
        bw=keys(t,{76:292,80:332,85:366,93:387,108:407})
        power=keys(t,{76:.96,80:1,84:1.04,91:1,98:.97,109:.977})
    elif t<149:cy,bw,power=1470,290,.78
    elif t<185:cy,bw,power=1550,290,.49
    elif t<209:cy,bw,power=865,365,.65
    elif t<233:cy,bw,power=1550-240*step(210,226,t),250,.9
    elif t<257:cy,bw,power=1410,255,.97
    elif t<305:cy,bw,power=1610-337*step(258,274,t),246,.87
    elif t<353:cy,bw,power=1172+560*step(305,328,t),275,.87
    elif t<401:cy,bw,power=1730,240,.69
    elif t<437:cy,bw,power=1270+423*step(401,412,t),258,.81
    else:cy,bw,power=1910-705*step(437,465,t),290,.72
    n0=noise(127);n1=noise(48);n2=noise(21);n3=noise(9);n4=noise(3.8)
    # Pigment grain in the distant studio is less sharp than on the figure.
    cloud=(n0*1.9+n1*1.35+n2*1.43+n3*.98+n4*.73)
    if t<76:
        # Fractional vertical parallax in the soft light, with a
        # separate pool from the lower reflector on the floor.
        dy=cy-(604 if t<40 else 1540)
        cloud=cv2.warpAffine(cloud,np.array([[1.,0.,0.],[0.,1.,dy*.53*h/1920]],np.float32),(w,h),borderMode=cv2.BORDER_REFLECT)
        rise=y-cy+3.2*cloud+np.sin(x*.008+dy*.0018)*9.
        if t<40:
            b=step(13,18,t)
            amb=[46.98-2.07*b,61.45-1.34*b,77.59-1.61*b]
            shoulder=205+step(17,27,t)*25
            earth=(y-cy-15)/(372+45*b)
            cool=[8.25-2*b,8.8-2*b,9.27-2*b]
        else:
            amb=[44.31,60.42,76.51]
            shoulder=keys(t,{40:201,43:204,46:220,48:230,50:257,54:299,60:333,64:367,72:381})
            earth=(y-cy+49)/(440+step(48,63,t)*210)
            cool=[4.95,6.05,6.22]
        shoulder=np.where(rise<0,bw,shoulder).astype('f')
        haze=power*(.74*np.exp(-(rise/shoulder)**2)+.26*np.exp(-((rise+21)/(shoulder*1.45))**2))
        grain=(.47+.72*haze)*cloud-.78*((x-530)/710)**2
        ground=np.clip(earth,0,1)
        ground=ground*ground*(3.-2.*ground)
        sky=np.array(amb,np.float32)+grain[...,None]+haze[...,None]*np.array([28.34,31.44,33.75],np.float32)
        sky-=ground[...,None]*np.array(cool,np.float32)
        return np.clip(sky,0,255).astype('uint8')
    if t>=437:
        # The high key of the last scene becomes visible as the camera
        # follows the dancer's turn and the hem of the coat comes down.
        from .timing import crane
        dx,dy,s=crane(t)
        r=step(445,469,t)
        settling=step(453,460,t)
        cy=1206.*s+dy+16.*r+42.83*settling
        cloud=cv2.warpAffine(cloud,np.array([[1.,0.,0.],[0.,1.,dy*.625*h/1920.]],np.float32),(w,h),borderMode=cv2.BORDER_REFLECT)
        rise=y-cy+3.21*cloud+12.*np.sin(x*.009-1.57)
        broad=np.where(rise<0,363.+22.*r-36.0*settling,207.+18.*r+2.*settling).astype('f')
        pool=(.81*np.exp(-(rise/broad)**2)+.19*np.exp(-((rise+64.)/(broad*1.57))**2))
        v=np.clip((rise-29.)/435.,0.,1.)
        earth=v*v*(3.-2.*v)
        grain=cloud*(.459+.527*pool)-.764*((x-510.)/624.)**2
        sky=np.array([45.67,61.089,77.13],'f')+grain[...,None]+pool[...,None]*np.array([24.4-1.72*r,27.03-2.21*r,29.2-2.28*r],'f')
        sky-=earth[...,None]*np.array([3.91,5.61,4.46],'f')
        if settling:
            sky+=settling*((.3+earth*1.125-pool*.073)[...,None]*np.array([.916,.303,.482],'f')-
                           ((1.-earth)*(1.-pool*.71))[...,None]*np.array([.962,1.069,1.363],'f'))
            spread=np.exp(-((rise+383.)/171.)**2)
            sky+=settling*spread[...,None]*(x[...,None]/1080.-.566)*np.array([4.661,4.09,5.637],'f')
            shade=np.exp(-((rise+197.)/104.)**2)
            sky-=settling*shade[...,None]*np.array([2.14,2.4,2.63],'f')
            upper=np.exp(-((rise+515.)/322.)**2)*(.94-.724*x/1080)
            sky+=settling*upper[...,None]*np.array([3.74,3.75,4.41],'f')
            sky-=settling*r*earth[...,None]*np.array([1.11,1.21,1.397],'f')*(.164+x[...,None]/1335.)
        return np.clip(sky,0,255).astype('uint8')
    if 401<=t<437:
        # The dolly pulls out to the portrait focal length. Two
        # overlapping soft lights retain a low ambient level overhead.
        horizon=keys(t,{401:1440,402:1601,403:1692,404:1760,405:1817,
            406:1862,407:1895,408:1911,410:1931,413:1928,415:1880,
            417:1772,419:1697,421:1644,423:1622,425:1610,434:1601},'c')
        drift=horizon-1440.
        cloud=cv2.warpAffine(cloud,np.array([[1.,0.,0.],[0.,1.,drift*.51*h/1920]],np.float32),(w,h),borderMode=cv2.BORDER_REFLECT)
        d=(y-horizon+cloud*2.35+6.2*np.cos(x*.01))
        v=.79*np.exp(-(d/214.)**2)+.21*np.exp(-((d+108.)/375.)**2)
        dust=cloud*(.445+.38*v)-.419*((x-495)/547.)**2
        sky=np.array([45.66,61.6,77.48],np.float32)+dust[...,None]+v[...,None]*np.array([15.45,15.74,17.46],np.float32)
        return np.clip(sky,0,255).astype('uint8')
    if 353<=t<401:
        # Backdrop seen through the two triangular openings below the ears.
        # The camera moves forward. The light gradually drops below the chin.
        approach=step(352,358,t)
        dist=(y-1771.+51.*(1.-approach)-8.*np.sin(x*.009)+cloud*3.6)
        rim=(.73*np.exp(-(dist/(218.+23.*approach))**2)+.27*np.exp(-((dist+25.)/371.)**2))
        dust=cloud*(.502+.335*rim)-.62*((x-537)/557.)**2
        base=np.array([46.32,61.53,78.76],np.float32)
        sky=base+dust[...,None]+rim[...,None]*np.array([16.99,18.39,18.18],np.float32)
        return np.clip(sky,0,255).astype('uint8')
    if 305<=t<353:
        # The tilt carries the horizon down and out of frame. There is
        # still a bright rim at the bottom of the frame on the long hold.
        crest=keys(t,{305:862,306:1112,307:1236,308:1345,309:1419,310:1486,311:1538,312:1581,313:1614,314:1647,315:1672,316:1697,318:1745,320:1780,322:1817,324:1844,326:1864,328:1884,330:1894,334:1906,340:1911,349:1918})
        k=step(306,323,t)
        cove=(y-crest+12.*np.sin(x*.0052+2.8)+cloud*3.5)
        width=np.where(cove<0,395.+19.*k,276.+38.*k)
        h=(.745*np.exp(-(cove/width)**2)+.255*np.exp(-((cove+12)/(width*1.51))**2)).astype('f')
        dust=cloud*(.482+.544*h)-.99*((x-538)/575.)**2
        base=np.array([45.95,60.86+.48*k,77.17+.52*k],np.float32)
        sky=base+dust[...,None]+h[...,None]*np.array([24.98,27.32,27.36],np.float32)
        return np.clip(sky,0,255).astype('uint8')
    if 257<=t<305:
        # A long pull-out exposes the back edge of the light. The
        # grazing light drops off twice as quickly on the floor.
        crest=keys(t,{257:1590,259:1588,260:1557,262:1508,264:1459,266:1419,268:1375,270:1341,272:1306,274:1282,276:1263,278:1256,280:1243,284:1232,288:1223,294:1216,300:1213})
        a=step(260,277,t)
        above=472.-86.*a
        below=293.-51.*a
        y0=y-crest+cloud*3.06+16.*np.sin(x*.0083+1.44)+8*np.cos(x*.0046)
        width=np.where(y0<0,above,below).astype('f')
        floor=np.clip((y0-20.)/449.,0.,1.)
        floor*=floor*(3.-2.*floor)
        h=(.766*np.exp(-(y0/width)**2)+.234*np.exp(-((y0+31.)/(width*1.49))**2))
        grain=(.43+.53*h)*cloud-1.4*((x-529)/657.)**2
        base=np.array([45.71,60.9,76.95],np.float32)
        sky=base+grain[...,None]+h[...,None]*np.array([24.36,26.77,28.96],np.float32)
        sky-=floor[...,None]*np.array([5.15,7.52,7.54],np.float32)
        return np.clip(sky,0,255).astype('uint8')
    if 233<=t<257:
        # Accelerating pan sends the light pool behind the sleeve
        # on separate frames, even while the outer folds are still.
        height=keys(t,{233:1662,234:1695,235:1754,236:1810,237:1863,238:1934,239:2013,240:2089,241:2156,242:2215,243:2284,244:2360,245:2454,247:2596,252:2740})
        rise=y-height+cloud*2.9+11*np.sin(x*.0084)
        bw=np.where(rise<0,347.,361.).astype('f')
        h=np.exp(-(rise/bw)**2)
        base=np.array([45.28,60.95,77.03],np.float32)
        pan=step(235,243,t)
        a=pan*(np.clip((y-950)*.00195,-.77,1.58))
        sky=base+((.432+.483*h)*cloud+a-1.11*((x-543)/638)**2)[...,None]
        sky+=h[...,None]*np.array([22.7,25.5,26.7],np.float32)
        return np.clip(sky,0,255).astype('uint8')
    if 209<=t<233:
        # The floor leaves the gate as the lens closes in on the arm.
        height=keys(t,{209:1670,211:1714,213:1776,215:1876,216:1930,217:2024,218:2116,219:2234,220:2320,221:2472,223:2780})
        softness=keys(t,{209:297,212:302,215:360,217:407,220:478})
        m=step(210,223,t)
        base=np.array([45.4-m*.68,60.99-m*.65,76.9-.4*m],np.float32)
        rise=y-height+2.8*cloud+np.sin(x*.009)*12.
        h=np.exp(-((rise+18)/softness)**2)
        sky=base+((.413+.487*h)*cloud-1.038*((x-522)/636)**2)[...,None]
        sky+=h[...,None]*np.array([20.9,23.85,25.82],np.float32)
        return np.clip(sky,0,255).astype('uint8')
    if 185<=t<209:
        amb=keys(t,{185:(47.9,63.7,80.8),188:(47.21,63.48,80.5),190:(47.7,63.,79.24),192:(46.77,61.88,78.3),194:(45.9,61.28,78.83),205:(45.81,61.32,78.6)}).astype('f')
        cy,bw,amp=keys(t,{185:(1087,433,.92),186:(1098,435,1.),188:(1255,391,1.12),190:(1381,346,1.09),192:(1328,461,1.04),194:(1277,320,.94),196:(1455,279,.83),205:(1530,275,.83)})
        haze=amp*np.exp(-((y-cy+1.7*cloud)/bw)**2)
        grain=(.48+.33*haze)*cloud-.78*((x-496)/695)**2
        sky=amb+grain[...,None]+haze[...,None]*np.array([25.,26.,27.8],np.float32)
        return np.clip(sky,0,255).astype('uint8')
    if 122<=t<126 or 149<=t<185:
        amb=np.array([45.55,60.78,76.23],np.float32)
        haze=1.87*np.exp(-((y-702)/304)**2)
        if t>=149:
            amb=np.array([44.78,60.75,76.42],np.float32)
            haze=1.95*np.exp(-((y-1012)/250)**2)
        sky=amb+(cloud*.446+haze-.72*((x-511)/666)**2)[...,None]
        return np.clip(sky,0,255).astype('uint8')
    if 126<=t<149:
        # Low reflector exposed beyond the outflung mantle.
        rise=y+cloud*1.94-(1388.+39*step(128,126,t))
        z=np.clip((y-61)/904,0,1)
        base=np.array([44.84,59.71,75.91],np.float32)
        beam=np.exp(-(rise/np.where(rise<0,336.1,281.6).astype('f'))**2)
        sky=base+(z*(2.-z))[...,None]*np.array([2.98,3.55,4.06],np.float32)
        sky=sky+beam[...,None]*np.array([22.,26.11,28.22],np.float32)
        sky+=((.412+.65*beam)*cloud-.63*((x-512)/640)**2)[...,None]
        return np.clip(sky,0,255).astype('uint8')
    if 113<=t<122:
        pan=step(113,121,t)
        amb=np.array([47.94-2.43*pan,62.47-1.96*pan,79.8-2.87*pan],np.float32)
        haze=np.maximum(0.,y-211)*.006*(1.-pan)
        sky=amb+(cloud*.56+haze-.93*((x-530)/605)**2)[...,None]
        return np.clip(sky,0,255).astype('uint8')
    if 76<=t<113:
        # Follow the light cove through the pan. Soft-wall light above
        # the horizon, short pool of reflected light below the horizon.
        rise=y-cy+3.*cloud+np.sin(x*.0072+t*.039)*13
        shoulder=np.where(rise<0,bw,247+step(78,95,t)*23)
        haze=power*(.79*np.exp(-(rise/shoulder)**2)+.21*np.exp(-((rise+38)/(shoulder*1.31))**2))
        base=np.array([45.85,60.78,76.82],np.float32)
        grain=(.47+.68*haze)*cloud
        dust=grain-2.2*((x-531)/685)**2
        ground=np.clip((y-cy-40)/458,0,1)
        ground=ground*ground*(3.-2.*ground)
        sky=base+dust[...,None]+haze[...,None]*np.array([28.3,31.,33.5],np.float32)
        sky-=ground[...,None]*np.array([5.5,6.1,6.8],np.float32)
        return np.clip(sky,0,255).astype('uint8')
    haze=power*np.exp(-((y-cy+cloud*1.93)/bw)**2)
    ground=np.clip((y-cy+90)/522,0,1)
    color=(cloud*(.67+haze*.45)-((x-540)/820)**2*4.55)+.82*np.sin(y*.005)
    base=np.array((46.4,60,79.7),np.float32)
    out=base+color[...,None]+haze[...,None]*np.array([20,22,26],np.float32)-ground[...,None]*np.array([3.6,4.,4.6],np.float32)
    return np.clip(out,0,255).astype('uint8')
def finish(t,blur=.74,texture=1):
    img=G.img
    if G.ss>1:img=cv2.resize(img,(G.w,G.h),interpolation=cv2.INTER_AREA)
    if t==305:
        # The first close frame is warmer than the exposed holds.
        strength=np.clip((img[:,:,0].astype('f')-127.)/121.,0.,1.)**2
        img=np.clip(img.astype('f')+strength[...,None]*np.array([-1.06,1.46,-5.05],'f')+.5,0,255).astype('uint8')
    if 364<=t<=385:
        # Light scattered in the lens by the moving softbox. Derived
        # solely from the just-rendered scene radiance, before grain.
        v=cv2.resize(img,(270,480),interpolation=cv2.INTER_AREA)
        hot=np.clip((v.min(axis=2).astype('f')-245)/9,0,1)
        bloom=.37*cv2.GaussianBlur(hot,(0,0),2.14)+.53*cv2.GaussianBlur(hot,(0,0),6.7)
        bloom+=.47*cv2.GaussianBlur(hot,(0,0),14.5)
        hit=cv2.resize(bloom,(G.w,G.h),interpolation=cv2.INTER_LINEAR)
        lum=img.min(axis=2).astype('f')
        gain=np.interp(lum,[0,192,221,239,245,251,255],[1.,.74,.568,.527,.46,.15,.01])
        if t==378:
            y,x=np.ogrid[:G.h,:G.w]
            gain+=2.42*np.exp(-((x-G.w*.5)/(.147*G.w))**4-((y-.66*G.h)/(.033*G.h))**2)
        img=cv2.add(img,np.asarray(hit[...,None]*gain[...,None]*[13.,13.,13.]+.5,dtype='uint8'))
    if texture>0:
        rng=np.random.default_rng(241)
        def noise(res):
            a=rng.normal(0.,1.,(max(1,round(1920/res)),max(1,round(1080/res)))).astype('f')
            return cv2.resize(a,(G.w,G.h),interpolation=cv2.INTER_CUBIC)
        g=(1.42*noise(15)+1.42*noise(7)+.81*noise(3)+.65*noise(1))*texture
        if 40<=t<76:g*=.635
        if 76<=t<113:g*=.48
        if 113<=t<122:g*=.536
        if 122<=t<149:
            g*=.47
            if t>=126:
                red=img[:,:,0].astype('f')
                w=np.clip(1.-np.abs(red-140.)/57,0,1)
                w*=np.interp(red-img[:,:,2].astype('f'),[-80,-34,5,31,69],[.571,.74,.86,.13,.082]).astype('f')
                g+=w*(noise(11)*1.41+noise(6.45)*1.816+noise(3.43)*1.584)
        if 149<=t<185:g*=.62
        if 185<=t<209:g*=.538
        if 209<=t<233:g*=.468
        if 401<=t<437:g*=.368 if t<408 else .58
        if t>=437:g*=.625
        if 353<=t<401:
            red=img[:,:,0].astype('f')
            # Paper takes the blue and sienna washes differently.
            g*=.619+.255*np.exp(-((red-236.)/6.1)**2)
            if t>=360:
                pigment=np.interp(red,[0,55,78,100,121,154,195,226,234,255],[0,.14,.83,1.,1.,.18,.12,.54,.27,0.]).astype('f')
                g+=pigment*(1.61*noise(7.5)+1.43*noise(4.1)+1.06*noise(1.81))
        if 305<=t<353:g*=.644-.124*step(305,313,t)
        if 257<=t<305:g*=.648-.082*step(257,279,t)
        if 233<=t<257:g*=.87-.265*step(237,243,t)
        if t<40:g*=.54 if t>=10 else .70
        # A fixed contour tooth. Amplitude in final 1080-wide pixels.
        # Inactive for small previews to keep the fine strokes legible.
        if G.w>=800:
            amount=.375 if 40<=t<76 else .16 if t<113 else .25 if t<305 else (.18 if t<401 else .234)
            if 126<=t<149:amount=.129
            if 353<=t<401:amount=.124+(.152 if 358<=t<=369 else 0.)
            dx=amount*(noise(10)+.39*noise(3))*(G.w/1080)
            dy=amount*(noise(11)+.38*noise(3.2))*(G.w/1080)
            dx+=np.arange(G.w,dtype='f')[None,:]
            dy+=np.arange(G.h,dtype='f')[:,None]
            img=cv2.remap(img,dx,dy,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
        sel=img[:,:,0].astype('f')
        g*=np.interp(sel,[0,55,120,200,245,255],[.15,.38,1.37,1.34,.62,.23]).astype('f')
        img=np.clip(img.astype('f')+g[:,:,None]+.5,0,255).astype('uint8')
    if 149<=t<185:blur=.686-.051*step(162,174,t)
    if 185<=t<209:blur=.856
    if 233<=t<257:blur=.884+.13*step(233,236,t)-.14*step(242,252,t)
    if 209<=t<233:blur=.929+.11*step(209,216,t)
    if 257<=t<305:blur=.837-.125*step(257,279,t)
    if 305<=t<353:blur=.929-.043*step(322,336,t)
    if 353<=t<=400:blur=.884-.145*step(353,361,t)+(.154 if 358<=t<=369 else 0.)
    if 113<=t<122:blur=.752+.019*step(113,116,t)-.014*step(116,121,t)
    if 122<=t<149:blur=.726-.037*step(125,134,t)-.026*step(135,147,t)
    if 126<=t<149:blur-=.045+.015*step(128,136,t)-.014*step(136,146,t)
    if 76<=t<113:blur=.853 if t<=87 else .867
    if t>=437:blur=.795-.089*step(448,480,t)
    if t in (452,453):blur=.628 if t==452 else .652
    if t>=454:blur=.601-.031*step(458,477,t)
    if 447<=t<452:blur={447:.591,448:.553,449:.585,450:.579,451:.548}[t]
    if 401<=t<437:blur=.871+.093*step(407,414,t)-.12*step(418,432,t)
    if 401<=t<408:blur-=.159
    if 408<=t<410:blur-=.129 if t==408 else .103
    if 410<=t<412:blur-=.174 if t==410 else .188
    if 412<=t<414:blur-=.134
    if 414<=t<416:blur-=.166 if t==414 else .182
    if 416<=t<418:blur-=.126 if t==416 else .17
    if 418<=t<420:blur-=.132
    if 420<=t<422:blur-=.106 if t==420 else .044
    if 422<=t<437:
        blur-=.167 if t<424 else (.073 if t in (426,427,430,431) else (.044 if t>=434 else .035))
    if 0<=t<12:blur=.89
    if 12<=t<26:blur=1.04
    if 26<=t<40:blur=.906
    if 40<=t<76:blur=1.036 if t<=58 else .931
    if blur*G.w/1080>.22:img=cv2.GaussianBlur(img,(0,0),blur*G.w/1080)
    return img

@contextmanager
def world():
    # useful for attaching an articulated limb to a local opening
    stack=G.stack
    G.stack=[]
    try:yield
    finally:G.stack=stack
def section(profiles,n=100,m=73,front=None,deform=None):
    """Cross sections (y,left,right[,depthRatio,z]). Return XYZ grid and
    the two silhouette generators. Positive front tilt is toward the camera."""
    stations=spline(profiles,n,ten=.03)
    y,L,R=stations[:,:3].T
    rad=(R-L)*.5
    depth=rad*(stations[:,3] if stations.shape[1]>3 else 1.)
    z=stations[:,4] if stations.shape[1]>4 else np.zeros(n)
    a=lin(m)*tau-pi/2
    q=xyz((R+L)[:,None]*.5+rad[:,None]*np.sin(a),
          y[:,None]+(0. if front is None else profile(front,stations[:,:3])[:,None]*np.cos(a)),
          z[:,None]+depth[:,None]*np.cos(a))
    if deform is not None:q=deform(q,lin(n)[:,None],a)
    return q,q[:,0],q[:,(m-1)//2]
def skin(p,col=SKIN,shade=PINK,w=1,gain=.19,**kw):
    with solid(col,shade,w=w,gain=gain,bias=-.24,edge=.2,**kw):
        mesh(p)

@contextmanager
def on_surface():
    # Silhouette of the last generated mesh. No bitmap enters this pipeline.
    lib.surfaceStencil()
    try:yield
    finally:lib.unclip()

@contextmanager
def defocus(sigma,gate=(0,0,1080,1920)):
    """Defocus just a procedurally lit group, using the difference in
    radiance before and after drawing. The background retains sharp edges.
    gate bounds this computation and is in camera coordinates."""
    x0,y0,x1,y1=gate
    q=G.w*G.ss/1080
    h,w=G.img.shape[:2]
    canvas=G.img[max(0,int(y0*q)):min(h,ceil(y1*q)),max(0,int(x0*q)):min(w,ceil(x1*q))]
    if canvas.size==0 or sigma*q<.35:
        yield
        return
    under=canvas.copy()
    try:yield
    finally:
        # Reduce when the aperture is wider than the supersampling kernel.
        rad=sigma*q
        r=min(max(1,int(rad*.69)),5)
        target=(max(1,canvas.shape[1]//r),max(1,canvas.shape[0]//r))
        delta=canvas.astype('f')-under.astype('f')
        if r>1:delta=cv2.resize(delta,target,interpolation=cv2.INTER_AREA)
        delta=cv2.GaussianBlur(delta,(0,0),rad/r)
        if r>1:delta=cv2.resize(delta,(canvas.shape[1],canvas.shape[0]),interpolation=cv2.INTER_LINEAR)
        canvas[:]=np.clip(under.astype('f')+delta+.5,0,255).astype('uint8')

def diffuse(x,y,rx,ry,r,a=1,angle=0):
    """Local optical softness, concentrated on a plane through a fold
    or a fast moving jet. Acts on our radiance before film grain."""
    q=G.w*G.ss/1080
    ang=angle*pi/180
    co,si=cos(ang),sin(ang)
    w=abs(rx*co)+abs(ry*si)
    h=abs(rx*si)+abs(ry*co)
    x0,y0=max(0,int((x-w)*q)),max(0,int((y-h)*q))
    x1,y1=min(G.img.shape[1],ceil((x+w)*q)),min(G.img.shape[0],ceil((y+h)*q))
    if x1<=x0 or y1<=y0 or r*q<.3:return
    camera=G.img[y0:y1,x0:x1]
    dx=(np.arange(x0,x1,dtype='f')+.5)/q-x
    dy=(np.arange(y0,y1,dtype='f')[:,None]+.5)/q-y
    dist=((co*dx+si*dy)/rx)**2+((co*dy-si*dx)/ry)**2
    f=np.clip((1-dist)*1.63,0.,1.)
    f=(f*f*(3.-2.*f)*a)[...,None]
    size=min(5,max(1,int(r*q*.48)))
    soft=cv2.resize(camera,(max(1,(x1-x0)//size),max(1,(y1-y0)//size)),interpolation=cv2.INTER_AREA) if size>1 else camera
    soft=cv2.GaussianBlur(soft,(0,0),r*q/size)
    if size>1:soft=cv2.resize(soft,(x1-x0,y1-y0),interpolation=cv2.INTER_LINEAR)
    camera[:]=(camera*(1.-f)+soft*f+.5).astype('uint8')

@contextmanager
def feather(dry,full,bounds=(0,0,1080,1920)):
    """Overlap two coats of paint with a controlled pressure ramp
    in local coordinates. 'dry' is the end where the pigment lifts.
    The direction and bounds are projected along with the surface."""
    a,b=project([dry,full])[:,:2]
    x,y,u,v=bounds
    corners=project([[x,y],[u,y],[u,v],[x,v]])[:,:2]
    factor=G.w/1080*G.ss
    x0,y0=np.maximum(0,np.min(corners,0)*factor-2).astype(int)
    h,w=G.img.shape[:2]
    x1,y1=np.minimum([w,h],np.max(corners,0)*factor+2).astype(int)
    g=G.img[y0:y1,x0:x1]
    if g.size==0:
        yield
        return
    before=g.copy()
    try:yield
    finally:
        axis=(b-a)/max(1.0,float((b-a)@(b-a)))
        x=((np.arange(x0,x1,dtype='f')+.5)/factor-a[0])*axis[0]
        y=((np.arange(y0,y1,dtype='f')+.5)/factor-a[1])*axis[1]
        u=np.clip(x[None,:]+y[:,None],0,1).astype('f')
        u=(u*u*(3.-2.*u))[...,None]
        g[:]=np.asarray(before+(g.astype('f')-before)*u+.5,dtype='uint8')
