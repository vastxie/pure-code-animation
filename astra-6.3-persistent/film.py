"""Procedural animation build. Run ./build.sh, then python3 film.py 0:497."""
import argparse
import time,os
import numpy as np,cv2
from atelier.ink import begin, finish,backdrop,treatment
def paint(t):
    if t<40:
        from atelier.boots import first
        first(t)
    elif t<76:
        from atelier.legs import second
        second(t)
    elif t<113:
        from atelier.wrap import third
        third(t)
    elif t<149:
        from atelier.outfit import fourth
        fourth(t)
    elif t<185:
        from atelier.lacing import fifth
        fifth(t)
    elif t<209:
        from atelier.chemise import sixth
        sixth(t)
    elif t<233:
        from atelier.glide import seventh
        seventh(t)
    elif t<257:
        from atelier.reach import eighth
        eighth(t)
    elif t<305:
        from atelier.spin import ninth
        ninth(t)
    elif t<353:
        from atelier.chamber import tenth
        tenth(t)
    elif t<401:
        from atelier.gaze import eleventh
        eleventh(t)
    elif t<437:
        from atelier.bust import twelfth
        twelfth(t)
    else:
        from atelier.finale import thirteenth
        thirteenth(t)
def render(t,w=1080,ss=3):
    begin(w,ss,backdrop(t,w),3.90)
    treatment(t)
    paint(t)
    return finish(t)
def worker(args):
    t,w,ss,fn=args
    start=time.perf_counter()
    ar=render(t,w,ss)
    if not cv2.imwrite(fn,ar[:,:,::-1],[cv2.IMWRITE_PNG_COMPRESSION,1] if fn.endswith('png') else [cv2.IMWRITE_JPEG_QUALITY,97]):
        raise ValueError(fn)
    return '%03d  %.3fs'%(t,time.perf_counter()-start)
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('frames',nargs='?',default='0:497')
    ap.add_argument('-w',type=int,default=1080)
    ap.add_argument('-s',type=int,default=3)
    ap.add_argument('-j',type=int,default=1)
    ap.add_argument('-o',default='test')
    ap.add_argument('--png',action='store_true')
    a=ap.parse_args()
    frames=[]
    for group in a.frames.split(','):
        if ':' in group:frames.extend(range(*map(int,group.split(':'))))
        else:frames.append(int(group))
    os.makedirs(a.o,exist_ok=True)
    jobs=[(i,a.w,a.s,'%s/%03d.%s'%(a.o,i,'png' if a.png else 'jpg')) for i in frames]
    if a.j<2:
        for j in jobs:print(worker(j),flush=True)
    else:
        import multiprocessing
        with multiprocessing.Pool(a.j) as pool:
            for r in pool.imap(worker,jobs):print(r,flush=True)
if __name__=='__main__':main()
