from lib import *
R='<span style="color:ACC">'
def lst(ts,items): return ''.join(f'<div class="a" data-t="{t}" style="margin-top:22px;background:rgba(255,255,255,.12);border-left:14px solid ACC;padding:22px 28px 10px;font-weight:800"><div style="font-size:44px;color:ACC">{a}</div><div style="font-size:66px;line-height:1.2">{b}</div></div>' for t,(a,b) in zip(ts,items))
def cal(t,d,lab): return f'<div class="a" data-t="{t}" style="text-align:center;margin-top:20px"><svg width="400" height="400" viewBox="0 0 200 200"><rect x="20" y="30" width="160" height="150" rx="14" fill="#fff"/><rect x="20" y="30" width="160" height="44" rx="14" fill="ACC"/><rect x="20" y="58" width="160" height="16" fill="ACC"/><path d="M60 18V44M140 18V44" stroke="#333" stroke-width="10" stroke-linecap="round"/><text x="100" y="62" text-anchor="middle" font-family="Anek Malayalam" font-weight="800" font-size="26" fill="#12041f">{lab}</text><text x="100" y="158" text-anchor="middle" font-family="Anek Malayalam" font-weight="800" font-size="84" fill="#12041f">{d}</text></svg></div>'
build('bd',['#12041f','#2d0a4a','#5a1a8a','#00ff85','#1a0630'],'foot','ബോക്സിംഗ് ഡേ','Sports Illustrated, 101 Great Goals',[
 (0,lambda T:k(0,'കഴിഞ്ഞ വർഷം ബോക്സിംഗ് ഡേ')+num(T(2),'1',300)+h(T(6),'ഒരേയൊരു കളി',110)),
 (8,lambda T:k(T(8),'ഇത്തവണ')+num(T(8),'7!',360)+h(T(9),f'{R}കളികൾ</span>',110)),
 (10,lambda T:h(T(10),'ക്രിസ്മസിന്റെ പിറ്റേന്ന്',96)+cal(T(12),'26','ഡിസം · ശനി')+h(T(15),f'ഫുട്ബോൾ {R}ഉത്സവം</span>',100)),
 (17,lambda T:row(st(T(17),'7','ശനി'),st(T(17),'3','ഞായർ'))+card(T(19),'10 കളികൾ, രണ്ട് ദിവസം','','font-size:66px;text-align:center')),
 (21,lambda T:k(T(21),'ഇന്ത്യൻ സമയം · ശനി')+lst((T(23),),[('വൈകിട്ട് 6:00','ആസ്റ്റൺ വില്ല × ലീഡ്സ്')])+lst((T(28),),[('രാത്രി 11:00','ഹൾ സിറ്റി × ലിവർപൂൾ')])),
 (33,lambda T:h(T(33),f'ഏറ്റവും വലിയ<br>{R}പോരാട്ടം</span>',110)+lst((T(36),),[('ഞായർ പുലർച്ചെ 1:30','ന്യൂകാസിൽ × മാഞ്ചസ്റ്റർ സിറ്റി')])),
 (41,lambda T:k(T(41),'ഓരോ ക്ലബ്ബിനും')+row(st(T(46),'4','കളി'),st(T(44),'13','ദിവസം'))+card(T(44),'ഡിസം 26 → ജനു 7','','font-size:70px;text-align:center')),
 (48,lambda T:h(T(48),f'ക്ഷീണം താങ്ങുന്നവർ<br>{R}ടേബിളിൽ കുതിക്കും</span>',100)),
 (52,lambda T:h(T(52),'വലിയ കളി ആര് ജയിക്കും?',96)+row(card(T(58),'ന്യൂകാസിൽ','','font-size:70px;text-align:center;flex:1'),card(T(59),'സിറ്റി','','font-size:70px;text-align:center;flex:1'))+card(T(60),'കമന്റ് ചെയ്യൂ<small>ഫോളോ: @sportiq_24</small>','','font-size:76px'))])
stadium('bd',['#241773','#6cabdd','#ffffff','#00ff85','#c8102e','#000000'])
