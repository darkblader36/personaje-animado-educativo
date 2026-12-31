/* GRUA 9 — personajes originales. Origen de cada uno: el piso, entre los pies.
   nombre(x,t,X,Y,escala,s)  s={face,lx,ly,talk,rot,y,sx,sy,flip,hL:[x,y],hR:[x,y],mL,mR,...}  manos: 0 punio, 1 senala, 2 abierta */
/* ---- piezas ---- */
const LG=[];function lienzoG(i,c){let q=LG[i];if(!q||q.width!=c.width||q.height!=c.height)q=LG[i]=mk(c.width,c.height);return q}
// contorno crema por fuera de toda la silueta
let PROF=0;
function pega(x,bx,fn,g=12){const m=x.getTransform(),s=Math.hypot(m.a,m.b),c=x.canvas,pad=g*s+6,xs=[],ys=[];for(const[a,b]of[[bx[0],bx[1]],[bx[2],bx[1]],[bx[0],bx[3]],[bx[2],bx[3]]]){const q=m.transformPoint({x:a,y:b});xs.push(q.x);ys.push(q.y)}
 const X0_=Math.max(0,Math.floor(Math.min(...xs)-pad)),Y0_=Math.max(0,Math.floor(Math.min(...ys)-pad)),w=Math.min(c.width,Math.ceil(Math.max(...xs)+pad))-X0_,h=Math.min(c.height,Math.ceil(Math.max(...ys)+pad))-Y0_;if(w<2||h<2)return;
 const A=lienzoG(PROF*2,c),B=lienzoG(PROF*2+1,c),a=A.getContext('2d'),b=B.getContext('2d');for(const k of[a,b]){k.setTransform(1,0,0,1,0,0);k.globalAlpha=1;k.globalCompositeOperation='source-over';k.clearRect(X0_,Y0_,w,h)}
 a.save();a.setTransform(m);PROF++;fn(a);PROF--;a.restore();b.drawImage(A,X0_,Y0_,w,h,X0_,Y0_,w,h);b.globalCompositeOperation='source-in';b.fillStyle=CREAM;b.fillRect(X0_,Y0_,w,h);
 x.save();x.setTransform(1,0,0,1,0,0);for(let i=0;i<20;i++){const n=i/20*TAU;x.drawImage(B,X0_,Y0_,w,h,X0_+Math.cos(n)*g*s,Y0_+Math.sin(n)*g*s,w,h)}x.drawImage(A,X0_,Y0_,w,h,X0_,Y0_,w,h);x.restore()}
const S9=()=>({rot:0,y:0,sx:1,sy:1,lx:0,ly:0,face:FA.cute,talk:[0,.5],mL:0,mR:0,paso:0});
function figura(x,t,X_,Y_,sc,s,bx,fn){s={...S9(),...s};const b=Math.sin(t*2.7+X_)*.008+s.talk[0]*.018;x.save();if(!s.nosh){x.fillStyle='#0006';x.beginPath();x.ellipse(X_,Y_+6*sc,(bx[4]||150)*sc,20*sc,0,0,TAU);x.fill()}x.translate(X_,Y_+s.y);x.rotate(s.rot);x.scale(sc*s.sx*(s.flip?-1:1)*(1-b*.6),sc*s.sy*(1+b));pega(x,bx,y=>fn(y,s));x.restore()}
// pieza con volumen: degradado + sombra y luz recortadas
function vol(x,d,cs,b,o={}){const p=typeof d=='string'?P(d):d,[dx,dy]=o.d||[15,11];x.lineJoin='round';x.lineCap='round';x.strokeStyle=INK;x.lineWidth=o.lw||13;x.stroke(p);x.fillStyle=lg(x,...b,...cs);x.fill(p);x.save();x.clip(p);if(o.tex)o.tex(x);const lun=(a,c,f)=>{const q=new Path2D();q.rect(-3000,-3000,6000,6000);q.addPath(p,new DOMMatrix([1,0,0,1,a,c]));x.fillStyle=f;x.fill(q,'evenodd')};if(o.s!==0)lun(-dx,-dy,o.s||'#2a0a5a3a');if(o.l!==0)lun(7,8,o.l||'#ffffff4a');x.restore()}
const elp=(a,b,c,d,r=0)=>{const p=new Path2D();p.ellipse(a,b,c,d,r,0,TAU);return p};
function lin(x,d,w,c){x.lineCap='round';x.lineJoin='round';x.strokeStyle=c;x.lineWidth=w;x.stroke(typeof d=='string'?P(d):d)}
function tubo(x,p,w,c){lin(x,p,w+13,INK);lin(x,p,w,c);x.save();x.globalAlpha=.22;x.translate(w*.2,w*.12);lin(x,p,w*.42,'#2a0a5a');x.restore()}
function mano(x,hx,hy,c,an,mode=0,r=28,fl=1){x.save();x.translate(hx,hy);x.rotate(an);x.scale(1,fl);const F=[];if(mode==2){for(const q of[-.5,0,.5])F.push(elp(Math.cos(q)*r*1.05,Math.sin(q)*r*1.05,r*.72,r*.31,q));F.push(elp(r*.05,-r*.95,r*.3,r*.6,.35),elp(0,0,r*.86,r*.82))}else if(mode==1)F.push(elp(r*1.15,-r*.3,r*.95,r*.3),elp(0,-r*.8,r*.32,r*.5,.6),elp(0,0,r*.95,r*.88));else F.push(elp(r*.08,-r*.78,r*.34,r*.52,.5),elp(0,0,r,r*.92));x.strokeStyle=INK;x.lineWidth=12;F.forEach(f=>x.stroke(f));x.fillStyle=c;F.forEach(f=>x.fill(f));if(mode!=2){lin(x,`M${r*.5} ${-r*.25}Q${r*.72} ${-r*.05} ${r*.5} ${r*.1}M${r*.42} ${r*.25}Q${r*.6} ${r*.4} ${r*.36} ${r*.55}`,4.5,INK+'99')}x.restore()}
// brazo: manga hasta o.m (0..1), piel despues
function brazo(x,sx,sy,hx,hy,bend,w,piel,hc,mode,r,o={}){const mx=(sx+hx)/2,my=(sy+hy)/2,d=Math.hypot(hx-sx,hy-sy)||1,ex=mx-(hy-sy)/d*bend,ey=my+(hx-sx)/d*bend,p=new Path2D();p.moveTo(sx,sy);p.quadraticCurveTo(ex,ey,hx,hy);const an=Math.atan2(hy-ey,hx-ex);tubo(x,p,w,piel);if(o.trae){x.save();x.translate(hx,hy);o.trae(x);x.restore()}mano(x,hx,hy,hc,an,mode,r,bend>0?-1:1);
 if(o.manga){const k=o.m||.5,ax=lerp(sx,ex,k),ay=lerp(sy,ey,k),bx=lerp(ex,hx,k),by=lerp(ey,hy,k),q=new Path2D();q.moveTo(sx,sy);q.quadraticCurveTo(ax,ay,lerp(ax,bx,k),lerp(ay,by,k));tubo(x,q,w+(o.mw||14),o.manga);if(o.puno){const fx=lerp(ax,bx,k),fy=lerp(ay,by,k),n=Math.atan2(by-ay,bx-ax);x.save();x.translate(fx,fy);x.rotate(n);shape(x,RR(-6,-(w+(o.mw||14))/2-5,22,w+(o.mw||14)+10,9)&&`M-6 ${-(w+20)/2}L16 ${-(w+20)/2}L16 ${(w+20)/2}L-6 ${(w+20)/2}Z`,o.puno,11);x.restore()}}}
