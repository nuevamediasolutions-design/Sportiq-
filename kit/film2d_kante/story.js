// N'Golo Kanté story — 2D. Voice: Mahendran, voOffset .3. Captions from timing.js. Graphics in y 150-1300.
const Y='#ffd21f',RED='#ff4757',INK='#0a0620',SKIN='#5a3a26';
const BOY={kit:'#8b8f84',kitD:'#6e7268',shorts:'#3b4a63',sock:'#3b4a63',skin:SKIN,num:'',sleeve:.5};
const FRA={kit:'#1d3c8f',kitD:'#142b6b',shorts:'#f4f6fb',sock:'#c8102e',skin:SKIN,numc:'#fff'};
const LEI={kit:'#0053a0',kitD:'#003a75',shorts:'#f4f6fb',sock:'#0053a0',skin:SKIN,numc:'#fff'};
const CHE={kit:'#034694',kitD:'#02326b',shorts:'#034694',sock:'#f4f6fb',skin:SKIN,numc:'#fff'};
const HD=(T,a,y,txt,z=110,c='#fff',x=540)=>{const k=pop(T,a,.4);return k<=0?'':G_(x,y,k,T_(0,0,txt,{z,c,st:INK,sw:Math.round(z*.17)}),0,clamp((T-a)*4))};
const PL=(T,a,y,txt,z=52,w=760,bg='#fff',c=INK)=>{const k=ramp(T,a,a+.4);return k<=0?'':G_(540,y,back(k),`<rect x="${-w/2}" y="${-z*1.25}" width="${w}" height="${z*2.1}" rx="14" fill="${bg}"/>`+T_(0,z*.38,txt,{z,c,w:800}),0,clamp(k*3))};
const TAG=()=>`<rect x="72" y="78" width="330" height="66" fill="${Y}"/>`+T_(237,126,'കാന്റെയുടെ കഥ',{z:38,c:INK,w:800})+T_(1008,127,'SPORTIQ <tspan fill="'+Y+'">24</tspan>',{z:44,a:'end',f:'Quicksand',w:700})
  +T_(72,1640,'ഉറവിടം: Premier League, Planet Football, AP · AI ശബ്ദം',{z:28,a:'start',w:500,op:.7});
const SHD=(y0=0,y1=700,o=.55)=>`<linearGradient id="sh${y0}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05030f" stop-opacity="${o}"/><stop offset="1" stop-color="#05030f" stop-opacity="0"/></linearGradient><rect y="${y0}" width="1080" height="${y1-y0}" fill="url(#sh${y0})"/>`;
const past=(t,k=1)=>grade('#e0a85a','#2a1606',.42*k)+film(t,.5*k);
const nightG=()=>grade('#7a5cff','#12062a',.24);
const POX={pick:{lean:38,head:28,aL:[-12,-6],aR:[18,8],lL:[-14,-28],lR:[18,34]},sit:{lean:12,head:30,aL:[-30,-60],aR:[30,60],lL:[-80,10],lR:[-70,15]},
  shy:{lean:2,head:14,aL:[-10,30],aR:[10,-30],lL:[-4,-2],lR:[4,2]},down:{lean:14,head:30,aL:[-8,-4],aR:[8,4],lL:[-4,-2],lR:[4,2]},
  lift:{lean:-4,head:-14,aL:[-170,-175],aR:[170,175],lL:[-4,-2],lR:[4,2]}};
