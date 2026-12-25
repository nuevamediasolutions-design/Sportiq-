from lib import *
R='<span style="color:ACC">'
P='M62 18L20 42L6 88L38 98L44 80V188H156V80L162 98L194 88L180 42L138 18C128 34 72 34 62 18Z'
def js(t,col,ink,txt,w=380,fs=80,stripes=False):
    st=''.join(f'<rect x="{x}" y="0" width="16" height="200" fill="#111"/>' for x in (52,84,116,148)) if stripes else ''
    return f'<div class="a" data-t="{t}" style="text-align:center;flex:1"><svg width="{w}" height="{w}" viewBox="0 0 200 200"><defs><clipPath id="c{txt}"><path d="{P}"/></clipPath></defs><path d="{P}" fill="{col}"/><g clip-path="url(#c{txt})">{st}</g><path d="M62 18C72 34 128 34 138 18L130 14C120 26 80 26 70 14Z" fill="{ink}"/><rect x="58" y="96" width="84" height="70" rx="10" fill="{"#fff" if stripes else "none"}" opacity=".92"/><text x="100" y="152" text-anchor="middle" font-family="Anek Malayalam" font-weight="800" font-size="{fs}" fill="{"#111" if stripes else ink}">{txt}</text></svg></div>'
NEW=lambda t,w=360:js(t,'#ffffff','#111111','N',w,70,True)
CITY=lambda t,w=360:js(t,'#6cabdd','#1c2c5b','C',w,80)
def lst(ts,items): return ''.join(f'<div class="a" data-t="{t}" style="margin-top:20px;display:flex;justify-content:space-between;align-items:center;background:rgba(255,255,255,.12);border-left:14px solid ACC;padding:22px 28px 10px;font-weight:800;font-size:60px"><span>{a}</span><span style="color:ACC">{b}</span></div>' for t,(a,b) in zip(ts,items))
build('nc',['#06101c','#0d2440','#1f4f7a','#6cabdd','#081828'],'foot','പ്രീമിയർ ലീഗ്','Sports Mole, CityXtra, The False 9',[
 (0,lambda T:num(0,'6',340)+h(T(1),f'പോയിന്റ് {R}ദൂരം</span>',120)),
 (3,lambda T:k(T(3),'ആഴ്സണൽ ഇറങ്ങും മുമ്പ്')+row(st(T(3),'1','ആഴ്സണൽ'),st(T(8),'2','സിറ്റി'))+h(T(6),f'6 → {R}3?</span>',150)),
 (10,lambda T:k(T(10),'ബോക്സിംഗ് ഡേ · അവസാന കളി')+row(NEW(T(14)),CITY(T(15)))+row(card(T(14),'ന്യൂകാസിൽ','','font-size:58px;text-align:center;flex:1'),card(T(15),'മാൻ. സിറ്റി','','font-size:58px;text-align:center;flex:1'))),
 (18,lambda T:k(T(18),'ഇന്ത്യൻ സമയം')+h(T(20),f'ഞായർ പുലർച്ചെ<br>{R}1:30</span>',120)+card(T(23),'സെന്റ് ജെയിംസ് പാർക്ക്','ന്യൂകാസിൽ','font-size:76px;text-align:center')),
 (26,lambda T:k(T(26),'ആഴ്സണലിന്റെ കളി')+h(T(28),f'അടുത്ത {R}ദിവസം</span>',120)+card(T(30),'സിറ്റി ജയിച്ചാൽ','','font-size:80px;text-align:center')),
 (33,lambda T:k(T(33),'ഒരു ദിവസത്തേക്കെങ്കിലും')+num(T(36),'3',340)+h(T(37),f'പോയിന്റ് {R}മാത്രം</span>',110)),
 (39,lambda T:h(T(39),f'ന്യൂകാസിൽ നിരയിൽ<br>{R}ആശങ്ക</span>',104)+lst((T(43),T(47)),[('വിസ്സ','സസ്പെൻഷൻ'),('ലിവ്രമെന്റോ','പരിക്ക്')])),
 (50,lambda T:k(T(50),'സിറ്റിയുടെ നഷ്ടം')+CITY(T(51),400)+h(T(52),f'{R}കൊവാച്ചിച്ച്</span> മാത്രം',100)),
 (54,lambda T:h(T(54),'നിങ്ങളുടെ പ്രവചനം?',104)+row(NEW(T(55),280),CITY(T(55),280))+card(T(58),'സ്കോർ കമന്റ് ചെയ്യൂ<small>ഫലം നാളെ രാവിലെ 7-ന് · @sportiq_24</small>','','font-size:70px'))])
stadium('nc',['#ffffff','#111111','#6cabdd','#1c2c5b','#ffffff','#6cabdd'])