function pierna(x,a,b,c,d,w,col,q=0){const p=new Path2D();p.moveTo(a,b);p.quadraticCurveTo((a+c)/2+q,(b+d)/2,c,d);tubo(x,p,w,col)}
function bota(x,fx,fy,k,c,s=1,suela='#3a2a4a'){x.save();x.translate(fx,fy);x.scale(k*s,s);vol(x,'M-36-4C-42-44-34-66-30-72L26-72C28-58 30-50 46-44C70-36 78-20 76-4Z',[mix(c,'#ffffff',.25),c],[0,-72,0,0],{d:[8,8]});shape(x,'M-42-10L82-10Q86 8 78 8L-38 8Q-46 8-42-10Z',suela,10);x.restore()}
function zapato(x,fx,fy,k,c,s=1){x.save();x.translate(fx,fy);x.scale(k*s,s);vol(x,'M-34 4C-40-30-14-46 10-38C34-30 76-28 78 4Z',[mix(c,'#ffffff',.35),c],[0,-44,0,0],{d:[6,8]});x.fillStyle=INK;x.fillRect(-35,0,113,8);x.restore()}
function ojos(x,t,s,cx,cy,dx,r,iris,piel,o={}){const E={...s.face,lx:s.lx,ly:s.ly,open:s.face.open*blink(t,o.b||0),bc:o.bc||INK,bw:o.bw||.32,lash:o.lash};if(o.lidmin&&!E.happy&&!E.shut)E.lid=Math.max(o.lidmin,E.lid||0);for(const k of[-1,1])eye(x,cx+k*dx+s.lx*6,cy,r*(k<0?(o.rl||1):1),E,iris,piel,k)}
function ojeras(x,cx,cy,dx,r,c,a=1){x.save();x.globalAlpha=a;for(const k of[-1,1]){lin(x,new Path2D(`M${cx+k*dx-r*.75} ${cy+r*.95}Q${cx+k*dx} ${cy+r*1.75} ${cx+k*dx+r*.75} ${cy+r*.95}`),r*.22,c)}x.restore()}
function nariz(x,a,b,rx,ry,c,c2){vol(x,elp(a,b,rx,ry),[c,c2],[0,b-ry,0,b+ry],{lw:11,d:[6,6]})}
const cach=(x,a,b,d,r,c)=>{x.fillStyle=c;for(const k of[-1,1]){x.beginPath();x.ellipse(a+k*d,b,r,r*.62,0,0,TAU);x.fill()}};
/* ---- utileria ---- */
function llaveI(x,a,b,r,s){x.save();x.translate(a,b);x.rotate(r);x.scale(s,s);vol(x,'M-15-150C-50-160-62-196-46-226L-22-206L0-214L6-238L-14-262C20-268 52-240 48-204C46-180 34-160 15-150L15 110Q0 128-15 110Z',['#f2f6ff','#aab6d0'],[-40,0,40,0],{d:[8,4]});x.restore()}
function taza(x,t,a,b,s){x.save();x.translate(a,b);x.scale(s,s);lin(x,'M34-40C74-46 74 6 34 2',26,INK);lin(x,'M34-40C74-46 74 6 34 2',12,'#ffffff');vol(x,'M-40-62L40-62L34 24Q0 34-34 24Z',['#ffffff','#e4dcf0'],[-40,0,40,0],{d:[9,4],tex:x=>{x.fillStyle='#e8354f';x.fill(P('M0-2C-30-22-16-44 0-28C16-44 30-22 0-2Z'))}});shape(x,EL(0,-62,40,10),'#5a2c18',9);x.restore();humo(x,t,a,b-80*s,3,70*s,12*s,'#ffffffaa')}
function multa(x,a,b,r,s=1){x.save();x.translate(a,b);x.rotate(r);x.scale(s,s);shape(x,'M-22-32L22-32L22 30L11 24L0 31L-11 24L-22 30Z','#ffb8d4',8);x.fillStyle='#e0508c';for(const[y,w]of[[-18,28],[-6,28],[6,16]])x.fillRect(-14,y,w,5);x.restore()}
function maletaS(x,t){x.save();x.translate(0,14);lin(x,'M-30-4L-30-24Q0-34 30-24L30-4',24,INK);lin(x,'M-30-4L-30-24Q0-34 30-24L30-4',11,'#7a4a2a');vol(x,RR(-92,0,184,128,20),['#ff9a5a','#d8582a'],[0,0,0,128],{tex:x=>{x.fillStyle='#8a3418';x.fillRect(-62,0,18,130);x.fillRect(44,0,18,130)}});shape(x,EL(-8,46,26,26),'#5ad8ff',7);x.fillStyle='#ffe35a';x.beginPath();x.arc(-8,46,13,0,TAU);x.fill();x.save();x.translate(18,92);x.rotate(-.2);shape(x,RR(-24,-16,48,32,5),'#7be05a',7);shape(x,'M-14 10L0-10L14 10Z','#fff',5);x.restore();shape(x,'M-100 96L-72 96L-72 60','#f4e4ff00',0);x.restore()}
function maletin(x,s=1){x.save();x.scale(s,s);x.translate(0,20);lin(x,'M-44 0L-44-20Q0-32 44-20L44 0',28,INK);lin(x,'M-44 0L-44-20Q0-32 44-20L44 0',13,'#4a2414');shape(x,'M-120 6L-96-20L-60-8L-20-26L30-10L70-24L118 6Z','#ffffff',9);vol(x,RR(-150,2,300,206,18),['#a8602e','#6a3416'],[0,0,0,206],{d:[16,14]});lin(x,'M-150 84Q0 108 150 84',8,INK+'aa');for(const k of[-1,1])shape(x,RR(k*84-20,72,40,36,6),'#ffd23e',9);x.restore()}
function flores(x,t){x.save();x.rotate(-.12);for(const[a,b]of[[-30,-120],[0,-142],[32,-118],[-12,-104],[18,-96]])lin(x,`M0 0L${a} ${b}`,9,'#3a9a3a');shape(x,'M-14 34L14 34L52-70Q0-44-52-70Z','#d8c0ff',10);const c=['#ff5f8f','#ffd23e','#ff8a3a','#ff5f8f','#fff'];[[-34,-122],[0,-148],[36,-120],[-14,-98],[20,-92]].forEach(([a,b],i)=>{x.save();x.translate(a,b);x.rotate(Math.sin(t*2+i)*.1);x.strokeStyle=INK;x.lineWidth=10;for(const f of[0,1]){for(let k=0;k<5;k++){const n=k*TAU/5,e=elp(Math.cos(n)*13,Math.sin(n)*13,12,12);if(f){x.fillStyle=c[i];x.fill(e)}else x.stroke(e)}}x.fillStyle=i==1?'#ff8a3a':'#ffe9a0';x.beginPath();x.arc(0,0,8,0,TAU);x.fill();x.restore()});x.restore()}
/* ================= REME ================= */
function reme(x,t,X_,Y_,sc,s={}){figura(x,t,X_,Y_,sc,s,[-330,-800,330,30,150],(x,s)=>{const P1='#d99462',P2='#b06a40',q=Math.sin(t*9)*s.paso;
 for(const k of[-1,1]){pierna(x,k*54,-120,k*58+k*q*0,-44-Math.max(0,k*q)*30,70,'#e8651c');bota(x,k*60,-4-Math.max(0,k*q)*30,k,'#5a4a6a',.92)}
 const hL=s.hL||[-176,-120],hR=s.hR||[176,-120];
 // torso
 vol(x,'M-104-312Q0-336 104-312C146-250 158-160 140-84Q0-56-140-84C-158-160-146-250-104-312Z',['#6ad8d0','#2fa8a8'],[0,-320,0,-80],{tex:x=>{x.fillStyle=lg(x,0,-270,0,-60,'#ff9a3a','#e8651c');x.fill(P('M-72-262L72-262L80-190Q120-184 170-196L170-40L-170-40L-170-196Q-120-184-80-190Z'));lin(x,'M-72-262L72-262L80-190Q120-184 170-196M-72-262L-80-190Q-120-184-170-196',9,'#8a2f0a');lin(x,'M-62-262L-92-330M62-262L92-330',30,'#8a2f0a');lin(x,'M-62-262L-92-330M62-262L92-330',19,'#ff9a3a');x.fillStyle='#6a4428';x.fillRect(-170,-128,340,30);lin(x,'M-170-128L170-128M-170-98L170-98',7,INK)}});
 shape(x,RR(-22,-134,44,42,8)&&'M-20-134L20-134L20-92L-20-92Z','#ffd23e',9);for(const k of[-1,1])shape(x,EL(k*62,-254,10,10),'#ffd23e',7);
 // bolsa con desarmador
 lin(x,'M92-150L104-190',14,INK);lin(x,'M92-150L104-190',6,'#e8f0ff');lin(x,'M104-190L112-216',26,INK);lin(x,'M104-190L112-216',14,'#e8354f');shape(x,'M66-126L122-126L116-66Q94-56 72-66Z','#8a5a34',10);
 // cabeza
 x.save();x.translate(0,-310);x.rotate((s.cab||0)+Math.sin(t*1.9)*.014);x.translate(0,310);
 llaveI(x,16,-664,1.05,.74);
 vol(x,elp(8,-650,70,58),['#6a4a5a','#3a2434'],[0,-710,0,-590],{tex:x=>{lin(x,'M-50-650Q0-700 60-650M-46-626Q8-664 62-628',8,'#8a6a7a')}});
 lin(x,'M-20-690Q20-710 44-680',11,'#d8d0e0');
 for(const k of[-1,1]){vol(x,elp(k*136,-432,26,34),[P1,P2],[0,-466,0,-398],{d:[5,5]});x.save();x.translate(k*142,-386+Math.sin(t*3+k)*2);x.rotate(Math.sin(t*3)*.12);shape(x,'M0-20L18-10L18 10L0 20L-18 10L-18-10Z','#c8d2e8',8);shape(x,EL(0,0,7,7),P2,6);x.restore()}
 vol(x,'M-130-450C-134-556-72-596 0-596C72-596 134-556 130-450C128-352 78-304 0-304C-78-304-128-352-130-450Z',[P1,'#cf8656',P2],[0,-596,0,-304]);
 cach(x,s.lx*5,-388,88,24,'#e8503a55');ojeras(x,s.lx*6,-452,55,40,'#8a4a4a',.55);
 vol(x,'M-142-436C-170-566-92-622 0-618C92-622 170-566 142-436C128-486 108-520 66-536C24-506-34-506-74-540C-108-520-128-486-142-436Z',['#6a4a5a','#3a2434'],[0,-618,0,-440],{tex:x=>{x.fillStyle='#e4dcea';x.fill(P('M-66-640C-40-600-60-560-82-530L-50-520C-28-560-14-600-22-640Z'))}});
 lin(x,`M96-560C130-540 ${150+Math.sin(t*2.2)*6}-500 ${128+Math.sin(t*2.2)*8}-470`,15,INK);lin(x,`M96-560C130-540 ${150+Math.sin(t*2.2)*6}-500 ${128+Math.sin(t*2.2)*8}-470`,6,'#6a4a5a');
 ojos(x,t,s,0,-452,55,40,'#5a8a3a',P1,{bc:'#3a2434',bw:.42,lidmin:.26,b:.4});
 mouth(x,s.lx*7,-345,48,...s.talk,s.face.smile);nariz(x,s.lx*10,-396,31,25,'#e8a070','#c07448');x.fillStyle='#6a3424';x.beginPath();x.arc(66+s.lx*7,-356,6,0,TAU);x.fill();x.restore();
 // lentes colgados
 lin(x,'M-70-300C-60-268-50-250-34-238M70-300C60-268 50-250 34-238',6,INK);for(const k of[-1,1]){x.fillStyle='#d8f4ffcc';const e=elp(k*27,-226,23,18);x.fill(e);lin(x,e,11,INK);lin(x,e,5,'#e0508c')}
 brazo(x,-122,-284,...hL,30,42,P1,'#ffd23e',s.mL,33,{manga:'#48bcb8',m:.42,mw:14,trae:s.traeL});brazo(x,122,-284,...hR,-30,42,P1,'#ffd23e',s.mR,33,{manga:'#48bcb8',m:.42,mw:14,trae:s.traeR})})}
