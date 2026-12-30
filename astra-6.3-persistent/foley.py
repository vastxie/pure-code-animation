"""Hand-timed, wholly synthesized stereo Foley. All cue positions are frame numbers.
DSP inputs are equations, seeded white noise and the exposure sheet below.
48 kHz / 24 fps = 2000 samples per frame. Writes a 24-bit stereo PCM master.
"""
import sys
import wave
from pathlib import Path
import numpy as np

SR, FPS, NFRAMES = 48000, 24, 497
HOP = SR // FPS
N = HOP*NFRAMES
rng = np.random.default_rng(229041)
rnd = rng.uniform
pi = np.pi
tracks = {k: np.zeros((N,2)) for k in ('air','fluid','cloth','solid','metal','glint')}

def seconds(length):
    return np.arange(max(8,round(SR*length))) / SR

def bell(t, center, left, right):
    return np.exp(-0.5*((t-center)/np.where(t<center,left,right))**2)

def edge(t, a=.001, d=.002):
    return np.sin(np.clip(np.minimum(t/a,(t[-1]-t)/d),0,1)*pi/2)**2

def grain(t,f,bw=.77):
    """Band-limited friction. Bandwidth measured in octaves."""
    n=1 << (len(t)-1).bit_length()
    x=np.fft.rfftfreq(n,1/SR)
    z=np.fft.rfft(rng.standard_normal(n))
    z *= np.exp(-.5*(np.log2(np.maximum(1,x)/f)/bw)**2)
    z *= np.clip((x-26)/45,0,1)*np.clip((18000-x)/4700,0,1)
    out=np.fft.irfft(z,n)[:len(t)]
    return out / (1.e-9+np.sqrt(np.mean(out*out)))

def jitter(t,rate):
    n=2+int(t[-1]*rate)
    return np.interp(t,np.arange(n)/rate,rng.standard_normal(n))

def panpos(p):
    return np.clip(p,-.95,.95)

def put(group,frame,waveform,vol,pan=0):
    i=round(frame*HOP)
    length=len(waveform)
    if length+i<=0 or i>=N:return
    pan=panpos(pan)
    p=pan if np.ndim(pan)==0 else np.interp(np.linspace(0,1,length),np.linspace(0,1,len(pan)),pan)
    angle=(1+p)*pi/4
    onset=round((p if np.ndim(p)==0 else p[0])*SR*.00025)
    for c,k,delay in ((0,np.cos(angle),max(onset,0)),(1,np.sin(angle),max(-onset,0))):
        start=i+delay
        a=max(0,-start)
        b=min(N-start,length)
        if b>a:tracks[group][start+a:start+b,c]+=(waveform*k*vol)[a:b]

def phase(freq):
    return 2*pi/SR*np.cumsum(freq)

def roll(group,at,length,weight,f,tilt,pan,rough=.18,peak=.46):
    # A moving noise lobe. Tighter in the middle of a fast stroke.
    t=seconds(length)
    x=t/length
    e=bell(x,peak,.19,.24)*edge(t,length*.13,length*.24)
    mod=np.clip(1+rough*(jitter(t,19)*.83+.62*jitter(t,55)),.12,1.96)
    tone=np.zeros_like(t)
    for i in range(4):
        v=i/3.
        color=f*2**(tilt*(v-.5))
        a=grain(t,color,.72)
        tone+=a*np.exp(-((x-v)/.285)**2)
    put(group,at-peak*length*FPS,tone*e*mod,weight,pan)

def tap(at,v,p,low=125,hard=.72,wide=1.):
    # Contact of heel or leather, short slap with a low bending body.
    t=seconds(.277*wide)
    m=t/wide
    q=phase(low*(1+.79*np.exp(-m/.006)))
    thud=.62*np.sin(q)*np.exp(-m/.042)+.23*np.sin(q*1.76)*np.exp(-m/.023)
    noise=(.48*grain(t,low*1.73,.73)*np.exp(-m/.031)
           +hard*(.37*grain(t,810,.92)*np.exp(-m/.015)+.46*grain(t,2850,.94)*np.exp(-m/.004)))
    put('solid',at,(thud+noise)*edge(t,.00137),v*.83,p)

