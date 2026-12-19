from lib import *
import sys,glob,os
F=sys.argv[1]
w=[x for x in json.load(open(F))['media'][0]['words'] if x.get('type')=='word']
i=next(n for n,x in enumerate(w) if x['text'].endswith(']')); w=w[i+1:]
ref=json.load(open('ipl.json'))
assert [x['text'] for x in w]==[x['text'] for x in ref] or print([ (a['text'],b['text']) for a,b in zip(w,ref) if a['text']!=b['text']][:5],len(w),len(ref))
print('max difference from pauses',max(abs(a['start']-b['start']) for a,b in zip(w,ref)))
json.dump([{'text':x['text'],'start':x['start'],'end':x['end']} for x in w],open('ipl.json','w'),ensure_ascii=False)
R='<span style="color:ACC">'
P='M62 18L20 42L6 88L38 98L44 80V188H156V80L162 98L194 88L180 42L138 18C128 34 72 34 62 18Z'
def js(c,t,txt,w=440,fg='#fff',dim=False):
    return f'<svg width="{w}" height="{w}" viewBox="0 0 200 200" style="{"opacity:.55" if dim else ""}"><path d="{P}" fill="{c}"/><path d="M62 18C72 34 128 34 138 18L130 14C120 26 80 26 70 14ZM6 88L38 98L40 90L9 80ZM194 88L162 98L160 90L191 80ZM44 178H156V188H44Z" fill="{t}"/><path d="M156 80V188H140C150 150 150 110 148 70Z" fill="#000" opacity=".15"/><text x="100" y="138" text-anchor="middle" font-family="Anek Malayalam" font-weight="800" font-size="{64 if len(txt)<4 else 46}" fill="{fg}">{txt}</text></svg>'
