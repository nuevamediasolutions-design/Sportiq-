from lib import *
R='<span style="color:ACC">'
P='M62 18L20 42L6 88L38 98L44 80V188H156V80L162 98L194 88L180 42L138 18C128 34 72 34 62 18Z'
def js(t,txt,c,ink,w=380,fs=72): return f'<div class="a" data-t="{t}" style="text-align:center;flex:1"><svg width="{w}" height="{w}" viewBox="0 0 200 200"><path d="{P}" fill="{c}"/><path d="M62 18C72 34 128 34 138 18L130 14C120 26 80 26 70 14ZM6 88L38 98L40 90L9 80ZM194 88L162 98L160 90L191 80ZM44 178H156V188H44Z" fill="{ink}"/><path d="M156 80V188H140C150 150 150 110 148 70Z" fill="#000" opacity=".15"/><text x="100" y="144" text-anchor="middle" font-family="Anek Malayalam" font-weight="800" font-size="{fs}" fill="{ink}">{txt}</text></svg></div>'
def form(t,res): return f'<div class="a" data-t="{t}" style="display:flex;gap:12px;justify-content:center;margin-top:30px">'+''.join(f'<div style="width:120px;height:140px;border-radius:20px;background:{"#2fae5b" if r=="W" else "#e5484d"};color:#fff;font-size:60px;font-weight:800;text-align:center;line-height:158px">{"✓" if r=="W" else "✗"}</div>' for r in res)+'</div>'
ODI=('#1d7fd6','#ffffff'); KER=('#f2c53d','#0f5c3a')
build('kv',['#04140d','#0b3a26','#12694a','#ffd23f','#08281a'],'cric','കേരള ക്രിക്കറ്റ്','The SportsTak, TV9 മലയാളം, മാധ്യമം',[
 (0,lambda T:k(0,'വിജയ് ഹസാരെ ട്രോഫി')+h(0,f'5 കളിയിലും<br>{R}തോറ്റ ടീം</span>',120)+row(js(T(2),'0/5',*ODI,w=420,fs=60))),
 (4,lambda T:h(T(4),f'ആദ്യ ജയം<br>{R}കേരളത്തിനെതിരെ!</span>',92)+row(js(T(4),'ODI',*ODI),js(T(6),'KER',*KER))),
 (7,lambda T:k(T(7),'റാഞ്ചി · ഡിസംബർ 27')+h(T(11),f'ഒഡീഷ ജയം<br>{R}7 വിക്കറ്റിന്</span>',116)),
 (16,lambda T:k(T(16),'കേരളം · ആദ്യം ബാറ്റിംഗ്')+num(T(20),'203',320)+h(T(21),f'{R}ഓൾഔട്ട്</span> · 40.2 ഓവർ',90)),
 (22,lambda T:k(T(22),'പൊരുതിയത് രണ്ടുപേർ')+row(st(T(22),'81','അഖിൽ സ്കറിയ · 100 പന്ത്'),st(T(25),'61','അഭിജിത് പ്രവീൺ · 71 പന്ത്'))+card(T(28),'ബാക്കി ആരും 20 കടന്നില്ല','','font-size:66px;text-align:center')),
 (33,lambda T:k(T(33),'ഒഡീഷയുടെ മറുപടി')+card(T(33),'206/3 <small>35.4 ഓവർ</small>','ഒഡീഷ','font-size:130px')+h(T(35),f'അനായാസം {R}ജയം</span>',104)),
 (37,lambda T:k(T(37),'കേരളം · ഇതുവരെ')+form(T(38),'WWWLLL')+h(T(43),f'തുടർച്ചയായ<br>{R}3-ാം തോൽവി</span>',104)),
 (46,lambda T:k(T(46),'അടുത്ത കളി · ഡിസംബർ 29')+h(T(47),f'കേരളം × {R}പുതുച്ചേരി</span>',100)+card(T(50),'വലിയ ജയം വേണം','മറ്റ് ഫലങ്ങളും തുണയ്ക്കണം','font-size:72px;text-align:center')),
 (56,lambda T:h(T(56),f'കേരളം വീണത്<br>{R}എവിടെ?</span>',110)+row(card(T(58),'ബാറ്റിംഗ്','','font-size:70px;text-align:center;flex:1'),card(T(59),'ബൗളിംഗ്','','font-size:70px;text-align:center;flex:1'))+card(T(60),'കമന്റ് ചെയ്യൂ<small>ഫോളോ: @sportiq_24</small>','','font-size:76px'))])
