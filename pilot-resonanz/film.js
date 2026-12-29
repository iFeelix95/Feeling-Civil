// Alle Szenen sind reine Funktionen der Zeit t: draw(t) zeichnet genau ein Bild.
const cv=document.getElementById('c'),g=cv.getContext('2d'),W=1920,H=1080,PI=Math.PI,TAU=2*PI;
const C=TIMELINE.cues,DUR=TIMELINE.duration;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lerp=(a,b,k)=>a+(b-a)*k;
const sm=x=>{x=cl(x);return x*x*(3-2*x)},seg=(t,a,d=.7)=>sm((t-a)/d);
const pop=(t,a,d=.7)=>{const x=cl((t-a)/d);return x<=0?0:x>=1?1:1+Math.pow(2,-9*x)*Math.sin((x*9-.75)*TAU/3)*-1*-1};
const rnd=i=>{const s=Math.sin(i*127.1+11.7)*43758.5453;return s-Math.floor(s)};
const at=(id,f=0)=>C[id].start+f*(C[id].end-C[id].start);
const P={ink:'#1b1440',cream:'#fff4dc',yel:'#ffc83d',cor:'#ff5d6c',teal:'#27d3c3',blu:'#4aa8ff',vio:'#8a5cf6',ora:'#ff8a3c',grn:'#7fdc6a'};
function R(x,y,w,h,r,f){g.beginPath();g.roundRect(x,y,w,h,r);if(f){g.fillStyle=f;g.fill()}}
function O(x,y,r,f,ry){g.beginPath();g.ellipse(x,y,Math.max(0,r),Math.max(0,ry??r),0,0,TAU);g.fillStyle=f;g.fill()}
function L(pts,c,w,close){g.beginPath();pts.forEach((p,i)=>i?g.lineTo(...p):g.moveTo(...p));if(close)g.closePath();g.strokeStyle=c;g.lineWidth=w;g.lineCap=g.lineJoin='round';g.stroke()}
function F(pts,c){g.beginPath();pts.forEach((p,i)=>i?g.lineTo(...p):g.moveTo(...p));g.closePath();g.fillStyle=c;g.fill()}
function grad(stops,x0=0,y0=0,x1=0,y1=H){const q=g.createLinearGradient(x0,y0,x1,y1);stops.forEach((s,i)=>q.addColorStop(i/(stops.length-1),s));return q}
function glow(x,y,r,c,a=1){const q=g.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,c);q.addColorStop(1,c+'00');g.save();g.globalAlpha*=a;g.fillStyle=q;g.fillRect(x-r,y-r,2*r,2*r);g.restore()}
function G(x,y,s,fn,rot=0,a=1){if(s<=0||a<=0)return;g.save();g.translate(x,y);g.rotate(rot);g.scale(s,s);g.globalAlpha*=a;fn();g.restore()}
function T(s,x,y,sz,c=P.cream,al='center',wt=800,fam='B'){g.font=`${wt} ${sz}px ${fam}`;g.textAlign=al;g.textBaseline='middle';g.fillStyle=c;g.fillText(s,x,y)}
function tw(s,sz,wt=800,fam='B'){g.font=`${wt} ${sz}px ${fam}`;return g.measureText(s).width}
function pill(s,x,y,c,k=1,sz=46,tc=P.ink){if(k<=0)return;G(x,y,k,()=>{const w=tw(s,sz)+sz*1.3,h=sz*1.55;R(-w/2,-h/2+6,w,h,h/2,'#0003');R(-w/2,-h/2,w,h,h/2,c);T(s,0,sz*.07,sz,tc)})}
function arrow(x,y,dx,c,w=18){if(Math.abs(dx)<6)return;const s=Math.sign(dx),h=Math.min(w*1.9,Math.abs(dx));L([[x,y],[x+dx-s*h*.8,y]],c,w);F([[x+dx,y],[x+dx-s*h,y-h*.8],[x+dx-s*h,y+h*.8]],c)}
function spring(x0,y0,x1,y1,n,a,c,w){const dx=x1-x0,dy=y1-y0,l=Math.hypot(dx,dy),nx=-dy/l,ny=dx/l,p=[[x0,y0]];for(let i=0;i<=n*2;i++){const k=.1+.8*i/(n*2),s=i==0||i==n*2?0:(i%2?a:-a);p.push([x0+dx*k+nx*s,y0+dy*k+ny*s])}p.push([x1,y1]);L(p,c,w)}
function damper(x0,y0,x1,y1,c,s=1){const a=Math.atan2(y1-y0,x1-x0),l=Math.hypot(x1-x0,y1-y0);g.save();g.translate(x0,y0);g.rotate(a);L([[0,0],[90*s,0]],'#fff',9*s);R(80*s,-22*s,120*s,44*s,10*s,c);R(80*s,-22*s,120*s,14*s,10*s,'#fff4');L([[Math.min(l-60*s,150*s),0],[l,0]],'#fff',9*s);g.restore()}
function eyes(x,y,s,t,o={}){const b=((t+(o.ph||0))%3.7)<.13?.12:1,lx=(o.lx||0)*s*4,ly=(o.ly||0)*s*4;for(const d of[-1,1]){O(x+d*14*s,y,10*s,'#fff',11*s*b*(o.wide?1.25:1));if(b>.5){O(x+d*14*s+lx,y+ly,5.4*s,P.ink);O(x+d*14*s+lx+2*s,y+ly-2*s,1.8*s,'#fff')}}
 g.strokeStyle=P.ink;g.lineWidth=4*s;g.lineCap='round';g.beginPath();const m=o.mood||'smile',my=y+18*s;if(m=='smile')g.arc(x,my-2*s,8*s,.15*PI,.85*PI);else if(m=='calm'){g.moveTo(x-6*s,my+3*s);g.lineTo(x+6*s,my+3*s)}else if(m=='oh'){g.ellipse(x,my+6*s,6*s,9*s,0,0,TAU);g.fillStyle=P.ink;g.fill()}else g.arc(x,my+12*s,8*s,1.15*PI,1.85*PI);g.stroke()}
