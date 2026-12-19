from lib import *
P='M62 18L20 42L6 88L38 98L44 80V188H156V80L162 98L194 88L180 42L138 18C128 34 72 34 62 18Z'
import itertools;N=itertools.count()
def sh(kind,n='',w=440):
    q=f'j{next(N)}'
    d=f'<clipPath id="{q}"><path d="{P}"/></clipPath>'
    if kind=='b': f=f'<g clip-path="url(#{q})"><rect width="200" height="200" fill="#1c3f94"/>'+''.join(f'<rect x="{x}" width="20" height="200" fill="#a5123a"/>' for x in (10,50,90,130,170))+'</g>';c='#ffd23f';e='#0c1f55'
    else: f=f'<path d="{P}" fill="#f7f7fb"/><path d="M6 88L38 98L40 90L9 80ZM194 88L162 98L160 90L191 80ZM44 178H156V188H44Z" fill="#d9a520"/>';c='#1b2350';e='#fff'
    return f'<svg width="{w}" height="{w}" viewBox="0 0 200 200">{d}{f}<path d="M156 80V188H140C150 150 150 110 148 70Z" fill="#000" opacity=".12"/><text x="100" y="146" text-anchor="middle" font-family="Anek Malayalam" font-weight="800" font-size="{92 if len(str(n))<3 else 66}" fill="{c}" stroke="{e}" stroke-width="3" paint-order="stroke">{n}</text></svg>'
def one(t,kind,n,w=600): return f'<div class="a" data-t="{t}" style="text-align:center;margin-top:10px">{sh(kind,n,w)}</div>'
def duo(t1,a,t2,b): return f'<div style="display:flex;justify-content:space-between;margin:10px -10px 0"><div class="a" data-t="{t1}">{sh("w",a,470)}</div><div class="a" data-t="{t2}">{sh("b",b,470)}</div></div>'
def names(t): return f'<div class="a" data-t="{t}" style="display:flex;justify-content:space-around;font-size:56px;font-weight:800"><span>റയൽ</span><span>ബാഴ്സ</span></div>'
corner=lambda t:f'<div class="a" data-t="{t}" style="text-align:center"><svg width="760" height="520" viewBox="0 0 380 260"><path d="M0 260L190 120L380 260Z" fill="#1b8a3b"/><path d="M0 260L190 120L380 260" fill="none" stroke="#fff" stroke-width="7"/><path d="M150 152A48 34 0 0 0 232 152" fill="none" stroke="#fff" stroke-width="6"/><path d="M190 124V20" stroke="#eee" stroke-width="7"/><path d="M190 20L262 42L190 66Z" fill="ACC"/><circle cx="196" cy="166" r="13" fill="#fff" stroke="#222" stroke-width="3"/><g fill="none" stroke="#fff" stroke-width="4" stroke-dasharray="9 8" opacity=".75"><path d="M340 10Q300 70 262 128"/><path d="M40 10Q70 80 120 134"/></g><rect x="326" y="0" width="16" height="36" rx="5" fill="#7fb38a" transform="rotate(30 334 18)"/><circle cx="38" cy="12" r="9" fill="#ddd"/></svg></div>'
R='<span style="color:ACC">'

def fans(t):
    g=''
    for r,(n,y,x0) in enumerate([(6,70,50),(5,150,80)]):
        for c in range(n):
            x=x0+c*60;sk=['#e9b48c','#c98d62','#f0c6a4'][(c+r)%3];hr=['#2a1a12','#4a2c18','#111'][(c*2+r)%3]
            g+=f'<g transform="translate({x} {y})"><path d="M-15 24Q-30 4 -9 -38M15 24Q30 4 9 -38" fill="none" stroke="{sk}" stroke-width="8" stroke-linecap="round"/><ellipse cx="-5" cy="-42" rx="6" ry="10" fill="{sk}" transform="rotate(14 -5 -42)"/><ellipse cx="5" cy="-42" rx="6" ry="10" fill="{sk}" transform="rotate(-14 5 -42)"/><path d="M-21 100V34Q-21 18 0 18Q21 18 21 34V100Z" fill="#f7f7fb" stroke="#c9cbe0" stroke-width="1.5"/><path d="M-7 18L0 27L7 18Z" fill="#d9a520"/><circle r="13" cy="4" fill="{sk}"/><path d="M-13 3A13 13 0 0 1 13 3Q6 -4 0 -3Q-8 -4 -13 3Z" fill="{hr}"/><path d="M-5 10Q0 15 5 10" fill="none" stroke="#5a2a1a" stroke-width="2"/></g>'
    return f'<div class="a" data-t="{t}" style="text-align:center;margin-top:20px"><svg width="900" height="560" viewBox="0 0 400 248">{g}</svg></div>'
