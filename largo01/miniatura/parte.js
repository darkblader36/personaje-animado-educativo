/* Miniaturas de YouTube. Desde largo01/miniatura: node ../render.js /tmp/m still 0 1 2 */
globalThis.SINSUB=()=>1;
function letraG(x,s,a,b,sz,c,rot=0,al='center'){x.save();x.translate(a,b);x.rotate(rot);x.font=sz+'px Lilita One';x.textAlign=al;x.textBaseline='middle';x.lineJoin='round';for(const[col,w,dy]of[[CREAM,.3,.04],[INK,.19,.05],[INK,.19,0]]){x.strokeStyle=col;x.lineWidth=sz*w;x.strokeText(s,0,sz*dy)}const g=x.createLinearGradient(0,-sz*.42,0,sz*.42);c.forEach((q,i)=>g.addColorStop(i/(c.length-1),q));x.fillStyle=g;x.fillText(s,0,0);x.restore()}
const AM=['#fff7a8','#ffd21f','#ff9a1f'],RO=['#ff9a8a','#ff3a3a','#c8102a'],bgM=(x,a,b,c1,c2,n=16)=>{const g=x.createRadialGradient(a,b,40,a,b,1500);g.addColorStop(0,c1);g.addColorStop(1,c2);x.fillStyle=g;x.fillRect(0,0,W,H);for(let i=0;i<n;i++){const q=i/n*TAU,d=TAU/n/4;x.fillStyle='#ffffff14';x.beginPath();x.moveTo(a,b);x.lineTo(a+Math.cos(q-d)*2600,b+Math.sin(q-d)*2600);x.lineTo(a+Math.cos(q+d)*2600,b+Math.sin(q+d)*2600);x.fill()}};
const MSm=o=>({talk:[.5,.8],face:FA.cute,lx:0,ly:0,sx:1,sy:1,rot:0,y:0,aL:-.6,aR:.6,point:0,kick:0,bob:0,hr:0,hs:0,...o});
const ROTO=(o)=>B0(2.3,{oj:1,pelo:1,face:{...FA.loco,open:1.3},talk:[.75,.8],hands:[-240,-260,240,-260],rot:.05,...o});

const espir=(x,a,b,r)=>{x.save();x.translate(a,b);x.fillStyle='#fff';x.strokeStyle=INK;x.lineWidth=12;x.beginPath();x.arc(0,0,r,0,TAU);x.stroke();x.fill();x.strokeStyle='#d8102a';x.lineWidth=11;x.lineCap='round';x.beginPath();for(let i=0;i<=60;i++){const q=i*.29,z=i*r*.0148;x[i?'lineTo':'moveTo'](Math.cos(q)*z,Math.sin(q)*z)}x.stroke();x.restore()};
function M1(x){bgM(x,1330,560,'#c86aff','#2a0670',18);luz(x,1330,520,620,'#fff27aff');
 // lo que ve Beto
 for(const[a,b,r,k]of[[1790,190,.5,1.0],[1810,640,-.4,.8]]){luz(x,a,b,190,'#ff5ad8aa');chancla(x,a,b,r,k*1.5);for(const q of[-1,1]){x.save();x.translate(a,b);x.scale(q*k,k);shape(x,'M50-20C110-120 190-130 220-90C200-80 214-60 190-52C200-36 170-20 160-24C140 10 90 14 50 10Z','#fff',10);x.restore()}}
 const Y=1030,S=1.22;betoD(x,2.3,ROTO({x:1330,y:Y,sc:S,rot:.04,hands:[-215,-440,215,-440]}));
 x.save();x.translate(1330,Y);x.scale(S,S);x.translate(0,-230);x.rotate(.04);x.translate(0,230);for(const k of[-1,1])espir(x,k*84,-535,k>0?78:66);x.restore();
 mapoD(x,2.3,330,1130,.98,MSm({face:{...FA.wow,smile:-.6,brow:-.6},aR:.42,point:1,lx:.8,aL:-.8,talk:[.8,.6]}),{sudor:1});
 letraG(x,'¡YA VE',395,165,250,AM,-.045);letraG(x,'COSAS!',430,405,265,RO,-.045)}
function M2(x){const lado=(p,f)=>{x.save();x.clip(P(p));f();x.restore()};
 lado('M0 0L1020 0L900 1080L0 1080Z',()=>{bgM(x,470,500,'#8ae8ff','#1a4ad8');betoD(x,1,B0(1,{x:470,y:1045,sc:1.14,rot:0,face:{...FA.cute,smile:1.6},hands:[-150,-60,150,-60]}))});
 lado('M1020 0L1920 0L1920 1080L900 1080Z',()=>{bgM(x,1450,500,'#ff6a3a','#4a0630');betoD(x,2.3,ROTO({x:1450,y:1045,sc:1.14,rot:.06,hands:[-215,-440,215,-440]}));for(const[a,b]of[[1130,250],[1790,190],[1800,560]])rayo(x,a,b,1.2)});
 x.strokeStyle=INK;x.lineWidth=50;x.stroke(P('M1020-20L900 1100'));x.strokeStyle='#ffe35a';x.lineWidth=26;x.stroke(P('M1020-20L900 1100'));
 letraG(x,'DÍA 1',430,945,230,['#fff','#fff','#c8f0ff'],-.03);letraG(x,'DÍA 3',1450,930,270,AM,.03);mapoD(x,2.3,945,1150,.72,MSm({face:{...FA.wow,smile:-.6,brow:-.6},aL:-.9,aR:.6,lx:.7,talk:[.7,.6]}))}
const ESC=[[0,M1],[1,M2]];
function LET(){}
