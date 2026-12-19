from lib import *
R='<span style="color:ACC">'
P='M62 18L20 42L6 88L38 98L44 80V188H156V80L162 98L194 88L180 42L138 18C128 34 72 34 62 18Z'
def js(txt,w=520,fs=58,c='#1d74d8',t='#ff9933'): return f'<svg width="{w}" height="{w}" viewBox="0 0 200 200"><path d="{P}" fill="{c}"/><path d="M62 18C72 34 128 34 138 18L130 14C120 26 80 26 70 14ZM6 88L38 98L40 90L9 80ZM194 88L162 98L160 90L191 80ZM44 178H156V188H44Z" fill="{t}"/><path d="M156 80V188H140C150 150 150 110 148 70Z" fill="#000" opacity=".15"/><text x="100" y="144" text-anchor="middle" font-family="Anek Malayalam" font-weight="800" font-size="{fs}" fill="#fff">{txt}</text></svg>'
def one(t,*a,**q): return f'<div class="a" data-t="{t}" style="text-align:center;margin-top:8px">{js(*a,**q)}</div>'
def wk(t): return f'<div class="a" data-t="{t}" style="text-align:center;margin-top:20px"><svg width="700" height="440" viewBox="0 0 350 220">'+''.join(f'<rect x="{x}" y="40" width="14" height="170" rx="5" fill="#e9c27a"/>' for x in(125,168,211))+'<rect x="122" y="30" width="50" height="10" rx="4" fill="#b87a35"/><rect x="178" y="30" width="50" height="10" rx="4" fill="#b87a35"/><rect x="60" y="208" width="230" height="8" fill="ACC"/></svg></div>'
def split(t1,t2): return f'<div class="a" data-t="{t1}" style="margin-top:30px;display:flex;height:150px;font-size:52px;font-weight:800;text-align:center;line-height:160px"><div style="flex:172;background:#ff9933;color:#14183f">ഗിൽ</div><div style="flex:107;background:#f7f7fb;color:#14183f">കോഹ്ലി</div></div>'
build('ind',['#050f2a','#0d2f6e','#1553a8','#ff9f2e','#0b1f4a'],'cric','ഇന്ത്യ × ശ്രീലങ്ക','ESPNcricinfo, India TV, NewsX',[
 (0,lambda T:k(T(0),'ജയിക്കാൻ വേണ്ടത്')+num(T(0),'312',330)+h(T(2),'റൺസ്',110)),
 (4,lambda T:k(T(4),'ഇന്ത്യയ്ക്ക് നഷ്ടമായത്')+h(T(6),f'{R}ഒരേയൊരു</span><br>വിക്കറ്റ്!',140)+wk(T(6))),
 (8,lambda T:k(T(8),'അഹമ്മദാബാദ് · മൂന്നാം ഏകദിനം')+h(T(10),f'{R}9 വിക്കറ്റ്</span> ജയം',126)+card(T(8),'314/1 <small>47.2 ഓവർ</small>','ഇന്ത്യ','font-size:100px')+card(T(9),'311/5','ശ്രീലങ്ക','font-size:100px')),
 (13,lambda T:k(T(13),'ഏകദിന പരമ്പര')+vs(T(15),'2','ഇന്ത്യ','1','ശ്രീലങ്ക',T(16),0)),
 (17,lambda T:k(T(17),'ക്യാപ്റ്റൻ')+h(T(18),'ശുഭ്മൻ ഗിൽ',126)+one(T(21),'172*',w=600)),
 (23,lambda T:k(T(23),'111 പന്ത്')+h(T(23),'വിരാട് കോഹ്ലി',116)+one(T(26),'107*',w=600)),
 (27,lambda T:k(T(27),'പിരിയാത്ത കൂട്ടുകെട്ട്')+num(T(30),'273*',300)+split(T(30),T(30))),
 (33,lambda T:k(T(33),'വിരാട് കോഹ്ലി')+num(T(35),'88',380)+h(T(36),'അന്താരാഷ്ട്ര സെഞ്ച്വറികൾ',92)+card(T(37),'ഏകദിനത്തിൽ മാത്രം 57')),
 (38,lambda T:k(T(38),'ശ്രീലങ്ക ഇന്ത്യൻ മണ്ണിൽ')+num(T(40),'0',360)+h(T(42),'ഏകദിന പരമ്പര ജയം',96)),
 (48,lambda T:h(T(48),'നിങ്ങളുടെ താരം ആര്?',100,'ACC')+f'<div style="display:flex;justify-content:space-between;margin-top:10px"><div class="a" data-t="{T(48)}">{js("ഗിൽ",440,48)}</div><div class="a" data-t="{T(49)}">{js("കോഹ്ലി",440,32)}</div></div>'+card(T(53),'കമന്റ് ചെയ്യൂ<small>ഫോളോ: @sportiq_24</small>','','font-size:76px'))])
