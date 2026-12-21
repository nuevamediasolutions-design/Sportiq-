// Series ep 3 — Camp Nou remontada (Barça 6-1 PSG, 8 Mar 2017), 2D. Voice/music track from the existing reel (91.7 s).
// Captions come from the original reel, keyed on top in post (y 1320-1470). Graphics live in y 160-1280.
const Y='#ffd21f',RED='#ff4757',INK='#0a0620';
const FCB={kit:'#a50044',stripe:'#004d98',shorts:'#004d98',sock:'#a50044',numc:'#ffd21f',kitD:'#7a0033'};
const PSGK={kit:'#0b1e4a',shorts:'#0b1e4a',sock:'#0b1e4a',numc:'#fff',stripe:null};
const nightG=()=>grade('#7a5cff','#12062a',.26);
const HD=(T,a,y,txt,z=110,c='#fff',x=540)=>{const k=pop(T,a,.4);return k<=0?'':G_(x,y,k,T_(0,0,txt,{z,c,st:INK,sw:Math.round(z*.17)}),0,clamp((T-a)*4))};
const TAG=()=>`<rect x="72" y="78" width="440" height="66" fill="${Y}"/>`+T_(292,126,'സീരീസ് · എപ്പിസോഡ് 3',{z:36,c:INK,w:800})+T_(1008,127,'SPORTIQ <tspan fill="'+Y+'">24</tspan>',{z:44,a:'end',f:'Quicksand',w:700})
  +T_(72,1612,'ഉറവിടം: UEFA, FC Barcelona, ESPN · AI ശബ്ദം',{z:30,a:'start',w:500,op:.75});
function SB(T,a,y,A,B,agg,hi){const k=pop(T,a,.45)*(y>600&&y<800?.74:1);if(k<=0)return'';const c=i=>hi===i?(i===1?RED:Y):'#fff';
  return G_(540,y,k,`<rect x="-430" y="-128" width="860" height="${agg?318:256}" rx="26" fill="#0e0a26" opacity=".9"/><rect x="-430" y="-128" width="860" height="${agg?318:256}" rx="26" fill="none" stroke="${Y}" stroke-opacity=".5" stroke-width="4"/>`
   +T_(-230,48,A,{z:180,c:c(0),f:'Quicksand'})+T_(230,48,B,{z:180,c:c(1),f:'Quicksand'})+T_(0,30,'–',{z:120,c:'#fff',op:.6})+T_(-230,104,'ബാഴ്സ',{z:42,w:600})+T_(230,104,'പി എസ് ജി',{z:42,w:600})
   +(agg?`<rect x="-430" y="128" width="860" height="62" fill="${Y}" opacity=".95"/>`+T_(0,172,agg,{z:40,c:INK,w:800}):''),0,clamp((T-a)*4))}
const SHD=(y0=0,y1=700,o=.55)=>`<linearGradient id="sh${y0}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05030f" stop-opacity="${o}"/><stop offset="1" stop-color="#05030f" stop-opacity="0"/></linearGradient><rect y="${y0}" width="1080" height="${y1-y0}" fill="url(#sh${y0})"/>`;
const LAMPS=(t,o=1)=>{let g='';for(const x of [110,970]){g+=`<path d="M${x},360V40" stroke="#2a2550" stroke-width="16"/>`;for(let i=0;i<3;i++)for(let j=0;j<4;j++)g+=`<circle cx="${x-60+j*40}" cy="${40+i*34}" r="14" fill="#fff" opacity="${o}"/>`;g+=`<circle cx="${x}" cy="74" r="300" fill="url(#lampG)" opacity="${.7*o}"/>`}return g};
// goal seen from the field; inside of the goal x 95..985, y 733..1090
function GOALSET(t,{e=.5,pal='fcb',dim=0}={}){let g=`<rect x="-400" y="-300" width="1880" height="1300" fill="url(#skyNight)"/><path d="M-400,210Q540,170 1480,210V820H-400Z" fill="#141a3a"/>`;
  g+=crowd(t,{y0:240,y1:740,rows:12,r0:10,r1:24,pal,e,seed:pal==='psg'?6:5,arms:.4});
  if(dim) g+=`<rect y="200" width="1080" height="620" fill="#05030f" opacity="${dim}"/>`;
  g+=LAMPS(t)+`<rect x="-400" y="770" width="1880" height="60" fill="#0f1a36"/>`;for(let i=0;i<6;i++)g+=`<rect x="${-180+((i*260+t*40)%1560)}" y="776" width="240" height="48" fill="${['#a50044','#004d98',Y][i%3]}" opacity=".8"/>`;
  g+=pitchPersp(830,'#2fa34c','#248c3f')+`<path d="M-400,1092H1480M-120,1092L-300,1500H1380L1200,1092M200,1092L120,1230H960L880,1092" stroke="#fff" stroke-width="8" fill="none" opacity=".85"/>`;
  return g+goal(540,1092,2.1)}