def bead(at,f,v,p,life=.033,rise=.36,slope=1.,tinkle=.3):
    # The entrained bubble contracts. A low impact precedes the rising resonance.
    t=seconds(life*5.45)
    if life>.024 and v>.08:
        rise*=.655 if f<940 else .518
        v*=.652
    m=t/life
    attack=(1-np.exp(-m*11))*np.exp(-m*1.42)
    q=phase(f*(1+rise*(1-np.exp(-m*1.31))*slope+.018*np.sin(8*m)))
    mode=(np.sin(q)+.169*np.sin(2.07*q+.3)*np.exp(-m*2)+.09*np.sin(q*3.14+2.1))*attack
    spit=grain(t,f*1.94,.91)*tinkle*np.exp(-4.4*m)
    put('fluid',at,(mode+spit*.676)*edge(t,.00051),v,p)

def pour(start,end,v,pan=0,scale=1.,amount=95,swell=.45):
    """Thick liquid ribbon. Thousands of little impacts go from viscous to airy."""
    sec=(end-start)/FPS
    center=start+(end-start)*swell
    drift=lambda u: float(np.interp(u,np.linspace(0,1,np.size(pan)),np.atleast_1d(pan)))
    roll('fluid',center,sec,.109*v,478*scale,1.28,pan,.245,swell)
    roll('fluid',center+.63,sec,.067*v,1950*scale,.713,pan,.28,swell)
    for k in range(int(sec*amount)):
        x=rnd(0,1)
        f=scale*2**rnd(7.84,12.09)*(1+x*.44)
        if f>6800:continue
        strength=v*np.sin(x*pi)**.75*rnd(.023,.196)*(578/f)**.071
        p=drift(x)+rnd(-.35,.35)
        decay=np.clip(rnd(.011,.028)*(810/f)**.81,.0029,.041)
        bead(start+(end-start)*x,f,strength,p,decay,rnd(.09,.81),rnd(.22,1.37),.81)
    for i in range(max(2,round(sec*8))):
        x=rnd(.10,.93)
        roll('fluid',start+(end-start)*x,rnd(.026,.081),v*rnd(.034,.079),
             rnd(2000,5900),-.9,drift(x)+rnd(-.17,.17),.51,.22)

def spray():
    # Tiny, independently positioned drops escaping the larger mass.
    for a,b,v in ((5,22,.87),(45,62,.85),(87,104,.936),(118,124,.453),
                  (128,133,.642),(135,142,.562),(190,197,.641),(218,229,.912),
                  (242,251,.886),(270,285,.513),(311,332,.661),(404,418,.62)):
        for _ in range(round((b-a)*6.4)):
            at=rnd(a,b)
            x=(at-a)/(b-a)
            f=2**rnd(9.91,12.68)
            duration=rnd(.004,.015)*(2240/f)**.563
            p=panpos(rnd(-.76,.76)+.21*np.sin(x*pi*2))
            bead(at,f,.0246*rnd(.032,1)**1.55*(1-x*.62)*v,p,duration,rnd(.037,.45),rnd(-.3,.947),.17)
        for _ in range(4):
            p=rnd(-.74,.74)
            center=rnd(.29,.79)
            for i in range(7):
                f=rnd(688,2848)
                bead(a+center*(b-a)+i*.13,f,v*rnd(.011,.035)/(1+.26*i),p,.0131,.336,.71,.225)

def silk(at,length,v,p=0,coarse=1.0):
    """Rolling folds with a fine grain of fibre sliding over fibre."""
    roll('cloth',at,length,v*.411,371*coarse,-.69,p,.191,.39)
    roll('cloth',at-.81,length*.83,v*.349,1038*coarse,.82,p,.244,.46)
    roll('cloth',at+.59,length*.92,v*.19,3470*coarse,-.89,p,.327,.37)
    for _ in range(int(12*length)+1):
        d=rnd(-.26,.38)
        f=rnd(740,3910)*coarse
        roll('cloth',at+length*FPS*d,rnd(.024,.083),rnd(.117,.313)*v,f,-1.2,
             np.mean(p)+rnd(-.36,.36),.58,.27)

