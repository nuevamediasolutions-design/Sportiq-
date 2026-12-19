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
build('short',['#070a22','#171b52','#5b1440','#ffc629','#14183f'],'foot','എൽ ക്ലാസിക്കോ','Wikipedia, madridvbarca.com',[
 (0,lambda T:h(0,f'റയൽ {R}×</span> ബാഴ്സ',122)+duo(T(3),107,T(7),106)+names(T(3))),
 (9,lambda T:k(T(9),'124 വർഷം, 265 കളികൾ')+h(T(9),f'വ്യത്യാസം<br>{R}ഒരേയൊരു ജയം</span>',106)),
 (12,lambda T:h(T(12),f'എൽ<br>{R}ക്ലാസിക്കോ</span>',158)),
 (15,lambda T:k(T(15),'2026 ഒക്ടോബർ 25 · ക്യാമ്പ് നൗ')+vs(T(16),'2','റയൽ','1','ബാഴ്സ',T(16),0)+card(T(19),'റയൽ മുന്നിൽ: 107–106','എംബാപ്പെയ്ക്ക് ഇരട്ട ഗോൾ')),
 (21,lambda T:k(T(21),'ക്ലാസിക്കോ ഗോൾ റെക്കോർഡ്')+h(T(24),f'മെസ്സി: {R}26 ഗോൾ</span>',116)+one(T(24),'b',10,600)),
 (27,lambda T:k(T(27),'അടുത്ത ലീഗ് ക്ലാസിക്കോ')+h(T(30),f'മെയ് 2027<br>{R}ബെർണബ്യൂ</span>',140)),
 (32,lambda T:h(T(32),'നിങ്ങൾ ആരുടെ കൂടെ?',100,'ACC')+duo(T(36),'?',T(35),'?')+card(T(35),'കമന്റ് ചെയ്യൂ<small>ഫോളോ: @sportiq_24</small>','','font-size:70px'))])
stadium('short',['#f5f5fa','#f5f5fa','#1c3f94','#a5123a','#a5123a','#ffc629','#2a2f6e'])