const bottle=(x,y,s=1,r=0,c='#3f9b5c')=>G_(x,y,s,`<g transform="rotate(${r})"><rect x="-9" y="-34" width="18" height="40" rx="6" fill="${c}"/><rect x="-5" y="-46" width="10" height="14" fill="${c}"/><rect x="-6" y="-26" width="4" height="22" fill="#fff" opacity=".35"/></g>`);
const can=(x,y,s=1,r=0,c='#c94b3d')=>G_(x,y,s,`<g transform="rotate(${r})"><rect x="-11" y="-28" width="22" height="30" rx="4" fill="${c}"/><rect x="-11" y="-24" width="22" height="6" fill="#ddd" opacity=".6"/></g>`);
const sack=(x,y,s=1,fill=.5)=>G_(x,y,s,`<path d="M-60,0Q-80,${-60-fill*60} -30,${-90-fill*70}H30Q80,${-60-fill*60} 60,0Z" fill="#9c7a4a"/><path d="M-30,${-90-fill*70}Q0,${-110-fill*70} 30,${-90-fill*70}" stroke="#6d5230" stroke-width="10" fill="none"/>`+bottle(-20,-60-fill*60,.8,-20)+can(18,-56-fill*60,.8,14));
function street(t,{lit=.6,wet=0}={}){let g=`<rect x="-200" y="-200" width="1480" height="1500" fill="url(#skyNight)"/>`;
  [[-60,180,520,'#3a3c58',3],[130,220,640,'#454766',5],[360,200,480,'#333550',7],[570,240,700,'#4b4a66',9],[820,200,560,'#3a3c58',11],[1020,200,620,'#454766',13]].forEach(([x,w,h,c,s])=>g+=house(x,1180,w,h,c,s,lit));
  g+=`<rect x="-200" y="1180" width="1480" height="900" fill="#262438"/><rect x="-200" y="1180" width="1480" height="30" fill="#3a3850"/>`+lampPost(170,1220,1.1,1)+lampPost(900,1220,1.1,1);
  return g}
const groundLitter=(t,seed=3)=>{const q=mul(seed);let g='';for(let i=0;i<16;i++){const x=q()*1080,y=1240+q()*260,c=['#ffd21f','#e03a3e','#2d6fd2','#fff'][i%4];g+=`<rect x="${f1(x)}" y="${f1(y)}" width="14" height="8" fill="${c}" opacity=".7" transform="rotate(${f1(q()*180)} ${f1(x)} ${f1(y)})"/>`}return g};
function fireworks(t,pts){let g='';pts.forEach(([x,y,a,c],i)=>{const k=((t-a)%2.4+2.4)%2.4;if(k<1.6){for(let j=0;j<18;j++){const an=j/18*Math.PI*2,r=k*200;g+=`<circle cx="${f1(x+Math.cos(an)*r)}" cy="${f1(y+Math.sin(an)*r+k*k*50)}" r="6" fill="${c}" opacity="${f1(1-k/1.6)}"/>`}}});return g}

// ---- shots ----
function k0(T,t){const cam={z:lerp(1.18,1.05,ease(ramp(T,0,3.6))),cx:540,cy:1150};let g=layer(cam,1,street(t)+groundLitter(t));
  const dip=Math.sin(T*2.2)*.5+.5;g+=layer(cam,1,`<ellipse cx="560" cy="1420" rx="150" ry="20" fill="#000" opacity=".4" filter="url(#b8)"/>`+sack(660,1420,.9,.3+T*.06)+player({x:540,y:1180,s:.66,a:mixA(POX.down,POX.pick,dip),...BOY,face:1})+(dip>.5?'':bottle(500,1410,.9,70)));
  return g+past(t,.8)+rain(t,{seed:4,n:50,op:.12})+SHD()+HD(T,.1,400,'7 വയസ്സ്',150,Y)+HD(T,1.2,560,'തെരുവിൽ കുപ്പി പെറുക്കിയ കുട്ടി',58)+TAG()}
function k1(T,t){const cam={z:lerp(1.1,1,ease(ramp(T,0,3.2))),cx:540,cy:1000};let g=layer(cam,.8,stadium(t,{e:1.8,pal:'mod'}))+confetti(t,{n:90,seed:4,v:260,pal:[Y,'#fff','#1d3c8f','#c8102e']});
  g+=layer(cam,1,`<ellipse cx="540" cy="1440" rx="200" ry="26" fill="#000" opacity=".4" filter="url(#b8)"/>`+player({x:540,y:1170,s:1.2,a:POX.lift,...FRA,num:13,happy:1,face:1})+cup(540,690,.95,t)+glow(540,640,300,.6));
  return g+nightG()+flash(T,.05,.4)+SHD(0,700,.8)+HD(T,.1,330,'20 വർഷം കഴിഞ്ഞ്...',84)+HD(T,1.4,470,'ലോകകപ്പ്!',140,Y)+TAG()}
