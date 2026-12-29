from lib import *
from hnc import *
ARS=lambda t,w=360:js(t,'#ef0107','#ffffff','A',w,80)
FUL=lambda t,w=360:js(t,'#ffffff','#111111','F',w,80)
def lst(ts,items): return ''.join(f'<div class="a" data-t="{t}" style="margin-top:20px;display:flex;justify-content:space-between;align-items:center;background:rgba(255,255,255,.12);border-left:14px solid ACC;padding:22px 28px 10px;font-weight:800;font-size:60px"><span>{a}</span><span style="color:ACC">{b}</span></div>' for t,(a,b) in zip(ts,items))
build('f30',['#160608','#3a0c12','#8a1520','#ff4d5a','#200a0e'],'foot','പ്രീമിയർ ലീഗ്','Sports Mole, Squawka, Nacionale',[
 (0,lambda T:h(0,f'ഒന്നാമൻ<br>{R}പതിനെട്ടാമന്റെ</span><br>മൈതാനത്ത്',120)+row(ARS(0,280),FUL(T(1),280))),
 (3,lambda T:h(T(3),f'ഇത്<br>{R}എളുപ്പമാണോ?</span>',110)),
 (6,lambda T:k(T(6),'ഇന്ത്യൻ സമയം')+h(T(8),f'വ്യാഴം പുലർച്ചെ<br>{R}1:00</span>',120)+card(T(12),'ഫുൾഹാം × ആഴ്സണൽ','ക്രേവൻ കോട്ടേജ് · ലണ്ടൻ ഡെർബി','font-size:66px;text-align:center')),
 (18,lambda T:k(T(18),'പോയിന്റ് പട്ടിക · 17 കളി')+lst((T(20),T(24)),[('1. ആഴ്സണൽ','38'),('18. ഫുൾഹാം','13')])+row(ARS(T(22),260),FUL(T(25),260))),
 (28,lambda T:k(T(28),'ഫുൾഹാം · കഴിഞ്ഞ കളി')+vs(T(30),'0','ഫുൾഹാം','4','ബ്രൈറ്റൺ',hi=1)),
 (36,lambda T:k(T(36),'ആഴ്സണൽ · കഴിഞ്ഞ കളി')+vs(T(37),'1','പാലസ്','1','ആഴ്സണൽ')+h(T(39),f'{R}സമനില</span>',110)),
 (41,lambda T:k(T(41),'പരിക്ക്')+h(T(42),f'ബുക്കായോ {R}സാക്ക</span>',120)+card(T(44),'തിരിച്ചുവരവ് ഇനിയും ഉറപ്പില്ല','','font-size:66px;text-align:center')),
 (48,lambda T:h(T(48),f'ലീഡ് കൂട്ടുമോ?<br>{R}ഞെട്ടലോ?</span>',112)+row(FUL(T(51),260),ARS(T(48),260))+card(T(53),'സ്കോർ പ്രവചിക്കൂ<small>ഫലം നാളെ രാവിലെ 7-ന് · @sportiq_24</small>','','font-size:70px'))])
stadium('f30',['#ef0107','#ffffff','#111111','#ef0107','#ffffff','#9c0a12'])
