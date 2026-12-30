"""usage: Blender -b --factory-startup --python src/render.py -- [f0-f1|f,f,f|all|s<k>] """
import sys,os,time,traceback; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *; from common import _fit; from timing import *
import importlib; from haze import set_haze
SH={}
for m in ('shots_a','shots_b','shots_c','shots_d'):
    try: mod=importlib.import_module(m)
    except ModuleNotFoundError as e:
        if m in str(e): continue
        raise
    for k in range(1,14):
        if hasattr(mod,f'shot{k}'): SH[k]=getattr(mod,f'shot{k}')
OUT=os.environ.get('OUTD') or os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','out')
# depth of the ink per shot: (threshold, power)
INK={9:(.22,1.),10:(.22,.9),11:(.22,.7),12:(.22,.6),13:(.22,1.)}
if os.environ.get('INKP'): _q=tuple(float(v) for v in os.environ['INKP'].split(',')); INK={k:_q for k in range(1,14)}
def shot_of(f): return max(i for i,c in enumerate(CUTS) if c<=f)+1
def main(a):
    if a=='all': fs=range(497)
    elif a.startswith('s'): k=int(a[1:]); e=CUTS+[497]; fs=range(e[k-1],e[k])
    elif '-' in a: x,y=a.split('-'); fs=range(int(x),int(y)+1)
    else: fs=[int(x) for x in a.split(',')]
    R=Renderer(); cache={}; t0=time.time()
    full=len(fs)>30
    for f in fs:
        h=hold(f); k=shot_of(f); fn=SH[k]; R.ink=INK.get(k,(.133,0.))
        if k==12 and PAN.get(f,(0,0))[1]<-6: h=f          # fast glide: the drawing is rebuilt with a longer lower edge
        try:
            if cache.get('h')!=h:
                CAP.update(mode='rec',args=None); G,cam,par,kw=fn(h); par=set_haze(par,h); a=CAP['args']; CAP['mode']=None; cache=dict(h=h,G=G,cam=cam,par=par,kw=kw,a=a,key=None)
            c=cache; key=h
            if k in CAM_ONES and f!=h:      # same drawing, camera glides on
                b=framing(fn,f); key=f; cam=_fit(*c['a'][:4],*b[4:7],c['a'][7])
            else: cam=c['cam']
            if c['key']!=key: c['img']=R.render(c['G'],cam,c['par'],**c['kw']); c['key']=key
        except Exception: traceback.print_exc(); print('FAILED',f); continue
        save_png(f'{OUT}/r_{f:04d}.png',c['img'])
    print(f'{len(fs)} frames {time.time()-t0:.1f}s')
main(sys.argv[sys.argv.index('--')+1])
