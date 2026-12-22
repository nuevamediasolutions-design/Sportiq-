from lib import *
R='<span style="color:ACC">'
P='M62 18L20 42L6 88L38 98L44 80V188H156V80L162 98L194 88L180 42L138 18C128 34 72 34 62 18Z'
def js(t,txt,w=460,fs=92): return f'<div class="a" data-t="{t}" style="text-align:center;margin-top:8px"><svg width="{w}" height="{w}" viewBox="0 0 200 200"><path d="{P}" fill="#6cabdd"/><path d="M62 18C72 34 128 34 138 18L130 14C120 26 80 26 70 14ZM6 88L38 98L40 90L9 80ZM194 88L162 98L160 90L191 80ZM44 178H156V188H44Z" fill="#1c2c5b"/><path d="M156 80V188H140C150 150 150 110 148 70Z" fill="#000" opacity=".15"/><text x="100" y="146" text-anchor="middle" font-family="Anek Malayalam" font-weight="800" font-size="{fs}" fill="#1c2c5b">{txt}</text></svg></div>'
def judges(t): return '<div style="display:flex;justify-content:center;gap:40px;margin-top:30px">'+''.join(f'<div class="a" data-t="{t+i*.3:.2f}"><svg width="230" height="300" viewBox="0 0 100 130"><circle cx="50" cy="32" r="24" fill="ACC"/><path d="M8 130C8 80 92 80 92 130Z" fill="ACC"/></svg></div>' for i in range(3))+'</div>'
build('city',['#04101f','#0b2a4a','#1c5a8a','#7fd3ff','#061a30'],'foot','പ്രീമിയർ ലീഗ്','Sky Sports, Reuters (TimesLIVE)',[
 (0,lambda T:num(0,'114',330)+h(0,f'{R}നിയമലംഘനങ്ങൾ</span>',92)+js(T(1),'?',420)),
 (2,lambda T:h(T(2),f'സിറ്റിയുടെ ഭാവി<br>{R}3 പേരുടെ കയ്യിൽ</span>',110)+judges(T(6))),
 (9,lambda T:k(T(9),'സെപ്റ്റംബർ · സ്വതന്ത്ര കമ്മീഷൻ')+h(T(11),'സാമ്പത്തിക നിയമങ്ങൾ',100)+paper(T(13),T(15),'114 ലംഘനം')),
 (19,lambda T:k(T(19),'വിധിക്കെതിരെ അപ്പീൽ')+h(T(21),f'വാദം<br>{R}പൂർത്തിയായി</span>',130)+card(T(23),'ഡിസംബർ 14-ന് ലണ്ടനിൽ തുടങ്ങി','റിപ്പോർട്ട്: സ്കൈ സ്പോർട്സ്','font-size:62px')),
 (26,lambda T:k(T(26),'സിറ്റി പറയുന്നത്')+h(T(27),f'"തെറ്റൊന്നും<br>{R}ചെയ്തിട്ടില്ല"</span>',112)+card(T(30),'പണം അബുദാബി സർക്കാരിന്റേത്','സിറ്റിയുടെ വാദം','font-size:64px')),
 (33,lambda T:k(T(33),'കമ്മീഷൻ പറഞ്ഞത്')+h(T(35),f'ആ വിശദീകരണം<br>{R}പിന്നീട് ഉണ്ടാക്കിയത്</span>',100)+card(T(35),'ഇരുപക്ഷവും പറയുന്നത് ഇങ്ങനെ','','font-size:54px;text-align:center')),
 (39,lambda T:k(T(39),'മൂന്നംഗ അപ്പീൽ ബോർഡ്')+h(T(41),'തീരുമാനം',120)+num(T(42),'2027',260)+h(T(42),'പുതുവർഷത്തിൽ',100,'ACC')),
 (43,lambda T:k(T(43),'വിധി നിലനിന്നാൽ')+card(T(45),'പോയിന്റ് വെട്ടിക്കുറയ്ക്കൽ','സാധ്യതകൾ','font-size:76px')+h(T(47),'മുതൽ',90)+card(T(48),f'{R}ലീഗിൽ നിന്ന് പുറത്താക്കൽ</span>','','font-size:76px')+h(T(51),'വരെ',90)),
 (53,lambda T:h(T(53),'സിറ്റി അപ്പീൽ...',110)+row(card(T(54),'ജയിക്കും','','font-size:68px;text-align:center;flex:1'),card(T(55),'തോൽക്കും','','font-size:68px;text-align:center;flex:1'))+card(T(56),'കമന്റ് ചെയ്യൂ<small>ഫോളോ: @sportiq_24</small>','','font-size:76px'))])
stadium('city',['#6cabdd','#6cabdd','#1c2c5b','#ffffff','#6cabdd','#0b2a4a'])
