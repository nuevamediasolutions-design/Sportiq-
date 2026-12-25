from lib import *
R='<span style="color:ACC">'
P='M62 18L20 42L6 88L38 98L44 80V188H156V80L162 98L194 88L180 42L138 18C128 34 72 34 62 18Z'
def js(txt,w=520,fs=58,c='#1f5fd1',t='#ff9f1c'): return f'<svg width="{w}" height="{w}" viewBox="0 0 200 200"><path d="{P}" fill="{c}"/><path d="M62 18C72 34 128 34 138 18L130 14C120 26 80 26 70 14ZM6 88L38 98L40 90L9 80ZM194 88L162 98L160 90L191 80ZM44 178H156V188H44Z" fill="{t}"/><path d="M156 80V188H140C150 150 150 110 148 70Z" fill="#000" opacity=".15"/><text x="100" y="144" text-anchor="middle" font-family="Anek Malayalam" font-weight="800" font-size="{fs}" fill="#fff">{txt}</text></svg>'
def one(t,*a,**q): return f'<div class="a" data-t="{t}" style="text-align:center;margin-top:8px">{js(*a,**q)}</div>'
def lst(ts,items): return ''.join(f'<div class="a" data-t="{t}" style="margin-top:20px;display:flex;justify-content:space-between;align-items:center;background:rgba(255,255,255,.12);border-left:14px solid ACC;padding:22px 28px 10px;font-weight:800;font-size:64px"><span>{a}</span><span style="color:ACC">{b}</span></div>' for t,(a,b) in zip(ts,items))
build('cric',['#040c1c','#0b2350','#1450a3','#ff9f1c','#081a3a'],'cric','ഇന്ത്യ × ശ്രീലങ്ക','ESPNcricinfo, cricketnews.com, Outlook',[
 (0,lambda T:k(0,'ഒരു വർഷം · ടി20 റൺസ്')+num(T(2),'1343',300)+h(T(5),f'{R}ഒരു വർഷം!</span>',120)),
 (7,lambda T:h(T(7),'മുൻനിര രാജ്യങ്ങളിലെ<br>ഒരു ബാറ്ററും',92)+card(T(11),'ഇതുവരെ നേടിയിട്ടില്ല','','font-size:76px;text-align:center')),
 (14,lambda T:k(T(14),'പേര്')+h(T(15),f'ഇഷാൻ<br>{R}കിഷൻ</span>',160)+one(T(16),'കിഷൻ',460,46)),
 (17,lambda T:k(T(17),'കട്ടക്ക് · രണ്ടാം ടി20')+num(T(21),'82',320)+card(T(19),'54 പന്തിൽ','','font-size:90px;text-align:center')),
 (23,lambda T:k(T(23),'ഒരു കലണ്ടർ വർഷത്തെ ടി20 റൺസ്')+h(T(24),f'റിസ്വാന്റെ റെക്കോർഡ്<br>{R}പിന്നിലായി</span>',92)+lst((T(26),),[('ഇഷാൻ കിഷൻ · 2026','1343')])),
 (28,lambda T:k(T(28),'രണ്ടാം ടി20 · സ്കോർ')+lst((T(28),T(31)),[('ഇന്ത്യ','191/8'),('ശ്രീലങ്ക','161/7')])+card(T(34),'20 ഓവർ വീതം','','font-size:60px;text-align:center')),
 (36,lambda T:num(T(36),'30',300)+h(T(37),f'റൺസിന് {R}ജയം</span>',110)+card(T(43),'പരമ്പര ഇന്ത്യയ്ക്ക്','2–0 · ഒരു കളി ബാക്കി','font-size:84px;text-align:center')),
 (45,lambda T:k(T(45),'മൂന്നാം ടി20')+h(T(47),f'നാളെ {R}രാത്രി 7</span>',120)+card(T(50),'പൂനെ','ഇന്ത്യ × ശ്രീലങ്ക','font-size:110px;text-align:center')),
 (51,lambda T:h(T(51),'ക്ലീൻ സ്വീപ്പോ?',110)+row(card(T(52),'ഇന്ത്യ 3–0','','font-size:80px;text-align:center;flex:1'),card(T(54),'ലങ്കൻ തിരിച്ചടി','','font-size:70px;text-align:center;flex:1'))+card(T(56),'കമന്റ് ചെയ്യൂ<small>ഫോളോ: @sportiq_24</small>','','font-size:76px'))])