function k2(T,t){const cam={z:lerp(1,1.1,ramp(T,0,4.7)),cx:540,cy:1000};let g=layer(cam,1,paris(t,'night'))+fireworks(t,[[260,420,0,Y],[800,360,.8,'#ff6fae'],[540,280,1.5,'#7fd0ff']]);
  return g+past(t,.6)+SHD(0,800,.75)+HD(T,.1,360,'1998',200,Y)+HD(T,1.8,520,'ഫ്രാൻസിന്റെ ആദ്യ ലോകകപ്പ്',64)+TAG()}
function k3(T,t){const cam={z:lerp(1.05,1.16,ramp(T,0,8)),cx:lerp(480,600,ramp(T,0,8)),cy:1200};let g=layer(cam,.7,`<g filter="url(#b2)">${street(t,{lit:.8})}${fireworks(t,[[300,300,.3,Y],[780,260,1.2,'#7fd0ff']])}</g>`)+layer(cam,1,groundLitter(t,7));
  // celebrating silhouettes far, boy in front picking
  for(let i=0;i<5;i++)g+=layer(cam,.85,`<g opacity=".55">${player({x:120+i*200,y:1080-Math.abs(Math.sin(t*4+i))*24,s:.5,a:PO.joy,kit:'#1d3c8f',shorts:'#f4f6fb',skin:['#e8b795','#c98f62','#5a3a26'][i%3],num:'',happy:1,face:i%2?1:-1})}</g>`);
  const dip=Math.sin(T*1.7)*.5+.5;g+=layer(cam,1,`<ellipse cx="560" cy="1450" rx="150" ry="20" fill="#000" opacity=".45" filter="url(#b8)"/>`+sack(680,1450,.95,.3+T*.05)+player({x:560,y:1210,s:.7,a:mixA(POX.down,POX.pick,dip),...BOY,face:1})+(dip>.5?'':can(515,1440,.9,90)));
  return g+past(t,.9)+SHD()+HD(T,.2,360,'നാട് ആഘോഷിക്കുമ്പോൾ...',66)+HD(T,4.2,500,'കുടുംബത്തെ സഹായിക്കാൻ',80,Y)+TAG()}
function k4(T,t){let g=`<rect width="1080" height="1920" fill="url(#spaceG)"/>`+space(t);const k=ramp(T,.6,2.6);
  g+=globe(540,980,360,[lerp(10,2,ramp(T,0,4.7)),lerp(20,35,ramp(T,0,4.7))],{arcs:[[[-8,12.6],[2.35,48.85],k]],pts:[[-8,12.6,1,10],[2.35,48.85,ramp(T,2.4,2.8),10]]});
  g+=(k>.05?T_(400,1180,'മാലി',{z:50,st:INK,sw:8}):'')+(T>2.6?T_(650,800,'പാരീസ്',{z:50,st:INK,sw:8}):'');
  return g+SHD(0,700,.8)+HD(T,.05,380,'അവന്റെ പേര്',70)+HD(T,.6,540,'എൻഗോലോ കാന്റെ',100,Y)+TAG()}
function k5(T,t){let g=street(t,{lit:.25})+`<rect width="1080" height="1920" fill="#05030f" opacity=".45"/>`;
  g+=`<rect x="380" y="1120" width="320" height="60" fill="#2f2c40"/>`+player({x:540,y:1120,s:.66,a:POX.sit,...BOY,face:1});
  return g+rain(t,{seed:7,n:140,op:.28})+grade('#6c88b0','#0a0a1a',.4)+SHD()+HD(T,.1,420,'11-ാം വയസ്സിൽ',100)+HD(T,.9,570,'അച്ഛനെ നഷ്ടമായി',96,'#cfd8ff')+TAG()}
function k6(T,t){let g=street(t,{lit:.4})+glow(540,1100,500,.35);const b=Math.abs(Math.sin(T*4.5));
  g+=player({x:540,y:1180,s:.7,a:mixA(PO.stand,PO.hit,b*.6),...BOY,face:1})+ball(590,1280-b*260,30,t*500)+dust(t,{seed:3,n:30,col:'#fff2c8',op:.5});
  return g+past(t,.5)+SHD()+HD(T,.1,430,'ഒരേയൊരു സ്വപ്നം',96)+HD(T,.5,570,'ഫുട്ബോൾ',140,Y)+TAG()}
