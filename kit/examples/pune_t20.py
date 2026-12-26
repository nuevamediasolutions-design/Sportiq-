from lib import *
R='<span style="color:ACC">'
P='M62 18L20 42L6 88L38 98L44 80V188H156V80L162 98L194 88L180 42L138 18C128 34 72 34 62 18Z'
def js(txt,w=520,fs=58,c='#1f5fd1',t='#ff9f1c'): return f'<svg width="{w}" height="{w}" viewBox="0 0 200 200"><path d="{P}" fill="{c}"/><path d="M62 18C72 34 128 34 138 18L130 14C120 26 80 26 70 14ZM6 88L38 98L40 90L9 80ZM194 88L162 98L160 90L191 80ZM44 178H156V188H44Z" fill="{t}"/><path d="M156 80V188H140C150 150 150 110 148 70Z" fill="#000" opacity=".15"/><text x="100" y="144" text-anchor="middle" font-family="Anek Malayalam" font-weight="800" font-size="{fs}" fill="#fff">{txt}</text></svg>'
def one(t,*a,**q): return f'<div class="a" data-t="{t}" style="text-align:center;margin-top:8px">{js(*a,**q)}</div>'
def two(t,a,b): return f'<div class="a" data-t="{t}" style="display:flex;justify-content:space-around;margin-top:8px">{a}{b}</div>'
SL=dict(c='#0a2d6e',t='#ffd100')
def lst(ts,items): return ''.join(f'<div class="a" data-t="{t}" style="margin-top:20px;display:flex;justify-content:space-between;align-items:center;background:rgba(255,255,255,.12);border-left:14px solid ACC;padding:22px 28px 10px;font-weight:800;font-size:62px"><span>{a}</span><span style="color:ACC">{b}</span></div>' for t,(a,b) in zip(ts,items))
build('c17',['#040c1c','#0b2350','#1450a3','#ff9f1c','#081a3a'],'cric','ഇന്ത്യ × ശ്രീലങ്ക','Al Jazeera, SportsAdda, Pune Pulse, Khel Now',[
 (0,lambda T:k(0,'ടി20 · ഇന്ത്യ × ശ്രീലങ്ക')+h(0,f'ലങ്ക അവസാനം<br>ജയിച്ചത് {R}എവിടെ?</span>',112)+two(T(2),js('IND',380,64),js('SL',380,64,**SL))),
 (7,lambda T:h(T(7),f'{R}പൂനെ!</span>',220)+card(T(7),'MCA സ്റ്റേഡിയം, ഗഹുഞ്ചെ','','font-size:64px;text-align:center')),
 (8,lambda T:k(T(8),'മൂന്നാം ടി20 · ഇന്ന്')+h(T(9),f'രാത്രി {R}7 മണി</span>',130)+card(T(14),'അതേ മൈതാനം','പൂനെ','font-size:96px;text-align:center')),
 (15,lambda T:k(T(15),'2023 ജനുവരി 5 · പൂനെ')+lst((T(15),T(17)),[('ശ്രീലങ്ക','206/6'),('ഇന്ത്യ','190/8')])+row(st(T(17),'56*','ഷനക · 22 പന്ത്'),st(T(25),'16','റൺസിന് ലങ്ക'))),
 (27,lambda T:k(T(27),'അന്നത്തെ ഹീറോ')+h(T(28),f'ദസുൻ {R}ഷനക</span>',140)+one(T(28),'ഷനക',420,46,'#0a2d6e','#ffd100')+card(T(29),'ഇത്തവണയും ടീമിൽ','','font-size:70px;text-align:center')),
 (31,lambda T:k(T(31),'അതിനുശേഷം ഇന്ത്യ × ശ്രീലങ്ക')+num(T(32),'8',260)+h(T(33),f'കളി<br>ലങ്കയ്ക്ക് {R}ജയം: 0</span>',96)+card(T(38),'6 ജയം + 2 സൂപ്പർ ഓവർ ജയം','ഇന്ത്യ','font-size:62px;text-align:center')),
 (39,lambda T:k(T(39),'പരമ്പര')+num(T(40),'2–0',300)+h(T(42),f'ലക്ഷ്യം {R}ക്ലീൻ സ്വീപ്പ്</span>',100)),
 (45,lambda T:k(T(45),'ഒരു ആശങ്ക')+one(T(46),'കിഷൻ',440,46)+h(T(46),f'പുറംവേദന · {R}കളിക്കുമോ?</span>',92)+card(T(53),'ഇനിയും ഉറപ്പില്ല','രണ്ടാം ടി20യിൽ 82 റൺസ്, പിന്നെ കയറിപ്പോയി','font-size:66px;text-align:center')),
 (56,lambda T:h(T(56),'നിങ്ങളുടെ പ്രവചനം?',100)+row(card(T(56),'ഇന്ത്യ 3–0','','font-size:80px;text-align:center;flex:1'),card(T(58),'ലങ്കൻ ഞെട്ടൽ','','font-size:70px;text-align:center;flex:1'))+card(T(61),'കമന്റ് ചെയ്യൂ<small>ഫലം നാളെ രാവിലെ · @sportiq_24</small>','','font-size:76px'))])
