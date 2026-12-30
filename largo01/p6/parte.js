/* PARTE 6: pantalla final. El cuadro de la pared (150,205 740x416 en pantalla) y el circulo quedan libres para los elementos de YouTube */
const MK=['g10_3','g10_4','g10_5','g10_6'],LUZ=.75,CLI=w_('g10_3',14,-.1),BOS=at('g10_5',-.55),DOR=fin('g10_6',.05);
const MX=[150,205,740,416];
function E1(x,t){const w=w_,on=t>LUZ,r=pr(t,DOR,DOR+.9),s=seq(t,[[0,{face:FA.sly,aL:-.4,aR:.5}],[LUZ,{face:{...FA.cute,lid:.35},aL:-.4,aR:.4}],[at('g10_3'),{face:{...FA.sly,lid:.35},aL:.1,aR:.35,lx:-.2}],[CLI,{face:FA.laugh,aL:.72,aR:-.3,pointL:1,lx:-.9,ly:-.4,rot:-.05}],[at('g10_4',-.1),{face:FA.plano,aL:.3,aR:-.4,lx:0}],[w('g10_4',3),{face:FA.sly,aL:-.3,aR:.55,point:1,rot:.05}],[BOS,{face:{...FA.zen},aL:.6,aR:.6,rot:-.05}],[at('g10_5',.15),{face:{...FA.cute,lid:.45},aL:-.3,aR:.4}],[w('g10_5',7),{face:{...FA.laugh},aL:.1,aR:.7,lx:-.3}],[at('g10_6',-.1),{face:{...FA.cute,lid:.5},aL:-.2,aR:-.2}],[DOR-.35,{face:FA.zen,aL:-.6,aR:-.6}]],MK);
 if(t>BOS&&t<BOS+.62)s.talk=[1.1*Math.sin(pr(t,BOS,BOS+.62)*3.14),.2];if(t>w('g10_5',7)&&t<fin('g10_5'))s.aR=.62+Math.sin(t*15)*.16;
 x.save();const z=1+.0;x.translate(W/2,H/2);x.scale(z,z);x.translate(-960,-540);
 fondo(x,'fin',x=>{lienzoR(x,lg(x,0,Y0,0,PISO,'#2a2a78','#4a3aa0','#7a4ab8'));x.globalAlpha=.1;x.fillStyle='#fff';for(let i=0;i<120;i++){x.beginPath();x.arc(X0+(i%20)*150+(Math.floor(i/20)%2)*75,Y0+Math.floor(i/20)*190,16,0,TAU);x.fill()}x.globalAlpha=1;piso(x,'#4a3a8a','#1a1448');zoclo(x,'#c8c0f0')});
 ventana(x,t,1150,300,210,250,0,Math.sin(t)*.1,'#5a6af0');
 // lampara y buro
 x.save();x.translate(1810,0);stick(x,RR(-110,640,220,250,14),'#a8603a',14,28);shape(x,RR(-84,680,168,80,8),'#c87a4a',9);shape(x,EL(0,720,12,12),'#ffd23e',7);stick(x,'M-16 640L-10 520L10 520L16 640Z','#ffd23e',11,22);stick(x,'M-50 400L50 400L92 530L-92 530Z',on?'#fff0a8':'#8a80b0',13,28);x.restore();
 // cama
 const X=1420,Y=850;x.save();x.translate(X,Y);stick(x,'M-330 60L-330-360Q-330-410-270-410L270-410Q330-410 330-360L330 60Z','#c87a4a',15,32);stick(x,RR(-220,-285,440,190,70),'#fff',13,0);x.restore();
 const sue=Math.sin((t-DOR)*2.3);mapoD(x,t,X,lerp(1080,1140,io(r))+(r>=1?sue*4:0),.84,{...s,rot:lerp(s.rot||0,.13,r)},{gorro:1});
 x.save();x.translate(X,Y+60);const br=r*(8+sue*12);stick(x,`M-370 40C-350 ${-40-br} 350 ${-40-br} 370 40L400 420L-400 420Z`,lg(x,0,-40,0,300,'#8a9aff','#4a5ad8'),15,32);x.strokeStyle='#fff3';x.lineWidth=12;for(let i=-3;i<4;i++)x.stroke(P(`M${i*95} ${-4-br}L${i*106} 400`));x.restore();
 // noche alrededor de la lampara
 x.save();x.globalCompositeOperation='multiply';if(on){const g=x.createRadialGradient(1640,500,200,1500,560,1250);g.addColorStop(0,'#fff4d8');g.addColorStop(.55,'#b8a8e8');g.addColorStop(1,'#5a58b0');x.fillStyle=g}else x.fillStyle='#07051a';x.globalAlpha=1;x.fillRect(X0,Y0,3000,1700);if(r>0){x.globalAlpha=r*.55;x.fillStyle='#4a48a8';x.fillRect(X0,Y0,3000,1700)}x.restore();if(on)luz(x,1810,470,330,r>.5?'#ffe68c33':'#ffe68c88');
 // marco para el siguiente video
 const k=back(pr(t,LUZ+.25,LUZ+.65));if(k>0){const[a,b,c,d]=MX;x.save();x.translate(a+c/2,b+d/2);x.scale(k,k);const pu=t>CLI&&r<1?1+Math.sin((t-CLI)*7)*.012:1;x.scale(pu,pu);if(t>CLI)luz(x,0,0,560,'#ffd25055');stick(x,RR(-c/2-26,-d/2-26,c+52,d+52,30),'#ffb81c',16,34);x.save();x.clip(RR(-c/2,-d/2,c,d,6));x.fillStyle=lg(x,-c/2,-d/2,c/2,d/2,'#ff4a7a','#7a2ad8');x.fillRect(-c/2,-d/2,c,d);x.globalAlpha=.14;x.fillStyle='#fff';for(let i=0;i<14;i++){x.beginPath();x.moveTo(0,0);x.arc(0,0,700,i*TAU/14+t*.15,(i+.5)*TAU/14+t*.15);x.fill()}x.globalAlpha=1;
  telefono(x,-235,15,-.12+Math.sin(t*3)*.03,.72,x=>{x.fillStyle='#8ae0ff';x.fillRect(-94,-178,188,356);carita(x,1.35,{...FA.sly},t,[0,.5])});txt(x,'¿QUÉ LE PASA A',125,-120,54,'#fff',14);txt(x,'TU CEREBRO',125,-52,74,'#ffe35a',17);txt(x,'SI NO SUELTAS',125,32,54,'#fff',14);txt(x,'EL CELULAR?',125,104,74,'#ffe35a',17);x.restore();x.lineWidth=9;x.strokeStyle=INK;x.stroke(RR(-c/2,-d/2,c,d,6));x.restore();
  cartel(x,['SIGUIENTE VIDEO'],a+c/2,b-72,54,k,'#fff','#d81f6a',-.02);
  const k2=back(pr(t,LUZ+.6,LUZ+.95));x.save();x.translate(250,800);x.scale(k2,k2);stick(x,EL(0,0,96,96),'#ffb81c',14,30);shape(x,EL(0,0,78,78),'#e8252f',8);x.fillStyle='#fff';x.fill(P('M-26-40L46 0L-26 40Z'));x.restore();if(k2>0)cartel(x,['SUSCRÍBETE'],540,800,54,k2,'#e8252f','#fff',.0)}
 // flecha
 if(t>CLI&&r<1){const q=Math.sin(t*8)*16,kk=back(pr(t,CLI,CLI+.25))*(1-r);x.save();x.translate(1010+q,560);x.scale(kk,kk);x.rotate(-.25);stick(x,'M-90 0L-10-70L-10-30L90-30L90 30L-10 30L-10 70Z','#ffe35a',14,30);x.restore()}
 if(r>.6)zz(x,t,1560,470,1.3);x.restore()}
const ESC=[[0,E1]];function LET(){}
