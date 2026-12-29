// Vorlesungsstil: links die Struktur, rechts die Herleitung. draw(t) zeichnet genau ein Bild.
const cv=document.getElementById('c'),g=cv.getContext('2d'),W=1920,H=1080,PI=Math.PI,TAU=2*PI,C=TIMELINE.cues,DUR=TIMELINE.duration;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lerp=(a,b,k)=>a+(b-a)*k,sm=x=>{x=cl(x);return x*x*(3-2*x)},seg=(t,a,d=.6)=>sm((t-a)/d),at=(id,f=0)=>C[id].start+f*(C[id].end-C[id].start);
const K={bg:'#0e1a33',txt:'#eef3ff',mut:'#9fb0d3',m:'#ff9a4d',c:'#ff6b7a',k:'#5cb0ff',p:'#7fdc8a',y:'#ffc83d'};
function R(x,y,w,h,r,f,s,lw=3){g.beginPath();g.roundRect(x,y,w,h,r);if(f){g.fillStyle=f;g.fill()}if(s){g.strokeStyle=s;g.lineWidth=lw;g.stroke()}}
function L(p,c,w,dash){g.beginPath();p.forEach((q,i)=>i?g.lineTo(...q):g.moveTo(...q));g.strokeStyle=c;g.lineWidth=w;g.lineCap=dash?'butt':'round';g.lineJoin='round';g.setLineDash(dash||[]);g.stroke();g.setLineDash([])}
function O(x,y,r,f){g.beginPath();g.arc(x,y,r,0,TAU);g.fillStyle=f;g.fill()}
function A(a,fn){if(a<=0)return;g.save();g.globalAlpha*=cl(a);fn();g.restore()}
function T(s,x,y,sz,c=K.txt,al='left',f='600',fam='B'){g.font=`${f} ${sz}px ${fam}`;g.textAlign=al;g.textBaseline='middle';g.fillStyle=c;g.fillText(s,x,y+sz*.05)}
function arrow(x,y,dx,c,w=9){if(Math.abs(dx)<4)return;const s=Math.sign(dx),h=Math.min(w*3.2,Math.abs(dx));L([[x,y],[x+dx-s*h*.7,y]],c,w);g.beginPath();g.moveTo(x+dx,y);g.lineTo(x+dx-s*h,y-h*.55);g.lineTo(x+dx-s*h,y+h*.55);g.closePath();g.fillStyle=c;g.fill()}
// ---- Formelsatz: Token {id,s,sub,dots,c,r(oman),sp}
const tok=(id,s,c,o={})=>({id,s,c,...o});
const M={p:tok('p','p',K.p),po:tok('po','(',K.p,{r:1}),pt:tok('pt','t',K.p),pc:tok('pc',')',K.p,{r:1}),
 m1:tok('m1','−',K.txt,{r:1,sp:.26}),m2:tok('m2','−',K.txt,{r:1,sp:.26}),eq:tok('eq','=',K.txt,{r:1,sp:.3}),pl1:tok('pl1','+',K.txt,{r:1,sp:.26}),pl2:tok('pl2','+',K.txt,{r:1,sp:.26}),
 fs:tok('fs','f',K.k,{sub:'S'}),fd:tok('fd','f',K.c,{sub:'D'}),m:tok('m','m',K.m),a:tok('a','u',K.m,{dots:2,pre:.1}),k:tok('k','k',K.k),ku:tok('ku','u',K.k,{pre:.1}),c:tok('c','c',K.c),cu:tok('cu','u',K.c,{dots:1,pre:.1})};
