// ===== builders for the FIFA story =====
const CA={}; const memo=(k,f)=>CA[k]??(CA[k]=f());
const R2=Math.PI/180, pol=(p,a,l)=>[p[0]+Math.sin(a*R2)*l,p[1]+Math.cos(a*R2)*l]; // angle 0 = straight down
const T_=(x,y,s,o={})=>`<text x="${x}" y="${y}" text-anchor="${o.a||'middle'}" font-family="${o.f?o.f+',':''}'Baloo Chettan 2',Quicksand,sans-serif" font-weight="${o.w||700}" font-size="${o.z||80}" fill="${o.c||'#fff'}" ${o.st?`stroke="${o.st}" stroke-width="${o.sw||10}" paint-order="stroke" stroke-linejoin="round"`:''} opacity="${o.op??1}" ${o.ls?`letter-spacing="${o.ls}"`:''}>${s}</text>`;
const G_=(x,y,s,g,r=0,op=1)=>`<g transform="translate(${f1(x)},${f1(y)}) rotate(${f1(r)}) scale(${(+s).toFixed(3)})" opacity="${(+op).toFixed(2)}">${g}</g>`;
// ---------- ball ----------
function ball(x,y,r,rot=0,era='new',sh=1){
  const c=uid('b'),g0=uid('bg'); let p='';
  if(era==='old'){ p=`<circle r="100" fill="#a8642e"/>`; for(let i=-2;i<3;i++) p+=`<path d="M-110,${i*44-22} Q0,${i*44-22+i*14} 110,${i*44-22}" stroke="#5f3213" stroke-width="5" fill="none"/>`;
    p+=`<path d="M-34,-70 Q-28,0 -34,70 M34,-70 Q28,0 34,70" stroke="#5f3213" stroke-width="5" fill="none"/><path d="M-22,-4H22M-18,-14V8M-6,-14V8M6,-14V8M18,-14V8" stroke="#ecd9ae" stroke-width="5" stroke-linecap="round"/>`;
  } else { const pent=(a,d,s,sq)=>{const cx=Math.cos(a)*d,cy=Math.sin(a)*d;let q='';for(let i=0;i<5;i++){const b=a+i*Math.PI*2/5;const u=Math.cos(b-a)*s*sq,v=Math.sin(b-a)*s;q+=(i?'L':'M')+f1(cx+u*Math.cos(a)-v*Math.sin(a))+','+f1(cy+u*Math.sin(a)+v*Math.cos(a))}return q+'Z'};
    const acc=era==='gold'?'#c98a12':'#17233f'; p=`<circle r="100" fill="${era==='gold'?'#ffe9a8':'#f7f8fb'}"/><path d="${pent(0,0,34,1)}" fill="${acc}"/>`;
    for(let i=0;i<5;i++){const a=i*Math.PI*2/5; p+=`<path d="M${f1(Math.cos(a)*34)},${f1(Math.sin(a)*34)}L${f1(Math.cos(a)*62)},${f1(Math.sin(a)*62)}" stroke="#8b93a5" stroke-width="3.5"/><path d="${pent(a+Math.PI/5,86,30,.5)}" fill="${acc}"/>`;
      const b=a+Math.PI*2/5; p+=`<path d="M${f1(Math.cos(a)*62)},${f1(Math.sin(a)*62)}L${f1(Math.cos(a+.45)*74)},${f1(Math.sin(a+.45)*74)}M${f1(Math.cos(b)*62)},${f1(Math.sin(b)*62)}L${f1(Math.cos(b-.45)*74)},${f1(Math.sin(b-.45)*74)}M${f1(Math.cos(a)*62)},${f1(Math.sin(a)*62)}L${f1(Math.cos(a)*100)},${f1(Math.sin(a)*100)}" stroke="#8b93a5" stroke-width="3.5" fill="none"/>`}}
  return `<g transform="translate(${f1(x)},${f1(y)}) scale(${(r/100).toFixed(3)})"><clipPath id="${c}"><circle r="100"/></clipPath><radialGradient id="${g0}" cx=".36" cy=".3" r=".78"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset=".4" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#05070f" stop-opacity=".62"/></radialGradient><g clip-path="url(#${c})"><g transform="rotate(${f1(rot)})">${p}</g></g><circle r="100" fill="url(#${g0})" opacity="${sh}"/></g>`;
}
// ---------- flags ----------
const st=(v,c)=>{const n=c.length;return c.map((k,i)=>v?`<rect x="${i*300/n}" y="0" width="${300/n+1}" height="200" fill="${k}"/>`:`<rect x="0" y="${i*200/n}" width="300" height="${200/n+1}" fill="${k}"/>`).join('')};
const cr=(b,c,x=100,w=40,i)=>`<rect width="300" height="200" fill="${b}"/><path d="M${x} 0V200M0 100H300" stroke="${c}" stroke-width="${w}"/>`+(i?`<path d="M${x} 0V200M0 100H300" stroke="${i}" stroke-width="${w/2}"/>`:'');
const FL={FR:st(1,['#1f3f94','#fff','#e0303c']),BE:st(1,['#15130f','#f6d22d','#dc2f3c']),DK:cr('#c8102e','#fff',105,30),NL:st(0,['#ae1c28','#fff','#21468b']),
 ES:`<rect width="300" height="200" fill="#c60b1e"/><rect y="50" width="300" height="100" fill="#ffc400"/>`,SE:cr('#0d5ba4','#fecc02',105,38),
 CH:`<rect width="300" height="200" fill="#d8232a"/><path d="M150 45V155M95 100H205" stroke="#fff" stroke-width="36"/>`,
 UY:st(0,['#fff','#2a5bb0','#fff','#2a5bb0','#fff','#2a5bb0','#fff','#2a5bb0','#fff'])+`<rect width="112" height="112" fill="#fff"/><circle cx="56" cy="56" r="28" fill="#f7c52b"/>`,
 AR:st(0,['#74acdf','#fff','#74acdf'])+`<circle cx="150" cy="100" r="22" fill="#f2b233"/>`,BR:`<rect width="300" height="200" fill="#169b45"/><path d="M150 22L276 100L150 178L24 100Z" fill="#ffdd1f"/><circle cx="150" cy="100" r="42" fill="#1d3a8a"/>`,
 IN:st(0,['#ff9a33','#fff','#138a2c'])+`<circle cx="150" cy="100" r="26" fill="none" stroke="#1a2f86" stroke-width="5"/>`,JP:`<rect width="300" height="200" fill="#fff"/><circle cx="150" cy="100" r="56" fill="#c8102e"/>`,
 IT:st(1,['#129246','#fff','#ce2b37']),DE:st(0,['#17140f','#dd1c24','#ffce0c']),NG:st(1,['#118a4e','#fff','#118a4e']),PE:st(1,['#d91023','#fff','#d91023']),RO:st(1,['#1b3c8c','#fcd116','#ce1126']),
 CL:st(0,['#fff','#d52b1e'])+`<rect width="100" height="100" fill="#1b3f9b"/>`,BO:st(0,['#d52b1e','#f9e300','#12803b']),PY:st(0,['#d52b1e','#fff','#1b3f9b']),MX:st(1,['#0d6847','#fff','#ce1126']),
 YU:st(0,['#1b3c8c','#fff','#c8102e']),US:st(0,['#b4232f','#fff','#b4232f','#fff','#b4232f','#fff','#b4232f'])+`<rect width="130" height="114" fill="#2b3a6b"/>`,GH:st(0,['#ce1126','#fcd116','#0d6b3f']),KR:`<rect width="300" height="200" fill="#fff"/><path d="M104 100a46 46 0 0 1 92 0Z" fill="#cd2e3a"/><path d="M104 100a46 46 0 0 0 92 0Z" fill="#1b4a9c"/>`};
