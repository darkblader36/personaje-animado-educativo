/* EPISODIO 2: el bostezo contagioso */
let C2=[];const at=(k,o=0)=>TM[k]+o;
FA.yawn={open:1,shut:1,brow:-.75,bl:.35,smile:.1};FA.woozy={open:1,lid:.5,ang:-.1,brow:-.4,bl:.1,smile:.4};
const CL='M-120-30C-186-34-196-128-138-152C-146-228-54-262-4-218C52-264 146-226 138-152C196-126 184-36 120-30C96 6 40 12 0-8C-40 12-96 6-120-30Z';
const TK='M-150-520C-150-640 150-640 150-520L150-60C150 6-150 6-150-60Z';
const LH='M0-250C120-250 176-190 170-110C164-30 90 6 0 6C-90 6-164-30-170-110C-176-190-120-250 0-250Z',LB='M-84-300C-150-200-170-90-150-20C-120 14 120 14 150-20C170-90 150-200 84-300Z';
const ST='M0-36L10-11L36-10L16 6L23 32L0 17L-23 32L-16 6L-36-10L-10-11Z';
function sheet(x,w=150,h=186){const p=new Path2D();p.roundRect(-w/2,-h/2,w,h,10);x.lineJoin='round';x.strokeStyle=INK;x.lineWidth=16;x.stroke(p);x.fillStyle='#fffdf2';x.fill(p);x.fillStyle='#d9ccff';x.beginPath();x.arc(0,-8,54,0,TAU);x.fill();x.strokeStyle=INK;x.lineWidth=7;x.stroke();x.lineCap='round';for(const k of[-1,1]){x.beginPath();x.arc(k*22,-26,11,.3,2.84);x.stroke()}x.fillStyle='#7a1030';x.beginPath();x.ellipse(0,14,17,22,0,0,TAU);x.fill();x.stroke();x.fillStyle='#b8b0d0';x.fillRect(-44,62,88,8);x.fillRect(-44,76,58,6)}
function buildEp(){DUR=ENV.__D;SH=at('h9',-.45);
 CUT.length=0;C2=[[at('h2',-.5),at('h2',.03)],[at('h4',-.45),at('h4',.12)],[at('h5',-.35),at('h5',.45)],[at('h7',-.5),at('h7',.12)],[at('h9',-.55),at('h9',0)]];CUT.push(...C2);
 spr_.bgL=clouds(96,['#0c2358','#1f55a8','#3fa0e0','#c8f4ff']);spr_.bgV=clouds(107,['#5a1440','#c8402e','#ff9a3a','#ffe89a']);
 HB.bost=body(560,440,280,320,CL,{fill:['#efe6ff','#b9a4f5','#7a63d8'],glow:'#c8b0ff',shade:'#4a329aaa',rim:'#fff'},{gb:60,sh:70,dx:22,dy:14,box:[0,-250,0,0],hi:x=>{x.fillStyle='#fffc';x.beginPath();x.ellipse(-110,-176,13,28,.6,0,TAU);x.fill()}});
 const face=(f,g)=>body(720,860,360,790,BH,{fill:f,glow:g,shade:'#7a3a2299',rim:'#ffe6c8'},{gb:40,sh:70,dx:22,dy:14,box:[-60,-712,60,-246]});
 HB.p1=face(['#f0b88a','#d8905e'],'#fff0');HB.p2=face(['#c98a5a','#a8683c'],'#fff0');HB.p3=face(['#ffdcb8','#f6b88c'],'#fff0');
 const bod=(a,b,sh,tex)=>body(760,420,380,360,'M-120-266Q0-230 120-266C220-256 280-170 296 40L-296 40C-280-170-220-256-120-266Z',{fill:[a,b],glow:'#0005',shade:sh,rim:'#fff'},{gb:20,box:[0,-266,0,40],tex});
 HB.b1=bod('#b06ae0','#7a35b0','#40107aaa',x=>{const r=rng(5);for(let i=0;i<26;i++){const a=(r()-.5)*560,b=-240+r()*280;x.fillStyle=['#ffd0ea','#ffe48a'][i%2];for(let j=0;j<5;j++){x.beginPath();x.arc(a+Math.cos(j*1.257)*9,b+Math.sin(j*1.257)*9,7,0,TAU);x.fill()}x.fillStyle='#ff7a4a';x.beginPath();x.arc(a,b,5,0,TAU);x.fill()}});
 HB.b2=bod('#4fc08a','#1f8a5a','#0a4a34aa',x=>{x.strokeStyle='#fff8';x.lineWidth=8;for(let i=-5;i<6;i++)x.stroke(P(`M${i*60}-280L${i*60} 60`))});HB.b3=bod('#ff6f91','#d83a6a','#7a0f3aaa',x=>{x.fillStyle='#ffe35a';x.save();x.translate(0,-90);x.scale(1.9,1.9);x.fill(P(ST));x.restore()});
 HB.bun=spS(700,560,350,850,x=>{stick(x,EL(0,-772,92,74),'#c9c4d8',14,34);const d='M-212-470C-268-600-220-752-60-752C0-772 60-752 60-752C220-752 268-600 212-470C196-560 168-624 70-664Q0-690-70-664C-168-624-196-560-212-470Z';stick(x,d,'#d8d4e6');x.strokeStyle='#a8a2c0';x.lineWidth=9;['M-180-590Q-140-690-50-716','M180-590Q140-690 50-716','M-50-790Q0-830 50-790','M-40-760Q0-790 46-758'].forEach(q=>x.stroke(P(q)))});
 HB.cop=spS(700,520,350,850,x=>{stick(x,'M-206-560C-230-760-110-800 0-800C110-800 230-760 206-560Q0-620-206-560Z','#2f9a6a');shape(x,'M-216-566Q0-640 216-566L200-516Q0-570-200-516Z','#1c6a48',13);shape(x,EL(0,-690,44,40),'#ffd23e',11);x.fillStyle=INK;x.font='46px Lilita One';x.textAlign='center';x.textBaseline='middle';x.fillText('8',0,-687)});
 HB.pelo=spS(760,640,380,860,x=>{stick(x,'M-210-440C-280-600-230-790 0-790C230-790 280-600 210-440C206-540 180-600 120-620Q20-560-90-640C-160-610-200-560-210-440Z','#ff5fa8');x.strokeStyle='#ffa8d4';x.lineWidth=12;['M-170-620Q-130-730-20-752','M30-752Q130-740 176-630'].forEach(q=>x.stroke(P(q)));x.strokeStyle=INK;x.lineWidth=40;x.stroke(P('M-214-480C-250-900 250-900 214-480'));x.strokeStyle='#38d8e8';x.lineWidth=24;x.stroke(P('M-214-480C-250-900 250-900 214-480'));for(const k of[-1,1])shape(x,EL(k*214,-470,40,66),'#38d8e8',13)});
 HB.tank=body(520,820,260,720,TK,{fill:['#9af0ff','#35b4ee','#1a5fc0'],glow:'#8fe8ff',shade:'#0a2a7aaa',rim:'#fff'},{gb:60,sh:80,box:[-60,-610,60,0],tex:x=>{x.fillStyle='#fff';x.fillRect(-200,-190,400,120);x.fillStyle='#1a4fb0';x.font='104px Lilita One';x.textAlign='center';x.textBaseline='middle';x.fillText('O',-22,-126);x.font='60px Lilita One';x.fillText('2',36,-104)},hi:x=>{x.fillStyle='#fffb';x.beginPath();x.ellipse(-112,-440,12,60,.06,0,TAU);x.fill()}});
 const fur=(f,n)=>{HB['lh'+n]=body(520,440,260,340,LH,{fill:f,glow:'#fff0',shade:'#9a4a1499',rim:'#fff2c8'},{gb:20,sh:60,dx:18,dy:12,box:[0,-250,0,0],tex:x=>{x.fillStyle='#fff3da';x.beginPath();x.ellipse(0,-34,92,58,0,0,TAU);x.fill()}});HB['lb'+n]=body(480,460,240,370,LB,{fill:f,glow:'#0004',shade:'#9a4a1499',rim:'#fff2c8'},{gb:20,sh:60,dx:18,dy:12,box:[0,-300,0,0],tex:x=>{x.fillStyle='#fff3da';x.beginPath();x.ellipse(0,-110,72,110,0,0,TAU);x.fill()}})};fur(['#ffd06a','#f0a030'],0);fur(['#ffdf9a','#f2b860'],1);
 HB.mane=spS(760,760,380,380,x=>{const ps=[];for(let i=0;i<15;i++){const a=i/15*TAU;ps.push(EL(Math.cos(a)*190,Math.sin(a)*178,82,82))}ps.push(EL(0,0,210,200));for(const[c,w]of[[CREAM,34],[INK,16]]){x.strokeStyle=c;x.lineWidth=w;ps.forEach(p=>x.stroke(P(p)))}const g=x.createLinearGradient(0,-270,0,270);g.addColorStop(0,'#d8602a');g.addColorStop(1,'#7a2418');x.fillStyle=g;ps.forEach(p=>x.fill(P(p)));x.strokeStyle='#ff9a5a99';x.lineWidth=10;x.lineCap='round';for(let i=0;i<15;i++){const a=i/15*TAU;x.beginPath();x.arc(Math.cos(a)*190,Math.sin(a)*178,46,a-.7,a+.7);x.stroke()}});
 spr_.sheet=spS(190,230,95,115,x=>sheet(x))}
