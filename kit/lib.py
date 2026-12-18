import re,json,sys,subprocess,os,random
KIT=os.path.dirname(os.path.abspath(__file__))
def card(t,x,s='',st=''): return f'<div class="card a" data-t="{t}" style="{st}">{"<small>"+s+"</small>" if s else ""}{x}</div>'
def k(t,x): return f'<div class="k a" data-t="{t}">{x}</div>'
def h(t,x,size=108,c=''): return f'<div class="h a" data-t="{t}" style="font-size:{size}px;line-height:1.2;{"color:"+c if c else ""}">{x}</div>'
def num(t,x,size=290): return f'<div class="num a" data-t="{t}" style="font-size:{size}px">{x}</div>'
def st(t,n,l): return f'<div class="card a st" data-t="{t}"><b>{n}</b>{l}</div>'
def row(*c): return '<div class="row">'+''.join(c)+'</div>'
def vs(t,a,an,b,bn,t2=None,hi=None):
    c=lambda i:' style="color:ACC"' if hi==i else ''
    return f'<div class="row vs"><div class="a" data-t="{t}"><i{c(0)}>{a}</i>{an}</div><div class="a" data-t="{t2 or t}"><i{c(1)}>{b}</i>{bn}</div></div>'
def jersey(t,txt): return f'<div class="a" data-t="{t}" style="text-align:center"><svg width="560" height="560" viewBox="0 0 200 200"><path d="M62 18L20 42L6 88L38 98L44 80V188H156V80L162 98L194 88L180 42L138 18C128 34 72 34 62 18Z" fill="ACC"/><path d="M62 18C72 34 128 34 138 18L130 14C120 26 80 26 70 14Z" fill="#123a8c"/><path d="M6 88L38 98L40 90L9 80ZM194 88L162 98L160 90L191 80Z" fill="#123a8c"/><path d="M44 178H156V188H44Z" fill="#123a8c"/><path d="M156 80V188H140C150 150 150 110 148 70Z" fill="#000" opacity=".12"/><text x="100" y="146" text-anchor="middle" font-family="Anek Malayalam" font-weight="800" font-size="96" fill="#123a8c">{txt}</text></svg></div>'
def paper(t,stamp_t,txt): return f'<div style="position:relative;height:560px"><div class="a" data-t="{t}"><svg width="936" height="560" viewBox="0 0 936 560"><g transform="rotate(-4 468 280)"><rect x="230" y="30" width="480" height="500" fill="#fff"/><rect x="270" y="80" width="260" height="26" fill="#123a8c"/><g fill="#b9c3d8">'+''.join(f'<rect x="270" y="{140+i*38}" width="{[400,370,400,330,390,250][i]}" height="14"/>' for i in range(6))+f'</g><path d="M285 455c30-60 50 40 70-10s30 30 60-10" fill="none" stroke="#123a8c" stroke-width="7"/><path d="M520 455c20-50 50 30 70-16s20 26 60-6" fill="none" stroke="#123a8c" stroke-width="7"/><path d="M270 480H450M510 480H670" stroke="#888" stroke-width="4"/></g></svg></div><div class="a" data-t="{stamp_t}" style="position:absolute;left:200px;top:200px;width:540px"><div style="border:12px solid #e5232e;color:#e5232e;background:rgba(255,255,255,.88);font-size:76px;white-space:nowrap;font-weight:800;text-align:center;padding:22px 10px 0;line-height:1.25;transform:rotate(-12deg)">{txt}</div></div></div>'
def bar(t,full=1,total=12): return f'<div class="a" data-t="{t}" style="margin-top:34px;display:flex;gap:8px">'+''.join(f'<div style="flex:1;height:170px;background:{"ACC" if i<full else "rgba(255,255,255,.16)"}"></div>' for i in range(total))+'</div>'
def photo(t,file,h=620,credit=''):
    """a picture the channel owner put in kit/assets (never one taken from the web)"""
    import base64
    b=open(f'{KIT}/assets/{file}','rb').read(); kind='png' if file.lower().endswith('png') else 'jpeg'
    return f'<div class="a" data-t="{t}" style="margin-top:24px;height:{h}px;background:url(data:image/{kind};base64,{base64.b64encode(b).decode()}) center 20%/cover">'+(f'<small style="float:right;background:rgba(0,0,0,.6);font-size:26px;padding:6px 12px 0">{credit}</small>' if credit else '')+'</div>'
