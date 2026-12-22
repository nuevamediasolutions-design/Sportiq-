from lib import *
R='<span style="color:ACC">'
P='M62 18L20 42L6 88L38 98L44 80V188H156V80L162 98L194 88L180 42L138 18C128 34 72 34 62 18Z'
def shirt(t,txt,w=440,fs=None,col='#da1f26',ink='#fff'):
    fs=fs or (92 if len(txt)<3 else 28)
    return f'<div class="a" data-t="{t}" style="text-align:center;margin-top:8px"><svg width="{w}" height="{w}" viewBox="0 0 200 200"><path d="{P}" fill="{col}"/><path d="M62 18C72 34 128 34 138 18L130 14C120 26 80 26 70 14ZM6 88L38 98L40 90L9 80ZM194 88L162 98L160 90L191 80ZM44 178H156V188H44Z" fill="#111"/><path d="M156 80V188H140C150 150 150 110 148 70Z" fill="#000" opacity=".15"/><text x="100" y="140" text-anchor="middle" font-family="Anek Malayalam" font-weight="800" font-size="{fs}" fill="{ink}">{txt}</text></svg></div>'
def goal(t,t2,bx,by,arc,mt=24):
    net=''.join(f'<path d="M{x} 34V200" />' for x in range(70,400,22))+''.join(f'<path d="M60 {y}H408"/>' for y in range(50,200,20))
    return f'<div style="position:relative;height:540px;margin-top:{mt}px"><div class="a" data-t="{t}" style="position:absolute;left:0;top:0"><svg width="936" height="520" viewBox="0 0 468 260"><g stroke="#fff" stroke-width="1.3" opacity=".45">{net}</g><path d="M60 204V34H408V204" fill="none" stroke="#fff" stroke-width="10"/><path d="M0 204H468V216H0Z" fill="#1b8a3b"/></svg></div><div class="a" data-t="{t2}" style="position:absolute;left:0;top:0"><svg width="936" height="520" viewBox="0 0 468 260"><path d="{arc}" fill="none" stroke="ACC" stroke-width="7" stroke-dasharray="14 9"/><circle cx="{bx}" cy="{by}" r="19" fill="#fff" stroke="#222" stroke-width="3"/><path d="M{bx} {by-8}l8 6-3 9h-10l-3-9Z" fill="#222"/></svg></div></div>'
