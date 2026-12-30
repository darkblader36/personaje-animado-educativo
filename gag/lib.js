/* Chistes insertados: mapea el tiempo nuevo al video original y dibuja las escenas extra.
   Cada episodio define GAGS=[f(x,t,a,d),...] y (opcional) GCUT={indice de corte original: tiempo} */
let GAG,GCH,GMIN=-9;// GMIN: letreros y subtitulos anteriores al corte no reaparecen despues del chiste
const ga=(k,o=0)=>TM['g_'+k]+o,gw=(k,i,o=0)=>TM['g_'+k]+GAG.W[k][i][1]+o,gk=(k,t)=>tk('g_'+k,t),gks=(ks,t)=>tks(ks.map(k=>'g_'+k),t);
function gagAt(t){let off=0,at_=-9;for(let i=0;i<GAG.ins.length;i++){const g=GAG.ins[i];if(t<g.t0-1e-4)return{old:t-off+(off?1e-3:0),at:at_};if(t<g.t0+g.d-1e-4)return{i,g};off+=g.d;at_=g.at}return{old:t-off+1e-3,at:at_}}
function gagInit(G){GAG=G;for(const k in G.T){TM['g_'+k]=G.T[k];ENV['g_'+k]=G.E[k]}
 GCH=[];for(const k in G.W){let c=[],n=0;for(const[w,a,b]of G.W[k]){if(c.length&&(n+w.length>19||/[.!?]$/.test(c[c.length-1][0])||/,$/.test(c[c.length-1][0])&&n>9)){GCH.push(c);c=[];n=0}c.push([w,a+G.T[k],b+G.T[k]]);n+=w.length+1}if(c.length)GCH.push(c)}GCH.sort((a,b)=>a[0][1]-b[0][1]);
 if(typeof GCUT!='undefined')for(const i in GCUT)CUT[i][0]=CUT[i][1]=GCUT[i];
 chunks();const OCH=CH,m0=movie,n0=nsub;
 movie=function(x,t){const q=gagAt(t);if(q.g){x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;x.globalCompositeOperation='source-over';Z.t=t;CH=GCH;GAGS[q.i](x,t,q.g.t0,q.g.d);
   const e=t-q.g.t0;if(e<.1){x.fillStyle=`rgba(255,250,235,${.75*(1-e/.1)})`;x.fillRect(0,0,W,H)}caption(x,t);CH=OCH}else{GMIN=q.at;CH=OCH.filter(c=>c[0][1]>q.at-.1);m0(x,Math.max(0,q.old));GMIN=-9;CH=OCH}};
 {const t0_=title;title=function(x,t,a,...r){if(a>GMIN-.05)t0_(x,t,a,...r)};if(typeof sign=='function'){const s0=sign;sign=function(x,t,a,...r){if(a>GMIN-.05)s0(x,t,a,...r)}}}
 nsub=function(t){const q=gagAt(t),a=gagAt(t-.012),b=gagAt(t+.012);if(q.g||a.g||b.g)return 1;return n0(q.old)};
 if(typeof gagBuild=='function')gagBuild()}