def fly(at,length,v,p=(-.6,.5),freq=1.):
    # Separate air displaced by the mass, edge, and the fine returning eddy.
    roll('air',at,length,.326*v,128*freq,-.756,p,.063)
    roll('air',at-.87,length*.94,.165*v,536*freq,-.833,p,.075)
    roll('air',at+1.67,length*1.15,.063*v,2253*freq,-1.213,p,.133,.34)

def clasp(at,v,p,f=1235,size=1.):
    """Inharmonic modes of a light brass fitting and a short, dull backing."""
    t=seconds(1.25*size)
    metal=np.zeros_like(t)
    for ratio,weight,decay in [(1.,.61,.172),(1.549,.29,.094),(2.349,.27,.109),
                               (3.794,.212,.043),(4.155,.141,.054),(5.893,.086,.064),(7.37,.055,.021)]:
        freq=f*ratio
        if freq>14500:continue
        metal+=weight*np.exp(-t/(size*decay))*np.sin(2*pi*freq*t+rnd(-1,1))
    click=grain(t,3670,1.1)*.55*np.exp(-t/.004)
    put('metal',at,(metal+click)*edge(t,.00052),v,p)
    tap(at-.071,v*.77,p,307,.986,.57)

def glint(at,v,p,f,ring):
    """Two slightly split modes excited by a flash. A soft attack, no pitch sequence."""
    t=seconds(ring*5.2)
    for i in [-1,1]:
        a=f*(1+i*.00186)
        q=2*pi*a*t-.51*np.exp(-t/.044)
        z=np.sin(q)*.686+.225*np.sin(q*1.988)*np.exp(-t/(ring*.6))
        z+=.233*np.sin(q*2.647+.8)*np.exp(-t/(ring*.87))
        z+=.081*grain(t,1.1*f,.144)
        put('glint',at,(z*np.exp(-t/ring))*edge(t,.009,.033),.72*v,p+i*.21)

def glitter(start,stop,v,drift=(-.47,.62),count=17):
    for i in range(count):
        r=rnd(0,1)
        f=rnd(2430,6520)
        t=seconds(rnd(.094,.43))
        pan=drift[0]*(1-r)+drift[1]*r+rnd(-.41,.41)
        q=phase(f*(1+.015*np.sin(20*t)+rnd(-.19,.15)*t))
        z=np.sin(q)*.67+.185*grain(t,f,.14)
        put('glint',start+r*(stop-start),z*edge(t,.006)*np.exp(-t*5.84/t[-1]),
            v*rnd(.051,.27)*(1-r*.73),pan)

def cord(at,v,pan=0):
    # Stretched leather: nonuniform stick/slip impulses ending in a soft snap.
    t=seconds(.192)
    f=164+280*(t/.192)**1.8+31*jitter(t,81)
    q=phase(f)
    a=np.maximum(np.sin(q*.41+1.39*jitter(t,131)),0)**6
    z=a*(grain(t,928,.71)*.85+.54*np.sin(q*1.772)+.76*np.sin(q))
    put('solid',at-4.22,z*edge(t,.094,.017),v*.373,pan)
    tap(at,v,pan,197,.76,.644)

def hush():
    # Very low continuous air, in a space just large enough for the splashes to carry.
    for j in [-1,0,1]:
        t=seconds(N/SR)
        e=.78+.15*np.sin(2*pi*.123*t+j)+.077*np.cos(2*pi*.633*t+j*.68)
        z=.78*grain(t,165,.81)+.31*grain(t,686,.83)+.197*grain(t,2210,.794)
        put('air',0,z*e,.00336,j*.72)


