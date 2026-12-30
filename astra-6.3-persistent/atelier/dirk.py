"""A weight of leather falls, pushing brass up through the same belt loop.
The guard comes out from the ends first. The ring pommel opens last."""
from .paint import *
from .satchel import hide,HIDE,roll_corner
from .minted import shine,pearl
from .curds import ivory
from .lacquer import runstitch

BRASS='f7d17b'
SUN='fffde8'
BROWN='995e4d'
DUSK='b57b30'
YELLOW='f8da95'
PEAK='fcf2ab'
COPPER='ae705a'
TUBE='ba7c67'

def scab(*args,**kwargs):
    return hide(*args,proj=False,**{**dict(haze=3.03,sp=.098,base=TUBE,dim='96594b',w=.91,col=.52),**kwargs})

def gold(a,b,jets=(),shade=(),marks=(),high=(),specs=(),w=.909,g=.37,wet=.215,hue=BRASS,sh='c39241',fog=2.48):
    p=ivory(a,b,jets,shade,marks,high,col=hue,sh=sh,gain=g,gloss=wet,k=w,haze=fog,soften=5.48)
    for i in specs:shine(*i)
    return p

def blade(t):
    if t<=134:
        from .scabbard import nascent
        nascent(t)
    elif t==135:
        from .sprue import upwelling
        upwelling()
    elif t<=137:
        from .reeve import flow
        flow(t)
    elif t<=139:
        from .inlay import pulse
        pulse(t)
    else:finished(t)

def finished(t):
    j=min(4,t-140) if t<=142 else min(4,(t-142)//2+2)
    from .cutlass import ferrule as cast,under
    if j<=2:
        with X([0,-1,-3][j],[0,0,4][j]):
            field('929 1079 Q935 1074 949 1073 L958 1082 Q945 1091 935 1095 L930 1095Z','f7f3ee',.943)
            line('920 1076 Q928 1073 929 1082 L930 1097',[.173,.657,.839,.967,.981,.947,.938,.873,.629],'1d1315')
            stroke('929 1094 L936 1096',.684,'1a0f13')
            flick('925 1078 Q931 1093 958 1073',3.21,'c8c1b6',.886)
            stroke('927 1077 L935 1087',.661,'261216')
            stroke('933 1086 L958 1077',.61)
            stroke('930 1098 L948 1090',.651)
            if j==1:
                stroke('940 1059 L950 1072',.397,'5b5257')
                stroke('935 1087 L941 1080',.741,'300f0d')
            diffuse(940,1088,23,15,1.231,.833,angle=-26)
    cast(j)
    under(j)
    from .gavel import burst,chase,crossframe,grip,pommel
    with X(*crossframe(t)), pen(3.34):chase(j)
    with pen(3.558):grip(j)
    with pen(3.707):pommel(t)
    burst(j)

def cover(path,daub=(),marks=(),lit=(),edge=.878,c='d7937a',sh='995948',shine=.387):
    p=roll_corner(path,4.9)
    field(p,c)
    with clip(p):
        lo,hi=p.min(0),p.max(0)
        z=(lo+hi)*.5
        with solid(c,sh,w=0,edge=0,gain=shine,bias=-.35,light=(-.59,-.5)):
            ball(*z,0,*(hi-lo)*.59,71,n=57,m=127)
        for f in daub:field(f,sh,.61)
        for f in marks:stroke(f,.553)
        for f in lit:flick(f,5.9,'ffd4bd',.886)
    line(p,edge,loop=True)