/* ================= POMPILIO ================= */
function pompilio(x,t,X_,Y_,sc,s={}){figura(x,t,X_,Y_,sc,s,[-380,-900,380,30,130],(x,s)=>{const P1='#ffdcb8',P2='#f0b088',q=Math.sin(t*9)*s.paso,v=.35+(s.viento||0),w=k=>Math.sin(t*(3+v*5)+k)*(8+v*22);
 // cortina que hace de capa, con todo y tubo
 vol(x,`M-150-474L150-474C176-340 ${196+w(0)}-200 ${212+w(1)}-${70-w(2)}Q${160+w(2)}-${40} ${112+w(1)}-${78}Q${54+w(3)}-${44} ${2+w(2)}-${80}Q${-54+w(1)}-${44} ${-110+w(3)}-${78}Q${-160+w(2)}-${40} ${-206+w(1)}-${70+w(2)}C${-190+w(0)}-200-176-340-150-474Z`,['#ff8ab8','#e0508c'],[0,-470,0,-60],{tex:x=>{for(let j=0;j<5;j++)for(let i=-3;i<4;i++){const a=i*66+(j%2)*33+w(j)*j*.16,b=-430+j*84;x.fillStyle='#fff';for(let k=0;k<5;k++){const n=k*TAU/5+j;x.beginPath();x.arc(a+Math.cos(n)*11,b+Math.sin(n)*11,8.5,0,TAU);x.fill()}x.fillStyle='#ffd23e';x.beginPath();x.arc(a,b,7,0,TAU);x.fill()}for(const k of[-110,-10,90])lin(x,`M${k}-470Q${k+10}-280 ${k*1.4+w(1)}-60`,10,'#b0306a55')}});
 lin(x,'M-192-482L192-482',28,INK);lin(x,'M-192-482L192-482',15,'#c88a4a');for(const k of[-1,1])vol(x,elp(k*204,-482,20,20),['#ffe07a','#d89a20'],[0,-500,0,-460],{d:[5,5]});for(const a of[-140,-88,88,140]){const e=elp(a,-476,13,19);lin(x,e,13,INK);lin(x,e,5,'#ffd23e')}
 for(const k of[-1,1]){pierna(x,k*30,-250,k*36,-52-Math.max(0,k*q)*40,56,'#1f7a78',k*14);bota(x,k*40,-4-Math.max(0,k*q)*40,k,'#e8354f',.96)}
 // cuello
 lin(x,'M0-500L0-440',58,INK);lin(x,'M0-500L0-440',45,P2);
 vol(x,'M-128-462Q0-490 128-462C140-400 122-330 116-250Q0-224-116-250C-122-330-140-400-128-462Z',['#4ad0b8','#219a90'],[0,-470,0,-240],{tex:x=>{x.fillStyle='#ffd23e';x.fillRect(-16,-500,32,280);lin(x,'M-100-420Q-90-360-104-300M104-430Q92-370 100-310M-60-300L-84-270M60-300L84-270',7,'#0f6a6a88')}});
 shape(x,'M-124-300Q0-276 124-300L122-262Q0-238-122-262Z','#3a2a4a',10);shape(x,'M-26-296L26-296L26-248L-26-248Z','#ffd23e',10);shape(x,EL(0,-272,10,10),'#3a2a4a',4);
 vol(x,'M-62-484L0-462L62-484L48-438L0-452L-48-438Z',['#ffe07a','#ffb82a'],[0,-484,0,-438],{lw:11,d:[5,5]});
 x.save();x.translate(-70,-396);x.rotate(-.14);shape(x,'M0-26L24-12L18 20L0 32L-18 20L-24-12Z','#e8f0ff',9);lin(x,'M-8 4L0 12L12-6',6,'#e0508c');x.restore();
 x.save();x.translate(0,-490);x.rotate((s.cab||0)+Math.sin(t*2.3)*.03);x.translate(0,490);
 for(const k of[-1,1]){vol(x,elp(k*112,-598,36,46,k*.2),[P1,P2],[0,-640,0,-556],{d:[6,6]});lin(x,`M${k*108}-616Q${k*128}-600 ${k*110}-582`,6,'#c07a58')}
 vol(x,'M-102-620C-106-716-60-752 0-752C60-752 106-716 102-620C98-540 62-490 0-490C-62-490-98-540-102-620Z',[P1,P1,P2],[0,-752,0,-490]);
 cach(x,s.lx*5,-562,62,20,'#ff6a5a66');x.fillStyle='#d88a5a';for(const k of[-1,1])for(const[a,b]of[[44,-582],[60,-574],[52,-566]]){x.beginPath();x.arc(k*a+s.lx*5,b,4,0,TAU);x.fill()}
 {const R=[[-104,-664,30],[-96,-712,36],[-62,-752,38],[-14,-770,40],[36,-764,38],[78,-734,38],[104,-692,34],[108,-652,24],[-36,-716,34],[14,-722,36],[58,-706,32]],m=i=>Math.sin(t*2.6+i)*1.6;lin(x,`M-6-786C-20-830 ${-4+Math.sin(t*4)*7}-862 ${34+Math.sin(t*4)*10}-846`,27,INK);lin(x,`M-6-786C-20-830 ${-4+Math.sin(t*4)*7}-862 ${34+Math.sin(t*4)*10}-846`,14,'#3a4aa0');x.strokeStyle=INK;x.lineWidth=13;R.forEach(([a,b,r],i)=>x.stroke(elp(a,b+m(i),r,r)));x.fillStyle=lg(x,0,-810,0,-640,'#4a5ab8','#232a6a');R.forEach(([a,b,r],i)=>x.fill(elp(a,b+m(i),r,r)));R.forEach(([a,b,r],i)=>{const q=new Path2D();q.arc(a+2,b+m(i),r*.55,3.3,5.6);lin(x,q,6,'#7a8ae8aa')})}
 ojos(x,t,s,0,-622,42,37,'#3a8ad8',P1,{bc:'#232a6a',bw:.34,b:1.1});
 mouth(x,s.lx*7,-524,42,...s.talk,s.face.smile);nariz(x,s.lx*12,-574,17,25,'#ffc8a0','#f09a78');x.restore();
 const hL=s.hL||[-150,-262],hR=s.hR||[150,-262],man={manga:'#2fb0a4',m:.86,mw:22,puno:'#ffd23e'};
 brazo(x,-116,-430,...hL,28,32,P1,P1,s.mL,22,{...man,trae:s.traeL});brazo(x,116,-430,...hR,-28,32,P1,P1,s.mR,22,{...man,trae:s.traeR})})}
