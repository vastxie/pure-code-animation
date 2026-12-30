"""Bell cuff rolling towards camera and a fist materialising through
the aperture. The cuff, the wrist and the fingers have separate timing."""
from .paint import *
from .curds import ivory
from .muslin import fabric,slash
from .plume import reflex

DEEP='0b0b15'
PLAIN='b6bfcd'
MOON='979ea8'
RIM='dce4ed'
SNOW='fafbff'
MAUVE='271616'
ACL='fbe7da'
DEP='edc2b3'

def shell(a,b,shadows=(),marks=(),*,col=PLAIN,shade=MOON,w=.945,jets=(),gain=.109,haze=1.582,lights=()):
    return ivory(a,b,jets,shadows,marks,lights,col=col,sh=shade,k=w,
                 depth=.79,gain=gain,gloss=.036,soften=5.81,haze=haze,ink=DEEP)
def turnback(a,b,shadows=(),marks=(),*,w=.954,jets=(),col=MOON,haze=2.153):
    return shell(a,b,shadows,marks,col=col,shade='7f848e',w=w,jets=jets,gain=.287,haze=haze)
def piping(path,start,end,h=4.48,al=.875,dist=5.63):
    p=redist(curve(path),1001)
    i=np.argmin(((p-start)**2).sum(1))
    j=np.argmin(((p-end)**2).sum(1))
    if i>j:i,j=j,i
    if j-i<5:return
    q=offset(p[i:j+1],dist)
    flick(q,h*1.85,'a6aeba',.465*al)
    flick(q,h,'e0e7ef',al,curveprofile=(.047,.7,.9,1,1,1,.96,.76,.065))

def lining(a,b,grooves=(),marks=(),rims=(),*,w=.89,col='80868e',shade='676e79',gain=.30):
    # Directed sheen at the rim winds into narrow light patches
    # where the folds go over centre. Occlusion is greatest inside.
    p=ivory(a,b,(),grooves,marks,(),col=col,sh=shade,k=w,depth=.38,gain=gain,
            gloss=.021,soften=10.2,haze=4.79,ink=DEEP)
    with clip(p):
        for rim in rims:
            if isinstance(rim,(str,np.ndarray)):rim=(rim,9,.908)
            if len(rim)==2:rim=(*rim,.913)
            q,h,c=rim
            flick(q,h*1.97,'a9b1bb',.63*c)
            flick(q,h,RIM,c,curveprofile=(.09,.79,1,.95,.86,.61,.08))
    # Keep the razor-thin outer lip of the fold facing the viewer.
    if isinstance(w,tuple):
        if w[0] is not None:line(a,w[0],DEEP)
        if w[1] is not None:line(b,w[1],DEEP)
    elif w:line(p,w,DEEP,loop=True)
    return p
def crescent(a,b,shadow=(),marks=(),*,base='c5ccd6',w=.765):
    return shell(a,b,shadow,marks,col=base,shade='939aa5',w=w,gain=.337,haze=2.69)
def enamel(a,b,pads=(),shadow=(),marks=(),glints=(),*,w=.94,col=ACL,shade=DEP,gain=.412,gloss=.263,haze=5.03,d=.84):
    return ivory(a,b,pads,shadow,marks,glints,col=col,sh=shade,k=w,depth=d,gain=gain,gloss=gloss,soften=9.2,haze=haze,ink='190f14')
def eighth(t):
    with pen(3.896 if t<242 else 3.811):
        if t<=237:
            from .basin import initial
            initial(t)
        elif t<240:
            from .billow import headon
            headon(t)
        elif t<246:
            from .peal import fold
            fold((t-240)//2)
            if t<242:
                from .flexion import clenched
                clenched()
            elif t<244:
                from .flexion import softening
                softening()
            else:
                from .tips import exposed,palm,uncurl,point
                exposed()
                palm()
                uncurl()
                point()
        else:
            from .swell import outstretched
            outstretched(min(4,(t-246)//2))
