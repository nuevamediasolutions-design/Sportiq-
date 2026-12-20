from lib import *
R='<span style="color:ACC">'
def svg(t,vb,body,w=936,ht=None,st_=''): 
    H=f' height="{ht}"' if ht else ''
    return f'<div class="a" data-t="{t}" style="text-align:center;margin-top:20px;{st_}"><svg width="{w}"{H} viewBox="{vb}">{body}</svg></div>'
def pitch(x,y,w,h_):
    s=''.join(f'<rect x="{x+i*w/8:.1f}" y="{y}" width="{w/16:.1f}" height="{h_}" fill="#1f9a44"/>' for i in range(8))
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h_}" fill="#17823a"/>{s}<rect x="{x}" y="{y}" width="{w}" height="{h_}" fill="none" stroke="#fff" stroke-width="3"/><path d="M{x+w/2} {y}V{y+h_}" stroke="#fff" stroke-width="3"/><circle cx="{x+w/2}" cy="{y+h_/2}" r="{h_*.14:.0f}" fill="none" stroke="#fff" stroke-width="3"/><path d="M{x} {y+h_*.25}h{w*.14}v{h_*.5}h-{w*.14}M{x+w} {y+h_*.25}h-{w*.14}v{h_*.5}h{w*.14}" fill="none" stroke="#fff" stroke-width="3"/>'
def txt(x,y,s,size=30,c='#fff',a='middle'): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Anek Malayalam" font-weight="800" font-size="{size}" fill="{c}">{s}</text>'
# oval ground: stands ring, grass oval, small football pitch far from stands
oval=lambda gap:('<ellipse cx="234" cy="170" rx="228" ry="164" fill="#ffd21f"/><ellipse cx="234" cy="170" rx="210" ry="147" fill="none" stroke="#b98f00" stroke-width="3"/><ellipse cx="234" cy="170" rx="192" ry="130" fill="#0f5a2a"/>'+pitch(134,105,200,130)
  +(f'<path d="M234 103V44M224 56l10-13 10 13M224 91l10 13 10-13" fill="none" stroke="#ff4b4b" stroke-width="6"/><path d="M132 170H44M56 160l-13 10 13 10M120 160l13 10-13 10" fill="none" stroke="#ff4b4b" stroke-width="6"/>' if gap else ''))
def stand(side):
    d={'t':'M74 10H394L374 62H94Z','b':'M94 278H374L394 330H74Z','l':'M10 60L62 80V260L10 280Z','r':'M458 60L406 80V260L458 280Z'}[side]
    return f'<path d="{d}" fill="#ffd21f" stroke="#b98f00" stroke-width="3"/>'
def build4(t0,t1,t2,t3):
    lay=lambda t,b:f'<div class="a" data-t="{t}" style="position:absolute;left:0;top:0"><svg width="936" height="680" viewBox="0 0 468 340">{b}</svg></div>'
    return '<div style="position:relative;height:690px;margin-top:20px">'+lay(t0,pitch(74,72,320,196))+lay(t1,stand('t'))+lay(t1+.22,stand('r'))+lay(t2,stand('b'))+lay(t2+.22,stand('l'))+(lay(t3,'') if t3 else '')+'</div>'
def roof(t): # cross-section: stands + roof + rain
    rain=''.join(f'<path d="M{20+i*28} {8+(i*37)%50}l-7 24" stroke="#8fd0ff" stroke-width="3"/>' for i in range(17))
    steps=lambda fl:''.join(f'<rect x="{(18+i*17) if not fl else 468-18-i*17-17}" y="{110+i*17}" width="17" height="{150-i*17}" fill="#ffd21f" stroke="#b98f00"/><circle cx="{(26+i*17) if not fl else 468-26-i*17}" cy="{101+i*17}" r="7" fill="#fff"/>' for i in range(8))
    return svg(t,'0 0 468 290',rain+'<path d="M4 74Q90 52 176 84L174 96Q90 68 4 90Z M464 74Q378 52 292 84L294 96Q378 68 464 90Z" fill="#e9f1ff"/><rect x="4" y="80" width="9" height="180" fill="#e9f1ff"/><rect x="455" y="80" width="9" height="180" fill="#e9f1ff"/>'+steps(0)+steps(1)+'<rect x="0" y="258" width="468" height="16" fill="#1f9a44"/>')
