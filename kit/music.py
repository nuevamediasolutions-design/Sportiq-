# original background music for a reel: python3 music.py NAME  (reads NAME.json/.meta, writes NAME_music.wav)
import json,sys,numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
n=sys.argv[1];hits=[float(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 and sys.argv[2] else [];cheer=[float(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else []
SR=44100;D=json.load(open(n+'.meta'))['D'];N=int(D*SR);rng=np.random.default_rng(7)
bpm=112;b=60/bpm;L=np.zeros(N+SR*6);R=np.zeros(N+SR*6)
def put(x,t,g=1,pan=0):
    i=int(t*SR)
    if i<0 or i>=N:return
    L[i:i+len(x)]+=x[:len(L)-i]*g*(1-pan)**.5;R[i:i+len(x)]+=x[:len(R)-i]*g*(1+pan)**.5
def f(m):return 440*2**((m-69)/12)
def filt(x,kind,c,o=2):return sosfilt(butter(o,c,kind,fs=SR,output='sos'),x)
def t_(d):return np.arange(int(d*SR))/SR
def saw(fr,t):return 2*((fr*t)%1)-1
def kick(d=.5):
    t=t_(d);return np.sin(2*np.pi*(48*t+ 60*(1-np.exp(-t*28))/28*1.6))*np.exp(-t*8)
def tom(p=70,d=.7):
    t=t_(d);return np.sin(2*np.pi*(p*t+p*.5*(1-np.exp(-t*18))/18))*np.exp(-t*5.5)+filt(rng.normal(size=len(t)),'low',500)*np.exp(-t*25)*.5
def clap():
    t=t_(.28);x=filt(rng.normal(size=len(t)),'band',[900,4500]);e=np.exp(-t*20)
    for o in(.011,.023): e+=np.where(t>o,np.exp(-(t-o)*60),0)*.6
    return x*e*.6
def hat(d=.06):
    t=t_(d);return filt(rng.normal(size=len(t)),'high',7000)*np.exp(-t*70)*.5
def stac(m,d=.2):
    t=t_(d);x=sum(saw(f(m)*k,t) for k in(1,1.006,.994))/3;return filt(x,'low',2400)*np.minimum(t/.006,1)*np.exp(-t*13)
def pad(ms,d):
    t=t_(d+.4);x=sum(saw(f(m)*k,t+m*.01) for m in ms for k in(.997,1.003))/len(ms)/2
    return filt(x,'low',850)*np.minimum(t/.35,1)*np.clip((d+.4-t)/.4,0,1)
def horn(m,d):
    t=t_(d);x=sum(saw(f(m)*k,t) for k in(1,1.004))/2;return filt(x,'low',1300)*np.minimum(t/.05,1)*np.clip((d-t)/.15,0,1)
K,C,H,T1,T2=kick(),clap(),hat(),tom(62),tom(88)
ch=[(57,60,64,45),(53,57,60,41),(48+12,64,67,48),(55,59,62,43)]   # Am F C G
bar=4*b;nb=int(D/bar)+1;mel=[[69,72,76,74],[72,69,72,77],[76,79,76,72],[74,71,74,79]]
for q in range(nb):
    t0=q*bar;c=ch[q%4];sec=q%16;full=sec>=4 or q>=nb-4
    put(pad(c[:3],bar),t0,.32)
    s=t_(bar);put(filt(saw(f(c[3]-12),s),'low',260)*np.minimum(s/.02,1)*np.clip((bar-s)/.05,0,1),t0,.42)
    pat=[0,2,1,2,0,2,1,2]*2
    for i in range(16): put(stac(c[pat[i]]+12+(12 if full and i%8==6 else 0)),t0+i*b/4,.30 if i%4==0 else .2,.35*(-1)**i)
    put(K,t0,.95);put(K,t0+2.5*b,.7);put(T1,t0+1.5*b,.4,-.3);put(T2,t0+3.5*b,.35,.3)
    if full:
        put(C,t0+b,.5);put(C,t0+3*b,.5);put(K,t0+b*1.5,.4)
        for i in range(8): put(H,t0+i*b/2+b/4,.3,.2)
    if sec in(8,9,10,11,12,13,14,15):
        put(horn(mel[q%4][0],b*1.5),t0,.2);put(horn(mel[q%4][1],b*.5),t0+1.5*b,.18);put(horn(mel[q%4][2],b*1.5),t0+2*b,.2);put(horn(mel[q%4][3],b*.5),t0+3.5*b,.18)
    if q%4==3:
        for i in range(6): put(T1 if i%2 else T2,t0+bar-(6-i)*b/4,.25+.06*i,(-1)**i*.4)
def whoosh(t,d=.9):
    s=t_(d);put(filt(rng.normal(size=len(s)),'band',[500,5000])*(s/d)**3,t-d,.25)
for t in hits:
    whoosh(t);put(tom(45,1.6),t,1.3);s=t_(1.8);put(filt(rng.normal(size=len(s)),'high',3500)*np.exp(-s*3),t,.16)
for t in cheer:
    s=t_(4.2);e=np.minimum(s/.5,1)*np.clip((4.2-s)/2.4,0,1)
    for p in(-.6,.6): put(filt(rng.normal(size=len(s)),'band',[450,1900])*e*(1+.25*np.sin(2*np.pi*(3+p)*s)),t-.1,.5,p)
x=np.stack([L[:N],R[:N]],1);g=np.ones(N);k=int(1.8*SR);g[-k:]=np.linspace(1,0,k)**1.3
x*=g[:,None];x=np.tanh(x/np.percentile(np.abs(x),99.5)*.9)*.8
wavfile.write(n+'_music.wav',SR,(x*32767).astype(np.int16))
