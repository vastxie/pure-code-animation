"""Offline render. The only input to the executable is a list of frame numbers."""
import sys,os,subprocess as sp,concurrent.futures as cf,time
import cv2 as cv
import numpy as np
import foley
from pathlib import Path
cv.setNumThreads(1)
work=Path('temp')
def grain(w,h,seed):
    rng=np.random.default_rng(seed)
    def lattice(p):return cv.resize(rng.normal(0,1,(1+h//p,1+w//p)).astype('f'),(w,h),interpolation=cv.INTER_CUBIC)
    g=lattice(3)*1.23+lattice(7)*1.5+lattice(16)*1.06+lattice(33)*.74+lattice(1)*1.32
    return cv.merge([g]*3)
def run():
    start=time.monotonic()
    prod='--draft' not in sys.argv
    width=1080 if prod else 360
    height=width*16//9
    scale=2
    in_w,in_h=width*scale,height*scale
    target='output.mp4' if prod else 'proof/draft.mp4'
    grain_map=grain(width,height,941)
    effects=str(work/'foley.wav')
    foley.render_sound(effects)
    cmd=['ffmpeg','-nostdin','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{width}x{height}','-framerate','24','-i','pipe:0','-i',effects,'-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p,setsar=1','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-c:v','libx264','-preset','fast','-threads','5','-crf',('15' if prod else '16'),'-g','72','-c:a','aac','-b:a','128k','-movflags','+faststart',str(work/'pending.mp4')]
    def draw(f):
        raw=sp.check_output(['./render',str(in_w),str(f)])
        pixels=np.frombuffer(raw,np.uint8).reshape(in_h,in_w,4)
        out=cv.resize(pixels,(width,height),interpolation=cv.INTER_AREA)
        bgr=cv.cvtColor(out,cv.COLOR_BGRA2BGR)
        if prod:
            bgr=cv.GaussianBlur(bgr,(5,5),.79 if f<257 or f>304 and f<437 else .92)
        # Analogue paper tooth and pigment settling. Negligible in blue-black and white.
        shade=cv.LUT(bgr,lut)
        z=cv.multiply(shade,grain_map,dtype=cv.CV_32F)
        return cv.add(bgr,z,dtype=cv.CV_8U).tobytes()
    lut=np.interp(np.arange(256),[0,60,110,160,216,240,255],[.27,.38,.87,1.06,.85,.6,.25]).astype('f')
    with sp.Popen(cmd,stdin=sp.PIPE) as p,cf.ThreadPoolExecutor(max_workers=4) as pool:
        for j in range(0,497,12):
            for frame in pool.map(draw,range(j,min(497,j+12))):
                p.stdin.write(frame)
            if j%48==0:print(f'{j+1:03d}   {time.monotonic()-start:.1f}s',flush=True)
        p.stdin.close()
        if p.wait():raise SystemExit('Encoder error')
    os.replace(work/'pending.mp4',target)
    print(f'{target} 497 / 497 in {time.monotonic()-start:.2f} seconds')
if __name__=='__main__':run()