/* ---- utileria ---- */
function oscuro(x,a){const g=x.createRadialGradient(540,960,500,540,960,1150);g.addColorStop(0,'rgba(20,4,20,0)');g.addColorStop(1,`rgba(20,4,20,${a})`);x.fillStyle=g;x.fillRect(0,0,W,H)}
const RR=(a,b,w,h,r)=>{const p=new Path2D();p.roundRect(a,b,w,h,r);return p};
function box(x,p,f,lw=14,cr=0){x.lineJoin='round';if(cr){x.strokeStyle=CREAM;x.lineWidth=cr;x.stroke(p)}x.strokeStyle=INK;x.lineWidth=lw;x.stroke(p);x.fillStyle=f;x.fill(p)}
function lg(x,a,b,c,d,...s){const g=x.createLinearGradient(a,b,c,d);s.forEach((q,i)=>g.addColorStop(i/(s.length-1),q));return g}
function txt(x,s,a,b,sz,f,st=0,al='center'){x.font=sz+'px Lilita One';x.textAlign=al;x.textBaseline='middle';x.lineJoin='round';if(st){x.strokeStyle=INK;x.lineWidth=st;x.strokeText(s,a,b)}x.fillStyle=f;x.fillText(s,a,b)}
function cartel(x,ls,a,b,sz,k=1,bg='#fffaf0',fg='#d81f3a',r=0){if(k<=.01)return;x.save();x.translate(a,b);x.rotate(r);x.scale(k,k);x.font=sz+'px Lilita One';const w=Math.max(...ls.map(s=>x.measureText(s).width))+sz*1.1,h=ls.length*sz*1.12+sz*.6;box(x,RR(-w/2,-h/2,w,h,24),bg,16,34);x.strokeStyle=fg;x.lineWidth=6;x.stroke(RR(-w/2+13,-h/2+13,w-26,h-26,15));ls.forEach((s,i)=>txt(x,s,0,(i-(ls.length-1)/2)*sz*1.12+3,sz,fg));x.restore()}
function sun(x,a,b,r,t){x.save();x.translate(a,b);x.rotate(t*.3);x.fillStyle='#ffd23e';x.strokeStyle=INK;x.lineWidth=10;for(let i=0;i<10;i++){x.rotate(TAU/10);const p=P(`M${-r*.22} ${-r*1.1}L0 ${-r*1.6}L${r*.22} ${-r*1.1}Z`);x.stroke(p);x.fill(p)}x.restore();shape(x,EL(a,b,r,r),'#ffe35a',10)}
function humo(x,t,a,b,n=5,h=260,s=30,c='#ffffffcc'){for(let i=0;i<n;i++){const p=(t*.7+i/n)%1;x.globalAlpha=(1-p)*.8;x.fillStyle=c;x.beginPath();x.arc(a+Math.sin(p*6+i*2)*24,b-p*h,s*(.4+p),0,TAU);x.fill()}x.globalAlpha=1}
function llanto(x,t,sx,y0,n=5,v=1,cx=0){for(const k of[-1,1])for(let i=0;i<n;i++){const p=(t*1.4+i/n+(k>0?.1:0))%1;x.save();x.translate(cx+sx*k+k*p*170*v,y0-Math.sin(p*Math.PI)*90*v+p*p*190);x.globalAlpha=1-p*p*p;shape(x,'M0-24C13-4 16 14 0 18C-16 14-13-4 0-24Z','#8fe1ff',7);x.restore()}x.globalAlpha=1}
/* ---- personas ---- */
const GP={taquero:{f:['#d89a68','#b06a3c'],b:'#f4f4fa',b2:'#d4d6e8',sk:'#c08050',hc:'#c88858',sl:'#f4f4fa',n:'#94522c',mu:1,hat:'taq'},chofer:{f:['#e0a87c','#bc7a4c'],b:'#3c62c8',b2:'#223a86',sk:'#cc9064',hc:'#d09468',sl:'#4a72dc',n:'#a05c34',mu:1,hat:'chof'}};
function gente(x,t,id,X_,Y_,sc,s){const o=GP[id];if(!HB['g_'+id]){HB['g_'+id]=body(720,860,360,790,BH,{fill:o.f,glow:'#fff0',shade:'#6a2f1a99',rim:'#ffe6c8'},{gb:40,sh:70,dx:22,dy:14,box:[-60,-712,60,-246]});
  HB['gb_'+id]=body(760,420,380,360,'M-120-266Q0-230 120-266C220-256 280-170 296 40L-296 40C-280-170-220-256-120-266Z',{fill:[o.b,o.b2],glow:'#0005',shade:'#20204a77',rim:'#fff'},{gb:20,box:[0,-266,0,40],tex:x=>{if(id=='taquero'){x.fillStyle='#e8354f';x.beginPath();x.moveTo(-150,-190);x.lineTo(150,-190);x.lineTo(190,60);x.lineTo(-190,60);x.fill();x.strokeStyle='#e8354f';x.lineWidth=30;x.stroke(P('M-130-180L-100-280M130-180L100-280'))}else{x.fillStyle='#ffd23e';x.fillRect(-150,-140,90,54);x.fillStyle='#e8354f';x.beginPath();x.moveTo(-28,-262);x.lineTo(28,-262);x.lineTo(44,-60);x.lineTo(0,-10);x.lineTo(-44,-60);x.fill()}}})}
 x.save();x.translate(X_,Y_+(s.y||0));x.scale(sc,sc);x.drawImage(HB['gb_'+id],-380,-360);x.save();x.translate(0,-230);x.rotate(s.rot||0);const q=s.sq||0;x.scale(1-q*.6,1+q);x.translate(0,230);x.drawImage(HB['g_'+id],-360,-790);
 for(const k of[-1,1])shape(x,`M${k*206}-560C${k*226}-500 ${k*216}-440 ${k*196}-430C${k*184}-470 ${k*176}-530 ${k*178}-590Z`,'#2a1a1a',8);
 if(o.hat=='taq'){stick(x,'M-206-590Q0-640 206-590L170-770Q0-720-170-770Z','#fffdf4',15,34);x.fillStyle='#e8354f';x.fill(P('M-203-604Q0-654 203-604L197-636Q0-686-197-636Z'))}
 else{stick(x,'M-226-610C-260-760-120-820 0-820C120-820 260-760 226-610Q0-670-226-610Z','#2c4aa8',15,36);shape(x,'M-222-604Q0-664 222-604L214-556Q0-616-214-556Z','#16204e',13);shape(x,EL(0,-706,40,40),'#ffd23e',11)}
 const f=s.face,lx=s.lx||0,E={...f,lx,ly:s.ly||0,open:f.open*blink(t,1.7),bc:'#2a1a1a',bw:.42};cheeks(x,132,-398,'#ff5a5a66',34);eye(x,-74+lx*10,-500,46,E,'#4a2a1a',o.sk,-1);eye(x,74+lx*10,-500,46,E,'#4a2a1a',o.sk,1);mouth(x,lx*12,-312,72,...(s.talk||[0,.5]),f.smile);shape(x,EL(lx*16,-410,46,36),o.n,12);x.fillStyle='#fff9';x.beginPath();x.ellipse(-14+lx*16,-422,12,7,-.4,0,TAU);x.fill();
 const u=(s.talk||[0])[0]*10;shape(x,`M${lx*14}-376C-44-402-116-384-166-338C-150-318-120-330-104-342C-54-330 0-340 ${lx*14}-${350+u}C0-340 54-330 104-342C120-330 150-318 166-338C116-384 44-402 ${lx*14}-376Z`,'#2a1a1a',9);x.restore();
 const H=s.hands||[-120,-60,120,-60];if(H){armTo(x,-216,-170,H[0],H[1],-60,54,o.sl,o.hc,s.hm||0,36);armTo(x,216,-170,H[2],H[3],60,54,o.sl,o.hc,s.hm||0,36)}x.restore()}
const Q0=(t,o={})=>({face:FA.cute,talk:[0,.5],lx:0,ly:0,rot:Math.sin(t*2.2+(o.p||0))*.03,sq:Math.sin(t*3+(o.p||0))*.012,...o});