/* ================= LICENCIADO MOHO ================= */
const MOJ=[[-104,-500,17],[-62,-546,22],[6,-566,16],[64,-548,20],[112,-502,24],[-134,-440,20],[136,-436,15],[-14,-512,14],[-96,-396,13],[104,-384,17]];
function moho(x,t,X_,Y_,sc,s={}){figura(x,t,X_,Y_,sc,s,[-330,-760,330,30,150],(x,s)=>{const v=s.voto||0,q=Math.sin(t*9)*s.paso,G1='#b8ec62',G2='#6cba3c',G3='#3f8a34';
 const masa=(L,o={})=>{x.strokeStyle=INK;x.lineWidth=13;L.forEach(([a,b,r])=>x.stroke(elp(a,b,r,r)));x.fillStyle=o.c||lg(x,-100,-600,120,-330,G1,'#8ed24c',G2);L.forEach(([a,b,r])=>x.fill(elp(a,b,r,r)))};
 for(const k of[-1,1]){pierna(x,k*56,-110,k*60,-34-Math.max(0,k*q)*26,62,'#4a3a6a');zapato(x,k*60,-6-Math.max(0,k*q)*26,k,'#2a1a3a',1.05)}
 // hebras con esporas
 for(let i=0;i<11;i++){const n=-Math.PI*(.1+i*.08),r=150,a=Math.cos(n)*r,b=-460+Math.sin(n)*r*.86,m=Math.sin(t*2.4+i)*8,h=40+(i*37%28);lin(x,`M${a} ${b}Q${a*1.1} ${b-h*.6} ${a*1.16+m} ${b-h}`,14,INK);lin(x,`M${a} ${b}Q${a*1.1} ${b-h*.6} ${a*1.16+m} ${b-h}`,5,G2);shape(x,elpS(a*1.16+m,b-h,11),i%3?'#ffd86a':'#ff9ac0',8)}
 // manitas que votan
 if(v>0)for(let i=0;i<6;i++){const k=back(cl(v*1.7-i*.14)),a=-125+i*50;if(k<.05)continue;const b=-520-Math.sin((i+.5)/6*Math.PI)*60,h=112*k,m=Math.sin(t*9+i)*7;const p=new Path2D();p.moveTo(a,b);p.quadraticCurveTo(a-6,b-h*.5,a+m,b-h);tubo(x,p,17,G2);mano(x,a+m,b-h,G1,-Math.PI/2,i==4&&s.contra?0:2,18)}
 const hL=s.hL||[-182,-150],hR=s.hR||[182,-150];
 // masa de la cabeza
 const L=[];for(let i=0;i<17;i++){const n=i/17*TAU,m=Math.sin(t*2.1+i*1.7)*4;L.push([Math.cos(n)*122,-458+Math.sin(n)*92+m,46+(i*29%17)])}L.push([0,-460,130]);masa(L);
 x.save();{const p=new Path2D();L.forEach(([a,b,r])=>p.addPath(elp(a,b,r,r)));x.clip(p);x.fillStyle=G3+'55';[[150,-380,90],[110,-340,90],[-20,-330,100],[-120,-350,60],[176,-460,40]].forEach(c=>x.fill(elp(...c,c[2]*.7)));x.fillStyle='#e6ffa0aa';[[-110,-560,34],[-60,-590,22],[-150,-510,18]].forEach(c=>x.fill(elp(...c,c[2]*.6,-.5)));x.fillStyle=G3+'88';[[-40,-440,10],[60,-470,8],[24,-420,6],[-80,-450,7],[80,-420,9]].forEach(c=>x.fill(elp(...c,c[2])))}x.restore();
 // saco
 vol(x,'M-124-330Q0-300 124-330C164-290 172-180 156-84Q0-54-156-84C-172-180-164-290-124-330Z',['#8a6ac0','#5a3f92'],[0,-330,0,-80],{tex:x=>{x.globalAlpha=.25;for(let i=-160;i<170;i+=26)lin(x,`M${i}-340L${i*1.1}-60`,4,'#e0ccff');x.globalAlpha=1}});
 shape(x,'M-66-324L0-190L66-324Q0-300-66-324Z','#fff',11);for(const k of[-1,1])shape(x,`M${k*66}-326L${k*112}-300L${k*92}-256L${k*104}-242L${k*4}-176Z`,'#6a4aa4',11);
 shape(x,'M-18-306L18-306L12-280L-12-280Z','#ff6a9a',9);shape(x,`M-12-280L12-280L${26+Math.sin(t*2)*3}-204L0-178L${-26+Math.sin(t*2)*3}-204Z`,'#ff6a9a',9);lin(x,`M-15-240L15-252M-20-214L20-228`,7,'#ffd23e');
 for(const y of[-150,-112])shape(x,EL(0,y,9,9),'#ffd23e',7);masa([[30,-134,11],[44,-124,13],[34,-116,10]],{c:G1});shape(x,'M76-226L118-232L116-202L80-196Z','#4a2f80',8);lin(x,'M88-230L86-256M102-232L102-262',9,INK);lin(x,'M88-230L86-254',4,'#5ad8ff');lin(x,'M102-232L102-260',4,'#ff5f5f');
 const u=MOJ;u.forEach(([a,b,r],i)=>{const bl=blink(t*(1+i*.07),i*.61),lx=s.lx*r*.3+(s.miradas?Math.sin(t*2+i*2)*r*.4:0),e=elp(a,b,r,r*Math.max(.12,bl));x.strokeStyle=INK;x.lineWidth=9;x.stroke(e);x.fillStyle='#fff';x.fill(e);x.save();x.clip(e);x.fillStyle=INK;x.fill(elp(a+lx,b+s.ly*r*.3,r*.56,r*.56));x.fillStyle='#fff';x.fill(elp(a+lx-r*.2,b+s.ly*r*.3-r*.22,r*.18,r*.18));x.restore()});
 ojos(x,t,s,-4,-452,52,39,'#d8482a','#8ed24c',{bc:G3,bw:.4,b:.7,rl:.84});mouth(x,s.lx*8,-366,54,...s.talk,s.face.smile);
 brazo(x,-134,-292,...hL,30,48,G2,G1,s.mL,30,{manga:'#7354ac',m:.84,mw:12,puno:'#fff',trae:s.traeL});brazo(x,134,-292,...hR,-30,48,G2,G1,s.mR,30,{manga:'#7354ac',m:.84,mw:12,puno:'#fff',trae:s.traeR})})}