function k7(T,t){let g=`<rect width="1080" height="1920" fill="#160d2c"/>`+glow(540,900,700,.2);
  const card=(x,y,a,name)=>{const k=ramp(T,a,a+.3);if(k<=0)return'';const s=ramp(T,a+.4,a+.6);return G_(x,y,back(k),`<rect x="-150" y="-110" width="300" height="220" rx="16" fill="#efe6d2"/>`+T_(0,-40,name,{z:38,c:INK,w:800})+`<g fill="#b9ad94"><rect x="-110" y="0" width="220" height="14"/><rect x="-110" y="30" width="170" height="14"/></g>`+(s>0?G_(40,40,1.6-.6*s,`<g transform="rotate(-14)"><rect x="-90" y="-44" width="180" height="88" rx="10" fill="none" stroke="#d63031" stroke-width="10"/>`+T_(0,22,'ഇല്ല',{z:56,c:'#d63031',w:800})+'</g>',0,s):''),0,clamp(k*3))};
  g+=card(230,820,.3,'അക്കാദമി 1')+card(540,760,.9,'അക്കാദമി 2')+card(850,820,1.5,'അക്കാദമി 3');
  const h=ramp(T,3.3,3.8);if(h>0){g+=`<g opacity="${f1(h)}">`+[[330,1.0],[480,1.0],[600,.72],[740,1.0]].map(([x,s],i)=>player({x,y:1250,s:s*.75,a:PO.stand,kit:i===2?BOY.kit:'#5d6d7e',shorts:'#2c3e50',skin:i===2?SKIN:['#c98f62','#e8b795','','#c98f62'][i],num:'',face:1})).join('')+`<path d="M600,${f1(1250-560*.72*.75)}V1250" stroke="${Y}" stroke-width="6" stroke-dasharray="14 10"/></g>`}
  return g+SHD()+HD(T,.05,300,'പക്ഷേ...',90,RED)+HD(T,3.1,450,'കാരണം?',130,Y)+HD(T,3.9,600,'"വളരെ ചെറുതാണ്"',80)+TAG()}
function k8(T,t){let g=`<rect width="1080" height="1920" fill="#160d2c"/>`;const age=Math.min(19,12+Math.floor(ramp(T,.2,2.4)*7.99));
  g+=G_(540,900,1,`<rect x="-230" y="-260" width="460" height="460" rx="30" fill="#f4f1ea"/><rect x="-230" y="-260" width="460" height="110" rx="30" fill="#d63031"/><rect x="-230" y="-180" width="460" height="30" fill="#d63031"/>`+T_(0,-186,'വയസ്സ്',{z:52,c:'#fff',w:800})+T_(0,120,String(age),{z:260,c:INK,f:'Quicksand'}));
  return g+SHD()+HD(T,.05,380,'19 വയസ്സു വരെ',96,Y)+(T>2.4?PL(T,2.4,1300,'ഒരു ക്ലബ്ബും എടുത്തില്ല',56,760,'#d63031','#fff'):'')+TAG()}
function k9(T,t){let g=`<rect width="1080" height="1920" fill="#0e2340"/>`+glow(540,900,700,.2);
  // map: England top, France bottom, path Boulogne->Caen->Leicester
  g+=`<path d="M610,300L700,330L760,420L740,560L800,640L690,700L580,690L520,620L560,520L540,420Z" fill="#2f6b4a" stroke="#bff0c8" stroke-opacity=".4" stroke-width="4"/><path d="M520,780L700,760L860,820L940,980L900,1180L760,1250L560,1240L400,1160L340,1000L420,880Z" fill="#2f6b4a" stroke="#bff0c8" stroke-opacity=".4" stroke-width="4"/>`;
  const P=[[700,830],[540,900],[640,500]],ts=[.4,2.6,4.6];let path='';
  for(let i=0;i<3;i++){const k=ramp(T,ts[i],ts[i]+.4);if(k<=0)continue;if(i>0){const kk=ramp(T,ts[i]-.6,ts[i]);path+=`<path d="M${P[i-1][0]},${P[i-1][1]}L${f1(lerp(P[i-1][0],P[i][0],kk))},${f1(lerp(P[i-1][1],P[i][1],kk))}" stroke="${Y}" stroke-width="8" stroke-dasharray="18 12" fill="none"/>`}
    path+=`<circle cx="${P[i][0]}" cy="${P[i][1]}" r="${f1(18*back(k))}" fill="${Y}"/>`+T_(P[i][0]+(i===1?-40:40),P[i][1]+14,['ബൂലോൺ','കായൻ','ലെസ്റ്റർ'][i],{z:50,a:i===1?'end':'start',st:INK,sw:8,op:k})}
  return g+path+SHD()+HD(T,.05,250,'ഒടുവിൽ...',90,Y)+HD(T,3.8,1350,'2015 · ഇംഗ്ലണ്ട്',70)+TAG()}