/* bostezo: envolvente y cuerpo */
const yv=(t,a,b)=>io(pr(t,a,a+.55))*(1-io(pr(t,b-.4,b)));
function yw(s,v,k=1){if(v<=.02)return s;s.talk=[lerp(s.talk[0],1.2+Math.sin(Z.t*30)*.025,v),lerp(s.talk[1],.4,v)];if(v>.25)s.face=FA.yawn;s.rot-=.09*v*k;if(s.sq!=null)s.sq+=.05*v;if(s.sy)s.sy*=1+.06*v;if(s.hr!=null)s.hr=-.13*v;return s}
function tears(x,t,v,ex,y){if(v<.6)return;for(const k of[-1,1]){const p=(t*1.1+(k>0?.4:0))%1;x.save();x.translate(k*(ex+p*24),y+p*70);x.scale(1-p*.4,1-p*.4);const d=P('M0-24C13-4 16 14 0 18C-16 14-13-4 0-24Z');x.globalAlpha=1-p*p;x.strokeStyle=INK;x.lineWidth=6;x.stroke(d);x.fillStyle='#8fe1ff';x.fill(d);x.restore()}}
/* la nube */
function bost(x,t,X_,Y_,sc,s){if(sc<=.02)return;x.save();x.translate(X_,Y_+(s.y||0));x.rotate(s.rot||0);x.scale(sc*(s.sx||1),sc*(s.sy||1));const w=Math.sin(t*7)*22;
 {const p=new Path2D();p.moveTo(-60,-30);p.bezierCurveTo(-50,50,-10+w,70,20+w,130);p.bezierCurveTo(40+w,70,70,40,70,-30);x.lineJoin='round';x.strokeStyle=CREAM;x.lineWidth=34;x.stroke(p);x.strokeStyle=INK;x.lineWidth=16;x.stroke(p);x.fillStyle='#8a74e0';x.fill(p)}
 arm(x,-128,-84,-1,s.aL,66,24,'#b9a4f5','#efe6ff',s.pointL);x.drawImage(HB.bost,-280,-320);
 const f=s.face,E={...f,lx:s.lx||0,ly:s.ly||0,open:f.open*blink(t,1.3),bc:'#4a329a'};cheeks(x,96,-70,'#ff8ac8aa',24);eye(x,-50+(s.lx||0)*8,-122,38,E,'#ff8a3a','#b9a4f5',-1);eye(x,50+(s.lx||0)*8,-122,38,E,'#ff8a3a','#b9a4f5',1);mouth(x,(s.lx||0)*9,-54,48,...s.talk,f.smile);
 {const b=Math.sin(t*5)*16;x.save();x.translate(-6,-212);x.rotate(-.1);const d=`M-96 14C-90-70-20-120 60-116C120-112 ${168+b}-60 ${176+b} 0C140-34 110-40 92-34L98 14Q0-16-96 14Z`;stick(x,d,'#3a58d8',14,34);x.save();x.clip(P(d));x.fillStyle='#ffe35a';for(const[a,c]of[[-30,-40],[40,-76],[112,-66],[30,-20]]){x.save();x.translate(a,c);x.scale(.42,.42);x.fill(P(ST));x.restore()}x.restore();stick(x,EL(176+b,16,27,27),'#fff',12,28);stick(x,'M-108 20Q0-20 108 20L104-12Q0-50-104-12Z','#fff',12,28);x.restore()}
 arm(x,128,-84,1,s.aR,66,24,'#b9a4f5','#efe6ff',s.point);x.restore()}
const BF=(t,o={})=>({face:FA.sly,aL:.3+Math.sin(t*6)*.3,aR:.3+Math.cos(t*6)*.3,talk:[0,.5],lx:0,ly:0,rot:Math.sin(t*4)*.1,point:0,pointL:0,sx:1+Math.sin(t*8)*.03,sy:1-Math.sin(t*8)*.03,...o});
function hop(t,a,b,p,q,h){const k=io(pr(t,a,b));return[lerp(p[0],q[0],k),lerp(p[1],q[1],k)-h*Math.sin(k*Math.PI)]}
function trail(x,t,f,n=7){for(let i=n;i>0;i--){const[a,b]=f(t-i*.028);x.globalAlpha=.5*(1-i/n);x.fillStyle='#d8c8ff';x.beginPath();x.arc(a,b-70,54*(1-i/n)+14,0,TAU);x.fill()}x.globalAlpha=1}
/* pasajeros */
const PS={dona:{h:'p1',b:'b1',top:'bun',skin:'#e8a878',iris:'#6a4a2a',hc:'#e4a070',sl:'#9a50cc',nose:'#c87848',gl:1,bc:'#a8a2c0'},don:{h:'p2',b:'b2',top:'cop',skin:'#bc7c4c',iris:'#4a2a1a',hc:'#b87848',sl:'#38a874',nose:'#8a4a26',mu:1,bc:'#2a1a1a'},chava:{h:'p3',b:'b3',top:'pelo',skin:'#fccaa0',iris:'#2fa0c0',hc:'#fccaa0',sl:'#f05880',nose:'#e89068',bc:'#c83a80',lash:1}};
function per(x,t,id,X_,Y_,sc,s){const o=PS[id];x.save();x.translate(X_,Y_+(s.y||0));x.scale(sc,sc);x.drawImage(HB[o.b],-380,-360);
 x.save();x.translate(0,-230);x.rotate(s.rot);x.scale(1-s.sq*.6,1+s.sq);x.translate(0,230);x.drawImage(HB[o.h],-360,-790);if(o.top=='bun')x.drawImage(HB.bun,-350,-850);if(o.top=='cop')x.drawImage(HB.cop,-350,-850);if(o.top=='pelo')x.drawImage(HB.pelo,-380,-860);
 const f=s.face,lx=s.lx,E={...f,lx,ly:s.ly,open:f.open*blink(t,X_*.013),bc:o.bc,bw:.3,lash:o.lash};cheeks(x,132,-398,'#ff5a6a66',34);eye(x,-74+lx*10,-500,46,E,o.iris,o.skin,-1);eye(x,74+lx*10,-500,46,E,o.iris,o.skin,1);
 if(o.gl){x.strokeStyle=INK;x.lineWidth=15;for(const k of[-1,1]){x.beginPath();x.arc(k*76+lx*4,-498,68,0,TAU);x.stroke()}x.strokeStyle='#ffd23e';x.lineWidth=7;for(const k of[-1,1]){x.beginPath();x.arc(k*76+lx*4,-498,68,0,TAU);x.stroke();x.fillStyle='#ffffff2a';x.fill()}x.strokeStyle=INK;x.lineWidth=11;x.stroke(P('M-10-504Q0-514 10-504'))}
 mouth(x,lx*12,-318,70,...s.talk,f.smile);shape(x,EL(lx*16,-410,38,31),o.nose,12);x.fillStyle='#fff9';x.beginPath();x.ellipse(-12+lx*16,-420,10,6,-.4,0,TAU);x.fill();
 if(o.mu)shape(x,`M${lx*14}-372C-40-396-100-380-128-332C-90-346-50-340 ${lx*14}-352C50-340 90-346 128-332C100-380 40-396 ${lx*14}-372Z`,'#2a1a1a',9);
 tears(x,t,s.v||0,150,-520);x.restore();
 const H=s.hands;if(H){armTo(x,-216,-170,H[0],H[1],-60,54,o.sl,o.hc,s.hm||0,36);armTo(x,216,-170,H[2],H[3],60,54,o.sl,o.hc,s.hm||0,36)}x.restore()}
