from lib import *
R='<span style="color:ACC">'
P='M62 18L20 42L6 88L38 98L44 80V188H156V80L162 98L194 88L180 42L138 18C128 34 72 34 62 18Z'
def one(t,txt,w=520,fs=92): return f'<div class="a" data-t="{t}" style="text-align:center;margin-top:8px"><svg width="{w}" height="{w}" viewBox="0 0 200 200"><path d="{P}" fill="#ffd21f"/><path d="M62 18C72 34 128 34 138 18L130 14C120 26 80 26 70 14ZM6 88L38 98L40 90L9 80ZM194 88L162 98L160 90L191 80ZM44 178H156V188H44Z" fill="#123a8c"/><text x="100" y="146" text-anchor="middle" font-family="Anek Malayalam" font-weight="800" font-size="{fs}" fill="#123a8c">{txt}</text></svg></div>'
def form(T):
    r=[('ഡിസംബർ 10','ഡൽഹി','1 - 1'),('ഡിസംബർ 14','പഞ്ചാബ്','0 - 0'),('ഡിസംബർ 20','ഒഡീഷ','0 - 0')]
    return ''.join(f'<div class="a" data-t="{T(4)+i*.4:.2f}" style="margin-top:20px;display:flex;justify-content:space-between;align-items:center;background:rgba(255,255,255,.12);border-left:14px solid ACC;padding:20px 28px 8px;font-weight:800;font-size:58px"><span><small style="font-size:36px;opacity:.8">{a}</small> {b}</span><span style="color:ACC;font-size:74px">{c}</span></div>' for i,(a,b,c) in enumerate(r))
def sbar(t,n,v,frac,c): return f'<div class="a" data-t="{t}" style="margin-top:30px"><div style="display:flex;justify-content:space-between;align-items:baseline;font-weight:800;font-size:60px"><span>{n}</span><span style="font-size:130px;line-height:1.1">{v}</span></div><div style="height:74px;background:rgba(255,255,255,.14)"><div style="height:74px;width:{frac*100:.0f}%;background:{c}"></div></div></div>'
def balls(t,n): return '<div style="display:flex;flex-wrap:wrap;gap:26px 40px;margin-top:30px">'+''.join(f'<div class="a" data-t="{t+i*.13:.2f}"><svg width="270" height="200" viewBox="0 0 135 100"><circle cx="46" cy="50" r="34" fill="#fff" stroke="#222" stroke-width="3"/><path d="M46 36l13 10-5 15H38l-5-15Z" fill="#222"/><path d="M88 52l14 16 26-34" fill="none" stroke="ACC" stroke-width="11"/></svg></div>' for i in range(n))+'</div>'
build('od',['#050d24','#0d2358','#1c469e','#ffd21f','#081a44'],'foot','ബ്ലാസ്റ്റേഴ്സ് · മത്സരഫലം','ESPN, Sofascore, NationPress',[
 (0,lambda T:num(0,'7',330)+h(0,f'കളിയായി<br>{R}തോൽവിയില്ല!</span>',130)+card(T(1),'ഐഎസ്എൽ 2026-27')),
 (3,lambda T:h(T(3),f'പക്ഷേ ജയിച്ചിട്ട്<br>{R}3 കളിയായി!</span>',108)+form(T)),
 (7,lambda T:k(T(7),'ഇന്ന് · ഭുവനേശ്വർ')+vs(T(7),'0','ഒഡീഷ','0','ബ്ലാസ്റ്റേഴ്സ്')+h(T(9),'സമനില',160,'ACC')),
 (14,lambda T:k(T(14),'ഈ സീസണിൽ ഒഡീഷ')+num(T(16),'0',400)+h(T(19),'ജയം',150)+card(T(21),'8 കളി · 3 സമനില · 5 തോൽവി','','font-size:56px')),
 (22,lambda T:k(T(22),'എന്നിട്ടും')+h(T(23),'ഷോട്ടുകൾ',120)+sbar(T(24),'ഒഡീഷ','15',1,'ACC')+sbar(T(27),'ബ്ലാസ്റ്റേഴ്സ്','10',.667,'#8fb4ff')),
 (28,lambda T:h(T(28),f'രക്ഷിച്ചത്<br>{R}ആര്?</span>',160)+one(T(28),'?')),
 (32,lambda T:k(T(32),'ഗോൾകീപ്പർ')+h(T(33),'അമരീന്ദർ സിംഗ്',104)+h(T(35),f'{R}6 സേവ്!</span>',170)+balls(T(36),6)),
 (39,lambda T:k(T(39),'പരിക്ക്')+h(T(40),f'ക്യാപ്റ്റൻ {R}ലൂണ</span><br>ഇല്ലാതെ',130)+one(T(40),'ലൂണ',440,38)),
 (44,lambda T:row(st(T(44),'9','കളി'),st(T(46),'14','പോയിന്റ്'))+h(T(48),'പോയിന്റ് പട്ടികയിൽ',80)+h(T(49),f'{R}ആറാമത്</span>',170)),
 (50,lambda T:k(T(50),'അടുത്ത കളി')+h(T(52),f'ജനുവരി {R}3</span>',160)+card(T(54),'ബെംഗളൂരു എഫ്‌സി','എതിരാളി','font-size:92px')+card(T(55),'8 കളി · 6 ജയം · 2 സമനില','തോൽവി പൂജ്യം','font-size:56px')),
 (60,lambda T:h(T(60),'ഈ സമനില എന്താണ്?',92)+card(T(62),'നേടിയ 1 പോയിന്റോ?','','font-size:76px')+card(T(66),'കളഞ്ഞ 2 പോയിന്റോ?','','font-size:76px')+k(T(68),'കമന്റ് ചെയ്യൂ · @sportiq_24 ഫോളോ ചെയ്യൂ'))])
stadium('od',['#ffd21f','#ffd21f','#b58cff','#ffffff','#6a3fb5','#2d5fc4'])
