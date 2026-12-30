const W=globalThis.ANCHO||1080,H=globalThis.ALTO||1920,S2=2700,TAU=Math.PI*2;
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,t)=>a+(b-a)*t,pr=(t,a,b)=>cl((t-a)/(b-a));
const io=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,oc=x=>1-Math.pow(1-x,3);
const back=x=>1+2.7*Math.pow(x-1,3)+1.7*Math.pow(x-1,2);
const spr=(t,f=3.2,d=6)=>t<0?0:1-Math.exp(-d*t)*Math.cos(TAU*f*t); // rebote amortiguado
const wob=(t,f=4,d=6)=>t<0?0:Math.exp(-d*t)*Math.sin(TAU*f*t);
const kf=(t,k)=>{if(t<=k[0][0])return k[0][1];for(let i=1;i<k.length;i++)if(t<k[i][0])return lerp(k[i-1][1],k[i][1],(k[i][2]||io)(pr(t,k[i-1][0],k[i][0])));return k[k.length-1][1]};
function rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const mk=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
const P=s=>new Path2D(s);
const rgb=h=>[1,3,5].map(i=>parseInt(h.substr(i,2),16)),mix=(a,b,t)=>{a=rgb(a);b=rgb(b);return`rgb(${a.map((v,i)=>Math.round(lerp(v,b[i],t)))})`};
const INK='#2a1220',CREAM='#fff6e2';
const spr_={};let ENV;
/* ---------- arte pre-renderizado ---------- */
function clouds(seed,stops){const w=270,h=480,c=mk(w,h),x=c.getContext('2d'),im=x.createImageData(w,h),r=rng(seed),G=64,g=Array.from({length:G*G},r);
 const n=(u,v)=>{const a=Math.floor(u),b=Math.floor(v),f=u-a,k=v-b,s=f*f*(3-2*f),q=k*k*(3-2*k),i=(p,o)=>g[((o%G+G)%G)*G+((p%G+G)%G)];return lerp(lerp(i(a,b),i(a+1,b),s),lerp(i(a,b+1),i(a+1,b+1),s),q)};
 const fb=(u,v)=>{let s=0,a=.5;for(let i=0;i<5;i++){s+=a*n(u,v);u=u*2.03+7;v=v*2.03+3;a*=.5}return s};
 const C=stops.map(rgb);
 for(let y=0;y<h;y++)for(let i=0;i<w;i++){const u=i/60,v=y/60,q=fb(u,v),f=fb(u+2.2*q,v+1.6*q+9);let t=cl((f-.28)*2.3)*(.35+.65*cl(y/h*1.25));t*=C.length-1;const k=Math.min(C.length-2,Math.floor(t)),z=t-k,o=(y*w+i)*4;for(let j=0;j<3;j++)im.data[o+j]=lerp(C[k][j],C[k+1][j],z);im.data[o+3]=255}
 x.putImageData(im,0,0);const o=mk(W,H),X=o.getContext('2d');X.imageSmoothingQuality='high';X.drawImage(c,0,0,W,H);
 const R=rng(seed+5);X.globalCompositeOperation='lighter';for(let i=0;i<34;i++){const a=R()*W,b=R()*H*.8,s=12+R()*58,g=X.createRadialGradient(a,b,0,a,b,s);const cc=stops[stops.length-1];g.addColorStop(0,cc+'30');g.addColorStop(.8,cc+'22');g.addColorStop(1,cc+'00');X.fillStyle=g;X.fillRect(a-s,b-s,2*s,2*s)}
 X.globalCompositeOperation='source-over';const v=X.createRadialGradient(W/2,H*.5,500,W/2,H*.5,1250);v.addColorStop(0,'#0000');v.addColorStop(1,'#000a');X.fillStyle=v;X.fillRect(0,0,W,H);return o}
// cuerpo con volumen: relleno + sombra interior + luz de borde + brillo + textura + contorno + sticker
function body(w,h,ox,oy,path,c,o={}){const cv=mk(w,h),x=cv.getContext('2d');x.translate(ox,oy);x.lineJoin='round';const p=P(path);
 x.save();x.shadowColor=c.glow;x.shadowBlur=o.gb||70;x.lineWidth=o.st||34;x.strokeStyle=CREAM;x.stroke(p);if(o.extra)o.extra.forEach(e=>x.stroke(P(e)));x.restore();
 x.lineWidth=o.st||34;x.strokeStyle=CREAM;x.stroke(p);
 x.lineWidth=o.ol||16;x.strokeStyle=INK;x.stroke(p);
 x.save();x.clip(p);const b=o.box;let g=x.createLinearGradient(b[0],b[1],b[2],b[3]);c.fill.forEach((k,i)=>g.addColorStop(i/(c.fill.length-1),k));x.fillStyle=g;x.fillRect(-ox,-oy,w,h);
 if(o.tex)o.tex(x);
 x.filter='blur(26px)';x.strokeStyle=c.shade;x.lineWidth=o.sh||95;x.save();x.translate(-(o.dx||34),-(o.dy||20));x.stroke(p);x.restore();
 if(!o.norim){x.filter='blur(9px)';{const q=x.createLinearGradient(0,0,w*.26,0);q.addColorStop(0,'rgba(255,255,255,0)');q.addColorStop(1,c.rim);x.strokeStyle=q}x.lineWidth=16;x.save();x.translate(-9,-3);x.globalAlpha=.85;x.stroke(p);x.restore()}
 x.filter='none';if(o.hi)o.hi(x);x.restore();if(o.top)o.top(x);return cv}
function shape(x,d,f,lw=12){const p=P(d);x.lineJoin='round';x.lineWidth=lw;x.strokeStyle=INK;x.stroke(p);x.fillStyle=f;x.fill(p)}
const JP='M-92 110C-128-10-262-250-232-500C-212-690 190-705 232-520C272-300 176-70 118 110Z';
const HP='M-86 110C-120-10-320-150-300-400C-284-560-150-606-70-552C-34-588 34-588 70-552C150-606 284-560 300-400C320-150 120-10 86 110Z';
const TP='M-12-203Q0-218 12-203Q78-110 112-28Q118-8 98-3Q0 14-98-3Q-118-8-112-28Q-78-110-12-203Z';
const BP='M-478 0C-470 210-330 400 0 408C330 400 470 210 478 0Z';
function stem(x,col,col2){shape(x,'M-14-650C-20-720-70-740-96-752C-108-770-86-796-62-788C-10-770 26-730 30-650Z',col2);
 shape(x,'M-168-566C-150-664-70-690 0-690C76-690 156-664 196-566C140-548 124-590 92-596C76-556 40-540 20-590C-4-540-46-540-60-592C-92-590-120-540-168-566Z',col);
 x.strokeStyle='#ffffff77';x.lineWidth=11;x.lineCap='round';x.stroke(P('M-112-618Q-80-656-30-664'));x.stroke(P('M-66-770Q-34-756-14-722'))}