def stage():
    hush()
    # 1. Two beads touch down, stretch, break, and gather into soft boots.
    bead(.22,479,.26,-.21,.062,.8)
    bead(1.73,604,.19,.246,.047,.74)
    pour(1,14,.283,[-.19,.11,-.346],.85,119)
    fly(8,.583,.096,[-.16,.14],1.27)
    tap(9.8,.136,-.19,129,.52)
    tap(11.38,.131,.19,142,.57)
    pour(10.7,26.3,.225,[.31,-.4,.23],1.26,140)
    silk(20.1,.53,.053,[-.371,.38],.84)
    for f,x,h in [(13,-.48,1644),(16.65,.53,847),(20.1,-.41,1498),(23.6,.375,963)]:
        bead(f,h,.093,x,.027,.71)
    cord(25.8,.136,.118)
    silk(28.8,.42,.048,[-.26,.2],.84)
    tap(31.26,.127,-.201,114,.32)
    # 2. A low camera orbit, two corkscrews of paint.
    fly(41.9,.68,.103,[.46,-.42])
    silk(43.54,.35,.038,[-.22,.35],.842)
    bead(46.1,382,.176,.133,.052,.721)
    pour(45.37,63.33,.266,[.21,-.221,.39,-.36,.27],.813,161,.38)
    fly(55.29,.532,.084,[.46,-.48],1.26)
    for i in range(3):
        roll('fluid',48.57+5.34*i,.31,.034,971+120*i,1.91,(-.53,.47),.35)
    tap(60.83,.138,-.187,143,.285)
    bead(62.4,942,.094,-.35,.027,.447)
    silk(64.68,.543,.041,[.44,-.34],.861)
    # 3. Fabric catching on the hip; a high splash becomes a descending veil.
    fly(77.88,.53,.079,[-.31,.31])
    pour(78.68,90.91,.195,[-.3,.427,-.32],1.078,122)
    silk(87.43,.59,.057,[.19,-.21],1.031)
    bead(91.7,821,.192,.221,.043,.57)
    pour(90.78,104.27,.288,[-.04,.281,.536],1.27,170,.33)
    fly(97.9,.532,.071,[.21,.29],.928)
    silk(101.9,.623,.051,[.24,.38],.85)
    bead(105.4,544,.118,.434,.042,.45)
    # 4. The first crossing strap, second strap, buckle, pouch, sword.
    fly(116.64,.427,.145,[-.72,.6],1.36)
    pour(112.8,121.33,.174,[-.48,.43],.82)
    cord(119.88,.179,.216)
    roll('cloth',122.46,.31,.062,1088,1.24,[-.1,.34],.288)
    cord(125.78,.216,.28)
    bead(127.32,640,.112,.31,.042,.64)
    clasp(129.43,.191,.274,1291)
    clasp(130.29,.112,.203,2117,.65)
    glitter(129.9,137,.069,[.51,-.257],12)
    tap(134.29,.158,-.47,173,.389,.763)
    silk(135.28,.252,.045,-.494,.837)
    roll('metal',136.12,.396,.043,2267,2.7,.432,.248,.623)
    clasp(137.46,.151,.43,943,1.57)
    clasp(139.73,.109,.411,2163,.866)
    glint(138.33,.047,.42,3449,.221)
    tap(142,.089,.405,231,.664,.52)
    # 5. The stays wind up against the back, then cinch in four stages.
    fly(150.3,.561,.071,[.27,-.179],.893)
    pour(149.7,164.193,.202,[-.373,.235,-.182,.261,-.231],.708,126)
    for k in range(3):
        roll('solid',153.78+3.88*k,.204,.053,531,1.54,[-.19,.19],.361)
    for k in range(4):
        f=163.71+1.96*k
        cord(f,.096+.011*k,(-1)**k*.121)
        clasp(f+.17,.029,.082,2390-57*k,.278)
    silk(174.47,.601,.064,[.388,-.461],1.08)
    fly(176.19,.51,.058,[.46,-.4],.803)
    # 6. Pale cloth lifts, gathers, and contracts into scallops.
    silk(186.23,.609,.051,[-.29,.366],.89)
    pour(186.77,198.2,.138,[-.27,.359,-.17],1.373,109)
    silk(193.387,.525,.064,[-.52,.414],1.26)
    roll('cloth',196.23,.194,.048,3165,-1.4,0,.38)
    silk(199.17,.372,.034,.118,1.32)
    # 7. A thick strand flows to screen left and rolls around the cuff.
    fly(211.08,.495,.079,[-.11,-.4])
    pour(211.3,229.43,.26,[.349,-.509,-.178,.24],1.098,171,.4)
    bead(214.29,492,.133,.103,.057,.69)
    fly(218.9,.461,.093,[.478,-.494],1.14)
    bead(222,1042,.104,-.36,.029,.457)
    silk(226.56,.446,.071,[-.46,.179],1.136)
    tap(228.24,.133,.071,228,.39,.641)
    # 8. Pushing from inside the cuff, then five tiny tips break free.
    silk(234.41,.503,.048,[-.27,.23],.781)
    pour(235.18,245.66,.204,[.19,.039,-.04],.79,134)
    bead(237.06,467,.116,.04,.045,.572)
    fly(244.91,.358,.135,[.153,-.106],1.28)
    tap(245.31,.16,.03,122,.521,.819)
    for idx,(f,p,hz) in enumerate([(244.1,.14,657),(245.54,-.57,937),(246.69,-.37,1794),
                                   (247.08,.06,1154),(248.85,.49,2331)]):
        bead(f,hz,.14-.013*idx,p,.035,.73)
    glitter(246.6,254,.043,[-.58,.424],11)
    # 9. Hold, then turn through the back, a thin wake, crossed wrists.
    fly(260.41,.602,.086,[-.265,.318],.84)
    silk(263.1,.435,.042,-.31,1.07)
    tap(266.74,.083,.042,113,.319)
    fly(272.57,.784,.13,[.56,-.595,.035],.884)
    silk(272.29,.617,.068,[-.194,.524],.901)
    pour(269.44,283.24,.131,[-.68,.5,-.55,.58],1.57,111)
    roll('air',275.84,.331,.028,1860,-2.6,[.801,-.776],.172)
    tap(278.94,.144,.16,107,.811,.887)
    clasp(280.28,.051,.227,1737,.547)
    silk(282.14,.552,.062,[.5,-.28],1.282)
    tap(285.2,.124,.028,187,.394,.59)
    silk(291.84,.685,.046,[-.58,.56],.961)
    # 10. Upward wash and the final curl over the crown.
    fly(306.77,.703,.088,[-.06,.183],.848)
    silk(308,.357,.037,-.169,1.118)
    pour(308.52,332.7,.231,[-.171,.155,-.139,.295,-.281],.8,131,.364)
    bead(312.13,394,.129,.113,.052,.72)
    roll('fluid',318.73,.48,.036,635,2.33,[-.12,.18],.257)
    fly(322.35,.487,.078,[.07,-.21],1.249)
    bead(326.21,997,.102,.38,.035,.61)
    silk(333.25,.506,.039,[.367,-.395],1.404)
    fly(338.7,.59,.049,[-.34,.16],1.27)
    # 11. Dry strokes, glossy pupils, then a diagonal streak of light.
    fly(354.32,.379,.081,[-.035,.027],1.26)
    for f,p in ((358.7,-.351),(360.36,.34),(362.99,-.264),(364.89,.32)):
        roll('cloth',f,.133,.0216,3260,1.44,p,.438)
    pour(360.85,372.97,.108,[-.34,.36,-.29],1.998,102,.46)
    bead(363.2,1193,.142,.334,.032,.49)
    bead(366.92,1389,.142,-.314,.031,.489)
    glint(365.65,.042,.32,2132,.223)
    glint(369.68,.043,-.32,2691,.235)
    roll('glint',378.18,.526,.0184,4893,-1.23,[-.548,.56],.113)
    glitter(374.91,385.83,.062,[-.631,.651],20)
    glint(377.21,.049,-.08,1449,.456)
    glint(378.63,.03,.29,3485,.31)
    # 12. Column, lift, bloom, hair blown across the camera in two stages.
    fly(402.62,.646,.097,[.138,-.138],.893)
    bead(405.59,674,.136,.011,.042,.56)
    pour(403.2,420.52,.156,[.065,-.129,.231,-.293],1.41,141)
    roll('glint',416.61,.809,.0143,2483,2.19,[.06,-.228],.17,.674)
    fly(418.97,.686,.117,[.04,.289,-.466],1.26)
    silk(420.62,.698,.057,[-.071,-.53],1.54)
    silk(422.02,.683,.048,[.07,.61],1.336)
    glint(419.67,.059,.081,1227,.611)
    glitter(415.6,429.61,.079,[-.421,.66],31)
    silk(427.53,.657,.042,[-.37,.328],1.019)
    # 13. Sweep, boot contacts, cloth falling and a long, dissipating sheen.
    fly(440.02,.713,.101,[-.5,.53],1.126)
    silk(442.21,.661,.056,[.39,-.29],1.122)
    roll('air',444.91,.578,.0182,2948,-1.172,[.578,-.613],.174)
    glitter(436.83,455.23,.061,[-.423,.332],29)
    fly(450.39,.71,.096,[.56,-.39],.87)
    clasp(451.92,.059,-.38,1346,.68)
    silk(454.76,.633,.044,[-.41,.425],1.34)
    tap(457.24,.213,.107,96,.747,1.11)
    tap(458.1,.104,.122,159,.68,.69)
    tap(460.91,.177,-.164,125,.776,.975)
    clasp(461.69,.039,.359,2346,.609)
    glint(460.73,.049,-.059,1026,.645)
    roll('cloth',470.06,.862,.024,1144,-1.29,[.12,.21],.217)
    silk(475.48,.623,.042,[-.141,-.68],.798)
    silk(476.38,.618,.047,[.24,.62],.828)
    tap(479.31,.058,-.311,131,.134,1.29)
    silk(481.73,.43,.03,[.31,-.258],.84)
    roll('cloth',484.28,.28,.012,1945,-1.291,.151,.352)