ub=lambda t,a,b,hi=None:vs(t,a,'യുണൈറ്റഡ്',b,'ബയേൺ',None,hi)
def clock(t,m,fs=62): return f'<div class="a" data-t="{t}" style="text-align:center;margin-top:20px"><svg width="400" height="400" viewBox="0 0 200 200"><circle cx="100" cy="100" r="88" fill="none" stroke="rgba(255,255,255,.25)" stroke-width="14"/><path d="M100 12A88 88 0 0 1 188 100" fill="none" stroke="ACC" stroke-width="14"/><text x="100" y="122" text-anchor="middle" font-family="Anek Malayalam" font-weight="800" font-size="{fs}" fill="#fff">{m}</text></svg></div>'
def cup(t,lab,w=270): return f'<div class="a" data-t="{t}" style="text-align:center;flex:1"><svg width="{w}" height="{w}" viewBox="0 0 100 100"><path d="M28 10H72V34C72 50 62 60 50 60C38 60 28 50 28 34Z" fill="ACC"/><path d="M28 16H16C16 34 24 40 30 42M72 16H84C84 34 76 40 70 42" fill="none" stroke="ACC" stroke-width="5"/><path d="M45 60H55V76H45ZM34 76H66V88H34Z" fill="ACC"/></svg><div style="font-size:48px;font-weight:800;line-height:1.2">{lab}</div></div>'
build('ep4',['#140406','#3e0a10','#7a1420','#ffd21f','#24070b'],'foot','സീരീസ് · എപ്പിസോഡ് 4','UEFA, 11v11, Sky Sports',[
 (0,lambda T:num(0,"90'",300)+h(T(3),f'ഒരു ഗോളിന്<br>{R}പിന്നിൽ</span>',120)),
 (6,lambda T:h(T(6),f'ബയേൺ ആരാധകർ<br>{R}ആഘോഷത്തിൽ</span>',96)+clock(T(10),"+3'",70)),
 (14,lambda T:h(T(14),'അവസാനിച്ചിട്ടില്ല!',98,'ACC')+card(T(15),'ഫുട്ബോളിലെ ഏറ്റവും വലിയ തിരിച്ചുവരവുകൾ')+k(T(19),'നാലാം കഥ')+h(T(21),f'മാഞ്ചസ്റ്റർ യുണൈറ്റഡ്<br>{R}1999</span>',100)),
 (25,lambda T:k(T(25),'1999 മെയ് 26 · ബാഴ്സലോണ')+h(T(27),'ക്യാമ്പ് നൗ',140)+card(T(30),'ചാമ്പ്യൻസ് ലീഗ് ഫൈനൽ','','font-size:80px;text-align:center')),
 (33,lambda T:num(T(33),'90,245',200)+h(T(33),'കാണികൾ',110)+card(T(35),'യുണൈറ്റഡ് × ബയേൺ മ്യൂണിക്ക്','എതിരാളി','font-size:68px')),
 (38,lambda T:k(T(38),'കളിക്ക് മുൻപേ തിരിച്ചടി')+f'<div style="display:flex;justify-content:space-between">{shirt(T(42),"കീൻ",430,40)}{shirt(T(44),"സ്കോൾസ്",430,34)}</div>'+card(T(46),'സസ്പെൻഷൻ · ഫൈനലിൽ ഇല്ല','ക്യാപ്റ്റനും മിഡ്ഫീൽഡറും','font-size:62px')),
 (49,lambda T:num(T(49),"6'",260)+h(T(51),'ബാസ്ലർ · ഫ്രീകിക്ക്',100)+goal(T(51),T(52),110,80,'M300 250Q220 60 110 80',10)),
 (54,lambda T:ub(T(54),'0','1',1)+h(T(58),f'പോസ്റ്റ്, പിന്നെ<br>{R}ക്രോസ്ബാർ</span>',110)),
 (66,lambda T:k(T(66),'രണ്ടാം പകുതി · ഫെർഗൂസന്റെ നീക്കം')+f'<div style="display:flex;justify-content:space-between">{shirt(T(72),"ഷെറിംഗ്ഹാം",430,26)}{shirt(T(75),"സോൾഷ്യർ",430,32)}</div>'+card(T(78),'ഈ രണ്ട് പകരക്കാരെ ഓർക്കൂ','','font-size:66px;text-align:center')),
 (82,lambda T:num(T(82),"90'",260)+card(T(84),'+3 മിനിറ്റ്','അധികസമയം','font-size:110px;text-align:center')+h(T(89),f'ട്രോഫി നൽകാൻ<br>{R}ഒരുക്കം</span>',100)),
 (95,lambda T:k(T(95),'യുണൈറ്റഡിന് കോർണർ')+h(T(97),f'ഗോൾകീപ്പർ ഷ്മൈക്കൽ<br>{R}പോലും ബോക്സിൽ</span>',96)+shirt(T(99),'1',400,None,'#2e9b4a')),
 (104,lambda T:num(T(104),"90+1'",200)+k(T(104),'ബെക്കാം → ഗിഗ്സ് →')+h(T(110),'ഷെറിംഗ്ഹാം',120)+goal(T(104),T(110),250,150,'M30 40Q160 200 250 150',10)),
 (112,lambda T:h(T(112),'ഗോൾ!',220,'ACC')+ub(T(113),'1','1')+k(T(113),'സമനില')),
 (115,lambda T:num(T(115),"90+3'",200)+h(T(117),'വീണ്ടും കോർണർ',110)+k(T(119),'ബെക്കാം → ഷെറിംഗ്ഹാമിന്റെ ഹെഡർ →')),
 (124,lambda T:h(T(124),'സോൾഷ്യർ',140)+goal(T(124),T(127),330,60,'M200 230Q260 120 330 60',10)),
 (127,lambda T:h(T(127),'ഗോൾ!',220,'ACC')+ub(T(129),'2','1',0)+k(T(130),'യുണൈറ്റഡ് ചാമ്പ്യൻസ്')),
 (131,lambda T:h(T(131),f'ജയിച്ചുനിന്നവർ<br>{R}തോറ്റു</span>',120)+row(st(T(137),'2','ഗോൾ'),st(T(139),'2','പകരക്കാർ'))),
 (140,lambda T:h(T(140),f'{R}ട്രെബിൾ!</span>',170)+f'<div style="display:flex;margin-top:20px">{cup(T(145),"പ്രീമിയർ ലീഗ്")}{cup(T(147),"എഫ് എ കപ്പ്")}{cup(T(150),"ചാമ്പ്യൻസ് ലീഗ്")}</div>'+card(T(152),'മൂന്നും നേടുന്ന ആദ്യ ഇംഗ്ലീഷ് ക്ലബ്ബ്','','font-size:56px;text-align:center')),
 (157,lambda T:h(T(157),'നിങ്ങളുടെ ഹീറോ ആര്?',100,'ACC')+f'<div style="display:flex;justify-content:space-between">{shirt(T(157),"ഷെറിംഗ്ഹാം",430,26)}{shirt(T(158),"സോൾഷ്യർ",430,32)}</div>'+card(T(164),'കമന്റ് ചെയ്യൂ<small>ഫോളോ: @sportiq_24</small>','','font-size:76px')),
 (166,lambda T:k(T(166),'അടുത്ത എപ്പിസോഡ്')+h(T(168),f'2019 · ആൻഫീൽഡ്<br>{R}ലിവർപൂൾ × ബാഴ്സ</span>',100)+card(T(173),'നാളെ രാത്രി 7:30 · എപ്പിസോഡ് 5','അവസാനിച്ചിട്ടില്ല!','font-size:60px'))])
stadium('ep4',['#da1f26','#da1f26','#111111','#ffffff','#ffd21f','#dc052d'])
