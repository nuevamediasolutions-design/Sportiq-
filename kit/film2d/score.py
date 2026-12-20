# original orchestral score, no samples
import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
SR=44100;D=142.6;N=int(D*SR);rng=np.random.default_rng(4);L=np.zeros(N+SR*8);R=np.zeros(N+SR*8)
f=lambda m:440*2**((m-69)/12); T=lambda d:np.arange(int(d*SR))/SR
def fl(x,k,c,o=2):return sosfilt(butter(o,c,k,fs=SR,output='sos'),x)
def put(x,t,g=1,p=0):
    i=int(t*SR)
    if i<0 or i>=N:return
    n=min(len(x),len(L)-i);L[i:i+n]+=x[:n]*g*np.sqrt((1-p)/2);R[i:i+n]+=x[:n]*g*np.sqrt((1+p)/2)
saw=lambda fr,t,ph=0:2*((fr*t+ph)%1)-1
def env(t,d,a,r):return np.minimum(t/a,1)*np.clip((d+r-t)/r,0,1)
def strings(m,d,a=.5,c=1500,v=1):
    t=T(d+.7);vib=1+.0035*np.sin(2*np.pi*5.3*t+m)*np.minimum(t/.8,1);ph=np.cumsum(vib)/SR
    x=sum(saw(f(m)*k,ph,o) for k,o in((1,0),(1.0045,.3),(.9955,.6)))/3;return fl(x,'low',c)*env(t,d,a,.7)*v
def brass(m,d,c=1700):
    t=T(d+.25);x=sum(saw(f(m)*k,t) for k in(1,1.003,.997))/3;b=np.minimum(t/.08,1);y=fl(x,'low',c)*.7+fl(x,'low',600)*.5;return y*env(t,d,.05,.25)*(.75+.25*b)
def piano(m,d=2.2,v=1):
    t=T(d);x=sum(np.sin(2*np.pi*f(m)*h*(1+.0004*h*h)*t)*np.exp(-t*(1.4+h*.9))/h**1.35 for h in range(1,8));return x*np.minimum(t/.004,1)*.5*v
def accord(m,d):
    t=T(d+.12);x=sum(np.sign(np.sin(2*np.pi*f(m)*k*t))*.5+saw(f(m)*k,t)*.5 for k in(1,1.007))/2;return fl(x,'band',[300,2600])*env(t,d,.04,.12)*(1+.12*np.sin(2*np.pi*5.5*t))
def taiko(p=52,d=1.5,n=.5):
    t=T(d);return np.sin(2*np.pi*(p*t+p*.9*(1-np.exp(-t*20))/20))*np.exp(-t*4)+fl(rng.normal(size=len(t)),'low',420)*np.exp(-t*18)*n
def snare(d=.18):
    t=T(d);return (fl(rng.normal(size=len(t)),'band',[900,6000])*np.exp(-t*24)+np.sin(2*np.pi*190*t)*np.exp(-t*30)*.6)*.5
def cym(d=3.5):
    t=T(d);return fl(rng.normal(size=len(t)),'high',4200)*np.exp(-t*1.5)*.4
def riser(d):
    t=T(d);return fl(rng.normal(size=len(t)),'band',[700,6000])*(t/d)**2.6*.5
def bass(m,d):
    t=T(d+.1);return (np.sin(2*np.pi*f(m)*t)+.35*fl(saw(f(m),t),'low',350))*env(t,d,.02,.1)
def stac(m,c=2400):
    t=T(.24);return fl(sum(saw(f(m)*k,t) for k in(1,1.006,.994))/3,'low',c)*np.minimum(t/.005,1)*np.exp(-t*12)
def choir(m,d):
    t=T(d+.8);x=sum(saw(f(m)*k,t,o) for k,o in((1,0),(1.006,.4),(.994,.7)))/3;return (fl(x,'band',[500,900])+.6*fl(x,'band',[950,1300])+.25*fl(x,'band',[2400,2900]))*env(t,d,.7,.8)
def boom(t,g=1): put(taiko(44,2.4,.7),t,1.25*g);put(cym(),t,.5*g);put(taiko(70,1,.5),t,.5*g,.3)
def roll(t0,t1,g=.4):
    t=t0
    while t<t1: put(snare(),t,g*(.25+.75*((t-t0)/(t1-t0))**1.6),rng.uniform(-.3,.3));t+=.075