def run(t,t2): return f'<div style="position:relative;width:936px;height:600px"><div class="a" data-t="{t}" style="position:absolute;left:0;top:0"><svg width="936" height="600" viewBox="0 0 468 300"><rect width="468" height="300" rx="6" fill="#1b8a3b"/><path d="M8 8H460V292H8ZM234 8V292M460 80H388V220H460M460 115H430V185H460M8 80H80V220H8" fill="none" stroke="#fff" stroke-width="4"/><circle cx="234" cy="150" r="42" fill="none" stroke="#fff" stroke-width="4"/></svg></div><div class="a" data-t="{t2}" style="position:absolute;left:0;top:0"><svg width="936" height="600" viewBox="0 0 468 300"><path d="M190 40Q300 -14 372 50T446 142" fill="none" stroke="ACC" stroke-width="9" stroke-dasharray="16 9"/><circle cx="446" cy="146" r="12" fill="#fff" stroke="#222" stroke-width="3"/><circle cx="190" cy="40" r="20" fill="#fff" stroke="#1b2350" stroke-width="4"/><text x="190" y="49" text-anchor="middle" font-size="24" font-weight="800" fill="#1b2350">11</text></svg></div></div>'
build('clasico',['#070a22','#171b52','#5b1440','#ffc629','#14183f'],'foot','എൽ ക്ലാസിക്കോ · കഥ','Wikipedia, GOAL, ESPN, fcbarcelona.com',[
 (0,lambda T:h(0,f'റയൽ {R}×</span> ബാഴ്സ',122)+duo(T(3),107,T(7),106)+names(T(3))),
 (9,lambda T:k(T(9),'124 വർഷം, 265 കളികൾ')+h(T(9),f'വ്യത്യാസം<br>{R}ഒരേയൊരു ജയം</span>',106)),
 (12,lambda T:h(T(12),f'എൽ<br>{R}ക്ലാസിക്കോ</span>',158)),
 (15,lambda T:k(T(15),'ആദ്യ കളി · 1902 മെയ് 13')+vs(T(21),'3','ബാഴ്സലോണ','1','മാഡ്രിഡ്',T(23),0)),
 (25,lambda T:k(T(25),'1943 · കോപ്പ സെമിഫൈനൽ')+vs(T(28),'11','റയൽ','1','ബാഴ്സ',T(30),0)),
 (32,lambda T:k(T(32),'1953 · രണ്ടു ക്ലബ്ബും പോരടിച്ചത്')+h(T(33),f'ആൽഫ്രെഡോ<br>{R}ഡി സ്റ്റെഫാനോ</span>',124)+one(T(40),'w',9,500)),
 (43,lambda T:k(T(43),'2000 · ഞെട്ടിച്ച കൂടുമാറ്റം')+h(T(46),'ലൂയിസ് ഫിഗോ',122)+f'<div style="display:flex;align-items:center;justify-content:space-between;margin:10px -10px 0"><div class="a" data-t="{T(44)}">{sh("b",7,400)}</div><div class="a" data-t="{T(48)}" style="font-size:120px;font-weight:800;color:ACC">→</div><div class="a" data-t="{T(48)}">{sh("w",10,400)}</div></div>'),
 (50,lambda T:k(T(50),'2002 നവംബർ · ക്യാമ്പ് നൗ')+h(T(55),'ഫിഗോയുടെ കോർണർ',112)+corner(T(55))),
 (58,lambda T:k(T(58),'ഗാലറിയിൽ നിന്ന് പറന്നുവന്നത്')+h(T(61),f'ഒരു<br>{R}പന്നിത്തല!</span>',170)),
 (63,lambda T:h(T(63),f'വെറുപ്പ്<br>{R}മാത്രമല്ല</span>',150)),
 (68,lambda T:k(T(68),'2005 നവംബർ 19 · ബെർണബ്യൂ')+h(T(71),'റൊണാൾഡീഞ്ഞോ',96)+one(T(71),'b',10,560)),
 (75,lambda T:k(T(75),'റൊണാൾഡീഞ്ഞോയ്ക്ക് 2 ഗോൾ')+vs(T(75),'3','ബാഴ്സ','0','റയൽ',T(77),0)),
 (79,lambda T:k(T(79),'റയൽ ആരാധകർ')+h(T(82),f'എഴുന്നേറ്റു നിന്ന് {R}കൈയടി!</span>',92)+fans(T(82))),
 (87,lambda T:k(T(87),'മെസ്സി · ക്ലാസിക്കോ റെക്കോർഡ്')+num(T(91),'26',300)+h(T(92),'ഗോളുകൾ',110)),
 (94,lambda T:k(T(94),'2017 ഏപ്രിൽ · ബെർണബ്യൂ')+h(T(96),'ജേഴ്സി ഉയർത്തിയ നിമിഷം',84)+one(T(96),'b',10,620)),
 (103,lambda T:k(T(103),'2010 നവംബർ 29 · ക്യാമ്പ് നൗ')+h(T(105),f'മൗറീഞ്ഞോയുടെ<br>{R}ആദ്യ ക്ലാസിക്കോ</span>',98)+card(T(115),'ഗ്വാർഡിയോളയുടെ ബാഴ്സ','എതിരാളി')),
 (117,lambda T:k(T(117),'മൗറീഞ്ഞോയ്ക്ക് കിട്ടിയത്')+vs(T(118),'5','ബാഴ്സ','0','റയൽ',T(119),0)),
 (120,lambda T:k(T(120),'റയലിന്റെ മറുപടി · 2014 ഏപ്രിൽ 16')+h(T(124),f'കോപ്പ ഡെൽ റേ<br>{R}ഫൈനൽ</span>',116)+card(T(128),'കളി തീരാൻ 5 മിനിറ്റ്','സ്കോർ 1–1')),
 (132,lambda T:k(T(132),'85-ാം മിനിറ്റ്')+h(T(132),'ഗാരെത് ബെയ്ൽ',100)+run(T(132),T(135))),
 (138,lambda T:k(T(138),'കിരീടം റയലിന്')+vs(T(138),'2','റയൽ','1','ബാഴ്സ',T(138),0)),
 (141,lambda T:k(T(141),'2026 ഒക്ടോബർ 25 · ക്യാമ്പ് നൗ')+vs(T(143),'2','റയൽ','1','ബാഴ്സ',T(143),0)+card(T(146),'റയൽ മുന്നിൽ: 107–106','എംബാപ്പെയ്ക്ക് ഇരട്ട ഗോൾ')),
 (148,lambda T:k(T(148),'അടുത്ത ലീഗ് ക്ലാസിക്കോ')+h(T(151),f'മെയ് 2027<br>{R}ബെർണബ്യൂ</span>',140)),
 (153,lambda T:h(T(153),'നിങ്ങൾ ആരുടെ കൂടെ?',100,'ACC')+duo(T(157),'?',T(156),'?')+card(T(158),'കമന്റ് ചെയ്യൂ<small>ഫോളോ: @sportiq_24</small>','','font-size:70px'))])
stadium('clasico',['#f5f5fa','#f5f5fa','#1c3f94','#a5123a','#a5123a','#ffc629','#2a2f6e'])
