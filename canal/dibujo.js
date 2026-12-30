const TT=2.3;
function fondo(x,w,h,cx,cy,c1,c2,n=18,al='#ffffff1c'){const g=x.createRadialGradient(cx,cy,20,cx,cy,Math.hypot(w,h)*.62);g.addColorStop(0,c1);g.addColorStop(1,c2);x.fillStyle=g;x.fillRect(0,0,w,h);x.fillStyle=al;const L=w+h;for(let i=0;i<n;i++){const a=i/n*TAU,d=TAU/n/4;x.beginPath();x.moveTo(cx,cy);x.lineTo(cx+Math.cos(a-d)*L,cy+Math.sin(a-d)*L);x.lineTo(cx+Math.cos(a+d)*L,cy+Math.sin(a+d)*L);x.fill()}}
function letra(x,s,X_,Y_,sz,c,rot=0,al='center',k=1){x.save();x.translate(X_,Y_);x.rotate(rot);x.font=sz+'px Lilita One';x.textAlign=al;x.textBaseline='middle';x.lineJoin='round';for(const[col,w,dy]of[[CREAM,.36*k,.05],[INK,.22*k,.05],[INK,.22*k,0]]){x.strokeStyle=col;x.lineWidth=sz*w;x.strokeText(s,0,sz*dy)}const g=x.createLinearGradient(0,-sz*.42,0,sz*.42);c.forEach((q,i)=>g.addColorStop(i/(c.length-1),q));x.fillStyle=g;x.fillText(s,0,0);x.restore()}
const MS=o=>({talk:[.55,.8],face:FA.cute,lx:0,ly:-.1,sx:1,sy:1,rot:0,y:0,aL:-.6,aR:.6,point:0,kick:0,bob:0,hr:0,hs:0,nosh:1,...o});
const Y1=['#fff27a','#ffc21f','#ff8a1f'];
function d_perfil(){const c=mk(1600,1600),x=c.getContext('2d');x.scale(2,2);fondo(x,800,800,400,400,'#6fecff','#1553d8');
 letra(x,'?',645,272,180,Y1,.2);
 mapo(x,TT,365,935,1.13,MS({face:{...FA.wow,smile:1.4,brow:-.35},talk:[.75,.9],hr:-.07,aR:.42,aL:-.9,point:1,lx:.1}));return c}
function d_perfil_b(){const c=mk(1600,1600),x=c.getContext('2d');x.scale(2,2);fondo(x,800,800,400,400,'#fff07a','#ffa51f',18,'#ffffff40');
 mapo(x,TT,400,950,1.18,MS({face:FA.laugh,talk:[.9,.9],aR:.45,aL:.45,point:2,pointL:2}));return c}
function d_portada(){const c=mk(2560,1440),x=c.getContext('2d');fondo(x,2560,1440,1280,720,'#4fe3ff','#1553d8',28);
 // signos de fondo
 const r=rng(9);x.save();x.textAlign='center';x.textBaseline='middle';for(let j=0;j<7;j++)for(let i=0;i<13;i++){x.save();x.translate(i*210+(j%2)*105,j*220+60);x.rotate((r()-.5)*.9);x.font=110+r()*50+'px Lilita One';x.fillStyle='#ffffff17';x.fillText((i+j)%3?'?':'!',0,0);x.restore()}x.restore();
 const T=[.6,.8];
 azufre(x,TT,150,985,.62,PO(TT,{face:FA.sly,talk:T,lx:.6}));
 rompe(x,TT,440,1060,.7,PO2(TT,{face:FA.cute,talk:T,lx:.4}));
 cebolla(x,TT,2085,850,.62,PO(TT,{face:FA.laugh,talk:T,lx:-.5}));
 nervio(x,TT,2385,885,.6,PO(TT,{face:FA.cute,talk:T,lx:-.5}));
 // piso: tapa la base de los personajes de atras
 shape(x,'M-60 905Q1280 1010 2620 905V1500H-60Z','#7b3fe4',18);x.fillStyle='#ffffff14';x.fill(P('M-60 985Q1280 1090 2620 985V1060Q1280 1165-60 1060Z'));
 x.fillStyle='#0004';x.beginPath();x.ellipse(838,1105,140,20,0,0,TAU);x.fill();
 mapo(x,TT,838,1100,.76,MS({face:{...FA.wow,smile:1.4,brow:-.35},talk:[.7,.9],aL:.35,pointL:2,aR:-.7,lx:.3}));
 x.font='100px Lilita One';const m=q=>x.measureText(q).width,sz=100*800/m('MAPO ENSEÑA'),X0=1062,Y0=668;
 letra(x,'MAPO ENSEÑA',X0,Y0,sz,['#ffffff','#d6f6ff','#8fe1ff'],0,'left');x.font=sz+'px Lilita One';{const g=x.createLinearGradient(0,Y0-sz*.42,0,Y0+sz*.42);Y1.forEach((q,i)=>g.addColorStop(i/2,q));x.fillStyle=g;x.textAlign='left';x.textBaseline='middle';x.fillText('MAPO',X0,Y0)}
 {const s='¡Preguntas curiosas, respuestas con risa!',f=40;x.font=f+'px Lilita One';const w=x.measureText(s).width+44;rr(x,1462-w/2,772,w,74,24,'#ff3f5e',12);x.fillStyle='#fff';x.textAlign='center';x.fillText(s,1462,812)}
 return c}