const RIPL=(t,a,x,y)=>{if(t<a)return'';const k=t-a;let g='';for(let i=0;i<3;i++){const r=20+k*260-i*40;if(r>0&&r<300)g+=`<ellipse cx="${x}" cy="${y}" rx="${f1(r)}" ry="${f1(r*.55)}" fill="none" stroke="#fff" stroke-width="4" opacity="${f1(Math.max(0,.6-k*.5))}"/>`}return g};
const QB=(a,b,c,k)=>[lerp(lerp(a[0],c[0],k),lerp(c[0],b[0],k),k),lerp(lerp(a[1],c[1],k),lerp(c[1],b[1],k),k)];
// generic goal shot: ball from s=[x,y,r] via c=[x,y] to e=[x,y,r] between tk and tg
function SHOTB(T,{s,c,e,tk,tg}){if(T<tk)return ball(s[0],s[1],s[2],0);const k=clamp((T-tk)/(tg-tk)),p=QB(s,e,c,easeOut(k)),r=lerp(s[2],e[2],easeOut(k));let g='';
  if(k<1)for(let i=4;i>0;i--){const q=Math.max(0,k-i*.04),pp=QB(s,e,c,easeOut(q));g+=`<circle cx="${f1(pp[0])}" cy="${f1(pp[1])}" r="${f1(lerp(s[2],e[2],easeOut(q)))}" fill="#fff" opacity="${.1-.015*i}"/>`}
  return g+ball(p[0],k<1?p[1]:p[1]+Math.min(40,(T-tg)*120),r,(T-tk)*600)}
const POX={header:{lean:-18,head:-24,aL:[-140,-160],aR:[140,165],lL:[18,70],lR:[-26,-90]},slide:{lean:-52,head:-10,aL:[-70,-30],aR:[100,70],lL:[78,86],lR:[30,40]},
  hands:{lean:4,head:14,aL:[-165,-30],aR:[165,30],lL:[-5,-3],lR:[5,3]},stretch:{lean:-30,head:-14,aL:[-110,-90],aR:[80,70],lL:[-30,-40],lR:[80,88]},down:{lean:14,head:30,aL:[-8,-4],aR:[8,4],lL:[-4,-2],lR:[4,2]}};

// ---- shots ----
function r0(T,t){const cam={z:lerp(1,1.12,ease(ramp(T,0,3.6))),cx:540,cy:1100};let g=layer(cam,.8,`<g filter="url(#b2)">${stadium(t,{e:.08,goalOn:1,pal:'fcb'})}</g><rect width="1080" height="1920" fill="#06031a" opacity=".35"/>`);
  g+=layer(cam,1,`<ellipse cx="540" cy="1440" rx="200" ry="26" fill="#000" opacity=".4" filter="url(#b8)"/>`+player({x:540,y:1170,s:1.25,a:mixA(POX.down,POX.hands,ramp(T,2.2,3)),...FCB,num:'',face:1}));
  return g+rain(t,{seed:3,n:90,op:.22})+nightG()+SHD()+HD(T,.05,420,'0–4',260,RED)+HD(T,.6,560,'പിന്നിൽ',120)+HD(T,1.9,720,'വേണ്ടത് 6 ഗോൾ!',110,Y)+TAG()}