const PO=(t,o={})=>({face:FA.cute,talk:[0,.5],lx:0,ly:0,rot:Math.sin(t*2.2+(o.p||0))*.03,sq:Math.sin(t*3+(o.p||0))*.012,v:0,...o});
const pyw=(s,v)=>{yw(s,v);s.v=v;return s};
function betoY(x,t,X_,Y_,sc,o){const s=pyw(PO(t,o),o.vv||0),B={x:X_,y:Y_+(s.y||0),sc,heat:0,rot:s.rot,sq:s.sq,lx:s.lx,ly:s.ly,face:s.face,talk:s.talk,taco:-1,hands:o.hands||[-120,-60,120,-60],hm:o.hm||0,drip:0};beto(x,t,B);if(s.v>.6){x.save();x.translate(X_,Y_);x.scale(sc,sc);tears(x,t,s.v,160,-540);x.restore()}}
function vig(x,a=.5){const g=x.createRadialGradient(540,960,620,540,960,1300);g.addColorStop(0,'#1a062000');g.addColorStop(1,`rgba(26,6,32,${a})`);x.fillStyle=g;x.fillRect(0,0,W,H)}
function pill(x,s,X_,Y_,k,c='#d81f3a',sz=50){if(k<=.01)return;x.save();x.translate(X_,Y_);x.scale(k,k);x.font=sz+'px Lilita One';x.textAlign='center';x.textBaseline='middle';const w=x.measureText(s).width+56,q=new Path2D();q.roundRect(-w/2,-sz*.85,w,sz*1.7,26);x.strokeStyle=INK;x.lineWidth=20;x.stroke(q);x.strokeStyle=c;x.lineWidth=8;x.stroke(q);x.fillStyle='#fffaf0';x.fill(q);x.fillStyle=c;x.fillText(s,0,3);x.restore()}
/* ---- 1 y 6: estudio ---- */
function est(x,t){const end=t>20,u=end?t-DUR:t;Z.t=t;const T0=at('n1'),T1=at('h10');
 back0(x,spr_.bgS,u);rays(x,540,1050,u,'rgba(170,255,200,.055)');
 const r=rng(61);for(let i=0;i<16;i++){const a=r()*1080,sp=60+r()*70,b=((r()*2100-u*sp)%2100+2100)%2100-90,s=.28+r()*.42,g=r()*6;x.save();x.globalAlpha=.34+s*.6;x.translate(a+Math.sin(u+i)*24,b);x.rotate(Math.sin(u*1.3+g)*.35);x.scale(s,s);x.drawImage(spr_.qm[i%4],-100,-120);x.restore()}
 const c=end?{x:kf(t,[[T0-.1,540],[T0+.4,540],[T1,540]]),y:kf(t,[[T0,950],[T1,950],[T1+2,900],[T1+2.6,1010],[at('h10',4.6),1010],[at('h11',.3),960]]),z:kf(t,[[at('h9'),1.02],[at('h9',2.6),1.1],[T0,1.02],[T1,1.0],[T1+1.95,1.06],[T1+3,1.26],[at('h10',4.5),1.28],[at('h11',.4),1.02],[DUR,1]]),sh:5*yv(t,T1+2.1,T1+4.6)}:{x:540,y:kf(t,[[0,960],[3.3,945]]),z:kf(t,[[0,1],[2.2,1.05],[3.3,1.08]])};
 cm(x,c,()=>{x.fillStyle=INK;x.beginPath();x.ellipse(540,1598,472,112,0,0,TAU);x.fill();const g=x.createLinearGradient(80,0,1000,0);g.addColorStop(0,'#ff8a3a');g.addColorStop(1,'#e8355f');x.fillStyle=g;x.beginPath();x.ellipse(540,1590,458,98,0,0,TAU);x.fill();x.fillStyle='#ffe9b8';x.beginPath();x.ellipse(540,1562,440,86,0,0,TAU);x.fill();x.fillStyle='#fff8e0';x.beginPath();x.ellipse(540,1556,380,66,0,0,TAU);x.fill();
  for(let i=0;i<13;i++){const a=Math.PI*(.06+i*.0735),on=((Math.floor(u*5)+i)%3+3)%3==0;x.fillStyle=on?'#fff6a0':'#ffc04a';x.strokeStyle=INK;x.lineWidth=5;x.beginPath();x.arc(540+Math.cos(a)*462,1586+Math.sin(a)*92,on?15:11,0,TAU);x.stroke();x.fill()}
  if(!end){const k1=spr(t-.62,2.6,7),k2=spr(t-1.75,2.6,7);
   if(k2>.01){x.save();x.translate(178,720+Math.sin(t*3)*8);x.rotate(-.06);x.scale(k2,k2);const p=P(EL(0,0,158,158));x.strokeStyle=CREAM;x.lineWidth=36;x.stroke(p);x.strokeStyle=INK;x.lineWidth=20;x.stroke(p);x.fillStyle='#ffb03a';x.fill(p);x.save();x.clip(p);per(x,t,'dona',0,262,.52,pyw(PO(t),yv(t,2.0,9)));x.restore();x.restore()}
   if(k1>.01)bost(x,t,905,770+Math.sin(t*3)*14,.62*k1,BF(t,{lx:-.8,face:t>1.75?FA.laugh:FA.sly}));
   const s=seq(t,[[-1,{aL:.35,aR:.35,point:2,pointL:2,face:FA.cute}],[.1,{aL:.55,aR:.6,point:2,pointL:2,face:FA.wow}],[.62,{aL:-.8,aR:.5,point:1,lx:.8,ly:-.3,face:FA.wow,rot:.07}],[1.3,{aL:-.6,aR:.45,point:2,wave:1,face:FA.think}],[1.8,{aL:.5,aR:-.7,pointL:1,lx:-.8,ly:-.3,face:{...FA.wow,smile:1},rot:-.09}],[2.9,{aL:.4,aR:.4,point:2,pointL:2,face:FA.laugh}]],['h1']);mapo(x,t,540,1560,1.24,s)}
  else{// pensarlo: globo con la nube dormida
   const kt=spr(t-at('h9',2.25),2.6,7)*(1-io(pr(t,at('h9',3.5),at('h9',3.62)))),ko=t>at('h9',1.35)&&t<at('h9',2.25);
   if(ko)for(let i=0;i<3;i++){const p=(t*1.6+i/3)%1;x.save();x.globalAlpha=1-p;for(const[cc,w]of[[INK,22],['#ffe35a',12]]){x.strokeStyle=cc;x.lineWidth=w;x.lineCap='round';x.beginPath();x.arc(850,1130,60+p*170,-.8,.8);x.stroke()}x.restore()}
   if(kt>.01){x.save();x.translate(775,745+Math.sin(t*3)*8);x.scale(kt,kt);for(const[a,b,q]of[[-96,250,20],[-60,200,30]])stick(x,EL(a,b,q,q),'#fff',12,28);stick(x,'M-150 110C-230 100-230-20-160-40C-170-140-50-180 0-120C60-180 180-130 160-40C240-10 220 110 140 110C100 160 40 150 0 124C-50 160-110 150-150 110Z','#fff',14,34);bost(x,t,0,80,.56,BF(t,{face:FA.yawn,talk:[.25+.2*Math.sin(t*3),.4],aL:-.5,aR:-.5}));x.restore()}
   // escena de la nube hacia camara y clavado
   const X0=at('h9',3.55),dv0=T1+1.55,dv1=T1+2.1,hit=T1+4.5;
   const vy=yv(t,T1+2.1,T1+4.62);
   const s=seq(t,[[SH-1,{face:FA.cute}],[at('h9',.05),{aL:-.6,aR:.55,point:1,face:FA.sly,rot:.04}],[at('h9',1.1),{aL:-.7,aR:.95,point:2,lx:.8,face:FA.wow,rot:.12}],[at('h9',2.2),{aL:-.6,aR:.75,point:1,lx:.7,ly:-.7,face:FA.think,rot:-.05}],[at('h9',3.5),{aL:.6,aR:.6,point:2,pointL:2,lx:.6,ly:-.4,face:FA.wow}],[T0+.1,{aL:-.4,aR:-.3,lx:.4,ly:-.3,face:FA.scared}],[T1+.05,{aL:.5,aR:.5,flap:1,point:2,pointL:2,ly:-.4,face:FA.scared,rot:-.1}],[T1+.75,{aL:.6,aR:.6,flap:1,point:2,pointL:2,ly:-.4,face:FA.scared,rot:.1}],[T1+1.5,{aL:.7,aR:.7,point:2,pointL:2,ly:-.8,face:FA.scared}],[T1+2.5,{aL:.95,aR:.95,hop:0,face:FA.scared}],[hit,{aL:-.5,aR:.5,point:1,face:FA.laugh}],[at('h11',.9),{aL:.35,aR:.35,point:2,pointL:2,face:FA.cute,hop:.5}]],['h9','h10','h11']);
   if(t>T1+1.6&&t<T1+2.15)s.talk=[.95,.5];yw(s,vy,.6);mapo(x,t,540,1560,1.24,s);
   if(t>X0&&t<dv1){const big=io(pr(t,T0-.1,T0+.45))*(1-io(pr(t,T1-.05,T1+.5))),pos=q=>{const k=io(pr(q,dv0,dv1)),b=io(pr(q,T0-.1,T0+.45))*(1-io(pr(q,T1-.05,T1+.5))),h0=[lerp(860,540,b),lerp(820,1330,b)+Math.sin(q*3)*16];const a=[lerp(h0[0],540,k),lerp(h0[1],1500,k)-300*Math.sin(k*Math.PI)];return a};const[a,b]=pos(t),k=pr(t,dv0,dv1);if(k>0)trail(x,t,pos);
    const e=tk('n1',t),sc=lerp(.72,2.15,big)*spr(t-X0,2.4,7)*(1-io(k)*.86);bost(x,t,a,b,sc,BF(t,{talk:e,face:t<T0+1.35?FA.laugh:FA.evil,lx:big>.5?0:-.7,ly:big>.5?0:.4,aL:big>.3?.75:.4,aR:big>.3?.35+Math.sin(t*9)*.12:.4,point:big>.3?1:0,rot:k>0?k*7:Math.sin(t*5)*.07,sy:1+e[0]*.06}))}
   if(vy>.5){x.save();x.translate(540,1560);x.scale(1.24,1.24);tears(x,t,vy,190,-470);x.restore()}}
 })}
