"""Check the finished movie without opening any other media."""
from pathlib import Path
from fractions import Fraction
import hashlib
import json
import subprocess as sp

movie=Path("output.mp4")

def probe(*opts):
    return json.loads(sp.check_output(['ffprobe','-v','error','-of','json',*opts,str(movie)]))

def check(condition,problem):
    if not condition:
        raise ValueError(problem)

def verify():
    metadata=probe('-show_streams','-show_format')
    streams=metadata['streams']
    check(len(streams)==2, 'Two streams required')
    v, a=streams
    check((v['codec_name'],v['pix_fmt'],v['width'],v['height'])==('h264','yuv420p',1080,1920), 'Invalid picture format')
    check(v['sample_aspect_ratio']=='1:1' and v['color_space']=='bt709','Invalid SAR or colour matrix')
    check(Fraction(v['avg_frame_rate'])==Fraction(v['r_frame_rate'])==24, 'Frame rate mismatch')
    vbase=Fraction(v['time_base'])
    check(v['duration_ts']*vbase==Fraction(497,24), 'Video length mismatch')
    check(a['codec_name']=='aac' and a['channels']==2 and int(a['sample_rate'])==44100, 'Invalid sound format')
    check(a['duration_ts']*Fraction(a['time_base'])==Fraction(913120,44100), 'Audio length mismatch')
    check(a['start_pts']==0 and v['start_pts']==0, 'Invalid start timestamp')
    frames=probe('-select_streams','v:0','-show_frames','-show_entries','frame=pts,duration')['frames']
    check(len(frames)==497,'Wrong number of decoded frames')
    for idx, frame in enumerate(frames):
        check(frame['pts']*vbase==Fraction(idx,24),f'Bad timestamp for frame {idx}')
        check(frame['duration']*vbase==Fraction(1,24),f'Bad duration for frame {idx}')
    sp.run(['ffmpeg','-v','error','-xerror','-nostdin','-i',str(movie),'-map','0:v','-map','0:a','-f','null','-'], check=True)
    report={'file':str(movie),'bytes':movie.stat().st_size,
            'sha256':hashlib.sha256(movie.read_bytes()).hexdigest(),
            'video':{k:v[k] for k in ('width','height','avg_frame_rate','codec_name','pix_fmt','color_space','duration','nb_frames','time_base','duration_ts')},
            'audio':{k:a[k] for k in ('codec_name','sample_rate','channels','duration','time_base','duration_ts')},
            'frames_decoded':len(frames),'verified_pts':len(frames),'full_decode':'OK'}
    data=json.dumps(report,indent=2)+'\n'
    Path('verification.json').write_text(data)
    print(data)
if __name__=='__main__':
    verify()

