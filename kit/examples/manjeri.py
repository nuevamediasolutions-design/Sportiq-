from lib import *
R='<span style="color:ACC">'
P='M62 18L20 42L6 88L38 98L44 80V188H156V80L162 98L194 88L180 42L138 18C128 34 72 34 62 18Z'
def one(t,txt,w=560): return f'<div class="a" data-t="{t}" style="text-align:center;margin-top:8px"><svg width="{w}" height="{w}" viewBox="0 0 200 200"><path d="{P}" fill="#ffd21f"/><path d="M62 18C72 34 128 34 138 18L130 14C120 26 80 26 70 14ZM6 88L38 98L40 90L9 80ZM194 88L162 98L160 90L191 80ZM44 178H156V188H44Z" fill="#123a8c"/><path d="M156 80V188H140C150 150 150 110 148 70Z" fill="#000" opacity=".12"/><text x="100" y="146" text-anchor="middle" font-family="Anek Malayalam" font-weight="800" font-size="{92 if len(txt)<3 else 27}" fill="#123a8c">{txt}</text></svg></div>'
def goal(t,t2,bx,by,arc,mt=24):
    net=''.join(f'<path d="M{x} 34V200" />' for x in range(70,400,22))+''.join(f'<path d="M60 {y}H408"/>' for y in range(50,200,20))
    return f'<div style="position:relative;height:540px;margin-top:{mt}px"><div class="a" data-t="{t}" style="position:absolute;left:0;top:0"><svg width="936" height="520" viewBox="0 0 468 260"><g stroke="#fff" stroke-width="1.3" opacity=".45">{net}</g><path d="M60 204V34H408V204" fill="none" stroke="#fff" stroke-width="10"/><path d="M0 204H468V216H0Z" fill="#1b8a3b"/></svg></div><div class="a" data-t="{t2}" style="position:absolute;left:0;top:0"><svg width="936" height="520" viewBox="0 0 468 260"><path d="{arc}" fill="none" stroke="ACC" stroke-width="7" stroke-dasharray="14 9"/><circle cx="{bx}" cy="{by}" r="19" fill="#fff" stroke="#222" stroke-width="3"/><path d="M{bx} {by-8}l8 6-3 9h-10l-3-9Z" fill="#222"/></svg></div></div>'
bk=lambda t,a,b,hi:vs(t,a,'കേരളം',b,'ബംഗാൾ',None,hi)
def pens(rows):
    o=''
    for name,ts in rows:
        o+=f'<div style="margin-top:34px"><div style="font-size:56px;font-weight:800">{name}</div><div style="display:flex;gap:22px;margin-top:8px">'+''.join(f'<div class="a" data-t="{t}" style="width:150px;height:150px;border-radius:50%;background:{"#1fae54" if ok else "#e5232e"};color:#fff;font-size:100px;font-weight:800;text-align:center;line-height:160px">{"✓" if ok else "✕"}</div>' for t,ok in ts)+'</div></div>'
    return o