/* ---- 2: camion ---- */
function camion(x,t){Z.t=t;const Y1=at('d1',.2),Y1b=at('d1',1.6),N0=at('d1',1.45),B0=at('b1',2.3),YB=at('b1',2.6),YBe=at('b1',5.5),G=at('h3',.35);
 const c={x:kf(t,[[at('h2'),540],[at('d1',-.5),540],[at('d1'),380],[at('d1',2.4),420],[at('b1',.1),640],[at('b1',2.4),650],[at('b1',5.1),620],[G,540]]),y:kf(t,[[at('h2'),960],[at('d1',-.5),960],[at('d1'),1010],[at('b1',2.4),1010],[at('b1',5.1),1010],[G,960]]),z:kf(t,[[at('h2'),1],[at('d1',-.5),1.04],[at('d1',.05),1.3],[at('d1',2.4),1.24],[at('b1',.15),1.26],[at('b1',2.3),1.3],[YB+.8,1.46],[YBe-.3,1.46],[G,1],[at('h4'),1.04]]),r:Math.sin(t*2.1)*.008,sh:2.4+(t>YB&&t<YBe?3:0)};
 x.fillStyle='#7a2a4a';x.fillRect(0,0,W,H);
 cm(x,c,()=>{const bp=Math.abs(Math.sin(t*5.2))*7+Math.sin(t*13)*2;x.save();x.translate(0,bp);
  let g=x.createLinearGradient(0,-200,0,1500);g.addColorStop(0,'#a83a2e');g.addColorStop(.3,'#e8643a');g.addColorStop(.32,'#ffc04a');g.addColorStop(.7,'#ff9a3a');g.addColorStop(1,'#c8502e');x.fillStyle=g;x.fillRect(-400,-300,1900,2000);
  // ventanas con ciudad en movimiento
  for(let i=-1;i<4;i++){const p=new Path2D();p.roundRect(-20+i*380,500,340,430,46);x.strokeStyle=INK;x.lineWidth=46;x.stroke(p);x.strokeStyle='#fff2d0';x.lineWidth=26;x.stroke(p);x.save();x.clip(p);g=x.createLinearGradient(0,500,0,930);g.addColorStop(0,'#4ac0f4');g.addColorStop(1,'#d8fbff');x.fillStyle=g;x.fillRect(-60+i*380,480,420,480);
   for(let L=0;L<2;L++)for(let j=0;j<16;j++){const w=L?150:110,sp=L?420:190,a=(((j*w*1.06-t*sp)%(16*w*1.06))+16*w*1.06)%(16*w*1.06)-420,h=(L?120:210)+((j*73)%(L?110:150));x.fillStyle=L?['#ff7a9a','#ffd25a','#5ad0b0','#b08aff'][j%4]:'#8fc8e8';x.fillRect(a,930-h,w,h);x.fillStyle=L?'#ffffff88':'#ffffff44';for(let q=0;q<3;q++)for(let z=0;z<3;z++)x.fillRect(a+16+q*(w/3.4),930-h+20+z*40,w*.14,20)}
   x.fillStyle='#ffffff40';x.beginPath();x.moveTo(20+i*380,480);x.lineTo(130+i*380,480);x.lineTo(-10+i*380,960);x.lineTo(-120+i*380,960);x.fill();x.restore()}
  x.save();x.globalCompositeOperation='lighter';for(let i=-1;i<4;i++)glow(x,150+i*380,740,330,'rgba(180,230,255,.28)','rgba(120,200,255,0)');x.restore();
  // pasamanos y agarraderas
  x.fillStyle=INK;x.fillRect(-400,388,1900,40);x.fillStyle='#e8eef8';x.fillRect(-400,396,1900,24);x.fillStyle='#fff';x.fillRect(-400,399,1900,7);
  for(let i=0;i<6;i++){x.save();x.translate(-60+i*236,412);x.rotate(Math.sin(t*3.4+i*.5)*.2);const p=P('M0 0L0 84');tube(x,p,16,'#3a4a7a');x.lineJoin='round';const q=P('M0 84L-38 150L38 150Z');for(const[cc,w]of[[INK,34],['#ff5a6a',18]]){x.strokeStyle=cc;x.lineWidth=w;x.stroke(q)}x.restore()}
  const gang=(i)=>yv(t,G+.25+i*.32,at('h4',.6)),near=t<G;
  // fila de atras
  const bk=(id,X_,i)=>per(x,t,id,X_,1290,.6,pyw(PO(t,{p:i*2,lx:near?(t>N0&&t<YB?.4:Math.sin(t*.9+i)*.6):0,ly:.1,face:t>YB+.6&&near?FA.scared:i==1?FA.woozy:FA.cute}),gang(i)));
  bk('don',120,0);bk('chava',900,2);
  {const s=seq(t,[[0,{aL:-.5,aR:-.5,face:FA.cute}],[YB+.5,{aL:.3,aR:.3,face:FA.scared,lx:.4}],[G+.5,{aL:.7,aR:.7,face:FA.cute,hop:0}]],[]);yw(s,gang(1));x.save();x.translate(505,1330);x.scale(.86*s.sx,.86*s.sy);x.rotate(s.rot);HOST.nina(x,t,s);x.restore()}
  // respaldos
  for(let i=0;i<3;i++){const p=new Path2D();p.roundRect(-70+i*390,1120,370,420,70);x.lineJoin='round';x.strokeStyle=CREAM;x.lineWidth=34;x.stroke(p);x.strokeStyle=INK;x.lineWidth=18;x.stroke(p);const q=x.createLinearGradient(0,1120,0,1500);q.addColorStop(0,'#3ad0c0');q.addColorStop(1,'#14727a');x.fillStyle=q;x.fill(p);x.strokeStyle='#ffffff66';x.lineWidth=12;x.lineCap='round';x.beginPath();x.moveTo(-10+i*390,1158);x.lineTo(150+i*390,1158);x.stroke()}
  // dona Meche
  const vd=Math.max(yv(t,Y1,Y1b+.1),yv(t,G+.9,at('h4',.6)));
  per(x,t,'dona',255,1500,.84,pyw(PO(t,{talk:tk('d1',t),lx:t>N0?.5:0,ly:.1,face:t<Y1?FA.woozy:t<N0+.9?FA.cute:FA.laugh,hands:vd>.4?[-120,-60,70,-250]:[-110,-60,110,-60],hm:0}),vd));
  // beto
  const vb=Math.max(yv(t,YB,YBe),yv(t,G+.7,at('h4',.6))),pan=t>N0+.4&&t<YB;
  betoY(x,t,730,1500,.9,{vv:vb,talk:tk('b1',t),lx:pan?-.7:t<N0?(t>Y1?-.7:.2):0,ly:pan?-.3:0,face:pan?FA.scared:t>YBe&&t<G+.8?FA.teary:FA.cute,hands:pan?[-190+Math.sin(t*24)*30,-330,190+Math.cos(t*24)*30,-330]:vb>.4?[-320,-430,320,-430]:[-120,-60,120,-60],hm:pan||vb>.4?2:0,rot:pan?Math.sin(t*13)*.09:Math.sin(t*2)*.03,y:t<Y1?Math.sin(t*5.2)*4:0});
  // tablero
  x.fillStyle=INK;x.fillRect(-400,1492,1900,18);g=x.createLinearGradient(0,1510,0,2000);g.addColorStop(0,'#3a78e8');g.addColorStop(1,'#162a80');x.fillStyle=g;x.fillRect(-400,1510,1900,900);x.fillStyle='#ffe35a';x.fillRect(-400,1560,1900,26);x.fillStyle='#fff8';x.fillRect(-400,1512,1900,8);
  x.restore();
  // la nube brinca de boca en boca
  const M1=[262,1290],M2=[730,1262];
  if(t>N0-.05&&t<B0+.38){const w0=[470,900],path=q=>q<N0+.55?hop(q,N0,N0+.55,M1,w0,130):q<B0-.1?[w0[0]+110*pr(q,N0+.55,B0)+Math.sin(q*2.6)*60,w0[1]+Math.sin(q*4)*34]:hop(q,B0-.1,B0+.36,[w0[0]+110+Math.sin((B0-.1)*2.6)*60,w0[1]],M2,170);const[a,b]=path(t);trail(x,t,path);const k=t<N0+.5?pr(t,N0,N0+.45):1-io(pr(t,B0+.05,B0+.36))*.85;bost(x,t,a,b,.66*Math.max(.12,k),BF(t,{lx:t>N0+.6?.7:0,ly:.3,face:t>N0+1.4&&t<B0?FA.evil:FA.laugh,rot:t>B0?(t-B0)*9:Math.sin(t*5)*.12}))}
  if(t>G-.35){const P0=[[730,1262],[120,1080],[505,1090],[900,1080],[262,1290],[540,820]],q=(t-G+.3)/.34,path=z=>{const v=cl((z-G+.3)/.34,0,4.999),i=Math.floor(v),k=v-i;return[lerp(P0[i][0],P0[i+1][0],k),lerp(P0[i][1],P0[i+1][1],k)-190*Math.sin(k*Math.PI)]};if(t<G+1.4)trail(x,t,path);const e=t>G+1.4,[a,b]=e?[540+Math.sin(t*3)*50,820+Math.sin(t*5)*30]:path(t);bost(x,t,a,b,e?.6+.12*spr(t-G-1.4,2.6,6):.5,BF(t,{face:FA.laugh,aL:e?.9:.3,aR:e?.9:.3,rot:e?Math.sin(t*6)*.16:q*4}))}
  const s=seq(t,[[0,{face:FA.cute}],[at('h2',.1),{aL:.35,aR:-.6,pointL:1,lx:-.7,ly:-.4,face:FA.wow}],[at('h2',1.7),{aL:-.6,aR:-.6,lx:-.7,ly:-.4,face:FA.laugh,rot:-.06}],[at('h2',3.4),{aL:.5,aR:-.3,pointL:1,lx:-.7,ly:-.3,face:FA.sly,rot:.06}],[at('b1',.2),{aL:-.4,aR:-.4,lx:-.6,ly:-.5,face:FA.wow}],[B0,{aL:.6,aR:.6,point:2,pointL:2,lx:-.5,ly:-.5,face:FA.scared}],[G,{aL:.7,aR:.6,point:2,pointL:2,face:FA.laugh,dance:1}]],['h2','h3']);mapo(x,t,955,1650,.7,s)});vig(x,.42)}