function k10(T,t){let g=`<rect width="1080" height="1920" fill="#12082a"/>`+glow(540,900,600,.35);const k=pop(T,1.3,.5);
  g+=G_(540,860,1,`<rect x="-380" y="-200" width="760" height="380" rx="30" fill="#0e0a26" stroke="${Y}" stroke-width="6"/>`+T_(0,-110,'ലെസ്റ്റർ ചാമ്പ്യന്മാരാകാൻ സാധ്യത',{z:40,w:700,op:.85})+(k>0?G_(0,90,k,T_(0,0,'5000 : 1',{z:180,c:Y,f:'Quicksand'})):''));
  return g+SHD()+HD(T,.05,380,'ആരും കരുതിയില്ല',100)+TAG()}
function k11(T,t){let g=`<rect width="1080" height="1920" fill="#1d6b34"/>`;for(let i=0;i<8;i++)g+=`<rect y="${200+i*180}" width="1080" height="90" fill="#248c3f" opacity=".5"/>`;
  g+=`<g stroke="#fff" stroke-width="6" fill="none" opacity=".7"><rect x="90" y="220" width="900" height="1300"/><path d="M90,870H990"/><circle cx="540" cy="870" r="130"/><rect x="330" y="220" width="420" height="200"/><rect x="330" y="1320" width="420" height="200"/></g>`;
  // the trail that covers the whole pitch
  const N=Math.floor(ramp(T,0,3.6)*120);let pts=[];for(let i=0;i<=N;i++){const u=i/120*Math.PI*2*3;pts.push([540+Math.sin(u*1.3)*380+Math.sin(u*3.1)*60,870+Math.cos(u*.9)*560+Math.sin(u*2.3)*90])}
  if(pts.length>1)g+=`<path d="M${pts.map(p=>f1(p[0])+','+f1(p[1])).join('L')}" stroke="${Y}" stroke-width="10" fill="none" opacity=".75" stroke-linecap="round"/>`;
  const p=pts[pts.length-1];g+=`<circle cx="${f1(p[0])}" cy="${f1(p[1])}" r="26" fill="#0053a0" stroke="#fff" stroke-width="6"/>`+T_(p[0],p[1]-40,'കാന്റെ',{z:34,st:INK,sw:6});
  return g+SHD(0,700,.85)+HD(T,.05,330,'പക്ഷേ...',100,RED)+HD(T,1.2,470,'ഗ്രൗണ്ടിൽ എല്ലായിടത്തും!',66,Y)+TAG()}
function k12(T,t){const cam={z:lerp(1.12,1,ease(ramp(T,0,1.5))),cx:540,cy:1100};let g=layer(cam,.8,stadium(t,{e:2,pal:'mod'}))+confetti(t,{n:100,seed:3,v:300,pal:['#0053a0','#fff',Y]});
  [[300,0],[540,.5],[780,.2]].forEach(([x,p],i)=>g+=layer(cam,1,player({x,y:1200-Math.abs(Math.sin(t*5+p*3))*40,s:.9,a:PO.joy,...LEI,skin:i===1?SKIN:['#e8b795','','#c98f62'][i],num:'',happy:1,face:i?-1:1})));
  return g+nightG()+flash(T,.05,.35)+SHD(0,700,.8)+HD(T,.1,340,'2016',140,Y)+HD(T,.4,490,'ലെസ്റ്റർ ചാമ്പ്യന്മാർ!',100)+TAG()}