function flag(c,x,y,w,t,o={}){ // waving cloth made of vertical slices
  const n=o.n||8,k=w/300,id=uid('fl');let g=`<clipPath id="${id}"><rect width="${f1(300/n+1.5)}" height="200"/></clipPath>`;
  for(let i=0;i<n;i++){const X=i*300/n,a=(i/n)*(o.amp??12),dy=Math.sin(t*5+i*.8+x*.01)*a,s=Math.cos(t*5+i*.8+x*.01);
    g+=`<g transform="translate(${f1(X)},${f1(dy)})"><g clip-path="url(#${id})"><g transform="translate(${f1(-X)},0)">${FL[c]}</g><rect width="60" height="200" fill="${s>0?'#fff':'#000'}" opacity="${f1(Math.abs(s)*.16*(i/n+.3)*100)/100}"/></g></g>`}
  const pole=o.pole?`<rect x="-14" y="-16" width="13" height="${o.pole}" rx="6" fill="#d8c08a"/><circle cx="-8" cy="-22" r="13" fill="#f0cf6a"/>`:'';
  return `<g transform="translate(${f1(x)},${f1(y)}) rotate(${o.rot||0}) scale(${k.toFixed(3)})">${pole}${g}</g>`;
}
// ---------- crowd ----------
const PAL={fcb:['#a50044','#004d98','#ffd21f','#f4f6fb','#7a1f5a','#2d6fd2','#c2185b'],psg:['#0b1e4a','#e30613','#f4f6fb','#2d3f7a','#8fa3d6','#1a2c66'],mu:['#da291c','#f4f6fb','#1b1b1b','#ffd21f','#a01818'],mod:['#ffd21f','#f4f6fb','#e03a3e','#2d6fd2','#25a35a','#f08a24','#7fd0ff'],old:['#3a2c22','#5a4634','#2b2622','#6d5a45','#4a3b30','#7b6a55'],uy:['#8fc1e8','#f2ead8','#5a4634','#3a2c22','#2f6fb5','#c9b48e']};
const SK=['#f0c7a0','#c98f62','#8a5635','#e0a878','#5f3a24'];
function crowdRow(seed,n,r,pal,hat,arms){const q=mul(seed);let g='';
  for(let i=0;i<n;i++){const x=(i+.5+(q()-.5)*.5)*1400/n-160,c=PAL[pal][Math.floor(q()*PAL[pal].length)],s=SK[Math.floor(q()*SK.length)],dy=(q()-.5)*r*.5;
    g+=`<g transform="translate(${f1(x)},${f1(dy)})"><path d="M${f1(-r*1.25)},${f1(r*3)}Q${f1(-r*1.3)},${f1(r*.8)} 0,${f1(r*.75)}Q${f1(r*1.3)},${f1(r*.8)} ${f1(r*1.25)},${f1(r*3)}Z" fill="${c}"/>`;
    if(arms&&q()<arms) g+=`<path d="M${f1(-r)},${f1(r*1.3)}L${f1(-r*1.6)},${f1(-r*1.5)}M${f1(r)},${f1(r*1.3)}L${f1(r*1.5)},${f1(-r*1.6)}" stroke="${s}" stroke-width="${f1(r*.5)}" stroke-linecap="round"/>`;
    g+=`<circle r="${f1(r*.82)}" fill="${s}"/>`;
    g+=hat?`<path d="M${f1(-r*1.25)},${f1(-r*.3)}H${f1(r*1.25)}" stroke="${c}" stroke-width="${f1(r*.3)}"/><rect x="${f1(-r*.75)}" y="${f1(-r*1.15)}" width="${f1(r*1.5)}" height="${f1(r*.9)}" rx="${f1(r*.3)}" fill="${c}"/>`:`<path d="M${f1(-r*.84)},${f1(-r*.05)}A${f1(r*.84)},${f1(r*.84)} 0 0 1 ${f1(r*.84)},${f1(-r*.05)}Q0,${f1(-r*.6)} ${f1(-r*.84)},${f1(-r*.05)}Z" fill="#1d1512"/>`;
    g+='</g>'}
  return g}
function crowd(t,{y0=520,y1=980,rows=10,r0=8,r1=19,pal='mod',hat=0,e=.5,seed=3,arms=.3}={}){let g='';
  for(let i=0;i<rows;i++){const k=i/(rows-1),y=lerp(y0,y1,k),r=lerp(r0,r1,k);
    for(let p=0;p<2;p++){const id=`cr${seed}_${i}_${p}_${pal}_${rows}_${r0}_${r1}_${arms}`;
      const s=memo(id,()=>crowdRow(seed*97+i*7+p*31,Math.round(620/r),r,pal,hat,arms));
      g+=`<g transform="translate(${p*9},${f1(y-Math.abs(Math.sin(t*(5.2+p*.9)+i*1.3+p*1.7))*r*1.5*e)})" ${k<.5?'opacity=".82"':''}>${s}</g>`}}
  return g}
