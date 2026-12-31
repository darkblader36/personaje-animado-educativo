const cielo9=(x,a,b,c)=>{x.fillStyle=lg(x,0,0,0,1080,a,b,c);x.fillRect(0,0,1920,1080);const r=rng(9);for(let i=0;i<150;i++){x.globalAlpha=.3+r()*.7;x.fillStyle='#fff';x.fill(elp(r()*1920,r()*760,1+r()*2.6,1+r()*2.6))}x.globalAlpha=1;for(const[u,v,s,q]of[[300,200,420,'#ff6ac833'],[1500,300,520,'#5ac8ff2a']])luz(x,u,v,s,q)};
const suelo9=(x,y,c1,c2)=>{x.fillStyle=lg(x,0,y,0,1080,c1,c2);x.fillRect(0,y,1920,1080-y);x.fillStyle='#ffffff22';x.fillRect(0,y,1920,7)};
const FN={reme,pompilio,moho,soledad,gloria,fermin,placido};
// una pose grande y tres gestos
function hojaP(n,cs,sc,pose,ges,cab){return(x,t)=>{cielo9(x,...cs);suelo9(x,930,cs[3],cs[4]);x.save();x.globalCompositeOperation='lighter';luz(x,560,560,620,cs[5]);x.restore();FN[n](x,t,560,980,sc,pose);
 ges.forEach((g,i)=>{const X_=1190+(i%2)*430,Y_=280+Math.floor(i/2)*500,r=200;x.save();const e=elp(X_,Y_,r,r);lin(x,e,34,CREAM);lin(x,e,16,INK);x.fillStyle=lg(x,X_-r,Y_-r,X_+r,Y_+r,...['#ff9ac0','#ffd23e','#7ae0d0','#b89aff'].slice(i,i+1),'#ffffff55');x.fill(e);x.clip(e);const s=cab[1];FN[n](x,t+i*.7,X_+(cab[2]||0),Y_+cab[0]*s,s,{nosh:1,...g});x.restore()})}}
const HOJAS={
 elenco(x,t){cielo9(x,'#1a0f4a','#5a2a8a','#e86a8a');suelo9(x,900,'#4a2a7a','#1c0f3a');grua(x,t,1180,330,.62,{gancho:120});
  gloria(x,t,190,960,.8,{face:FA.proud,destello:1,viento:.5});placido(x,t,1722,960,.8,{face:FA.proud});fermin(x,t,1440,985,.82,{face:FA.sly,lx:-.4,flip:1,traeL:x=>maletin(x,.78),hL:[-186,-212],traeR:x=>flores(x,t),hR:[176,-250]});
  pompilio(x,t,480,985,.8,{face:FA.proud,viento:.4});moho(x,t,1175,1000,.8,{face:FA.plano,voto:1});reme(x,t,712,1030,.92,{face:FA.plano,hR:[128,-130],hL:[-150,-226],traeL:x=>taza(x,t,-6,-14,.9)});soledad(x,t,950,1040,.74,{face:FA.plano,hR:[222,-150]})},
 reme:hojaP('reme',['#0f3a5a','#1a7a8a','#ffb04a','#8a4a2a','#3a1c1a','#ffb84a55'],1.18,{face:FA.sly,hL:[-124,-128],hR:[170,-250],traeR:x=>taza(x,.6,6,-14,1),rot:-.02},[{face:FA.plano,lx:.5},{face:FA.mad,talk:[.8,.8],hR:[210,-330],mR:1},{face:{...FA.think,lid:.4},hL:[-60,-330],lx:-.4,ly:-.6},{face:FA.scared,talk:[.25,.3]}],[456,.72]),
 pompilio:hojaP('pompilio',['#2a1a6a','#7a3aa8','#ff8ac0','#2a6a7a','#0f2a3a','#ff8ad055'],1.1,{face:FA.proud,viento:.8,hL:[-104,-290],hR:[210,-560],mR:1,rot:.02,cab:-.05},[{face:FA.laugh,talk:[.6,.8]},{face:FA.scared,talk:[.5,.4]},{face:FA.teary},{face:{...FA.sly,smile:1.4},lx:.6}],[640,.8]),
 moho:hojaP('moho',['#3a1040','#8a2a6a','#ffb86a','#5a3a2a','#24141a','#b8ff6a44'],1.24,{face:FA.plano,voto:1,hL:[-150,-120],hR:[196,-190],mR:2},[{face:FA.mad,talk:[.6,.6]},{face:FA.sly,lx:.7,miradas:1},{face:FA.wow,talk:[.7,.3],miradas:1},{face:FA.plano,lx:-.7}],[466,.78]),
 soledad:hojaP('soledad',['#0a0a30','#2a1a5a','#6a3a7a','#2c1c4a','#0c0820','#ff8a3a44'],1.34,{face:FA.plano,gafas:.5,hL:[-236,-170],traeL:x=>maletaS(x),hR:[222,-150]},[{face:FA.muerto,gafas:1,smile:0},{face:FA.sleep,gafas:0,talk:[.12,.3]},{face:FA.furia,gafas:0,talk:[.9,.9],brillo:.55},{face:FA.proud,gafas:0,brillo:1}],[330,.7]),
 gloria:hojaP('gloria',['#0a4a8a','#2a9ad0','#ffd88a','#d8586a','#6a1a3a','#fff0a055'],1.08,{face:FA.proud,destello:1},[{face:FA.sly,lx:.4},{face:FA.furia,talk:[.9,.9]},{face:FA.scared,talk:[.3,.3]},{face:FA.teary,seria:1}],[676,.8,-10]),
 fermin:hojaP('fermin',['#1a2a5a','#4a5ab0','#ffb0a0','#6a3a3a','#2a1420','#a0c8ff44'],1.22,{face:FA.sly,lx:.3,traeL:x=>maletin(x,.92),hR:[190,-290],traeR:x=>flores(x,.6)},[{face:FA.sly,lx:.6},{face:FA.cute,talk:[.8,.7]},{face:FA.scared,cuello:20},{face:FA.teary,lx:-.4}],[540,.84,-50]),
 placido:hojaP('placido',['#ff9a6a','#ffc88a','#fff0c0','#c87ad0','#6a3a9a','#ffffff55'],1.26,{face:FA.laugh,talk:[.4,.8],hL:[-236,-380],hR:[236,-380]},[{face:FA.proud},{face:{...FA.furia,open:1.05}},{face:{...FA.sly,lid:.45}},{face:FA.scared,br:.25}],[540,.76]),
 grua(x,t){cielo9(x,'#1a0f4a','#6a2a8a','#ff8a7a');luz(x,900,560,760,'#ffb03a44');grua(x,t,1010,590,1.28,{gancho:190,dentro:x=>{reme(x,t,305,232,.5,{face:FA.plano,lx:.6,nosh:1,hR:[120,-240]});pompilio(x,t,172,262,.46,{face:FA.laugh,nosh:1,lx:.4})}})}
};