const trophy=(x,y,s)=>G_(x,y,s,`<path d="M-60,-120H60V-60Q60,0 0,10Q-60,0 -60,-60Z" fill="#e0e4ea"/><path d="M-60,-110Q-110,-100 -90,-50Q-80,-30 -55,-40M60,-110Q110,-100 90,-50Q80,-30 55,-40" stroke="#e0e4ea" stroke-width="12" fill="none"/><rect x="-12" y="10" width="24" height="50" fill="#c9ced6"/><rect x="-50" y="60" width="100" height="26" rx="6" fill="#8a6a3a"/><path d="M-40,-110H-20V-30" stroke="#fff" stroke-width="10" opacity=".6"/>`);
function k13(T,t){const cam={z:1.04,cx:540,cy:1100};let g=layer(cam,.8,stadium(t,{e:1.4,pal:'mod'}))+confetti(t,{n:60,seed:8,v:240,pal:['#034694','#fff',Y]});
  g+=layer(cam,1,`<ellipse cx="540" cy="1440" rx="200" ry="26" fill="#000" opacity=".4" filter="url(#b8)"/>`+player({x:540,y:1170,s:1.15,a:PO.joy,...CHE,num:7,happy:1,face:1}));
  const k=ramp(T,2.9,3.3);if(k>0)g+=G_(540,700,back(k)*.85,`<rect x="-400" y="-170" width="800" height="300" rx="26" fill="#0e0a26" opacity=".9"/>`+trophy(-200,40,1)+trophy(200,40,1)+T_(-200,110,'ലെസ്റ്റർ',{z:36,w:700})+T_(200,110,'ചെൽസി',{z:36,w:700}),0,clamp(k*3));
  return g+nightG()+SHD(0,700,.8)+HD(T,.05,330,'2017 · ചെൽസി',90,Y)+HD(T,1.2,470,'വീണ്ടും ചാമ്പ്യൻ!',96)+TAG()}
function k14(T,t){let g=`<rect width="1080" height="1920" fill="#120a2e"/>`+godRays(t,{x:540,y:-60,w:360,ang:0,len:1900,n:5,op:.4,seed:5});const k=pop(T,.2,.5);
  if(k>0)g+=G_(540,900,k,`<rect x="-260" y="-320" width="520" height="560" rx="20" fill="#2a1d0a"/><rect x="-230" y="-290" width="460" height="500" rx="14" fill="url(#goldG)"/><rect x="-230" y="-290" width="460" height="500" rx="14" fill="#e0a21e"/>`+T_(0,-150,'PFA',{z:110,c:INK,f:'Quicksand'})+T_(0,-40,'മികച്ച കളിക്കാരൻ',{z:46,c:INK,w:800})+T_(0,90,'2017',{z:100,c:INK,f:'Quicksand'}));
  return g+dust(t,{seed:6,n:40,col:'#fff2c8',op:.6})+SHD()+HD(T,.05,360,'ആ വർഷത്തെ',80)+TAG()}
function k15(T,t){const cam={z:lerp(1.1,1,ease(ramp(T,0,1.4))),cx:540,cy:1000};let g=layer(cam,.8,stadium(t,{e:2.2,pal:'mod'}))+confetti(t,{n:130,seed:6,v:320,pal:[Y,'#fff','#1d3c8f','#c8102e']});
  [[260,.3],[540,0],[820,.6]].forEach(([x,p],i)=>g+=layer(cam,1,player({x,y:1200-Math.abs(Math.sin(t*5+p*3))*40,s:.95,a:i===1?POX.lift:PO.joy,...FRA,skin:i===1?SKIN:['#c98f62','','#e8b795'][i],num:'',happy:1,face:i===2?-1:1})));
  g+=layer(cam,1,cup(540,720,.8,t)+glow(540,700,260,.5));
  return g+nightG()+flash(T,.05,.4)+SHD(0,700,.8)+HD(T,.1,320,'2018 · റഷ്യ',80,Y)+HD(T,1,460,'ലോക ചാമ്പ്യന്മാർ!',110)+TAG()}