// ---------- stadium seen from the pitch ----------
function pitchPersp(y,c1='#2b9a47',c2='#238a3d',n=9){let g=`<rect x="-400" y="${y}" width="1880" height="${2100-y}" fill="${c2}"/>`;
  for(let i=0;i<n;i+=2){const a=Math.pow(i/n,2.1),b=Math.pow((i+1)/n,2.1);g+=`<rect x="-400" y="${f1(y+a*(1960-y))}" width="1880" height="${f1((b-a)*(1960-y))}" fill="${c1}"/>`}return g}
function goal(x,y,s,o={}){let n='';for(let i=0;i<=14;i++)n+=`M${-210+i*30},-168L${f1(-190+i*27.2)},-20`;for(let i=0;i<=7;i++)n+=`M-210,${-168+i*23}H210`;
  return G_(x,y,s,`<path d="${n}" stroke="#fff" stroke-opacity=".5" stroke-width="2" fill="none"/><path d="M-212,4V-170H212V4" stroke="${o.c||'#fff'}" stroke-width="${o.w||10}" fill="none" stroke-linejoin="round"/>`)}
function stadium(t,{era='new',e=.5,goalOn=1,tilt=0,pal='mod'}={}){
  const old=era==='old'; let g='';
  if(old){ g+=`<rect x="-400" y="-300" width="1880" height="1400" fill="url(#skyOld)"/>`; for(const [x,y,s] of [[180,190,1],[760,120,1.3],[1000,330,.8],[430,330,.7]]) g+=`<ellipse cx="${f1(x+t*6)}" cy="${y}" rx="${150*s}" ry="${36*s}" fill="#fff" opacity=".6" filter="url(#b14)"/>`;
    g+=`<path d="M470,560V150L500,60H580L610,150V560Z" fill="#e9dcc0"/><path d="M540,60V-40" stroke="#b9a57e" stroke-width="10"/><path d="M470,230H610M470,330H610M470,430H610" stroke="#b9a57e" stroke-width="9"/><path d="M550,60V560H610V150L580,60Z" fill="#000" opacity=".1"/>`+flag('UY',544,-40,150,t,{amp:16});
    for(let i=0;i<9;i++) if(i!=4) g+=flag(['FR','BE','BR','AR','','PE','US','CL','MX'][i],-10+i*128,400+Math.abs(i-4)*8,74,t+i,{pole:560,n:5});
  } else { g+=`<rect x="-400" y="-300" width="1880" height="1400" fill="url(#skyNight)"/>`; const r=memo('stars',()=>{const q=mul(4);let s='';for(let i=0;i<70;i++)s+=`<circle cx="${f1(q()*1500-200)}" cy="${f1(q()*380-40)}" r="${f1(.8+q()*1.8)}" fill="#fff" opacity="${f1(.3+q()*.6)}"/>`;return s}); g+=r;
    g+=`<path d="M-400,520Q540,300 1480,520V450Q540,220 -400,450Z" fill="#26375f"/><path d="M-400,450Q540,220 1480,450" stroke="#7fa4ff" stroke-width="5" fill="none"/>`; for(let i=0;i<9;i++){const x=-60+i*150;g+=`<path d="M${x},${f1(360+Math.pow((x-540)/540,2)*62)}V500" stroke="#3b5287" stroke-width="7"/>`}}
  g+=`<path d="M-400,470Q540,410 1480,470V1040H-400Z" fill="${old?'#8a755a':'#15203f'}"/>`;
  g+=crowd(t,{y0:500,y1:960,rows:11,r0:9,r1:20,pal:old?'uy':pal,hat:old,e,seed:old?8:3,arms:old?.25:.35});
  if(!old) for(const x of [70,1010]){ g+=`<path d="M${x},470V120" stroke="#3b5287" stroke-width="16"/>`; for(let i=0;i<3;i++)for(let j=0;j<4;j++)g+=`<circle cx="${x-60+j*40}" cy="${60+i*36}" r="15" fill="#fff"/>`; g+=`<circle cx="${x}" cy="96" r="330" fill="url(#lampG)" opacity=".75"/>`}
  g+=`<rect x="-400" y="1000" width="1880" height="54" fill="${old?'#d8c79f':'#0f1a36'}"/>`; if(!old) for(let i=0;i<8;i++) g+=`<rect x="${-380+((i*240+t*60)%1920)}" y="1006" width="226" height="42" fill="${['#ffd21f','#1c469e','#e03a3e','#25a35a'][i%4]}" opacity=".85"/>`;
  g+=pitchPersp(1050,old?'#7fae4c':'#2fa34c',old?'#6f9f42':'#248c3f');
  g+=`<path d="M-400,1062H1480M120,1062L-60,1250H1140L960,1062M330,1062L280,1120H800L750,1062" stroke="#fff" stroke-width="7" fill="none" opacity="${old?.75:.9}"/>`;
  if(goalOn) g+=goal(540,1064,1,{c:old?'#f3ead4':'#fff'});
  return g}
// ---------- player (jointed, faceless at distance; face for close) ----------
// a: {lean, aL:[u,l], aR:[u,l], lL:[u,l], lR:[u,l]} angles in deg, 0 = down, + = screen right
function seg(A,B,w1,w2,c){const d=[B[0]-A[0],B[1]-A[1]],l=Math.hypot(...d)||1,n=[-d[1]/l,d[0]/l];
  const p=(Q,w,k)=>f1(Q[0]+n[0]*w/2*k)+','+f1(Q[1]+n[1]*w/2*k);return `<path d="M${p(A,w1,1)}L${p(B,w2,1)}L${p(B,w2,-1)}L${p(A,w1,-1)}Z" fill="${c}"/><circle cx="${f1(A[0])}" cy="${f1(A[1])}" r="${f1(w1/2)}" fill="${c}"/><circle cx="${f1(B[0])}" cy="${f1(B[1])}" r="${f1(w2/2)}" fill="${c}"/>`}
