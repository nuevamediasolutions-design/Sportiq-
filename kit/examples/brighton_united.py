from lib import *
from hnc import *
MU=lambda t,w=360:js(t,'#da1f26','#ffffff','M',w,80)
BHA=lambda t,w=360:js(t,'#0057b8','#ffffff','B',w,80,True)
def lst(ts,items,hl=-1): return ''.join(f'<div class="a" data-t="{t}" style="margin-top:20px;display:flex;justify-content:space-between;align-items:center;background:{"rgba(218,31,38,.55)" if i==hl else "rgba(255,255,255,.12)"};border-left:14px solid ACC;padding:22px 28px 10px;font-weight:800;font-size:60px"><span>{a}</span><span style="color:ACC">{b}</span></div>' for i,(t,(a,b)) in enumerate(zip(ts,items)))
X='<span style="color:#ff5a5a">✗</span>'
build('mub',['#16050a','#4a0b14','#8a1420','#ffd21f','#2a0810'],'foot','പ്രീമിയർ ലീഗ്','Football Lowdown, Khel Now, API-Sports',[
 (0,lambda T:k(0,'ക്രിസ്മസിന്')+h(0,f'ഏറ്റവും<br>{R}താഴെ</span>',140)+MU(T(2),300)),
 (4,lambda T:h(T(4),f'ഇപ്പോൾ<br>{R}2 ജയം!</span>',140)+lst((T(8),T(9)),[('× ഫോറസ്റ്റ്','2–0'),('× സണ്ടർലാൻഡ്','2–0')])),
 (13,lambda T:k(T(13),'മാഞ്ചസ്റ്റർ യുണൈറ്റഡ്')+num(T(15),'15',300)+h(T(16),f'{R}സ്ഥാനത്ത്</span>',110)),
 (17,lambda T:h(T(17),f'വലിയ<br>{R}പരീക്ഷ</span>',130)+k(T(18),'നാളെ · ജനുവരി 2')+h(T(19),f'വൈകിട്ട് {R}6:00</span>',120)),
 (23,lambda T:k(T(23),'എതിരാളി · അമെക്സ് സ്റ്റേഡിയം')+BHA(T(23),340)+h(T(24),f'ബ്രൈറ്റൺ<br>{R}മൂന്നാമത്</span>',110)),
 (27,lambda T:k(T(27),'ബ്രൈറ്റൺ · ലീഗിൽ')+num(T(28),'6',300)+h(T(29),f'കളി {R}തോൽവിയില്ല</span>',110)),
 (32,lambda T:k(T(32),'പോയിന്റ് പട്ടിക · 18 കളി')+lst((T(33),T(35)),[('3. ബ്രൈറ്റൺ','34'),('15. യുണൈറ്റഡ്','17')],1)+row(BHA(T(33),260),MU(T(35),260))),
 (37,lambda T:k(T(37),'യുണൈറ്റഡ് · പരിക്ക്')+lst((T(40),T(41),T(42),T(44),T(45)),[(f'കുഞ്ഞ',X),('ഷെഷ്കോ',X),('ഡി ലിഗ്റ്റ്',X),('യോറോ',X),('ബലേബ',X)])),
 (48,lambda T:k(T(48),'സസ്പെൻഷൻ')+h(T(48),f'ആന്ദ്രേ<br>{R}സാന്റോസ്</span>',130)+card(T(50),'നാളെ കളിക്കില്ല','','font-size:70px;text-align:center')),
 (51,lambda T:h(T(51),f'കുതിപ്പോ?<br>{R}തടയലോ?</span>',120)+row(MU(T(51),260),BHA(T(54),260))+card(T(56),'സ്കോർ പ്രവചിക്കൂ<small>ഫലം മറ്റന്നാൾ രാവിലെ 7-ന് · @sportiq_24</small>','','font-size:70px'))])
stadium('mub',['#da1f26','#ffffff','#0057b8','#da1f26','#ffd21f','#8a1420'])
