from lib import *
from h5 import *
def ajax(t,txt='',w=440,fs=None):
    fs=fs or (92 if len(txt)<3 else 34)
    return f'<div class="a" data-t="{t}" style="text-align:center;margin-top:8px"><svg width="{w}" height="{w}" viewBox="0 0 200 200"><defs><clipPath id="aj{w}"><path d="{P}"/></clipPath></defs><path d="{P}" fill="#fff"/><g clip-path="url(#aj{w})"><rect x="66" y="0" width="68" height="200" fill="#d2122e"/></g><path d="M156 80V188H140C150 150 150 110 148 70Z" fill="#000" opacity=".12"/><text x="100" y="140" text-anchor="middle" font-family="Anek Malayalam" font-weight="800" font-size="{fs}" fill="#111">{txt}</text></svg></div>'
S=dict(col='#ffffff',ink='#132257',trim='#132257')
spurs=lambda t,txt='',w=440,fs=None:shirt(t,txt,w,fs,**S)
av=lambda t,a,b,hi=None,t2=None:vs(t,a,'അയാക്സ്',b,'ടോട്ടനം',t2,hi)
build('ep6',['#050a1a','#101d44','#213a8a','#f6eb61','#0a1230'],'foot','സീരീസ് · എപ്പിസോഡ് 6','UEFA, Sky Sports, CBS Sports, Al Jazeera',[
 (0,lambda T:num(0,'0–3',300)+h(0,f'മൂന്ന് ഗോളിന്<br>{R}പിന്നിൽ</span>',120)),
 (3,lambda T:spurs(T(3),'10',460)+card(T(4),'ഹാരി കെയ്ൻ ഇല്ല','പരിക്ക്','font-size:74px;text-align:center')),
 (6,lambda T:k(T(6),'ബാക്കി')+clock(T(7),"45'",70,.5)+h(T(8),'മിനിറ്റ് മാത്രം',110)),
 (10,lambda T:h(T(10),'എന്നിട്ടും ടോട്ടനം<br>പറഞ്ഞു',96)+h(T(13),'അവസാനിച്ചിട്ടില്ല!',100,'ACC')),
 (14,lambda T:card(T(14),'ഫുട്ബോളിലെ ഏറ്റവും വലിയ തിരിച്ചുവരവുകൾ')+k(T(18),'ആറാം കഥ')+h(T(18),f'അയാക്സ് × ടോട്ടനം<br>{R}2019</span>',104)),
 (20,lambda T:k(T(20),'ആൻഫീൽഡ് അത്ഭുതത്തിന്റെ പിറ്റേന്ന്')+h(T(25),f'{R}ആംസ്റ്റർഡാം</span>',140)+card(T(26),'മറ്റൊരു അത്ഭുതം','','font-size:80px;text-align:center')),
 (28,lambda T:num(T(28),'2019',260)+card(T(30),'ചാമ്പ്യൻസ് ലീഗ് സെമിഫൈനൽ','','font-size:72px;text-align:center')),
 (33,lambda T:k(T(33),'എതിരാളികൾ')+h(T(34),f'യുവതാരങ്ങളുടെ<br>{R}അയാക്സ്</span>',90)+ajax(T(35),'',380)),
 (36,lambda T:k(T(36),'അയാക്സ് പുറത്താക്കിയവർ')+row(card(T(36),'റയൽ മാഡ്രിഡ്','','font-size:70px;text-align:center;flex:1'),card(T(38),'യുവന്റസ്','','font-size:70px;text-align:center;flex:1'))+ajax(T(40),'',400)),
 (42,lambda T:k(T(42),'ആദ്യ പാദം · ലണ്ടൻ')+h(T(45),f'{R}വാൻ ഡി ബീക്</span>',120)+av(T(49),'1','0',0)),
 (53,lambda T:k(T(53),'2019 മെയ് 8 · രണ്ടാം പാദം')+h(T(57),'യൊഹാൻ ക്രൈഫ്<br>അരീന',120)+two(ajax(T(57),'',380),spurs(T(58),'',380))),
 (60,lambda T:clock(T(60),"5'",70,.05)+k(T(62),'കോർണർ → ക്യാപ്റ്റന്റെ ഹെഡർ')+h(T(65),'ഡി ലിഗ്റ്റ്',140)),
 (69,lambda T:h(T(69),'ഗോൾ!',220,'ACC')+av(T(69),'1','0',0)+k(T(69),'ആകെ 2–0')),
 (70,lambda T:k(T(70),'ഇടവേളയ്ക്ക് തൊട്ടുമുൻപ്')+k(T(72),'ടാഡിച്ചിന്റെ പാസ് →')+h(T(74),'സിയെക്ക്',150)+goal(T(72),T(75),300,110,'M60 240Q200 200 300 110',10)),
 (76,lambda T:av(T(76),'2','0',0)+k(T(78),'ആകെ സ്കോർ')+num(T(80),'3–0',260)),
 (82,lambda T:k(T(82),'ടോട്ടനത്തിന് വേണ്ടത്')+num(T(84),'3',320)+h(T(85),f'{R}ഗോൾ</span>',140)),
 (86,lambda T:k(T(86),'ഇടവേളയിൽ')+h(T(87),f'പൊച്ചെറ്റിനോയുടെ<br>{R}തീരുമാനം</span>',84)),
 (90,lambda T:k(T(90),'ഉയരമുള്ള സ്ട്രൈക്കർ')+h(T(92),'യോറന്റെ',150)+spurs(T(93),'18',440)),
 (95,lambda T:clock(T(95),"55'",64,.61)+h(T(97),'ലൂക്കാസ് മൗറ',120)+spurs(T(97),'27',360)),
 (99,lambda T:h(T(99),'ഗോൾ!',220,'ACC')+av(T(99),'2','1',1)+k(T(99),'ആകെ 3–1')),
 (100,lambda T:clock(T(100),"59'",64,.66)+k(T(103),'ബോക്സിൽ വെട്ടിത്തിരിഞ്ഞ് →')+goal(T(103),T(106),160,150,'M330 250Q260 210 160 150',0)),
 (107,lambda T:h(T(107),'വീണ്ടും മൗറ!',130,'ACC')+av(T(109),'2','2',1)+k(T(110),'ആകെ 3–2')),
 (111,lambda T:k(T(111),'ഒരു ഗോൾ കൂടി വീണാൽ')+h(T(116),f'എവേ ഗോളിൽ<br>{R}ടോട്ടനം ഫൈനലിൽ</span>',100)),
 (121,lambda T:h(T(121),'സമയം തീരുന്നു…',110)+clock(T(123),"90+6",56,.99)+h(T(123),f'{R}96-ാം</span> മിനിറ്റ്',100)),
 (125,lambda T:k(T(125),'അവസാന ആക്രമണം')+card(T(127),'യോറന്റെ · ടച്ച്','','font-size:68px;text-align:center')+card(T(129),'ഡെലെ അലി · പാസ്','','font-size:68px;text-align:center')+card(T(132),'മൗറ · ഷോട്ട്','','font-size:80px;text-align:center')),
 (135,lambda T:h(T(135),'ഗോൾ!',200,'ACC')+h(T(136),'ഹാട്രിക്!',130)+av(T(135),'2','3',1)),
 (137,lambda T:k(T(137),'ആകെ സ്കോർ')+num(T(137),'3–3',300)+card(T(141),'എവേ ഗോളിൽ ടോട്ടനം','','font-size:76px;text-align:center')),
 (144,lambda T:k(T(144),'ചരിത്രത്തിലാദ്യമായി')+cups(T(146),1)+h(T(146),f'യൂറോപ്യൻ കപ്പ്<br>{R}ഫൈനലിൽ</span>',110)),
 (149,lambda T:k(T(149),'കണ്ണീരോടെ പൊച്ചെറ്റിനോ')+h(T(151),f'കളിക്കാർ<br>{R}"സൂപ്പർഹീറോകൾ"</span>',84)),
 (155,lambda T:k(T(155),'2019 ജൂൺ 1 · മാഡ്രിഡ് ഫൈനൽ')+vs(T(157),'2','ലിവർപൂൾ','0','ടോട്ടനം',None,0)+card(T(159),'പക്ഷേ ആ രാത്രി ആരും മറക്കില്ല','','font-size:64px;text-align:center')),
 (163,lambda T:h(T(163),'വലിയ തിരിച്ചുവരവ് ഏത്?',90,'ACC')+row(card(T(163),'ആൻഫീൽഡ്','ലിവർപൂൾ 4–0','font-size:58px;text-align:center;flex:1'),card(T(165),'ആംസ്റ്റർഡാം','ടോട്ടനം 3–2','font-size:54px;text-align:center;flex:1'))+card(T(171),'കമന്റ് ചെയ്യൂ<small>ഫോളോ: @sportiq_24</small>','','font-size:76px')),
 (173,lambda T:k(T(173),'അടുത്ത എപ്പിസോഡ്')+h(T(175),f'നാളെ രാത്രി<br>{R}7:30</span>',140)+card(T(174),'അവസാനിച്ചിട്ടില്ല!','സീരീസ് തുടരുന്നു','font-size:80px'))])
stadium('ep6',['#ffffff','#132257','#ffffff','#d2122e','#f6eb61','#132257'])