function PAPER(x,y,r,k,title){return G_(x,y,back(clamp(k)),`<g transform="rotate(${r})"><rect x="-300" y="-200" width="600" height="400" fill="#efe6d2"/><rect x="-270" y="-170" width="540" height="70" fill="#1c1c24"/>`+T_(0,-120,title,{z:46,c:'#fff',w:800})+`<g fill="#b9ad94">${[0,1,2,3,4].map(i=>`<rect x="-270" y="${-70+i*48}" width="${[540,500,540,420,480][i]}" height="18"/>`).join('')}</g>`+T_(150,170,'0–4',{z:110,c:'#c0392b',f:'Quicksand',op:.9})+'</g>',0,clamp(k*3))}
function r1(T,t){const cam={z:lerp(1.05,1.12,ramp(T,0,4.3)),cx:540,cy:960};let g=`<rect width="1080" height="1920" fill="#1b0f2e"/>`+glow(540,900,700,.25);
  g+=layer(cam,1,PAPER(330,860,-9,ramp(T,.2,.6),'ബാഴ്സ തീർന്നു')+PAPER(760,1000,7,ramp(T,.6,1),'4–0 അപമാനം')+PAPER(500,1150,-3,ramp(T,1,1.4),'ബാഴ്സ പുറത്ത്?'));
  const q=ramp(T,2.4,2.9);if(q>0)g+=`<rect width="1080" height="1920" fill="#05030f" opacity="${f1(q*.7)}"/>`+glow(540,1000,520,q*.8)+G_(540,1020,back(q),player({x:0,y:0,s:1.4,a:PO.stand,...FCB,num:'?',face:1}),0,q);
  return g+nightG()+SHD()+HD(T,.05,380,'ലോകം',130)+HD(T,.5,530,'എഴുതിത്തള്ളി',120,RED)+TAG()}
function r2(T,t){let g=`<rect width="1080" height="1920" fill="#0a0620"/>`+godRays(t,{x:540,y:-80,w:420,ang:0,len:1900,n:5,op:.35,seed:7})+pitchPersp(1200,'#1d6b34','#185c2c')+`<rect y="1200" width="1080" height="720" fill="#05030f" opacity=".45"/>`;
  g+=`<ellipse cx="540" cy="1245" rx="120" ry="20" fill="#000" opacity=".5" filter="url(#b8)"/>`+ball(540,1170,80,t*40)+glow(540,1170,260,.4);
  return g+dust(t,{seed:4,n:40,col:'#fff2c8',size:3,op:.6})+HD(T,.05,400,'അവസാനിച്ചിട്ടില്ല!',112,Y)+(T>.6?G_(540,520,back(ramp(T,.6,1)),`<rect x="-480" y="-44" width="960" height="84" rx="10" fill="#fff"/>`+T_(0,16,'ഫുട്ബോളിലെ ഏറ്റവും വലിയ തിരിച്ചുവരവുകൾ',{z:38,c:INK,w:800})):'')
    +HD(T,1.7,680,'മൂന്നാം കഥ',70,'#fff')+HD(T,2.6,820,'ക്യാമ്പ് നൗവിലെ റെമൊണ്ടാഡ',80,Y)+TAG()}
function r3(T,t){const cam={z:lerp(1.12,1,ease(ramp(T,0,5.8))),cx:540,cy:1100};let g=layer(cam,1,paris(t,'night'));
  return g+nightG()+SHD(0,900,.7)+HD(T,.15,380,'2017 ഫെബ്രുവരി 14 · പാരീസ്',68,Y)+HD(T,1.9,520,'ചാമ്പ്യൻസ് ലീഗ്',96)+HD(T,2.3,640,'പ്രീ ക്വാർട്ടർ',96)+(T>3.6?G_(540,800,back(ramp(T,3.6,4)),`<rect x="-260" y="-70" width="520" height="120" rx="12" fill="#fff"/>`+T_(0,22,'ആദ്യ പാദം',{z:72,c:INK,w:800})):'')+TAG()}
function r4(T,t){const cam={z:lerp(1,1.08,ramp(T,0,6.3)),cx:540,cy:1150};let g=layer(cam,.8,stadium(t,{e:1.2,pal:'psg'}));
  [[260,.2,7],[540,.6,11],[820,.4,23]].forEach(([x,p,n],i)=>g+=layer(cam,1,player({x,y:1180-Math.abs(Math.sin(t*4+p*3))*30,s:.85,a:PO.joy,...PSGK,num:n,happy:1,face:i?-1:1})));
  return g+nightG()+SHD(0,900,.8)+HD(T,.05,330,'പാർക് ദെ പ്രിൻസസ്',62,Y)+SB(T,.3,520,'0','4',null,1)
   +(T>2.6?G_(540,770,back(ramp(T,2.6,3)),`<rect x="-440" y="-60" width="880" height="110" rx="12" fill="#fff"/>`+T_(0,18,'ഡി മരിയ 2 · ഡ്രാക്സ്ലർ · കവാനി',{z:48,c:INK,w:800})):'')+TAG()}