def room(signal, rt, delay):
    # Damped clusters of specular early returns and decorrelated diffuse tails.
    ir_t=seconds(rt*1.22)
    impulse=np.zeros(len(ir_t))
    for f,dec,w in [(291,1.09,.81),(1037,.82,.55),(3202,.56,.46),(7555,.38,.24)]:
        impulse+=grain(ir_t,f)*w*np.exp(-ir_t*6.9078/(rt*dec))
    impulse*=np.clip((ir_t-delay)/.022,0,1)
    impulse*=.845/np.linalg.norm(impulse)
    for ms,v in ((12,.28),(23,.26),(34,-.246),(42,.235),(57,-.174)):
        impulse[int((ms+rnd(-3,4))*.001*SR)] += v
    n=1 << (len(ir_t)+N-2).bit_length()
    return np.fft.irfft(np.fft.rfft(signal,n)*np.fft.rfft(impulse,n),n)[:N]

def highpass(a):
    f=np.fft.rfftfreq(len(a),1/SR)
    filt=(1+(58/np.maximum(f,1))**8)**-.5 * (1+(f/14500)**12)**-.5
    filt*=1-.216*np.exp(-.5*(np.log2(np.maximum(f,1)/371)/.624)**2)-.119*np.exp(-.5*((f-3110)/1441)**2)
    return np.fft.irfft(np.fft.rfft(a,axis=0)*filt[:,None],axis=0,n=len(a))