/* ---- 3: experimento ---- */
function lab(x,t){Z.t=t;const N=at('h4',1.92),R=at('h4',3.55),V=at('h4',5.1);back0(x,spr_.bgL,t);rays(x,540,900,t,'rgba(200,245,255,.06)');
 const c={x:540,y:kf(t,[[at('h4'),940],[N,930],[R,980],[V,990]]),z:kf(t,[[at('h4'),1.05],[N-.1,1.12],[N+.1,1.2,oc],[R-.5,1],[V,1.04],[at('h5'),1.1]]),sh:t>N?16*Math.exp(-7*(t-N)):0};
 cm(x,c,()=>{glow(x,540,900,760,'rgba(170,235,255,.5)','rgba(120,200,255,0)');
  // burbujas
  const r=rng(77);for(let i=0;i<26;i++){const a=r()*1200-60,sp=50+r()*90,b=((r()*2100-t*sp)%2100+2100)%2100-90,s=12+r()*34;x.fillStyle='#ffffff30';x.strokeStyle='#ffffffaa';x.lineWidth=5;x.beginPath();x.arc(a+Math.sin(t+i)*20,b,s,0,TAU);x.fill();x.stroke();x.fillStyle='#fffc';x.beginPath();x.arc(a+Math.sin(t+i)*20-s*.35,b-s*.35,s*.2,0,TAU);x.fill()}
  // piso
  x.fillStyle=INK;x.beginPath();x.ellipse(540,1700,900,170,0,0,TAU);x.fill();let g=x.createLinearGradient(0,1540,0,1860);g.addColorStop(0,'#d8f6ff');g.addColorStop(1,'#4a8ad0');x.fillStyle=g;x.beginPath();x.ellipse(540,1712,900,168,0,0,TAU);x.fill();x.fillRect(-400,1712,1900,900);
  const kp=spr(t-at('h4',2.6),2.2,7),v=yv(t,V,at('h5',.6)),pump=Math.sin(t*9);
  // sujetos
  const sX=[150,930];if(kp>.01){const o=(1-kp)*600;
   betoY(x,t,sX[0]-o,1690,.74,{vv:v,lx:t>V?0:.6,ly:.1,face:t<V?FA.cute:FA.yawn,sq:.02*pump});per(x,t,'dona',sX[1]+o,1690,.74,pyw(PO(t,{lx:t>V?0:-.6,ly:.1,p:2,sq:.02*pump,face:FA.cute}),v));
   // mangueras y mascarillas
   for(const k of[-1,1]){const mx=(k<0?sX[0]-o:sX[1]+o),my=1690-372*.74,p=new Path2D();p.moveTo(540+k*150,1180);p.bezierCurveTo(540+k*230,1080+pump*8,mx-k*250,1560,mx-k*66,my+66);tube(x,p,26,'#e8f8ff');x.save();x.setLineDash([26,40]);x.lineDashOffset=-t*170;x.strokeStyle='#35b4ee';x.lineWidth=16;x.lineCap='round';x.stroke(p);x.restore();const q=P(EL(mx,my,96,96+v*14));x.fillStyle='rgba(190,240,255,.34)';x.fill(q);x.strokeStyle=INK;x.lineWidth=17;x.stroke(q);x.strokeStyle='#8fe8ff';x.lineWidth=8;x.stroke(q);x.strokeStyle='#fffc';x.lineWidth=9;x.lineCap='round';x.beginPath();x.arc(mx,my,74,3.5,4.3);x.stroke()}}
  // tanque
  const ks=spr(t-at('h4',-.2),2.4,7),s=seq(t,[[0,{face:FA.proud,aL:.5,aR:.5}],[at('h4',.8),{face:FA.proud,aL:.2,aR:.7,point:1}],[N,{face:FA.scared,aL:-.5,aR:-.5}],[R,{face:FA.mad,aL:.5,aR:.5,flap:1}],[V+.35,{face:FA.teary,aL:-.7,aR:-.7}]],[]);
  x.save();x.translate(540,1600+s.y*.5);x.rotate(s.rot*.6);x.scale(ks*s.sx*1.05,ks*s.sy*1.05);shape(x,'M-46-640L46-640L46-590L-46-590Z','#9aa6bd',14);x.save();x.translate(0,-660);x.rotate(t>R?Math.sin(t*8)*.4:0);stick(x,EL(0,0,86,26),'#ff5a4a',14,32);x.restore();arm(x,-140,-330,-1,s.aL,100,30,'#35b4ee','#fff',0);x.drawImage(HB.tank,-260,-720);const E={...s.face,lx:s.lx,ly:s.ly,open:s.face.open*blink(t,.5),bc:'#0a2a6a'};cheeks(x,108,-314,'#ff8ab4aa',24);eye(x,-56,-392,44,E,'#1f7ae0','#5cc4f2',-1);eye(x,56,-392,44,E,'#1f7ae0','#5cc4f2',1);mouth(x,0,-296,54,...s.talk,s.face.smile);arm(x,140,-330,1,s.aR,100,30,'#35b4ee','#fff',s.point);x.restore();
  // tache
  const kx=spr(t-N,2.8,7)*(1-io(pr(t,R-.75,R-.55)));if(kx>.01){x.save();x.translate(540,1160);x.rotate(-.08);x.scale(kx*.82,kx*.82);for(const[cc,w]of[[CREAM,122],[INK,100],['#ff2f3f',72]]){x.strokeStyle=cc;x.lineWidth=w;x.lineCap='round';x.stroke(P('M-210-210L210 210M210-210L-210 210'))}x.restore()}
  pill(x,'EXPERIMENTO REAL, 1987',540,520,spr(t-at('h4',3.0),2.6,7)*(1-pr(t,V-.1,V+.1)),'#1a4fb0',46);
  const m=seq(t,[[0,{face:FA.think,aL:-.6,aR:.6,point:1,lx:.4,ly:-.6}],[N,{face:FA.cocky,aL:.5,aR:.5,point:2,pointL:2}],[R-.6,{face:FA.wow,aL:-.5,aR:.5,point:1,ly:-.5}],[V,{face:FA.laugh,aL:.6,aR:.6,point:2,pointL:2}]],['h4']);const mq=io(pr(t,at('h4',2.35),at('h4',2.8)));mapo(x,t,lerp(230,540,mq),lerp(1690,1668,mq),lerp(.86,.5,mq),m)});vig(x,.35)}
