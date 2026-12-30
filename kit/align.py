# word timings without a transcript: match sentence ends to the pauses in the voice
import json,glob,os,subprocess,re,sys
name,status_file=sys.argv[1:3]; d=json.load(open(status_file))
m=d['media'][0]
subprocess.run(['curl','-sSf','-o',name+'.mp3',m['url']],check=True)
txt=re.sub(r'\[[^\]]*\]','',m['prompt']).split()
L=m['duration_secs']
o=subprocess.run(['ffmpeg','-hide_banner','-i',name+'.mp3','-af','silencedetect='+os.environ.get('SIL','-35dB:0.12')+'','-f','null','-'],capture_output=True,text=True).stderr
S=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',o)];E=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',o)]
P=[(a,b) for a,b in zip(S,E)]
head=P[0][1] if P and P[0][0]<.1 else 0
P=[p for p in P if p[0]>.1]; tail=P[-1][0] if P and P[-1][1]>L-.15 else L
P=[p for p in P if p[1]<L-.15]
# weight = spoken units: base letters, vowel signs counted less
def wt(w): return 1+sum(.25 if '\u0d3e'<=c<='\u0d4d' or c=='\u0d02' else 1 for c in w if c not in '.,?!')
W=[wt(w) for w in txt]; seg=[];c=[]
for i,w in enumerate(txt):
    c.append(i)
    if w[-1] in '.?!,': seg.append(c);c=[]
if c: seg.append(c)
sw=[sum(W[i] for i in s) for s in seg]
talk=tail-head-sum(b-a for a,b in P); rate=sum(W)/talk
n=len(seg);k=len(P); INF=1e9
# f[j][p]: segment j ends at pause p ; cost = duration mismatch, with a bonus for long pauses
def speech(a,b): return b-a-sum(y-x for x,y in P if x>=a and y<=b)
f=[[INF]*(k+1) for _ in range(n)];bk=[[None]*(k+1) for _ in range(n)]
for j in range(n):
    for p in range(k+1):
        end=tail if p==k else P[p][0]
        if (j==n-1)!=(p==k): continue
        for q in ([-1] if j==0 else range(p)):
            if j and f[j-1][q]>=INF: continue
            st=head if q<0 else P[q][1]
            e=sw[j]/rate; cost=(speech(st,end)-e)**2/e + (0 if j==0 else f[j-1][q]) - (0 if p==k else min(P[p][1]-P[p][0],.6)*1.5)
            if cost<f[j][p]: f[j][p]=cost;bk[j][p]=q
p=k;out=[None]*n
for j in range(n-1,-1,-1):
    q=bk[j][p]; out[j]=(head if q<0 else P[q][1], tail if p==k else P[p][0]); p=q
w=[]
for s,(a,b) in zip(seg,out):
    inner=[x for x in P if x[0]>=a and x[1]<=b]; sp=speech(a,b); t=sum(W[i] for i in s); u=0
    def at(u):
        x=a+u
        for y,z in inner:
            if x>=y-1e-6: x+=z-y
        return x
    for i in s:
        x=at(u/t*sp); u+=W[i]; w.append({'text':txt[i],'start':round(x,3),'end':round(min(at(u/t*sp),b),3)})
json.dump(w,open(name+'.json','w'),ensure_ascii=False)
print('duration',L,'pauses',k,'clauses',n)
for s,(a,b) in zip(seg,out): print(f"{s[0]:3d} {a:6.2f}-{b:6.2f} ratio {speech(a,b)/(sum(W[i] for i in s)/rate):.2f}",' '.join(txt[i] for i in s))
