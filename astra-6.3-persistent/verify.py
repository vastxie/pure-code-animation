"""Local delivery checks, independent of the reference video."""
from pathlib import Path
from fractions import Fraction
import subprocess as sp
import numpy as np, cv2
import sys, json, hashlib

Path('tmp').mkdir(exist_ok=True)
name=sys.argv[1] if len(sys.argv)>1 else 'output.mp4'
seq=Path(sys.argv[2] if len(sys.argv)>2 else 'tmp/master')
probe=sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries',
    'stream=codec_type,codec_name,width,height,sample_aspect_ratio,pix_fmt,color_space,nb_frames,time_base,duration_ts,r_frame_rate,avg_frame_rate:frame=pts,duration',
    '-of','json',name])
obj=json.loads(probe)
st,=obj['streams']
print(json.dumps(st))
assert st['codec_type']=='video' and st['codec_name']=='h264'
assert (st['width'],st['height'])==(1080,1920)
assert st['sample_aspect_ratio']=='1:1' and st['color_space']=='bt709'
assert st['pix_fmt']=='yuv420p' and st['r_frame_rate']==st['avg_frame_rate']=='24/1'
n=497
assert int(st['nb_frames'])==len(obj['frames'])==n
tb=Fraction(st['time_base'])
assert st['duration_ts']*tb==Fraction(n,24)
assert all(f['pts']*tb==Fraction(i,24) and f.get('duration',512)*tb==Fraction(1,24)
      for i,f in enumerate(obj['frames']))
audio_info=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',name]))['streams']
assert [s['codec_type'] for s in audio_info]==['video','audio']
snd=audio_info[1]
assert snd['codec_name']=='aac' and int(snd['sample_rate'])==48000 and snd['channels']==2
assert int(snd['start_pts'])==0 and snd['duration_ts']*Fraction(snd['time_base'])==Fraction(n,24)
def samples(x):
    buf=sp.check_output(['ffmpeg','-nostdin','-v','error','-xerror','-i',str(x),'-map','0:a:0','-f','f32le','pipe:1'])
    return np.frombuffer(buf,dtype='<f4').reshape(-1,2)[:n*2000]
pcm=samples(name)
assert pcm.shape==(994000,2) and np.isfinite(pcm).all()
peak=np.max(np.abs(pcm))
assert .10<peak<1
cuts=[0,40,76,113,149,185,209,233,257,305,353,401,437,497]
rms=[20*np.log10(np.sqrt(np.mean(pcm[2000*a:2000*b]**2))) for a,b in zip(cuts,cuts[1:])]
assert min(rms)>-48
print('AAC 48k stereo, 994000 samples/ch. Peak %.2f dBFS, RMS per shot'%(20*np.log10(peak)),np.round(rms,2))
if Path('tmp/foley.wav').is_file():
    master=samples('tmp/foley.wav')
    rho=np.sum(pcm*master,axis=0)/np.sqrt(np.sum(pcm**2,axis=0)*np.sum(master**2,axis=0))
    print('Zero-lag channel correlation with synthesized PCM',rho)
    assert np.all(rho>.95)
print('497 presentation times, start 0, continuous 1/24 s, end 497/24 s')
q=sp.Popen(['ffmpeg','-nostdin','-v','error','-xerror','-threads','4','-i',name,
    '-vf','scale=in_color_matrix=bt709:in_range=tv,format=bgr24','-f','rawvideo','pipe:1'],stdout=sp.PIPE)
views=[];residual=[]
prev=None
for i in range(n):
    frame=q.stdout.read(1080*1920*3)
    a=np.frombuffer(frame,dtype=np.uint8).reshape(1920,1080,3)
    if seq.is_dir():
        raw=cv2.imread(str(seq/('%03d.png'%i)))
        assert raw is not None and raw.shape==a.shape
        avg=cv2.absdiff(cv2.resize(a,(270,480),interpolation=cv2.INTER_AREA),
                        cv2.resize(raw,(270,480),interpolation=cv2.INTER_AREA)).mean()
        residual.append(avg)
    if i in (0,28,57,94,140,174,203,226,255,284,336,385,425,446,458,496):
        tile=cv2.resize(a,(189,336),interpolation=cv2.INTER_AREA)
        cv2.putText(tile,'%03d'%i,(7,20),cv2.FONT_HERSHEY_SIMPLEX,.49,(255,255,255),1,cv2.LINE_AA)
        views.append(tile)
assert q.stdout.read(1)==b'' and q.wait()==0
if residual:
    print('Encoded vs rendered, RGB mean absolute error at 270x480 %.4f, worst frame %03d, %.4f'%(
        np.mean(residual),np.argmax(residual),max(residual)))
    assert max(residual)<4.
print('Decoded all 497 frames, including end pose.')
cv2.imwrite('tmp/delivery-check.jpg',np.vstack([np.hstack(views[i:i+4]) for i in range(0,16,4)]),[cv2.IMWRITE_JPEG_QUALITY,95])
print('sha256',hashlib.sha256(Path(name).read_bytes()).hexdigest())
