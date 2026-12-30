/* EPISODIO 3: dedos arrugados. Primero, piezas compartidas */
let C2=[];const at=(k,o=0)=>TM[k]+o;
const ST='M0-36L10-11L36-10L16 6L23 32L0 17L-23 32L-16 6L-36-10L-10-11Z';
function tears(x,t,v,ex,y){if(v<.6)return;for(const k of[-1,1]){const p=(t*1.1+(k>0?.4:0))%1;x.save();x.translate(k*(ex+p*24),y+p*70);x.scale(1-p*.4,1-p*.4);const d=P('M0-24C13-4 16 14 0 18C-16 14-13-4 0-24Z');x.globalAlpha=1-p*p;x.strokeStyle=INK;x.lineWidth=6;x.stroke(d);x.fillStyle='#8fe1ff';x.fill(d);x.restore()}}
const PO=(t,o={})=>({face:FA.cute,talk:[0,.5],lx:0,ly:0,rot:Math.sin(t*2.2+(o.p||0))*.03,sq:Math.sin(t*3+(o.p||0))*.012,v:0,...o});
function pill(x,s,X_,Y_,k,c='#d81f3a',sz=50){if(k<=.01)return;x.save();x.translate(X_,Y_);x.scale(k,k);x.font=sz+'px Lilita One';x.textAlign='center';x.textBaseline='middle';const w=x.measureText(s).width+56,q=new Path2D();q.roundRect(-w/2,-sz*.85,w,sz*1.7,26);x.strokeStyle=INK;x.lineWidth=20;x.stroke(q);x.strokeStyle=c;x.lineWidth=8;x.stroke(q);x.fillStyle='#fffaf0';x.fill(q);x.fillStyle=c;x.fillText(s,0,3);x.restore()}
function chunks(){CH=[];for(const k in WD){if(k=='h1')continue;let c=[],n=0;for(const[w,a,b]of WD[k]){if(c.length&&(n+w.length>19||/^[¡¿]/.test(w)||/[!?]$/.test(c[c.length-1][0])||/[.,:]$/.test(c[c.length-1][0])&&n>9)){CH.push(c);c=[];n=0}c.push([w,a+TM[k],b+TM[k]]);n+=w.length+1}if(c.length)CH.push(c)}CH.sort((a,b)=>a[0][1]-b[0][1])}