const fnt=(q,z)=>q.r?`${z}px KR`:`${z}px KM`;
function tw(q,z){g.font=fnt(q,z);let w=g.measureText(q.s).width;if(q.sub){g.font=`${z*.62}px KR`;w+=g.measureText(q.sub).width+z*.02}return w+(q.sp||0)*z*2+(q.pre||0)*z}
function lay(ts,x,y,z,al='c'){const w=ts.map(q=>tw(q,z)),s=w.reduce((a,b)=>a+b,0);let X=al=='c'?x-s/2:x;const o={};ts.forEach((q,i)=>{o[q.id]={q,x:X+(q.sp||0)*z+(q.pre||0)*z,y,z,a:1};X+=w[i]});o._w=s;return o}
function glyph({q,x,y,z,a}){A(a,()=>{g.textAlign='left';g.textBaseline='alphabetic';g.fillStyle=q.c;g.font=fnt(q,z);g.fillText(q.s,x,y);const w=g.measureText(q.s).width;if(q.sub){g.font=`${z*.62}px KR`;g.fillText(q.sub,x+w*.92,y+z*.17)}for(let i=0;i<(q.dots||0);i++)O(x+w*.52+(q.dots==2?(i?1:-1)*z*.105:0),y-z*.6,z*.052,q.c)})}
const show=(o,al)=>Object.entries(o).forEach(([i,e])=>i!='_w'&&glyph({...e,a:e.a*(al?al(i):1)}));
function morph(a,b,k){const e=sm(k);new Set([...Object.keys(a),...Object.keys(b)]).forEach(i=>{if(i=='_w')return;const p=a[i],q=b[i];if(p&&q)glyph({q:q.q,x:lerp(p.x,q.x,e),y:lerp(p.y,q.y,e)+Math.sin(e*PI)*(Math.abs(b.p.x-a.p.x)<200?0:/^(p|po|pt|pc)$/.test(i)?-150:/^(m|a)$/.test(i)?150:/^k/.test(i)?-50:/^c/.test(i)?50:0),z:lerp(p.z,q.z,e),a:1});else if(p)glyph({...p,a:1-cl(k*2.5)});else glyph({...q,a:cl(k*2.5-1.5)})})}
const mt=(ts,x,y,z,al='l')=>show(lay(ts,x,y,z,al));
// ---- Rahmen
const X0=480,Y0=890,HH=390,BW=520,SH=92;
function wall(x){L([[x-52,Y0+2],[x+52,Y0+2]],K.mut,5);for(let i=0;i<6;i++)L([[x-44+i*18,Y0+4],[x-58+i*18,Y0+22]],K.mut,3)}
function frame(u,o={}){const col=o.col??1,sl=o.lift||0;A(col,()=>{for(const d of[-1,1]){const x=X0+d*(BW/2-44);wall(x);const p=[];for(let i=0;i<=30;i++){const s=i/30;p.push([x+u*(3*s*s-2*s*s*s),Y0-HH*s])}L(p,K.k,15);L(p,'#ffffff44',4)}
  const ax=X0-BW/2+92,ay=Y0-8,bx=X0+BW/2-100+u,by=Y0-HH+6,an=Math.atan2(by-ay,bx-ax),l=Math.hypot(bx-ax,by-ay);g.save();g.translate(ax,ay);g.rotate(an);L([[0,0],[l*.42,0]],K.c,6);L([[l*.62,-24],[l*.42,-24],[l*.42,24],[l*.62,24]],K.c,6);L([[l*.53,-17],[l*.53,17]],K.c,7);L([[l*.53,0],[l,0]],K.c,6);g.restore()});
 const y=Y0-HH-SH-sl;R(X0-BW/2+u+0,y,BW,SH,8,K.m);g.fillStyle='#ffffff2e';g.fillRect(X0-BW/2+u+10,y+8,BW-20,7);mt([{...M.m,c:'#3a1c05'}],X0+u-22,y+64,64)}