const elpS=(a,b,r)=>EL(a,b,r,r);
/* ================= SOLEDAD =================  s.brillo 0..1   s.gafas 0 (frente) .5 (caidas) 1 (puestas) */
function soledad(x,t,X_,Y_,sc,s={}){const B=s.brillo||0;if(B>.02||1){const p=x.getTransform();x.save();x.globalCompositeOperation='lighter';luz(x,X_,Y_-330*sc,(300+B*420)*sc,B>.5?'#ffb43a66':'#ff7a2a3a');x.restore()}
 figura(x,t,X_,Y_,sc,s,[-370,-760,370,30,140],(x,s)=>{const m=(a,b)=>toHex(a,b,B),C1=m('#ffa052','#fff2a0'),C2=m('#d0572e','#ffb42e'),C3=m('#7a2a3e','#ff6a1e'),q=Math.sin(t*8)*s.paso,g=s.gafas==null?.5:s.gafas;
 for(const k of[-1,1]){pierna(x,k*46,-90,k*52,-30-Math.max(0,k*q)*24,32,C2);x.save();x.translate(k*58,-8-Math.max(0,k*q)*24);x.scale(k,1);vol(x,'M-40 8C-56-20-30-40-14-32C-6-56 34-54 38-32C66-36 78-6 62 8Z',['#fff','#c8dcff'],[0,-50,0,8],{d:[6,8]});x.fillStyle=INK;x.fill(elp(34,-16,4,5));x.fill(elp(52,-14,4,5));x.restore()}
 // flamas despeinadas
 for(let i=0;i<13;i++){const n=-Math.PI*(1.1-i*.1),l=(66+(i*47%40))*(1+B*.75),cae=(1-B)*Math.cos(n)*1.15+(1-B)*(i==6?.5:0),w=Math.sin(t*(2.4+B*6)+i*1.3)*(.1+B*.08),k=Math.cos(n)>=0?1:-1,u=Math.sin(t*3+i)*7;x.save();x.translate(Math.cos(n)*170,-318+Math.sin(n)*168);x.rotate(n+Math.PI/2+cae+w);x.scale(k,1);const d=`M-46 24C-56-14-34 ${-l*.42}-14 ${-l*.62}C-2 ${-l*.8} 0 ${-l*.92} ${22+u} ${-l*1.06}C${34+u} ${-l*.8} ${44} ${-l*.5} 50 -8C52 10 50 18 46 24Z`;x.lineJoin='round';x.strokeStyle=INK;x.lineWidth=13;x.stroke(P(d));x.fillStyle=lg(x,0,-l,0,20,m('#ffb45a','#fffbd0'),m('#d8602a','#ffc23e'),C2);x.fill(P(d));lin(x,`M-6 4C-14 ${-l*.3} 6 ${-l*.5} 12 ${-l*.7}`,7,m('#ffd08a99','#ffffff'));x.restore()}
 vol(x,elp(0,-318,192,188),[C1,C2,C3],[-90,-500,90,-130],{d:[24,18],tex:x=>{x.save();x.shadowColor=m('#ff8a3a','#fff6c0');x.shadowBlur=14;for(const d of['M-180-380L-130-396L-108-430L-70-440M-130-396L-120-364','M60-500L84-460L130-450L150-414M84-460L70-436','M182-330L146-316L140-280','M-186-300L-150-286L-146-250'])lin(x,d,8,m('#ffb04a','#ffffff'));x.restore()}});
 cach(x,s.lx*6,-286,118,26,'#ff4a3a55');ojeras(x,s.lx*6,-348,62,46,m('#5a1c3a','#e8782a'),.9-B*.6);ojeras(x,s.lx*6,-338,62,46,m('#5a1c3a','#e8782a'),.5-B*.45);
 ojos(x,t,s,0,-352,62,46,'#a0522a',m('#e0713c','#ffd05a'),{bc:C3,bw:.34,lidmin:.34*(1-B),b:.2,lash:1});
 mouth(x,s.lx*8,-222,50,...s.talk,s.face.smile);
 // bata
 vol(x,'M-196-250C-150-214-70-190-20-128L0-104L24-130C70-190 150-214 196-250C214-170 196-110 184-62Q160-48 122-60Q60-40 0-58Q-60-40-122-60Q-160-48-184-62C-196-110-214-170-196-250Z',['#a8ecf0','#58b8d0'],[0,-250,0,-50],{d:[18,14],tex:x=>{for(const[a,b]of[[-150,-180],[-90,-120],[-140,-86],[-40,-88],[60,-92],[110,-146],[160,-190],[150,-96]]){x.fillStyle='#fff8d0';x.beginPath();x.arc(a,b,13,.6,TAU-.9);x.arc(a+7,b-3,10,TAU-1.1,.9,true);x.fill()}}});
 lin(x,'M-190-246C-146-212-72-188-20-128L4-98L4-60M190-246C146-212 72-188 24-130L4-98',30,INK);lin(x,'M-190-246C-146-212-72-188-20-128L4-98L4-60M190-246C146-212 72-188 24-130L4-98',17,'#f4fbff');
 shape(x,'M-190-122Q0-84 190-122L190-96Q0-58-190-96Z','#ff9ac0',10);lin(x,'M10-92L-14-46M10-92L34-50',24,INK);lin(x,'M10-92L-14-46M10-92L34-50',12,'#ff9ac0');shape(x,EL(10,-92,16,14),'#ff9ac0',9);
 // lentes
 {const yy=g<=.5?lerp(-476,-296,g*2):lerp(-296,-350,(g-.5)*2);x.save();x.translate(s.lx*9,yy);x.rotate(g==.5?.05:0);lin(x,'M-128-14L-176-30M128-14L176-30M-14-14Q0-24 14-14',17,INK);for(const k of[-1,1]){const d=`M${k*12}-22L${k*132}-26C${k*138} 26 ${k*104} 40 ${k*72} 40C${k*34} 40 ${k*12} 20 ${k*12}-22Z`;x.lineWidth=13;x.strokeStyle=INK;x.stroke(P(d));x.globalAlpha=g==.5?.86:1;x.fillStyle=lg(x,0,-26,0,40,'#3a1a5a','#a04a9a');x.fill(P(d));x.globalAlpha=1;lin(x,`M${k*72-26} 10L${k*72-4}-14M${k*72-8} 14L${k*72+8}-4`,7,'#ffffffaa')}x.restore()}
 const hL=s.hL||[-226,-130],hR=s.hR||[226,-130];brazo(x,-172,-216,...hL,26,34,C2,C1,s.mL,26,{manga:'#84d4e0',m:.7,mw:20,puno:'#f4fbff',trae:s.traeL});brazo(x,172,-216,...hR,-26,34,C2,C1,s.mR,26,{manga:'#84d4e0',m:.7,mw:20,puno:'#f4fbff',trae:s.traeR})})}