function k16(T,t){const k=ease(ramp(T,.2,1));let g=`<rect width="1080" height="1920" fill="#0a0620"/>`;
  const L=street(t,{lit:.5})+player({x:540,y:1180,s:.66,a:POX.pick,...BOY,face:1})+sack(660,1420,.9,.6);
  const R=stadium(t,{e:2,pal:'mod'})+player({x:540,y:1170,s:1.1,a:POX.lift,...FRA,num:13,happy:1,face:1})+cup(540,720,.85,t);
  g+=`<clipPath id="cl"><rect x="0" y="0" width="${f1(540*k+540*(1-k))}" height="1920"/></clipPath><clipPath id="cr"><rect x="540" y="0" width="540" height="1920"/></clipPath>`;
  g+=`<g clip-path="url(#cl)"><g transform="translate(${f1(-270*k)},0)">${L}${past(t,1)}</g></g><g clip-path="url(#cr)" opacity="${f1(k)}"><g transform="translate(270,0)">${R}</g></g><path d="M540,0V1920" stroke="${Y}" stroke-width="${f1(8*k)}"/>`;
  return g+SHD(0,700,.85)+HD(T,.1,330,'ആ കുട്ടി',100)+HD(T,1.4,470,'ഇന്ന് ലോക ചാമ്പ്യൻ',96,Y)+TAG()}
function k17(T,t){const cam={z:1.05,cx:540,cy:1100};let g=layer(cam,.8,`<g filter="url(#b2)">${stadium(t,{e:1.6,pal:'mod'})}</g>`)+confetti(t,{n:60,seed:2,v:200,pal:[Y,'#fff','#1d3c8f']});
  [[380,0],[560,.4],[720,.2]].forEach(([x,p],i)=>g+=layer(cam,1,player({x,y:1180-Math.abs(Math.sin(t*5+p*3))*36,s:.85,a:PO.joy,...FRA,skin:['#c98f62','#e8b795','#8a5a3a'][i],num:'',happy:1,face:-1})));
  g+=layer(cam,1,cup(560,700,.6,t)+player({x:160,y:1230,s:.9,a:POX.shy,...FRA,num:13,face:1}));
  const k=ramp(T,1.2,1.6);if(k>0)g+=`<path d="M210,${1230-480*.9}Q260,${1230-620*.9} 330,${1230-640*.9}" stroke="#fff" stroke-width="5" fill="none" opacity="${f1(k)}" stroke-dasharray="10 10"/>`+T_(380,1230-650*.9,'...',{z:80,op:k});
  return g+nightG()+SHD(0,700,.8)+HD(T,.1,330,'ട്രോഫി ചോദിക്കാൻ',90)+HD(T,1,470,'പോലും നാണം!',110,Y)+TAG()}
function k18(T,t){const cam={z:lerp(1.12,1,ease(ramp(T,0,2))),cx:540,cy:1100};let g=layer(cam,.8,stadium(t,{e:1.6,pal:'mod'}));
  const run_=T<3.6;g+=layer(cam,1,`<ellipse cx="540" cy="1440" rx="200" ry="26" fill="#000" opacity=".4" filter="url(#b8)"/>`+player({x:run_?lerp(300,560,ease(ramp(T,0,3.4))):560,y:1170,s:1.1,a:run_?run(t,1,2.6):PO.joy,...CHE,num:7,happy:!run_,face:1})+(run_?ball(lerp(300,560,ease(ramp(T,0,3.4)))+90,1395,28,t*500):''));
  if(!run_)g+=confetti(t,{n:100,seed:9,v:300,pal:['#034694','#fff',Y]});
  const k=pop(T,2.6,.5);if(k>0)g+=G_(540,700,k*.9,`<circle r="150" fill="${Y}"/><circle r="128" fill="none" stroke="${INK}" stroke-width="6"/>`+T_(0,-10,'കളിയിലെ',{z:44,c:INK,w:800})+T_(0,50,'താരം',{z:60,c:INK,w:800}));
  return g+nightG()+SHD(0,600,.8)+HD(T,.05,300,'2021 · ചാമ്പ്യൻസ് ലീഗ് ഫൈനൽ',56,Y)+HD(T,4.8,440,'യൂറോപ്പിന്റെ ചാമ്പ്യന്മാർ',76)+TAG()}
