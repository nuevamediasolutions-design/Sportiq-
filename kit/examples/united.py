from lib import *
R='<span style="color:ACC">'
P='M62 18L20 42L6 88L38 98L44 80V188H156V80L162 98L194 88L180 42L138 18C128 34 72 34 62 18Z'
def js(t,txt,w=520,fs=92): return f'<div class="a" data-t="{t}" style="text-align:center;margin-top:8px"><svg width="{w}" height="{w}" viewBox="0 0 200 200"><path d="{P}" fill="#da1f26"/><path d="M62 18C72 34 128 34 138 18L130 14C120 26 80 26 70 14ZM6 88L38 98L40 90L9 80ZM194 88L162 98L160 90L191 80ZM44 178H156V188H44Z" fill="#111"/><path d="M156 80V188H140C150 150 150 110 148 70Z" fill="#000" opacity=".15"/><text x="100" y="146" text-anchor="middle" font-family="Anek Malayalam" font-weight="800" font-size="{fs}" fill="#fff">{txt}</text></svg></div>'
def table(t,hl):
    rows=[('17','...',''),('18','...',''),('19','...',''),('20','മാഞ്ചസ്റ്റർ യുണൈറ്റഡ്','11')]
    return ''.join(f'<div class="a" data-t="{t+i*.25:.2f}" style="margin-top:16px;display:flex;justify-content:space-between;align-items:center;background:{"#da1f26" if n=="20" else "rgba(255,255,255,.10)"};padding:20px 28px 8px;font-weight:800;font-size:{60 if n=="20" else 50}px"><span>{n}. {a}</span><span>{b}</span></div>' for i,(n,a,b) in enumerate(rows))
def tree(t): return f'<div class="a" data-t="{t}" style="text-align:center;margin-top:10px"><svg width="460" height="520" viewBox="0 0 200 226"><path d="M100 10L30 110H62L20 180H180L138 110H170Z" fill="#1f7a3f"/><rect x="88" y="180" width="24" height="34" fill="#7a4a24"/><path d="M100 0l7 14h15l-12 9 5 15-15-9-15 9 5-15-12-9h15Z" fill="ACC"/><circle cx="70" cy="140" r="8" fill="#da1f26"/><circle cx="128" cy="150" r="8" fill="#da1f26"/><circle cx="100" cy="90" r="8" fill="#fff"/></svg></div>'
def dots(t,n,good):
    return '<div style="display:flex;flex-wrap:wrap;gap:16px;margin-top:26px;justify-content:center">'+''.join(f'<div class="a" data-t="{t+i*.04:.2f}" style="width:92px;height:92px;border-radius:50%;background:{"ACC" if i<good else "rgba(255,255,255,.22)"}"></div>' for i in range(n))+'</div>'
build('mu',['#16050a','#4a0b14','#8a1420','#ffd21f','#2a0810'],'foot','പ്രീമിയർ ലീഗ്','ESPN, Opta (StarNews), Yahoo/OneFootball',[
 (0,lambda T:num(0,'90',330)+h(0,f'വർഷത്തിനിടെ<br>{R}ആദ്യമായി!</span>',120)),
 (3,lambda T:k(T(3),'ക്രിസ്മസിന്')+h(T(4),f'യുണൈറ്റഡ്<br>{R}ഏറ്റവും താഴെ</span>',120)+table(T(8),1)),
 (10,lambda T:k(T(10),'ആഴ്സണൽ 3 – 2 യുണൈറ്റഡ്')+row(st(T(13),'16','കളി'),st(T(16),'11','പോയിന്റ്'))+card(T(15),'2 ജയം · 5 സമനില · 9 തോൽവി','','font-size:58px;text-align:center')),
 (18,lambda T:k(T(18),'ക്രിസ്മസിന് അവസാന സ്ഥാനം')+row(card(T(21),'1930','','font-size:150px;text-align:center;flex:1'),card(T(24),'1936','','font-size:150px;text-align:center;flex:1'))+h(T(25),f'രണ്ട് തവണയും<br>{R}തരംതാഴ്ത്തൽ</span>',110)),
 (29,lambda T:k(T(29),'പ്രീമിയർ ലീഗ് ചരിത്രം')+h(T(34),f'34 ടീമുകൾ',120)+dots(T(34),34,4)+h(T(36),f'രക്ഷപ്പെട്ടത് {R}4 മാത്രം</span>',96)),
 (39,lambda T:k(T(39),'കോച്ച് പോച്ചെറ്റിനോ')+h(T(39),f'"ടീം<br>{R}ജീവനോടെയുണ്ട്"</span>',96)+js(T(41),'?',440)),
 (43,lambda T:k(T(43),'അടുത്ത കളി · ഓൾഡ് ട്രാഫോർഡ്')+h(T(43),f'ഡിസംബർ {R}27</span>',150)+card(T(46),'നോട്ടിങ്ങാം ഫോറസ്റ്റ്','എതിരാളി','font-size:92px')),
 (47,lambda T:h(T(47),'യുണൈറ്റഡ്...',110)+row(card(T(48),'രക്ഷപ്പെടും','','font-size:84px;text-align:center;flex:1'),card(T(49),'വീഴും','','font-size:84px;text-align:center;flex:1'))+card(T(50),'കമന്റ് ചെയ്യൂ<small>ഫോളോ: @sportiq_24</small>','','font-size:76px'))])
stadium('mu',['#da1f26','#da1f26','#111111','#ffffff','#ffd21f','#8a1420'])