def build(name,pal,ball,tag,src,scenes,merge=None):
    """pal: bgdark,bgmid,bglight,accent,cardink ; scenes: list of (start_word_index, html)"""
    base=open(KIT+'/page_foot.html').read() if ball=='foot' else open(KIT+'/page_cric.html').read()
    old=['#04170f','#083c25','#0f6b3f','#c8ff3e','#052015'] if ball=='foot' else ['#17060a','#3d0a14','#7d1222','#ffb52e','#2a0810']
    s=base
    for i,(a,b) in enumerate(zip(old,pal)): s=s.replace(a,f'@@{i}@@')
    for i,b in enumerate(pal): s=s.replace(f'@@{i}@@',b)
    if ball=='foot': s=s.replace('#0a4a2c',pal[1])
    else: s=s.replace('#9a1a2e',pal[2]).replace('opacity:.55}','opacity:.4}')
    css='.st{text-align:center;font-size:54px;padding:34px 10px 20px}.st b{display:block;font-size:210px;line-height:1;font-weight:800;color:%s}.vs>div{flex:1;min-width:0;font-size:60px;font-weight:800;line-height:1.2;text-align:center}.vs i{display:block;font-style:normal;font-size:360px;line-height:1;letter-spacing:-10px}'%pal[2]
    if ball!='foot': s=s.replace('</style>',css+'</style>',1)
    s=re.sub(r'<div class="tag">[^<]*</div>',f'<div class="tag">{tag}</div>',s)
    s=re.sub(r'ഉറവിടം: [^<]*',f'ഉറവിടം: {src} · AI ശബ്ദം',s)
    w=json.load(open(name+'.json')); end=w[-1]['end']; D=round(end+1.6,1)
    T=lambda i:w[i]['start']
    H='';n=len(scenes)
    for q,(i,fn) in enumerate(scenes):
        a=0 if q==0 else round(T(i)-.04,3); b=999 if q==n-1 else round(T(scenes[q+1][0])-.04,3)
        H+=f'<div class="sc" data-s="{a}" data-e="{b}">{fn(T)}</div>\n'
    H=H.replace('ACC',pal[3])
    i=s.index('<div class="sc"');j=s.index('<div id="cap">'); s=s[:i]+H+s[j:]
    toks=[[x['text'],x['start']] for x in w]
    for idx,(cnt,txt) in sorted((merge or {}).items(),reverse=True): toks[idx:idx+cnt]=[[txt,toks[idx][1]]]
    G=[[]];c=0
    for t,u in toks:
        if G[-1] and c+len(t)>17: G.append([]);c=0
        G[-1].append([t,u]);c+=len(t)
        if t[-1] in '.,!?': G.append([]);c=0
    G=[g for g in G if g]
    a=s.index('const C=');b=s.index('const $='); s=s[:a]+'const C='+json.dumps(G,ensure_ascii=False)+';\n'+s[b:]
    s=re.sub(r'D=[\d.]+,',f'D={D},',s,1); s=re.sub(r"\n \$\('#n'\)[^\n]*",'',s)
    open(name+'.html','w').write(s)
    sm=[round(float(x)-.12,2) for x in re.findall(r'data-s="([\d.]+)"',s)[1:]]+[round(end,2)]
    json.dump({'D':D,'samples':sm},open(name+'.meta','w'))

def stadium(name,crowd_colours):
    """call after build(): drawn floodlit stadium instead of the ball; crowd_colours = list of 5-7 colours"""
    random.seed(4); s=open(name+'.html').read()
    crowd=''
    for r in range(17):
        y=1010+r*27; 
        for i in range(52):
            x=i*21.5+(r%2)*10+random.uniform(-3,3); yy=y+70*((x-540)/540)**2*-1
            c=random.choice(crowd_colours)
            crowd+=f'<circle cx="{x:.0f}" cy="{yy:.0f}" r="{8+r*.12:.1f}" fill="{c}" opacity="{.35+random.random()*.5:.2f}"/>'
    def lamp(x): return f'<rect x="{x-7}" y="740" width="14" height="260" fill="#16346f"/><rect x="{x-80}" y="690" width="160" height="66" fill="#16346f"/>'+''.join(f'<circle cx="{x-60+i*30}" cy="{708+j*30}" r="11" fill="#fffbe0"/>' for i in range(5) for j in range(2))
    st=f'''<svg id="ball" viewBox="0 0 1080 1920" style="left:0;top:0;width:1080px;height:1920px;opacity:.42"><defs><linearGradient id="bm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fffbe0" stop-opacity=".5"/><stop offset="1" stop-color="#fffbe0" stop-opacity="0"/></linearGradient></defs>
    {lamp(130)}{lamp(950)}<path d="M0 930Q540 1050 1080 930V1500H0Z" fill="#0a1c48"/>{crowd}<path d="M0 1470H1080V1920H0Z" fill="#14702f"/>{''.join(f'<path d="M{-400+i*320} 1920L{220+i*107} 1470H{273+i*107}L{-240+i*320} 1920Z" fill="#1b8a3b"/>' for i in range(6))}<path d="M0 1500H1080M540 1500V1920" stroke="#fff" stroke-width="5"/><ellipse cx="540" cy="1720" rx="330" ry="110" fill="none" stroke="#fff" stroke-width="5"/>
    <path class="bm" d="M130 720L420 1920H-160Z" fill="url(#bm)"/><path class="bm" d="M950 720L1240 1920H660Z" fill="url(#bm)"/></svg>'''
    s=re.sub(r'<svg id="ball".*?</svg>',lambda m:st,s,count=1,flags=re.S)
    s=re.sub(r"\$\('#ball'\)\.style\.transform=[^\n]*","$('#ball').style.transform=`scale(${1.02+.0012*t}) translateY(${-t*.4}px)`;document.querySelectorAll('.bm').forEach((b,i)=>{b.style.transformOrigin=(i?950:130)+'px 720px';b.style.transform=`rotate(${(i?-1:1)*7*Math.sin(t*.6)}deg)`});",s,count=1)
    open(name+'.html','w').write(s)
