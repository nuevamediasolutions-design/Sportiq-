from lib import *
R='<span style="color:ACC">'
P='M62 18L20 42L6 88L38 98L44 80V188H156V80L162 98L194 88L180 42L138 18C128 34 72 34 62 18Z'
def js(t,txt,w=340,fs=64,c='#1f5fd1',tr='#ff9f1c'): return f'<div class="a" data-t="{t}" style="text-align:center;flex:1"><svg width="{w}" height="{w}" viewBox="0 0 200 200"><path d="{P}" fill="{c}"/><path d="M62 18C72 34 128 34 138 18L130 14C120 26 80 26 70 14ZM6 88L38 98L40 90L9 80ZM194 88L162 98L160 90L191 80ZM44 178H156V188H44Z" fill="{tr}"/><path d="M156 80V188H140C150 150 150 110 148 70Z" fill="#000" opacity=".15"/><text x="100" y="144" text-anchor="middle" font-family="Anek Malayalam" font-weight="800" font-size="{fs}" fill="#fff">{txt}</text></svg></div>'
def lst(ts,items): return ''.join(f'<div class="a" data-t="{t}" style="margin-top:20px;display:flex;justify-content:space-between;align-items:center;background:rgba(255,255,255,.12);border-left:14px solid ACC;padding:22px 28px 10px;font-weight:800;font-size:58px"><span>{a}</span><span style="color:ACC">{b}</span></div>' for t,(a,b) in zip(ts,items))
X='<span style="color:#ff5a5a">✗</span>'
build('c31',['#050d1f','#0b2350','#1d4fa8','#ff9f1c','#081633'],'cric','ഇന്ത്യൻ ക്രിക്കറ്റ്','ICC, Outlook India',[
 (0,lambda T:k(0,'ഇന്ത്യ × സിംബാബ്‌വെ · ഏകദിനം')+h(0,f'ഗിൽ {X}',130)+h(T(1),f'ബുംറ {X}',130)+h(T(2),f'{R}സഞ്ജു</span> {X}',130)),
 (3,lambda T:k(T(3),'പുതുവർഷത്തിലെ ആദ്യ പരമ്പര')+js(T(6),'C',420,110)+h(T(8),f'ക്യാപ്റ്റൻ<br>{R}ശ്രേയസ് അയ്യർ</span>',110)),
 (10,lambda T:k(T(10),'മൂന്ന് ഏകദിനങ്ങൾ')+lst((T(13),T(20),T(22)),[('ജനു 3','കൊൽക്കത്ത'),('ജനു 6','ഹൈദരാബാദ്'),('ജനു 9','മുംബൈ')])+card(T(16),'ആദ്യ കളി ഈഡൻ ഗാർഡൻസിൽ','','font-size:62px;text-align:center')),
 (24,lambda T:k(T(24),'വൈസ് ക്യാപ്റ്റൻ · വിക്കറ്റ് കീപ്പർ')+js(T(24),'VC',420,96)+h(T(25),f'{R}ഇഷാൻ കിഷൻ</span>',120)),
 (28,lambda T:k(T(28),'ടീമിലുണ്ട്')+row(js(T(28),'RS',320,84),js(T(30),'VK',320,84))+row(card(T(29),'രോഹിത്','','font-size:64px;text-align:center;flex:1'),card(T(31),'കോഹ്ലി','','font-size:64px;text-align:center;flex:1'))+h(T(32),f'{R}✓ ✓</span>',110)),
 (33,lambda T:h(T(33),f'ഗിൽ {R}എവിടെ?</span>',130)+card(T(34),'ടെസ്റ്റ് മത്സരങ്ങൾക്ക് ഒരുക്കം','','font-size:64px;text-align:center')),
 (38,lambda T:k(T(38),'ആദ്യ രണ്ട് കളി മാത്രം')+row(card(T(38),'സിറാജ്','','font-size:66px;text-align:center;flex:1'),card(T(39),'കുൽദീപ്','','font-size:66px;text-align:center;flex:1'))+card(T(44),'പിന്നെ ബോർഡർ-ഗവാസ്കർ ക്യാമ്പ്','','font-size:56px;text-align:center')+card(T(46),'മൂന്നാം കളിയിൽ<br>ഹർഷ് ദുബെ · അൻഷുൽ കംബോജ്','','font-size:50px;text-align:center')),
 (48,lambda T:h(T(48),f'{R}സഞ്ജു സാംസൺ</span>',130)+card(T(50),'ഒഴിവാക്കിയതിന്റെ കാരണം<br>പറഞ്ഞിട്ടില്ല','','font-size:64px;text-align:center')),
 (53,lambda T:h(T(53),f'നിങ്ങളുടെ<br>{R}കീപ്പർ ആര്?</span>',112)+row(card(T(57),'കിഷൻ','','font-size:72px;text-align:center;flex:1'),card(T(58),'സഞ്ജു','','font-size:72px;text-align:center;flex:1'))+card(T(56),'കമന്റ് ചെയ്യൂ<small>ആദ്യ ഏകദിനം ജനു 3 · @sportiq_24</small>','','font-size:76px'))])
