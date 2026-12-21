from lib import *
R='<span style="color:ACC">'
P='M62 18L20 42L6 88L38 98L44 80V188H156V80L162 98L194 88L180 42L138 18C128 34 72 34 62 18Z'
def js(txt,w=520,fs=58,c='#1f5fd1',t='#ff9f1c'): return f'<svg width="{w}" height="{w}" viewBox="0 0 200 200"><path d="{P}" fill="{c}"/><path d="M62 18C72 34 128 34 138 18L130 14C120 26 80 26 70 14ZM6 88L38 98L40 90L9 80ZM194 88L162 98L160 90L191 80ZM44 178H156V188H44Z" fill="{t}"/><path d="M156 80V188H140C150 150 150 110 148 70Z" fill="#000" opacity=".15"/><text x="100" y="144" text-anchor="middle" font-family="Anek Malayalam" font-weight="800" font-size="{fs}" fill="#fff">{txt}</text></svg>'
def one(t,*a,**q): return f'<div class="a" data-t="{t}" style="text-align:center;margin-top:8px">{js(*a,**q)}</div>'
def lst(ts,items): return ''.join(f'<div class="a" data-t="{t}" style="margin-top:20px;display:flex;justify-content:space-between;align-items:center;background:rgba(255,255,255,.12);border-left:14px solid ACC;padding:22px 28px 10px;font-weight:800;font-size:58px"><span>{a}</span><span style="color:ACC">{b}</span></div>' for t,(a,b) in zip(ts,items))
def cross(t,t2,txt):
    return f'<div style="position:relative;height:600px;margin-top:10px"><div class="a" data-t="{t}" style="position:absolute;left:208px;top:0">{js(txt,520,40,"#1f5fd1","#ff9f1c")}</div><div class="a" data-t="{t2}" style="position:absolute;left:150px;top:30px"><svg width="640" height="520" viewBox="0 0 640 520"><path d="M80 60L560 460M560 60L80 460" stroke="#e5232e" stroke-width="44" stroke-linecap="round"/></svg></div></div>'
build('cric',['#040c1c','#0b2350','#1450a3','#ff9f1c','#081a3a'],'cric','ഇന്ത്യ × ശ്രീലങ്ക','BCCI ടീം പ്രഖ്യാപനം, Telangana Today, Khel Now',[
 (0,lambda T:h(0,f'സഞ്ജു<br>{R}ഇല്ല!</span>',170)+cross(0,T(1),'സഞ്ജു')),
 (2,lambda T:k(T(2),'ടി20 ടീമിന്റെ നായകൻ')+h(T(3),f'ശ്രേയസ്<br>{R}അയ്യർ</span>',160)+one(T(3),'ക്യാപ്റ്റൻ',480,34)),
 (5,lambda T:k(T(5),'ഇന്ന് രാത്രി 7 മണി')+h(T(9),'രാജ്കോട്ട്',140)+card(T(10),'ഇന്ത്യ × ശ്രീലങ്ക','ഒന്നാം ടി20','font-size:96px')),
 (15,lambda T:k(T(15),'ഏകദിന പരമ്പര')+card(T(16),'ഇന്ത്യ 2–1','ജയം','font-size:130px')+h(T(20),f'ഇനി {R}പുതിയ നായകൻ</span>',100)),
 (23,lambda T:k(T(23),'15 അംഗ ടീം')+h(T(25),f'മലയാളി താരം<br>{R}സഞ്ജു സാംസൺ</span>',104)+card(T(29),'ടീമിൽ ഇല്ല','','font-size:110px;text-align:center;color:#ff6b6b')),
 (30,lambda T:k(T(30),'വിക്കറ്റ് കീപ്പർമാർ')+lst((T(32),T(34)),[('ഇഷാൻ കിഷൻ','WK'),('പ്രഭ്സിമ്രൻ സിംഗ്','WK')])+k(T(36),'ബാറ്റിംഗ്')+lst((T(37),T(39)),[('അഭിഷേക് ശർമ',''),('വൈഭവ് സൂര്യവംശി','')])),
 (41,lambda T:k(T(41),'ബൗളിംഗ്')+h(T(42),f'സിറാജ്<br>{R}തിരിച്ചെത്തി</span>',140)),
 (44,lambda T:k(T(44),'പരമ്പര · 3 കളി')+lst((T(44),T(46),T(48)),[('ഡിസം. 22 · രാജ്കോട്ട്','1'),('ഡിസം. 24 · കട്ടക്ക്','2'),('ഡിസം. 27 · പൂനെ','3')])),
 (51,lambda T:h(T(51),'സഞ്ജുവിനെ ഒഴിവാക്കിയത്',96)+row(card(T(53),'ശരി','','font-size:130px;text-align:center;flex:1'),card(T(54),'തെറ്റ്','','font-size:130px;text-align:center;flex:1'))+card(T(55),'കമന്റ് ചെയ്യൂ<small>ഫോളോ: @sportiq_24</small>','','font-size:76px'))])