function k19(T,t){let g=`<rect width="1080" height="1920" fill="url(#spaceG)"/>`+space(t);const rot=T*12;
  g+=globe(540,960,380,[rot,10],{land:'#3fae5a'});
  const k=ramp(T,4.7,5.6);if(k>0){const q=mul(4);for(let i=0;i<34*k;i++){const an=q()*Math.PI*2,r=q()*320;g+=G_(540+Math.cos(an)*r,960+Math.sin(an)*r*.9,.22,player({x:0,y:0,s:1,a:run(t+i*.3,1,2.6),...CHE,num:'',face:q()<.5?1:-1}))}}
  return g+SHD(0,700,.85)+HD(T,.1,320,'70% വെള്ളം',110,'#7fd0ff')+HD(T,4.4,470,'ബാക്കി... കാന്റെ!',110,Y)+TAG()}
function k20(T,t){const sx=ramp(T,0,3.4);let g=`<linearGradient id="sun" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b1a4a"/><stop offset=".6" stop-color="#e2683c"/><stop offset="1" stop-color="#f6c35a"/></linearGradient><rect width="1080" height="1920" fill="url(#sun)"/><circle cx="540" cy="1100" r="220" fill="#ffe08a" opacity=".9"/><rect y="1180" width="1080" height="800" fill="#1a1020"/>`;
  g+=G_(lerp(-100,700,sx),1180,1,`<g filter="url(#b1)">${player({x:0,y:0,s:.95,a:run(t,1,2.6),kit:'#1a1020',kitD:'#1a1020',shorts:'#1a1020',sock:'#1a1020',skin:'#1a1020',num:'',face:1})}</g>`);
  return g+SHD(0,700,.6)+HD(T,.1,360,'35 വയസ്സ്',120,Y)+HD(T,1.6,510,'ഓട്ടം നിർത്തിയിട്ടില്ല',90)+TAG()}
function k21(T,t){let g=`<rect width="1080" height="1920" fill="#120a2e"/>`+godRays(t,{x:540,y:-60,w:320,ang:0,len:1800,n:4,op:.35,seed:3})+pitchPersp(1300,'#1d6b34','#185c2c');
  g+=player({x:300,y:1100,s:.8,a:PO.stand,...LEI,num:'',face:1})+player({x:540,y:1120,s:.9,a:PO.stand,...CHE,num:7,face:1})+player({x:780,y:1100,s:.8,a:PO.stand,...FRA,num:13,face:-1});
  return g+SHD()+HD(T,.1,360,'നിങ്ങളുടെ പ്രിയപ്പെട്ട',80)+HD(T,.5,490,'കാന്റെ നിമിഷം?',110,Y)+PL(T,2.1,640,'കമന്റ് ചെയ്യൂ',62,560)
    +(T>3.4?G_(540,1240,back(ramp(T,3.4,3.8)),`<rect x="-400" y="-90" width="800" height="190" rx="26" fill="#12182c" opacity=".92"/>${T_(0,0,'SPORTIQ 24',{z:88,c:Y,f:'Quicksand'})}${T_(0,70,'@sportiq_24 ഫോളോ ചെയ്യൂ',{z:46,w:600})}`):'')+TAG()}
const SH=[[0,k0],[3.6,k1],[6.8,k2],[11.5,k3],[19.5,k4],[24.2,k5],[26.5,k6],[28.3,k7],[33.3,k8],[36.7,k9],[43.2,k10],[48.8,k11],[52.6,k12,1],[55.1,k13],[61.2,k14],[64.5,k15,1],[68.3,k16],[71.5,k17],[74.9,k18],[81.9,k19],[87.8,k20],[91.2,k21]];
window.STORY={dur:99.2,voOffset:.3,dissolve:.3,captions:'ml',shots:SH.map(([a,f,cut],i)=>({a,b:SH[i+1]?SH[i+1][0]:99.2,f,cut:!!cut}))};
