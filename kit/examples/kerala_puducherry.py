from lib import *
R='<span style="color:ACC">'
P='M62 18L20 42L6 88L38 98L44 80V188H156V80L162 98L194 88L180 42L138 18C128 34 72 34 62 18Z'
def js(t,txt,c,ink,w=380,fs=72): return f'<div class="a" data-t="{t}" style="text-align:center;flex:1"><svg width="{w}" height="{w}" viewBox="0 0 200 200"><path d="{P}" fill="{c}"/><path d="M62 18C72 34 128 34 138 18L130 14C120 26 80 26 70 14ZM6 88L38 98L40 90L9 80ZM194 88L162 98L160 90L191 80ZM44 178H156V188H44Z" fill="{ink}"/><path d="M156 80V188H140C150 150 150 110 148 70Z" fill="#000" opacity=".15"/><text x="100" y="144" text-anchor="middle" font-family="Anek Malayalam" font-weight="800" font-size="{fs}" fill="{ink}">{txt}</text></svg></div>'
def form(t,res): return f'<div class="a" data-t="{t}" style="display:flex;gap:12px;justify-content:center;margin-top:30px">'+''.join(f'<div style="width:120px;height:140px;border-radius:20px;background:{"#2fae5b" if r=="W" else "#e5484d"};color:#fff;font-size:60px;font-weight:800;text-align:center;line-height:158px">{"✓" if r=="W" else "✗"}</div>' for r in res)+'</div>'
ODI=('#1d7fd6','#ffffff'); KER=('#f2c53d','#0f5c3a')
PUD=('#1b3f8f','#ffffff')
def lst(ts,items): return ''.join(f'<div class="a" data-t="{t}" style="margin-top:20px;display:flex;justify-content:space-between;align-items:center;background:rgba(255,255,255,.12);border-left:14px solid ACC;padding:22px 28px 10px;font-weight:800;font-size:60px"><span>{a}</span><span style="color:ACC">{b}</span></div>' for t,(a,b) in zip(ts,items))
build('c30',['#04140d','#0b3a26','#12694a','#ffd23f','#08281a'],'cric','കേരള ക്രിക്കറ്റ്','TimesKerala, TV9 മലയാളം, Khel Now',[
 (0,lambda T:k(0,'വിജയ് ഹസാരെ ട്രോഫി')+h(0,f'സെഞ്ചുറി ✓<br>ജയം ✓',130)+h(T(2),f'{R}എന്നിട്ടും<br>കേരളം പുറത്ത്!</span>',120)),
 (5,lambda T:k(T(5),'അവസാന കളി · റാഞ്ചി')+row(js(T(10),'KER',*KER,300,54),js(T(12),'PUD',*PUD,300,54))+card(T(13),'കേരളത്തിന് 20 റൺസ് ജയം','','font-size:70px;text-align:center')),
 (16,lambda T:k(T(16),'സെഞ്ചുറി · പ്ലെയർ ഓഫ് ദ മാച്ച്')+h(T(16),f'{R}കൃഷ്ണപ്രസാദ്</span>',120)+row(st(T(19),'107','റൺസ്'),st(T(17),'135','പന്ത്'))),
 (20,lambda T:k(T(20),'കേരളം · 50 ഓവർ')+num(T(21),'305/7',250)+card(T(22),'ഏദൻ ആപ്പിൾ ടോം · 3 വിക്കറ്റ്<br>ഹരികൃഷ്ണൻ · 3 വിക്കറ്റ്','','font-size:52px;text-align:center')),
 (29,lambda T:k(T(29),'പുതുച്ചേരി · 48.4 ഓവർ')+num(T(30),'285',300)+h(T(31),f'{R}ഓൾഔട്ട്</span>',110)),
 (32,lambda T:k(T(32),'കേരളം · ഗ്രൂപ്പ് ഘട്ടം')+form(T(33),'WWW')+form(T(37),'LLL')+form(T(40),'W')+h(T(39),f'{R}തുടർതോൽവി വിനയായി</span>',90)),
 (41,lambda T:k(T(41),'ഗ്രൂപ്പ് ഡി')+lst((T(46),T(47),T(44)),[('1. കർണാടക','7 / 7 ✓'),('2. ഉത്തർപ്രദേശ്','5 / 7 ✓'),('5. കേരളം','4 / 7')])+card(T(48),'നോക്കൗട്ടിലേക്ക് കർണാടകയും യുപിയും','','font-size:58px;text-align:center')),
 (49,lambda T:h(T(49),f'ഈ സീസണിലെ<br>{R}ഹീറോ ആര്?</span>',110)+row(card(T(54),'കൃഷ്ണപ്രസാദ്','','font-size:60px;text-align:center;flex:1'),card(T(55),'അഖിൽ സ്കറിയ','','font-size:60px;text-align:center;flex:1'))+card(T(56),'കമന്റ് ചെയ്യൂ<small>എല്ലാ സ്കോറും രാവിലെ 7-ന് · @sportiq_24</small>','','font-size:76px'))])