const toHex=(a,b,t)=>{a=rgb(a);b=rgb(b);return'#'+a.map((v,i)=>Math.round(lerp(v,b[i],cl(t))).toString(16).padStart(2,'0')).join('')};
/* ================= GLORIA MAGNA ================= */
function parche(x,a,b,r,i,rot=0){x.save();x.translate(a,b);x.rotate(rot);x.scale(r/30,r/30);const bg=['#ffd23e','#ff5f5f','#7be05a','#5a8aff','#ffffff','#ff9a3a','#c88aff'][i%7];shape(x,i%2?RR(0,0,1,1,0)&&'M-34-24L34-24L34 24L-34 24Z':EL(0,0,30,30),bg,8);x.fillStyle=INK;const d=['M0-18C16 2 16 16 0 18C-16 16-16 2 0-18Z','M-22 10L-22-6L-4-6L6 2L22 4L22 10Z','M-14-16L14-16L0 18Z','M4-18L-12 4L-1 4L-5 18L12-5L1-5Z','M-16 4A16 12 0 0 1 16 4ZM-16 8L16 8L12 15L-12 15Z','M-18 6L-10-10L-2 6L6-10L18 6L18 12L-18 12Z','M-4-18L4-18L4-4L18-4L18 4L4 4L4 18L-4 18L-4 4L-18 4L-18-4L-4-4Z'][i%7];x.fill(P(d));x.restore()}
function gloria(x,t,X_,Y_,sc,s={}){figura(x,t,X_,Y_,sc,s,[-420,-960,470,30,150],(x,s)=>{const P1='#a8643e',P2='#7c4228',q=Math.sin(t*9)*s.paso,v=(s.viento==null?1:s.viento),w=k=>Math.sin(t*4+k)*18*v;
 // melena
 vol(x,`M-60-800C-190-820-220-660-170-560C-200-500-150-440-90-450L80-440C150-420 ${230+w(0)}-440 ${270+w(1)}-500C${330+w(2)}-490 ${380+w(2)}-540 ${350+w(3)}-600C${420+w(3)}-650 ${370+w(2)}-740 ${300+w(1)}-730C${300+w(1)}-810 ${200+w(0)}-850 130-810C80-880-40-870-60-800Z`,['#ffe05a','#ff8a3a','#f0386a'],[-150,-820,300,-460],{d:[20,16],tex:x=>{lin(x,`M60-780C160-760 220-700 ${320+w(2)}-690M90-680C180-660 220-600 ${320+w(3)}-580M80-590C150-560 190-520 ${250+w(1)}-500M-120-720C-160-660-150-600-130-560`,10,'#ffffff66');lin(x,`M80-740C180-720 230-650 ${330+w(2)}-640M80-640C150-610 200-560 ${290+w(1)}-540`,8,'#a0184a66')}});
 for(const k of[-1,1]){const u=Math.max(0,k*q)*40;pierna(x,k*46,-300,k*66,-70-u,66,'#f4f6ff',k*20);vol(x,elp(k*70,-176-u*.6,36,32),['#4ae0e0','#1a9ab0'],[0,-206,0,-146],{d:[7,7]});vol(x,`M${k*66-38} ${-128-u}L${k*66+38} ${-128-u}L${k*66+34} ${-40-u}L${k*66-34} ${-40-u}Z`,['#ff5fa8','#d02878'],[0,-128,0,-40],{d:[8,6]});bota(x,k*70,-4-u,k,'#ff4a98',.92,'#ffffff')}
 // cuello y torso
 lin(x,'M0-560L0-490',68,INK);lin(x,'M0-560L0-490',55,P2);
 vol(x,'M-140-506Q0-540 140-506C142-430 78-380 64-316Q86-280 92-246Q0-216-92-246Q-86-280-64-316C-78-380-142-430-140-506Z',['#ffffff','#d4dcf4'],[0,-520,0,-240],{d:[20,12],tex:x=>{x.fillStyle='#22b8c8';x.fill(P('M-170-540L-60-540L0-430L60-540L170-540L170-470L60-440L0-372L-60-440L-170-470Z'));lin(x,'M-170-470L-60-440L0-372L60-440L170-470',8,'#0a6a80')}});
 shape(x,'M-68-318Q0-296 68-318L80-280Q0-254-80-280Z','#ff4a98',10);shape(x,EL(0,-288,22,20),'#ffd23e',10);lin(x,'M-8-288L-1-280L10-296',6,INK);
 parche(x,-74,-420,16,1,-.1);parche(x,-46,-376,13,3,.1);parche(x,72,-422,15,4,.08);parche(x,46,-378,14,2,-.1);parche(x,-60,-210,16,5,.1);parche(x,52,-232,14,0,.1);parche(x,68,-98,14,3,.1);parche(x,-68,-96,14,6,-.1);
 multa(x,-88,-240,.24,.72);multa(x,94,-146,-.3,.72);multa(x,34,-196,.12,.6);
 const hL=s.hL||[-84,-284],hR=s.hR||[84,-284],mg={manga:'#ffffff',m:.92,mw:8,puno:'#ff4a98'};
 const br=()=>{brazo(x,-150,-474,...hL,hL[1]<-420?-24:58,44,'#fff','#ff4a98',s.mL,29,{...mg,trae:s.traeL});brazo(x,150,-474,...hR,hR[1]<-420?24:-58,44,'#fff','#ff4a98',s.mR,29,{...mg,trae:s.traeR});
  for(const k of[-1,1]){vol(x,`M${k*92}-508C${k*110}-556 ${k*196}-552 ${k*208}-486C${k*204}-450 ${k*150}-434 ${k*108}-452Z`,['#4ae0e0','#1a9ab0'],[0,-550,0,-440],{d:[10,10]});parche(x,k*158,-492,20,k>0?0:5,k*.2)}};
 br();
 x.save();x.translate(0,-540);x.rotate((s.cab||0)+Math.sin(t*2)*.018);x.translate(0,540);
 vol(x,'M-106-680C-108-760-60-792 0-792C60-792 108-760 106-680C104-610 60-536 0-528C-60-536-104-610-106-680Z',['#bc7448',P1,P2],[0,-792,0,-528]);
 cach(x,s.lx*5,-618,72,22,'#ff3a5a55');x.fillStyle='#22b8c899';for(const k of[-1,1])x.fill(elp(k*46+s.lx*6,-694,44,30,k*-.2));
 ojos(x,t,s,0,-676,46,38,'#8a4ad8','#96562f',{bc:'#5a2418',bw:.28,lash:1,b:1.6});
 vol(x,`M-122-660C-150-790-80-850 10-836C90-856 150-780 122-664C118-716 100-746 70-760C20-690-60-720-84-744C-108-724-118-700-122-660Z`,['#ffe05a','#ff9a3a','#f0486a'],[-60,-840,60,-660],{tex:x=>lin(x,'M-90-760Q-20-830 70-790M-60-744Q0-770 50-750',9,'#ffffff77')});
 for(const k of[-1,1])parche(x,k*112,-612+Math.sin(t*3+k)*2,11,2);
 if(s.talk[0]<.07&&s.face.smile>.6&&!s.seria)sonrisa(x,s.lx*7,-574,50,.3);else mouth(x,s.lx*7,-572,48,...s.talk,s.face.smile);
 lin(x,`M${-12+s.lx*11}-606Q${s.lx*11}-596 ${14+s.lx*11}-608`,8,'#5a2418');
 if(s.destello){x.save();x.translate(34,-566);x.rotate(t*2);const k=.5+.5*Math.abs(Math.sin(t*3));x.scale(k,k);x.fillStyle='#fff';x.fill(P('M0-54L8-8L54 0L8 8L0 54L-8 8L-54 0L-8-8Z'));x.restore()}
 multa(x,96,-800,.5,.62);x.restore()})}