function player(o){const a=o.a,kit=o.kit||'#ffd21f',kd=o.kitD||'#d9a800',sh=o.shorts||'#1c469e',sk=o.skin||'#c98f62',so=o.sock||kit,sc=o.sleeve??.55;
  const hip=[0,0],neck=pol(hip,180+(a.lean||0)*-1,178),per=[Math.cos((a.lean||0)*R2),Math.sin((a.lean||0)*R2)];
  const SL=[neck[0]-per[0]*52,neck[1]-per[1]*52+22],SR=[neck[0]+per[0]*52,neck[1]+per[1]*52+22],HL=[-26,6],HR=[26,6];
  const arm=(S,q)=>{const E=pol(S,q[0],82),W=pol(E,q[1],78);return seg(S,E,32,26,sk)+seg(E,W,26,20,sk)+`<circle cx="${f1(W[0])}" cy="${f1(W[1])}" r="14" fill="${sk}"/>`+seg(S,[lerp(S[0],E[0],sc),lerp(S[1],E[1],sc)],42,42,kit)+(sc>.9?seg(E,[lerp(E[0],W[0],.85),lerp(E[1],W[1],.85)],38,30,kit):'')};
  const leg=(H,q)=>{const K=pol(H,q[0],118),F=pol(K,q[1],118),toe=[F[0]+(o.face||1)*34,F[1]+12];return seg(H,K,50,38,sk)+seg(K,F,36,26,so)+`<path d="M${f1(F[0]-(o.face||1)*14)},${f1(F[1]+16)}L${f1(F[0]-(o.face||1)*12)},${f1(F[1]-10)}L${f1(F[0]+(o.face||1)*12)},${f1(F[1]-10)}L${f1(toe[0])},${f1(toe[1]-4)}L${f1(toe[0])},${f1(toe[1]+6)}Z" fill="${o.boot||'#16161c'}" stroke="${o.boot||'#16161c'}" stroke-width="8" stroke-linejoin="round"/>`+seg(H,[lerp(H[0],K[0],o.long||.62),lerp(H[1],K[1],o.long||.62)],60,64,sh)};
  let g=''; const back=(o.face||1)>0;
  g+=arm(back?SL:SR,back?a.aL:a.aR)+leg(back?HL:HR,back?a.lL:a.lR)+leg(back?HR:HL,back?a.lR:a.lL);
  const W=[-per[0]*40,-per[1]*40+4],X=[per[0]*40,per[1]*40+4],tp=`M${f1(SL[0]-12)},${f1(SL[1]-8)}Q${f1(neck[0])},${f1(neck[1]-8)} ${f1(SR[0]+12)},${f1(SR[1]-8)}L${f1(X[0]+4)},${f1(X[1]+10)}L${f1(W[0]-4)},${f1(W[1]+10)}Z`;
  g+=`<path d="${tp}" fill="${kit}" stroke="${kit}" stroke-width="10" stroke-linejoin="round"/>`;
  if(o.stripe){const c=uid('p');g+=`<clipPath id="${c}"><path d="${tp}"/></clipPath><g clip-path="url(#${c})">`;for(let i=-2;i<3;i+=1)g+=`<path d="M${f1(lerp(SL[0],SR[0],(i+2.5)/5))},${f1(SL[1]-30)}L${f1(lerp(W[0],X[0],(i+2.5)/5))},40" stroke="${o.stripe}" stroke-width="12"/>`;g+='</g>'}
  g+=`<path d="M${f1(SR[0]+8)},${f1(SR[1])}L${f1(X[0])},${f1(X[1]+8)}L${f1(X[0]-26)},${f1(X[1]+10)}L${f1(SR[0]-28)},${f1(SR[1])}Z" fill="#000" opacity=".13"/>`;
  if(o.num) g+=`<text x="${f1(neck[0]*.5)}" y="${f1(neck[1]*.42)}" text-anchor="middle" font-family="Quicksand" font-weight="700" font-size="76" fill="${o.numc||sh}">${o.num}</text>`;
  const N=pol(neck,180-(a.lean||0),24),Hc=pol(neck,180-(a.lean||0)-(a.head||0),58); g+=seg(neck,N,30,28,sk);
  const fx=(o.face||1);
  g+=`<g transform="translate(${f1(Hc[0])},${f1(Hc[1])}) rotate(${f1((a.lean||0)*.6+(a.head||0))})"><ellipse rx="35" ry="41" fill="${sk}"/><path d="M${-36*fx},10C${-46*fx},-40 ${-10*fx},-56 ${14*fx},-48C${34*fx},-44 ${38*fx},-22 ${34*fx},-12C${20*fx},-24 ${0},-26 ${-14*fx},-20C${-20*fx},-6 ${-24*fx},4 ${-28*fx},18Z" fill="${o.hair||'#1c1410'}"/>${o.pony?`<path d="M${-32*fx},-26Q${-84*fx},-30 ${f1(-92*fx)},${f1(30+Math.sin(o.pony*9)*12)}Q${-64*fx},10 ${-34*fx},4Z" fill="${o.hair||'#1c1410'}"/>`:''}<circle cx="${14*fx}" cy="-3" r="4.4" fill="#1a1210"/><path d="M${6*fx},-13h${18*fx}" stroke="#1a1210" stroke-width="4" stroke-linecap="round"/><path d="M${33*fx},2q${8*fx},8 ${0},11" fill="${sk}"/>${o.happy?`<path d="M${6*fx},14Q${18*fx},32 ${28*fx},12Z" fill="#fff" stroke="#7a2d24" stroke-width="3"/>`:`<path d="M${12*fx},20h${14*fx}" stroke="#7a3a2c" stroke-width="3.5" stroke-linecap="round"/>`}${o.cap?`<path d="M-38,-14Q-34,-54 4,-52Q38,-50 38,-14Z" fill="${o.cap}"/><path d="M${10*fx},-18L${56*fx},-12L${38*fx},-6Z" fill="${o.cap}"/>`:''}</g>`;
  g+=arm(back?SR:SL,back?a.aR:a.aL);
  return G_(o.x,o.y,o.s||1,g,o.rot||0)}