// ---------- Hintergründe
function stars(t,n=130,a=1,ymax=700){for(let i=0;i<n;i++){g.globalAlpha=a*(.35+.6*Math.abs(Math.sin(t*(.4+rnd(i+9))+i)));O(rnd(i)*W,rnd(i+500)*ymax,1.2+rnd(i+77)*2.6,'#fff')}g.globalAlpha=1}
function cloud(x,y,s,c){g.save();g.translate(x,y);g.scale(s,s);g.beginPath();for(const[a,b,r]of[[-80,8,42],[-30,-18,58],[38,-8,50],[86,12,36]]){g.moveTo(a+r,b);g.arc(a,b,r,0,TAU)}g.roundRect(-120,8,240,42,21);g.fillStyle=c;g.fill();g.restore()}
function hills(t,c,y,amp,sp,seed){g.beginPath();g.moveTo(0,H);for(let x=0;x<=W;x+=24)g.lineTo(x,y+Math.sin(x/310+seed+t*sp)*amp+Math.sin(x/140+seed*3+t*sp)*amp*.35);g.lineTo(W,H);g.fillStyle=c;g.fill()}
function skyline(t,c,base,hm,seed,wx=false,sp=0){const off=t*sp;for(let i=-1;i<18;i++){const w=70+rnd(i+seed)*70,h=hm*(.35+.65*rnd(i*3+seed)),x=i*118-off%118;R(x,base-h,w,h+300,[10,10,0,0],c);if(rnd(i+seed*7)>.6)L([[x+w/2,base-h],[x+w/2,base-h-45]],c,6);if(wx)for(let a=0;a<3;a++)for(let b=0;b<h/34-1;b++)if(rnd(i*31+a*7+b*13+seed)>.6){g.globalAlpha=.55;R(x+14+a*(w-28)/3,base-h+18+b*34,11,15,3,P.yel);g.globalAlpha=1}}}
function vign(){const q=g.createRadialGradient(W/2,H/2,520,W/2,H/2,1180);q.addColorStop(0,'#0000');q.addColorStop(1,'#0a042866');g.fillStyle=q;g.fillRect(0,0,W,H)}
function dust(t,c,n=26){for(let i=0;i<n;i++){g.globalAlpha=.12+.2*rnd(i+3);O((rnd(i)*W+t*(8+20*rnd(i+1)))%W,(rnd(i+40)*H-t*(6+14*rnd(i+2))+H*20)%H,3+7*rnd(i+8),c)}g.globalAlpha=1}
// ---------- Figuren & Bauten
function shade(hex,k){const n=parseInt(hex.slice(1),16),f=v=>Math.round(cl(k<0?v*(1+k):v+(255-v)*k,0,255));return`rgb(${f(n>>16)},${f(n>>8&255)},${f(n&255)})`}
// Gebäude, dessen Kopf um u ausgelenkt ist
function tower(x,y,w,fl,fh,col,u,t,o={}){const h=fl*fh,s=k=>u*Math.pow(k,1.35),dk=shade(col,-.28),n=fl;const xl=[],xr=[];const drop=k=>-(u*u/(2.6*h))*k;
 for(let i=0;i<=n;i++){const k=i/n,X=x+s(k),Y=y-h*k-drop(k);xl.push([X-w/2,Y]);xr.push([X+w/2,Y])}
 F([...xl,...xr.slice().reverse()],col);F([...xr.map(p=>[p[0]-w*.17,p[1]]),...xr.slice().reverse()],dk);
 const top=x+s(1),ty=y-h-drop(1);R(top-w/2-9,ty-14,w+18,24,8,shade(col,.25));
 const nw=o.nw||Math.max(2,Math.round(w/48)),every=o.every||1;for(let i=0;i<n;i+=every){const k=(i+.5)/n;if(o.face&&k>o.fk-.5*o.fs*62/h&&k<o.fk+.5*o.fs*80/h)continue;if(i==0&&!o.nodoor){const X=x+s(k);R(X-w*.09,y-Math.min(fh*.85,60),w*.18,Math.min(fh*.85,60),[8,8,0,0],shade(col,-.55));continue}
  for(let j=0;j<nw;j++){const X=x+s(k)-w/2+w*(j+.5)/nw,Y=y-h*k-drop(k),ww=w/nw*.5,hh=fh*every*.5;R(X-ww/2,Y-hh/2,ww,hh,4,rnd(i*17+j*5+(o.seed||1))>.32?(o.win||'#ffe08a'):shade(col,-.42))}}
 if(o.crack>0){g.globalAlpha=cl(o.crack);for(const[a,b]of[[-.3,.2],[.12,.38],[-.32,.5]]){const X=x+s(b)+a*w,Y=y-h*b;L([[X,Y],[X+16,Y-22],[X+2,Y-38],[X+24,Y-66]],P.ink,6)}g.globalAlpha=1}
 if(o.face){const k=o.fk;eyes(x+s(k),y-h*k-8*o.fs,o.fs,t,o.face)}
 if(o.ant){L([[top,ty-10],[top+u*.05,ty-70]],shade(col,.25),7);O(top+u*.05,ty-74,8,(t%1.4)<.7?P.cor:'#7a2440')}
 return[top,ty]}
// Ein-Geschoss-Rahmen: Decke = Masse, Stützen = Feder (beidseits eingespannt)
function frame(x,y,w,h,u,o={}){const cw=o.cw||20,sh=o.sh||80,cc=o.cc||P.blu;for(const d of[-1,1]){const p=[];for(let i=0;i<=24;i++){const s=i/24;p.push([x+d*(w/2-34)+u*(3*s*s-2*s*s*s),y-h*s])}g.save();g.beginPath();g.rect(0,0,W,y);g.clip();L(p,shade(cc,-.35),cw+9);L(p,cc,cw);g.restore();R(x+d*(w/2-34)-34,y-10,68,22,8,'#fff9')}
 R(x-w/2+u,y-h-sh+7,w,sh,18,'#0003');R(x-w/2+u,y-h-sh,w,sh,18,o.col||P.ora);R(x-w/2+u+14,y-h-sh+10,w-28,12,6,'#fff5');if(o.face)eyes(x+u,y-h-sh*.56,o.fs||1.25,o.t,o.face);if(o.lab)T(o.lab,x+u,y-h-sh/2+4,sh*.62,P.ink)}
function fox(x,y,s,t,o={}){const c='#ff8b3d',d='#e56a24';G(x,y,s,()=>{const b=Math.sin(t*2.4)*3,wag=Math.sin(t*5)*.18;
 g.save();g.translate(34,-28);g.rotate(.5+wag);g.beginPath();g.moveTo(0,0);g.bezierCurveTo(50,10,95,-30,70,-100);g.bezierCurveTo(40,-80,0,-60,0,0);g.fillStyle=d;g.fill();g.beginPath();g.moveTo(79,-58);g.lineTo(70,-100);g.lineTo(46,-77);g.quadraticCurveTo(64,-72,79,-58);g.fillStyle='#fff';g.fill();g.restore();
 if(o.sit){L([[-14,-14],[20+(o.leg||0)*.4,-6],[26+(o.leg||0),34]],d,19);L([[8,-14],[36+(o.leg||0)*.4,-4],[42+(o.leg||0),36]],c,19)}else{R(-34,-20,28,24,10,d);R(8,-20,28,24,10,d)}
 R(-38,-98+b,76,92-b,36,c);O(0,-46+b,24,'#ffe9cf',34);
 const ar=o.wave?-2.3+Math.sin(t*9)*.35:o.arm??.6;g.save();g.translate(30,-74+b);g.rotate(ar);R(-9,0,19,50,9,d);g.restore();g.save();g.translate(-30,-74+b);g.rotate(o.arm2??-.35);R(-10,0,19,48,9,d);g.restore();
 g.translate(0,-128+b);g.rotate((o.tilt||0)+Math.sin(t*1.3)*.03);
 for(const q of[-1,1]){F([[q*50,-6],[q*52,-70],[q*12,-42]],c);F([[q*44,-18],[q*46,-54],[q*22,-38]],'#5a2a2a')}
 O(0,0,56,c,46);g.beginPath();g.moveTo(-55,6);g.quadraticCurveTo(-30,0,0,14);g.quadraticCurveTo(30,0,55,6);g.quadraticCurveTo(36,46,0,48);g.quadraticCurveTo(-36,46,-55,6);g.fillStyle='#fff6e8';g.fill();
 O(0,22,8,P.ink,6);const bl=(t%4.1)<.13;for(const q of[-1,1]){if(bl)L([[q*24-7,0],[q*24+7,0]],P.ink,4);else{O(q*24,0,8,P.ink,10);O(q*24+3,-4,3,'#fff')}O(q*38,16,8,'#ff9c8a88',5)}
 g.beginPath();g.arc(0,27,8,.1*PI,.9*PI);g.strokeStyle=P.ink;g.lineWidth=3.5;g.stroke();
 g.beginPath();g.ellipse(0,-22,48,42,0,PI,TAU);g.fillStyle=P.yel;g.fill();R(-60,-28,120,13,7,'#ffb21f');R(-8,-66,16,42,8,'#ffdf7a')})}
function formula(x,y,s,k=1,pulse=0){ // ω = √(k/m)
 G(x,y,s*k*(1+pulse*.05),()=>{T('ω',-232,8,170,P.yel);T('=',-104,4,130,'#fff');T('k',134,-66,122,P.blu);L([[62,4],[198,4]],'#fff',9);T('m',130,68,140,P.ora);L([[-30,22],[-4,4],[26,142],[60,-160],[222,-160]],'#fff',11)})}