function build(){
 spr_.bg1=clouds(11,['#04180f','#0a3a22','#1c6b35','#8fd14a']);spr_.bg2=clouds(29,['#25051c','#6d1030','#d8431f','#ffb347']);
 const R=rng(4);
 spr_.jala=body(700,1080,350,860,JP,{fill:['#a5e24b','#4fb53a','#1f7a34'],glow:'#c8ff6a',shade:'#0b4a2ecc',rim:'#e6ff9a'},{box:[-200,-600,200,60],hi:x=>{x.fillStyle='#ffffffb5';x.beginPath();x.ellipse(-150,-470,17,62,.28,0,TAU);x.fill();x.beginPath();x.ellipse(-176,-355,11,20,.1,0,TAU);x.fill();x.globalAlpha=.35;x.strokeStyle='#0c5a2c';x.lineWidth=5;x.lineCap='round';[[190,-330],[204,-260],[170,-210],[-196,-250],[-196,-190],[-120,-90],[120,-90]].forEach(q=>{x.beginPath();x.moveTo(...q);x.lineTo(q[0]+4,q[1]+30);x.stroke()});x.globalAlpha=1},top:x=>stem(x,'#2f8f3a','#4f9d3b')});
 spr_.haba=body(860,1080,430,860,HP,{fill:['#ffd04a','#ff8a1f','#e33b14'],glow:'#ffb13d',shade:'#a3150fcc',rim:'#fff0a0'},{box:[-230,-560,230,80],tex:x=>{x.filter='blur(12px)';x.strokeStyle='#c22a0f99';x.lineWidth=26;x.stroke(P('M-70-560C-130-400-120-120-60 100'));x.stroke(P('M70-560C130-400 120-120 60 100'));x.strokeStyle='#fff0a077';x.lineWidth=18;x.stroke(P('M-112-520C-168-380-156-140-100 60'));x.stroke(P('M36-540C84-400 84-140 34 90'));x.filter='none'},hi:x=>{x.fillStyle='#ffffffc0';x.beginPath();x.ellipse(-212,-430,20,58,.35,0,TAU);x.fill();x.beginPath();x.ellipse(-246,-322,11,20,.1,0,TAU);x.fill()},
  top:x=>{x.save();x.translate(0,112);stem(x,'#4a9a3c','#6bb04a');x.restore();x.save();x.translate(150,-520);x.rotate(.3);for(let i=0;i<6;i++){x.save();x.rotate(i*TAU/6);shape(x,'M0-14C-44-40-40-92 0-96C40-92 44-40 0-14Z',i%2?'#ff5fa2':'#ff7db5',12);x.restore()}x.fillStyle='#ffe14d';x.beginPath();x.arc(0,0,23,0,TAU);x.lineWidth=10;x.strokeStyle=INK;x.stroke();x.fill();x.restore()}});
 const tot=(f,gl)=>body(420,420,210,310,TP,{fill:f,glow:gl,shade:'#c8641877',rim:'#fff3b8'},{box:[-60,-200,60,10],st:26,ol:12,gb:26,sh:40,dx:12,dy:8,tex:x=>{const r=rng(8);x.fillStyle='#b9601d55';for(let i=0;i<26;i++){x.beginPath();x.ellipse((r()-.5)*190,-r()*180,2+r()*6,2+r()*4,r()*3,0,TAU);x.fill()}x.fillStyle='#fff6c888';for(let i=0;i<20;i++){x.beginPath();x.arc((r()-.5)*190,-r()*180,1.5+r()*2,0,TAU);x.fill()}},hi:x=>{x.strokeStyle='#ffffffc0';x.lineWidth=9;x.lineCap='round';x.stroke(P('M-28-150Q-50-112-66-80'));x.stroke(P('M-75-60L-78-54'))}});
 spr_.tot=tot(['#ffe27a','#ffc040','#f09a2a'],'#ffe9a0');spr_.totR=tot(['#ff8a5a','#ff4a2e','#d81f22'],'#ff6a2a');
 const bowl=(x)=>{const r=rng(17);for(let i=0;i<420;i++){const a=(r()-.5)*960,b=r()*400,s=2+r()*9;x.fillStyle=r()<.5?'#1d1a2688':'#8d87a066';x.beginPath();x.ellipse(a,b,s,s*.7,r()*3,0,TAU);x.fill()}};
 spr_.bowl=body(1100,640,550,90,BP,{fill:['#7a7490','#4e4a62','#2c293b'],glow:'#0007',shade:'#15121fbb',rim:'#c9c2e6'},{box:[-300,0,300,380],tex:bowl,norim:1,extra:[],hi:x=>{x.strokeStyle='#ffffff38';x.lineWidth=16;x.lineCap='round';x.stroke(P('M-420 90Q-390 200-310 280'))}});
 {const c=mk(300,220),x=c.getContext('2d');x.translate(150,30);x.lineWidth=30;x.strokeStyle=CREAM;const p=P('M-70 0C-66 90-40 130-20 140L30 140C54 120 70 80 74 0Z');x.stroke(p);x.lineWidth=14;x.strokeStyle=INK;x.stroke(p);const g=x.createLinearGradient(-70,0,70,0);g.addColorStop(0,'#5d586f');g.addColorStop(1,'#25222f');x.fillStyle=g;x.fill(p);spr_.leg=c}
 // limon
 {const c=mk(320,320),x=c.getContext('2d');x.translate(160,160);const ci=(r,f)=>{x.fillStyle=f;x.beginPath();x.arc(0,0,r,0,TAU);x.fill()};ci(150,CREAM);ci(140,INK);ci(131,'#5fbb2f');ci(118,'#f3ffd0');for(let i=0;i<8;i++){x.save();x.rotate(i*TAU/8);const g=x.createLinearGradient(0,-10,0,-110);g.addColorStop(0,'#e4f98a');g.addColorStop(1,'#a4dc3c');x.fillStyle=g;x.beginPath();x.moveTo(0,-14);x.quadraticCurveTo(-46,-92,-30,-104);x.quadraticCurveTo(0,-114,30,-104);x.quadraticCurveTo(46,-92,0,-14);x.fill();x.strokeStyle='#ffffff99';x.lineWidth=5;x.lineCap='round';x.stroke(P('M-16-88Q-10-62-4-46'));x.restore()}spr_.lime=c}
 // hoja, semilla, brasa
 const it=(d)=>{const c=mk(160,160),x=c.getContext('2d');x.translate(80,80);d(x);return c},bl=(c,b)=>{const o=mk(260,260),x=o.getContext('2d');x.filter=`blur(${b}px)`;x.drawImage(c,50,50);return o};
 spr_.leaf=it(x=>{const d='M0 60L0 20C-30 34-58 16-50-8C-66-30-36-52-18-40C-14-66 14-66 18-40C36-52 66-30 50-8C58 16 30 34 0 20';x.lineJoin='round';x.lineWidth=20;x.strokeStyle=CREAM;x.stroke(P(d));shape(x,d,'#59c23e',9);x.strokeStyle='#1f7a34';x.lineWidth=5;x.stroke(P('M0 40L0-30M0 5L-28-12M0 5L28-12'))});
 spr_.seed=it(x=>{x.lineWidth=16;x.strokeStyle=CREAM;const d='M0-28C24-24 28 14 4 26C-22 26-26-18 0-28Z';x.stroke(P(d));shape(x,d,'#ffe9a8',8)});
 spr_.ember=it(x=>{const g=x.createRadialGradient(0,0,0,0,0,60);g.addColorStop(0,'#fff6b0');g.addColorStop(.2,'#ffb13d');g.addColorStop(.45,'#ff4a1055');g.addColorStop(1,'#ff4a1000');x.fillStyle=g;x.fillRect(-80,-80,160,160)});
 ['leaf','seed'].forEach(k=>{spr_[k+'B']=bl(spr_[k],7)});
 // papel picado
 ['#ff4f8b','#ffc531','#35c9c0','#ff7a2e','#a46bff'].forEach((c,i)=>{const o=mk(190,190),x=o.getContext('2d');x.translate(95,10);x.fillStyle=c;x.beginPath();x.moveTo(-80,0);x.lineTo(80,0);x.lineTo(80,120);for(let k=0;k<5;k++)x.quadraticCurveTo(64-k*32,168,48-k*32,120);x.closePath();x.fill();x.globalCompositeOperation='destination-out';for(let k=0;k<8;k++){x.save();x.translate(0,66);x.rotate(k*TAU/8);x.beginPath();x.ellipse(0,-30,7,16,0,0,TAU);x.fill();x.restore()}x.beginPath();x.arc(0,66,8,0,TAU);x.fill();[-60,60].forEach(a=>[24,66,106].forEach(b=>{x.beginPath();x.moveTo(a,b-11);x.lineTo(a+9,b);x.lineTo(a,b+11);x.lineTo(a-9,b);x.fill()}));spr_['pp'+i]=o});
}
/* ---------- caras ---------- */
function eye(x,ex,ey,r,e,iris,skin,side){x.save();x.translate(ex,ey);x.lineCap='round';x.lineJoin='round';
 if(e.shut){x.lineWidth=r*.28;x.strokeStyle=e.ec||INK;x.beginPath();x.arc(0,-r*.3,r*.74,Math.PI*.14,Math.PI*.86);x.stroke()}
 else if(e.happy){x.lineWidth=r*.3;x.strokeStyle=e.ec||INK;x.beginPath();x.arc(0,r*.35,r*.72,Math.PI*1.12,Math.PI*1.88);x.stroke()}
 else if(e.pain){x.lineWidth=r*.3;x.strokeStyle=INK;x.beginPath();x.moveTo(-r*.6*side,-r*.6);x.lineTo(r*.55*side,0);x.lineTo(-r*.6*side,r*.6);x.stroke()}
 else{const op=Math.max(.05,e.open),ry=r*1.16;x.beginPath();x.ellipse(0,0,r,ry*Math.max(.12,Math.min(1.12,op+.12)),0,0,TAU);x.lineWidth=r*.17;x.strokeStyle=INK;x.stroke();x.fillStyle='#fff';x.fill();x.save();x.clip();
  const px=e.lx*r*.3,py=e.ly*r*.3,ir=r*(e.tiny?.34:.74);x.fillStyle=INK;x.beginPath();x.arc(px,py,ir*1.1,0,TAU);x.fill();const g=x.createLinearGradient(0,py-ir,0,py+ir);g.addColorStop(0,mix(iris,'#000000',.55));g.addColorStop(1,iris);x.fillStyle=g;x.beginPath();x.arc(px,py,ir,0,TAU);x.fill();x.fillStyle='#150811';x.beginPath();x.arc(px,py,ir*.58,0,TAU);x.fill();
  x.fillStyle='#fff';x.beginPath();x.ellipse(px-ir*.35,py-ir*.42,ir*.34,ir*.4,-.4,0,TAU);x.fill();x.beginPath();x.arc(px+ir*.4,py+ir*.42,ir*.16,0,TAU);x.fill();
  if(e.lid>0){x.fillStyle=skin;x.strokeStyle=INK;x.lineWidth=r*.17;x.save();x.rotate(-e.ang*side);x.beginPath();x.rect(-r*2,-r*3,r*4,r*3-ry+2*ry*e.lid);x.fill();x.stroke();x.restore()}x.restore()}
 if(e.lash){x.strokeStyle=INK;x.lineWidth=r*.17;for(let i=0;i<3;i++){const a=-.15-i*.42,c=Math.cos(a)*side,s=Math.sin(a);x.beginPath();x.moveTo(c*r*1.05,s*r*1.1);x.lineTo(c*r*1.5,s*r*1.5);x.stroke()}}
 if(e.brow!=null){x.strokeStyle=e.bc||INK;x.lineWidth=r*(e.bw||.3);x.beginPath();x.moveTo(-side*r*.75,-r*(1.5+e.bl)+e.brow*r*.45);x.quadraticCurveTo(0,-r*(1.85+e.bl),side*r*.8,-r*(1.5+e.bl)-e.brow*r*.45);x.stroke()}
 x.restore()}