const mixA=(A,B,k)=>{const m=(x,y)=>Array.isArray(x)?x.map((q,i)=>lerp(q,y[i],k)):lerp(x||0,y||0,k);const r={};for(const q of ['lean','head','aL','aR','lL','lR'])r[q]=m(A[q]??0,B[q]??0);return r};
const PO={wind:{lean:-14,aL:[60,95],aR:[-70,-40],lL:[6,-4],lR:[-58,-112]},hit:{lean:-10,aL:[-70,-50],aR:[60,90],lL:[-12,-16],lR:[34,30]},thru:{lean:-16,aL:[-95,-80],aR:[70,110],lL:[-16,-22],lR:[84,76]},
 stand:{lean:0,aL:[-14,-6],aR:[14,6],lL:[-5,-3],lR:[5,3]},joy:{lean:0,aL:[-155,-172],aR:[155,172],lL:[-14,-34],lR:[14,-20]},cup:{lean:0,aL:[-158,-186],aR:[158,186],lL:[-8,-4],lR:[8,4]}};
function run(t,f=1,v=2.2){const p=t*v*Math.PI*2,s=Math.sin(p),c=Math.cos(p);return {lean:10*f,head:-6*f,aL:[f*(-48*s),f*(-48*s+72)],aR:[f*(48*s),f*(48*s+72)],lL:[f*(44*s+10),f*(44*s-30-34*Math.max(0,c))],lR:[f*(-44*s+10),f*(-44*s-30-34*Math.max(0,-c))]}}
// ---------- gentleman in suit, hat optional; origin = head centre ----------
const pale=(s,m)=>s.replaceAll('url(#skinA)',`url(#skin${m})`).replaceAll('#7e4f33',m==='F'?'#b97a58':'#c98f6c').replaceAll('#4d2a1c','#8a4f38');
function gent(o){const c=o.suit||'#2e2a2b',cd=o.suitD||'#1c191a',ve=o.vest||'#4a4038',tie=o.tie||'#7a1f26',m=o.sk||'E',hand=m==='F'?'#d9a07c':'#e8b795';
  const id=uid('gs'); const D=`M-62,122C-110,138 -150,148 -172,168C-190,188 -192,220 -190,262L-178,640Q0,664 178,640L190,262C192,220 190,188 172,168C150,148 110,138 62,122Z`; let g='';
  g+=`<clipPath id="${id}"><path d="${D}"/></clipPath><path d="M-34,56V150H34V56Z" fill="${hand}"/><ellipse cy="98" rx="36" ry="16" fill="#000" opacity=".2"/><path d="${D}" fill="${c}"/>`;
  g+=`<g clip-path="url(#${id})"><path d="M-64,110L0,470L64,110Z" fill="#f4efe4"/><path d="M-78,250L0,440L78,250L96,660H-96Z" fill="${ve}"/><path d="M0,440V660" stroke="#000" stroke-opacity=".3" stroke-width="4"/>${[480,540,600].map(y=>`<circle cx="9" cy="${y}" r="6" fill="#d9b65a"/>`).join('')}
   <path d="M-18,146L0,166L18,146L26,170L10,190L24,330L0,372L-24,330L-10,190L-26,170Z" fill="${tie}"/><path d="M-64,110L-150,300L-74,330L-14,480L-40,660H-200V100Z M64,110L150,300L74,330L14,480L40,660H200V100Z" fill="${c}"/><path d="M-64,112L-132,262L-96,282L-20,470M64,112L132,262L96,282L20,470" fill="none" stroke="${cd}" stroke-width="7"/><path d="M-64,112L-132,262L-96,282L-20,470Z M64,112L132,262L96,282L20,470Z" fill="#fff" opacity=".05"/><path d="M96,300l34,-8 4,26 -36,4Z" fill="#f4efe4"/><rect x="-200" y="100" width="400" height="570" fill="url(#shadeX)"/></g>`;
  g+=`<path d="M-58,118L-34,166L0,148L34,166L58,118L40,104L0,140L-40,104Z" fill="#fbf7ee" stroke="#d8d0bf" stroke-width="3"/>`;
  if(o.hands) for(const sd of ['L','R']) if(o.hands[sd]){const sg=sd==='L'?-1:1,S=[sg*158,206],Wr=o.hands[sd],E=elbowFor(S,Wr,200,190,sg);g+=seg(S,E,78,66,c)+seg(E,Wr,64,50,c)+seg([lerp(E[0],Wr[0],.97),lerp(E[1],Wr[1],.97)],Wr,48,46,'#f4efe4')+handHang(Wr,(o.handAng&&o.handAng[sd])??90,hand,1.1).replaceAll('#5f3824','#9a6246')}
  else g+=''; 
  let h=pale(head(Object.assign({},o,{glasses:0})),m); if(o.hairc) h=h.replaceAll('url(#hairG)',o.hairc);
  if(o.must) h+=`<g transform="rotate(${o.headTilt||0})"><path d="M-46,${54} Q-30,38 0,47 Q30,38 46,54 Q50,44 60,44 Q52,66 26,64 Q10,62 0,56 Q-10,62 -26,64 Q-52,66 -60,44 Q-50,44 -46,54Z" fill="${o.must}"/></g>`;
  if(o.beardc) h+=`<g transform="rotate(${o.headTilt||0})"><path d="M-76,0C-74,66 -42,132 0,136C42,132 74,66 76,0C66,46 46,60 30,54C12,46 -12,46 -30,54C-46,60 -66,46 -76,0Z" fill="${o.beardc}"/><path d="M-20,66Q0,${72+(o.smile||0)*14} 20,66" stroke="#7a3a2c" stroke-width="4" fill="none"/></g>`;
  if(o.pince) h+=`<g transform="rotate(${o.headTilt||0})"><circle cx="-32" cy="-4" r="25" fill="#dff" fill-opacity=".12" stroke="#c9a24a" stroke-width="4.5"/><circle cx="32" cy="-4" r="25" fill="#dff" fill-opacity=".12" stroke="#c9a24a" stroke-width="4.5"/><path d="M-8,-8Q0,-16 8,-8" stroke="#c9a24a" stroke-width="4.5" fill="none"/></g>`;
  if(o.hat) h+=`<g transform="rotate(${o.headTilt||0})">`+(o.hat==='top'?`<path d="M-76,-70L-84,-250Q0,-268 84,-250L76,-70Z" fill="#1b1818"/><path d="M-78,-104Q0,-84 78,-104L76,-70Q0,-50 -76,-70Z" fill="#5a1f26"/><path d="M-126,-74Q0,-30 126,-74Q60,-46 0,-46Q-60,-46 -126,-74Z" fill="#1b1818" stroke="#1b1818" stroke-width="12" stroke-linejoin="round"/><path d="M-62,-240L-56,-110" stroke="#fff" stroke-opacity=".12" stroke-width="16"/>`:`<path d="M-84,-66C-88,-176 -40,-186 0,-186C40,-186 88,-176 84,-66Z" fill="${o.hatc||'#26211f'}"/><path d="M-86,-92Q0,-70 86,-92V-64Q0,-42 -86,-64Z" fill="#0f0d0d"/><path d="M-122,-70Q0,-28 122,-70Q60,-40 0,-40Q-60,-40 -122,-70Z" fill="${o.hatc||'#26211f'}" stroke="${o.hatc||'#26211f'}" stroke-width="12" stroke-linejoin="round"/><path d="M-56,-150Q-30,-172 10,-172" stroke="#fff" stroke-opacity=".14" stroke-width="12" fill="none" stroke-linecap="round"/>`)+'</g>';
  return G_(o.x,o.y,o.s||1,g+h)}