const ghost=(a,sl=0)=>A(a,()=>{g.setLineDash([12,10]);R(X0-BW/2,Y0-HH-SH-sl,BW,SH,8,null,'#ffffff77',3);g.setLineDash([])});
// ---- Kopfzeile
const CH=['Einordnung','Modell','Bewegungsgleichung','Lösung','ω, f und T','Beispiel','Fehler'];
function head(){T('Einmassenschwinger',70,62,34,K.mut);let x=640;CH.forEach((c,i)=>{const on=i==2;g.font='600 26px B';const w=g.measureText(c).width+44;R(x,40,w,44,22,on?K.y:i<2?'#ffffff1f':null,on?null:'#ffffff2a',2);T(c,x+w/2,62,26,on?'#241a00':i<2?K.txt:K.mut,'center');x+=w+12})}
const RX=1395;
function bg(t){const q=g.createLinearGradient(0,0,W,H);q.addColorStop(0,'#0b1530');q.addColorStop(1,'#1a2c56');g.fillStyle=q;g.fillRect(0,0,W,H);g.globalAlpha=.045;for(let x=0;x<=W;x+=48)L([[x,0],[x,H]],'#fff',1.5);for(let y=0;y<=H;y+=48)L([[0,y],[W,y]],'#fff',1.5);g.globalAlpha=1;R(960,130,880,890,26,'#0a122a99','#ffffff1c',2)}
const N1=[M.p,M.po,M.pt,M.pc,M.m1,M.fs,M.m2,M.fd,M.eq,M.m,M.a],N2=[M.p,M.po,M.pt,M.pc,M.m1,M.k,M.ku,M.m2,M.c,M.cu,M.eq,M.m,M.a],N3=[M.m,M.a,M.pl1,M.c,M.cu,M.pl2,M.k,M.ku,M.eq,M.p,M.po,M.pt,M.pc];
// v7: Bewegung, die genau im gewünschten Zustand (u>0, zurück zur Mitte) anhält
const ZT=.025;const t0=()=>C.v7.start-.2,tS=()=>at('v7',.76),PH=2*TAU+PI/4;
function phase(t){const T=tS()-t0(),d=1.1,V=PH/(T-d/2),x=t-t0();if(x<0)return 0;if(x<T-d)return V*x;if(x<T){const y=x-(T-d);return V*(T-d)+V*(y-y*y/(2*d))}const r=t-(C.v8.start-.1);return r<0?PH:PH+V*(r<1?r*r/2:r-.5)}
function draw(t){g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;bg(t);head();
 const v=i=>C['v'+i].start,cut=seg(t,at('v2',.08),1),v7=seg(t,v(7)-.6,.7);let u,ph=0,lift=cut*85*(1-v7);
 if(t<v(2))u=34*Math.sin((t-.4)*1.9)*(1-seg(t,v(2)-1.6,1.4))+62*seg(t,v(2)-1.6,1.4);else if(t<v(7)-.6)u=62;else{ph=phase(t);u=lerp(62,125,v7)*Math.exp(-ZT*ph)*Math.cos(ph)}
 const yS=Y0-HH-SH-lift,xm=X0+u;
 // Struktur
 ghost(t<v(2)-1.6?0:seg(t,v(2)-1,.6),lift);frame(u,{col:lerp(1,.22,cut*(1-v7)),lift});
 if(v7>0)A(v7,()=>{L([[X0,yS-190],[X0,Y0-20]],'#ffffff55',3,[10,10]);T('Ruhelage',X0,Y0+48,30,K.mut,'center')});
 A(seg(t,.9)*(1-seg(t,at('v2',.05),.4)),()=>{const y=yS+SH/2;arrow(X0-BW/2+u-150,y,130,K.p);mt([M.p,M.po,M.pt,M.pc],X0-BW/2+u-150,y-26,50);mt([M.k],X0-BW/2-12,Y0-190,54);mt([M.c],X0+18,Y0-150,54)});
 // Koordinate u
 const ua=(t<v(3)?seg(t,at('v1',.3)):1)*(1-v7);A(ua,()=>{const y=yS-52,hot=seg(t,v(3),.3)*(1-seg(t,at('v3',.4),.5));L([[X0,y-22],[X0,y+22]],K.txt,4);arrow(X0,y,130,hot>.1?K.y:K.txt,7+hot*4);mt([{...M.ku,pre:0,c:hot>.1?K.y:K.txt}],X0+145,y+12,58);A(hot,()=>T('positiv nach rechts',X0+190,y,30,K.y))});
 // Freikörperbild
 const f=(id,x)=>seg(t,at('v2',x),.5)*(1-v7);const yb=yS+SH;
 A(f(0,.38),()=>{arrow(xm-BW/2-160,yS+SH/2,145,K.p,11);mt([M.p,M.po,M.pt,M.pc],xm-BW/2-160,yS+SH/2-30,56)});
 A(f(0,.73),()=>{for(const d of[-1,1]){const x=xm+d*(BW/2-44);L([[x,yb],[x,yb+34]],K.k,15);arrow(x+20,yb+48,-120,K.k,10);const o=lay([M.fs],x-130,yb+108,52,'l');show(o);T('/ 2',x-72,yb+96,40,K.k,'left','','KR')}});
 A(f(0,.9),()=>{arrow(xm+62,yb+48,-125,K.c,10);mt([M.fd],xm-40,yb+108,52)});
 A(seg(t,at('v3',.86),.5)*(1-v7),()=>{arrow(xm+BW/2-70,yS-52,120,K.m,8);mt([{...M.a,pre:0}],xm+BW/2+62,yS-38,54)});
 A(cut*(1-v7),()=>T('Vertikale Kräfte stehen im Gleichgewicht und sind nicht gezeichnet.',70,1035,26,K.mut));
 // ---- rechte Seite
 A(seg(t,.7)*(1-seg(t,v(2)-.3,.5)),()=>{T('Ziel',1020,205,36,K.y);mt([{...M.ku,pre:0,c:K.txt},{...M.po,c:K.txt},{...M.pt,c:K.txt},{...M.pc,c:K.txt},tok('q','=',K.txt,{r:1,sp:.3}),tok('q2','?',K.y,{r:1})],1020,310,96);
  T('Gegeben',1020,430,36,K.y);[['m','Masse der Decke',M.m,'kg'],['k','Steifigkeit der Stützen',M.k,'N/m'],['c','Dämpfungskonstante',M.c,'Ns/m'],['p','äußere Last',null,'N']].forEach(([a,l,q,e],i)=>A(seg(t,at('v1',.3)+i*.35),()=>{const y=510+i*72;q?mt([q],1024,y+14,56):mt([M.p,M.po,M.pt,M.pc],1024,y+14,50);T(l,1140,y,38);T(`[${e}]`,1790,y,34,K.mut,'right')}));
  A(seg(t,at('v1',.6)),()=>{T('Annahmen',1020,835,36,K.y);T('Decke starr  ·  Stützen masselos  ·  kleine Auslenkungen',1020,900,31)})});
 A(seg(t,v(2),.5)*(1-seg(t,v(3)-.3,.5)),()=>{T('Schritt 1: Freikörperbild',1020,205,44,K.y);[[.38,[M.p,M.po,M.pt,M.pc],'äußere Last','wirkt in positiver Richtung',K.p,1],[.73,[M.fs],'Rückstellkraft','Federkraft beider Stützen',K.k,-1],[.9,[M.fd],'Dämpfungskraft','bremst die Bewegung',K.c,-1]].forEach(([x,q,a,b,c,s],i)=>A(seg(t,at('v2',x),.5),()=>{const y=370+i*190;R(1020,y-75,760,150,18,'#ffffff0d');arrow(s>0?1050:1160,y,110*s,c,11);mt(q,1195,y+18,62);T(a,1370,y-24,40);T(b,1370,y+28,30,K.mut)}))});
 const e1=lay(N1,RX,390,78);
 A(seg(t,at('v3',.3),.5)*(1-seg(t,v(5)-.2,.5)),()=>{T('Schritt 2: Zweites Newtonsches Gesetz',1020,205,44,K.y);T('Σ F  =  m · a',1780,280,36,K.mut,'right','','KR')});
 const w3=i=>{const s={p:.49,po:.49,pt:.49,pc:.49,m1:.6,fs:.62,m2:.71,fd:.73,eq:.82,m:.87,a:.91}[i];return seg(t,at('v3',s),.45)};
 if(t<v(5)+.1)show(e1,w3);
 // Kraftgesetze
 const card=(x,id,q,name,c,lab,lx,cat)=>A(seg(t,at('v4',lx),.5)*(1-seg(t,at('v5',.17),.5)),()=>{R(x,510,370,470,20,'#ffffff0d');T(name,x+185,555,32,c,'center');mt(q,x+185,650,76,'c');const ox=x+185,oy=825,s=seg(t,at('v4',lx+.06),1.2);arrow(x+45,oy,285,K.mut,3);g.save();g.translate(ox,oy+105);g.rotate(-PI/2);arrow(0,0,210,K.mut,3);g.restore();L([[ox-115*s,oy+80*s],[ox+115*s,oy-80*s]],c,7);const w=Math.sin((t-at('v4',lx))*1.8)*s;O(ox+115*w,oy-80*w,11,'#fff');mt(lab,x+318,oy+48,38);T(cat,x+185,955,26,K.mut,'center')});
 card(1010,0,[M.fs,{...M.eq,id:'e'},M.k,M.ku],'Federkraft',K.k,[{...M.ku,pre:0}],.42,'linear-elastisch');card(1410,1,[M.fd,{...M.eq,id:'e'},M.c,M.cu],'Dämpfungskraft',K.c,[{...M.cu,pre:0}],.77,'viskos');
 A(seg(t,at('v4',.02),.5)*(1-seg(t,at('v4',.34),.3)),()=>{for(const i of['fs','fd']){const e=e1[i];R(e.x-14,e.y-78,88,116,14,null,K.y,4)}});
 // Einsetzen & Umstellen
 const e2=lay(N2,RX,390,76),yF=lerp(470,330,v7),zF=lerp(82,76,v7),e3=lay(N3,RX,yF,zF),a5=at('v5',.04),b5=at('v5',.22);
 if(t>=v(5)+.1){A(1-seg(t,v(6)-.2,.4),()=>T('Schritt 3: Einsetzen und umstellen',1020,205,44,K.y));
  if(t<b5){const s={fs:['k','ku'],fd:['c','cu']};morph(e1,e2,(t-a5)/.9);const q=seg(t,a5,.8);A(1-q,()=>0)}else morph(e2,e3,(t-b5)/1.8);
  A(seg(t,at('v5',.48),.5)*(1-seg(t,v(6)+.1,.5)),()=>{const s=e3.m.x,m=e3.eq.x-34,r=RX+e3._w/2;for(const[a,b,l,c]of[[s,m,'Struktur',K.txt],[e3.p.x,r,'Last',K.p]]){L([[a,525],[a,545],[b,545],[b,525]],c,4);T(l,(a+b)/2,590,38,c,'center')}});}
 // Ergebnis
 A(seg(t,v(6)-.1,.5),()=>{T(v7>.5?'Bewegungsgleichung':'Ergebnis: Bewegungsgleichung',1020,205,44,K.y);const p=1+.012*Math.sin(t*3)*(1-v7);R(RX-(e3._w/2+44)*p,yF-105*zF/100,(e3._w+88)*p,165*zF/100,22,'#ffc83d14',K.y,4)});
 A(seg(t,v(6)+.3,.5)*(1-v7),()=>{[['Trägheit','m','a',K.m],['Dämpfung','c','cu',K.c],['Rückstellung','k','ku',K.k],['Last','p','pc',K.p]].forEach(([l,a,b,c])=>{const x=(e3[a].x+e3[b].x+40)/2;L([[x,548],[x,582]],c,4);T(l,x,615,32,c,'center')});
  [['linear','u, u̇ und ü kommen nur in erster Potenz vor',.43],['2. Ordnung','höchste Ableitung ist ü',.66],['konstante Koeffizienten','m, c, k = const.',.8]].forEach(([a,b,f],i)=>A(seg(t,at('v6',f),.45),()=>{const y=715+i*92;R(1020,y-38,760,76,14,'#ffffff0d');O(1055,y,9,K.y);T(a,1085,y,33);T(b,1755,y,25,K.mut,'right','700','N')}))});
 // Richtungen
 if(v7>0){const E=Math.exp(-ZT*ph),s=-(Math.sin(ph)+ZT*Math.cos(ph))*E,U=Math.cos(ph)*E,ys=yS+SH/2,sa=seg(t,at('v7',.24),.5),da=seg(t,at('v7',.44),.5),hold=seg(t,at('v7',.84),.4)*(1-seg(t,v(8)-.1,.3));
  A(sa,()=>{arrow(xm,yS-34,-U*150,K.k,12);if(Math.abs(U)>.25)mt([M.fs],xm-U*175-(U>0?48:0),yS-22,52)});A(da,()=>{arrow(xm,yS-98,-s*150,K.c,12);if(Math.abs(s)>.25)mt([M.fd],xm-s*175-(s>0?48:0),yS-86,52)});
  A(v7,()=>{arrow(xm,yS-160,s*150,K.txt,7);if(Math.abs(s)>.25)T('Bewegung',xm+s*150+Math.sign(s)*16,yS-160,30,K.txt,s>0?'left':'right');T('Freie Schwingung: p(t) = 0',1780,455,27,K.mut,'right');
   // Verlauf u(t)
   const gx=1030,gy=560,gw=740;L([[gx,gy],[gx+gw,gy]],K.mut,3);T('t',gx+gw+14,gy,34,K.mut,'left','','KM');L([[gx,gy-105],[gx,gy+105]],K.mut,3);T('u',gx-6,gy-128,38,K.txt,'center','','KM');const pp=[],sc=gw/(TAU*2.6),off=Math.max(0,ph-TAU*2.1);for(let i=0;i<=200;i++){const q=off+(ph-off)*i/200;pp.push([gx+(q-off)*sc,gy-85*Math.exp(-ZT*q)*Math.cos(q)])}L(pp,K.txt,6);O(gx+(ph-off)*sc,gy-85*U,13,K.y)});
  const q8=seg(t,v(8)-.1,.4);A(1-q8,()=>{[[.24,M.fs,'zeigt immer zur Ruhelage',K.k],[.44,M.fd,'zeigt immer gegen die Bewegung',K.c]].forEach(([f,q,l,c],i)=>A(seg(t,at('v7',f),.5),()=>{const y=745+i*88;R(1020,y-38,760,76,14,'#ffffff0d');mt([q],1050,y+14,54);T(l,1140,y,35)}));A(hold,()=>{R(1020,888,760,96,16,K.y);T('Auf dem Rückweg zur Mitte: entgegengesetzt',1400,936,34,'#241a00','center')})});
  A(q8,()=>{R(1020,700,760,285,22,'#ffc83d17',K.y,4);R(1056,738,13,46,4,K.y);R(1080,738,13,46,4,K.y);T('Kurz nachdenken',1115,761,38,K.y);A(seg(t,at('v8',.55)),()=>{T('Wann ist',1056,845,38);mt([M.fs],1210,858,54);T('= 0 ?',1290,845,38)});A(seg(t,at('v8',.83)),()=>{T('Wann ist',1056,925,38);mt([M.fd],1210,938,54);T('= 0 ?',1290,925,38)});const r=cl((t-C.v8.end)/4.2);g.beginPath();g.arc(1685,860,58,-PI/2,-PI/2+TAU);g.strokeStyle='#ffffff22';g.lineWidth=12;g.stroke();g.beginPath();g.arc(1685,860,58,-PI/2,-PI/2+TAU*(1-r));g.strokeStyle=K.y;g.stroke()})}
 const fo=Math.max(1-t/.6,(t-DUR+.7)/.7);if(fo>0){g.fillStyle=`rgba(8,14,32,${cl(fo)})`;g.fillRect(0,0,W,H)}}
const FF=[['B','baloo-2-latin-600-normal','600'],['N','nunito-latin-700-normal','700'],['KM','KaTeX_Math-Italic','normal'],['KR','KaTeX_Main-Regular','normal']].map(([n,f,w])=>new FontFace(n,`url(fonts/${f}.woff2)`,{weight:w}));
window.ready=Promise.all(FF.map(f=>f.load().then(x=>document.fonts.add(x)))).then(()=>{if(!window.HEADLESS){const s=performance.now();(function l(){draw(((performance.now()-s)/1000)%DUR);requestAnimationFrame(l)})()}});