function note(x,y,s,c,a){G(x,y,s,()=>{O(-9,20,11,c,9);L([[1,18],[1,-26],[20,-16]],c,6)},.1,a)}
// ---------- Physik: Bodenbewegung 1 Hz, Relativverschiebung w'' + 2ζωw' + ω²w = -z''
const Zq=7,simDt=1/240;function sim(f,z,t0,t1){const w0=TAU*f,a=[0];let u=0,v=0;for(let i=0;i<(t1-t0)/simDt;i++){const t=i*simDt,ac=Zq*TAU*TAU*Math.sin(TAU*t)*cl(t);v+=(ac-2*z*w0*v-w0*w0*u)*simDt;u+=v*simDt;a.push(u)}return t=>a[Math.round(cl(t-t0,0,t1-t0-.1)/simDt)]||0}
const S6=C.s6a.start+.9,E6=C.s7a.start+2,bld=[[3.33,.03],[1,.022],[.33,.03]].map(q=>sim(q[0],q[1],S6,E6));
const ground=t=>t<S6?0:Zq*Math.sin(TAU*(t-S6))*cl(t-S6);
// ================= SZENEN
function s1(t){const dk=seg(t,at('s1c',.12),.8)*(1-seg(t,at('s1c',.5),.9));g.fillStyle=grad(['#140d3d','#3b1f78','#a63d8f','#ff8f6b']);g.fillRect(0,0,W,H);stars(t);glow(1500,230,330,'#fff1c4',.5);O(1500,230,84,'#fff1cf');O(1476,212,15,'#f1d9a4');O(1522,252,22,'#f1d9a4');O(1530,205,9,'#f1d9a4');
 cloud(300+t*14,250,1.2,'#ffffff18');cloud(1150+t*9,370,.9,'#ffffff14');skyline(t,'#4a2582',860,430,3,false,5);skyline(t,'#351b69',900,330,8,true,9);
 const z=1+.07*sm(t/18);g.save();g.translate(W/2,880);g.scale(z,z);g.translate(-W/2,-880);
 g.fillStyle='#1c1145';g.fillRect(-200,900,W+400,400);const da=seg(t,at('s1b',.5),2),amp=6+da*56+dk*26,w=TAU/1.6,sh=dk*Math.sin(t*50)*5;
 tower(430,905,190,7,62,'#27a7b8',Math.sin(t*3.1)*4*(1+da*.6),t,{seed:4,fk:.76,fs:1.5,face:{lx:da,mood:da>.5?'oh':'smile',ph:1}});
 const u=Math.sin(w*t)*amp;const[tx,ty]=tower(960+sh,905,250,9,67,dk>.4?'#e0465c':'#ff6f61',u,t,{seed:2,ant:1,crack:dk,fk:.78,fs:2,face:{mood:dk>.4?'sad':da>.3?'smile':'calm',wide:dk>.4,lx:Math.cos(w*t)*da}});
 tower(1470,905,210,5,64,'#7b5cf0',Math.sin(t*4+1)*4,t,{seed:9,fk:.72,fs:1.6,face:{lx:-da,mood:da>.5?'oh':'smile',ph:2.2}});
 if(da>0)for(let i=0;i<7;i++){const q=(t*.45+i/7)%1;note(tx+(rnd(i)-.5)*420+Math.sin(q*6+i)*24,ty+60-q*260,1.5,[P.yel,P.teal,'#fff'][i%3],Math.sin(q*PI)*da*(1-dk))}
 if(dk>0)for(let i=0;i<22;i++){const q=(t*.8+rnd(i))%1;g.globalAlpha=dk*(1-q);O(960+(rnd(i+5)-.5)*420,330+q*600,5+rnd(i+2)*11,i%2?'#ffb1a0':'#6a3050')}g.globalAlpha=1;fox(1225,905,1.15,t,{tilt:-.12});g.restore();
 const q=seg(t,at('s1a',.35),.5)*(1-seg(t,at('s1b',.05),.5));if(q>0)G(960,150+Math.sin(t*2)*8,q,()=>{glow(0,0,170,P.yel,.6);T('?',0,8,190,P.yel)});
 g.fillStyle=`rgba(140,0,40,${dk*.25})`;g.fillRect(0,0,W,H);const fo=seg(t,at('s1c',.72),.4);if(fo>0){g.fillStyle=`rgba(18,10,58,${fo*.72})`;g.fillRect(0,0,W,H);glow(960,540,620,'#8a5cf6',fo*.6);formula(960,540,1.35,pop(t,at('s1c',.78),1))}}
function title(t0){return t=>{g.fillStyle=grad(['#ff7a5c','#ff4f79','#8a2fa8'],0,0,W,H);g.fillRect(0,0,W,H);for(let i=0;i<9;i++){g.globalAlpha=.07;O(960,540,140+i*130+(t-t0)*60,'#fff')}g.globalAlpha=1;const ws=['Warum','Gebäude','tanzen'];const sz=145;g.font=`800 ${sz}px B`;const wd=ws.map(w=>tw(w,sz)),gap=48;let x=960-(wd.reduce((a,b)=>a+b)+2*gap)/2;ws.forEach((w,i)=>{const k=pop(t,t0+.35+i*.16,.9),a=i==2?Math.sin(t*5)*.06:0;G(x+wd[i]/2,470,k,()=>{T(w,5,18,sz,'#4a0f5e66');T(w,0,8,sz,i==2?P.yel:'#fff')},a);x+=wd[i]+gap});pill('Baudynamik  ·  Folge 1',960,650,P.cream,pop(t,t0+.95,.7),48);fox(960,1010,1.5,t,{wave:1})}}

// ---------- Einordnung: Bauingenieurwesen -> Statik/Dynamik -> Lasten
function icon(k,t){if(k==0){for(let i=0;i<3;i++)L(Array.from({length:15},(_,j)=>[-70+j*10,-30+i*34+Math.sin(j*.9+t*3+i)*9]),'#fff',11)}
 if(k==1){R(-78,-48,156,74,22,'#fff');for(let i=0;i<3;i++)R(-62+i*44,-34,34,28,6,'#ff8a3c');for(const x of[-44,44])O(x,32,13,P.ink);L([[-84,50],[84,50]],'#fff',8)}
 if(k==2){[['#7fdc6a',-60],['#c98b4f',-28],['#9a6237',4],['#6b4226',36]].forEach(([c,y])=>R(-70,y,140,30,6,c));O(-30,20,9,'#d9b48a');O(28,50,11,'#a98a6a')}
 if(k==3)for(let r=0;r<4;r++)for(let j=0;j<3;j++)R(-72+j*50-(r%2)*18,40-r*30,44,24,5,r%2?'#fff':'#ffe0d6');
 if(k==4){L([[-120,40],[120,40]],'#fff',14);for(const x of[-52,52])L([[x,70],[x,-78]],'#fff',14);const q=x=>-78+Math.pow((x)/52,2)*88;L(Array.from({length:21},(_,i)=>{const x=-52+i*5.2;return[x,10-88*Math.pow(x/52,2)]}),'#fff',6);L([[-52,-78],[-120,36]],'#fff',6);L([[52,-78],[120,36]],'#fff',6);for(const x of[-26,0,26])L([[x,10-88*Math.pow(x/52,2)],[x,38]],'#fff',4)}}