/* ---- 4: cerebro copion ---- */
function copion(x,t){Z.t=t;back0(x,spr_.bgB,t);const P1=at('k1',1.76),P2=at('k1',2.96),K=at('k1'),pr2=q=>Math.exp(-7*Math.max(0,t-q))*(t>q?1:0);
 const c={x:540,y:kf(t,[[at('h5'),960],[K,950]]),z:kf(t,[[at('h5',.4),1],[K,1.03],[K+1.3,1.08],[at('h6',.2),1],[at('h6',3),1.05]]),sh:1+16*(pr2(P1)+pr2(P2))};
 cm(x,c,()=>{rays(x,540,900,t,'rgba(200,150,255,.05)');
  // pantallas
  const see=t>at('h5',2.0),cp=t>P1;for(const k of[0,1]){const a=k?830:250,b=715,w=390,h=400,p=new Path2D();p.roundRect(a-w/2,b-h/2,w,h,40);x.lineJoin='round';x.strokeStyle=CREAM;x.lineWidth=38;x.stroke(p);x.strokeStyle=INK;x.lineWidth=22;x.stroke(p);x.fillStyle=k?(cp?'#ffb03a':'#2a1450'):'#2fb8c8';x.fill(p);x.save();x.clip(p);if(!k)per(x,t,'dona',a,b+338,.66,pyw(PO(t),.55+.45*Math.sin(t*2.6)));else if(cp)betoY(x,t,a,b+338,.66,{vv:.55+.45*Math.sin(t*2.6)});else{x.font='230px Lilita One';x.textAlign='center';x.textBaseline='middle';x.fillStyle=`rgba(255,227,90,${.6+.4*Math.sin(t*6)})`;x.fillText('?',a,b+14)}x.fillStyle='#ffffff14';for(let i=0;i<22;i++)x.fillRect(a-w/2,b-h/2+i*20+(t*40)%20,w,7);if(k&&t>P1&&t<P1+.2){x.fillStyle=`rgba(255,255,255,${1-(t-P1)/.2})`;x.fillRect(a-w/2,b-h/2,w,h)}x.restore();pill(x,k?'LO HACES':'LO VES',a,b+206,k?spr(t-P1,2.6,7):spr(t-at('h5',.6),2.6,7),k?'#e8501a':'#0f7a94',46)}
  {const k=spr(t-P1,2.6,7);if(k>.01){x.save();x.translate(540+Math.sin(t*10)*8,715);x.scale(k*.8,k*.8);stick(x,'M-60-26L10-26L10-66L84 0L10 66L10 26L-60 26Z','#ffe35a',16,36);x.restore()}}
  // cerebro
  const s=seq(t,[[0,{face:FA.cute,aL:.4,aR:.3}],[at('h5',2.0),{face:FA.sly,aL:-.2,aR:.7,point:1}],[K,{face:FA.wow,aL:.6,aR:.6,ly:-.7,lx:-.7}],[K+1.3,{face:FA.mad,aL:.7,aR:.1,pointL:1,ly:0}],[P1+.25,{face:FA.mad,aL:.4,aR:.1}],[P2-.2,{face:FA.mad,aL:.9,aR:.1,pointL:1}],[at('h6',.1),{face:FA.laugh,aL:.5,aR:.5,dance:1}],[at('h6',1.9),{face:FA.proud,aL:-.3,aR:-.3}]],['k1']);brain(x,t,520,1395,.94,s);
  // hojas
  const fly=(t0,i,n)=>{const q=t-t0-i*.05;if(q<0||q>2.3)return;const a=lerp(-.35,-2.5,(i*.618)%1),vv=760+((i*137)%420);x.save();x.translate(860+Math.cos(a)*vv*q*.7,1390+Math.sin(a)*vv*q*1.25+620*q*q);x.rotate(Math.sin(q*6+i)*.9+i);x.scale(.72,.72*(.35+.65*Math.abs(Math.cos(q*5+i))));x.drawImage(spr_.sheet,-95,-115);x.restore()};
  // copiadora
  const pm=6*(pr2(P1)+pr2(P2))+(t>P1?1:0),jx=Math.sin(t*70)*pm;x.save();x.translate(jx,-55);x.lineJoin='round';x.fillStyle=INK;x.fillRect(-200,1730,1500,900);x.fillStyle='#24306a';x.fillRect(-200,1746,1500,900);x.fillStyle='#ffffff18';for(let i=0;i<9;i++)x.fillRect(100+i*100,1800,56,16);stick(x,'M60 1430L1020 1430L1070 1740L10 1740Z','#e8ecf8',18,42);let g=x.createLinearGradient(0,1430,0,1740);g.addColorStop(0,'#ffffff');g.addColorStop(1,'#a0a8d0');x.fillStyle=g;x.fill(P('M60 1430L1020 1430L1070 1740L10 1740Z'));shape(x,'M130 1392L700 1392L740 1452L90 1452Z','#24306a',16);x.save();x.clip(P('M130 1392L700 1392L740 1452L90 1452Z'));if(t>P1-.1){const lx=420+Math.sin(t*7)*330;x.globalCompositeOperation='lighter';glow(x,lx,1424,190,'rgba(160,255,220,1)','rgba(80,255,200,0)')}x.restore();
  if(t>P1-.1){const lx=420+Math.sin(t*7)*330;x.save();x.globalCompositeOperation='lighter';const q=x.createLinearGradient(0,1410,0,1180);q.addColorStop(0,'rgba(140,255,210,.5)');q.addColorStop(1,'rgba(140,255,210,0)');x.fillStyle=q;x.beginPath();x.moveTo(lx-60,1410);x.lineTo(lx-150,1180);x.lineTo(lx+150,1180);x.lineTo(lx+60,1410);x.fill();x.restore()}
  shape(x,'M770 1470L970 1470L985 1530L760 1530Z','#1a1f58',14);
  const pd=pr(t,P1-.06,P1)*(1-pr(t,P1+.12,P1+.25))+pr(t,P2-.06,P2)*(1-pr(t,P2+.12,P2+.25));x.fillStyle=INK;x.beginPath();x.ellipse(250,1584,112,44,0,0,TAU);x.fill();shape(x,EL(250,1566+pd*16,88,38),'#ff3b4a',14);x.fillStyle='#fff9';x.beginPath();x.ellipse(222,1554+pd*16,26,9,-.2,0,TAU);x.fill();x.restore();
  pill(x,'COPIAR',480,1525,1,'#5a35b0',46);
  for(let i=0;i<9;i++){fly(P1,i);fly(P2,i+3)}for(let i=0;i<26;i++)fly(at('h6',-.2)+i*.13,i*2+1);
  if(t>K+1.2&&t<P2+.5)armTo(x,350,1240,250,lerp(1345,1475,pd),-40,36,'#ff8ab4','#fff',0,40);
  const m=seq(t,[[0,{face:FA.cute}],[at('h5',.5),{face:FA.wow,aL:-.6,aR:.6,point:1,ly:-.5,lx:-.4}],[at('h5',1.9),{face:FA.sly,aL:.6,aR:-.5,pointL:1,lx:-.7}],[K,{face:FA.wow,aL:-.5,aR:-.5,lx:-.7,ly:-.3}],[P1,{face:FA.scared,aL:.6,aR:.6,point:2,pointL:2}],[at('h6',.1),{face:FA.laugh,aL:.5,aR:-.4,pointL:1,lx:-.5}],[at('h6',1.7),{face:{...FA.cocky,brow:-.2},aL:.35,aR:.35,point:2,pointL:2}]],['h5','h6']);mapo(x,t,905,1650,.7,m)});vig(x,.3)}