function r5(T,t){let g=`<rect width="1080" height="1920" fill="#120a2e"/>`+pitchPersp(980,'#1d6b34','#185c2c')+glow(540,1050,600,.3);
  for(let i=0;i<4;i++){const k=ramp(T,.3+i*.3,.6+i*.3),x=240+i*200,y=lerp(300,1060,easeOut(k))-(k>=1?Math.abs(Math.sin((T-.6-i*.3)*6))*30*Math.exp(-(T-.6-i*.3)*2):0);if(k>0)g+=`<ellipse cx="${x}" cy="1130" rx="70" ry="14" fill="#000" opacity=".4" filter="url(#b8)"/>`+ball(x,y,64,k*300)}
  if(T>1.9){const k=ramp(T,1.9,2.4);g+=`<path d="M160,1070H${f1(lerp(160,920,k))}" stroke="${RED}" stroke-width="16" stroke-linecap="round"/>`}
  return g+nightG()+SHD()+HD(T,.05,360,'ചാമ്പ്യൻസ് ലീഗിൽ',66,'#fff')+HD(T,.8,520,'4 ഗോൾ കടം',120,Y)+HD(T,1.9,680,'ആരും വീട്ടിയിട്ടില്ല',92,RED)+TAG()}
function r6(T,t){const cam={z:lerp(1.18,1,ease(ramp(T,0,4.3))),cx:540,cy:1000};let g=layer(cam,.9,stadium(t,{e:1,pal:'fcb'}))+confetti(t,{n:30,seed:3,v:160,pal:['#a50044','#004d98',Y]});
  const n=Math.round(96290*ease(ramp(T,1.6,3))).toLocaleString('en-US');
  return g+nightG()+SHD(0,900,.8)+HD(T,.05,330,'2017 മാർച്ച് 8 · രണ്ടാം പാദം',60,Y)+HD(T,.9,480,'ക്യാമ്പ് നൗ',140)+(T>1.6?T_(540,680,n,{z:150,c:Y,f:'Quicksand',st:INK,sw:20})+HD(T,1.7,780,'കാണികൾ',70):'')+TAG()}
// goal sequences
function GS(T,t,o){const tg=o.tg;const cam={z:lerp(1,1.08,ramp(T,0,3))+(T>tg&&T<tg+.3?.02*Math.sin(T*90):0),cx:540,cy:1000};
  let g=layer(cam,.9,GOALSET(t,{e:T>tg?(o.bad?.05:1.8):(o.bad?.6:.4),pal:o.pal||'fcb',dim:o.bad&&T>tg?.45:0}));
  g+=layer(cam,1,(o.extra?o.extra(T,t):'')+(o.p?o.p(T,t):'')+RIPL(T,tg,o.e[0],o.e[1])+SHOTB(T,o));
  if(T>tg&&!o.bad) g+=confetti(t,{n:40,seed:9,v:300,t0:0,pal:['#a50044','#004d98',Y,'#fff']});
  return g+nightG()+SHD(0,620,.7)+flash(T,tg,.4,o.bad?'#ff2a3a':'#fff')+HD(T,.05,330,o.min,o.mz||150,Y,o.minX||540)+HD(T,.35,470,o.name,o.nz||84)+SB(T,tg+.35,o.sbY||690,o.A,o.B,o.agg,o.bad?1:0)+TAG()}
const r7=(T,t)=>GS(T,t,{min:"3'",name:'സുവാരസ് · ഹെഡർ',tg:1.15,tk:.55,s:[-60,820,30],c:[300,700],e:[700,860,22],A:'1',B:'0',agg:'അഗ്രഗേറ്റ് 1 – 4',
  p:(T,t)=>{const j=Math.sin(clamp(ramp(T,.1,1.2))*Math.PI)*120;return player({x:430,y:1010-j,s:.95,a:T<1.2?mixA(PO.stand,POX.header,ramp(T,.1,.5)):PO.joy,...FCB,num:9,face:1,happy:T>1.2})}});
