"""usage: Blender -b --factory-startup --python src/render.py -- [f0-f1|f,f,f|all|s<k>] """
import sys,os,time,traceback; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *; from common import _fit; from timing import *
import importlib; from haze import set_haze; from grade import set_grade; from touch import touch; from press import press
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
INK={1:(.22,.4),2:(.22,.9),3:(.22,.7),4:(.22,.7),5:(.22,.4),6:(.22,.4),7:(.22,.7),8:(.22,.8),9:(.22,1.7),10:(.22,1.5),11:(.22,1.2),12:(.22,1.5),13:(.22,1.7)}
if os.environ.get('INKP'): _q=tuple(float(v) for v in os.environ['INKP'].split(',')); INK={k:_q for k in range(1,14)}
def shot_of(f): return max(i for i,c in enumerate(CUTS) if c<=f)+1
def dump_strokes(R,G,cam,h):
    """analysis: every ink line of a still in px of the 1080 frame: number, nominal width, present width profile, colour, opacity, own profile?, path, side of the backdrop"""
    import json; from press import path; o=[]; k=-1; g=np.array(R.g1.read(),np.float32).reshape(3840,2160,4)[::-1,:,1]<.5; at=lambda X:g[(X[:,1]*2).astype(int).clip(0,3839),(X[:,0]*2).astype(int).clip(0,2159)]
    for it in G.O:
        if it[0]!='s': continue
        k+=1
        if it[7] or it[8] is not None: continue
        P=path(cam,it[1]); n=len(P); t=np.linspace(0,1,n); u=np.ones(n)
        if it[9] is not None: u=np.asarray(it[9],float)*u
        else:
            for x,y in ((t,it[5][0]),(1-t,it[5][1])): u=u*(np.clip(x/y,0,1)**.7 if y>0 else 1.)
        d=np.gradient(P,axis=0); d/=np.maximum(np.linalg.norm(d,axis=1,keepdims=True),1e-6); N=np.c_[-d[:,1],d[:,0]]*5; s=at(P+N)!=at(P-N); c=np.asarray(it[3],float); c=c if c.ndim==1 else c.mean(0)
        o.append((k,float(it[2]),np.round(u,3).tolist(),[round(float(v),3) for v in c],float(np.mean(it[4])),it[9] is not None and k not in getattr(G,'pressed',()),np.round(P,1).tolist(),''.join('01'[int(v)] for v in s)))
    json.dump(dict(n=k+1,s=o),open(f'{OUT}/s_{h:04d}.json','w'))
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
        if f in SPLIT: h=f
        set_pen(h)
        try:
            if cache.get('h')!=h:
                CAP.update(mode='rec',args=None); G,cam,par,kw=fn(h); touch(G,h); press(G,cam,h); par=set_haze(par,h); par=par if os.environ.get('NOGRADE') else set_grade(par,h); a=CAP['args']; CAP['mode']=None; cache=dict(h=h,G=G,cam=cam,par=par,kw=kw,a=a,key=None)
            c=cache; key=h
            if k in CAM_ONES and f!=h:      # same drawing, camera glides on
                b=framing(fn,f); key=f; cam=_fit(*c['a'][:4],*b[4:7],c['a'][7])
            else: cam=c['cam']
            if c['key']!=key: 
                c['img']=R.render(c['G'],cam,c['par'],**c['kw']); c['key']=key
                if os.environ.get('DUMP'): dump_strokes(R,c['G'],cam,h)
                if getattr(c['G'],'soft',None): from soft import soften; c['img']=soften(c['img'],c['G'].soft)
                from chroma import spread; c['img']=spread(c['img'],float(os.environ.get('CHR',3.)))
        except Exception: traceback.print_exc(); print('FAILED',f); continue
        save_png(f'{OUT}/r_{f:04d}.png',c['img'])
    print(f'{len(fs)} frames {time.time()-t0:.1f}s')
main(sys.argv[sys.argv.index('--')+1])
