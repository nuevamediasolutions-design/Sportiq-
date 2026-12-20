from lib import *
from importlib import import_module
R='<span style="color:ACC">'
P='M62 18L20 42L6 88L38 98L44 80V188H156V80L162 98L194 88L180 42L138 18C128 34 72 34 62 18Z'
def js(txt,w=560,fs=92): return f'<svg width="{w}" height="{w}" viewBox="0 0 200 200"><path d="{P}" fill="#ffd21f"/><path d="M62 18C72 34 128 34 138 18L130 14C120 26 80 26 70 14ZM6 88L38 98L40 90L9 80ZM194 88L162 98L160 90L191 80ZM44 178H156V188H44Z" fill="#123a8c"/><path d="M156 80V188H140C150 150 150 110 148 70Z" fill="#000" opacity=".12"/><text x="100" y="146" text-anchor="middle" font-family="Anek Malayalam" font-weight="800" font-size="{fs}" fill="#123a8c">{txt}</text></svg>'
def one(t,txt,w=560,fs=92): return f'<div class="a" data-t="{t}" style="text-align:center;margin-top:8px">{js(txt,w,fs)}</div>'
def grid(t,n,last=None):
    q=lambda i:f'<svg width="140" height="140" viewBox="0 0 200 200"><path d="{P}" fill="{"#ffd21f" if i<11 else "#ffffff"}"/><text x="100" y="146" text-anchor="middle" font-family="Anek Malayalam" font-weight="800" font-size="96" fill="#123a8c">{i+1 if i<11 else "?"}</text></svg>'
    return '<div style="display:flex;flex-wrap:wrap;gap:12px 14px;margin-top:26px">'+''.join(f'<div class="a" data-t="{round((t if i<11 else last)+ (i*.05 if i<11 else 0),2)}">{q(i)}</div>' for i in range(n))+'</div>'
def bars(rows):
    return ''.join(f'<div class="a" data-t="{t}" style="margin-top:34px"><div style="display:flex;justify-content:space-between;align-items:baseline;font-weight:800;font-size:60px"><span>{n}</span><span style="font-size:110px;line-height:1.1;color:ACC">{g}</span></div><div style="height:60px;background:rgba(255,255,255,.14)"><div style="height:60px;width:{g/11*100:.0f}%;background:ACC"></div></div></div>' for t,n,g in rows)
build('mal',['#050d24','#0d2358','#1c469e','#ffd21f','#081a44'],'foot','ബ്ലാസ്റ്റേഴ്സ് · മലയാളികൾ','myKhel, Khel Now, വിക്കിപീഡിയ',[
 (0,lambda T:h(0,f'കേരളത്തിന്റെ<br>{R}സ്വന്തം ടീം.</span>',124)+h(0,'ഗോളടിച്ച മലയാളികൾ?',84)+one(0,'?',500)),
 (3,lambda T:k(T(3),'ഐഎസ്എൽ · 2014 - 2026')+num(T(5),'12',400)+h(T(9),'സീസൺ',150)+'<div style="display:flex;gap:12px;margin-top:30px">'+''.join(f'<div class="a" data-t="{round(T(5)+i*.08,2)}" style="flex:1;height:120px;background:ACC"></div>' for i in range(12))+'</div>'),
 (10,lambda T:k(T(10),'ബ്ലാസ്റ്റേഴ്സിനായി ഗോളടിച്ച മലയാളികൾ')+h(T(13),f'വെറും {R}11 പേർ!</span>',128)+grid(T(14),11)),
 (16,lambda T:k(T(16),'ഈ സീസണിൽ')+h(T(18),f'{R}പന്ത്രണ്ടാമൻ</span><br>എത്തി!',120)+grid(T(16),12,T(18))+h(T(19),'ആരാണത്?',110)),
 (20,lambda T:k(T(20),'ഐഎസ്എൽ ഗോളുകൾ')+h(T(20),'മുന്നിലുള്ളവർ',110)+bars([(T(23),'സി കെ വിനീത്',11),(T(28),'സഹൽ അബ്ദുൽ സമദ്',10),(T(32),'രാഹുൽ കെ പി',8)])),
 (36,lambda T:h(T(36),f'ഇനി ആ<br>{R}പന്ത്രണ്ടാമൻ</span>',130)+one(T(36),'12',560)),
 (39,lambda T:k(T(39),'മലപ്പുറം · 22 വയസ്സ്')+h(T(40),f'മുഹമ്മദ്<br>{R}സനാൻ</span>',150)+one(T(40),'സനാൻ',520,30)),
 (44,lambda T:k(T(44),'2026 ഡിസംബർ 6 · കൊച്ചി')+vs(T(47),'4','ബ്ലാസ്റ്റേഴ്സ്','1','ചർച്ചിൽ',T(49),0)+card(T(52),'പാസ്: നെബോഷ കോസോവിച്ച്','സനാന്റെ ഗോൾ','font-size:62px')),
 (55,lambda T:h(T(55),f'എക്കാലത്തെയും മികച്ച<br>{R}മലയാളി താരം?</span>',88)+f'<div style="display:flex;justify-content:space-between;margin-top:10px"><div class="a" data-t="{T(61)}">{js("വിനീത്",440,26)}</div><div class="a" data-t="{T(62)}">{js("സഹൽ",440,27)}</div></div>'+card(T(63),'കമന്റ് ചെയ്യൂ<small>ഫോളോ: @sportiq_24</small>','','font-size:76px')),
 (65,lambda T:k(T(65),'ഇന്ന് രാത്രി 8 മണിക്ക്')+h(T(67),f'മഞ്ചേരിയിലെ<br>{R}സന്തോഷ് ട്രോഫി<br>ഫൈനൽ</span>',118)+card(T(67),'@sportiq_24 ഫോളോ ചെയ്യൂ','','font-size:64px'))],
 merge={6:(3,'ഐഎസ്എൽ')})
stadium('mal',['#ffd21f','#ffd21f','#ffd21f','#e0a800','#fff3b0','#2d5fc4','#0a2a70'])
