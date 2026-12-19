# python3 get.py NAME STATUS : mp3 via align.py, real word timings when the status has them
import json,sys,subprocess
n,f=sys.argv[1:3];subprocess.run(['python3','align.py',n,f],stdout=open('al_'+n,'w'))
w=[x for x in json.load(open(f))['media'][0].get('words',[]) if x.get('type')=='word']
if w:
    i=next(k for k,x in enumerate(w) if x['text'].endswith(']'));w=w[i+1:]
    json.dump([{k:x[k] for k in('text','start','end')} for x in w],open(n+'.json','w'),ensure_ascii=False)
w=json.load(open(n+'.json'));print(len(w),w[-1]['end']);print(' '.join(f"{i}:{x['text']}" for i,x in enumerate(w)))