def mapc(ts,pin,note=None):
    # schematic strip, north up
    b='<path d="M120 0Q150 90 170 170T250 400H468V0Z" fill="#14702f"/><path d="M120 0Q150 90 170 170T250 400" fill="none" stroke="#8fd0ff" stroke-width="5"/><path d="M152 168Q260 150 468 205" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="10 8" opacity=".6"/>'+txt(4,290,'അറബിക്കടൽ',26,'#8fd0ff','start')
    p=lambda x,y,s:f'<circle cx="{x}" cy="{y}" r="11" fill="#fff"/>'+txt(x+20,y+9,s,32,'#fff','start')
    b+=p(190,80,'കോഴിക്കോട്')+p(300,290,'മലപ്പുറം')
    lay=lambda t,q:f'<div class="a" data-t="{t}" style="position:absolute;left:0;top:0"><svg width="936" height="680" viewBox="0 0 468 340">{q}</svg></div>'
    star='<circle cx="224" cy="205" r="26" fill="none" stroke="#ffd21f" stroke-width="5"/><circle cx="224" cy="205" r="13" fill="#ffd21f"/>'+(txt(256,215,'തേഞ്ഞിപ്പലം',29,'#ffd21f','start') if pin>1 else txt(264,222,'?',60,'#ffd21f','start'))
    return '<div style="position:relative;height:680px;margin-top:10px">'+lay(ts[0],b)+(lay(ts[1],star) if pin else '')+'</div>'