// ---------- globe ----------
const CITY={FR:[2,48],BE:[4.5,50.7],DK:[11,56],NL:[5.2,52.4],ES:[-3.7,40.4],SE:[16,60],CH:[8,46.8]};
function prj(lon,lat,c,r){const a=(lon-c[0])*R2,b=lat*R2,p=c[1]*R2,cb=Math.cos(b),z=Math.sin(p)*Math.sin(b)+Math.cos(p)*cb*Math.cos(a);return [cb*Math.sin(a)*r,-(Math.cos(p)*Math.sin(b)-Math.sin(p)*cb*Math.cos(a))*r,z]}
function globe(x,y,r,c,o={}){const id=uid('gl');let d='';
  for(const ring of LAND){let s='',vis=0,pv=null;for(const [lo,la] of ring){let [X,Y,z]=prj(lo,la,c,r);if(z<0){const k=r/(Math.hypot(X,Y)||1);X*=k;Y*=k}else vis++;s+=(s?'L':'M')+f1(X)+','+f1(Y)}if(vis) d+=s+'Z'}
  let g=`<radialGradient id="${id}" cx=".36" cy=".3" r=".85"><stop offset="0" stop-color="${o.s0||'#2f7fd0'}"/><stop offset=".6" stop-color="${o.s1||'#14458f'}"/><stop offset="1" stop-color="${o.s2||'#081a44'}"/></radialGradient><circle r="${r*1.16}" fill="url(#halo)" opacity="${o.halo??.8}"/><circle r="${r}" fill="url(#${id})"/>`;
  let gr='';for(let lo=0;lo<360;lo+=30){let s='',on=0;for(let la=-80;la<=80;la+=10){const q=prj(lo,la,c,r);if(q[2]>0){s+=(on?'L':'M')+f1(q[0])+','+f1(q[1]);on=1}else on=0}gr+=s}for(let la=-60;la<=60;la+=30){let s='',on=0;for(let lo=0;lo<=360;lo+=10){const q=prj(lo,la,c,r);if(q[2]>0){s+=(on?'L':'M')+f1(q[0])+','+f1(q[1]);on=1}else on=0}gr+=s}
  g+=`<path d="${gr}" stroke="#fff" stroke-opacity=".1" stroke-width="2" fill="none"/><path d="${d}" fill="${o.land||'#3fae5a'}" stroke="${o.coast||'#bff0c8'}" stroke-opacity=".5" stroke-width="2"/>`;
  if(o.arcs) for(const [A,B,k] of o.arcs){if(k<=0)continue;let s='';for(let i=0;i<=20*Math.min(1,k);i++){const u=i/20,lo=lerp(A[0],B[0],u),la=lerp(A[1],B[1],u),q=prj(lo,la,c,r*(1+Math.sin(u*Math.PI)*.16));if(q[2]>-.1)s+=(s?'L':'M')+f1(q[0])+','+f1(q[1])}g+=`<path d="${s}" stroke="#ffd866" stroke-width="5" fill="none" opacity=".85"/>`}
  if(o.pts) for(const [lo,la,k,R] of o.pts){if(k<=0)continue;const q=prj(lo,la,c,r);if(q[2]>.05)g+=`<circle cx="${f1(q[0])}" cy="${f1(q[1])}" r="${f1((R||9)*3.2*k)}" fill="url(#ptG)"/><circle cx="${f1(q[0])}" cy="${f1(q[1])}" r="${f1((R||9)*k)}" fill="#fff3c0"/>`}
  g+=`<circle r="${r}" fill="url(#sphSh)"/>`; return `<g transform="translate(${f1(x)},${f1(y)})">${g}</g>`}
const WP=memo('wp',()=>{const q=mul(12),a=[];const inR=(p,r)=>{let c=false;for(let i=0,j=r.length-1;i<r.length;j=i++){if((r[i][1]>p[1])!==(r[j][1]>p[1])&&p[0]<(r[j][0]-r[i][0])*(p[1]-r[i][1])/(r[j][1]-r[i][1])+r[i][0])c=!c}return c};
  while(a.length<204){const p=[q()*360-180,q()*125-50];if(LAND.some(r=>inR(p,r)))a.push(p)}return a});