function sA(t){const c0=C.sAc.start-.35,d0=C.sAd.start-.35;
 if(t<c0){g.fillStyle=grad(['#0f2a6b','#2a63c9','#59c3e8']);g.fillRect(0,0,W,H);stars(t,70,.5,520);cloud(-250+t*12,420,1.1,'#fff5');cloud(1450+t*8,460,1.2,'#fff4');const k=seg(t,C.sAb.start-.2,.9);
  // kleiner Planet mit Bauwerken
  g.save();g.translate(960,1710+k*480);g.rotate(-.10+(t-C.sAa.start)*.035);O(0,0,1080,'#8fe0ff22');O(0,0,960,'#2f9e74');O(0,0,925,'#4dbd86');O(0,0,840,'#3aa877');
  const put=(a,fn)=>{g.save();g.rotate(a);g.translate(0,-945);fn();g.restore()};for(let i=0;i<26;i++)put(-1.2+i*.105+rnd(i)*.04,()=>{R(-5,-34,10,38,3,'#7a5236');O(0,-52,26+rnd(i)*10,'#2c8d68')});
  put(-.5,()=>tower(0,6,150,6,50,'#ffb13d',4*Math.sin(t*2),t,{seed:3,fk:.75,fs:1.2,face:{}}));put(-.29,()=>tower(0,6,170,9,50,'#ff6f61',5*Math.sin(t*1.6),t,{seed:5,ant:1,fk:.8,fs:1.4,face:{ph:1}}));put(.0,()=>fox(0,4,1.35,t,{wave:1}));put(.27,()=>{L([[0,8],[0,-420]],P.yel,20);L([[-90,-420],[260,-420]],P.yel,18);L([[0,-480],[250,-420]],'#fff8',5);L([[0,-480],[-90,-420]],'#fff8',5);R(-110,-420,60,54,6,'#6d3f8c');const y=-250+Math.sin(t*1.5)*50;L([[190,-415],[190,y]],'#fff',4);R(150,y,80,34,5,P.cor)});put(.55,()=>tower(0,6,160,5,50,'#8a6bf5',4*Math.sin(t*2.6),t,{seed:8,fk:.7,fs:1.2,face:{ph:2}}));g.restore();
  G(960,210,pop(t,at('sAa',.12),.8)*(1-k),()=>{T('Bauingenieurwesen',4,8,140,'#0f2a6b88');T('Bauingenieurwesen',0,0,140,'#fff')});
  const z=seg(t,at('sAb',.52),.9);[['Wasser','#22a7e0',.2],['Verkehr','#ff8a3c',.27],['Baugrund','#4d3a8f',.34],['Baustoffe','#e0465c',.42]].forEach(([l,c,f],i)=>{const p=pop(t,at('sAb',f),.6);G(300+i*330+z*165,lerp(430,300,z)+Math.sin(t*2+i)*8,p*lerp(1,.72,z),()=>{O(0,8,128,'#0003');O(0,0,128,c);icon(i,t);pill(l,0,170,'#fff',1,46)},0,lerp(1,.55,z))});
  const p=pop(t,at('sAb',.5),.8);if(p>0){const X=lerp(1620,960,z),Y=lerp(430,640,z);glow(X,Y,420*z,P.yel,.6*z);G(X,Y,p*lerp(1,1.45,z),()=>{O(0,8,128,'#0003');O(0,0,128,'#12a594');icon(4,t);pill('Konstruktiver Ingenieurbau',0,170,P.yel,z,46)})}return}
 if(t<d0){const k=pop(t,at('sAc',.12),.7),k2=pop(t,at('sAc',.55),.7),dy=seg(t,at('sAc',.55),1);g.fillStyle=grad(['#1f4fa3','#5aa7e6']);g.fillRect(0,0,960,H);g.fillStyle=grad(['#a3286f','#ff7a5c']);g.fillRect(960,0,960,H);dust(t,'#fff',24);g.fillStyle='#123066';g.fillRect(0,910,960,200);g.fillStyle='#5c1450';g.fillRect(960,910,960,200);R(952,0,16,H,0,'#fff');
  tower(480,912,230,7,58,'#3fc6d8',0,t,{seed:4,fk:.76,fs:1.9,face:{mood:'calm'}});G(480,470-(1-k)*200,k,()=>{R(-90,-70,180,72,14,'#e9eef7');T('10 t',0,-30,50,P.ink)});
  tower(1440,912,230,7,58,'#ffc83d',dy*78*Math.sin(t*4.2),t,{seed:6,fk:.76,fs:1.9,face:{mood:dy>.4?'oh':'calm',wide:dy>.4}});if(dy>0)for(let i=0;i<4;i++){const q=(t*.9+i*.27)%1;g.globalAlpha=dy*Math.sin(q*PI);L([[1010+q*200,560+i*60],[1120+q*200,560+i*60]],'#fff',10)}g.globalAlpha=1;
  pill('Statik',480,150,'#fff',k,84);pill('Dynamik',1440,150,P.yel,k2,84);const a=seg(t,at('sAc',.25),.4),b=seg(t,at('sAc',.72),.4);g.globalAlpha=a;T('Alles steht still',480,270,56,'#fff','center',600);g.globalAlpha=b;T('Alles bewegt sich',1440,270,56,'#fff','center',600);g.globalAlpha=1;return}
 g.fillStyle=grad(['#22115c','#5a2a9c','#d0568f'],0,0,W,H);g.fillRect(0,0,W,H);dust(t,'#ffd9f0',30);
 [['Wind','#2f8fe0',0],['Erdbeben','#e0573c',.09],['Züge','#12a594',.18],['Fußgänger','#d99a14',.27]].forEach(([l,c,f],i)=>{const k=pop(t,at('sAd',f),.7);G(285+i*450,400+Math.sin(t*1.7+i)*8,k,()=>{R(-195,-222,390,460,40,'#0003');R(-195,-230,390,460,40,c);g.save();g.beginPath();g.roundRect(-195,-230,390,460,40);g.clip();
  if(i==0){for(let j=0;j<4;j++){const q=(t*.7+j*.3)%1;g.globalAlpha=Math.sin(q*PI);L([[-190+q*210,-140+j*52],[-90+q*210,-140+j*52]],'#fff',10)}g.globalAlpha=1;tower(90,110,90,5,42,'#ffe0a6',24*Math.sin(t*3),t,{seed:3,nw:2})}
  if(i==1){const z=6*Math.sin(t*17);tower(z,60,120,3,44,'#ffe0a6',10*Math.sin(t*9),t,{seed:3,nw:3});R(-200+z,60,400,60,0,'#6b2418');L([[-20+z,62],[10+z,80],[-14+z,96],[16+z,120]],'#ffc56b',7)}
  if(i==2){const x=((t*150)%560)-280,s=y=>10*Math.exp(-Math.pow((y-x)/90,2));L(Array.from({length:21},(_,j)=>{const X=-200+j*20;return[X,40+s(X)*1.6]}),'#fff',14);for(const X of[-110,110])L([[X,48],[X,130]],'#fff9',14);R(x-90,-50+16,180,62,20,P.yel);for(let j=0;j<4;j++)R(x-76+j*40,-22,30,22,5,P.ink);R(-200,120,400,20,0,'#0b7a6e')}
  if(i==3){L(Array.from({length:21},(_,j)=>{const X=-200+j*20;return[X,60+14*Math.cos(X/130)*Math.sin(t*6)]}),'#fff',14);for(let j=0;j<4;j++){const X=-135+j*90,b=14*Math.cos(X/130)*Math.sin(t*6),h=Math.abs(Math.sin(t*3+j*.2))*12;O(X,-62+b-h,20,['#5a2a9c','#e0465c','#1f6fbf','#12806f'][j]);R(X-17,-40+b-h,34,54,14,['#5a2a9c','#e0465c','#1f6fbf','#12806f'][j]);const sw=12*Math.sin(t*6+j);L([[X,12+b-h],[X-sw,50+b]],P.ink,9);L([[X,12+b-h],[X+sw,50+b]],P.ink,9)}}
  g.restore();T(l,0,184,60,'#fff')})});
 const k=seg(t,at('sAd',.4),.8);if(k>0){g.save();g.globalAlpha=k;R(90,740,1740,250,40,'#0005');T('Kraft',200,865,46,'#ffffffcc','center',600);T('Zeit',1755,865,46,'#ffffffcc','center',600);const p=[];const n=Math.round(260*k);for(let i=0;i<=n;i++){const x=i/260,q=x*22-t*3;p.push([290+x*1370,865+(Math.sin(q)*38+Math.sin(q*2.3+1)*24+Math.sin(q*4.1)*14)])}L([[290,865],[1660,865]],'#fff4',4);g.globalAlpha=k*.25;L(p,P.yel,28);g.globalAlpha=k;L(p,P.yel,9);g.restore()}}
