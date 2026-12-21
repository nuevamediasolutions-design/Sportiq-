from lib import *
R='<span style="color:ACC">'
P='M62 18L20 42L6 88L38 98L44 80V188H156V80L162 98L194 88L180 42L138 18C128 34 72 34 62 18Z'
def shirt(t,txt,w=520,fs=None,kind='fcb'):
    if kind=='fcb': body=f'<path d="{P}" fill="#a50044"/>'+''.join(f'<path d="M{x} 20V188H{x+22}V20Z" fill="#004d98" clip-path="url(#c)"/>' for x in(40,84,128))
    else: body=f'<path d="{P}" fill="#0b1e4a"/><path d="M90 24H110V188H90Z" fill="#e30613"/>'
    fs=fs or (92 if len(txt)<3 else 30)
    return f'<div class="a" data-t="{t}" style="text-align:center;margin-top:8px"><svg width="{w}" height="{w}" viewBox="0 0 200 200"><defs><clipPath id="c"><path d="{P}"/></clipPath></defs>{body}<path d="M62 18C72 34 128 34 138 18L130 14C120 26 80 26 70 14Z" fill="#ffd21f"/><text x="100" y="146" text-anchor="middle" font-family="Anek Malayalam" font-weight="800" font-size="{fs}" fill="#fff" stroke="#000" stroke-width="1.5">{txt}</text></svg></div>'
def goal(t,t2,bx,by,arc,mt=24):
    net=''.join(f'<path d="M{x} 34V200" />' for x in range(70,400,22))+''.join(f'<path d="M60 {y}H408"/>' for y in range(50,200,20))
    return f'<div style="position:relative;height:540px;margin-top:{mt}px"><div class="a" data-t="{t}" style="position:absolute;left:0;top:0"><svg width="936" height="520" viewBox="0 0 468 260"><g stroke="#fff" stroke-width="1.3" opacity=".45">{net}</g><path d="M60 204V34H408V204" fill="none" stroke="#fff" stroke-width="10"/><path d="M0 204H468V216H0Z" fill="#1b8a3b"/></svg></div><div class="a" data-t="{t2}" style="position:absolute;left:0;top:0"><svg width="936" height="520" viewBox="0 0 468 260"><path d="{arc}" fill="none" stroke="ACC" stroke-width="7" stroke-dasharray="14 9"/><circle cx="{bx}" cy="{by}" r="19" fill="#fff" stroke="#222" stroke-width="3"/><path d="M{bx} {by-8}l8 6-3 9h-10l-3-9Z" fill="#222"/></svg></div></div>'
