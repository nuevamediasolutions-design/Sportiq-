from lib import *
from hnc import *
R='<span style="color:ACC">'
KBFC=lambda t,w=360:js(t,'#f7c600','#1d3f94','KB',w,80)
BFC=lambda t,w=360:js(t,'#1747a6','#ffffff','BFC',w,60)
def lst(ts,items,hl=-1): return ''.join(f'<div class="a" data-t="{t}" style="margin-top:20px;display:flex;justify-content:space-between;align-items:center;background:{"rgba(247,198,0,.40)" if i==hl else "rgba(255,255,255,.12)"};border-left:14px solid ACC;padding:22px 28px 10px;font-weight:800;font-size:58px"><span>{a}</span><span style="color:ACC">{b}</span></div>' for i,(t,(a,b)) in enumerate(zip(ts,items)))
build('kbb3',['#060b1c','#10235a','#1d3f94','#ffd21f','#0a1638'],'foot','ഐഎസ്എൽ · ബ്ലാസ്റ്റേഴ്സ്','Khel Now, Onmanorama, SportsAdda, The Hindu',[
 (0,lambda T:k(0,'ഏഴ് കളിയായി')+num(0,'7',330)+h(T(2),f'{R}തോൽവിയില്ല</span>',130)),
 (3,lambda T:k(T(3),'കോച്ച് ആഷ്‌ലി വെസ്റ്റ്‌വുഡ്')+h(T(5),f'"ആദ്യ ആറിൽ<br>നിൽക്കുന്നത് തന്നെ<br>{R}അത്ഭുതം"</span>',100)+KBFC(T(6),300)),
 (11,lambda T:k(T(11),'ഇന്ന് · ജനുവരി 3 · ഞായർ')+h(T(12),f'രാത്രി {R}7:30</span>',140)+card(T(14),'ശ്രീ കണ്ഠീരവ സ്റ്റേഡിയം','ബെംഗളൂരു','font-size:64px;text-align:center')+h(T(15),f'{R}തെക്കൻ ഡെർബി</span>',100)),
 (17,lambda T:k(T(17),'ബെംഗളൂരു എഫ്‌സി · 9 കളി')+row(st(T(18),'6','ജയം'),st(T(18),'3','സമനില'),st(T(18),'0','തോൽവി'))+h(T(22),f'{R}21</span> പോയിന്റ്',110)+BFC(T(21),260)),
 (25,lambda T:k(T(25),'ഐഎസ്എൽ പട്ടിക')+lst((T(25),T(25),T(27)),[('1. ബെംഗളൂരു','21'),('…',''),('6. ബ്ലാസ്റ്റേഴ്സ്','14')],2)),
 (29,lambda T:k(T(29),'പ്രീസീസൺ കിട്ടിയത്')+num(T(29),'7',330)+h(T(30),f'{R}ദിവസം</span> മാത്രം',120)),
 (36,lambda T:k(T(36),'ജനുവരിയിൽ പുതിയ സൈനിംഗ്')+paper(T(36),T(39),'ഇല്ല')),
 (41,lambda T:h(T(41),f'ഒരു<br>{R}ഓർമ</span>',150)+KBFC(T(43),300)),
 (45,lambda T:k(T(45),'ഏപ്രിൽ 11, 2026 · ഇതേ മൈതാനം')+lst((T(45),T(52)),[('ബെംഗളൂരു','1'),('ബ്ലാസ്റ്റേഴ്സ്','2')],1)+card(T(49),'0–1ന് പിന്നിൽ നിന്ന ശേഷം','ഗോൾ: ബെർട്ടോമ്യു, ഫ്രാഞ്ചു','font-size:60px;text-align:center')),
 (56,lambda T:h(T(56),f'ചരിത്രം<br>{R}ആവർത്തിക്കുമോ?</span>',92)+row(BFC(T(56),260),KBFC(T(57),260))+card(T(58),'സ്കോർ പ്രവചിക്കൂ<small>ഫലം നാളെ രാവിലെ 7-ന് · @sportiq_24</small>','','font-size:70px'))])
stadium('kbb3',['#f7c600','#1d3f94','#1747a6','#ffffff','#f7c600','#10235a'])
