from lib import *
R='<span style="color:ACC">'
P='M62 18L20 42L6 88L38 98L44 80V188H156V80L162 98L194 88L180 42L138 18C128 34 72 34 62 18Z'
def js(t,txt,w=340,fs=64,c='#1f5fd1',tr='#ff9f1c'): return f'<div class="a" data-t="{t}" style="text-align:center;flex:1"><svg width="{w}" height="{w}" viewBox="0 0 200 200"><path d="{P}" fill="{c}"/><path d="M62 18C72 34 128 34 138 18L130 14C120 26 80 26 70 14ZM6 88L38 98L40 90L9 80ZM194 88L162 98L160 90L191 80ZM44 178H156V188H44Z" fill="{tr}"/><path d="M156 80V188H140C150 150 150 110 148 70Z" fill="#000" opacity=".15"/><text x="100" y="144" text-anchor="middle" font-family="Anek Malayalam" font-weight="800" font-size="{fs}" fill="#fff">{txt}</text></svg></div>'
def lst(ts,items,hl=-1): return ''.join(f'<div class="a" data-t="{t}" style="margin-top:20px;display:flex;justify-content:space-between;align-items:center;background:{"rgba(255,159,28,.45)" if i==hl else "rgba(255,255,255,.12)"};border-left:14px solid ACC;padding:22px 28px 10px;font-weight:800;font-size:56px"><span>{a}</span><span style="color:ACC">{b}</span></div>' for i,(t,(a,b)) in enumerate(zip(ts,items)))
build('jais',['#050d1f','#0b2350','#1d4fa8','#ff9f1c','#081633'],'cric','വിജയ് ഹസാരെ · മുംബൈ','PTI, Sportstar, Hindustan Times, Wisden',[
 (0,lambda T:k(0,'ഒരു സീസൺ · 8 ഇന്നിംഗ്സ്')+num(0,'781',330)+h(T(2),f'റൺസ് · {R}5 സെഞ്ച്വറി</span>',100)),
 (5,lambda T:h(T(5),f'എന്നിട്ടും<br>{R}ടീമിലില്ല!</span>',140)+card(T(6),'ഇന്ന് · ഇന്ത്യ × സിംബാബ്‌വെ','ഒന്നാം ഏകദിനം · ഈഡൻ ഗാർഡൻസ്','font-size:60px;text-align:center')),
 (13,lambda T:k(T(13),'ആരാണ് ഈ താരം?')+js(T(13),'YJ',460,96)+h(T(13),f'യശസ്വി<br>{R}ജയ്സ്വാൾ</span>',130)),
 (15,lambda T:k(T(15),'ക്വാർട്ടർ ഫൈനൽ · × ഉത്തർപ്രദേശ്')+num(T(19),'117',320)+card(T(19),'71 പന്തിൽ','','font-size:80px;text-align:center')+row(st(T(22),'9','സിക്സ്'),st(T(22),'10','ഫോർ'))),
 (24,lambda T:k(T(24),'328 റൺസ് ചേസ്')+lst((T(24),T(27)),[('ഉത്തർപ്രദേശ്','327/8'),('മുംബൈ · 41.5 ഓവർ','330/4')],1)+h(T(29),f'മുംബൈ {R}സെമിയിൽ</span>',110)),
 (31,lambda T:k(T(31),'ഒരു സീസണിൽ ഏറ്റവും കൂടുതൽ സെഞ്ച്വറി')+num(T(33),'5',330)+card(T(37),'റെക്കോർഡിനൊപ്പം','2022-23-ൽ എൻ. ജഗദീശനും അഞ്ച്','font-size:76px;text-align:center')),
 (39,lambda T:k(T(39),'സിംബാബ്‌വെ പരമ്പര · ഗിൽ ഇല്ല')+paper(T(41),T(44),'ഇടമില്ല')),
 (45,lambda T:h(T(45),f'ഇനി<br>{R}ടെസ്റ്റ് ക്യാമ്പ്</span>',130)+card(T(46),'ബോർഡർ-ഗാവസ്കർ ട്രോഫി','ഇന്ത്യ × ഓസ്ട്രേലിയ · ഈ മാസം','font-size:66px;text-align:center')),
 (48,lambda T:k(T(48),'ഏകദിന ലോകകപ്പ് 2027')+h(T(48),f'ജയ്സ്വാൾ<br>{R}വേണോ?</span>',140)+row(card(T(51),'വേണം','','font-size:84px;text-align:center;flex:1'),card(T(52),'വേണ്ട','','font-size:84px;text-align:center;flex:1'))+card(T(53),'കമന്റ് ചെയ്യൂ<small>നാളെ രാവിലെ 7-ന് എല്ലാ സ്കോറും · @sportiq_24</small>','','font-size:72px'))])