function mouth(x,mx,my,s,o,w,smile){x.save();x.translate(mx,my);x.lineCap='round';x.lineJoin='round';
 if(o<.07){x.strokeStyle=INK;x.lineWidth=s*.17;x.beginPath();x.moveTo(-s*.6,-s*.1*smile);x.quadraticCurveTo(0,s*.55*smile,s*.6,-s*.1*smile);x.stroke();x.restore();return}
 const mw=s*lerp(.55,.92,w)*(1+.1*o),mh=s*(.2+o*.95),c=smile*s*.16;const p=new Path2D();p.moveTo(-mw,-c);p.bezierCurveTo(-mw*.6,-mh*.5+c*.6,mw*.6,-mh*.5+c*.6,mw,-c);p.bezierCurveTo(mw*.95,mh*1.05,-mw*.95,mh*1.05,-mw,-c);
 x.lineWidth=s*.19;x.strokeStyle=INK;x.stroke(p);x.fillStyle='#7a1030';x.fill(p);x.save();x.clip(p);x.fillStyle='#ff6f86';x.beginPath();x.ellipse(0,mh*.78,mw*.7,mh*.4,0,0,TAU);x.fill();x.fillStyle='#fff';x.beginPath();x.roundRect(-mw*.62,-mh*.75,mw*1.24,mh*.5+s*.1,s*.08);x.fill();x.restore();x.restore()}
const talk=(k,t)=>{const e=ENV[k],i=(t-e.t)*60;if(i<0||i>=e.o.length-1)return[0,.5];const a=Math.floor(i),f=i-a;return[lerp(e.o[a],e.o[a+1],f),lerp(e.w[a],e.w[a+1],f)]};
const blink=(t,o)=>{const m=(t+o)%2.7;return m<.16?Math.abs(m-.08)/.08:1};
/* ---------- salsa, tazon ---------- */
function salsa(x,cols,t,heat){const g=x.createLinearGradient(0,-70,0,70);g.addColorStop(0,cols[2]);g.addColorStop(1,cols[0]);x.fillStyle=INK;x.beginPath();x.ellipse(0,0,486,88,0,0,TAU);x.fill();x.fillStyle='#8a84a2';x.beginPath();x.ellipse(0,0,474,80,0,0,TAU);x.fill();x.fillStyle=INK;x.beginPath();x.ellipse(0,5,432,66,0,0,TAU);x.fill();x.fillStyle=g;x.beginPath();x.ellipse(0,9,424,60,0,0,TAU);x.fill();
 x.save();x.clip();const r=rng(6);for(let i=0;i<46;i++){const a=(r()-.5)*820+Math.sin(t*.7+i)*8,b=(r()-.5)*110+9,s=5+r()*13;x.fillStyle=[cols[1],cols[3],'#fff4c0'][i%3];x.globalAlpha=.75;x.beginPath();x.ellipse(a,b,s,s*.42,0,0,TAU);x.fill()}x.globalAlpha=1;
 for(let i=0;i<(heat?13:6);i++){const ph=(t*(heat?1.5:.6)+r())%1,a=(r()-.5)*740,b=9+(r()-.5)*80,s=(12+r()*22)*Math.sin(ph*Math.PI)**.6;if(ph>.93)continue;x.fillStyle=cols[3];x.strokeStyle=cols[0];x.lineWidth=5;x.beginPath();x.ellipse(a,b,s,s*.62,0,0,TAU);x.fill();x.stroke();x.fillStyle='#ffffffcc';x.beginPath();x.ellipse(a-s*.35,b-s*.22,s*.2,s*.13,0,0,TAU);x.fill()}
 x.strokeStyle='#ffffff66';x.lineWidth=9;x.lineCap='round';x.beginPath();x.ellipse(0,12,390,42,0,Math.PI*.62,Math.PI*.84);x.stroke();x.restore()}