// ---------- Fahrplan der Reihe
const ST=[[250,800,'Eigenfrequenz',P.yel],[610,560,'Dämpfung',P.cor],[960,790,'Wind & Maschinen',P.teal],[1310,520,'Viele Stockwerke',P.blu],[1670,730,'Erdbebensicher',P.grn]];
function road(u){const n=ST.length-1,i=Math.min(n-1,Math.floor(u*n)),f=u*n-i,e=f*f*(3-2*f);return[lerp(ST[i][0],ST[i+1][0],f),lerp(ST[i][1],ST[i+1][1],e)]}
function stIcon(i,t){if(i==0){const u=13*Math.sin(t*4);for(const d of[-30,30])L(Array.from({length:13},(_,j)=>{const q=j/12;return[d+u*(3*q*q-2*q*q*q),46-68*q]}),'#1f5fc4',9);R(-46+u,-50,92,30,7,P.ora);L([[-52,48],[52,48]],P.ink,7)}if(i==1){damper(-62,32,62,-32,'#7a2440',.62)}if(i==2){for(let j=0;j<3;j++)L(Array.from({length:12},(_,q)=>[-60+q*10.5,-28+j*28+Math.sin(q*.8-t*5+j)*7]),P.ink,8)}if(i==3)tower(0,58,58,5,22,'#fff4dc',12*Math.sin(t*3),t,{seed:3,nw:2,nodoor:1});if(i==4){const p=[];for(let q=0;q<=40;q++){const x=q/40;p.push([-68+x*136,Math.sin(x*42+t*8)*44*Math.exp(-Math.pow((x-.5)*3.6,2))])}L(p,P.ink,8)}}
function sB(t){g.fillStyle=grad(['#0b3b5e','#168a8f','#8fe0a8'],0,0,W,H);g.fillRect(0,0,W,H);dust(t,'#e2fff0',30);hills(t,'#0f6f78',760,60,.05,2);hills(t,'#0c5866',900,40,.08,5);
 G(960,150,pop(t,at('sBa',.02),.8),()=>{T('Unsere Reise',4,7,120,'#0b3b5e88');T('Unsere Reise',0,0,120,'#fff')});
 const q=seg(t,C.sBa.start-.1,1.9);const p=[];for(let i=0;i<=160*q;i++)p.push(road(i/160));if(p.length>1){L(p,'#0b3b5e',52);L(p,'#fff4dc',38);g.setLineDash([26,26]);L(p,'#c9a45c',6);g.setLineDash([])}
 const op=[at('sBa',.42),at('sBb',.1),at('sBb',.32),at('sBb',.6),at('sBb',.8)];const cur=op.reduce((a,o,i)=>t>=o?i:a,-1),fin=t>C.sBc.start-.2;
 ST.forEach(([x,y,l,c],i)=>{const a=pop(t,C.sBa.start+.25+i*.28,.7),o=pop(t,op[i],.7),hot=!fin&&cur==i?1:fin&&i==0?1:0;if(hot)glow(x,y,210+Math.sin(t*5)*12,c,.7);G(x,y,a*(1+.1*hot),()=>{O(0,8,96,'#0004');O(0,0,96,'#fff');O(0,0,84,o>0?c:'#9fb7bd');if(o>0)G(0,0,o,()=>stIcon(i,t));else T(String(i+1),0,8,96,'#fff')});pill(`${i+1}  ${l}`,x,y+150,i==0?P.yel:'#fff',o,42)});
 const f=road(0);if(t>at('sBa',.5)){const k=pop(t,at('sBa',.5),.7);pill('Heute!',250,600,P.cor,k*(1+.04*Math.sin(t*6)),54,'#fff')}G(960,985,seg(t,C.sBc.start,.5),()=>{});if(fin)fox(630,1015,1.3*pop(t,C.sBc.start-.1,.7)+.001,t,{wave:1})}
const T2=2.35;function s2(t){const b0=at('s2b',.05);g.fillStyle=grad(['#3fc1e8','#8fe3ee','#fff0c2']);g.fillRect(0,0,W,H);glow(1560,210,420,'#fff6c8',.9);O(1560,210,92,'#fff3b0');cloud(1180+t*6,150,.8,'#fffd');cloud(1330+t*5,420,.9,'#fff9');hills(t,'#7ed6a5',760,46,0,1);hills(t,'#4dbd86',850,34,0,4);g.fillStyle='#2f9e74';g.fillRect(0,925,W,200);
 for(const[x,s]of[[210,1.25],[1700,1.4],[1490,.85]]){R(x-13*s,925-150*s,26*s,150*s,8,'#8a5a3c');O(x,925-205*s,92*s,'#2f9e74');O(x-28*s,925-235*s,62*s,'#45b98a')}
 L([[600,940],[720,250],[840,940]],'#6d3f8c',24);L([[1080,940],[1200,250],[1320,940]],'#6d3f8c',24);L([[690,250],[1230,250]],'#8a5cb0',28);
 const n=(t-b0)/T2,am=t<b0?.13+.05*Math.sin(t*1.9):lerp(.13,.95,sm(n/5.2)),th=-am*Math.cos(TAU*(t-b0)/T2+(t<b0?Math.sin(t*2.3)*.8*(1-seg(t,b0-1,1)):0)),l=520,px=960,py=262;
 if(t>b0)for(let i=1;i<26;i++){const q=t-i*.022,a2=lerp(.13,.95,sm((q-b0)/T2/5.2)),h2=-a2*Math.cos(TAU*(q-b0)/T2);g.globalAlpha=.1*(1-i/26)*am;O(px+Math.sin(h2)*(l-40),py+Math.cos(h2)*(l-40),62,'#fff')}g.globalAlpha=1;
 g.save();g.translate(px,py);g.rotate(-th);L([[-64,0],[-58,l]],P.ink,7);L([[64,0],[58,l]],P.ink,7);R(-86,l-4,172,22,9,'#c4693c');fox(0,l-2,1.18,t,{sit:1,leg:-Math.sin(TAU*(t-b0)/T2)*22*cl(am*2),arm:-2.5,arm2:2.5});g.restore();
 // Wolke pustet: erst wahllos, dann im Takt (kurz nach dem linken Umkehrpunkt)
 let ph;if(t<b0){ph=((t*.83)%1)}else ph=((t-b0)/T2)%1;const pf=t<b0?Math.max(0,1-Math.abs(ph-.3)*6):cl(1-Math.abs(ph-.13)*7);G(330,500+Math.sin(t*1.6)*10,1.45+pf*.08,()=>{cloud(0,0,1,'#fff');eyes(26,0,1.5,t,{lx:1,mood:pf>.2?'oh':'smile'})});for(let i=0;i<5;i++){const q=cl(ph*2.4-i*.05);g.globalAlpha=(t<b0?.4:.95)*Math.sin(q*PI)*(t<b0&&ph>.5?0:1);L([[500+q*170,470+i*24],[580+q*190,470+i*24]],'#fff',9)}g.globalAlpha=1;
 if(t<b0)pill('irgendwann',430,240,'#fff',pop(t,at('s2a',.45),.6)*(1-seg(t,b0-.4,.3)),46);else{pill('im Takt!',430,240,P.yel,pop(t,b0+.3,.6)*(1+pf*.12),56);}
 }
