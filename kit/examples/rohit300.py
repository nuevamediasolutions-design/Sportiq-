from lib import *
R='<span style="color:ACC">'
P='M62 18L20 42L6 88L38 98L44 80V188H156V80L162 98L194 88L180 42L138 18C128 34 72 34 62 18Z'
def js(t,txt,w=340,fs=64,c='#1f5fd1',tr='#ff9f1c'): return f'<div class="a" data-t="{t}" style="text-align:center;flex:1"><svg width="{w}" height="{w}" viewBox="0 0 200 200"><path d="{P}" fill="{c}"/><path d="M62 18C72 34 128 34 138 18L130 14C120 26 80 26 70 14ZM6 88L38 98L40 90L9 80ZM194 88L162 98L160 90L191 80ZM44 178H156V188H44Z" fill="{tr}"/><path d="M156 80V188H140C150 150 150 110 148 70Z" fill="#000" opacity=".15"/><text x="100" y="144" text-anchor="middle" font-family="Anek Malayalam" font-weight="800" font-size="{fs}" fill="#fff">{txt}</text></svg></div>'
def lst(ts,items,hl=-1): return ''.join(f'<div class="a" data-t="{t}" style="margin-top:20px;display:flex;justify-content:space-between;align-items:center;background:{"rgba(255,159,28,.45)" if i==hl else "rgba(255,255,255,.12)"};border-left:14px solid ACC;padding:22px 28px 10px;font-weight:800;font-size:56px"><span>{a}</span><span style="color:ACC">{b}</span></div>' for i,(t,(a,b)) in enumerate(zip(ts,items)))
build('roh',['#050d1f','#0b2350','#1d4fa8','#ff9f1c','#081633'],'cric','ഇന്ത്യ × സിംബാബ്‌വെ','The Indian Wire, Yahoo Sports, myKhel',[
 (0,lambda T:k(0,'രോഹിത് ശർമ · ഏകദിനം')+num(0,'300',330)+h(T(1),f'ഞായർ · {R}ഈഡനിൽ</span>',110)),
 (5,lambda T:k(T(5),'മുന്നൂറാം ഏകദിനം')+js(T(5),'45',440,110)+h(T(6),f'{R}രോഹിത് ശർമ</span>',120)),
 (10,lambda T:k(T(10),'300 ഏകദിനം കളിച്ച ഇന്ത്യക്കാർ')+num(T(13),'8-ാമൻ',230)+card(T(14),'സച്ചിൻ · ധോണി · ദ്രാവിഡ് · അസ്ഹർ<br>ഗാംഗുലി · യുവരാജ് · കോഹ്ലി','','font-size:50px;text-align:center')),
 (16,lambda T:h(T(16),f'ഏത് {R}ഗ്രൗണ്ടിൽ?</span>',130)+card(T(19),'ഈഡൻ ഗാർഡൻസ് · 2014','× ശ്രീലങ്ക','font-size:66px;text-align:center')),
 (22,lambda T:k(T(22),'അതേ ഈഡനിൽ · 173 പന്ത്')+num(T(22),'264',360)+h(T(24),f'{R}റൺസ്</span>',120)),
 (28,lambda T:h(T(28),f'ഏകദിനത്തിലെ<br>{R}ഉയർന്ന സ്കോർ</span>',112)+card(T(33),'ഇന്നും രോഹിതിന്റെ പേരിൽ','','font-size:66px;text-align:center')),
 (35,lambda T:k(T(35),'ഒന്നാം ഏകദിനം · ജനുവരി 3')+h(T(35),f'ഇന്ത്യ × {R}സിംബാബ്‌വെ</span>',96)+lst((T(37),T(38)),[('ഈഡൻ ഗാർഡൻസ്','കൊൽക്കത്ത'),('ഞായർ','ഉച്ചയ്ക്ക് 2:00')],1)),
 (40,lambda T:k(T(40),'ക്യാപ്റ്റൻമാർ')+row(js(T(40),'C',320,96),js(T(44),'C',320,96,'#c8102e','#ffd200'))+row(card(T(42),'ശ്രേയസ് അയ്യർ','ഇന്ത്യ','font-size:56px;text-align:center;flex:1'),card(T(45),'സിക്കന്ദർ റാസ','സിംബാബ്‌വെ','font-size:56px;text-align:center;flex:1'))),
 (47,lambda T:k(T(47),'പിച്ച് · ക്യൂറേറ്റർ സുജൻ മുഖർജി')+h(T(47),f'വൈകിട്ട്<br>{R}മഞ്ഞ്?</span>',140)+card(T(49),'"നല്ല സ്പോർട്ടിങ് വിക്കറ്റ്"','','font-size:62px;text-align:center')),
 (51,lambda T:h(T(51),f'300-ൽ<br>{R}100?</span>',160)+card(T(56),'കമന്റ് ചെയ്യൂ<small>ഞായർ ഉച്ചയ്ക്ക് 2 · ഫലം തിങ്കൾ രാവിലെ · @sportiq_24</small>','','font-size:76px'))])