function sonrisa(x,a,b,s,ab=.35){x.save();x.translate(a,b);const d=`M${-s}-${s*.24}Q0 ${s*.06} ${s}-${s*.24}Q${s*.86} ${s*(.5+ab)} 0 ${s*(.56+ab)}Q${-s*.86} ${s*(.5+ab)} ${-s}-${s*.24}Z`;x.lineJoin='round';x.lineWidth=12;x.strokeStyle=INK;x.stroke(P(d));x.fillStyle='#fff';x.fill(P(d));x.save();x.clip(P(d));x.strokeStyle='#9aa4c8';x.lineWidth=4;for(let i=-3;i<4;i++)lin(x,`M${i*s*.27}-${s*.4}L${i*s*.25} ${s*1.1}`,3.5,'#a8b0d0');lin(x,`M${-s} ${s*.2}Q0 ${s*(.4+ab*.4)} ${s} ${s*.2}`,3.5,'#a8b0d0');x.restore();lin(x,`M${-s*1.12}-${s*.36}Q${-s}-${s*.2} ${-s*.9}-${s*.2}M${s*1.12}-${s*.36}Q${s}-${s*.2} ${s*.9}-${s*.2}`,9,INK);x.restore()}
/* ================= FERMIN ================= */
function fermin(x,t,X_,Y_,sc,s={}){figura(x,t,X_,Y_,sc,s,[-440,-800,420,60,130],(x,s)=>{const N1='#d4e2f4',N2='#8fa8cc',q=Math.sin(t*9)*s.paso;
 // cola
 for(const[r,l]of[[-.5,120],[-.25,140],[0,130]]){x.save();x.translate(-80,-150);x.rotate(-1.9+r+Math.sin(t*2)*.03);vol(x,`M-18 0C-30-60-24 ${-l} 0 ${-l-10}C24 ${-l} 30-60 18 0Z`,[N1,'#5a74a4'],[0,-l,0,0],{d:[6,6]});x.restore()}
 for(const k of[-1,1]){const u=Math.max(0,k*q)*30;pierna(x,k*34,-130,k*38,-30-u,14,'#ff9a3a');zapato(x,k*40,-6-u,k*.96,'#3a1c14',1)}
 vol(x,'M-76-360Q0-384 76-360C126-300 138-200 112-118Q0-84-112-118C-138-200-126-300-76-360Z',['#4a5aa8','#2a3270'],[0,-360,0,-110],{tex:x=>{x.globalAlpha=.35;for(let i=-130;i<140;i+=22)lin(x,`M${i*.7}-380Q${i*1.15}-240 ${i}-90`,3.5,'#c8d4ff');x.globalAlpha=1}});
 shape(x,'M-48-364L0-226L48-364Q0-340-48-364Z','#fff',10);
 // cuello largo
 {const c=s.cuello||0,p=new Path2D();p.moveTo(0,-346);p.bezierCurveTo(-54,-400-c*.4,30,-430-c*.6,4,-500-c);tubo(x,p,64,N1);x.save();x.lineWidth=5;for(let i=0;i<3;i++)lin(x,`M${-10+i*6} ${-380-i*34}Q${4+i*6} ${-370-i*34} ${18+i*4} ${-382-i*34}`,5,N2);x.restore()}
 for(const k of[-1,1]){shape(x,`M${k*48}-368L${k*88}-342L${k*72}-300L${k*82}-288L${k*4}-204Z`,'#38438a',10);shape(x,`M${k*4}-356L${k*50}-376L${k*40}-330Z`,'#fff',9)}
 shape(x,'M0-340L-44-362L-44-316ZM0-340L44-362L44-316Z','#c02a4a',10);shape(x,EL(0,-340,12,13),'#c02a4a',8);
 for(const y of[-182,-148])shape(x,EL(0,y,8,8),'#ffd23e',6);shape(x,'M52-262L96-270L84-292L74-280L66-296Z','#ff9ac0',7);
 // cabeza
 x.save();x.translate(4,-500-(s.cuello||0));x.rotate((s.cab||0)+Math.sin(t*2.1)*.02);
 for(const[r,l,a]of[[-1.3,150,-14],[-1.02,140,-34],[-.72,112,-50]]){x.save();x.translate(-34,a-20);x.rotate(r+Math.sin(t*2.6)*.03);vol(x,`M-16 14C-26-40-14 ${-l+20} 10 ${-l}C18 ${-l+40} 26-30 16 14Z`,['#4a5aa8','#2a3270'],[0,-l,0,0],{d:[6,5]});x.restore()}
 vol(x,elp(0,-38,98,84),['#eef5ff',N1,N2],[0,-122,0,46],{d:[12,12]});
 vol(x,'M-98-52C-96-110-50-132 6-126C50-124 84-104 92-80C50-104 20-86-6-96C-40-94-70-80-98-52Z',['#4a5aa8','#2a3270'],[0,-130,0,-60],{d:[6,4]});
 ojos(x,t,s,18,-44,36,31,'#c07a1a',N1,{bc:'#2a3270',bw:.36,lidmin:.2,b:2});
 {const o=s.talk[0]*30,c=s.lx*4;shape(x,`M${10+c} 6C60 ${10+o*.4} 130 ${24+o} 186 ${44+o}C120 ${62+o} 50 ${54+o*.6} ${16+c} 34Z`,'#e0702a',11);if(o>3){x.fillStyle='#7a1030';x.fill(P(`M${26+c} 12L140 26L130 ${30+o}L${30+c} ${20+o*.5}Z`))}vol(x,`M${-2+c}-20C60-34 168-6 232 58C150 40 70 36 ${8+c} 28C${-16+c} 18 ${-16+c}-14 ${-2+c}-20Z`,['#ffc84a','#ff8a2a'],[0,-20,0,50],{d:[4,10]});lin(x,`M${36+c} 0Q48-6 58 0`,6,'#a84a10');if(s.face.smile>.8&&o<3)lin(x,`M${-6+c} 26Q${-16+c} 22 ${-20+c} 10`,8,INK)}
 x.restore();
 const pl=(k,h,m)=>{const[a,b]=h;brazo(x,k*96,-322,a,b,k<0?30:-30,40,N1,N1,m,25,{manga:'#38438a',m:.86,mw:12,puno:'#fff',trae:k<0?s.traeL:s.traeR})};pl(-1,s.hL||[-196,-212],s.mL);pl(1,s.hR||[180,-200],s.mR)})}
/* ================= PLACIDO LUMEN =================  s.br 0..1.5 intensidad */
function placido(x,t,X_,Y_,sc,s={}){const br=s.br==null?1:s.br;x.save();x.globalCompositeOperation='lighter';luz(x,X_,Y_-500*sc,(420+Math.sin(t*3)*14)*sc*(.6+br*.4),'#fff0b088');x.restore();
 figura(x,t,X_,Y_,sc,s,[-400,-760,400,30,150],(x,s)=>{const q=Math.sin(t*9)*s.paso;
 for(const k of[-1,1]){pierna(x,k*50,-120,k*54,-30-Math.max(0,k*q)*26,50,'#c8a8e8');zapato(x,k*56,-6-Math.max(0,k*q)*26,k,'#ffffff',1.05)}
 vol(x,'M-90-312Q0-332 90-312C164-260 174-150 146-92Q0-52-146-92C-174-150-164-260-90-312Z',['#fffaf0','#e8d4c0'],[0,-320,0,-80],{d:[18,14]});
 shape(x,'M-56-314L-34-80Q0-72 34-80L56-314Q0-296-56-314Z','#b890e8',10);for(const k of[-1,1])shape(x,`M${k*58}-316L${k*104}-300L${k*80}-250L${k*92}-236L${k*34}-120Z`,'#fff2e2',10);
 // sueter amarrado
 vol(x,'M-140-300C-90-346 90-346 140-300C120-262 60-272 0-262C-60-272-120-262-140-300Z',['#7ae0c0','#3ab898'],[0,-340,0,-262],{d:[8,8]});vol(x,'M-14-272C-50-240-54-200-46-172L-14-176C-18-210-4-240 8-262Z',['#7ae0c0','#3ab898'],[0,-272,0,-172],{d:[6,6]});vol(x,'M14-272C46-244 58-212 54-186L22-184C22-214 8-240-6-262Z',['#7ae0c0','#3ab898'],[0,-272,0,-172],{d:[6,6]});shape(x,EL(2,-266,20,17),'#5accac',9);
 // rosca
 vol(x,'M-62-366L62-366L56-300Q0-286-56-300Z',['#f0f4ff','#98a4c4'],[-60,0,60,0],{tex:x=>{for(const y of[-352,-332,-312])lin(x,`M-70 ${y+8}Q0 ${y+20} 70 ${y-6}`,7,'#6a7498')}});
 x.save();x.translate(0,-350);x.rotate((s.cab||0)+Math.sin(t*1.8)*.03);x.translate(0,350);
 vol(x,'M-62-362C-70-398-172-430-172-540C-172-640-96-704 0-704C96-704 172-640 172-540C172-430 70-398 62-362Z',[toHex('#8a7a90','#fffef0',br),toHex('#7a6a88','#fff0a8',br),toHex('#5a4a70','#ffc85a',br)],[0,-704,0,-362],{s:'#c8601a33',d:[20,14],tex:x=>{lin(x,'M-34-360L-26-640C-60-690-10-700-6-660C-2-700 40-694 26-640L34-360',7,'#ff9a2a66')}});
 lin(x,'M-128-596Q-104-650-62-668',19,'#ffffffdd');lin(x,'M-142-560L-143-550',17,'#ffffffdd');
 cach(x,s.lx*5,-496,112,26,'#ff8a6a77');ojos(x,t,s,0,-556,56,34,'#3a9ad8','#ffe48a',{bc:'#c07a2a',bw:.32,b:1.3});sonrisa(x,s.lx*6,-484,78,.1+s.talk[0]*.7);
 // diadema con microfono
 lin(x,'M168-560C196-520 176-450 96-430',19,INK);lin(x,'M168-560C196-520 176-450 96-430',8,'#4a4a6a');shape(x,EL(92,-428,17,14),'#3a3a5a',8);vol(x,elp(170,-560,20,32),['#6a6a90','#3a3a5a'],[0,-590,0,-530],{d:[5,5]});x.restore();
 const hL=s.hL||[-230,-330],hR=s.hR||[230,-330];brazo(x,-128,-270,...hL,30,40,'#ffd98a','#ffe08a',s.mL==null?2:s.mL,38,{manga:'#fff2e2',m:.78,mw:14,puno:'#b890e8',trae:s.traeL});brazo(x,128,-270,...hR,-30,40,'#ffd98a','#ffe08a',s.mR==null?2:s.mR,38,{manga:'#fff2e2',m:.78,mw:14,puno:'#b890e8',trae:s.traeR})})}
