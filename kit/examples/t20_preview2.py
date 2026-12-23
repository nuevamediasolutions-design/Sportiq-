from lib import *
R='<span style="color:ACC">'
P='M62 18L20 42L6 88L38 98L44 80V188H156V80L162 98L194 88L180 42L138 18C128 34 72 34 62 18Z'
def js(txt,w=460,fs=58,c='#1f5fd1',t='#ff9f1c'): return f'<svg width="{w}" height="{w}" viewBox="0 0 200 200"><path d="{P}" fill="{c}"/><path d="M62 18C72 34 128 34 138 18L130 14C120 26 80 26 70 14ZM6 88L38 98L40 90L9 80ZM194 88L162 98L160 90L191 80ZM44 178H156V188H44Z" fill="{t}"/><path d="M156 80V188H140C150 150 150 110 148 70Z" fill="#000" opacity=".15"/><text x="100" y="144" text-anchor="middle" font-family="Anek Malayalam" font-weight="800" font-size="{fs}" fill="#fff">{txt}</text></svg>'
def one(t,*a,**q): return f'<div class="a" data-t="{t}" style="text-align:center;margin-top:8px">{js(*a,**q)}</div>'
def lst(ts,items): return ''.join(f'<div class="a" data-t="{t}" style="margin-top:20px;display:flex;justify-content:space-between;align-items:center;background:rgba(255,255,255,.12);border-left:14px solid ACC;padding:22px 28px 10px;font-weight:800;font-size:58px"><span>{a}</span><span style="color:ACC">{b}</span></div>' for t,(a,b) in zip(ts,items))
build('cric',['#040c1c','#0b2350','#1450a3','#ff9f1c','#081a3a'],'cric','ഇന്ത്യ × ശ്രീലങ്ക','ESPNcricinfo, Telangana Today, Al Jazeera, OdishaBytes',[
 (0,lambda T:h(0,f'ഇന്ന് ജയിച്ചാൽ<br>{R}പരമ്പര</span><br>ഇന്ത്യയ്ക്ക്!',140)+card(T(2),'ഇന്ത്യ 1–0','പരമ്പരയിൽ ഇപ്പോൾ','font-size:110px;text-align:center')),
 (4,lambda T:k(T(4),'രണ്ടാം ടി20 · ഇന്ന്')+h(T(8),'കട്ടക്ക്',170)+card(T(6),'രാത്രി 7:00','ബാരാബതി സ്റ്റേഡിയം','font-size:120px;text-align:center')),
 (10,lambda T:k(T(10),'ഒന്നാം ടി20 · രാജ്കോട്ട്')+row(st(T(13),'5','വിക്കറ്റ് ജയം'),st(T(15),'21','പന്ത് ബാക്കി'))+lst((T(11),),[('ശ്രീലങ്ക 168/8 · ഇന്ത്യ 169/5','')])),
 (18,lambda T:k(T(18),'താരങ്ങൾ')+one(T(20),'അക്സർ',440,40)+num(T(18),'4/26',200)),
 (22,lambda T:one(T(26),'അഭിഷേക്',440,36)+num(T(24),'48',220)+h(T(23),f'{R}19 പന്തിൽ</span>',110)),
 (29,lambda T:k(T(29),'ശ്രീലങ്കയുടെ പ്രതീക്ഷ')+one(T(35),'കാമിന്ദു',440,36,'#1b3f8b','#ffcc00')+row(st(T(31),'58','റൺസ്'),st(T(31),'26','പന്ത്'))),
 (37,lambda T:k(T(37),'കഴിഞ്ഞ വർഷം · ഇതേ മൈതാനം')+h(T(41),f'ദക്ഷിണാഫ്രിക്കയെ<br>{R}101 റൺസിന്</span><br>തകർത്തു',88)+card(T(41),'2025 ഡിസംബർ 9 · ബാരാബതി','','font-size:56px;text-align:center')),
 (47,lambda T:h(T(47),'നിങ്ങളുടെ പ്രവചനം?',100)+row(card(T(48),'ഇന്ത്യ 2–0<small>പരമ്പര ഉറപ്പ്</small>','','font-size:76px;text-align:center;flex:1'),card(T(50),'1–1<small>ശ്രീലങ്ക ഒപ്പം</small>','','font-size:76px;text-align:center;flex:1'))+card(T(53),'കമന്റ് ചെയ്യൂ<small>ഫോളോ: @sportiq_24</small>','','font-size:76px'))])
