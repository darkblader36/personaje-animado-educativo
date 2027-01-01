/* Miniatura de YouTube. Desde largo02/miniatura: node ../../largo01/render.js /tmp/m still 0 */
globalThis.SINSUB=()=>1;
function letraG(x,s,a,b,sz,c,rot=0,al='center'){x.save();x.translate(a,b);x.rotate(rot);x.font=sz+'px Lilita One';x.textAlign=al;x.textBaseline='middle';x.lineJoin='round';for(const[col,w,dy]of[[CREAM,.3,.04],[INK,.19,.05],[INK,.19,0]]){x.strokeStyle=col;x.lineWidth=sz*w;x.strokeText(s,0,sz*dy)}const g=x.createLinearGradient(0,-sz*.42,0,sz*.42);c.forEach((q,i)=>g.addColorStop(i/(c.length-1),q));x.fillStyle=g;x.fillText(s,0,0);x.restore()}
const BOWL='M-262-640L262-640C300-360 190-150 0-150C-190-150-300-360-262-640Z';
/* copa gigante con el Cerebro adentro; (0,0) = la mano */
function copaC(x,a,b,r){x.save();x.translate(a,b);x.rotate(r);
 stick(x,'M-16-170L16-170L20 170L-20 170Z','#dff0ff',12,32);stick(x,EL(0,182,150,26),'#dff0ff',12,32);
 stick(x,BOWL,'#f2fbff',16,40);x.save();x.clip(P(BOWL));x.fillStyle=lg(x,0,-640,0,-150,'#e6f7ff','#bfe2ff');x.fillRect(-320,-660,640,540);
 x.fillStyle=lg(x,0,-380,0,-150,'#e01a50','#7a0630');x.fill(P('M-320-360Q-220-400-110-360T110-360T320-370L320-100L-320-100Z'));x.restore();
 cerebro_(x,2.3,0,-262,.92,{face:{...FA.scared,open:1.25,smile:-1},talk:[.9,.7],aL:1.15,aR:1.15,lx:-.25,ly:.1,rot:.04},{sinp:1,oj:0});
 // vino por delante y brillos del vidrio
 x.save();x.clip(P(BOWL));x.globalAlpha=.8;x.fillStyle=lg(x,0,-330,0,-150,'#f0305f','#8a0a38');x.fill(P('M-320-300Q-220-345-110-305T110-305T320-315L320-100L-320-100Z'));x.globalAlpha=1;x.strokeStyle='#ff9ab8';x.lineWidth=10;x.stroke(P('M-320-300Q-220-345-110-305T110-305T320-315'));x.restore();
 x.lineCap='round';x.strokeStyle='#ffffffdd';x.lineWidth=24;x.stroke(P('M-226-560C-236-450-214-350-176-280'));x.lineWidth=16;x.stroke(P('M222-590L224-530'));
 for(const[u,v,k]of[[-250,-700,1],[-70,-770,1.2],[150,-740,.9],[290,-690,.8]]){x.save();x.translate(u,v);x.rotate(u/400);x.scale(k,k);stick(x,'M0-34C22-4 24 24 0 26C-24 24-22-4 0-34Z','#e01a50',8,18);x.restore()}
 x.restore()}
function M1(x){const g=x.createRadialGradient(1120,520,60,1120,520,1350);g.addColorStop(0,'#fff59a');g.addColorStop(.45,'#ffd21a');g.addColorStop(1,'#ff8a00');x.fillStyle=g;x.fillRect(0,0,W,H);
 for(let i=0;i<20;i++){const q=i/20*TAU,d=TAU/80;x.fillStyle='#ffffff4a';x.beginPath();x.moveTo(1120,520);x.lineTo(1120+Math.cos(q-d)*2600,520+Math.sin(q-d)*2600);x.lineTo(1120+Math.cos(q+d)*2600,520+Math.sin(q+d)*2600);x.fill()}
 celular(x,2.3,1055,1345,1.78,{face:{...FA.evil,smile:1.7},talk:[.55,.9],aL:-.35,aR:.42,lx:.35,ly:.05,rot:-.05},{pila:1,hora:' ',sinluz:1});
 copaC(x,1545,815,.07);
 // dedos sobre el tallo
 stick(x,RR(1487,767,118,40,20),'#e8e8ff',12,0);stick(x,RR(1491,807,112,40,20),'#e8e8ff',12,0);
 mapoD(x,2.3,335,1165,.87,{talk:[.9,.6],face:{...FA.wow,smile:-.6,brow:-.6},lx:.9,ly:-.2,sx:1,sy:1,rot:0,y:0,aL:-.8,aR:.42,point:1,kick:0,bob:0,hr:0,hs:0},{sudor:1});}
const ESC=[[0,M1]];
function LET(x){letraG(x,'MÍO!',385,392,285,['#ff9a8a','#ff2a3a','#c00a2a'],-.045);letraG(x,'¡YA ERES',385,135,182,['#ffffff','#ffffff','#c8f0ff'],-.045)}