/* ---- 5: sabana ---- */
function leon(x,t,X_,Y_,sc,s,o){x.save();x.translate(X_,Y_+s.y);x.rotate(s.rot);x.scale(sc*s.sx*(o.f||1),sc*s.sy);const n=o.n,col=n?'#f2b860':'#f0a030';
 {const w=Math.sin(t*4+X_)*50,p=new Path2D();p.moveTo(110,-40);p.bezierCurveTo(230,-30,250+w,-130,210+w,-220);tube(x,p,24,col);stick(x,EL(210+w,-232,34,44),'#8a2c1a',12,28)}
 x.drawImage(HB['lb'+n],-240,-370);for(const k of[-1,1])stick(x,EL(k*66,-6,56,34),n?'#ffdf9a':'#ffd06a',13,30);
  x.save();x.translate(0,-286);x.rotate(s.hr||0);if(o.mane){x.save();x.translate(0,-116);x.rotate(Math.sin(t*3)*.04);x.drawImage(HB.mane,-380,-380);x.restore()}for(const k of[-1,1]){shape(x,EL(k*122,-222,48,48),n?'#ffdf9a':'#ffd06a',14);x.fillStyle='#e88a6a';x.beginPath();x.arc(k*122,-222,24,0,TAU);x.fill()}x.drawImage(HB['lh'+n],-260,-340);
 const f=s.face,E={...f,lx:s.lx,ly:s.ly,open:f.open*blink(t,X_*.011),bc:'#7a2c1a',lash:o.lash};cheeks(x,118,-66,'#ff7a5a77',26);eye(x,-66+s.lx*8,-134,42,E,'#c8641a',n?'#f8cc7c':'#f8b84c',-1);eye(x,66+s.lx*8,-134,42,E,'#c8641a',n?'#f8cc7c':'#f8b84c',1);mouth(x,s.lx*8,-30,54,...s.talk,f.smile);shape(x,`M${-34+s.lx*10}-84Q${s.lx*10}-100 ${34+s.lx*10}-84Q${20+s.lx*10}-54 ${s.lx*10}-50Q${-20+s.lx*10}-54 ${-34+s.lx*10}-84Z`,'#6a2418',9);tears(x,t,s.v||0,140,-150);x.restore();
 for(const k of[-1,1])arm(x,k*92,-180,k,k<0?s.aL:s.aR,(k<0?s.aL:s.aR)>0?(o.mane?235:190):120,44,col,n?'#ffdf9a':'#ffd06a',0);x.restore()}
function sabF(x,t){// sol
  x.save();x.globalCompositeOperation='lighter';glow(x,540,860,620,'rgba(255,230,130,.75)','rgba(255,160,60,0)');x.restore();x.fillStyle='#fff0a8';x.beginPath();x.arc(540,860,250,0,TAU);x.fill();
  // lomas y acacias
  x.fillStyle='#a83a3a';x.fill(P('M-400 1160C-100 1040 200 1100 480 1120C760 1140 1000 1030 1500 1110L1500 1500L-400 1500Z'));for(const[a,b,s]of[[60,1110,1],[1010,1080,.8]]){x.save();x.translate(a,b);x.scale(s,s);x.rotate(Math.sin(t*1.2+a)*.012);x.fillStyle='#4a142a';x.fill(P('M-14 0Q0-120-30-220L-10-226L8-140Q30-190 70-226L86-214Q30-150 18 0Z'));for(const[e,f,w,h]of[[-40,-236,150,38],[80,-240,130,34],[20,-276,140,36]]){x.beginPath();x.ellipse(e,f,w,h,0,0,TAU);x.fill()}x.restore()}
  let g=x.createLinearGradient(0,1220,0,1900);g.addColorStop(0,'#ffb84a');g.addColorStop(1,'#a83c22');x.fillStyle=INK;const gd='M-400 1270C0 1200 400 1240 700 1230C1000 1220 1200 1250 1500 1230L1500 2400L-400 2400Z';x.strokeStyle=INK;x.lineWidth=16;x.stroke(P(gd));x.fillStyle=g;x.fill(P(gd));
  const grass=(y0,n,h,col,sd)=>{const r=rng(sd);for(let i=0;i<n;i++){const a=-120+r()*1320,hh=h*(.6+r()*.7),w=Math.sin(t*2.2+a*.01)*20,b=y0+r()*30;x.fillStyle=col;x.strokeStyle=INK;x.lineWidth=8;const p=P(`M${a-14} ${b}Q${a-6} ${b-hh*.5} ${a+w} ${b-hh}Q${a+10} ${b-hh*.5} ${a+16} ${b}Z`);x.stroke(p);x.fill(p)}};
  grass(1300,26,90,'#e8902e',4);
  return grass}
function sabana(x,t){Z.t=t;const L=at('h8'),Pz=L+1.95,I=L+3.25,Y=at('l1'),Go=at('l1',2.66),id=at('h7',3.15);back0(x,spr_.bgV,t);
 const c={x:540,y:kf(t,[[at('h7'),980],[L-.2,970],[L+.3,930],[Y,930]]),z:kf(t,[[at('h7'),1.02],[id,1.08],[L-.2,1.06],[L+.4,1.02],[I-.2,1.06],[Y+.3,1.1],[Go-.2,1.1],[Go+.2,1]]),sh:t>Go?6:0};
 cm(x,c,()=>{const grass=sabF(x,t);
  const go=t>Go,run=go?Math.pow(t-Go,1.5)*900:0,hp=go?-Math.abs(Math.sin((t-Go)*9))*130:0;
  const yA=Math.max(t<L+3.149?io(pr(t,L+2.45,L+3)):0,yv(t,Y-.05,Y+2.35)),yB=yv(t,Y+.7,Y+2.45),yC=yv(t,Y+1.15,Y+2.62);
  // imitacion: pata, pata, giro
  const co=(d)=>{const q=t-I-d;return q<0||go||t>Y?null:q<.62?{aL:-.9,aR:.42}:q<1.25?{aL:.42,aR:-.9}:{aL:.5,aR:.5}},cal=t<L-.1;
  const mk1=(d,ks,v,lx,i)=>{const m=co(d),w=m?wob((t-I-d)%.62,4,7)*.12:0,e=tks(ks,t),s={talk:e,face:cal?[FA.woozy,FA.cute,FA.sly][i]:m?FA.laugh:FA.cute,lx:cal?(t>at('h7',5.2)?.0:lx):0,ly:cal&&t>at('h7',5.2)?-.6:0,rot:Math.sin(t*2.4+i*2)*.03+(m?(m.aR>0&&m.aL<0?.12:m.aL>0&&m.aR<0?-.12:0):0),aL:m?m.aL:-1.0,aR:m?m.aR:-1.0,y:(m?-Math.abs(Math.sin((t-I-d)*5))*36:0)+hp,sx:1+w,sy:(1-w)*(1+Math.sin(t*3+i)*.012),hr:0};if(go){s.face=FA.laugh;s.aL=.8+Math.sin(t*18)*.4;s.aR=.8-Math.sin(t*18)*.4;s.rot=.12}s.v=v;yw(s,v);if(v>.3&&!go){s.aL=.2*v-.8;s.aR=.2*v-.8}return s};
  leon(x,t,770+run,1440,.94,mk1(.28,[],yB,-.5,1),{n:1,lash:1});leon(x,t,290+run,1470,1.12,mk1(0,['l1'],yA,.5,0),{n:0,mane:1});leon(x,t,560+run,1610,.62,mk1(.5,[],yC,.4,2),{n:1});
  grass(1760,30,130,'#ffb03a',9);
  // nube
  {const A=[1180,900],B=[330,800],Cc=[310,1130],a0=L+1.7;if(t>a0&&t<L+2.62){const path=q=>q<L+2.22?hop(q,L+1.75,L+2.2,A,B,260):hop(q,L+2.27,L+2.6,B,Cc,110);const[a,b]=path(t);trail(x,t,path);bost(x,t,a,b+30,.56*(1-pr(t,L+2.45,L+2.62)),BF(t,{face:FA.laugh,rot:(t-a0)*6}))}
  if(t>Go-.1){const X_=540+Math.sin(t*3)*30;bost(x,t,X_+run*.35,760,.6*spr(t-Go+.1,2.6,7),BF(t,{face:FA.laugh,aL:.9,aR:.9}))}}
  // ideas
  if(t<id&&t>at('h7',.4))for(let i=0;i<3;i++){const k=spr(t-at('h7',.5+i*.25),2.6,7)*(1-pr(t,id-.15,id));if(k>.01){x.save();x.translate([250,540,840][i],[800,690,800][i]+Math.sin(t*3+i)*14);x.rotate(Math.sin(t*2.4+i)*.2);x.scale(k*.95,k*.95);x.drawImage(spr_.qm[i],-100,-120);x.restore()}}
  {const k=spr(t-id,2.6,7)*(1-pr(t,L-.35,L-.15));if(k>.01){x.save();x.translate(890,1010+Math.sin(t*3)*8);x.scale(k*.42,k*.42);x.rotate(.12);x.drawImage(HB.foco,-350,-640);x.restore()}}
  const q=io(pr(t,L-.35,L+.05)),s=seq(t,[[0,{face:FA.wow}],[at('h7',.1),{face:FA.think,aL:.3,aR:.3,point:2,pointL:2,rot:.06}],[at('h7',1.4),{face:{...FA.think,brow:-.6,smile:-.3},aL:.35,aR:.35,point:2,pointL:2,rot:-.08}],[id,{face:FA.wow,aL:-.6,aR:.85,point:1}],[at('h7',4.7),{face:FA.cute,aL:.2,aR:.2,point:2,pointL:2,dance:1}],[L,{face:FA.wow,aL:.5,aR:-.6,pointL:1,lx:-.8,ly:-.3}],[L+2,{face:FA.laugh,aL:.5,aR:.3,lx:-.8,ly:-.3}],[I,{face:FA.wow,aL:-.6,aR:1.1,lx:-.7}],[I+.62,{face:FA.laugh,aL:1.1,aR:-.6,lx:-.7}],[I+1.25,{face:FA.laugh,aL:1,aR:1}],[Y+.1,{face:FA.cute,aL:-.5,aR:-.5,lx:-.7}],[Go,{face:FA.laugh,aL:.8,aR:.8,flap:1}]],['h7','h8']);if(go)s.y+=hp;mapo(x,t,lerp(540,955,q)+run*.8,lerp(1700,1690,q),lerp(.98,.62,q),s)});vig(x,.35)}
