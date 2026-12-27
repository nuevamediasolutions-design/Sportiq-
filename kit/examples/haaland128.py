from lib import *
from hnc import *
MC=lambda t,txt='9',w=360:js(t,'#6cabdd','#1c2c5b',txt,w,80)
def lst(ts,items): return ''.join(f'<div class="a" data-t="{t}" style="margin-top:20px;display:flex;justify-content:space-between;align-items:center;background:rgba(255,255,255,.12);border-left:14px solid ACC;padding:22px 28px 10px;font-weight:800;font-size:60px"><span>{a}</span><span style="color:ACC">{b}</span></div>' for t,(a,b) in zip(ts,items))
build('hl',['#04101f','#0b2a4a','#1c5a8a','#7fd3ff','#061a30'],'foot','പ്രീമിയർ ലീഗ്','Seoul Economic Daily, Star News, Lao Dong',[
 (0,lambda T:num(0,'149',300)+h(0,f'{R}കളി</span>',120)),
 (2,lambda T:num(T(2),'128',300)+h(T(3),f'{R}ഗോൾ!</span>',120)+row(MC(T(2),'9',340))),
 (4,lambda T:k(T(4),'127 ഗോളിലെത്താൻ എടുത്ത കളി')+lst((T(4),T(8)),[('സോൺ ഹ്യൂങ് മിൻ','333'),('ഹാലൻഡ്','149')])+card(T(8),'പകുതിയിൽ താഴെ കളി','','font-size:66px;text-align:center')),
 (10,lambda T:k(T(10),'ന്യൂകാസിൽ × സിറ്റി · ഡിസംബർ 26')+num(T(11),"17'",280)+h(T(13),f'ഹാലൻഡ് · {R}ഇടംകാൽ ഗോൾ</span>',92)),
 (16,lambda T:k(T(16),'പിന്നെ')+h(T(17),f'ഡോക്കുവിന്റെ ഗോളിന്<br>{R}അസിസ്റ്റ്</span>',100)+card(T(20),'ന്യൂകാസിൽ 1 – 2 സിറ്റി','','font-size:84px;text-align:center')),
 (24,lambda T:k(T(24),'പ്രീമിയർ ലീഗ് · എക്കാലത്തെയും ഗോൾ')+lst((T(24),T(24),T(25)),[('16. ഹാലൻഡ്','128'),('സോൺ','127'),('ഹാസൽബെയ്ങ്ക്','127')])+h(T(31),f'ഹാലൻഡ് ഇനി {R}16-ാമത്</span>',84)),
 (33,lambda T:k(T(33),'ഈ സീസൺ')+row(st(T(35),'16','ലീഗ് ഗോൾ'),st(T(38),'6','തുടർച്ചയായ കളിയിൽ ഗോൾ'))),
 (42,lambda T:k(T(42),'മുന്നിലുള്ള റെക്കോർഡ്')+num(T(45),'260',300)+h(T(43),f'അലൻ {R}ഷിയറർ</span>',110)+card(T(45),'441 കളിയിൽ','','font-size:66px;text-align:center')),
 (48,lambda T:h(T(48),f'ഹാലൻഡ് ഷിയററെ<br>{R}മറികടക്കുമോ?</span>',104)+row(card(T(50),'ഉറപ്പ്','','font-size:70px;text-align:center;flex:1'),card(T(50),'പ്രയാസം','','font-size:70px;text-align:center;flex:1'))+card(T(51),'കമന്റ് ചെയ്യൂ<small>എല്ലാ സ്കോറും രാവിലെ 7-ന് · @sportiq_24</small>','','font-size:72px'))])
stadium('hl',['#6cabdd','#6cabdd','#1c2c5b','#ffffff','#6cabdd','#0b2a4a'])