const r8=(T,t)=>GS(T,t,{min:"40'",name:'ഇനിയേസ്റ്റ → കുർസാവ',tg:3.6,tk:2.9,s:[1180,1300,46],c:[860,1150],e:[420,1000,24],A:'2',B:'0',agg:'സെൽഫ് ഗോൾ · അഗ്രഗേറ്റ് 2 – 4',
  p:(T,t)=>{const k=ease(ramp(T,2.8,3.5));return player({x:lerp(820,560,k),y:lerp(1180,1150,k),s:.95,a:mixA(run(t,-1),POX.slide,ramp(T,2.9,3.3)),...PSGK,num:3,face:-1})+(T<2.9?player({x:1000,y:1260,s:1.1,a:run(t),...FCB,num:8,face:-1}):'')}});
const r9=(T,t)=>GS(T,t,{min:"50'",name:'മെസ്സി · പെനൽറ്റി',tg:1.55,tk:1.05,s:[600,1400,40],c:[480,1000],e:[250,880,22],A:'3',B:'0',agg:'അഗ്രഗേറ്റ് 3 – 4',
  p:(T,t)=>{const K=1.05,ph=T<K?mixA(PO.wind,PO.hit,ease(ramp(T,K-.2,K))):(T<1.6?mixA(PO.hit,PO.thru,easeOut(ramp(T,K,K+.35))):PO.joy);return player({x:T<K?lerp(470,520,ramp(T,.3,K)):520,y:1190,s:1.25,a:ph,...FCB,num:10,face:1,happy:T>1.6})}});
function r10(T,t){const cam={z:1.15,cx:540,cy:700};let g=layer(cam,1,`<rect width="1080" height="1920" fill="#141a3a"/>`+crowd(t,{y0:300,y1:1300,rows:12,r0:18,r1:40,pal:'fcb',e:1.4,seed:11,arms:.6}));
  const k=ramp(T,.2,.8);g+=`<g transform="translate(540,960)"><circle r="200" fill="#0e0a26" opacity=".88"/><circle r="170" fill="none" stroke="#fff" stroke-opacity=".2" stroke-width="26"/><path d="M0,-170A170,170 0 1 1 ${f1(-170*Math.sin(2*Math.PI*(1-50/90*k)))},${f1(-170*Math.cos(2*Math.PI*(1-50/90*k)))}" transform="scale(-1,1)" fill="none" stroke="${Y}" stroke-width="26"/>${T_(0,30,"50'",{z:96,f:'Quicksand'})}</g>`;
  return g+nightG()+SHD(0,800,.85)+HD(T,.05,360,'ഒരു ഗോൾ കൂടി',110)+HD(T,.6,500,'ഒപ്പമെത്താൻ',110,Y)+TAG()}
const r11=(T,t)=>GS(T,t,{min:"62'",name:'കവാനി',bad:1,pal:'fcb',tg:1.75,tk:1.2,s:[760,1400,40],c:[700,1000],e:[820,900,22],A:'3',B:'1',agg:'അഗ്രഗേറ്റ് 3 – 5 · എവേ ഗോൾ',nz:110,
  p:(T,t)=>{const K=1.2;return player({x:T<K?lerp(560,660,ramp(T,.3,K)):660,y:1190,s:1.2,a:T<K?mixA(run(t),PO.hit,ramp(T,K-.2,K)):(T<1.9?PO.thru:PO.joy),...PSGK,num:9,face:1,happy:T>1.9})}});
function r12(T,t){const cam={z:lerp(1,1.1,ramp(T,0,5)),cx:540,cy:1100};const dim=ramp(T,2.6,3.6);let g=layer(cam,.8,`<g filter="url(#b2)">${stadium(t,{e:lerp(.3,0,dim),pal:'fcb'})}</g><rect width="1080" height="1920" fill="#05030f" opacity="${f1(.3+dim*.35)}"/>`);
  g+=layer(cam,1,`<ellipse cx="540" cy="1440" rx="200" ry="26" fill="#000" opacity=".4" filter="url(#b8)"/>`+player({x:540,y:1170,s:1.25,a:POX.hands,...FCB,num:4,face:1}));
  const k=ramp(T,1.3,1.7),ang=(T-1.3)*80;if(k>0)g+=G_(820,880,back(k),`<circle r="120" fill="#0e0a26" opacity=".9"/><circle r="104" fill="none" stroke="${Y}" stroke-width="10"/><path d="M0,0L0,-80" stroke="#fff" stroke-width="10" stroke-linecap="round" transform="rotate(${f1(ang)})"/><path d="M0,0L52,0" stroke="${Y}" stroke-width="12" stroke-linecap="round"/>`+T_(0,170,'സമയം',{z:50,st:INK,sw:8}),0,k);
  return g+nightG()+SHD()+HD(T,.05,360,'വേണ്ടത്',100)+HD(T,.4,500,'3 ഗോൾ കൂടി',120,Y)+HD(T,3,660,'ഗാലറി നിശബ്ദം',86,'#cfd3ff')+TAG()}