/* ---- montaje ---- */
function zin(x,t,[a,b],A,B,mx,my){const k=pr(t,a,b),z=Math.exp(k*k*3);x.save();x.translate(lerp(mx,540,k),lerp(my,960,k));x.scale(z,z);x.translate(-mx,-my);A(x,t);x.restore();const r=1300*Math.pow(pr(k,.3,1),2.2);if(r>1){x.save();x.beginPath();x.arc(lerp(mx,540,k),lerp(my,960,k),r,0,TAU);x.strokeStyle=INK;x.lineWidth=60;x.stroke();x.clip();const q=lerp(.55,1,oc(k));x.translate(540,960);x.scale(q,q);x.translate(-540,-960);B(x,t);x.restore()}}
function movie(x,t){x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;x.globalCompositeOperation='source-over';const c=C2;
 if(t<c[0][0])est(x,t);else if(t<c[0][1])whip(x,t,...c[0],est,camion,1,0);else if(t<c[1][0])camion(x,t);else if(t<c[1][1])whip(x,t,...c[1],camion,lab,0,-1);else if(t<c[2][0])lab(x,t);else if(t<c[2][1])zin(x,t,c[2],lab,copion,120,1100);else if(t<c[3][0])copion(x,t);else if(t<c[3][1])whip(x,t,...c[3],copion,sabana,0,1);else if(t<c[4][0])sabana(x,t);else if(t<c[4][1])whip(x,t,...c[4],sabana,est,1,0);else est(x,t);
 const A='#fffdf0',Y1='#ffe35a',L='#e4d8ff',V='#8a6af5';
 title(x,t,-.7,3.0,[['¿POR QUÉ BOSTEZAS',100,A,'#ffe08a'],['CUANDO VES A ALGUIEN',88,L,V,1.75],['BOSTEZAR?',150,Y1,'#ff8a2a',2.75]]);
 title(x,t,at('h2',.6),at('h2',3.2),[['BETO, BIEN TRANQUILO',88,A,'#7fdcff']]);
 title(x,t,at('d1',.35),at('d1',1.6),[['¡AAAAAH!',190,L,V]]);
 title(x,t,at('b1',.1),at('b1',2.3),[['¡YO NO!',180,Y1,'#ff3a14']]);
 title(x,t,at('b1',3.8),at('b1',5.2),[['¡AAAAAAH!',176,L,V]]);
 title(x,t,at('h3',.9),at('h3',3.0),[['¡SE LE PEGÓ',112,A,'#ffe08a'],['A TODOS!',168,L,V,.35]]);
 title(x,t,at('h4',.15),at('h4',1.75),[['¿FALTA OXÍGENO?',124,A,'#5ac8ff']]);
 title(x,t,at('h4',1.92),at('h4',2.75),[['¡NOP!',230,Y1,'#ff3a14']]);
 title(x,t,at('h4',3.6),at('h4',4.95),[['OXÍGENO PURO...',124,A,'#5ac8ff']]);
 title(x,t,at('h4',5.1),at('h4',6.35),[['¡Y BOSTEZARON',108,A,'#ffe08a'],['IGUAL!',184,L,V,.5]]);
 title(x,t,at('h5',1.0),at('h5',1.95),[['TU CEREBRO',146,A,'#ff8ac0']]);
 title(x,t,at('h5',2.0),at('h5',3.5),[['¡BIEN COPIÓN!',140,Y1,'#ff5aa0']]);
 title(x,t,at('k1',1.45),at('k1',3.7),[['¡COPIAR',118,Y1,'#ff8a2a'],['Y PEGAR!',126,'#ffb0d8','#e83a90',.3]]);
 title(x,t,at('h6',1.7),at('h6',3.2),[['¡SIN PERMISO!',138,A,'#ff8ac0']]);
 title(x,t,at('h7',.3),at('h7',1.3),[['¿Y PARA QUÉ?',146,A,'#ffe08a']]);
 title(x,t,at('h7',1.42),at('h7',3.05),[['NADIE LO SABE',124,A,'#ffe08a'],['CON CERTEZA',124,Y1,'#ff5a14',.7]]);
 title(x,t,at('h7',3.4),at('h7',6.1),[['UNA IDEA:',110,A,'#ffe08a'],['SINCRONIZAR AL GRUPO',88,Y1,'#ff5a14',1.0]]);
 title(x,t,at('h8',.1),at('h8',3.0),[['ENTRE LEONES...',134,Y1,'#ff5a14']]);
 title(x,t,at('h8',3.25),at('h8',5.1),[['¡LUEGO LO IMITA!',124,A,'#ffb03a']]);
 title(x,t,at('l1',2.68),at('l1',4.2),[['¡VÁMONOS!',176,Y1,'#ff5a14']]);
 title(x,t,at('h9',1.45),at('h9',3.35),[['OÍRLO...',116,A,'#7fdcff'],['O PENSARLO...',124,L,V,.9]]);
 title(x,t,at('h9',3.5),at('h9',4.75),[['¡SE TE PEGA!',152,Y1,'#ff3a14']]);
 title(x,t,at('n1',1.45),at('n1',2.75),[['¡SIGUES TÚ!',176,L,V]]);
 title(x,t,at('h10',3.1),at('h10',4.4),[['¡AAAAAAH!',176,L,V]]);
 title(x,t,at('h11',.05),DUR-.25,[['AHORA YA SABES...',118,A,'#ffe08a']]);
 caption(x,t)}
function nsub(t){for(const[a,b]of C2)if(t>a-.02&&t<b+.02)return 8;const q=(k,a,b)=>t>at(k,a)&&t<at(k,b);return q('d1',1.4,2.1)||q('b1',2.15,2.75)||q('h3',0,1.8)||q('h8',1.6,2.8)||q('h10',1.5,2.2)||q('k1',1.7,2)||q('k1',2.9,3.2)?4:1}

function chunks(){CH=[];for(const k in WD){if(k=='h1')continue;let c=[],n=0;for(const[w,a,b]of WD[k]){if(c.length&&(n+w.length>19||/[!?]$/.test(c[c.length-1][0])||/[.,:]$/.test(c[c.length-1][0])&&n>9)){CH.push(c);c=[];n=0}c.push([w,a+TM[k],b+TM[k]]);n+=w.length+1}if(c.length)CH.push(c)}CH.sort((a,b)=>a[0][1]-b[0][1])}
