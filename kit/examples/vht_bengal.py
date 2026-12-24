from lib import *
R='<span style="color:ACC">'
P='M62 18L20 42L6 88L38 98L44 80V188H156V80L162 98L194 88L180 42L138 18C128 34 72 34 62 18Z'
def js(t,txt,c,ink,w=380,fs=72): return f'<div class="a" data-t="{t}" style="text-align:center;flex:1"><svg width="{w}" height="{w}" viewBox="0 0 200 200"><path d="{P}" fill="{c}"/><path d="M62 18C72 34 128 34 138 18L130 14C120 26 80 26 70 14ZM6 88L38 98L40 90L9 80ZM194 88L162 98L160 90L191 80ZM44 178H156V188H44Z" fill="{ink}"/><path d="M156 80V188H140C150 150 150 110 148 70Z" fill="#000" opacity=".15"/><text x="100" y="144" text-anchor="middle" font-family="Anek Malayalam" font-weight="800" font-size="{fs}" fill="{ink}">{txt}</text></svg></div>'
def coin(t): return f'<div class="a" data-t="{t}" style="text-align:center;margin-top:10px"><svg width="340" height="340" viewBox="0 0 100 100"><circle cx="50" cy="50" r="44" fill="#e0b020"/><circle cx="50" cy="50" r="36" fill="#ffd23f"/><text x="50" y="62" text-anchor="middle" font-family="Anek Malayalam" font-weight="800" font-size="30" fill="#8a6a10">ടോസ്</text></svg></div>'
def balls(t,n4,n6): return f'<div class="a" data-t="{t}" style="display:flex;flex-wrap:wrap;gap:12px;justify-content:center;margin-top:26px">'+''.join(f'<div style="width:96px;height:96px;border-radius:50%;background:{"#fff" if i<n4 else "ACC"};color:#12041f;font-size:46px;font-weight:800;display:flex;align-items:center;justify-content:center;padding-top:8px">{"4" if i<n4 else "6"}</div>' for i in range(n4+n6))+'</div>'
BEN=('#1d4fa0','#ffd23f'); KER=('#f2c53d','#0f5c3a')
build('ben',['#04140d','#0b3a26','#12694a','#ffd23f','#08281a'],'cric','കേരള ക്രിക്കറ്റ്','Onmanorama, India.com',[
 (0,lambda T:num(0,'424',330)+h(0,f'{R}റൺസ്!</span>',130)+h(T(2),'കേരളത്തിനെതിരെ ബംഗാൾ',90)),
 (6,lambda T:k(T(6),'വിജയ് ഹസാരെ ട്രോഫി · റാഞ്ചി')+coin(T(10))+h(T(12),f'ടോസ് നേടിയ കേരളം<br>{R}ബൗളിംഗ്</span>',100)),
 (15,lambda T:h(T(15),f'പക്ഷേ<br>{R}അഭിഷേക് പോറൽ</span>',110)+js(T(16),'182',*BEN,w=460,fs=74)),
 (19,lambda T:k(T(19),'അഭിഷേക് പോറൽ · ബംഗാൾ')+row(st(T(21),'182','റൺസ്'),st(T(19),'141','പന്ത്'))+balls(T(22),18,6)+row(card(T(22),'18 ഫോർ','','font-size:58px;text-align:center;flex:1'),card(T(24),'6 സിക്സ്','','font-size:58px;text-align:center;flex:1'))),
 (26,lambda T:k(T(26),'കേരളത്തിന്റെ മറുപടി')+h(T(27),'കൃഷ്ണദേവൻ',120)+row(st(T(30),'68','റൺസ്'),st(T(28),'35','പന്ത്'))),
 (33,lambda T:card(T(33),'424/8 <small>50 ഓവർ</small>','ബംഗാൾ','font-size:120px')+card(T(35),'276 <small>35.1 ഓവർ</small>','കേരളം · ഓൾഔട്ട്','font-size:120px')+h(T(37),f'തോൽവി {R}148 റൺസിന്</span>',100)),
 (40,lambda T:h(T(40),f'ബൗൾ ചെയ്യാനുള്ള തീരുമാനം<br>{R}പിഴച്ചോ?</span>',92)+row(card(T(45),'അതെ','','font-size:70px;text-align:center;flex:1'),card(T(45),'ഇല്ല','','font-size:70px;text-align:center;flex:1'))+card(T(46),'കമന്റ് ചെയ്യൂ<small>ഫോളോ: @sportiq_24</small>','','font-size:76px'))])