/* ================= LA GRUA =================  centro del casco; o={gancho:largo del cable, dentro:fn(x), v:fuego} */
function grua(x,t,X_,Y_,sc,o={}){const v=o.v==null?.6:o.v,g=o.gancho==null?150:o.gancho,y=Math.sin(t*1.8)*8;x.save();x.translate(X_,Y_+y);x.rotate((o.rot||0)+Math.sin(t*1.3)*.012);x.scale(sc,sc);
 // fuego de los motores (la grua mira a la derecha)
 for(const[a,b,s]of[[-420,70,1],[-420,150,.8]]){const l=(120+Math.sin(t*40+b)*24)*v*s;x.save();x.translate(a,b);for(const[c,k]of[['#ff6a2a',1],['#ffc83a',.66],['#fff6c8',.34]]){x.fillStyle=c;x.beginPath();x.moveTo(0,-32*s*k);x.quadraticCurveTo(-l*k*.8,-24*s*k,-l*k*1.5,0);x.quadraticCurveTo(-l*k*.8,24*s*k,0,32*s*k);x.fill()}x.restore()}
 const sw=Math.sin(t*1.7)*.09;pega(x,[-720,-560,560,420],x=>{
 // cable y gancho
 x.save();x.translate(-560,-330);x.rotate(sw+(o.jala||0));lin(x,`M0 0L0 ${g}`,20,INK);lin(x,`M0 0L0 ${g}`,8,'#c8d2e8');x.translate(0,g);shape(x,'M-30-6L30-6L24 34L-24 34Z','#e8354f',12);const h='M0 34L0 74C70 84 84 176 6 190C-50 196-80 156-70 116',H=P(h);lin(x,H,50,INK);lin(x,H,34,'#b8c4dc');lin(x,'M8 84C48 96 56 150 12 166',7,'#ffffffaa');x.restore();
 // brazo de la grua
 for(const[c,w]of[[INK,78],['#ffc02a',62]])lin(x,'M-150-20L-560-330',w,c);x.save();x.lineWidth=9;for(let i=0;i<6;i++){const k=i/6,a=lerp(-180,-530,k),b=lerp(-42,-308,k);lin(x,`M${a-14} ${b+20}L${a-32} ${b-28}`,13,'#3a2a4a')}x.restore();vol(x,elp(-560,-330,40,40),['#ffe07a','#e09a1a'],[0,-370,0,-290],{d:[8,8]});shape(x,elpS(-560,-330,14),'#3a2a4a',6);
 lin(x,'M-330 0L-420-200',44,INK);lin(x,'M-330 0L-420-200',28,'#a8b4d0');lin(x,'M-330 0L-380-110',50,INK);lin(x,'M-330 0L-380-110',36,'#6a7498');
 // toberas
 for(const[b,s]of[[70,1],[150,.8]])vol(x,`M-360 ${b-34*s}L-430 ${b-46*s}L-430 ${b+46*s}L-360 ${b+34*s}Z`,['#8a94b8','#4a5278'],[0,b-46,0,b+46],{d:[4,12]});
 // casco
 vol(x,'M-370 200C-400 120-390 20-350-10L20-20C40-130 100-226 220-230C360-232 430-120 450 0C500 20 520 110 490 200C470 250 420 262 360 262L-280 262C-330 262-356 240-370 200Z',['#ffe25a','#ffc02a','#e8921a'],[0,-230,0,262],{d:[24,24],tex:x=>{x.fillStyle='#e8354f';x.fillRect(-420,150,960,44);lin(x,'M-420 150L560 150M-420 194L560 194',7,'#8a1a2a');x.save();x.beginPath();x.rect(-400,214,900,60);x.clip();for(let i=-420;i<560;i+=64){x.fillStyle='#3a2a4a';x.fill(P(`M${i} 280L${i+34} 280L${i+74} 208L${i+40} 208Z`))}x.restore();lin(x,'M-210-20L-210 150M20-20L20 150',7,'#a8641a');lin(x,'M-320 30Q-290 60-310 100M-260 118Q-236 104-226 124M430 60Q450 90 436 120',8,'#a8641a');
   x.globalAlpha=.8;txt(x,'9',-96,72,172,'#fff');x.globalAlpha=1;x.fillStyle='#ffc93a';for(const e of[[-130,40,12],[-64,96,16],[-100,24,8],[-72,40,7],[-124,112,10]])x.fill(elp(e[0],e[1],e[2],e[2]*.7,.4))}});
 // cabina
 const V='M80-30C96-120 140-186 224-188C326-190 380-110 396-6L396 30Q236 50 84 30Z';x.lineWidth=20;x.strokeStyle=INK;x.stroke(P(V));x.fillStyle=lg(x,0,-190,0,40,'#1c2a6a','#3a5ab0');x.fill(P(V));x.save();x.clip(P(V));if(o.dentro)o.dentro(x);x.fillStyle='#bfe8ff33';x.fill(P('M120 60L210-200L270-200L180 60ZM290-200L310-200L220 60L200 60Z'));
  x.restore();lin(x,V,9,'#c8d2e8');
 // dados de peluche, parche de cinta, faro, torreta
 for(const[a,k]of[[-3,-1],[24,1]]){}
 x.save();x.translate(-250,70);x.rotate(.5);shape(x,'M-50-16L50-16L50 16L-50 16Z','#c8d2e8',9);x.rotate(-1.1);shape(x,'M-46-15L46-15L46 15L-46 15Z','#dbe4f6',9);x.restore();
 vol(x,elp(468,92,34,42),['#fffbe0','#ffe07a'],[0,50,0,134],{d:[6,8]});
 shape(x,'M176-232L264-232L256-252L184-252Z','#4a5278',11);{const k=.5+.5*Math.sin(t*7);vol(x,'M190-252C190-306 250-306 250-252Z',[toHex('#c85a1a','#fff0a0',k),toHex('#a03a1a','#ffa02a',k)],[0,-300,0,-250],{d:[6,4]})}
 lin(x,'M60 96L110 96',22,INK);lin(x,'M60 96L110 96',10,'#c8d2e8');
 multa(x,360,96,.2,.9)});
 // luces que alumbran
 {const n=t*4,c=Math.cos(n);x.save();x.globalCompositeOperation='lighter';luz(x,220,-275,160+60*Math.abs(c),'#ffb03a77');if(o.faro!==0){x.fillStyle=lg(x,490,0,1000,0,'#fff6c055','#fff6c000');x.beginPath();x.moveTo(486,66);x.lineTo(1000,-20);x.lineTo(1000,240);x.lineTo(486,122);x.fill()}x.restore()}
 x.restore()}
