"""Procedural effects only. No sample library and no input media."""
import numpy as np
import wave
rate=44100
n=913120  # Length of the audio track in samples at 44.1 kHz
bus=np.zeros((n,2),dtype='f8')
rng=np.random.default_rng(7091)
def add(f,x,p=0):
    start=round(rate*f/24);end=min(n,start+len(x))
    if start>=n:return
    idx=max(0,-start)
    s=np.sqrt(.5+np.asarray(p)*.495)
    a=np.sqrt(1-s*s)
    bus[max(0,start):end]+=np.stack([x*a,x*s],1)[idx:end-start]
def tm(sec):
    return np.arange(int(rate*sec))/rate
def filt(t,cut,low=40):
    a=rng.standard_normal(len(t))
    y=np.fft.rfftfreq(len(t),1./rate)
    h=(1-np.exp(-np.square(y/low)))/(1+np.power(y/cut,4))
    z=np.fft.irfft(np.fft.rfft(a)*h,n=len(t))
    return z/z.std()
def drop(f,tone,p,vol=1):
    t=tm(.115)
    phase=2*np.pi*tone*(t-.009*(1-np.exp(-112*t))*.57+1.1*t*t)
    x=(np.sin(phase)+.23*np.sin(2.04*phase)+.1*filt(t,3900,1300))
    env=np.exp(-60*t)*(1-np.exp(-1500*t))
    add(f,x*env*.11*vol,p)
def passby(f,d=13,amp=1,pan=1,lo=290):
    t=tm(d/24);q=t/(d/24)
    head=np.sin(q*np.pi)**1.7
    x=filt(t,lo,51)*.86*head
    x+=filt(t,lo*3.8,lo*.65)*.47*head**2
    x+=filt(t,lo*9,lo*3.5)*.28*np.sin(np.pi*q**.73)**4
    add(f-d*.52,x*.041*amp,pan*(2*q-1))
def stream(f,d,weight,p=0):
    t=tm(d/24);q=t*24/d
    fleck=rng.random(15)
    a=np.interp(q,np.linspace(0,1,15),fleck)
    x=(filt(t,1370,487)*.36+filt(t,3800,2340)*.18+filt(t,208,62)*.78)
    add(f,x*np.sin(np.pi*q)**.8*(.35+a)*weight*.039,p)
    for i in range(round(2.3*d)):
        v=rng.random()
        drop(f+v*d,rng.uniform(262,1475),np.clip(p+rng.uniform(-.55,.55),-.94,.94),weight*(.09+.34*rng.random())*np.sin(v*np.pi))
def chink(f,p,weight):
    t=tm(.85)
    y=sum(np.sin(t*2*np.pi*h)*np.exp(-(6+i*3)*t)/(i+1) for i,h in enumerate([1622,2653,4041,5632,6348]))
    a=filt(t,6700,1536)*np.exp(-172*t)+.48*filt(t,780,230)*np.exp(-91*t)
    add(f,(y*.44+a)*.144*weight*(1-np.exp(-3400*t)),p)
def tap(f,p,weight):
    t=tm(.32)
    y=np.sin(415*t+5*(1-np.exp(-71*t)))*np.exp(-18*t)
    y+=.62*filt(t,365,102)*np.exp(-37*t)+.4*filt(t,2641,470)*np.exp(-62*t)
    add(f,y*.13*weight*(1-np.exp(-1308*t)),p)
def render_sound(filename):
    t=tm(497/24+.1)
    for i in [-1,1]:
        add(0,(filt(t,400,43)+.27*filt(t,2200,400))*.003,i)
    for a in [(0,423,-.32,.85),(1,548,.29,.65),(12,818,-.71,.7),(17,634,.52,.4),(61,718,-.33,.4),(126,933,.58,.74),(217,970,-.37,.5),(249,923,-.57,.34),(367,1110,.29,.43),(375,1464,-.35,.36),(413,870,.43,.31)]:drop(*a)
    for a in [(1,12,.97),(42,22,.86),(77,13,.71),(89,16,.79),(112,11,.6),(124,14,.54),(150,18,1),(186,11,.44),(210,16,.83),(233,16,.67),(307,26,.9),(360,15,.29),(403,17,.76)]:stream(*a)
    for a in [(7,12,.58,-1),(17,16,.95,1),(23,11,.69,1),(42,15,.77,-1),(52,21,1.13,1),(80,14,.54,-1),(94,21,.67,1),(103,13,.63,1),(117,11,.94,1,521),(121,10,.76,-1,598),(124,9,.76,1,641),(138,15,.78,-1),(151,15,.6,1),(162,17,.78,-1),(174,14,.54,1),(192,18,.83,1,726),(213,11,.8,-1),(220,14,1.18,-1),(229,11,.72,1,569),(238,13,.56,-1),(247,10,1.1,1,362),(262,18,1.03,-1),(271,20,1.54,1),(279,13,.94,1),(288,14,.71,-1,566),(299,18,.42,1,387),(306,12,.66,-1),(319,24,.91,1),(330,17,.72,-1),(354,15,.63,1),(377,10,.57,1,1750),(403,20,.74,-1),(414,21,1.02,1),(421,22,1.3,-1),(431,16,.68,1,638),(444,21,1.3,1),(452,19,1.18,-1),(462,12,.62,1),(472,21,.86,-1,514),(480,14,.58,1,682)]:passby(*a)
    for a in [(10,-.04,.61),(27,-.31,.4),(28,.38,.34),(125,.5,.41),(135,-.54,.44),(173,0,.28),(227,-.31,.45),(240,0,.63),(248,.1,.55),(280,0,.67),(289,.22,.48),(423,0,.43),(461,.1,.65),(466,-.3,.58),(479,.1,.54)]:tap(*a)
    for a in [(127,.08,.72),(131,.34,1.0),(138,.61,.75),(142,.56,.44),(171,.11,.33),(268,.35,.31),(280,.2,.39),(447,.1,.41),(462,.27,.51)]:chink(*a)
    dry=bus.copy()
    for t,g in [(37,.135),(61,.103),(87,.085),(135,.059),(205,.048),(287,.031),(400,.022)]:
        s=int(rate*t/1000)
        bus[s:]+=dry[:-s,::-1]*g
    fade=np.ones(n);fade[:180]=np.linspace(0,1,180);fade[-19500:]=np.linspace(1,0,19500)
    b=np.tanh(bus*2.88)*fade[:,None]
    with wave.open(filename,'wb') as fh:
        fh.setparams((2,2,rate,n,'NONE','NONE'))
        fh.writeframes((b*32766).astype('<i2').tobytes())
if __name__=='__main__':render_sound('temp/foley.wav')