function blueprint(t,a='#123a6b',b='#1d6fa3'){g.fillStyle=grad([a,b],0,0,W,H);g.fillRect(0,0,W,H);g.globalAlpha=.09;for(let x=(t*6)%60;x<W;x+=60)L([[x,0],[x,H]],'#fff',2);for(let y=0;y<H;y+=60)L([[0,y],[W,y]],'#fff',2);g.globalAlpha=1;dust(t,'#bfe9ff')}
function floor(y,c='#0c2850'){g.fillStyle=c;g.fillRect(0,y,W,H-y);g.fillStyle='#ffffff22';g.fillRect(0,y,W,8)}
function s3(t){blueprint(t);floor(900);const m=seg(t,at('s3a',.55),1.3),b=seg(t,at('s3b',.1),.6),c0=at('s3c',.02),k=seg(t,c0,.5),u=k*120*Math.sin(TAU*(t-c0)/3)*(1-.0*m)+Math.sin(t*2)*4*(1-k),x=lerp(960,700,seg(t,at('s3c',0)-.2,1)),w=520,h=370;
 glow(x,600,620,'#69c8ff',.35);
 if(m<1){g.save();g.globalAlpha=1-m;const q=m*70;R(x-w/2+22-q,900-h,w-44+2*q,h,10,'#ffd9a0');for(const d of[-1,1])R(x+d*140-52+d*q,690,104,100,10,'#5bc5ea');R(x-46,745,92,155,[12,12,0,0],'#a4503a');F([[x-w/2-40,900-h],[x,900-h-230-q*2],[x+w/2+40,900-h]],'#d8453f');R(x+110,900-h-190-q*2,48,110,6,'#8f3a3a');g.restore()}
 g.globalAlpha=m;const bp=b*(1+.05*Math.sin(t*6)*(1-k));frame(x,900,w,h,u,{sh:80+b*50,col:P.ora,cc:P.blu,t,face:{mood:b>.5&&k<.5?'oh':'smile',lx:cl(u/60,-1,1)},cw:22});g.globalAlpha=1;
 if(b>0){const kk=pop(t,at('s3b',.72),.7);pill('Masse  m',x+u*0,900-h-215-0,P.ora,kk,64);for(let i=0;i<3;i++){const q=seg(t,at('s3b',.1)+i*.1,.5)*(1-seg(t,at('s3b',.6),.3));g.globalAlpha=q;const X=x-130+i*130;L([[X,900-h-250+Math.sin(t*5)*8-0],[X,900-h-175+Math.sin(t*5)*8]],'#fff',12);F([[X-24,900-h-182+Math.sin(t*5)*8],[X+24,900-h-182+Math.sin(t*5)*8],[X,900-h-148+Math.sin(t*5)*8]],'#fff')}g.globalAlpha=1}
 pill('Steifigkeit  k',x,790,P.blu,pop(t,at('s3c',.8),.7),56);
 const s=pop(t,at('s3c',.4),.8);if(s>0){G(1400,560,s,()=>{R(-330,-190,660,380,40,'#ffffff18');R(-290,-110,26,220,8,'#fff');spring(-264,0,60+u,0,7,36,P.blu,14);R(60+u,-75,150,150,22,P.ora);T('m',135+u,6,90,P.ink);T('k',-110+u/2,-90,80,P.blu);O(95+u,92,17,'#fff');O(175+u,92,17,'#fff');L([[-290,112],[300,112]],'#fff',7)});T('=',1016,560,110*s,'#fff')}
 if(t<at('s3b')-.2)fox(1400,900,1.3,t,{tilt:-.1});}
const rel=()=>at('s4a',.78);function s4(t){g.fillStyle=grad(['#2a1259','#5c1f86','#b23a8c'],0,0,W,H);g.fillRect(0,0,W,H);dust(t,'#ffd0f0',34);floor(930,'#1f0d47');const r=rel(),w=TAU/2.6,c=seg(t,at('s4c',.42),1),A=190,X=lerp(960,960,c);let u=t<r?A*seg(t,at('s4a',.12),1.4):A*Math.cos(w*(t-r)),v=t<r?0:-Math.sin(w*(t-r));const h=lerp(440,250,c),y=930;
 glow(X,700,680,'#ff7ad0',.28);L([[X,y],[X,y-h-190]],'#ffffff44',5);const top=y-h-120;
 if(c>0){const p=[],v0=170;for(let i=0;i<260;i++){const q=t-i*.018;if(q<at('s4c',.35))break;const yy=top-10-(t-q)*v0;if(yy<-20)break;p.push([X+A*Math.cos(w*(q-r)),yy])}if(p.length>1){g.globalAlpha=.25;L(p,P.yel,34);g.globalAlpha=1;L(p,P.yel,11)}O(X+u,top-6,17,'#fff')
  const z=seg(t,at('s4c',.8),.7);g.globalAlpha=z;L([[X-A,50],[X-A,top-30]],'#ffffff55',4);L([[X+A,50],[X+A,top-30]],'#ffffff55',4);T('Zeit',X-A-120,250,50,'#fff');L([[X-A-120,300],[X-A-120,440]],'#fff',7);F([[X-A-142,215-0],[X-A-98,215],[X-A-120,180]],'#fff');g.globalAlpha=1}
 frame(X,y,560,h,u,{sh:120,t,cw:24,col:P.ora,fs:1.7,face:{lx:t<r?.8:v,mood:t<r&&u>60?'sad':'smile',wide:t<r&&u>60}});
 if(t<r){const q=seg(t,at('s4a',.12),.4);g.globalAlpha=q;L([[X+u+280,y-h-60],[1522,826]],'#ffe9b8',10);g.globalAlpha=1;fox(1650,930,1.7,t,{arm2:1.25,arm:1.6,tilt:.14})}else fox(1650,930,1.7,t,{wave:t<r+1.6});
 const f=seg(t,at('s4b',0),.4);if(f>0){const yy=lerp(y-h-190,y-h+80,c);g.globalAlpha=f;arrow(X+u,yy+(c>0?0:0),-u*.95,P.blu,20);const vy=y-h+(c>0?150:70);arrow(X+u,vy,v*190,P.yel,20);g.globalAlpha=1}
 pill('Feder zieht zurück',330,190,P.blu,pop(t,at('s4b',.02),.6),50);pill('Schwung trägt weiter',330,300,P.yel,pop(t,at('s4b',.42),.6),50)}
function s5(t){const d0=C.s5d.start-.3,e0=C.s5e.start-.3;if(t<d0){g.fillStyle=grad(['#053d4a','#0b7a78','#48c79a'],0,0,W,H);g.fillRect(0,0,W,H);dust(t,'#d8ffe9');floor(900,'#04303b');
  const c=seg(t,C.s5c.start-.3,.6);const q=seg(t,C.s5a.start,.5);const T0=C.s5a.start;
  const pair=(a,o1,o2,l1,l2)=>{if(a<=0)return;g.save();g.globalAlpha=a;g.translate(0,(1-a)*50);frame(540,900,420,360,110*Math.cos(o1.w*(t-T0)),{...o1,t});frame(1380,900,420,360,110*Math.cos(o2.w*(t-T0)),{...o2,t});g.restore();};
  const b=seg(t,C.s5b.start-.1,.7),ws=TAU/1.5;const grow=pop(t,C.s5b.start+.2,.9);
  pair(1-c,{w:ws,sh:90,face:{mood:'smile'}},{w:lerp(ws,ws/2,1)*1,sh:90+120*grow,fs:1.25+.9*grow,col:shade(P.ora,-.05*0),face:{mood:b>.5?'calm':'smile'}});
  const st=pop(t,C.s5c.start+.2,.9);pair(c,{w:ws,sh:90,cw:18,face:{mood:'smile'}},{w:ws*2,sh:90,cw:18+44*st,face:{mood:'oh',wide:1}});
  const a1=pop(t,C.s5a.start+1.2,.6),a2=pop(t,C.s5a.start+1.6,.6);if(t<C.s5b.start-.1){pill('Masse  m',540,250,P.ora,a1,70);pill('Steifigkeit  k',1380,250,P.blu,a2,70)}
  else{pill(c>.5?'weich':'leicht',540,250,c>.5?P.blu:P.ora,1,60);if(c<=.5)pill('schwer  →  langsam',1380,190,P.ora,pop(t,at('s5b',.5),.6),62);else pill('steif  →  schnell',1380,250,P.blu,pop(t,at('s5c',.5),.6),62)}return}
 g.fillStyle=grad(['#1a0f4f','#3f2296','#7a3fd0'],0,0,W,H);g.fillRect(0,0,W,H);dust(t,'#e4d4ff',40);const e=seg(t,e0,.9),bt=(t*1.1)%1,pu=Math.exp(-bt*7)+.6*Math.exp(-Math.pow((bt-.24)*14,2));glow(lerp(960,480,e),500,560+pu*60,'#ff6fae',.45);
 formula(lerp(960,480,e),lerp(470,500,e),lerp(1.75,1.15,e),pop(t,at('s5d',.12),1),pu*seg(t,at('s5d',.65)));
 const lb=1-e;pill('Steifigkeit',1530,350,P.blu,pop(t,at('s5d',.33),.6)*lb,54);pill('Masse',1530,590,P.ora,pop(t,at('s5d',.5),.6)*lb,54);pill('Eigenfrequenz',400,680,P.yel,pop(t,at('s5d',.66),.6)*lb,54);
 const hb=seg(t,at('s5d',.72),.5);if(hb>0){const p=[];const y0=930;for(let i=0;i<=320;i++){const x=i/320,ph=(x*5-t*1.1)%1,q=((ph%1)+1)%1;p.push([x*W,y0-(Math.exp(-Math.pow((q-.3)*26,2))*110-Math.exp(-Math.pow((q-.37)*26,2))*55)])}g.globalAlpha=.25*hb;L(p,'#ff6fae',26);g.globalAlpha=hb;L(p,'#ff9fca',9);g.globalAlpha=1}
 if(e>0){G(1310,470,pop(t,e0+.2,.8),()=>{R(-530,-350,1060,700,48,'#00000033');R(-530,-360,1060,700,48,'#fff6e4')});const row=(f,y,fn)=>{const k=seg(t,at('s5e',f),.5);if(k>0){g.save();g.globalAlpha=k;g.translate((1-k)*40,0);fn(y);g.restore()}};
  row(.1,215,y=>{T('m',850,y,86,P.ora,'left');T('=  10 t  =  10 000 kg',950,y,62,P.ink,'left',600)});row(.3,325,y=>{T('k',850,y,86,'#2d86e0','left');T('=  1000 kN/m  =  1 000 000 N/m',950,y,54,P.ink,'left',600)});
  row(.55,500,y=>{T('ω',850,y,90,'#c78a00','left');T('=',950,y,62,P.ink,'left',600);T('1 000 000',1175,y-38,58,P.ink,'center',600);L([[1040,y],[1310,y]],P.ink,6);T('10 000',1175,y+42,58,P.ink,'center',600);L([[1000,y+4],[1012,y-4],[1026,y+72],[1038,y-78],[1320,y-78]],P.ink,7);T('=  10 rad/s',1350,y,62,P.ink,'left',600)});
  row(.72,690,y=>{const k=1+.03*Math.sin(t*10);R(840,y-65,940,130,30,P.yel);T('f = ω / 2π  ≈  1,6 Hz',1310,y+6,78*k,P.ink)})}}