/* clip: cada quien con un movimiento propio */
const LISTA=['reme','pompilio','moho','soledad','gloria','fermin','placido','grua','elenco'],D9=2.6;
function clip(x,t){const i=Math.min(LISTA.length-1,Math.floor(t/D9)),u=t-i*D9,k=LISTA[i],h=t=>HOJAS[k](x,t);x.save();const z=1+.05*io(cl(u/D9));x.translate(960,540);x.scale(z,z);x.translate(-960,-540);
 if(ACTO[k]){const o=FN[k];const a=ACTO[k](u,t);FN[k]=(x,tt,X_,Y_,sc,s)=>o(x,tt,X_,Y_,sc,s.nosh?{...s,lx:Math.sin(t*1.6+X_)*.7}:{...s,...a});h(t);FN[k]=o}else h(t);x.restore();if(u<.16&&i){x.fillStyle=`rgba(255,246,226,${1-u/.16})`;x.fillRect(0,0,1920,1080)}}
const habla=t=>[.35+.35*Math.sin(t*17)*Math.sin(t*5),.6],salto=(u,a=.3)=>-Math.sin(pr(u,a,a+.4)*Math.PI)*70;
const ACTO={reme:(u,t)=>({hR:[170-60*io(pr(u,.7,1.1))+60*io(pr(u,1.7,2)),-250-70*io(pr(u,.7,1.1))+70*io(pr(u,1.7,2))],face:u>1.1&&u<1.9?FA.zen:u>1.9?FA.plano:FA.sly,rot:-.03*io(pr(u,.7,1.1))}),
 pompilio:(u,t)=>({y:salto(u,.4),viento:.6+.4*Math.sin(t*2),hR:[210,-560+Math.sin(t*12)*8],face:u>1.5?FA.scared:FA.proud,rot:u>1.5?Math.sin(t*26)*.05:.02}),
 moho:(u,t)=>({voto:pr(u,.4,1)-pr(u,2.1,2.4),miradas:1,talk:u>.9&&u<2?habla(t):[0,.5],face:u<.9?FA.plano:FA.mad}),
 soledad:(u,t)=>({brillo:.9*io(pr(u,.5,1))*(1-io(pr(u,1.5,2.1))),gafas:u<.5||u>2.1?.5:.5-.5*back(pr(u,.4,.7))+.5*io(pr(u,1.8,2.1)),face:u>.6&&u<1.5?FA.proud:u>1.5?FA.sleep:FA.plano,y:14*io(pr(u,1.6,2.1))}),
 gloria:(u,t)=>({hR:u>.5?[210,-700+Math.sin(t*13)*14]:[84,-284],mR:u>.5?2:0,face:u>.7&&u<1.6?FA.laugh:FA.sly,y:salto(u,.35)*.6}),
 fermin:(u,t)=>({talk:u>.4&&u<1.8?habla(t):[0,.5],cuello:26*Math.sin(pr(u,1.8,2.5)*Math.PI),hR:[190+34*back(pr(u,.3,.7)),-290-20*pr(u,.3,.7)],face:u>1.8?FA.wow:FA.sly}),
 placido:(u,t)=>({talk:habla(t),y:-Math.abs(Math.sin(t*6))*34,rot:Math.sin(t*6)*.05,br:u>2?.3+.7*(Math.sin(t*50)>0):1.1,hL:[-236,-380-Math.sin(t*12)*40],hR:[236,-380+Math.sin(t*12)*40]})};