const r13=(T,t)=>GS(T,t,{min:"88'",name:'നെയ്മർ · ഫ്രീകിക്ക്',tg:1.75,tk:.6,s:[540,1560,58],c:[1100,560],e:[200,800,22],A:'4',B:'1',agg:'അഗ്രഗേറ്റ് 4 – 5',
  extra:(T,t)=>[380,480,580,680].map((x,i)=>player({x,y:1150-(T>.7&&T<1.3?Math.sin(ramp(T,.7,1.3)*Math.PI)*70:0),s:.8,a:PO.stand,...PSGK,num:'',face:i<2?1:-1})).join('')});
const r14=(T,t)=>GS(T,t,{min:"90+1'",name:'നെയ്മർ · പെനൽറ്റി',tg:2.55,tk:2.05,s:[600,1400,40],c:[640,1000],e:[860,1000,22],A:'5',B:'1',agg:'അഗ്രഗേറ്റ് 5 – 5',minX:540,
  p:(T,t)=>{const K=2.05,ph=T<K?mixA(PO.stand,PO.hit,ease(ramp(T,K-.5,K))):(T<2.6?mixA(PO.hit,PO.thru,easeOut(ramp(T,K,K+.35))):PO.joy);return player({x:T<K?lerp(430,520,ramp(T,1.3,K)):520,y:1190,s:1.25,a:ph,...FCB,num:11,face:1,happy:T>2.6})}});
function r15(T,t){const beat=1+.05*Math.max(0,Math.sin(T*Math.PI*2.4))**8;const cam={z:1.05*beat,cx:540,cy:960};let g=layer(cam,.9,stadium(t,{e:1.6,pal:'fcb'}));
  return g+nightG()+SHD(0,1000,.85)+`<rect width="1080" height="1920" fill="${RED}" opacity="${f1((beat-1)*3)}" style="mix-blend-mode:screen"/>`+SB(T,.05,480,'5','1','അഗ്രഗേറ്റ് 5 – 5',0)+HD(T,.6,820,'ഇനി ഒരേയൊരു ഗോൾ',84,Y)+TAG()}
function r16(T,t){const cam={z:1.05,cx:540,cy:1000};const px=lerp(-60,600,ease(ramp(T,0,3.2)));let g=layer(cam,.7,`<g transform="translate(${f1(-px*.3)},0)">${stadium(t,{e:1.1,pal:'fcb',goalOn:0})}</g>`);
  const K=3.4,ph=T<K-.3?run(t,1,2.6):T<K?mixA(PO.wind,PO.hit,ramp(T,K-.3,K)):mixA(PO.hit,PO.thru,easeOut(ramp(T,K,K+.4)));
  const bx=T<K?px+70+Math.abs(Math.sin(t*16))*10:lerp(px+70,1300,ease(ramp(T,K,K+.8))),by=T<K?1395:1395-Math.sin(ramp(T,K,K+.8)*Math.PI)*500;
  g+=layer(cam,1,`<ellipse cx="${f1(px)}" cy="1420" rx="120" ry="18" fill="#000" opacity=".35" filter="url(#b8)"/>`+player({x:px,y:1150,s:1.05,a:ph,...FCB,num:11,face:1})+ball(bx,by,30,t*500));
  return g+nightG()+SHD(0,800,.8)+HD(T,.05,330,"90+5'",160,Y)+HD(T,.6,480,'അവസാന അവസരം',100)+TAG()}
const r17=(T,t)=>GS(T,t,{min:'നെയ്മറുടെ ക്രോസ്',mz:84,name:'സെർജി റോബർട്ടോ',nz:96,tg:2.45,tk:1.9,s:[620,880,26],c:[650,860],e:[640,900,22],A:'6',B:'1',
  extra:(T,t)=>{const k=ramp(T,.2,1.9);if(k>=1)return'';const p=QB([-80,520],[620,880],[300,300],k);return ball(p[0],p[1],lerp(40,26,k),k*400)},
  p:(T,t)=>{const k=ease(ramp(T,.3,1.9));return player({x:lerp(980,700,k),y:lerp(1260,1150,k),s:1.05,a:T<1.6?run(t,-1):mixA(run(t,-1),POX.stretch,ramp(T,1.6,1.9)),...FCB,num:20,face:-1})}});
