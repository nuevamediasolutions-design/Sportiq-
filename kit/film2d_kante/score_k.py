exec(open('score_head.py').read())
# all times are video time (voice +0.3)
def sadbar(t,c,bar,pv=.26,sv=.12,lo=1,arp=8,oct_=0):
    for j,m in enumerate(CH[c][:3]): put(strings(m+oct_,bar,.9,1100),t,sv,(-.5,0,.5)[j])
    if lo: put(strings(CH[c][3]+12,bar,.8,600),t,sv*1.3)
    for k in range(arp): put(piano(CH[c][[0,1,2,1][k%4]]+12+12*(k>=arp//2),2.6,.8),t+k*bar/arp,pv,.3*(-1)**k)
def mel(t,notes,bar,g=.2,inst='piano'):
    for s,m,l in notes:
        if inst=='piano': put(piano(m,2.8),t+s*bar/4,g,.1)
        else: put(strings(m,l*bar/4,.25,2600),t+s*bar/4,g,.1)
# 0 hook (0-6.6): lonely piano motif, swell into the cup line
bar=3.2;t=.3
for i,c in enumerate(['Am','F']): sadbar(t+i*bar,c,bar,.24,.08,arp=4)
mel(.3,[(0,76,1),(1,74,1),(2,72,2)],bar,.22);mel(.3+bar,[(0,72,1),(1,71,1),(2,69,2)],bar,.22)
put(riser(1.8),3.9,.35)
for m in (45,57,64,69,72): put(choir(m,2.6),5.8,.2);put(strings(m,2.6,.3,2200),5.8,.12)
put(taiko(44,2.4,.5),5.8,.7);put(cym(),5.8,.25)
# 1 childhood (6.6-25.4): slow sad progression
t=6.6;prog=['Am','F','C','G','Am','F','Dm','E']
M=[[(0,76,2),(2,77,1),(3,76,1)],[(0,72,4)],[(0,72,2),(2,74,1),(3,76,1)],[(0,74,4)],[(0,76,2),(2,79,2)],[(0,77,2),(2,76,2)],[(0,74,2),(2,72,2)],[(0,71,4)]]
for i,c in enumerate(prog):
    if t>=25.3:break
    sadbar(t,c,min(bar,25.4-t),.24,.12);mel(t,M[i],bar,.2);t+=bar
# 2 father (25.4-28.2): almost silent, single low notes
put(strings(45,3,.6,500),25.5,.22);put(piano(57,3.5),25.6,.3);put(piano(64,3.2),26.6,.22);put(piano(60,3),27.4,.2)
# 3 rejection (28.4-36.6): darker, heartbeat
t=28.4
for i,c in enumerate(['Dm','Am','E','Am']):
    d=min(2.05,36.6-t);sadbar(t,c,d,.2,.13,arp=4,oct_=-12)
    t+=d
for k in range(10): put(taiko(48,.6,.1),28.4+k*.82,.28);put(taiko(46,.6,.1),28.4+k*.82+.22,.18)
put(stac(81,3000),31.6,.25);put(stac(76,3000),31.75,.18)
# 4 rise (36.6-48.9): hopeful pulse building
t=36.8;prog=['F','C','G','Am','F','C','G','G']
for i,c in enumerate(prog):
    if t>=48.8:break
    d=min(1.55,48.9-t);g=.6+.4*i/len(prog)
    for j,m in enumerate(CH[c][:3]): put(strings(m+12,d,.2,1800),t,.11*g,(-.5,0,.5)[j])
    put(bass(CH[c][3]+12,d),t,.22*g)
    for k in range(8): put(stac(CH[c][[0,1,2,1][k%4]]+12),t+k*d/8,.14*g,.4*(-1)**k)
    if i>=4:
        for k in range(4): put(taiko(56),t+k*d/4,.25*g)
    t+=d
roll(47.3,48.9,.35);put(riser(3),46,.5)
# 5 "but on the pitch..." small pause then triumph at 'champions'
for k in range(6): put(taiko(60,.6,.2),48.9+k*.6,.2+k*.05)
put(riser(2.2),50.5,.6);boom(52.7,1.2)
epic(52.7,64.4,['C','G','Am','F'],.9,[[(0,79,1.5),(1.5,77,.5),(2,76,2)],[(0,74,2),(2,79,2)],[(0,76,1.5),(1.5,74,.5),(2,72,2)],[(0,77,2),(2,76,2)]],.45,.7)
boom(56,.5);boom(61.4,.5)
# 6 world cup (64.6-71.6): biggest
put(riser(1.6),63,.6);boom(64.6,1.5)
for m in (48,60,64,67,72,76): put(choir(m,3),64.6,.2)
epic(64.6,71.5,['C','F','G','C'],1.05,[[(0,84,2),(2,83,1),(3,81,1)],[(0,81,2),(2,77,2)],[(0,79,2),(2,83,2)],[(0,84,4)]],.45,1)
boom(67.6,.8)
# 7 shy (71.6-75.1): gentle major piano
t=71.6
for i,c in enumerate(['F','C']): sadbar(t+i*1.75,c,1.75,.22,.1,arp=6)
mel(71.6,[(0,81,1),(1,79,1),(2,77,2)],1.75,.2);mel(73.35,[(0,76,1),(1,77,1),(2,79,2)],1.75,.2)
# 8 UCL (75.1-82.1)
put(riser(1.2),73.9,.5);boom(75.1,1.1)
epic(75.1,82,['Am','F','C','G'],.9,[[(0,81,2),(2,79,2)],[(0,77,2),(2,76,2)],[(0,79,1.5),(1.5,77,.5),(2,76,2)],[(0,74,4)]],.45,.85)
boom(79.4,.7)
# 9 joke (82.1-88): playful pizzicato
t=82.1
for i,c in enumerate(['C','G','Am','G']):
    for k in range(6): put(stac(CH[c][k%3]+12+12*(k%2),3200),t+i*1.45+k*.24,.18,.4*(-1)**k)
    put(bass(CH[c][3]+12,1.4),t+i*1.45,.18)
put(stac(88,3500),87.1,.3);put(taiko(60,.8,.2),87.1,.4)
# 10 emotional finale (88-99.4)
t=88;bar=2.6
for i,c in enumerate(['F','G','Em','Am','F']):
    d=bar if i<4 else 99.4-t-.2
    for j,m in enumerate(CH[c][:3]): put(strings(m,d,.6,1500),t,.16,(-.5,0,.5)[j]);put(strings(m+12,d,.7,2000),t,.09,(.5,0,-.5)[j])
    put(bass(CH[c][3]+12,d),t,.2)
    for k in range(8): put(piano(CH[c][[0,1,2,1][k%4]]+12+12*(k>3),2.6),t+k*bar/8,.22,.3*(-1)**k)
    for s,m,l in [[(0,81,2),(2,79,2)],[(0,79,2),(2,74,2)],[(0,76,4)],[(0,72,2),(2,76,2)],[(0,77,4)]][i]: put(strings(m,l*bar/4,.25,2800),t+s*bar/4,.15)
    t+=bar
x=np.stack([L,R]);ir_t=T(2.6);irs=[fl(rng.normal(size=len(ir_t)),'band',[200,5500])*np.exp(-ir_t*2.5) for _ in(0,1)]
wet=np.stack([fftconvolve(x[i],irs[i])[:x.shape[1]] for i in(0,1)]);wet/=np.abs(wet).max();x/=np.percentile(np.abs(x),99.9)
x=(x+wet*.8)[:,:N];k=int(2*SR);x[:,-k:]*=np.linspace(1,0,k)**1.2;x=np.tanh(x*.85)*.9
wavfile.write('audio/score.wav',SR,(x.T*32767).astype(np.int16))
