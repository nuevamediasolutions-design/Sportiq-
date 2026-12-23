from lib import *
R='<span style="color:ACC">'
P='M62 18L20 42L6 88L38 98L44 80V188H156V80L162 98L194 88L180 42L138 18C128 34 72 34 62 18Z'
def shirt(t,txt,w=440,fs=None,col='#c8102e',ink='#fff',trim='#111',stripes=False):
    fs=fs or (92 if len(txt)<3 else 30)
    st_=''.join(f'<rect x="{44+i*28}" y="30" width="14" height="158" fill="#a50044"/>' for i in range(4)) if stripes else ''
    return f'<div class="a" data-t="{t}" style="text-align:center;margin-top:8px"><svg width="{w}" height="{w}" viewBox="0 0 200 200"><defs><clipPath id="c{abs(hash(txt))%9999}"><path d="{P}"/></clipPath></defs><path d="{P}" fill="{col}"/><g clip-path="url(#c{abs(hash(txt))%9999})">{st_}</g><path d="M62 18C72 34 128 34 138 18L130 14C120 26 80 26 70 14ZM6 88L38 98L40 90L9 80ZM194 88L162 98L160 90L191 80ZM44 178H156V188H44Z" fill="{trim}"/><path d="M156 80V188H140C150 150 150 110 148 70Z" fill="#000" opacity=".15"/><text x="100" y="140" text-anchor="middle" font-family="Anek Malayalam" font-weight="800" font-size="{fs}" fill="{ink}">{txt}</text></svg></div>'
def two(a,b): return f'<div style="display:flex;justify-content:space-between">{a}{b}</div>'
def goal(t,t2,bx,by,arc,mt=24):
    net=''.join(f'<path d="M{x} 34V200" />' for x in range(70,400,22))+''.join(f'<path d="M60 {y}H408"/>' for y in range(50,200,20))
    return f'<div style="position:relative;height:540px;margin-top:{mt}px"><div class="a" data-t="{t}" style="position:absolute;left:0;top:0"><svg width="936" height="520" viewBox="0 0 468 260"><g stroke="#fff" stroke-width="1.3" opacity=".45">{net}</g><path d="M60 204V34H408V204" fill="none" stroke="#fff" stroke-width="10"/><path d="M0 204H468V216H0Z" fill="#1b8a3b"/></svg></div><div class="a" data-t="{t2}" style="position:absolute;left:0;top:0"><svg width="936" height="520" viewBox="0 0 468 260"><path d="{arc}" fill="none" stroke="ACC" stroke-width="7" stroke-dasharray="14 9"/><circle cx="{bx}" cy="{by}" r="19" fill="#fff" stroke="#222" stroke-width="3"/><path d="M{bx} {by-8}l8 6-3 9h-10l-3-9Z" fill="#222"/></svg></div></div>'
def clock(t,m,fs=62,frac=.25):
    import math
    a=2*math.pi*frac; x=100+88*math.sin(a); y=100-88*math.cos(a); big=1 if frac>.5 else 0
    return f'<div class="a" data-t="{t}" style="text-align:center;margin-top:20px"><svg width="380" height="380" viewBox="0 0 200 200"><circle cx="100" cy="100" r="88" fill="none" stroke="rgba(255,255,255,.25)" stroke-width="14"/><path d="M100 12A88 88 0 {big} 1 {x:.1f} {y:.1f}" fill="none" stroke="ACC" stroke-width="14"/><text x="100" y="122" text-anchor="middle" font-family="Anek Malayalam" font-weight="800" font-size="{fs}" fill="#fff">{m}</text></svg></div>'
