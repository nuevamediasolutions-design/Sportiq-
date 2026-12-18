import sys,json,subprocess,os
from playwright.sync_api import sync_playwright
n,mode=sys.argv[1:3];m=json.load(open(n+'.meta'))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--allow-file-access-from-files'])
    g=b.new_page(viewport={'width':1080,'height':1920});g.goto(f'file://{os.getcwd()}/{n}.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(500)
    if mode=='test':
        # report anything past the side margins or into the caption area
        fs=[]
        for i,t in enumerate(m['samples']):
            g.evaluate(f'seek({t})');f=f'{n}_{i}.jpg';g.screenshot(path=f,type='jpeg',quality=85);fs+=['-i',f]
            o=g.evaluate('''()=>[...document.querySelectorAll('.sc')].filter(s=>s.style.display=='block').flatMap(s=>[...s.querySelectorAll('.a')]).map(a=>{const r=document.createRange();r.selectNodeContents(a);const q=r.getBoundingClientRect();return [a.textContent.slice(0,14),Math.round(q.right),Math.round(q.bottom)]}).filter(x=>x[1]>1030||x[2]>1335)''')
            if o: print(n,t,o)
        k=len(m['samples'])
        subprocess.run(['ffmpeg','-y','-loglevel','error',*fs,'-filter_complex',''.join(f'[{i}]scale=330:-1[v{i}];' for i in range(k))+''.join(f'[v{i}]' for i in range(k))+f'hstack={k}',n+'_sheet.jpg'])
    else:
        f=subprocess.Popen(f'ffmpeg -y -loglevel error -f image2pipe -framerate 30 -c:v mjpeg -i - -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p {n}_tmp.mp4'.split(),stdin=subprocess.PIPE)
        for i in range(round(m['D']*30)):
            g.evaluate(f'seek({i/30})');f.stdin.write(g.screenshot(type='jpeg',quality=92))
        f.stdin.close();assert f.wait()==0
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',n+'_tmp.mp4','-i',n+'.mp3','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-14:TP=-1.5:LRA=11,apad,aresample=48000','-ac','2','-c:a','aac','-b:a','192k','-t',str(m['D']),'-movflags','+faststart',n+'.mp4'],check=True)
        print(n,'done')
    b.close()