function r18(T,t){const cam={z:lerp(1.1,1,ease(ramp(T,0,1.2))),cx:540,cy:960};const am=180*Math.exp(-T*1.6)*Math.cos(T*8)+60;
  let g=layer(cam,.7,`<g filter="url(#b2)">${stadium(t,{e:2,pal:'fcb',goalOn:0})}</g>`)+GNET(t,540,980,am)+ball(540,980+am*.2,120,T*40)+confetti(t,{n:110,seed:5,v:340,pal:['#a50044','#004d98',Y,'#fff']});
  return g+nightG()+flash(T,0,.3)+SHD(0,700,.7)+HD(T,.05,380,'ഗോൾ!',230,Y)+SB(T,.5,660,'6','1','അഗ്രഗേറ്റ് 6 – 5',0)+TAG()}
function r19(T,t){const cam={z:lerp(1,1.12,ramp(T,0,3.9)),cx:540,cy:1100};let g=layer(cam,.8,stadium(t,{e:2.2,pal:'fcb'}));
  [[240,0,20],[420,.5,11],[600,.2,10],[790,.7,9]].forEach(([x,p,n],i)=>g+=layer(cam,1,player({x,y:1200-Math.abs(Math.sin(t*5+p*3))*46,s:.9,a:PO.joy,...FCB,num:n,happy:1,face:i%2?-1:1})));
  g+=confetti(t,{n:90,seed:7,v:300,pal:['#a50044','#004d98',Y,'#fff']});
  const box=(x,a,n,l)=>{const k=pop(T,a,.4);return k<=0?'':G_(x,780,k,`<rect x="-190" y="-150" width="380" height="290" rx="20" fill="#fff"/>`+T_(0,40,n,{z:170,c:'#a50044',f:'Quicksand'})+T_(0,110,l,{z:50,c:INK,w:800}))};
  return g+nightG()+SHD(0,700,.8)+HD(T,.05,350,'ക്യാമ്പ് നൗ',110)+HD(T,.5,490,'ഇളകിമറിഞ്ഞു!',110,Y)+box(330,1.3,'7','മിനിറ്റ്')+box(750,2.5,'3','ഗോൾ')+TAG()}
function r20(T,t){const cam={z:lerp(1.2,1,ease(ramp(T,0,3.2))),cx:540,cy:900};let g=layer(cam,.9,stadium(t,{e:1.6,pal:'fcb'}))+confetti(t,{n:70,seed:2,v:200,pal:['#a50044','#004d98',Y,'#fff']});
  for(let i=0;i<3;i++){const a=.3+i*.9,k=T-a;if(k>0&&k<1.4){const x=[260,820,540][i],y=[280,240,180][i];for(let j=0;j<16;j++){const an=j/16*Math.PI*2,r=k*220;g+=`<circle cx="${f1(x+Math.cos(an)*r)}" cy="${f1(y+Math.sin(an)*r+k*k*60)}" r="7" fill="${[Y,'#ff6fae','#7fd0ff'][i]}" opacity="${f1(1-k/1.4)}"/>`}}}
  return g+nightG()+SHD(0,900,.8)+HD(T,.05,360,'ചാമ്പ്യൻസ് ലീഗ് ചരിത്രത്തിലെ',60,'#fff')+HD(T,.7,500,'ഏറ്റവും വലിയ',110)+HD(T,1,640,'തിരിച്ചുവരവ്',120,Y)+(T>1.6?G_(540,800,back(ramp(T,1.6,2)),`<rect x="-280" y="-66" width="560" height="120" rx="14" fill="#fff"/>`+T_(0,22,'അഗ്രഗേറ്റ് 6 – 5',{z:64,c:INK,w:800})):'')+TAG()}