CH={'Am':(57,60,64,33),'F':(53,57,60,29),'C':(55,60,64,36),'G':(55,59,62,31),'Dm':(57,62,65,38),'Em':(55,59,64,28),'Bb':(58,62,65,34),'D':(57,62,66,38),'A':(57,61,64,33),'Bm':(59,62,66,35),'E':(56,59,64,28)}
def epic(t0,t1,prog,g=1,mel=None,b=.5,full=1):
    bar=4*b;q=0;t=t0
    while t<t1-.05:
        c=CH[prog[q%len(prog)]];d=min(bar,t1-t)
        for i,m in enumerate(c[:3]): put(strings(m+12,d,.12,2000),t,.17*g,(-.5,0,.5)[i]);put(brass(m,d),t,.12*g*full,(.4,-.2,.1)[i])
        put(bass(c[3]+12,d),t,.34*g);
        for i in range(16):
            if i*b/4<d: put(stac(c[[0,1,2,1][i%4]]+12),t+i*b/4,(.3 if i%4==0 else .17)*g,.4*(-1)**i)
        for i,v in((0,1),(3,.5),(6,.8),(8,.7),(11,.5),(14,.8)):
            if i*b/4<d: put(taiko(56 if i%8 else 48),t+i*b/4,.55*v*g*full,.2*(-1)**i)
        if mel:
            for s,m,l in mel[q%len(mel)]:
                if s*b<d: put(brass(m,l*b*.95,2300),t+s*b,.26*g,-.1);put(strings(m+12,l*b,.06,3200),t+s*b,.2*g,.2)
        t+=bar;q+=1
# 1 hook: pulse, kick, goal
for i in range(5): put(taiko(60),.12+i*.12,.16*(i+1))
put(riser(1.7),.68,.5);boom(.62,.8);boom(2.38,1.2)
M1=[[(0,76,1.5),(1.5,74,.5),(2,72,1),(3,74,1)],[(0,76,1),(1,79,1),(2,81,2)],[(0,79,1.5),(1.5,76,.5),(2,72,2)],[(0,74,2),(2,71,2)]]
epic(2.38,9.1,['Am','F','C','G'],.95,M1,.42)
t=9.15  # suspense
for m in(45,52,57): put(strings(m,4.1,1,700),t,.3,(-.3,0,.3)[[45,52,57].index(m)])
for i,tt in enumerate((1.5,1.62,1.74,1.86,1.98,2.1,2.22)): put(piano(76+[0,3,7,12,15,19,24][i]-12,1.8),t+tt,.4)
boom(11.4,.55);put(riser(1.6),12.05,.45);boom(13.68,1)
# 2 old Paris waltz 13.7-34.6
b=.46;pr=['Am','Dm','E','Am','F','C','E','Am'];w=[[(0,76,2),(2,77,1)],[(0,81,2),(2,77,1)],[(0,76,1),(1,74,1),(2,71,1)],[(0,72,3)],[(0,72,1),(1,77,1),(2,81,1)],[(0,79,2),(2,76,1)],[(0,74,1),(1,71,1),(2,68,1)],[(0,69,3)]]
q=0;t=14.6
while t<34.3:
    c=CH[pr[q%8]];put(bass(c[3]+12,b*.8),t,.28)
    for k in(1,2):
        for i,m in enumerate(c[:3]): put(piano(m,.6),t+k*b,.16,(-.3,0,.3)[i])
    dark=22.9<t<31.2
    for s,m,l in w[q%8]: put(accord(m-(12 if dark else 0),l*b*.92),t+s*b,.13 if not dark else .1,.15)
    for i,m in enumerate(c[:2]): put(strings(m,3*b,.2,900),t,.1,(-.5,.5)[i])
    t+=3*b;q+=1
put(riser(1.2),33.5,.35)
# 3 birth: rising strings, harp for each country, stamp
bar=2.06;t=34.7
for i,c in enumerate(['C','G','Am','F','C','G','F','G']):
    for j,m in enumerate(CH[c][:3]): put(strings(m,bar,.5,1200+i*130),t,.15+.012*i,(-.5,0,.5)[j]);put(strings(m+12,bar,.6,1500+i*130),t,.06+.014*i,(.5,0,-.5)[j])
    put(bass(CH[c][3]+12,bar),t,.2+.012*i)
    for k in range(8): put(piano(CH[c][[0,1,2,1][k%4]]+12+12*(k>3),1.6),t+k*bar/8,.17,.3*(-1)**k)
    t+=bar
for i,tt in enumerate((41.2,42.0,42.8,43.6,44.5,45.3,45.9)): put(piano([72,74,76,79,81,83,84][i],2.4),tt,.55);put(taiko(64,.8),tt,.4)
roll(49.6,51.62,.32);put(riser(1.6),50.1,.5);boom(51.7,1.3)
for m in(60,64,67,72): put(brass(m,2.5),51.72,.2);put(choir(m,2.5),51.72,.3)
# 4 dream 54.5-85.1
pr=['Am','F','C','G','Dm','Am','F','G'];t=54.4;bar=2.56;q=0
mel=[[(0,76,2),(2,72,2)],[(0,77,3),(3,76,1)],[(0,79,2),(2,76,2)],[(0,74,4)],[(0,77,2),(2,81,2)],[(0,84,3),(3,83,1)],[(0,81,2),(2,79,2)],[(0,83,4)]]
while t<84.9:
    c=CH[pr[q%8]];g=.55+.45*min(1,q/10);d=min(bar,85.1-t)
    for j,m in enumerate(c[:3]): put(strings(m,d,.7,1100+q*90),t,.15*g,(-.5,0,.5)[j]);put(choir(m+12,d),t,.13*g,(.4,0,-.4)[j])
    put(bass(c[3]+12,d),t,.2*g)
    for k in range(8): put(piano(c[[0,1,2,1,2,1,0,1][k]]+12+(12 if k in(3,4) else 0),2),t+k*bar/8,.2*g,.35*(-1)**k)
    if q>=1:
        for s,m,l in mel[(q-1)%8]: put(strings(m,l*bar/4,.15,2600),t+s*bar/4,.13*g+.02,.1)
    if q>=8:
        for k in(0,3,4,7): put(taiko(54),t+k*bar/8,.26)
    t+=bar;q+=1
