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
const fnt=(q,z)=>q.b?`${z}px KB`:q.r?`${z}px KR`:`${z}px KM`;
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
const FF=[['B','baloo-2-latin-600-normal','600'],['N','nunito-latin-700-normal','700'],['KM','KaTeX_Math-Italic','normal'],['KR','KaTeX_Main-Regular','normal'],['KB','KaTeX_Main-Bold','normal'],['H','baloo-2-latin-800-normal','800']].map(([n,f,w])=>new FontFace(n,`url(fonts/${f}.woff2)`,{weight:w}));
