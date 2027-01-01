from lib import *
from hnc import *
R='<span style="color:ACC">'
KBFC=lambda t,w=360:js(t,'#f7c600','#1d3f94','KB',w,80)
BFC=lambda t,w=360:js(t,'#1747a6','#ffffff','BFC',w,60)
def lst(ts,items,hl=-1): return ''.join(f'<div class="a" data-t="{t}" style="margin-top:20px;display:flex;justify-content:space-between;align-items:center;background:{"rgba(247,198,0,.40)" if i==hl else "rgba(255,255,255,.12)"};border-left:14px solid ACC;padding:22px 28px 10px;font-weight:800;font-size:58px"><span>{a}</span><span style="color:ACC">{b}</span></div>' for i,(t,(a,b)) in enumerate(zip(ts,items)))
def form(t,res): return f'<div class="a" data-t="{t}" style="display:flex;gap:12px;justify-content:center;margin-top:30px">'+''.join(f'<div style="width:130px;height:150px;border-radius:20px;background:{"#2fae5b" if r=="W" else ("#8a8f98" if r=="D" else "#e5484d")};color:#fff;font-size:56px;font-weight:800;text-align:center;line-height:168px">{"ജ" if r=="W" else ("സ" if r=="D" else "തോ")}</div>' for r in res)+'</div>'
build('kbb',['#060b1c','#10235a','#1d3f94','#ffd21f','#0a1638'],'foot','ഐഎസ്എൽ · ബ്ലാസ്റ്റേഴ്സ്','ISL, The Goalpost, The Stats Zone, Dongqiudi',[
 (0,lambda T:h(0,f'ഒന്നാമൻ<br>× {R}ആറാമൻ</span>',150)+row(BFC(T(0),300),KBFC(T(1),300))),
 (3,lambda T:k(T(3),'തോൽവി അറിയാത്തവർ')+h(T(5),f'ബെംഗളൂരുവിന്റെ<br>{R}തട്ടകത്തിലേക്ക്</span>',100)+KBFC(T(7),320)),
 (8,lambda T:k(T(8),'നാളെ · ജനുവരി 3 · ഞായർ')+h(T(9),f'രാത്രി {R}7:30</span>',140)+card(T(11),'ശ്രീ കണ്ഠീരവ സ്റ്റേഡിയം','ബെംഗളൂരു','font-size:64px;text-align:center')+h(T(14),f'{R}തെക്കൻ ഡെർബി</span>',100)),
 (16,lambda T:k(T(16),'ബെംഗളൂരു എഫ്‌സി · 9 കളി')+row(st(T(18),'6','ജയം'),st(T(20),'3','സമനില'),st(T(18),'0','തോൽവി'))+h(T(22),f'{R}21</span> പോയിന്റ്',110)),
 (26,lambda T:k(T(26),'ഐഎസ്എൽ പട്ടിക')+lst((T(26),T(26),T(27),T(28)),[('1. ബെംഗളൂരു','21'),('4. ചെന്നൈയിൻ','18'),('5. ഗോവ','15'),('6. ബ്ലാസ്റ്റേഴ്സ്','14')],3)),
 (30,lambda T:k(T(30),'ബ്ലാസ്റ്റേഴ്സ് · അവസാന 3 കളി')+form(T(30),'DDD')+lst((T(31),T(32),T(33)),[('× എസ്‌സി ഡൽഹി','1–1'),('× പഞ്ചാബ്','0–0'),('× ഒഡീഷ','0–0')])+h(T(35),f'3 കളി · {R}ജയമില്ല</span>',96)),
 (38,lambda T:h(T(38),f'ഓർമയുണ്ടോ<br>{R}2023?</span>',120)+card(T(41),'ഐഎസ്എൽ പ്ലേഓഫ് · ബെംഗളൂരു','','font-size:62px;text-align:center')),
 (42,lambda T:k(T(42),'വിവാദ ഫ്രീകിക്ക് ഗോൾ')+h(T(42),f'{R}ഛേത്രി</span>',150)+card(T(47),'ബ്ലാസ്റ്റേഴ്സ് കളം വിട്ടു','','font-size:72px;text-align:center')),
 (51,lambda T:k(T(51),'കോച്ച് ആഷ്‌ലി വെസ്റ്റ്‌വുഡ്')+h(T(53),f'കുതിപ്പ്<br>{R}തടയുമോ?</span>',130)+row(BFC(T(53),260),KBFC(T(55),260))+card(T(56),'സ്കോർ പ്രവചിക്കൂ<small>ഫലം തിങ്കൾ രാവിലെ 7-ന് · @sportiq_24</small>','','font-size:70px'))])
stadium('kbb',['#f7c600','#1d3f94','#1747a6','#ffffff','#f7c600','#10235a'])