function ring(x,cx,cy,rx,col,t){x.strokeStyle=col;x.lineWidth=8;for(let i=0;i<2;i++){const k=(t*.8+i*.5)%1;x.globalAlpha=(1-k)*.7;x.beginPath();x.ellipse(cx,cy,rx*(1+k*.22),rx*.16*(1+k*.5),0,0,Math.PI);x.stroke()}x.globalAlpha=1}
/* ---------- chile (personaje) ---------- */
function chile(x,kind,t,st){const[o,w]=st.talk,J=kind=='jala';x.save();x.beginPath();x.rect(-600,-1300,1200,1300);x.ellipse(0,0,J?140:125,24,0,0,TAU);x.clip();
 const br=Math.sin(t*3.1)*.012+o*.035+st.sq;x.rotate(st.rot+Math.sin(t*1.7)*.012);x.scale(1-br*.7,1+br);const im=spr_[kind];
 if(!J){for(const s of[-1,1]){x.save();x.translate(s*276,-300);x.rotate(Math.sin(t*4+s)*.12-st.rot*3);x.lineWidth=30;x.strokeStyle=INK;x.beginPath();x.arc(0,52,40,0,TAU);x.stroke();x.lineWidth=15;x.strokeStyle='#ffd23e';x.stroke();x.restore()}}
 x.drawImage(im,-(J?350:430),-860);
 const er=J?56:62,ex=J?88:112,ey=J?-410:-318,skin=J?'#4fae38':'#ff9126',f=st.face,lx=st.lx,bl=blink(t,J?.4:1.5);
 const E={open:f.open*bl,lid:f.lid,ang:f.ang,lx,ly:st.ly,happy:f.happy,brow:f.brow,bl:f.bl-o*.12,lash:!J,bc:J?'#173d1c':'#7a1a10',bw:J?.42:.24};
 const c=x.fillStyle;x.globalAlpha=.8;for(const s of[-1,1]){const g=x.createRadialGradient(s*(ex+62),ey+92,4,s*(ex+62),ey+92,46);g.addColorStop(0,J?'#ff8a4a':'#ff3a4c');g.addColorStop(.65,J?'#ff8a4acc':'#ff3a4ccc');g.addColorStop(1,'#ff3a4c00');x.fillStyle=g;x.beginPath();x.ellipse(s*(ex+58),ey+90,48,34,0,0,TAU);x.fill()}x.globalAlpha=1;
 eye(x,-ex+lx*8,ey,er,E,J?'#c98a2a':'#d6246e',skin,-1);eye(x,ex+lx*8,ey,er,E,J?'#c98a2a':'#d6246e',skin,1);
 mouth(x,lx*12,J?-245:-168,J?86:82,o,w,f.smile);
 if(J){const m=Math.sin(t*9)*.02+o*.08;for(const s of[-1,1]){x.save();x.translate(lx*12,-298-o*16);x.scale(s,1);x.rotate(-m-.02);const d='M0 6C30-34 84-30 112 2C132 22 158 10 160-14C184 20 156 62 110 54C70 50 34 50 0 28Z';shape(x,d,'#4a2413',13);x.strokeStyle='#8a4d28';x.lineWidth=7;x.lineCap='round';x.stroke(P('M36 2Q74-4 104 22'));x.restore()}}
 else{x.fillStyle='#4a1020';x.beginPath();x.arc(lx*12+100,-150,8,0,TAU);x.fill()}
 x.restore()}
/* ---------- totopo ---------- */
function limb(x,a,b,c,d,mx,my,col){x.lineCap='round';const p=new Path2D();p.moveTo(a,b);p.quadraticCurveTo(mx,my,c,d);x.strokeStyle=CREAM;x.lineWidth=34;x.stroke(p);x.strokeStyle=INK;x.lineWidth=24;x.stroke(p);x.strokeStyle=col;x.lineWidth=12;x.stroke(p)}
function totopo(x,t,s){x.save();x.translate(s.x,s.y);x.rotate(s.rot);x.scale(s.sc*s.sx,s.sc*s.sy);const col=mix('#ffb63a','#ff3a24',s.heat),a=s.arm,sw=Math.sin(t*5)*8;
 for(const k of[-1,1]){const fy=s.leg,fx=k*(38+s.spread*22);limb(x,k*34,-8,fx,40*fy+4,k*(44+s.spread*20),20,col);x.fillStyle=CREAM;x.beginPath();x.ellipse(fx+k*8,44*fy+4,31,22,0,0,TAU);x.fill();x.fillStyle=INK;x.beginPath();x.ellipse(fx+k*8,44*fy+4,25,17,0,0,TAU);x.fill();x.fillStyle='#e8354f';x.beginPath();x.ellipse(fx+k*8,42*fy+4,17,10,0,0,TAU);x.fill();
  const hx=k*lerp(138,150,a),hy=lerp(-22,-178,a)+sw*k*(.3+a);limb(x,k*78,-78,hx,hy,k*150,lerp(-70,-90,a),col);x.fillStyle=CREAM;x.beginPath();x.arc(hx,hy,24,0,TAU);x.fill();x.fillStyle=INK;x.beginPath();x.arc(hx,hy,19,0,TAU);x.fill();x.fillStyle='#fff';x.beginPath();x.arc(hx,hy,12,0,TAU);x.fill()}
 x.drawImage(spr_.tot,-210,-310);if(s.heat>0){x.globalAlpha=s.heat;x.drawImage(spr_.totR,-210,-310);x.globalAlpha=1}
 if(s.dip>0){x.save();x.clip(P(TP));const y0=-s.dip*78;x.fillStyle=s.dc[1];x.beginPath();x.moveTo(-130,30);x.lineTo(-130,y0);for(let i=0;i<=8;i++)x.quadraticCurveTo(-130+i*30+15,y0+(i%2?34:12)+Math.sin(t*3+i)*5,-130+(i+1)*30,y0);x.lineTo(140,30);x.fill();x.strokeStyle='#ffffff99';x.lineWidth=7;x.lineCap='round';x.stroke(P(`M-78 ${y0+44}Q-74 ${y0+34}-66 ${y0+28}`));x.restore()}
 const f=s.face,E={open:f.open*blink(t,.9),lid:f.lid||0,ang:f.ang||0,lx:s.lx,ly:s.ly,happy:f.happy,pain:f.pain,tiny:f.tiny,brow:f.brow,bl:.05,bw:.26},sk=mix('#ffc040','#ff4a2e',s.heat);
 x.globalAlpha=.75;x.fillStyle='#ff6a5a';for(const k of[-1,1]){x.beginPath();x.ellipse(k*62+s.lx*4,-50,14,10,0,0,TAU);x.fill()}x.globalAlpha=1;
 eye(x,-31+s.lx*5,-84,22,E,'#3b7ddd',sk,-1);eye(x,31+s.lx*5,-84,22,E,'#3b7ddd',sk,1);mouth(x,s.lx*6,-42,24*(f.mb||1),s.talk[0],s.talk[1],f.smile==null?1:f.smile);
 if(s.heat>.3){for(const k of[-1,1])for(let i=0;i<2;i++){const p=(t*1.6+i*.5+(k>0?.25:0))%1;x.fillStyle='#8fe1ff';x.strokeStyle=INK;x.lineWidth=5;x.save();x.translate(k*(86+p*60),-120-Math.sin(p*3)*46+p*50);x.scale(1-p*.6,1-p*.6);const d=P('M0-18C10-2 12 12 0 14C-12 12-10-2 0-18Z');x.stroke(d);x.fill(d);x.restore()}}
 x.restore()}