def cups(t,n=6): return f'<div class="a" data-t="{t}" style="display:flex;justify-content:center;gap:6px;margin-top:20px">'+''.join(f'<svg width="148" height="170" viewBox="0 0 100 115"><path d="M28 10H72V34C72 50 62 60 50 60C38 60 28 50 28 34Z" fill="{"ACC" if i==n-1 else "#d9d9d9"}"/><path d="M28 16H16C16 34 24 40 30 42M72 16H84C84 34 76 40 70 42" fill="none" stroke="{"ACC" if i==n-1 else "#d9d9d9"}" stroke-width="5"/><path d="M45 60H55V76H45ZM34 76H66V88H34Z" fill="{"ACC" if i==n-1 else "#d9d9d9"}"/></svg>' for i in range(n))+'</div>'
def corner(t,t2):
    dots=''.join(f'<circle cx="{x}" cy="{y}" r="9" fill="#004d98" stroke="#a50044" stroke-width="4"/>' for x,y in [(200,40),(300,52),(170,95),(330,100),(225,150),(290,160)])
    return f'<div style="position:relative;height:540px;margin-top:20px"><div class="a" data-t="{t}" style="position:absolute;left:0;top:0"><svg width="936" height="520" viewBox="0 0 468 260"><rect width="468" height="260" fill="#17823a"/><path d="M0 8H468M110 8V130H358V8M182 8V50H286V8" stroke="#fff" stroke-width="4" fill="none"/><rect x="204" y="0" width="60" height="8" fill="#fff"/><path d="M462 8V-20" stroke="#fff" stroke-width="3"/><circle cx="460" cy="10" r="6" fill="ACC"/>{dots}<circle cx="252" cy="78" r="10" fill="#c8102e" stroke="#fff" stroke-width="3"/><circle cx="440" cy="40" r="10" fill="#c8102e" stroke="#fff" stroke-width="3"/></svg></div><div class="a" data-t="{t2}" style="position:absolute;left:0;top:0"><svg width="936" height="520" viewBox="0 0 468 260"><path d="M456 14Q360 70 262 78" fill="none" stroke="ACC" stroke-width="6" stroke-dasharray="12 8"/></svg></div></div>'