function s6(t){const z=ground(t),q=cl(t-S6);g.fillStyle=grad(['#35103f','#8f2450','#f0643f','#ffc56b']);g.fillRect(0,0,W,H);glow(960,820,800,'#ffd98a',.5);skyline(0,'#6a1f4c',870,380,21);g.save();g.translate(z,0);g.fillStyle='#2a0d33';g.fillRect(-60,890,W+120,300);g.fillStyle='#4a1a4c';g.fillRect(-60,890,W+120,14);for(let i=0;i<4;i++)L(Array.from({length:60},(_,k)=>[k*34-40,960+i*32+Math.sin(k*.55-t*TAU)*7*q]),['#ff8a5c','#d9506a','#a03a6c','#6d2a62'][i],7);
 g.restore();const c=seg(t,C.s6c.start-.2,.9),zo=1+.07*c;g.save();g.translate(960,890);g.scale(zo,zo);g.translate(-960,-890);
 const u=bld.map(f=>f(t)),big=seg(t,S6+5,3);
 tower(330+z,892,230,3,72,'#29b6a8',u[0]*3,t,{seed:3,fk:.7,fs:1.7,face:{mood:'calm',lx:.9}});
 tower(1560+z,892,215,30,24,'#7c69f2',u[2],t,{seed:6,every:2,ant:1,fk:.86,fs:1.8,face:{mood:'calm',lx:-.9},nodoor:1});
 const[tx,ty]=tower(930+z,892,235,10,45,'#ff5b61',u[1],t,{seed:5,crack:c*1,fk:.8,fs:2,face:{mood:big>.5?'oh':'smile',wide:big>.5,lx:Math.sin(TAU*t)*.7}});
 if(c>0){g.globalAlpha=c;const p=-cl(u[1]/150,-1,1);arrow(tx,ty-60,p*170,P.blu,18);arrow(tx,ty-105,-p*170,P.yel,18);g.globalAlpha=1}
 g.restore();const lab=seg(t,C.s6b.start-.4,.4)*(1-c);pill('Boden: 1 Hz',960,1030,P.cream,pop(t,at('s6a',.5),.6)*(1-c),48);
 pill('zu schnell',330,560,'#29b6a8',pop(t,at('s6b',.18),.6)*(1-c),50);pill('3,3 Hz',330,640,'#fff',pop(t,at('s6b',.05),.6)*(1-c),42);pill('zu langsam',1310,250,'#a294ff',pop(t,at('s6b',.5),.6)*(1-c),50);pill('0,3 Hz',1310,330,'#fff',pop(t,at('s6b',.4),.6)*(1-c),42);pill('1 Hz  –  Volltreffer!',770,320,P.yel,pop(t,at('s6b',.8),.7)*(1-c),52);
 pill('Feder',230,130,P.blu,pop(t,at('s6c',.03),.6),52);pill('Trägheit',505,130,P.yel,pop(t,at('s6c',.12),.6),52);const rk=pop(t,at('s6c',.8),.9);if(rk>0)G(400,330,rk*(1+.03*Math.sin(t*TAU)),()=>{T('Resonanz!',5,8,130,'#3a0d33aa');T('Resonanz!',0,0,130,'#fff')},-.05);
 g.globalAlpha=.75;T('Bewegungen stark vergrößert',W-40,H-32,28,'#fff','right',700,'N');g.globalAlpha=1}
function s7(t){const b0=C.s7b.start-.3,c0=C.s7c.start-.4;if(t<c0){g.fillStyle=grad(['#0d2f5c','#1c6e8f','#5fd0b4'],0,0,W,H);g.fillRect(0,0,W,H);dust(t,'#d6fff4');const b=seg(t,b0,.9);floor(930,'#0a2547');const on=at('s7a',.22),w=TAU/1.3,amp=t<on?170:170*Math.exp(-(t-on)*.55)+0,forced=b*70*Math.sin(TAU*(t-b0)/2.1),u=amp*Math.sin(w*(t-C.s7a.start))*(1-b)+forced;
  const x=lerp(960,960,b),h=lerp(470,330,b),y=930;glow(x,650,640,'#b6ffe9',.25);const dk=pop(t,on-.1,.7);if(dk>0){g.globalAlpha=cl(dk);damper(x-240,y-8,x+220+u,y-h+6,P.cor,1.35);g.globalAlpha=1}
  frame(x,y,600,h,u,{sh:120,t,cw:24,fs:1.7,face:{mood:t<on?'sad':'smile',wide:t<on}});pill('Dämpfung  c',1530,560,P.cor,pop(t,at('s7a',.25),.6)*(1-b),64,'#fff');fox(330,930,1.7,t,{arm:t>on?-2.4:.5});
  if(b>0){arrow(x-300+u-190,y-h-60,cl(Math.abs(forced)+60,0,150),P.grn,22);const it=[['m·ü',P.ora,'Trägheit',.12,430],['+','#fff',0,.25,630],['c·u̇',P.cor,'Dämpfung',.25,810],['+','#fff',0,.36,985],['k·u',P.blu,'Feder',.36,1150],['=','#fff',0,.52,1310],['p(t)',P.grn,'Kraft von außen',.52,1500]];const all=1+.03*Math.sin(t*4)*seg(t,at('s7b',.75));G(960,220,all,()=>{R(-770,-150,1540,320,50,'#06163acc');it.forEach(([s,c,l,f,X])=>{const k=pop(t,at('s7b',f),.6);if(k>0)G(X-960,-25,k,()=>{if(s=='c·u̇'){T('c·u',0,0,130,c);O(tw('c·u',130)/2-31,-50,11,c)}else T(s,0,0,130,c);if(l)T(l,0,118,42,'#fff','center',600)})})})}
  return}
 const s=sm((t-c0)/6);g.fillStyle=grad(['#071a3d','#12456e','#e28a6b']);g.fillRect(0,0,W,H);stars(t,110,.9,560);skyline(0,'#0d2c4f',960,300,33,true);const w=TAU/3.4,u=46*Math.sin(w*t),x=700,y=1010;g.fillStyle='#071a33';g.fillRect(0,1000,W,100);
 // stilisierter Turm aus aufgesetzten Segmenten
 const Y0=y-150,seg_=8,sh=82,off=k=>u*Math.pow(k,1.4);F([[x-150,y],[x-105,Y0],[x+105,Y0],[x+150,y]],'#1f9e93');for(let i=0;i<seg_;i++){const k0=(150+i*sh)/900,k1=(150+(i+1)*sh)/900,a=off(k0),b=off(k1),yy=Y0-i*sh;F([[x-86+a,yy],[x-112+b,yy-sh+8],[x+112+b,yy-sh+8],[x+86+a,yy]],i%2?'#2bbcae':'#25aca0');F([[x+40+a,yy],[x+58+b,yy-sh+8],[x+112+b,yy-sh+8],[x+86+a,yy]],'#168278');for(let r=0;r<2;r++)for(let j=0;j<5;j++)R(x-66+j*30+(a+b)/2-6,yy-32-r*28+0,13,15,3,rnd(i*9+j+r*3)>.3?'#ffe08a':'#0f655e')}
 const tY=Y0-seg_*sh,tu=off(.9);R(x-52+tu,tY-52,104,58,8,'#25aca0');L([[x+tu,tY-50],[x+tu*1.05,tY-120]],'#8ff0e2',9);
 // Lupe mit Kugel: läuft dem Turm eine Viertelperiode nach
 const k=pop(t,at('s7c',.3),.9);if(k>0){g.globalAlpha=cl(k);L([[x+tu+90,tY+120],[1130,330]],'#fff',7);L([[x+tu+90,tY+160],[1130,760]],'#fff',7);g.globalAlpha=1;G(1370,545,k,()=>{O(0,0,352,'#fff');g.save();g.beginPath();g.arc(0,0,334,0,TAU);g.clip();g.fillStyle=grad(['#17506b','#0d3350'],0,-340,0,340);g.fillRect(-340,-340,680,680);const bu=u*.6,ba=-95*Math.cos(w*t);g.translate(bu,0);for(const Y of[-215,250])R(-400,Y,800,24,0,'#2bbcae');for(const X of[-300,280])R(X,-340,24,700,0,'#2bbcae');for(const d of[-1,-.35,.35,1])L([[d*120,-205],[d*85+ba,20]],'#dfe9f2',6);glow(ba,75,230,P.yel,.5);O(ba,75,128,'#e9a91e');for(let i=-3;i<4;i++){g.beginPath();g.ellipse(ba,75+i*32,Math.sqrt(128*128-i*i*1024),9,0,0,PI);g.strokeStyle='#b97a0c';g.lineWidth=5;g.stroke()}O(ba-38,30,24,'#ffe08aaa',16);damper(-250,225,ba-70,170,P.cor,.8);damper(250,225,ba+70,170,P.cor,.8);g.restore()});pill('660 Tonnen',1370,945,P.yel,pop(t,at('s7c',.52),.7),64)}
 pill('Taipei 101',330,200,P.cream,pop(t,at('s7c',.12),.7),64)}