def one(t,*a,w=520): return f'<div class="a" data-t="{t}" style="text-align:center;margin-top:6px">{js(*a,w)}</div>'
MI=('#0b5fb3','#e8c25a');DC=('#1f4fc4','#e0312f');KKR=('#4a2a7f','#e0b84c');LSG=('#18a0c9','#f07d2b');SRH=('#f26a21','#1b1b1b');KL=('#0f7a4a','#f2d24a')
def gavel(t): return f'<div class="a" data-t="{t}" style="text-align:center;margin-top:20px"><svg width="820" height="500" viewBox="0 0 410 250"><g transform="rotate(-24 190 110)"><rect x="196" y="98" width="200" height="22" rx="10" fill="#c98a4b"/><rect x="130" y="52" width="92" height="114" rx="8" fill="#8a4f22"/><rect x="120" y="42" width="112" height="24" rx="8" fill="ACC"/><rect x="120" y="152" width="112" height="24" rx="8" fill="ACC"/></g><rect x="96" y="214" width="190" height="26" rx="8" fill="#8a4f22"/><rect x="116" y="200" width="150" height="18" rx="6" fill="#c98a4b"/><g stroke="ACC" stroke-width="7" stroke-linecap="round"><path d="M70 190L38 172M64 214H26M312 190L342 170M320 216H358"/></g></svg></div>'
def stamp(t,x,c='#e5232e'): return f'<div class="a" data-t="{t}" style="text-align:center;margin-top:-95px;margin-bottom:34px;position:relative"><span style="display:inline-block;border:11px solid {c};color:{c};background:rgba(255,255,255,.92);font-size:92px;font-weight:800;line-height:1.2;padding:18px 34px 0;transform:rotate(-9deg)">{x}</span></div>'
def bars(t1,t2): return ''.join(f'<div class="a" data-t="{t}" style="margin-top:26px"><div style="width:{w}px;background:{c};color:{f};font-size:76px;font-weight:800;padding:26px 26px 6px;line-height:1.2;white-space:nowrap">{x}</div><div style="font-size:42px;font-weight:700;margin-top:8px">{l}</div></div>' for t,w,c,f,x,l in ((t1,930,'rgba(255,255,255,.2)','#fff','₹28 കോടി','മുംബൈ മുടക്കുന്നത്'),(t2,598,'ACC','#1a1030','₹18 കോടി','പതിരാനയ്ക്ക് കിട്ടുന്നത്')))
def nine(t,t0): return f'<div class="a" data-t="{t}" style="display:grid;grid-template-columns:repeat(3,1fr);justify-items:center;margin-top:8px">'+''.join(js(*KL,'?',250) for _ in range(9))+'</div>'
def nm(t,x): return f'<div class="card a" data-t="{t}" style="display:flex;justify-content:space-between;align-items:center;font-size:64px;margin-top:16px;padding-top:26px"><span>{x}</span><span style="font-size:40px;background:#e5232e;color:#fff;padding:10px 18px 2px">UNSOLD</span></div>'
build('ipl',['#0d0824','#2a1259','#6a1f7a','#ffc629','#1d0f3d'],'cric','IPL 2027 · മിനി ലേലം','ESPNcricinfo, Onmanorama, Khel Now',[
 (0,lambda T:num(0,'₹28 കോടി',172)+gavel(0)),
 (2,lambda T:k(T(2),'IPL ലേല ചരിത്രത്തിലെ')+h(T(5),f'ഏറ്റവും<br>{R}വലിയ വില</span>',170)+card(T(8),'ശ്രീലങ്കൻ പേസർ','വാങ്ങിയത്')),
 (12,lambda T:h(T(12),'മതീഷ പതിരാന',118)+one(T(14),*MI,'MI')+stamp(T(15),'₹28 കോടി')),
 (17,lambda T:k(T(17),'പഴയ റെക്കോർഡ്')+h(T(18),'ഋഷഭ് പന്ത്',150)+num(T(20),'₹27 കോടി',180)),
 (23,lambda T:h(T(23),f'പക്ഷേ ഒരു<br>{R}ട്വിസ്റ്റ്!</span>',158)),
 (26,lambda T:bars(T(26),T(28))+card(T(31),'വിദേശ താരങ്ങൾക്കുള്ള പരിധി','കാരണം','font-size:60px')),
 (39,lambda T:h(T(42),'സോണി ബേക്കർ',112)+one(T(39),*DC,'DC')+stamp(T(40),'₹24 കോടി')),
 (45,lambda T:h(T(45),'ബെൻ സ്റ്റോക്സ്',108)+one(T(45),*KKR,'KKR')+stamp(T(47),'₹14 കോടി')+k(T(50),'2023-ന് ശേഷം ആദ്യ IPL')),
 (56,lambda T:h(T(56),f'ശരിക്കും<br>{R}ഞെട്ടിച്ച കഥ</span>',146)),
 (60,lambda T:k(T(60),'20 വയസ്സ് · ഡൽഹി · വിക്കറ്റ് കീപ്പർ')+h(T(65),'സിദ്ധാർഥ് ജൂൻ',108)+card(T(67),'₹30 ലക്ഷം','അടിസ്ഥാന വില','font-size:110px')),
 (71,lambda T:h(T(71),'വിറ്റുപോയത്',100)+one(T(71),*LSG,'LSG')+stamp(T(72),'₹19.75 കോടി')+k(T(76),'ഇന്ത്യക്ക് കളിച്ചിട്ടില്ലാത്ത താരത്തിന് റെക്കോർഡ്')),
 (85,lambda T:k(T(85),'ആന്ധ്ര · ലെഗ് സ്പിന്നർ')+h(T(88),'യശ്വന്ത്',140)+one(T(88),*SRH,'SRH',w=480)+stamp(T(89),'₹15.25 കോടി')),
 (93,lambda T:h(T(93),f'കേരളത്തിന്<br>{R}നിരാശ</span>',134)),
 (96,lambda T:h(T(97),'9 മലയാളികൾ',126)+nine(T(96),0)+stamp(T(100),'വിറ്റത് 0').replace('margin-top:-95px','margin-top:-170px')),
 (101,lambda T:nm(T(101),'വിഘ്നേഷ് പുത്തൂർ')+nm(T(103),'സൽമാൻ നിസാർ')+nm(T(105),'രോഹൻ കുന്നുമ്മൽ')+nm(T(107),'മു. അസ്ഹറുദ്ദീൻ')),
 (112,lambda T:k(T(112),'മുഷ്താഖ് അലി ട്രോഫി')+num(T(115),'20',290)+h(T(116),'വിക്കറ്റുകൾ',84)+nm(T(117),'എം.ഡി. നിധീഷ്')),
 (119,lambda T:k(T(119),'IPL 2027 · കേരളത്തിൽ നിന്ന്')+h(T(123),'രണ്ടുപേർ മാത്രം',112)+card(T(125),'സഞ്ജു സാംസൺ')+card(T(127),'വിഷ്ണു വിനോദ്')),
 (129,lambda T:num(T(131),'68',300)+h(T(132),'താരങ്ങൾ',100)+card(T(133),'₹223.25 കോടി','ആകെ ചെലവ്','font-size:110px')),
 (137,lambda T:h(T(137),'ആരെയാണ്<br>വിട്ടുകളയരു-<br>തായിരുന്നത്?',116,'ACC')+card(T(142),'കമന്റ് ചെയ്യൂ<small>ഫോളോ: @sportiq_24</small>','','font-size:76px'))])