/* ---------- termometro ---------- */
function thermo(x,t,s){if(s.in<=0)return;x.save();x.translate(950,1230);x.scale(s.in,s.in);if(s.shake)x.translate(Math.sin(t*90)*s.shake,Math.cos(t*77)*s.shake*.6);const h=560,b=s.broken;
 const tube=y=>{const p=new Path2D();p.roundRect(-34,-h+y,68,h+20-y,34);p.moveTo(62,20);p.arc(0,20,62,0,TAU);return p};const p=tube(b?70:0);x.lineJoin='round';x.lineWidth=36;x.strokeStyle=CREAM;x.stroke(p);x.lineWidth=16;x.strokeStyle=INK;x.stroke(p);x.fillStyle='#f4fbff';x.fill(p);x.save();x.clip(p);const ly=-s.lv*(h-30);const g=x.createLinearGradient(0,0,0,-h);g.addColorStop(0,'#7bd13a');g.addColorStop(.35,'#ffd02e');g.addColorStop(.7,'#ff6a1f');g.addColorStop(1,'#e0132f');x.fillStyle=g;x.fillRect(-70,ly,140,-ly+100);x.fillStyle='#ffffffaa';x.beginPath();x.ellipse(0,ly+2+Math.sin(t*9)*2,34,7,0,0,TAU);x.fill();x.fillStyle='#ffffff99';x.beginPath();x.roundRect(-22,-h+40,11,h-90,6);x.fill();x.beginPath();x.ellipse(-24,4,12,18,.5,0,TAU);x.fill();x.restore();
 x.strokeStyle=INK;x.lineWidth=6;x.lineCap='round';for(let i=1;i<9;i++){const y=-i*60;if(b&&y<-h+90)continue;x.beginPath();x.moveTo(34,y);x.lineTo(i%2?18:8,y);x.stroke()}
 if(b){x.fillStyle='#fff';x.strokeStyle=INK;x.lineWidth=7;const q=t-13.4,r=rng(5);for(let i=0;i<16;i++){const a=-Math.PI*(.1+.8*r()),v=500+r()*800,px=Math.cos(a)*v*q,py=-h+Math.sin(a)*v*q+1500*q*q;x.save();x.translate(px,py);x.rotate(q*10*(r()-.5));x.fillStyle=i%2?'#eafaff':'#ff4a1f';x.beginPath();x.moveTo(-14,-10);x.lineTo(16,-4);x.lineTo(2,17);x.closePath();x.stroke();x.fill();x.restore()}}
 if(s.pill>0){x.save();x.translate(-58,b?-h+120:cl(ly,-h+60,-20));x.scale(s.pill,s.pill);x.font='46px Lilita One';const w=x.measureText(s.txt).width+54;const q=new Path2D();q.roundRect(-w-14,-42,w,84,26);const n=P('M-20-18L8 0L-20 18Z');x.strokeStyle=INK;x.lineWidth=20;x.stroke(q);x.stroke(n);x.strokeStyle='#ff3b3b';x.lineWidth=9;x.stroke(q);x.fillStyle='#ff3b3b';x.stroke(n);x.fill(n);x.fillStyle='#fffaf0';x.fill(q);x.fillStyle='#d81f3a';x.textAlign='center';x.textBaseline='middle';x.fillText(s.txt,-w/2-14,3);x.restore()}
 x.restore()}
/* ---------- fuego ---------- */
function fire(x,t,ox,oy,ang,t0,t1,sc){if(t<t0||t>t1+.35)return;const L=1000*sc*spr(t-t0,1.6,7)*(1+.05*Math.sin(t*31)),s0=Math.pow(pr(t,t1,t1+.35),1.3)*.95,W0=135*sc;
 const shp=(m,grow)=>{const p=new Path2D(),n=44,l=[],q=[],b=s0,e=lerp(b,1,m<1?.35+.6*m:1);for(let i=0;i<=n;i++){const k=i/n,u=lerp(b,e,k),prof=Math.pow(Math.sin(Math.PI*Math.pow(k,.62)),.8)*(1-.25*k)+.09*(1-k);const tr=u*9-t*22,w=W0*prof*m*(1-s0*.5);
   const cx=Math.sin(u*5-t*13)*30*u*sc,nl=1+.34*u*1.6*Math.abs(Math.sin(tr)),nr=1+.34*u*1.6*Math.abs(Math.sin(tr*1.13+1.3));l.push([u*L,cx-w*nl-grow*Math.min(1,k*9,1)]);q.push([u*L,cx+w*nr+grow*Math.min(1,k*9,1)])}
  const a=l.concat(q.reverse());p.moveTo(...a[0]);for(let i=1;i<a.length-1;i++)p.quadraticCurveTo(a[i][0],a[i][1],(a[i][0]+a[i+1][0])/2,(a[i][1]+a[i+1][1])/2);p.closePath();return p};
 const r=rng(77),ps=[];for(let i=0;i<60;i++){const b0=lerp(t0,t1,i/60),q=t-b0,l=.45+r()*.3,z=(r()-.5)*1.1,v=900+r()*700,h=r();if(q<.12||q>l*.85)continue;const k=q/l;ps.push([v*q,z*v*q*.42,(9+h*20)*(1-k)*sc])}
 x.save();x.translate(ox,oy);x.rotate(ang);x.lineJoin='round';const p=shp(1,0);x.shadowColor='#ff8a1f';x.shadowBlur=70;x.lineWidth=34;x.strokeStyle=CREAM;x.stroke(p);x.shadowBlur=0;
 const dots=(c,o,m)=>{x.fillStyle=c;for(const d of ps){x.beginPath();x.ellipse(d[0],d[1],(d[2]*m+o)*1.35,d[2]*m+o,0,0,TAU);x.fill()}};dots(CREAM,15,1);dots(INK,8,1);x.lineWidth=17;x.strokeStyle=INK;x.stroke(p);x.fillStyle='#e8261c';x.fill(p);dots('#ff6a1a',0,1);dots('#ffd24a',0,.5);
 for(const[c,m]of[['#ff6a1a',.76],['#ffb52b',.52],['#fff3ae',.27]]){x.fillStyle=c;x.fill(shp(m,0))}x.restore()}