roll(83.6,85.1,.3);put(riser(2.2),82.95,.5);boom(85.2,.9)
# 5 voyage and final
M2=[[(0,74,1),(1,78,1),(2,81,2)],[(0,83,1.5),(1.5,81,.5),(2,78,2)],[(0,79,1),(1,78,1),(2,76,1),(3,74,1)],[(0,76,2),(2,73,2)]]
epic(85.2,94.0,['D','Bm','G','A'],.78,M2,.55,.6)
t=94.0
for m in(45,57,61,64): put(strings(m,2.75,1.2,1300),t,.16)
roll(94.2,95.85,.42);boom(95.92,.75);put(riser(1),95.95,.6)
boom(96.95,1.5)
M3=[[(0,81,1.5),(1.5,78,.5),(2,86,2)],[(0,83,1),(1,81,1),(2,78,2)],[(0,79,1),(1,83,1),(2,86,1),(3,83,1)],[(0,85,2),(2,81,2)]]
epic(96.95,104.35,['D','Bm','G','A'],1.12,M3,.462);boom(101.9,.7)
for i in range(4):
    for m in CH[['D','Bm','G','A'][i]][:3]: put(choir(m+12,1.85),96.95+i*1.85,.24)
boom(104.4,.8)
# 6 today
epic(104.4,117.9,['G','D','Em','C'],.72,[[(0,78,1),(1,79,1),(2,83,2)],[(0,81,2),(2,78,2)],[(0,79,1.5),(1.5,78,.5),(2,76,2)],[(0,79,2),(2,81,2)]],.5,.45);boom(107.5,.6);boom(110.8,.6)
# 7 quiet memory
t=118.15
for i,c in enumerate(['G','Em']):
    for m in CH[c][:3]: put(strings(m,1.9,.5,900),t+i*1.9,.13)
    for k in range(6): put(piano(CH[c][k%3]+12+12*(k//3),2),t+i*1.9+k*.31,.27,.3*(-1)**k)
put(riser(1.4),120.55,.5);boom(121.97,1.1)
# 8 grand finale
epic(121.97,131.9,['D','A','Bm','G','D'],1.0,[[(0,81,1.5),(1.5,78,.5),(2,86,2)],[(0,85,1),(1,83,1),(2,81,2)],[(0,83,1.5),(1.5,81,.5),(2,78,2)],[(0,79,1),(1,81,1),(2,83,2)],[(0,86,4)]],.4975)
roll(130.8,132.3,.4);put(riser(1.4),130.95,.6);boom(132.35,1.5)
for m in(50,62,66,69,74,78): put(brass(m,1.4),132.35,.17);put(choir(m,1.6),132.35,.22)
# 9 sunset
t=133.6;bar=2.2
for i,c in enumerate(['G','D','A','D']):
    d=bar if i<3 else 2.6
    for j,m in enumerate(CH[c][:3]): put(strings(m,d,.5,1500),t,.17,(-.5,0,.5)[j]);put(strings(m+12,d,.6,1900),t,.1,(.5,0,-.5)[j])
    put(bass(CH[c][3]+12,d),t,.22)
    for k in range(8): put(piano(CH[c][[0,1,2,1][k%4]]+12+12*(k>3),2.4),t+k*bar/8,.24,.3*(-1)**k)
    for s,m,l in [[(0,83,2),(2,79,2)],[(0,81,4)],[(0,76,2),(2,79,2)],[(0,78,4)]][i]: put(strings(m,l*bar/4,.2,2800),t+s*bar/4,.15)
    t+=bar
x=np.stack([L,R]);ir_t=T(2.4);irs=[fl(rng.normal(size=len(ir_t)),'band',[200,5500])*np.exp(-ir_t*2.7) for _ in(0,1)]
wet=np.stack([fftconvolve(x[i],irs[i])[:x.shape[1]] for i in(0,1)]);wet/=np.abs(wet).max();x/=np.percentile(np.abs(x),99.9)
x=(x+wet*.75)[:,:N];k=int(1.6*SR);x[:,-k:]*=np.linspace(1,0,k)**1.2;x=np.tanh(x*.85)*.9
wavfile.write('audio/score.wav',SR,(x.T*32767).astype(np.int16))
