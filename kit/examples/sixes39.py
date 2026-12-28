from lib import *
R='<span style="color:ACC">'
P='M62 18L20 42L6 88L38 98L44 80V188H156V80L162 98L194 88L180 42L138 18C128 34 72 34 62 18Z'
def js(txt,w=380,fs=64,c='#1f5fd1',t='#ff9f1c'): return f'<svg width="{w}" height="{w}" viewBox="0 0 200 200"><path d="{P}" fill="{c}"/><path d="M62 18C72 34 128 34 138 18L130 14C120 26 80 26 70 14ZM6 88L38 98L40 90L9 80ZM194 88L162 98L160 90L191 80ZM44 178H156V188H44Z" fill="{t}"/><path d="M156 80V188H140C150 150 150 110 148 70Z" fill="#000" opacity=".15"/><text x="100" y="144" text-anchor="middle" font-family="Anek Malayalam" font-weight="800" font-size="{fs}" fill="#fff">{txt}</text></svg>'
def two(t,a,b): return f'<div class="a" data-t="{t}" style="display:flex;justify-content:space-around;margin-top:8px">{a}{b}</div>'
def one(t,*a,**q): return f'<div class="a" data-t="{t}" style="text-align:center;margin-top:8px">{js(*a,**q)}</div>'
SL=dict(c='#0a2d6e',t='#ffd100')
def lst(ts,items): return ''.join(f'<div class="a" data-t="{t}" style="margin-top:20px;display:flex;justify-content:space-between;align-items:center;background:rgba(255,255,255,.12);border-left:14px solid ACC;padding:22px 28px 10px;font-weight:800;font-size:62px"><span>{a}</span><span style="color:ACC">{b}</span></div>' for t,(a,b) in zip(ts,items))
build('c29',['#040c1c','#0b2350','#1450a3','#ff9f1c','#081a3a'],'cric','ഇന്ത്യ × ശ്രീലങ്ക','ESPNcricinfo, Outlook India',[
 (0,lambda T:k(0,'മൂന്നാം ടി20 · പൂനെ · ഡിസംബർ 27')+h(0,f'ഒരൊറ്റ കളി',120)+num(T(2),'39',330)+h(T(3),f'{R}സിക്സുകൾ!</span>',130)),
 (4,lambda T:k(T(4),'ഇന്ത്യ · ആദ്യം ബാറ്റിംഗ്')+num(T(7),'259/6',250)+two(T(5),js('IND'),js('SL',**SL))),
 (8,lambda T:k(T(8),'വെടിക്കെട്ട് തുടക്കം')+h(T(8),f'വൈഭവ് {R}സൂര്യവംശി</span>',110)+row(st(T(12),'66','റൺസ്'),st(T(10),'25','പന്ത്'))),
 (13,lambda T:k(T(13),'അർധസെഞ്ചുറികൾ')+lst((T(13),T(15)),[('തിലക് വർമ','54 (31)'),('ശ്രേയസ് അയ്യർ','51 (26)')])+one(T(15),'C',360,90)),
 (18,lambda T:h(T(18),f'പക്ഷേ ലങ്ക<br>{R}വിട്ടുകൊടുത്തില്ല</span>',100)+k(T(21),'ദസുൻ ഷനക')+row(st(T(25),'76','റൺസ്'),st(T(23),'29','പന്ത്'))),
 (26,lambda T:k(T(26),'ലക്ഷ്യം 260')+lst((T(26),T(26)),[('ഇന്ത്യ','259/6'),('ശ്രീലങ്ക','242 · 19.4 ഓവർ')])+card(T(30),'ഇന്ത്യക്ക് 17 റൺസ് ജയം','','font-size:72px;text-align:center')),
 (34,lambda T:k(T(34),'ടി20 പരമ്പര')+num(T(35),'3–0',320)+h(T(36),f'{R}ക്ലീൻ സ്വീപ്പ്</span>',110)),
 (37,lambda T:k(T(37),'ESPNcricinfo കണക്ക്')+row(st(T(40),'19','ഇന്ത്യ'),st(T(40),'20','ശ്രീലങ്ക'))+card(T(44),'ടെസ്റ്റ് രാജ്യങ്ങളുടെ ടി20യിൽ ഇതാദ്യം','','font-size:62px;text-align:center')),
 (47,lambda T:h(T(47),f'പരമ്പരയുടെ<br>{R}ഹീറോ ആര്?</span>',110)+row(card(T(51),'സൂര്യവംശി','','font-size:66px;text-align:center;flex:1'),card(T(52),'ഇഷാൻ കിഷൻ','','font-size:66px;text-align:center;flex:1'))+card(T(53),'കമന്റ് ചെയ്യൂ<small>ഫോളോ: @sportiq_24</small>','','font-size:76px'))])