function splash(x,t,t0,cx,cy,cols,sc){const q=t-t0;if(q<0||q>.9)return;const r=rng(31);for(let i=0;i<30;i++){const a=-Math.PI*(.12+.76*r()),v=(350+r()*650)*sc,px=cx+Math.cos(a)*v*q,py=cy+Math.sin(a)*v*q+1500*q*q,s=(8+r()*19)*(1-q*.75);if(py>cy+30&&q>.2)continue;x.fillStyle=INK;x.beginPath();x.arc(px,py,s+5,0,TAU);x.fill();x.fillStyle=cols[1+i%3];x.beginPath();x.arc(px,py,s,0,TAU);x.fill();x.fillStyle='#ffffffaa';x.beginPath();x.arc(px-s*.3,py-s*.3,s*.25,0,TAU);x.fill()}}
/* ---------- titulos ---------- */
function title(x,t,t0,t1,lines){if(t<t0||t>t1+.25)return;const out=pr(t,t1,t1+.22);x.save();x.globalAlpha=1-out;x.translate(W/2,245-out*50);x.textBaseline='middle';x.textAlign='left';x.lineJoin='round';let y=0,n=0;
 for(const[s,sz,c1,c2,dl]of lines){x.font=sz+'px Lilita One';y+=sz*.5;const tw=x.measureText(s).width;let cx=-tw/2;const L=[];for(let i=0;i<s.length;i++){const w=x.measureText(s.slice(0,i+1)).width;L.push([s[i],-tw/2+(i?x.measureText(s.slice(0,i)).width:0),w]);}
  const T=q=>{L.forEach(([ch,lx],i)=>{const cw=x.measureText(ch).width,k=spr(t-t0-(dl||0)-i*.022,2.6,9);if(k<=.01)return;x.save();x.translate(lx+cw/2,y+(1-k)*60+Math.sin(t*4+i*.5)*3);x.rotate((1-k)*.5+Math.sin(t*3+i)*.012);x.scale(k,k);q(ch,-cw/2,sz);x.restore()})};
  T((c,a)=>{x.shadowColor='#000a';x.shadowBlur=26;x.shadowOffsetY=16;x.strokeStyle=INK;x.lineWidth=sz*.26;x.strokeText(c,a,sz*.07);x.shadowColor='#0000'});
  T((c,a)=>{x.strokeStyle=INK;x.lineWidth=sz*.24;x.strokeText(c,a,sz*.08);x.strokeText(c,a,0)});
  T((c,a)=>{x.fillStyle=mix(c2,'#40001a',.45);for(let d=sz*.07;d>0;d-=2)x.fillText(c,a,d);const g=x.createLinearGradient(0,-sz*.4,0,sz*.4);g.addColorStop(0,c1);g.addColorStop(.48,mix(c1,c2,.35));g.addColorStop(.52,mix(c1,c2,.7));g.addColorStop(1,c2);x.fillStyle=g;x.fillText(c,a,0)});y+=sz*.56}
 x.restore()}
/* ---------- escena ---------- */
const GR=['#1d6b2b','#4fb53a','#8fdc4e','#c5f07a'],OR=['#a3180f','#ff5a1c','#ff9b2e','#ffd45a'];
const F={cocky:{open:1,lid:.3,ang:.16,brow:.55,bl:0,smile:1},mad:{open:1,lid:.16,ang:.28,brow:.9,bl:-.1,smile:1},wow:{open:1.1,lid:0,ang:0,brow:-.25,bl:.35,smile:-.3},laugh:{open:1,lid:0,ang:0,happy:1,brow:-.2,bl:.2,smile:1.3},sly:{open:1,lid:.42,ang:-.06,brow:.1,bl:.05,smile:1},cute:{open:1,lid:.05,ang:0,brow:-.35,bl:.25,smile:1}};
function cam(t){return{x:kf(t,[[0,540],[4.5,540],[5,520],[7.5,540],[8.55,S2+540],[12.4,S2+540],[17,S2+540]]),y:kf(t,[[0,1010],[1.2,990],[4.5,985],[5,1080],[7.5,1010],[8.05,900],[8.6,1000],[12.2,985],[12.6,1060],[13.3,1010],[15,960]]),
 z:kf(t,[[0,1.22],[.55,1,oc],[4.5,1.07],[5,1.1],[6.2,1.09],[7.45,1],[8.05,.74],[8.7,1,back],[12.2,1.07],[12.65,1.1],[13.35,1.09],[13.5,.98,oc],[16.9,.94]]),r:kf(t,[[7.5,0],[8,.05],[8.6,0]])}}
function tot(t){const s={x:196,y:1262,rot:0,sc:1.12,sx:1,sy:1,heat:0,arm:0,leg:1,spread:0,lx:.9,ly:-.5,dip:0,dc:GR,talk:talk('toto1',t),face:{open:1,brow:-.3},big:0,surf:0};
 if(t>13)s.talk=talk('toto2',t);
 const hop=(t0,dc)=>{ // anticipa, clavado, chapuzon, regreso
  const q=t-t0;if(q<-.3)return;
  if(q<0){const k=Math.sin(pr(q,-.3,0)*Math.PI*.5);s.sy=1-.4*k;s.sx=1+.28*k;s.arm=-.1;s.leg=.7;return}
  if(q<.32){const k=q/.32;s.x=lerp(196,300,k);s.y=1262-300*Math.sin(k*Math.PI)*(1-k*.25)+k*80;s.sy=1.2;s.sx=.86;s.arm=1;s.rot=k*TAU;s.spread=1;s.face={open:1,happy:1};return}
  if(q<.6){const k=pr(q,.32,.6);s.x=300;s.y=1262+80+30*Math.sin(k*Math.PI);s.arm=.8;s.face={open:1,happy:1};s.dip=1;s.dc=dc;s.wet=1;return}
  if(q<.95){const k=pr(q,.6,.95);s.x=lerp(300,196,k);s.y=lerp(1342,1262,k)-230*Math.sin(k*Math.PI);s.sy=1.12;s.sx=.92;s.arm=1;s.dip=1;s.dc=dc;return}
  s.dip=1;s.dc=dc;const w=wob(q-.95,3.6,7);s.sy=1-w*.3;s.sx=1+w*.24};
 if(t<7.45){hop(4.75,GR);if(t<1.2)s.arm=.9*Math.abs(Math.sin(t*5)),s.lx=0,s.ly=0;else if(t<4.4)s.arm=0;
  if(t>1.2&&t<4.45){s.face={open:1.08,brow:-.5,tiny:t>2.9&&t<4.2,smile:-.6};s.y-=0;s.x+=t>2.9&&t<4.2?Math.sin(t*70)*2.5:0}
  if(t>5.75){s.arm=kf(t,[[5.9,0],[6.25,1,back]]);s.lx=.3;s.ly=-.1;s.face=t<6.2||t>7?{open:1,happy:1}:{open:1,lid:.32,ang:.1,brow:.4};s.y-=Math.abs(Math.sin((t-5.9)*9))*24*(t>6&&t<7?1:0)}}
 else if(t<8.62){const k=pr(t,7.45,8.6),e=io(k),c=cam(t);s.dip=1;s.big=Math.sin(k*Math.PI);const X=lerp(196,S2+196,e),fx=c.x-90+Math.sin(t*8)*20,m=Math.pow(s.big,.5);s.x=lerp(X,fx,m);s.y=lerp(1262,980,m)+Math.sin(t*13)*18*m;s.sc=lerp(1.12,3.1,s.big);s.rot=.2*s.big+Math.sin(t*9)*.05*m;s.arm=.95*m;s.lx=.8;s.ly=0;s.spread=m;s.surf=pr(s.big,0,.25);s.face={open:1,brow:-.3};s.talk=[.55*m,.8]}
 else{s.x=S2+196;s.dip=1-pr(t,8.9,9.6);const w=wob(t-8.62,3.4,6);s.sy=1-w*.32;s.sx=1+w*.26;s.face={open:1.05,brow:-.35};
  if(t>10.3&&t<11.2)s.face={open:1,lid:.25,ang:.1,brow:.4};if(t>11.2&&t<12.05)s.face={open:1.12,tiny:1,brow:-.7,smile:-.6};
  if(t>12.05){const o=s.x;hop(12.35,OR);if(s.x!=o)s.x+=S2}
  s.heat=pr(t,12.95,13.4);if(t>13.1&&t<13.42){const k=pr(t,13.1,13.42);s.sx*=1+.32*k;s.sy*=1+.12*k;s.x+=Math.sin(t*95)*7*k;s.face={open:1,pain:1,smile:-1};s.talk=[0,0]}
  if(t>=13.42){s.lx=.1;s.ly=-.4;s.face={open:1.15,tiny:1,brow:-.8,smile:.2,mb:1.5};s.talk=[Math.max(.75,s.talk[0]),.6];s.arm=1;const q=t-13.42;s.rot=.03+.05*Math.sin(t*40);s.x+=Math.sin(t*60)*5;s.y-=16*Math.abs(Math.sin(t*22));s.spread=.6;
   if(t>14.9){const k=pr(t,14.9,16.5);s.x+=kf(t,[[14.9,0],[15.2,-25],[16.5,430,x=>x*x]]);s.y-=1500*Math.pow(pr(t,15.15,16.4),2.2);s.rot=Math.PI+Math.sin(t*12)*.25*(1-k)-(1-io(pr(t,14.9,15.2)))*(Math.PI-.03);s.sy=1.1;s.rk=1}}}
 return s}
