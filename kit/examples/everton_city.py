from lib import *
from hnc import *
CITY=lambda t,w=360:js(t,'#6cabdd','#1c2c5b','C',w,80)
EVE=lambda t,w=360:js(t,'#003399','#ffffff','E',w,80)
ARS=lambda t,w=360:js(t,'#ef0107','#ffffff','A',w,80)
def lst(ts,items): return ''.join(f'<div class="a" data-t="{t}" style="margin-top:20px;display:flex;justify-content:space-between;align-items:center;background:rgba(255,255,255,.12);border-left:14px solid ACC;padding:22px 28px 10px;font-weight:800;font-size:60px"><span>{a}</span><span style="color:ACC">{b}</span></div>' for t,(a,b) in zip(ts,items))
build('f29',['#06101c','#0d2440','#1f4f7a','#6cabdd','#081828'],'foot','പ്രീമിയർ ലീഗ്','Sports Mole, The Sun Nigeria, Sport News Africa',[
 (0,lambda T:num(0,'4',340)+h(0,f'പോയിന്റ് {R}ദൂരം</span>',120)),
 (2,lambda T:k(T(2),'ഇന്ന് രാത്രി')+h(T(4),f'4 → {R}1?</span>',170)+row(ARS(T(2),300),CITY(T(5),300))),
 (7,lambda T:k(T(7),'പോയിന്റ് പട്ടിക')+lst((T(7),T(11)),[('1. ആഴ്സണൽ','38'),('2. മാൻ. സിറ്റി','34')])),
 (15,lambda T:k(T(15),'ഇന്ത്യൻ സമയം')+h(T(17),f'ബുധൻ പുലർച്ചെ<br>{R}1:45</span>',120)+row(EVE(T(20),240),CITY(T(20),240))+card(T(21),'എവർട്ടൺ × സിറ്റി','ഹിൽ ഡിക്കിൻസൺ സ്റ്റേഡിയം','font-size:66px;text-align:center')),
 (23,lambda T:k(T(23),'എവർട്ടൺ · അവസാന 11 ലീഗ് കളി')+num(T(28),'2',300)+h(T(29),f'ജയം {R}മാത്രം</span>',110)),
 (31,lambda T:k(T(31),'എവർട്ടണിന് നഷ്ടം')+h(T(32),f'ജാക്ക് {R}ഗ്രീലിഷ്</span>',120)+card(T(34),'സിറ്റിയിൽ നിന്ന് ലോണിൽ','സ്വന്തം ക്ലബ്ബിനെതിരെ കളിക്കാനാവില്ല','font-size:66px;text-align:center')),
 (37,lambda T:k(T(37),'ആഴ്സണൽ · അടുത്ത ദിവസം')+row(ARS(T(37),300),js(T(41),'#ffffff','#111111','F',300,80))+card(T(41),'ഫുൾഹാം × ആഴ്സണൽ','','font-size:70px;text-align:center')),
 (42,lambda T:k(T(42),'സിറ്റി ജയിച്ചാൽ')+num(T(47),'1',340)+h(T(48),f'പോയിന്റ് {R}മാത്രം</span>',110)),
 (49,lambda T:h(T(49),'നിങ്ങളുടെ പ്രവചനം?',104)+row(EVE(T(50),280),CITY(T(50),280))+card(T(52),'സ്കോർ കമന്റ് ചെയ്യൂ<small>ഫലം രാവിലെ 7-ന് · @sportiq_24</small>','','font-size:70px'))])
stadium('f29',['#003399','#ffffff','#6cabdd','#1c2c5b','#ffffff','#003399'])