function space(t,n=110){return memo('sp'+n,()=>{const q=mul(9);let s=`<rect x="-400" y="-400" width="1900" height="2800" fill="url(#spaceG)"/>`;for(let i=0;i<n;i++)s+=`<circle cx="${f1(q()*1500-200)}" cy="${f1(q()*2200-140)}" r="${f1(.8+q()*2.4)}" fill="#fff" opacity="${f1(.25+q()*.7)}"/>`;return s})}
// ---------- Paris ----------
function eiffel(x,y,s,c,lit=0){return G_(x,y,s,`<path d="M-150,0C-100,-120 -58,-260 -34,-420L-12,-720H12L34,-420C58,-260 100,-120 150,0H96C70,-90 30,-120 0,-120C-30,-120 -70,-90 -96,0Z" fill="${c}"/><path d="M-84,-168H84M-50,-330H50M-22,-560H22" stroke="${c}" stroke-width="20"/><path d="M0,-720V-800" stroke="${c}" stroke-width="7"/><path d="M-92,-60L-50,-170L-30,-330M92,-60L50,-170L30,-330M-70,-170L20,-330M70,-170L-20,-330M-28,-340L12,-560M28,-340L-12,-560" stroke="${lit?'#ffd98a':'#fff'}" stroke-opacity="${lit?.7:.14}" stroke-width="5" fill="none"/>`)}
function house(x,y,w,h_,c,seed,lit){const q=mul(seed);let g=`<rect x="${x}" y="${y-h_}" width="${w}" height="${h_}" fill="${c}"/><path d="M${x-8},${y-h_}L${x+14},${y-h_-84}H${x+w-14}L${x+w+8},${y-h_}Z" fill="#59626e"/><rect x="${x-8}" y="${y-h_-8}" width="${w+16}" height="16" fill="#000" opacity=".2"/>`;
  const n=Math.max(2,Math.round(w/70)),m=Math.floor((h_-90)/104);for(let i=0;i<n;i++){const X=x+(i+.5)*w/n;const on0=q()<lit;g+=`<rect x="${f1(X-15)}" y="${f1(y-h_-66)}" width="30" height="42" rx="4" fill="${on0?'#ffd98a':'#39414d'}"/>`;for(let j=0;j<m;j++){const on=q()<lit,Y=y-h_+30+j*104;g+=`<rect x="${f1(X-17)}" y="${Y}" width="34" height="60" rx="3" fill="${on?'#ffd27a':'#4b4a52'}"/><path d="M${f1(X)},${Y}v60M${f1(X-17)},${Y+26}h34" stroke="#000" stroke-opacity=".3" stroke-width="3"/><path d="M${f1(X-24)},${Y+64}h48" stroke="#2a2523" stroke-width="5"/>`}}
  g+=`<rect x="${x}" y="${y-h_}" width="${w}" height="${h_}" fill="url(#shadeX)" opacity=".7"/>`;return g}
function lampPost(x,y,s,on){return G_(x,y,s,`<path d="M0,0V-330" stroke="#1f1c1d" stroke-width="13"/><path d="M-26,0H26L14,-40H-14Z" fill="#1f1c1d"/><path d="M-28,-330L-20,-400H20L28,-330Z" fill="${on?'#ffe2a0':'#8f8c86'}" stroke="#1f1c1d" stroke-width="8"/><path d="M-28,-402L0,-436L28,-402Z" fill="#1f1c1d"/>${on?'<circle cy="-362" r="190" fill="url(#lampW)"/>':''}`)}
function paris(t,m='day'){const n=m==='night',c=n?['#3a3c58','#454766','#333550','#4b4a66']:['#e2cfa8','#d8c096','#ecdcb9','#cfb488'];
  let g=`<rect x="-400" y="-400" width="1900" height="2800" fill="url(#${n?'skyNight':m==='dawn'?'skyDawn':'skyPar'})"/>`; if(n) g+=space(t,70).replace(/<rect[^>]*spaceG[^>]*>/,'');
  g+=`<circle cx="790" cy="${n?250:430}" r="${n?58:90}" fill="${n?'#f2edd8':'#fff3cf'}"/><circle cx="790" cy="${n?250:430}" r="380" fill="url(#lampW)" opacity="${n?.35:.9}"/>`;
  for(const [x,y,s] of [[150,330,1],[900,260,1.2],[520,180,.9]]) g+=`<ellipse cx="${f1(x+t*7)}" cy="${y}" rx="${190*s}" ry="${34*s}" fill="${n?'#6a6f96':'#fff'}" opacity="${n?.25:.55}" filter="url(#b14)"/>`;
  g+=eiffel(540,1130,1.12,n?'#22233a':'#8d7358',n);
  g+=memo('par'+m,()=>{let s='';const L=n?.5:.06;[[-120,150,330],[40,170,250],[205,130,190]].forEach(([x,w,h],i)=>s+=house(x,1150,w,h,c[i],i+3,L));[[740,130,200],[868,170,270],[1034,180,340]].forEach(([x,w,h],i)=>s+=house(x,1150,w,h,c[(i+1)%4],i+9,L));s+=house(-260,1300,330,640,c[3],21,L)+house(1010,1300,330,660,c[1],22,L);return s});
  g+=`<path d="M-400,1140H1500V2200H-400Z" fill="${n?'#2b2c42':'#b9a27c'}"/><path d="M540,1140L-260,2100H1340Z" fill="${n?'#3a3b56':'#cdb891'}"/>`;
  g+=memo('cob'+m,()=>{const q=mul(6);let s='';for(let i=0;i<14;i++){const y=1150+Math.pow(i/14,1.7)*800;for(let j=0;j<12;j++)s+=`<ellipse cx="${f1(540+(j-5.5+(i%2)*.5)*(26+i*13))}" cy="${f1(y)}" rx="${f1(9+i*4.6)}" ry="${f1(2+i*1.1)}" fill="#000" opacity="${f1(.05+q()*.07)}"/>`}return s});
  return g}