function r21(T,t){let g=`<rect width="1080" height="1920" fill="#120a2e"/>`+godRays(t,{x:300,y:-60,w:260,ang:-6,len:1800,n:3,op:.35,seed:3})+godRays(t,{x:780,y:-60,w:260,ang:6,len:1800,n:3,op:.35,seed:8})+pitchPersp(1300,'#1d6b34','#185c2c');
  g+=player({x:300,y:1080,s:1.15,a:PO.stand,...FCB,num:11,face:1})+player({x:780,y:1080,s:1.15,a:PO.stand,...FCB,num:20,face:-1});
  return g+nightG()+SHD()+HD(T,.05,370,'നിങ്ങളുടെ ഹീറോ ആര്?',80,Y)+HD(T,.9,560,'നെയ്മർ',70,'#fff',300)+HD(T,1.3,560,'സെർജി',70,'#fff',780)
    +(T>2.4?G_(540,1190,back(ramp(T,2.4,2.8)),`<rect x="-330" y="-76" width="660" height="150" rx="16" fill="#fff"/>`+T_(0,-2,'കമന്റ് ചെയ്യൂ',{z:66,c:INK,w:800})+T_(0,52,'ഫോളോ: @sportiq_24',{z:36,c:'#5a1a4a',w:700})):'')+TAG()}
function r22(T,t){const cam={z:lerp(1,1.1,ramp(T,0,5.6)),cx:540,cy:1000};let g=layer(cam,.9,`<g filter="url(#b2)">${stadium(t,{e:.4,pal:'mu'})}</g>`)+`<rect width="1080" height="1920" fill="#5a0a0a" opacity=".35" style="mix-blend-mode:multiply"/>`;
  return g+grade('#ff6b5a','#1a0505',.3)+SHD(0,1000,.85)+HD(T,.05,330,'അടുത്ത എപ്പിസോഡ്',60,'#fff')+HD(T,.6,520,'1999',200,Y)+HD(T,1.3,680,'മാഞ്ചസ്റ്റർ യുണൈറ്റഡ്',80,'#ff6b5a')
    +(T>2.2?G_(540,850,back(ramp(T,2.2,2.6)),`<rect x="-400" y="-60" width="800" height="110" rx="12" fill="#fff"/>`+T_(0,16,'അവസാനിച്ചിട്ടില്ല! · എപ്പിസോഡ് 4',{z:42,c:INK,w:800})):'')
    +(T>3.6?G_(540,1100,back(ramp(T,3.6,4)),`<rect x="-400" y="-92" width="800" height="200" rx="26" fill="#12182c" opacity=".9"/>${T_(0,-4,'SPORTIQ 24',{z:92,c:Y,f:'Quicksand'})}${T_(0,72,'@sportiq_24 ഫോളോ ചെയ്യൂ',{z:50,w:600})}`):'')+TAG()}
function GNET(t,bx,by,amp){const pt=(x,y)=>{const dx=x-bx,dy=y-by,d=Math.hypot(dx,dy),f=amp*Math.exp(-d*d/(2*260*260));return [x+dx/(d+60)*f*.55,y+dy/(d+60)*f*.55+f*.18]};let s='';
  for(let x=-100;x<=1200;x+=62){for(let y=-100;y<=2040;y+=62){const p=pt(x,y);s+=(y===-100?'M':'L')+f1(p[0])+','+f1(p[1])}}
  for(let y=-100;y<=2040;y+=62){for(let x=-100;x<=1200;x+=62){const p=pt(x,y);s+=(x===-100?'M':'L')+f1(p[0])+','+f1(p[1])}}
  return `<path d="${s}" stroke="#000" stroke-opacity=".25" stroke-width="9" fill="none" transform="translate(6,8)"/><path d="${s}" stroke="#f4f7ff" stroke-width="5" fill="none" opacity=".62"/>`}
const DUR=91.7;
const SH=[[0,r0],[3.6,r1],[7.9,r2],[12.3,r3],[18.1,r4],[24.4,r5],[28.1,r6],[32.4,r7],[35.1,r8],[40.4,r9],[43.3,r10],[45.2,r11],[50.3,r12],[55.3,r13],[58.4,r14],[61.8,r15],[63.9,r16],[68.3,r17],[70.9,r18,1],[74.7,r19],[78.6,r20],[81.8,r21],[86.1,r22]];
window.STORY={dur:91.7,voOffset:0,dissolve:.3,captions:'ml',shots:SH.map(([a,f,cut],i)=>({a,b:SH[i+1]?SH[i+1][0]:DUR,f,cut:!!cut}))};