bp=lambda t,a,b,hi=None:vs(t,a,'ബാഴ്സ',b,'പി എസ് ജി',None,hi)
def agg(t,a,b): return card(t,f'{a} – {b}','അഗ്രഗേറ്റ്','font-size:110px;text-align:center')
def clock(t,m,fs=62): return f'<div class="a" data-t="{t}" style="text-align:center;margin-top:20px"><svg width="420" height="420" viewBox="0 0 200 200"><circle cx="100" cy="100" r="88" fill="none" stroke="rgba(255,255,255,.25)" stroke-width="14"/><path d="M100 12A88 88 0 1 1 {100-88*0.43:.1f} {100-88*0.9:.1f}" fill="none" stroke="ACC" stroke-width="14"/><text x="100" y="122" text-anchor="middle" font-family="Anek Malayalam" font-weight="800" font-size="{fs}" fill="#fff">{m}</text></svg></div>'
build('ep3',['#0a0620','#1e1450','#5a1a4a','#ffd21f','#120a30'],'foot','സീരീസ് · എപ്പിസോഡ് 3','UEFA, FC Barcelona, ESPN',[
 (0,lambda T:num(0,'0–4',300)+h(0,'പിന്നിൽ',130)+h(T(3),f'വേണ്ടത് {R}6 ഗോൾ!</span>',120)),
 (7,lambda T:h(T(7),f'ലോകം<br>{R}എഴുതിത്തള്ളി</span>',120)+shirt(T(11),'?',500)),
 (14,lambda T:h(T(14),'അവസാനിച്ചിട്ടില്ല!',98,'ACC')+card(T(14),'ഫുട്ബോളിലെ ഏറ്റവും വലിയ തിരിച്ചുവരവുകൾ')+k(T(15),'മൂന്നാം കഥ')+h(T(17),'ക്യാമ്പ് നൗവിലെ റെമൊണ്ടാഡ',100)),
 (20,lambda T:k(T(20),'2017 ഫെബ്രുവരി 14 · പാരീസ്')+h(T(24),'ചാമ്പ്യൻസ് ലീഗ് പ്രീ ക്വാർട്ടർ',84)+card(T(28),'ആദ്യ പാദം','','font-size:90px;text-align:center')),
 (31,lambda T:k(T(31),'പാർക് ദെ പ്രിൻസസ്')+bp(T(31),'0','4',1)+card(T(37),'ഡി മരിയ 2 · ഡ്രാക്സ്ലർ · കവാനി','പി എസ് ജി ഗോളുകൾ','font-size:58px')),
 (44,lambda T:k(T(44),'ചാമ്പ്യൻസ് ലീഗിൽ')+h(T(46),f'4 ഗോൾ കടം<br>{R}ആരും വീട്ടിയിട്ടില്ല</span>',100)),
 (52,lambda T:k(T(52),'2017 മാർച്ച് 8 · രണ്ടാം പാദം')+h(T(54),'ക്യാമ്പ് നൗ',140)+num(T(56),'96,290',200)+h(T(57),'കാണികൾ',110)),
 (58,lambda T:num(T(58),"3'",260)+h(T(60),'സുവാരസ്',120)+bp(T(62),'1','0',0)+k(T(62),'അഗ്രഗേറ്റ് 1 – 4')),
 (63,lambda T:num(T(63),"40'",220)+h(T(65),'ഇനിയേസ്റ്റ → കുർസാവ',84)+bp(T(72),'2','0',0)+k(T(72),'സെൽഫ് ഗോൾ · അഗ്രഗേറ്റ് 2 – 4')),
 (73,lambda T:num(T(73),"50'",260)+h(T(75),'മെസ്സി · പെനൽറ്റി',96)+bp(T(77),'3','0',0)+k(T(77),'അഗ്രഗേറ്റ് 3 – 4')),
 (78,lambda T:h(T(78),f'ഒരു ഗോൾ കൂടി<br>{R}ഒപ്പമെത്താൻ</span>',120)+clock(T(78),"50'")),
 (83,lambda T:num(T(84),"62'",260)+h(T(86),'കവാനി',130)+bp(T(87),'3','1',1)+k(T(88),'അഗ്രഗേറ്റ് 3 – 5 · എവേ ഗോൾ')),
 (94,lambda T:h(T(94),f'വേണ്ടത്<br>{R}3 ഗോൾ കൂടി</span>',130)+clock(T(100),"സമയം",44)+h(T(102),'ഗാലറി നിശബ്ദം',96)),
 (104,lambda T:num(T(104),"88'",260)+h(T(106),'നെയ്മർ · ഫ്രീകിക്ക്',96)+goal(T(106),T(107),340,70,'M234 250Q300 60 340 70',10)),
 (109,lambda T:bp(T(109),'4','1',0)+k(T(109),'അഗ്രഗേറ്റ് 4 – 5')+num(T(110),"90+1'",200)+h(T(112),'നെയ്മർ · പെനൽറ്റി',96)),
 (114,lambda T:bp(T(114),'5','1',0)+k(T(114),'അഗ്രഗേറ്റ് 5 – 5')+h(T(115),f'ഇനി {R}ഒരേയൊരു ഗോൾ</span>',100)),
 (118,lambda T:num(T(118),"90+5'",220)+h(T(120),'അവസാന അവസരം',110)+shirt(T(122),'11',380)),
 (125,lambda T:k(T(125),'നെയ്മറുടെ ക്രോസ്')+h(T(126),'സെർജി റോബർട്ടോ',104)+goal(T(125),T(128),300,90,'M40 30Q200 -10 290 84')),
 (130,lambda T:h(T(130),'ഗോൾ!',220,'ACC')+bp(T(131),'6','1',0)+agg(T(132),6,5)),
 (134,lambda T:h(T(134),f'ക്യാമ്പ് നൗ<br>{R}ഇളകിമറിഞ്ഞു!</span>',120)+row(st(T(137),'7','മിനിറ്റ്'),st(T(140),'3','ഗോൾ'))),
 (142,lambda T:k(T(142),'ചാമ്പ്യൻസ് ലീഗ് ചരിത്രത്തിലെ')+h(T(145),f'ഏറ്റവും വലിയ<br>{R}തിരിച്ചുവരവ്</span>',120)+agg(T(146),6,5)),
 (148,lambda T:h(T(148),'നിങ്ങളുടെ ഹീറോ ആര്?',100,'ACC')+f'<div style="display:flex;justify-content:space-between">{shirt(T(151),"നെയ്മർ",440,30)}{shirt(T(152),"സെർജി",440,32)}</div>'+card(T(154),'കമന്റ് ചെയ്യൂ<small>ഫോളോ: @sportiq_24</small>','','font-size:76px')),
 (156,lambda T:k(T(156),'അടുത്ത എപ്പിസോഡ്')+h(T(158),f'1999<br>{R}മാഞ്ചസ്റ്റർ യുണൈറ്റഡ്</span>',110)+card(T(160),'അവസാനിച്ചിട്ടില്ല! · എപ്പിസോഡ് 4','','font-size:60px'))])
stadium('ep3',['#a50044','#004d98','#a50044','#ffd21f','#f7f7fb','#004d98'])