function s8(t){const b=C.s8b.start-.3,e=at('s8b',.86);if(t<b){g.fillStyle=grad(['#4b3bb0','#c65fa8','#ff9d6e','#ffe1a0']);g.fillRect(0,0,W,H);glow(960,760,820,'#fff3c0',.9);O(960,760-seg(t,C.s8a.start-1,7)*110,130,'#fff6d2');cloud(300+t*8,230,1.2,'#fff6');cloud(1450+t*6,300,1,'#fff5');skyline(t,'#a94f98',880,360,5,false,5);skyline(t,'#7a3b8c',910,240,14,true,8);g.fillStyle='#3a1d5e';g.fillRect(0,900,W,200);[[250,190,6,'#29b6a8',1.7],[540,170,9,'#ffb13d',1.2],[830,200,5,'#5a8bff',2],[1240,190,10,'#ff6f61',1.05],[1550,210,7,'#8a6bf5',1.45]].forEach(([x,w,f,c,fr],i)=>tower(x,905,w,f,58,c,16*Math.sin(t*fr*3+i),t,{seed:i+3,fk:.76,fs:1.5,face:{mood:'smile',ph:i*.7,lx:Math.sin(t+i)}}));fox(1035,905,1.4,t,{});const k=at('s8a',.3);for(let i=0;i<10;i++){const q=(t*.35+i/10)%1;note(150+i*180,480-q*300,1.4,['#fff',P.yel][i%2],Math.sin(q*PI)*seg(t,k,1))}return}
 if(t<e){g.fillStyle=grad(['#ff9a3d','#ff5d6c','#b13a8f'],0,0,W,H);g.fillRect(0,0,W,H);dust(t,'#ffe9c4',36);floor(930,'#6b1f5c');const q=pop(t,at('s8b',.36),.8),q2=pop(t,at('s8b',.52),.8),col=(x,h,cw,u,c)=>{const p=[];for(let i=0;i<=24;i++){const s=i/24;p.push([x+u*(1.5*s*s-.5*s*s*s),930-h*s])}g.save();g.beginPath();g.rect(0,0,W,930);g.clip();L(p,shade(c,-.35),cw+10);L(p,c,cw);g.restore();R(x-130+u,930-h-130,260,136,26,P.yel);eyes(x+u,930-h-80,1.7,t,{mood:'smile',ph:x});R(x-90,918,180,22,8,'#fff9')};
  G(560,930,q,()=>{g.translate(-560,-930);col(560,250,92,6*Math.sin(t*1.5),P.teal)});G(1360,930,q2,()=>{g.translate(-1360,-930);col(1360,540,26,10*Math.sin(t*1.1),P.blu)});pill('A   kurz & dick',560,440,P.cream,q,58);pill('B   lang & dünn',1360,150,P.cream,q2,58);G(960,480+Math.sin(t*2)*10,pop(t,at('s8b',.06),.8),()=>{glow(0,0,240,'#fff3c0',.6);T('?',0,12,300,'#fff')});fox(960,930,1.35,t,{tilt:.15,arm:-2.6});return}
 title(e)(t);}
function endcard(t){const e=at('s8b',.86);g.fillStyle=grad(['#1a0f4f','#7a2fa8','#ff5d6c'],0,0,W,H);g.fillRect(0,0,W,H);stars(t,90,.7,900);g.globalAlpha=1;G(960,300,pop(t,e+.2,.8),()=>T('Bis zum nächsten Mal!',0,0,140,'#fff'));pill('Folge 2: Wie bremst man ein Hochhaus?',960,470,P.yel,pop(t,e+.7,.7),54);tower(480,1090,220,7,62,'#27a7b8',38*Math.sin(t*4),t,{seed:4,fk:.76,fs:1.8,face:{mood:'smile'}});tower(1440,1090,220,7,62,'#ff6f61',-38*Math.sin(t*4),t,{seed:7,fk:.76,fs:1.8,face:{mood:'smile'}});fox(960,1050,2.1,t,{wave:1})}
const TT=C.s1c.end+.35,tl=title(TT);
const SC=[[0,s1],[TT,tl],[C.sAa.start-.45,sA],[C.sBa.start-.45,sB],[C.s2a.start-.45,s2],[C.s3a.start-.45,s3],[C.s4a.start-.45,s4],[C.s5a.start-.45,s5],[C.s6a.start-.45,s6],[C.s7a.start-.45,s7],[C.s8a.start-.45,s8],[at('s8b',.86),endcard]];
function draw(t){g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.clearRect(0,0,W,H);let i=0;while(i+1<SC.length&&t>=SC[i+1][0])i++;const q=(t-SC[i][0])/.75;
 if(i&&q<1){g.save();SC[i-1][1](t);g.restore();g.globalAlpha=1;const r=1130*sm(q);g.save();g.beginPath();g.arc(960,540,r+26,0,TAU);g.fillStyle='#fff';g.fill();g.beginPath();g.arc(960,540,r,0,TAU);g.clip();SC[i][1](t);g.restore()}else{g.save();SC[i][1](t);g.restore()}
 g.globalAlpha=1;vign();const f=Math.max(1-t/.8,(t-DUR+1)/1);if(f>0){g.fillStyle=`rgba(8,4,28,${cl(f)})`;g.fillRect(0,0,W,H)}}
window.ready=Promise.all(['600 20px B','800 20px B','700 20px N'].map(f=>document.fonts.load(f,'aäω√'))).then(()=>{if(!window.HEADLESS){const s=performance.now();(function l(){draw(((performance.now()-s)/1000)%DUR);requestAnimationFrame(l)})()}});