lb=lambda t,a,b,hi=None:vs(t,a,'ലിവർപൂൾ',b,'ബാഴ്സലോണ',None,hi)
B=dict(col='#004d98',ink='#fff',trim='#edbb00',stripes=True)
build('ep5',['#120306','#3a0810','#9a0f24','#f6eb61','#22060b'],'foot','സീരീസ് · എപ്പിസോഡ് 5','UEFA, Sky Sports, CBS Sports',[
 (0,lambda T:num(0,'0–3',300)+h(0,f'മൂന്ന് ഗോളിന്<br>{R}പിന്നിൽ</span>',120)),
 (3,lambda T:two(shirt(T(3),'11',420),shirt(T(5),'9',420))+row(card(T(4),'സലാ ഇല്ല','','font-size:64px;text-align:center;flex:1'),card(T(6),'ഫിർമിനോ ഇല്ല','','font-size:64px;text-align:center;flex:1'))),
 (7,lambda T:k(T(7),'എതിരെ')+h(T(8),f'{R}മെസ്സി</span>',170)+shirt(T(8),'10',480,None,**B)),
 (9,lambda T:h(T(9),'എന്നിട്ടും ലിവർപൂൾ<br>പറഞ്ഞു',96)+h(T(12),'അവസാനിച്ചിട്ടില്ല!',100,'ACC')),
 (13,lambda T:card(T(13),'ഫുട്ബോളിലെ ഏറ്റവും വലിയ തിരിച്ചുവരവുകൾ')+k(T(17),'അഞ്ചാം കഥ')+h(T(17),f'ലിവർപൂൾ × ബാഴ്സ<br>{R}2019</span>',110)),
 (19,lambda T:num(T(19),'2019',260)+card(T(21),'ചാമ്പ്യൻസ് ലീഗ് സെമിഫൈനൽ','','font-size:72px;text-align:center')),
 (24,lambda T:k(T(24),'ആദ്യ പാദം · ബാഴ്സലോണ')+h(T(27),'ക്യാമ്പ് നൗ',150)+shirt(T(27),'',380,None,**B)),
 (29,lambda T:row(st(T(29),'1','സുവാരസ്'),st(T(32),'2','മെസ്സി'))+h(T(32),'ഗോളുകൾ',100)),
 (34,lambda T:k(T(34),'ആദ്യ പാദം കഴിഞ്ഞപ്പോൾ')+lb(T(34),'0','3',1)),
 (38,lambda T:h(T(38),f'ഫൈനലിലേക്കുള്ള<br>വഴി {R}അടഞ്ഞു?</span>',86)+card(T(41),'എല്ലാവരും അങ്ങനെ ഉറപ്പിച്ചു','','font-size:62px;text-align:center')),
 (43,lambda T:k(T(43),'2019 മെയ് 7 · രണ്ടാം പാദം')+h(T(45),'ആൻഫീൽഡ്',130)+shirt(T(45),'',380)),
 (46,lambda T:k(T(46),'കളിക്ക് മുൻപേ തിരിച്ചടി')+two(shirt(T(51),'സലാ',430,40),shirt(T(53),'ഫിർമിനോ',430,32))+card(T(50),'പരിക്ക് · കളിക്കില്ല','','font-size:72px;text-align:center;color:#ff8a8a')),
 (56,lambda T:clock(T(56),"7'",70,.08)+h(T(58),'ഏഴാം മിനിറ്റ്',110)),
 (60,lambda T:k(T(60),'ഹെൻഡേഴ്സന്റെ ഷോട്ട് → ഗോളി തട്ടി →')+h(T(65),'ഒറിഗി',150)+goal(T(60),T(65),300,120,'M120 240Q250 220 300 120',10)),
 (68,lambda T:h(T(68),'ഗോൾ!',220,'ACC')+lb(T(69),'1','0',0)+k(T(69),'ആകെ 1–3')),
 (71,lambda T:k(T(71),'ഇടവേള · മറ്റൊരു പ്രശ്നം')+shirt(T(75),'26',440)+h(T(76),f'റോബർട്ട്സൺ<br>{R}പരിക്കേറ്റ് പുറത്ത്</span>',96)),
 (79,lambda T:k(T(79),'പകരം ഇറങ്ങിയത്')+h(T(81),'വൈനാൾഡം',130)+shirt(T(81),'5',440)+card(T(83),'ഈ മാറ്റമാണ് കളി മാറ്റിയത്','','font-size:60px;text-align:center')),
 (87,lambda T:clock(T(87),"54'",64,.6)+k(T(89),'അലക്സാണ്ടർ അർണോൾഡിന്റെ ക്രോസ് →')+h(T(92),'വൈനാൾഡം!',140,'ACC')),
 (93,lambda T:clock(T(93),"56'",64,.62)+k(T(96),'ഷാക്കീരിയുടെ ക്രോസ് → ഹെഡർ')+goal(T(96),T(100),210,60,'M40 30Q140 0 210 60',0)),
 (101,lambda T:h(T(101),'വീണ്ടും വൈനാൾഡം!',110,'ACC')+lb(T(103),'3','0',0)),
 (105,lambda T:k(T(105),'ആകെ സ്കോർ')+num(T(105),'3–3',300)+h(T(109),f'ആൻഫീൽഡ്<br>{R}ഇളകിമറിഞ്ഞു</span>',110)),
 (111,lambda T:h(T(111),'പിന്നെ ആ നിമിഷം',110)+clock(T(115),"79'",64,.88)+card(T(117),'ലിവർപൂളിന് കോർണർ','','font-size:76px;text-align:center')),
 (119,lambda T:k(T(119),'ബാഴ്സ കളിക്കാർ ശ്രദ്ധിക്കുന്നില്ല')+corner(T(119),T(130))+h(T(123),'അലക്സാണ്ടർ അർണോൾഡ് കണ്ടു',80)),
 (126,lambda T:k(T(126),'നടന്നുപോയി, പെട്ടെന്ന് തിരിഞ്ഞു')+corner(T(126),T(130))+h(T(132),f'പന്ത് {R}ബോക്സിലേക്ക്</span>',100)),
 (135,lambda T:h(T(135),'ഒറിഗി · ഒറ്റ ടച്ച്',110)+goal(T(135),T(136),330,70,'M430 230Q380 140 330 70',10)),
 (138,lambda T:h(T(138),'ഗോൾ!',220,'ACC')+lb(T(139),'4','0',0)+k(T(141),'ആകെ 4–3 · ലിവർപൂൾ ഫൈനലിൽ')),
 (143,lambda T:k(T(143),'ആദ്യ പാദം 3 ഗോളിന് തോറ്റിട്ടും')+st(T(150),'3','യൂറോപ്യൻ കപ്പ് സെമി കടക്കുന്ന മൂന്നാമത്തെ ടീം മാത്രം')),
 (155,lambda T:k(T(155),'2019 ജൂൺ 1 · മാഡ്രിഡ്')+vs(T(157),'2','ലിവർപൂൾ','0','ടോട്ടനം',None,0)+cups(T(163))+h(T(163),f'{R}ആറാം</span> യൂറോപ്യൻ കിരീടം',90)),
 (167,lambda T:h(T(167),'യഥാർത്ഥ ഹീറോ ആര്?',96,'ACC')+two(shirt(T(172),'27',360),shirt(T(174),'5',360))+row(card(T(172),'ഒറിഗി','','font-size:64px;text-align:center;flex:1'),card(T(174),'വൈനാൾഡം','','font-size:64px;text-align:center;flex:1'))+card(T(178),'കമന്റ് ചെയ്യൂ<small>ഫോളോ: @sportiq_24</small>','','font-size:64px')),
 (180,lambda T:k(T(180),'അടുത്ത എപ്പിസോഡ്')+h(T(182),f'നാളെ രാത്രി<br>{R}7:30</span>',140)+card(T(181),'അവസാനിച്ചിട്ടില്ല!','സീരീസ് തുടരുന്നു','font-size:80px'))])
stadium('ep5',['#c8102e','#c8102e','#c8102e','#ffffff','#f6eb61','#a50044'])