function bg(x,t,c){const f=pr(c.x,540+S2*.3,540+S2*.7);const off=(c.x-540)%2700/2700;const d=(im,a)=>{if(a<=0)return;x.globalAlpha=a;const z=1.12+(c.z-1)*.25;x.drawImage(im,W/2-W*z/2+Math.sin(t*.25)*30,H/2-H*z/2+(1000-c.y)*.12+Math.cos(t*.2)*14,W*z,H*z);x.globalAlpha=1};d(spr_.bg1,1);d(spr_.bg2,f);
 // luz detras del personaje
 for(const[wx,col]of[[520,'190,255,110'],[S2+520,'255,190,70']]){const px=(wx-c.x)*c.z+W/2,py=(950-c.y)*c.z+H/2;if(px<-900||px>W+900)continue;x.save();x.globalCompositeOperation='lighter';x.translate(px,py);const g=x.createRadialGradient(0,0,60,0,0,860*c.z);g.addColorStop(0,`rgba(${col},.42)`);g.addColorStop(1,`rgba(${col},0)`);x.fillStyle=g;x.fillRect(-1000,-1000,2000,2000);x.fillStyle=`rgba(${col},.055)`;for(let i=0;i<12;i++){x.save();x.rotate(i*TAU/12+t*.12);x.beginPath();x.moveTo(0,0);x.lineTo(-110,-1300);x.lineTo(110,-1300);x.fill();x.restore()}x.restore()}
 // papel picado, dos profundidades
 for(const[pz,sc,y0,al]of[[.35,.72,60,.55],[.62,1,-14,1]]){const st=178*sc,ofs=-(c.x-540)*pz*c.z;const i0=Math.floor((-120-ofs)/st),n=Math.ceil(1400/st);x.globalAlpha=al;x.strokeStyle='#fff2d0';x.lineWidth=4;x.beginPath();for(let i=0;i<=n;i++){const a=(i0+i)*st+ofs,sy=y0+(1000-c.y)*pz*.35+Math.sin((i0+i)*.62)*20;i?x.lineTo(a,sy):x.moveTo(a,sy)}x.stroke();for(let i=0;i<n;i++){const j=i0+i,a=j*st+ofs+st/2,sy=y0+(1000-c.y)*pz*.35+Math.sin((j+.5)*.62)*20;x.save();x.translate(a,sy);x.rotate(Math.sin(t*2.1+j*.8)*.07);x.transform(1,0,Math.sin(t*2.7+j)*.09,1,0,0);x.scale(sc,sc);x.drawImage(spr_['pp'+((j%5)+5)%5],-95,-10);x.restore()}x.globalAlpha=1}
 floats(x,t,c,0)}
function floats(x,t,c,near){const r=rng(near?91:52),n=near?9:26;for(let i=0;i<n;i++){const pz=near?1.5+r()*.5:.3+r()*.5,sx=r()*1500,sy=r()*2100,sz=near?1.1+r()*.7:.24+r()*.38,sp=r(),k=r();const f=pr(c.x,1500,2300);const wrap=(v,m)=>((v%m)+m)%m;const up=(30+sp*50);const px=wrap(sx-(c.x-540)*pz*c.z+Math.sin(t*.8+i)*24,1500)-210,py=wrap(sy-t*up*(f>.5?2.2:1)*(near?1.6:1),2100)-90;x.save();x.translate(px,py);x.rotate(t*(sp-.5)*2+i);x.scale(sz,sz);const hot=f>.5;x.globalAlpha=near?.8*cl((Math.abs(px-W/2)-330)/170):.9;
  if(hot&&k<.7){x.rotate(-t*(sp-.5)*2-i);x.scale(1.5,1.5);x.globalCompositeOperation='lighter';x.drawImage(spr_.ember,-80,-80)}else{const nm=k<.5?'leaf':'seed';near?x.drawImage(spr_[nm+'B'],-130,-130):x.drawImage(spr_[nm],-80,-80)}x.restore()}}
function set(x,t,o){const J=o.k=='jala',cols=J?GR:OR;x.save();x.translate(o.x,0);
 const g=x.createLinearGradient(0,1690,0,2100);g.addColorStop(0,J?'#8a4a24':'#7a2a1c');g.addColorStop(.12,J?'#5f2f1a':'#561812');g.addColorStop(1,'#1c0a10');x.fillStyle=INK;x.fillRect(-900,1690,2900,10);x.fillStyle=g;x.fillRect(-900,1698,2900,700);x.strokeStyle='#ffd9a01c';x.lineWidth=5;for(let i=0;i<7;i++){x.beginPath();x.moveTo(-900,1965+i*i*9);x.bezierCurveTo(0,1718+i*i*10,800,1738+i*i*9,2000,1962+i*i*9);x.stroke()}
 x.fillStyle='#0008';x.beginPath();x.ellipse(545,1812,430,44,0,0,TAU);x.fill();x.drawImage(spr_.leg,190,1620);x.drawImage(spr_.leg,600,1620);x.drawImage(spr_.leg,395,1650);
 x.drawImage(spr_.bowl,-10,1200);x.save();x.translate(540,1290);salsa(x,cols,t,!J);ring(x,-20,14,J?138:122,cols[3],t);x.restore();
 // vapor
 for(let i=0;i<5;i++){const p=(t*.35+i/5)%1;x.globalAlpha=(1-p)*p*(J?.35:.75);const s=70+p*130,a=250+i*150+Math.sin(t+i*2)*30,b=1270-p*620,q=x.createRadialGradient(a,b,0,a,b,s);q.addColorStop(0,J?'#eaffd0':'#ffe0b0');q.addColorStop(1,'#fff0');x.fillStyle=q;x.fillRect(a-s,b-s,2*s,2*s)}x.globalAlpha=1;
 x.save();x.translate(520,1300);if(!J)x.scale(.9,.9);chile(x,o.k,t,o.st);x.restore();thermo(x,t,o.th);x.restore()}