def cap(t,n,lab,frac,c='ACC'): return f'<div class="a" data-t="{t}" style="margin-top:30px"><div style="display:flex;justify-content:space-between;align-items:baseline;font-weight:800;font-size:50px"><span>{lab}</span><span style="font-size:84px;line-height:1.1">{n}</span></div><div style="height:74px;background:rgba(255,255,255,.14)"><div style="height:74px;width:{frac*100}%;background:{c}"></div></div></div>'
build('ground',['#06121f','#0c3157','#14608f','#ffd21f','#08223a'],'foot','കേരള ഫുട്ബോൾ','ഹിന്ദു, മാധ്യമം, ധനം, ഓൺമനോരമ, വിക്കിപീഡിയ',[
 (0,lambda T:k(0,'ഒരൊറ്റ കളിക്ക്')+num(0,'34,000+',220)+h(0,'കാണികൾ!',140)+card(T(5),'കാലിക്കറ്റ് × മലപ്പുറം','സൂപ്പർ ലീഗ് കേരള · നവംബർ 2025')),
 (7,lambda T:k(T(7),'പക്ഷേ കേരളത്തിൽ')+h(T(8),f'ഫുട്ബോളിന്<br>{R}മാത്രമായി</span>',128)+num(T(11),'0',380)+h(T(12),'വലിയ സ്റ്റേഡിയം',100)),
 (15,lambda T:k(T(15),'ബ്ലാസ്റ്റേഴ്സിന്റെ വീട്')+h(T(17),'കലൂർ, കൊച്ചി',130)+svg(T(17),'0 0 468 340',oval(0),830)+card(T(20),'പണിതത് ക്രിക്കറ്റിന്!')),
 (23,lambda T:h(T(23),f'ഗ്രൗണ്ട് വട്ടത്തിൽ<br>{R}ഗാലറി ദൂരെ</span>',104)+svg(T(23),'0 0 468 340',oval(1))),
 (27,lambda T:k(T(27),'ഈ സീസൺ')+h(T(29),'ആദ്യ ഹോം മത്സരം',96)+h(T(32),'തലേന്ന് വരെ',116,'ACC')+paper(T(32),T(34),'വാടകത്തർക്കം')),
 (35,lambda T:k(T(35),'ഒരു കളിയുടെ വാടക')+card(T(38),'<s style="text-decoration-thickness:8px;text-decoration-color:#e5232e">₹9.25 ലക്ഷം</s>','ചോദിച്ചത്','font-size:112px')+card(T(41),'₹3.5 ലക്ഷം','സർക്കാർ ഇടപെട്ട ശേഷം','font-size:130px')),
 (43,lambda T:h(T(43),f'പുതിയ സ്റ്റേഡിയം<br>{R}എവിടെ?</span>',98)+mapc((T(44),T(46)),1)),
 (49,lambda T:h(T(49),f'രണ്ടിനും<br>{R}നടുവിൽ!</span>',116)+mapc((T(49),T(51)),2)),
 (53,lambda T:k(T(53),'കാലിക്കറ്റ് സർവകലാശാല')+num(T(55),'35',400)+h(T(56),'ഏക്കർ ഭൂമി',130)+card(T(57),'സിൻഡിക്കേറ്റ് തീരുമാനം · 2026 മാർച്ച്<small>പുതിയ സർക്കാരിന്റെ അന്തിമ തീരുമാനം കാക്കുന്നു</small>','','font-size:48px')),
 (59,lambda T:k(T(59),'പദ്ധതി')+num(T(59),'50,000',240)+h(T(60),'സീറ്റ് · ഫിഫ നിലവാരം',88)+card(T(63),'₹500 കോടി','ചെലവ്','font-size:150px')),
 (66,lambda T:k(T(66),'ഇന്ത്യയിലെ ഏറ്റവും വലുതോ?')+cap(T(70),'40,000','മേഘാലയ <small style="font-size:34px">(പണി നടക്കുന്നു)</small>',.8,'#8fb4d8')+cap(T(75),'50,000','കേരളം <small style="font-size:34px">(പദ്ധതി)</small>',1)+h(T(75),'പണിതാൽ നമ്മൾ മുന്നിൽ!',76)+k(T(75),'ഫുട്ബോളിന് മാത്രമുള്ളവയിൽ')),
 (77,lambda T:h(T(77),f'പക്ഷേ<br>{R}ഒരു പ്രശ്നമുണ്ട്</span>',100)+card(T(80),'₹50 കോടി','ജൂണിലെ ബജറ്റ് വിഹിതം','font-size:170px')),
 (86,lambda T:k(T(86),'വേണ്ടത് ₹500 കോടി')+bar(T(86),1,10)+h(T(87),f'{R}പത്തിലൊന്ന്</span><br>മാത്രം!',140)),
 (89,lambda T:k(T(89),'ഇതിനിടെ കോഴിക്കോട്ട്')+h(T(90),'കാലിക്കറ്റ് എഫ്‌സി ഉടമകളുടെ',70)+num(T(95),'₹100',300)+h(T(96),'കോടിയുടെ സ്റ്റേഡിയം',92)+card(T(99),'സ്വകാര്യ പദ്ധതി · പ്രഖ്യാപനം ജൂലൈയിൽ','','font-size:48px')),
 (100,lambda T:h(T(100),f'സ്വപ്ന സ്റ്റേഡിയം<br>{R}എങ്ങനെ വേണം?</span>',104)+svg(T(102),'0 0 468 340',pitch(74,72,320,196))),
 (105,lambda T:k(T(105),'1 · ഗ്രൗണ്ടിനോട് ചേർന്ന്')+h(T(107),'നാല് ഗാലറി',140)+build4(T(105),T(106),T(107),None)),
 (109,lambda T:k(T(109),'2 · മഴ നനയാത്ത')+h(T(111),'മേൽക്കൂര',160)+roof(T(109))),
 (112,lambda T:k(T(112),'3 · വലുപ്പം')+cap(T(112),'50,000','നമ്മുടെ സ്വപ്നം',1)+cap(T(114),'40,000','ലോകകപ്പ് മത്സരം',.8,'#8fb4d8')+card(T(116),'ഫിഫ ചോദിക്കുന്ന കുറഞ്ഞ ശേഷി','ഗ്രൂപ്പ് മത്സരങ്ങൾക്ക്','font-size:56px')),
 (120,lambda T:h(T(120),f'കേരളത്തിന്റെ<br>{R}ഫുട്ബോൾ കോട്ട</span><br>എവിടെ വേണം?',98)+''.join(card(T(i),x,'','font-size:72px') for i,x in ((128,'മലപ്പുറം'),(129,'കോഴിക്കോട്'),(130,'കൊച്ചി'))))])
stadium('ground',['#ffd21f','#ffd21f','#ffffff','#e5232e','#1b8a3b','#e8b400'])