def mixdown():
    stage()
    spray()
    short=tracks['cloth']+tracks['fluid']+tracks['solid']+tracks['air']
    long=tracks['metal']*.709+tracks['glint']*.952
    mix=short+long
    for i in range(2):
        mix[:,i]+=.288*room(short[:,i]+short[:,1-i]*.33,.71,.021)
        mix[:,i]+=.48*room(long[:,i]+long[:,1-i]*.35,1.66,.031)
    # A light damping of mid-band friction leaves the metallic details clear.
    mix=highpass(mix)
    t=seconds(N/SR)
    mix*=edge(t,.012,.416)[:,None]
    rms=np.sqrt((mix*mix).mean())
    # Gentle peak compression, leaving separate transients for fast actions.
    peak=.761
    drive=.084/rms
    mix=peak*np.tanh(drive*mix/peak)
    return mix

def write24(path,a):
    assert a.shape==(N,2) and np.isfinite(a).all() and np.max(np.abs(a))<1
    q=np.rint(a*8388607).astype('<i4')
    with wave.open(str(path),'wb') as f:
        f.setnchannels(2)
        f.setsampwidth(3)
        f.setframerate(SR)
        f.writeframes(q.view('u1').reshape(-1,4)[:,:3].tobytes())

if __name__=='__main__':
    dst=Path(sys.argv[1] if len(sys.argv)>1 else 'tmp/foley.wav')
    dst.parent.mkdir(exist_ok=True,parents=True)
    mix=mixdown()
    write24(dst,mix)
    print('Synthesized',dst,N,'samples per channel; RMS / peak dBFS',
          np.round(20*np.log10([np.mean(mix**2)**.5,np.abs(mix).max()]),2))

