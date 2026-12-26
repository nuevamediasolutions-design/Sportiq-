from lib import *
from hnc import *
PAL=lambda t,w=360:js(t,'#1b458f','#c4122e','P',w,80)
ARS=lambda t,w=360:js(t,'#ef0107','#ffffff','A',w,80)
def lst(ts,items): return ''.join(f'<div class="a" data-t="{t}" style="margin-top:20px;display:flex;justify-content:space-between;align-items:center;background:rgba(255,255,255,.12);border-left:14px solid ACC;padding:22px 28px 10px;font-weight:800;font-size:60px"><span>{a}</span><span style="color:ACC">{b}</span></div>' for t,(a,b) in zip(ts,items))
def form(t,res): return f'<div class="a" data-t="{t}" style="display:flex;gap:18px;justify-content:center;margin-top:30px">'+''.join(f'<div style="width:200px;height:200px;border-radius:24px;background:{"#f2c14e" if r=="D" else "#2fae5b"};color:#111;font-size:120px;font-weight:800;text-align:center;line-height:230px">{"സ" if r=="D" else "ജ"}</div>' for r in res)+'</div>'
build('f18',['#0c0610','#2a0d1c','#7a1630','#ffd34d','#1a0812'],'foot','പ്രീമിയർ ലീഗ്','Sports Mole, Daily AFC',[
 (0,lambda T:k(0,'തുടർച്ചയായി')+num(0,'4',320)+h(T(1),f'തവണ ജയിച്ച {R}മൈതാനം</span>',104)),
 (5,lambda T:h(T(5),f'പക്ഷേ ആഴ്സണലിനെ<br>പേടിപ്പിക്കുന്ന<br>{R}ഒരു കണക്ക്</span>',100)+ARS(T(6),360)),
 (10,lambda T:k(T(10),'ഇന്ത്യൻ സമയം · തിങ്കൾ')+h(T(11),f'രാത്രി {R}12:30</span>',130)+row(PAL(T(13)),ARS(T(15)))+row(card(T(13),'പാലസ്','','font-size:58px;text-align:center;flex:1'),card(T(15),'ആഴ്സണൽ','','font-size:58px;text-align:center;flex:1'))),
 (16,lambda T:k(T(16),'ടേബിൾ')+row(st(T(16),'1','ആഴ്സണൽ'),st(T(18),'18','പാലസ്'))+card(T(20),'പാലസ് തരംതാഴ്ത്തൽ മേഖലയിൽ','സുരക്ഷിത സ്ഥാനത്തുനിന്ന് 1 പോയിന്റ് അകലെ','font-size:60px;text-align:center')),
 (22,lambda T:k(T(22),'സെൽഹേഴ്സ്റ്റ് പാർക്ക് · അവസാന 4 ലീഗ് കളി')+form(T(24),'WWWW')+h(T(28),f'നാലും {R}ആഴ്സണലിന്</span>',110)),
 (30,lambda T:k(T(30),'പക്ഷേ · അവസാന 3 എവേ കളി')+form(T(31),'DDD')+h(T(36),f'മൂന്നിലും {R}സമനില</span>',110)),
 (38,lambda T:k(T(38),'പാലസിന് തിരിച്ചടി')+PAL(T(39),400)+h(T(40),f'{R}മറ്റേറ്റ</span> പുറത്ത്?',110)+card(T(42),'പരിക്ക് · റിപ്പോർട്ട്','','font-size:60px;text-align:center')),
 (44,lambda T:k(T(44),'തോമസ് ഫ്രാങ്കിന് കീഴിൽ ഹോം')+num(T(48),'3/4',300)+h(T(52),f'കളി {R}ജയിച്ചു</span>',110)),
 (54,lambda T:h(T(54),'നിങ്ങളുടെ പ്രവചനം?',104)+row(PAL(T(54),280),ARS(T(55),280))+card(T(56),'സ്കോർ കമന്റ് ചെയ്യൂ<small>ഫലം നാളെ രാവിലെ 7-ന് · @sportiq_24</small>','','font-size:70px'))])
stadium('f18',['#1b458f','#c4122e','#ef0107','#ffffff','#1b458f','#ef0107'])