// ---------- cup (own design) ----------
function cup(x,y,s,t=0,shine=1){const c=uid('cp');return G_(x,y,s,`<linearGradient id="${c}" x1="0" x2="1"><stop offset="0" stop-color="#8a5a0c"/><stop offset=".28" stop-color="#ffe89a"/><stop offset=".55" stop-color="#e0a21e"/><stop offset=".8" stop-color="#fff0b5"/><stop offset="1" stop-color="#8a5a0c"/></linearGradient><path d="M-120,-190C-210,-190 -200,-40 -84,-40M120,-190C210,-190 200,-40 84,-40" fill="none" stroke="url(#${c})" stroke-width="22"/><path d="M-126,-230H126C126,-90 90,0 26,24V70H-26V24C-90,0 -126,-90 -126,-230Z" fill="url(#${c})"/><ellipse cy="-230" rx="126" ry="24" fill="#7d540e"/><ellipse cy="-232" rx="126" ry="24" fill="none" stroke="#fff0b5" stroke-width="8"/><path d="M-56,70H56L80,130H-80Z" fill="url(#${c})"/><rect x="-104" y="130" width="208" height="62" rx="8" fill="#3a2413"/><rect x="-60" y="144" width="120" height="34" rx="5" fill="#e8bb4c"/><path d="M0,-176l17,38 41,5 -31,27 9,41 -36,-21 -36,21 9,-41 -31,-27 41,-5Z" fill="#fff6cf" opacity=".85"/><path d="M-84,-206Q-80,-90 -42,-30" stroke="#fff" stroke-opacity=".6" stroke-width="13" fill="none" stroke-linecap="round"/>`+(shine?[0,1,2].map(i=>{const k=(t*.9+i/3)%1,a=Math.sin(k*Math.PI);return `<path transform="translate(${[-110,96,20][i]},${[-250,-120,-300][i]}) scale(${f1(a*10)/10})" d="M0,-40Q4,-4 40,0Q4,4 0,40Q-4,4 -40,0Q-4,-4 0,-40Z" fill="#fff"/>`}).join(''):''))}
function confetti(t,{n=90,seed=5,y0=-60,pal=['#ffd21f','#fff','#e03a3e','#2d6fd2','#25a35a'],v=330,t0=0}={}){const q=mul(seed);let g='';for(let i=0;i<n;i++){const x=q()*1200-60,p=q(),sp=v*(.6+q()*.8),c=pal[Math.floor(q()*pal.length)],w=10+q()*14,ph=q()*6;const y=y0-p*1700+(t-t0)*sp; const Y=((y+2000)%2000+2000)%2000-60; if((t-t0)*sp<p*1700+60+0&&t0) continue; g+=`<rect x="${f1(x+Math.sin(t*2+ph)*36)}" y="${f1(t0?y:Y)}" width="${f1(w)}" height="${f1(w*.6)}" fill="${c}" transform="rotate(${f1(t*160+ph*60)} ${f1(x)} ${f1(t0?y:Y)})" opacity=".92"/>`}return g}
// old film look
function film(t,k=1){const fr=Math.floor(t*12),q=mul(fr+3);let g=`<rect width="1080" height="1920" fill="#e8b76a" opacity="${f1(.2*k*100)/100}" style="mix-blend-mode:color"/><rect width="1080" height="1920" fill="#fff" opacity="${f1(q()*.05*k*100)/100}"/>`;for(let i=0;i<2;i++){const x=q()*1080;g+=`<path d="M${f1(x)},0V1920" stroke="#fff" stroke-width="${f1(1+q()*1.6)}" opacity="${f1(q()*.22*k*100)/100}"/>`}for(let i=0;i<5;i++)g+=`<circle cx="${f1(q()*1080)}" cy="${f1(q()*1920)}" r="${f1(2+q()*4)}" fill="#1a0f06" opacity="${f1(.4*k*100)/100}"/>`;return g}
const plate=(y,a,b,k,w=760)=>k<=0?'':`<g transform="translate(540,${y}) scale(${f1(back(clamp(k))*1000)/1000})" opacity="${clamp(k*2)}"><rect x="${-w/2}" y="-84" width="${w}" height="${b?190:130}" rx="14" fill="#12182c" opacity=".88"/><rect x="${-w/2}" y="-84" width="12" height="${b?190:130}" fill="#ffd21f"/>${T_(0,b?0:8,a,{z:84,c:'#ffd21f'})}${b?T_(0,72,b,{z:48,c:'#fff',w:600}):''}</g>`;
const pop=(t,a,d=.35)=>{const k=ramp(t,a,a+d);return k<=0?0:back(k)};
const flash=(t,a,d=.35,c='#fff')=>t>=a&&t<a+d?`<rect width="1080" height="1920" fill="${c}" opacity="${f1((1-(t-a)/d)*.85*100)/100}"/>`:'';
window.ENGINE_DEFS=(window.ENGINE_DEFS||'')+`
<linearGradient id="skinE" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f8d3b4"/><stop offset=".55" stop-color="#e8b795"/><stop offset="1" stop-color="#c98f6c"/></linearGradient>
<linearGradient id="skinF" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#efc09a"/><stop offset=".55" stop-color="#d9a07c"/><stop offset="1" stop-color="#b97a58"/></linearGradient>
<linearGradient id="skyNight" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#070c22"/><stop offset=".6" stop-color="#16265a"/><stop offset="1" stop-color="#3a4f92"/></linearGradient>
<linearGradient id="skyOld" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6fb1d8"/><stop offset="1" stop-color="#f7e6bd"/></linearGradient>
<linearGradient id="skyPar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8db6c9"/><stop offset=".4" stop-color="#f4dfb0"/><stop offset="1" stop-color="#e8bd84"/></linearGradient>
<linearGradient id="skyDawn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3f4b86"/><stop offset=".28" stop-color="#e08a6a"/><stop offset=".55" stop-color="#ffd58e"/></linearGradient>
<linearGradient id="skySun" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#34407a"/><stop offset=".3" stop-color="#d9607a"/><stop offset=".55" stop-color="#ffb04a"/><stop offset="1" stop-color="#ffe29a"/></linearGradient>
<radialGradient id="spaceG" cx=".5" cy=".45" r=".7"><stop offset="0" stop-color="#1a2d66"/><stop offset="1" stop-color="#040714"/></radialGradient>
<radialGradient id="lampG"><stop offset="0" stop-color="#dfe9ff" stop-opacity=".85"/><stop offset=".3" stop-color="#a9c4ff" stop-opacity=".25"/><stop offset="1" stop-color="#a9c4ff" stop-opacity="0"/></radialGradient>
<radialGradient id="lampW"><stop offset="0" stop-color="#ffe3a0" stop-opacity=".8"/><stop offset=".35" stop-color="#ffc765" stop-opacity=".25"/><stop offset="1" stop-color="#ffc765" stop-opacity="0"/></radialGradient>
<radialGradient id="halo"><stop offset=".8" stop-color="#7fb8ff" stop-opacity=".55"/><stop offset="1" stop-color="#7fb8ff" stop-opacity="0"/></radialGradient>
<radialGradient id="ptG"><stop offset="0" stop-color="#ffd866" stop-opacity=".9"/><stop offset="1" stop-color="#ffd866" stop-opacity="0"/></radialGradient>
<radialGradient id="sphSh" cx=".36" cy=".3" r=".8"><stop offset="0" stop-color="#fff" stop-opacity=".3"/><stop offset=".45" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#02040c" stop-opacity=".75"/></radialGradient>
<linearGradient id="tableG" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7d4a26"/><stop offset="1" stop-color="#43240f"/></linearGradient>`;

window.captionHTML=new Function('return '+captionHTML.toString().replaceAll('.32','.55'))();