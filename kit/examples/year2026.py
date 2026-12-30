from lib import *
R='<span style="color:ACC">'
P='M62 18L20 42L6 88L38 98L44 80V188H156V80L162 98L194 88L180 42L138 18C128 34 72 34 62 18Z'
def js(t,col,ink,txt,w=360,fs=80): return f'<div class="a" data-t="{t}" style="text-align:center;flex:1"><svg width="{w}" height="{w}" viewBox="0 0 200 200"><path d="{P}" fill="{col}"/><path d="M62 18C72 34 128 34 138 18L130 14C120 26 80 26 70 14Z" fill="{ink}"/><path d="M156 80V188H140C150 150 150 110 148 70Z" fill="#000" opacity=".12"/><text x="100" y="146" text-anchor="middle" font-family="Anek Malayalam" font-weight="800" font-size="{fs}" fill="{ink}">{txt}</text></svg></div>'
def trophy(t,w=360): return f'<div class="a" data-t="{t}" style="text-align:center"><svg width="{w}" height="{w}" viewBox="0 0 100 100"><path d="M30 12H70V36C70 52 60 60 50 60S30 52 30 36Z" fill="#ffd23e"/><path d="M30 18H16C16 34 24 40 32 40M70 18H84C84 34 76 40 68 40" fill="none" stroke="#ffd23e" stroke-width="5"/><rect x="45" y="58" width="10" height="16" fill="#e0b020"/><rect x="32" y="74" width="36" height="10" rx="2" fill="#e0b020"/><rect x="28" y="84" width="44" height="8" rx="2" fill="#8a6a10"/></svg></div>'
def lst2(T): return row(card(T(50),'സ്പെയിൻ','','font-size:44px;text-align:center;flex:1;padding-left:8px;padding-right:8px'),card(T(51),'ആഴ്സണൽ','','font-size:44px;text-align:center;flex:1;padding-left:8px;padding-right:8px'),card(T(52),'കെയ്ൻ','','font-size:44px;text-align:center;flex:1;padding-left:8px;padding-right:8px'))
def rank(t,n): return f'<div class="num a" data-t="{t}" style="font-size:230px;line-height:1">#{n}</div>'
build('y31',['#0c0a04','#2b2208','#6b5310','#ffd23e','#1a1405'],'foot','2026 · ഫുട്ബോൾ','NPR, The Athletic, DAZN, World Football Journey',[
 (0,lambda T:num(0,'2026',250)+h(T(2),f'{R}5 ഞെട്ടലുകൾ</span>',130)),
 (4,lambda T:rank(T(4),5)+js(T(8),'#6cabdd','#1c2c5b','MC',300,80)+h(T(8),'മാഞ്ചസ്റ്റർ സിറ്റി',96)+card(T(5),'100-ലധികം സാമ്പത്തിക<br>നിയമലംഘനങ്ങൾ','','font-size:56px;text-align:center')+h(T(10),f'{R}കുറ്റക്കാർ ⚖️</span>',100)),
 (12,lambda T:rank(T(12),4)+js(T(13),'#ffffff','#1d2a6b','9',400,110)+h(T(13),f'{R}ഹാരി കെയ്ൻ</span>',120)+card(T(15),'ആദ്യ ബാലൺ ഡി ഓർ','','font-size:70px;text-align:center')),
 (19,lambda T:rank(T(19),3)+js(T(24),'#1b2a5c','#ffffff','PSG',400,74)+card(T(20),'തുടർച്ചയായ 2-ാം<br>ചാമ്പ്യൻസ് ലീഗ്','','font-size:70px;text-align:center')),
 (25,lambda T:rank(T(25),2)+row(js(T(30),'#ef0107','#ffffff','A',300,110),st(T(26),'22','വർഷം'))+card(T(31),'ആഴ്സണൽ പ്രീമിയർ ലീഗ് ചാമ്പ്യൻമാർ','','font-size:56px;text-align:center')),
 (34,lambda T:rank(T(34),1)+k(T(35),'ലോകകപ്പ് ഫൈനൽ')+vs(T(38),'1','സ്പെയിൻ','0','അർജന്റീന',hi=0)+card(T(41),'ഗോൾ: ഫെറാൻ ടോറസ്<small>അർജന്റീന 10 പേരായി</small>','','font-size:62px;text-align:center')),
 (46,lambda T:row(trophy(T(46),280),js(T(46),'#75aadb','#ffffff','10',280,100))+h(T(47),f'മെസ്സിയുടെ<br>{R}അവസാന ലോകകപ്പ്</span>',100)),
 (49,lambda T:h(T(49),f'2026-ലെ<br>{R}വലിയ നിമിഷം?</span>',112)+lst2(T)+card(T(55),'കമന്റ് ചെയ്യൂ<small>നാളെ രാവിലെ 7-ന് പുതുവർഷത്തിലെ ആദ്യ സ്കോറുകൾ · @sportiq_24</small>','','font-size:76px'))])
stadium('y31',['#ffd23e','#ffffff','#c60b1e','#75aadb','#ef0107','#1b2a5c'])