const num=v=>Math.round(v).toString().replace(/\B(?=(\d{3})+$)/g,',');
function draw(x,t){const c=cam(t);x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;x.globalCompositeOperation='source-over';
 const im=(t0,a,d=7)=>t<t0?0:a*Math.exp(-d*(t-t0));const sh=im(5.07,9)+im(12.67,10)+im(13.42,34,2.2)+im(8.62,10);const shx=Math.sin(t*83)*sh,shy=Math.cos(t*71)*sh;
 bg(x,t,c);x.save();x.translate(W/2+shx,H/2+shy);x.rotate(c.r);x.scale(c.z,c.z);x.translate(-c.x,-c.y);
 const s=tot(t);
 if(c.x<2100){const tk=talk('jala',t);let f=F.cocky;if(t>1.2&&t<3.1)f=F.mad;if(t>3.1&&t<4.6)f=F.cocky;if(t>4.75&&t<5.75)f=F.wow;if(t>=5.75)f={...F.wow,brow:-.6,lid:.1};if(t<.9)f=F.laugh;
  const v=kf(t,[[5.15,0],[5.75,1]]);set(x,t,{k:'jala',x:0,st:{talk:tk,face:f,lx:t>3?-.8:-.35,ly:t>3?.5:.1,rot:t>3&&t<4.7?-.05:wob(t-5.75,2.5,4)*.05,sq:wob(t-1.25,3,5)*.06+wob(t-.05,3,5)*.1},th:{in:t<1.15?0:spr(t-1.15,2.4,7),lv:v*.12*(1+wob(t-5.75,4,5)*.5),pill:t<5.12?0:spr(t-5.12,3,8)*(1+wob(t-5.75,4,6)*.3),txt:num(5000*v)}})}
 if(c.x>1100){const tk=talk('haba',t);let f=F.cute;if(t>9&&t<10.3)f=F.sly;if(t>10.3)f=F.sly;if(t>11.2&&t<12.4)f=F.mad;if(t>12.6)f=F.sly;if(t>13.42)f=F.laugh;const v=kf(t,[[12.72,0],[13.38,1,x=>x*x]]);
  set(x,t,{k:'haba',x:S2,st:{talk:t>13.42&&t<16?[.45+.35*Math.abs(Math.sin(t*13)),.8]:tk,face:f,lx:-.8,ly:.4,rot:kf(t,[[9,0],[9.5,-.05],[11,-.03],[11.3,.02],[13.4,0]])+(t>13.42?Math.sin(t*15)*.02:0),sq:wob(t-8.55,3,5)*.12+wob(t-11.25,3,5)*.08},th:{in:t<8.7?0:spr(t-8.7,2.4,7),lv:v,shake:v>.3&&t<13.4?v*7:0,broken:t>13.4,pill:t<12.7?0:spr(t-12.7,3,8)*(1+wob(t-13.4,4,5)*.5),txt:num(300000*v)}})}
 const drawT=()=>{const j=s.x<2000?0:S2;if(s.surf>0){x.save();x.translate(s.x,s.y+62*s.sc/1.12*1.05);x.rotate(s.rot);x.scale(s.sc*.98*s.surf,s.sc*.34*s.surf);x.rotate(t*5);x.drawImage(spr_.lime,-160,-160);x.restore();
   x.lineCap='round';const r=rng(3);for(let i=0;i<9;i++){const y=(r()-.5)*560,l=170+r()*330,p=(t*3+r())%1;x.strokeStyle=['#fff6e2','#ffe14d','#a4dc3c'][i%3];x.globalAlpha=s.big*(1-p);x.lineWidth=8;x.beginPath();x.moveTo(s.x-230-p*500,s.y-120+y);x.lineTo(s.x-230-p*500-l,s.y-120+y+l*.1);x.stroke()}x.globalAlpha=1}
  if(t>13.42){const h=176*s.sc*s.sy,fx=s.x+Math.sin(s.rot)*h,fy=s.y-Math.cos(s.rot)*h;fire(x,t,fx,fy,s.rot-Math.PI/2+(s.rk?0:.06),13.42,16.6,s.rk?.85:1)}
  if(s.wet){x.save();x.beginPath();x.rect(s.x-300,0,600,1318);x.ellipse(s.x,1318,118,20,0,0,TAU);x.clip();totopo(x,t,s);x.restore();ring(x,s.x,1318,118,s.dc[3],t*2)}else totopo(x,t,s);
  splash(x,t,5.07,300,1310,GR,1);splash(x,t,5.38,300,1310,GR,.7);splash(x,t,12.67,S2+300,1310,OR,1.15);splash(x,t,12.97,S2+300,1310,OR,.8)};
 drawT();x.restore();floats(x,t,c,1);
 if(t>13.42){const a=im(13.42,.8,16);x.fillStyle=`rgba(255,240,190,${a})`;x.fillRect(0,0,W,H);x.globalCompositeOperation='lighter';const g=x.createRadialGradient(W*.5,H*.5,200,W*.5,H*.5,1200);const k=pr(t,13.42,13.6)*(1-pr(t,15.2,16.6));g.addColorStop(0,'rgba(255,90,20,0)');g.addColorStop(1,`rgba(255,70,10,${.42*k*(.85+.15*Math.sin(t*30))})`);x.fillStyle=g;x.fillRect(0,0,W,H);x.globalCompositeOperation='source-over'}
 title(x,t,-.35,1.0,[['¿CUÁNTO PICANTE',112,'#fffdf0','#ffe08a'],['AGUANTAS?',158,'#ffb03a','#f0301c',.08]]);
 title(x,t,1.27,3.1,[['¡5,000!',210,'#e6ff7a','#4fbf2c']]);
 title(x,t,6.42,7.4,[['¡NI COSQUILLAS!',132,'#fffbd0','#ffb920']]);
 title(x,t,11.25,12.5,[['¡300,000!',210,'#ffe35a','#ff4a14']]);
 title(x,t,14.45,16.9,[['¡AGUA, AGUA!',150,'#e8fbff','#2fa8ff']])}
let C,X,A,Y;
async function init(env){ENV=env;await document.fonts.load('80px "Lilita One"');build();C=mk(W,H);X=C.getContext('2d');A=mk(W,H);Y=A.getContext('2d')}
function sub(t){const a=cam(t-.012),b=cam(t+.012),v=Math.hypot(b.x-a.x,b.y-a.y)+Math.abs(b.z-a.z)*600;return v>60?10:v>14?6:(t>4.7&&t<5.75)||(t>12.3&&t<13.5)||t>14.9?9:1}
function frame(t,scale=1){const n=sub(t);for(let i=0;i<n;i++){draw(X,t+(n>1?(i/n-.5)*.0167:0));Y.globalAlpha=1/(i+1);Y.drawImage(C,0,0)}let o=A;if(scale!=1){o=mk(W*scale,H*scale);o.getContext('2d').drawImage(A,0,0,o.width,o.height)}return o.toDataURL('image/jpeg',.95).split(',')[1]}