build('man',['#04121c','#0b3a4a','#0f6b62','#ffd21f','#08283a'],'foot','സീരീസ് · എപ്പിസോഡ് 2','AIFF, Onmanorama, The News Minute',[
 (0,lambda T:h(0,'അവസാനിച്ചിട്ടില്ല!',98,'ACC')+card(0,'ഫുട്ബോളിലെ ഏറ്റവും വലിയ തിരിച്ചുവരവുകൾ')+k(T(1),'രണ്ടാം കഥ')+h(T(1),'മഞ്ചേരിയിലെ അത്ഭുതം',112)),
 (7,lambda T:k(T(7),'2022 മെയ് 2')+h(T(11),f'മഞ്ചേരി<br>{R}പയ്യനാട്</span>',160)),
 (14,lambda T:k(T(14),'ഗാലറിയിൽ')+num(T(15),'26,000+',210)+h(T(16),'കാണികൾ',120)),
 (17,lambda T:k(T(17),'ഫൈനൽ')+h(T(17),'സന്തോഷ് ട്രോഫി',100)+card(T(20),'കേരളം','','font-size:100px')+card(T(21),'ബംഗാൾ','','font-size:100px')),
 (23,lambda T:k(T(23),'ബംഗാളിന്റെ കിരീടങ്ങൾ')+num(T(25),'32',420)+h(T(26),'തവണ ചാമ്പ്യന്മാർ',104)),
 (29,lambda T:k(T(29),'സെമിഫൈനൽ')+vs(T(34),'7','കേരളം','3','കർണാടക',T(35),0)),
 (37,lambda T:k(T(37),'പകരക്കാരനായി ഇറങ്ങി')+h(T(39),f'ജെസിൻ · {R}5 ഗോൾ</span>',96)+one(T(39),'5')),
 (44,lambda T:k(T(44),'ഫൈനൽ · 90 മിനിറ്റ്')+bk(T(45),'0','0',None)+card(T(49),'കളി അധികസമയത്തേക്ക്')),
 (50,lambda T:num(T(50),"97'",260)+h(T(52),'ദിലീപ് ഒറാവോൺ',96)+goal(T(50),T(54),130,160,'M330 20Q210 10 140 142',0)),
 (56,lambda T:k(T(56),'ബംഗാൾ മുന്നിൽ')+bk(T(56),'0','1',1)+h(T(58),'മഞ്ചേരി നിശബ്ദം',104)),
 (60,lambda T:h(T(60),f'കളി തീരാൻ<br>{R}ഏതാനും മിനിറ്റ്</span>',112)+bk(T(62),'0','1',None)),
 (67,lambda T:h(T(67),f'എല്ലാം<br>{R}കഴിഞ്ഞോ?</span>',145)),
 (71,lambda T:k(T(71),'നൗഫലിന്റെ ക്രോസ്')+h(T(74),'ബിബിൻ അജയൻ',100)+goal(T(71),T(77),330,80,'M30 20Q200 -20 312 66')),
 (79,lambda T:h(T(79),'ഗോൾ!',200,'ACC')+bk(T(81),'1','1',0)),
 (83,lambda T:h(T(83),f'ഗാലറി<br>{R}പൊട്ടിത്തെറിച്ചു!</span>',110)+one(T(83),'കേരളം',540)),
 (85,lambda T:h(T(85),'പെനൽറ്റി ഷൂട്ടൗട്ട്',100)+pens([('ബംഗാൾ',[(T(87),1),(T(89),0)]),('കേരളം',[(T(91),1),(T(92),1),(T(93),1)])])),
 (94,lambda T:k(T(94),'അഞ്ചാം കിക്ക്')+h(T(96),'ഫസലു റഹ്മാൻ',112)+goal(T(94),T(98),345,72,'M234 250L332 88')),
 (100,lambda T:k(T(100),'ഷൂട്ടൗട്ട്')+bk(T(100),'5','4',0)+h(T(102),'കേരളം ചാമ്പ്യന്മാർ!',94,'ACC')),
 (104,lambda T:num(T(104),'7',400)+h(T(105),'സന്തോഷ് ട്രോഫി',100)+card(T(107),'സ്വന്തം മണ്ണിൽ 29 വർഷത്തിന് ശേഷം')),
 (112,lambda T:k(T(112),'അവസാന വിസിൽ വരെ')+h(T(115),'ഒന്നും<br>അവസാനിച്ചിട്ടില്ല!',98,'ACC')),
 (117,lambda T:h(T(117),'അന്ന് നിങ്ങൾ മഞ്ചേരിയിൽ ഉണ്ടായിരുന്നോ?',104)+card(T(121),'കമന്റ് ചെയ്യൂ<small>ഫോളോ: @sportiq_24</small>','','font-size:80px'))])
stadium('man',['#ffd21f','#ffd21f','#ffd21f','#f7f7fb','#123a8c','#e8b400'])
