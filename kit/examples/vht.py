from lib import *
R='<span style="color:ACC">'
P='M62 18L20 42L6 88L38 98L44 80V188H156V80L162 98L194 88L180 42L138 18C128 34 72 34 62 18Z'
def js(txt,w=520,fs=58,c='#f2c53d',t='#0f5c3a'): return f'<svg width="{w}" height="{w}" viewBox="0 0 200 200"><path d="{P}" fill="{c}"/><path d="M62 18C72 34 128 34 138 18L130 14C120 26 80 26 70 14ZM6 88L38 98L40 90L9 80ZM194 88L162 98L160 90L191 80ZM44 178H156V188H44Z" fill="{t}"/><path d="M156 80V188H140C150 150 150 110 148 70Z" fill="#000" opacity=".15"/><text x="100" y="144" text-anchor="middle" font-family="Anek Malayalam" font-weight="800" font-size="{fs}" fill="{t}">{txt}</text></svg>'
def one(t,*a,**q): return f'<div class="a" data-t="{t}" style="text-align:center;margin-top:8px">{js(*a,**q)}</div>'
def wk(t): return f'<div class="a" data-t="{t}" style="text-align:center;margin-top:14px"><svg width="600" height="360" viewBox="0 0 350 210">'+''.join(f'<rect x="{x}" y="30" width="14" height="170" rx="5" fill="#e9c27a"/>' for x in(125,168,211))+'<rect x="122" y="20" width="50" height="10" rx="4" fill="#b87a35"/><rect x="178" y="20" width="50" height="10" rx="4" fill="#b87a35"/><rect x="60" y="198" width="230" height="8" fill="ACC"/></svg></div>'
def dusk(t,t2): # the sun goes down, the ground goes dark
    b='<rect width="468" height="290" fill="#e58a2e"/><circle cx="234" cy="188" r="62" fill="#ffe08a"/><path d="M0 190Q110 140 234 178T468 168V290H0Z" fill="#17522c"/>'+''.join(f'<rect x="{x}" y="196" width="5" height="46" fill="#e9c27a"/>' for x in(225,234,243))+'<path d="M222 194h24" stroke="#b87a35" stroke-width="4"/>'
    return f'<div style="position:relative;height:590px;margin-top:20px"><div class="a" data-t="{t}" style="position:absolute;left:0;top:0"><svg width="936" height="580" viewBox="0 0 468 290">{b}</svg></div><div class="a" data-t="{t2}" style="position:absolute;left:0;top:0"><svg width="936" height="580" viewBox="0 0 468 290"><rect width="468" height="290" fill="#02060f" opacity=".66"/></svg></div></div>'
def three(ts):
    r=[('അസം','27 റൺസ്'),('ഉത്തർപ്രദേശ്','2 വിക്കറ്റ്'),('ത്രിപുര','7 റൺസ്')]
    return ''.join(f'<div class="a" data-t="{t}" style="margin-top:22px;display:flex;justify-content:space-between;align-items:center;background:rgba(255,255,255,.12);border-left:14px solid ACC;padding:22px 28px 10px;font-weight:800;font-size:60px"><span>{a}</span><span style="color:ACC">{b}</span></div>' for t,(a,b) in zip(ts,r))
build('vht',['#04140d','#0b3a26','#12694a','#ffd23f','#08281a'],'cric','കേരള ക്രിക്കറ്റ്','myKhel, സത്യം ഓൺലൈൻ, മനോരമ',[
 (0,lambda T:k(0,'വേണ്ടത്')+row(st(0,'15','റൺസ്'),st(0,'18','പന്ത്'))+h(T(5),f'ബാക്കി {R}1 വിക്കറ്റ്!</span>',104)+wk(T(5))),
 (8,lambda T:h(T(8),f'വെളിച്ചം<br>{R}പോയി!</span>',150)+dusk(T(8),T(10))),
 (11,lambda T:k(T(11),'വിജയ് ഹസാരെ ട്രോഫി · റാഞ്ചി')+card(T(14),'237/8 <small>50 ഓവർ</small>','കേരളം','font-size:120px')+card(T(15),'223/9 <small>47 ഓവർ</small>','ത്രിപുര','font-size:120px')+h(T(17),'കളി നിന്നു',104)),
 (19,lambda T:h(T(19),f'ജയിച്ചത്<br>{R}ആര്?</span>',180)+row(card(T(19),'?','കേരളം','font-size:200px;text-align:center;flex:1'),card(T(19),'?','ത്രിപുര','font-size:200px;text-align:center;flex:1'))),
 (20,lambda T:k(T(20),'വി ജെ ഡി നിയമപ്രകാരം')+num(T(24),'7',400)+h(T(25),f'റൺസിന് {R}കേരളം!</span>',120)),
 (27,lambda T:k(T(27),'ആ നിയമം ഉണ്ടാക്കിയതോ?')+h(T(30),f'ഒരു<br>{R}മലയാളി!</span>',180)+card(T(32),'വി ജയദേവൻ','എൻജിനീയർ','font-size:92px')),
 (34,lambda T:k(T(34),'സഞ്ജു സാംസൺ ഇല്ലാതെ')+h(T(38),f'കേരളം {R}3-ൽ 3</span>',124)+three((T(39),T(40),T(41)))+k(T(42),'ഡിസംബർ 14 മുതൽ 19 വരെ')),
 (43,lambda T:k(T(43),'ത്രിപുരയ്ക്കെതിരെ · 85 പന്ത്')+h(T(44),'സൽമാൻ നിസാർ',112)+one(T(47),'74*',w=600)),
 (49,lambda T:k(T(49),'ഓൾറൗണ്ടർ')+h(T(49),'അഖിൽ സ്കറിയ',112)+row(st(T(51),'39','റൺസ്'),st(T(53),'3','വിക്കറ്റ്'))),
 (55,lambda T:h(T(55),'നിങ്ങളുടെ ഹീറോ ആര്?',92,'ACC')+f'<div style="display:flex;justify-content:space-between;margin-top:10px"><div class="a" data-t="{T(58)}">{js("സൽമാൻ",440,20)}</div><div class="a" data-t="{T(59)}">{js("അഖിൽ",440,23)}</div></div>'+card(T(60),'കമന്റ് ചെയ്യൂ<small>ഫോളോ: @sportiq_24</small>','','font-size:76px')),
 (62,lambda T:k(T(62),'ഇന്ന് വൈകിട്ട് 6 മണിക്ക്')+h(T(64),f'ബ്ലാസ്റ്റേഴ്സിന്റെ<br>{R}മലയാളി<br>ഗോളടിക്കാർ</span>',112)+card(T(64),'@sportiq_24 ഫോളോ ചെയ്യൂ','','font-size:64px'))],
 merge={20:(3,'വി.ജെ.ഡി')})
